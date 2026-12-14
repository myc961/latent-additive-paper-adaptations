# 逐靶预测图与训练曲线

[首页](../README.md) · [分场景结果](../results/settings.md) · [组合与拆分对照](../results/ablations.md) · [六种子复核](../results/seeds.md) · [强化学习与预训练](../methods/strategies.md) · [图和损失曲线](../gallery/README.md) · [复算](../data/README.md)

先选数据集和测量条件，再选三靶组。每行对应一个还原方向，图上方显示 2,000 个基因与 Top20 的 Pearson 和 R²。散点图横轴为实测效应，纵轴为预测效应，虚线为两者相等。曲线横轴为轮次，深色圆点表示选中的轮次。

| 数据与设置 | 第 1 组 | 第 2 组 | 第 3 组 | 第 4 组 |
| --- | --- | --- | --- | --- |
| [GSE90063 零测](GSE90063-zero.md) | [对照图](GSE90063-zero.md#p1) | [对照图](GSE90063-zero.md#p2) | [对照图](GSE90063-zero.md#p3) | [对照图](GSE90063-zero.md#p4) |
| [GSE90063 全测](GSE90063-full.md) | [对照图](GSE90063-full.md#p1) | [对照图](GSE90063-full.md#p2) | [对照图](GSE90063-full.md#p3) | [对照图](GSE90063-full.md#p4) |
| [GSE211862 零测](GSE211862-zero.md) | [对照图](GSE211862-zero.md#p1) | [对照图](GSE211862-zero.md#p2) | [对照图](GSE211862-zero.md#p3) | [对照图](GSE211862-zero.md#p4) |
| [GSE211862 全测](GSE211862-full.md) | [对照图](GSE211862-full.md#p1) | [对照图](GSE211862-full.md#p2) | [对照图](GSE211862-full.md#p3) | [对照图](GSE211862-full.md#p4) |

[强化学习和预训练两张示例图](https://github.com/myc961/latent-additive-paper-adaptations/blob/7c930d0119c07afcc3aa3597fca9cb7d00788f29/methods/strategies.md) · [日志与停止依据](../learning-curves/README.md) · [四项评分](../results/settings.md)

## 示例 · GSE90063 第一组零测

![原版、固定等权、监督路由、单步策略与预训练](plots/GSE90063-zero-p1-strategies-s1905.png)
