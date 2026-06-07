---
title: "GAIA-1: A Generative World Model for Autonomous Driving"
paper_id: "arXiv:2309.17080"
authors: "Wayve"
year: 2023
track: "autonomous-driving"
source: "https://arxiv.org/abs/2309.17080"
---

# GAIA-1

## 一句话理解

GAIA-1 把 world model 用在自动驾驶：给定视频、文本和动作条件，生成可控的未来驾驶场景。

## 论文主线

自动驾驶需要大量长尾场景，但真实采集昂贵且危险。GAIA-1 试图学习一个生成式驾驶世界模型，让模型根据条件生成未来视频，从而支持场景理解、数据生成和行为分析。

## 方法直觉

自动驾驶 world model 的关键不是“画面真实”本身，而是：

- ego 车动作是否可控；
- 交通参与者行为是否合理；
- 场景是否时间一致；
- 生成结果是否能用于训练、测试或分析。

## 和相关工作的关系

- 和 Sora/Genie 都属于生成式世界模拟方向。
- 比通用视频生成更强调 driving action 和场景控制。
- 和传统仿真器相比，它从数据中学习复杂现实分布。

## 局限性

- 生成视频的真实感不等于交通因果正确。
- 长尾安全场景的评估很难。
- 要用于闭环自动驾驶训练，还需要和 planner / policy / simulator 接口结合。

## 对求职路线的意义

自动驾驶岗位常问 world model 如何用于数据生成和仿真。GAIA-1 是一个清晰例子：world model 可以是 controllable scenario generator，而不只是 RL transition model。

