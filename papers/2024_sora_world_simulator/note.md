---
title: "Video Generation Models as World Simulators"
paper_id: "OpenAI technical report"
authors: "OpenAI"
year: 2024
track: "video-world-simulation"
source: "https://openai.com/research/video-generation-models-as-world-simulators"
---

# Sora: Video Generation Models as World Simulators

## 一句话理解

Sora 技术报告提出一个重要观点：大规模视频生成模型在学习生成视频时，可能学到某些世界模拟能力，例如物体持久性、相机运动和简单物理规律。

## 论文主线

OpenAI 把不同类型视觉数据统一成 patch/token 表示，并训练大规模视频生成模型。报告重点不是开源算法细节，而是展示扩展视频生成模型后出现的模拟能力和限制。

## 方法直觉

要生成长视频，模型必须隐式处理：

- 物体在时间上的持续存在；
- 场景布局和相机运动；
- 人和物体交互；
- 部分简单物理规律。

这让视频生成模型看起来像“world simulator”。但它是否是强 world model，还要看可控性、物理一致性和能否用于 agent planning。

## 面试关键点

不要把 Sora 简化成“视频模型等于世界模型”。更好的说法：

> Sora 展示了 scaling video generation 可能带来世界模拟能力，但它主要还是生成式模型。是否能成为 embodied world model，取决于动作条件、闭环交互、长程一致性和规划可用性。

## 局限性

- 技术细节公开有限。
- 生成结果可能违反真实物理或因果。
- 缺少明确 action-conditioned planning 接口。

## 对求职路线的意义

Sora 是产业讨论世界模型的重要节点。读它要学会区分“world simulator claim”和“robot/planning-ready world model”。

