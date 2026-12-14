# 十模块消融/fit.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `bf85958573d5f0bcc6ae893a9045107b53df89850ea48331f5dabf9496ebe735`。

## Mask · 原文件第 34–56 行

```python
    if method=='Mask':
        opt=torch.optim.Adam(net.parameters(),lr=3e-4,weight_decay=1e-8,fused=True)
        rg=np.random.default_rng(3905);torch.manual_seed(3905)
        fixed=torch.rand_like(vy)<.20
        with (dest/'pre.csv').open('w',encoding='utf8',newline='') as handle:
            writer=csv.writer(handle);writer.writerow(['epoch','train_mse','val_mse','objective'])
            for pre in range(1,11):
                net.train();total=torch.zeros((),device='cuda');num=torch.zeros((),device='cuda')
                for ii in np.array_split(rg.permutation(n),math.ceil(n/128)):
                    ix=tensor(ii)
                    original=yt[ix]
                    mask=torch.rand_like(original)<.20
                    err=(net.denoise(original,bct[ix],mask)-original).square()*mask
                    opt.zero_grad(set_to_none=True)
                    loss=err.sum()/mask.sum()
                    loss.backward();opt.step()
                    total+=err.detach().sum();num+=mask.sum()
                net.eval()
                with torch.no_grad():
                    ve=(net.denoise(vy,vbc,fixed)-vy).square()
                    a=float(total/num);bval=float((ve*fixed).sum()/fixed.sum())
                    assert math.isfinite(a+bval)
                    writer.writerow([pre,a,bval])
```

## one · 原文件第 70–87 行

```python
    def one():
        opt.zero_grad(set_to_none=True)
        pred=net(X,DD,BB,WW)
        # Same Gaussian reconstruction loss. Mask only padding in the final minibatch.
        err=net.net.decoder.reconstruction_loss(pred,Y,reduction='none')
        tot=(err*MM).sum()
        loss=tot/MM.sum()
        if method=='Effect':
            # Equal weight per non-empty (batch,subset) in a mini-batch.
            # For a common reference the error in means equals the error in mean effects.
            grouping=((BB[:,:,None]*WW[:,None,1:])*MM[:,None,None]).flatten(1)
            cnt=grouping.sum(0)
            err_mu=(grouping.T@(pred-Y))/cnt.clamp_min(1)[:,None]
            penalty=err_mu.square().sum()/(cnt>0).float().sum().clamp_min(1)
            loss=loss+.20*penalty
        loss.backward()
        opt.step()
        return tot.detach(),loss.detach()*MM.sum()
```
