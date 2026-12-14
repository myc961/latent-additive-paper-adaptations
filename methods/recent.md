# 近五年强化学习与预训练 · 三靶还原单靶

[首页](../README.md) · [已选模块](strategies.md) · [原始配置的出处](sources.md) · [划分规则](../protocol/README.md) · [评分定义](../results/formulas.md)

**筛选范围为 2022—2026 年，检索截至 2026 年 12 月 14 日。本轮选用 scMAE 和 ReMax，其余四项仅作备选。** 原论文解决的问题和本项目拟借用的部分分开记录。[本轮实测成绩及曲线](../modules/README.md)仅涉及这两篇。

恢复 A 时，模型要预测单独施加 A 相对对照的平均表达变化。训练中可以看到 AB、AC、BC 和 ABC。零测时看不到 A 单靶细胞。把 ABC 与 BC 相减只能得到 A 在 BC 背景下的边际效应，它与 A 单独的效应可能不同。

**选择 scMAE 和 ReMax。** 两项都能核对公开实现，沿用现有输入标签，分别测试表达预训练和奖励参照。若只看原任务涉及单细胞扰动的强化学习论文，优先看 [C2S-Scale](#c2s) 和 [PerturbCellRL](#pcrl)。

| 方向 | 论文与年份 | 原任务 | 可给 LatentAdditive 加什么 | 本任务的适用条件 |
| --- | --- | --- | --- | --- |
| 预训练 | [**CytoWave**](https://arxiv.org/abs/2611.02311)<br>arXiv 2026，预印本 | 单细胞扰动响应预测 | 先用训练对照学细胞状态，再对齐组合标签与表达变化。 | 备选。需要分别验证预训练与反向对齐。 [设计](#cytowave) |
| 预训练 | [**TABULA**](https://papers.nips.cc/paper_files/paper/2025/hash/95d590995a8722259c61e094b62b25ac-Abstract-Conference.html)<br>NeurIPS 2025 | 单细胞表征学习，含扰动评测 | 在遮挡重建之外，让同一细胞的两种输入得到接近的表示。 | 只需要训练表达矩阵，可与 Mask 配对比较。 [设计](#tabula) |
| 预训练 | [**scMAE**](https://pmc.ncbi.nlm.nih.gov/articles/PMC10832357/)<br>Bioinformatics 2024 | 单细胞聚类 | 打乱同一基因在部分细胞中的取值，学习辨认并恢复被改动的位置。 | 已完成。用已有表达矩阵生成掩码标签。 [设计](#scmae) |
| 强化学习 | [**ReMax**](https://proceedings.mlr.press/v235/li24cd.html)<br>ICML 2024，预印本首发于 2023 年 | 语言模型对齐 | 保留四个候选，把奖励参照改成当前策略最可能选择的候选。 | 已完成。复用四候选和验证指标。 [设计](#remax) |
| 强化学习 | [**C2S-Scale**](https://pmc.ncbi.nlm.nih.gov/articles/PMC12632461/)<br>bioRxiv 2025 首发，2026 年第 4 版，预印本 | 单细胞扰动响应等任务 | 对同一预测问题采样多组权重，用组内相对表现更新策略。 | 适合比较整条效应向量。只移植组内奖励思路。 [设计](#c2s) |
| 强化学习 | [**PerturbCellRL**](https://arxiv.org/abs/2606.27752v3)<br>arXiv 2026，第 3 版，预印本 | 单细胞扰动分布预测 | 比较预测与实测细胞群的分布，检查模型是否只学到了均值。 | 有条件。须能生成逐细胞样本，汇总均值不够。 [设计](#pcrl) |

## 预训练

<a id="cytowave"></a>

### CytoWave　先学对照，再把组合变化与标签对齐

Yuwei Miao 等，[CytoWave: Perturbation-Centric Pretraining for Single-Cell Response Prediction](https://arxiv.org/abs/2611.02311)（arXiv 2026，预印本）。

**原论文。** [方法第 3.3 节](https://arxiv.org/html/2611.02311v1)从对照表达学习基础状态，再联合预测扰动后表达，并从隐状态变化反推被遮挡的扰动信息。原文使用多数据集预训练。它的逆向目标是辨认扰动信号，本项目的输出仍是 2,000 个基因的单靶效应。

**如何改。** 首先只对本折训练对照的表达做遮挡重建，初始化表达编码器。随后在原版预测损失之外，加一项训练约束。对每个可见条件，求同批扰动与对照的平均隐向量之差，让它更接近该条件的扰动编码。相同条件的样本不能互当负例。只用本地可见标签，不加载跨物种词表或外部权重。

**怎样判断。** 分开比较原版、只做对照预训练、只加标签对齐、两者一起加。另用原有 [Mask](catalog/early-Mask.md) 区分对照专用预训练和全体训练细胞去噪。训练对照少时记录可用数和更新步数，避免把训练时长带来的变化归给新损失。

<a id="tabula"></a>

### TABULA　同时保留细胞与基因信息

Jiayuan Ding 等，[TABULA: A Tabular Self-Supervised Foundation Model for Single-Cell Transcriptomics](https://papers.nips.cc/paper_files/paper/2025/hash/95d590995a8722259c61e094b62b25ac-Abstract-Conference.html)（NeurIPS 2025）。

**原论文。** [图 2 与方法第 3 节](https://papers.nips.cc/paper_files/paper/2025/file/95d590995a8722259c61e094b62b25ac-Paper-Conference.pdf)在细胞 × 基因矩阵上同时学习按列重建基因、按行对比细胞表示。

**如何改。** 保持 LatentAdditive 的表达编码器和扰动分支，用同一训练细胞的原始行与受扰动行作正样本。先做基因重建，再单独测试加入细胞对比损失的效果。无需细胞类型标签或联邦训练。注意同一条件下的不同细胞可能很相似，强行把它们推远可能损害条件均值预测。

<a id="scmae"></a>

### scMAE　检验遮挡方式会不会影响恢复

Zhaoyu Fang、Ruiqing Zheng、Min Li，[scMAE: a masked autoencoder for single-cell RNA-seq clustering](https://pmc.ncbi.nlm.nih.gov/articles/PMC10832357/)（Bioinformatics 2024）。

**原论文。** [方法部分](https://doi.org/10.1093/bioinformatics/btae020)对部分基因表达做列内打乱，训练模型识别打乱位置并重建表达，用于学习聚类表示。

**实际改法。** 同一捕获批次内替换基因表达，以实际发生变化的位置为标签，同时训练检测与重建。微调前移除辅助头。仅完成这两个变化一起使用的[预训练实验](../modules/design.md#scmae)，未分离各项贡献。

## 强化学习

<a id="remax"></a>

### ReMax　只更换奖励的参照

Ziniu Li 等，[ReMax: A Simple, Effective, and Efficient Reinforcement Learning Method for Aligning Large Language Models](https://proceedings.mlr.press/v235/li24cd.html)（ICML 2024，预印本首发于 2023 年）。

**原论文。** [ReMax 初稿](https://arxiv.org/abs/2310.10505)使用当前模型贪心输出的奖励作为参照，以降低策略梯度估计的波动。这一步适用于已有的单步选择器。原论文没有评估本项目的两个数据集。

**本项目改法。** 保留四个候选，用训练侧单靶真值计算抽样候选与当前最高概率候选的平方误差差值，按训练残差尺度归一化。选择参照时不用真实误差。推断仍按概率加权。具体设置及结果以[当前模块页](strategies.md)为准。

<a id="c2s"></a>

### C2S-Scale　按整条效应向量比较多个候选

Syed Asad Rizvi 等，[Scaling Large Language Models for Next-Generation Single-Cell Analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC12632461/)（bioRxiv 2025 首发，2026 年第 4 版，预印本）。

**原论文。** [图 6 与扰动响应预测实验](https://pmc.ncbi.nlm.nih.gov/articles/PMC12632461/)先监督微调，再用组相对策略优化（GRPO）比较同一输入下的多个输出，部分实验强调特定基因程序。GRPO 的算法来源是 Zhihong Shao 等的 [DeepSeekMath](https://arxiv.org/abs/2402.03300)（2024）。

**如何改。** 可以给同一训练查询采样多组四候选混合权重，每组产生一条 2,000 基因效应向量。以训练内留出的可见真值计算负均方误差，再比较同一查询内各组奖励。奖励无差异时跳过该组的相对更新。只用表达和标签，不引入语言模型、文本或通路评分。

**边界。** 仅做组内相对评分只能称为借鉴。若实现 GRPO，还需说明旧策略采样、概率比裁剪与参考策略约束。固定枚举四个已知动作不等于策略采样。若改用连续权重，需要增设同样输出权重的监督模型，以排除动作空间变化的影响。

<a id="pcrl"></a>

### PerturbCellRL　何时需要细胞群分布奖励

Dongxia Wu 等，[PerturbCellRL: Aligning Distributions and Grounding Biology via Post-Training Perturbation Generators](https://arxiv.org/abs/2606.27752v3)（arXiv 2026，第 3 版，预印本）。

**原论文。** [第 3.3.1 节](https://arxiv.org/html/2606.27752v3)将细胞群分布的差异转成逐细胞奖励，兼顾预测细胞与实测群体的接近程度以及生成样本之间的多样性。论文另有生物先验奖励。

**适用限制。** 已归档的每个靶点一条平均效应向量无法还原细胞分布。只有保留训练细胞、能输出逐细胞样本且有可计算的策略更新时，才考虑移植分布奖励。仅加入可微的分布损失应另记为分布正则化。当前优先级低于前两项，外部通路奖励不纳入首轮。

<a id="proxy"></a>

## 与已完成实验的区别及可选的内部留出设计

**本轮没有执行下面的内层留出。** 已完成的 [ReMax](../modules/design.md#remax) 在主干训练侧可见的单靶上训练选择器，零测时不使用目标 A 单靶的训练或验证答案。下文为更严格的内部留出设计，未计入本轮得分。

| 场景 | 可用监督 | 必须隔离的内容 |
| --- | --- | --- |
| 零测，最终恢复 A | 在外层训练集内轮流用 B、C 模拟待恢复目标。例子见下。 | A 单靶不能用于选基因、归一化拟合、预训练、训练奖励、验证或选点。最终只对固定测试细胞评分。 |
| 全测，最终恢复 A | 每个条件沿用 70% 训练、15% 验证、15% 测试。在训练部分内另留单靶细胞算奖励，或做交叉拟合。 | 外层验证只用于选点。测试细胞不参与任何拟合或奖励。 |

例子中，外层隐藏 A，内层临时留出 B 单靶。拟合内层主干、预训练和生成输入特征时同时排除 A、B 单靶。可以计算 BC − C 和 ABC − AC。AB − A 需要被隐藏的 A 单靶，因此不能使用。留出的 B 单靶只为这次内部预测提供监督。再对 C 对称操作。缺少有效条件或匹配对照时标记不可用，禁止拿测试细胞补齐。最终恢复 A 时，按外层协议重新使用允许的 B 和 C 训练数据。

**比较规则。** 每个数据集 4 组三靶，各轮换 3 个目标，再分零测与全测。两库共 48 个方向与设置的组合，每个种子分别记录。对照必须使用相同的外层划分、评估基因、种子和内层数据预算。若内层重新选基因，需按基因身份和共同特征规则对齐，不能把临时变化的列号当成同一基因。新方案使用额外内层留出时，须重建同口径对照，不能直接拿旧分数相减。

**记录要求。** 并列报告 ATE-Pearson、ATE-R²、Top20 Pearson、Top20 R²、每个方向的差值和训练、验证曲线。新增策略另记奖励与候选概率，预训练与微调分段画图。同一靶点可能在多组出现，不能把这些方向当成独立生物重复。尚无配对结果时不填写增益。
