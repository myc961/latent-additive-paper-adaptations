'''Masked pretraining with within-capture corruption, then ordinary LatentAdditive training.'''
from core import *
import time, random, argparse

torch.set_num_threads(1)
torch.set_num_interop_threads(1)
def pretrain(net,yt,bct,bt,vy,vbc,vb,dest,seed):
    start=seed+2000
    torch.manual_seed(start)
    order=np.random.default_rng(start)
    perm=np.random.default_rng(start+1)
    draws=torch.Generator(device='cuda').manual_seed(start+2)
    validg=torch.Generator(device='cuda').manual_seed(start+3)
    vperm=permute_batch(vb,np.random.default_rng(start+4))
    vnoise,vmask=corrupt(vy,vy[tensor(vperm)],validg)
    head=Denoiser(net.net.gene_encoder).cuda()
    opt=torch.optim.Adam(head.parameters(),lr=3e-4,weight_decay=1e-8,fused=True)
    history=[]
    for e in range(1,11):
        head.train()
        # One within-batch donor permutation per epoch. Selection is per cell/gene.
        donors=permute_batch(bt,perm)
        tot=torch.zeros(4,device='cuda',dtype=torch.float64)
        for ii in np.array_split(order.permutation(len(yt)),math.ceil(len(yt)/128)):
            ix=tensor(ii)
            clean=yt[ix]
            noisy,mask=corrupt(clean,yt[tensor(donors[ii])],draws)
            opt.zero_grad(set_to_none=True)
            terms=objective(head,clean,bct[ix],noisy,mask)
            terms[0].backward()
            opt.step()
            tot+=terms.detach()*len(ii)
        head.eval()
        with torch.no_grad():
            val=objective(head,vy,vbc,vnoise,vmask)
        record={'epoch':e}
        for split,v in [('train',tot/len(yt)),('val',val)]:
            for name,x in zip(['loss','bce','weighted_mse','changed_fraction'],v.tolist()):
                assert math.isfinite(x)
                record[split+'_'+name]=x
        history.append(record)
    writecsv(dest/'pre.csv',history)
    # Save only transferred weights. The corruption and reconstruction heads are auxiliary.
    torch.save({k:v.cpu() for k,v in net.net.gene_encoder.state_dict().items()},dest/'encoder.pt')
    torch.manual_seed(seed)

def run(method,b,fold,stream_graph=True):
    t0=time.perf_counter()
    dest=run_dir(SEED,method,b,fold)
    dest.mkdir(parents=True,exist_ok=True)
    complete=dest/'receipt.json'
    if complete.exists():
        rc=receipts(dest)
        assert rc['sources']==protocol_sha and rc['runner_sha']==sha(__file__) and rc['seed']==SEED
        return 'verified existing'
    rows,ctrls,m,batches,genes=load(b,fold)
    nb=len(batches);hid=m['hid']
    torch.manual_seed(SEED);np.random.seed(SEED);random.seed(SEED)
    rng=np.random.default_rng(SEED)
    net=Backbone(nb).cuda()

    x,c,bt,d,bc,w=rows[0];v,vc,vb,vd,vbc,vw=rows[1]
    n=len(x); nv=len(v)
    def refs(ii,bidx,rng):
        if nb==1:return rng.choice(ctrls[0],len(ii))
        out=np.empty(len(ii),dtype=np.int64)
        for k,pool in enumerate(ctrls):
            mask=bidx[ii]==k
            out[mask]=rng.choice(pool,mask.sum())
        return out
    vr=refs(np.arange(nv),vb,np.random.default_rng(SEED+1))
    vx,vd,vbc,vw,vy=map(tensor,[x[vr],vd,vbc,vw,v])
    yt,dt,bct,wt=map(tensor,[x,d,bc,w])
    pretrain(net,yt,bct,bt,vy,vbc,vb,dest,SEED)
    opt=torch.optim.Adam(net.parameters(),lr=3e-4,weight_decay=1e-8,capturable=True,fused=True)
    Y=torch.empty((128,2000),device='cuda')
    X=torch.empty_like(Y)
    DD=torch.empty((128,3),device='cuda')
    BB=torch.empty((128,nb),device='cuda')
    MM=torch.empty(128,device='cuda')
    nstep=math.ceil(n/128)
    pad=nstep*128-n
    keep=tensor((np.arange(nstep*128)<n).astype('f').reshape(-1,128))
    def one():
        opt.zero_grad(set_to_none=True)
        pred=net(X,DD,BB)
        # Same Gaussian reconstruction loss. Mask only padding in the final minibatch.
        err=net.net.decoder.reconstruction_loss(pred,Y,reduction='none')
        tot=(err*MM).sum()
        loss=tot/MM.sum()
        loss.backward()
        opt.step()
        return tot.detach(),loss.detach()*MM.sum()
    graph=None
    h=[]; best=major=math.inf; epoch_best=last=0
    epochs=2500 if b=='zero' else 500
    best_state=None
    for e in range(1,epochs+1):
        net.train()
        order=rng.permutation(n)
        # Within each 128-row training batch draw a random control from the same capture.
        if nb==1:r=refs(order,bt,rng)
        else:r=np.concatenate([refs(order[j:j+128],bt,rng) for j in range(0,n,128)])
        assert (bt[r]==bt[order]).all() and not c[r].any()
        if pad:
            order=np.pad(order,(0,pad),mode='edge');r=np.pad(r,(0,pad),mode='edge')
        ii=tensor(order); jj=tensor(r)
        xx=yt.index_select(0,jj).view(nstep,128,-1)
        yy=yt.index_select(0,ii).view(nstep,128,-1)
        dd=dt.index_select(0,ii).view(nstep,128,-1)
        bb=bct.index_select(0,ii).view(nstep,128,-1)
        values=torch.empty((2,nstep),device='cuda')
        for i in range(nstep):
            X.copy_(xx[i]); Y.copy_(yy[i]); DD.copy_(dd[i]); BB.copy_(bb[i]); MM.copy_(keep[i])
            if not stream_graph or (e==1 and i<4):
                result=one()
            else:
                if graph is None:
                    graph=torch.cuda.CUDAGraph()
                    with torch.cuda.graph(graph):
                        train_result=one()
                graph.replay()
                result=train_result
            values[0,i].copy_(result[0]);values[1,i].copy_(result[1])
        net.eval()
        with torch.inference_mode():
            err=(net(vx,vd,vbc)-vy).square().sum(-1)
            tr,objective,vl=torch.stack([values[0].double().sum()/n/2000,values[1].double().sum()/n/2000,err.double().mean()/2000]).tolist()
        assert math.isfinite(tr) and math.isfinite(vl)
        h.append((e,tr,vl,objective))
        if vl<best:
            best=vl;epoch_best=e
            best_state={k:p.detach().clone() for k,p in net.state_dict().items()}
        if vl<major*(1. if b=='zero' else .998):
            major=vl;last=e
        if e>=5 and e-last>=50:break
        if e%100==0:print('progress',method,b,fold,e,epoch_best,round(time.perf_counter()-t0,2),flush=True)
    assert all(int(z['step'].item())==e*nstep for z in opt.state.values())
    del graph
    net.load_state_dict(best_state)
    net.eval()
    with torch.inference_mode():
        check=float((net(vx,vd,vbc)-vy).square().sum(-1).double().mean()/2000)
    assert abs(check-best)<1e-7
    aux=all_conditions(net,rows,ctrls)
    phat=aux[:,hid]
    assert phat.shape==(nb,2000) and np.isfinite(phat).all()
    torch.save(dict(weights={k:p.cpu() for k,p in best_state.items()},epoch=epoch_best,best_val=best),dest/'best.pt')
    np.savez_compressed(dest/'prediction.npz',pred=phat,base=aux,batches=batches,genes=genes)
    with (dest/'history.csv').open('w',encoding='utf8',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(['epoch','train_mse','val_mse','train_objective_per_gene'])
        out.writerows(h)
    elapsed=time.perf_counter()-t0
    m.update(seed=SEED,method=method,epochs=e,best_epoch=epoch_best,best_val=best,pretrain_seed=SEED+2000,pretrain_epochs=10,
        stop_reason='validation_plateau' if e-last>=50 else 'epoch_cap',last_major=last,steps=e*nstep,cap=epochs,patience=50,
        validation_threshold=0 if b=='zero' else .002,learning_rate=.0003,weight_decay=1e-8,optimizer='Adam fused',batch_size=128,
        version=str(torch.__version__),device=torch.cuda.get_device_name(),use_graph=stream_graph,params=sum(p.numel() for p in net.parameters()),
        seconds=elapsed,files={k:sha(dest/k) for k in ['history.csv','best.pt','prediction.npz','pre.csv','encoder.pt']},
        runner_sha=sha(__file__),upstream=expected)
    save_receipt(dest,m)
    return f'{e} epochs, best {epoch_best}, val {best:.7f}, {elapsed:.2f} s'
def main():
    global SEED
    ag=argparse.ArgumentParser()
    ag.add_argument('--eager',action='store_true')
    ag.add_argument('--seeds',nargs='+',type=int,default=[1905])
    ag.add_argument('--fold')
    args=ag.parse_args()
    q=[(seed,b,f) for seed in args.seeds for b,f in sorted(manifest) if not args.fold or f==args.fold]
    assert q
    start=time.perf_counter()
    print('START',torch.cuda.get_device_name(),len(q),flush=True)
    with torch.cuda.stream(torch.cuda.Stream()):
        for i,(SEED,b,f) in enumerate(q,1):
            result=run('scMAE',b,f,not args.eager)
            print(i,len(q),SEED,b,f,result,flush=True)
    print('FINISHED',len(q),round(time.perf_counter()-start,2),flush=True)
if __name__=='__main__':main()
