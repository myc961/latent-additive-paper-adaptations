# 01 · ReMasker　掩码预训练

[首页](../README.md) · [分场景结果](../results/settings.md) · [组合与拆分对照](../results/ablations.md) · [六种子复核](../results/seeds.md) · [强化学习与预训练](../methods/strategies.md) · [图和损失曲线](../gallery/README.md) · [复算](../data/README.md)

**先遮挡表达值做去噪预训练，再还原单靶。** 本次配置为 Mask，改动位于主干训练之前。

**参考论文**　[ReMasker: Imputing Tabular Data with Masked Autoencoding](https://proceedings.iclr.cc/paper_files/paper/2024/hash/258d234a229d1612a565f9d9a63e3e80-Abstract-Conference.html)，ICLR 2024。[上周的独立模型实验](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/ReMasker.md)

## 从论文到本项目

ReMasker 用随机遮挡学习已观测变量之间的依赖。这里将这一训练目标移到细胞表达矩阵。

训练时按 20% 概率将表达值置零。表达编码器和解码器只在被遮挡位置计算均方误差，预训练 10 轮，再恢复扰动支路并整体微调。预训练另用种子 3905，同一主实验仍只计一次。

**训练与选点**　固定预训练 10 轮，只计被遮项误差。微调按细胞平均重建平方误差，每轮按验证重建 MSE 最低选点。

[原始配置、公式与全部已跑种子的分数](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/early-Mask.md) · [十模块消融/model.py](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/implementation/early-ten-model.md) · [十模块消融/fit.py](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/implementation/early-ten-fit.md)

## 与原版的配对比较

主表统一取种子 1905。下表的差值只比较同一列的 ATE-Pearson。

| 设置 | 原版 Pearson | 改后 Pearson | 变化 | 改后 ATE-R² | 改后 Top20 Pearson | 改后 Top20 R² |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 零测 | 0.679689 | 0.668610 | −0.011079 | 0.118277 | 0.912779 | 0.713813 |
| GSE90063 全测 | 0.626983 | 0.620312 | −0.006671 | 0.362005 | 0.892100 | 0.636584 |
| GSE211862 零测 | 0.638107 | 0.654112 | +0.016005 | 0.377816 | 0.808136 | 0.407239 |
| GSE211862 全测 | 0.806384 | 0.807619 | +0.001235 | 0.677166 | 0.932539 | 0.702214 |
| 四项平均 | 0.687791 | 0.687663 | −0.000128 | 0.383816 | 0.886389 | 0.614962 |

在 GSE211862 的两种设置下均提高，在 GSE90063 上均下降。四项均值接近原版，抵消了两个数据集方向相反的变化。

该项只有一个主实验种子。表中的四个设置对应不同数据和协议，不能视作四次独立重复。

[分场景的基线和完整指标](../results/settings.md) · [逐靶分数](../data/targets.csv)

## 逐靶预测与曲线

下列链接打开各设置的第 1 组。其余各组见[完整图集](../gallery/README.md)。

[GSE90063 零测](../gallery/plots/GSE90063-zero-p1-input-s1905.png) · [GSE90063 全测](../gallery/plots/GSE90063-full-p1-input-s1905.png) · [GSE211862 零测](../gallery/plots/GSE211862-zero-p1-input-s1905.png) · [GSE211862 全测](../gallery/plots/GSE211862-full-p1-input-s1905.png)

[单独查看预训练损失及与 Policy、Router 的比较](strategies.md)
