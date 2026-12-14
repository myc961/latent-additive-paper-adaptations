# 复算分数、重绘曲线和重新训练

[结果](README.md) · [方法与移植范围](design.md) · [数据划分](../protocol/README.md) · [原版数据](../data/README.md)

## 可以直接进行的核验

取得整个仓库，在仓库根目录运行下列命令。核验仅依赖 Python 和 NumPy，不使用网络、GPU、原始单细胞矩阵或模型权重。请使用默认 Python 模式运行，保留断言。

```shell
python -B modules/verify.py
```

[verify.py](verify.py)在公开模式下复算历史原版 288 行分数，读取本轮 864 条单靶得分，核对全部配对差和 140 行汇总。数值核验容差为 10⁻⁸。新增模型逐基因向量仅本地留存，公开模式无法从头复算这 864 行单靶分数。它还读取 62,806 条逐轮记录，核实 288 段固定轮数的预训练和 864 段验证早停的轮次，检查图像和[已发布文件的 SHA-256](SHA256SUMS)。逐轮旧主干的原始记录另见[历史核验](../VERIFICATION.md)。以下为六个种子下的预期四项均分。

| 配置 | ATE-Pearson |
| --- | ---: |
| Base | 0.688120 |
| scMAE | 0.689243 |
| ReMax | 0.688395 |
| scMAE_ReMax | 0.689647 |

重画配对变化图、训练曲线与奖励图还需要 Matplotlib。只有设置 `LA_LOCAL_EFFECTS` 后才会重画实测与预测的密度图。保存到 `modules/plots`。不同字体和版本生成的图片字节可能不同。请先在干净副本核对原图，再重绘。

```shell
python -B modules/plot.py --jobs 2
```

本地已用未汇总的预测向量复算全部四项指标。若持有本次评分脚本生成的四份 NPZ 文件，将 `LA_LOCAL_EFFECTS` 设为这些文件所在的 report 文件夹，再次运行核验命令即可执行相同的逐基因核对。

图中均为本项目计算或保存的数据。统计曲线画出每轮原值，无平滑和补点。明细图选择上周的主种子 1905，并提供全部六个种子的误差与策略曲线。图表检查参考了 Scientific Visualization 技能的可读性和数值一致性建议。工具背景参见 [Kassis 等，Scientific Agent Skills](https://arxiv.org/abs/2609.00065)。这项工具参考不参与模型设计和效果判定。

## 文件对应关系

| 路径 | 内容 |
| --- | --- |
| [逐靶得分](results/scores.csv) · [分场景汇总](results/summary.csv) | 配置名、随机种子、数据集、设置、方向、四项指标及同种子差值。汇总中的 mean 是六个种子等权均值 |
| [方向编号](../data/directions.csv) · [划分指纹](../protocol/folds.csv) | direction 对应 truth_row。每折检查靶点、测试数量、基因次序及实测效应校验值 |
| 本地预测文件与[历史参考数据](../data/vectors/) | 同名 NPZ 以 index 对齐。每个配置和种子的键为 `模型--种子`。每个数组为 12 行 × 2,000 个基因，固定一行的基因顺序比较 |
| [训练记录](results/loss.csv.gz) · [选点及校验值](results/checkpoints.csv) | pre 为加权双任务损失，fit 为每基因重建 MSE，selector 为训练和验证效应 MSE。另保留 policy_loss、相对奖励、裁剪和贪心一致比例。无对应项时留空 |
| [原版主干曲线](../learning-curves/README.md) | 原版未重复训练，绘图按方向与种子复用对应 fit 记录 |
| [训练输入](code/inputs.csv) · [额外五个种子](code/additional.csv) · [评分批次权重](code/scoring.csv) | 文件校验值和相对路径。训练入口只读训练与验证数据，真值和测试批次权重由评分脚本读取 |

## 从冻结折重新拟合的条件

本地使用 Python 3.9.25、PyTorch 2.8.0+cu128、NumPy 2.0.2、Matplotlib 3.9.4。预训练和微调用 RTX 5070，校正头在 CPU 运行。原始细胞矩阵、本轮逐基因预测、冻结的逐批次八条件预测和检查点均未随本轮发布。仅下载本仓库可以核对汇总与早停、重绘训练曲线。完整重训还需要按下表准备与清单一致的文件。不能从已经汇总的单靶平均向量还原这些输入。

| 环境变量 | 本地准备 |
| --- | --- |
| `LA_ROOT` | 冻结实验根目录，额外五个种子的 Base 数组目录相对于此路径，见 [additional.csv](code/additional.csv) |
| `LA_CORE` | [PerturBench 固定版本](https://github.com/altoslabs/perturbench/tree/c84038bc1ea409aa54f3832cfa6f34f5059adf0c/src/perturbench/modelcore)的 modelcore 目录。三个文件必须符合 [core.py](code/core.py#L96-L108) 的校验值 |
| `LA_ZERO`、`LA_FULL` | 各配置的 `data/<fold>/train.npz` 和 `cells.npz`。前者含基因、批次、靶点顺序和训练、验证统计量，后者仅有两部分的 X、code、batch。参见[数组读取和隔离检查](code/core.py#L45-L82) |
| `LA_ARCHIVE` | 主种子 1905 的 `aux/<budget>/<fold>.npz`。所需字段为 genes、batches 和 base，后者为批次数 × 8 × 2,000 |
| `LA_REPO` | 本仓库根目录。仅供评分脚本读取原版和真值 |
| `LA_OUT` | 可写的独立输出目录，放置 runs 与 report，避免覆盖已有成果 |

以下命令只在上述输入就绪后执行。第一次训练可以先带 `--seeds 1905`。再次运行会验证已完成任务的文件并跳过。未生成完成记录的方向从头运行，不支持从某个轮次继续。

```shell
python -B modules/code/train.py --seeds 1905 1906 1907 42 314 2718
python -B modules/code/train_policy.py --seeds 1905 1906 1907 42 314 2718
python -B modules/code/score.py --seeds 1905 1906 1907 42 314 2718
```

原始清单生成代码 [make_inputs.py](code/make_inputs.py) 和 [prepare_peers.py](code/prepare_peers.py) 记录制作清单时的存档目录结构，要求额外的原始运行档案。清单已发布，无需执行生成代码。重训前应核实输入与环境，保留原始清单。测试分数不参与选轮。不同硬件或版本上的逐位一致性没有保证。
