"""Verify released predictions and plots without a GPU, raw cell matrices or network access."""
from pathlib import Path
from collections import defaultdict, Counter
from contextlib import nullcontext
import os
import csv, gzip, hashlib, json, re, sys, math
import numpy as np
if not __debug__:
    raise RuntimeError("Run without -O to enable the consistency checks")
HERE=Path(__file__).resolve().parent
REPO=HERE.parent
R=HERE/'results'
SEEDS=['1905','1906','1907','42','314','2718']
MODELS=['Base','scMAE','ReMax','scMAE_ReMax']
CONTEXTS=[(d,b) for d in ('GSE90063','GSE211862') for b in ('zero','full')]
MET=['ate_pearson','ate_r2','top20_pearson','top20_r2']
def read(p):
    with (gzip.open(p,'rt',encoding='utf-8-sig') if p.suffix=='.gz' else p.open(encoding='utf-8-sig')) as f:
        yield from csv.DictReader(f)
def table(p,cols,expected):
    data=list(read(p))
    idx={tuple(r[k] for k in cols):r for r in data}
    assert len(data)==len(idx)==expected,p
    return idx
def close(a,b,tol=1.e-8):
    assert math.isfinite(float(a)) and abs(float(a)-float(b))<=tol,(a,b)
def pair(y,x):
    yt=y-y.mean()
    xt=x-x.mean()
    return (float(yt@xt/np.sqrt((yt@yt)*(xt@xt))),float(1-((x-y)@(x-y))/(yt@yt)))
def check():
    local=Path(os.environ['LA_LOCAL_EFFECTS']) if os.environ.get('LA_LOCAL_EFFECTS') else None
    print('With local prediction files' if local else 'Public checks of aggregate results, original reference, training logs and figures')
    manifest=HERE/'SHA256SUMS'
    if manifest.exists():
        for line in manifest.read_text(encoding='utf8').splitlines():
            h,n=line.split('  ',1)
            p=HERE/n
            assert hashlib.sha256(p.read_bytes()).hexdigest()==h,n
    key=['dataset','budget','panel','target']
    dr=table(REPO/'data/directions.csv',['truth_row'],48)
    fold=table(REPO/'protocol/folds.csv',key,48)
    inputs=table(HERE/'code/inputs.csv',['budget','fold'],48)
    batch=table(HERE/'code/scoring.csv',['budget','fold'],48)
    score=table(R/'scores.csv',['model','seed','direction'],1152)
    summary=table(R/'summary.csv',['model','seed','dataset','budget'],140)
    out=defaultdict(list)
    checked=set()
    for d,b in CONTEXTS:
        name=d+'-'+b+'.npz'
        with np.load(REPO/'data/vectors'/name,allow_pickle=False) as source, (np.load(local/name,allow_pickle=False) if local else nullcontext()) as mod:
            if local:
                assert np.array_equal(source['index'],mod['index'])
                assert len(set(mod['index']))==12 and len(mod.files)==19
            for j,ix in enumerate(source['index']):
                direct=str(ix)
                assert direct not in checked
                checked.add(direct)
                info=dr[direct,]
                assert (d,b)==(info['dataset'],info['budget'])
                row=fold[tuple(info[k] for k in key)]
                tag=(b,'panel'+info['panel']+'__'+d+'_'+info['target'])
                y=source['truth'][j]
                assert np.isfinite(y).all() and y.shape==(2000,)
                assert hashlib.sha256(y.tobytes()).hexdigest()==row['truth_sha256']==batch[tag]['truth_sha256']
                assert hashlib.sha256('\n'.join(map(str,source['genes'][j])).encode()).hexdigest()==row['genes_sha256']==inputs[tag]['genes_sha256']
                assert sum(json.loads(batch[tag]['test_batch_counts']))==int(info['target_test'])
                for field in ('target_train','target_val'):
                    assert inputs[tag][field]==info[field] and (int(info[field])==0)==(b=='zero')
                top=np.argsort(abs(y),kind='stable')[-20:]
                for s in SEEDS:
                    for k in MODELS:
                        if k=='Base' or local:
                            x=(source if k=='Base' else mod)[k+'--'+s][j]
                            assert x.shape==(2000,) and np.isfinite(x).all()
                            values=np.array(pair(y,x)+pair(y[top],x[top]))
                        else:
                            values=np.array([float(score[k,s,direct][col]) for col in MET])
                        if k=='Base':anchor=values
                        v=np.r_[values,values-anchor]
                        result=score[k,s,direct]
                        for field in key+['target_train','target_val','target_test']:assert info[field]==result[field]==row[field]
                        for m,val in zip(MET+['delta_'+w for w in MET],v):close(result[m],val)
                        for context in [(d,b),('all','all')]:
                            for seed in (s,'mean'):out[(k,seed)+context].append(v)
    assert len(checked)==48 and set(out)==set(summary)
    for k,values in out.items():
        row=summary[k]
        assert len(values)==int(row['n']) and int(row['improved'])==sum(a[4]>0 for a in values)
        for m,val in zip(MET+['delta_'+w for w in MET],np.mean(values,axis=0)):close(row[m],val)
    print('PASS  48 directions, 1152 score rows, 140 summary rows. Tolerance 1e-8.')
    for model in MODELS:
        r=summary[model,'mean','all','all']
        print('%-14s  %.6f  (%+.6f)'%(model,float(r['ate_pearson']),float(r['delta_ate_pearson'])))
    fields=['model','seed','direction','stage']
    checkpoints=table(R/'checkpoints.csv',fields,1152)
    hist=defaultdict(list)
    for r in read(R/'loss.csv.gz'):
        k=tuple(r[c] for c in fields)
        assert int(r['epoch'])==len(hist[k])+1
        for side in ('train','val'):
            assert math.isfinite(float(r[side]))
            if r['stage']=='pre':
                close(r[side],.7*float(r[side+'_bce'])+.3*float(r[side+'_weighted_mse']),1.e-6)
        if k[-1]=='selector':
            assert math.isfinite(float(r['policy_loss'])) and abs(float(r['relative_reward']))<=5.000001
            assert all(0<=float(r[t])<=1 for t in ('greedy_agreement','clipped_fraction'))
        hist[k].append(float(r['val']))
    assert set(hist)==set(checkpoints)
    stops=Counter()
    for k,v in hist.items():
        c=checkpoints[k]
        pick=int(c['selected'])
        assert int(c['epochs'])==len(v) and 0<=float(c['max_anchor_error'])<1.e-5
        for what,z in zip(['start','selected','last'],[v[0],v[pick-1],v[-1]]):close(c['val_'+what],z)
        if k[3]=='pre':
            assert k[0]=='scMAE' and pick==len(v)==10 and c['stop']=='fixed_10'
        else:
            assert pick==np.argmin(v)+1
            b=dr[k[2],]['budget']
            policy=k[3]=='selector'
            patience=20 if policy else 50
            cap=160 if policy else (500 if b=='full' else 2500)
            frac=.999 if policy else (.998 if b=='full' else 1.)
            major=math.inf
            last=0
            for i,m in enumerate(v,1):
                if m<major*frac:major=m;last=i
                if i-last>=patience:break
            assert i==len(v)<=cap
            assert (c['stop']=='validation_plateau' and i-last>=patience) or (i==cap and c['stop']=='epoch_cap')
        stops[c['stop']]+=1
    print('PASS  %d epochs. Stop reasons:'%sum(map(len,hist.values())),dict(stops))
    expected={'paired.png'}
    for d,b in CONTEXTS:
        for panel in range(1,5):
            stem=f'{d}-{b}-p{panel}-'
            expected.add(stem+'effects-s1905.png')
            for seed in SEEDS:
                for tag in ('loss','policy'):expected.add(stem+tag+'-s'+seed+'.png')
    for name in expected:assert (HERE/'plots'/name).read_bytes()[:8]==b'\x89PNG\r\n\x1a\n',name
    print('PASS  %d figures present. Checks do not retrain or infer generalizability.'%len(expected))
if __name__=='__main__':check()
