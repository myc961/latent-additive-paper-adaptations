# 实现入口与复核范围

[33 项配置与论文出处](../methods/sources.md) · [近五年强化学习与预训练候选](../methods/recent.md)

[首页](../README.md) · [分场景结果](../results/settings.md) · [组合与拆分对照](../results/ablations.md) · [六种子复核](../results/seeds.md) · [强化学习与预训练](../methods/strategies.md) · [图和损失曲线](../gallery/README.md) · [复算](../data/README.md)

本项目整理了[原仓库的实验](https://github.com/myc961/latent-additive-recovery/tree/30554bcf9bbb400dde295086700486c5c6b4ecf1)。历史训练脚本保持原样。原版数据流程与 LatentAdditive 的重训步骤见[按单折重训的说明](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/training/README.md)，数据与划分取自 [31 法的固定版本](https://github.com/myc961/triplet-single-target-recovery-31/tree/242a016964e19dfebd79205663b4f61af85b877a/protocol)。

## 新增模块与运行入口

[设计说明及论文依据](../modules/design.md) · [复算和重训输入](../modules/run.md) · [训练曲线](../modules/README.md#plots)

| 配置 | 新增步骤 | 主种子数 | 脚本 |
| --- | --- | ---: | --- |
| scMAE | 同批次基因替换、位置识别与复原、微调 | 6 | [主干](../modules/code/core.py) · [预训练](../modules/code/train.py) |
| ReMax | 冻结原版，训练单步选择器 | 6 | [训练](../modules/code/train_policy.py) |
| 联合 | 冻结预训练后的模型，另训选择器 | 6 | [复用及核对](../modules/code/score.py) |

## 历史模块与原始实现

各行链接指向实验存档对应的固定版本。点配置名可核对问题、出处、改动与计分。代码摘录展示关键实现，依赖原脚本上下文。

| 原始配置 | 上周编号或来源 | 种子数 | 代码位置 |
| --- | --- | ---: | ---: |
| [Base](../methods/catalog/Base.md) | #11 | 6 | [model.py](../methods/implementation/model.md) · [fit.py](../methods/implementation/fit.md) · [more_seeds/model.py](../methods/implementation/more_seeds-model.md) · [more_seeds/fit.py](../methods/implementation/more_seeds-fit.md) |
| [INR](../methods/catalog/INR.md) | #03 | 6 | [model.py](../methods/implementation/model.md) · [fit.py](../methods/implementation/fit.md) · [more_seeds/model.py](../methods/implementation/more_seeds-model.md) · [more_seeds/fit.py](../methods/implementation/more_seeds-fit.md) · [calibrate.py](../methods/implementation/calibrate.md) · [more_seeds/calibrate.py](../methods/implementation/more_seeds-calibrate.md) |
| [CHAT-GNN](../methods/catalog/CHAT-GNN.md) | #05 | 6 | [model.py](../methods/implementation/model.md) · [fit.py](../methods/implementation/fit.md) · [more_seeds/model.py](../methods/implementation/more_seeds-model.md) · [more_seeds/fit.py](../methods/implementation/more_seeds-fit.md) |
| [TaylorNet](../methods/catalog/early-TaylorNet.md) | #06 | 1 | [图网络与PMAE消融/model.py](../methods/implementation/early-graph-model.md) · [图网络与PMAE消融/fit.py](../methods/implementation/early-graph-fit.md) |
| [GateSet](../methods/catalog/early-GateSet.md) | #18 | 1 | [六组消融/model.py](../methods/implementation/early-six-model.md) · [六组消融/fit.py](../methods/implementation/early-six-fit.md) |
| [Scale](../methods/catalog/early-Scale.md) | #07 | 1 | [十模块消融/model.py](../methods/implementation/early-ten-model.md) · [十模块消融/fit.py](../methods/implementation/early-ten-fit.md) |
| [Mask](../methods/catalog/early-Mask.md) | #01 | 1 | [十模块消融/model.py](../methods/implementation/early-ten-model.md) · [十模块消融/fit.py](../methods/implementation/early-ten-fit.md) |
| [Polynormer](../methods/catalog/early-Polynormer.md) | #04 | 1 | [图网络与PMAE消融/model.py](../methods/implementation/early-graph-model.md) · [图网络与PMAE消融/fit.py](../methods/implementation/early-graph-fit.md) |
| [Retrieval](../methods/catalog/early-Retrieval.md) | #08 | 1 | [十模块消融/heads.py](../methods/implementation/early-ten-heads.md) |
| [PMAE](../methods/catalog/early-PMAE.md) | #02 | 1 | [图网络与PMAE消融/model.py](../methods/implementation/early-graph-model.md) · [图网络与PMAE消融/fit.py](../methods/implementation/early-graph-fit.md) |
| [Uniform](../methods/catalog/early-Uniform.md) | 项目对照 | 1 | [十模块消融/heads.py](../methods/implementation/early-ten-heads.md) |
| [CHAT-GNN_INR](../methods/catalog/CHAT-GNN_INR.md) | #03 / #05 | 6 | [model.py](../methods/implementation/model.md) · [fit.py](../methods/implementation/fit.md) · [more_seeds/model.py](../methods/implementation/more_seeds-model.md) · [more_seeds/fit.py](../methods/implementation/more_seeds-fit.md) · [calibrate.py](../methods/implementation/calibrate.md) · [more_seeds/calibrate.py](../methods/implementation/more_seeds-calibrate.md) |
| [TaylorNet_INR](../methods/catalog/early-TaylorNet_INR.md) | #03 / #06 | 1 | [图网络与PMAE消融/model.py](../methods/implementation/early-graph-model.md) · [图网络与PMAE消融/calibrate.py](../methods/implementation/early-graph-calibrate.md) |
| [Polynormer_INR](../methods/catalog/early-Polynormer_INR.md) | #03 / #04 | 1 | [图网络与PMAE消融/model.py](../methods/implementation/early-graph-model.md) · [图网络与PMAE消融/calibrate.py](../methods/implementation/early-graph-calibrate.md) |
| [PMAE_INR](../methods/catalog/early-PMAE_INR.md) | #02 / #03 | 1 | [图网络与PMAE消融/model.py](../methods/implementation/early-graph-model.md) · [图网络与PMAE消融/calibrate.py](../methods/implementation/early-graph-calibrate.md) |
| [NoContrast](../methods/catalog/early-NoContrast.md) | #03 | 1 | [十模块消融/NoContrast.py](../methods/implementation/early-ten-NoContrast.md) |
| [NoGene](../methods/catalog/early-NoGene.md) | #03 | 1 | [十模块消融/NoGene.py](../methods/implementation/early-ten-NoGene.md) |
| [CHAT-GNN_INR_NoContrast](../methods/catalog/CHAT-GNN_INR_NoContrast.md) | #03 / #05 | 3 | [model.py](../methods/implementation/model.md) · [fit.py](../methods/implementation/fit.md) · [followup/head_controls.py](../methods/implementation/followup-head_controls.md) |
| [CHAT-GNN_INR_NoGene](../methods/catalog/CHAT-GNN_INR_NoGene.md) | #03 / #05 | 3 | [model.py](../methods/implementation/model.md) · [fit.py](../methods/implementation/fit.md) · [followup/head_controls.py](../methods/implementation/followup-head_controls.md) |
| [CHAT-GNN_Perm1](../methods/catalog/CHAT-GNN_Perm1.md) | #03 / #05 | 3 | [model.py](../methods/implementation/model.md) · [fit.py](../methods/implementation/fit.md) · [gene_id/id_control.py](../methods/implementation/gene_id-id_control.md) |
| [CHAT-GNN_Perm2](../methods/catalog/CHAT-GNN_Perm2.md) | #03 / #05 | 3 | [model.py](../methods/implementation/model.md) · [fit.py](../methods/implementation/fit.md) · [gene_id/id_control.py](../methods/implementation/gene_id-id_control.md) |
| [CHAT-GNN_Rewired_INR](../methods/catalog/CHAT-GNN_Rewired_INR.md) | #03 / #05 | 6 | [followup/model.py](../methods/implementation/followup-model.md) · [followup/fit.py](../methods/implementation/followup-fit.md) · [graph_repeat/model.py](../methods/implementation/graph_repeat-model.md) · [graph_repeat/fit.py](../methods/implementation/graph_repeat-fit.md) · [followup/calibrate.py](../methods/implementation/followup-calibrate.md) · [graph_repeat/calibrate.py](../methods/implementation/graph_repeat-calibrate.md) |
| [CHAT-GNN_Self_INR](../methods/catalog/CHAT-GNN_Self_INR.md) | #03 / #05 | 6 | [followup/model.py](../methods/implementation/followup-model.md) · [followup/fit.py](../methods/implementation/followup-fit.md) · [graph_repeat/model.py](../methods/implementation/graph_repeat-model.md) · [graph_repeat/fit.py](../methods/implementation/graph_repeat-fit.md) · [followup/calibrate.py](../methods/implementation/followup-calibrate.md) · [graph_repeat/calibrate.py](../methods/implementation/graph_repeat-calibrate.md) |
| [CHAT-GNN_SiLU](../methods/catalog/CHAT-GNN_SiLU.md) | #03 / #05 | 3 | [model.py](../methods/implementation/model.md) · [fit.py](../methods/implementation/fit.md) · [followup/head_controls.py](../methods/implementation/followup-head_controls.md) |
| [CHAT-GNN_SiLU_NoContrast](../methods/catalog/CHAT-GNN_SiLU_NoContrast.md) | #03 / #05 | 3 | [model.py](../methods/implementation/model.md) · [fit.py](../methods/implementation/fit.md) · [followup/head_controls.py](../methods/implementation/followup-head_controls.md) |
| [CHAT-GNN_Weighted_INR](../methods/catalog/CHAT-GNN_Weighted_INR.md) | #03 / #05 | 6 | [followup/model.py](../methods/implementation/followup-model.md) · [followup/fit.py](../methods/implementation/followup-fit.md) · [graph_repeat/model.py](../methods/implementation/graph_repeat-model.md) · [graph_repeat/fit.py](../methods/implementation/graph_repeat-fit.md) · [followup/calibrate.py](../methods/implementation/followup-calibrate.md) · [graph_repeat/calibrate.py](../methods/implementation/graph_repeat-calibrate.md) |
| [Bias:CHAT-GNN](../methods/catalog/Bias-CHAT-GNN.md) | #05 | 6 | [bias_six/controls.py](../methods/implementation/bias_six-controls.md) · [gene_bias/freeze.py](../methods/implementation/gene_bias-freeze.md) |
| [CHAT-GNN_Rewired](../methods/catalog/CHAT-GNN_Rewired.md) | #05 | 6 | [followup/model.py](../methods/implementation/followup-model.md) · [followup/fit.py](../methods/implementation/followup-fit.md) · [graph_repeat/model.py](../methods/implementation/graph_repeat-model.md) · [graph_repeat/fit.py](../methods/implementation/graph_repeat-fit.md) |
| [CHAT-GNN_Self](../methods/catalog/CHAT-GNN_Self.md) | #05 | 6 | [followup/model.py](../methods/implementation/followup-model.md) · [followup/fit.py](../methods/implementation/followup-fit.md) · [graph_repeat/model.py](../methods/implementation/graph_repeat-model.md) · [graph_repeat/fit.py](../methods/implementation/graph_repeat-fit.md) |
| [CHAT-GNN_Weighted](../methods/catalog/CHAT-GNN_Weighted.md) | #05 | 6 | [followup/model.py](../methods/implementation/followup-model.md) · [followup/fit.py](../methods/implementation/followup-fit.md) · [graph_repeat/model.py](../methods/implementation/graph_repeat-model.md) · [graph_repeat/fit.py](../methods/implementation/graph_repeat-fit.md) |
| [ScaledBias:CHAT-GNN](../methods/catalog/ScaledBias-CHAT-GNN.md) | #05 | 6 | [bias_six/controls.py](../methods/implementation/bias_six-controls.md) · [gene_bias/freeze.py](../methods/implementation/gene_bias-freeze.md) |

## 可直接运行的范围

[verify.py](../verify.py) 从逐基因效应重算指标，核验逐轮日志和选点。[plot.py](../plot.py) 从相同记录绘图。改动配置中的部分历史运行依赖原始训练环境，本仓库未提供能从原始细胞重训全部配置的一键命令。
