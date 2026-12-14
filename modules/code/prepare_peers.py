from core import *
q=ROOT/'LatentAdditive_CHAT群体损失_三种子_20261212'
rows=[]
for seed in [1906,1907,42,314,2718]:
    base=q if seed in (1906,1907) else q/'more_seeds'
    worst=0.0
    for (b,f),ref in manifest.items():
        path=base/'aux'/str(seed)/'Base'/b/(f+'.npz')
        rpath=base/'runs'/str(seed)/'Base'/b/f
        r=json.loads((rpath/'receipt.json').read_text(encoding='utf8'))
        assert int(r['seed'])==seed and r['method']=='Base'
        assert (ref['train_sha'],ref['cells_sha'])==(r['train_sha'],r['cells_sha'])
        assert r['files']['prediction.npz']==sha(rpath/'prediction.npz')
        t,hid=train_data(b,f)
        with np.load(path) as v,np.load(rpath/'prediction.npz') as orig:
            assert np.array_equal(v['genes'],t['genes']) and np.array_equal(v['batches'],t['batches'])
            err=np.max(np.abs(v['base'][:,hid]-orig['pred']))
            worst=max(worst,float(err))
            assert err<1e-5,(seed,b,f,err)
        rows.append(dict(seed=seed,budget=b,fold=f,relative=path.relative_to(ROOT).as_posix(),aux_sha=sha(path)))
    print('Base checkpoints verified',seed,worst,flush=True)
writecsv(P/'additional.csv',rows)
