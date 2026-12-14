# 04 · Polynormer　局部与全图注意力

[首页](../README.md) · [分场景结果](../results/settings.md) · [组合与拆分对照](../results/ablations.md) · [六种子复核](../results/seeds.md) · [强化学习与预训练](../methods/strategies.md) · [图和损失曲线](../gallery/README.md) · [复算](../data/README.md)

**把局部邻居和全图信息合到同一条图分支。** 本次配置为 Polynormer，改动位于扰动编码。

**参考论文**　[Polynormer: Polynomial-Expressive Graph Transformer in Linear Time](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4ff87ac8f2f86bd471e25bed6eb69d77-Abstract-Conference.html)，ICLR 2024。[上周的独立模型实验](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/Polynormer.md)

## 从论文到本项目

Polynormer 将局部消息传递和全局注意力结合。这里检验相隔多个扰动标签的条件能否补充邻居信息。

在八节点条件图上依次执行两层局部乘性注意力和一层单头全图线性注意力。扣除对照节点表示后，结果加到扰动支路。图由条件标签构造。

**训练与选点**　按细胞平均重建平方误差，每轮按验证重建 MSE 最低选点。

[原始配置、公式与全部已跑种子的分数](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/early-Polynormer.md) · [图网络与PMAE消融/model.py](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/implementation/early-graph-model.md) · [图网络与PMAE消融/fit.py](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/implementation/early-graph-fit.md)

## 与原版的配对比较

主表统一取种子 1905。下表的差值只比较同一列的 ATE-Pearson。

| 设置 | 原版 Pearson | 改后 Pearson | 变化 | 改后 ATE-R² | 改后 Top20 Pearson | 改后 Top20 R² |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE90063 零测 | 0.679689 | 0.677418 | −0.002271 | 0.176950 | 0.914078 | 0.643843 |
| GSE90063 全测 | 0.626983 | 0.624010 | −0.002973 | 0.372508 | 0.894404 | 0.619010 |
| GSE211862 零测 | 0.638107 | 0.633643 | −0.004464 | 0.100687 | 0.790239 | −0.008035 |
| GSE211862 全测 | 0.806384 | 0.804670 | −0.001714 | 0.672828 | 0.939974 | 0.721568 |
| 四项平均 | 0.687791 | 0.684935 | −0.002856 | 0.330743 | 0.884674 | 0.494096 |

四种设置的分数都低于原版。与坐标校正合用的实验另列，比较时还需要看组合能否超过单独的坐标校正。

该项只有一个主实验种子。表中的四个设置对应不同数据和协议，不能视作四次独立重复。

[分场景的基线和完整指标](../results/settings.md) · [逐靶分数](../data/targets.csv)

## 逐靶预测与曲线

下列链接打开各设置的第 1 组。其余各组见[完整图集](../gallery/README.md)。

[GSE90063 零测](../gallery/plots/GSE90063-zero-p1-graph-s1905.png) · [GSE90063 全测](../gallery/plots/GSE90063-full-p1-graph-s1905.png) · [GSE211862 零测](../gallery/plots/GSE211862-zero-p1-graph-s1905.png) · [GSE211862 全测](../gallery/plots/GSE211862-full-p1-graph-s1905.png)
