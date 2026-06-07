---
title: "Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model"
paper_id: "arXiv:1911.08265"
authors: "Julian Schrittwieser et al."
year: 2019
track: "planning-with-learned-models"
source: "https://arxiv.org/abs/1911.08265"
---

# MuZero

## 一句话理解

MuZero 学的不是完整环境模拟器，而是一个对 planning 有用的 latent model：它只需要支持 MCTS 搜索、reward/value/policy 预测，不需要重建真实观测。

## 先备知识

- MCTS：用树搜索评估动作。
- AlphaZero：有真实规则环境可用于搜索。
- Value / policy head：预测局面价值和动作先验。

## 论文主线

AlphaZero 依赖已知规则来搜索。MuZero 去掉这个前提：它从经验中学习一个 latent dynamics model，让搜索可以在 latent state 上进行。模型由三部分组成：

```text
representation: observation history -> latent state
dynamics: latent state + action -> next latent state + reward
prediction: latent state -> policy + value
```

## 方法直觉

很多人误解 MuZero，以为它学会了完整游戏规则或画面预测。更准确地说，它学的是“足够让搜索做决策的模型”。只要 latent transition 能支持 policy/value/reward 推断，模型就不需要还原环境的每个细节。

## 关键机制

| 模块 | 预测什么 | 为什么重要 |
| --- | --- | --- |
| representation | 初始 latent state | 把历史观测变成可搜索状态 |
| dynamics | next latent + reward | 让搜索树可以展开 |
| prediction | policy + value | 给 MCTS 提供先验和评估 |

## 和 Dreamer 的区别

- Dreamer：在 learned model 里生成 imagined trajectory，用 actor-critic 更新 policy。
- MuZero：在 learned model 里做 tree search，用搜索改善决策和训练目标。
- Dreamer 更像 continuous control / latent imagination；MuZero 更像 planning/search 框架。

## 局限性

- 训练和搜索复杂度高。
- 模型是 task-useful，不一定具备可解释物理结构。
- 从游戏到真实机器人还需要处理连续控制、噪声、部分可观测和 sim-to-real。

## 对求职路线的意义

MuZero 是面试里区分“完整世界模拟”和“用于规划的抽象模型”的最好例子。

