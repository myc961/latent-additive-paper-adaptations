# Policy · 早期试验

**单步强化学习 · REINFORCE**　[已跑实验与公式](https://github.com/myc961/latent-additive-paper-adaptations/blob/7c930d0119c07afcc3aa3597fca9cb7d00788f29/methods/strategies.md) · [已跑配置的论文依据](../sources.md#historical) · [近五年候选，待验证](../recent.md)

[配置索引](README.md) · [同类比较](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/group-early.md) · [分数总表](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/results/exploration/supplement.md) · [评价公式](../../results/formulas.md)

[**早期初筛 · 1 个种子（1905）**](../../protocol/seeds.md)　单次抽选候选得到的奖励能否替代完整误差监督？

| 设计项 | 说明 |
| --- | --- |
| 模型起点 | 冻结原版 LatentAdditive，复用种子 1905 的预测。 |
| 模块与开关 | 与 Router 共用候选和路由器结构 → 按概率抽一个动作 → 单步策略梯度。 |
| 改动位置与计算 | 候选为主干 F，以及 F 分别与双靶减搭档、三靶减双靶、四种组合均值各取半的三种预测。奖励为相对 F 的平方误差降幅。推断取概率加权均值。 |
| 计算式或目标 | L = −均值(归一化奖励 × log p所选动作) |
| 训练、校准与选点 | 用抽样动作的奖励更新策略，按加权预测的验证 MSE 最低选点。 |
| [文献来源](../origins.md) | 🟧 本轮新增 · REINFORCE |
| 训练方式 | 单步强化学习，按动作奖励更新。[同种子比较与代码](https://github.com/myc961/latent-additive-paper-adaptations/blob/7c930d0119c07afcc3aa3597fca9cb7d00788f29/methods/origins.md#training) |
| [参考文献](../sources.md#configs) | **REINFORCE**　Williams，[Simple statistical gradient-following algorithms for connectionist reinforcement learning](https://link.springer.com/article/10.1007/BF00992696)（Machine Learning 8, 229–256 (1992)） |
| 从原文借用 | 从策略分布抽样，用奖励和所选动作的对数概率更新策略。 |
| 本项目设置 | Policy 每次抽一种候选，以相对原版的平方误差改善为奖励，推断时对四个候选按概率加权。 |
| 共同主干 | [PerturBench 的 LatentAdditive](../sources.md#ref11) · [原版实验](Base.md) |
| 设计性质 | 单步策略学习对照 |

**相关配置**　[Router](early-Router.md) · [LatentAdditive (Base)](Base.md)

## 实验结果

早期只运行一个种子。与六种子主表中的配置比较时，下表只取对方的 1905 号种子。

各项先按靶点和种子独立评分，再等权平均。Δ 为 ATE-Pearson 的绝对差，使用未取整记录。最后一列使用与本项完全对应的种子、方向和测量设置。

| 设置 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ | Δ 原版 | Δ [Router](early-Router.md) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 · 零测 | 0.680000 | 0.204504 | 0.917227 | 0.736576 | +0.000311 | +0.000048 |
| GSE90063 · 全测 | 0.628406 | 0.373323 | 0.898506 | 0.644924 | +0.001423 | −0.000071 |
| GSE211862 · 零测 | 0.641865 | 0.335546 | 0.798362 | 0.335138 | +0.003758 | −0.000069 |
| GSE211862 · 全测 | 0.806706 | 0.676156 | 0.933789 | 0.711249 | +0.000322 | +0.000004 |
| **四项等权平均** | **0.689244** | **0.397382** | **0.886971** | **0.606972** | **+0.001453** | **−0.000022** |

与 [Router](early-Router.md) 逐方向比较，在 48 个方向中，26 个更高、22 个更低、0 个近似持平。按同一方向的平均差判断，差的绝对值不超过 0.000001 计为持平。方向间可能共享细胞。这是描述性比较。

## 实现与数据

[十模块消融/heads.py](../implementation/early-ten-heads.md)

[配置计算明细](scores.csv) · [评分核验](../../VERIFICATION.md) · [原始方向分数](../../results/exploration/single-seed.csv)

原始分数表按 `Policy` 检索。代码链接为原脚本中对应计算的节选。论文链接说明设计思路，项目内的组合编号不表示原文独立提出了这一整套配置。
