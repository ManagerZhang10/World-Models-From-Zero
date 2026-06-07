---
title: "V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning"
paper_id: "arXiv:2506.09985"
authors: "Meta AI"
year: 2025
track: "latent-video-world-model"
source: "https://arxiv.org/abs/2506.09985"
---

# V-JEPA 2

## 一句话理解

V-JEPA 2 把 JEPA 式视频表征学习推进到 embodied planning：先从大规模视频学习抽象预测表征，再用少量机器人视频训练 action-conditioned world model 做规划。

## 论文主线

模型先在大规模互联网视频和图像数据上做 action-free self-supervised pretraining，学习视频理解和预测表征。然后通过机器人轨迹数据后训练成 V-JEPA 2-AC，使 latent 表征能接收动作条件并预测未来状态，用于机器人 image-goal planning。

## 方法直觉

核心价值在于两阶段：

```text
web-scale video -> action-free predictive representation
robot trajectories -> action-conditioned latent dynamics
latent planning -> robot action selection
```

这条路线的野心是：用大规模观察学习获得世界常识，再用少量交互数据把它接到行动。

## 关键机制

| 机制 | 作用 |
| --- | --- |
| JEPA-style feature prediction | 避免像素重建，学习抽象视频表征 |
| Action-conditioned post-training | 让表征和机器人动作连接 |
| Image-goal planning | 根据目标图像做动作搜索 |

## 和 I-JEPA 的关系

I-JEPA 是图像级 representation prediction。V-JEPA 2 是视频级，并进一步连接 robot planning，因此更接近具身世界模型。

## 局限性

- 机器人任务范围仍有限。
- Action grounding 和真实世界泛化仍需更多验证。
- 大规模预训练成本高。

## 对求职路线的意义

V-JEPA 2 是当前 embodied world model 面试非常值得讲的一篇。它把“看视频学世界”和“机器人能行动”之间的桥搭了起来。

