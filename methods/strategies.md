# 强化学习与预训练 · 已完成的实验

**新论文**　[近五年 6 个可检验的方向](recent.md) · [单细胞预训练](recent.md#cytowave) · [单步奖励参照](recent.md#remax) · [单细胞强化学习](recent.md#c2s)

**实验出处**　[Policy 与 Router 的算法来源、Mask 的预训练来源](sources.md#historical) · [33 项逐条对照](sources.md#configs)

[首页](../README.md) · [文献与改动对照](origins.md) · [完整评分和基线](../results/settings.md) · [全部训练曲线](../gallery/README.md)

以下是已跑的历史配置。表中方法名链接到实验记录，论文链接指向实际借鉴的来源。以下分数取自[单种子逐方向记录](../results/exploration/single-seed.csv)，使用同一个主实验种子 1905。每个设置先对四组三靶各自的三个方向等权平均，再对四组等权平均。最后一列用未取整的四项均分减去同种子原版的均分。

| 已跑配置 | 实际借鉴的来源 | GSE90063 零测 | GSE90063 全测 | GSE211862 零测 | GSE211862 全测 | 平均 ATE-Pearson ↑ | 相对原版 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [🟦 11 原版](catalog/Base.md) | [PerturBench LatentAdditive](https://papers.nips.cc/paper_files/paper/2025/hash/8aee537279a66ced96319dfca3c00002-Abstract-Datasets_and_Benchmarks_Track.html)<br>Wu 等，2025 | 0.679689 | 0.626983 | 0.638107 | 0.806384 | 0.687791 | 参照 |
| [🟧 监督路由 Router](catalog/early-Router.md) | [门控专家混合](https://pubmed.ncbi.nlm.nih.gov/31141872/)<br>Jacobs 等，1991 | 0.679951 | 0.628477 | 0.641934 | 0.806702 | 0.689266 | +0.001475 |
| [🟧 单步强化学习 Policy](catalog/early-Policy.md) | [REINFORCE](https://link.springer.com/article/10.1007/BF00992696)<br>Williams，1992 | 0.680000 | 0.628406 | 0.641865 | 0.806706 | 0.689244 | +0.001453 |
| [🟦 01 掩码预训练 Mask](catalog/early-Mask.md) | [ReMasker](https://proceedings.iclr.cc/paper_files/paper/2024/hash/258d234a229d1612a565f9d9a63e3e80-Abstract-Conference.html)<br>Du 等，2024 | 0.668610 | 0.620312 | 0.654112 | 0.807619 | 0.687663 | −0.000128 |

**🟧 Policy 用奖励来训练选择器。** 借鉴 [REINFORCE](https://link.springer.com/article/10.1007/BF00992696)，每次从四个候选中抽取一个，奖励为相对主干的平方误差降幅，预测时按概率加权。监督式 [Router](catalog/early-Router.md) 则直接利用四个候选的误差。Policy 相对原版为 **+0.001453**，相对 Router 为 **−0.000022**。单种子结果不能说明策略梯度优于监督训练。[策略损失代码](implementation/early-ten-heads.md)

**🟦 Mask 先去噪，再微调。** 沿用第 01 篇 ReMasker 的遮挡思路。以 20% 概率遮挡训练表达值，只对被遮挡位置算误差，预训练 10 轮后进入常规微调。预训练阶段单独固定随机种子 3905。相对同种子原版，GSE90063 两项均下降，GSE211862 两项均上升，四项平均变化 **−0.000128**。[去噪网络](implementation/early-ten-model.md) · [预训练循环](implementation/early-ten-fit.md)

[监督路由 Router 的原始配置](catalog/early-Router.md) · [单步策略 Policy 的原始配置](catalog/early-Policy.md) · [掩码预训练 Mask 的原始配置](catalog/early-Mask.md) · [等权对照 Uniform](catalog/early-Uniform.md)

下列四种候选和具体奖励由本项目定义。候选可同时计算，因此可以直接比较抽样更新与完整误差监督。

## Policy 与 Router 如何学习

冻结原版的单靶效应预测 F。对每个基因构造四种候选。D 表示双靶减搭档的均值，T 表示三靶减互补双靶，M 表示三个双靶与一个三靶相对对照的平均效应。构造条件差值仅使用训练数据。

$$
a = \left(F,\ (F+D)/2,\ (F+T)/2,\ (F+M)/2\right).
$$

Router 与 Policy 使用相同的 10 维输入、24 单元 GELU 隐层和四路 Softmax。推断时均取四种候选的概率加权均值。Uniform 固定各占 1/4，直接对照平均本身的效果。令 y 表示训练效应，s 是原版训练残差的均方根，下限为 0.0001。

**Policy · 单步强化学习。** 灵感来自 [REINFORCE（1992）](https://link.springer.com/article/10.1007/BF00992696)。每次按概率抽取一个动作 j，对比它与原版的平方误差。动作降低误差时，奖励为正。此处只有一次选择，没有跨时间的状态转移。

$$
R_j = \frac{(F-y)^2-(a_j-y)^2}{s^2},\qquad
L_{\mathrm{Policy}} = -\operatorname{mean}(R_j\log p_j).
$$

**Router · 监督式对照。** 灵感来自 [Adaptive Mixtures of Local Experts（1991）](https://pubmed.ncbi.nlm.nih.gov/31141872/)。训练使用全部候选的平方误差，按当前概率加权。

$$
L_{\mathrm{Router}} = \operatorname{mean}\left(\sum_{j=1}^4 p_j (a_j-y)^2 /s^2\right).
$$

两者均以加权预测的验证 MSE 最低选轮。Policy 的训练目标可以为负，曲线接近零不能单独说明预测变好。Policy 较 Router 的均分差为 **−0.000022**，单次实验不足以判断策略学习更有优势。

[Policy](catalog/early-Policy.md) · [Router](catalog/early-Router.md) · [Uniform](catalog/early-Uniform.md) · [候选、路由器与训练代码](implementation/early-ten-heads.md)

## Mask 如何预训练

来源为 [ReMasker（2024）](https://proceedings.iclr.cc/paper_files/paper/2024/hash/258d234a229d1612a565f9d9a63e3e80-Abstract-Conference.html)。先以 20% 概率遮挡表达值，只在遮挡位置计算重建 MSE。预训练随机种子为 3905，固定训练 10 轮。随后恢复扰动分支，使用种子 1905 按照原任务整体微调，并依据验证集选择轮次。这里使用本折数据进行自监督预训练，不需要外部大模型权重。

[Mask 详细结果](ReMasker.md) · [预训练和微调实现](implementation/early-ten-fit.md) · [PMAE 的联合训练](PMAE.md)

## 同一组数据的预测和训练记录

GSE90063 第 1 组零测。每一行对应一个还原目标。第一张图的每幅散点图下方为相应训练阶段的预测误差。第二张图单列两种路由器的优化目标及 Mask 的预训练误差。

![原版、固定等权、监督式路由、策略梯度和掩码预训练的预测及损失](../gallery/plots/GSE90063-zero-p1-strategies-s1905.png)

![从左至右为 Policy 奖励损失、Router 期望损失和 Mask 遮挡重建误差](../gallery/plots/GSE90063-zero-p1-objectives-s1905.png)

| 设置 | 第 1 组 | 第 2 组 | 第 3 组 | 第 4 组 |
| --- | --- | --- | --- | --- |
| [GSE90063 零测](../gallery/GSE90063-zero.md) | [预测](../gallery/plots/GSE90063-zero-p1-strategies-s1905.png) · [训练目标](../gallery/plots/GSE90063-zero-p1-objectives-s1905.png) | [预测](../gallery/plots/GSE90063-zero-p2-strategies-s1905.png) · [训练目标](../gallery/plots/GSE90063-zero-p2-objectives-s1905.png) | [预测](../gallery/plots/GSE90063-zero-p3-strategies-s1905.png) · [训练目标](../gallery/plots/GSE90063-zero-p3-objectives-s1905.png) | [预测](../gallery/plots/GSE90063-zero-p4-strategies-s1905.png) · [训练目标](../gallery/plots/GSE90063-zero-p4-objectives-s1905.png) |
| [GSE90063 全测](../gallery/GSE90063-full.md) | [预测](../gallery/plots/GSE90063-full-p1-strategies-s1905.png) · [训练目标](../gallery/plots/GSE90063-full-p1-objectives-s1905.png) | [预测](../gallery/plots/GSE90063-full-p2-strategies-s1905.png) · [训练目标](../gallery/plots/GSE90063-full-p2-objectives-s1905.png) | [预测](../gallery/plots/GSE90063-full-p3-strategies-s1905.png) · [训练目标](../gallery/plots/GSE90063-full-p3-objectives-s1905.png) | [预测](../gallery/plots/GSE90063-full-p4-strategies-s1905.png) · [训练目标](../gallery/plots/GSE90063-full-p4-objectives-s1905.png) |
| [GSE211862 零测](../gallery/GSE211862-zero.md) | [预测](../gallery/plots/GSE211862-zero-p1-strategies-s1905.png) · [训练目标](../gallery/plots/GSE211862-zero-p1-objectives-s1905.png) | [预测](../gallery/plots/GSE211862-zero-p2-strategies-s1905.png) · [训练目标](../gallery/plots/GSE211862-zero-p2-objectives-s1905.png) | [预测](../gallery/plots/GSE211862-zero-p3-strategies-s1905.png) · [训练目标](../gallery/plots/GSE211862-zero-p3-objectives-s1905.png) | [预测](../gallery/plots/GSE211862-zero-p4-strategies-s1905.png) · [训练目标](../gallery/plots/GSE211862-zero-p4-objectives-s1905.png) |
| [GSE211862 全测](../gallery/GSE211862-full.md) | [预测](../gallery/plots/GSE211862-full-p1-strategies-s1905.png) · [训练目标](../gallery/plots/GSE211862-full-p1-objectives-s1905.png) | [预测](../gallery/plots/GSE211862-full-p2-strategies-s1905.png) · [训练目标](../gallery/plots/GSE211862-full-p2-objectives-s1905.png) | [预测](../gallery/plots/GSE211862-full-p3-strategies-s1905.png) · [训练目标](../gallery/plots/GSE211862-full-p3-objectives-s1905.png) | [预测](../gallery/plots/GSE211862-full-p4-strategies-s1905.png) · [训练目标](../gallery/plots/GSE211862-full-p4-objectives-s1905.png) |
