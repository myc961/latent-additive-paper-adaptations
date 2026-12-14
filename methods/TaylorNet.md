# 06 · TaylorNet　多阶图滤波

[首页](../README.md) · [分场景结果](../results/settings.md) · [组合与拆分对照](../results/ablations.md) · [六种子复核](../results/seeds.md) · [强化学习与预训练](../methods/strategies.md) · [图和损失曲线](../gallery/README.md) · [复算](../data/README.md)

**在条件图上学习不同阶数的邻居信息。** 本次配置为 TaylorNet，改动位于扰动编码。

**参考论文**　[TaylorNet: A novel approach for spectral filter learning on graph data](https://doi.org/10.1016/j.neucom.2024.128358)，Neurocomputing · 2024。[上周的独立模型实验](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/TaylorNet.md)

## 从论文到本项目

TaylorNet 通过不同阶数的图滤波处理邻居信号。这里检验直接相邻和更远的扰动条件能否共同帮助还原单靶。

用三个扰动标签构造八节点图。对图拉普拉斯矩阵的 0 到 3 阶项分别学习系数，将查询节点与对照节点的输出之差投影为 32 维的修正量，再加到扰动向量。

**训练与选点**　按细胞平均重建平方误差，每轮按验证重建 MSE 最低选点。

[原始配置、公式与全部已跑种子的分数](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/early-TaylorNet.md) · [图网络与PMAE消融/model.py](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/implementation/early-graph-model.md) · [图网络与PMAE消融/fit.py](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/implementation/early-graph-fit.md)

## 与原版的配对比较

主表统一取种子 1905。下表的差值只比较同一列的 ATE-Pearson。

| 设置 | 原版 Pearson | 改后 Pearson | 变化 | 改后 ATE-R² | 改后 Top20 Pearson | 改后 Top20 R² |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 零测 | 0.679689 | 0.688937 | +0.009248 | 0.235201 | 0.913925 | 0.728152 |
| GSE90063 全测 | 0.626983 | 0.626538 | −0.000445 | 0.370189 | 0.890367 | 0.638617 |
| GSE211862 零测 | 0.638107 | 0.643872 | +0.005765 | 0.324296 | 0.805334 | 0.353652 |
| GSE211862 全测 | 0.806384 | 0.806142 | −0.000242 | 0.673785 | 0.936974 | 0.695611 |
| 四项平均 | 0.687791 | 0.691372 | +0.003582 | 0.400868 | 0.886650 | 0.604008 |

两个数据集的零测分数都上升，全测分数都略降。单个种子的均值无法说明全测有收益。

该项只有一个主实验种子。表中的四个设置对应不同数据和协议，不能视作四次独立重复。

[分场景的基线和完整指标](../results/settings.md) · [逐靶分数](../data/targets.csv)

## 逐靶预测与曲线

下列链接打开各设置的第 1 组。其余各组见[完整图集](../gallery/README.md)。

[GSE90063 零测](../gallery/plots/GSE90063-zero-p1-graph-s1905.png) · [GSE90063 全测](../gallery/plots/GSE90063-full-p1-graph-s1905.png) · [GSE211862 零测](../gallery/plots/GSE211862-zero-p1-graph-s1905.png) · [GSE211862 全测](../gallery/plots/GSE211862-full-p1-graph-s1905.png)
