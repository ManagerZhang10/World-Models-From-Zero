---
title: "Learning Latent Dynamics for Planning from Pixels"
paper_id: "arXiv:1811.04551"
authors: "Danijar Hafner et al."
year: 2019
track: "classic-model-based-rl"
source: "https://arxiv.org/abs/1811.04551"
---

# PlaNet: Learning Latent Dynamics for Planning from Pixels

## 一句话理解

PlaNet 证明可以从像素学习 latent dynamics，然后直接在 latent space 里做 planning，不必在真实环境里大量试错。

## 先备知识

- Latent state：不是原图，而是模型内部压缩出的状态。
- Recurrent state-space model：结合 deterministic hidden state 和 stochastic latent state 表示动态过程。
- MPC/CEM：在模型里搜索未来动作序列，选预期回报最高的。

## 论文主线

像素级控制的问题是观测复杂、真实采样贵。PlaNet 先用交互数据训练 latent dynamics model，再用这个模型预测未来 latent 和 reward。行动时不直接学一个固定 policy，而是用 planning 搜索动作序列。

```text
observations + actions -> recurrent latent dynamics
latent rollout -> predicted rewards
CEM planning -> first action -> real environment
```

## 方法直觉

PlaNet 的关键是“在 latent 里规划”。如果模型能预测未来状态和奖励，那么 planner 可以模拟很多条动作轨迹，选择最有希望的一条。真实执行时只执行第一个动作，然后重新观测、重新规划。

## 关键机制

| 机制 | 作用 |
| --- | --- |
| RSSM | 表示历史和不确定性 |
| Latent reward prediction | 让 planning 有目标 |
| CEM planning | 在动作空间里搜索高回报轨迹 |

## 关键实验怎么看

论文重点比较 model-based planning 在 DeepMind Control Suite 上的样本效率。读的时候关注：它如何从像素输入学习控制，而不是只在低维状态上工作。

## 和相关工作的关系

- World Models 偏“先建模后训练 controller”；PlaNet 进一步强调 online planning。
- Dreamer 继承 latent dynamics，但从 planning 搜索转向在 imagination 中训练 actor-critic。

## 局限性

- Online planning 每步都搜索，计算成本较高。
- 长 horizon 下模型误差仍会累积。
- 对复杂高维动作任务，纯 planning 可能不如学到的 policy 高效。

## 对求职路线的意义

PlaNet 是理解 Dreamer 的前置论文。面试中可以用它解释：world model 不一定要生成可看的视频，预测 latent 和 reward 就足够支持 planning。

