# LatentAdditive · 从三靶组合恢复单靶效应

[**上周 31 种方法完整评分表**](#previous-31) · [**九篇论文与周末改动对照**](#papers) · [原项目对应章节](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/origins.md#上周哪些论文进入了这次改进) · [已跑强化学习与预训练](#training) · [逐靶成绩](results/README.md) · [预测与训练曲线](gallery/README.md) · [配置页](methods/catalog/README.md) · [代码节选](methods/implementation/README.md)

[**近五年新方案 · 3 篇强化学习和 3 篇预训练**](#recent) · [**33 项已跑配置与原论文逐条对照**](methods/sources.md) · [奖励与预训练公式](methods/strategies.md)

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

<a id="previous-31"></a>

## 上周 31 种方法完整评分表

**上周有 9 篇论文为周末的改进提供了模块思路，另有 1 篇提供公共主干。** 🟦 后的数字沿用上周论文编号。点击方法名可查看上周的结果与训练记录，点击“周末用途”可查看对应改动和实验结果。用途栏留空表示现有记录未将该方法列为直接来源。

- **表格模型**　01 ReMasker、02 PMAE、03 TabINR、07 RealMLP、08 TabR 分别启发了掩码预训练、条件特征混合、残差校正、表达特征缩放和近邻检索。
- **图网络与集合模型**　04 Polynormer、05 CHAT-GNN、06 TaylorNet 分别提供全图与局部注意力、通道加权和多阶图滤波思路。18 Set Transformer 启发了集合注意力。
- **公共主干**　11 PerturBench LatentAdditive 是各项改动的起点。上述思路分别进入不同的对照或消融实验。

**如何对照**　下表列出上周各独立方法的结果。本页顶部列出把其中九篇论文的思路分别用于 LatentAdditive 后的结果。两处原版均取种子 1905，四个设置下的 16 项数值均已核对。每项改动的增量以同种子的原版为参照。

[31 篇原论文、出处和实验链接](results/previous-31/README.md) · [周末模块与论文对照](methods/origins.md#上周哪些论文进入了这次改进) · [上周原表](https://github.com/myc961/triplet-single-target-recovery-31/tree/242a016964e19dfebd79205663b4f61af85b877a#完整评分表) · [原始精度 CSV](results/previous-31/scores-summary.csv) · [上周逐靶数据](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/results/scores-per-target.csv) · [评分与基线公式](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/results/formulas.md)

<table>
<thead>
<tr><th rowspan="2" scope="col">方法或基线</th><th rowspan="2" scope="col">周末用途</th><th colspan="4" scope="colgroup">GSE90063 零测</th><th colspan="4" scope="colgroup">GSE90063 全测</th><th colspan="4" scope="colgroup">GSE211862 零测</th><th colspan="4" scope="colgroup">GSE211862 全测</th></tr>
<tr><th scope="col">ATE-Pearson ↑</th><th scope="col">ATE-R² ↑</th><th scope="col">Top20 Pearson ↑</th><th scope="col">Top20 R² ↑</th><th scope="col">ATE-Pearson ↑</th><th scope="col">ATE-R² ↑</th><th scope="col">Top20 Pearson ↑</th><th scope="col">Top20 R² ↑</th><th scope="col">ATE-Pearson ↑</th><th scope="col">ATE-R² ↑</th><th scope="col">Top20 Pearson ↑</th><th scope="col">Top20 R² ↑</th><th scope="col">ATE-Pearson ↑</th><th scope="col">ATE-R² ↑</th><th scope="col">Top20 Pearson ↑</th><th scope="col">Top20 R² ↑</th></tr>
</thead>
<tbody>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/ReMasker.md">ReMasker</a></th><td align="left">🟦 01<br><a href="methods/catalog/early-Mask.md">掩码去噪预训练</a></td><td align="right">0.7284</td><td align="right">0.3150</td><td align="right">0.9249</td><td align="right">0.7353</td><td align="right">0.6340</td><td align="right">0.3190</td><td align="right">0.8810</td><td align="right">0.5919</td><td align="right">0.3557</td><td align="right">-2.8458</td><td align="right">0.6556</td><td align="right">-1.7213</td><td align="right">0.5289</td><td align="right">-0.9562</td><td align="right">0.6280</td><td align="right">-2.4700</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/PMAE.md">PMAE</a></th><td align="left">🟦 02<br><a href="methods/catalog/early-PMAE.md">条件掩码与特征混合</a></td><td align="right">0.7273</td><td align="right">0.3654</td><td align="right">0.9254</td><td align="right">0.7426</td><td align="right">0.6347</td><td align="right">0.3296</td><td align="right">0.8815</td><td align="right">0.5961</td><td align="right">0.5509</td><td align="right">-1.7741</td><td align="right">0.7517</td><td align="right">-0.7462</td><td align="right">0.6231</td><td align="right">-0.2272</td><td align="right">0.7482</td><td align="right">0.2302</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/TabINR.md">TabINR</a></th><td align="left">🟦 03<br><a href="methods/catalog/INR.md">坐标残差校正</a></td><td align="right">0.7262</td><td align="right">0.4344</td><td align="right">0.9238</td><td align="right">0.7461</td><td align="right">0.6337</td><td align="right">0.3351</td><td align="right">0.8803</td><td align="right">0.5908</td><td align="right">0.4353</td><td align="right">-2.5441</td><td align="right">0.6599</td><td align="right">-1.2201</td><td align="right">0.5043</td><td align="right">-1.1670</td><td align="right">0.6124</td><td align="right">-1.7932</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/Polynormer.md">Polynormer</a></th><td align="left">🟦 04<br><a href="methods/catalog/early-Polynormer.md">局部与全图注意力</a></td><td align="right">0.7140</td><td align="right">0.4559</td><td align="right">0.9207</td><td align="right">0.7348</td><td align="right">0.6286</td><td align="right">0.3252</td><td align="right">0.8734</td><td align="right">0.5734</td><td align="right">0.6318</td><td align="right">-0.9335</td><td align="right">0.7873</td><td align="right">-0.1868</td><td align="right">0.6538</td><td align="right">0.4349</td><td align="right">0.7607</td><td align="right">0.4797</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/CHAT-GNN.md">CHAT-GNN</a></th><td align="left">🟦 05<br><a href="methods/catalog/CHAT-GNN.md">条件图通道注意力</a></td><td align="right">0.7128</td><td align="right">0.4565</td><td align="right">0.9169</td><td align="right">0.7154</td><td align="right">0.6261</td><td align="right">0.3164</td><td align="right">0.8656</td><td align="right">0.5727</td><td align="right">0.6342</td><td align="right">-0.4320</td><td align="right">0.8004</td><td align="right">-0.0505</td><td align="right">0.6384</td><td align="right">0.4127</td><td align="right">0.7102</td><td align="right">0.3992</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/TaylorNet.md">TaylorNet</a></th><td align="left">🟦 06<br><a href="methods/catalog/early-TaylorNet.md">多阶图滤波</a></td><td align="right">0.7103</td><td align="right">0.4286</td><td align="right">0.9163</td><td align="right">0.7273</td><td align="right">0.6226</td><td align="right">0.3225</td><td align="right">0.8670</td><td align="right">0.5852</td><td align="right">0.5954</td><td align="right">-0.7626</td><td align="right">0.7783</td><td align="right">-0.2241</td><td align="right">0.5978</td><td align="right">0.2485</td><td align="right">0.7418</td><td align="right">0.1109</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/RealMLP.md">RealMLP</a></th><td align="left">🟦 07<br><a href="methods/catalog/early-Scale.md">基因特征缩放</a></td><td align="right">0.7080</td><td align="right">0.2448</td><td align="right">0.9258</td><td align="right">0.7069</td><td align="right">0.6268</td><td align="right">0.3211</td><td align="right">0.8941</td><td align="right">0.6110</td><td align="right">0.6000</td><td align="right">-2.1160</td><td align="right">0.7811</td><td align="right">-0.9963</td><td align="right">0.7472</td><td align="right">0.6150</td><td align="right">0.8691</td><td align="right">0.5847</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/TabR.md">TabR</a></th><td align="left">🟦 08<br><a href="methods/catalog/early-Retrieval.md">近邻检索</a></td><td align="right">0.7059</td><td align="right">0.3213</td><td align="right">0.9300</td><td align="right">0.7239</td><td align="right">0.6259</td><td align="right">0.3328</td><td align="right">0.8970</td><td align="right">0.6015</td><td align="right">0.4739</td><td align="right">-2.5729</td><td align="right">0.6581</td><td align="right">-1.5024</td><td align="right">0.7384</td><td align="right">0.6002</td><td align="right">0.8717</td><td align="right">0.4991</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/xLSTM-mLSTM.md">xLSTM（mLSTM）</a></th><td align="left"></td><td align="right">0.7058</td><td align="right">0.4507</td><td align="right">0.9238</td><td align="right">0.7149</td><td align="right">0.6211</td><td align="right">0.3354</td><td align="right">0.8816</td><td align="right">0.5316</td><td align="right">0.5830</td><td align="right">-1.1293</td><td align="right">0.7824</td><td align="right">-0.4770</td><td align="right">0.6409</td><td align="right">0.4072</td><td align="right">0.7598</td><td align="right">0.3394</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/GRANDE.md">GRANDE</a></th><td align="left"></td><td align="right">0.7012</td><td align="right">0.4113</td><td align="right">0.9376</td><td align="right">0.7055</td><td align="right">0.6201</td><td align="right">0.3239</td><td align="right">0.9033</td><td align="right">0.5116</td><td align="right">0.5431</td><td align="right">-1.5263</td><td align="right">0.7234</td><td align="right">-1.0642</td><td align="right">0.6369</td><td align="right">0.4947</td><td align="right">0.6316</td><td align="right">-0.3740</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/LatentAdditive.md">PerturBench LatentAdditive</a></th><td align="left">🟦 11<br><a href="methods/catalog/Base.md">公共主干</a></td><td align="right">0.6797</td><td align="right">0.2040</td><td align="right">0.9172</td><td align="right">0.7366</td><td align="right">0.6270</td><td align="right">0.3723</td><td align="right">0.8985</td><td align="right">0.6453</td><td align="right">0.6381</td><td align="right">0.3361</td><td align="right">0.7982</td><td align="right">0.3396</td><td align="right">0.8064</td><td align="right">0.6745</td><td align="right">0.9344</td><td align="right">0.7132</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/scLAMBDA.md">scLAMBDA</a></th><td align="left"></td><td align="right">0.6677</td><td align="right">0.2694</td><td align="right">0.9057</td><td align="right">0.7084</td><td align="right">0.6408</td><td align="right">0.3768</td><td align="right">0.8896</td><td align="right">0.6575</td><td align="right">0.6345</td><td align="right">0.0256</td><td align="right">0.8062</td><td align="right">0.0957</td><td align="right">0.8003</td><td align="right">0.6439</td><td align="right">0.9046</td><td align="right">0.1330</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/EpistasisEB.md">EpistasisEB</a></th><td align="left"></td><td align="right">0.6299</td><td align="right">0.0687</td><td align="right">0.9050</td><td align="right">0.7129</td><td align="right">0.5838</td><td align="right">0.2060</td><td align="right">0.8402</td><td align="right">0.6282</td><td align="right">0.5606</td><td align="right">-0.4483</td><td align="right">0.7259</td><td align="right">-0.3385</td><td align="right">0.8125</td><td align="right">0.6834</td><td align="right">0.9387</td><td align="right">0.6596</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/EpiK.md">EpiK</a></th><td align="left"></td><td align="right">0.6217</td><td align="right">-0.1349</td><td align="right">0.8966</td><td align="right">0.6707</td><td align="right">0.6386</td><td align="right">0.3797</td><td align="right">0.8769</td><td align="right">0.6635</td><td align="right">0.6286</td><td align="right">0.4066</td><td align="right">0.8317</td><td align="right">0.3883</td><td align="right">0.8143</td><td align="right">0.6864</td><td align="right">0.9389</td><td align="right">0.6607</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/BITS.md">BITS</a></th><td align="left"></td><td align="right">0.6020</td><td align="right">0.2174</td><td align="right">0.8866</td><td align="right">0.7154</td><td align="right">0.6563</td><td align="right">0.4099</td><td align="right">0.8921</td><td align="right">0.6482</td><td align="right">0.6069</td><td align="right">0.2759</td><td align="right">0.7376</td><td align="right">0.4287</td><td align="right">0.8026</td><td align="right">0.6681</td><td align="right">0.9370</td><td align="right">0.7387</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/CRADLE-VAE.md">CRADLE-VAE</a></th><td align="left"></td><td align="right">0.5589</td><td align="right">0.0433</td><td align="right">0.8494</td><td align="right">0.6074</td><td align="right">0.5273</td><td align="right">0.2010</td><td align="right">0.8617</td><td align="right">0.4841</td><td align="right">0.5850</td><td align="right">-0.4197</td><td align="right">0.8032</td><td align="right">0.0364</td><td align="right">0.7389</td><td align="right">0.4735</td><td align="right">0.9039</td><td align="right">0.6108</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/JanossyPooling.md">Janossy Pooling</a></th><td align="left"></td><td align="right">0.5564</td><td align="right">0.0361</td><td align="right">0.9033</td><td align="right">0.6244</td><td align="right">0.6046</td><td align="right">0.3262</td><td align="right">0.8584</td><td align="right">0.4618</td><td align="right">0.6351</td><td align="right">-0.5057</td><td align="right">0.8168</td><td align="right">0.2184</td><td align="right">0.8091</td><td align="right">0.6683</td><td align="right">0.9359</td><td align="right">0.6512</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/SetTransformer.md">Set Transformer</a></th><td align="left">🟦 18<br><a href="methods/catalog/early-GateSet.md">集合自注意力</a></td><td align="right">0.5077</td><td align="right">-2.2051</td><td align="right">0.8534</td><td align="right">0.4409</td><td align="right">0.6031</td><td align="right">0.3223</td><td align="right">0.8527</td><td align="right">0.5332</td><td align="right">0.6185</td><td align="right">-1.1348</td><td align="right">0.8230</td><td align="right">-0.0952</td><td align="right">0.8086</td><td align="right">0.6675</td><td align="right">0.9329</td><td align="right">0.6375</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/Scouter.md">Scouter</a></th><td align="left"></td><td align="right">0.4369</td><td align="right">-1.2249</td><td align="right">0.8387</td><td align="right">0.5574</td><td align="right">0.5365</td><td align="right">0.1332</td><td align="right">0.8600</td><td align="right">0.6169</td><td align="right">0.4977</td><td align="right">-7.0001</td><td align="right">0.8028</td><td align="right">-0.1875</td><td align="right">0.5784</td><td align="right">-2.2855</td><td align="right">0.8076</td><td align="right">0.2213</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/SAMS-VAE.md">SAMS-VAE</a></th><td align="left"></td><td align="right">0.2928</td><td align="right">-0.0348</td><td align="right">0.3886</td><td align="right">-0.1419</td><td align="right">0.3480</td><td align="right">0.0356</td><td align="right">0.5881</td><td align="right">-0.2586</td><td align="right">0.5588</td><td align="right">0.1673</td><td align="right">0.7499</td><td align="right">0.0281</td><td align="right">0.6244</td><td align="right">0.3061</td><td align="right">0.7463</td><td align="right">-2.7096</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/scDisInFact.md">scDisInFact</a></th><td align="left"></td><td align="right">0.2491</td><td align="right">-0.9121</td><td align="right">0.6956</td><td align="right">0.3451</td><td align="right">0.3060</td><td align="right">-0.0556</td><td align="right">0.5483</td><td align="right">0.0364</td><td align="right">0.5596</td><td align="right">0.1635</td><td align="right">0.7828</td><td align="right">-0.2569</td><td align="right">0.6693</td><td align="right">0.2536</td><td align="right">0.7857</td><td align="right">-5.0088</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/xRFM.md">xRFM</a></th><td align="left"></td><td align="right">0.2082</td><td align="right">-0.2164</td><td align="right">0.5404</td><td align="right">0.0987</td><td align="right">0.4193</td><td align="right">0.1456</td><td align="right">0.8135</td><td align="right">0.2707</td><td align="right">0.5498</td><td align="right">0.0713</td><td align="right">0.6642</td><td align="right">0.2452</td><td align="right">0.6914</td><td align="right">0.5383</td><td align="right">0.8437</td><td align="right">0.5095</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/Mamba-2.md">Mamba-2</a></th><td align="left"></td><td align="right">0.1746</td><td align="right">-128.4008</td><td align="right">0.6524</td><td align="right">-8.0135</td><td align="right">0.4468</td><td align="right">0.1703</td><td align="right">0.6698</td><td align="right">0.1434</td><td align="right">0.2571</td><td align="right">-36.0356</td><td align="right">0.6294</td><td align="right">-2.6269</td><td align="right">0.7306</td><td align="right">0.5888</td><td align="right">0.9069</td><td align="right">0.5981</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/TabPFNv2.md">TabPFNv2</a></th><td align="left"></td><td align="right">0.1736</td><td align="right">-0.1894</td><td align="right">0.0365</td><td align="right">-0.0948</td><td align="right">0.1670</td><td align="right">-0.1041</td><td align="right">0.2645</td><td align="right">-0.2884</td><td align="right">0.5127</td><td align="right">-0.1755</td><td align="right">0.6093</td><td align="right">-0.6174</td><td align="right">0.5636</td><td align="right">0.3692</td><td align="right">0.4692</td><td align="right">-3.9128</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/NAM.md">NAM</a></th><td align="left"></td><td align="right">0.1606</td><td align="right">-0.8795</td><td align="right">0.5376</td><td align="right">0.1515</td><td align="right">0.2324</td><td align="right">-0.2792</td><td align="right">0.4399</td><td align="right">0.0287</td><td align="right">0.5819</td><td align="right">0.2966</td><td align="right">0.7768</td><td align="right">0.3259</td><td align="right">0.6696</td><td align="right">0.4941</td><td align="right">0.8550</td><td align="right">0.0876</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/ModernNCA.md">ModernNCA</a></th><td align="left"></td><td align="right">0.1476</td><td align="right">-42.9448</td><td align="right">0.6032</td><td align="right">-4.1868</td><td align="right">0.4240</td><td align="right">0.1362</td><td align="right">0.7081</td><td align="right">0.1529</td><td align="right">0.4971</td><td align="right">-7.2114</td><td align="right">0.7419</td><td align="right">-0.5206</td><td align="right">0.6717</td><td align="right">0.5150</td><td align="right">0.8738</td><td align="right">0.5279</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/KAN.md">KAN</a></th><td align="left"></td><td align="right">0.1450</td><td align="right">-17.9765</td><td align="right">0.6127</td><td align="right">-1.0468</td><td align="right">0.4777</td><td align="right">0.1975</td><td align="right">0.7318</td><td align="right">0.3517</td><td align="right">0.4931</td><td align="right">-5.4249</td><td align="right">0.6905</td><td align="right">-0.2496</td><td align="right">0.7138</td><td align="right">0.5675</td><td align="right">0.8851</td><td align="right">0.5156</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/CellCap.md">CellCap</a></th><td align="left"></td><td align="right">0.0797</td><td align="right">-0.0284</td><td align="right">0.3464</td><td align="right">-0.1715</td><td align="right">0.0746</td><td align="right">-0.0444</td><td align="right">0.1844</td><td align="right">-0.4196</td><td align="right">0.5744</td><td align="right">0.2352</td><td align="right">0.7476</td><td align="right">-0.1177</td><td align="right">0.6807</td><td align="right">0.4270</td><td align="right">0.7582</td><td align="right">-1.9683</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/MapPFN.md">MapPFN</a></th><td align="left"></td><td align="right">0.0492</td><td align="right">-123.6244</td><td align="right">0.4387</td><td align="right">-12.3635</td><td align="right">0.0306</td><td align="right">-117.8381</td><td align="right">0.3192</td><td align="right">-14.9808</td><td align="right">0.1617</td><td align="right">-28.7446</td><td align="right">0.5606</td><td align="right">-4.0547</td><td align="right">0.1434</td><td align="right">-28.9386</td><td align="right">0.4219</td><td align="right">-5.9182</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/TabM.md">TabM</a></th><td align="left"></td><td align="right">0.0432</td><td align="right">-45.2689</td><td align="right">0.2714</td><td align="right">-3.2833</td><td align="right">0.4390</td><td align="right">0.1553</td><td align="right">0.7303</td><td align="right">0.1321</td><td align="right">0.5166</td><td align="right">-0.8138</td><td align="right">0.7472</td><td align="right">0.1691</td><td align="right">0.6838</td><td align="right">0.5430</td><td align="right">0.8308</td><td align="right">0.4939</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/PerturbedVAE.md">PerturbedVAE</a></th><td align="left"></td><td align="right">0.0078</td><td align="right">-0.1274</td><td align="right">-0.0191</td><td align="right">-0.2673</td><td align="right">0.0152</td><td align="right">-0.0745</td><td align="right">0.0760</td><td align="right">-0.4844</td><td align="right">0.1124</td><td align="right">-0.0924</td><td align="right">0.2156</td><td align="right">-0.8918</td><td align="right">0.1941</td><td align="right">-0.0241</td><td align="right">0.2076</td><td align="right">-8.5238</td></tr>
<tr><th scope="row" align="left"><strong>基线</strong> · 训练条件平均效应</th><td align="left">评分参照</td><td align="right">0.6321</td><td align="right">-0.1401</td><td align="right">0.9048</td><td align="right">0.6623</td><td align="right">0.5852</td><td align="right">0.1193</td><td align="right">0.8441</td><td align="right">0.6585</td><td align="right">0.4065</td><td align="right">-2.6407</td><td align="right">0.6371</td><td align="right">-1.4034</td><td align="right">0.4476</td><td align="right">-1.1399</td><td align="right">0.6376</td><td align="right">-2.2980</td></tr>
<tr><th scope="row" align="left"><strong>基线</strong> · 可见单靶训练均值</th><td align="left">评分参照</td><td align="right"></td><td align="right"></td><td align="right"></td><td align="right"></td><td align="right">0.6212</td><td align="right">0.3503</td><td align="right">0.8697</td><td align="right">0.6512</td><td align="right"></td><td align="right"></td><td align="right"></td><td align="right"></td><td align="right">0.8111</td><td align="right">0.6692</td><td align="right">0.9380</td><td align="right">0.6439</td></tr>
<tr><th scope="row" align="left"><strong>基线</strong> · 双靶减搭档</th><td align="left">评分参照</td><td align="right">0.1762</td><td align="right">-1.0458</td><td align="right">0.6445</td><td align="right">0.3763</td><td align="right">0.1633</td><td align="right">-0.6526</td><td align="right">0.4366</td><td align="right">0.1004</td><td align="right">0.5584</td><td align="right">0.2261</td><td align="right">0.6622</td><td align="right">0.3186</td><td align="right">0.5484</td><td align="right">0.3061</td><td align="right">0.5747</td><td align="right">-0.2455</td></tr>
<tr><th scope="row" align="left"><strong>基线</strong> · 三靶减搭档双靶</th><td align="left">评分参照</td><td align="right">-0.0395</td><td align="right">-8.6062</td><td align="right">-0.2244</td><td align="right">-2.9449</td><td align="right">-0.0260</td><td align="right">-5.3368</td><td align="right">-0.1982</td><td align="right">-2.3506</td><td align="right">0.4447</td><td align="right">-0.1307</td><td align="right">0.6120</td><td align="right">0.0130</td><td align="right">0.4361</td><td align="right">0.0035</td><td align="right">0.5502</td><td align="right">-2.0249</td></tr>
<tr><th scope="row" align="left"><strong>基线</strong> · 三靶校正</th><td align="left">评分参照</td><td align="right">0.1365</td><td align="right">-13.1083</td><td align="right">0.5681</td><td align="right">-2.3015</td><td align="right">0.1199</td><td align="right">-8.1158</td><td align="right">0.4672</td><td align="right">-1.4326</td><td align="right">0.5183</td><td align="right">-0.6904</td><td align="right">0.6248</td><td align="right">0.2163</td><td align="right">0.5097</td><td align="right">-0.3381</td><td align="right">0.5311</td><td align="right">-0.0212</td></tr>
<tr><th scope="row" align="left"><strong>基线</strong> · 零效应</th><td align="left">评分参照</td><td align="right">—</td><td align="right">-0.0377</td><td align="right">—</td><td align="right">-0.2273</td><td align="right">—</td><td align="right">-0.0601</td><td align="right">—</td><td align="right">-0.4831</td><td align="right">—</td><td align="right">-0.1339</td><td align="right">—</td><td align="right">-0.9483</td><td align="right">—</td><td align="right">-0.0621</td><td align="right">—</td><td align="right">-9.2838</td></tr>
</tbody>
</table>

每个设置先对每组的三个靶点等权平均，再对四组等权平均。表格可横向滚动查看全部 16 列指标。数值栏的「—」表示零效应基线的 Pearson 无定义，空白表示零测时无法计算可见单靶训练均值。

[返回本轮评分总表](#评分总表) · [查看各模块的改动与来源](methods/origins.md)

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

本页沿用[原实验项目](https://github.com/myc961/latent-additive-recovery/tree/30554bcf9bbb400dde295086700486c5c6b4ecf1)的冻结结果与记录。上周的[独立方法评分表](#previous-31)用于追溯来源。本页分数衡量各项改动加入 LatentAdditive 后的表现。

[细胞数与数据划分](protocol/README.md) · [评分和基线公式](results/formulas.md) · [实现与代码出处](training/README.md) · [逐靶分数与核验脚本](data/README.md) · [核验记录](VERIFICATION.md)

<a id="papers"></a>

## 方法与论文总表

[完整作者、论文题名和来源](methods/sources.md) · [逐项组合与拆分依据](methods/sources.md#configs)

[上周评分表](#previous-31)的“周末用途”一栏标出下列十项。第 11 项提供公共主干，其余九项分别启发了不同实验。下表列出每项思路对应的配置。是否提高分数，要看该配置与配对对照的实测差值。

| 原项目编号与方法 | 原论文 | 这次怎么用 | 本项目配置 |
| --- | --- | --- | --- |
| 🟦 [01 ReMasker](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/ReMasker.md) | [Du 等，2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/258d234a229d1612a565f9d9a63e3e80-Abstract-Conference.html) | 遮挡部分表达值，先训练网络恢复被遮挡的值，再微调 | [Mask](methods/catalog/early-Mask.md) |
| 🟦 [02 PMAE](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/PMAE.md) | [Kim 等，2025](https://ojs.aaai.org/index.php/AAAI/article/view/33967) | 对同批次条件效应做掩码和特征混合，另测加入坐标校正头的版本 | [PMAE](methods/catalog/early-PMAE.md)、[PMAE_INR](methods/catalog/early-PMAE_INR.md) |
| 🟦 [03 TabINR](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/TabINR.md) | [Ochs 等，2025](https://arxiv.org/abs/2510.01136) | 用训练特征和基因嵌入预测残差，比较有无正弦激活、基因标识和差分特征 | [INR](methods/catalog/INR.md)、[CHAT-GNN_INR](methods/catalog/CHAT-GNN_INR.md) |
| 🟦 [04 Polynormer](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/Polynormer.md) | [Deng 等，2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4ff87ac8f2f86bd471e25bed6eb69d77-Abstract-Conference.html) | 在八个扰动条件组成的图上结合局部乘性注意力和全图线性注意力 | [Polynormer](methods/catalog/early-Polynormer.md)、[Polynormer_INR](methods/catalog/early-Polynormer_INR.md) |
| 🟦 [05 CHAT-GNN](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/CHAT-GNN.md) | [Karabulut 与 Baytaş，2024](https://ieeexplore.ieee.org/document/10884168) | 按通道汇总邻居信息，比较真实连边、重连和仅保留自身的条件图 | [CHAT-GNN](methods/catalog/CHAT-GNN.md)、[CHAT-GNN_Rewired](methods/catalog/CHAT-GNN_Rewired.md)、[CHAT-GNN_Self](methods/catalog/CHAT-GNN_Self.md) |
| 🟦 [06 TaylorNet](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/TaylorNet.md) | [Xu 等，2024](https://doi.org/10.1016/j.neucom.2024.128358) | 用图拉普拉斯的不同阶数表示条件之间的关系 | [TaylorNet](methods/catalog/early-TaylorNet.md)、[TaylorNet_INR](methods/catalog/early-TaylorNet_INR.md) |
| 🟦 [07 RealMLP](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/RealMLP.md) | [Holzmüller 等，2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/2ee1c87245956e3eaa71aaba5f5753eb-Abstract-Conference.html) | 在对照编码前给各基因增加可学习的缩放系数 | [Scale](methods/catalog/early-Scale.md)、[DeepScale](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/early-DeepScale.md) |
| 🟦 [08 TabR](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/TabR.md) | [Gorishniy 等，2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4ef594af0d9a519db8fb292452c461fa-Abstract-Conference.html) | 用训练特征检索相近样本，距离与筛选规则由项目设定 | [Retrieval](methods/catalog/early-Retrieval.md) |
| 🟦 [11 PerturBench LatentAdditive](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/LatentAdditive.md) | [Wu 等，2025](https://papers.nips.cc/paper_files/paper/2025/hash/8aee537279a66ced96319dfca3c00002-Abstract-Datasets_and_Benchmarks_Track.html) | 共同起点。分别编码对照与扰动，将两者相加后解码 | [Base](methods/catalog/Base.md) |
| 🟦 [18 Set Transformer](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/SetTransformer.md) | [Lee 等，2019](https://proceedings.mlr.press/v97/lee19d.html) | 对活跃靶点做自注意力，或让查询靶读取条件集合中的信息 | [GateSet](methods/catalog/early-GateSet.md)、[Set001](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/Set001.md) |

[本次论文题名及发表信息](methods/README.md) · [逐项查看原项目配置和代码](methods/catalog/README.md)

<a id="recent"></a>

## 近五年强化学习与预训练 · 待验证

**以下 6 篇属于后续实验设计，没有对应的本机成绩。** 论文按 2022—2026 年筛选。预训练优先考虑直接学习对照和组合响应的 CytoWave，强化学习先用 ReMax 检验只换奖励参照的效果。若只看单细胞扰动领域的强化学习，见 C2S-Scale 和 PerturbCellRL。

[六篇论文的题名、方法与消融设计](methods/recent.md) · [如何在零测时隔离目标单靶](methods/recent.md#proxy) · [已跑的四个比较项](#training)

| 方向 | 论文与年份 | 原任务 | 可给 LatentAdditive 加什么 | 本任务的适用条件 |
| --- | --- | --- | --- | --- |
| 预训练 | [**CytoWave**](https://arxiv.org/abs/2611.02311)<br>arXiv 2026，预印本 | 单细胞扰动响应预测 | 先用训练对照学细胞状态，再对齐组合标签与表达变化。 | 优先。可用本折数据检验两步各自的贡献。 [设计](methods/recent.md#cytowave) |
| 预训练 | [**TABULA**](https://papers.nips.cc/paper_files/paper/2025/hash/95d590995a8722259c61e094b62b25ac-Abstract-Conference.html)<br>NeurIPS 2025 | 单细胞表征学习，含扰动评测 | 在遮挡重建之外，让同一细胞的两种输入得到接近的表示。 | 只需要训练表达矩阵，可与 Mask 配对比较。 [设计](methods/recent.md#tabula) |
| 预训练 | [**scMAE**](https://pmc.ncbi.nlm.nih.gov/articles/PMC10832357/)<br>Bioinformatics 2024 | 单细胞聚类 | 打乱同一基因在部分细胞中的取值，学习辨认并恢复被改动的位置。 | 只借用去噪目标，能直接检验置零遮挡的影响。 [设计](methods/recent.md#scmae) |
| 强化学习 | [**ReMax**](https://proceedings.mlr.press/v235/li24cd.html)<br>ICML 2024，预印本首发于 2023 年 | 语言模型对齐 | 保留四个候选，把奖励参照改成当前策略最可能选择的候选。 | 优先。只改奖励参照，比较新旧 Policy 与监督路由。 [设计](methods/recent.md#remax) |
| 强化学习 | [**C2S-Scale**](https://pmc.ncbi.nlm.nih.gov/articles/PMC12632461/)<br>bioRxiv 2025 首发，2026 年第 4 版，预印本 | 单细胞扰动响应等任务 | 对同一预测问题采样多组权重，用组内相对表现更新策略。 | 适合比较整条效应向量。只移植组内奖励思路。 [设计](methods/recent.md#c2s) |
| 强化学习 | [**PerturbCellRL**](https://arxiv.org/abs/2606.27752v3)<br>arXiv 2026，第 3 版，预印本 | 单细胞扰动分布预测 | 比较预测与实测细胞群的分布，检查模型是否只学到了均值。 | 有条件。须能生成逐细胞样本，汇总均值不够。 [设计](methods/recent.md#pcrl) |

<a id="training"></a>

## 强化学习与预训练 · 已完成的实验

[实际来源与原文](methods/sources.md#historical) · [候选、奖励公式与损失曲线](methods/strategies.md) · [近五年新方案](#recent)

**单步强化学习 Policy** 借鉴 Ronald J. Williams 的 [Simple statistical gradient-following algorithms for connectionist reinforcement learning](https://link.springer.com/article/10.1007/BF00992696)（*Machine Learning* 8，229–256，1992）。借用的是 REINFORCE 的采样与策略梯度更新。四个候选、相对原版的奖励及推断时的概率加权由本项目设定。[训练代码](methods/implementation/early-ten-heads.md) · [实验记录](methods/catalog/early-Policy.md)

以下是已跑的历史配置。表中方法名链接到实验记录，论文链接指向实际借鉴的来源。以下分数取自[单种子逐方向记录](results/exploration/single-seed.csv)，使用同一个主实验种子 1905。每个设置先对四组三靶各自的三个方向等权平均，再对四组等权平均。最后一列用未取整的四项均分减去同种子原版的均分。

| 已跑配置 | 实际借鉴的来源 | GSE90063 零测 | GSE90063 全测 | GSE211862 零测 | GSE211862 全测 | 平均 ATE-Pearson ↑ | 相对原版 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [🟦 11 原版](methods/catalog/Base.md) | [PerturBench LatentAdditive](https://papers.nips.cc/paper_files/paper/2025/hash/8aee537279a66ced96319dfca3c00002-Abstract-Datasets_and_Benchmarks_Track.html)<br>Wu 等，2025 | 0.679689 | 0.626983 | 0.638107 | 0.806384 | 0.687791 | 参照 |
| [🟧 监督路由 Router](methods/catalog/early-Router.md) | [门控专家混合](https://pubmed.ncbi.nlm.nih.gov/31141872/)<br>Jacobs 等，1991 | 0.679951 | 0.628477 | 0.641934 | 0.806702 | 0.689266 | +0.001475 |
| [🟧 单步强化学习 Policy](methods/catalog/early-Policy.md) | [REINFORCE](https://link.springer.com/article/10.1007/BF00992696)<br>Williams，1992 | 0.680000 | 0.628406 | 0.641865 | 0.806706 | 0.689244 | +0.001453 |
| [🟦 01 掩码预训练 Mask](methods/catalog/early-Mask.md) | [ReMasker](https://proceedings.iclr.cc/paper_files/paper/2024/hash/258d234a229d1612a565f9d9a63e3e80-Abstract-Conference.html)<br>Du 等，2024 | 0.668610 | 0.620312 | 0.654112 | 0.807619 | 0.687663 | −0.000128 |

**🟧 Policy 用奖励来训练选择器。** 借鉴 [REINFORCE](https://link.springer.com/article/10.1007/BF00992696)，每次从四个候选中抽取一个，奖励为相对主干的平方误差降幅，预测时按概率加权。监督式 [Router](methods/catalog/early-Router.md) 则直接利用四个候选的误差。Policy 相对原版为 **+0.001453**，相对 Router 为 **−0.000022**。单种子结果不能说明策略梯度优于监督训练。[策略损失代码](methods/implementation/early-ten-heads.md)

**🟦 Mask 先去噪，再微调。** 沿用第 01 篇 ReMasker 的遮挡思路。以 20% 概率遮挡训练表达值，只对被遮挡位置算误差，预训练 10 轮后进入常规微调。预训练阶段单独固定随机种子 3905。相对同种子原版，GSE90063 两项均下降，GSE211862 两项均上升，四项平均变化 **−0.000128**。[去噪网络](methods/implementation/early-ten-model.md) · [预训练循环](methods/implementation/early-ten-fit.md)


🟧 Router 是监督学习对照，借鉴 [Adaptive Mixtures of Local Experts](https://pubmed.ncbi.nlm.nih.gov/31141872/)。与 Policy 一起作为补充实验。🟦 Mask 已计入上方九项。

[本组训练目标与曲线](methods/strategies.md) · [原项目代码节选](methods/origins.md#training) · [固定等权对照](methods/catalog/early-Uniform.md)
