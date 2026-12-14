# 方法与论文总表

[33 项配置与论文出处](sources.md) · [近五年强化学习与预训练候选](recent.md)

[首页](../README.md) · [周末配置与实现](origins.md) · [原始配置索引](catalog/README.md)

| 原编号与方法 | 论文 | 出处 | 改在何处 | 借鉴内容 |
| --- | --- | --- | --- | --- |
| 01 · [ReMasker](ReMasker.md) | [ReMasker: Imputing Tabular Data with Masked Autoencoding](https://proceedings.iclr.cc/paper_files/paper/2024/hash/258d234a229d1612a565f9d9a63e3e80-Abstract-Conference.html)<br>Du 等 | ICLR 2024 | 主干训练之前 | 先遮挡表达值做去噪预训练，再还原单靶 |
| 02 · [PMAE](PMAE.md) | [To Predict or Not to Predict? Proportionally Masked Autoencoders for Tabular Data Imputation](https://ojs.aaai.org/index.php/AAAI/article/view/33967)<br>Kim 等 | AAAI 2025 | 扰动编码 | 遮住待预测条件，用其他条件的效应辅助编码 |
| 03 · [TabINR](TabINR.md) | [TabINR: An Implicit Neural Representation Framework for Tabular Data Imputation](https://arxiv.org/abs/2510.01136)<br>Ochs 等 | arXiv 2025<br>预印本 | 预测之后 | 把基因当作坐标，预测原版还差多少 |
| 04 · [Polynormer](Polynormer.md) | [Polynormer: Polynomial-Expressive Graph Transformer in Linear Time](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4ff87ac8f2f86bd471e25bed6eb69d77-Abstract-Conference.html)<br>Deng 等 | ICLR 2024 | 扰动编码 | 把局部邻居和全图信息合到同一条图分支 |
| 05 · [CHAT-GNN](CHAT-GNN.md) | [Channel-Attentive Graph Neural Networks](https://ieeexplore.ieee.org/document/10884168)<br>Karabulut 与 Baytaş | IEEE ICDM 2024 | 扰动编码 | 按通道给相邻扰动条件分配权重 |
| 06 · [TaylorNet](TaylorNet.md) | [TaylorNet: A novel approach for spectral filter learning on graph data](https://doi.org/10.1016/j.neucom.2024.128358)<br>Xu 等 | Neurocomputing<br>2024 | 扰动编码 | 在条件图上学习不同阶数的邻居信息 |
| 07 · [RealMLP](RealMLP.md) | [Better by default: Strong pre-tuned MLPs and boosted trees on tabular data](https://proceedings.neurips.cc/paper_files/paper/2024/hash/2ee1c87245956e3eaa71aaba5f5753eb-Abstract-Conference.html)<br>Holzmüller 等 | NeurIPS 2024 | 对照编码之前 | 让每个基因有独立的输入缩放系数 |
| 08 · [TabR](TabR.md) | [TabR: Tabular Deep Learning Meets Nearest Neighbors](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4ef594af0d9a519db8fb292452c461fa-Abstract-Conference.html)<br>Gorishniy 等 | ICLR 2024 | 预测之后 | 借用相似训练记录的残差校正预测 |
| 18 · [Set Transformer](SetTransformer.md) | [Set Transformer: A Framework for Attention-based Permutation-Invariant Neural Networks](https://proceedings.mlr.press/v97/lee19d.html)<br>Lee 等 | ICML 2019 | 扰动编码 | 让同时出现的靶点彼此分配注意力 |
| 🟧 [scMAE](../modules/design.md#scmae) | [scMAE: a masked autoencoder for single-cell RNA-seq clustering](https://pmc.ncbi.nlm.nih.gov/articles/PMC10832357/) | Bioinformatics 2024 | 表达编码器 | 识别实际改变位置并重建原值 |
| 🟧 [ReMax](../modules/design.md#remax) | [ReMax: A Simple, Effective, and Efficient Reinforcement Learning Method for Aligning Large Language Models](https://proceedings.mlr.press/v235/li24cd.html) | ICML 2024 | 主干预测后 | 用当前贪心动作作奖励参照 |

[主干 LatentAdditive 所在论文](https://papers.nips.cc/paper_files/paper/2025/hash/8aee537279a66ced96319dfca3c00002-Abstract-Datasets_and_Benchmarks_Track.html)<br>Wu 等 · [新增 scMAE 与 ReMax 的实现依据](strategies.md) · [完整配置索引](../data/configurations.csv)
