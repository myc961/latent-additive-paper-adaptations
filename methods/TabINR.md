# 03 · TabINR　坐标残差校正

[首页](../README.md) · [分场景结果](../results/settings.md) · [组合与拆分对照](../results/ablations.md) · [六种子复核](../results/seeds.md) · [强化学习与预训练](../methods/strategies.md) · [图和损失曲线](../gallery/README.md) · [复算](../data/README.md)

**把基因当作坐标，预测原版还差多少。** 本次配置为 INR，改动位于预测之后。

**参考论文**　[TabINR: An Implicit Neural Representation Framework for Tabular Data Imputation](https://arxiv.org/abs/2510.01136)，arXiv 2025 · 预印本。[上周的独立模型实验](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/TabINR.md)

## 从论文到本项目

TabINR 用坐标表示表格位置。这里保留它按位置输出数值的思路，把基因身份和条件信息一起提供给校正网络。

先训练并冻结 LatentAdditive。对每个基因，将 10 个由训练数据得到的标准化特征与 6 维基因嵌入拼接，交给 32 维正弦隐层。网络拟合原版预测的残差，按训练残差的尺度换算后加回原版。输入特征包含双靶和三靶差分。

**训练与选点**　逐细胞表达重建平方误差，主干按验证重建 MSE 选点。第二阶段用可见单靶拟合，最小化按 s² 缩放的效应 MSE，按验证均值 MSE 选点。

[原始配置、公式与全部已跑种子的分数](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/INR.md) · [model.py](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/implementation/model.md) · [fit.py](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/implementation/fit.md) · [more_seeds/model.py](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/implementation/more_seeds-model.md) · [more_seeds/fit.py](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/implementation/more_seeds-fit.md) · [calibrate.py](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/implementation/calibrate.md) · [more_seeds/calibrate.py](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/implementation/more_seeds-calibrate.md)

## 与原版的配对比较

主表统一取种子 1905。下表的差值只比较同一列的 ATE-Pearson。

| 设置 | 原版 Pearson | 改后 Pearson | 变化 | 改后 ATE-R² | 改后 Top20 Pearson | 改后 Top20 R² |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 零测 | 0.679689 | 0.689555 | +0.009866 | 0.224661 | 0.920889 | 0.736656 |
| GSE90063 全测 | 0.626983 | 0.648897 | +0.021914 | 0.402376 | 0.899470 | 0.663345 |
| GSE211862 零测 | 0.638107 | 0.640236 | +0.002128 | 0.363425 | 0.803023 | 0.364294 |
| GSE211862 全测 | 0.806384 | 0.807666 | +0.001282 | 0.676767 | 0.934987 | 0.691224 |
| 四项平均 | 0.687791 | 0.696588 | +0.008798 | 0.416807 | 0.889592 | 0.613880 |

四种设置的平均变化都为正。六种子复核中，增益最大的是 GSE90063 全测，其余三种设置的幅度更小。

这项改动还有[六种子复核](../results/seeds.md)。原版和改后均分分别为 0.688120、0.696518，平均差值 **+0.008398**，6/6 个种子的差值为正。

[分场景的基线和完整指标](../results/settings.md) · [逐靶分数](../data/targets.csv)

## 逐靶预测与曲线

下列链接打开各设置的第 1 组。其余各组见[完整图集](../gallery/README.md)。

[GSE90063 零测](../gallery/plots/GSE90063-zero-p1-graph-s1905.png) · [GSE90063 全测](../gallery/plots/GSE90063-full-p1-graph-s1905.png) · [GSE211862 零测](../gallery/plots/GSE211862-zero-p1-graph-s1905.png) · [GSE211862 全测](../gallery/plots/GSE211862-full-p1-graph-s1905.png)
