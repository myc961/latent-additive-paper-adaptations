# LatentAdditive · 九篇论文的改动与实测结果

[强化学习与预训练](methods/strategies.md) · [逐组图与训练曲线](gallery/README.md) · [数据划分](protocol/README.md) · [复算说明](data/README.md)

从上周的 [31 种方法](https://github.com/myc961/triplet-single-target-recovery-31/tree/242a016964e19dfebd79205663b4f61af85b877a#完整评分表)中选出 **9 篇有明确改动记录的论文**。每次以第 11 项 [LatentAdditive](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/Base.md) 为起点，预测组合中一个靶点单独作用时的表达变化。

**单独加入时，TabINR 启发的残差校正提升最大。** 在九项都有记录的种子 1905 上，平均 ATE-Pearson 从 **0.687791** 升至 **0.696588**。改用全部六个配对种子核对，六次均提高，平均增量为 **+0.008398**。

## 九项单独改动 · ATE-Pearson ↑

点击论文名称查看原文，点击改动查看具体实现和实测分数。下表按四项均分从高到低排列。增量为同种子对比原版的绝对差，按未取整值计算。

| 上周论文 | 本次改动 | GSE90063 零测 | GSE90063 全测 | GSE211862 零测 | GSE211862 全测 | 四项均分 ↑ | 相对原版 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 03 · [TabINR](https://arxiv.org/abs/2510.01136) | [坐标残差校正](methods/TabINR.md) | 0.689555 | 0.648897 | 0.640236 | 0.807666 | **0.696588** | +0.008798 |
| 05 · [CHAT-GNN](https://ieeexplore.ieee.org/document/10884168) | [条件图通道加权](methods/CHAT-GNN.md) | 0.694702 | 0.629492 | 0.643082 | 0.804820 | **0.693024** | +0.005233 |
| 06 · [TaylorNet](https://doi.org/10.1016/j.neucom.2024.128358) | [多阶图滤波](methods/TaylorNet.md) | 0.688937 | 0.626538 | 0.643872 | 0.806142 | **0.691372** | +0.003582 |
| 18 · [Set Transformer](https://proceedings.mlr.press/v97/lee19d.html) | [靶点集合注意力](methods/SetTransformer.md) | 0.682142 | 0.625644 | 0.644321 | 0.807894 | **0.690000** | +0.002210 |
| 07 · [RealMLP](https://proceedings.neurips.cc/paper_files/paper/2024/hash/2ee1c87245956e3eaa71aaba5f5753eb-Abstract-Conference.html) | [基因输入缩放](methods/RealMLP.md) | 0.686237 | 0.626815 | 0.636875 | 0.807139 | **0.689267** | +0.001476 |
| 01 · [ReMasker](https://proceedings.iclr.cc/paper_files/paper/2024/hash/258d234a229d1612a565f9d9a63e3e80-Abstract-Conference.html) | [掩码预训练](methods/ReMasker.md) | 0.668610 | 0.620312 | 0.654112 | 0.807619 | **0.687663** | −0.000128 |
| 04 · [Polynormer](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4ff87ac8f2f86bd471e25bed6eb69d77-Abstract-Conference.html) | [局部与全图注意力](methods/Polynormer.md) | 0.677418 | 0.624010 | 0.633643 | 0.804670 | **0.684935** | −0.002856 |
| 08 · [TabR](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4ef594af0d9a519db8fb292452c461fa-Abstract-Conference.html) | [近邻残差校正](methods/TabR.md) | 0.675201 | 0.619324 | 0.636762 | 0.805628 | **0.684229** | −0.003562 |
| 02 · [PMAE](https://ojs.aaai.org/index.php/AAAI/article/view/33967) | [条件特征混合](methods/PMAE.md) | 0.675467 | 0.628777 | 0.590656 | 0.805228 | **0.675032** | −0.012759 |
| 11 · [LatentAdditive](https://papers.nips.cc/paper_files/paper/2025/hash/8aee537279a66ced96319dfca3c00002-Abstract-Datasets_and_Benchmarks_Track.html) | [原版参照](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/Base.md) | 0.679689 | 0.626983 | 0.638107 | 0.806384 | 0.687791 | 参照 |

四个分数分别来自两个数据集的零测与全测。零测隐藏目标单靶的训练和验证细胞。全测按条件约 70% 训练、15% 验证、15% 测试。每项先对同组三个还原方向等权平均，再平均四组。每个方向评估 2,000 个基因。

**5 项提高，4 项下降。** 除 TabINR 与 CHAT-GNN 外，其余七项只有一个种子的记录。CHAT-GNN 的单次增量为 +0.005233，换成六种子平均后为 +0.000173，其中三个种子提高。

## 强化学习与预训练

Policy 和 Router 共用相同的原版预测和四个候选。Mask 同时列在上方 ReMasker 一行，此处沿用同一次实验。全部使用种子 1905。

| 配置 | 做法 | GSE90063 零测 | GSE90063 全测 | GSE211862 零测 | GSE211862 全测 | 四项均分 ↑ | 相对原版 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Router](methods/strategies.md) | 监督式路由 | 0.679951 | 0.628477 | 0.641934 | 0.806702 | 0.689266 | +0.001475 |
| [Policy](methods/strategies.md) | 单步策略梯度 | 0.680000 | 0.628406 | 0.641865 | 0.806706 | 0.689244 | +0.001453 |
| [LatentAdditive](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/Base.md) | 原版参照 | 0.679689 | 0.626983 | 0.638107 | 0.806384 | 0.687791 | 参照 |
| [Mask](methods/ReMasker.md) | 掩码预训练 | 0.668610 | 0.620312 | 0.654112 | 0.807619 | 0.687663 | −0.000128 |
| [Uniform](methods/strategies.md) | 固定等权 | 0.573620 | 0.538317 | 0.624063 | 0.747388 | 0.620847 | −0.066944 |

Policy 的均分较原版增加 **+0.001453**，与监督式 Router 相差 **−0.000022**。Mask 在 GSE211862 的零测、全测均有提高，在 GSE90063 的两项均有下降。当前记录只支持单个种子下的比较。

[原论文、训练目标与实现](methods/strategies.md) · [四项评分和基线](results/settings.md) · [四组逐靶分数](results/README.md)

### 全部指标与基线

展开任一设置查看 ATE-Pearson、ATE-R²、Top20 Pearson 和 Top20 R²。零测有五条适用基线，全测有六条。

<details>
<summary>GSE90063 零测　·　查看完整评分表</summary>

[各组散点图、单靶得分和训练曲线](gallery/GSE90063-zero.md)

| 改动或基线 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
| --- | ---: | ---: | ---: | ---: |
| [CHAT-GNN](methods/CHAT-GNN.md) | 0.694702 | 0.334838 | 0.918387 | 0.720535 |
| [TabINR](methods/TabINR.md) | 0.689555 | 0.224661 | 0.920889 | 0.736656 |
| [TaylorNet](methods/TaylorNet.md) | 0.688937 | 0.235201 | 0.913925 | 0.728152 |
| [RealMLP](methods/RealMLP.md) | 0.686237 | 0.212326 | 0.916843 | 0.730510 |
| [Set Transformer](methods/SetTransformer.md) | 0.682142 | 0.185434 | 0.917373 | 0.725451 |
| [Policy](methods/strategies.md) | 0.680000 | 0.204504 | 0.917227 | 0.736576 |
| [Router](methods/strategies.md) | 0.679951 | 0.204183 | 0.917212 | 0.736497 |
| [Polynormer](methods/Polynormer.md) | 0.677418 | 0.176950 | 0.914078 | 0.643843 |
| [PMAE](methods/PMAE.md) | 0.675467 | 0.254411 | 0.916317 | 0.722571 |
| [TabR](methods/TabR.md) | 0.675201 | 0.207219 | 0.912715 | 0.740451 |
| [ReMasker](methods/ReMasker.md) | 0.668610 | 0.118277 | 0.912779 | 0.713813 |
| [Uniform](methods/strategies.md) | 0.573620 | 0.043619 | 0.895055 | 0.680423 |
| **原版 LatentAdditive** | 0.679689 | 0.203974 | 0.917247 | 0.736569 |
| 基线 · 训练条件平均效应 | 0.632084 | −0.140111 | 0.904821 | 0.662300 |
| 基线 · 双靶减搭档 | 0.176190 | −1.045752 | 0.644470 | 0.376325 |
| 基线 · 三靶减双靶 | −0.039530 | −8.606235 | −0.224433 | −2.944869 |
| 基线 · 三靶校正 | 0.136500 | −13.108274 | 0.568074 | −2.301454 |
| 基线 · 零效应 | — | −0.037748 | — | −0.227270 |

</details>

<details>
<summary>GSE90063 全测　·　查看完整评分表</summary>

[各组散点图、单靶得分和训练曲线](gallery/GSE90063-full.md)

| 改动或基线 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
| --- | ---: | ---: | ---: | ---: |
| [TabINR](methods/TabINR.md) | 0.648897 | 0.402376 | 0.899470 | 0.663345 |
| [CHAT-GNN](methods/CHAT-GNN.md) | 0.629492 | 0.376894 | 0.894822 | 0.635846 |
| [PMAE](methods/PMAE.md) | 0.628777 | 0.373739 | 0.891580 | 0.635766 |
| [Router](methods/strategies.md) | 0.628477 | 0.373447 | 0.898583 | 0.645044 |
| [Policy](methods/strategies.md) | 0.628406 | 0.373323 | 0.898506 | 0.644924 |
| [RealMLP](methods/RealMLP.md) | 0.626815 | 0.368403 | 0.897667 | 0.640353 |
| [TaylorNet](methods/TaylorNet.md) | 0.626538 | 0.370189 | 0.890367 | 0.638617 |
| [Set Transformer](methods/SetTransformer.md) | 0.625644 | 0.369691 | 0.895647 | 0.632389 |
| [Polynormer](methods/Polynormer.md) | 0.624010 | 0.372508 | 0.894404 | 0.619010 |
| [ReMasker](methods/ReMasker.md) | 0.620312 | 0.362005 | 0.892100 | 0.636584 |
| [TabR](methods/TabR.md) | 0.619324 | 0.361421 | 0.880618 | 0.632758 |
| [Uniform](methods/strategies.md) | 0.538317 | 0.234615 | 0.832238 | 0.514451 |
| **原版 LatentAdditive** | 0.626983 | 0.372291 | 0.898504 | 0.645262 |
| 基线 · 训练条件平均效应 | 0.585246 | 0.119293 | 0.844148 | 0.658458 |
| 基线 · 可见单靶训练均值 | 0.621186 | 0.350298 | 0.869718 | 0.651166 |
| 基线 · 双靶减搭档 | 0.163275 | −0.652599 | 0.436598 | 0.100400 |
| 基线 · 三靶减双靶 | −0.025973 | −5.336829 | −0.198212 | −2.350569 |
| 基线 · 三靶校正 | 0.119930 | −8.115820 | 0.467186 | −1.432607 |
| 基线 · 零效应 | — | −0.060139 | — | −0.483107 |

</details>

<details>
<summary>GSE211862 零测　·　查看完整评分表</summary>

[各组散点图、单靶得分和训练曲线](gallery/GSE211862-zero.md)

| 改动或基线 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
| --- | ---: | ---: | ---: | ---: |
| [ReMasker](methods/ReMasker.md) | 0.654112 | 0.377816 | 0.808136 | 0.407239 |
| [Set Transformer](methods/SetTransformer.md) | 0.644321 | 0.345854 | 0.807726 | 0.393364 |
| [TaylorNet](methods/TaylorNet.md) | 0.643872 | 0.324296 | 0.805334 | 0.353652 |
| [CHAT-GNN](methods/CHAT-GNN.md) | 0.643082 | 0.294431 | 0.808767 | 0.345691 |
| [Router](methods/strategies.md) | 0.641934 | 0.336836 | 0.798425 | 0.336030 |
| [Policy](methods/strategies.md) | 0.641865 | 0.335546 | 0.798362 | 0.335138 |
| [TabINR](methods/TabINR.md) | 0.640236 | 0.363425 | 0.803023 | 0.364294 |
| [RealMLP](methods/RealMLP.md) | 0.636875 | 0.287685 | 0.809858 | 0.363667 |
| [TabR](methods/TabR.md) | 0.636762 | 0.355554 | 0.805275 | 0.358689 |
| [Polynormer](methods/Polynormer.md) | 0.633643 | 0.100687 | 0.790239 | −0.008035 |
| [Uniform](methods/strategies.md) | 0.624063 | 0.310882 | 0.789822 | 0.266693 |
| [PMAE](methods/PMAE.md) | 0.590656 | −0.311695 | 0.751749 | −0.048472 |
| **原版 LatentAdditive** | 0.638107 | 0.336126 | 0.798221 | 0.339610 |
| 基线 · 训练条件平均效应 | 0.406495 | −2.640727 | 0.637065 | −1.403362 |
| 基线 · 双靶减搭档 | 0.558353 | 0.226082 | 0.662218 | 0.318596 |
| 基线 · 三靶减双靶 | 0.444668 | −0.130746 | 0.612004 | 0.013022 |
| 基线 · 三靶校正 | 0.518263 | −0.690420 | 0.624765 | 0.216338 |
| 基线 · 零效应 | — | −0.133910 | — | −0.948300 |

</details>

<details>
<summary>GSE211862 全测　·　查看完整评分表</summary>

[各组散点图、单靶得分和训练曲线](gallery/GSE211862-full.md)

| 改动或基线 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
| --- | ---: | ---: | ---: | ---: |
| [Set Transformer](methods/SetTransformer.md) | 0.807894 | 0.676287 | 0.934563 | 0.715629 |
| [TabINR](methods/TabINR.md) | 0.807666 | 0.676767 | 0.934987 | 0.691224 |
| [ReMasker](methods/ReMasker.md) | 0.807619 | 0.677166 | 0.932539 | 0.702214 |
| [RealMLP](methods/RealMLP.md) | 0.807139 | 0.674880 | 0.935787 | 0.711448 |
| [Policy](methods/strategies.md) | 0.806706 | 0.676156 | 0.933789 | 0.711249 |
| [Router](methods/strategies.md) | 0.806702 | 0.676078 | 0.933802 | 0.711383 |
| [TaylorNet](methods/TaylorNet.md) | 0.806142 | 0.673785 | 0.936974 | 0.695611 |
| [TabR](methods/TabR.md) | 0.805628 | 0.669550 | 0.935559 | 0.638855 |
| [PMAE](methods/PMAE.md) | 0.805228 | 0.671635 | 0.935758 | 0.707205 |
| [CHAT-GNN](methods/CHAT-GNN.md) | 0.804820 | 0.674038 | 0.934900 | 0.701586 |
| [Polynormer](methods/Polynormer.md) | 0.804670 | 0.672828 | 0.939974 | 0.721568 |
| [Uniform](methods/strategies.md) | 0.747388 | 0.604385 | 0.915007 | 0.614489 |
| **原版 LatentAdditive** | 0.806384 | 0.674470 | 0.934449 | 0.713165 |
| 基线 · 训练条件平均效应 | 0.447598 | −1.139946 | 0.637623 | −2.297972 |
| 基线 · 可见单靶训练均值 | 0.811095 | 0.669247 | 0.937983 | 0.643931 |
| 基线 · 双靶减搭档 | 0.548352 | 0.306101 | 0.574714 | −0.245515 |
| 基线 · 三靶减双靶 | 0.436118 | 0.003516 | 0.550160 | −2.024906 |
| 基线 · 三靶校正 | 0.509715 | −0.338096 | 0.531059 | −0.021179 |
| 基线 · 零效应 | — | −0.062139 | — | −9.283848 |

</details>

## 预测结果与训练曲线

![九项改动在四种设置下相对同种子原版的 ATE-Pearson 变化](results/change.png)

| 数据与设置 | 三靶组合与单靶得分 | 预测与损失 | 奖励与预训练 |
| --- | --- | --- | --- |
| [GSE90063 零测](gallery/GSE90063-zero.md) | [第 1 组](results/triplets/GSE90063-zero-p1.md) · [第 2 组](results/triplets/GSE90063-zero-p2.md) · [第 3 组](results/triplets/GSE90063-zero-p3.md) · [第 4 组](results/triplets/GSE90063-zero-p4.md) | [第 1 组对比](gallery/plots/GSE90063-zero-p1-strategies-s1905.png) | [第 1 组目标曲线](gallery/plots/GSE90063-zero-p1-objectives-s1905.png) |
| [GSE90063 全测](gallery/GSE90063-full.md) | [第 1 组](results/triplets/GSE90063-full-p1.md) · [第 2 组](results/triplets/GSE90063-full-p2.md) · [第 3 组](results/triplets/GSE90063-full-p3.md) · [第 4 组](results/triplets/GSE90063-full-p4.md) | [第 1 组对比](gallery/plots/GSE90063-full-p1-strategies-s1905.png) | [第 1 组目标曲线](gallery/plots/GSE90063-full-p1-objectives-s1905.png) |
| [GSE211862 零测](gallery/GSE211862-zero.md) | [第 1 组](results/triplets/GSE211862-zero-p1.md) · [第 2 组](results/triplets/GSE211862-zero-p2.md) · [第 3 组](results/triplets/GSE211862-zero-p3.md) · [第 4 组](results/triplets/GSE211862-zero-p4.md) | [第 1 组对比](gallery/plots/GSE211862-zero-p1-strategies-s1905.png) | [第 1 组目标曲线](gallery/plots/GSE211862-zero-p1-objectives-s1905.png) |
| [GSE211862 全测](gallery/GSE211862-full.md) | [第 1 组](results/triplets/GSE211862-full-p1.md) · [第 2 组](results/triplets/GSE211862-full-p2.md) · [第 3 组](results/triplets/GSE211862-full-p3.md) · [第 4 组](results/triplets/GSE211862-full-p4.md) | [第 1 组对比](gallery/plots/GSE211862-full-p1-strategies-s1905.png) | [第 1 组目标曲线](gallery/plots/GSE211862-full-p1-objectives-s1905.png) |

[全部图集](gallery/README.md) · [每轮训练与验证记录](learning-curves/README.md) · [六个种子复核](results/seeds.md) · [四种组合和十六项对照](results/ablations.md)

## 数据与复算

本页沿用[原实验项目](https://github.com/myc961/latent-additive-recovery/tree/30554bcf9bbb400dde295086700486c5c6b4ecf1)的冻结结果与记录。上周的[独立方法评分表](https://github.com/myc961/latent-additive-recovery/tree/30554bcf9bbb400dde295086700486c5c6b4ecf1#previous-31)用于追溯来源。本页分数衡量各项改动加入 LatentAdditive 后的表现。

[细胞数与数据划分](protocol/README.md) · [评分和基线公式](results/formulas.md) · [实现与代码出处](training/README.md) · [逐靶分数与核验脚本](data/README.md) · [核验记录](VERIFICATION.md)

## 方法与论文总表

| 原编号与方法 | 论文 | 出处 | 改在何处 | 借鉴内容 |
| --- | --- | --- | --- | --- |
| 01 · [ReMasker](methods/ReMasker.md) | [ReMasker: Imputing Tabular Data with Masked Autoencoding](https://proceedings.iclr.cc/paper_files/paper/2024/hash/258d234a229d1612a565f9d9a63e3e80-Abstract-Conference.html) | ICLR 2024 | 主干训练之前 | 先遮挡表达值做去噪预训练，再还原单靶 |
| 02 · [PMAE](methods/PMAE.md) | [To Predict or Not to Predict? Proportionally Masked Autoencoders for Tabular Data Imputation](https://ojs.aaai.org/index.php/AAAI/article/view/33967) | AAAI 2025 | 扰动编码 | 遮住待预测条件，用其他条件的效应辅助编码 |
| 03 · [TabINR](methods/TabINR.md) | [TabINR: An Implicit Neural Representation Framework for Tabular Data Imputation](https://arxiv.org/abs/2510.01136) | arXiv 2025<br>预印本 | 预测之后 | 把基因当作坐标，预测原版还差多少 |
| 04 · [Polynormer](methods/Polynormer.md) | [Polynormer: Polynomial-Expressive Graph Transformer in Linear Time](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4ff87ac8f2f86bd471e25bed6eb69d77-Abstract-Conference.html) | ICLR 2024 | 扰动编码 | 把局部邻居和全图信息合到同一条图分支 |
| 05 · [CHAT-GNN](methods/CHAT-GNN.md) | [Channel-Attentive Graph Neural Networks](https://ieeexplore.ieee.org/document/10884168) | IEEE ICDM 2024 | 扰动编码 | 按通道给相邻扰动条件分配权重 |
| 06 · [TaylorNet](methods/TaylorNet.md) | [TaylorNet: A novel approach for spectral filter learning on graph data](https://doi.org/10.1016/j.neucom.2024.128358) | Neurocomputing<br>2024 | 扰动编码 | 在条件图上学习不同阶数的邻居信息 |
| 07 · [RealMLP](methods/RealMLP.md) | [Better by default: Strong pre-tuned MLPs and boosted trees on tabular data](https://proceedings.neurips.cc/paper_files/paper/2024/hash/2ee1c87245956e3eaa71aaba5f5753eb-Abstract-Conference.html) | NeurIPS 2024 | 对照编码之前 | 让每个基因有独立的输入缩放系数 |
| 08 · [TabR](methods/TabR.md) | [TabR: Tabular Deep Learning Meets Nearest Neighbors](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4ef594af0d9a519db8fb292452c461fa-Abstract-Conference.html) | ICLR 2024 | 预测之后 | 借用相似训练记录的残差校正预测 |
| 18 · [Set Transformer](methods/SetTransformer.md) | [Set Transformer: A Framework for Attention-based Permutation-Invariant Neural Networks](https://proceedings.mlr.press/v97/lee19d.html) | ICML 2019 | 扰动编码 | 让同时出现的靶点彼此分配注意力 |

[主干 LatentAdditive 所在论文](https://papers.nips.cc/paper_files/paper/2025/hash/8aee537279a66ced96319dfca3c00002-Abstract-Datasets_and_Benchmarks_Track.html) · [Policy 和 Router 的出处](methods/strategies.md) · [完整配置索引](data/configurations.csv)
