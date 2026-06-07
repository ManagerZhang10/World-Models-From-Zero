# World Models From Zero

面向具身智能与世界模型求职者的从零学习路线：论文精读、技术地图、可运行实验与面试速记。

这个项目不是又一份 awesome list。它的目标用户是：

- 想从 LLM / 推荐 / CV / RL 转向具身智能、机器人、自动驾驶、世界模型方向的人；
- 想快速知道世界模型发展脉络的人；
- 想在面试里把 Dreamer、MuZero、JEPA、Genie、Cosmos、V-JEPA 这些路线讲清楚的人；
- 想跑几个小实验，证明自己不是只背概念的人。

## 为什么用户会 star 这个仓库

用户不是因为“这里有很多论文”而 star。类似论文列表已经很多了。

用户会 star，是因为这个仓库帮助他少走弯路：

1. 知道世界模型到底在解决什么问题。
2. 知道具身智能岗位该读哪几条路线。
3. 知道每篇关键论文在技术演进里的位置。
4. 知道面试官问“world model 怎么用于 planning / control / data generation”时怎么回答。
5. 能跑通轻量实验，把抽象概念变成自己的直觉。

## 一句话定位

> 这是一份面向求职和研究入门的世界模型路线图，把“论文列表”升级成“学习路径 + 精读笔记 + 小实验 + 面试材料”。

## 学习顺序

| 阶段 | 你要搞懂什么 | 推荐材料 |
| --- | --- | --- |
| 0. 概念入口 | state、action、transition、latent、planning 是什么 | [求职路线图](./docs/roadmap/job_oriented_roadmap.md) |
| 1. 经典 RL 世界模型 | 为什么要在模型里想象未来 | World Models、PlaNet、Dreamer、MuZero |
| 2. 可扩展控制 | 世界模型如何用于连续控制和多任务 | DreamerV3、TD-MPC2 |
| 3. 表征预测 | 为什么不一定要重建像素 | I-JEPA、V-JEPA 2 |
| 4. 生成式世界模拟 | 视频生成什么时候算 world model | Genie、Sora、Cosmos |
| 5. 具身落地 | 怎么连到机器人、自动驾驶、Physical AI | GAIA-1、Cosmos 3、Robot Learning Survey |

## 仓库结构

```text
.
├── README.md
├── README.zh-CN.md
├── data/papers.yaml
├── docs/
│   ├── roadmap/job_oriented_roadmap.md
│   └── interview/world_model_interview_qa.md
├── papers/
│   └── <year_paper_slug>/note.md
├── labs/
│   ├── 01_latent_dynamics/
│   ├── 02_imagination_planning/
│   └── 03_jepa_latent_prediction/
├── scripts/check_repo.py
└── tests/
```

## 轻量实验

三个实验都刻意保持轻量，不追求 SOTA，只服务理解：

- `01_latent_dynamics`：从交互数据里学习一个 transition model。
- `02_imagination_planning`：在学到的模型里 rollout，然后规划到目标。
- `03_jepa_latent_prediction`：预测 latent future，而不是重建整张图。

运行：

```bash
python3 labs/01_latent_dynamics/run.py --quick
python3 labs/02_imagination_planning/run.py --quick
python3 labs/03_jepa_latent_prediction/run.py --quick
python3 scripts/check_repo.py
python3 -m unittest discover -s tests
```

## 面试时的核心表述

不要只说“世界模型就是预测未来”。更好的说法是：

> 世界模型是 agent 内部学习到的环境动力学模型。它把历史观测和动作压到某种状态表示里，预测未来状态、奖励、可达性或视频/3D 场景。这个预测可以用于 imagination training、MPC planning、合成数据生成、策略评估或安全测试。不同论文的差异主要在于状态表示、预测目标、是否 action-conditioned，以及预测结果怎么接到 policy 或 planner。

## 简历包装原则

这个项目的简历价值来自用户价值，不来自“我整理了论文”。

可以写：

> 发起并维护面向具身智能 / 世界模型求职者的开源学习项目，系统拆解 model-based RL、JEPA-style latent prediction、generative world simulation、robot-learning world models 等关键路线，提供论文精读、轻量实验与面试问答，帮助初学者建立世界模型技术体系。

暂时不要写：

- 没验证过的 star 数；
- 没有真实 contributors 的社区规模；
- 没有训练过的大模型或真实机器人结果；
- 没公开上线前的“开源项目核心贡献人”。

