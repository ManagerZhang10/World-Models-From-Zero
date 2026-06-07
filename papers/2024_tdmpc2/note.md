---
title: "TD-MPC2: Scalable, Robust World Models for Continuous Control"
paper_id: "arXiv:2310.16828"
authors: "Nicklas Hansen, Hao Su, Xiaolong Wang"
year: 2024
track: "continuous-control"
source: "https://arxiv.org/abs/2310.16828"
---

# TD-MPC2

## 一句话理解

TD-MPC2 是面向连续控制的 decoder-free latent world model：它不重建观测，而是学习对 planning 和 value estimation 有用的 latent dynamics。

## 论文主线

连续控制里，模型要能支持高效 planning。TD-MPC2 基于 TD-MPC 改进，学习 implicit latent dynamics，并结合 temporal-difference learning 和 model predictive control，在大量任务上保持稳定表现。

## 方法直觉

它的重点是“控制导向的 world model”。模型不需要生成像素，只需要在 latent 里预测足够支持规划和价值评估的信息。这样减少了无关重建负担。

## 和 Dreamer 的区别

- Dreamer 强调 imagination actor-critic。
- TD-MPC2 强调 decoder-free latent model + MPC-style planning + TD learning。
- 二者都说明：world model 可以只服务控制，不必还原完整世界。

## 关键实验怎么看

重点看跨 100+ continuous control tasks 的鲁棒性和单一配置。面试要记住它代表“world model scaling for continuous control”。

## 局限性

- 主要仍在 benchmark/control suite 范围。
- 真实机器人部署需要处理感知、延迟、安全和 sim-to-real。
- Decoder-free 带来效率，但也降低了可视化解释性。

## 对求职路线的意义

如果目标是 robotics / control 岗位，TD-MPC2 比纯视频生成论文更贴近控制闭环。

