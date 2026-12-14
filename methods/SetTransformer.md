# 18 · Set Transformer　靶点集合注意力

[首页](../README.md) · [分场景结果](../results/settings.md) · [组合与拆分对照](../results/ablations.md) · [六种子复核](../results/seeds.md) · [强化学习与预训练](../methods/strategies.md) · [图和损失曲线](../gallery/README.md) · [复算](../data/README.md)

**让同时出现的靶点彼此分配注意力。** 本次配置为 GateSet，改动位于扰动编码。

**参考论文**　[Set Transformer: A Framework for Attention-based Permutation-Invariant Neural Networks](https://proceedings.mlr.press/v97/lee19d.html)，ICML 2019。[上周的独立模型实验](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/SetTransformer.md)

## 从论文到本项目

Set Transformer 为无固定顺序的集合提供注意力机制。这里把一个细胞内的活跃靶点视为集合，以此表示搭档的影响。

每个靶点使用 16 维嵌入。单头自注意力后加上项目设计的逐维门控，对活跃靶点取均值并投影到 32 维，再加入原版扰动表示。对照的空集合输出零。

**训练与选点**　按细胞平均重建平方误差，每轮按验证重建 MSE 最低选点。

[原始配置、公式与全部已跑种子的分数](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/early-GateSet.md) · [六组消融/model.py](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/implementation/early-six-model.md) · [六组消融/fit.py](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/implementation/early-six-fit.md)

## 与原版的配对比较

主表统一取种子 1905。下表的差值只比较同一列的 ATE-Pearson。

| 设置 | 原版 Pearson | 改后 Pearson | 变化 | 改后 ATE-R² | 改后 Top20 Pearson | 改后 Top20 R² |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 零测 | 0.679689 | 0.682142 | +0.002453 | 0.185434 | 0.917373 | 0.725451 |
| GSE90063 全测 | 0.626983 | 0.625644 | −0.001339 | 0.369691 | 0.895647 | 0.632389 |
| GSE211862 零测 | 0.638107 | 0.644321 | +0.006214 | 0.345854 | 0.807726 | 0.393364 |
| GSE211862 全测 | 0.806384 | 0.807894 | +0.001510 | 0.676287 | 0.934563 | 0.715629 |
| 四项平均 | 0.687791 | 0.690000 | +0.002210 | 0.394317 | 0.888827 | 0.616708 |

这一轮在三个设置上提高，GSE90063 全测下降。注意力和门控在本配置里同时存在，不能把全部变化归因于注意力。

该项只有一个主实验种子。表中的四个设置对应不同数据和协议，不能视作四次独立重复。

[分场景的基线和完整指标](../results/settings.md) · [逐靶分数](../data/targets.csv)

## 逐靶预测与曲线

下列链接打开各设置的第 1 组。其余各组见[完整图集](../gallery/README.md)。

[GSE90063 零测](../gallery/plots/GSE90063-zero-p1-graph-s1905.png) · [GSE90063 全测](../gallery/plots/GSE90063-full-p1-graph-s1905.png) · [GSE211862 零测](../gallery/plots/GSE211862-zero-p1-graph-s1905.png) · [GSE211862 全测](../gallery/plots/GSE211862-full-p1-graph-s1905.png)
