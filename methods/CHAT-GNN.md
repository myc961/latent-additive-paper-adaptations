# 05 · CHAT-GNN　条件图通道加权

[首页](../README.md) · [分场景结果](../results/settings.md) · [组合与拆分对照](../results/ablations.md) · [六种子复核](../results/seeds.md) · [强化学习与预训练](../methods/strategies.md) · [图和损失曲线](../gallery/README.md) · [复算](../data/README.md)

**按通道给相邻扰动条件分配权重。** 本次配置为 CHAT-GNN，改动位于扰动编码。

**参考论文**　[Channel-Attentive Graph Neural Networks](https://ieeexplore.ieee.org/document/10884168)，IEEE ICDM 2024。[上周的独立模型实验](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/CHAT-GNN.md)

## 从论文到本项目

CHAT-GNN 用通道注意力聚合邻居信息。这里把图节点换成实验条件，并依据三个靶点的开关建立条件图。

八个节点分别表示对照、A、B、C、AB、AC、BC、ABC。恰好相差一个靶点的节点相连，例如 AB 和 B。两层网络逐通道传递消息，查询节点与对照节点的表示之差加入扰动编码。连边只依赖标签。

**训练与选点**　逐细胞表达重建平方误差，主干按验证重建 MSE 选点。

[原始配置、公式与全部已跑种子的分数](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/CHAT-GNN.md) · [model.py](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/implementation/model.md) · [fit.py](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/implementation/fit.md) · [more_seeds/model.py](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/implementation/more_seeds-model.md) · [more_seeds/fit.py](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/implementation/more_seeds-fit.md)

## 与原版的配对比较

主表统一取种子 1905。下表的差值只比较同一列的 ATE-Pearson。

| 设置 | 原版 Pearson | 改后 Pearson | 变化 | 改后 ATE-R² | 改后 Top20 Pearson | 改后 Top20 R² |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 零测 | 0.679689 | 0.694702 | +0.015013 | 0.334838 | 0.918387 | 0.720535 |
| GSE90063 全测 | 0.626983 | 0.629492 | +0.002509 | 0.376894 | 0.894822 | 0.635846 |
| GSE211862 零测 | 0.638107 | 0.643082 | +0.004975 | 0.294431 | 0.808767 | 0.345691 |
| GSE211862 全测 | 0.806384 | 0.804820 | −0.001564 | 0.674038 | 0.934900 | 0.701586 |
| 四项平均 | 0.687791 | 0.693024 | +0.005233 | 0.420050 | 0.889219 | 0.600914 |

种子 1905 的主要增益来自 GSE90063 零测。扩展到六个种子后，三个上升、三个下降。附表的重连与仅保留自身消息两项对照可帮助判断边的作用。

这项改动还有[六种子复核](../results/seeds.md)。原版和改后均分分别为 0.688120、0.688294，平均差值 **+0.000173**，3/6 个种子的差值为正。

[分场景的基线和完整指标](../results/settings.md) · [逐靶分数](../data/targets.csv)

## 逐靶预测与曲线

下列链接打开各设置的第 1 组。其余各组见[完整图集](../gallery/README.md)。

[GSE90063 零测](../gallery/plots/GSE90063-zero-p1-graph-s1905.png) · [GSE90063 全测](../gallery/plots/GSE90063-full-p1-graph-s1905.png) · [GSE211862 零测](../gallery/plots/GSE211862-zero-p1-graph-s1905.png) · [GSE211862 全测](../gallery/plots/GSE211862-full-p1-graph-s1905.png)
