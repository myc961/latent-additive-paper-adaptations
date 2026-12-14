"""Plot matched training histories and held-out effects. No fitting or smoothing."""
from pathlib import Path
import os
import csv,gzip,statistics,math,argparse
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm
from matplotlib.ticker import MaxNLocator,FuncFormatter,FixedLocator
from matplotlib.lines import Line2D
P=Path(__file__).resolve().parent
ROOT=P.parent
OUT=P/'plots'
D=P/'results'
SEEDS=[1905,42,314,1906,1907,2718]
MODELS=['Base','scMAE','ReMax','scMAE_ReMax']
NAMES=['LatentAdditive','+ scMAE','+ ReMax','+ scMAE & ReMax']
ENV=['GSE90063-zero','GSE90063-full','GSE211862-zero','GSE211862-full']
INK='#15394B';MUTED='#455F70';TRAIN='#15689B';VAL='#B84B17';TEAL='#00796E'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'text.color':INK,'axes.edgecolor':'#86A1AB',
 'axes.linewidth':.65,'axes.labelcolor':MUTED,'xtick.color':MUTED,'ytick.color':MUTED,'xtick.labelsize':8.5,
 'ytick.labelsize':8.5,'axes.spines.top':False,'axes.spines.right':False,'grid.color':'#D9E3E8',
 'grid.linewidth':.6,'figure.facecolor':'white','axes.axisbelow':True,'lines.solid_capstyle':'round'})
def read_csv(p):
    with (gzip.open(p,'rt',encoding='utf-8-sig') if p.suffix=='.gz' else p.open(encoding='utf-8-sig')) as f:
        yield from csv.DictReader(f)
def setup():
    global H,S,checks,scores,rows
    OUT.mkdir(exist_ok=True)
    H=defaultdict(list);checks={}
    for p in [D/'loss.csv.gz']+list((ROOT/'learning-curves').glob('GSE*.csv.gz')):
        new=p.name=='loss.csv.gz'
        for r in read_csv(p):
            if not new and r['id']!='Base':continue
            key=(r.get('model',r.get('id')),int(r['seed']),int(r['direction']),r['stage'])
            H[key].append([float(r.get(q) or 'nan') for q in (['train','val','policy_loss','relative_reward'] if new else ['train_mse','val_mse'])])
    for p in [D/'checkpoints.csv',ROOT/'learning-curves/checkpoints.csv']:
        for r in read_csv(p):
            if 'id' in r and r['id']!='Base': continue
            key=(r.get('model',r.get('id')),int(r['seed']),int(r['direction']),r['stage'])
            checks[key]=(int(r['selected']),int(r['epochs']))
            H[key]=np.asarray(H[key])
            assert len(H[key])==int(r['epochs'])
    scores={(r['model'],int(r['seed']),int(r['direction'])):r for r in read_csv(D/'scores.csv')}
    rows=list(read_csv(ROOT/'data/directions.csv'))
    S=list(read_csv(D/'summary.csv'))
def save(fig,stem,dpi=136):
    fig.savefig(OUT/(stem+'.png'),dpi=dpi,metadata={'Software':'Matplotlib / matched LatentAdditive experiments'})
    plt.close(fig)
def heading(fig,title,sub):
    fig.text(.047,.961,title,fontsize=19,weight='bold',va='center')
    fig.text(.048,.916,sub,fontsize=11,color=MUTED,va='center')
def base_title(setting,panel,seed):
    dataset,budget=setting.split('-')
    return f'{dataset}   /   {budget.capitalize()}   /   Group {panel}   /   Seed {seed}'
def tick(v,_):
    return f'{v:.3g}'.replace('-','−')
def curves(setting,panel,seed,group,policy):
    stages=[('Base','fit'),('scMAE','pre'),('scMAE','fit'),('ReMax','selector'),('scMAE_ReMax','selector')]
    names=['Original fit','scMAE pretraining','After pretraining','ReMax on original','ReMax after scMAE']
    units=['Expression MSE','Weighted loss','Expression MSE','Effect MSE','Effect MSE']
    if policy:
        stages=[stages[3]]*2+[stages[4]]*2
        names=['ReMax on original']*2+['ReMax after scMAE']*2
        units=['Policy loss','Relative reward']*2
    n=len(stages)
    fig,axs=plt.subplots(3,n,figsize=(15.6,8.55))
    fig.subplots_adjust(left=.094,right=.979,top=.758,bottom=.126,wspace=.38,hspace=.50)
    heading(fig,'What the policy optimized' if policy else 'Training and validation by target',
            base_title(setting,panel,seed)+'   /   '+('One update per mini-batch, aggregated by epoch' if policy else 'Each axis uses its own loss scale'))
    if not policy:
        fig.legend(handles=[Line2D([],[],color=TRAIN,lw=2,label='Train'),
                    Line2D([],[],color=VAL,lw=1.7,ls='--',label='Validation'),
                    Line2D([],[],color=INK,ls='',marker='o',label='Selected epoch')],
                    bbox_to_anchor=(.979,.952),loc='center right',frameon=False,ncol=3,fontsize=10)
    for col,(model,stage) in enumerate(stages):
        box=axs[0,col].get_position()
        fig.text((box.x0+box.x1)/2,.838,names[col],fontsize=12,weight='bold',ha='center')
        fig.text((box.x0+box.x1)/2,.804,units[col],fontsize=10,ha='center',color=MUTED)
        for i,(row,ax) in enumerate(zip(group,axs[:,col])):
            key=(model,seed,int(row['truth_row']),stage)
            pick,end=checks[key]
            h=H[key]
            x=np.arange(1,end+1)
            if not col:
                box=ax.get_position()
                fig.text(.012,(box.y0+box.y1)/2,row['target'],fontsize=11.7,weight='bold',rotation=90,va='center',ha='center')
            ax.grid(axis='y')
            ax.set_xlim(.9,end+.1)
            if policy:
                a=h[:,2+col%2]
                assert np.isfinite(a).all()
                ax.axhline(0,color='#81939B',lw=.8,ls='--')
                ax.plot(x,a,lw=1.12,color=TEAL if col%2 else '#7756A3')
                ax.axvline(pick,color=INK,ls=':',lw=1)
            else:
                ax.plot(x,h[:,0],color=TRAIN,lw=1.25)
                ax.plot(x,h[:,1],color=VAL,lw=1.4,ls=(0,(4,2)))
                ax.scatter([pick],[h[pick-1,1]],s=27,edgecolors='white',linewidths=.65,color=INK,zorder=5,clip_on=False)
            ax.set_xticks([1,(end+1)//2,end])
            ax.yaxis.set_major_locator(MaxNLocator(nbins=3,min_n_ticks=2))
            ax.yaxis.set_major_formatter(FuncFormatter(tick))
            label=f'Fixed {end}' if stage=='pre' else f'Picked {pick} / {end}'
            ax.text(1,1.025,label,color=MUTED,fontsize=8,ha='right',va='bottom',transform=ax.transAxes)
    fig.text(.535,.065,'Epoch',ha='center',weight='bold',fontsize=11)
    fig.text(.047,.021,('Dashed horizontal line = zero. Dotted vertical line = lowest validation MSE. Neither policy loss nor relative reward is the validation score.'
             if policy else 'No smoothing. Pretraining ends at epoch 10. Other stages use the lowest validation MSE. The combined model reuses the pretrained fit.'),
             color=MUTED,fontsize=10)
    save(fig,f"{setting}-p{panel}-{'policy' if policy else 'loss'}-s{seed}")
def scatter(setting,panel,seed,group):
    fig,axs=plt.subplots(3,4,figsize=(14,13.45))
    fig.subplots_adjust(left=.083,right=.979,top=.841,bottom=.100,hspace=.48,wspace=.19)
    heading(fig,'Measured and predicted single-target effects',base_title(setting,panel,seed)+'   /   2,000 genes per panel')
    arrays=[]
    with np.load(ROOT/'data/vectors'/(setting+'.npz'),allow_pickle=False) as old,np.load(Path(os.environ['LA_LOCAL_EFFECTS'])/(setting+'.npz'),allow_pickle=False) as new:
        assert np.array_equal(old['index'],new['index'])
        for i,row in enumerate(group):
            direct=int(row['truth_row'])
            j=list(old['index']).index(direct)
            y=old['truth'][j]
            preds=[(old if k=='Base' else new)[k+'--'+str(seed)][j] for k in MODELS]
            limit=np.max(np.abs([y]+preds))*1.045
            for c,(k,p,ax) in enumerate(zip(MODELS,preds,axs[i])):
                r=scores[k,seed,direct]
                density=ax.hexbin(y,p,gridsize=44,mincnt=1,cmap='viridis',linewidths=0,extent=(-limit,limit,-limit,limit))
                assert int(density.get_array().sum())==2000
                arrays.append(density)
                ax.set_aspect('equal',adjustable='box')
                ax.set(xlim=(-limit,limit),ylim=(-limit,limit))
                ax.axhline(0,color='#DFE7EA',lw=.65,zorder=-1)
                ax.axvline(0,color='#DFE7EA',lw=.65,zorder=-1)
                ax.plot([-limit,limit],[-limit,limit],ls=(0,(4,3)),color='#667C8A',lw=1.05)
                loc=MaxNLocator(4,symmetric=True).tick_values(-limit,limit)
                loc=loc[np.abs(loc)<limit]
                ax.xaxis.set_major_locator(FixedLocator(loc));ax.yaxis.set_major_locator(FixedLocator(loc))
                ax.tick_params(labelsize=8.5)
                ax.set_title('ATE    r {:+.4f}    R² {:+.4f}\nTop20 r {:+.4f}    R² {:+.4f}'.format(
                    *[float(r[t]) for t in ('ate_pearson','ate_r2','top20_pearson','top20_r2')]).replace('-','−'),
                    fontsize=9.6,color=INK,pad=8,linespacing=1.4)
                if not i:
                    pos=ax.get_position()
                    fig.text((pos.x0+pos.x1)/2,.878,NAMES[c],ha='center',weight='bold',fontsize=12.6)
                if not c:
                    ax.set_ylabel(row['target']+'\n'+str(row['target_test'])+' test cells',fontsize=11,weight='bold',labelpad=11)
    hi=int(max(v.get_array().max() for v in arrays))
    for v in arrays: v.set_norm(LogNorm(vmin=1,vmax=hi))
    cb=fig.colorbar(arrays[0],cax=fig.add_axes([.732,.038,.213,.009]),orientation='horizontal')
    cb.set_ticks([i for i in (1,5,20,100,500,1500) if i<=hi])
    cb.ax.xaxis.set_major_formatter(FuncFormatter(tick))
    cb.ax.set_title('Genes per hexagon',fontsize=9,pad=6,color=MUTED)
    fig.text(.525,.059,'Measured effect',ha='center',weight='bold',fontsize=12)
    fig.text(.013,.486,'Predicted effect',rotation=90,va='center',weight='bold',fontsize=12)
    fig.text(.048,.026,'Dashed line = equal effects. Identical axes across each row. Top20 uses the largest absolute measured effects.',fontsize=9.4,color=MUTED)
    save(fig,f'{setting}-p{panel}-effects-s{seed}',145)
def paired():
    fig,axs=plt.subplots(1,2,figsize=(14.5,8.65),gridspec_kw={'width_ratios':[2.25,1]})
    fig.subplots_adjust(left=.235,right=.966,top=.808,bottom=.148,wspace=.125)
    heading(fig,'How much does each addition change ATE-Pearson?',
            'Matched to the original model within seed and task. Every point averages 12 target directions. The diamond is the mean of six seeds.')
    colors=['#00796E','#71549B','#B74916']
    for c,ax in enumerate(axs):
        if not c:ax.axvline(0,lw=1.1,color='#56717F',ls='--')
        ax.set_yticks([])
        ax.grid(axis='x',zorder=-2)
        ax.tick_params(axis='x',labelsize=9)
        ax.set_title('Change by seed' if not c else 'Mean change      Seeds above 0',fontsize=12,weight='bold',loc='left',pad=13,color=INK)
        ax.set_ylim(-1.52,14.85)
        if c:ax.axis('off')
        else:
            ax.spines['left'].set_visible(False)
            ax.set_xlabel('Change in ATE-Pearson',labelpad=6)
    for i,setting in enumerate(ENV):
        d,b=setting.split('-')
        top=13.2-i*4
        axs[0].text(-.435,top+.94,d+'  /  '+b.capitalize(),transform=axs[0].get_yaxis_transform(),fontsize=11.7,weight='bold')
        for a in axs:
            if i>0:a.axhline(top+1.55,color='#D1E1E5',lw=.7)
        for j,k in enumerate(MODELS[1:]):
            a=axs[0]; y=top-j
            v=[float(r['delta_ate_pearson']) for r in S if r['model']==k and r['seed']!='mean' and r['dataset']==d and r['budget']==b]
            assert len(v)==6
            a.text(-.017,y,NAMES[j+1],ha='right',va='center',transform=a.get_yaxis_transform(),fontsize=10.4,color=colors[j],weight='bold')
            mean=statistics.mean(v)
            a.plot([min(v),max(v)],[y,y],color=colors[j],lw=.9,alpha=.65)
            a.scatter(v,y+np.linspace(-.22,.22,6),edgecolors=colors[j],facecolors='white',s=24,linewidths=1.05,zorder=3)
            a.scatter([mean],[y],marker='D',color=colors[j],s=54,edgecolors='white',linewidths=.65,zorder=4)
            for offset,t in [(0.19,f'{mean:+.6f}'),(.775,f'{sum(s>0 for s in v)} / 6')]:
                axs[1].text(offset,y,t.replace('-','−'),ha='center',va='center',fontsize=11.5,weight='bold',transform=axs[1].get_yaxis_transform())
    fig.text(.048,.035,'Open circles show individual training seeds. Lines span their observed range. The fixed data split does not measure biological replication.',color=MUTED,fontsize=10.5)
    save(fig,'paired',160)
def job(args):
    setting,panel,seed=args
    g=[r for r in rows if r['dataset']+'-'+r['budget']==setting and r['panel']==str(panel)]
    assert len(g)==3
    curves(setting,panel,seed,g,False)
    curves(setting,panel,seed,g,True)
    if seed==1905 and os.environ.get("LA_LOCAL_EFFECTS"):scatter(setting,panel,seed,g)
    return args
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--jobs',type=int,default=2)
    parser.add_argument('--preview',action='store_true')
    parser.add_argument('--skip-preview',action='store_true')
    parser.add_argument('--paired',action='store_true')
    opt=parser.parse_args()
    setup()
    paired()
    if not os.environ.get("LA_LOCAL_EFFECTS"):print("Replotting only summary and learning curves. Local prediction files required to rebuild effect panels.")
    if not opt.paired:
        work=[(d,p,s) for s in SEEDS for d in ENV for p in range(1,5)]
        if opt.preview: work=work[:1]
        elif opt.skip_preview:work=work[1:]
        if len(work)==1: print(job(work[0]))
        else:
            with ProcessPoolExecutor(max_workers=opt.jobs,initializer=setup) as pool:
                for i,k in enumerate(pool.map(job,work),1):
                    if i%8==0 or i==len(work):print(i,len(work),k,flush=True)
    print('Complete',flush=True)
