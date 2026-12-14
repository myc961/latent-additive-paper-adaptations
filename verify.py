"""Offline audit of archived effects, summaries, and training histories. No fitting."""
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
import csv
import gzip
import math
import numpy as np

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'data'
LOG = ROOT / 'learning-curves'
METRICS = ['ate_pearson', 'ate_r2', 'top20_pearson', 'top20_r2']
CONDS = [(d, b) for d in ['GSE90063', 'GSE211862'] for b in ['zero', 'full']]


def read(path):
    with path.open(encoding='utf-8-sig', newline='') as fp:
        return list(csv.DictReader(fp))


def require(v, note):
    if not v:
        raise ValueError(note)


def match(got, expected, note):
    if expected is None:
        require(got == '', note)
    else:
        require(math.isfinite(float(got)) and abs(float(got)-expected) < 1.e-8, note)


def scores(y, p):
    require(y.shape == p.shape == (2000,) and np.isfinite([y, p]).all(), 'Invalid input')
    def pair(a, b):
        u = a-a.mean()
        v = b-b.mean()
        yy, pp = u @ u, v @ v
        r = (u @ v) / np.sqrt(yy*pp) if min(yy, pp) > 1.e-20 else None
        r2 = 1.0 - ((a-b) @ (a-b))/yy if yy > 1.e-20 else None
        return r, r2
    top = np.argsort(np.abs(y), kind='stable')[-20:]
    return pair(y, p) + pair(y[top], p[top])


def fold(r):
    return r['dataset'], r['budget'], int(r['panel']), r['target']


def name(k, s):
    return k.replace('s/', 'early-').replace(':', '_') + '--' + str(s)


def load_inputs():
    dirs = {fold(r): int(r['truth_row']) for r in read(DATA/'directions.csv')}
    require(len(dirs) == 48 and set(dirs.values()) == set(range(48)), 'direction index')
    frozen = {fold(r): r for r in read(ROOT/'protocol'/'folds.csv')}
    for r in read(DATA/'directions.csv'):
        require(all(r[c] == frozen[fold(r)][c] for c in r if c != 'truth_row'), 'split mismatch')
    config = {r['id']: r for r in read(DATA/'configurations.csv')}
    require(Counter(r['role'] for r in config.values()) ==
            dict(backbone=1, single=9, pair=4, control=16, supplement=3), 'configurations')
    seeds = {k: list(map(int, r['seeds'].split())) for k, r in config.items()}
    records = {}
    for f in ('targets', 'baselines'):
        for r in read(DATA/(f+'.csv')):
            key = r['id'], int(r.get('seed', 0)), dirs[fold(r)]
            require(key not in records, key)
            records[key] = r
    expected = {(k, s, i) for k in config for s in seeds[k] for i in dirs.values()}
    baselines = ['TrainMean', 'TripleMinusPair', 'PartnerSubtraction', 'TripleCorrection', 'Zero']
    bl = {(k, 0, i) for (_, b, _, _), i in dirs.items()
          for k in baselines + (['ObservedFullMean'] if b == 'full' else [])}
    require(len(expected) == 5040 and len(bl) == 264 and set(records) == expected | bl, 'coverage')
    verified = {}
    for d, b in CONDS:
        subset = {i: frozen[f] for f, i in dirs.items() if f[:2] == (d, b)}
        with np.load(DATA/'vectors'/f'{d}-{b}.npz', allow_pickle=False) as z:
            ids = z['index'].tolist()
            require(len(ids) == 12 and set(ids) == set(subset), 'indices')
            truth, genes = z['truth'], z['genes']
            for j, i in enumerate(ids):
                ge = '\n'.join(map(str, genes[j])).encode()
                require(sha256(ge).hexdigest() == subset[i]['genes_sha256'], (i, 'genes'))
                require(sha256(truth[j].tobytes()).hexdigest() == subset[i]['truth_sha256'], (i, 'truth'))
            pairs = {(k, s) for k, s, i in records if i in subset}
            require(set(z.files) == {'genes', 'truth', 'index'} | {name(k, s) for k, s in pairs}, 'arrays')
            for k, s in pairs:
                preds = z[name(k, s)]
                require(preds.shape == (12, 2000), (k, s, 'prediction size'))
                for j, i in enumerate(ids):
                    key = k, s, i
                    result = scores(truth[j].astype(float), preds[j].astype(float))
                    for m, x in zip(METRICS, result):
                        match(records[key][m], x, (key, m))
                    verified[key] = result
    require(set(verified) == set(records), 'unchecked rows')
    print('Checked 48 folds, 5040 model and 264 baseline rows against gene effects.')
    seen = set()
    avg = [*CONDS, ('all', 'all')]
    for r in read(DATA/'summary.csv'):
        k, scope = r['id'], r['scope']
        group = r['dataset'], r['budget']
        key = (k, scope, group)
        require(key not in seen, key)
        seen.add(key)
        chosen = seeds[k] if scope == 'available' else [1905]
        require(int(r['seeds']) == len(chosen), key)
        ix = [i for f, i in dirs.items() if f[:2] == group or group == ('all', 'all')]
        def mean(variant):
            return np.mean([verified[variant, s, i] for s in chosen for i in ix], axis=0)
        result, base = mean(k), mean('Base')[0]
        for m, x in zip(METRICS, result):
            match(r[m], x, (key, m))
        match(r['reference_ate_pearson'], base, key)
        match(r['delta_ate_pearson'], result[0]-base, key)
    require(seen == {(k, scope, g) for k, r in config.items() for scope in ('available','common')
                     if scope == 'available' or r['role'] != 'control' for g in avg}, 'summary coverage')
    print('Checked all 250 summaries including matched-seed differences.')
    return dirs, expected


def audit_logs(dirs, expected):
    def key(r):
        return r['id'], int(r['seed']), int(r['direction']), r['stage']
    stages = read(LOG/'checkpoints.csv')
    cp = {key(r): r for r in stages}
    require(len(cp) == len(stages) == 5088, 'checkpoint keys')
    require({z[:3] for z in cp} == expected, 'checkpoint coverage')
    traces = defaultdict(list)
    for d, b in CONDS:
        ix = {i for f, i in dirs.items() if f[:2] == (d, b)}
        with gzip.open(LOG/f'{d}-{b}.csv.gz', 'rt', encoding='utf8', newline='') as fp:
            for r in csv.DictReader(fp):
                t = key(r)
                require(t in cp and t[2] in ix and int(r['epoch']) == len(traces[t])+1, t)
                if t[0] in ('s/Policy', 's/Router'):
                    require(r['objective'] != '', t)
                require(all(math.isfinite(float(r[c])) for c in ('train_mse','val_mse')), t)
                require(not r['objective'] or math.isfinite(float(r['objective'])), t)
                traces[t].append(float(r['val_mse']))
    picked = improved = n = 0
    for t, r in cp.items():
        v = traces.get(t, [])
        n += len(v)
        require(len(v) == int(r['epochs']), t)
        if t[-1] in ('fixed', 'calibration'):
            require(not v and not r['selected'], t)
            continue
        j = int(r['selected'])-1
        require(0 <= j < len(v), t)
        for field, val in zip(('val_start', 'val_selected', 'val_last'), (v[0], v[j], v[-1])):
            match(r[field], val, t)
        if t[-1] == 'pre':
            require(t[0] == 's/Mask' and j == 9 and len(v) == 10, t)
        else:
            require(t[-1] in ('head', 'fit') and math.isclose(v[j], min(v), abs_tol=1.e-10, rel_tol=1.e-9), t)
            picked += 1
            improved += int(v[j] < v[0])
    require((n, picked, improved) == (284931, 4368, 3880), 'training history totals')
    print('Checked 284931 logged epochs, 4368 validation selections and 48 pretraining phases.')


if __name__ == '__main__':
    audit_logs(*load_inputs())
    print('OK')
