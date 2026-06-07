# 面向求职的世界模型路线图

这份路线图不是按年份堆论文，而是按面试和岗位真正会问的问题组织。

## 0. 先建立判断框架

读任何 world model 论文，都先问五个问题：

| 问题 | 你要找的答案 |
| --- | --- |
| State 是什么 | 像素、latent、object slots、3D occupancy、video tokens、language state |
| Action 是什么 | 离散控制、连续控制、latent action、文本动作、机器人关节动作、ego motion |
| Predict 什么 | next latent、reward、value、future video、3D scene、可达性、物理一致性 |
| 怎么用 prediction | planning、policy learning、data generation、evaluation、safety testing |
| 主要失败模式 | compounding error、不可控、物理不一致、长程记忆差、动作 grounding 弱 |

这五个问题能把 90% 的世界模型论文归到正确位置。

## 1. Classic Model-Based RL

代表论文：

- World Models
- PlaNet
- Dreamer / DreamerV3
- MuZero
- Plan2Explore
- TD-MPC2

核心面试叙述：

> 经典 model-based RL 里的 world model 通常学习环境动力学。它的目标不是生成漂亮视频，而是让 agent 能在模型里想象未来，从而更高效地学习策略或做规划。早期方法会重建观测，后来逐渐转向 latent state、reward/value prediction 和 decoder-free planning。

求职价值：

- 机器人控制、RL、自动驾驶决策、具身 planning 岗位都会问。
- 适合展示你理解 state/action/transition/reward/policy 的闭环。

## 2. Representation-First Prediction

代表论文：

- I-JEPA
- V-JEPA
- V-JEPA 2

核心面试叙述：

> JEPA 路线认为模型不必重建像素级细节，而应该在抽象表征空间预测未来或缺失部分。这样可以减少对低层纹理的浪费，把容量用于语义、运动和物理结构。V-JEPA 2 进一步把视频预训练和少量机器人轨迹结合，展示了 latent action-conditioned planning 的可能性。

求职价值：

- 适合 embodied AI、video representation、robot foundation model 方向。
- 能把“世界模型”和“自监督表征学习”连接起来。

## 3. Generative World Simulation

代表系统：

- Genie
- Sora
- Cosmos / Cosmos 3
- Genie 3
- Marble / 3D world generation systems

核心面试叙述：

> 生成式世界模拟把 world model 推到 video/3D/interactive environment 的尺度。关键问题不是能不能生成好看的视频，而是生成结果是否具备动作可控性、长程一致性、物理约束、可评估性，以及能否被 agent 用来训练或测试。

求职价值：

- 适合 Physical AI、video generation、synthetic data、simulation platform 方向。
- 面试里要避免被问倒：“视频生成模型是不是一定等于 world model？”答案是不一定，要看它是否建模可交互、可控、可用于预测或规划的环境动力学。

## 4. Embodied AI / Robotics Landing

代表问题：

- robot policy 能不能在 learned world model 里训练？
- world model 预测的是 image、latent、3D、object state 还是 contact dynamics？
- action-conditioned prediction 和 VLA policy 的关系是什么？
- synthetic data 能不能提升真实机器人表现？

核心面试叙述：

> 具身方向关心的是 prediction 怎么转成 action。一个模型即使能生成未来视频，如果不能接收动作、不能做闭环评估、不能帮助 policy 或 planner，它对机器人岗位的价值就有限。

## 5. 两周学习路线

| Day | 任务 |
| --- | --- |
| 1 | 看总路线图，理解 state/action/transition/reward/planning |
| 2 | 读 World Models，跑 latent dynamics lab |
| 3 | 读 PlaNet/Dreamer，理解 latent imagination |
| 4 | 读 MuZero，理解不重建环境也能 planning |
| 5 | 读 DreamerV3/TD-MPC2，理解 scaling 和 continuous control |
| 6 | 读 I-JEPA，理解 representation prediction |
| 7 | 读 V-JEPA 2，理解 video pretraining 到 robot planning |
| 8 | 读 Genie/Sora，区分 video generation 和 world simulation |
| 9 | 读 Cosmos/GAIA-1，理解 Physical AI 和自动驾驶 world model |
| 10 | 跑 imagination planning 和 JEPA latent prediction labs |
| 11 | 整理 10 个面试问题答案 |
| 12 | 用一个 toy project 讲清楚自己对世界模型的理解 |
| 13 | 复盘路线差异，写出自己的技术地图 |
| 14 | 准备自己的作品集说明和 3 分钟面试讲述 |

## 6. 面试里最该避开的坑

- 把所有视频生成模型都叫 world model。
- 只说“预测未来”，不说预测什么表示、怎么用于 planning。
- 把 MuZero 理解成重建游戏画面的模型。
- 以为 Dreamer 只是模型预测，不知道 actor-critic 是在 imagination 里训练的。
- 以为 JEPA 是 diffusion 或 pixel reconstruction。
- 只记论文名字，不知道每条路线解决的工程痛点。
