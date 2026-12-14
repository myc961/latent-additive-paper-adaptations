"""Training-side components for the LatentAdditive + scMAE / ReMax experiment."""
from pathlib import Path
import os, sys, hashlib, csv, json, math, ast, logging, __future__
from abc import abstractmethod
import numpy as np
import torch
from torch import nn
from torch.nn import functional as F

P = Path(__file__).resolve().parent
ROOT = Path(os.environ.get('LA_ROOT', P.parent))
OUT = Path(os.environ.get('LA_OUT', P))
DA = {b:Path(os.environ.get('LA_'+b.upper(), ROOT/d)) for b,d in
      [('zero','zero10_20261208'),('full','full701515_20261210')]}
SRC = Path(os.environ.get('LA_CORE',ROOT/'83篇方法_双数据集隐藏单靶_20261201'/'official'/'PerturBench'/'src'/'perturbench'/'modelcore'))
ARCHIVE = Path(os.environ.get('LA_ARCHIVE', ROOT/'LatentAdditive_十模块消融_20261212'))
def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def array_digest(arr):
    return hashlib.sha256(np.ascontiguousarray(arr).tobytes()).hexdigest()
def readcsv(p):
    with Path(p).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))
def writecsv(p, rows):
    assert rows
    with Path(p).open('w',encoding='utf8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
def save_receipt(folder,m):
    tmp=folder/'receipt.tmp'
    tmp.write_text(json.dumps(m,indent=2,allow_nan=False),encoding='utf8')
    tmp.replace(folder/'receipt.json')
def receipts(folder):
    m=json.loads((folder/'receipt.json').read_text(encoding='utf8'))
    for n,h in m['files'].items():
        assert sha(folder/n)==h,(n,folder)
    return m
def run_dir(seed,method,b,fold):
    return OUT/'runs'/str(seed)/method/b/fold

manifest={(r['budget'],r['fold']):r for r in readcsv(P/'inputs.csv')}
assert len(manifest)==48
protocol_sha={k:sha(P/k) for k in ('core.py','inputs.csv')}
def train_data(b,f):
    a=DA[b]/'data'/f
    record=manifest[b,f]
    assert sha(a/'train.npz')==record['train_sha']
    with np.load(a/'train.npz',allow_pickle=False) as z:
        t={k:z[k] for k in ('genes','batches','target','atoms','n_train','n_val','mu_train','mu_val','var_train')}
    hid=1<<list(t['atoms']).index(str(t['target']))
    assert str(t['target'])==record['target'] and '+'.join(t['atoms'])==record['atoms']
    assert len(t['genes'])==2000 and len(t['atoms'])==3
    assert hashlib.sha256('\n'.join(t['genes'].astype(str)).encode()).hexdigest()==record['genes_sha256']
    for s in ('train','val'):
        assert int(t['n_'+s][:,hid].sum())==int(record['target_'+s])
        assert (t['n_'+s][:,hid].sum()==0)==(b=='zero')
    return t,hid

def load(b,f):
    t,hid=train_data(b,f)
    path=DA[b]/'data'/f/'cells.npz'
    assert sha(path)==manifest[b,f]['cells_sha']
    nb=len(t['batches'])
    rows=[]
    with np.load(path,allow_pickle=False) as z:
        assert set(z.files)=={p+'_'+s for p in ('X','code','batch') for s in ('train','val')}
        for s in ('train','val'):
            x=z['X_'+s].astype('f')
            c=z['code_'+s].astype('int64')
            batch=z['batch_'+s].astype('int64')
            assert np.isfinite(x).all() and x.shape==(len(c),2000)
            assert np.array_equal(np.bincount(batch*8+c,minlength=8*nb).reshape(nb,8),t['n_'+s])
            assert (c==hid).any()==(b=='full')
            d=((c[:,None]&[1,2,4])!=0).astype('f')
            rows.append((x,c,batch,d,np.eye(nb,dtype='f')[batch],np.eye(8,dtype='f')[c]))
    ctrls=[np.flatnonzero((rows[0][1]==0)&(rows[0][2]==i)) for i in range(nb)]
    assert min(map(len,ctrls))>0
    m=dict(fold=f,budget=b,target=str(t['target']),atoms=list(map(str,t['atoms'])),hid=hid,nb=nb,
           n_train=len(rows[0][0]),n_val=len(rows[1][0]),target_train=int(t['n_train'][:,hid].sum()),
           target_val=int(t['n_val'][:,hid].sum()),inputs=manifest[b,f],sources=protocol_sha)
    return rows,ctrls,m,t['batches'],t['genes']

# Load only the previously validated PerturBench classes, pinning their exact source.
# Lightweight base replaces the Lightning bookkeeping used by other upstream training tasks.
class Context(nn.Module):
    COUNT_DISTRIBUTIONS=()
    def __init__(self,n_genes,n_perts,context,**kwargs):
        super().__init__()
        self.n_input_features=self.n_output_features=n_genes
        self.n_input_perturbation_features=n_perts
        self.n_total_covariates=context['batch_count']
        self.embedding_decoder=None
    def save_hyperparameters(self): pass
    def log(self,*args,**kwargs): pass
expected={'nn/mlp.py':'49b3c434c850a6d596077852b2e0054a414691936cf896cd1b5a54631dac85ea',
          'nn/decoders.py':'5a195ee38b35a510b9e0fa5b3a52935c3648761e538297120a5804b1d8b21c80',
          'models/latent_additive.py':'340c97cec49604acbc7be63578e84bc986f5ffd7bd27b5e76f38728cf04ac310'}
def original(nb):
    ns=dict(torch=torch,nn=nn,F=F,abstractmethod=abstractmethod,PerturbationModel=Context,log=logging.getLogger(__name__))
    for file,names in zip(expected,[['MLP'],['Decoder','DeepIsotropicGaussian'],['LatentAdditive']]):
        src=SRC/file
        if sha(src)!=expected[file]:
            raise ValueError('PerturBench source mismatch: '+file)
        tree=ast.parse(src.read_text(encoding='utf-8-sig'))
        body=[node for node in tree.body if isinstance(node,ast.ClassDef) and node.name in names]
        assert len(body)==len(names)
        exec(compile(ast.Module(body=body,type_ignores=[]),str(src),'exec',flags=__future__.annotations.compiler_flag),ns)
    return ns['LatentAdditive'](n_genes=2000,n_perts=3,transform=None,context={'batch_count':nb},
        evaluation=None,n_layers=2,encoder_width=128,decoder_width=128,latent_dim=32,softplus_output=False,
        inject_covariates_encoder=True,inject_covariates_decoder=True,dropout=.1)

class Backbone(nn.Module):
    def __init__(self,nb):
        super().__init__()
        self.net=original(nb)
    def forward(self,x,dose,bc):
        z=self.net.gene_encoder(torch.cat([x,bc],1))+self.net.pert_encoder(dose)
        return self.net.decoder(torch.cat([z,bc],1),library_size=None)

class Denoiser(nn.Module):
    """scMAE-inspired pretext head. Both output layers are discarded before fine-tuning."""
    def __init__(self,encoder):
        super().__init__()
        self.encoder=encoder
        self.locate=nn.Linear(32,2000)
        self.restore=nn.Linear(2032,2000)
    def forward(self,corrupted,bc):
        latent=self.encoder(torch.cat((corrupted,bc),dim=1))
        logits=self.locate(latent)
        return logits,self.restore(torch.cat((latent,logits),dim=1))
def corrupt(clean, donor, gen):
    # The reference code defines a positive mask by an actual change of value.
    choose=torch.rand(clean.shape,device=clean.device,generator=gen)<0.4
    noisy=torch.where(choose,donor,clean)
    return noisy,(noisy!=clean).to(clean.dtype)
def objective(model,clean,bc,noisy,mask):
    logit,estimate=model(noisy,bc)
    binary=F.binary_cross_entropy_with_logits(logit,mask)
    weighted_mse=((.25+.50*mask)*(estimate-clean).square()).mean()
    return torch.stack([.7*binary+.3*weighted_mse,binary,weighted_mse,mask.mean()])
def permute_batch(batch,rng):
    ind=np.arange(len(batch))
    for i in np.unique(batch):
        pos=np.flatnonzero(batch==i)
        ind[pos]=rng.permutation(pos)
    assert np.array_equal(batch,batch[ind])
    return ind

@torch.no_grad()
def all_conditions(net,rows,ctrls):
    net.eval()
    nb=len(ctrls)
    result=np.empty((nb,8,2000),np.float64)
    dosage=torch.tensor([[(m>>a)&1 for a in range(3)] for m in range(8)],device='cuda',dtype=torch.float32)
    for i,ix in enumerate(ctrls):
        x=rows[0][0][ix]
        ctrl=torch.as_tensor(x,device='cuda')
        bc=torch.zeros(len(ix),nb,device='cuda')
        bc[:,i]=1
        for j in range(8):
            out=[]
            for off in range(0,len(ix),256):
                xx=ctrl[off:off+256]
                dd=dosage[j].expand(len(xx),3).contiguous()
                out.append(net(xx,dd,bc[off:off+256]).cpu().numpy())
            result[i,j]=np.concatenate(out).mean(0,dtype='float64')-x.mean(0,dtype='float64')
    assert np.isfinite(result).all()
    return result
def tensor(a):
    return torch.as_tensor(a,device='cuda')
