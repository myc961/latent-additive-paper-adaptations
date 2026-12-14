# 历史实验归档 · 33 项配置的出处

[首页](../README.md) · [上周 31 种方法评分表](../README.md#previous-31) · [九篇改动的分数](../results/settings.md) · [强化学习和预训练记录](https://github.com/myc961/latent-additive-paper-adaptations/blob/7c930d0119c07afcc3aa3597fca9cb7d00788f29/methods/strategies.md) · [近期方案及实测状态](recent.md)

**33 项是实验配置数。** 其中 1 项原版、9 项单独改动、4 项组合、16 项拆分对照和 3 项补充对照。所有配置使用 LatentAdditive 或其预测作为起点。原论文列给出方法依据，右侧列写明本项目怎样改动。组合、去掉模块和固定权重等对照由本项目设计。

[强化学习与门控来源](#historical) · [主干和九篇论文](#original) · [33 项逐条查阅](#configs) · [简单基线](#simple)

<a id="historical"></a>

## 已跑的强化学习、监督门控和预训练

**Policy、Router、Mask 是实验名。** Policy 借用 REINFORCE 的采样更新，Router 使用全部候选的已知误差，Mask 来源于上周第 01 篇 ReMasker。前两项保留算法的历史出处。两项旧配置仅供核对存档，不列入现行评分表。新增[两篇论文的代码依据](../modules/design.md)和[实测结果](../modules/README.md)另列。

| 来源 | 原论文与发表信息 | 借鉴的做法 | 本项目实际使用的部分 |
| --- | --- | --- | --- |
| <a id="ref92"></a>**REINFORCE**<br>Williams，1992 | [Simple statistical gradient-following algorithms for connectionist reinforcement learning](https://link.springer.com/article/10.1007/BF00992696)<br>Machine Learning 8, 229–256 (1992) | 从策略分布抽样，用奖励和所选动作的对数概率更新策略。 | Policy 每次抽一种候选，以相对原版的平方误差改善为奖励，推断时对四个候选按概率加权。 |
| <a id="ref91"></a>**门控专家混合**<br>Jacobs 等，1991 | [Adaptive Mixtures of Local Experts](https://pubmed.ncbi.nlm.nih.gov/31141872/)<br>Neural Computation 3(1), 79–87 (1991) · [作者全文](https://www.cs.toronto.edu/~hinton/absps/jjnh91.pdf) | 通过门控网络为多个预测分支分配权重。 | Router 对每个基因产生四个权重。训练时直接使用四个候选的平方误差，推断时按概率加权。 |
| <a id="ref1"></a>**01 ReMasker**<br>Du 等，2024 | [ReMasker: Imputing Tabular Data with Masked Autoencoding](https://proceedings.iclr.cc/paper_files/paper/2024/hash/258d234a229d1612a565f9d9a63e3e80-Abstract-Conference.html)<br>ICLR 2024 | 随机遮挡已观测的表格数值，用重建任务学习表示。 | 在当折训练细胞中以 20% 概率将表达值置零，预训练 10 轮，只在遮挡处算误差，随后微调整个主干。 |

四个候选由本项目共同定义。它们是原版预测 F，以及 F 分别与双靶减搭档、三靶减双靶、四种组合平均效应各取一半的三个预测。[Policy](catalog/early-Policy.md) 和 [Router](catalog/early-Router.md) 学习如何选择，[Uniform](catalog/early-Uniform.md) 直接等权。[逐行公式](https://github.com/myc961/latent-additive-paper-adaptations/blob/7c930d0119c07afcc3aa3597fca9cb7d00788f29/methods/strategies.md) · [候选与损失代码](implementation/early-ten-heads.md) · [Mask 训练步骤](https://github.com/myc961/latent-additive-paper-adaptations/blob/7c930d0119c07afcc3aa3597fca9cb7d00788f29/methods/origins.md#training)

<a id="original"></a>

## 公共主干与上周的九项借鉴

第 01 篇的预训练做法见[上表](#ref1)。下表接续公共主干和其余八篇，编号与[上周原表](../results/previous-31/README.md)一致。

| 来源 | 原论文与发表信息 | 借鉴的做法 | 本项目实际使用的部分 |
| --- | --- | --- | --- |
| <a id="ref11"></a>**11 PerturBench LatentAdditive**<br>Wu 等，2025 | [PerturBench: Benchmarking Machine Learning Models for Cellular Perturbation Analysis](https://papers.nips.cc/paper_files/paper/2025/hash/8aee537279a66ced96319dfca3c00002-Abstract-Datasets_and_Benchmarks_Track.html)<br>NeurIPS 2025 数据集与基准赛道 · [2024 年初稿](https://arxiv.org/abs/2408.10609) | 分别编码对照和扰动，在潜空间相加后解码。 | 将 Ctrl 至 ABC 表示为三位扰动标签，预测单靶相对同批对照的平均表达变化。按每组三个方向分别训练和计分。 |
| <a id="ref2"></a>**02 PMAE**<br>Kim 等，2025 | [To Predict or Not to Predict? Proportionally Masked Autoencoders for Tabular Data Imputation](https://ojs.aaai.org/index.php/AAAI/article/view/33967)<br>AAAI 2025 · [作者版](https://arxiv.org/abs/2412.19152) | 按比例遮挡表格中的可见信息，学习补全缺失项。 | 把同批最多七类非对照条件的效应排列成表，隐藏查询行，用 Mixer 将补全信息送回扰动分支，随主干联合训练。 |
| <a id="ref3"></a>**03 TabINR**<br>Ochs 等，2025 | [TabINR: An Implicit Neural Representation Framework for Tabular Data Imputation](https://arxiv.org/abs/2510.01136)<br>arXiv 2025 预印本 | 用坐标和隐式神经函数建模表格数值。 | 冻结主干，用 10 维训练侧特征和 6 维基因嵌入输入正弦网络，预测每个基因的残差。 |
| <a id="ref4"></a>**04 Polynormer**<br>Deng 等，2024 | [Polynormer: Polynomial-Expressive Graph Transformer in Linear Time](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4ff87ac8f2f86bd471e25bed6eb69d77-Abstract-Conference.html)<br>ICLR 2024 | 用局部乘性交互与全局线性注意力处理图结构。 | 图的八个节点代表扰动条件，标签恰好相差一位时连边。两层局部交互后接一层全图注意力。 |
| <a id="ref5"></a>**05 CHAT-GNN**<br>Karabulut 与 Baytaş，2024 | [Channel-Attentive Graph Neural Networks](https://ieeexplore.ieee.org/document/10884168)<br>IEEE ICDM 2024 · [作者版](https://arxiv.org/abs/2503.00578) | 为不同特征通道学习各自的邻居权重。 | 以八个扰动条件为节点，连接差一个靶点的条件。两层通道注意力后，减去对照节点表示，再加入潜空间。 |
| <a id="ref6"></a>**06 TaylorNet**<br>Xu 等，2024 | [TaylorNet: A novel approach for spectral filter learning on graph data](https://doi.org/10.1016/j.neucom.2024.128358)<br>Neurocomputing 2024 | 通过泰勒展开学习图谱滤波器。 | 在八个条件节点上学习 0 至 3 阶拉普拉斯滤波，对扰动表示作 32 维修正。 |
| <a id="ref7"></a>**07 RealMLP**<br>Holzmüller 等，2024 | [Better by default: Strong pre-tuned MLPs and boosted trees on tabular data](https://proceedings.neurips.cc/paper_files/paper/2024/hash/2ee1c87245956e3eaa71aaba5f5753eb-Abstract-Conference.html)<br>NeurIPS 2024 · [方法细节](https://arxiv.org/html/2407.04491v1) | 将可学习的数值特征缩放放在多层感知机输入端。 | 给 2,000 个表达输入分别乘一个初值为 1 的系数。批次输入保持原样。 |
| <a id="ref8"></a>**08 TabR**<br>Gorishniy 等，2024 | [TabR: Tabular Deep Learning Meets Nearest Neighbors](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4ef594af0d9a519db8fb292452c461fa-Abstract-Conference.html)<br>ICLR 2024 | 从相似表格记录中检索可参考的信息。 | 冻结主干，在训练侧的 10 维特征中检索 16 个近邻，保留有效的最近 8 个用于残差估计。 |
| <a id="ref18"></a>**18 Set Transformer**<br>Lee 等，2019 | [Set Transformer: A Framework for Attention-based Permutation-Invariant Neural Networks](https://proceedings.mlr.press/v97/lee19d.html)<br>ICML 2019 | 用注意力处理没有固定顺序的元素集合。 | 用活跃靶点的 16 维向量做单头自注意力，增加逐维门控，取均值后投影到扰动分支。 |

<a id="configs"></a>

## 33 项配置逐条对照

配置名链接到原分数、现有种子和代码节选。论文列标注该改动涉及的文献。除原版外，每一行都另有同一个 [11 号公共主干](#ref11)。表内的置换、消融和组合次序均为本项目设置。

| 配置与结果 | 实验角色 | 改动来源 | 本次怎样做 |
| --- | --- | --- | --- |
| [Base](catalog/Base.md) | 公共主干 | [11 PerturBench LatentAdditive](#ref11) | 将 Ctrl 至 ABC 表示为三位扰动标签，预测单靶相对同批对照的平均表达变化。按每组三个方向分别训练和计分。 |
| [Mask](catalog/early-Mask.md) | 单项改动 | [01 ReMasker](#ref1) | 在当折训练细胞中以 20% 概率将表达值置零，预训练 10 轮，只在遮挡处算误差，随后微调整个主干。 |
| [PMAE](catalog/early-PMAE.md) | 单项改动 | [02 PMAE](#ref2) | 把同批最多七类非对照条件的效应排列成表，隐藏查询行，用 Mixer 将补全信息送回扰动分支，随主干联合训练。 |
| [INR](catalog/INR.md) | 单项改动 | [03 TabINR](#ref3) | 冻结主干，用 10 维训练侧特征和 6 维基因嵌入输入正弦网络，预测每个基因的残差。 |
| [Polynormer](catalog/early-Polynormer.md) | 单项改动 | [04 Polynormer](#ref4) | 图的八个节点代表扰动条件，标签恰好相差一位时连边。两层局部交互后接一层全图注意力。 |
| [CHAT-GNN](catalog/CHAT-GNN.md) | 单项改动 | [05 CHAT-GNN](#ref5) | 以八个扰动条件为节点，连接差一个靶点的条件。两层通道注意力后，减去对照节点表示，再加入潜空间。 |
| [TaylorNet](catalog/early-TaylorNet.md) | 单项改动 | [06 TaylorNet](#ref6) | 在八个条件节点上学习 0 至 3 阶拉普拉斯滤波，对扰动表示作 32 维修正。 |
| [Scale](catalog/early-Scale.md) | 单项改动 | [07 RealMLP](#ref7) | 给 2,000 个表达输入分别乘一个初值为 1 的系数。批次输入保持原样。 |
| [Retrieval](catalog/early-Retrieval.md) | 单项改动 | [08 TabR](#ref8) | 冻结主干，在训练侧的 10 维特征中检索 16 个近邻，保留有效的最近 8 个用于残差估计。 |
| [GateSet](catalog/early-GateSet.md) | 单项改动 | [18 Set Transformer](#ref18) | 用活跃靶点的 16 维向量做单头自注意力，增加逐维门控，取均值后投影到扰动分支。 |
| [PMAE_INR](catalog/early-PMAE_INR.md) | 两项组合 | [02 PMAE](#ref2)<br>[03 TabINR](#ref3) | 先训练加入 PMAE 思路的主干，冻结后用 TabINR 式残差头校正输出。 |
| [Polynormer_INR](catalog/early-Polynormer_INR.md) | 两项组合 | [04 Polynormer](#ref4)<br>[03 TabINR](#ref3) | 先训练加入 Polynormer 思路的主干，冻结后用 TabINR 式残差头校正输出。 |
| [CHAT-GNN_INR](catalog/CHAT-GNN_INR.md) | 两项组合 | [05 CHAT-GNN](#ref5)<br>[03 TabINR](#ref3) | 先训练加入 CHAT-GNN 思路的主干，冻结后用 TabINR 式残差头校正输出。 |
| [TaylorNet_INR](catalog/early-TaylorNet_INR.md) | 两项组合 | [06 TaylorNet](#ref6)<br>[03 TabINR](#ref3) | 先训练加入 TaylorNet 思路的主干，冻结后用 TabINR 式残差头校正输出。 |
| [NoContrast](catalog/early-NoContrast.md) | 拆分对照 | [03 TabINR](#ref3) | 把校正头的六项标准化组合特征置零。主干仍使用组合数据。 |
| [NoGene](catalog/early-NoGene.md) | 拆分对照 | [03 TabINR](#ref3) | 将基因嵌入置零并冻结，保留表达矩阵的全部评估基因。 |
| [CHAT-GNN_INR_NoContrast](catalog/CHAT-GNN_INR_NoContrast.md) | 拆分对照 | [05 CHAT-GNN](#ref5)<br>[03 TabINR](#ref3) | 在 CHAT-GNN 与 INR 组合中把校正头的六项直接组合特征置零。 |
| [CHAT-GNN_INR_NoGene](catalog/CHAT-GNN_INR_NoGene.md) | 拆分对照 | [05 CHAT-GNN](#ref5)<br>[03 TabINR](#ref3) | 在 CHAT-GNN 与 INR 组合中把基因嵌入置零并冻结。 |
| [CHAT-GNN_Perm1](catalog/CHAT-GNN_Perm1.md) | 拆分对照 | [05 CHAT-GNN](#ref5)<br>[03 TabINR](#ref3) | 保留图与正弦校正头，按靶点重排基因嵌入索引，置换种子为 20261212。 |
| [CHAT-GNN_Perm2](catalog/CHAT-GNN_Perm2.md) | 拆分对照 | [05 CHAT-GNN](#ref5)<br>[03 TabINR](#ref3) | 重复索引重排对照，置换种子为 20261213。两组置换都保持实测值顺序。 |
| [CHAT-GNN_Rewired_INR](catalog/CHAT-GNN_Rewired_INR.md) | 拆分对照 | [05 CHAT-GNN](#ref5)<br>[03 TabINR](#ref3) | 固定重连条件图，再对修改后的主干使用 INR 校正。 |
| [CHAT-GNN_Self_INR](catalog/CHAT-GNN_Self_INR.md) | 拆分对照 | [05 CHAT-GNN](#ref5)<br>[03 TabINR](#ref3) | 条件图只保留自身信息，随后使用 INR 校正。 |
| [CHAT-GNN_SiLU](catalog/CHAT-GNN_SiLU.md) | 拆分对照 | [05 CHAT-GNN](#ref5)<br>[03 TabINR](#ref3) | 保留条件图与残差头的输入和宽度，用 SiLU 替换正弦激活。 |
| [CHAT-GNN_SiLU_NoContrast](catalog/CHAT-GNN_SiLU_NoContrast.md) | 拆分对照 | [05 CHAT-GNN](#ref5)<br>[03 TabINR](#ref3) | 用 SiLU 替换正弦激活，并将六项直接组合特征置零。 |
| [CHAT-GNN_Weighted_INR](catalog/CHAT-GNN_Weighted_INR.md) | 拆分对照 | [05 CHAT-GNN](#ref5)<br>[03 TabINR](#ref3) | 先按组汇总逐细胞误差训练图分支，再做 INR 校正。 |
| [Bias:CHAT-GNN](catalog/Bias-CHAT-GNN.md) | 拆分对照 | [05 CHAT-GNN](#ref5) | 估计可见单靶的逐基因平均训练残差，全部加回图模型预测。 |
| [CHAT-GNN_Rewired](catalog/CHAT-GNN_Rewired.md) | 拆分对照 | [05 CHAT-GNN](#ref5) | 固定重连条件图，检验原来的相邻关系有无额外贡献。 |
| [CHAT-GNN_Self](catalog/CHAT-GNN_Self.md) | 拆分对照 | [05 CHAT-GNN](#ref5) | 每个条件只使用自身信息，移除邻居之间的信息传递。 |
| [CHAT-GNN_Weighted](catalog/CHAT-GNN_Weighted.md) | 拆分对照 | [05 CHAT-GNN](#ref5) | 按组汇总逐细胞误差，检验不同组的样本数对结果的影响。 |
| [ScaledBias:CHAT-GNN](catalog/ScaledBias-CHAT-GNN.md) | 拆分对照 | [05 CHAT-GNN](#ref5) | 对上述逐基因平均训练残差，用验证集选取一个 0 到 1 之间的统一缩放比例。 |
| [Policy](catalog/early-Policy.md) | 补充对照 | [REINFORCE](#ref92) | Policy 每次抽一种候选，以相对原版的平方误差改善为奖励，推断时对四个候选按概率加权。 |
| [Router](catalog/early-Router.md) | 补充对照 | [门控专家混合](#ref91) | Router 对每个基因产生四个权重。训练时直接使用四个候选的平方误差，推断时按概率加权。 |
| [Uniform](catalog/early-Uniform.md) | 补充对照 | 本项目固定对照 | 同一组四个候选各占 1/4，不训练选择器。固定等权是本项目的对照设置。 |

<a id="simple"></a>

## 六条简单基线

训练条件平均效应、双靶减搭档、三靶减双靶、三靶校正、可见单靶训练均值和零效应沿用上周项目的评估规则。零测时没有可见的目标单靶，零效应预测的 Pearson 无定义。 [原零测实现](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/baselines/run.py) · [原全测实现](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/baselines/full.py) · [公式与使用条件](../results/formulas.md)

<details>
<summary>完整作者名单和论文链接（12 篇）</summary>

- **11 PerturBench LatentAdditive**　Yan Wu, Esther Wershof, Sebastian Schmon, Marcel Nassar, Błażej Osiński, Ridvan Eksi, Zichao Yan, Rory Stark, Kun Zhang, Thore Graepel，[PerturBench: Benchmarking Machine Learning Models for Cellular Perturbation Analysis](https://papers.nips.cc/paper_files/paper/2025/hash/8aee537279a66ced96319dfca3c00002-Abstract-Datasets_and_Benchmarks_Track.html)（NeurIPS 2025 数据集与基准赛道）。
- **01 ReMasker**　Tianyu Du, Luca Melis, Ting Wang，[ReMasker: Imputing Tabular Data with Masked Autoencoding](https://proceedings.iclr.cc/paper_files/paper/2024/hash/258d234a229d1612a565f9d9a63e3e80-Abstract-Conference.html)（ICLR 2024）。
- **02 PMAE**　Jungkyu Kim, Kibok Lee, Taeyoung Park，[To Predict or Not to Predict? Proportionally Masked Autoencoders for Tabular Data Imputation](https://ojs.aaai.org/index.php/AAAI/article/view/33967)（AAAI 2025）。
- **03 TabINR**　Vincent Ochs, Florentin Bieder, Sidaty el Hadramy, Paul Friedrich, Stephanie Taha-Mehlitz, Anas Taha, Philippe C. Cattin，[TabINR: An Implicit Neural Representation Framework for Tabular Data Imputation](https://arxiv.org/abs/2510.01136)（arXiv 2025 预印本）。
- **04 Polynormer**　Chenhui Deng, Zichao Yue, Zhiru Zhang，[Polynormer: Polynomial-Expressive Graph Transformer in Linear Time](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4ff87ac8f2f86bd471e25bed6eb69d77-Abstract-Conference.html)（ICLR 2024）。
- **05 CHAT-GNN**　Tuğrul Hasan Karabulut, İnci M. Baytaş，[Channel-Attentive Graph Neural Networks](https://ieeexplore.ieee.org/document/10884168)（IEEE ICDM 2024）。
- **06 TaylorNet**　Liwen Xu, Jiali Chen, Zhonghua Han, Yongxia Zhang，[TaylorNet: A novel approach for spectral filter learning on graph data](https://doi.org/10.1016/j.neucom.2024.128358)（Neurocomputing 2024）。
- **07 RealMLP**　David Holzmüller, Léo Grinsztajn, Ingo Steinwart，[Better by default: Strong pre-tuned MLPs and boosted trees on tabular data](https://proceedings.neurips.cc/paper_files/paper/2024/hash/2ee1c87245956e3eaa71aaba5f5753eb-Abstract-Conference.html)（NeurIPS 2024）。
- **08 TabR**　Yury Gorishniy, Ivan Rubachev, Nikolay Kartashev, Daniil Shlenskii, Akim Kotelnikov, Artem Babenko，[TabR: Tabular Deep Learning Meets Nearest Neighbors](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4ef594af0d9a519db8fb292452c461fa-Abstract-Conference.html)（ICLR 2024）。
- **18 Set Transformer**　Juho Lee, Yoonho Lee, Jungtaek Kim, Adam Kosiorek, Seungjin Choi, Yee Whye Teh，[Set Transformer: A Framework for Attention-based Permutation-Invariant Neural Networks](https://proceedings.mlr.press/v97/lee19d.html)（ICML 2019）。
- **REINFORCE**　Ronald J. Williams，[Simple statistical gradient-following algorithms for connectionist reinforcement learning](https://link.springer.com/article/10.1007/BF00992696)（Machine Learning 8, 229–256 (1992)）。
- **门控专家混合**　Robert A. Jacobs, Michael I. Jordan, Steven J. Nowlan, Geoffrey E. Hinton，[Adaptive Mixtures of Local Experts](https://pubmed.ncbi.nlm.nih.gov/31141872/)（Neural Computation 3(1), 79–87 (1991)）。

</details>
