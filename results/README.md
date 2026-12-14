# 各组三靶与各还原方向的成绩

[首页](../README.md) · [分场景结果](../results/settings.md) · [组合与拆分对照](../results/ablations.md) · [六种子复核](../results/seeds.md) · [强化学习与预训练](../methods/strategies.md) · [图和损失曲线](../gallery/README.md) · [复算](../data/README.md)

按上周论文借鉴的九项单独改动、原版、两项新模块及其联合、固定等权对照及所有适用简单基线列出。单独比较用种子 1905。[新模块的六种子均分与曲线](../modules/README.md#plots)另列。每组分别评估三个单靶，再对三行的未取整分值作等权平均。

## GSE90063 零测

| 组号 | 三靶组合 | 四项得分与基线 | 预测及曲线 |
| --- | --- | --- | --- |
| 1 | Nfkb1+Stat1+Stat3 | [各靶与平均](triplets/GSE90063-zero-p1.md) | [整组对照](../gallery/GSE90063-zero.md#p1) |
| 2 | Nfkb1+Rel+Stat1 | [各靶与平均](triplets/GSE90063-zero-p2.md) | [整组对照](../gallery/GSE90063-zero.md#p2) |
| 3 | Nfkb1+Spi1+Stat1 | [各靶与平均](triplets/GSE90063-zero-p3.md) | [整组对照](../gallery/GSE90063-zero.md#p3) |
| 4 | Maff+Nfkb1+Stat1 | [各靶与平均](triplets/GSE90063-zero-p4.md) | [整组对照](../gallery/GSE90063-zero.md#p4) |

## GSE90063 全测

| 组号 | 三靶组合 | 四项得分与基线 | 预测及曲线 |
| --- | --- | --- | --- |
| 1 | Nfkb1+Stat1+Stat3 | [各靶与平均](triplets/GSE90063-full-p1.md) | [整组对照](../gallery/GSE90063-full.md#p1) |
| 2 | Nfkb1+Rel+Stat1 | [各靶与平均](triplets/GSE90063-full-p2.md) | [整组对照](../gallery/GSE90063-full.md#p2) |
| 3 | Nfkb1+Spi1+Stat1 | [各靶与平均](triplets/GSE90063-full-p3.md) | [整组对照](../gallery/GSE90063-full.md#p3) |
| 4 | Maff+Nfkb1+Stat1 | [各靶与平均](triplets/GSE90063-full-p4.md) | [整组对照](../gallery/GSE90063-full.md#p4) |

## GSE211862 零测

| 组号 | 三靶组合 | 四项得分与基线 | 预测及曲线 |
| --- | --- | --- | --- |
| 1 | Ascl1+Myod1+Pou5f1 | [各靶与平均](triplets/GSE211862-zero-p1.md) | [整组对照](../gallery/GSE211862-zero.md#p1) |
| 2 | Ascl1+Hnf1a+Pou5f1 | [各靶与平均](triplets/GSE211862-zero-p2.md) | [整组对照](../gallery/GSE211862-zero.md#p2) |
| 3 | Hnf1a+Myod1+Pou5f1 | [各靶与平均](triplets/GSE211862-zero-p3.md) | [整组对照](../gallery/GSE211862-zero.md#p3) |
| 4 | Ascl1+Hnf1a+Myod1 | [各靶与平均](triplets/GSE211862-zero-p4.md) | [整组对照](../gallery/GSE211862-zero.md#p4) |

## GSE211862 全测

| 组号 | 三靶组合 | 四项得分与基线 | 预测及曲线 |
| --- | --- | --- | --- |
| 1 | Ascl1+Myod1+Pou5f1 | [各靶与平均](triplets/GSE211862-full-p1.md) | [整组对照](../gallery/GSE211862-full.md#p1) |
| 2 | Ascl1+Hnf1a+Pou5f1 | [各靶与平均](triplets/GSE211862-full-p2.md) | [整组对照](../gallery/GSE211862-full.md#p2) |
| 3 | Hnf1a+Myod1+Pou5f1 | [各靶与平均](triplets/GSE211862-full-p3.md) | [整组对照](../gallery/GSE211862-full.md#p3) |
| 4 | Ascl1+Hnf1a+Myod1 | [各靶与平均](triplets/GSE211862-full-p4.md) | [整组对照](../gallery/GSE211862-full.md#p4) |
