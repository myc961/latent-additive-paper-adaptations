# 改进方法的文献来源

[12 篇参考文献与 33 项配置的对应关系](sources.md) · [近五年强化学习与预训练候选](recent.md)

[首页](../README.md) · [原项目对应表格](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/origins.md) · [配置索引](catalog/README.md) · [强化学习与预训练](#training)

## 上周哪些论文进入了这次改进

[上周评分表](https://github.com/myc961/latent-additive-recovery/tree/30554bcf9bbb400dde295086700486c5c6b4ecf1#previous-31)的“周末用途”一栏标出下列十项。第 11 项提供公共主干，其余九项分别启发了不同实验。下表列出每项思路对应的配置。是否提高分数，要看该配置与配对对照的实测差值。

| 原项目编号与方法 | 原论文 | 这次怎么用 | 本项目配置 |
| --- | --- | --- | --- |
| 🟦 [01 ReMasker](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/ReMasker.md) | [论文](https://proceedings.iclr.cc/paper_files/paper/2024/hash/258d234a229d1612a565f9d9a63e3e80-Abstract-Conference.html) | 遮挡部分表达值，先训练网络恢复被遮挡的值，再微调 | [Mask](catalog/early-Mask.md) |
| 🟦 [02 PMAE](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/PMAE.md) | [论文](https://ojs.aaai.org/index.php/AAAI/article/view/33967) | 对同批次条件效应做掩码和特征混合，另测加入坐标校正头的版本 | [PMAE](catalog/early-PMAE.md)、[PMAE_INR](catalog/early-PMAE_INR.md) |
| 🟦 [03 TabINR](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/TabINR.md) | [论文](https://arxiv.org/abs/2510.01136) | 用训练特征和基因嵌入预测残差，比较有无正弦激活、基因标识和差分特征 | [INR](catalog/INR.md)、[CHAT-GNN_INR](catalog/CHAT-GNN_INR.md) |
| 🟦 [04 Polynormer](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/Polynormer.md) | [论文](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4ff87ac8f2f86bd471e25bed6eb69d77-Abstract-Conference.html) | 在八个扰动条件组成的图上结合局部乘性注意力和全图线性注意力 | [Polynormer](catalog/early-Polynormer.md)、[Polynormer_INR](catalog/early-Polynormer_INR.md) |
| 🟦 [05 CHAT-GNN](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/CHAT-GNN.md) | [论文](https://ieeexplore.ieee.org/document/10884168) | 按通道汇总邻居信息，比较真实连边、重连和仅保留自身的条件图 | [CHAT-GNN](catalog/CHAT-GNN.md)、[CHAT-GNN_Rewired](catalog/CHAT-GNN_Rewired.md)、[CHAT-GNN_Self](catalog/CHAT-GNN_Self.md) |
| 🟦 [06 TaylorNet](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/TaylorNet.md) | [论文](https://doi.org/10.1016/j.neucom.2024.128358) | 用图拉普拉斯的不同阶数表示条件之间的关系 | [TaylorNet](catalog/early-TaylorNet.md)、[TaylorNet_INR](catalog/early-TaylorNet_INR.md) |
| 🟦 [07 RealMLP](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/RealMLP.md) | [论文](https://proceedings.neurips.cc/paper_files/paper/2024/hash/2ee1c87245956e3eaa71aaba5f5753eb-Abstract-Conference.html) | 在对照编码前给各基因增加可学习的缩放系数 | [Scale](catalog/early-Scale.md)、[DeepScale](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/early-DeepScale.md) |
| 🟦 [08 TabR](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/TabR.md) | [论文](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4ef594af0d9a519db8fb292452c461fa-Abstract-Conference.html) | 用训练特征检索相近样本，距离与筛选规则由项目设定 | [Retrieval](catalog/early-Retrieval.md) |
| 🟦 [11 PerturBench LatentAdditive](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/LatentAdditive.md) | [论文](https://papers.nips.cc/paper_files/paper/2025/hash/8aee537279a66ced96319dfca3c00002-Abstract-Datasets_and_Benchmarks_Track.html) | 共同起点。分别编码对照与扰动，将两者相加后解码 | [Base](catalog/Base.md) |
| 🟦 [18 Set Transformer](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/SetTransformer.md) | [论文](https://proceedings.mlr.press/v97/lee19d.html) | 对活跃靶点做自注意力，或让查询靶读取条件集合中的信息 | [GateSet](catalog/early-GateSet.md)、[Set001](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/Set001.md) |

<a id="training"></a>

## 强化学习与预训练

[已跑实验的原文、作者与借鉴范围](sources.md#historical) · [奖励公式和对照](strategies.md) · [后续候选与零测限制](recent.md)

以下是已跑的历史配置。表中方法名链接到实验记录，论文链接指向实际借鉴的来源。以下分数取自[单种子逐方向记录](../results/exploration/single-seed.csv)，使用同一个主实验种子 1905。每个设置先对四组三靶各自的三个方向等权平均，再对四组等权平均。最后一列用未取整的四项均分减去同种子原版的均分。

| 已跑配置 | 实际借鉴的来源 | GSE90063 零测 | GSE90063 全测 | GSE211862 零测 | GSE211862 全测 | 平均 ATE-Pearson ↑ | 相对原版 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [🟦 11 原版](catalog/Base.md) | [PerturBench LatentAdditive](https://papers.nips.cc/paper_files/paper/2025/hash/8aee537279a66ced96319dfca3c00002-Abstract-Datasets_and_Benchmarks_Track.html)<br>Wu 等，2025 | 0.679689 | 0.626983 | 0.638107 | 0.806384 | 0.687791 | 参照 |
| [🟧 监督路由 Router](catalog/early-Router.md) | [门控专家混合](https://pubmed.ncbi.nlm.nih.gov/31141872/)<br>Jacobs 等，1991 | 0.679951 | 0.628477 | 0.641934 | 0.806702 | 0.689266 | +0.001475 |
| [🟧 单步强化学习 Policy](catalog/early-Policy.md) | [REINFORCE](https://link.springer.com/article/10.1007/BF00992696)<br>Williams，1992 | 0.680000 | 0.628406 | 0.641865 | 0.806706 | 0.689244 | +0.001453 |
| [🟦 01 掩码预训练 Mask](catalog/early-Mask.md) | [ReMasker](https://proceedings.iclr.cc/paper_files/paper/2024/hash/258d234a229d1612a565f9d9a63e3e80-Abstract-Conference.html)<br>Du 等，2024 | 0.668610 | 0.620312 | 0.654112 | 0.807619 | 0.687663 | −0.000128 |

**🟧 Policy 用奖励来训练选择器。** 借鉴 [REINFORCE](https://link.springer.com/article/10.1007/BF00992696)，每次从四个候选中抽取一个，奖励为相对主干的平方误差降幅，预测时按概率加权。监督式 [Router](catalog/early-Router.md) 则直接利用四个候选的误差。Policy 相对原版为 **+0.001453**，相对 Router 为 **−0.000022**。单种子结果不能说明策略梯度优于监督训练。[策略损失代码](implementation/early-ten-heads.md)

**🟦 Mask 先去噪，再微调。** 沿用第 01 篇 ReMasker 的遮挡思路。以 20% 概率遮挡训练表达值，只对被遮挡位置算误差，预训练 10 轮后进入常规微调。预训练阶段单独固定随机种子 3905。相对同种子原版，GSE90063 两项均下降，GSE211862 两项均上升，四项平均变化 **−0.000128**。[去噪网络代码](implementation/early-ten-model.md)


<details>
<summary>核验训练方式 · 查看归档脚本中的策略梯度和掩码损失</summary>

下方为已核对原文件摘要的局部代码，保留上下文依赖。每种配置对应 48 个方向与设置的组合。Mask 的 48 份预训练记录均有 10 轮，未将预训练种子算作第二次独立实验。

[heads.py · 原文件第 103–112 行](implementation/early-ten-heads.md)

```python
            elif name=='Router':
                # Full-information expected squared loss, identical actions to Policy.
                loss=(prob*(act-yy[:,None]).square()).sum(-1).mean()/scale**2
            elif name=='Policy':
                # Single-step contextual bandit, observed scalar reward for a sampled action.
                pick=torch.multinomial(prob.detach(),1,generator=g)
                value=act.gather(1,pick).flatten()
                reward=((act[:,0]-yy).square()-(value-yy).square())/scale**2
                logp=prob.gather(1,pick).flatten().clamp_min(1e-20).log()
                loss=-(reward.detach()*logp).mean()
```

[fit.py · 原文件第 34–50 行](implementation/early-ten-fit.md)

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
```

</details>
