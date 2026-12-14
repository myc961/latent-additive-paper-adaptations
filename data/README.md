# 数据来源与复算

[首页](../README.md) · [分场景结果](../results/settings.md) · [组合与拆分对照](../results/ablations.md) · [六种子复核](../results/seeds.md) · [强化学习与预训练](../methods/strategies.md) · [图和损失曲线](../gallery/README.md) · [复算](../data/README.md)

冻结来源为[上周 31 种方法](https://github.com/myc961/triplet-single-target-recovery-31/tree/242a016964e19dfebd79205663b4f61af85b877a)和[LatentAdditive 实验存档](https://github.com/myc961/latent-additive-recovery/tree/30554bcf9bbb400dde295086700486c5c6b4ecf1)。本目录为历史记录。新增两项的[评分与逐轮核验](../modules/run.md)另列，逐基因预测文件只保留在本地。实验名称与原论文名称分别列在[配置表](configurations.csv)。

## 收录范围

从原项目的[论文来源登记表](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/origins.csv)提取标为“上周沿用”的原版、9 项单一改动、4 项两篇组合和 16 项拆分对照。另保留三项历史补充对照的完整归档，当前分数表只沿用固定等权。Mask 属于 ReMasker，跨表出现时计一次，合计 33 个配置。其他来源的配置仍在原项目。论文提供设计思路，本文表格报告的是本项目改造后的实验结果。

## 从存档复算

在仓库根目录执行。核验分数只需 Python 3.10 以上与 NumPy。绘图另需 Matplotlib。运行核验不会训练模型或联网。

```bash
python -m pip install -r requirements.txt
python verify.py
python plot.py --dataset GSE90063 --budget zero --panel 1 --group strategies objectives
```

运行 `python plot.py` 会重新生成全部曲线和结果图。可单独运行 `python plot.py --overview-only` 重画改动概览图。

## 各表用途

| 文件 | 内容 |
| --- | --- |
| [方向索引](directions.csv) | 48 个设置、组与还原目标的组合，含目标单靶训练、验证、测试数 |
| [分组和指纹](../protocol/folds.csv) | 每折基因顺序与盲测效应的 SHA-256 |
| [各方向得分](targets.csv) | 每个配置、种子与还原方向的四项实测评分，共 5,040 行 |
| [基线分数](baselines.csv) | 264 行，零效应的 Pearson 无定义，空值保留 |
| [汇总表](summary.csv) | common 限定种子 1905，available 为该配置所有可用种子。每项与原版使用相同的种子 |
| [训练与验证](../learning-curves/README.md) | 逐轮日志、选中轮次、停止原因及各阶段含义 |
| [上游表格指纹](source-files.csv) | 原项目评分和来源文件的 SHA-256 及固定链接 |

## 逐基因效应

四个 NumPy 压缩文件来自本地实验存档的汇总向量。每行对应一个方向，包含 2,000 个基因。没有单细胞原始矩阵、条码、模型权重或个人信息。

[GSE90063 零测](vectors/GSE90063-zero.npz) · [GSE90063 全测](vectors/GSE90063-full.npz) · [GSE211862 零测](vectors/GSE211862-zero.npz) · [GSE211862 全测](vectors/GSE211862-full.npz)

index 对应方向表的 truth_row。genes 是基因顺序，truth 是实测效应。预测数组使用“配置标识--随机种子”命名，将 s/ 替换为 early-，将冒号替换为下划线。基线用 0 标识。种子 1905 的 Mask 键名为 `early-Mask--1905`。

```python
import numpy as np

with np.load("data/vectors/GSE90063-zero.npz", allow_pickle=False) as z:
    j = z["index"].tolist().index(29)  # GSE90063, triplet 1, Stat3
    y = z["truth"][j]
    prediction = z["early-Mask--1905"][j]
    print(np.corrcoef(y, prediction)[0, 1])
```

绘图使用 NumPy 与 Matplotlib，版式检查参考 Kassis 等（2026）的 [Scientific Agent Skills](https://arxiv.org/abs/2609.00065)。该工具只用于图形呈现。
