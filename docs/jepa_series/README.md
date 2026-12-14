# JEPA 四讲：从坍缩到 SADL

一条线讲清 JEPA 世界模型这几年最核心的一个问题：**在表征空间里做预测，最容易出的事是表征坍缩；大家怎么一步步补这个洞，补到了哪里。**

| 讲 | 主题 | 一句话 |
|---|---|---|
| [第 1 讲](./01_jepa_and_collapse.md) | JEPA 与坍缩 | JEPA 的「标准答案」也是模型自己算的，所以编码器可以把所有输入都变成同一个点来作弊；从 VICReg、EMA 到 LeJEPA 的 SIGReg，四年都在防这件事 |
| [第 2 讲](./02_leworldmodel.md) | LeWorldModel | 只用「预测损失 + SIGReg」两项，从像素端到端训练一个 15M 参数的世界模型，用 CEM 在表征空间里规划 |
| [第 3 讲](./03_intact.md) | INTACT | 训练时的「下一步 − 当前」和部署时的「目标 − 当前」交给同一个网络，规划时不再撒几千条候选去搜索 |
| [第 4 讲](./04_sadl.md) | SADL | 加了 SIGReg 仍会坍缩：编码器输出几乎全是公共成分，第 2 讲那个 BatchNorm 投影头把它藏了起来；只在「供给不足」时罚编码器 |

建议顺序读。每讲开头有「本章你会搞懂」，结尾有面试 / 自测问题。

**图片说明**：LeWorldModel（CC BY 4.0）和 LeJEPA（CC BY-SA 4.0）的图直接收录；其余论文在 arXiv 上是非独占许可，正文只放「查看原图」链接，详见 [figures/SOURCES.md](./figures/SOURCES.md)。
