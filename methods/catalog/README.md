# 配置索引

[33 项配置与论文出处](../sources.md) · [近五年强化学习与预训练候选](../recent.md) · [随机种子是什么 · 以 Stat3 六次实测为例](../../protocol/seeds.md)

[首页](../../README.md) · [论文与配置对照](../origins.md) · [配置分数](scores.csv) · [来源标记](origins.csv) · [代码节选](../implementation/README.md)

## 九项单独改动和原版

| 配置 | 参考来源 | 范围 |
| --- | --- | --- |
| [INR](INR.md) | 03 TabINR | 六种子主表 |
| [CHAT-GNN](CHAT-GNN.md) | 05 CHAT-GNN | 六种子主表 |
| [TaylorNet](early-TaylorNet.md) | 06 TaylorNet | 单种子初筛 |
| [GateSet](early-GateSet.md) | 18 Set Transformer | 单种子初筛 |
| [Scale](early-Scale.md) | 07 RealMLP | 单种子初筛 |
| [Mask](early-Mask.md) | 01 ReMasker | 单种子初筛 |
| [Polynormer](early-Polynormer.md) | 04 Polynormer | 单种子初筛 |
| [Retrieval](early-Retrieval.md) | 08 TabR | 单种子初筛 |
| [PMAE](early-PMAE.md) | 02 PMAE | 单种子初筛 |
| [Base](Base.md) | 11 PerturBench LatentAdditive | 六种子主表 |

## 两篇组合

| 配置 | 参考来源 | 范围 |
| --- | --- | --- |
| [CHAT-GNN_INR](CHAT-GNN_INR.md) | 03 TabINR、05 CHAT-GNN | 六种子主表 |
| [TaylorNet_INR](early-TaylorNet_INR.md) | 03 TabINR、06 TaylorNet | 单种子初筛 |
| [Polynormer_INR](early-Polynormer_INR.md) | 03 TabINR、04 Polynormer | 单种子初筛 |
| [PMAE_INR](early-PMAE_INR.md) | 02 PMAE、03 TabINR | 单种子初筛 |

## 拆分对照

| 配置 | 参考来源 | 范围 |
| --- | --- | --- |
| [NoContrast](early-NoContrast.md) | 03 TabINR | 单种子初筛 |
| [NoGene](early-NoGene.md) | 03 TabINR | 单种子初筛 |
| [CHAT-GNN_INR_NoContrast](CHAT-GNN_INR_NoContrast.md) | 03 TabINR、05 CHAT-GNN | 三种子补充 |
| [CHAT-GNN_INR_NoGene](CHAT-GNN_INR_NoGene.md) | 03 TabINR、05 CHAT-GNN | 三种子补充 |
| [CHAT-GNN_Perm1](CHAT-GNN_Perm1.md) | 03 TabINR、05 CHAT-GNN | 三种子补充 |
| [CHAT-GNN_Perm2](CHAT-GNN_Perm2.md) | 03 TabINR、05 CHAT-GNN | 三种子补充 |
| [CHAT-GNN_Rewired_INR](CHAT-GNN_Rewired_INR.md) | 03 TabINR、05 CHAT-GNN | 六种子主表 |
| [CHAT-GNN_Self_INR](CHAT-GNN_Self_INR.md) | 03 TabINR、05 CHAT-GNN | 六种子主表 |
| [CHAT-GNN_SiLU](CHAT-GNN_SiLU.md) | 03 TabINR、05 CHAT-GNN | 三种子补充 |
| [CHAT-GNN_SiLU_NoContrast](CHAT-GNN_SiLU_NoContrast.md) | 03 TabINR、05 CHAT-GNN | 三种子补充 |
| [CHAT-GNN_Weighted_INR](CHAT-GNN_Weighted_INR.md) | 03 TabINR、05 CHAT-GNN | 六种子主表 |
| [Bias:CHAT-GNN](Bias-CHAT-GNN.md) | 05 CHAT-GNN | 六种子主表 |
| [CHAT-GNN_Rewired](CHAT-GNN_Rewired.md) | 05 CHAT-GNN | 六种子主表 |
| [CHAT-GNN_Self](CHAT-GNN_Self.md) | 05 CHAT-GNN | 六种子主表 |
| [CHAT-GNN_Weighted](CHAT-GNN_Weighted.md) | 05 CHAT-GNN | 六种子主表 |
| [ScaledBias:CHAT-GNN](ScaledBias-CHAT-GNN.md) | 05 CHAT-GNN | 六种子主表 |

## 新增模块与补充对照

| 配置 | 参考来源 | 范围 |
| --- | --- | --- |
| [scMAE](../../modules/design.md#scmae) | Bioinformatics 2024 | 6 个种子 |
| [ReMax](../../modules/design.md#remax) | ICML 2024 | 6 个种子 |
| [scMAE 与 ReMax](../../modules/design.md#joint) | 本项目联合对照 | 6 个种子 |
| [Uniform](early-Uniform.md) | 项目对照 | 单种子初筛 |
