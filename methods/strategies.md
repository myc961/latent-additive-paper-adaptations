# 强化学习与预训练

[首页](../README.md) · [分组与数据划分](../protocol/README.md) · [评分规则](../results/formulas.md)

<a id="training"></a>

## LatentAdditive 的两个新增模块

| 选用的论文 | 接入位置 | 本项目的做法 | 作者代码 |
| --- | --- | --- | --- |
| [scMAE](https://pmc.ncbi.nlm.nih.gov/articles/PMC10832357/) · Bioinformatics 2024 | 训练前，表达编码器 | 在同一捕获批次中替换部分基因表达，预测哪些值真的变了，同时重建原表达。预训练后只保留表达编码器，再训练原版主干。 | [输入扰动](https://github.com/CSUBioGroup/scMAE/blob/599e443538cb081f994729cf2d9d3cbaffd40e94/datasets.py#L246-L253) · [双损失](https://github.com/CSUBioGroup/scMAE/blob/599e443538cb081f994729cf2d9d3cbaffd40e94/model.py#L32-L55) |
| [ReMax](https://proceedings.mlr.press/v235/li24cd.html) · ICML 2024 | 训练后，单靶预测校正 | 冻结主干，用一个选择器比较四种候选。奖励衡量随机抽取的候选比当前概率最高的候选减少多少误差。 | [贪心参照](https://github.com/liziniu/ReMax/blob/536ba49cc2f9a1a76941045388a44757e2533e75/step3_rlhf_finetuning/remax_trainer.py#L147-L155) · [奖励和更新](https://github.com/liziniu/ReMax/blob/536ba49cc2f9a1a76941045388a44757e2533e75/step3_rlhf_finetuning/remax_trainer.py#L274-L301) |

两篇论文分别提供预训练和奖励计算的思路。下游任务保持为三靶还原单靶。两个数据集均做零测、全测，单独加两项和联合加入分开报告。完成逐折核对前不填分数。

<a id="recent"></a>

[六篇近五年文章及适用条件](recent.md) · [零测时的数据隔离](recent.md#proxy)
