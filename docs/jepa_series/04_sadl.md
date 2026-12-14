# 第 4 讲　SADL：为什么加了 SIGReg 还会塌，以及怎么补

> 系列：JEPA 四讲：从坍缩到 SADL（第 4 讲 / 共 4 讲，全系列收束）
> 论文：*SADL: On the Demand-Supply Geometry of Representation Collapse*（arXiv 2611.21596，v1；官方代码 github.com/zju3dv/SADL）
> 前置：第 1 讲（JEPA 与坍缩、SIGReg）、第 2 讲（LeWM：ViT 编码器 + 带 BatchNorm 的投影头）、第 3 讲（INTACT）

## 本章你会搞懂

1. 一个反直觉的现象：LeWM / INTACT 已经加了 SIGReg，投影后的向量看起来「规整」，为什么编码器输出仍可能几乎没有样本间差别，训练早期表现很差，甚至在某些设置下塌缩。
2. 全系列的收束点：**第 2 讲那个 BatchNorm 投影头，会把「所有样本共有的分量」减掉**，于是投影后看起来健康，而防坍缩正则的梯度根本到不了编码器里的这个分量（零空间论证）。
3. SADL 的做法：用「需求 q（投影端需要多少差异）」和「供给 k（编码器能提供多少）」做比较，只在 k < q 时才给编码器加约束；不加网络、不加可训练参数。
4. 结果的口径：增益主要体现在训练早期；塌缩率「50% → 0%」在什么设置下成立；CIFAR-10 训练到 100 epoch 增益消失；验证规模是 ViT-Tiny / ViT-S + 四个仿真任务 + 四个小图像数据集。

## 一句话版本

JEPA 里，投影头输出 Z 的分布看起来健康，并不保证编码器输出 H 里还保留着不同样本之间的差别。SADL 先量出两件事：Z 这一端「需要」多少样本差异（需求），H 这一端「能保留并送过去」多少样本差异（供给）；只有供给不够时，才对编码器 H 加一项约束，补上缺口。

> 论文摘要里的核心一句："a well-constrained projector output does not by itself prevent representation collapse."
> 投影头输出受到了良好约束，本身并不能阻止表示坍缩。

---

## 1. 现象：加了 SIGReg，仍然会退化

这一节要解决：先确认问题真实存在，并把它的测量方式讲清楚。

### 1.1 怎么测「塌」

第 1 讲讲过，坍缩的极端形态是所有样本的编码几乎一样。SADL 用几个诊断量描述一批样本的编码（论文 §4.1、Table 1 图注）：

- **f**：样本间差异占总能量的比例。把一批向量的「均值部分」看作所有样本共有的分量，其余是样本之间的差异；f 就是差异部分占总能量的份额。f = 0.0001 表示几乎全是共有分量。
- **erank（有效秩）**：协方差谱的「有效维度」，越大说明差异分布在越多方向上。
- **cos**：不同样本之间的平均余弦相似度，接近 1 表示所有样本指向几乎同一方向。
- **L_pred**：潜空间预测误差。
- **N / O / D / C**：训练结束时每个种子的状态计数。N = 正常；O = 过度正则（f_H ≥ 0.5 但官方成功率 < 30%）；D = 退化（0.05 ≤ f_H < 0.5）；C = 塌缩（f_H < 0.05）。f_H 是在固定探针上、编码器输出 H 的 f。

### 1.2 论文的种子统计表

设置：四任务联合训练，SIGReg 作为端点正则（论文里统称 Demand Regularizer，记作 D），第 1 个 epoch 结束时统计，LeWM 用十个种子、INTACT 用三个种子；LeWM 用 Pure-CEM 评测，INTACT 用 Direct。

> Table 1：塌缩与修复

> **[查看原图：SADL Table 1 · SADL Table 1](https://arxiv.org/html/2611.21596v1#S4.T1)**  
> 原论文图片未获再分发授权（arXiv 非独占许可），本仓库只放链接，点开在原文中查看。

**图里画了什么、怎么读**：每行是一种设置。SR 是官方四任务成功率；N/O/D/C 是各状态的种子数；f_H、f_Z 是编码器输出 H 和投影后 Z 的样本差异能量占比；erank(H)、erank(Z) 是两者的有效秩；cos_H、cos_Z 是平均样本余弦；L_pred 是预测损失。重点看三处：第一行「initialization」，f_H 和 f_Z 都是 .0001、cos 是 .999，说明刚初始化时所有样本几乎一模一样；其次 D-only 行，f_H 只有 .033–.046，而 f_Z 达到 .30–.42，也就是 Z 看起来比 H 健康得多；最后 +SADL 行，f_H 与 f_Z 同时升到 .98 以上，erank 升到约 53。图源：SADL（arXiv 2611.21596）Table 1（注：论文中此为表格，裁剪为图）。

关键数字（LeWM 行，Flash 编码器后端，来自 Table 1）：

| 设置 | 官方成功率（epoch 1） | N/O/D/C | f_H | erank(H) | L_pred |
|---|---|---|---|---|---|
| 初始化 | 21.5 | — | .0001 | 33.2 | .078 |
| 只用 SIGReg（D-only，MATH 后端） | 32.0 ± 1.6 | 0/0/10/0 | .039 | 17.3 | .744 |
| 只用 SIGReg（D-only，Flash 后端） | 31.9 ± 5.7 | 0/0/5/5 | .033 | 14.5 | .995 |
| Flash，+SADL | 65.0 ± 3.5 | 10/0/0/0 | .986 | 52.7 | .017 |

INTACT 的对应行：D-only 的成功率 40.5（MATH）/ 45.8（Flash），加 SADL 后 94.9 / 95.4，erank(H) 由 17.0 / 14.8 升到 52.4 / 52.5。

### 1.3 口径：Flash 与 MATH、BF16、「50% → 0%」

这几处口径需要读者带着看：

1. **注意力后端（Flash 与 MATH）**。论文的编码器注意力有两种实现：Flash-SDPA 和确定性的 MATH 实现。主要对比里 D-only 基线用 MATH，+SADL 用 Flash（附录训练配置），因此论文专门做了「后端匹配」实验（附录 "Matched Attention Backend and Training Budget"），四格同代码路径、同数据顺序、同更新步数，只换后端和 SADL 的有无：

   | 模型 | 后端 | D-only ep.1 | +SADL ep.1 | D-only ep.2 | +SADL ep.2 |
   |---|---|---|---|---|---|
   | INTACT | MATH | 40.5 ± 8.5 | 94.9 ± 0.4 | 70.0 ± 6.1 | 96.3 ± 0.6 |
   | INTACT | Flash | 45.8 ± 2.6 | 95.4 ± 0.2 | 66.1 ± 34.5 | 96.3 ± 0.1 |
   | LeWM | MATH | 30.9 ± 0.8 | 63.9 ± 1.2 | 46.0 ± 6.0 | 70.4 ± 1.6 |
   | LeWM | Flash | 32.1 ± 4.9 | 63.4 ± 5.7 | 31.4 ± 15.8 | 69.1 ± 2.9 |

   （来源：SADL 附录 Table "reb_backend"，SIGReg，三个训练种子。）两种后端下增益都在，所以增益不是后端造成的。
2. **BF16**：控制实验的训练一律用 BF16 精度（§4.1）。论文在附录里发现：Flash 注意力的反向传播会引入数值扰动，在 BF16、较大学习率、四任务共享优化的条件下被放大成不同的训练轨迹。作者把它定位成「数值触发 + 表征瓶颈」的叠加；SADL 针对的是后者。
3. **「塌缩率 50% → 0%」**：这个数字来自 LeWM + Flash 编码器后端 + SIGReg + 四任务联合、10 个训练种子，按 f_H < 0.05 判塌缩：D-only 5/10 个种子塌缩，加 SADL 后 0/10。同样十个种子在 MATH 后端、D-only 下没有一个「塌缩」，但十个全部被判为「退化」（D）。如果同时不加端点正则（Flash，no D），十个种子全塌（0/0/0/10）。
4. 种子表（LeWM，十个种子，Table 1 与附录的按种子表）：

   | 条件 | epoch 1 成功率 | N/O/D/C |
   |---|---|---|
   | MATH，D-only | 32.02 | 0/0/10/0 |
   | Flash，无 D | 24.11 | 0/0/0/10 |
   | Flash，D-only（SIGReg） | 31.92 | 0/0/5/5 |
   | Flash，+SADL | 64.97 | 10/0/0/0 |

---

## 2. 原因：编码器输出 H 几乎全是「共有分量」

这一节要解决：为什么 Z 看起来健康、H 却几乎没有样本差异，而且梯度还管不到它。

### 2.1 先建立画面

JEPA 世界模型的前向通路是三段（SADL 图 1、LeWM 结构）：

```
图像 o ──ViT 编码器──> H（编码器输出） ──投影头（含 BatchNorm）──> Z（投影后的端点） ──> 预测器
```

SIGReg 等防坍缩正则作用在 **Z** 上（论文称 Demand Regularizer）。预测损失也是在 Z 上算的。梯度想到达编码器，必须先穿过投影头。

> 图 1：SADL 总览

> **[查看原图：SADL Fig. 1 · SADL 总览](https://arxiv.org/html/2611.21596v1#S1.F1)**  
> 原论文图片未获再分发授权（arXiv 非独占许可），本仓库只放链接，点开在原文中查看。

**图里画了什么、怎么读**：左边是熟悉的 JEPA 世界模型：两帧图像经共享权重的 ViT 得到 H，经投影头得到 Z，预测器用 Z_t 与动作预测 Z_{t+1}，MSE 作预测损失；端点正则 D(Z) 挂在 Z 上。SADL 新增的是红色的 S_t：它读 H 和（经 stop-gradient 的）Z，梯度只回到 H。右边放大了 SADL 损失：D(Z) 是「需求端」正则，可以是高斯、环形、字形等不同点云形状的目标；S(H, sg(Z)) 是「供给端」正则，读取 k = min{k_exc, k_tr} 和 q = sqrt(q_reg · q_exc)。读图时先看左图红色箭头：两个红框 D 和 S，分别管 Z 和 H。图源：SADL（arXiv 2611.21596）Fig. 1。

### 2.2 观察：初始化时，H 里 99.99% 的能量是「共有分量」

论文的实测（§1、§4.2）：

- 初始化时，LeWM 和 INTACT 的编码器输出 H 里，样本间差异只占能量的约 0.01%（f_H = .0001，样本间平均余弦 .999）。
- 只用端点正则训练 1 个 epoch，这个比例也只到 3–5%，同时 Z 端已经有 30–42%（Table 1）。
- 剩下的那一点差异还集中在很少的方向上：H 的有效秩约 15，Z 约 20（§1；Table 1）。

「共有分量」是什么？可以把每个样本的 H 拆成两部分：

```
H_i = c + δ_i
      c   = 所有样本共有的部分（batch 均值）
      δ_i = 第 i 个样本相对均值的差异
```

初始化时 c 非常大，δ_i 非常小：全班同学差异只占能量的万分之一。

**类比：全班都戴着同一顶 1 米高的帽子。** 每个人身高 1.7 米，帽子 1 米，同学间的身高差只有几厘米。如果你按「总高度」去量，每个人看起来几乎一样高（差别只占 0.01% 的能量）。真正有信息的是帽子下面那几厘米，可是没有人会去检查这顶帽子是不是大得离谱。

### 2.3 零空间论证：BN 投影头恰好看不见这顶帽子

这是全系列的收束点，分四步讲。

**第一步：回顾第 2 讲。** LeWM 的编码器是 ViT，取 [CLS] token 的最后一层输出后，接一个**带 BatchNorm 的 1 层 MLP 投影头**（LeWM §3 Method，Model Architecture 段）。LeWM 原文给出加这个投影头的原因："This step is necessary because the final ViT layer applies a Layer Normalization, which prevents our anti-collapse objective from being optimized effectively."（这一步是必要的，因为 ViT 最后一层的 LayerNorm 会让防坍缩目标无法有效优化。）所以 BN 投影头是为了让 SIGReg 能起作用而加的，这个设计在 LeWM 里有它的理由。SADL 指出的是它的副作用。

**第二步：BN 做了什么。** 训练模式下，BatchNorm 先把一个 batch 的每一维减去 batch 均值（再除以标准差）。所以，对 H 的**每一行都加上同一个向量 c**，经过投影头之后 Z 完全不变：

```
H → H + 1·cᵀ   （每个样本都加上同一个 c）
Z = Projector(H)  不变
```

在 BN 眼里，帽子是被「先摘掉」的。

**第三步：梯度也看不见。** 反向传播时，从 Z 传回 H 的梯度要乘以投影头的雅可比矩阵 J_P：

```
∇_H D(Z) = J_P(H)ᵀ · ∇_Z D(Z)

对任意扰动 ΔH：
|<∇_H D, ΔH>| ≤ ||∇_Z D|| · ||J_P(H)[ΔH]||
```

（SADL §3.1。）令 ΔH = 1·cᵀ（共有方向），J_P(H)[ΔH] = 0，右端为 0。意思是：端点正则 D 的梯度、预测损失的梯度，**沿共有方向的分量恒为零**。这就是「零空间」：J_P 的零空间里的方向，任何经过 Z 计算的损失都碰不到。论文实测（§4.2）：沿共有方向，投影头的雅可比—向量积量级约 1e-13；该方向上的梯度能量，端点正则约 1e-10、任务损失约 1e-9，而 SADL 的 S 项占 42–65%。

**第四步：所以帽子的大小没人管。** 既然没有任何下游损失约束 c，那么 H 里共有分量占多大能量就是「没人管」的；而样本差异 δ 的增长，只靠少量方向上的任务梯度推动（有效秩约 15）。投影头可以把已有的差异重新混合、放大来满足正则，但它**不能恢复 H 已经丢掉的东西**，所以 Z 继承的是一个较轻的退化版本（有效秩约 20）。

用一张图把「看起来」和「实际」对照：

```
                       H（编码器输出）            Z（投影之后）
初始化                 差异占 0.01% 能量           差异占 0.01%（LeWM 这一行 f_Z 也是 .0001）
只用 SIGReg 训练 1 epoch 差异占 3–5%，erank≈15      差异占 30–42%，erank≈20
+ SADL 训练 1 epoch    差异占 ≈98%，erank≈53       差异占 ≈99%，erank≈53
```

（数字来自 Table 1，LeWM / INTACT 两个模型家族的范围。）

**图和类比如何对上**：SADL 里的 Fig. 2（下一节）把「需求 / 供给」画成流程，而零空间论证本身在原文里是用公式和 Table 1 的数据呈现的，没有单独的示意图。读 Table 1 时，把 f_H 当作「帽子下面那几厘米占总高度的比例」：D-only 的 .033 说明帽子几乎没变；加了 SADL 之后 .986，说明帽子被「缩」下去了。

### 2.4 补充一个细节：修复是怎么发生的

论文还观察到修复的一条具体路径（§4.2）：一部分修正走的是编码器**最后一层 LayerNorm 的偏置 β**。β 加在每个样本上完全相同，因此它只改共有分量；训练中 β 增长去抵消共有的均值，H 的 batch 均值范数从 13–14.7 降到约 1.4。这恰好呼应 LeWM 原文的那句话：ViT 的最后一层 LayerNorm 正是造成优化困难的那一层。

### 2.5 这个论证的适用范围

零空间论证只对 **BatchNorm 投影头**成立（论文 Limitations）。其他归一化方式的投影头有各自不同的不变性，论文没有分析。第 2 讲里 LeWM 的结构正好是 BN 投影头，所以结论直接适用于 LeWM 和（同样用 BN 投影头的）INTACT。

---

## 3. 方法：需求 q、供给 k、只在缺口处出手

这一节要解决：怎么在不改网络结构的前提下，把「编码器里的差异不够」这件事量出来并纠正。

### 3.1 白话版

- **需求 q**：读自投影端 Z。回答「Z 这一端需要表示里有多少样本间差别才算合格」。
- **供给 k**：读自编码器输出 H。回答「H 实际上留住并送到 Z 的样本间差别有多少」。
- **S**：只在 k < q 时才有损失，补上缺口；k ≥ q 时 S = 0，不再强迫 H 继续扩张。

类比：端点上的正则是点菜的客人，要求菜品丰富；编码器是后厨，实际能做几个花样。SADL 的做法是只有后厨出的菜比客人点的少，才催后厨；菜够了就不管。

### 3.2 三个测量函数

记 U 为 N 个样本、d_U 维的矩阵（§3.2）：

```
μ_U = (1/N) Uᵀ1          # 均值
Ū   = U − 1·μ_Uᵀ          # 去均值
Σ_U = (1/N) Ūᵀ Ū          # 协方差
e_U = ||U||_F² / (N·d_U)   # 每个坐标的平均能量（含均值部分，下限 ε）
```

1. **激发度 F_exc(U)**：衡量「样本间差异有多丰富」。

   ```
   F_exc(U) = log det( I + γ·Σ_U / e_U ) / ( m_U · log(1 + γ·d_U / m_U) ),   m_U = min(d_U, N−1)
   ```

   取值在 [0, 1]。关键点是分母用的是**含均值的总能量 e_U**，而不是去均值后的能量。所以当共有分量占去了大部分能量时（帽子很大），这个分数就会掉下来；谱集中在少数方向时它也会掉下来。同一个分数同时抓住「帽子过大」和「差异只集中在几个方向」两种退化。γ 默认 9。
2. **传输度 F_tr(H, Z)**：H 到 Z 的正则化典型相关（regularized CCA），回答「H 里的样本差异有多少真的传到了 Z」。论文自己指出它只度量二阶（线性）关联，不捕捉非线性依赖。
3. **正则满足度 F_reg(Z)** = clip(1 − D(Z)/D(0), 0, 1)：把端点正则的值归一化到 [0, 1]，D(0) 是同形状全零输入上的正则值，用来抹平不同正则量纲的差别。

### 3.3 需求与供给

```
需求 q = sqrt( q_reg · q_exc ),   q_reg = F_reg(sg(Z)),   q_exc = F_exc(sg(Z))   # Z 全部停梯度
供给 k = min{ k_exc, k_tr },      k_exc = F_exc(H),       k_tr = F_tr(H, sg(Z))
```

（§3.3。）需求 q 是几何平均：既看端点正则「满足得怎么样」，又看 Z 上差异实际有多大，两项都高 q 才高。供给 k 是「木桶短板」：H 自己有多少差异（激发度）、这些差异有多少传到了 Z（传输度），取较弱的一个。几何平均的指数 α = 1/2 在全文中固定。

### 3.4 损失

```
S(H, sg(Z)) = [ log( (q+ε) / (k+ε) ) ]_+ ²        [x]_+ = max(x, 0)
L = L_task + λ_D · D(Z) + λ_S · S(H, sg(Z))
```

（§3.4。）默认 λ_S = 0.01。三个性质：

1. **单边**：k ≥ q 时 S 恒为 0。λ_S = 0 就退化为只有端点正则的基线。
2. **梯度只到编码器**：S 里的 q 和 Z 都被停梯度，所以 S 的梯度只从 H 流向编码器，**绕过**投影头的零空间；任务损失和 D(Z) 的梯度照旧。
3. **不加网络、不加可训练参数、不改结构**。协方差、白化、log-det 在 FP32 下计算，在每个任务自己的 minibatch 内算。

一个数值例子，让 S 有手感：

```
q = 0.6, k = 0.1  →  log(0.6/0.1) = 1.79,   S = 1.79² ≈ 3.2   （供给不足，出手）
q = 0.6, k = 0.7  →  [log(0.6/0.7)]_+ = 0,    S = 0           （供给够了，不管）
```

> 图 2：需求—供给机制

> **[查看原图：SADL Fig. 2 · SADL 机制](https://arxiv.org/html/2611.21596v1#S3.F2)**  
> 原论文图片未获再分发授权（arXiv 非独占许可），本仓库只放链接，点开在原文中查看。

**图里画了什么、怎么读**：(a) 左边是前向读数和 S 的反向路径：H 进两个蓝框，激发度 k_exc 和传输度 k_tr，较小者作供给 k；Z 先经 stop-gradient，再进两个粉框，端点正则满足度 q_reg 和端点激发度 q_exc，几何平均成需求 q；k 与 q 汇入 Supply Regularizer S。底部的蓝色虚线说明 S 的梯度只在 k < q 时沿「较弱的那一项 → H → 编码器」回传。(b) 右边是固定需求 q 之下 (k_exc, k_tr) 平面的三个区域：右上两项都不低于 q，S = 0；左侧蓝色区域，激发度更弱，激发度分支起作用；下方粉色区域，传输度更弱，传输度分支起作用；对角线是并列。读法：先看右图三色分区，再回到左图找每个框对应的公式。图源：SADL（arXiv 2611.21596）Fig. 2。

### 3.5 官方代码里的关键几行

激发度（github.com/zju3dv/SADL，`src/model/collapse_study/regularizers.py` 第 362–407 行，节选）：

```python
centered = flat - flat.mean(dim=0, keepdim=True)
covariance = centered.T @ centered / float(flat.size(0))
total_energy = flat.square().mean().clamp_min(eps)          # 含均值的总能量 e_U
relative_covariance = covariance / total_energy
sign, logdet = torch.linalg.slogdet(identity + snr * relative_covariance)
maximum = relative_covariance.size(0) * math.log1p(snr)
capacity = (logdet / maximum).clamp(0.0, 1.0)
```

`maximum` 是归一化项，代码按维度 d 写成 d·log(1+γ)。论文公式里分母是 m_U·log(1+γ·d_U/m_U)，m_U = min(d_U, N−1)；控制实验里每个任务的 batch 为 256，大于 d_H = 192，此时 m_U = d_U，两种写法一致。

需求与供给的比较（`regularizers.py` 第 766–788 行，节选）：

```python
external_demand = (1.0 - output_free_energy).clamp(0.0, 1.0)        # q_reg = 1 − D(Z)/D(0)
attainable_demand = output_excitation_capacity                      # q_exc（Z 已停梯度）
target_health = (
    external_demand.pow(1.0 - self.demand_alpha)
    * attainable_demand.pow(self.demand_alpha)                      # q = q_reg^(1-α) · q_exc^α
)
path_demand_free_energy = -torch.log(target_health + self.eps)
bridge_supply = mincut_capacity                                     # k = min(k_exc, k_tr)
capacity_gap = F.relu(
    -torch.log(bridge_supply + self.eps) - path_demand_free_energy  # [log((q+ε)/(k+ε))]_+
)
```

损失合成（第 836–843 行，节选）：

```python
bridge_loss = capacity_gap.square()                 # S = gap²
weighted_output = self.output_weight * output_loss  # λ_D · D(Z)
weighted_bridge = self.bridge_weight * bridge_loss  # λ_S · S
loss = weighted_output + weighted_bridge
```

调用处（`src/engine.py` 第 195–200 行）把 H 和 Z 转成 FP32 后一起送入。默认配置里 α = 0.5、snr γ = 9、ridge ρ = 1e-3（`src/engine.py` 第 56–60 行）。

### 3.6 可以叠在任意正则上

S 只依赖 Z 的「满足度」和「激发度」，所以不绑定某一种端点正则。论文对 SIGReg、VISReg、QQWorld、Energy-Gaussian、VIC moments、Sphere shell、Student-t5、GMM-Ring 八种做了实验（第 4 节结果）。它的适用条件写在方法里：端点正则 D(Z) ≥ 0，且 0 < D(0) < ∞。

---

## 4. 结果

这一节要解决：SADL 到底带来多少改进、在哪些设置下成立。

### 4.1 单任务与联合四任务：epoch 1

下表是 Table 4（LeWM 用 Pure-CEM 300×30、INTACT 用 Direct；三个训练种子；epoch 1 的官方四任务宏成功率）。三种端点正则：SIGReg / VISReg / QQWorld；单元格为「不加 → 加 SADL」。

| 模型 | 设置 | SIGReg | VISReg | QQWorld |
|---|---|---|---|---|
| LeWM | 单任务 | 45.25 → 72.19 | 55.67 → 76.31 | 51.19 → 75.28 |
| INTACT | 单任务 | 58.64 → 95.33 | 71.97 → 95.75 | 61.56 → 95.47 |
| LeWM | 联合四任务 | 37.2 → 63.0 | 47.7 → 71.6 | 32.9 → 68.4 |
| INTACT | 联合四任务 | 28.2 → 95.6 | 54.4 → 95.4 | 38.6 → 95.6 |

（来源：SADL Table 4。这张表为三个种子，Table 1 的塌缩审计中 LeWM 用十个种子，二者的 D-only 数字来自不同的种子集合，所以不完全一致。）

论文正文的汇总（§4.4）：单任务六对里，SADL 增加 20.6–36.7 个点的成功率，H 的有效秩提高 3.35–3.44 倍，预测损失降低 48–155 倍；联合四任务增加 23.9–67.4 个点，H 有效秩提高 3.4–6.4 倍，预测损失降低 20–303 倍（摘要里「1/20–1/303」即此）。

> Table 4（原文表格，裁剪为图）

> **[查看原图：SADL Table 4 · SADL Table 4](https://arxiv.org/html/2611.21596v1#S4.T4)**  
> 原论文图片未获再分发授权（arXiv 非独占许可），本仓库只放链接，点开在原文中查看。

**图里画了什么、怎么读**：每行是一个（模型，端点正则）组合；SR 与 SR_SADL 是不加 / 加 SADL 的成功率；erank_H、erank_Z 是 H 与 Z 的有效秩；cos 是平均样本余弦；L_pred 是预测损失；箭头左边是不加 SADL，右边是加 SADL。读法：沿着每一行看箭头两端，erank 从十几涨到五十几，cos 从 0.9 以上掉到 0.01 左右，L_pred 降一到两个数量级，成功率同时抬高。图源：SADL（arXiv 2611.21596）Table 4。

### 4.2 八种端点正则（Table 5）

epoch 1，联合四任务，三个种子均值：

| 端点正则 | INTACT + SADL（Direct） | LeWM + SADL（Pure-CEM） |
|---|---|---|
| SIGReg | 95.58 | 71.56 |
| VISReg | 95.08 | 71.58 |
| QQWorld | 95.81 | 74.36 |
| Energy-Gaussian | 95.33 | 70.25 |
| VIC moments | 95.03 | 67.53 |
| Sphere shell | 95.44 | 75.33 |
| Student-t5 | 92.33 | 62.81 |
| GMM-Ring | 95.11 | 70.75 |

（来源：SADL Table 5。）作者的总结是：八种里七种落在 95.03–95.81%，全部超过 92%。把端点分布换成环形、球壳、字形等完全不同的几何，只要有 SADL，线都能爬上去。

> 图 6（附录）：四种端点正则下的训练曲线

> **[查看原图：SADL Fig. 6 · 四种端点正则](https://arxiv.org/html/2611.21596v1#A7.F6.fig1)**  
> 原论文图片未获再分发授权（arXiv 非独占许可），本仓库只放链接，点开在原文中查看。

**图里画了什么、怎么读**：四个小图分别对应 Energy-Gaussian、Student-t5、GMM-Ring、Sphere shell 四种端点正则；横轴是训练 epoch（对数刻度），纵轴是官方四任务成功率；蓝线 INTACT+SADL、红线 LeWM+SADL、灰线 LeWM 只用端点正则（D-only）。灰线在 20–25% 附近几乎不动（Sphere shell 一格有较大的阴影带），蓝红两线持续爬升。读法：对比同一格里三条线的位置，灰线只有 LeWM 的 D-only，没有 INTACT 的 D-only。图源：SADL（arXiv 2611.21596）Fig. 6。

### 4.3 消融：每个部件是否必要

下面是 Table 2 与 Table 3 的要点（INTACT 四任务，SIGReg，epoch 1；N/O/D/C 与最差种子来自同一表）：

| 变体 | 结果 | 说明 |
|---|---|---|
| 完整 SADL（k = min{k_exc, k_tr}） | 最佳约 95.58，λ_S 在 0.01–1 五个值上最差种子 91.17，全部为正常 | 对权重不敏感 |
| 只用传输度 k_tr（tr-only） | 最佳 47.94 | 激发度不可缺 |
| 无门的双边惩罚（u²） | 最差种子 88.42 | 单边门有用 |
| 单边线性 [u]_+ | 最佳 95.31 | 可用，但不如平方稳 |
| 只有 S、没有端点正则 D | 最佳 45.69 | S 不能代替 D |
| 常开的 coding rate 扩张项 | 最差种子 25.00 | 不看需求的扩张项并不稳 |
| 常开的 MCR² 扩张项 | 最差种子 13.33 | 同上 |
| VCReg（直接加在 H 上，无门无需求） | 15/0/0/0，最佳 94.75 | 最佳与 SADL 相近 |

作者的结论是：直接加在 H 上的几种正则，最好成功率与 SADL 相近，但常开的扩张项在部分权重下出现过度正则、退化或塌缩的种子（coding rate 为 11/2/1/1，MCR² 为 18/5/1/0）；SADL 在权重跨两个数量级时都稳定。

另有两条关于「需求」的消融：自适应需求 q 与最优常数需求在五个设置里差别都落在种子波动范围内（最优常数因任务而异，控制实验里 SIGReg / VISReg 对应 0.7 / 0.9，图像上 0.5–0.9；Table 3）；以及在默认 λ_S = 0.01 下，传输度 k_tr 从来不是较小项——论文审计的 25,396 条容量记录里，每一条的瓶颈都是激发度，所以 exc-only 与完整 SADL 在这个权重下等价，只有 λ_S 取到 0.3–1 时两者才有区别（最差种子 92.50 对 91.17）。

### 4.4 修复已经塌缩的检查点（附录）

从固定的近塌缩检查点用 SADL 续训 2 个 epoch：LeWM 种子 21 的成功率 25.25 → 46.92（+21.67），种子 7 的 61.00 → 72.17（+11.17），种子 3072 的 21.50 → 23.08（+1.58），种子 42 的 24.17 → 22.50（−1.67）。作者在表注里说明剂量响应不是单调的（种子 42 上 λ_S 调到 0.03 为 +4.17、0.05 为 −1.00）。这一实验说明：只要需求大于供给，S 就保持开启，能在不少检查点上把表示拉回来；但它不是对所有已塌缩检查点都有效。

### 4.5 图像分类

SADL 不依赖控制任务，论文在四个小图像数据集上也测了：ImageNet-LT、Galaxy10（VISReg）、CIFAR-10、Imagenette（SIGReg）。图像上 k_exc、q_exc 由每张图多个增广视角的均值表征计算。

> 图 7（附录）：四个图像数据集的训练曲线与配对增益

> **[查看原图：SADL Fig. 7 · 图像分类曲线](https://arxiv.org/html/2611.21596v1#A8.F7)**  
> 原论文图片未获再分发授权（arXiv 非独占许可），本仓库只放链接，点开在原文中查看。

**图里画了什么、怎么读**：上排是验证准确率随 epoch 的变化（蓝 = 基线，粉 = SADL）；下排是「SADL 减基线」的配对增益，单位为百分点，带状区域是配对种子的标准差；每列下方标出两个时间点的增益。四列分别是 ImageNet-LT（VISReg，3 个种子）、Galaxy10（VISReg，3 个种子）、CIFAR-10（SIGReg，10 个种子，岭回归读出）、Imagenette（SIGReg，7 个种子）。读法：下排曲线在训练早期最高、随后向 0 靠拢。图源：SADL（arXiv 2611.21596）Fig. 7。

数字（图 7 与附录表）：

| 数据集 | 早期增益 | 训练后期增益 |
|---|---|---|
| ImageNet-LT（VISReg） | epoch 20：+1.56 | epoch 100：+0.79（3/3 种子提升） |
| Galaxy10（VISReg） | epoch 100：+2.21 | epoch 400：+0.35 |
| CIFAR-10（SIGReg，10 种子） | epoch 20：+0.35（epoch 1：+1.83） | epoch 100：+0.03（4/10 种子提升） |
| Imagenette（SIGReg，7 种子） | epoch 20：+8.91 | epoch 800：+0.44（6/7 种子提升） |

### 4.6 额外开销

论文在 H200 上测了三次独立的 40 步运行：LeWM PushT 原生基线 931.77 ms/步，原生实现加 SADL 为 934.92 ms/步，显存 21.72 对 21.88 GiB，基本持平（附录开销表）。SADL 没有任何新增可训练参数。

---

## 5. 口径：这些结果在什么范围内成立

这一节把适用条件集中写清楚。

1. **增益主要在训练早期。** 论文的主要对比是 SADL 的 epoch 1 与 D-only 的 epoch 1/2；D-only 训练更久会追上一部分：附录里 INTACT 的 D-only 联合训练到 epoch 10 为 91.58%，SADL 在 epoch 1 为 94.9–95.4%。图像上同样是早期增益大、后期收窄：Imagenette 从 epoch 20 的 +8.91 降到 epoch 800 的 +0.44；CIFAR-10 在 epoch 100 时增益 +0.03，只有 4/10 个种子更好，在种子噪声以内。作者自己的表述是：最清晰一致的优势在早期训练。
2. **「塌缩率 50% → 0%」的口径**：LeWM、Flash 编码器后端、SIGReg、四任务联合、BF16、10 个种子、按 f_H < 0.05 判塌缩（见 1.3 节）。MATH 后端的 D-only 十个种子没有「塌缩」，全部是「退化」。
3. **规模**：模型是 ViT-Tiny（控制）和 ViT-S（图像）；任务是 LeWM / INTACT 的四个仿真任务（PushT、Cube、Reacher、TwoRoom）；图像是四个小数据集（ImageNet-LT 的 100 epoch、Galaxy10、CIFAR-10、Imagenette）。主表多为 3 个种子，塌缩审计 10 个种子。
4. **与 INTACT 的关系**：INTACT 是同一团队的上一篇工作；SADL 的 INTACT 数字同时依赖两篇论文的设定。SADL 的 INTACT 联合 D-only 基线 epoch 1 为 28.2（SIGReg），INTACT 论文自己的联合模型 E1 成功率为 38.03，两者协议不同（SADL 使用 sadl_fast 执行路径、Flash 注意力等）。
5. **这不是对 LeWM 原论文结论的复现检验**：SADL 的结果来自它自己的设置（共享 BN 投影头、BF16、联合四任务），LeWM 原论文用的是它自己单一的设置。

---

## 6. 作者写的局限

论文 Limitations 与 Future work 段写明：

1. **零空间论证只针对 BN 投影头**；其他归一化的投影头有不同的不变性，未分析。
2. **k_tr 只度量二阶（线性）关联**，不捕捉非线性依赖。
3. **模型规模**：ViT-Tiny 和 ViT-S；在基线本来就健康的小数据集上（CIFAR-10），增益在种子噪声以内。
4. **未来工作**：把传输度推广到非线性、多模态、有时间结构的传输算子；开发能提前预警塌缩的在线诊断。

此外论文承认 Flash 与 BF16 的数值触发是塌缩路径的一部分（附录 D.2–D.3），同时用后端匹配实验说明 SADL 的增益不是后端效应。

---

## 7. 全系列收束：四讲串起来

| 讲 | 回答的问题 | 一句话 |
|---|---|---|
| 1 | JEPA 为什么会塌？ | 预测目标和编码器同时学，最省事的解是输出常数；需要防坍缩项（如 SIGReg）。 |
| 2 | LeWM 怎么做到端到端稳定训练？ | 预测损失 + SIGReg，ViT 编码器接带 BN 的投影头，用 CEM + MPC 规划。 |
| 3 | 部署时能不能不搜索？ | INTACT：把「意图 → 动作」同训练，Direct 一次前向出动作。 |
| 4 | 加了 SIGReg 为什么还会退化？ | BN 投影头把共有分量减掉，正则管不到编码器；SADL 补一项只在供给不足时生效的编码器约束。 |

第 2 讲里那个「为了让 SIGReg 能优化而加的 BN 投影头」，到第 4 讲成了问题的另一半：它让 Z 端的统计量变得好看，也把 H 里的共有分量藏到了梯度够不着的地方。防坍缩正则要真正管用，需要有人去看 H。

---

## 自测问题（面试 / 复习）

1. **LeWM 已经加了 SIGReg，为什么还可能退化？用一句话说清「Z 健康、H 不健康」是怎么发生的。**
   要点：H = c + δ_i，c 是所有样本共有的分量，初始化时占 99.99% 的能量；BN 投影头先减 batch 均值，Z 只看见 δ；端点正则和任务损失的梯度经过投影头雅可比，沿 c 方向恒为零，没人约束 c 的大小，差异 δ 长期只占很小份额。
2. **什么叫「零空间论证」？写出核心不等式并解释。**
   要点：∇_H D = J_Pᵀ ∇_Z D，|<∇_H D, ΔH>| ≤ ||∇_Z D||·||J_P[ΔH]||；ΔH = 1·cᵀ 时 J_P[ΔH] = 0（BN 减均值），所以右端为零，梯度沿共有方向消失；实测雅可比—向量积约 1e-13，梯度能量约 1e-10（端点正则）、1e-9（任务损失），S 占 42–65%。
3. **需求 q 与供给 k 各读自哪里？各自怎么算？S 的形式为什么是单边的？**
   要点：q 读自 Z（停梯度），q = sqrt(q_reg · q_exc)；k 读自 H，k = min{k_exc, k_tr}；S = [log((q+ε)/(k+ε))]_+²，k ≥ q 时为 0，不会把 H 撑过头；梯度只流入 H。消融：常开的扩张项在大权重下过度正则，只有 SADL 在权重跨两个数量级时稳定。
4. **SADL 的「塌缩率 50% → 0%」是在什么设置下得到的？换成 MATH 后端会怎样？**
   要点：LeWM、Flash 编码器后端、SIGReg、四任务联合、BF16、10 个种子，f_H < 0.05 判塌缩；MATH 后端 D-only 十个种子都没塌缩但都「退化」；匹配后端实验显示增益不是后端造成的（INTACT epoch 1：94.9/95.4 对 40.5/45.8）。
5. **SADL 的结果有哪些口径限制，不能说成什么？**
   要点：增益主要在早期（Imagenette +8.91 → +0.44；CIFAR-10 epoch 100 为 +0.03）；D-only 训练到 epoch 10 的 INTACT 可到 91.58；规模是 ViT-Tiny/S、四个仿真任务、四个小图像集；零空间论证只对 BN 投影头；不能写成「解决了 JEPA 的一切坍缩」。
6. **把第 2 讲和第 4 讲连起来：LeWM 为什么要加 BN 投影头？SADL 又发现了它的什么代价？**
   要点：LeWM 原文说 ViT 最后一层 LayerNorm 让防坍缩目标难以优化，所以加带 BN 的投影头；SADL 发现 BN 减均值使共有分量落入雅可比零空间，端点正则与任务损失管不到它，需要直接在 H 上补一项供给约束；修复路径之一是调整编码器最后一层 LayerNorm 的偏置 β。

---

## 参考文献

- Junhan Sun, Yigui Feng, Mingzhe Liu, Haoyan Xu, Lei Ye, Ziqi Han, Hanru Bai, Yanzhao Zhang, Hao Zhao, Guofeng Zhang. *SADL: On the Demand-Supply Geometry of Representation Collapse*. arXiv:2611.21596, 2026（v1）. 官方代码：https://github.com/zju3dv/SADL
- Lucas Maes, Quentin Le Lidec, Damien Scieur, Yann LeCun, Randall Balestriero. *LeWorldModel: Stable End-to-End Joint-Embedding Predictive Architecture from Pixels*. arXiv:2603.19312, 2026.
- Junhan Sun 等. *INTACT: Isomorphic Intent-to-Action Learning for Search-Free World Models*. arXiv:2607.26056, 2026（本系列第 3 讲）.
- 本章引用的 SADL 原论文图片因 arXiv 非独占许可不在本仓库转载，正文用「查看原图」链接指向原文；许可说明见 `figures/SOURCES.md`。
