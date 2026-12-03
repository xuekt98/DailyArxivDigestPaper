# Mine Arxiv Daily Digest - 2026-12-02 (具身智能与世界模型 Axis, 20 papers)

**Generated**: 2026-12-03 10:30 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-11-28,2026-11-29,2026-11-30,2026-12-01 (announced 2026-12-02 01:00 UTC)

**Batch window**: 2026-11-27T19:00:00Z .. 2026-12-01T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: world_embodied (20 papers, base 15, cap 20)

**Directions**: world_model (7), embodied_ai (13)

**Selection**: 20 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 世界模型、学习型模拟器与具身智能，含移动操作、人形控制、触觉反射、VLA 策略与面向具身任务的强化学习

**Wild-card**: 0 篇 —— world_model 99 篇、embodied_ai 331 篇够格候选都远超本轴 20 个席位，本轴已撞到 axis 上限 20，且有 25 篇 rel≥9 因上限落选，没有启用任何补位名额。

本轴 20 篇撞到上限，world_model 7 篇（基准 7）、embodied_ai 13 篇（基准 8）——多出的 5 个名额由 embodied_ai 吸收，因此有 7 篇 world_model 与 18 篇 embodied_ai 的 rel≥9 落选。本轮主线是「先学会问对问题」：Persistence Floors 证明世界模型的评测分数没有地板参照就不可读，DiffNeuSim 则把神经肌肉模拟做成可微的，4096 个并行世界下单卡约 8800 倍实时。

---

## 世界模型与学习型模拟器 · `world_model` (7 papers)

7 篇把世界模型往「可规划、可评估」两头推。评估侧最尖锐：Persistence Floors 量出「把上一帧抄一遍」的地板，38 个模型×环境×读出单元里有 28 个只靠抄帧就能越过 0.5 绝对阈值，PushT 那一栏的四个 LPIPS 基线全部比抄帧更差；论文定义的 lift 对读出归一化不变，两个读出的原始分数能差 1.86 而 lift 只差不到 2×10⁻⁴。建模侧：PAN 2 把概念状态与感知状态分给 LLM 与潜扩散模型，6D-PI 得分 84.5%；Swerve 处理交互式世界模型的飞行中动作响应；GOLeWM 做对象中心的世界模型；Fast Plasticity 用快塑性重标定冻结的世界模型；Temporally Abstract Bisimulation 则在潜动力学里做时间抽象。

### 1. PAN 2: Joint Conceptual and Perceptual Modeling Enables World Simulation and Simulative Reasoning

**arXiv**: [2611.38268](https://arxiv.org/abs/2611.38268) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-simulation, conceptual-perceptual, latent-diffusion, plan-completion, Institute of Foundation Models | **Categories**: cs.AI, cs.CL, cs.CV, cs.LG, cs.RO | **Pages**: 63

**Authors**: PAN Team; Jiuhai Chen; Mingkai Deng; Zeyu Feng; Yi Gu; Matt Gwilliam; Guangyi Liu; Hongyi Xu; Zhiyang Xu; Ben Caffee; Xin Gao; Yingqing Guo

**Affiliation**: Institute of Foundation Models, Mohamed bin Zayed University of Artificial Intelligence

**Abstract**

> Physical intelligence, the understanding of the physical world necessary for acting within it, requires a model grounded in an "Aristotelian" world of observable consequences, rather than only a "Platonic" world of abstract representations. Such a world model must simulate how actions change the world by reasoning about conceptual (e.g., what happens) and perceptual information (e.g., what it looks like) to produce predictions that can be checked against observations, letting an agent reason about the outcomes of its choices before acting. We build PAN 2, an open-source world model for these requirements, by combining a pretrained large language model (LLM), which predicts the next conceptual state as a structured, time-grounded description, with a latent diffusion model (LDM) we pretrain from scratch on large-scale visual data to predict the corresponding perceptual state, within a generative latent prediction (GLP) architecture. We examine six dimensions of physical intelligence (6D-PI) that faithful simulation requires, from physical consistency to viewpoint invariance, and the simulation of multi-step plans, checking every step. PAN 2 scores 84.5% on 6D-PI, exceeding or competitive with leading open-weight and proprietary baselines, and achieves the highest full-plan completion (34.0%, with 75.1% step completion). Full-plan completion follows a compounding curve that predicts rapid growth as per-step reliability improves. Both LLM-based conceptual and LDM-based perceptual reasoning prove essential: without either, full-plan completion drops to 0% and step completion collapses. PAN 2 also simulates conditions absent from its training data, enabling counterfactual reasoning, and supports agents that learn from simulated interaction. These findings point towards general-purpose world simulators that learn faithful, actionable physical reasoning from observed data and interaction.

**Key findings**

- **Finding**: PAN 2 用 Kimi-K3 预测带时间锚的概念状态、29B LDM 预测感知潜变量，6D-PI 得分 84.5%，整段计划完成率 34.0%、单步完成率 75.1%，去掉任一骨干后整段完成率降为 0%。
- **Inference**: 概念与感知两条路径缺一不可，说明保真的世界模拟需要显式分开「发生了什么」与「看起来如何」两类状态，而不是只做像素重建。
- **Recommendation**: 复现时先对齐 LLM 输出与 LDM 训练标注之间的文本状态接口，再按论文的 Stage I 约 700M 条 480p 片段、Stage II 约 93M 条 720p 片段、Stage III 约 3M 条片段逐级加数据，不要直接端到端训。

**Key figures**

*Framework - A world model that couples conceptual and perceptual reasoning. The encoder represents the current observation with a semantic latent, from the vision encoder of a vision-language model, and*

![PAN 2: Joint Conceptual and Perceptual Modeling Enables World Simulation and Simulative Reasoning - framework](res/2611.38268_framework.png)

**Why this ranks #1**: 把预训练 LLM 的概念预测与从零训练的 29B LDM 感知预测接进 GLP 架构，6D-PI 得分 84.5%，多步计划整段完成率 34.0%、单步完成率 75.1%；去掉任一骨干整段完成率即归零，因此排在 world_model 首位。

---

### 2. Persistence Floors: What Copying the Last Frame Already Scores in World-Model Evaluation

**arXiv**: [2611.39709](https://arxiv.org/abs/2611.39709) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, evaluation-protocol, persistence-baseline, variance-explained, skill-score, Cyber@BGU | **Categories**: cs.CV, cs.LG, cs.RO | **Pages**: 18

**Authors**: Michael Surazhsky; Yuval Elovici; Ronen Brafman

**Affiliation**: Cyber@BGU, Ben-Gurion University of the Negev; Department of Computer Science, Ben-Gurion University of the Negev

**Abstract**

> World models are routinely evaluated by how closely their predictions match the future: latent error, variance explained, LPIPS and SSIM of decoded frames. Every such number has a trivial reference that is rarely reported, which is the score obtained by copying the most recent observation forward. We measure this persistence floor on four released world models: DINO-WM, an independent retrain of it, JEPA-WM and LeWM. Each is scored with its own code, on its own validation split, with prediction and floor computed in one pass. The floor is high, and copying alone clears an absolute 0.5 threshold in 28 of 38 (model, environment, read-out) cells. Within a single checkpoint, the choice among three read-outs of the same visual latent moves the floor by 0.55 to 1.37, depending on model and environment. Across three independently trained models on one encoder family, the floors agree to within 0.005 when read per dimension and 0.03 when read per patch, so the floor is fixed by the encoder, the data and the read-out before any predictor is trained. We report lift = (v - floor)/(ceiling - floor), which for variance explained is the mean-square-error skill score against persistence. We prove that lift is invariant to the read-out's normalization and confirm it on public checkpoints: between two read-outs the raw score of an untrained predictor moves by up to 1.86, while its lift moves by less than 2x10^-4. We also place the floor beside published tables. DINO-WM's own LPIPS and SSIM beat copying by a wide margin, while all four PushT LPIPS baselines in the same table score worse than copying the previous frame.

**Key findings**

- **Finding**: 在 DINO-WM、独立重训的 DINO-WM、JEPA-WM 与 LeWM 上，纯复制上一帧在 38 个（模型，环境，读出）格子里有 28 格越过 0.5 阈值，同一 checkpoint 内换三种读出方式地板移动 0.55 到 1.37。
- **Inference**: 不报告持久性地板时，latent error、方差解释、LPIPS 与 SSIM 这类绝对分数无法区分「学到了动力学」和「什么都没学」。
- **Recommendation**: 评测世界模型时同时报 lift=(v−floor)/(ceiling−floor)，并按维度读出、给出 95% 区间；论文实测未训练预测器的原始分数在两种读出下最多相差 1.86，而 lift 差异小于 2e−4。

**Key figures**

*Framework - The same predictions, read two ways. (a) Raw R2 per-patch (circles) and per-dim (triangles) for every predictor cell; the dashed line is an absolute 0.5 threshold. On the untrained DINO-WM r*

![Persistence Floors: What Copying the Last Frame Already Scores in World-Model Evaluation - framework](res/2611.39709_framework.png)

**Why this ranks #2**: 指出四个已发布世界模型的评测缺少「直接复制上一帧」这一平凡基线：38 个（模型，环境，读出）格子中有 28 格纯复制即越过 0.5 阈值，同一 checkpoint 换读出方式持久性地板就移动 0.55–1.37，故列入 world_model 作为评测方法学条目。

---

### 3. Temporally Abstract Bisimulation in Learned World Models

**arXiv**: [2611.38427](https://arxiv.org/abs/2611.38427) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, bisimulation, skill-abstraction, variational-world-model, offline-planning, Computer Science | **Categories**: cs.LG, cs.RO | **Pages**: 26

**Authors**: William Huang; Benjamin Freed; Howie Choset

**Affiliation**: Department of Computer Science, Yale University; Robotics Institute, Carnegie Mellon University

**Abstract**

> Agents capable of building temporally abstract representations of their environment through skills have been shown to perform better when planning over extended time horizons. Similarly, agents that filter high-dimensional observations into control-relevant state abstractions can plan more efficiently by discarding distracting information. Existing methods have largely explored both forms of abstraction in isolation. We discover that there exists a synergistic relationship between the two: when an agent plans over skills, a more aggressive state abstraction is possible because the skills can absorb lower-level control details so the planner's state does not need to encode them. We formalize this relationship with a temporally abstract bisimulation (TAB), a bisimulation on the skill-induced semi-MDP. Under this framework, we prove that temporal abstraction and state abstraction are synergistic, where composing skills can reduce the information required in the abstract state. Furthermore, we introduce a variational objective whose optima induce a TAB while jointly learning abstract states, skills, and a temporally and state-abstracted world model. On offline navigation benchmarks from D4RL, we show that the information the planner's abstract state must carry decreases as skill length is increased because low-level body state details are discarded. On OGBench navigation and manipulation benchmarks, our method plans directly over the learned abstract states and skills using sparse rewards without a value function or a graph. It achieves the second-best average rank against six model-free baselines and outperforms the graph-free planner of a recent model-based method in all environments.

**Key findings**

- **Finding**: 论文证明技能复合保持时间抽象双模拟（定理 3），且复合后的抽象允许更粗（推论 4），D4RL 导航上规划器抽象状态必须携带的信息随技能长度增加而下降。
- **Inference**: 技能吸收低层控制细节后，状态抽象不必再编码车道、速度等身体状态，两种抽象是协同关系而非各自独立。
- **Recommendation**: 做长时序离线任务时先扫技能长度 H 再调状态维度；本文在 OGBench 导航与操作基准上以稀疏奖励、无价值函数无图直接规划，达到六个 model-free 基线中的次优平均排名。

**Key figures**

*Framework - Graphical model of the temporally and state-abstracted world model. Latent variables (unshaded) are the abstract boundary states ˜sk and skills zk. Observed variables (shaded) are the segmen*

![Temporally Abstract Bisimulation in Learned World Models - framework](res/2611.38427_framework.png)

*Result - Intuition behind why temporal abstractions can admit a coarser state abstraction. On the left, the primitive bisimulation must keep states in each cluster distinct because their one-step tra*

![Temporally Abstract Bisimulation in Learned World Models - result](res/2611.38427_result.png)

**Why this ranks #3**: 提出定义在技能诱导半 MDP 上的时间抽象双模拟，配套变分目标联合学技能、抽象状态与世界模型；在 D4RL 导航上显示技能越长规划器所需信息越少，并在 OGBench 上以稀疏奖励、不用价值函数与图直接规划，因此归入 world_model。

---

### 4. Fast Plasticity Recalibrates a Frozen World Model

**arXiv**: [2611.39073](https://arxiv.org/abs/2611.39073) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, online-recalibration, frozen-world-model, mpc-control, predictive-coding, KAIST AI | **Categories**: cs.LG | **Pages**: 9

**Authors**: Sunwoo Hong; Chan Park; Ali Pesaranghader

**Affiliation**: KAIST AI; Sungkyunkwan University; LG Electronics; Toronto AI Lab

**Abstract**

> When a load is added to the arm or a muscle tires, the cerebellar adaptive-filter account explains motor recalibration through sensory prediction errors that adjust a readout over a stable representation. We bring this computation to a pretrained world-model controller whose body has changed. We call this Fast Plasticity: a small fast state recalibrates the frozen latent world model online. It is written once per real transition by a local prediction-error rule and read by every imagined transition in model predictive control. Nothing is backpropagated at test time and no pretrained weight changes. The central finding is how little state this requires. A latent bias of 512 coefficients recovers substantial control alongside a 64-fold larger state-action-keyed matrix. With one fixed update shared across tasks and evaluated on 20 held-out seeds, the bias raises Walker Walk return from 705 to 861 when actuation is 40% weaker, Cheetah Run from 350 to 446 when it is 30% weaker, and Hopper Hop from 243 to 296 after a 30% increase in torso mass, where it improves on all 20 seeds. On identical transitions, earlier writes lower latent prediction error by 4-19%, and fixed-candidate interventions show that the correction changes which plan the controller selects. Swimming marks the boundary of the method: there, large corrections improve prediction and lower return. Fast plasticity gives a pretrained internal model a direct path from recent sensory error to the next decision.

**Key findings**

- **Finding**: 512 系数潜偏置比 512×64 共 32768 系数的状态-动作键控矩阵小 64 倍，Walker Walk 回报 705→861（驱动力弱 40%）、Cheetah Run 350→446（弱 30%）、Hopper Hop 243→296（躯干质量增 30%），Hopper 的 20 个种子全部变好。
- **Inference**: 体态突变后的重标定不需要改动预训练权重，一个极小的快状态就足以把感觉预测误差接回 MPC 的下一步决策。
- **Recommendation**: 部署前先按真实动作做标定，弱驱动场景优先用偏置式快塑性；同时注意边界条件——游泳任务上大幅修正会改善预测却拉低回报。

**Key figures**

*Framework - Fast plasticity in a frozen world-model controller. A: A fast state adds a correction ∆to every imagined latent transition within an MPC planning call. After the real transition, the latent*

![Fast Plasticity Recalibrates a Frozen World Model - framework](res/2611.39073_framework.png)

*Result - A small shared correction restores control. A: Mean return on 20 held-out seeds as a percentage of nominal return for the three largest recoveries. Numbers above bars are raw returns. B: Fas*

![Fast Plasticity Recalibrates a Frozen World Model - result](res/2611.39073_result.png)

**Why this ranks #4**: 把 512 维潜偏置按 delta rule 写入冻结的 TD-MPC2，在 20 个留出种子上把 Walker Walk 由 705 提到 861、Cheetah Run 由 350 提到 446、Hopper Hop 由 243 提到 296，且不反传不改权重，是 world_model 中少见的在线适配型世界模型改造。

---

### 5. Swerve, Don't Wait: In-Flight Action Response for Interactive World Models

**arXiv**: [2611.40351](https://arxiv.org/abs/2611.40351) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, interactive-video-world-model, in-flight-action, training-free, latency, Beijing Jiaotong University | **Categories**: cs.AI, cs.CV | **Pages**: 19

**Authors**: Moxu Duan; Mengfei Gu; Jingwen Fu; Yuwang Wang

**Affiliation**: Beijing Jiaotong University; Zhongguancun Academy; Tsinghua University

**Abstract**

> Interactive video world models generate video chunk by chunk, causing a critical latency bottleneck: actions arriving mid-generation (in-flight actions) are delayed until the next chunk. Existing training-free updates fail to effectively alter the current chunk's trajectory, while trained correctors lack generalization across different backbones and novel actions. We uncover denoising inertia as the root cause of this failure: in few-step samplers, the first denoising step largely dictates the action trajectory (persistence), while later steps read little of the action (resistance) and mainly add refinement that is largely shared across actions. Guided by this insight, we propose Swerve, a training-free, plug-and-play denoising-state editor for interactive video world models. Swerve rewrites the first step under the new action, partially retains the reusable refinement from completed steps, and reallocates the remaining steps to preserve the original computational budget. A frame mask further enables precise sub-chunk control, seamlessly handling short key presses and multiple rapid actions within a single chunk. Extensive experiments across diverse mainstream backbones demonstrate its broad applicability: Swerve responds $2.61\times$ and $1.87\times$ earlier than the default waiting strategy on minWM and HY-WorldPlay, respectively, achieving near-perfect fidelity to full regeneration (LPIPS of 0.040 and 0.025) with uncompromised visual quality ($-0.03\%$ VBench score). Furthermore, Swerve is orthogonal to existing training-free accelerators, further boosting HY-WorldPlay's response speedup from $1.87\times$ to $2.70\times$.

**Key findings**

- **Finding**: Swerve 在 minWM 与 HY-WorldPlay 上分别比默认等待策略早 2.61 倍与 1.87 倍响应，与完整重生成的 LPIPS 为 0.040 和 0.025，VBench 仅下降 0.03%，与已有免训练加速器叠加后 HY-WorldPlay 加速比从 1.87 倍升到 2.70 倍。
- **Inference**: 首步决定轨迹、后续步只提供与动作无关的共享精修，所以改写首步即可让模型转向新动作而不必整块重生成。
- **Recommendation**: 接交互式视频世界模型时把「首步重写加部分精修补回加帧级掩码」当默认配置，并用重新分配的剩余步数保持原有算力预算。

**Key figures**

*Framework - Swerve responds to in-flight actions within the current chunk. Left. After a mid-chunk key press, condition swapping (Swap) keeps the old action (✗) while Swerve follows the new one (✓). Top*

![Swerve, Don't Wait: In-Flight Action Response for Interactive World Models - framework](res/2611.40351_framework.png)

*Result - Denoising inertia. The action read-in of a step is the prediction shift from switching the action at that step alone. (a) Resistance. Read-in of each step relative to the first, for one even*

![Swerve, Don't Wait: In-Flight Action Response for Interactive World Models - result](res/2611.40351_result.png)

**Why this ranks #5**: 定位少步采样器的去噪惯性为首步决定轨迹、后续步几乎不读动作，据此重写首步并保留可复用精修，使交互式视频世界模型在 minWM 与 HY-WorldPlay 上分别提前 2.61 倍与 1.87 倍响应，LPIPS 仅 0.040 与 0.025，属 world_model 里的交互响应代表作。

---

### 6. GOLeWM: Learning Object-Centric World Models with Joint Global and Slot Prediction

**arXiv**: [2611.41536](https://arxiv.org/abs/2611.41536) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, object-centric, latent-prediction, slot-attention, visual-goal-planning, AREA Science Park | **Categories**: cs.CV, cs.LG | **Pages**: 16

**Authors**: Adriano Donninelli; Emanuele Panizon

**Affiliation**: AREA Science Park

**Abstract**

> Joint-Embedding predictive architectures (JEPAs) provide an efficient framework for learning world models by predicting how latent representations change in response to actions. In many such models, the learned representation summarizes the scene, leaving individual entities and interactions implicit. Object-centric encoders make individual objects explicit, but often rely on image or feature reconstruction during training. In this work, we introduce GOLeWM (Global and Object-centric LeWorldModel), a framework that jointly learns object-centric representations and their action-conditioned dynamics from pixels without reconstruction or pretraining. GOLeWM trains a shared object-centric encoder with two predictive branches. The global branch aggregates object representations into a scene embedding and predicts how it changes, with SIGReg discouraging collapse. The object-level branch predicts how entities evolve, allowing planning directly in object space. We benchmark GOLeWM on four visual-control environments, achieving a mean success rate of 92.9%, exceeding the averages for LeWorldModel (79.8%), Sub-JEPA (86.1%), and DINO-WM (84.8%).

**Key findings**

- **Finding**: GOLeWM 在四个视觉控制环境上平均成功率 92.9%，对比 LeWorldModel 79.8%、Sub-JEPA 86.1%、DINO-WM 84.8%；模型由像素端到端训练，不需要物体标注、预训练或重建监督。
- **Inference**: 塌缩可以用 SIGReg 约束全局嵌入而非靠重建来抑制，实体级槽位因此同时承担了可读性与规划所需的状态表示。
- **Recommendation**: 做视觉目标规划时优先尝试「全局预测加槽位级 rollout」的双分支结构；论文消融显示去掉全局预测会明显拉低 PushT 的规划成功率。

**Key figures**

*Framework - Overview of the proposed architecture. The visual encoder produces object slots for the global-level and slot-level prediction*

![GOLeWM: Learning Object-Centric World Models with Joint Global and Slot Prediction - framework](res/2611.41536_framework.png)

*Result - Example observations (top) and combined slot attention overlays (bottom) for GOLeWM.*

![GOLeWM: Learning Object-Centric World Models with Joint Global and Slot Prediction - result](res/2611.41536_result.png)

**Why this ranks #6**: 在共享 Slot Attention 编码器上并联全局与槽位级动作条件预测，用 SIGReg 抑制塌缩、无需重建或预训练即可从像素学出实体级动力学，四个视觉控制环境平均成功率 92.9%，高于 LeWorldModel 79.8%、Sub-JEPA 86.1% 与 DINO-WM 84.8%。

---

### 7. Reciprocal World Models: Mutual Refinement of Planning and Imagination

**arXiv**: [2611.41827](https://arxiv.org/abs/2611.41827) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, masked-discrete-diffusion, reciprocal-decoding, action-observation-consistency, planning, University of Washington | **Categories**: cs.AI, cs.CV | **Pages**: 36

**Authors**: Yifei Dong; Fengyi Wu; Yetong Sha; Lingdong Kong; Wei Chow; Qi Dai; Jiachen Li; Karen Leung; Zhi-Qi Cheng

**Affiliation**: University of Washington; Microsoft Research; Georgia Institute of Technology

**Abstract**

> World models support decision-making by predicting the consequences of actions. In sequential action-then-observation generation, however, the action remains fixed as its imagined outcome unfolds, preventing emerging visual evidence from revising that decision. To address this, we introduce the Reciprocal World Model (RecWM), which enables planning and imagination to refine each other within a rollout step. RecWM jointly generates reasoning, actions, and observations through masked discrete diffusion. To support reciprocal refinement, two-stage training first develops action-conditioned observation prediction and action inference from visual context, then learns joint generation. At inference, Reciprocal Decoding (RecD) brings these capabilities together to reassess committed actions and visual tokens under modified masks, selectively re-masking unsupported predictions for regeneration. Experiments on instruction-guided world modeling across grid-based gaming and egocentric navigation show improvements in planning, visual prediction, action-observation consistency, and reasoning grounding. Adding reciprocal checks to joint decoding raises average planning success from 70.9% to 79.1% and reduces final-frame DreamSim from 0.155 to 0.130. A paired step-level analysis further shows that triggered revisions yield a net improvement in action-observation consistency.

**Key findings**

- **Finding**: 在网格游戏与第一人称导航的指令引导世界建模上，加入 reciprocal 检查后平均规划成功率从 70.9% 升到 79.1%，末帧 DreamSim 从 0.155 降到 0.130。
- **Inference**: 已生成的动作在后续视觉证据下仍可被重新评估，说明动作与观测的联合生成比单向「先动作后观测」更贴近策略与世界的真实耦合。
- **Recommendation**: 实现联合世界模型时先把「动作条件观测预测」与「由视觉反推动作」分开训练再联合训练，并在解码时对缺乏证据支撑的 token 重新加掩码重生成。

**Key figures**

*Framework - Comparison of world model paradigms. (a) A separate planner selects actions, and a world model predicts their outcomes (Bar et al., 2025). (b) A unified model alternates between action predic*

![Reciprocal World Models: Mutual Refinement of Planning and Imagination - framework](res/2611.41827_framework.png)

*Result - Rollout and Reciprocal Decoding in RecWM. Top: instruction-guided world modeling in egocentric-grid gam- ing. Given initial observations and a language instruction, RecWM generates actions an*

![Reciprocal World Models: Mutual Refinement of Planning and Imagination - result](res/2611.41827_result.png)

**Why this ranks #7**: 用掩码离散扩散把推理、动作与观测放进同一生成过程，两阶段训练后再以 Reciprocal Decoding 在 rollout 内重估已提交动作与视觉 token，平均规划成功率由 70.9% 升到 79.1%、末帧 DreamSim 由 0.155 降到 0.130，是 world_model 中少见的规划与想象互校方向。

---

## 具身智能与机器人学习 · `embodied_ai` (13 papers)

13 篇覆盖数据、仿真、策略与部署四层。仿真与训练：DiffNeuSim 给出 356 块 Hill 型肌肉的可微神经肌肉模拟器，4096 个并行世界下单张 RTX 4090 约 8800 倍实时、带梯度 3800 倍，泛化模仿 14.2 分钟达 93.5% 成功率，相对无模型 RL 基准估计有 1300 倍加速。部署与适配：在线残差模仿不把基座动作喂给残差头就避开因果混淆，让大规模预训练动作模型不必逐站点重训。本体与人形：SageVLA-D0 用 10Hz 规划加 40Hz 交互专家的双系统做灵巧操作，ATLAS 从人类视频抽取全身智能，HoloMotion-1.5 用 0.4B MoE 跟踪一万多小时人形运动。自验证与采集：RoboVerify 做智能体机器人的自验证框架，AIRoA MoMa 做车队级移动操作数据采集。

### 8. Deploying Embodied Model with Online Residual Imitation

**arXiv**: [2611.40852](https://arxiv.org/abs/2611.40852) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, online-adaptation, residual-policy, deployment, human-takeover, Z-Lab | **Categories**: cs.RO | **Pages**: 12

**Authors**: Qi Guo; Entong Dong; Wenshuo Gou; Tong Yang; Jie Tang

**Affiliation**: Z-Lab, Z.AI; Department of Computer Science and Technology, Tsinghua University

**Abstract**

> This paper proposes a new paradigm for online residual imitation learning that aims to reduce the burden of deployment-side adaptation, thereby enabling the deployment of larger-scale pretrained action models for which per-site retraining is impractical. This contrasts with the conventional pipeline which separates training, deployment, and retraining into distinct stages. The main difficulty to achieving residual imitation learning has been recognised as the causal confusion problem: A residual module often degenerates into an independent behaviour clone that cancels the base model. It is shown in this paper that the solution is pretty simple: Do not feed the base model's action to the residual head. The advantages it takes are significant: no access to the base model's internals, no reward function design, and no separate retraining phase, with improvements taking effect within hours whilst the operator continues correcting. This paradigm applies to all kinds of action models, including vision-language-action (VLA) models, world action models (WAMs), and non-fine-tunable black-box foundation models with embodied capabilities. Simulated experiments on selected LIBERO-Plus and BEHAVIOR-1K tasks show that all three classes of action models benefit from the proposed paradigm, with success rates rising by 19 to 36 percentage points, and GPT-6 Astra reaching 99.6\% on LIBERO-Plus with prompt engineering alone. A real-world socket-insertion task further validates the paradigm, raising the success rate of $π_{0.5}$ from 10.0\% to 53.3\% with two hours of human data, outperforming HG-DAgger and HIL-SERL. Moreover, the paradigm has been applied to public real-world embodied challenges, the LeHome folding challenge and the EBiM manipulation challenge, winning first place in both.

**Key findings**

- **Finding**: 在 LIBERO-Plus 与 BEHAVIOR-1K 选定任务上，VLA 模型、世界动作模型与不可微调黑盒模型的成功率都提升 19 到 36 个百分点，GPT-6 Astra 仅靠提示工程就在 LIBERO-Plus 达到 99.6%；真实插座插入任务中基线 π0.5 用 5 小时遥操作数据，残差方案只用 2 小时人工接管就把成功率从 10.0% 提到 53.3%，优于同样用这 2 小时的 HG-DAgger 与 HIL-SERL。
- **Inference**: 只要不把基座动作喂给残差头，残差就不会退化成抵消基座的独立行为克隆，在线适配因此不需要奖励函数设计与单独的再训练阶段。
- **Recommendation**: 现场部署大规模动作模型时优先做在线残差接管，把改动生效控制在数小时内，并严格切断残差头对基座动作的输入。

**Key figures**

*Result - Demonstration of the notations used in this paper.*

![Deploying Embodied Model with Online Residual Imitation - result](res/2611.40852_result.png)

**Why this ranks #8**: 提出在线残差模仿范式，关键是残差头不读基座动作以避开因果混淆，在 LIBERO-Plus 与 BEHAVIOR-1K 上让三类动作模型成功率提升 19–36 个百分点，真实插接任务用两小时人工数据把 π0.5 由 10.0% 提到 53.3%，在 embodied_ai 中工程价值突出。

---

### 9. DiffNeuSim: A Differentiable Neuromechanical Simulator for Full-Body Musculoskeletal Motion

**arXiv**: [2611.41579](https://arxiv.org/abs/2611.41579) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, differentiable-simulation, musculoskeletal, gpu-parallel, imitation-learning, Mechanical and Industrial Engineering | **Categories**: cs.GR, cs.RO, q-bio.QM | **Pages**: 25

**Authors**: Hyoungseo Son; Seungmoon Song

**Affiliation**: Department of Mechanical and Industrial Engineering, Northeastern University

**Abstract**

> Neuromechanical simulation can advance research in human biomechanics and motor control, but detailed models remain computationally expensive. We present DiffNeuSim, a GPU-accelerated differentiable simulator of full-body musculoskeletal dynamics with 356 Hill-type muscles, elastic tendons, skeletal dynamics and ground contact. Across 4,096 parallel worlds, one RTX 4090 runs simulations at approximately 8,800 times real time in aggregate, or 3,800 times with gradients. We used a common gradient-based policy learning algorithm and neural network architecture across all muscle-driven tasks. Imitation policies learned diverse recorded motions from scratch within minutes, and generalist imitation achieved 93.5% success in 14.2 min, surpassing a model-free reinforcement learning benchmark with an estimated 1,300-fold training speedup while matching its tracking accuracy. Walking and running emerged within about 18-30 min without prescribed gait patterns or engineered control structures, enabling an LLM-assisted search of 42 reward settings within half a day. Predictive locomotion reproduced human-like walking kinematics, kinetics and muscle activations, a U-shaped walking cost-of-transport curve, and near-human optimal walking and energetic crossover speeds. Comparisons with rigid-tendon models highlighted the importance of modelling tendon elasticity for predicting walking gait, sprinting speed and jumping height. DiffNeuSim provides an open-source framework for investigating the biomechanical and neural mechanisms of human movement.

**Key findings**

- **Finding**: 单张 RTX 4090 上 4096 个并行世界合计约 8800 倍实时、带梯度时约 3800 倍；通用模仿策略在 14.2 分钟内达到 93.5% 成功率，相对 model-free 强化学习基准估计有 1300 倍训练加速且跟踪精度相当。
- **Inference**: 把 Hill 型肌肉、弹性肌腱、骨骼动力学与地面接触一并放进可微管线后，策略学习可以像训练普通网络一样直接对生物力学模型反传。
- **Recommendation**: 做肌肉驱动任务时先在 DiffNeuSim 上复现步态与成本搬运曲线再上真机；纯强化学习基线要 18 到 30 分钟才涌现走路与跑步，耗时与本文方法不可直接比。

**Key figures**

*Framework - DiffNeuSim overview. a, Full-body musculoskeletal model with Hill-type muscles and elastic tendons, showing representative muscle force–length and force–velocity relationships and the foot–g*

![DiffNeuSim: A Differentiable Neuromechanical Simulator for Full-Body Musculoskeletal Motion - framework](res/2611.41579_framework.png)

**Why this ranks #9**: 面向人体生物力学的 GPU 可微全身肌肉骨骼仿真器，356 条 Hill 型肌肉配弹性肌腱，单卡 RTX 4090 上 4096 个并行世界合计约 8800 倍实时、带梯度约 3800 倍，是 embodied_ai 里少见的高保真物理仿真基座。

---

### 10. Perceptive whole-body loco-manipulation in the wild

**arXiv**: [2612.00607](https://arxiv.org/abs/2612.00607) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, whole-body-control, rough-terrain, end-effector-twist, perception, ETH Zurich | **Categories**: cs.RO | **Pages**: 17

**Authors**: Aravind Elanjimattathil Vijayan; Emilio Palma; Andrei Cramariuc; Christian Gehring; Marco Hutter

**Affiliation**: ETH Zurich; ANYbotics AG

**Abstract**

> Legged manipulators have the promise to excel in unstructured environments, yet existing systems remain confined to flat ground, stationary tasks, or suffer from low precision. We present a perceptive whole-body policy that unifies the capabilities of the best existing rough-terrain locomotion policies with precise task-space end-effector twist tracking. Precision is achieved through a combination of the following techniques: expressing manipulation references in a terrain-adaptive control frame, training with constant-twist trajectories via screw linear interpolation, and compensating for base motion in end-effector twist commands. By abstracting terrain traversal and dynamic coordination into a unified control interface, we expand the horizon of future task-level planners and foundation models to execute manipulation tasks anywhere in the wild. Our approach is validated through the execution of multiple high-level skills on rough terrain, from writing cursive text while climbing outdoor stairs with a mean error of 4.9 cm, throwing objects from rough ground at end-effector speeds of up to 7.7 ms$^{-1}$, and to reaching timed targets on wet stairs with a median error of 3.4 cm. Under teleoperation, the same controller opened a high-torque industrial valve and pushed a 30 kg package, demonstrating high-force capability and an understanding of environmental interactions. All the while, we maintain an average end-effector precision of 1.58 cm and 0.91$^\circ$ on hardware. We show that our method applies equally well to quadruped robots with an arm and humanoid robots, and thus serves as a basis for moving these platforms to rough-terrain manipulation tasks.

**Key findings**

- **Finding**: 野外楼梯上边爬边写草书平均误差 4.9 cm，粗糙地面抛物末端速度最高 7.7 m/s，湿滑楼梯定向命中中位误差 3.4 cm，真机平均末端精度 1.58 cm 与 0.91 度，还能推开 30 kg 包裹。
- **Inference**: 把操控参考表达在随地形自适应的控制系并对基座运动做补偿后，粗糙地形行走与精密操控可以共用同一套控制接口。
- **Recommendation**: 做腿式操作平台时按论文三件套落地——地形自适应控制系、恒定 twist 的螺旋插值、末端命令的基座补偿，并在四足带臂与人形两类平台上分别验证。

**Key figures**

*Framework - Whole-body loco-manipulation in the wild. (B) The controller was deployed during numerous outdoor experiments on the ALMA-D robot, demonstrating robust rough terrain locomotion over rubble, pa*

![Perceptive whole-body loco-manipulation in the wild - framework](res/2612.00607_framework.png)

**Why this ranks #10**: 把崎岖地形移动与任务空间末端 twist 跟踪统一进一套全身策略，靠地形自适应控制系、螺旋插值定常 twist 轨迹与基座运动补偿，楼梯上写草书平均误差 4.9 cm、抛物速度达 7.7 m/s，真机平均末端精度 1.58 cm 与 0.91°，是 embodied_ai 中少见的野外机动操控代表作。

---

### 11. SageVLA-D0: A Dual-System Framework for High-Frequency Interaction-Aware Dexterous Manipulation

**arXiv**: [2612.02556](https://arxiv.org/abs/2612.02556) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, dual-system, high-frequency-control, pose-wrench, dexterous-manipulation, Shanghai Artificial Intelligence | **Categories**: cs.CV, cs.RO | **Pages**: 28

**Authors**: Yangkun Zhu; Yifan Zhu; Chengyu Lin; Jiaqi Quan; Zilong Xie; Wensi Huang; Yang Li; Minghao Liu; Jinda Du; Xingyu Ji; Yao Mu; Tutian Tang

**Affiliation**: Shanghai Artificial Intelligence Laboratory; Physical Intelligence Team, Shanghai AI Laboratory

**Abstract**

> Generalist vision-language-action(VLA) policies can generate task-level plans, but dexterous manipulation requires adapting ongoing actions to changing contact conditions while preserving task intent. We present SageVLA-D0, an asynchronous dual-system framework that, to our knowledge, is the first VLA framework to couple a generalist task-level planner with a dedicated high-frequency interaction expert pretrained on paired end-effector pose-wrench data. We adopt a two-stage pretraining paradigm: System 1 learns coordinated arm-hand planning from human and robot trajectories with vision-language data, followed by pose-wrench pretraining of System 0 with System 1 frozen. System 0 learns to predict future end-effector poses from pose-wrench histories, with future wrench prediction as auxiliary supervision. Hybrid guidance, combining cached vision-language context and System 1's predicted arm trajectory, is shared across pretraining and deployment. At deployment, System 1 plans at 10Hz, while System 0 refines arm motion at 40Hz using fresh physical feedback without repeated VLM inference. We further develop a reusable agentic skill that enables GPT to profile VLA inference, optimize code, and validate numerical equivalence and GPU latency. On an NVIDIA RTX 5090, it achieves 4.29x and 5.6x single-module inference speedups for System 1 and System 0. In simulation, standalone System 1 achieves 66.18% on DexJoCo, leading evaluated policies without tactile input, 53.79% on the 19-task DexVerse benchmark, leading compared methods, and 33.6% stable success on Bench2Dex. Across 6 real-world contact-rich dexterous manipulation tasks, the complete SageVLA-D0 system achieves 85.7% mean success, exceeding System 1 alone by 40.0%, $π_{0.5}$ by 32.38%, and ForceVLA by 52.38%.

**Key findings**

- **Finding**: 部署时 System 1 以 10 Hz 规划、System 0 以 40 Hz 依据位姿与腕部力矩细化臂轨迹且不重复调用 VLM；6 个真机接触丰富灵巧操作任务平均成功率 85.7%，比 System 1 单独高 40.0 个百分点、比 π0.5 高 32.38 个百分点、比 ForceVLA 高 52.38 个百分点。
- **Inference**: 接触条件变化需要高频反馈而语义决策可以低频，异步双系统分工既保住任务意图又跟得上接触状态。
- **Recommendation**: 做接触丰富的灵巧操作时按两阶段预训练：先冻结 System 1 再做位姿-力矩预训练；开发侧可让 GPT 画像算子与校验数值等价，RTX 5090 上单模块加速 4.29 倍与 5.6 倍。

**Key figures**

*Framework - Overview of SageVLA-D0. Top: vision–language, manipulation, and force–torque train- ing data. Center: System 1 plans coordinated arm–hand actions at 10 Hz, and System 0 refines the arm traje*

![SageVLA-D0: A Dual-System Framework for High-Frequency Interaction-Aware Dexterous Manipulation - framework](res/2612.02556_framework.png)

*Result - Dual-policy architecture. System 1 plans arm and hand actions. System 0 refines the arm plan using cached vision–language context and recent pose and wrist-wrench measurements. Bottom: the 9*

![SageVLA-D0: A Dual-System Framework for High-Frequency Interaction-Aware Dexterous Manipulation - result](res/2612.02556_result.png)

**Why this ranks #11**: 首个把通用任务级规划器与高频交互专家异步耦合的 VLA 框架：System 1 以 10 Hz 出计划、System 0 用位姿-腕力历史以 40 Hz 修臂，6 个真机接触丰富任务平均成功率 85.7%，比单用 System 1 高 40.0 个百分点，属 embodied_ai 的 VLA 主线工作。

---

### 12. ATLAS: Agentic Harness for Whole-Body Intelligence from Human Video

**arXiv**: [2611.39194](https://arxiv.org/abs/2611.39194) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, human-video-transfer, affordance-alignment, online-model-based-rl, humanoid, UC Berkeley | **Categories**: cs.AI, cs.LG, cs.RO | **Pages**: 23

**Authors**: Junli Ren; Kaixiang Yao; Junfeng Long; Tao Huang; Huayi Wang; Yuxiao Chen; Wenhao Ding; Yan Wang; Wenjie Luo; Boris Ivanovic; Ping Luo; Masayoshi Tomizuka

**Affiliation**: UC Berkeley; Autonomous System & Physical AI Research Group, NVIDIA; The University of Hong Kong; Stanford University

**Abstract**

> Scaling humanoid whole-body intelligence is often pursued through large-scale training of vision-language-action (VLA) or world action models (WAMs). We present ATLAS (Agentic Test-time Learning and Adaptation System), an agentic harness that edits human motion for humanoid loco-manipulation from one human video demonstration and one prompt. The harness splits the motion into navigation and interaction phases as specified by a pretrained agent, plans the navigation, and aligns each interaction phase with the target object by its affordance and perceived geometry; a frozen whole-body tracker then follows the edited reference. During execution, online model-based RL mitigates the tracking gap between the edited reference and the robot's motion, while a slow system lets the agent refine the harness's grounding of each scene from robot observations. To the best of our knowledge, ATLAS is the first agentic whole-body intelligence system to achieve this without task-specific robot demonstrations, VLA or WAM training, or task-specific simulation training. We demonstrate ATLAS on a real humanoid performing coordinated whole-body loco-manipulation, including tasks that combine stair traversal with object manipulation, using only onboard sensing. A force loop that estimates the contact force from the arm's joints also extends the harness to force-controlled contact. In both simulation and real-world experiments, ATLAS acquires skills from one human video demonstration and one prompt per task and transfers them across objects and scenes. On real-robot floor picks of three objects, online correction raises success from 25% to 63%. On three whole-body pick tasks of the SIMPLE benchmark, a single human video serves all three tasks, and ATLAS succeeds in 29, 28 and 30 of 30 episodes with onboard sensing, competitive with VLA, WAM and imitation policies fine-tuned on 100 robot demonstrations per task.

**Key findings**

- **Finding**: 真机对三个物体做地面拾取时，在线修正把成功率从 25% 提到 63%；SIMPLE 的三个全身拾取任务上单条人类视频即可复用，ATLAS 分别成功 29、28 和 30 次（共 30 次），与每任务 100 条机器人演示微调的 VLA、WAM 与模仿策略相当。
- **Inference**: 把「编辑人类动作」放在规划与跟踪之间，再用在线模型式 RL 补上跟踪差距，可以绕开任务专训数据与 VLA、WAM 训练。
- **Recommendation**: 迁移人类技能时先做动作分段与可供性对齐，再交给全身跟踪器执行；执行期务必保留在线修正，否则地面拾取成功率会回落一半左右。

**Key figures**

*Framework - ATLAS in the real world. From one human video demonstration, with no robot demonstrations, the robot goes down an outdoor staircase and comes back up with the chip bag its prompt names. Its*

![ATLAS: Agentic Harness for Whole-Body Intelligence from Human Video - framework](res/2611.39194_framework.png)

*Result - One human video demonstration transfers to new objects and scenes. A person picks a cup off the floor. On real hardware, the same motion drives the robot to grasp a mango, a paper ball and a*

![ATLAS: Agentic Harness for Whole-Body Intelligence from Human Video - result](res/2611.39194_result.png)

**Why this ranks #12**: 用一段人类视频加一句提示驱动人形完成全身移动-操作：预训练智能体把动作拆成导航与交互段并按可供性与几何对齐目标物体，冻结的全身跟踪器跟随，执行期用在线模型式 RL 补偿跟踪误差，真机地面拾取成功率由 25% 提到 63%，在 embodied_ai 中路线独特。

---

### 13. Unlocking Hidden Skills of Generalist Robot Policies by Steering Them in the Right Direction

**arXiv**: [2611.39249](https://arxiv.org/abs/2611.39249) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, test-time-steering, flow-matching, no-weight-update, vla-policy, University of California | **Categories**: cs.RO | **Pages**: 31

**Authors**: Ahmet Berke Gokmen; Atakan Topcu; Fiona Ryan; Yutong Bai; Sergey Levine; Trevor Darrell

**Affiliation**: University of California, Berkeley

**Abstract**

> Generalist robot policies learn manipulation skills across many scenes, but can repeatedly produce the wrong motion when a task requires reaching a different object or destination. Often the policy can produce the needed motion but does not choose it. Steering adjusts a policy toward a desired outcome at test time, interactively or autonomously, but earlier methods act on the initial noise of the policy's sampler and struggle to change the action distribution sufficiently. We show that a correct action that is unlikely in the policy's distribution is reached from the noise only by a rare sample, while a small push at every denoising step reaches it directly. We introduce Contrastive Direction Steering (CDS), an unsupervised method that learns reusable steering directions in the flow matching space from existing training data, without labels or weight updates. Each direction is an offset to the policy's action representations that changes its predictions consistently across scenes. At inference, a target position from a person or a vision-language model determines which directions are applied. Across vision-language-action policies and world action models, CDS achieves 3.7 to 7.8 times the base-policy success rate on held-out LIBERO tasks, improves task success by 25% relative on RoboLab-120, and raises the score on a real Franka arm from 32% to 79%.

**Key findings**

- **Finding**: 在留出的 LIBERO 任务上，CDS 于视觉-语言-动作策略与世界动作模型上取得基座策略成功率的 3.7 到 7.8 倍，在 RoboLab-120 上相对提升 25%，真机 Franka 臂得分从 32% 提高到 79%。
- **Inference**: 方向只是在动作表示上做偏移、不更新任何权重，因此可以在测试时按人点选或视觉语言模型给出的目标位置即时切换动作，而无需重训。
- **Recommendation**: 遇到「策略会做但选错对象或目的地」时优先在每个去噪步加学好的方向，而不是去改采样初始噪声；方向可从已有训练数据无监督学出并反复复用。

**Key figures**

*Framework - Steering a frozen policy toward the right motion. Top left: the policy takes the wrong object; with a target from a click, VLM, or direction keys, the motion is steered toward it. Right: noi*

![Unlocking Hidden Skills of Generalist Robot Policies by Steering Them in the Right Direction - framework](res/2611.39249_framework.png)

*Result - Steering corrects object selection and placement. Base policy (top) and grad steering (bottom): two rollouts in simulation and three on the real robot, with the target from a click, a VLM or*

![Unlocking Hidden Skills of Generalist Robot Policies by Steering Them in the Right Direction - result](res/2611.39249_result.png)

**Why this ranks #13**: 指出动作在策略分布中概率极低时只能靠稀有采样命中，而在每个去噪步加一个小推力即可直达；由此提出无监督、无需改权重的对比方向引导，在 LIBERO 保留任务上把基座成功率放大 3.7–7.8 倍，真机 Franka 得分由 32% 升到 79%，是 embodied_ai 中少见的测试时干预路线。

---

### 14. STRING: A Schema-Thinking Robot Agent That Learns from Embodied Experience in a Multiphysics World

**arXiv**: [2611.39251](https://arxiv.org/abs/2611.39251) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, multiphysics-simulation, schema-abstraction, sim-to-real, schema-agent, [unverified] | **Categories**: cs.AI, cs.RO | **Pages**: 25

**Authors**: Zhi Cao; Zesen Zhao; Zixuan Lu; Yining Hong; Peihao Li; Yin Yang; Zhuoqing Mao; Chenfanfu Jiang; Li Fei-Fei; Jiajun Wu; Huang Huang

**Affiliation**: [unverified]

**Abstract**

> Dexterous robots usually learn deformable, contact-rich tasks from teleoperated demonstrations, and the resulting policy works only where the data reached. Robot agents built on large language models need no such data, but they accumulate skills that overfit to the task they were found on. We argue that an agent is all you need for dexterous manipulation if it learns as people do, by abstracting physical schemas from embodied experience instead of collecting skills. We present STRING, a system in which a schema-based robot agent gains this experience in STRING World, a multiphysics engine we built from scratch. STRING World gives each class of material its own solver, from elastic solids and thin shells to fracturing, granular and liquid matter, strings with audio, and air, and simulates them together with the robot in one scene, covering more kinds of matter than simulators such as MuJoCo and Isaac Sim. It returns the physical quantities it computes, such as contact reactions and solver state, to the agent as observables. From one human demonstration, the agent rehearses the task in STRING World and abstracts physical schemas, whose roles, relations, phases and force ranges are predicates over the observables. The schemas and their subgoals carry from simulation to reality, where the robot reproduces the task from a real-time 3D reconstruction of the scene, with no teleoperation data or policy network. On a bimanual dexterous robot, STRING reaches 50.0% average success over ten tasks, from knotting a rope to flying a paper plane with a hair dryer, against 2.5% for the best general-purpose agent given the same demonstration and STRING World. On the four hardest tasks it reaches 43.8%, against 27.5% for the best fine-tuned policy.

**Key findings**

- **Finding**: 在双臂灵巧机器人上，STRING 在十个任务（从打绳结到用吹风机放纸飞机）平均成功率 50.0%，相同演示与相同引擎下最强通用智能体只有 2.5%；四个最难任务上 STRING 为 43.8%，最强微调策略为 27.5%。
- **Inference**: 把角色的作用、关系、阶段与力范围写成对可观测量（接触反力、求解器状态）的谓词，schema 才能跨仿真迁移到真机而不需要策略网络与遥操作数据。
- **Recommendation**: 做接触丰富的柔性物操作时先补齐可观测的多物理求解器，再用单次演示抽象 schema；真机侧只需实时三维重建即可复现任务。

**Key figures**

*Framework - An agent is all you need for dexterous manipulation. STRING is a schema-based agent and the simulator it rehearses in, STRING World (blue). (1) The agent watches one human demonstration of k*

![STRING: A Schema-Thinking Robot Agent That Learns from Embodied Experience in a Multiphysics World - framework](res/2611.39251_framework.png)

*Result - Shell–air coupling and water in STRING World. Top, snapshots of a paper plane in the jet of a hair dryer overlaid in one image, with the air visualized by red and white dye, solved by ADMM o*

![STRING: A Schema-Thinking Robot Agent That Learns from Embodied Experience in a Multiphysics World - result](res/2611.39251_result.png)

**Why this ranks #14**: 自建多物理引擎 STRING World，弹性体、薄壳、破碎、颗粒、液体、带声字符串与空气各有求解器，让智能体从一段人类演示抽象物理 schema 再迁移到真机；双臂灵巧机器人十个任务平均成功率 50.0%，对照最强通用智能体仅 2.5%，仿真与智能体双线贡献都强。

---

### 15. Parameter-Efficient Multi-Task Reinforcement Learning for Vision-Language-Action Models

**arXiv**: [2611.39685](https://arxiv.org/abs/2611.39685) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, parameter-efficient-rl, adapter-design, step-size-control, vla-post-training, Tsinghua University | **Categories**: cs.LG, cs.RO | **Pages**: 14

**Authors**: Xueyang Guo; Yihan Zhou; Jiayu Qu; Hongrui Zhu; Mingcong Li; Xu Yang; Jiale Chen; Yilin Mo

**Affiliation**: Tsinghua University; Dexteleop; Beijing Institute of Technology; Zhejiang University; The Chinese University of Hong Kong

**Abstract**

> Reinforcement learning (RL) post-training improves vision-language-action (VLA) models from environment feedback, yet updating the entire multimodal model is costly. Freezing the backbone and training compact adapters reduces this overhead, but how adapter design governs VLA post-training remains poorly understood. We study parameter-efficient multi-task RL post-training for VLA models under matched experimental conditions. Apparent performance gaps across adapter parameterizations stem primarily from the per-update policy step size they induce rather than from adapter capacity: a fixed learning rate produces markedly different policy steps across structures, and this mapping drifts upward during training. Mechanistic analysis shows that sampling noise dominates single-step gradients, so parameterization mainly sets how a learning rate maps to a policy step, whereas across steps only a small shared signal accumulates, enabling a compact adapter aligned with the principal input directions of the pretrained weights to reach comparable success. Building on this diagnosis, we present PE-RL, which pairs online closed-loop step-size regulation toward a plateau target with zero-residual principal-direction initialization of a single low-rank adapter. Across distinct VLA architectures, RL algorithms, and multi-task manipulation benchmarks, PE-RL matches full-parameter RL while updating less than 0.5% of the parameters.

**Key findings**

- **Finding**: 在 MetaWorld MT50 上，为达到目标策略步长 δ*=0.0028，SVD-Zero 适配器所需学习率相对全参数 RL 的跨度达 65 倍；PE-RL 更新少于 0.5% 的参数即在多种 VLA 架构与多任务操作基准上追平全参数 RL。
- **Inference**: 单步梯度里采样噪声占主导，参数化主要决定学习率如何映射成策略步长，跨步真正累积的只是一小部分共享信号。
- **Recommendation**: 多任务 RL 微调 VLA 时用零残差主方向初始化的低秩适配器，并在线把实际 KL 步长稳定在平台目标上，避免为每种适配器结构重调超参。

**Key figures**

*Framework - Overview of PE-RL. (a) Joint multi-task on-policy RL freezes the SFT backbone θ0 and updates only compact adapter parameters ϕ across tasks T ∼ν. (b) At each adapted projection W0, SVD-Zero*

![Parameter-Efficient Multi-Task Reinforcement Learning for Vision-Language-Action Models - framework](res/2611.39685_framework.png)

*Result - Shared step-size scale and open-loop sensitivity drift on MetaWorld MT50. (a) Applied learning rate η needed to induce δ∗= 0.0028 under SVD-Zero adapters, spanning 65× relative to Full RL. (*

![Parameter-Efficient Multi-Task Reinforcement Learning for Vision-Language-Action Models - result](res/2611.39685_result.png)

**Why this ranks #15**: 诊断出适配器之间的表现差距主要来自学习率到策略步长的映射而非容量本身（达到同一目标步长所需学习率相差 65 倍），据此用零残差主方向初始化加在线闭环步长调节，在更新少于 0.5% 参数的前提下追平全参数 RL，是 embodied_ai 中方法论价值高的一篇。

---

### 16. Why Stop at Software? Recursive Self-Improvement Reaches Robot Hardware

**arXiv**: [2611.39816](https://arxiv.org/abs/2611.39816) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, recursive-self-improvement, hardware-design, benchmark, gripper-modification, Physical Intelligence Lab | **Categories**: cs.AI, cs.RO | **Pages**: 9

**Authors**: Yida Yang; Ao Zhou; Wei He; Guang Chen

**Affiliation**: Physical Intelligence Lab, Tongji University; Shanghai Innovation Institute; Robotscale AI

**Abstract**

> Agentic robots can improve their control programs and manipulation skills through experience, yet the hardware through which they act and sense typically remains fixed. We introduce HardwareRSI, to our knowledge the first framework for recursive self-improvement (RSI) of robot hardware in which a closed-loop manipulation agent can redesign its own hardware, including its mechanisms and sensors. The agent identifies limitations of its current hardware from execution feedback and uses observations from each modified design to guide the next hardware change. We further develop HardwareRSI-Bench to evaluate RSI of robot hardware across eight classes of simulated manipulation tasks drawn from real jobs. Within a budget of 30 attempts per task, the agent completes 33 of 36 tasks. It completes 3 with its original hardware and 30 after redesign, with multiple hardware changes on 21 of those 30 tasks. To test whether one hardware design can serve a family of related tasks, we evaluate four families of three tasks each. In three of these families, the agent solves all three tasks with the same design. A single design also completes a four-stage assembly task spanning multiple classes. The agent keeps improving after its first success: more efficient designs and practice cut the control steps a task takes by a median of 22%. On a physical robot, the agent uses feedback from a failed box lift to design gripper sleeves and successfully lifts the box with them.

**Key findings**

- **Finding**: HardwareRSI-Bench 含来自真实作业的八个类别共 36 个仿真操作任务，30 次尝试预算内智能体完成 33 个，其中 3 个靠原始硬件、30 个靠重新设计、21 个用到多次硬件改动；四个三任务族中有三族用同一设计全通，另有一个设计完成跨类别的四阶段装配，真机上根据失败的抬箱动作设计出夹爪套件后成功抬起箱子。
- **Inference**: 硬件层面的自改进需要把「执行失败」翻译成具体的机构改动，闭环里的观测反馈比单纯重训控制程序更能解锁新任务。
- **Recommendation**: 评估硬件自改进时按每任务尝试次数计预算而非训练步数，真机验证可从失败动作直接推导出夹爪套件这类小而关键的机械改动。

**Why this ranks #16**: 让闭环操作智能体同时改造自己的机械结构与传感器配置，并用每次改造后的观测指导下一次改动；在八个真实作业类别共 36 个仿真任务、每任务 30 次尝试的预算内完成 33 个，其中 30 个靠重新设计的硬件，真机还据失败抬箱反馈做出夹爪套件。

---

### 17. HoloMotion-1.5: Training a 0.4B MoE Transformer for Humanoid Motion Tracking on 10,000+ Hours of Data within 100 GPU-Hours

**arXiv**: [2611.39976](https://arxiv.org/abs/2611.39976) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, moe-transformer, humanoid-tracking, staged-training, compute-efficient, Horizon Robotics | **Categories**: cs.RO | **Pages**: 18

**Authors**: Yucheng Wang; Min Du; Liu Liu; Zhizhong Su

**Affiliation**: Horizon Robotics

**Abstract**

> HoloMotion-1 demonstrated zero-shot humanoid tracking with a 0.4B-parameter sparse MoE Transformer trained on over 2,000 hours of motion. Training required about 9,200 GPU-hours, limiting adaptation to new applications. To make large-scale tracker training more accessible, HoloMotion-1.5 introduces a three-stage framework that separates shared control, residual specialization, and global routing. Groups learn residual specialists in parallel on the same frozen generalist and evaluate only their own experts during imagined rollouts. We fix expert weights and fit a global router and gate that read only the reference. Compact streaming supports roughly five times as much motion data, over 10,000 hours. Training from prepared references is budgeted at 83 active GPU-hours, less than 1% of the previous GPU time. The tracker sets new bests on all three benchmark tracks. It achieves 90.36% success on held-out HumanTracker, highest among compared policies without global pose inputs. Full-motion XY-aligned errors on MotionChallenge are 25.88 mm on LAFAN1 and 17.66 mm on BONES-SEED, 53% and 36% below prior published bests.

**Key findings**

- **Finding**: 三阶段训练把动作用量从上一版的 2000 多小时扩到 10000 小时以上，训练预算 83 个 GPU 小时、不到此前 9200 GPU 小时的 1%；留出 HumanTracker 成功率 90.36%，MotionChallenge 全程 XY 对齐误差 LAFAN1 为 25.88 mm、BONES-SEED 为 17.66 mm，比此前最佳分别低 53% 与 36%。
- **Inference**: 共享通用策略先冻结、再并行学残差专精、最后只训一个只读参考动作的全局路由与门控，可以让同一批专家服务不同场景而不互相覆盖。
- **Recommendation**: 训练大规模动作跟踪器时按三阶段切分算力，并让每个专家在想象 rollout 中只评估自己的分支，避免专家之间的相互干扰。

**Key figures**

*Result - Trainable and frozen modules during rollout-based training. The shared generalist is frozen after Stage 1. Residual specialists learn in Stage 2 and stay frozen as the global router and gate*

![HoloMotion-1.5: Training a 0.4B MoE Transformer for Humanoid Motion Tracking on 10,000+ Hours of Data within 100 GPU-Hours - result](res/2611.39976_result.png)

**Why this ranks #17**: 0.4B 稀疏 MoE Transformer 人形动作跟踪器用共享控制、残差专精、全局路由三阶段把动作用量扩到 10000 小时以上而训练只花 83 个 GPU 小时，不足上一版 9200 GPU 小时的 1%；留出 HumanTracker 成功率 90.36%，在 embodied_ai 的训练成本维度上极具说服力。

---

### 18. AIRoA MoMa: A Fleet-Scale Platform for Mobile-Manipulation Data Collection, Conversion, and VLA Pre-Training

**arXiv**: [2611.40310](https://arxiv.org/abs/2611.40310) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, fleet-data, teleoperation, dataset-release, vla-pretraining, AI Robot Association (AIRoA) | **Categories**: cs.LG, cs.RO | **Pages**: 13

**Authors**: Ryosuke Takanami; Petr Khrapchenkov; Jumpei Arima; Takuya Okubo; Genki Sano; Akinobu Mizutani; Tomohiro Motoda; Kensuke Chiyoma; Masafumi Takahashi; Akihito Goto; Yueh-Hua Wu; Hakaru Tamukoh

**Affiliation**: AI Robot Association (AIRoA); The University of Tokyo; Toyota Motor Corporation; Telexistence, Inc.; National Institute of Advanced Industrial Science and Technology (AIST)

**Abstract**

> Robot policies are often pre-trained on diverse real-world demonstrations and then fine-tuned for individual tasks. For mobile manipulation tasks such as shelf restocking, demonstrations must capture both base motion and object handling. Collecting such data across sites requires consistent procedures, yet a finished dataset reveals little about how demonstrations were recorded, checked, and selected for training. We present the AIRoA MoMa (Mobile Manipulation) platform, which we used to collect over 80,000 hours of teleoperation data with 56 Toyota Human Support Robots across eight sites. We record the order and outcome of each step so users can select individual steps while retaining their task context. We release rebake, which converts ROS recordings into LeRobot episodes, and AIRoA MoMa 5k, a dataset of 5,025 hours of successful steps. We continually pre-trained the $π_{0.5}$ vision-language-action model on 15,952 hours of internal data and release the checkpoint and training code. Fine-tuned policies succeeded in 60 of 70 real-robot trials (85.7%) across 14 steps from five tasks, each tested from its designated initial state.

**Key findings**

- **Finding**: 平台用 56 台丰田 HSR 在八个站点采集超过 80000 小时遥操作数据，发布 rebake 转换工具与 5025 小时成功步数据集 AIRoA MoMa 5k，并用 15952 小时内部数据持续预训练 π0.5 后开源检查点与训练代码；微调策略在五个任务的 14 步流程中真机 70 次试验成功 60 次即 85.7%。
- **Inference**: 逐步记录顺序与成败让数据集能按步挑选并保留任务上下文，这是把车队级原始遥操作变成可训练资产的关键一步。
- **Recommendation**: 做移动操作预训练时保留逐步成败标注并开源转换工具；直接使用其开源的持续预训练检查点作为基线可省掉大部分数据工程。

**Key figures**

*Framework - The AIRoA MoMa platform links fleet collection to real-robot evaluation. Red panels highlight the 5k dataset, conversion software, and policy checkpoint and code. The policy was trained on*

![AIRoA MoMa: A Fleet-Scale Platform for Mobile-Manipulation Data Collection, Conversion, and VLA Pre-Training - framework](res/2611.40310_framework.png)

*Result - The THSR leader (left) and the HSR follower (right). The leader’s joints map one-to-one onto HSR’s arm joints, lift axis, and base rotation; HSR carries an RGBD head camera, an RGB hand cam*

![AIRoA MoMa: A Fleet-Scale Platform for Mobile-Manipulation Data Collection, Conversion, and VLA Pre-Training - result](res/2611.40310_result.png)

**Why this ranks #18**: 用 56 台丰田 HSR 在八个站点采集超过 80000 小时遥操作数据并逐步记录成败，发布转换工具 rebake 与 5025 小时成功步数据集，再用 15952 小时内部数据持续预训练 π0.5 并开源检查点，真机 70 次试验成功 60 次，是 embodied_ai 的数据基建型贡献。

---

### 19. EZCAM: Data, Benchmark, and Policy for Embodied Photography

**arXiv**: [2611.40699](https://arxiv.org/abs/2611.40699) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, embodied-photography, flow-matching, viewpoint-search, aesthetic-scoring, Shanghai Artificial Intelligence | **Categories**: cs.AI, cs.CV | **Pages**: 40

**Authors**: Guanzhou Lan; Xukun Qin; Pingrui Zhang; Yuqi Yang; Zhigang Wang; Bin Zhao

**Affiliation**: Shanghai Artificial Intelligence Laboratory; Northwest Polytechnical University; Ocean University of China; Fudan University; China Unidata Logistics Information Co., Ltd.

**Abstract**

> Photography represents one of the largest consumer markets worldwide. However, capturing compelling photographs has long relied on human judgment to actively adjust 3D viewpoints and framing, giving rise to professional photographers. We introduce Embodied Photography, which delegates this decision-making processtoAI:anagentobservesego-centricRGBviewsandexecutescontinuous6-DoFactionsin3Dspacetoseek stronger compositions. Lacking interactive testbeds and aligned trajectory data, prior work relies on 2D edits, open-loop generation, or per-scene search rather than generalizable 3D policies. We build EZCAM: (1) Data: Automated curation and graph search across Internet videos, game engines, and 3D Gaussian Splatting (3DGS) yield 443,811 score-ascending records (347,111 Internet clips, 61,000 game, and 35,700 3DGS trajectories) pairing RGB streams with 6-DoF motions. (2) Benchmark: A 49-scene 3DGS interactive benchmark enables free 6-DoF capture under continuous-path 3D collision checking and unified step budgets. (3) Policy and Insights: We train EZCAM-Policy, a flow-matching Diffusion Transformer with an aesthetic-pretrained encoder and score conditioning that predicts 32-step 6-DoF action chunks for closed-loop control with dynamic onboard top-K shutter selection. Its design reflects two insights: (i) intermediate transitions have locally non-monotonic aesthetics, making long-horizon chunk prediction essential; and (ii) aesthetic pretraining and score features supply compositional priors absent in navigation backbones. EZCAM-Policy outperforms baselines across unseen aesthetic scorers on our benchmark, wins 93.8% of 1,590 blinded human preferences (N= 106) over per-scene best baselines, and transfers zero-shot to live game engines and a DJI Matrice 30T drone with NVIDIA Orin NX.

**Key findings**

- **Finding**: 数据侧聚合 443811 条分数升序记录（347111 条互联网片段、61000 条游戏轨迹、35700 条 3DGS 轨迹），基准含 49 个可交互 3DGS 场景；策略在 1590 组盲评（N=106）中以 93.8% 胜过逐场景最优基线。
- **Inference**: 中间过渡的美学分数局部非单调，长时程必须用动作块一次预测并闭环执行，单帧打分无法指导运镜。
- **Recommendation**: 复现时先做多源分数升序轨迹的图搜索与配准，再训流匹配 DiT；部署侧配合在线 top-K 快门选择，并保留连续路径碰撞检查与统一步数预算。

**Key figures**

*Framework - Overview of EZCAM. Embodied photography delegates active 6-DoF viewpoint search in 3D space to a closed-loop visual policy: (a) multi-source score-ascending trajectory curation across Intern*

![EZCAM: Data, Benchmark, and Policy for Embodied Photography - framework](res/2611.40699_framework.png)

*Result - Multi-source data construction, 3D trajectory structure, and validation. (a) Automated pipelines across game engines, 3DGS, and Internet videos score views via s1(I) and align ascending came*

![EZCAM: Data, Benchmark, and Policy for Embodied Photography - result](res/2611.40699_result.png)

**Why this ranks #19**: 把摄影构图交给具身智能体：跨互联网视频、游戏引擎与 3D 高斯泼溅造出 443811 条分数升序轨迹，训练带美学预训练编码器与分数条件的流匹配 DiT 预测 32 步 6-DoF 动作块，在 1590 组盲评中以 93.8% 胜出，是 embodied_ai 中少见的非机器人载体任务。

---

### 20. RoboVerify: A Self-Verification Framework for Agentic Robotics

**arXiv**: [2611.40769](https://arxiv.org/abs/2611.40769) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, self-verification, failure-recovery, tool-use, cost-efficiency, Stanford University | **Categories**: cs.RO | **Pages**: 33

**Authors**: Yize Liu; Jacky Kwok; Yining Hong; Luis Pabon; Jadelynn Dao; Zhi Cao; Chongkai Gao; Yejin Choi; Azalia Mirhoseini; Leonidas Guibas; Marco Pavone

**Affiliation**: Stanford University; NVIDIA

**Abstract**

> Large language model (LLM) agents are a promising way to control robots, but frontier agents are costly. A hierarchical design eases this: a vision-language-action (VLA) policy (System 1) executes most manipulation steps, and a tool-using agent (System 2) takes over only when it fails. This cuts agent calls and latency, but each call stays costly: reliable frontier agents are expensive, while cheaper models fail far more often. We find that this gap is mostly one of reliability, not capability: a cheaper model can often produce the right recovery action, but a single sample is unstable. We introduce RoboVerify, a model-agnostic, training-free self-verification framework that samples several candidate actions per decision and lets the same model verify them and choose one. At its core is grounded self-verification: the verifier judges candidates against code-computed geometric evidence pooled across samples, not their explanations. To evaluate failure-time takeover, we build TakeOver-520, a benchmark of 520 real pi0.5 failures in three simulation suites (RoboDojo, RoboCasa, PolaRiS). On TakeOver-520, RoboVerify closes 83% of the gap in recovery success between DeepSeek-V4.1-Flash and the frontier agent GPT-6 Astra, at 7.4-10.3x lower cost. It also transfers to complete tasks: on a real robot, it raises success from 20.8% to 75.0%, close to the frontier agent. These results suggest that, on some tasks, cheaper models can replace frontier models in robot control at much lower cost.

**Key findings**

- **Finding**: TakeOver-520 收集三个仿真套件（RoboDojo、RoboCasa、PolaRiS）中的 520 个真实 π0.5 失败案例，RoboVerify 以 7.4 到 10.3 倍更低的成本弥合 DeepSeek-V4.1-Flash 与前沿智能体 GPT-6 Astra 之间 83% 的恢复成功率差距；真机上把完整任务成功率从 20.8% 提到 75.0%，接近前沿智能体水平。
- **Inference**: 便宜模型与前沿模型的差距更多在可靠性而非能力，多采样加接地验证就能把单次不稳定的正确动作捞出来，验证依据应是跨样本汇聚的代码计算几何证据而非模型自述。
- **Recommendation**: 机器人控制里做分层接管时，让便宜模型也走多候选采样加代码几何验证的流程，而不是直接升级到更贵的模型；纯文本自我解释不能作为验证依据。

**Key figures**

*Framework - A self-verification framework for LLM agents that control robots. Left: a VLA policy executes a task; after it drops the shoe beside the box, an agent takes over and puts the shoe into the b*

![RoboVerify: A Self-Verification Framework for Agentic Robotics - framework](res/2611.40769_framework.png)

*Result - Failure-time recovery agent. At each round the agent observes the scene, calls perception and geometry tools, and proposes an action. The verified action is executed for several control step*

![RoboVerify: A Self-Verification Framework for Agentic Robotics - result](res/2611.40769_result.png)

**Why this ranks #20**: 面向失败接管提出免训练自验证框架：每次决策采样多个候选动作，由同一模型依据代码算出的几何证据而非自述挑一个；在 520 个 π0.5 真实失败的基准上以低 7.4–10.3 倍的成本弥合 DeepSeek 与前沿智能体 83% 的差距，真机成功率由 20.8% 升到 75.0%，工程收益明确。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- world_embodied axis final count: 20
- Wild-cards in this axis: 0
- Figure assets: 2026-12-02/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-02_world_embodied_entry.md`.
