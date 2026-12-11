# Mine Arxiv Daily Digest - 2026-12-11 (具身智能与世界模型 Axis, 20 papers)

**Generated**: 2026-12-11 23:00 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-12-10 (announced 2026-12-11 01:00 UTC)

**Batch window**: 2026-12-06T19:00:00Z .. 2026-12-10T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: world_embodied (20 papers, base 15, cap 20)

**Directions**: world_model (7), embodied_ai (13)

**Selection**: 20 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 世界模型、学习型模拟器与具身智能，含移动操作、人形控制、触觉反射、VLA 策略与面向具身任务的强化学习

**Wild-card**: 0 篇 —— world_model 85 篇、embodied_ai 325 篇够格候选都远超本轴 20 个席位，本轴已撞到 axis 上限 20，没有启用任何补位名额，且有 29 篇 rel≥9 因上限与让位约束落选。

本轴 20 篇超 base 15 五篇，并**撞到 axis 上限 20**：world_model 7 篇（基准 7）、embodied_ai 13 篇（基准 8，超 5）。embodied_ai 有 29 篇 rel≥9 供给、拿到 13 篇，落选 16 篇，是本轮最大的方向；world_model 的 5 篇 rel≥9 全部入选，另补 2 篇 rel8 才够基准。

---

## 世界模型与学习型模拟器 · `world_model` (7 papers)

7 篇主线是「世界模型能否当规划器」。WorldRehearsal 把世界推理与记忆从视觉生成中拆出、用冻结视频模型承载，五个骨干上导航 +31.84 分、场景重访 +36.92 分。评测：VidPhysOracle 用物理模拟 oracle 轨迹评测 7 个开源视频/世界模型；DriveVerse 的 90 个 Waymo 场景基准里，八种驾驶策略成功率只有 20% 到 50%。自监督：LTA 把潜在动作表示为正交矩阵作为注意力中的相对变换，组合性自发涌现；MIRAI 在约 1,400 小时视频上自监督预训练并以 MBR 解码做未来边缘化，LIBERO 成功率 98.8%、真机 85.0%。加速与诊断：JoLI 联合生成 RGB 视频与 LiDAR 距离图且推理不需 LiDAR，FVD 59、ADE 降 43%；免训练诊断定位少步推理的三种失效机制，修正后 LingBot-VA 成功率 88.6%。

### 1. VidPhysOracle: Benchmarking Video World Models Against Physically Grounded Futures

**arXiv**: [2612.11319](https://arxiv.org/abs/2612.11319) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, video-world-model-benchmark, physical-consistency-score, sim-to-real-appearance-transform, rigid-soft-fluid-dynamics, physics-aware-post-training, Shanghai Jiao Tong University | **Categories**: cs.CV | **Pages**: 46

**Authors**: Yihan Su; Yuhao Quan; Xiaoyu Xiao; Haoran Zhang; Xubo Yang; Tao Huang; Wei Li

**Affiliation**: Shanghai Jiao Tong University; Independent Researcher

**Abstract**

> Recent video generation and world models can synthesize visually compelling futures, yet their ability to capture real-world physics remains unclear. Existing physics evaluations largely rely on hand-crafted rules or learned judges, requiring the evaluator to infer what should physically happen. We introduce VidPhysOracle, a benchmark and physically grounded video dataset that evaluates generated futures against oracle trajectories produced by physical simulation. Rather than asking whether a video merely looks physically plausible, VidPhysOracle measures how closely its dynamics match a known physical evolution. The dataset covers diverse rigid-body, deformable/soft-body, and fluid systems with controlled initial conditions and corresponding simulated futures. To reduce the simulation-to-real visual gap, we construct physics-preserving photorealistic videos through appearance transformation while retaining the underlying geometry and motion. We further introduce a reference-based unified physical consistency score to quantify dynamic agreement beyond pixel-level similarity, and benchmark seven representative open-source video and world models under identical initial conditions. Beyond evaluation, VidPhysOracle provides physically valid future trajectories for physics-aware fine-tuning and post-training, enabling existing video models to improve physical consistency. Overall, VidPhysOracle offers a unified framework for evaluating, diagnosing, and improving the physical capabilities of video world models.

**Key findings**

- **Finding**: 数据集含 12 个场景族，分属刚体、软体、液体与气体四类，软体覆盖 1D 绳、2D 布与 3D 体；7 个开源视频与世界模型在相同初始条件下被统一评测。
- **Inference**: 用仿真 oracle 轨迹替代人工规则与学习式评判器，评估者不必再推断“应该发生什么物理”，物理一致性的判定因此可以量化并复现。
- **Recommendation**: 评估视频世界模型的物理一致性时应优先用带 oracle 轨迹的基准，并同时报告外观变换前后的分数，把渲染质量与动力学质量分开看。

**Key figures**

*Framework - Benchmark overview. The benchmark comprises three stages. Left: a three-layer Domain-Specific Language (DSL) separates reusable object templates, scenario composition, and scene-level render*

![VidPhysOracle: Benchmarking Video World Models Against Physically Grounded Futures - framework](res/2612.11319_framework.png)

*Result - Scenario examples. Representative frames from the twelve families, grouped into rigid-body, soft-body, liquid, and gas dynamics; each column contains three scenarios.*

![VidPhysOracle: Benchmarking Video World Models Against Physically Grounded Futures - result](res/2612.11319_result.png)

**Why this ranks #1**: 用物理仿真产出的 oracle 轨迹做参照，把“看起来合理”换成“动态是否与已知物理演化吻合”；数据覆盖 12 个场景族（刚体、软体、液体、气体，软体含 1D 绳、2D 布、3D 体），在相同初始条件下评测 7 个开源视频与世界模型，并用外观变换把仿真视频转成写实视频，因此在本 direction 内排到首位。

---

### 2. WorldRehearsal: A Training-Free Agent System for Control and Memory in Video World Models

**arXiv**: [2612.13168](https://arxiv.org/abs/2612.13168) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, training-free-agent-harness, video-world-model-control, persistent-world-memory, reference-to-video-conditioning, scene-revisit-consistency, Peking University | **Categories**: cs.CV | **Pages**: 23

**Authors**: Yangbo Bian; Donghai Hong; Jiayi Zhou; Yaodong Yang; Juntao Dai; Jiaming Ji; Boyuan Chen

**Affiliation**: Peking University; Physis AI

**Abstract**

> World models aim to simulate environments that respond to actions and remain coherent over time. Yet pretrained video models face a trade-off between visual fidelity and their ability to follow instructions reliably and preserve scene consistency over long interactions. We introduce WorldRehearsal, a training-free agent system that separates world reasoning and memory from visual generation. The system harness interprets instructions, plans motion, and maintains a persistent world state, while a frozen video model synthesizes visual observations. Visual references and prompts convey the agent's plans and memory to the generator, whose outputs inform subsequent interactions. Across five backbones, WorldRehearsal achieves average improvements of 31.84 pts in navigation and 36.92 pts in scene revisits, while largely preserving average image quality. These results demonstrate its ability to enhance control and memory across diverse pretrained world models without additional training.

**Key findings**

- **Finding**: 5 个冻结骨干（1.3B、5B、22B）在每组 158 个 WBench 任务与 100 个 WorldMark 任务上，平均导航提升 15.89 分、WorldMark 四族导航均值提升 47.78 分、Revisit-Z 提升 65.51 分，报告共九项控制、记忆与画质指标。
- **Inference**: 把世界推理与记忆外置到 agent harness 后，冻结的参考图到视频模型只需消费条件就能被“导演”，说明控制瓶颈在接口而不在生成器权重。
- **Recommendation**: 想提升现成视频世界模型的指令跟随与场景一致性时，应先试外置 agent 加持久记忆，而不是重新训练生成器权重。

**Key figures**

*Framework - Performance of WorldRehearsal across video genera- tion backbones. WorldRehearsal integrates an external agent har- ness with compatible pretrained video generators, translating task instruc*

![WorldRehearsal: A Training-Free Agent System for Control and Memory in Video World Models - framework](res/2612.13168_framework.png)

*Result - Overview of WorldRehearsal. The agent maintains structured world state and persistent memory to guide a frozen world model, whose generated observations inform subsequent interactions. This*

![WorldRehearsal: A Training-Free Agent System for Control and Memory in Video World Models - result](res/2612.13168_result.png)

**Why this ranks #2**: 冻结 5 个视频生成骨干（含 1.3B、5B、22B 模型）的权重，只靠推理期的外部 agent harness 维持结构化世界状态与持久记忆；在 158 个 WBench 任务与 100 个 WorldMark 任务上导航提升 15.89 分、WorldMark 四族导航均值提升 47.78 分、回访一致性提升 65.51 分，是“免训练改造世界模型”的代表。

---

### 3. Self-Supervised Camera-Controllable World Models with Latent Transform Attention

**arXiv**: [2612.15909](https://arxiv.org/abs/2612.15909) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, latent-action-learning, camera-controllable-video, novel-view-synthesis, orthogonal-matrix-actions, self-supervised-world-model, Seoul National University | **Categories**: cs.AI, cs.CV | **Pages**: 31

**Authors**: Youngjoon Jeong; Hyunwoo Ryu; Jinwoo Kim; Thomas W. Mitchel; Floor Eijkelboom; Gihoon Kim; Takeru Miyato; Vincent Sitzmann; Taesup Kim

**Affiliation**: Seoul National University; Massachusetts Institute of Technology; KAIST; Reactor; University of Amsterdam

**Abstract**

> Latent actions learned from unlabeled video are a promising alternative to action labels for training controllable video world models. However, a latent action only relates a pair of views, so a set of latent actions can be locally sound yet globally unsound: each is valid for its own pair of views, but together they may not correspond to any globally consistent whole. Recent methods address this by regularizing latent actions to be compositional, but such regularization is often too strict and does not necessarily make the model exploit this structure. We instead let compositionality emerge from the way the model uses latent actions. To this end, we introduce Latent Transform Attention (LTA), which represents latent actions as orthogonal matrices and uses them inside attention as relative transformations between views. In this way, reconstruction itself depends on compositions of latent actions, which encourages compositionality without explicit regularization. We learn compositional, order-dependent actions through novel view synthesis with only a reconstruction loss and transfer them to a pretrained video diffusion model to train the camera-controllable video world model. Across novel view synthesis and video world models, LTA controls camera motion more accurately than prior latent action models, with larger gains for more views and longer videos than seen in training. It is also competitive with conditioning on estimated SE(3) camera poses, suggesting that an explicit SE(3) parameterization may not be required.

**Key findings**

- **Finding**: LTA 用 192 帧、13 个上下文视图生成视频，是 64 帧训练视界的 3 倍，30° 的 RRA/RTA/AUC 与 FVD 均最优；SO(16) 块的 30° AUC 为 58.3%，SO(2) 只有 51.2%。
- **Inference**: 去掉显式复合损失时复合准确率 Hit@1 为 70.6%，与加回复合损失的 78.3% 相比反而更好，因为后者把 30° 的 RRA/RTA/AUC 从 97.4/85.8/58.3 拉低到 96.8/83.5/54.5，复合指标高并不等于迁移强。
- **Recommendation**: 学自监督隐式动作时先问模型是否真的用到了复合结构，不要把复合准确率当唯一优化目标，并优先用非交换的 SO(16) 块而非 SO(2)。

**Key figures**

*Framework - Overview. (a) An encoder maps a pair of views to a latent action, which is expressed as an orthogonal matrix. The encoder is trained through novel view synthesis, where the decoder uses thes*

![Self-Supervised Camera-Controllable World Models with Latent Transform Attention - framework](res/2612.15909_framework.png)

*Result - NVS Pose Transfer with More Context Views. RRA, RTA and AUC at 30◦with 1–31 context views, averaged over four datasets. The dashed line marks the five views used in training.*

![Self-Supervised Camera-Controllable World Models with Latent Transform Attention - result](res/2612.15909_result.png)

**Why this ranks #3**: 把隐式动作表示成正交矩阵并作为注意力中的帧间相对变换使用，让重建本身依赖动作复合，从而无需显式复合正则；视频世界模型在 192 帧（训练视界 64 帧的 3 倍）生成上的 30° RRA/RTA/AUC 全部最优，并与 SE(3) 相机位姿条件化达到相当水平。

---

### 4. Think Like Doctor Strange: Marginalizing over Imagined Futures in Latent World-Action Models

**arXiv**: [2612.16972](https://arxiv.org/abs/2612.16972) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-action-model, test-time-future-marginalization, minimum-bayes-risk-decoding, latent-vae-space, self-supervised-video-pretraining, Hong Kong Baptist University | **Categories**: cs.CV | **Pages**: 15

**Authors**: Jiayi Zhou; Zuntao Liu; Xiuying Wang; Sifeng Shang; Chenyu Lin; Kaiyang Zhou

**Affiliation**: Hong Kong Baptist University; Beijing University of Posts and Telecommunications

**Abstract**

> World-action models (WAMs), which predict futures to guide robot control, mostly rely on extensive action supervision and condition action prediction on a single sampled future that is vulnerable to errors. We introduce MIRAI, a latent WAM that marginalizes over multiple latent futures for action prediction and is pretrained in a self-supervised way on about 1,400 hours of video without using action labels. Specifically, MIRAI consists of a latent action model and a video world model, which are jointly trained for future reconstruction in the latent VAE space. Moreover, we propose a test-time future marginalization scheme based on the Minimum Bayes Risk decoding for estimating the marginal latent action distribution. MIRAI achieves an average success rate of 98.8% on LIBERO, outperforming leading baselines such as $π_{0.5}$ and LingBot-VA, and attains success rates of 79.3% on LIBERO-Plus and 85.0% in real-world manipulation. On CALVIN ABC-D, future marginalization increases the average number of completed consecutive tasks from 3.73 to 4.34.

**Key findings**

- **Finding**: MIRAI 在约 1,400 小时无动作标签视频上自监督预训练，用 MBR 解码在测试时对多个潜在未来做边缘化；LIBERO 平均成功率 98.8%、LIBERO-Plus 79.3%、真实操作 85.0%。
- **Inference**: 用边缘化替代“采一个未来再照着做”，把单次采样误差摊平到分布上，这解释了它为何在 CALVIN ABC-D 上把平均连续完成任务数从 3.73 提到 4.34。
- **Recommendation**: 采用世界动作模型做控制时应优先在测试时对多个想象未来做边缘化解码，并单独汇报 CALVIN 这类长程连续任务指标。

**Key figures**

*Framework - Concept of test-time future marginalization in MIRAI. A latent action model (LAM), treated as an inverse dynamics model (IDM), maps multiple predicted futures to latent actions. Minimum Baye*

![Think Like Doctor Strange: Marginalizing over Imagined Futures in Latent World-Action Models - framework](res/2612.16972_framework.png)

*Result - Overview of MIRAI’s two-stage training. Stage 1 (top): We jointly pretrain the video DiT and LAM on action-free videos in the latent space of a frozen VAE. The IDM infers latent actions, and*

![Think Like Doctor Strange: Marginalizing over Imagined Futures in Latent World-Action Models - result](res/2612.16972_result.png)

**Why this ranks #4**: 在约 1,400 小时不含动作标签的视频上自监督预训练，测试时用 Minimum Bayes Risk 解码对多个潜在未来做边缘化，再由隐式动作模型反解动作；LIBERO 平均成功率 98.8%、LIBERO-Plus 79.3%、真实操作 85.0%，CALVIN ABC-D 平均连续完成任务数从 3.73 升到 4.34。

---

### 5. Boosting Driving World Models with LiDAR Supervision

**arXiv**: [2612.17126](https://arxiv.org/abs/2612.17126) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, lidar-supervised-driving-world-model, joint-rgb-lidar-generation, ray-cross-modal-attention, trajectory-aligned-adaln, zero-shot-dataset-transfer, Valeo.ai | **Categories**: cs.AI, cs.CV | **Pages**: 30

**Authors**: Stéphane Eilles-Chan Way; Nicolas Sereyjol-Garros; Renaud Marlet; Nermin Samet; Victor Besnier

**Affiliation**: Valeo.ai; École Polytechnique, Institut Polytechnique de Paris; LIGM, CNRS, Univ Gustave Eiffel, ENPC, Institut Polytechnique de Paris

**Abstract**

> Driving world models have made significant progress in generating realistic future frames conditioned on ego vehicle actions. Effective approaches rely on image-derived geometric supervision, however, overlook accurate $360^\circ$ LiDAR measurements available in many autonomous driving settings. We introduce JoLI, to the best of our knowledge, the first open driving world model that jointly generates RGB videos and LiDAR range images. Our dual-stream architecture uses ray-based cross-modal attention to leverage LiDAR measurements for improved video generation, without requiring LiDAR observations at inference. We further propose trajectory-aligned AdaLN with raxel-based conditioning for spatially explicit motion guidance and a ray-local coordinate system for cross-modal geometric alignment. Extensive experiments show state-of-the-art video quality and trajectory adherence on nuScenes, achieving an FVD of 59 and reducing mean ADE by 43% compared with the strongest competing baseline. Our method also demonstrates strong zero-shot generalization across driving datasets, and competitive LiDAR generation. Code is available at https://github.com/stephecw/JoLI.

**Key findings**

- **Finding**: JoLI 用双流架构联合去噪 RGB 潜变量与 LiDAR 潜变量，nuScenes 上 FVD 达 59，相对最强基线平均 ADE 降低 43%；在 Waymo Open Dataset 上 ADE 降低 22%、FVD 降低 34%。
- **Inference**: 把 LiDAR 只当训练期几何监督而推理期不需输入，等于用一次性成本换到更准的轨迹贴合与跨数据集泛化。
- **Recommendation**: 做驾驶世界模型时应优先在训练期引入 LiDAR 几何监督并配轨迹对齐的 AdaLN，而不是让推理期直接依赖深度传感器。

**Key figures**

*Framework - Geometry-aware video world models. Existing models generate RGB videos alone or with front-view pseudo-depth su- pervision while JoLI uses 360° LiDAR geometry to improve video generation via*

![Boosting Driving World Models with LiDAR Supervision - framework](res/2612.17126_framework.png)

*Result - Joint RGB-LiDAR generation at inference. Two LoRA-adapted streams of the same video backbone denoise RGB latents, conditioned on the initial-frame latent c0, and noisy LiDAR latents. Traject*

![Boosting Driving World Models with LiDAR Supervision - result](res/2612.17126_result.png)

**Why this ranks #5**: 首个同时生成 RGB 视频与 LiDAR 深度图的开放驾驶世界模型，用射线式跨模态注意力在训练期借用 360° LiDAR 几何、推理期却不需要 LiDAR 观测；nuScenes 上 FVD 59、相对最强基线平均 ADE 降 43%，并对其他驾驶数据集零样本泛化，因此在本 direction 内居前。

---

### 6. Diagnose Before You Distill: Few-Step World-Action Models Without Training

**arXiv**: [2612.17052](https://arxiv.org/abs/2612.17052) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-action-model, few-step-distillation, inference-time-failure-diagnosis, training-free-correction, guidance-calibration, Harvard University | **Categories**: cs.LG, cs.RO | **Pages**: 43

**Authors**: Zihan Su

**Affiliation**: Harvard University

**Abstract**

> World-action models (WAMs) use iterative denoising to predict future observations and generate robot actions. Distillation accelerates inference, but how much of the performance lost under step reduction can be recovered without additional training? Across four WAMs on RoboTwin 2.0, two steps per denoiser reduce average task success by at most 2.9 percentage points. On LIBERO, even single-step configurations lose at most 1.4 points. Larger losses emerge at one step on RoboTwin. Through controlled experiments, we identify three failure mechanisms in LingBot-VA and Fast-WAM: video-to-action conditioning mismatch, excessive single-step classifier-free guidance, and velocity miscalibration at the pure-noise endpoint. Training-free corrections recover up to 96% of the lost performance without additional network evaluations. Corrected LingBot-VA achieves 88.6% task success in randomized scenes with a 10.3x inference speedup over its released configuration, outperforming the Flash-WAM distilled student by 4.6 percentage points. The same conditioning correction improves the student itself by 4.3 points. Our results motivate diagnosing inference-time failures before distillation and show that correcting these failures can also benefit distilled models.

**Key findings**

- **Finding**: 每步降到两步时，RoboTwin 2.0 上平均任务成功率最多降 2.9 个百分点、LIBERO 上最多降 1.4 点；只做“重新加噪并改标签”就把 LingBot-VA 单步成功率从 80.5% 提到 91.1%，恢复 81% 的损失。
- **Inference**: 免训练修正最高挽回 96% 的性能损失，且残余噪声解释了单步损失的 65%（95% 置信区间 58%–74%），说明少步推理的瓶颈主要是推理期条件与噪声标定而非生成能力上限。
- **Recommendation**: 评测蒸馏学生时应与“少步但已修正”的基线对比，不要只用直接截断步数作对照；本工作全程只在仿真中验证。

**Key figures**

*Framework - Diagnose before you distill. Top: three single-step failure mechanisms in a sequential video-action WAM, together with*

![Diagnose Before You Distill: Few-Step World-Action Models Without Training - framework](res/2612.17052_framework.png)

*Result - Video-to-action conditioning in LingBot-VA with one video step. Top: the released code passes the one-step estimate to*

![Diagnose Before You Distill: Few-Step World-Action Models Without Training - result](res/2612.17052_result.png)

**Why this ranks #6**: 在 RoboTwin 2.0 与 LIBERO 上系统拆解少步推理的损失来源，定位视频到动作的条件失配、单步 CFG 过强与纯噪声端点的速度标定失准三类机制；免训练修正最多挽回 96% 的损失，修正后的 LingBot-VA 在随机化场景达 88.6% 成功率，比蒸馏学生高 4.6 个百分点。

---

### 7. DriveVerse: Agentic Driving World Modeling for Generation, Simulation and Evaluation

**arXiv**: [2612.17071](https://arxiv.org/abs/2612.17071) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, agentic-scenario-generation, closed-loop-driving-simulation, multi-view-video-generation, vlm-subagent-orchestration, safety-critical-benchmark, Peking University | **Categories**: cs.AI, cs.RO | **Pages**: 13

**Authors**: Tianyi Yang; Chenjin Wang; Zexuan Wen; Tiangang Luo; Tianle Chen; Zihan Zhou; Jun Gao; Wenzheng Chen

**Affiliation**: Peking University; Beijing University of Posts and Telecommunications; Sichuan University; University of Michigan; NVIDIA

**Abstract**

> Controllable video generation synthesizes high-fidelity driving views, offering a promising foundation for interactive driving simulation. However, traffic events and participant behavior remain encoded in externally supplied layouts and trajectories rather than generated autonomously as the world evolves. We introduce DriveVerse, an agentic driving world model that autonomously constructs safety-critical scenarios and supports closed-loop interaction with driving policies. Built around a shared harness, DriveVerse integrates VLM-based subagents, a traffic execution layer, and a controllable multi-view video generator. Its inner interaction loop couples event composition, online actor control, state updates, and multi-view synthesis, while its outer refinement loop uses reference-grounded solvability assessment and experience memory to guide scenario construction. Using this framework, we construct the DriveVerse Benchmark of 90 Waymo-grounded scenarios featuring compound traffic conflicts, each supported by a successful reference rollout. Across 720 closed-loop rollouts, eight driving-policy configurations achieve success rates of only 20--50%, exposing substantial capability gaps. Further experiments validate targeted online actor control, reference-policy competence, and experience-guided scenario refinement. Our pipeline and benchmark will be publicly released.

**Key findings**

- **Finding**: DriveVerse 构造了 90 个基于 Waymo 的安全攸关场景（80% 含多事件），在 720 次闭环 rollout 中 8 种驾驶策略配置成功率只有 20%–50%，其中 465 次为失败、占 64.58%。
- **Inference**: 把交通事件与参与者行为交给世界模型自主演化而非外部喂布局与轨迹，才能暴露出策略在复合冲突下的真实上限。
- **Recommendation**: 评测驾驶策略时应使用闭环、事件可组合的场景基准，并同时报告碰撞率等多项结果指标而非只看成功率。

**Key figures**

*Framework - Controllable safety-critical scenario generation with DriveVerse. (a) The example scenario combines vehicle insertion and crossing events with controlled timing to construct a driving challe*

![DriveVerse: Agentic Driving World Modeling for Generation, Simulation and Evaluation - framework](res/2612.17071_framework.png)

*Result - Multi-view observation comparison. DriveVerse (a) and CARLA (b) visualize the same traffic scenario, highlighting differences in vehicle appearance, road textures, and surrounding vegetation*

![DriveVerse: Agentic Driving World Modeling for Generation, Simulation and Evaluation - result](res/2612.17071_result.png)

**Why this ranks #7**: 用 VLM 子代理、交通执行层与可控多视角视频生成器组成 agentic 驾驶世界模型，让交通事件与参与者行为随世界自主演化；其 90 个基于 Waymo 的安全攸关场景在 720 次闭环 rollout 中让 8 种驾驶策略配置的成功率只有 20%–50%，是本 direction 里少见的自建闭环评测。

---

## 具身智能与机器人学习 · `embodied_ai` (13 papers)

13 篇集中在「程序化知识与接触」。程序化知识：PhysHow 让 coding agent 写出场景与物理规则并通过 fail-to-pass 校验，得到 500 个环境，π0.5 成功率 0% 升到 14.5%。诊断：APE 用三个基于现成 VLM 的 agent 跟踪夹爪、物体状态与接触并融合诊断，RoboCasa365 上 F1 提升 28.5 点；Expert-Inversion Prior 从专家反演起点学先验，12 个仿真任务成功率 +25.5 点；BEEP 从 RGB 预测实体的度量 3D 信念分布，十三个基准领先十二个。接触与真机：FlashVLA 用 Wiener 门控 RGB 流加 50Hz 事件体素，高速拦截抓取成功 92.4±7.3%。迁移与效率：OpenSauce 把机器人经验蒸馏成平台无关的 skill，sim-to-real 30.0% 升到 89.4%；MiDiVLA 从互联网视频自监督学潜动作，SimplerEnv 52.1% 升到 64.6%；WM4VLA 用世界模型先预测执行观测再规划，单卡 RTX 4090 上延迟降到 31.3 毫秒。

### 8. Agentic Progress Estimation for Robotic Tasks

**arXiv**: [2612.13848](https://arxiv.org/abs/2612.13848) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, progress-estimation, failure-diagnosis, multi-perspective-vlm-agents, recovery-skill-library, rollout-curation, KAIST | **Categories**: cs.CV, cs.RO | **Pages**: 25

**Authors**: Minha Lee; Jonghoon Lee; Byungwoo Jeon; Seong Hyeon Park; Jinwoo Shin

**Affiliation**: KAIST; Ajou University; RLWRLD

**Abstract**

> Robot foundation models have achieved remarkable progress in robotic manipulation, yet they often do not verify whether their actions produce the intended effects. Agentic harnesses address this by monitoring execution with an external progress estimator and intervening upon failure. However, existing estimators infer progress from the overall appearance of the scene, which makes them unreliable when an action fails, and reduce it to a single scalar that cannot help the harness diagnose when, why, and where to resume. To address these limitations, we propose Agentic Progress Estimation (APE), a novel framework that estimates progress more accurately and extends it to a structured progress state capturing failure timing (When), type (Why), and re-entry point (Where). Our key insight is that accurate progress estimation requires verifying the physical effects of robot motion from multiple specialized perspectives, and deviations from the expected effects provide the diagnosis. Specifically, we introduce three agents, built on off-the-shelf vision-language models (VLMs), that track gripper motion, object states, and physical contact. APE then coordinates these agents and fuses their evidence, grounding both progress and diagnosis rather than merely predicting them from fragmentary observations. In our experiments on RoboCasa365, APE demonstrates significant improvements in failure diagnosis and recovery, such as up to 28.5 points in diagnosis F1 over the strongest baseline and a relative improvement of 70% in the success rate of a recent robot foundation model without any training. Furthermore, we show that APE can even curate a policy's own rollouts for training by weighting each segment with its progress gain, boosting the success rate by 37% in simulation and 60% on a real robot.

**Key findings**

- **Finding**: APE 用三个基于现成 VLM 的代理分别跟踪夹爪运动、物体状态与物理接触，在 RoboCasa365 上诊断 F1 最多高出最强基线 28.5 分，并把 GR00T N1.5 的成功率从 24.3% 提到 41.4%。
- **Inference**: 进度估计必须从多个专门视角验证机器人动作的物理效果，而偏离预期之处本身就是“何时、何因、何处”诊断的来源。
- **Recommendation**: 搭建机器人代理框架时不要用单一标量进度估计器，应让诊断输出可定位的失败时刻、类型与重入点，并直接用它筛选自身 rollout 做训练。

**Key figures**

*Framework - Overview of APE and its use. (a) Specialized agents track gripper motion, object states, and physical contact, and their evidence is fused into a structured progress state. (b) This state en*

![Agentic Progress Estimation for Robotic Tasks - framework](res/2612.13848_framework.png)

*Result - Multi-perspective progress tracking and fusion at one decision step. APE estimates the progress of the ac- tive subtask with three VLM agents and fuses their outputs. ①Gripper-Centric Tracki*

![Agentic Progress Estimation for Robotic Tasks - result](res/2612.13848_result.png)

**Why this ranks #8**: 用三个现成 VLM 代理分别跟踪夹爪运动、物体状态与物理接触，把进度从单一标量升级为含失败时机、类型与重入点的结构化状态；在 RoboCasa365 上诊断 F1 最多高出最强基线 28.5 分，使 GR00T N1.5 的成功率从 24.3% 升到 41.4%，且完全无需训练。

---

### 9. SoLO: Single-lookahead Latent Humanoid cOntroller for Robust Trajectory Tracking

**arXiv**: [2612.14127](https://arxiv.org/abs/2612.14127) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, humanoid-trajectory-tracking, latent-skill-prior, sparse-reward-robustness, speed-calibration, interface-design, University of Waterloo | **Categories**: cs.AI, cs.GR, cs.RO | **Pages**: 19

**Authors**: Yuhao Chen; Yifeng Xu

**Affiliation**: University of Waterloo; Independent Researcher

**Abstract**

> Recent advances in latent humanoid control have enabled high-level skills such as playing tennis and soccer, yet trajectory tracking, reproducing a target path at a commanded speed, remains underexplored for latent policies. Existing interfaces either command explicit speeds, which leave the path unspecified and yield jerky corrective motion, or prescribe dense windows of timed waypoints, which over-specify future motion and produce sliding gaits that break down in sharp, high-speed turns. We propose SoLO, a mid-level controller over a frozen latent skill prior whose entire command is a single lookahead target: one position state expressed relative to the humanoid. How to accelerate, turn, and recover is learned by the policy rather than specified by the planner, and because farther targets induce faster motion, a calibrated polynomial mapping from commanded speed to lookahead distance turns the same controller into a speed tracker without retraining. Robustness is injected through training rather than through a richer command: sparse goal-reaching rewards and reference-state initialization over a motion library expose the policy to severely mismatched initial states and goals, which it learns to resolve through smooth, natural transitions. On a 50-course benchmark across commanded speeds of 2-5 m/s, SoLO achieves a mean CTE of 0.20 m and a 90.6% completion rate, compared with 0.46 m and 78.9% for the dense-window PACER baseline; on 1,300 real basketball-player trajectories, it reproduces 96% within a 1 m corridor across speeds from 0.5 to 7 m/s, while baselines degrade sharply at speed. Ablations confirm that over-specification hurts: enlarging the observation to a ten-waypoint window substantially degrades performance, and replacing the sparse reward with dense Gaussian shaping degrades high-speed path following, indicating that simplicity itself is what makes the interface robust.

**Key findings**

- **Finding**: SoLO 只用一个前瞻目标做指令，在 50 条赛道、命令速度 2–5 m/s 下平均 CTE 0.20 m、完成率 90.6%，优于稠密路点 PACER 的 0.46 m 与 78.9%。
- **Inference**: 把观测扩到 10 个路点窗口会明显掉性能、把稀疏奖励换成稠密高斯整形也会损害高速跟随，说明鲁棒性来自接口的简单而非更强的命令。
- **Recommendation**: 给隐式策略设计中层接口时应优先试单一空间目标加标定速度映射，并用稀疏目标到达奖励与参考状态初始化来训练。

**Key figures**

*Framework - Failure modes of high-speed trajectory tracking versus SoLO. On a sharp turn, an unstable controller falls (High Speed Failing), while a path-underspecified tracker re- mains upright but dri*

![SoLO: Single-lookahead Latent Humanoid cOntroller for Robust Trajectory Tracking - framework](res/2612.14127_framework.png)

*Result - A single lookahead goal turns one frozen la- tent controller into a crisp, retrain-free speed tracker. Speed step response of the three interface types on a straight course (command switches*

![SoLO: Single-lookahead Latent Humanoid cOntroller for Robust Trajectory Tracking - result](res/2612.14127_result.png)

**Why this ranks #9**: 在冻结的隐式技能先验之上只用“一个前瞻目标”作为指令，再用标定多项式把指令速度映射为前瞻距离；在 50 条赛道、2–5 m/s 命令速度下平均 CTE 0.20 m、完成率 90.6%，对照稠密路点 PACER 的 0.46 m 与 78.9%，并在 1,300 条真实篮球轨迹上有 96% 落在 1 m 走廊内。

---

### 10. Follow the BEEP: Belief over Entities for Embodied Spatial Perception

**arXiv**: [2612.14252](https://arxiv.org/abs/2612.14252) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, metric-3d-belief, active-spatial-reasoning, uncertainty-guided-exploration, vlm-agent-interface, 3d-grounding, Yale University | **Categories**: cs.CV | **Pages**: 83

**Authors**: Daniel Wang; Lan Wang; Yu-Jhe Li; Ayush Jain; Phillip Lee; Ruxiao Duan; Patrick Rim; Jui-Hsin Lai; Leonidas Guibas; Alex Wong; Ming-Hsuan Yang

**Affiliation**: Yale University; Google; Carnegie Mellon University; KAIST

**Abstract**

> We introduce BEEP (Belief over Entities for Embodied Spatial Perception), a spatial model that predicts the state of a scene as a belief over its entities directly from RGB views. Given a query that specifies sets of objects, rooms or cameras, BEEP estimates metric 3D attribute distributions of every matching entity, such as the position, size and orientation of an object, including entities that the views show only in part or not at all. A frozen vision-language model (VLM) agent uses this belief as its single interface for spatial reasoning and active exploration, and the distribution spreads quantify estimation uncertainty, telling it where to look and when to stop. Trained on 3D annotations alone, BEEP leads twelve of thirteen benchmarks of passive spatial question answering, 3D grounding from unposed RGB, and active embodied question answering and goal navigation, including our new BEEP-Bench, and improves on the best prior method by 8.1 points on ReVSI, 5.5 on Multi3DRefer and 24.9 on BEEP-Bench.

**Key findings**

- **Finding**: BEEP 只用 3D 标注训练，在 13 个基准中的 12 个领先：ReVSI 比最好先前方法高 8.1 分、Multi3DRefer 高 5.5 分、自建 BEEP-Bench 高 24.9 分。
- **Inference**: 把分布宽度直接当作不确定性输出，冻结 VLM 代理才能据此决定去哪里看、何时停止，而不是靠固定探索预算。
- **Recommendation**: 做具身空间问答或目标导航时应直接消费带不确定性的实体后验，让代理按分布宽度决定继续观测还是收手。

**Key figures**

*Framework - BEEP predicts the estimated belief of 3D scene entities.*

![Follow the BEEP: Belief over Entities for Embodied Spatial Perception - framework](res/2612.14252_framework.png)

*Result - BEEP overview. (a) Encoding: the views are encoded once, and a query and the tokens of K entities (one shown) are appended, giving the entity latents zk. (b) Decoding: the <seg> latent’s inn*

![Follow the BEEP: Belief over Entities for Embodied Spatial Perception - result](res/2612.14252_result.png)

**Why this ranks #10**: 直接从 RGB 视图预测场景实体位置、尺寸与朝向的度量 3D 分布，连只被部分看见或完全看不见的实体也一并估计；仅用 3D 标注训练就在 13 个基准中的 12 个领先，ReVSI 上比最好先前方法高 8.1 分、Multi3DRefer 高 5.5 分、自建 BEEP-Bench 高 24.9 分。

---

### 11. RoboEscape: A Physical Escape-Room Benchmark for Diagnosing Dual-System VLAs

**arXiv**: [2612.14646](https://arxiv.org/abs/2612.14646) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, vla-failure-diagnosis, escape-room-benchmark, dual-system-architecture, module-substitution-protocol, six-difficulty-axes, Seoul National University | **Categories**: cs.AI, cs.RO | **Pages**: 33

**Authors**: Sungwoong Kim; Donghoon Kang; Jaemin Lee; Sangjun Park; Minhyeok Oh; Hoseok Lee; Jongmin Park; Taeheon Kim; Youngjae Yu

**Affiliation**: Seoul National University; University of Massachusetts Amherst; KAIST

**Abstract**

> A dual-system robot can fail because its planner chose the wrong subgoal or because its policy could not execute the right one, and end-to-end success does not tell the two apart. We present RoboEscape, a benchmark of chained escape-room puzzles in Isaac Sim in which a mobile manipulator must discover clues and prerequisites and then physically act on them. RoboEscape diagnoses failures in two ways: it replaces the planner (System 2) or the executor (System 1) with a privileged reference at the subgoal handoff, and it reports success along six difficulty axes rated by humans rather than derived from model success. With execution supplied by the reference, the best of eight VLM planners escape one scenario, but none solves more than one of five puzzles in another; learned VLA executors succeed on 43% to 73% of puzzle trials. RoboEscape Dojo (RED), the accompanying platform, drives the simulated and real FFW-SG2 through one LeRobot and ROS 2 interface.

**Key findings**

- **Finding**: RoboEscape 在 Isaac Sim 6.2.0 中构造串联密室谜题，用替换 System 2 规划器或 System 1 执行器的特权参考区分失败来源；8 个 VLM 规划器中最好的只解出一道场景，另一个场景里没有一个解开五道谜题中的两道以上。
- **Inference**: 端到端成功率无法区分“想错”和“做不出”，因此基准改用模块替换加六条人工评定的难度轴，把两种失效解耦。
- **Recommendation**: 评估双系统 VLA 时应采用模块替换式诊断，并把难度按推理与执行两条轴分别标注，避免只报端到端成功率。

**Key figures**

*Framework - RoboEscape is a physical escape-room benchmark designed to evaluate high-level reasoning and planning together with low- level robot control, with a focus on diagnosing failures in robotic a*

![RoboEscape: A Physical Escape-Room Benchmark for Diagnosing Dual-System VLAs - framework](res/2612.14646_framework.png)

*Result - Six difficulty axes of RoboEscape. The axes are grouped by their primary association with System 2 (reasoning and planning; cool colors) and System 1 (execution; warm colors). Each axis indi*

![RoboEscape: A Physical Escape-Room Benchmark for Diagnosing Dual-System VLAs - result](res/2612.14646_result.png)

**Why this ranks #11**: 在 Isaac Sim 中构造串联的密室逃脱谜题，用“替换 System 2 规划器或 System 1 执行器”的特权参考把“想错”和“做不出”分开，并按六条人工评定的难度轴报告结果；8 个 VLM 规划器中最好的也只解出一道场景，学习型 VLA 执行器的谜题尝试成功率只有 43%–73%。

---

### 12. FlashVLA: Wiener-Gated Asynchronous Event-VLA for High-Speed, Extreme Low-Light, and 3D Dynamic Manipulation

**arXiv**: [2612.14717](https://arxiv.org/abs/2612.14717) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, event-camera-vla, low-light-reliability-gating, asynchronous-dual-rate-control, strobe-common-mode-rejection, high-speed-manipulation, AstroUp Lab | **Categories**: cs.RO | **Pages**: 13

**Authors**: Zizhe Wang; Yi Huang; Jia Deng; Jianing Li

**Affiliation**: AstroUp Lab; Harbin Institute of Technology, Beijing Research Institute; Peking University

**Abstract**

> Vision-Language-Action (VLA) models built on 10-30 Hz RGB cameras suffer severe motion blur, sensing-and-inference lag, and low-light signal-to-noise ratio (SNR) collapse during dynamic robotic manipulation. Conversely, synchronous event-frame VLA adapters lack physical reliability gating, causing dark-scene RGB noise contamination and global flicker flooding under illumination shocks. We present FlashVLA, an asynchronous Event-VLA that anchors a pretrained Vision-Language backbone onto a 50 Hz 5-bin event voxel stream via Event-Anchored Residual Fusion. We derive a scene-threshold-free, linear-radiance Wiener reliability estimator that self-calibrates a spatial-global RGB gate $g_{\mathrm{rgb}} \in [0,1]$ without privileged labels or scene-dependent thresholds, eliminate proprioceptive causal confusion in flow-matching action experts, enable 10 Hz-VLM / 50 Hz-Event asynchronous control, and introduce 3-line Action-Chunk Glide common-mode rejection (TG-CMR) against lighting strobes. Across four 500 Hz-subframe manipulation benchmarks, FlashVLA achieves 92.4 +/- 7.3% 3-seed grasp success on high-speed/dark interception (77.8 +/- 7.7% at 0.70 m/s vs. 4.4 +/- 3.8% for PUMA), 93.3% catching (100.0% semantic accuracy) on identical moving objects, 92.0% zero-shot 6.25 Hz strobe catching (100.0% dark-to-flash), and 66.7 +/- 9.9% on 3D gravity-accelerated ramps (6.4x PUMA).

**Key findings**

- **Finding**: FlashVLA 用 50 Hz 事件流与免场景阈值的 Wiener 可靠性门控 RGB，在 1,200 个回合、50 Hz 的赛道上高速暗光抓取成功率 92.4±7.3%，0.70 m/s 下 77.8±7.7%，而 PUMA 仅 4.4±3.8%。
- **Inference**: 事件相机把感知滞后压到 1.7%（原 15.0%–31.7%）、Wiener 门控把滑移从 28.3% 归零，两者互补正是 25 Hz RGB 基线在 0.70 m/s 全部塌到 0–4.4% 时它仍能工作的原因。
- **Recommendation**: 做高速或极暗场景的动态操作时应把事件传感与物理可靠性门控一起设计，并用 500 Hz 子帧渲染基准验证，而不是沿用普通 RGB 相机基准。

**Key figures**

*Framework - Physical Sensing Comparison Across Our Four-Track Dynamic Manipulation Benchmark. Authentic 500 Hz-subframe MuJoCo renders comparing 25 Hz frame RGB (32 ms shutter exposure + CMOS readout no*

![FlashVLA: Wiener-Gated Asynchronous Event-VLA for High-Speed, Extreme Low-Light, and 3D Dynamic Manipulation - framework](res/2612.14717_framework.png)

*Result - FlashVLA-Wiener Architecture and Dual-Rate Asynchronous Pipeline. Given motion-blurred/low-light 25 Hz RGB, a language prompt (eℓ), and a 50 Hz 5-bin EVK4 event stream, our Zero-Threshold Wi*

![FlashVLA: Wiener-Gated Asynchronous Event-VLA for High-Speed, Extreme Low-Light, and 3D Dynamic Manipulation - result](res/2612.14717_result.png)

**Why this ranks #12**: 把预训练视觉语言骨干锚到 50 Hz 的 5-bin 事件体素流上，用免场景阈值的线性辐亮度 Wiener 可靠性估计自校准 RGB 门控，并实现 10 Hz VLM 与 50 Hz 事件的异步控制；高速暗光抓取达 92.4±7.3% 成功率，0.70 m/s 下 77.8±7.7% 而 PUMA 只有 4.4±3.8%。

---

### 13. Expert-Inversion Priors: Where Frozen Flow-Matching Policies Should Begin

**arXiv**: [2612.14764](https://arxiv.org/abs/2612.14764) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, flow-matching-policy, expert-inversion, starting-point-prior, action-distribution-matching, reduced-step-inference, Huazhong University of Science and | **Categories**: cs.LG, cs.RO | **Pages**: 11

**Authors**: Haorun Jia; Yiming Feng; Yuhang Su; Yu Liu; Jianjun Li; Zhiyuan Ma

**Affiliation**: Huazhong University of Science and Technology; China University of Geosciences (Wuhan); Institute of Information Engineering, Chinese Academy of Sciences

**Abstract**

> Flow-matching robot policies have demonstrated strong performance, yet typically sample from random Gaussian noise without explicitly guiding starting-point sampling using expert demonstrations. We investigate action inversion as an interface for such guidance. Our theoretical analysis shows that matching expert conditional starting-point distributions reduces expert--policy action-distribution mismatch, while experiments reveal the behavioral value of expert starting points and their correspondence with the current observation. Motivated by these findings, we introduce Expert-Inversion Prior (EIP), which learns observation-conditioned priors from expert-inverted starting points, incorporating expert information while retaining distributional action generation. We instantiate EIP with conditional Gaussian and conditional Flow priors. Across 12 simulation tasks, EIP-Gaussian and EIP-Flow improve average success over the base policies by 25.5 and 25.8 percentage points on FM-UNet, and by 20.5 and 21.8 percentage points on FM-DiT, respectively. Across four real-world tasks, the corresponding gains are 27.5 and 25.0 percentage points. These improvements require neither action-generator updates nor additional demonstrations. Reduced-step inference further improves success over the standard baselines while reducing latency by 20%-58% in our evaluations. These findings provide theoretical and empirical insights into expert-guided starting-point sampling for robot policies.

**Key findings**

- **Finding**: EIP 在 12 个仿真任务上让 EIP-Gaussian 与 EIP-Flow 在 FM-UNet 上平均成功率分别提升 25.5 与 25.8 个百分点、在 FM-DiT 上提升 20.5 与 21.8 点；四个真实任务上对应提升 27.5 与 25.0 点。
- **Inference**: 理论分析显示反演下专家起点分布与高斯分布的 KL 散度等于专家与策略动作分布之间的 KL 散度，说明引导起点等价于缩小动作分布错配。
- **Recommendation**: 训练流匹配机器人策略时可先试专家反演起点先验，它不需额外示范也不改生成器，并能把减少推理步数后的成功率一并抬升。

**Key figures**

*Result - Overview of Expert-Inversion Prior (EIP). (a) Expert action chunks are inverted under their associated observations using the frozen action generator to construct starting-point supervision.*

![Expert-Inversion Priors: Where Frozen Flow-Matching Policies Should Begin - result](res/2612.14764_result.png)

**Why this ranks #13**: 从专家示范反演出的起点学习观察条件先验，用它引导流匹配策略的初始采样，而不改动作生成器本身；12 个仿真任务上 EIP-Gaussian 与 EIP-Flow 在 FM-UNet 上分别提升 25.5 与 25.8 个百分点、FM-DiT 上 20.5 与 21.8 点，四个真实任务上对应提升 27.5 与 25.0 点。

---

### 14. GeoAlign-WAM: A 4D World Action Model for Generalizable and Robust Robot Manipulation Using Video Foundation Prior

**arXiv**: [2612.16256](https://arxiv.org/abs/2612.16256) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, world-action-model, geometry-aware-manipulation, pointmap-conditioning, video-foundation-prior, occlusion-robustness, School of Mechanical and Aerospace | **Categories**: cs.RO | **Pages**: 26

**Authors**: Zirui Li; Yujie Yan; Zhi Hou; Runjia Tan; Lei Yang; Yangang Ren; Ziwei Liu; Chen Lv

**Affiliation**: School of Mechanical and Aerospace Engineering, Nanyang Technological University; ACE Robotics; College of Computing and Data Science, Nanyang Technological University

**Abstract**

> Video foundation models provide temporal priors for robot manipulation, but plausible image prediction does not explicitly constrain the relationship between scene geometry and Cartesian control. Image pixels identify viewing rays rather than unique metric locations, whereas end-effector commands must resolve spatial relationships in the robot workspace. We present GeoAlign-WAM, a geometry-aware world action model that combines a pretrained video prior with pixel-aligned pointmaps in the robot base frame. RGB and pointmap features are encoded into compatible latent grids and concatenated along the spatial width dimension to jointly represent appearance, three-dimensional structure, and temporal evolution. An action expert predicts executable action chunks from the current multimodal context. A lightweight convolutional head reads the predicted future latent to produce an auxiliary action chunk, and a symmetric geometry-action alignment loss penalizes disagreement between the two predictions. Structured attention prevents the action branch from accessing future tokens, allowing the future-generation branch and auxiliary head to be removed at deployment. GeoAlign-WAM achieves 97.4% success on LIBERO, 81.0% on LIBERO-Plus, 83.1% on LIBERO-Occ, and 84.0% across three real-robot tasks. Compared with Fast WAM, mean success increases by 11.9 percentage points under occlusion and 13.3 points on the real robot. LIBERO-Plus results show substantial gains under camera shifts, although weaknesses remain under some language and lighting perturbations. Project page: https://lzrbit.github.io/GeoAlign-WAM/

**Key findings**

- **Finding**: GeoAlign-WAM 在 LIBERO 达 97.4%、LIBERO-Plus 81.0%、LIBERO-Occ 83.1%，三个真实机器人任务 84.0%；相对 Fast WAM，遮挡下平均成功率高出 11.9 个百分点，真机上高 13.3 点。
- **Inference**: 几何与动作的对齐损失把“未来画面”变成可执行动作的约束，而不是让模型只追求像素上说得通，这正是遮挡场景下差距的来源。
- **Recommendation**: 复用视频先验做机器人控制时应把几何量与动作量放进同一表示并加对齐损失，同时用结构化注意力阻止动作分支偷看未来 token。

**Key figures**

*Framework - Pixel-level and 4D world supervision. GeoAlign-WAM represents robot-frame geometry over time and aligns future-derived auxiliary actions with the action expert. Dashed paths denote training-*

![GeoAlign-WAM: A 4D World Action Model for Generalizable and Robust Robot Manipulation Using Video Foundation Prior - framework](res/2612.16256_framework.png)

*Result - GeoAlign-WAM architecture. The Wan video backbone denoises future RGB/XYZ latents; an auxiliary readout aligns their action prediction with the action expert. Deployment uses only the curren*

![GeoAlign-WAM: A 4D World Action Model for Generalizable and Robust Robot Manipulation Using Video Foundation Prior - result](res/2612.16256_result.png)

**Why this ranks #14**: 把机器人基座坐标系下的像素对齐 pointmap 与预训练视频先验一起编码成可对齐的潜网格，让动作专家与从未来潜变量读出的辅助动作头互相校验；LIBERO 成功率 97.4%、LIBERO-Plus 81.0%、LIBERO-Occ 83.1%、三个真机任务 84.0%，相对 Fast WAM 在遮挡下均值高 11.9 个百分点。

---

### 15. Equations, Not Networks: LLM-Written Robot Models for Data-Efficient Control from One Video

**arXiv**: [2612.16265](https://arxiv.org/abs/2612.16265) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, llm-system-identification, surrogate-dynamics, data-efficient-control, grey-box-model, one-video-to-control, [unverified] | **Categories**: cs.AI, cs.RO, eess.SY | **Pages**: 21

**Authors**: Maxim Mednikov; Oren Gal

**Affiliation**: [unverified]

**Abstract**

> Robot controllers are typically trained either in a high-fidelity physics simulator or through extensive online interaction with the physical system. We investigate a third approach in which a large language model (LLM) observes a short demonstration video and writes a compact, differentiable physical model of the robot as equations in code. The model's physical constants are identified from a few short trajectories on the target robot, after which standard controllers (reinforcement learning or sampling-based planning) are trained or run inside the resulting surrogate. Reusing initial equations and recordings from earlier tasks, the same framework also supports behavior extrapolation from a single-sentence description without a video. To isolate the effect of the dynamics model, every other component (reference trajectory, reward or planner, hyperparameters, and evaluation) is frozen per task and shared across all methods. Across 6 locomotion and manipulation tasks on a simulated Unitree Go2 quadruped and a Franka Panda arm, controllers using the LLM-written models achieve median scores of 0.80-1.00, compared to 0.86-1.00 for the same controllers trained in the true physics simulator. They require 3.0k-37.5k environment steps on the target robot, whereas model-free reinforcement learning in true physics requires 88M-610M steps to match those scores (16,521 to 65,132 times fewer steps). As an ablation, a neural-network dynamics ensemble fitted to the exact same recordings and paired with the same controllers scores at most 0.02. Although the neural network fits the recorded data more closely, its out-of-distribution (OOD) prediction error grows sharply on states visited during closed-loop execution, while the equation-based model degrades little.

**Key findings**

- **Finding**: 6 个任务上基于 LLM 写出的物理模型的控制器中位分数为 0.80–1.00，真物理仿真里同款控制器为 0.86–1.00；代理模型只需 3.0k–37.5k 个真实机器人环境步，而模型自由强化学习需 88M–610M 步。
- **Inference**: 消融中用同样录像拟合的神经网络动力学集成最多只拿 0.02，因为它在闭环访问的分布外状态上预测误差急剧增长，而方程模型退化很小。
- **Recommendation**: 数据昂贵的机器人控制任务可先让 LLM 写出方程模型再在代理里训练控制器，但必须用闭环分布外状态检验模型，而不能只看拟合精度。

**Key figures**

*Framework - Overview of the iterative modeling loop over N cycles (N = 6 in our experiments). Task references, controllers, and evaluation contracts are fixed prior to all runs and shared across methods*

![Equations, Not Networks: LLM-Written Robot Models for Data-Efficient Control from One Video - framework](res/2612.16265_framework.png)

*Result - Video-to-reference replay check across the five video tasks (two instants per task). Each pair shows an input video frame (left) next to the extracted reference pose (right): a wireframe ove*

![Equations, Not Networks: LLM-Written Robot Models for Data-Efficient Control from One Video - result](res/2612.16265_result.png)

**Why this ranks #15**: 让大模型看一段演示视频后写出机器人紧凑可微的物理方程模型，再用少量真实轨迹标定常数、在代理模型内训练控制器；6 个运动与操作任务上取得 0.80–1.00 的中位分数，而真物理仿真里的模型自由强化学习要 88M–610M 步才追平，步数少 16,521 至 65,132 倍。

---

### 16. CodeScaff: From Agent-Written Programs to Zero-Shot Mobile Bimanual Visuomotor Policies

**arXiv**: [2612.16912](https://arxiv.org/abs/2612.16912) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, coding-agent-programs, reinforcement-learning-teacher, corrective-demonstrations, mobile-bimanual-manipulation, sim-to-real-transfer, University of Sydney | **Categories**: cs.AI, cs.CV, cs.LG, cs.RO | **Pages**: 9

**Authors**: Jinhe Tang; Yuhao Wei; Ruixiao Dai; Yanan Zhou; Weiming Zhi

**Affiliation**: The University of Sydney

**Abstract**

> Coding agents can write programs for robotic manipulation, but these programs often rely on precise object poses and struggle to recover when a grasp slips or an object moves unexpectedly. We present CodeScaff, a framework that uses agent-written programs as temporary scaffolds for reinforcement learning. A teacher starts from intermediate states of successful program executions. It imitates a program action only when the critic predicts a higher return than for the teacher's own action. We then train a visuomotor student on teacher demonstrations and corrective actions at states the student visits. Across ten simulated tasks under physical randomization, the learned teachers achieve a mean success rate of 95.9%, compared with 21.9% for the original programs. We deploy the students on a mobile bimanual robot without further training. The robot extracts a pin, hangs a ring, inserts a peg, and flips a crate. It also carries a bar with both hands to fit it into a slot and uses a hook to pull a cube from a rack. Teacher corrections improve real-world success over behavior cloning alone on all six tasks.

**Key findings**

- **Finding**: 10 个带物理随机化的仿真任务上 CodeScaff 训练出的教师平均成功率 95.9%，原始程序仅 21.9%；学生不做额外训练就部署到移动双臂真机，完成取销钉、挂环、插销钉、翻箱等 6 个任务。
- **Inference**: 程序的强项是给出可行路径但缺乏闭环纠错，把程序当脚手架并让教师用回报评论器决定何时偏离，才能把这种局部最优转成可恢复的策略。
- **Recommendation**: 借用编码代理写出的程序时不要直接执行，应先用强化学习把它变成教师，并在学生实际访问到的状态上注入纠正动作。

**Key figures**

*Framework - From programs to real robots. Policies trained in simulation (top) transfer directly to the real robot.*

![CodeScaff: From Agent-Written Programs to Zero-Shot Mobile Bimanual Visuomotor Policies - framework](res/2612.16912_framework.png)

*Result - CodeScaff overview. Program scaffolds (a) guide training of the RL teacher (b), which provides demonstrations and corrections for the student (c).*

![CodeScaff: From Agent-Written Programs to Zero-Shot Mobile Bimanual Visuomotor Policies - result](res/2612.16912_result.png)

**Why this ranks #16**: 把编码代理写出的程序当作临时的强化学习脚手架：教师只在评论器判断程序动作回报更高时才去模仿它，从而在学生实际访问的状态上产出纠正动作；10 个带物理随机化的仿真任务上教师平均成功率 95.9%，原始程序只有 21.9%，学生不额外训练就部署到移动双臂真机。

---

### 17. MiDiVLA: Pretraining Vision-Language-Action Models with Multi-Scale Decoupled Latent Actions from Internet Videos

**arXiv**: [2612.16918](https://arxiv.org/abs/2612.16918) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, latent-action-pretraining, internet-video-pretraining, multi-scale-quantization, vla-pseudo-labels, egocentric-pretraining, School of Computer Science and Technology | **Categories**: cs.CV, cs.RO | **Pages**: 15

**Authors**: Weiyu Zhao; Haozhe Xie; Shuo Yang; Sizhe Zhao; Huan Wang; Shuigen Wang; Qinglin Liu; Chenyang Wang; Shengping Zhang; Xiangyang Ji

**Affiliation**: School of Computer Science and Technology, Harbin Institute of Technology; S-Lab, Nanyang Technological University; School of Control Science and Engineering, Shandong University; Raytron Technology Co., Ltd.; Department of Automation, Tsinghua University

**Abstract**

> Vision-language-action (VLA) models are promising for general-purpose robotic manipulation, but their reliance on large-scale teleoperated trajectories limits scalability. We propose \textbf{MiDiVLA}, a framework for learning latent actions from unlabeled Internet videos through multi-scale decoupled dynamics modeling. The framework is motivated by two empirical observations: (1) action information is distributed across multiple quantization scales rather than confined to any individual scale, and (2) scale-specific constraints can reshape this distribution, and the coarsest scale is the only placement with no upstream path for action leakage, which yields the clearest localization. MiDiVLA therefore applies a degeneration constraint to concentrate temporally critical dynamics at the coarsest scale, where compression suppresses appearance-specific information while preserving action-relevant transitions. A temporal composition branch further promotes reusable transition dynamics over frame-specific artifacts. The resulting latent actions provide pseudo-labels for VLA pretraining on Internet videos, followed by adaptation with limited robot data. We evaluate MiDiVLA on LARY, SimplerEnv, and four real-world Franka manipulation tasks. MiDiVLA achieves competitive average representation quality on LARY, with particular strength on robot-centric splits. With EgoDex pretraining, it improves average success from 52.1\% to 64.6\% in SimplerEnv and from 38.7\% to 61.7\% on the Franka tasks.

**Key findings**

- **Finding**: MiDiVLA 用 EgoDex（829 小时第一人称视频）预训练，把 SimplerEnv 平均成功率从 52.1% 提高到 64.6%、四个真实 Franka 任务从 38.7% 提高到 61.7%；LARY 语义分类精度均值 55.45，高于 LAPA 的 23.64。
- **Inference**: 把动作信息分散到多个量化尺度并用退化约束阻断最粗尺度的上游泄漏，等于让压缩在抹掉外观的同时保留动作相关的转移。
- **Recommendation**: 缺少大规模遥操作数据时可用多尺度隐式动作给 VLA 造伪标签，并务必用机器人视角划分评估这套伪标签的质量。

**Key figures**

*Framework - Comparison between MiDiVLA and previous work. Internet videos provide abundant transition examples, but single-scale latent-action pretraining tends to entangle action with appearance. MiDiVLA*

![MiDiVLA: Pretraining Vision-Language-Action Models with Multi-Scale Decoupled Latent Actions from Internet Videos - framework](res/2612.16918_framework.png)

*Result - Pixel-level visualization of the disruption experiment. Gaus- sian noise is injected into the pre-quantized feature of one scale at a time while the others are kept intact, with the noise rati*

![MiDiVLA: Pretraining Vision-Language-Action Models with Multi-Scale Decoupled Latent Actions from Internet Videos - result](res/2612.16918_result.png)

**Why this ranks #17**: 从互联网视频学多尺度解耦的隐式动作，用退化约束把时间上关键的动态集中到最粗尺度并加时序复合分支；用 EgoDex 预训练后 SimplerEnv 平均成功率从 52.1% 提到 64.6%，四个真实 Franka 任务从 38.7% 提到 61.7%，LARY 语义分类精度均值 55.45 也高于此前方法。

---

### 18. From My Robot to Yours: Turning Local Experience into Transferable Robot Skills

**arXiv**: [2612.17072](https://arxiv.org/abs/2612.17072) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, explicit-skill-transfer, coding-agent-recipes, environment-mcp-interface, cross-embodiment-transfer, open-robot-skill-platform, [unverified] | **Categories**: cs.RO | **Pages**: 41

**Authors**: Peiyan Li; Tianyi Xia; Yunfan Lou; Yutao Wang; Xiyu Zhu; Tianle Jin; Chengdong Xu; Zihan Wang; Zeding Li; Junjian Chi; Qisen Ma; Wenke Xia

**Affiliation**: [unverified]

**Abstract**

> Robot developers accumulate valuable experience when implementing and debugging tasks. To transfer this experience to a new embodiment, camera, or scene, learning-based approaches typically require new data and retraining of model weights. Instead, we investigate whether coding agents can distill this experience into explicit task skills, which another agent can adapt to a different robot without new data or retraining. To validate this possibility, we introduce OpenSauce, a framework and sharing platform that separates platform-agnostic task skills from platform-bound environment MCPs (interfaces that tell the agent how to operate each platform). We evaluate OpenSauce on sim-to-sim, sim-to-real, and real-to-real transfer across eight simulation platforms and two real robot embodiments. Relative to developing from scratch, skills reduce adaptation time by 33.5-46.5% and token use by 29.8-47.7%, and raise mean test success from 41.1% to 93.3% in sim-to-sim, from 30.0% to 89.4% in sim-to-real, and from 30.0% to 94.4% in real-to-real transfer. Compared with representative vision-language-action and world action models, OpenSauce transfers better across platforms (100% vs. at most 61.3% mean success) and generalizes better under scene perturbations (83.3% vs. at most 70.7%), without demonstrations or GPU training and at over 100x lower adaptation cost ($0.88 vs. $192). Moreover, a low-cost open-weight model can adapt a distilled skill at 73.9% lower cost while largely maintaining test success. We also observe that choices familiar from model training, such as when to stop, joint learning across tasks, and example order, affect cost and transfer in distillation. These results suggest that explicit skills are a promising complement to model weights. We release OpenSauce as an open-source robot skill platform and encourage the community to explore this shift from weights to skills.

**Key findings**

- **Finding**: OpenSauce 在 8 个仿真平台与 2 种真机形态上，把平均测试成功率从 41.1% 提到 93.3%（sim-to-sim）、从 30.0% 提到 89.4%（sim-to-real）、从 30.0% 提到 94.4%（real-to-real），适配时间缩短 33.5%–46.5%。
- **Inference**: 与 VLA 和世界动作模型相比，其跨平台迁移成功率 100% 对最多 61.3%、场景扰动下 83.3% 对最多 70.7%，且无需示范与 GPU 训练，说明经验用显式技能传递比用权重传递更省。
- **Recommendation**: 跨机器人迁移经验时应优先把可读的任务技能与平台接口解耦并分享技能库，而不是重新采集示范微调权重。

**Key figures**

*Result - An example of the artifacts in OpenSauce. Excerpts from the General Pick-and-Place task skill (Appendix A), the RoboSuite Panda environment MCP (Appendix B), and a program adapted from the s*

![From My Robot to Yours: Turning Local Experience into Transferable Robot Skills - result](res/2612.17072_result.png)

**Why this ranks #18**: 把与平台无关的任务技能和平台绑定的环境 MCP 分离，让编码代理蒸馏出的显式技能被另一台机器人直接适配；8 个仿真平台与 2 种真机形态上，技能把适配时间缩短 33.5%–46.5%、token 用量降低 29.8%–47.7%，sim-to-real 成功率从 30.0% 升到 89.4%，适配成本仅 0.88 美元对比 192 美元。

---

### 19. Real-Time VLAs with World Model Foresight

**arXiv**: [2612.17132](https://arxiv.org/abs/2612.17132) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, world-model-forecasting, asynchronous-action-chunking, real-time-vla-inference, horizon-conditioned-dynamics, observation-execution-alignment, Tsinghua Shenzhen International Graduate | **Categories**: cs.AI, cs.CV, cs.RO | **Pages**: 18

**Authors**: Kangye Ji; Lei Bai; Huanan Liu; Ye Li; Hanyun Cui; Liuyang Song; Chenglei Wu; Hongbo Zhang; Yuan Meng; Zhi Wang

**Affiliation**: Tsinghua Shenzhen International Graduate School, Tsinghua University; School of Software & Microelectronics, Peking University; Velabot AI; Department of Computer Science and Technology, Tsinghua University

**Abstract**

> The high inference latency of vision-language-action (VLA) policies remains a major obstacle to real-time robot control. Asynchronous action chunking overlaps VLA inference with robot execution, but each new chunk is still planned from a stale visual observation, causing observation-execution misalignment. We propose WM4VLA, a real-time VLA inference framework that mitigates this misalignment by forecasting the execution-time observation. WM4VLA follows an execution-aligned schedule that coordinates ongoing robot execution with sequential world-model forecasting and VLA inference. As the robot executes committed actions, the world model first forecasts the execution-time observation, and the VLA then plans the next chunk from that forecast. Because forecasting precedes VLA inference, every millisecond of world-model latency extends the required forecast horizon, tightly coupling forecasting accuracy and speed. WM4VLA addresses this coupling through two key designs, namely a horizon-conditioned world model that learns action-conditioned dynamics and directly forecasts the observation at the scheduled horizon without generating intermediate frames, and an end-to-end acceleration scheme that reduces latency from 4.18 s to 31.3 ms on a single consumer-grade NVIDIA RTX 4090 GPU. To evaluate WM4VLA, we conduct challenging experiments in simulation on Kinetix and Meta-World, and on a real-world dynamic conveyor-picking task. Our method outperforms real-time asynchronous VLA baselines both without and with policy retraining, demonstrating the feasibility of world-model foresight for high-fidelity real-time control.

**Key findings**

- **Finding**: 端到端加速把单张 RTX 4090 上的延迟从 4.18 s 压到 31.3 ms；31.3 ms 的学生宏平均成功率 63.17%，与 4.18 s 教师的 63.40% 基本持平，Meta-World 上用预测代替陈旧图像使宏平均成功率从 47.56% 升到 55.91%。
- **Inference**: 由于世界模型预测必须排在 VLA 推理之前，每毫秒的世界模型延迟都会拉长所需的预测视界，预测速度与精度因此被强行耦合。
- **Recommendation**: 做实时 VLA 控制时应先量清“世界模型延迟 × 预测视界”这组耦合关系，再决定用不用视界条件的直接预测，而不是直接截断推理。

**Key figures**

*Framework - Overview of WM4VLA. Synchronous inference stalls robot execution. Although asynchronous inference avoids these stalls, it introduces observation–execution mis- alignment due to visual stalen*

![Real-Time VLAs with World Model Foresight - framework](res/2612.17132_framework.png)

*Result - Execution-aligned WM4VLA pipeline. During committed-action execution, the world model forecasts the execution-time observation at horizon h from an earlier ob- servation and the committed ac*

![Real-Time VLAs with World Model Foresight - result](res/2612.17132_result.png)

**Why this ranks #19**: 让世界模型先预测“执行时刻”的观测、VLA 再据此规划下一段动作，把异步动作分块的观测—执行错位消掉；端到端加速把单张消费级 RTX 4090 上的延迟从 4.18 s 压到 31.3 ms，31.3 ms 版本宏平均成功率 63.17%，几乎追平 4.18 s 教师的 63.40%。

---

### 20. PhysHow: Grounding Procedural Knowledge into Physical Experience

**arXiv**: [2612.17324](https://arxiv.org/abs/2612.17324) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, procedural-knowledge-grounding, simulation-environment-synthesis, physical-validity-check, agentic-policy-evaluation, sim-to-real-transfer, Stanford University | **Categories**: cs.AI, cs.RO | **Pages**: 19

**Authors**: Jieneng Chen; Ruihong Shen; Chengxin Qian; Evans Han; Haowen Zhou; Sean Wu; Joshua B. Tenenbaum; Zhanpeng He; James Zou; Jiajun Wu

**Affiliation**: Stanford University; Johns Hopkins University; Massachusetts Institute of Technology

**Abstract**

> Coding agents improve quickly because every software task can be checked by running its tests. Physical procedures, however, have no such check. Over 200,000 online guides tell a person to "rinse the test tube," but not that water enters only beneath the running spout or that a filled tube spills when tilted, details a robot can learn only by trying. We present PhysHow, which grounds written procedures into simulation environments where such details become physical experience. From a guide, a coding agent writes the scene, subgoals with safety constraints, and physical interaction rules, and revises them from simulation diagnostics until the environment passes a physical fail-to-pass check. The goal must stay unmet when the robot stays still, and a closed-loop expert must reach it in every sampled scene, so environments are verified without human inspection. PhysHow achieves over 90% physical validity and produces PhysHow-Studio, a collection of 500 environments. Frontier agentic policies achieve at most 28.9% success on the evaluation set, revealing their limited ability to handle the diverse physical tasks. Practice in PhysHow-Studio raises average success across two models on unseen tasks from 25.0% to 37.5%, while expert demonstrations improve a $π_{0.5}$ policy from 0% to 14.5% without human teleoperation. Surprisingly, PhysHow-derived experience also improves real-world robot execution without live human guidance: on tube insertion, two agentic models each succeed in all five trials, compared with three of five for a human-guided baseline, while more than halving mean trial duration. PhysHow paves a way for robots to turn written procedures into physical experience at scale.

**Key findings**

- **Finding**: PhysHow 的物理有效性超过 90%，产出含 500 个环境的 PhysHow-Studio；六个前沿代理策略的完整任务成功率只有 12.2%–28.9%，而子目标进度可达 32.4%–48.8%，成功运行仍要花 2.8–4.7 倍时间。
- **Inference**: 文字指南只给高层步骤顺序，“水只能从水流下方进入”“装满的试管倾斜会洒”这类细节只能靠物理经验获得，这正是把指南编译成可验证环境的价值。
- **Recommendation**: 评估代理式机器人策略时应把子目标进度与完整任务成功率分开报告，并在未见任务与真实机器人上验证迁移。

**Key figures**

*Framework - Grounding written procedures into verifiable physical experience. Everyday how-to guides specify high-level step order—such as mounting a microscope slide, folding a camping table, or attach*

![PhysHow: Grounding Procedural Knowledge into Physical Experience - framework](res/2612.17324_framework.png)

*Result - Overview of PhysHow. Just as fail-to-pass unit tests verify digital agent tasks at scale (top), PhysHow brings automatic verification to physical manipulation (bottom). From a written guide,*

![PhysHow: Grounding Procedural Knowledge into Physical Experience - result](res/2612.17324_result.png)

**Why this ranks #20**: 让编码代理把文字操作指南编译成带安全约束的子目标与物理交互规则，并用“物理 fail-to-pass”检查反复改写环境，直到目标在机器人静止时必须未达成、闭环专家在每个采样场景都能达成；物理有效性超过 90%、产出 500 个 PhysHow-Studio 环境，而前沿代理策略在评测集上最多只有 28.9% 成功率。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- world_embodied axis final count: 20
- Wild-cards in this axis: 0
- Figure assets: 2026-12-11/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-11_world_embodied_entry.md`.
