"""Offline scoring only. Requires completed runs. No weights are changed here."""
from pathlib import Path
from collections import defaultdict,Counter
import argparse, csv, json, io, os, hashlib, gzip
import numpy as np
P=Path(__file__).resolve().parent
OUT=Path(os.environ.get('LA_OUT',P))
REPO=Path(os.environ.get('LA_REPO',P.parent/'latent-additive-paper-adaptations'))
def read(path):
    with path.open(encoding='utf-8-sig',newline='') as file:
        return list(csv.DictReader(file))
def write(path,data):
    with path.open('w',encoding='utf8',newline='') as file:
        w=csv.DictWriter(file,fieldnames=list(data[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(data)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def index(r):return r['budget'],'panel'+r['panel']+'__'+r['dataset']+'_'+r['target']
def digest(x):return hashlib.sha256(np.ascontiguousarray(x).tobytes()).hexdigest()
MET=['ate_pearson','ate_r2','top20_pearson','top20_r2']
MODELS=['Base','scMAE','ReMax','scMAE_ReMax']
SETS=[('GSE90063','zero'),('GSE90063','full'),('GSE211862','zero'),('GSE211862','full')]
def score(y,p):
    assert y.shape==p.shape==(2000,) and np.isfinite([y,p]).all()
    top=np.argsort(np.abs(y),kind='stable')[-20:]
    def pair(t,v):
        return [float(np.corrcoef(t,v)[0,1]),float(1-np.sum((t-v)**2)/np.sum((t-np.mean(t))**2))]
    values=pair(y,p)+pair(y[top],p[top])
    assert np.isfinite(values).all()
    return dict(zip(MET,values))

def verify_record(root,s,b,f,k,ref):
    path=root/'runs'/str(s)/k/b/f
    rc=json.loads((path/'receipt.json').read_text(encoding='utf8'))
    assert rc['method']==k and rc['seed']==s and rc['budget']==b and rc['fold']==f
    assert rc['inputs']==ref
    assert rc['runner_sha']==sha(P/('train.py' if k=='scMAE' else 'train_policy.py'))
    assert rc['sources']=={n:sha(P/n) for n in ['core.py','inputs.csv']}
    for file,tag in rc['files'].items():
        assert tag==sha(path/file),path/file
    return path,rc
def build(seeds,dst):
    dst.mkdir(exist_ok=True,parents=True)
    manifests={(v['budget'],v['fold']):v for v in read(P/'inputs.csv')}
    weight={(v['budget'],v['fold']):v for v in read(P/'scoring.csv')}
    dirs={int(r['truth_row']):r for r in read(REPO/'data/directions.csv')}
    baseline={(int(r['seed']),index(r)):r for r in read(REPO/'data/targets.csv') if r['id']=='Base'}
    assert len(dirs)==len(manifests)==len(weight)==48
    records=[]
    history=[]
    stages=[]
    extra={}
    for d,b in SETS:
        with np.load(REPO/'data/vectors'/(d+'-'+b+'.npz'),allow_pickle=False) as v:
            idx=v['index']
            vals={'index':idx}
            assert len(idx)==12
            for seed in seeds:
                for k in MODELS[1:]:
                    vals[k+'--'+str(seed)]=np.empty((12,2000),dtype='float64')
                for j,direction in enumerate(idx):
                    row=dirs[direction]
                    key=index(row)
                    assert (row['dataset'],row['budget'])==(d,b)
                    y=v['truth'][j]
                    genes=v['genes'][j]
                    assert digest(y)==weight[key]['truth_sha256']
                    w=np.array(json.loads(weight[key]['test_batch_counts']),dtype='float64')
                    assert w.sum()==int(row['target_test']) and w.min()>=0
                    assert hashlib.sha256('\n'.join(map(str,genes)).encode()).hexdigest()==manifests[key]['genes_sha256']
                    anchor=v['Base--'+str(seed)][j]
                    base=score(y,anchor)
                    assert max(abs(base[m]-float(baseline[seed,key][m])) for m in MET)<1e-9
                    fields=dict(seed=seed,direction=int(direction),dataset=d,budget=b,panel=int(row['panel']),
                                target=row['target'],target_train=int(row['target_train']),
                                target_val=int(row['target_val']),target_test=int(row['target_test']))
                    def record(k,vals_m):
                        records.append(dict(model=k,**fields,**vals_m,**{'delta_'+m:vals_m[m]-base[m] for m in MET}))
                    record('Base',base)
                    for k in MODELS[1:]:
                        path,r=verify_record(OUT,seed,b,key[1],k,manifests[key])
                        with np.load(path/'prediction.npz',allow_pickle=False) as pred:
                            assert np.array_equal(pred['genes'],genes)
                            assert pred['pred'].shape==(len(w),2000)
                            raw=np.average(pred['pred'],axis=0,weights=w)
                            aerr=0.
                            if k=='scMAE':
                                assert np.array_equal(pred['pred'],pred['base'][:,r['hid']])
                                pretrained=pred['pred'].copy()
                            else:
                                assert (r['hid'] in r['seen'])==(b=='full')
                                assert np.allclose(pred['probabilities'].sum(2),1,rtol=0,atol=1.e-6)
                                if k=='ReMax':
                                    aerr=float(np.abs(np.average(pred['anchor'],axis=0,weights=w)-anchor).max())
                                    assert aerr<1.e-5
                                else:
                                    assert np.array_equal(pretrained,pred['anchor'])
                                    assert r['aux_sha']==sha(OUT/'runs'/str(seed)/'scMAE'/b/key[1]/'prediction.npz')
                            vals[k+'--'+str(seed)][j]=raw
                            record(k,score(y,raw))
                        for stage in (['pre','fit'] if k=='scMAE' else ['selector']):
                            name='pre.csv' if stage=='pre' else 'history.csv'
                            entries=read(path/name)
                            selected=10 if stage=='pre' else r['best_epoch']
                            stop='fixed_10' if stage=='pre' else r['stop_reason']
                            col='loss' if stage=='pre' else 'mse'
                            tr=[float(o['train_'+col]) for o in entries]
                            va=[float(o['val_'+col]) for o in entries]
                            assert len(entries)==(10 if stage=='pre' else r['epochs']) and np.isfinite([tr,va]).all()
                            if stage!='pre':
                                assert np.argmin(va)+1==selected and np.isclose(va[selected-1],r['best_val'],atol=1.e-10)
                            stages.append(dict(model=k,seed=seed,direction=int(direction),stage=stage,
                                epochs=len(entries),selected=selected,stop=stop,val_start=va[0],val_selected=va[selected-1],
                                val_last=va[-1],max_anchor_error=aerr,history_sha256=sha(path/name),
                                weights_sha256=sha(path/('encoder.pt' if stage=='pre' else 'best.pt')),
                                prediction_sha256=sha(path/'prediction.npz')))
                            for h,rec in enumerate(entries):
                                assert int(rec['epoch'])==h+1
                                if stage=='pre':
                                    for side in ('train','val'):
                                        assert abs(float(rec[side+'_loss'])-.7*float(rec[side+'_bce'])-.3*float(rec[side+'_weighted_mse']))<1.e-6
                                history.append(dict(model=k,seed=seed,direction=int(direction),stage=stage,epoch=h+1,train=tr[h],val=va[h],
                                    **{q:rec.get(q,'') for q in ('train_bce','val_bce','train_weighted_mse','val_weighted_mse',
                                     'train_changed_fraction','val_changed_fraction','policy_loss','relative_reward','clipped_fraction','greedy_agreement')}))
        np.savez_compressed(dst/(d+'-'+b+'.npz'),**vals)
    assert len(records)==len(seeds)*4*48 and len(stages)==len(seeds)*4*48
    write(dst/'scores.csv',records)
    write(dst/'checkpoints.csv',stages)
    buf=io.StringIO()
    writer=csv.DictWriter(buf,fieldnames=list(history[0]),lineterminator='\n')
    writer.writeheader()
    writer.writerows(history)
    (dst/'loss.csv.gz').write_bytes(gzip.compress(buf.getvalue().encode(),mtime=0))
    summary=[]
    for model in MODELS:
        for seed in seeds+(['mean'] if len(seeds)>1 else []):
            for d,b in SETS+[('all','all')]:
                rows=[r for r in records if r['model']==model and (seed=='mean' or r['seed']==seed) and
                    (d=='all' or (r['dataset'],r['budget'])==(d,b))]
                n=len(seeds) if seed=='mean' else 1
                assert len(rows)==(48 if d=='all' else 12)*n
                metrics={m:float(np.mean([r[m] for r in rows])) for m in MET+['delta_'+m for m in MET]}
                summary.append(dict(model=model,seed=seed,dataset=d,budget=b,n=len(rows),**metrics,
                    improved=sum(r['delta_ate_pearson']>0 for r in rows)))
    write(dst/'summary.csv',summary)
    for r in summary:
        if r['dataset']=='all' and r['seed']==('mean' if len(seeds)>1 else seeds[0]):
            print(r['model'],r['seed'],[round(t['ate_pearson'],6) for t in summary if t['model']==r['model'] and t['seed']==r['seed']],round(r['delta_ate_pearson'],6),r['improved'])
    print('audited',len(records),'scores',len(history),'epochs',Counter(a['stop'] for a in stages),
          'max anchor difference',max(r['max_anchor_error'] for r in stages))
if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('--seeds',type=int,nargs='+',default=[1905])
    cli.add_argument('--destination',type=Path,default=OUT/'report')
    args=cli.parse_args()
    assert len(set(args.seeds))==len(args.seeds)
    build(args.seeds,args.destination)
