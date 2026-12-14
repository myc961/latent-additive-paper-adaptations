from pathlib import Path
import csv, hashlib, json, re, io
P=Path(__file__).resolve().parent
ROOT=P.parent
A=ROOT/'LatentAdditive_十模块消融_20261212'
GH=ROOT/'latent-additive-paper-adaptations'
def read(p):return list(csv.DictReader(io.StringIO(p.read_text(encoding='utf-8-sig'))))
def save(n,rows):
 with (P/n).open('w',encoding='utf-8',newline='') as fp:
  w=csv.DictWriter(fp,fieldnames=list(rows[0]),lineterminator='\n')
  w.writeheader();w.writerows(rows)
def sha(k):return hashlib.sha256(k.read_bytes()).hexdigest()
key=lambda r:(r['budget'],'panel'+r['panel']+'__'+r['dataset']+'_'+r['target'])
table={key(r):r for r in read(GH/'protocol/folds.csv')}
old={(r['budget'],r['fold']):r for r in read(A/'aux.csv')}
assert len(old)==len(table)==48 and set(table)==set(old)
rows=[];score=[]
for b,path in [('zero',ROOT/'zero10_20261208'),('full',ROOT/'full701515_20261210')]:
 for i in json.loads((path/'fold_audit.json').read_text()):
  f=i['fold']; r=table[b,f]; a=old[b,f]
  assert all(str(i[k])==r[k] for k in ['target_train','target_val','target_test','dataset','target','atoms'])
  assert sum(i['test_batch_counts'])==int(r['target_test'])
  assert sha(A/'aux'/b/(f+'.npz'))==a['aux_sha']
  assert sha(path/'data'/f/'train.npz')==a['train_sha']
  assert sha(path/'data'/f/'cells.npz')==a['cells_sha']
  rows.append(dict(budget=b,fold=f,**{k:r[k] for k in ['target','atoms','target_train','target_val','genes_sha256']},**{k:a[k] for k in ['train_sha','cells_sha','aux_sha','weight_sha']}))
  score.append(dict(budget=b,fold=f,test_batch_counts=json.dumps(i['test_batch_counts']),target_test=r['target_test'],truth_sha256=r['truth_sha256']))
assert len(rows)==48
save('inputs.csv',rows);save('scoring.csv',score)
print('Inputs: 48 sets of frozen folds, genes, cells, base predictions. Test metadata in separate scoring file.')
