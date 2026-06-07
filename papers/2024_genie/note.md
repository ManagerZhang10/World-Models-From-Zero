---
title: "Genie: Generative Interactive Environments"
paper_id: "arXiv:2402.15391"
authors: "Google DeepMind"
year: 2024
track: "interactive-world-generation"
source: "https://arxiv.org/abs/2402.15391"
---

# Genie

## 一句话理解

Genie 从无标注视频中学习可交互环境：给一张图或 prompt，就能生成一个可以用动作控制的 playable world。

## 论文主线

传统环境需要人工构建规则、地图和交互逻辑。Genie 的目标是从互联网视频中学习潜在动作和动态规律，生成可交互的环境。它不是只生成一段固定视频，而是让用户动作影响后续状态。

## 方法直觉

Genie 的关键是 latent action。因为互联网视频没有真实动作标签，模型必须自己发现“导致画面变化的动作因素”。这让它从 video generation 往 interactive world model 靠近。

## 关键机制

| 机制 | 作用 |
| --- | --- |
| video tokenizer | 把视频压成离散 token |
| latent action model | 从相邻帧变化中推断动作 |
| dynamics model | 根据状态和 latent action 生成未来 |

## 和 Sora 的区别

- Sora 更偏通用视频生成和世界模拟能力展示。
- Genie 更强调 playable / action-controllable environment。
- 面试里可以说：action controllability 是 Genie 更接近 embodied world model 的关键。

## 局限性

- latent action 不一定对应真实物理动作。
- 交互 horizon 和一致性有限。
- 生成世界能否可靠训练真实 agent 仍需验证。

## 对求职路线的意义

Genie 是“视频世界模型”和“agent 训练环境”之间的桥。它适合解释为什么未来 embodied AI 可能需要可交互生成环境。

