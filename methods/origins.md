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

## LatentAdditive 的两个新增模块

| 选用的论文 | 接入位置 | 本项目的做法 | 作者代码 |
| --- | --- | --- | --- |
| [scMAE](https://pmc.ncbi.nlm.nih.gov/articles/PMC10832357/) · Bioinformatics 2024 | 训练前，表达编码器 | 在同一捕获批次中替换部分基因表达，预测哪些值真的变了，同时重建原表达。预训练后只保留表达编码器，再训练原版主干。 | [输入扰动](https://github.com/CSUBioGroup/scMAE/blob/599e443538cb081f994729cf2d9d3cbaffd40e94/datasets.py#L246-L253) · [双损失](https://github.com/CSUBioGroup/scMAE/blob/599e443538cb081f994729cf2d9d3cbaffd40e94/model.py#L32-L55) |
| [ReMax](https://proceedings.mlr.press/v235/li24cd.html) · ICML 2024 | 训练后，单靶预测校正 | 冻结主干，用一个选择器比较四种候选。奖励衡量随机抽取的候选比当前概率最高的候选减少多少误差。 | [贪心参照](https://github.com/liziniu/ReMax/blob/536ba49cc2f9a1a76941045388a44757e2533e75/step3_rlhf_finetuning/remax_trainer.py#L147-L155) · [奖励和更新](https://github.com/liziniu/ReMax/blob/536ba49cc2f9a1a76941045388a44757e2533e75/step3_rlhf_finetuning/remax_trainer.py#L274-L301) |

**六种子平均 ATE-Pearson ↑**　同一数据集、设置、三靶组、目标和种子配对。每个分数包含 12 个还原方向 × 6 个训练种子。四项均分及增量用未取整值计算。

| LatentAdditive 配置 | GSE90063 零测 | GSE90063 全测 | GSE211862 零测 | GSE211862 全测 | 四项均分 | 较原版 | 提升的种子 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [＋scMAE 和 ReMax](../modules/design.md#joint) | 0.676123 | 0.624630 | 0.653647 | 0.804189 | 0.689647 | +0.001527 | 4/6 |
| [＋scMAE 预训练](../modules/design.md#scmae) | 0.675933 | 0.623463 | 0.651762 | 0.805812 | 0.689243 | +0.001122 | 3/6 |
| [＋ReMax 强化学习](../modules/design.md#remax) | 0.675157 | 0.626271 | 0.648454 | 0.803697 | 0.688395 | +0.000274 | 5/6 |
| [原版 LatentAdditive](../modules/design.md#backbone) | 0.674956 | 0.625197 | 0.647048 | 0.805282 | 0.688120 | 参照 | 参照 |

联合配置在 GSE90063、GSE211862 的零测分别提高 **0.001167、0.006599**，全测分别下降 **0.000567、0.001093**。四项均分提高 0.001527，配对差的跨种子样本标准差为 0.002719。GSE211862 零测的 ATE-R² 同时从 0.350221 降至 0.330965。现有结果不足以说明联合方案稳定领先。

[四项指标与稳定性](../modules/README.md#metrics) · [16 组预测和训练曲线](../modules/README.md#plots) · [改动与作者代码](../modules/design.md) · [逐靶分数](../modules/results/scores.csv) · [复算步骤](../modules/run.md)

<details>
<summary>与上周同一个种子 1905 比较</summary>

| LatentAdditive 配置 | GSE90063 零测 | GSE90063 全测 | GSE211862 零测 | GSE211862 全测 | 四项均分 | 较原版 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [＋scMAE 和 ReMax](../modules/design.md#joint) | 0.680689 | 0.624638 | 0.645788 | 0.803689 | 0.688701 | +0.000910 |
| [＋ReMax 强化学习](../modules/design.md#remax) | 0.679938 | 0.628030 | 0.640856 | 0.805639 | 0.688616 | +0.000825 |
| [＋scMAE 预训练](../modules/design.md#scmae) | 0.680284 | 0.623385 | 0.642363 | 0.805093 | 0.687781 | −0.000009 |
| [原版 LatentAdditive](../modules/design.md#backbone) | 0.679689 | 0.626983 | 0.638107 | 0.806384 | 0.687791 | 参照 |

1905 已包含在上面的六个种子中。这里单列该次结果，便于和上周固定种子表逐一对照。

</details>

<a id="recent"></a>

[六篇近五年文章及适用条件](recent.md) · [后续可检验的内层留出方案](recent.md#proxy)
