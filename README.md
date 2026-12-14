# LatentAdditive · 从三靶组合恢复单靶效应

[**九篇论文与周末改动对照**](#papers) · [原项目对应章节](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/origins.md#上周哪些论文进入了这次改进) · [强化学习与预训练](#training) · [逐靶成绩](results/README.md) · [预测与训练曲线](gallery/README.md) · [配置页](methods/catalog/README.md) · [代码节选](methods/implementation/README.md)

## 评分总表

上周第 11 项 **LatentAdditive** 是公共主干。主表列出借鉴上周九篇论文分别改动主干、训练或预测步骤后的成绩。左侧打开周末实验的原始配置，右侧打开参考论文。🟦 编号沿用[上周论文表](https://github.com/myc961/triplet-single-target-recovery-31/tree/242a016964e19dfebd79205663b4f61af85b877a#31-种方法总表)。

### ATE-Pearson ↑ · 每折 2,000 个基因

九项统一比较种子 **1905**，按四项均分降序排列。原版和六条简单基线在表尾。原始配置页按各自全部种子汇报，另见[六种子配对结果](results/seeds.md)。

| 方法或基线 | GSE90063 · 零测 | GSE90063 · 全测 | GSE211862 · 零测 | GSE211862 · 全测 | 四项均分 | 相对原版 | 参考来源 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [INR · 坐标残差校正](methods/catalog/INR.md) | 0.689555 | 0.648897 | 0.640236 | 0.807666 | 0.696588 | +0.008798 | 🟦 [03 TabINR](https://arxiv.org/abs/2510.01136) |
| [CHAT-GNN · 条件图通道加权](methods/catalog/CHAT-GNN.md) | 0.694702 | 0.629492 | 0.643082 | 0.804820 | 0.693024 | +0.005233 | 🟦 [05 CHAT-GNN](https://ieeexplore.ieee.org/document/10884168) |
| [TaylorNet · 多阶图滤波](methods/catalog/early-TaylorNet.md) | 0.688937 | 0.626538 | 0.643872 | 0.806142 | 0.691372 | +0.003582 | 🟦 [06 TaylorNet](https://doi.org/10.1016/j.neucom.2024.128358) |
| [GateSet · 靶点集合注意力](methods/catalog/early-GateSet.md) | 0.682142 | 0.625644 | 0.644321 | 0.807894 | 0.690000 | +0.002210 | 🟦 [18 Set Transformer](https://proceedings.mlr.press/v97/lee19d.html) |
| [Scale · 基因输入缩放](methods/catalog/early-Scale.md) | 0.686237 | 0.626815 | 0.636875 | 0.807139 | 0.689267 | +0.001476 | 🟦 [07 RealMLP](https://proceedings.neurips.cc/paper_files/paper/2024/hash/2ee1c87245956e3eaa71aaba5f5753eb-Abstract-Conference.html) |
| [Mask · 掩码预训练](methods/catalog/early-Mask.md) | 0.668610 | 0.620312 | 0.654112 | 0.807619 | 0.687663 | −0.000128 | 🟦 [01 ReMasker](https://proceedings.iclr.cc/paper_files/paper/2024/hash/258d234a229d1612a565f9d9a63e3e80-Abstract-Conference.html) |
| [Polynormer · 局部与全图注意力](methods/catalog/early-Polynormer.md) | 0.677418 | 0.624010 | 0.633643 | 0.804670 | 0.684935 | −0.002856 | 🟦 [04 Polynormer](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4ff87ac8f2f86bd471e25bed6eb69d77-Abstract-Conference.html) |
| [Retrieval · 近邻残差校正](methods/catalog/early-Retrieval.md) | 0.675201 | 0.619324 | 0.636762 | 0.805628 | 0.684229 | −0.003562 | 🟦 [08 TabR](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4ef594af0d9a519db8fb292452c461fa-Abstract-Conference.html) |
| [PMAE · 条件特征混合](methods/catalog/early-PMAE.md) | 0.675467 | 0.628777 | 0.590656 | 0.805228 | 0.675032 | −0.012759 | 🟦 [02 PMAE](https://ojs.aaai.org/index.php/AAAI/article/view/33967) |
| [LatentAdditive](methods/catalog/Base.md) | 0.679689 | 0.626983 | 0.638107 | 0.806384 | 0.687791 | 参照 | 🟦 [11 LatentAdditive](https://papers.nips.cc/paper_files/paper/2025/hash/8aee537279a66ced96319dfca3c00002-Abstract-Datasets_and_Benchmarks_Track.html) |
| 训练条件平均效应 | 0.632084 | 0.585246 | 0.406495 | 0.447598 | 0.517856 |  | — |
| 双靶减搭档 | 0.176190 | 0.163275 | 0.558353 | 0.548352 | 0.361542 |  | — |
| 三靶校正 | 0.136500 | 0.119930 | 0.518263 | 0.509715 | 0.321102 |  | — |
| 三靶减双靶 | −0.039530 | −0.025973 | 0.444668 | 0.436118 | 0.203821 |  | — |
| 可见单靶训练均值 | 不适用 | 0.621186 | 不适用 | 0.811095 | 不适用 |  | — |
| 零效应 | — | — | — | — | — |  | — |

[四种组合与十六项对照](results/ablations.md) · [分设置四项指标](results/settings.md) · [计分公式](results/formulas.md) · [原始配置分数](methods/catalog/scores.csv)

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
| [Policy](methods/catalog/early-Policy.md) | 0.680000 | 0.204504 | 0.917227 | 0.736576 |
| [Router](methods/catalog/early-Router.md) | 0.679951 | 0.204183 | 0.917212 | 0.736497 |
| [Polynormer](methods/Polynormer.md) | 0.677418 | 0.176950 | 0.914078 | 0.643843 |
| [PMAE](methods/PMAE.md) | 0.675467 | 0.254411 | 0.916317 | 0.722571 |
| [TabR](methods/TabR.md) | 0.675201 | 0.207219 | 0.912715 | 0.740451 |
| [ReMasker](methods/ReMasker.md) | 0.668610 | 0.118277 | 0.912779 | 0.713813 |
| [Uniform](methods/catalog/early-Uniform.md) | 0.573620 | 0.043619 | 0.895055 | 0.680423 |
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
| [Router](methods/catalog/early-Router.md) | 0.628477 | 0.373447 | 0.898583 | 0.645044 |
| [Policy](methods/catalog/early-Policy.md) | 0.628406 | 0.373323 | 0.898506 | 0.644924 |
| [RealMLP](methods/RealMLP.md) | 0.626815 | 0.368403 | 0.897667 | 0.640353 |
| [TaylorNet](methods/TaylorNet.md) | 0.626538 | 0.370189 | 0.890367 | 0.638617 |
| [Set Transformer](methods/SetTransformer.md) | 0.625644 | 0.369691 | 0.895647 | 0.632389 |
| [Polynormer](methods/Polynormer.md) | 0.624010 | 0.372508 | 0.894404 | 0.619010 |
| [ReMasker](methods/ReMasker.md) | 0.620312 | 0.362005 | 0.892100 | 0.636584 |
| [TabR](methods/TabR.md) | 0.619324 | 0.361421 | 0.880618 | 0.632758 |
| [Uniform](methods/catalog/early-Uniform.md) | 0.538317 | 0.234615 | 0.832238 | 0.514451 |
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
| [Router](methods/catalog/early-Router.md) | 0.641934 | 0.336836 | 0.798425 | 0.336030 |
| [Policy](methods/catalog/early-Policy.md) | 0.641865 | 0.335546 | 0.798362 | 0.335138 |
| [TabINR](methods/TabINR.md) | 0.640236 | 0.363425 | 0.803023 | 0.364294 |
| [RealMLP](methods/RealMLP.md) | 0.636875 | 0.287685 | 0.809858 | 0.363667 |
| [TabR](methods/TabR.md) | 0.636762 | 0.355554 | 0.805275 | 0.358689 |
| [Polynormer](methods/Polynormer.md) | 0.633643 | 0.100687 | 0.790239 | −0.008035 |
| [Uniform](methods/catalog/early-Uniform.md) | 0.624063 | 0.310882 | 0.789822 | 0.266693 |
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
| [Policy](methods/catalog/early-Policy.md) | 0.806706 | 0.676156 | 0.933789 | 0.711249 |
| [Router](methods/catalog/early-Router.md) | 0.806702 | 0.676078 | 0.933802 | 0.711383 |
| [TaylorNet](methods/TaylorNet.md) | 0.806142 | 0.673785 | 0.936974 | 0.695611 |
| [TabR](methods/TabR.md) | 0.805628 | 0.669550 | 0.935559 | 0.638855 |
| [PMAE](methods/PMAE.md) | 0.805228 | 0.671635 | 0.935758 | 0.707205 |
| [CHAT-GNN](methods/CHAT-GNN.md) | 0.804820 | 0.674038 | 0.934900 | 0.701586 |
| [Polynormer](methods/Polynormer.md) | 0.804670 | 0.672828 | 0.939974 | 0.721568 |
| [Uniform](methods/catalog/early-Uniform.md) | 0.747388 | 0.604385 | 0.915007 | 0.614489 |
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

<a id="papers"></a>

## 方法与论文总表

[上周评分表](https://github.com/myc961/latent-additive-recovery/tree/30554bcf9bbb400dde295086700486c5c6b4ecf1#previous-31)的“周末用途”一栏标出下列十项。第 11 项提供公共主干，其余九项分别启发了不同实验。下表列出每项思路对应的配置。是否提高分数，要看该配置与配对对照的实测差值。

| 原项目编号与方法 | 原论文 | 这次怎么用 | 本项目配置 |
| --- | --- | --- | --- |
| 🟦 [01 ReMasker](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/ReMasker.md) | [论文](https://proceedings.iclr.cc/paper_files/paper/2024/hash/258d234a229d1612a565f9d9a63e3e80-Abstract-Conference.html) | 遮挡部分表达值，先训练网络恢复被遮挡的值，再微调 | [Mask](methods/catalog/early-Mask.md) |
| 🟦 [02 PMAE](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/PMAE.md) | [论文](https://ojs.aaai.org/index.php/AAAI/article/view/33967) | 对同批次条件效应做掩码和特征混合，另测加入坐标校正头的版本 | [PMAE](methods/catalog/early-PMAE.md)、[PMAE_INR](methods/catalog/early-PMAE_INR.md) |
| 🟦 [03 TabINR](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/TabINR.md) | [论文](https://arxiv.org/abs/2510.01136) | 用训练特征和基因嵌入预测残差，比较有无正弦激活、基因标识和差分特征 | [INR](methods/catalog/INR.md)、[CHAT-GNN_INR](methods/catalog/CHAT-GNN_INR.md) |
| 🟦 [04 Polynormer](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/Polynormer.md) | [论文](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4ff87ac8f2f86bd471e25bed6eb69d77-Abstract-Conference.html) | 在八个扰动条件组成的图上结合局部乘性注意力和全图线性注意力 | [Polynormer](methods/catalog/early-Polynormer.md)、[Polynormer_INR](methods/catalog/early-Polynormer_INR.md) |
| 🟦 [05 CHAT-GNN](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/CHAT-GNN.md) | [论文](https://ieeexplore.ieee.org/document/10884168) | 按通道汇总邻居信息，比较真实连边、重连和仅保留自身的条件图 | [CHAT-GNN](methods/catalog/CHAT-GNN.md)、[CHAT-GNN_Rewired](methods/catalog/CHAT-GNN_Rewired.md)、[CHAT-GNN_Self](methods/catalog/CHAT-GNN_Self.md) |
| 🟦 [06 TaylorNet](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/TaylorNet.md) | [论文](https://doi.org/10.1016/j.neucom.2024.128358) | 用图拉普拉斯的不同阶数表示条件之间的关系 | [TaylorNet](methods/catalog/early-TaylorNet.md)、[TaylorNet_INR](methods/catalog/early-TaylorNet_INR.md) |
| 🟦 [07 RealMLP](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/RealMLP.md) | [论文](https://proceedings.neurips.cc/paper_files/paper/2024/hash/2ee1c87245956e3eaa71aaba5f5753eb-Abstract-Conference.html) | 在对照编码前给各基因增加可学习的缩放系数 | [Scale](methods/catalog/early-Scale.md)、[DeepScale](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/early-DeepScale.md) |
| 🟦 [08 TabR](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/TabR.md) | [论文](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4ef594af0d9a519db8fb292452c461fa-Abstract-Conference.html) | 用训练特征检索相近样本，距离与筛选规则由项目设定 | [Retrieval](methods/catalog/early-Retrieval.md) |
| 🟦 [11 PerturBench LatentAdditive](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/LatentAdditive.md) | [论文](https://papers.nips.cc/paper_files/paper/2025/hash/8aee537279a66ced96319dfca3c00002-Abstract-Datasets_and_Benchmarks_Track.html) | 共同起点。分别编码对照与扰动，将两者相加后解码 | [Base](methods/catalog/Base.md) |
| 🟦 [18 Set Transformer](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/SetTransformer.md) | [论文](https://proceedings.mlr.press/v97/lee19d.html) | 对活跃靶点做自注意力，或让查询靶读取条件集合中的信息 | [GateSet](methods/catalog/early-GateSet.md)、[Set001](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/Set001.md) |

[本次论文题名及发表信息](methods/README.md) · [逐项查看原项目配置和代码](methods/catalog/README.md)

<a id="training"></a>

## 强化学习与预训练

两项都做过。以下分数取自[单种子逐方向记录](results/exploration/single-seed.csv)，使用同一个主实验种子 1905。每个设置先对四组三靶各自的三个方向等权平均，再对四组等权平均。最后一列用未取整的四项均分减去同种子原版的均分。

| 方法与来源 | GSE90063 零测 | GSE90063 全测 | GSE211862 零测 | GSE211862 全测 | 平均 ATE-Pearson ↑ | 相对原版 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [🟦 11 原版](methods/catalog/Base.md) | 0.679689 | 0.626983 | 0.638107 | 0.806384 | 0.687791 | 参照 |
| [🟧 监督路由 Router](methods/catalog/early-Router.md) | 0.679951 | 0.628477 | 0.641934 | 0.806702 | 0.689266 | +0.001475 |
| [🟧 单步强化学习 Policy](methods/catalog/early-Policy.md) | 0.680000 | 0.628406 | 0.641865 | 0.806706 | 0.689244 | +0.001453 |
| [🟦 01 掩码预训练 Mask](methods/catalog/early-Mask.md) | 0.668610 | 0.620312 | 0.654112 | 0.807619 | 0.687663 | −0.000128 |

**🟧 Policy 用奖励来训练选择器。** 借鉴 [REINFORCE](https://link.springer.com/article/10.1007/BF00992696)，每次从四个候选中抽取一个，奖励为相对主干的平方误差降幅，预测时按概率加权。监督式 [Router](methods/catalog/early-Router.md) 则直接利用四个候选的误差。Policy 相对原版为 **+0.001453**，相对 Router 为 **−0.000022**。单种子结果不能说明策略梯度优于监督训练。[策略损失代码](methods/implementation/early-ten-heads.md)

**🟦 Mask 先去噪，再微调。** 沿用第 01 篇 ReMasker 的遮挡思路。以 20% 概率遮挡训练表达值，只对被遮挡位置算误差，预训练 10 轮后进入常规微调。预训练阶段单独固定随机种子 3905。相对同种子原版，GSE90063 两项均下降，GSE211862 两项均上升，四项平均变化 **−0.000128**。[去噪网络代码](methods/implementation/early-ten-model.md)


🟧 Router 是监督学习对照，借鉴 [Adaptive Mixtures of Local Experts](https://pubmed.ncbi.nlm.nih.gov/31141872/)。与 Policy 一起作为补充实验。🟦 Mask 已计入上方九项。

[本组训练目标与曲线](methods/strategies.md) · [原项目代码节选](methods/origins.md#training) · [固定等权对照](methods/catalog/early-Uniform.md)
