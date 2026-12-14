# 强化学习与预训练

[首页](../README.md) · [分组与数据划分](../protocol/README.md) · [评分规则](../results/formulas.md)

<a id="training"></a>

## LatentAdditive 的两个新增模块

| 选用的论文 | 接入位置 | 本项目的做法 | 作者代码 |
| --- | --- | --- | --- |
| [scMAE](https://pmc.ncbi.nlm.nih.gov/articles/PMC10832357/) · Bioinformatics 2024 | 训练前，表达编码器 | 在同一捕获批次中替换部分基因表达，预测哪些值真的变了，同时重建原表达。预训练后只保留表达编码器，再训练原版主干。 | [输入扰动](https://github.com/CSUBioGroup/scMAE/blob/599e443538cb081f994729cf2d9d3cbaffd40e94/datasets.py#L246-L253) · [双损失](https://github.com/CSUBioGroup/scMAE/blob/599e443538cb081f994729cf2d9d3cbaffd40e94/model.py#L32-L55) |
| [ReMax](https://proceedings.mlr.press/v235/li24cd.html) · ICML 2024 | 训练后，单靶预测校正 | 冻结主干，用一个选择器比较四种候选。奖励衡量随机抽取的候选比当前概率最高的候选减少多少误差。 | [贪心参照](https://github.com/liziniu/ReMax/blob/536ba49cc2f9a1a76941045388a44757e2533e75/step3_rlhf_finetuning/remax_trainer.py#L147-L155) · [奖励和更新](https://github.com/liziniu/ReMax/blob/536ba49cc2f9a1a76941045388a44757e2533e75/step3_rlhf_finetuning/remax_trainer.py#L274-L301) |

**六种子平均 ATE-Pearson ↑**　同一数据集、设置、三靶组、目标和种子配对。每个分数包含 12 个还原方向 × 6 个训练种子。四项均分及增量用未取整值计算。

| LatentAdditive 配置 | GSE90063 零测 | GSE90063 全测 | GSE211862 零测 | GSE211862 全测 | 四项均分 | 较原版 | 提升的种子 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [＋scMAE 和 ReMax](../modules/design.md#joint) | 0.676123 | 0.624630 | 0.653647 | 0.804189 | 0.689647 | +0.001527 | 4/6 |
| [＋scMAE 预训练](../modules/design.md#scmae) | 0.675933 | 0.623463 | 0.651762 | 0.805812 | 0.689243 | +0.001122 | 3/6 |
| [＋ReMax 强化学习](../modules/design.md#remax) | 0.675157 | 0.626271 | 0.648454 | 0.803697 | 0.688395 | +0.000274 | 5/6 |
| [原版 LatentAdditive](../modules/design.md#backbone) | 0.674956 | 0.625197 | 0.647048 | 0.805282 | 0.688120 | 参照 | 参照 |

联合配置在 GSE90063、GSE211862 的零测分别提高 **0.001167、0.006599**，全测分别下降 **0.000567、0.001093**。四项均分提高 0.001527，配对差的跨种子样本标准差为 0.002719。GSE211862 零测的 ATE-R² 同时从 0.350221 降至 0.330965。现有结果不足以说明联合方案稳定领先。

[四项指标与稳定性](../modules/README.md#metrics) · [16 组预测和训练曲线](../modules/README.md#plots) · [改动与作者代码](../modules/design.md) · [逐靶分数](../modules/results/scores.csv) · [复算步骤](../modules/run.md)

<details>
<summary>与上周同一个种子 1905 比较</summary>

| LatentAdditive 配置 | GSE90063 零测 | GSE90063 全测 | GSE211862 零测 | GSE211862 全测 | 四项均分 | 较原版 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [＋scMAE 和 ReMax](../modules/design.md#joint) | 0.680689 | 0.624638 | 0.645788 | 0.803689 | 0.688701 | +0.000910 |
| [＋ReMax 强化学习](../modules/design.md#remax) | 0.679938 | 0.628030 | 0.640856 | 0.805639 | 0.688616 | +0.000825 |
| [＋scMAE 预训练](../modules/design.md#scmae) | 0.680284 | 0.623385 | 0.642363 | 0.805093 | 0.687781 | −0.000009 |
| [原版 LatentAdditive](../modules/design.md#backbone) | 0.679689 | 0.626983 | 0.638107 | 0.806384 | 0.687791 | 参照 |

1905 已包含在上面的六个种子中。这里单列该次结果，便于和上周固定种子表逐一对照。

</details>

![六个种子的变化](../modules/plots/paired.png)

[对照、单项与联合的示例组](../modules/groups/GSE90063-zero-p1.md)

![示例组五个阶段的训练和验证记录](../modules/plots/GSE90063-zero-p1-loss-s1905.png)

<a id="recent"></a>

[六篇近五年文章及适用条件](recent.md) · [后续可检验的内层留出方案](recent.md#proxy)
