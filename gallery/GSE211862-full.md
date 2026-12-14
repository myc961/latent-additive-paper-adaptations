# GSE211862 全测 · 预测及训练曲线

[首页](../README.md) · [分场景结果](../results/settings.md) · [组合与拆分对照](../results/ablations.md) · [六种子复核](../results/seeds.md) · [强化学习与预训练](../methods/strategies.md) · [图和损失曲线](../gallery/README.md) · [复算](../data/README.md)

[第 1 组](#p1) · [第 2 组](#p2) · [第 3 组](#p3) · [第 4 组](#p4) · [换数据集](README.md) · [曲线说明](../learning-curves/README.md)

每个数字链接对应一次随机种子。点击后直接查看整张图。固定规则和解析校准没有额外训练轮次。预测图下方的 MSE 与单列的优化目标所用纵轴不同。

<a id="p1"></a>

## 第 1 组 · Ascl1+Myod1+Pou5f1

[本组三个方向的分数和基线](../results/triplets/GSE211862-full-p1.md)

| 图中内容 | 点击种子查看 |
| --- | --- |
| 原版、scMAE、ReMax 和联合 | [预测与训练图同页](../modules/groups/GSE211862-full-p1.md) |
| 原版、微调和校正曲线 | [42](../modules/plots/GSE211862-full-p1-loss-s42.png) · [314](../modules/plots/GSE211862-full-p1-loss-s314.png) · [1905](../modules/plots/GSE211862-full-p1-loss-s1905.png) · [1906](../modules/plots/GSE211862-full-p1-loss-s1906.png) · [1907](../modules/plots/GSE211862-full-p1-loss-s1907.png) · [2718](../modules/plots/GSE211862-full-p1-loss-s2718.png) |
| 策略损失和相对奖励 | [42](../modules/plots/GSE211862-full-p1-policy-s42.png) · [314](../modules/plots/GSE211862-full-p1-policy-s314.png) · [1905](../modules/plots/GSE211862-full-p1-policy-s1905.png) · [1906](../modules/plots/GSE211862-full-p1-policy-s1906.png) · [1907](../modules/plots/GSE211862-full-p1-policy-s1907.png) · [2718](../modules/plots/GSE211862-full-p1-policy-s2718.png) |
| 原版、Mask、PMAE、Scale、Retrieval | [1905](plots/GSE211862-full-p1-input-s1905.png) |
| INR、CHAT-GNN、TaylorNet、Polynormer、GateSet | [1905](plots/GSE211862-full-p1-graph-s1905.png) |
| 四种双论文组合 | [1905](plots/GSE211862-full-p1-pairs-s1905.png) |
| 移除组合特征、基因标识或改用偏差校正 | [1905](plots/GSE211862-full-p1-correction-s1905.png) |
| 原版、INR、CHAT-GNN 及二者组合 | [42](plots/GSE211862-full-p1-repeat-s42.png) · [314](plots/GSE211862-full-p1-repeat-s314.png) · [1905](plots/GSE211862-full-p1-repeat-s1905.png) · [1906](plots/GSE211862-full-p1-repeat-s1906.png) · [1907](plots/GSE211862-full-p1-repeat-s1907.png) · [2718](plots/GSE211862-full-p1-repeat-s2718.png) |
| 图边与加权对照 | [42](plots/GSE211862-full-p1-edges-s42.png) · [314](plots/GSE211862-full-p1-edges-s314.png) · [1905](plots/GSE211862-full-p1-edges-s1905.png) · [1906](plots/GSE211862-full-p1-edges-s1906.png) · [1907](plots/GSE211862-full-p1-edges-s1907.png) · [2718](plots/GSE211862-full-p1-edges-s2718.png) |
| 图边与加权对照加 INR | [42](plots/GSE211862-full-p1-edges-inr-s42.png) · [314](plots/GSE211862-full-p1-edges-inr-s314.png) · [1905](plots/GSE211862-full-p1-edges-inr-s1905.png) · [1906](plots/GSE211862-full-p1-edges-inr-s1906.png) · [1907](plots/GSE211862-full-p1-edges-inr-s1907.png) · [2718](plots/GSE211862-full-p1-edges-inr-s2718.png) |
| 图模型与两种偏差校正 | [42](plots/GSE211862-full-p1-bias-s42.png) · [314](plots/GSE211862-full-p1-bias-s314.png) · [1905](plots/GSE211862-full-p1-bias-s1905.png) · [1906](plots/GSE211862-full-p1-bias-s1906.png) · [1907](plots/GSE211862-full-p1-bias-s1907.png) · [2718](plots/GSE211862-full-p1-bias-s2718.png) |
| 正弦激活、SiLU 与特征移除 | [1905](plots/GSE211862-full-p1-activation-s1905.png) · [1906](plots/GSE211862-full-p1-activation-s1906.png) · [1907](plots/GSE211862-full-p1-activation-s1907.png) |
| 基因身份置换 | [1905](plots/GSE211862-full-p1-identity-s1905.png) · [1906](plots/GSE211862-full-p1-identity-s1906.png) · [1907](plots/GSE211862-full-p1-identity-s1907.png) |

<a id="p2"></a>

## 第 2 组 · Ascl1+Hnf1a+Pou5f1

[本组三个方向的分数和基线](../results/triplets/GSE211862-full-p2.md)

| 图中内容 | 点击种子查看 |
| --- | --- |
| 原版、scMAE、ReMax 和联合 | [预测与训练图同页](../modules/groups/GSE211862-full-p2.md) |
| 原版、微调和校正曲线 | [42](../modules/plots/GSE211862-full-p2-loss-s42.png) · [314](../modules/plots/GSE211862-full-p2-loss-s314.png) · [1905](../modules/plots/GSE211862-full-p2-loss-s1905.png) · [1906](../modules/plots/GSE211862-full-p2-loss-s1906.png) · [1907](../modules/plots/GSE211862-full-p2-loss-s1907.png) · [2718](../modules/plots/GSE211862-full-p2-loss-s2718.png) |
| 策略损失和相对奖励 | [42](../modules/plots/GSE211862-full-p2-policy-s42.png) · [314](../modules/plots/GSE211862-full-p2-policy-s314.png) · [1905](../modules/plots/GSE211862-full-p2-policy-s1905.png) · [1906](../modules/plots/GSE211862-full-p2-policy-s1906.png) · [1907](../modules/plots/GSE211862-full-p2-policy-s1907.png) · [2718](../modules/plots/GSE211862-full-p2-policy-s2718.png) |
| 原版、Mask、PMAE、Scale、Retrieval | [1905](plots/GSE211862-full-p2-input-s1905.png) |
| INR、CHAT-GNN、TaylorNet、Polynormer、GateSet | [1905](plots/GSE211862-full-p2-graph-s1905.png) |
| 四种双论文组合 | [1905](plots/GSE211862-full-p2-pairs-s1905.png) |
| 移除组合特征、基因标识或改用偏差校正 | [1905](plots/GSE211862-full-p2-correction-s1905.png) |
| 原版、INR、CHAT-GNN 及二者组合 | [42](plots/GSE211862-full-p2-repeat-s42.png) · [314](plots/GSE211862-full-p2-repeat-s314.png) · [1905](plots/GSE211862-full-p2-repeat-s1905.png) · [1906](plots/GSE211862-full-p2-repeat-s1906.png) · [1907](plots/GSE211862-full-p2-repeat-s1907.png) · [2718](plots/GSE211862-full-p2-repeat-s2718.png) |
| 图边与加权对照 | [42](plots/GSE211862-full-p2-edges-s42.png) · [314](plots/GSE211862-full-p2-edges-s314.png) · [1905](plots/GSE211862-full-p2-edges-s1905.png) · [1906](plots/GSE211862-full-p2-edges-s1906.png) · [1907](plots/GSE211862-full-p2-edges-s1907.png) · [2718](plots/GSE211862-full-p2-edges-s2718.png) |
| 图边与加权对照加 INR | [42](plots/GSE211862-full-p2-edges-inr-s42.png) · [314](plots/GSE211862-full-p2-edges-inr-s314.png) · [1905](plots/GSE211862-full-p2-edges-inr-s1905.png) · [1906](plots/GSE211862-full-p2-edges-inr-s1906.png) · [1907](plots/GSE211862-full-p2-edges-inr-s1907.png) · [2718](plots/GSE211862-full-p2-edges-inr-s2718.png) |
| 图模型与两种偏差校正 | [42](plots/GSE211862-full-p2-bias-s42.png) · [314](plots/GSE211862-full-p2-bias-s314.png) · [1905](plots/GSE211862-full-p2-bias-s1905.png) · [1906](plots/GSE211862-full-p2-bias-s1906.png) · [1907](plots/GSE211862-full-p2-bias-s1907.png) · [2718](plots/GSE211862-full-p2-bias-s2718.png) |
| 正弦激活、SiLU 与特征移除 | [1905](plots/GSE211862-full-p2-activation-s1905.png) · [1906](plots/GSE211862-full-p2-activation-s1906.png) · [1907](plots/GSE211862-full-p2-activation-s1907.png) |
| 基因身份置换 | [1905](plots/GSE211862-full-p2-identity-s1905.png) · [1906](plots/GSE211862-full-p2-identity-s1906.png) · [1907](plots/GSE211862-full-p2-identity-s1907.png) |

<a id="p3"></a>

## 第 3 组 · Hnf1a+Myod1+Pou5f1

[本组三个方向的分数和基线](../results/triplets/GSE211862-full-p3.md)

| 图中内容 | 点击种子查看 |
| --- | --- |
| 原版、scMAE、ReMax 和联合 | [预测与训练图同页](../modules/groups/GSE211862-full-p3.md) |
| 原版、微调和校正曲线 | [42](../modules/plots/GSE211862-full-p3-loss-s42.png) · [314](../modules/plots/GSE211862-full-p3-loss-s314.png) · [1905](../modules/plots/GSE211862-full-p3-loss-s1905.png) · [1906](../modules/plots/GSE211862-full-p3-loss-s1906.png) · [1907](../modules/plots/GSE211862-full-p3-loss-s1907.png) · [2718](../modules/plots/GSE211862-full-p3-loss-s2718.png) |
| 策略损失和相对奖励 | [42](../modules/plots/GSE211862-full-p3-policy-s42.png) · [314](../modules/plots/GSE211862-full-p3-policy-s314.png) · [1905](../modules/plots/GSE211862-full-p3-policy-s1905.png) · [1906](../modules/plots/GSE211862-full-p3-policy-s1906.png) · [1907](../modules/plots/GSE211862-full-p3-policy-s1907.png) · [2718](../modules/plots/GSE211862-full-p3-policy-s2718.png) |
| 原版、Mask、PMAE、Scale、Retrieval | [1905](plots/GSE211862-full-p3-input-s1905.png) |
| INR、CHAT-GNN、TaylorNet、Polynormer、GateSet | [1905](plots/GSE211862-full-p3-graph-s1905.png) |
| 四种双论文组合 | [1905](plots/GSE211862-full-p3-pairs-s1905.png) |
| 移除组合特征、基因标识或改用偏差校正 | [1905](plots/GSE211862-full-p3-correction-s1905.png) |
| 原版、INR、CHAT-GNN 及二者组合 | [42](plots/GSE211862-full-p3-repeat-s42.png) · [314](plots/GSE211862-full-p3-repeat-s314.png) · [1905](plots/GSE211862-full-p3-repeat-s1905.png) · [1906](plots/GSE211862-full-p3-repeat-s1906.png) · [1907](plots/GSE211862-full-p3-repeat-s1907.png) · [2718](plots/GSE211862-full-p3-repeat-s2718.png) |
| 图边与加权对照 | [42](plots/GSE211862-full-p3-edges-s42.png) · [314](plots/GSE211862-full-p3-edges-s314.png) · [1905](plots/GSE211862-full-p3-edges-s1905.png) · [1906](plots/GSE211862-full-p3-edges-s1906.png) · [1907](plots/GSE211862-full-p3-edges-s1907.png) · [2718](plots/GSE211862-full-p3-edges-s2718.png) |
| 图边与加权对照加 INR | [42](plots/GSE211862-full-p3-edges-inr-s42.png) · [314](plots/GSE211862-full-p3-edges-inr-s314.png) · [1905](plots/GSE211862-full-p3-edges-inr-s1905.png) · [1906](plots/GSE211862-full-p3-edges-inr-s1906.png) · [1907](plots/GSE211862-full-p3-edges-inr-s1907.png) · [2718](plots/GSE211862-full-p3-edges-inr-s2718.png) |
| 图模型与两种偏差校正 | [42](plots/GSE211862-full-p3-bias-s42.png) · [314](plots/GSE211862-full-p3-bias-s314.png) · [1905](plots/GSE211862-full-p3-bias-s1905.png) · [1906](plots/GSE211862-full-p3-bias-s1906.png) · [1907](plots/GSE211862-full-p3-bias-s1907.png) · [2718](plots/GSE211862-full-p3-bias-s2718.png) |
| 正弦激活、SiLU 与特征移除 | [1905](plots/GSE211862-full-p3-activation-s1905.png) · [1906](plots/GSE211862-full-p3-activation-s1906.png) · [1907](plots/GSE211862-full-p3-activation-s1907.png) |
| 基因身份置换 | [1905](plots/GSE211862-full-p3-identity-s1905.png) · [1906](plots/GSE211862-full-p3-identity-s1906.png) · [1907](plots/GSE211862-full-p3-identity-s1907.png) |

<a id="p4"></a>

## 第 4 组 · Ascl1+Hnf1a+Myod1

[本组三个方向的分数和基线](../results/triplets/GSE211862-full-p4.md)

| 图中内容 | 点击种子查看 |
| --- | --- |
| 原版、scMAE、ReMax 和联合 | [预测与训练图同页](../modules/groups/GSE211862-full-p4.md) |
| 原版、微调和校正曲线 | [42](../modules/plots/GSE211862-full-p4-loss-s42.png) · [314](../modules/plots/GSE211862-full-p4-loss-s314.png) · [1905](../modules/plots/GSE211862-full-p4-loss-s1905.png) · [1906](../modules/plots/GSE211862-full-p4-loss-s1906.png) · [1907](../modules/plots/GSE211862-full-p4-loss-s1907.png) · [2718](../modules/plots/GSE211862-full-p4-loss-s2718.png) |
| 策略损失和相对奖励 | [42](../modules/plots/GSE211862-full-p4-policy-s42.png) · [314](../modules/plots/GSE211862-full-p4-policy-s314.png) · [1905](../modules/plots/GSE211862-full-p4-policy-s1905.png) · [1906](../modules/plots/GSE211862-full-p4-policy-s1906.png) · [1907](../modules/plots/GSE211862-full-p4-policy-s1907.png) · [2718](../modules/plots/GSE211862-full-p4-policy-s2718.png) |
| 原版、Mask、PMAE、Scale、Retrieval | [1905](plots/GSE211862-full-p4-input-s1905.png) |
| INR、CHAT-GNN、TaylorNet、Polynormer、GateSet | [1905](plots/GSE211862-full-p4-graph-s1905.png) |
| 四种双论文组合 | [1905](plots/GSE211862-full-p4-pairs-s1905.png) |
| 移除组合特征、基因标识或改用偏差校正 | [1905](plots/GSE211862-full-p4-correction-s1905.png) |
| 原版、INR、CHAT-GNN 及二者组合 | [42](plots/GSE211862-full-p4-repeat-s42.png) · [314](plots/GSE211862-full-p4-repeat-s314.png) · [1905](plots/GSE211862-full-p4-repeat-s1905.png) · [1906](plots/GSE211862-full-p4-repeat-s1906.png) · [1907](plots/GSE211862-full-p4-repeat-s1907.png) · [2718](plots/GSE211862-full-p4-repeat-s2718.png) |
| 图边与加权对照 | [42](plots/GSE211862-full-p4-edges-s42.png) · [314](plots/GSE211862-full-p4-edges-s314.png) · [1905](plots/GSE211862-full-p4-edges-s1905.png) · [1906](plots/GSE211862-full-p4-edges-s1906.png) · [1907](plots/GSE211862-full-p4-edges-s1907.png) · [2718](plots/GSE211862-full-p4-edges-s2718.png) |
| 图边与加权对照加 INR | [42](plots/GSE211862-full-p4-edges-inr-s42.png) · [314](plots/GSE211862-full-p4-edges-inr-s314.png) · [1905](plots/GSE211862-full-p4-edges-inr-s1905.png) · [1906](plots/GSE211862-full-p4-edges-inr-s1906.png) · [1907](plots/GSE211862-full-p4-edges-inr-s1907.png) · [2718](plots/GSE211862-full-p4-edges-inr-s2718.png) |
| 图模型与两种偏差校正 | [42](plots/GSE211862-full-p4-bias-s42.png) · [314](plots/GSE211862-full-p4-bias-s314.png) · [1905](plots/GSE211862-full-p4-bias-s1905.png) · [1906](plots/GSE211862-full-p4-bias-s1906.png) · [1907](plots/GSE211862-full-p4-bias-s1907.png) · [2718](plots/GSE211862-full-p4-bias-s2718.png) |
| 正弦激活、SiLU 与特征移除 | [1905](plots/GSE211862-full-p4-activation-s1905.png) · [1906](plots/GSE211862-full-p4-activation-s1906.png) · [1907](plots/GSE211862-full-p4-activation-s1907.png) |
| 基因身份置换 | [1905](plots/GSE211862-full-p4-identity-s1905.png) · [1906](plots/GSE211862-full-p4-identity-s1906.png) · [1907](plots/GSE211862-full-p4-identity-s1907.png) |
