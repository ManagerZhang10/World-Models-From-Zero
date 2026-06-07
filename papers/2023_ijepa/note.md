---
title: "Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture"
paper_id: "arXiv:2301.08243"
authors: "Meta AI"
year: 2023
track: "latent-prediction"
source: "https://arxiv.org/abs/2301.08243"
---

# I-JEPA

## 一句话理解

I-JEPA 的核心是预测目标区域的 embedding，而不是重建目标区域的像素。它把自监督学习从 pixel reconstruction 推向 representation prediction。

## 论文主线

传统 masked image modeling 常常让模型补像素或局部 patch token，容易把容量花在低层纹理。I-JEPA 使用 context encoder 编码可见区域，用 target encoder 提供目标区域的抽象表征，再训练 predictor 从 context 表征预测 target 表征。

```text
visible context -> context encoder -> context representation
masked target -> target encoder -> target representation
context representation -> predictor -> predicted target representation
```

## 方法直觉

如果目标是重建像素，模型必须关心颜色、纹理、边缘等细节；如果目标是预测 embedding，模型更容易聚焦语义和结构。世界模型真正需要的往往是可预测的抽象状态，而不是每一个像素。

## 和世界模型的关系

I-JEPA 本身不是机器人 world model，但它给出了重要方向：**未来预测可以发生在抽象表征空间**。V-JEPA / V-JEPA 2 把这个思想扩展到视频和机器人规划。

## 局限性

- I-JEPA 不直接处理 action-conditioned control。
- 图像级表征预测离 embodied planning 还有距离。
- 表征是否真的保留物理可控信息，需要下游任务验证。

## 对求职路线的意义

I-JEPA 是理解 V-JEPA 2 的前置。面试里可以说：JEPA 路线把世界模型从“像素级生成”转向“抽象可预测表征”，这对规划和控制更有潜力。

