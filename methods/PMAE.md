# 02 · PMAE　条件特征混合

[首页](../README.md) · [分场景结果](../results/settings.md) · [组合与拆分对照](../results/ablations.md) · [六种子复核](../results/seeds.md) · [强化学习与预训练](../methods/strategies.md) · [图和损失曲线](../gallery/README.md) · [复算](../data/README.md)

**遮住待预测条件，用其他条件的效应辅助编码。** 本次配置为 PMAE，改动位于扰动编码。

**参考论文**　[To Predict or Not to Predict? Proportionally Masked Autoencoders for Tabular Data Imputation](https://ojs.aaai.org/index.php/AAAI/article/view/33967)，AAAI 2025。[上周的独立模型实验](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/PMAE.md)

## 从论文到本项目

PMAE 的比例掩码思想用于处理实验条件覆盖不均的问题。这里遮挡的是条件效应表中的位置。

取同批最多七类非对照训练效应，投影到 16 维。始终遮住查询条件自身并排除缺失项，训练时根据覆盖率额外遮挡。用 MLP-Mixer 混合可见信息，将查询位置的输出投影后加到扰动支路。

**训练与选点**　按细胞平均重建平方误差，每轮按验证重建 MSE 最低选点。

[原始配置、公式与全部已跑种子的分数](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/early-PMAE.md) · [图网络与PMAE消融/model.py](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/implementation/early-graph-model.md) · [图网络与PMAE消融/fit.py](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/implementation/early-graph-fit.md)

## 与原版的配对比较

主表统一取种子 1905。下表的差值只比较同一列的 ATE-Pearson。

| 设置 | 原版 Pearson | 改后 Pearson | 变化 | 改后 ATE-R² | 改后 Top20 Pearson | 改后 Top20 R² |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 零测 | 0.679689 | 0.675467 | −0.004222 | 0.254411 | 0.916317 | 0.722571 |
| GSE90063 全测 | 0.626983 | 0.628777 | +0.001794 | 0.373739 | 0.891580 | 0.635766 |
| GSE211862 零测 | 0.638107 | 0.590656 | −0.047451 | −0.311695 | 0.751749 | −0.048472 |
| GSE211862 全测 | 0.806384 | 0.805228 | −0.001156 | 0.671635 | 0.935758 | 0.707205 |
| 四项平均 | 0.687791 | 0.675032 | −0.012759 | 0.247023 | 0.873851 | 0.504267 |

平均下降主要来自 GSE211862 零测。该配置与主干联合训练，没有执行 ReMasker 方案的十轮独立预训练。

该项只有一个主实验种子。表中的四个设置对应不同数据和协议，不能视作四次独立重复。

[分场景的基线和完整指标](../results/settings.md) · [逐靶分数](../data/targets.csv)

## 逐靶预测与曲线

下列链接打开各设置的第 1 组。其余各组见[完整图集](../gallery/README.md)。

[GSE90063 零测](../gallery/plots/GSE90063-zero-p1-input-s1905.png) · [GSE90063 全测](../gallery/plots/GSE90063-full-p1-input-s1905.png) · [GSE211862 零测](../gallery/plots/GSE211862-zero-p1-input-s1905.png) · [GSE211862 全测](../gallery/plots/GSE211862-full-p1-input-s1905.png)
