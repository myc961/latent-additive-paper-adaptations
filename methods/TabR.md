# 08 · TabR　近邻残差校正

[首页](../README.md) · [分场景结果](../results/settings.md) · [组合与拆分对照](../results/ablations.md) · [六种子复核](../results/seeds.md) · [强化学习与预训练](../methods/strategies.md) · [图和损失曲线](../gallery/README.md) · [复算](../data/README.md)

**借用相似训练记录的残差校正预测。** 本次配置为 Retrieval，改动位于预测之后。

**参考论文**　[TabR: Tabular Deep Learning Meets Nearest Neighbors](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4ef594af0d9a519db8fb292452c461fa-Abstract-Conference.html)，ICLR 2024。[上周的独立模型实验](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/TabR.md)

## 从论文到本项目

TabR 提供按相似样本检索的思路。本项目自行设定距离、过滤与加权规则。

冻结原版预测。对 10 维标准化特征检索 16 个邻居，筛选后最多保留最近 8 个。全测排除同靶同基因记录。使用负距离平方的指数来加权邻居残差，并将加权结果加回原版。

**训练与选点**　固定检索规则，无新增参数或验证选点。

[原始配置、公式与全部已跑种子的分数](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/early-Retrieval.md) · [十模块消融/heads.py](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/implementation/early-ten-heads.md)

## 与原版的配对比较

主表统一取种子 1905。下表的差值只比较同一列的 ATE-Pearson。

| 设置 | 原版 Pearson | 改后 Pearson | 变化 | 改后 ATE-R² | 改后 Top20 Pearson | 改后 Top20 R² |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 零测 | 0.679689 | 0.675201 | −0.004488 | 0.207219 | 0.912715 | 0.740451 |
| GSE90063 全测 | 0.626983 | 0.619324 | −0.007659 | 0.361421 | 0.880618 | 0.632758 |
| GSE211862 零测 | 0.638107 | 0.636762 | −0.001345 | 0.355554 | 0.805275 | 0.358689 |
| GSE211862 全测 | 0.806384 | 0.805628 | −0.000756 | 0.669550 | 0.935559 | 0.638855 |
| 四项平均 | 0.687791 | 0.684229 | −0.003562 | 0.398436 | 0.883542 | 0.592688 |

四项分数都下降。这一配置只使用检索规则，没有新增可训练参数，因此没有独立的近邻训练损失曲线。

该项只有一个主实验种子。表中的四个设置对应不同数据和协议，不能视作四次独立重复。

[分场景的基线和完整指标](../results/settings.md) · [逐靶分数](../data/targets.csv)

## 逐靶预测与曲线

下列链接打开各设置的第 1 组。其余各组见[完整图集](../gallery/README.md)。

[GSE90063 零测](../gallery/plots/GSE90063-zero-p1-input-s1905.png) · [GSE90063 全测](../gallery/plots/GSE90063-full-p1-input-s1905.png) · [GSE211862 零测](../gallery/plots/GSE211862-zero-p1-input-s1905.png) · [GSE211862 全测](../gallery/plots/GSE211862-full-p1-input-s1905.png)
