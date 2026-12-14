# 四种两篇论文的组合与十六项拆分对照

[首页](../README.md) · [分场景结果](../results/settings.md) · [组合与拆分对照](../results/ablations.md) · [六种子复核](../results/seeds.md) · [强化学习与预训练](../methods/strategies.md) · [图和损失曲线](../gallery/README.md) · [复算](../data/README.md)

## 在不同模块后接上 TabINR 启发的残差校正

以下按共同种子 1905 的四项均分降序列出。最后一列与仅使用 INR 的结果比较，便于判断第二个模块带来的增量。点击配置进入原始实现说明。

| 本轮配置 | 原论文编号 | GSE90063 零测 | GSE90063 全测 | GSE211862 零测 | GSE211862 全测 | 均分 | 较原版 | 较 INR |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [CHAT-GNN_INR](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/CHAT-GNN_INR.md) | #03 / #05 | 0.704359 | 0.650309 | 0.646691 | 0.808081 | 0.702360 | +0.014569 | +0.005772 |
| [TaylorNet_INR](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/early-TaylorNet_INR.md) | #03 / #06 | 0.697793 | 0.648630 | 0.643008 | 0.807713 | 0.699286 | +0.011495 | +0.002698 |
| [Polynormer_INR](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/early-Polynormer_INR.md) | #03 / #04 | 0.684007 | 0.647072 | 0.632400 | 0.808011 | 0.692872 | +0.005082 | −0.003716 |
| [PMAE_INR](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/early-PMAE_INR.md) | #02 / #03 | 0.681610 | 0.648922 | 0.591194 | 0.807844 | 0.682393 | −0.005398 | −0.014196 |

四种组合中，只有 CHAT-GNN 与 INR 的组合有[六个随机种子的完整复核](seeds.md)。

## 逐项移除或替换模块

下表按配置已有种子取均值，并用相同种子的原版作参照。种子数不同的行适合分开解释。最后一列的差值针对原版，需从每项对照的设计判断各模块的作用。

| 配置 | 检查内容 | 种子数 | GSE90063 零测 | GSE90063 全测 | GSE211862 零测 | GSE211862 全测 | 均分 | 较原版 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [CHAT-GNN_SiLU](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/CHAT-GNN_SiLU.md) | 用 SiLU 替换正弦激活 | 3 | 0.695431 | 0.648721 | 0.644442 | 0.806727 | 0.698830 | +0.010374 |
| [ScaledBias:CHAT-GNN](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/ScaledBias-CHAT-GNN.md) | 按验证集拟合偏差缩放系数 | 6 | 0.697925 | 0.650037 | 0.639998 | 0.806986 | 0.698736 | +0.010616 |
| [CHAT-GNN_SiLU_NoContrast](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/CHAT-GNN_SiLU_NoContrast.md) | SiLU 加移除直接组合特征 | 3 | 0.695946 | 0.648707 | 0.642786 | 0.806497 | 0.698484 | +0.010027 |
| [CHAT-GNN_INR_NoContrast](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/CHAT-GNN_INR_NoContrast.md) | 图加 INR，移除直接组合特征 | 3 | 0.696333 | 0.648081 | 0.642762 | 0.806683 | 0.698465 | +0.010008 |
| [Bias:CHAT-GNN](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/Bias-CHAT-GNN.md) | 全量加回共享偏差 | 6 | 0.699583 | 0.650287 | 0.635992 | 0.804787 | 0.697662 | +0.009542 |
| [CHAT-GNN_Weighted_INR](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/CHAT-GNN_Weighted_INR.md) | 按组计算重建误差，接 INR | 6 | 0.689489 | 0.647607 | 0.643991 | 0.807961 | 0.697262 | +0.009141 |
| [CHAT-GNN_Rewired_INR](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/CHAT-GNN_Rewired_INR.md) | 重连条件图后加 INR | 6 | 0.688363 | 0.647100 | 0.645460 | 0.806118 | 0.696760 | +0.008640 |
| [NoContrast](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/early-NoContrast.md) | 移除 INR 的六个直接组合特征 | 1 | 0.689550 | 0.648809 | 0.639470 | 0.807301 | 0.696282 | +0.008492 |
| [CHAT-GNN_Self_INR](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/CHAT-GNN_Self_INR.md) | 仅保留节点自身后加 INR | 6 | 0.686012 | 0.647445 | 0.639087 | 0.806883 | 0.694857 | +0.006736 |
| [CHAT-GNN_Perm2](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/CHAT-GNN_Perm2.md) | 固定置换基因索引，方案二 | 3 | 0.686220 | 0.629852 | 0.642887 | 0.806056 | 0.691254 | +0.002797 |
| [CHAT-GNN_Perm1](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/CHAT-GNN_Perm1.md) | 固定置换基因索引，方案一 | 3 | 0.685660 | 0.629267 | 0.643197 | 0.806462 | 0.691146 | +0.002689 |
| [NoGene](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/early-NoGene.md) | 将基因嵌入置零并冻结 | 1 | 0.680093 | 0.627869 | 0.643464 | 0.807770 | 0.689799 | +0.002008 |
| [CHAT-GNN_INR_NoGene](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/CHAT-GNN_INR_NoGene.md) | 图加 INR，移除基因嵌入 | 3 | 0.687181 | 0.627628 | 0.638614 | 0.805731 | 0.689788 | +0.001331 |
| [CHAT-GNN_Weighted](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/CHAT-GNN_Weighted.md) | 按组计算重建误差 | 6 | 0.679840 | 0.625410 | 0.644520 | 0.806240 | 0.689003 | +0.000882 |
| [CHAT-GNN_Rewired](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/CHAT-GNN_Rewired.md) | 固定重连条件图 | 6 | 0.677148 | 0.625684 | 0.645486 | 0.804798 | 0.688279 | +0.000158 |
| [CHAT-GNN_Self](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/CHAT-GNN_Self.md) | 仅保留节点自身消息 | 6 | 0.676502 | 0.625627 | 0.639654 | 0.804877 | 0.686665 | −0.001455 |

[按方向查原始分数](../data/targets.csv) · [各随机种子预测与曲线](../gallery/README.md) · [配置及论文编号](../data/configurations.csv)
