"""Recreate the published comparisons using only this repository. No model fitting."""
from pathlib import Path
import argparse
import csv
import gzip
import math
from collections import defaultdict
import numpy as np
import matplotlib as mpl
mpl.use('Agg')
from matplotlib.figure import Figure
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib import colors
from matplotlib.ticker import MaxNLocator, FuncFormatter
from matplotlib.lines import Line2D

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'data'
CURVES = ROOT / 'learning-curves'
GALLERY = ROOT / 'gallery'
INK = '#123446'
SUB = '#425e6d'
TEAL = '#00695e'
RUST = '#ad431c'
RULE = '#d0dfe2'
BASE = 'Base'
GROUPS = {
    'strategies': ['Base','s/Uniform','s/Router','s/Policy','s/Mask'],
    'input': ['Base','s/Mask','s/PMAE','s/Scale','s/Retrieval'],
    'graph': ['INR','CHAT-GNN','s/TaylorNet','s/Polynormer','s/GateSet'],
    'pairs': ['CHAT-GNN_INR','s/TaylorNet_INR','s/Polynormer_INR','s/PMAE_INR'],
    'edges': ['CHAT-GNN','CHAT-GNN_Weighted','CHAT-GNN_Rewired','CHAT-GNN_Self'],
    'edges-inr': ['CHAT-GNN_INR','CHAT-GNN_Weighted_INR','CHAT-GNN_Rewired_INR','CHAT-GNN_Self_INR'],
    'correction': ['INR','s/NoContrast','s/NoGene','Bias:CHAT-GNN','ScaledBias:CHAT-GNN'],
    'activation': ['CHAT-GNN_INR','CHAT-GNN_SiLU','CHAT-GNN_SiLU_NoContrast','CHAT-GNN_INR_NoContrast','CHAT-GNN_INR_NoGene'],
    'identity': ['CHAT-GNN_INR','CHAT-GNN_Perm1','CHAT-GNN_Perm2'],
    'bias': ['CHAT-GNN','Bias:CHAT-GNN','ScaledBias:CHAT-GNN'],
    'repeat': ['Base','INR','CHAT-GNN','CHAT-GNN_INR'],
}
SIX = [42,314,1905,1906,1907,2718]
GROUP_SEEDS = {label:[1905] for label in GROUPS}
for label in ['repeat','edges','edges-inr','bias']:
    GROUP_SEEDS[label] = SIX
for label in ['activation','identity']:
    GROUP_SEEDS[label] = [1905,1906,1907]
SHORT = {
    'Base':'LatentAdditive', 'INR':'TabINR / INR','s/Mask':'ReMasker / Mask',
    's/GateSet':'Set Transformer','s/Scale':'RealMLP / Scale','s/Retrieval':'TabR / Retrieval',
    'CHAT-GNN_INR':'CHAT-GNN + INR','s/TaylorNet_INR':'TaylorNet + INR',
    's/PMAE_INR':'PMAE + INR','s/Polynormer_INR':'Polynormer + INR',
    'CHAT-GNN_Weighted_INR':'Weighted + INR','CHAT-GNN_Rewired_INR':'Rewired + INR',
    'CHAT-GNN_Self_INR':'Self + INR','CHAT-GNN_SiLU_NoContrast':'SiLU - contrast',
    'CHAT-GNN_INR_NoContrast':'INR - contrast','CHAT-GNN_INR_NoGene':'INR - gene ID',
    'CHAT-GNN_SiLU':'CHAT-GNN + SiLU','ScaledBias:CHAT-GNN':'Scaled bias / CHAT',
    'Bias:CHAT-GNN':'Bias / CHAT','s/NoContrast':'INR - contrast','s/NoGene':'INR - gene ID'
}
SETTINGS = [(ds, b) for ds in ('GSE90063','GSE211862') for b in ('zero','full')]
PHASE = {'fit':'Model fit','head':'Head fit','pre':'Denoising'}
STYLE = {'font.family':'DejaVu Sans','axes.labelcolor':INK,'xtick.color':SUB,'ytick.color':SUB,
         'text.color':INK,'axes.edgecolor':'#9bb0b9','axes.linewidth':0.75,
         'axes.spines.right':False,'axes.spines.top':False,'axes.unicode_minus':True,
         'xtick.labelsize':9,'ytick.labelsize':9,'axes.labelsize':10,'savefig.facecolor':'white'}

def read(f):
    with f.open(encoding='utf-8-sig', newline='') as h:
        return list(csv.DictReader(h))

def canvas(w, h):
    fig = Figure(figsize=(w,h),facecolor='white')
    FigureCanvasAgg(fig)
    return fig

def write(fig,path,dpi=128):
    path.parent.mkdir(exist_ok=True,parents=True)
    fig.savefig(path,format='png',dpi=dpi,facecolor='white',transparent=False,
                metadata={'Software':'Matplotlib','Description':'LatentAdditive: archived predictions and validation histories'})
    fig.clear()

def vec_key(k,s):
    return k.replace('s/','early-').replace(':','_')+'--'+str(s)

def change_chart():
    singles={r['id']:r for r in read(DATA/'configurations.csv') if r['role']=='single'}
    rows={k:{} for k in singles}
    for r in read(DATA/'summary.csv'):
        if r['scope']=='common' and r['id'] in singles:
            rows[r['id']][r['dataset'],r['budget']]=float(r['delta_ate_pearson'])
    settings=SETTINGS+[('all','all')]
    ordered=sorted(singles,key=lambda k:-rows[k]['all','all'])
    z=np.array([[rows[k][t] for t in settings] for k in ordered])
    fig=canvas(11.8,6.95)
    fig.text(.035,.93,'Which changes helped single-target recovery?',size=20,weight='bold')
    fig.text(.035,.879,'Change in ATE-Pearson relative to LatentAdditive at seed 1905. Higher is better.',size=12,color=SUB)
    ax=fig.add_axes([.257,.13,.707,.628])
    ax.set(xlim=(-.5,4.5),ylim=(8.5,-.5))
    ax.axis('off')
    for i,(k,v) in enumerate(zip(ordered,z)):
        label=singles[k]['sources'].split(' ',1)[1]
        ax.text(-.63,i,label,ha='right',va='center',weight='bold',size=12)
        for j,x in enumerate(v):
            tinted = np.array(colors.to_rgb(TEAL if x>=0 else RUST))
            shade=1-(1-tinted)*(.06+.94*abs(x)/.05)
            if abs(x)>.05: raise ValueError('Expand the symmetric color range')
            ax.add_patch(mpl.patches.Rectangle((j-.49,i-.47),.98,.94,color=shade,linewidth=0))
            ax.text(j,i,f'{x:+.4f}'.replace('-','−'),va='center',ha='center',size=12,
                    weight='bold' if j==4 else 'normal',color=INK if np.mean(shade)>.6 else 'white')
    for x,t in [(.5,'GSE90063'),(2.5,'GSE211862'),(4,'Mean')]:
        ax.text(x,-1.17,t,ha='center',va='center',weight='bold',size=13,clip_on=False)
    for x,t in enumerate(['Zero','Full','Zero','Full','All four']):
        ax.text(x,-.78,t,ha='center',va='center',size=11,color=SUB,clip_on=False)
    for x in (1.5,3.5):
        ax.plot([x,x],[-1.36,8.5],color='white',lw=5,clip_on=False)
    fig.text(.035,.055,'Each setting averages 12 recovery directions across four triplets. The right column gives each setting equal weight.',size=10.7,color=SUB)
    write(fig,ROOT/'results/change.png',160)

def fmt(x,_pos):
    if abs(x)<1e-13:return '0'
    return f'{x:.2g}'.replace('-','−').replace('e−0','e−').replace('e+0','e+')

def curve(ax,k,ix,sd,stage,cp,hist,objective=False):
    if stage in ('fixed','calibration'):
        ax.axis('off')
        a={'s/Uniform':'Fixed weights','s/Retrieval':'Fixed retrieval'}.get(k,'Bias calibration')
        ax.text(.5,.63,a,ha='center',va='center',transform=ax.transAxes,size=11,weight='bold')
        ax.text(.5,.27,'No additional epochs',ha='center',va='center',transform=ax.transAxes,color=SUB,size=10)
        return
    key=k,sd,ix,stage
    vals=np.array(hist[key],dtype=float)
    rec=cp[key];pick=int(rec['selected']); n=int(rec['epochs'])
    if n!=len(vals) or len(vals)==0 or np.any(vals[:,0]!=np.arange(1,n+1)): raise ValueError(key)
    if objective:
        if not np.isfinite(vals[:,3]).all():raise ValueError('No original objective: '+str(key))
        ax.plot(vals[:,0],vals[:,3],color='#654098',lw=1.25)
        ax.axhline(0,color=RULE,lw=.75,zorder=0)
        y=vals[pick-1,3]
    else:
        ax.plot(vals[:,0],vals[:,1],color=TEAL,lw=1.28)
        ax.plot(vals[:,0],vals[:,2],color=RUST,lw=1.23,ls=(0,(3.2,1.4)))
        y=vals[pick-1,2]
    ax.set_xlim(.65,n+.35)
    ax.axvline(pick,color='#486574',alpha=.7,ls=':',lw=1.0,zorder=0)
    ax.scatter([pick],[y],s=20,facecolor=INK,edgecolor='white',lw=.55,zorder=4,clip_on=False)
    ax.yaxis.set_major_locator(MaxNLocator(nbins=3,min_n_ticks=2))
    ax.yaxis.set_major_formatter(FuncFormatter(fmt))
    ax.set_xticks([1,(n+1)//2,n] if n>=9 else [1,n])
    ax.tick_params(length=2.5,pad=2,labelsize=8.5)
    ax.margins(y=.13)
    title='Training objective' if objective else PHASE[stage]+' MSE'
    suffix='fixed 10' if stage=='pre' else 'pick '+str(pick)+'/'+str(n)
    ax.set_title(title+'   ·   '+suffix,fontsize=9.3,pad=5,loc='center',color=SUB)

def heading(fig,title,sub):
    fig.text(.035,.969,title,va='center',fontsize=18,weight='bold')
    fig.text(.035,.937,sub,va='center',fontsize=11.3,color=SUB)

def report_plate(ds,b,panel,indices,group,sd,arr,info,cp,hist,scores,limits):
    ks=GROUPS[group]; n=len(ks); w=1.0+n*3.38; h=16.25
    fig=canvas(w,h)
    def rect(x,top,width,height):
        return [x/w,1-(top+height)/h,width/w,height/h]
    heading(fig,f'{ds}   /   {b.title()}   /   Triplet {panel}   /   Seed {sd}',
            'Each panel compares observed and predicted effects for 2,000 genes.')
    scale=colors.LogNorm(vmin=1,vmax=2000)
    mappable=mpl.cm.ScalarMappable(norm=scale,cmap='viridis')
    cax=fig.add_axes(rect(w-3.65,.52,2.94,.115))
    cb=fig.colorbar(mappable,cax=cax,orientation='horizontal',ticks=[1,10,100,1000,2000])
    cb.set_ticklabels(['1','10','100','1k','2k']);cb.ax.minorticks_off()
    cb.ax.tick_params(labelsize=8,length=2,pad=2)
    cax.set_title('Genes per hexagon',fontsize=9.5,color=SUB,pad=4)
    fig.legend(handles=[Line2D([],[],color=TEAL,lw=1.8,label='Train MSE'),
                Line2D([],[],color=RUST,ls='--',lw=1.8,label='Validation MSE'),
                Line2D([],[],color=INK,marker='o',ms=5,ls='',label='Selected / fixed epoch'),
                Line2D([],[],color=SUB,lw=1.1,ls='--',label='Equal effects')],
                ncol=4,frameon=False,fontsize=9.5,loc='upper left',bbox_to_anchor=(.027,.921),columnspacing=1.7)
    for c,k in enumerate(ks):
        x=1.04+3.38*c
        name=SHORT.get(k,k.removeprefix('s/').replace('CHAT-GNN_','CHAT / '))
        fig.text((x+1.23)/w,1-1.76/h,name,weight='bold',ha='center',va='center',fontsize=12.1)
    for j,ix in enumerate(indices):
        t=1.97+j*4.61; target=info[ix]['target']
        fig.add_artist(Line2D([.035,.965],[1-(t-.035)/h]*2,transform=fig.transFigure,color=RULE,lw=.85))
        i=arr['index'].tolist().index(ix)
        a=arr['truth'][i]
        lim=limits[ix]
        for c,k in enumerate(ks):
            x=1.04+3.38*c
            p=arr[vec_key(k,sd)][i]
            m=scores[k,sd,ix]
            title=f"ATE    r {m[0]:.4f}    R² {m[1]:.4f}\nTop20   r {m[2]:.4f}    R² {m[3]:.4f}"
            fig.text((x+1.23)/w,1-(t+.235)/h,title,ha='center',va='center',fontsize=9.3,linespacing=1.28,color=INK)
            ax=fig.add_axes(rect(x,t+.488,2.46,2.46))
            ax.hexbin(a,p,mincnt=1,gridsize=43,extent=(-lim,lim,-lim,lim),norm=scale,cmap='viridis',linewidths=0)
            ax.plot([-lim,lim],[-lim,lim],ls=(0,(3.2,3)),lw=1.05,color='#526575',zorder=0)
            ax.axhline(0,color='#dbe5e7',lw=.8,zorder=-1);ax.axvline(0,color='#dbe5e7',lw=.8,zorder=-1)
            ax.set(xlim=(-lim,lim),ylim=(-lim,lim))
            for axis in (ax.xaxis,ax.yaxis):
                axis.set_major_locator(MaxNLocator(4,steps=[1,2,2.5,5,10],symmetric=True,prune='both'))
                axis.set_major_formatter(FuncFormatter(fmt))
            if c==0:ax.set_ylabel(target+'\nPredicted effect',weight='bold',fontsize=10.4)
            ax.tick_params(length=2.5,pad=2)
            stage=next(st for st in ('fit','head','fixed','calibration') if (k,sd,ix,st) in cp)
            ax2=fig.add_axes(rect(x,t+3.45,2.46,.775))
            curve(ax2,k,ix,sd,stage,cp,hist)
    fig.text(.035,.0125,'Horizontal axes: observed effect (top) and epoch (bottom). Scores use the selected fit. MSE scales vary by plot.',size=10.3,color=SUB)
    write(fig,GALLERY/'plots'/f'{ds}-{b}-p{panel}-{group}-s{sd}.png',116)

def training_plate(ds,b,panel,indices,info,cp,hist):
    fig=canvas(13.6,9.15)
    heading(fig,f'{ds}   /   {b.title()}   /   Triplet {panel}   /   Seed 1905',
            'Training objectives by epoch. Policy and Router use the checkpoint selected by validation MSE.')
    for col,title in enumerate(['Policy | reward loss','Router | expected loss','Mask | pretraining']):
        fig.text(.218+col*.301,.86,title,fontsize=13.4,weight='bold',ha='center')
    for j,ix in enumerate(indices):
        for c,k in enumerate(('s/Policy','s/Router','s/Mask')):
            ax=fig.add_axes([.107+.301*c,.62-.248*j,.225,.166])
            curve(ax,k,ix,1905,'head' if c<2 else 'pre',cp,hist,c<2)
            if not c:ax.set_ylabel(info[ix]['target'],fontsize=11,weight='bold')
            if j==2:ax.set_xlabel('Epoch',fontsize=10)
    fig.text(.04,.018,'Purple: training objective.    Teal: train MSE.    Dashed orange: validation MSE.    Dot: selected epoch or fixed end of pretraining.',size=10.3,color=SUB)
    write(fig,GALLERY/'plots'/f'{ds}-{b}-p{panel}-objectives-s1905.png',128)

def run_setting(ds,b,panels,groups):
    rows=read(DATA/'directions.csv')
    info={int(r['truth_row']):r for r in rows if r['dataset']==ds and r['budget']==b}
    pos={(int(r['panel']),r['target']):i for i,r in info.items()}
    scores={(r['id'],int(r['seed']),pos[int(r['panel']),r['target']]):
            [float(r[m]) for m in ('ate_pearson','ate_r2','top20_pearson','top20_r2')]
            for r in read(DATA/'targets.csv') if (r['dataset'],r['budget'])==(ds,b)}
    def key(r):
        return r['id'],int(r['seed']),int(r['direction']),r['stage']
    checkpoints={key(r):r for r in read(CURVES/'checkpoints.csv') if int(r['direction']) in info}
    traces=defaultdict(list)
    with gzip.open(CURVES/f'{ds}-{b}.csv.gz','rt',encoding='utf8',newline='') as handle:
        for r in csv.DictReader(handle):
            traces[key(r)].append([r['epoch'],r['train_mse'],r['val_mse'],r['objective'] or 'nan'])
    with np.load(DATA/'vectors'/f'{ds}-{b}.npz',allow_pickle=False) as vectors:
        needed={'index','truth'} | {vec_key(k,sd) for k,sd,ix in scores}
        arr={name:vectors[name] for name in needed}
    limits={}
    for j,ix in enumerate(arr['index'].tolist()):
        highest=max(float(np.max(abs(arr[name][j]))) for name in needed-{'index'})
        limits[ix]=math.ceil(1.07*highest*100)/100
    for panel in panels:
        indices=sorted([i for i,r in info.items() if int(r['panel'])==panel],key=lambda i:info[i]['target'])
        if len(indices)!=3:raise ValueError('Triplet does not have three directions')
        for group in groups:
            if group=='objectives':
                training_plate(ds,b,panel,indices,info,checkpoints,traces)
            else:
                for sd in GROUP_SEEDS[group]:
                    report_plate(ds,b,panel,indices,group,sd,arr,info,checkpoints,traces,scores,limits)
        print(ds,b,panel,'complete',flush=True)

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--dataset',choices=['GSE90063','GSE211862'])
    ap.add_argument('--budget',choices=['zero','full'])
    ap.add_argument('--panel',type=int,choices=range(1,5))
    ap.add_argument('--group',nargs='+',choices=[*GROUPS,'objectives'])
    ap.add_argument('--overview-only',action='store_true')
    opts=ap.parse_args()
    with mpl.rc_context(STYLE):
        if not opts.dataset or opts.overview_only:change_chart()
        if not opts.overview_only:
            for ds,b in SETTINGS:
                if (opts.dataset and opts.dataset!=ds) or (opts.budget and opts.budget!=b):continue
                run_setting(ds,b,[opts.panel] if opts.panel else range(1,5),opts.group or [*GROUPS,'objectives'])
