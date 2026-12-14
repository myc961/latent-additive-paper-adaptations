# NoContrast · 早期试验

[配置索引](README.md) · [同类比较](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/group-early.md) · [分数总表](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/results/exploration/supplement.md) · [评价公式](../../results/formulas.md)

[**早期初筛 · 1 个种子（1905）**](../../protocol/seeds.md)　直接组合特征是否是校正收益的必要条件？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | 冻结原版 LatentAdditive，复用种子 1905 的预测。 |
| 模块与开关 | 屏蔽六列 → 拼接基因嵌入 → 正弦校正。 |
| 改动位置与计算 | 对标准化后的六列直接组合特征置零，只保留主干单靶预测、对照均值与标准差、主干对照预测。主干仍见组合。 |
| 计算式或目标 | ŷ = F + s·INR(x屏蔽, 基因编号) |
| 训练、校准与选点 | 按训练残差均方根归一化平方误差，按可见单靶验证 MSE 最低选点，最多 160 轮，耐心 20 轮。 |
| [文献来源](../origins.md) | 🟦 上周沿用 · 03 TabINR |
| [参考文献](../sources.md#configs) | **03 TabINR**　Ochs 等，[TabINR: An Implicit Neural Representation Framework for Tabular Data Imputation](https://arxiv.org/abs/2510.01136)（arXiv 2025 预印本） |
| 从原文借用 | 用坐标和隐式神经函数建模表格数值。 |
| 本项目设置 | 把校正头的六项标准化组合特征置零。主干仍使用组合数据。 |
| 共同主干 | [PerturBench 的 LatentAdditive](../sources.md#ref11) · [原版实验](Base.md) |
| 设计性质 | 组合特征消融 |

**相关配置**　[INR](INR.md) · [LatentAdditive (Base)](Base.md)

## 实验结果

早期只运行一个种子。与六种子主表中的配置比较时，下表只取对方的 1905 号种子。

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。最后一列使用与本项完全对应的种子、方向和测量设置。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 | Δ [INR](INR.md) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.689550 | 0.217781 | 0.919886 | 0.731511 | +0.009862 | −0.000004 |
| GSE90063 · 全测 | 0.648809 | 0.403538 | 0.899743 | 0.664911 | +0.021825 | −0.000088 |
| GSE211862 · 零测 | 0.639470 | 0.362985 | 0.800732 | 0.361505 | +0.001363 | −0.000766 |
| GSE211862 · 全测 | 0.807301 | 0.677617 | 0.935600 | 0.720348 | +0.000917 | −0.000365 |
| **四项等权平均** | **0.696282** | **0.415480** | **0.888990** | **0.619569** | **+0.008492** | **−0.000306** |

与 [INR](INR.md) 逐方向比较，在 48 个方向中，26 个更高、21 个更低、1 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[十模块消融/NoContrast.py](../implementation/early-ten-NoContrast.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [原始方向分数](../../results/exploration/single-seed.csv)

原始分数表按 `NoContrast` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
