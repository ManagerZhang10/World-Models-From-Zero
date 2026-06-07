# 世界模型面试 8 股与回答骨架

## 1. 什么是世界模型？

强回答：

> 世界模型是 agent 学到的环境动力学或环境生成模型。它把历史观测和动作压缩成内部状态，并预测未来状态、奖励、价值、视频、3D 场景或可达性。它的价值不是“预测未来”这四个字，而是预测结果可以服务 planning、policy learning、合成数据生成、评估和安全测试。

追问：

- 状态表示是什么？
- 动作是否参与预测？
- 预测结果如何被 policy 或 planner 使用？

## 2. Model-based RL 和 model-free RL 的区别？

强回答：

> Model-free RL 直接学习 policy 或 value；model-based RL 额外学习 transition/reward 等环境模型，再用模型进行 planning 或 imagination training。world model 是 model-based RL 的一种神经网络实现形态，尤其常见于高维观测和 latent state 场景。

补充：

- 优点：样本效率高，可在模型里 rollout。
- 风险：模型误差会在长 horizon 累积。

## 3. Dreamer 的核心是什么？

强回答：

> Dreamer 先学习 latent dynamics model，再在 latent imagination 里训练 actor-critic。它不需要每一步都回到真实环境采样，而是在学到的模型里生成未来 latent trajectory，用 imagined returns 更新策略。

关键词：

- recurrent state-space model
- latent imagination
- actor-critic
- reward/value prediction

## 4. MuZero 为什么也是 world model？

强回答：

> MuZero 学到的是一个服务 planning 的 latent model。它不重建真实观测，也不显式学习完整规则，而是学习 representation、dynamics、prediction 三个函数，让 MCTS 能在 latent state 上搜索 action，并预测 policy、value 和 reward。

常见误区：

- MuZero 不是视频预测模型。
- 它的模型是 task-useful model，不是 full environment simulator。

## 5. JEPA 和像素重建方法有什么差别？

强回答：

> JEPA 预测的是 target 的抽象 embedding，而不是重建原始像素。这样能避免模型把大量容量浪费在纹理、光照等低层细节上，更关注语义结构和可预测因素。放到世界模型语境里，JEPA 更接近“学一个可预测的 latent world representation”。

追问：

- 为什么抽象表征可能比 pixel-level 更适合 planning？
- target encoder 和 predictor 分别承担什么角色？

## 6. 视频生成模型一定是世界模型吗？

强回答：

> 不一定。视频生成模型如果只是根据 prompt 生成视觉上合理的视频，它更像生成模型。它要成为强意义上的 world model，至少需要具备可控性、时间一致性、动作条件、物理约束，最好还能用于 agent 训练、规划或评估。

一句话：

> 漂亮视频不是世界模型的充分条件，action-conditioned and useful prediction 才是关键。

## 7. 世界模型在机器人里怎么用？

强回答：

> 机器人里世界模型通常用于预测执行某个动作后的未来观测、latent state、object state 或接触结果。使用方式包括 MPC planning、policy imagination training、合成数据生成、失败案例模拟、goal-conditioned planning 等。

面试时可以举例：

- V-JEPA 2：视频预训练 + 少量机器人轨迹，做 latent action-conditioned planning。
- Cosmos：世界基础模型平台，用于 Physical AI 数据生成和仿真。
- TD-MPC2：decoder-free latent model + planning，用于连续控制。

## 8. 世界模型最大的难点是什么？

强回答：

> 难点主要是长程一致性、模型误差累积、动作 grounding、物理一致性、跨环境泛化，以及评估指标不统一。生成得像不等于能控制，短期预测准也不等于长期 planning 可靠。

可以展开：

- long-horizon compounding error
- controllability
- real-to-sim / sim-to-real gap
- causal and object-centric structure
- evaluation beyond pixel fidelity

## 9. Dreamer、MuZero、Genie、V-JEPA 2 怎么放在同一张图里？

强回答：

> Dreamer 是 latent imagination for policy learning；MuZero 是 latent model for planning/search；Genie 是从视频学 action-controllable interactive environments；V-JEPA 2 是 self-supervised video latent prediction，再接 action-conditioned robot planning。它们都和“预测未来”有关，但预测对象和使用方式不同。

## 10. 如果你要做一个最小世界模型实验，会怎么做？

强回答：

> 我会先做一个 grid world 或小型控制环境，收集 `(state, action, next_state, reward)` 数据，学习 latent transition 和 reward model。然后用 learned model 做 rollout，比较 random policy 和 model-predictive planning 的成功率。这个实验虽然小，但覆盖了 world model 的核心闭环：建模、想象、规划、行动。

这也是本仓库前三个 lab 的设计思路。

