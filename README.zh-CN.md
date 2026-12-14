# World Models From Zero

面向具身智能与世界模型求职者的从零学习路线：论文精读、技术地图、可运行实验与面试速记。

这个项目不是又一份 awesome list。它的目标用户是：

- 想从 LLM / 推荐 / CV / RL 转向具身智能、机器人、自动驾驶、世界模型方向的人；
- 想快速知道世界模型发展脉络的人；
- 想在面试里把 Dreamer、MuZero、JEPA、Genie、Cosmos、V-JEPA 这些路线讲清楚的人；
- 想跑几个小实验，证明自己不是只背概念的人。

## 这个仓库怎么帮你

如果你正在准备具身智能、机器人、自动驾驶、Physical AI 或世界模型相关岗位，这个仓库可以帮你把学习过程拆成可执行的几步：

1. 先用路线图建立领域全貌，知道世界模型到底在解决什么问题。
2. 按岗位方向选择论文路线，区分 RL world model、JEPA、视频世界模拟和机器人 world model。
3. 通过精读笔记理解每篇关键论文在技术演进里的位置，而不是只记论文标题。
4. 用轻量实验跑通 latent dynamics、imagination planning、latent prediction，把抽象概念变成可讲的技术直觉。
5. 用面试问答整理自己的回答，准备研究岗、算法岗或工程岗里的高频追问。
6. 把学习笔记和实验复盘沉淀成自己的作品集材料，用来支撑简历、内推沟通和面试讲述。

## 一句话定位

> 这是一份面向求职和研究入门的世界模型路线图，把“论文列表”升级成“学习路径 + 精读笔记 + 小实验 + 面试材料”。

## 学习顺序

| 阶段 | 你要搞懂什么 | 推荐材料 |
| --- | --- | --- |
| 0. 概念入口 | state、action、transition、latent、planning 是什么 | [求职路线图](./docs/roadmap/job_oriented_roadmap.md) |
| 1. 经典 RL 世界模型 | 为什么要在模型里想象未来 | World Models、PlaNet、Dreamer、MuZero |
| 2. 可扩展控制 | 世界模型如何用于连续控制和多任务 | DreamerV3、TD-MPC2 |
| 3. 表征预测 | 为什么不一定要重建像素；为什么最怕表征坍缩 | I-JEPA、V-JEPA 2、[JEPA 四讲：从坍缩到 SADL](./docs/jepa_series/README.md) |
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
│   ├── jepa_series/            # JEPA 四讲：JEPA 与坍缩 → LeWM → INTACT → SADL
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

## 如何用它准备岗位申请

建议你按下面的顺序使用这个仓库：

1. 先读 [求职路线图](./docs/roadmap/job_oriented_roadmap.md)，把世界模型路线分成 model-based RL、latent prediction、generative world simulation、robot learning 几条主线。
2. 从 `data/papers.yaml` 里选择和目标岗位最相关的 6-8 篇论文，优先读 note，而不是一上来读所有原文。
3. 跑通三个 lab，并用自己的话写下：状态是什么、动作是什么、模型预测什么、预测结果如何用于规划或控制。
4. 用 [面试问答](./docs/interview/world_model_interview_qa.md) 检查自己是否能回答高频问题。
5. 最后把你自己的理解整理成一个公开学习笔记或小实验 repo，作为投递具身智能 / 世界模型岗位时的作品集证据。

你最终应该能产出三类材料：

- 一张自己的世界模型技术路线图；
- 3-5 篇能讲清楚机制和局限性的论文复盘；
- 1-2 个能展示 world model 基本闭环的轻量实验。
