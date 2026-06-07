---
title: "Planning to Explore via Self-Supervised World Models"
paper_id: "arXiv:2005.05960"
authors: "Danijar Hafner et al."
year: 2020
track: "exploration"
source: "https://arxiv.org/abs/2005.05960"
---

# Plan2Explore

## 一句话理解

Plan2Explore 用 world model 做无监督探索：先让 agent 为了减少未来不确定性而探索，之后再用少量任务奖励快速适配。

## 论文主线

很多 RL 方法只有拿到 reward 才知道该探索什么，但真实任务里 reward 可能稀疏或事先未知。Plan2Explore 先学习 world model，并用模型 ensemble 的分歧作为内在奖励，鼓励 agent 去那些模型还不确定的地方。

```text
collect experience -> train world model ensemble
disagreement -> intrinsic reward
exploration policy -> broader data
downstream task -> fast adaptation
```

## 方法直觉

如果多个 dynamics model 对某个未来预测分歧很大，说明这个区域模型还没学明白。agent 去这些地方探索，就能收集更有信息量的数据。

## 关键机制

- Self-supervised exploration：不用任务 reward，也能学习探索策略。
- Model disagreement：用预测分歧衡量 novelty / uncertainty。
- Fast adaptation：有了更通用的 world model 后，具体任务更容易学。

## 和相关工作的关系

- 基于 Dreamer/PlaNet 一类 latent world model。
- 把 world model 从“控制工具”扩展到“探索工具”。

## 局限性

- Disagreement 不总等于有用信息，可能被噪声吸引。
- 探索质量依赖 ensemble 训练质量。
- 真实机器人中探索还受安全约束。

## 对求职路线的意义

如果面试官问 world model 除了 planning 还有什么用，可以讲 Plan2Explore：它能定义 intrinsic reward，帮助 agent 主动收集更有价值的数据。

