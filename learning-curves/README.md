# 训练、验证与停止记录

[首页](../README.md) · [分场景结果](../results/settings.md) · [组合与拆分对照](../results/ablations.md) · [六种子复核](../results/seeds.md) · [强化学习与预训练](../methods/strategies.md) · [图和损失曲线](../gallery/README.md) · [复算](../data/README.md)

曲线取自原训练日志。每张预测图下方显示该配置相应阶段的训练及验证均方误差（MSE），圆点标出选中轮次。曲线纵轴各自缩放，不同目标、阶段之间的绝对损失值不可直接比较。

[Policy、Router 和 Mask 的损失曲线](../methods/strategies.md) · [全部配置与选中轮次](checkpoints.csv) · [各组实测和预测](../gallery/README.md)

| 设置 | 逐轮记录 | 对应图集 |
| --- | --- | --- |
| GSE90063 零测 | [GSE90063-zero.csv.gz](GSE90063-zero.csv.gz) | [第 1 至 4 组](../gallery/GSE90063-zero.md) |
| GSE90063 全测 | [GSE90063-full.csv.gz](GSE90063-full.csv.gz) | [第 1 至 4 组](../gallery/GSE90063-full.md) |
| GSE211862 零测 | [GSE211862-zero.csv.gz](GSE211862-zero.csv.gz) | [第 1 至 4 组](../gallery/GSE211862-zero.md) |
| GSE211862 全测 | [GSE211862-full.csv.gz](GSE211862-full.csv.gz) | [第 1 至 4 组](../gallery/GSE211862-full.md) |

## 如何查看训练过程

- **fit** 为主干拟合或预训练后的微调，**head** 为冻结主干后的附加网络。各图仅显示该阶段的轮次。组合实验的主干曲线可按同一设置、组号、靶点及种子从对应单一模块查阅。
- **pre** 为 Mask 的固定 10 轮去噪训练。Policy、Router 的优化目标另见 objective 列。选点比较验证 MSE。
- **fixed** 为等权或近邻规则。**calibration** 为直接估计偏差的对照。这两类不产生额外训练曲线。
- 同一实验的逐轮表与选点表用 id、seed、direction、stage 关联。direction 对应[方向表](../data/directions.csv)的 truth_row。

## 各配置的训练记录

统计所有已有种子。每行是一类训练阶段。中位数按该阶段的实际轮次计算。验证 MSE 下降指选中轮次低于第一轮。预训练固定轮数，单独列出。

| 配置 | 阶段 | 记录数 | 停止轮次中位数 | 选中轮次中位数 | 验证误差下降数 |
| --- | --- | ---: | ---: | ---: | ---: |
| [Base](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/Base.md) | fit | 288 | 117 | 78 | 288 |
| [INR](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/INR.md) | head | 288 | 25 | 6 | 236 |
| [CHAT-GNN](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/CHAT-GNN.md) | fit | 288 | 115 | 78 | 288 |
| [TaylorNet](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/early-TaylorNet.md) | fit | 48 | 116.5 | 79 | 48 |
| [GateSet](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/early-GateSet.md) | fit | 48 | 111 | 78 | 48 |
| [Scale](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/early-Scale.md) | fit | 48 | 115.5 | 78 | 48 |
| [Mask](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/early-Mask.md) | pre | 48 | 10 | 10 | 固定 10 轮 |
| [Mask](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/early-Mask.md) | fit | 48 | 84 | 48 | 48 |
| [Polynormer](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/early-Polynormer.md) | fit | 48 | 113 | 78 | 48 |
| [PMAE](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/early-PMAE.md) | fit | 48 | 111 | 87.5 | 48 |
| [Policy](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/early-Policy.md) | head | 48 | 38 | 22.5 | 48 |
| [Router](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/early-Router.md) | head | 48 | 38 | 22.5 | 48 |
| [CHAT-GNN_INR](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/CHAT-GNN_INR.md) | head | 288 | 25 | 6 | 237 |
| [TaylorNet_INR](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/early-TaylorNet_INR.md) | head | 48 | 25 | 7 | 39 |
| [Polynormer_INR](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/early-Polynormer_INR.md) | head | 48 | 25.5 | 8 | 40 |
| [PMAE_INR](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/early-PMAE_INR.md) | head | 48 | 26 | 7 | 39 |
| [NoContrast](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/early-NoContrast.md) | head | 48 | 25 | 7 | 42 |
| [NoGene](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/early-NoGene.md) | head | 48 | 21 | 2 | 30 |
| [CHAT-GNN_INR_NoContrast](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/CHAT-GNN_INR_NoContrast.md) | head | 144 | 25 | 7 | 128 |
| [CHAT-GNN_INR_NoGene](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/CHAT-GNN_INR_NoGene.md) | head | 144 | 21 | 3 | 98 |
| [CHAT-GNN_Perm1](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/CHAT-GNN_Perm1.md) | head | 144 | 22 | 5 | 106 |
| [CHAT-GNN_Perm2](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/CHAT-GNN_Perm2.md) | head | 144 | 22 | 5 | 106 |
| [CHAT-GNN_Rewired_INR](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/CHAT-GNN_Rewired_INR.md) | head | 288 | 25 | 6 | 235 |
| [CHAT-GNN_Self_INR](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/CHAT-GNN_Self_INR.md) | head | 288 | 25 | 6 | 233 |
| [CHAT-GNN_SiLU](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/CHAT-GNN_SiLU.md) | head | 144 | 26 | 8 | 120 |
| [CHAT-GNN_SiLU_NoContrast](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/CHAT-GNN_SiLU_NoContrast.md) | head | 144 | 26 | 8 | 123 |
| [CHAT-GNN_Weighted_INR](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/CHAT-GNN_Weighted_INR.md) | head | 288 | 25 | 7 | 244 |
| [CHAT-GNN_Rewired](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/CHAT-GNN_Rewired.md) | fit | 288 | 113.5 | 78 | 288 |
| [CHAT-GNN_Self](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/CHAT-GNN_Self.md) | fit | 288 | 116 | 78.5 | 288 |
| [CHAT-GNN_Weighted](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/CHAT-GNN_Weighted.md) | fit | 288 | 111.5 | 77 | 288 |

4,368 条按验证集选轮的记录中，3,880 条选中轮次的验证 MSE 低于第一轮，488 条在第一轮即达到最低值。这些记录支持核查早停与选点过程。仅凭早停、曲线趋平或一次测试得分，无法证明所有模型都已收敛。
