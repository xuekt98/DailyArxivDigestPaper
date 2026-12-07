# Mine Arxiv Daily Digest - 2026-12-07 (具身智能与世界模型 Axis, 20 papers)

**Generated**: 2026-12-07 23:00 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-12-04 (announced 2026-12-07 01:00 UTC)

**Batch window**: 2026-12-03T19:00:00Z .. 2026-12-04T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: world_embodied (20 papers, base 15, cap 20)

**Directions**: world_model (12), embodied_ai (8)

**Selection**: 20 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 世界模型、学习型模拟器与具身智能，含移动操作、人形控制、触觉反射、VLA 策略与面向具身任务的强化学习

**Wild-card**: 0 篇 —— world_model 115 篇、embodied_ai 389 篇够格候选都远超本轴 20 个席位，本轴已撞到 axis 上限 20，且有 20 篇 rel≥9 因上限落选，没有启用任何补位名额。

本轴 20 篇撞到 axis 上限 20，结构是 world_model 12 篇（基准 7）、embodied_ai 8 篇（基准 8）。world_model 超基准 5 个名额，正好等于本轴 axis_surplus = 5。本轴主线是「把想象算省、把判断做实」：SpecWAM 训练不到 1 GPU 小时、ExAbs-JEPA 成功率从 77.5% 升到 90.0%。

---

## 世界模型与学习型模拟器 · `world_model` (12 papers)

12 篇的主线是「把想象算省、把判断做实」。效率：SpecWAM 让轻量 draft 与冻结 teacher 共同产出每个动作块，只训 3.3M LoRA 参数、训练不到 1 GPU 小时，RoboTwin 2.0 上比投机解码高 18.84%；Frozen Eyes 把冻结视觉特征压成 192 维状态做潜空间规划，Push-T 成功率 90.0% 超 DINO-WM 16.5 分。可靠性：ExAbs-JEPA 让层级世界模型学「执行可达」的时间抽象，八个基准任务成功率从 77.5% 升到 90.0%；WMPSF 用生成式世界模型的想象充当安全滤波器的运行时模拟器，模拟中碰撞减少约 56%。长时程：PokéWorld 是首个研究数小时游戏逻辑的视频世界模型，partner 召回从 31% 提到 91%。评测：WBench-Long 覆盖 120 环境 840 段 1 分钟到 1 小时的会话，最强模型超 10 分钟后回访成功率只剩 19.39%。

### 1. Beyond Single Goal Images: Learning Goal Metrics for LeWorldModel Planning

**arXiv**: [2612.01869](https://arxiv.org/abs/2612.01869) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, goal-conditioned-planning, latent-mpc, goal-metric-learning, world-model, success-rate-analysis, Computer Science | **Categories**: cs.AI, cs.RO | **Pages**: 14

**Authors**: Marc Höftmann; Jan Robine; Stefan Harmeling

**Affiliation**: Department of Computer Science, Technical University of Dortmund; Lamarr Institute for Machine Learning and Artificial Intelligence

**Abstract**

> A single goal image shows both task-relevant information and incidental visual details, although many visually different outcomes may solve the same task. We extend LeWorldModel (LeWM) to plan toward sets of successful outcomes by separating predictive representations from goal-specific cost evaluation. We freeze the encoder and action-conditioned latent dynamics and learn a goal projector, used as either a linear map or a nonlinear network. The distance between a projected latent vector and the mean of projected goal examples defines the planning cost. Training combines compactness of successful examples with distribution regularization, temporal ordering along goal-reaching trajectories, and preferences for demonstrated action sequences over corrupted alternatives. The resulting cost integrates naturally into the existing latent model-predictive-control procedure without modifying the world model. Across three world-model seeds, the nonlinear projector achieves mean success rates of $90.8\%$, $100.0\%$, and $52.3\%$ on Push-T, Two-Rooms, and OGBench-Cube, respectively. It surpasses both single-goal-image LeWorldModel planning and latent 1-nearest-neighbor goal-set planning, improving over the latter by $15.2$, $26.7$, and $10.0$ percentage points under the same evaluation protocol. These results support learning task-specific planning costs while preserving a shared predictive representation.

**Key findings**

- **Finding**: 非线性 projector 的成功率为 90.8%、100.0%、52.3%，线性 projector 为 81.0%、72.7%、47.0%，未训练 projector 只有 32.5%、22.0%、24.0%，而原始单目标图像 LeWM 为 50.8%、53.3%、33.7%。
- **Inference**: 视觉上不同但同样成功的终态被投影到同一均值附近，说明任务等价性应当写在代价函数里而不是预测表示里——共享的潜动力学可以完全不动，只换一个可插拔的目标度量。
- **Recommendation**: 按它的四目标配方训 projector：MSE 紧凑性加分布正则、沿到达轨迹的时序排序、对演示动作序列优于被破坏替代序列的偏好；四个目标联合训练后直接把代价塞回原有 latent MPC，无需改动世界模型。

**Key figures**

*Framework - Many Images can Satisfy a Goal. In Push-T, agent position varies after the T-object is aligned. In Two-Room, the agent may occupy different locations in the left room. In OGBench-Cube, objec*

![Beyond Single Goal Images: Learning Goal Metrics for LeWorldModel Planning - framework](res/2612.01869_framework.png)

*Result - Training Objectives. We train the goal projector with four objectives. MSE brings goal representations toward their mean 1 N*

![Beyond Single Goal Images: Learning Goal Metrics for LeWorldModel Planning - result](res/2612.01869_result.png)

**Why this ranks #1**: 它把「一张目标图代表一个目标」这个假设拆掉：冻结 LeWorldModel 的编码器与动作条件潜动力学，只额外训练一个 goal projector，用投影潜向量到投影目标均值的距离充当 MPC 代价；三个世界模型种子上非线性 projector 在 Push-T、Two-Rooms、OGBench-Cube 的平均成功率为 90.8%、100.0%、52.3%，比潜空间 1-最近邻目标集规划高 15.2、26.7、10.0 个百分点。

---

### 2. EventWorld: Forecasting Future Geometry from Events Alone

**arXiv**: [2612.03691](https://arxiv.org/abs/2612.03691) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, event-camera, geometry-world-model, depth-forecasting, structure-motion-decoupling, low-light-transfer, Wuhan University of Technology | **Categories**: cs.CV, cs.RO | **Pages**: 20

**Authors**: Junhao Yan; Dachun Kai; Xiaoyan Sun

**Affiliation**: Wuhan University of Technology; Nanyang Technological University; University of Science and Technology of China

**Abstract**

> Recent geometry world models accurately forecast future geometry from RGB videos. However, forecasting depends on scene motion, which RGB frames capture poorly under fast motion and extreme illumination. Event cameras instead respond directly to motion with microsecond temporal resolution and high dynamic range. In this paper, we propose EventWorld, a novel framework that exploits this property to forecast future geometry from events alone. Our key insight is that forecasting geometry requires scene structure and motion rather than appearance, and events alone carry both because they also occur at scene edges. Specifically, EventWorld extracts structure and motion features from events with pretrained encoders. Structure and motion are entangled in events, so EventWorld lets the structure guide how the motion is used. It then predicts future geometry at a queried horizon in a single forward pass. Its training needs no depth or pose labels because events are continuous in time and provide targets at any future horizon. Extensive experiments show that EventWorld reduces the average depth error by 19.1% over the best RGB-based method. When transferred to real low-light scenes without fine-tuning, it reduces this error by 50.4% over an RGB-based geometry world model. Code: https://github.com/yan391/EventWorld.

**Key findings**

- **Finding**: EventWorld 把平均 AbsRel 比最好的 RGB 方法降低 19.1%，δ1 基本持平（90.13% 对 90.17%）；在 800 ms 长时域降幅达 24.8%，且从 200 ms 到 800 ms 的 AbsRel 只增加 0.0350，而 DriveLaW 增加 0.0719。
- **Inference**: 事件流直接响应运动、微秒级时间分辨率且高动态范围，天然同时携带场景结构与运动，因此几何预测任务上事件可以替代 RGB；训练也不需要深度或位姿标签，因为事件在时间上连续，任意未来时刻都能取到目标。
- **Recommendation**: 搭这类几何世界模型可复用它的配置：输入用 3 个 50 ms 的历史事件包，预测时域从 100 ms 到 800 ms、步长 50 ms，分辨率 252×504、单张 A100 训练，消融显示直接多步预测比逐步 rollout 更稳（200 ms 处 AbsRel 低 22.0%）。

**Key figures**

*Framework - Forecasting future geometry from events alone. (a) A forecast of the scene geometry at horizon h helps an autonomous vehicle plan and avoid obstacles. (b) Forecasting becomes hard under fast*

![EventWorld: Forecasting Future Geometry from Events Alone - framework](res/2612.03691_framework.png)

*Result - Overview of EventWorld. Two frozen encoders extract geometric states H (structure) and temporal features E (motion) from past events, and the geometry-guided fusion combines them into e H. T*

![EventWorld: Forecasting Future Geometry from Events Alone - result](res/2612.03691_result.png)

**Why this ranks #2**: 它证明几何世界模型不一定要看 RGB：两个冻结编码器分别从事件流里抽结构与运动特征，由结构引导运动的使用，单次前向预测任意时域的未来几何，平均深度误差比最好的 RGB 方法低 19.1%，转到真实低光照场景不做微调仍低 50.4%，且完全不需要深度或位姿标签。

---

### 3. Crashtral: A Foundation Model for Full-Vehicle Crash Simulation

**arXiv**: [2612.04257](https://arxiv.org/abs/2612.04257) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, crash-simulation, finite-element-surrogate, multi-scale-transformer, foundation-model, mesh-pretraining, [unverified] | **Categories**: cs.LG, physics.comp-ph | **Pages**: 62

**Authors**: Benjamin Holzschuh; Cristiana Diaconu; Yann Dreze; Louis Serrano; Maria Marchenko; Bernhard Stadlbauer; Quercus Hernández; Nathan Simpson; Léo Cotteleer; Colin Bonatti; Iván Cuevas Salazar; Aaron Abentheuer

**Affiliation**: [unverified]

**Abstract**

> Explicit finite-element analysis is the main tool for assessing crash safety in vehicle development. Simulations reduce the need for physical crash tests, but they remain expensive. A single full-vehicle run takes hours or days on hundreds to thousands of CPU cores, and tens of thousands of virtual crash tests are needed before a new vehicle reaches production. AI models that approximate the solver output in seconds rather than hours would enable engineers to accelerate this development cycle by orders of magnitude. We introduce \emph{Crashtral}, the first foundation model for frontal full-vehicle crash simulation. It generalizes across vehicles and across their variations in shape, materials, and part thicknesses. As with large language models, this generalization is unlocked by data and scale. We train on the largest crash dataset to date, with 55k simulations (40k for pretraining), and find that generalization emerges as the model grows: with enough capacity, a single Crashtral model outperforms per-vehicle specialists at equal compute. Crashtral is based on the \emph{Armadillo} architecture, a novel multi-scale transformer using geodesic patches, which advances the accuracy--compute Pareto frontier beyond previous state-of-the-art architectures. In industrial settings, AI models are limited by data. Each new vehicle or mesh resolution requires new simulations to train on. On meshes ten times finer than in pretraining, close to industrial fidelity, fine-tuning Crashtral reaches 3\% relative error with $18\times$ fewer simulations than training from scratch. The more vehicle designs Crashtral is pretrained on, the more data-efficient fine-tuning becomes, opening a scalable path toward crash simulation models for industrial use.

**Key findings**

- **Finding**: 预训练语料为 55k 次碰撞仿真（40k 用于预训练）、约 1.5PB 数据；Crashtral 扩到 1.5B 参数后单个模型在同等算力下超过逐车型专家模型，且在未见车型上微调可少用 6.8 倍到 27 倍的仿真次数。
- **Inference**: 跨车型泛化的瓶颈是数据量而不是网络结构——预训练车型越多，新车型微调越省数据，因此「先规模化预训练、再按需微调」比每个车型单独建模更有工程价值。
- **Recommendation**: 新车型或新网格只需微调：网格比预训练细 10 倍（12M 节点，逼近产线要求的 20M 以上节点）时，微调 Crashtral 达到 3% 相对误差，且比从头训练少 18 倍仿真次数。

**Key figures**

*Framework - The FE model of a vehicle as a hierarchy: vehicle, parts, elements and nodes, each with its own quantities, from crash metrics such as the occupant load criterion (OLC) to rigid-body motion,*

![Crashtral: A Foundation Model for Full-Vehicle Crash Simulation - framework](res/2612.04257_framework.png)

*Result - Armadillo architecture overview. Mesh elements are embedded and grouped into geodesic patches, one token per patch as illustrated in Figure 3; connectors are separate tokens that exchange in*

![Crashtral: A Foundation Model for Full-Vehicle Crash Simulation - result](res/2612.04257_result.png)

**Why this ranks #3**: 它是第一个整车正面碰撞仿真的基础模型：在迄今最大的碰撞数据集上预训练（55k 次仿真、其中 40k 用于预训练、约 1.5PB 数据），用基于测地补丁的多尺度 Transformer 把整车有限元网格压成 token；模型扩到 1.5B 参数后单个模型胜过同算力的单车型专家，网格比预训练细 10 倍时微调即可达到 3% 相对误差且少用 18 倍仿真。

---

### 4. SpecWAM: Unlocking Real-Time World Action Models in One GPU-Hour with Draft-and-Correct Decoding

**arXiv**: [2612.05210](https://arxiv.org/abs/2612.05210) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, speculative-decoding, world-action-model, lora-adapter, real-time-inference, action-chunking, Zhejiang University | **Categories**: cs.LG | **Pages**: 14

**Authors**: Yuye Li; Liulei Li; Ruoyu Qi; Guanghui Ren; Wei-Shi Zheng; Wenguan Wang

**Affiliation**: Zhejiang University; Shenzhen Loop Area Institute; AgiBot; Sun Yat-sen University

**Abstract**

> In world action models (WAMs) with cached video features, an action expert still generates each action chunk with ten sequential denoising steps, which dominate the inference time. Speculative decoding reduces this cost by letting a cheap draft propose the chunk and the original model, i.e., the teacher, verify it. However, it treats the draft and the teacher as alternatives, ignoring that an accepted draft can still be improved and that a rejected one still carries useful information. To tackle this, we present SpecWAM, a draft-and-correct framework in which the draft and the frozen teacher produce every executed chunk together. A cache-aware draft student reads the teacher's cache and drafts the whole chunk in one pass. An in-batch check-and-redraw then noises the draft to a low and a high level and takes one teacher step on each in a single batched call: the low-noise copy corrects an accepted draft, and the high-noise copy redraws a rejected one. Only 3.3M LoRA parameters are trained, and training takes less than one GPU-hour, over 180$\times$ less than reported for one-step students. With the same draft, SpecWAM outperforms speculative decoding by 18.84\% on RoboTwin 2.0, while using one teacher call instead of 2.70. Built upon two cached-video WAMs, it performs on par with its ten-step teachers on RoboTwin 2.0 and LIBERO, and zero-shot on LIBERO-Plus. With a bit-invariant execution engine, it further runs up to 23.7$\times$ faster than the official teacher.

**Key findings**

- **Finding**: SpecWAM 只训练 3.3M LoRA 参数、耗时 0.53 GPU 小时；在 RoboTwin 2.0 上平均成功率 93.18%，比十步 teacher 的 92.93% 高 0.25%、比 RealtimeWAM 高 0.54%，可训练参数少 29 倍（3.3M 对 96M）。
- **Inference**: 关键洞察是「被接受的草稿还能更好、被拒绝的草稿也还带信息」——把草稿分别加噪到低噪与高噪两级，低噪副本交给 teacher 修正已接受草稿、高噪副本让 teacher 重画被拒绝草稿，一次 batched teacher 调用同时完成两件事。
- **Recommendation**: 加速世界动作模型就照这个流程：让草稿学生读 teacher 的缓存一次性出完整动作块，再把草稿加噪到检查级 0.2 与重画级 0.8 合成一次 batched teacher 调用；最后用位不变执行引擎抹掉主机侧开销，输出完全不变。

**Key figures**

*Framework - Motivation of SPECWAM. (a) In speculative decoding,*

![SpecWAM: Unlocking Real-Time World Action Models in One GPU-Hour with Draft-and-Correct Decoding - framework](res/2612.05210_framework.png)

*Result - Mechanism analysis of the redraw (§4.3). Error: RMS*

![SpecWAM: Unlocking Real-Time World Action Models in One GPU-Hour with Draft-and-Correct Decoding - result](res/2612.05210_result.png)

**Why this ranks #4**: 它针对世界动作模型里十步串行去噪占掉约四分之三推理时间（306 毫秒里 231 毫秒）这一具体瓶颈，给出 draft-and-correct 解码：只训 3.3M LoRA 参数、耗时 0.53 GPU 小时（比报道的一步学生少 180 倍以上），在 RoboTwin 2.0 上比推测解码高 18.84%，且只需 1 次 teacher 调用而非 2.70 次，配位不变执行引擎后最多比官方 teacher 快 23.7 倍。

---

### 5. Taming First-Order Gradients in Differentiable World Models for Agile Humanoid Control

**arXiv**: [2612.05318](https://arxiv.org/abs/2612.05318) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, differentiable-world-model, humanoid-control, bptt, pathwise-gradient, whole-body-tracking, Humanoid Robotics (Shanghai) Co. | **Categories**: cs.RO | **Pages**: 6

**Authors**: Han Yu; Yubiao Ma

**Affiliation**: Humanoid Robotics (Shanghai) Co., Ltd.; Beijing Institute of Technology

**Abstract**

> Unlike model-free reinforcement learning, which relies on scalar returns, differentiable world-model control learns exclusively via first-order pathwise gradients through imagined dynamics. While systems such as SuperMimic enable fast whole-body humanoid tracking, scaling to agile skills exposes three coupled sources of gradient distortion: pathwise rollout gradients truncated by short horizons and corrupted by contact spikes; terminal value derivatives left unconstrained by scalar regression, confounded across survival and tracking timescales, and biased away from rigid-body physics; and gradient support misaligned with hard transitions and model errors. We present a unified gradient-fidelity algorithm addressing all three factors jointly via median-capped long-horizon backpropagation with cosine annealing, a factored survival-tracking critic grounded in real trajectories with single-pass Sobolev derivative alignment, and error-aware prioritized rollouts bootstrapped by a vanishing residual inverse-dynamics prior. Across three seeds on a 29-DoF Unitree G1 (440 motions), our method matches SuperMimic's converged accuracy in 2.7$\times$ and 3.1$\times$ fewer GPU-hours under generalized and maximal coordinates without retuning, lowers final kinematic errors by 23-34%, surpasses SuperMimic's converged agile accuracy within 30% of training updates, preserves 15-25% lower errors under unseen friction, payload, and push perturbations, and is validated by 3-seed leave-one-out ablations.

**Key findings**

- **Finding**: 在 29 自由度 Unitree G1（440 条动作）上，该方法在 GenCoord 用 0.45 小时、MaxCoord 用 0.37 小时的 RTX 4090 墙钟时间达到 SuperMimic 的收敛精度，分别快 2.7 倍与 3.1 倍，最终运动学误差降低 23%–34%。
- **Inference**: 一阶路径梯度是这类控制唯一的监督信号，horizon 截断、终端价值偏置与梯度支持错配三个环节会互相耦合，所以必须同时修——单修任何一项，剩下的失真仍会污染同一条梯度。
- **Recommendation**: 复现时照论文给的超参：H=48 的长程 BPTT、截断系数 c=8、余弦退火，存活与跟踪分开 critic（折扣 0.98 与 0.995）、Sobolev 损失权重 0.03，并对模型误差大的轨迹优先采样。

**Key figures**

*Framework - Overview of our gradient-fidelity WM-BPTT training loop built upon SUPERMIMIC. We repair all three factors of Eq. (2): stabilized H=48 pathwise rollouts (top right), a factored Sobolev critic*

![Taming First-Order Gradients in Differentiable World Models for Agile Humanoid Control - framework](res/2612.05318_framework.png)

*Result - Wall-clock efficiency and standalone post-prior return (n=3, 1× RTX 4090). Ours matches converged SUPERMIMIC 2.7× faster on (a) GenCoord (0.45 vs. 1.23 h) and 3.1× faster on (b) MaxCoord (0.37*

![Taming First-Order Gradients in Differentiable World Models for Agile Humanoid Control - result](res/2612.05318_result.png)

**Why this ranks #5**: 它把可微世界模型控制的三个梯度失真源一次修完（中位数截断的长程 BPTT 加余弦退火、存活与跟踪分离的 Sobolev critic、误差感知优先采样），在 29 自由度 Unitree G1（440 条动作、3 个种子、单张 RTX 4090）上用 0.45 与 0.37 GPU 小时就达到 SuperMimic 的收敛精度，分别快 2.7 倍与 3.1 倍，最终运动学误差再降 23%–34%。

---

### 6. WBench-Long: Benchmarking Interactive World Models from Minute to Hour

**arXiv**: [2612.05396](https://arxiv.org/abs/2612.05396) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, interactive-world-model, long-horizon-benchmark, spatial-memory, revisit-verification, rotation-drift, Fudan University | **Categories**: cs.CV | **Pages**: 50

**Authors**: Kaining Ying; Hengrui Hu; Siyu Ren; Fengjiao Chen; Xuezhi Cao; Henghui Ding

**Affiliation**: Fudan University; Meituan Longcat Team

**Abstract**

> Interactive world models must follow navigation commands and preserve spatial memory over long interactions. Existing benchmarks rarely evaluate interactions beyond several minutes. We introduce WBench-Long, a benchmark of 840 first-person navigation sessions across 120 environments, with durations from one minute to one hour. Our evaluation uses shared equal-duration inverse-action scripts, local motion estimation to limit accumulated pose estimation drift, and gated revisit verification to exclude stationary or collapsed rollouts. We validate the metrics through controlled failure tests and human studies. Evaluation of 17 open-weight models reveals three failure modes missed by short-session benchmarks. Nearly half reach their native generation limits within minutes and rarely recover earlier places after restarts. Of the 9 models that generate continuously for an hour, 6 show a statistically significant rise in rotation error on identical commands. Optical flow confirms a loss of turn direction in 3 of these models. Revisit success also declines with the interval between visits across all architectures. Even the strongest model passes 82.52% of revisits within 2 minutes but only 19.39% beyond 10 minutes. Sustained control and spatial memory remain open challenges for hour-long interactive world modeling.

**Key findings**

- **Finding**: WBench-Long 覆盖 120 个环境、840 段第一人称导航会话（1 分钟到 1 小时），评测 17 个开源权重模型后，最强模型在 2 分钟内的回访通过率为 82.52%，超过 10 分钟后降到 19.39%。
- **Inference**: 短会话评测漏掉了三类失效——近一半模型几分钟内就撞到原生生成上限且难以恢复，9 个能连续生成一小时的模型中有 6 个在相同指令下旋转误差显著上升（光流确认其中 3 个丢失转向方向），所有架构的重访成功率都随两次访问间隔拉长而下降。
- **Recommendation**: 评测交互式世界模型务必上长时段协议：等时长逆向动作脚本配合局部运动估计限制位姿漂移，回访判定同时用门控与 DreamSim 0.1 阈值，并把只能生成 150 到 512 秒就重启的长度受限模型单独标注。

**Key figures**

*Framework - WBench-Long Reveals What Minute-Scale Evaluation Misses. Left shows 4 interactive world models returning to the start after progressively longer excursions. Most models pass some early retur*

![WBench-Long: Benchmarking Interactive World Models from Minute to Hour - framework](res/2612.05396_framework.png)

**Why this ranks #6**: 它补上交互式世界模型评测最缺的一段：120 个环境、840 段第一人称导航会话，时长从 1 分钟到 1 小时，用等时长逆向动作脚本、局部运动估计与门控回访校验控住位姿漂移；评测 17 个开源权重模型后发现最强模型在 2 分钟内的回访通过率仍有 82.52%，超过 10 分钟后只剩 19.39%。

---

### 7. Ithaca: Geometry-Aware 3D Memory for Revisiting Generated Worlds

**arXiv**: [2612.06631](https://arxiv.org/abs/2612.06631) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, video-world-model, 3d-memory, revisit-consistency, geometry-pretrained, splatting, University of Arizona | **Categories**: cs.CV, cs.LG | **Pages**: 11

**Authors**: Yingwei Song; Kelly Peng; Yuan Gao; James Koppel; Justin Krenz; Li Fuxin; Huanrui Yang

**Affiliation**: University of Arizona; Oregon State University

**Abstract**

> The promise of a world model is that anything it generates becomes part of a growing world that stays consistent when revisited. Existing video world models can recall what they observed, yet often fail to recover what they generated themselves, reinventing the scene when the camera returns. We present Ithaca, a video world model that makes its own generations part of a persistent 3D memory. Ithaca maintains a growing 3D representation of everything it has observed or generated. Its points carry RGB appearance and features from a geometry foundation model, both splatted into each target view to condition generation. Generated keyframes are written at the commanded camera poses into regions the memory does not yet cover, so the memory grows without overwriting observed content. On RealEstate10K, Ithaca outperforms four of five baselines in image fidelity on every protocol they run, and it ranks first among video models on R2M-Bench and second on WorldMemBench. Existing benchmarks score revisits of generated regions without ground truth, or returns to ground truth over short loops. We therefore introduce Journey, which does both on one long path: the camera explores unseen regions, revisits the content it generated there, and returns to its starting view. On Journey, Ithaca revisits generated content with 32% lower error than the closest prior 3D-memory model and returns home 5.1 dB closer to the ground truth.

**Key findings**

- **Finding**: 在 Journey 基准（27 条测试路径）上，Ithaca 重访自己生成内容的误差比 Spatia 低 32%（0.204 对 0.301），回家时 PSNR 比 Spatia 高 5.1 dB（16.65 对 11.59 dB），且段边界跳变只有 1.05 倍而 Spatia 是 2.21 倍。
- **Inference**: 关键设计是「生成即可写回」——点云同时带 RGB 与几何基础模型特征，生成的关键帧写入记忆中尚未覆盖的区域，所以记忆只增不覆盖，重访时读到的就是当初生成的内容。
- **Recommendation**: 复现时照它的数据配比与推理设置：训练用 42,684 个 RealEstate10K 片段，按起点 25%、片段中段 45%、后半段 10%、生成历史 20% 采样，推理用 40 步 Euler、文本引导 g=5、832×480 分辨率。

**Key figures**

*Framework - Revisiting a generated world. From one image and a camera path, Ithaca generates long videos and records what it generates in a geometry-aware 3D memory. Left: the memory before the loop clo*

![Ithaca: Geometry-Aware 3D Memory for Revisiting Generated Worlds - framework](res/2612.06631_framework.png)

*Result - Overview of Ithaca. A frozen VGGT-Ωlifts the source image into 3D points with RGB and a feature vector. For each video segment, Ithaca reads the memory by splatting it at the commanded camer*

![Ithaca: Geometry-Aware 3D Memory for Revisiting Generated Worlds - result](res/2612.06631_result.png)

**Why this ranks #7**: 它解决视频世界模型「记得看过但记不住自己生成过」的老问题：维护一个只增不覆盖的几何感知 3D 记忆，生成的关键帧按指令位姿写进尚未被观测覆盖的区域，重访时是复现而非重新想象；在自建的 Journey 长路径基准（27 条测试路径）上重访误差比最接近的 3D 记忆模型低 32%，585 帧路径只花 9.9 分钟而对手要 39 到 41 分钟。

---

### 8. Efficient Latent Planning with Pretrained Encoders

**arXiv**: [2612.06637](https://arxiv.org/abs/2612.06637) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, latent-planning, frozen-encoder, state-compression, planning-efficiency, model-based-rl, University of California | **Categories**: cs.AI, cs.CV, cs.LG, cs.RO | **Pages**: 16

**Authors**: Yuchen Fang; Roger Hsiao; James Demmel; Javad Lavaei

**Affiliation**: University of California, Berkeley; NVIDIA

**Abstract**

> World models built on frozen visual encoders typically propagate dense patch features through imagined trajectories, creating a major computational bottleneck during action search. We introduce Frozen Eyes, a framework that compresses these frozen visual features into a single 192-dimensional state for fast latent planning. By jointly training a task-specific adapter and an action-conditioned predictor on reward-free interaction data -- while leaving the visual backbone entirely frozen -- we demonstrate that effective planning does not actually require dense spatial patches. Across four benchmark tasks, the method proves highly efficient. On Push-T, Frozen Eyes (using DINOv2 ViT-S) achieves a 90.0% success rate, outperforming DINO-WM by 16.5 percentage points and approaching the success rate of LeWM. It matches LeWM's sub-second planning latency (0.63s), running roughly 200x faster than DINO-WM. Downstream training, including offline feature extraction, takes only 1.8 hours, compared to 9.4 hours for LeWM and over 30 hours for DINO-WM. The framework also scales well to long-horizon navigation; on Two-Room distant goals, compact V-JEPA 2 states reach 67.7% success, beating LeWM by nearly 50 percentage points. While heavily compressed states still struggle with precise spatial tasks like Cube manipulation, our diagnostics show that selecting the right adapter architecture and applying offline color augmentation significantly improves visual robustness and narrows the accuracy gap. Ultimately, these results establish compact frozen-feature states as a highly efficient and competitive alternative to dense patch rollouts.

**Key findings**

- **Finding**: DINOv2 ViT-S 加 2×2 网格读出在 Push-T 上取得 90.0% 成功率，比 DINO-WM 的 73.5% 高 16.5 个百分点、接近 LeWM 的 93.8%；规划耗时 0.63 秒，而 DINO-WM 与 JEPA-WM 分别要 131.8 秒与 117.5 秒。
- **Inference**: 稠密 patch 特征带来的是算力而不是有效信息——任务相关的空间信息可以由一个学到的适配器压缩进低维状态里，因此与其扩大骨干，不如换读出方式。
- **Recommendation**: 按它的成本账选型：下游训练 1.8 小时（LeWM 9.4 小时、DINO-WM 超过 30 小时）；但精确空间任务如 Cube 仍落后（67.0%–68.3% 对 LeWM 69.0%），需要换适配器并做离线颜色增强，可再提升 6.5 与 5.5 个百分点。

**Key figures**

*Framework - Competitive planning with lower downstream cost on Push-T. Training time and planning latency include image encod- ing. Blue denotes baselines; coral denotes Frozen Eyes. Latency uses a loga*

![Efficient Latent Planning with Pretrained Encoders - framework](res/2612.06637_framework.png)

*Result - Goal-conditioned latent planning at test time. The current observation ot and goal image og are encoded and adapted once per planning call into compact 192-dimensional states st and sg. The*

![Efficient Latent Planning with Pretrained Encoders - result](res/2612.06637_result.png)

**Why this ranks #8**: 它给出一个反直觉但很实用的结论：规划不需要稠密空间 patch。把冻结视觉特征压成单个 192 维状态即可，DINOv2 ViT-S 在 Push-T 上拿到 90.0% 成功率（比 DINO-WM 高 16.5 个百分点、接近 LeWM 的 93.8%），规划耗时 0.63 秒而 DINO-WM 要 131.8 秒，下游训练也只需 1.8 小时而非 LeWM 的 9.4 小时。

---

### 9. World Model Predictive Safety Filtering

**arXiv**: [2612.06735](https://arxiv.org/abs/2612.06735) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, safety-filtering, model-predictive-control, world-model, rollout-monitoring, interpretability, Electrical and Computer Engineering | **Categories**: cs.RO | **Pages**: 10

**Authors**: Madison Bland; Albert Lin; Joseph Bruno; Somil Bansal; Jaime Fisac

**Affiliation**: Department of Electrical and Computer Engineering, Princeton University; Department of Aeronautics and Astronautics, Stanford University; Department of Mechanical Engineering, Temple University

**Abstract**

> Model predictive safety filters certify proposed actions by simulating their potential consequences and intervening to preempt downstream failures. While effective and auditable, they traditionally require access to accurate system models and safety constraints in closed-form or black-box representations. Generative action-conditioned world models offer a promising avenue to extend safety filters to open-context settings. Existing latent-space safety filters compress predicted outcomes into an opaque scalar value tied to a particular safety policy. We introduce World Model Predictive Safety Filtering (WMPSF), which uses the world model's imagination as the runtime simulator of a model predictive safety filter. At each decision, WMPSF imagines applying a candidate action followed by hypothetical downstream fallback behaviors to determine whether to intervene. Because the monitor reasons over rollouts, it can evaluate multiple fallbacks without retraining and provide directly inspectable explanations of predicted failures. We evaluate WMPSF on a simulated planar car and a 7-DoF robotic manipulator performing a bottle-disposal task under a semantic safety specification. In simulation, relative to the unfiltered nominal policy, WMPSF reduces collisions by approximately 56% and increases task success by over 80%. On hardware, it halves the failure rate and increases success by over 60%. Across both settings, WMPSF outperforms value-based safety filters while providing directly inspectable rollout explanations for its decisions.

**Key findings**

- **Finding**: 仿真里 WMPSF 把碰撞减少约 56% 到 58%、任务成功率提高 82% 到 92%，而价值基线只减 51% 碰撞却让任务成功率下降 29%；真机上失败率减半、成功率提高 60% 以上，监控 AUC 为 Rollout-H 0.973 对 Rollout-L 0.971，价值基线仅 0.873。
- **Inference**: 监控器的判别力来自「多组假设性回退行为的 rollout 集合」而不是被压扁的单一标量价值，因此无需重训就能评估不同回退方案，还能给出可直接检查的预测失效解释。
- **Recommendation**: 用这类过滤器时把工作点定在 ROC 上：论文在 3,334 个回合、10,002 次留出决策循环上扫阈值，把真阴性率从 29.4% 压到 6.1% 到 6.9%、假阳性率从 15.3% 压到 7.7% 到 7.8%，并把与价值基线的分歧当作重点复核对象。

**Key figures**

*Framework - World Model Predictive Safety Filtering (WMPSF). Given the current observation o, the nominal policy proposes an action. The safety monitor uses a world model to imagine the proposed action*

![World Model Predictive Safety Filtering - framework](res/2612.06735_framework.png)

*Result - ROC curves obtained by sweeping the moni- tor threshold over 10,002 held-out decision cycles from 3,334 episodes. Each curve shows the tradeoff between true- positive rate and false-positive*

![World Model Predictive Safety Filtering - result](res/2612.06735_result.png)

**Why this ranks #9**: 它把生成式动作条件世界模型接到模型预测安全滤波器上当作运行时仿真器：每个决策先想象候选动作加若干假设性回退行为，再决定是否干预。仿真里相对无过滤的名义策略碰撞减少约 56%、任务成功率提高 80% 以上，真机上失败率减半、成功率提高 60% 以上，而且判别力明显强于价值基线滤波器（AUC 0.973 对 0.873）。

---

### 10. ExAbs-JEPA: Learning Execution-Aware Abstractions for Hierarchical World Models

**arXiv**: [2612.07358](https://arxiv.org/abs/2612.07358) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, hierarchical-world-model, temporal-abstraction, waypoint-planning, achievability-model, execution-aware, Guangdong Laboratory of Artificial | **Categories**: cs.LG | **Pages**: 42

**Authors**: Junhao Chen; Zhen Tian; Ling Chen; Liangjian Wen; Xia Hua; Richard Yu

**Affiliation**: Guangdong Laboratory of Artificial Intelligence and Digital Economy (SZ); Shenzhen University; Southwestern University of Finance and Economics; Shanghai University; Carleton University

**Abstract**

> Hierarchical world models extend planning horizons by letting a high-level model propose waypoints for a short-horizon controller to reach. Their temporal abstractions, however, are typically learned from offline trajectories without regard to the controller that must realize them: a transition that is easy to predict may be infeasible for the controller within its budget, and similarity between full latent states can overlook the specific change a waypoint requests. In execution-aware abstraction learning (ExAbs), the controller shapes both what the hierarchy learns to request and how each request is pursued. Trained on closed-loop outcomes, an Achievability Model (AM) estimates the probability that the controller reaches a waypoint within budget. AM uses these estimates to select segment boundaries for high-level training and to score candidate waypoints during planning. Planner-Executor Transition Abstraction Learning (PETAL) distills the decisions of a frozen planner into compact, source-relative effect representations, so that local search can compare requested and predicted changes while retaining the waypoint anchor. Collecting AM labels with the PETAL-enabled controller ties the learned temporal units to the executor that carries them out. Across seven primary simulated tasks on four world-model backbones and three physical-robot tasks, ExAbs improves success over the hierarchical baseline without lengthening the local planning horizon. Success rises from 77.5% to 90.0% on hard Maze queries and from 0% to 21.7% on sequential Button-Window trials. In separate ablations, learned effects improve on the waypoint anchor alone, and training AM on the deployed controller's own outcomes improves success across all four settings tested.

**Key findings**

- **Finding**: ExAbs 在 7 个主要仿真任务、4 个世界模型骨干与 3 个真机任务上均优于分层基线且不拉长局部规划：困难 Maze 查询从 77.5% 升到 90.0%，序列 Button-Window 从 0% 升到 21.7%。
- **Inference**: 时间抽象必须由「执行者能否在预算内做到」来定义，所以可达性标签要由部署中的控制器自己的结果来采集，而不是从离线轨迹的相似度推断。
- **Recommendation**: 实现同类分层世界模型时把 PETAL 的源点相对效应表示与可达性模型一起上：可达性模型在 6 个留出 Maze 布局的 400 次路点尝试上误差为 0.191（常数预测 0.218），按它选路点时控制器完成率 82.3%，比其它选法高 10.8 个百分点。

**Key figures**

*Framework - Execution-aware hierarchical control. An encoder E maps the current observation ot and the goal observation og to latents zt and zg. The high-level predictor FH predicts the latent ˜z(j) rea*

![ExAbs-JEPA: Learning Execution-Aware Abstractions for Hierarchical World Models - framework](res/2612.07358_framework.png)

*Result - Execution feedback shapes high-level training units. (a) Frozen-planner decisions supervise PETAL. (b) Fixed-waypoint execution with the PETAL-enabled controller supplies AM labels. Its low-*

![ExAbs-JEPA: Learning Execution-Aware Abstractions for Hierarchical World Models - result](res/2612.07358_result.png)

**Why this ranks #10**: 它指出分层世界模型的时间抽象长期脱离执行者：一个容易预测但控制器在预算内够不到的转换，不该成为高层请求的对象。用可达性模型挑段边界与路点、用 PETAL 把冻结规划器的决策蒸馏成源点相对的效应表示后，在 7 个主要仿真任务、4 个世界模型骨干和 3 个真机任务上不拉长局部规划地提升成功率，困难 Maze 从 77.5% 升到 90.0%，序列 Button-Window 从 0% 升到 21.7%。

---

### 11. PokéWorld: Training Video World Models for an Hours-Long Role-Playing Game

**arXiv**: [2612.07628](https://arxiv.org/abs/2612.07628) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, video-world-model, long-context-memory, stateful-training, game-logic, paired-rollout, Seoul National University | **Categories**: cs.CL, cs.CV, cs.LG | **Pages**: 33

**Authors**: Minhyuk Hwang; Joonghyuk Shin; Jaesik Park

**Affiliation**: Seoul National University

**Abstract**

> Video world models show plausible generation following interactive inputs, yet their outcomes can disagree with distant history. To our knowledge, we are the first to study this gap over hours of play: in Pokémon Emerald, choices made minutes to hours earlier determine what appears on screen or whether a story event should occur. Lacking such a benchmark, we construct PokéLogic from gameplay annotated with program state, testing input effects, persistence and history-dependent events, including whether the model recalls the Pokémon chosen at the start (the partner) and starts story events consistent with past gameplay. Using this benchmark, we find that standard training fails on long-context game logic and propose PokéWorld, a three-stage training recipe: (1) pretraining on short clips, (2) stateful training and (3) paired rollout training. Stateful training carries the model's state through whole playthroughs to train recall of past facts, and paired rollout training teaches their use in story events by letting it continue from its own frames after two histories that require different outcomes. In closed-loop tests initialized from recorded history, our recipe improves partner recall from 31% to 91% and the history score from 1% to 86%, compared with standard training of the same backbone on the same data and training ticks. We also provide extensive analyses, probing how game logic evolves inside the model.

**Key findings**

- **Finding**: 三阶段配方把闭环伙伴回忆从 31% 提到 91%、历史分数从 1% 提到 86%；标准训练在同样骨干、同样数据与训练步数下伙伴回忆停在随机水平（31% 对 33%）、历史分数低于 1%，而控制类指标反而更好。
- **Inference**: 短视频世界模型学到的是控制而不是记忆，因为只有 0.2% 的训练 tick 会揭示隐藏超过 0.5 秒的内容，记忆必须靠带状态的整局训练显式注入，再用成对 rollout 教会模型去用这些记忆。
- **Recommendation**: 做长时程游戏世界模型按这三步走：先短片段预训练，再做 stateful 训练把状态带过整局，最后用成对 rollout 让模型在两段需要不同结局的历史之后从自己的帧继续；注意窗口式训练会把伙伴回忆从 90% 打到 41%。

**Key figures**

*Framework - History-dependent cases in Pokémon Emerald. The model first processes the preceding history, then generates the continuation in closed loop. Above the time axis: the partner (boxed) was last*

![PokéWorld: Training Video World Models for an Hours-Long Role-Playing Game - framework](res/2612.07628_framework.png)

*Result - Examples of control, persistence and event logic in POKÉLOGIC. One example from each of the three categories. (a) Four button sequences in the battle menu lead to four different outcomes, an*

![PokéWorld: Training Video World Models for an Hours-Long Role-Playing Game - result](res/2612.07628_result.png)

**Why this ranks #11**: 它第一次在数小时游戏进程上量化视频世界模型的记忆缺口：只有 0.2% 的训练 tick 会揭示隐藏超过 0.5 秒的内容，所以短片段预训练学到的只是控制而不是记忆。三阶段配方（短片段预训练、贯穿整局的有状态训练、成对 rollout 训练）把伙伴回忆从 31% 提到 91%、历史分数从 1% 提到 86%，而同样骨干与同样训练步数的标准训练始终停在随机水平。

---

### 12. Beyond Pixels: Grounding Video World Models with State-Centric Information

**arXiv**: [2612.07837](https://arxiv.org/abs/2612.07837) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, video-world-model, state-centric, dual-stream, unpaired-data, uncertainty-estimation, Kyutai | **Categories**: cs.AI, cs.CV | **Pages**: 33

**Authors**: Alyx Liao; Vaclav Volhejn; Amelie Royer

**Affiliation**: Kyutai; AMI Labs

**Abstract**

> Video world models are trained to predict future video frames from a stream of input actions, with the hope of unlocking fast, interactive and physics-accurate simulation environments from video data only. Many state-of-the-art world models rely on off-the-shelf VAE encoders of text-to-video generative models, thus inheriting from their ad-hoc latent space, which is also hard to interpret or control, and is not built with the task of world modeling in mind. In contrast, in settings where hard-coded physics simulations are standard (e.g., autonomous driving or robotics), world models often rely on explicit 3D, sensor information or dedicated logic engines. In this work, we study how explicit state information can be used alongside video data to unlock new properties of video world models: We first show that a modular training recipe enables improved efficiency. We also exploit the structure of the state space to infuse LLM priors during training as a form of data augmentation to correct policy bias or introduce novel actions. Second, we propose a dual-stream model where states and frames are noised separately, such that the model can also train on unpaired data: With only 10% of the clips paired and the rest video-only, it comes within 0.4 gFID of the fully paired model with the same state error. We show that modeling both the states and video streams jointly also induces a natural measure of uncertainty of the full world state, which may only be partially observable in the video. Finally, we design state-based metrics for the Rocket Science dataset to evaluate the world model's in-game physics understanding, and confirm our main findings on a second game, ViZDoom.

**Key findings**

- **Finding**: 双流模型只用 10% 配对片段即可训练，gFID 距全配对模型不到 0.4 且状态误差相同；在 Rocket League 数据上状态中心世界模型的 gFID/gFVD 为 9.59/89.9，优于纯视频世界模型的 10.35/102.7，神经渲染器再加状态引导后 gFVD 进一步降到 80.2。
- **Inference**: 状态流相当于免费的结构先验——它提供几何与物理一致的中间变量，既让稀少的配对数据足够训练，又能自然表达视频里看不完全的世界状态的不确定性。
- **Recommendation**: 搭这类模型可复用它的压缩与算力账：512×288、20 fps 视频经编码器压成 16×9、10 fps 潜变量（32 倍空间、2 倍时间压缩），状态转移模型比神经渲染器多看约 10 倍窗口（115M 对 12M）、训练步数少 5 倍、墙钟快 3.3 倍。

**Key figures**

*Framework - A SCWM rollout. The transition model generates states (bottom) while the neural ren- derer generate video rollouts (top) conditioned on the state stream and past video frames.*

![Beyond Pixels: Grounding Video World Models with State-Centric Information - framework](res/2612.07837_framework.png)

*Result - Illustration of the inner transformer mechanisms for all models. (a) In VWM, spatial attention (within one frame) and temporal attention (over a sliding window of past frames) are decoupled*

![Beyond Pixels: Grounding Video World Models with State-Centric Information - result](res/2612.07837_result.png)

**Why this ranks #12**: 它给视频世界模型接上显式状态通道：对状态流与帧流分别加噪的双流模型可以在只有 10% 片段配对、其余只有视频的情况下训练，与全配对模型的 gFID 差距不超过 0.4 且状态误差相同；编码器把 512×288、20 fps 视频压成 16×9、10 fps 的潜变量（32 倍空间、2 倍时间压缩），训练还比渲染器分支快 3.3 倍。

---

## 具身智能与机器人学习 · `embodied_ai` (8 papers)

8 篇分「记忆」「规划」「形态」三条线。记忆：S²Mem 用多尺度事件记忆驱动 VLA 读历史，RoboTwin-MeM 达 96.3% 超 EventVLA 21.1 点；DrillMem 把记忆检视与高层规划解耦、按事件摘要到完整视频取证，成功率比全上下文基线高 5.4 到 11.6 个点。规划：Ψ0.1 先训时间条件图像世界模型预测未来图像、再接进 VLA 当规划器，7 个真实任务上新场景未见布局时成功率超最强基线 25%；GRACE-VLA 用单个 observation-only 20 步正向运动学锚点引导接触精度，LIBERO 上 π0.5 达 5.52 倍加速。形态：EmbodiX 把任务意图翻译成目标身体可行的原生动作，末端迁移成功率从 8.1% 提到 44.8%；FAR 证明冻结视觉主干加单次前向就够，LIBERO 98.50%，真机传送带抓取 FastWAM 与 π0.5 都是 0%。

### 13. S$^2$Mem: From Sparse Cues to Decision-Relevant Memory in Vision-Language-Action Models

**arXiv**: [2612.06133](https://arxiv.org/abs/2612.06133) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, vla-memory, long-horizon-manipulation, representation-preserving-adaptation, masked-reconstruction, keyframe-bank, School of Artificial Intelligence | **Categories**: cs.AI | **Pages**: 11

**Authors**: Jiahang Bai; Leyang Wang; Zixuan Huang; Wenxuan Guo; Xutao Sun; Kaixi Ying; Xiaowen Qin; Ze Chen; Erjin Zhou; Yixing Gao

**Affiliation**: School of Artificial Intelligence, Jilin University; Dexmal; University of Science and Technology of China; City University of Hong Kong; Tsinghua University

**Abstract**

> Memory-augmented Vision-Language-Action (VLA) models hold strong promise for long-horizon robotic manipulation, yet their effectiveness remains limited by dual sparsity: (1) decisive visual cues are fleeting during execution, and (2) most demonstrated actions are predictable from the current view alone, causing standard action fine-tuning to erode historical readout and action reliance. To tackle this dual-sparsity challenge, we propose S$^2$Mem, a memory framework that enables VLA policies to retain, interpret, and actively act upon past visual evidence. Specifically, S$^2$Mem addresses this challenge through three key designs: (1) Multi-Scale Event Memory, which combines a recent visual window, discrete cosine transform (DCT)-encoded proprioceptive history, and a dynamic keyframe bank to retain critical frames at eviction using visual cues and retrospective motion; (2) Representation-Preserving Adaptation, which constrains Vision-Language Model (VLM) updates via Low-Rank Adaptation (LoRA) while fully adapting the action expert to preserve historical readout without auxiliary visual question answering (VQA) or subtask text supervision; and (3) Masked Past-Event Reconstruction, which trains memory queries to recover frozen DINOv2 features of masked historical events to compensate for sparse action supervision. Among the compared methods, S$^2$Mem achieves state-of-the-art performance, with success rates of 96.3% on RoboTwin-MeM, where it outperforms EventVLA by 21.1 percentage points (pp), as well as 85.3% on RMBench (+17.5 pp) and 80.9% across seven real-world settings on two bimanual platforms (+41.4 pp). Furthermore, counterfactual visual-history interventions yield 92.0% target-switch accuracy, confirming closed-loop reliance on past visual evidence.

**Key findings**

- **Finding**: S2Mem 在 RoboTwin-MeM 八个任务上成功率 96.3%（385/400，Wilson 95% 置信区间 93.9%–97.7%），比 EventVLA 高 21.1 个百分点；RMBench 为 85.3%，两平台七个真实场景均值 80.9%，反事实视觉历史干预下目标切换准确率 92.0%。
- **Inference**: 记忆被擦除主要是微调方式的问题而不是记忆本身无效——直接全量微调只能到 54.0%，而用 LoRA 约束 VLM 更新、全量适配动作专家的表征保持适配能到 90.0%，高出 36.0 个百分点。
- **Recommendation**: 复现这类 VLA 记忆框架时三块一起上：多尺度事件记忆（近期窗口加 DCT 编码本体历史加动态关键帧库）、LoRA 约束的表征保持适配、掩码历史事件重建（用冻结 DINOv2 特征）；注意关键帧库单独就贡献 12.8 与 16.5 个百分点。

**Key figures**

*Framework - Same view, different ﬁrst picks. (a) Different reveal histories can produce the same current view but require different ﬁrst picks. (b) Brief evidence and sparse history-dependent training s*

![S$^2$Mem: From Sparse Cues to Decision-Relevant Memory in Vision-Language-Action Models - framework](res/2612.06133_framework.png)

*Result - Architecture of S2Mem and its attention structure. Retain: the visual–motion event selector scores the oldest recent frame at eviction using visual and motion cues and writes selected frames*

![S$^2$Mem: From Sparse Cues to Decision-Relevant Memory in Vision-Language-Action Models - result](res/2612.06133_result.png)

**Why this ranks #13**: 它把视觉-语言-动作模型的历史被擦除问题拆成两半解决：多尺度事件记忆（近期视觉窗口、DCT 编码本体历史、动态关键帧库）负责留住证据，表征保持适配（LoRA 约束 VLM、全量适配动作专家）负责不让历史读不出来。结果是 RoboTwin-MeM 成功率 96.3%、比 EventVLA 高 21.1 个百分点，两平台七个真实场景均值 80.9%，反事实视觉历史干预下目标切换准确率 92.0%。

---

### 14. $Ψ_{0.1}$: A Steerable Humanoid VLA Model for Long-Horizon Loco-Manipulation

**arXiv**: [2612.06431](https://arxiv.org/abs/2612.06431) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, humanoid-vla, loco-manipulation, steerability, whole-body-controller, foundation-model, USC Physical Superintelligence Lab | **Categories**: cs.RO | **Pages**: 23

**Authors**: Hongyi Jing; Jionghao Wang; Songlin Wei; Weiduo Yuan; Liang Heng; Haoyi Lin; Yunwan Fu; Junsoo Kim; Andrew Park; Xiawei Liu; Muchen Xu; Xin Li

**Affiliation**: USC Physical Superintelligence Lab; Texas A&M University; WorldEngine AI

**Abstract**

> Vision-language-action models predict action chunks efficiently but tend to blindly follow training trajectories when facing out-of-domain tasks. While world models generalize more robustly, their longer inference times hinder humanoid loco-manipulation, which demands real-time execution. Combining the best of both, we present $Ψ_{0.1}$, a hybrid humanoid foundation model with unprecedented steerability that enables up to five minutes of autonomous execution on long-horizon, whole-body loco-manipulation tasks. Specifically, we first train a predictor: a time-conditioned image world model that predicts a future image to steer task execution. We then re-purpose an existing VLA model, which predicts actions from only the current observation, to also condition on a future image. It acts as a planner in action space, steering the humanoid from the current observation toward the future image. Finally, we implement a real-time execution pipeline that streams actions to a whole-body controller, enabling more diverse motions, such as kicking and bending, that are challenging for a decoupled controller. To obtain steerability, we draw on priors from the existing image generation model and further condition it on the time horizon and language instruction. In addition, we pretrain the VLA model with variable-length action chunk prediction, allowing it to better understand the dynamics between the current observation and future image. Compared with baselines, $Ψ_{0.1}$ generalizes better, follows language instructions more reliably, and succeeds more often on long-horizon tasks. Across seven real-world tasks, our model achieves the highest overall performance, outperforming the strongest baseline by 25% in success rate in novel scenes with unseen objects and layouts, and by 43% in task progress on cross-task transitions, supporting whole-body loco-manipulation tasks lasting up to five minutes.

**Key findings**

- **Finding**: 预测器按 Δt=2.4 s 生成未来图像，动作策略据此输出动作；在 7 个真实任务上整体表现最好，新场景未见物体与布局的成功率比最强基线高 25%，跨任务衔接的任务进度高 43%，一套五任务日常流程平均约 5 分钟完成且无需人工协助。
- **Inference**: 世界模型泛化好但推理慢、VLA 快但会盲从训练轨迹，把预测结果当作显式的子任务指令交给动作空间规划器就能同时拿到两者——模型甚至能从未来图像反推该持续多久（预测 2.4 s 的动作序列时长偏差仅约 0.3 s）。
- **Recommendation**: 实现同类系统照它的配置走：29 自由度 Unitree G1 配两只 7 自由度灵巧手与 2 自由度颈部，SONIC 把人类动作压成 64 维运动 token 再解成 29 个关节目标；动作专家用流匹配、块长 H=30，推理时每 0.8 s 刷新一次未来图像。

**Key figures**

*Framework - Overview of Ψ0.1. The predictor turns the instruction and the current observation into a future image, the planner turns this image into whole-body actions, and the SONIC controller exe- cut*

![$Ψ_{0.1}$: A Steerable Humanoid VLA Model for Long-Horizon Loco-Manipulation - framework](res/2612.06431_framework.png)

*Result - Architecture of Ψ0.1. (a) The image world model builds on the generation tower of Cosmos3-Nano and predicts a future image from the current observation, a subtask prompt, and ∆t, using a spa*

![$Ψ_{0.1}$: A Steerable Humanoid VLA Model for Long-Horizon Loco-Manipulation - result](res/2612.06431_result.png)

**Why this ranks #14**: 它把世界模型的泛化与 VLA 的实时性接在一起：先用时间条件的图像世界模型生成一张未来图像，再让原本只看当前观测的 VLA 以这张未来图像为条件、在动作空间里当规划器，最后由 SONIC 全身控制器实时执行。7 个真机任务上整体表现最好，在含未见物体与布局的新场景成功率比最强基线高 25%、跨任务衔接的任务进度高 43%，可支撑约 5 分钟的自主连续作业。

---

### 15. DrillMem: Progressive Retrieval over Hierarchical Memory for Long-Horizon Robotic Manipulation

**arXiv**: [2612.06747](https://arxiv.org/abs/2612.06747) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, episodic-memory, progressive-retrieval, long-horizon-manipulation, vlm-planner, latency-reduction, Hong Kong University of Science and | **Categories**: cs.RO | **Pages**: 27

**Authors**: Haoyue Zhang; Xuanzhi Feng; Hanyong Wang; Ruolan Jiao; Weiheng Gao; Yongjiang Liu; Xiaoyi Pang; Jingcai Guo; Jie Zhang; Song Guo

**Affiliation**: The Hong Kong University of Science and Technology; The Hong Kong Polytechnic University

**Abstract**

> Long-horizon robotic manipulation often depends on past events that are no longer observable, yet the evidence required to resolve them varies across decisions. Existing memory approaches either compress or preselect interaction history (\ie, keyframes), potentially discarding details needed later, or repeatedly invoke a costly vision-language model (VLM) planner to search past observations. We propose \textbf{DrillMem}, a framework for decision model-based progressive retrieval that decouples memory inspection from high-level planning. DrillMem retains interaction history in an event-aligned hierarchy, comprising event summaries (L1), object and action records with keyframes (L2), and full event videos (L3). Guided by unresolved information needs tracked in working memory, a lightweight Memory Driller locates relevant events and progressively retrieves finer-grained evidence only when necessary, stopping when the evidence is judged sufficient for the next decision or the retrieval budget is exhausted. The resulting compact evidence packet is provided to the VLM planner in a single planning call to direct a frozen vision-language-action (VLA) policy. Across five-seed evaluations on RoboMemArena, DrillMem achieves the highest task and cumulative success rates, improving task success by 5.4--11.6 percentage points over full-context and direct search-tool baselines while cutting total planning latency by 41.2\%--59.6\% and 21.7\%--64.5\%, respectively. These results show the benefits of matching memory granularity to decision needs while reducing costly planner calls.

**Key findings**

- **Finding**: DrillMem 在 RoboMemArena（26 个长程操作任务、平均每个任务 5.81 个子任务、单任务超过 1000 个控制步）上把任务成功率比全上下文与直接搜索工具基线各提高 5.4–11.6 个百分点，同时把规划延迟分别压低 41.2%–59.6% 与 21.7%–64.5%，并把提示词 token 减少 95.4% 与 86.9%。
- **Inference**: 记忆粒度应跟随「当前决策还缺什么信息」而不是预先固定，先看 L1 摘要、仍不足才下钻 L2 关键帧与 L3 完整事件视频，因此既不丢细节也不付全额检索代价。
- **Recommendation**: 照它的层级设计搭：L1 事件摘要、L2 物体与动作记录加关键帧、L3 完整事件视频，用工作记忆记录未解决的信息需求来驱动钻取；注意若每次查询都强制读 L3，任务成功率会掉 7.7 个百分点、累计成功率掉 5.1 个百分点。

**Key figures**

*Result - Overview of the DrillMem framework. Top: Memory construction and retrieval supply an Evidence Packet for single-pass VLM Planner inference and frozen VLA Policy execution. Bottom-left: The O*

![DrillMem: Progressive Retrieval over Hierarchical Memory for Long-Horizon Robotic Manipulation - result](res/2612.06747_result.png)

**Why this ranks #15**: 它把「记忆该存多细」变成按需下钻的问题：交互历史存成事件摘要、物体与动作记录加关键帧、完整事件视频三级，工作记忆跟踪尚未解决的信息需求，检索器只在必要时逐级取更细的证据，最后打包成一份证据给 VLM 规划器一次调用。在 RoboMemArena（26 个长程任务、平均每个任务 5.81 个子任务、单任务超过 1000 个控制步）上任务成功率比全上下文与直接搜索基线高 5.4–11.6 个百分点，规划延迟分别降低 41.2%–59.6% 与 21.7%–64.5%。

---

### 16. GRACE-VLA: Geometry-Guided Rapid and Adaptive Contact-Aware Execution for Flow-Matching Vision-Language-Action Models

**arXiv**: [2612.06802](https://arxiv.org/abs/2612.06802) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, flow-matching-vla, geometric-guidance, adaptive-horizon, contact-manipulation, zero-shot-transfer, Xiamen University | **Categories**: cs.AI, cs.LG, cs.RO | **Pages**: 17

**Authors**: Zhuolun Zhong; Yaolin Wang; Fengyuan Zuo; Minquan Zhang; Runchen Lin; Qixiang Jiang; Hao Li

**Affiliation**: Xiamen University

**Abstract**

> Flow-matching Vision-Language-Action (VLA) models largely address 3D grounding, fast denoising, and execution cadence in isolation: external 3D modules add latency and complicate short post-training, while few-step denoising hits a Vision-Language Model (VLM) prefill bottleneck under fixed horizons. We propose GRACE-VLA, a unified geometric guidance framework in which a single observation-only 20-step forward-kinematics anchor--learned in 3,000 frozen-VLM steps without depth encoders or flow distillation--jointly guides high-precision contact manipulation, few-step flow generation, and adaptive execution. Injected via a zero-initialized additive residual, this 3D anchor sharpens contact precision and guides few-step denoising from the first Euler step; at inference, a lightweight CPU HorizonRouterMLP reuses the same anchor with the step-1 Euler draft to shorten horizons near contact and lengthen them in free space. Across SmolVLA and $π_{0.5}$, GRACE-VLA ranks first in overall success among five baselines on $π_{0.5}$ RoboMimic with negligible head overhead and improves four-seed Square success by +5.25 pp. On ToolHang's 1.25 mm per-side clearance, zero-shot LIBERO-calibrated HorizonRouterMLP sustains +13.50 pp over fixed $h=10$ across four SmolVLA seeds while cutting VLM calls by over a third, and on default-seed Clean LIBERO $π_{0.5}$ reaches 5.52x speedup and 211.1 Hz amortized throughput at 98.25% success rate (100% on LIBERO-Long) on a single RTX 4090.

**Key findings**

- **Finding**: GRACE-VLA 在 π0.5 RoboMimic 上总成功率居五个基线之首，四种子 Square 提升 5.25 个百分点；默认种子 Clean LIBERO 达到 5.52 倍加速、211.1 Hz 摊薄吞吐与 98.25% 成功率（LIBERO-Long 上 100%），全部在单张 RTX 4090 上完成。
- **Inference**: 外部 3D 模块的价值不在深度本身，而在给接触精度提供一份可注入的几何残差——零初始化加性残差把它直接送进第一个 Euler 步，从而绕开 VLM prefill 主导的低 NFE 瓶颈（占 1-NFE chunk 运行时间的 68.3%）。
- **Recommendation**: 要给流匹配 VLA 加速就分两步：先用固定低 NFE 的 Euler 降采样把动作专家调用压掉 80%（N=2 时），再用 CPU 上的 HorizonRouterMLP 按接触情况动态调执行 horizon（ToolHang 上比固定 h=10 高 13.50 个百分点并省掉三分之一以上 VLM 调用）。

**Key figures**

*Framework - Overview of GRACE-VLA’s unified geometric guidance framework. (a) Geometric Anchoring: offline robot forward-kinematics supervision aligned to H=hmax=20 anchors contact precision from RGB ob*

![GRACE-VLA: Geometry-Guided Rapid and Adaptive Contact-Aware Execution for Flow-Matching Vision-Language-Action Models - framework](res/2612.06802_framework.png)

*Result - Architecture of GRACE-VLA (Horizon-20 ZeroLinear and HorizonRouterMLP). Four modules spanning observation encoding, once-per-chunk 3D boundary anchoring, zero-initialized additive injection,*

![GRACE-VLA: Geometry-Guided Rapid and Adaptive Contact-Aware Execution for Flow-Matching Vision-Language-Action Models - result](res/2612.06802_result.png)

**Why this ranks #16**: 它用一个几何锚点同时解掉流匹配 VLA 的三个痛点：只靠观测、20 步前向运动学学出的 3D 锚点在 3,000 步冻结 VLM 训练内训好，不需要深度编码器也不需要流蒸馏，零初始化加性残差从第一个 Euler 步就给去噪方向。结果是 π0.5 RoboMimic 上总成功率居五个基线之首，ToolHang 的 1.25 mm 单边间隙下比固定 horizon 高 13.50 个百分点，默认种子 Clean LIBERO 上达到 5.52 倍加速与 211.1 Hz 吞吐。

---

### 17. Genie Master-Harness: An Embodied Continual Harness for Persistent Multi-Robot Work

**arXiv**: [2612.06958](https://arxiv.org/abs/2612.06958) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, multi-robot, embodied-execution-protocol, continual-learning, task-continuity, agent-harness, AGIBOT Innovation (Shanghai) Technology | **Categories**: cs.RO | **Pages**: 31

**Authors**: JianHeng Song; Mingjie Pan; Yue Zhou; Sukai Wang; Runkun Ju; Xiaowei Cai; Shijie Wu; Shaowei Li; Long Zhang; Youlun Peng; Wangzheng Wang; JiangHan

**Affiliation**: AGIBOT Innovation (Shanghai) Technology Co., Ltd.; Peking University; Beihang University; Shanghai Jiao Tong University; Tongji University

**Abstract**

> Persistent robot work requires general reasoning, responsive manipulation, and reliable recovery as tasks and environments change. We present Genie Master-Harness, an embodied continual harness for persistent multi-robot work. Its Embodied Execution Protocol (EEP) provides an extensible, bidirectional interface for capability invocation, policy guidance, physical feedback, and task continuity. We co-design the guidance interface, demonstration annotations, and policy training inputs so that policies can use agent-provided spatial cues, object references, and detailed language alongside current observations. Retained task state supports coordination and resumption, while asynchronous reflection and memory consolidate execution experience for later guidance, assessment, and recovery. In RoboDojo, the agent further uses execution evidence to revise task solutions, validate candidates through re-execution, and retain supported improvements. Across six real-world tasks, Genie Master-Harness achieves 78.67% macro-averaged success versus 38.83% for a VLM-based Dual-system baseline. Object-reference conditioning raises unseen-product retrieval success from 20% to 92% after fine-tuning on 1,000 SKUs, and the EEP-based workflow reaches 60.38% success on LIBERO-Pro. On RoboDojo, the complete Genie Master-Harness execution configuration achieves 56.42% mean success across five dimensions and an overall score of 61.90. These evaluations examine the complete execution framework, its guidance mechanisms, and its application across physical and simulated task domains.

**Key findings**

- **Finding**: 6 个真实任务上 Genie Master-Harness 的宏平均成功率为 78.67%，基于 VLM 的双系统基线只有 38.83%；接入 EEP 工作流后 LIBERO-Pro 成功率从基础策略的 10.75% 提到 60.38%，RoboDojo 上五个维度平均成功率 56.42%、总分 61.90。
- **Inference**: 持久化工作的瓶颈不在单次动作能力，而在「能力调用、策略引导、物理反馈、任务连续性」四段接口能否让智能体在任务与环境变化中续上，因此 EEP 的四契约比改造策略本身更关键。
- **Recommendation**: 落地照它的协议做：把 EEP 拆成 Capability、Guidance、Feedback、Continuity 四个契约，物体引用条件化在 1,000 个 SKU 上微调后可把未见商品检索从 20% 提到 92%，并用异步反思与记忆把执行经验沉淀下来供后续引导与恢复。

**Key figures**

*Framework - Genie Master-Harness overview. Left: From action policies and dual-system control to an embodied continual harness, with EEP connecting the agent to robot capabilities. Center: Applications*

![Genie Master-Harness: An Embodied Continual Harness for Persistent Multi-Robot Work - framework](res/2612.06958_framework.png)

*Result - Genie Master-Harness architecture. EEP comprises four contracts: Capability (1), Guidance (2), Feedback (3), and Continuity (4). Guidance and Feedback specify bidirectional in- teraction bet*

![Genie Master-Harness: An Embodied Continual Harness for Persistent Multi-Robot Work - result](res/2612.06958_result.png)

**Why this ranks #17**: 它把持久多机器人作业的难点归到接口而非单个策略：具身执行协议把能力调用、策略引导、物理反馈与任务连续性做成四段双向契约，配合保留任务状态、异步反思与记忆做经验沉淀。6 个真实任务上宏平均成功率 78.67%，而基于 VLM 的双系统基线只有 38.83%；物体引用条件化在 1,000 个 SKU 上微调后把未见商品检索从 20% 提到 92%。

---

### 18. AutoStageRL: From Human Video to Long-Horizon Loco-Manipulation Across Embodiments

**arXiv**: [2612.06980](https://arxiv.org/abs/2612.06980) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, reward-generation, vlm-planner, loco-manipulation, cross-embodiment, reinforcement-learning, Mechanical and Automation Engineering | **Categories**: cs.RO | **Pages**: 8

**Authors**: Andrew Ting Yan Li; Zhelin Yang; Quentin Rouxel; Fei Chen

**Affiliation**: Department of Mechanical and Automation Engineering, The Chinese University of Hong Kong

**Abstract**

> Training a reinforcement learning (RL) policy for loco-manipulation requires an expert to shape a reward, a slow process even for a single skill. Long-horizon tasks are even harder: the expert must either write a complicated reward or divide the task into sub-tasks, write a reward for each, and keep each new reward from undoing the skills learned before it, and must redo all of it for every new robot. We present AutoStageRL, which turns one human video and a robot description into a trained policy for any type of embodiment. A vision-language model (VLM) decomposes a long-horizon task into stages (sub-tasks), reads the task's intent from the human video, and writes a reward for each stage, and one policy learns the stages in sequence on top of the robot's pretrained whole-body controller. Because 95% of the VLM's first-attempt sub-task rewards give no learning signal, two mechanisms make the generated rewards usable: reward checks reject untrainable rewards before any training, and a skill-continuity constraint keeps skills acquired in earlier stages rewarded in later stages. We show it on three types of embodiment, a quadruped manipulator (B1Z1), a humanoid (G1), and a wheeled manipulator (CURI), with one human video per task shared by all three. AutoStageRL reaches a 68.1-98.6% success rate on pick-and-lift, drawer opening, and carry-and-place, whereas Eureka-style baselines and an expert-designed reward never complete a task. With AutoStageRL, different embodiments can be taught a new task using only a human video, task observations, and a robot description.

**Key findings**

- **Finding**: 视觉语言模型写出的第一版阶段奖励有 95% 给不出学习信号；修掉后 AutoStageRL 在 9 个机器人-任务组合上成功率达 68.1%–98.6%，而 Eureka 式基线与专家设计的奖励从未完成任何一个任务。
- **Inference**: 长程任务能不能训起来取决于阶段奖励之间是否互相抵消，而不是每个阶段奖励写得好不好，所以自动检查比人工调参更适合跨本体复用。
- **Recommendation**: 复用它的两套机制：训练前先做奖励可训练性检查，把奖励权重限制在书写值的 0.5 倍到 50 倍之间、每次重调不超过 2 倍，并加技能连续性约束保证早期技能在后续阶段仍被奖励。

**Key figures**

*Framework - AutoStageRL turns one human video and a robot description into a trained RL policy. The VLM reads the task’s stages from the video and writes a reward for each. Checks reject those that cannot*

![AutoStageRL: From Human Video to Long-Horizon Loco-Manipulation Across Embodiments - framework](res/2612.06980_framework.png)

*Result - AutoStageRL. Once per task, the VLM plans the stages from the video and the robot description; plans that break a structural check or the skill-continuity constraint are returned to it. For ea*

![AutoStageRL: From Human Video to Long-Horizon Loco-Manipulation Across Embodiments - result](res/2612.06980_result.png)

**Why this ranks #18**: 它量化了「让视觉语言模型写奖励」的失败率：第一版阶段奖励有 95% 完全给不出学习信号。用奖励可行性检查与技能连续性约束把这两类缺陷自动去掉后，一条人类视频加一份机器人描述就能训出跨本体策略，在四足机械臂 B1Z1、人形 G1 与轮式机械臂 CURI 三种本体上共享同一条视频，9 个机器人-任务组合成功率达 68.1%–98.6%，而 Eureka 式基线与专家手写奖励一个任务都没完成。

---

### 19. Robot morphology bridges task intent and robot-native action for embodied intelligence

**arXiv**: [2612.07456](https://arxiv.org/abs/2612.07456) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, cross-embodiment, morphology-representation, zero-shot-transfer, robot-foundation-model, large-scale-dataset, School of Artificial Intelligence | **Categories**: cs.AI | **Pages**: 24

**Authors**: Yunpeng Wang; Yichao Cao; Zhongze Wu; Yi Chen; Ming Zeng; Keke Huang; Hongyan Xu; Xi Lin; Haifeng Li; Kehua Guo; Shan You; Chang Xu

**Affiliation**: School of Artificial Intelligence, Central South University; Department of Industrial Engineering and Decision Analytics, The Hong Kong University of Science and Technology; School of Electrical and Information Engineering, Tianjin University; School of Automation, Central South University; School of Computer Science, Shanghai Jiao Tong University

**Abstract**

> A policy trained on one robot often needs new demonstrations when the arm or gripper changes. We introduce EmbodiX, to our knowledge the first framework enabling zero-shot control of unseen robot embodiments through large-scale morphology-representation pretraining. We also develop EmbodiVerse-110K, the first large-scale robot-morphology dataset purpose-built for cross-embodiment generalization, comprising 110,602 traceable configurations. EmbodiX converts standard robot descriptions into reusable representations, translating shared task intent into body-feasible, robot-native actions without target-body demonstrations or parameter updates. Across 16 backbone-action-head combinations, performance improves across data regimes, with larger gains when target-body data are scarce or absent. Zero-shot success rises from 8.1% to 44.8% in six-to-seven-degree-of-freedom end-effector-space transfer and from 11.6% to 38.5% across 36 unseen arm-gripper combinations. These results show that a policy can use a description of the target robot to adapt its actions to a different arm or gripper.

**Key findings**

- **Finding**: EmbodiVerse-110K 包含 110,602 个可追溯构型，由 602 份真实机器人描述解析并生成 100,000 个物理约束变体，含 1.62 百万条相邻轴关系与约 693,000 条标注；EmbodiX 在 16 种骨干与动作头组合上均有提升。
- **Inference**: 跨本体迁移的瓶颈是「同一个任务意图如何映射到不同身体」，所以把机器人描述转成带类型约束的运动学图并大规模预训练表示，比逐本体重采演示更划算——预训练规模越大，微调越省数据。
- **Recommendation**: 想做跨本体迁移可复用它的规模律：评估规模从 1 万扩到 10 万时，四个留出本体的 30 次试验成功数分别从 3 涨到 16、2 涨到 14、0 涨到 9、6 涨到 21；目标本体数据越少收益越大，10 样本下成功率从 14.2% 提到 36.5%。

**Key figures**

*Result - EmbodiX framework for morphology-aware policy learning. a, Framework overview. Standard robot descriptions and current state are converted into a typed morphology graph. Node, edge and global e*

![Robot morphology bridges task intent and robot-native action for embodied intelligence - result](res/2612.07456_result.png)

**Why this ranks #19**: 它把机器人形态本身变成可迁移的表示：标准机器人描述被解析成带类型约束的运动学图，配套 110,602 个可追溯构型的大规模数据集 EmbodiVerse-110K 做预训练，让策略不看目标本体的演示也能输出身体可行的动作。6 到 7 自由度的末端执行器空间迁移零样本成功率从 8.1% 提到 44.8%，36 种未见手臂-夹爪组合上从 11.6% 提到 38.5%。

---

### 20. A Simple World Action Model

**arXiv**: [2612.07966](https://arxiv.org/abs/2612.07966) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, world-action-model, frozen-encoder, behavior-cloning, hardware-acceleration, real-robot, UCSD | **Categories**: cs.CV, cs.RO | **Pages**: 10

**Authors**: Haodong Li; Shaoteng Liu; Wei Huang; Tianyu Wang; Chongjian Ge; Shuai Yang; Chenzhi Liu; Zanyi Wang; Xi Chen; Xiaojuan Qi; Yukang Chen; Zhe Lin

**Affiliation**: UCSD; Adobe

**Abstract**

> World action models (WAMs) use visual world modeling to guide action prediction from current observations. In the setting of next-action-chunk prediction on tasks seen during training, existing WAMs often use downstream visual fine-tuning, future imagination, and iterative action denoising to turn pretrained vision models into robot policies. But are these mechanisms necessary? We show that good pretrained visual features suffice. We introduce FAR (feature-to-action regression), a simple and fast WAM recipe that regresses actions directly from frozen visual features using only an $L_1$ loss. It generates action chunks in one forward pass without future imagination and keeps the vision backbones fixed during training. We implement FAR with seven pretrained visual encoders and evaluate it on LIBERO, RoboTwin 2.0, and real-world conveyor grasping tasks. Our best configurations achieve 98.50% success on LIBERO and 93.00% on RoboTwin 2.0, comparable to leading WAMs. On real-world conveyor grasping tasks, FAR achieves 60% success at 6.0 cm/s, compared with 0% for FastWAM and $π_{0.5}$. Thanks to FAR's algorithmic simplicity and hardware acceleration, our fastest configurations achieve median H100 latencies of 5.70 ms on LIBERO and 5.72 ms on RoboTwin 2.0 (I/O excluded). To our knowledge, in this setting, FAR is one of the simplest and fastest (when hardware accelerated) WAM recipes to date, with highly competitive performance. Project page: https://haodong2000.github.io/FAR/

**Key findings**

- **Finding**: FAR 只用冻结视觉特征加 L1 损失直接回归动作块，LIBERO 平均成功率 98.50%（LaWAM 98.80%、FasterWAM 98.75%），RoboTwin 2.0 平均 93.00%（ImageWAM 93.45%），H100 上中位延迟 5.70 毫秒与 5.72 毫秒（不含 I/O）。
- **Inference**: 对训练中已见任务的下一动作块预测，世界模型那套「视觉微调加未来想象加迭代去噪」机制并非必要——预训练特征里的空间与语义信息配直接回归已经足够，这让 WAM 的复杂度降到行为克隆的量级。
- **Recommendation**: 想快速拿一个可用的世界动作模型就照做：冻结骨干、只训动作头、用 L1 回归动作块（LIBERO 上 H=16、RoboTwin 2.0 上 H=32）；但真机差距明显——传送带 6.0 cm/s 下 FAR 成功 60%，而 FastWAM 与 π0.5 的 20 次试验全部失败。

**Key figures**

*Framework - What does a strong WAM need for next-action-chunk prediction on tasks seen during training? Good pretrained visual features suffice. (A) WAMs built on pretrained vision models often use down*

![A Simple World Action Model - framework](res/2612.07966_framework.png)

*Result - Overview of FAR. FAR combines a frozen pretrained vision model with an action model trained from scratch. The vision model extracts multi-layer features from the current observation. The act*

![A Simple World Action Model - result](res/2612.07966_result.png)

**Why this ranks #20**: 它用一个反证把世界动作模型简化到行为克隆的量级：预训练视觉特征已经够用，不需要下游视觉微调、不需要未来想象、也不需要迭代动作去噪，只用一个 L1 损失从冻结特征直接回归动作块。7 种预训练视觉编码器里最好的配置在 LIBERO 达 98.50%、RoboTwin 2.0 达 93.00%，H100 上中位延迟 5.70 毫秒与 5.72 毫秒，真机传送带 6.0 cm/s 下成功率 60% 而 FastWAM 与 π0.5 是 0%。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- world_embodied axis final count: 20
- Wild-cards in this axis: 0
- Figure assets: 2026-12-07/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-07_world_embodied_entry.md`.
