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

两篇论文分别提供预训练和奖励计算的思路。下游任务保持为三靶还原单靶。两个数据集均做零测、全测，单独加两项和联合加入分开报告。完成逐折核对前不填分数。

<a id="recent"></a>

[六篇近五年文章及适用条件](recent.md) · [零测时的数据隔离](recent.md#proxy)
