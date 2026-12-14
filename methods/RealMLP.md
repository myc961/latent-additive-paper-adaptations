# 07 · RealMLP　基因输入缩放

[首页](../README.md) · [分场景结果](../results/settings.md) · [组合与拆分对照](../results/ablations.md) · [六种子复核](../results/seeds.md) · [强化学习与预训练](../methods/strategies.md) · [图和损失曲线](../gallery/README.md) · [复算](../data/README.md)

**让每个基因有独立的输入缩放系数。** 本次配置为 Scale，改动位于对照编码之前。

**参考论文**　[Better by default: Strong pre-tuned MLPs and boosted trees on tabular data](https://proceedings.neurips.cc/paper_files/paper/2024/hash/2ee1c87245956e3eaa71aaba5f5753eb-Abstract-Conference.html)，NeurIPS 2024。[上周的独立模型实验](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/RealMLP.md)

## 从论文到本项目

RealMLP 的输入缩放思路用于检验表达矩阵各列是否需要不同的数值尺度。

给 2,000 列对照表达分别乘一个初始值为 1 的可学习系数，随后送入对照编码器。所有细胞共享同一套系数，批次变量保持原状。缩放系数和主干共同训练。

**训练与选点**　按细胞平均重建平方误差，每轮按验证重建 MSE 最低选点。

[原始配置、公式与全部已跑种子的分数](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/early-Scale.md) · [十模块消融/model.py](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/implementation/early-ten-model.md) · [十模块消融/fit.py](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/implementation/early-ten-fit.md)

## 与原版的配对比较

主表统一取种子 1905。下表的差值只比较同一列的 ATE-Pearson。

| 设置 | 原版 Pearson | 改后 Pearson | 变化 | 改后 ATE-R² | 改后 Top20 Pearson | 改后 Top20 R² |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 零测 | 0.679689 | 0.686237 | +0.006549 | 0.212326 | 0.916843 | 0.730510 |
| GSE90063 全测 | 0.626983 | 0.626815 | −0.000169 | 0.368403 | 0.897667 | 0.640353 |
| GSE211862 零测 | 0.638107 | 0.636875 | −0.001232 | 0.287685 | 0.809858 | 0.363667 |
| GSE211862 全测 | 0.806384 | 0.807139 | +0.000755 | 0.674880 | 0.935787 | 0.711448 |
| 四项平均 | 0.687791 | 0.689267 | +0.001476 | 0.385824 | 0.890039 | 0.611495 |

四个设置两升两降，GSE90063 零测的增益较大。这里的缩放系数不提供基因因果重要性的证据。

该项只有一个主实验种子。表中的四个设置对应不同数据和协议，不能视作四次独立重复。

[分场景的基线和完整指标](../results/settings.md) · [逐靶分数](../data/targets.csv)

## 逐靶预测与曲线

下列链接打开各设置的第 1 组。其余各组见[完整图集](../gallery/README.md)。

[GSE90063 零测](../gallery/plots/GSE90063-zero-p1-input-s1905.png) · [GSE90063 全测](../gallery/plots/GSE90063-full-p1-input-s1905.png) · [GSE211862 零测](../gallery/plots/GSE211862-zero-p1-input-s1905.png) · [GSE211862 全测](../gallery/plots/GSE211862-full-p1-input-s1905.png)
