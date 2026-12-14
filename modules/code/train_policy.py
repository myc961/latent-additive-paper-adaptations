"""One-step ReMax-inspired head for a frozen LatentAdditive. No test data are read."""
from core import *
import argparse, copy, time
torch.set_num_threads(2)
torch.set_num_interop_threads(1)

def prepare(b,f,seed,source):
    t,hid=train_data(b,f)
    genes,batches=t['genes'],t['batches']
    if source=='Base':
        if seed==1905:
            path=ARCHIVE/'aux'/b/(f+'.npz')
            digest=manifest[b,f]['aux_sha']
        else:
            side=readcsv(P/'additional.csv')
            z=next(z for z in side if (int(z['seed']),z['budget'],z['fold'])==(seed,b,f))
            path=ROOT/z['relative']
            digest=z['aux_sha']
    else:
        src=run_dir(seed,'scMAE',b,f)
        receipt=receipts(src)
        assert receipt['seed']==seed and receipt['inputs']==manifest[b,f]
        path=src/'prediction.npz'
        digest=receipt['files'][path.name]
    assert sha(path)==digest,(b,f,source)
    with np.load(path,allow_pickle=False) as saved:
        assert np.array_equal(saved['genes'],genes) and np.array_equal(saved['batches'],batches)
        base=saved['base'].astype('float64')
    n=t['n_train']
    vn=t['n_val']
    seen=[j for j in (1,2,4) if j!=hid or b=='full']
    assert np.all(n[:,seen]>0) and np.all(vn[:,seen]>0)
    assert np.all(n[:,[0,3,5,6,7]]>0)
    assert (hid in seen)==(b=='full')
    mu=t['mu_train']
    ctrl=mu[:,0]
    effect=mu-ctrl[:,None,:]
    spread=np.sqrt(np.maximum(t['var_train'][:,0],0))
    assert base.shape==(len(batches),8,2000)
    def candidates(j):
        other=[k for k in seen if k!=j]
        # Only actually seen singleton partners may be subtracted.
        assert other and (b=='full' or hid not in other)
        pair=np.mean([effect[:,j|k]-effect[:,k] for k in other],axis=0)
        tri=effect[:,7]-effect[:,7^j]
        avg=effect[:,[3,5,6,7]].mean(axis=1)
        raw=base[:,j]
        actions=np.stack([raw,(raw+pair)/2,(raw+tri)/2,(raw+avg)/2],axis=-1)
        count=np.mean([n[:,j|k] for k in other],axis=0)
        features=np.stack((raw,pair,tri,avg,ctrl,spread,base[:,7]-base[:,7^j],
                           effect[:,7^j],base[:,0],np.broadcast_to(np.log1p(count)[:,None],raw.shape)),axis=-1)
        return features.reshape(-1,10),actions.reshape(-1,4)
    x,act=(np.concatenate(group) for group in zip(*(candidates(j) for j in seen)))
    query,options=candidates(hid)
    loc=x.mean(0)
    sd=x.std(0)
    sd[sd<1e-6]=1.
    x=np.clip((x-loc)/sd,-10,10)
    query=np.clip((query-loc)/sd,-10,10)
    y=np.concatenate([effect[:,j].ravel() for j in seen])
    val=np.concatenate([(t['mu_val'][:,j]-ctrl).ravel() for j in seen])
    inputs=[torch.from_numpy(np.ascontiguousarray(v,dtype=np.float32)) for v in (x,act,y,val,query,options)]
    assert all(torch.isfinite(v).all() for v in inputs)
    return inputs,dict(fold=f,budget=b,target=str(t['target']),atoms=list(map(str,t['atoms'])),
        hid=hid,seen=seen,seed=seed,nb=len(batches),source=source,aux_sha=digest,
        n_support=len(y),inputs=manifest[b,f],sources=protocol_sha),genes,batches,base[:,hid]

def selector():
    model=nn.Sequential(nn.Linear(10,24),nn.GELU(),nn.Linear(24,4))
    nn.init.zeros_(model[-1].weight)
    nn.init.zeros_(model[-1].bias)
    return model

def advantage(prob,actions,y,scale,gen):
    # ReMax: sample and greedy on the SAME context. Max probability, not oracle accuracy.
    with torch.no_grad():
        i=torch.multinomial(prob.detach(),1,generator=gen)
        j=prob.detach().argmax(1,keepdim=True)
        random_value=actions.gather(1,i).ravel()
        greedy_value=actions.gather(1,j).ravel()
        diff=((greedy_value-y).square()-(random_value-y).square())/scale**2
        bounded=diff.clamp(-5.,5.)
    logp=prob.gather(1,i).ravel().clamp_min(1e-20).log()
    return -(logp*bounded).mean(),bounded,diff,i,j

def train_head(seed,b,f,source):
    tick=time.perf_counter()
    name='ReMax' if source=='Base' else 'scMAE_ReMax'
    dest=run_dir(seed,name,b,f)
    dest.mkdir(parents=True,exist_ok=True)
    if (dest/'receipt.json').is_file():
        rc=receipts(dest)
        assert rc['runner_sha']==sha(__file__) and rc['sources']==protocol_sha
        return 'verified existing'
    (x,act,y,v,q,qa),m,genes,batches,base=prepare(b,f,seed,source)
    torch.manual_seed(seed)
    gen=torch.Generator().manual_seed(seed+1026)
    net=selector()
    opt=torch.optim.Adam(net.parameters(),lr=0.003,weight_decay=1e-6)
    scale=max(float((y-act[:,0]).square().mean().sqrt()),1e-4)
    best=major=math.inf
    log=[]
    last=best_epoch=0
    for epoch in range(1,161):
        net.train()
        objective=reward=clipped=agree=0.
        for ix in torch.randperm(len(y)).split(4096):
            logits=net(x[ix])
            prob=logits.softmax(-1)
            loss,r,raw,i,j=advantage(prob,act[ix],y[ix],scale,gen)
            opt.zero_grad(set_to_none=True)
            loss.backward()
            nn.utils.clip_grad_norm_(net.parameters(),1.)
            opt.step()
            objective+=loss.item()*len(ix)
            reward+=r.double().sum().item()
            clipped+=float((raw.abs()>5).sum())
            agree+=float((i==j).sum())
        net.eval()
        with torch.no_grad():
            p=net(x).softmax(-1)
            out=(p*act).sum(-1)
            tr=float((out-y).square().double().mean())
            vl=float((out-v).square().double().mean())
        assert math.isfinite(tr+vl+objective+reward)
        log.append(dict(epoch=epoch,train_mse=tr,val_mse=vl,policy_loss=objective/len(y),
            relative_reward=reward/len(y),clipped_fraction=clipped/len(y),greedy_agreement=agree/len(y)))
        if vl<best:
            state=copy.deepcopy(net.state_dict())
            best_epoch=epoch
            best=vl
        if vl<major*.999:
            major=vl
            last=epoch
        if epoch-last>=20:
            break
    net.load_state_dict(state)
    with torch.no_grad():
        check=float(((net(x).softmax(-1)*act).sum(-1)-v).square().double().mean())
        probs=net(q).softmax(-1)
        pred=(probs*qa).sum(-1)
    assert check==best and torch.isfinite(pred).all()
    assert torch.allclose(probs.sum(-1),torch.ones(len(q)),atol=1e-6,rtol=0)
    np.savez_compressed(dest/'prediction.npz',genes=genes,batches=batches,anchor=base,
        pred=pred.numpy().astype('float64').reshape(len(batches),2000),
        probabilities=probs.numpy().reshape(len(batches),2000,4))
    torch.save(dict(weights=state,epoch=best_epoch,scale=scale,best_val=best),dest/'best.pt')
    writecsv(dest/'history.csv',log)
    m.update(method=name,stage='selector',seed=seed,action_seed=seed+1026,source=source,clip=5.,
        scale=scale,epochs=epoch,best_epoch=best_epoch,best_val=best,patience=20,cap=160,
        stop_reason='validation_plateau' if epoch-last>=20 else 'epoch_cap',validation_threshold=.001,
        lr=.003,weight_decay=1e-6,batch_size=4096,params=sum(w.numel() for w in net.parameters()),
        files={p:sha(dest/p) for p in ('prediction.npz','history.csv','best.pt')},
        runner_sha=sha(__file__),version=str(torch.__version__),seconds=time.perf_counter()-tick)
    save_receipt(dest,m)
    return f'{epoch} epochs, best {best_epoch}, val {best:.7f}'
if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('--seeds',nargs='+',type=int,default=[1905])
    a.add_argument('--sources',nargs='+',choices=['Base','scMAE'],default=['Base','scMAE'])
    a.add_argument('--wait',action='store_true')
    args=a.parse_args()
    q=[(s,b,f,src) for s in args.seeds for src in args.sources for b,f in sorted(manifest)]
    for idx,(s,b,f,src) in enumerate(q,1):
        if args.wait and src=='scMAE':
            deadline=time.time()+900
            while not (run_dir(s,src,b,f)/'receipt.json').exists():
                if time.time()>deadline:
                    raise TimeoutError(f)
                time.sleep(1)
        print(idx,len(q),s,src,b,f,train_head(s,b,f,src),flush=True)
    print('FINISHED',len(q),flush=True)
