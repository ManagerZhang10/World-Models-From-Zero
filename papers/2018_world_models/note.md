---
title: "World Models"
paper_id: "arXiv:1803.10122"
authors: "David Ha, Jürgen Schmidhuber"
year: 2018
track: "classic-model-based-rl"
source: "https://arxiv.org/abs/1803.10122"
---

# World Models

## 一句话理解

这篇论文把 agent 拆成三个部分：视觉压缩器 V、记忆/动力学模型 M、控制器 C。核心直觉是：先让模型在无监督数据里学会一个“梦境环境”，再让很小的 controller 在这个内部世界里行动。

## 先备知识

- VAE：把高维图像压缩到 latent vector，并能粗略重建。
- RNN/MDN-RNN：用历史 latent 和 action 预测下一个 latent 的分布。
- Policy / controller：根据当前 latent 和 hidden state 输出动作。

## 论文主线

以前在像素环境里直接学 policy 很难，因为观测维度高、样本效率低。作者提出可以先学习一个 world model，把图像压缩成 latent，再学习时间演化。controller 只需要看 latent 和 memory hidden state，就能学出动作。

经典结构：

```text
image observation -> VAE encoder -> z_t
z_t + action_t + hidden_t -> MDN-RNN -> predicted z_{t+1}, hidden_{t+1}
z_t + hidden_t -> controller -> action_t
```

## 方法直觉

这篇最重要的不是模型复杂度，而是“把环境建模和策略学习拆开”。VAE 负责看懂一帧，RNN 负责想象未来，controller 负责行动。只要 latent 足够保留任务相关信息，controller 可以非常小。

## 关键机制

| 模块 | 作用 | 面试怎么说 |
| --- | --- | --- |
| V | 压缩视觉观测 | 把高维像素变成低维状态 |
| M | 建模 latent transition | 在内部模型里预测未来 |
| C | 行动策略 | 用简洁 policy 读 latent/memory 决策 |

## 关键实验怎么看

论文在 CarRacing 和 VizDoom 等环境展示：agent 可以用 learned world model 里的特征训练出有效策略。真正要记的是可分解设计，而不是具体分数。

## 和相关工作的关系

- 是 Dreamer / PlaNet 等 latent world model 的重要前身。
- 相比 MuZero，它更像完整环境模拟器，会学习视觉压缩和时间预测。
- 相比现代 V-JEPA，它更依赖重建式 latent 和 RNN。

## 局限性

- 模型误差会在长程 rollout 中累积。
- VAE 可能保留大量和控制无关的像素细节。
- controller 很小，适合展示概念，不代表复杂真实任务足够。

## 对求职路线的意义

如果面试官问“world model 最经典的结构是什么”，可以从 V-M-C 讲起，再自然过渡到 Dreamer 的 latent imagination、MuZero 的 planning-useful model，以及 JEPA 的非像素重建路线。

## 读这篇时抓住什么

抓住一句话：**world model 先学会表示和预测世界，policy 再利用这个内部世界行动。**

