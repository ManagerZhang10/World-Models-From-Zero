---
title: "Mastering Diverse Domains through World Models"
paper_id: "arXiv:2301.04104"
authors: "Danijar Hafner et al."
year: 2023
track: "scalable-model-based-rl"
source: "https://arxiv.org/abs/2301.04104"
---

# DreamerV3

## 一句话理解

DreamerV3 把“在 latent world model 里想象未来并训练策略”做成了更通用、更稳定、可跨多任务的 model-based RL 算法。

## 先备知识

- RSSM：recurrent state-space model，学习 latent dynamics。
- Actor-critic：actor 输出动作，critic 估计价值。
- Imagination：在模型内部 rollout，而不是每一步都访问真实环境。

## 论文主线

Dreamer 系列的核心是：先从真实经验学习 world model，再在模型里生成 imagined trajectory，用这些 imagined trajectory 训练 actor 和 critic。DreamerV3 的重点是让这套方法在更广泛任务上用同一组配置工作。

```text
real experience -> train latent world model
latent imagination -> train actor-critic
actor executes in real env -> collect more data
```

## 方法直觉

Dreamer 的“梦”不是为了生成好看的画面，而是为了生成能训练策略的 latent trajectory。只要 latent dynamics、reward 和 value 足够准，agent 就可以用便宜的 imagined rollout 提高样本效率。

## 关键机制

| 机制 | 面试解释 |
| --- | --- |
| Latent dynamics | 学环境如何在内部状态里变化 |
| Imagination rollout | 在模型里模拟未来轨迹 |
| Actor-critic learning | 用 imagined return 训练行为 |
| Fixed hyperparameters | 强调跨任务通用性 |

## 关键实验怎么看

DreamerV3 的亮点是跨 Atari、DeepMind Control、Minecraft 等多种任务，展示一个通用 world-model RL 算法的可扩展性。面试不需要背所有数字，要记住“跨域”和“同一配置”这两个信号。

## 和相关工作的关系

- 比 PlaNet 少依赖在线动作搜索，更多依赖学到的 actor。
- 和 MuZero 都在 latent model 中推演，但 MuZero 用 tree search，Dreamer 用 actor-critic。
- 和 TD-MPC2 都强调 latent dynamics，但控制和优化细节不同。

## 局限性

- 仍然面对模型误差累积。
- 训练系统复杂，对实现细节敏感。
- 真实机器人和开放世界任务仍需要安全、泛化和数据问题的额外处理。

## 对求职路线的意义

DreamerV3 是讲 model-based RL 世界模型时最该掌握的一篇。一个好回答要说清楚：world model 不是最终目的，它是为了让 policy 在想象轨迹里学习。

