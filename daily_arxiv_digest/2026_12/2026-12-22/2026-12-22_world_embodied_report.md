# Mine Arxiv Daily Digest - 2026-12-22 (具身智能与世界模型 Axis, 32 papers)

**Generated**: 2026-12-22 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-21 (announced 2026-12-22 01:00 UTC)

**Batch window**: 2026-12-12T19:00:00Z .. 2026-12-21T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: world_embodied (32 papers, base 18, cap 35)

**Directions**: world_model (16), embodied (16)

**Selection**: 32 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 世界模型、学习型模拟器与具身智能，含移动操作、人形控制、触觉反射、VLA 策略与真机部署

**Wild-card**: 0（本 axis 本批次够格供给充足，未启用补位名额）

---

## 世界模型与学习型模拟器 · `world_model` (16 papers)

### 1. Fast World Models Without Losing Sight of Objects

**arXiv**: [2612.20875](https://arxiv.org/abs/2612.20875) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, object-centric, jepa, world-model, planning, occlusion, School of Software Technology | **Categories**: cs.LG | **Pages**: 13

**Authors**: Xingdong Li; Junyu Chen; Jiaxiang Zhou; Fangming Zhao; Xiaofei Yue; Ziming Zhao

**Affiliation**: School of Software Technology, Zhejiang University; School of Computer Science and Technology, Beijing Institute of Technology

**Abstract**

> Latent world models built on Joint-Embedding Predictive Architectures (JEPAs) let embodied agents plan directly in a learned feature space, but current designs trade planning speed against object-level detail. Object-centric models keep objects separate, but plan slowly and blur boundaries on coarse patch grids; holistic models plan quickly, but lose objects under occlusion. We show that this trade-off is not inherent, because the two limits arise at separate stages that require different inductive biases. Perception on continuous images needs local spatial precision and multi-scale detail to separate objects from occluders, whereas dynamics and planning over unordered objects benefit from relational attention over compact states. We introduce StreamST-WM, an object-centric world model built around this separation. A feature-pyramid tokenizer follows each object as a pixel-aligned tube and summarizes it into a compact appearance-and-geometry token; a factorized predictor forecasts the whole planning horizon in one pass and matches slots directly on the GPU. Trained offline with simulator masks or prompt-free SAM 2 pseudo-masks, the model runs from raw RGB video alone at test time. Across occluded 2D manipulation, 3D multi-object rollouts, and complex video discovery on a consumer GPU, StreamST-WM plans roughly 30 times faster than a slot-based JEPA baseline and improves closed-loop occluded control over mask-free and same-supervision baselines. Single-factor controls confirm that compact tokens and single-pass prediction drive the speed, while the pyramid tokenizer cuts occluded pose error sixfold and makes the model nine times smaller than a matched ViT control.

**Key findings**

- **Finding**: 在遮挡 2D 操作、3D 多物体 rollout 与视频发现任务上，StreamST-WM 规划比 slot 式 JEPA 基线快约 30 倍，金字塔 tokenizer 把遮挡位姿误差降低六倍、模型缩小 9 倍。
- **Inference**: 感知在连续图像上需要局部空间精度、动力学在无序 slot 上需要关系注意力，两类限制来自不同阶段，因此速度与遮挡鲁棒性可以兼得。
- **Recommendation**: 复现时优先替换像素对齐 tokenizer 与单遍预测器，先验证遮挡场景位姿误差，再扩展到真实机器人闭环。

**Key figures**

*Framework - Decoupling Planning Speed from Occlusion Robustness. (a) How each model family tokenizes an occluded stream: ViT patch*

![Fast World Models Without Losing Sight of Objects - framework](res/2612.20875_framework.png)

*Result - Spatial Patch Aliasing vs. Online Coarse-to-Fine Pyramid Tokenization. (a) A rigid 14×14 ViT patch grid mixes occluder*

![Fast World Models Without Losing Sight of Objects - result](res/2612.20875_result.png)

**Why this ranks #1**: 把目标中心 JEPA 的感知与动力学拆开：金字塔 tokenizer 把遮挡位姿误差降到六分之一、模型比同配 ViT 小 9 倍，单遍因子化预测让规划比 slot 式 JEPA 基线快约 30 倍，兼顾规划速度与遮挡鲁棒。

---

### 2. CoWM-Forecast: A Collaborative Occupancy World Model for Dynamic 4D Scene Forecasting

**arXiv**: [2612.29959](https://arxiv.org/abs/2612.29959) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, occupancy-world-model, collaborative-perception, bev-tokenizer, autonomous-driving, 4d-forecasting, Sun Yat-sen University | **Categories**: cs.CV | **Pages**: 12

**Authors**: Jingliang He; Xiongwei Zhao; Hanye Li; Jinwen Xie; Zihao Zhang; Baiyu Pan; Yiming Ma; Yanqun Tang; Xu Zhu

**Affiliation**: Sun Yat-sen University; Shenzhen Loop Area Institute; Harbin Institute of Technology; UBTech Robotics Corp.

**Abstract**

> Occupancy world models (OWMs) forecast future 3D semantic occupancy grids over time by propagating latent states from an ego vehicle's observation history. However, ego-only forecasting is fundamentally observation-bounded: occluded or out-of-range scene elements cannot be reliably predicted even when they are visible to neighboring connected automated vehicles (CAVs). To address this gap, we propose CoWM-Forecast, a collaborative occupancy world model for communication-constrained 4D occupancy forecasting. CoTokenizer compresses dense semantic occupancy grids into discrete bird's-eye-view (BEV) token maps using a codebook shared across CAVs, enabling neighboring CAVs to transmit only compact token indices. CoFormer then performs collaborative latent forecasting through a Cross-Agent Context (CAC) Encoder and a Spatio-Temporal Propagation (STP) Decoder. The CAC Encoder aggregates pose-aligned current token representations from neighboring CAVs, while the STP Decoder leverages current and historical collaborative evidence to forecast future ego-centric occupancy states. Experiments on Co3SOP and CoHFF show that CoWM-Forecast consistently outperforms both single-vehicle world models and the multi-vehicle forecasting baseline given ground-truth future ego trajectories. Compared with the state-of-the-art occupancy forecasting baseline, CoWM-Forecast achieves relative improvements of 9.17% and 12.52% in semantic mean intersection over union (mIoU) averaged across the 1-, 2-, and 3-second forecasting horizons on Co3SOP and CoHFF, respectively. At the 3-second horizon, the corresponding relative improvements are 9.86% and 13.72%, respectively.

**Key findings**

- **Finding**: 在 Co3SOP 与 CoHFF 上，CoWM-Forecast 相对最强占用预测基线的 1–3 秒平均语义 mIoU 分别提升 9.17% 与 12.52%，3 秒视野提升 9.86% 与 13.72%。
- **Inference**: 只靠自车观测的预测存在观测盲区，邻车共享的紧凑 BEV token 能补足遮挡与超视距元素。
- **Recommendation**: 若做车路协同 4D 占用预测，可先引入跨智能体 token 共享与位姿对齐模块，再评估通信带宽约束下的收益。

**Key figures**

*Framework - Comparison with previous ego-only OWMs. Ex- isting methods mainly forecast future occupancy grids from an ego vehicle’s own observations, whereas CoWM-Forecast constructs a collaborative 4D*

![CoWM-Forecast: A Collaborative Occupancy World Model for Dynamic 4D Scene Forecasting - framework](res/2612.29959_framework.png)

*Result - Overall pipeline of CoWM-Forecast. The model is trained in two stages. In Stage 1, CoTokenizer compresses dense 3D semantic occupancy grids into compact BEV token maps, assigns each token an*

![CoWM-Forecast: A Collaborative Occupancy World Model for Dynamic 4D Scene Forecasting - result](res/2612.29959_result.png)

**Why this ranks #2**: 把车车协同引入占用世界模型：共享码本把 3D 语义占用压成紧凑 BEV token，由跨智能体上下文编码与时空传播解码预测未来自车占用，在 Co3SOP 与 CoHFF 上 1–3 秒平均语义 mIoU 相对提升 9.17% 与 12.52%，3 秒时提升 9.86% 与 13.72%。

---

### 3. Emergent Effective Physics Inside Frozen Neural World Models

**arXiv**: [2612.25794](https://arxiv.org/abs/2612.25794) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, frozen-world-model, emergent-physics, interpretability, calibration, atari, Artificial Intelligence and Machine | **Categories**: cs.LG | **Pages**: 39

**Authors**: Teng Cao; Yu Deng; Kristian Kersting

**Affiliation**: Artificial Intelligence and Machine Learning Lab, Technical University of Darmstadt; Hessian Center for Artificial Intelligence (hessian.AI); Department of Computer Science, Technical University of Darmstadt; German Research Center for Artificial Intelligence (DFKI); Centre for Cognitive Science, Technical University of Darmstadt

**Abstract**

> If an AI scientist lived inside a frozen world model, what physics would it discover---and could it tell when the simulator was lying? We embed blind LLM scientists inside frozen recurrent, Transformer, and diffusion world models, pairing an exact physical laboratory with pretrained Atari benchmarks. We show that a world model's engineering choices silently become the laws of physics inside its simulated universe---governing memory, uncertainty, and locality. First, finite memory imposes a sharp precision floor, whereas stateless sliding windows carry evicted history through generated pixels with a phase lag. Second, imbalanced losses and unscaled diffusion samplers create silent calibration illusions that appear accurate inside yet collapse in reality; balancing training losses, or rescaling the sampler without retraining, rescues scientific transfer whenever uncertainty is learned. Third, global mixing breaks locality by leaking faster-than-cone signals that persist under scaling, whereas sparse factorized conduits suppress early leakage, learn physical wave speed from pixels, and let frozen gate swaps causally rewrite the speed of light. Visual realism is not enough: trustworthy world models must be audited for the physics they invent.

**Key findings**

- **Finding**: 在 65 振子链与 26 个 Atari 100k 冻结模型上，有限记忆给出精度下限，失配损失与未缩放扩散采样器制造校准幻觉，而稀疏因子化通道能抑制全局混合的早期超锥泄漏。
- **Inference**: 世界模型的架构与推理细节会悄悄决定其模拟宇宙的物理规律，视觉逼真并不等于物理可信。
- **Recommendation**: 部署世界模型做规划前，先用可解析的合成物理实验室审计其记忆、校准与局部性，并做均衡损失或采样器重标定。

**Key figures**

*Framework - The hydrogen-atom microscope shows how a world model’s architecture and inference rules write its effective physics. a,*

![Emergent Effective Physics Inside Frozen Neural World Models - framework](res/2612.25794_framework.png)

*Result - Law I: Finite memory bounds recurrent precision, while sliding windows carry evicted history with an autoregressive*

![Emergent Effective Physics Inside Frozen Neural World Models - result](res/2612.25794_result.png)

**Why this ranks #3**: 把盲测 LLM 科学家放进冻结的循环、Transformer 与扩散世界模型，用 65 振子链与 26 个 Atari 100k 模型做精确物理实验室，揭示有限记忆、失配损失与全局混合如何变成虚拟宇宙里的物理定律。

---

### 4. MoWorld-1.5: A Reconstruction-Native World Model for Navigable 3D Worlds

**arXiv**: [2612.27264](https://arxiv.org/abs/2612.27264) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-model, 3d-reconstruction, gaussian-splatting, panorama, navigation, Moxin Technology | **Categories**: cs.CV | **Pages**: 32

**Authors**: Qi Zhu; Deyi Ji; Hanjie Xu; Jun Liao; Lingyu Lu; Haowei Wang; Siqi Li; Pei Liu; Kaiwen Zheng; Shuo Wang; Chengji Qiu; Shanwen Tan

**Affiliation**: Moxin Technology

**Abstract**

> Building interactive and simulation-ready 3D worlds from limited observations is a central goal of world models. Prevailing video generation-centered methods constrain spatial consistency, geometric fidelity, and inference costs. In this work, we introduce a reconstruction-native world model, MoWorld-1.5, which unifies generative observation expansion and explicit 3D reconstruction, producing a persistent, navigable, and renderable spatial representation rather than transient video frames. Specifically, MoWorld-1.5 is realized through a multi-stage pipeline. First, we perform World Prior Initialization with MoPano-360 to enhance panorama fidelity and object richness, laying the foundation for the initial structure of the 3D scene. Next, MoLM carries out World Interpretation, grounding the world in semantic understanding and reasoning, upon which MoNav plans exploratory World Navigation. Then, in World Generation, we upgrade the geometric memory mechanism of MoWorld to explicitly enforce cross-view spatial consistency, expanding into unobserved regions. Finally, MoSpace performs World Reconstruction, lifting world observations into a 3D Gaussian Splatting representation with outlier correction, supporting real-time rendering. Extensive experiments across benchmarks show that MoWorld-1.5 delivers strong performance while achieving lower deployment costs than both open-source and commercial methods.

**Key findings**

- **Finding**: MoWorld-1.5 把生成式观测扩展与显式 3D 重建统一成多阶段流水线：MoPano-360 初始化 360° 全景世界先验，MoLM 做语义理解，MoNav 规划探索，MoSpace 输出 3D 高斯泼溅表示。
- **Inference**: 相比生成式视频世界模型，显式的持久 3D 表示更适合长期空间一致性与可交互渲染，且部署开销更低。
- **Recommendation**: 关注从全景到点云再到高斯泼溅的几何锚定思路，复现时先验证跨视角空间一致性，再比较渲染质量与部署开销。

**Key figures**

*Framework - Overview of MoPano-360. Left: training is formulated as prompt-guided masked equirectangular completion, with the observed canvas anchoring appearance and the text prompt guiding the unobserv*

![MoWorld-1.5: A Reconstruction-Native World Model for Navigable 3D Worlds - framework](res/2612.27264_framework.png)

*Result - Overview of the panoramic-to-point-cloud reconstruction pipeline. Given an input panorama, we place N virtual cameras on the unit sphere via icosahedron-based tangent-plane sampling and proje*

![MoWorld-1.5: A Reconstruction-Native World Model for Navigable 3D Worlds - result](res/2612.27264_result.png)

**Why this ranks #4**: 走重建原生路线而非逐帧生成视频：用 MoPano-360 做全景世界先验初始化、MoLM 与 MoNav 做语义理解与探索导航、再以带异常值修正的 3D 高斯泼溅重建并支持实时渲染，官方称部署成本低于现有开源与商业方法。

---

### 5. STANCE: Contact-Routed World Models for Differentiable Humanoid Control

**arXiv**: [2612.30257](https://arxiv.org/abs/2612.30257) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, differentiable-world-model, humanoid-control, contact-dynamics, model-based-optimization, University of California | **Categories**: cs.RO | **Pages**: 21

**Authors**: Xiaolei Chu; Guanren Zhou; Ziqi Wang; Khalid Mosalam

**Affiliation**: University of California, Berkeley

**Abstract**

> Differentiable world models promise sample-efficient humanoid control, yet stiff analytical contacts trigger stick-slip gradient spikes. Outside massive fixed-surface simulation, learned models, even grey-box rigid-body hybrids, instead suffer gradient exploitation: policies score high in imagination yet collapse in execution. A key structural cause is the unactuated floating base, whose momentum changes only via gravity and ground contacts. Because black-box networks and existing grey-box hybrids decouple base forces from supporting limbs, gradients outside visited states invent virtual pelvis forces or unphysical leg loads. We therefore propose STANCE, a contact-routed world model restricting internal residuals to actuated joints and external forces to ground-contact sites. Site forces decay smoothly in air, push only upward, and obey surface friction, coupling base momentum to stance limbs without stick-slip spikes. Across MuJoCo and Drake, STANCE curbs low-data exploitation over unconstrained networks, ensembles, post-hoc projections, and analytical contacts, reaching target multi-clip accuracy in half the samples and comparable wall-clock time. Controlled replay scaling further shows that while closed-loop recovery rollouts stabilize unconstrained models on a visited flat surface, varied-friction training still fails on unseen ice, where zero-data adaptation requires an analytical friction cone. Finally, STANCE resists collapse when fine-tuning on one minute of dynamics-shifted data and supports dynamic-kick rollouts, zero-data stiffness edits, and cross-gait generalization on offline real-humanoid logs.

**Key findings**

- **Finding**: STANCE 在 64 个候选接地点上建模外力并服从摩擦与单向支撑约束，在 MuJoCo 与 Drake 上以约一半样本达到目标多片段精度，并能在 1 分钟分布漂移数据上微调保持稳定。
- **Inference**: 黑盒网络与既有灰盒混合模型把基座力与支撑腿解耦，才会在未访问状态外发明虚拟骨盆力或非物理腿部载荷。
- **Recommendation**: 做可微人形世界模型时把接触点结构与物理约束显式写进网络，并专门测试未见摩擦面（如冰面）上的外推失败。

**Key figures**

*Framework - Contact-routed world modeling for first-order optimization. (a) Inputs (robot state, joint command, physical context) and 64 candidate contact sites across the body (unactuated 6D pelvis), s*

![STANCE: Contact-Routed World Models for Differentiable Humanoid Control - framework](res/2612.30257_framework.png)

*Result - Standing-balance Dyna optimization, open-loop drift, and off-policy return calibration. (a–c) Realized MuJoCo vs. imagined 32-step returns across Dyna rounds 0–5 (mean ± SD, three seeds, 64*

![STANCE: Contact-Routed World Models for Differentiable Humanoid Control - result](res/2612.30257_result.png)

**Why this ranks #5**: 把网络内部残差限制在驱动关节、外力路由到 64 个候选接地点并按摩擦与单向支撑平滑衰减，解决浮动基座下的梯度欺骗；在 MuJoCo 与 Drake 上只需一半样本即达目标多片段精度，并能在 1 分钟分布漂移数据上微调而不崩。

---

### 6. WorldZero: Mastering Camera Control from Its Own Dreams

**arXiv**: [2612.31390](https://arxiv.org/abs/2612.31390) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, video-world-model, camera-control, self-training, post-training, Tsinghua University | **Categories**: cs.CV | **Pages**: 14

**Authors**: Pinze Ren; Linghao Meng; Junyuan Mao; Moayad Aloqaily; Feng He; Qiankun Li

**Affiliation**: Tsinghua University; National University of Singapore; United Arab Emirates University; University of Science and Technology of China; Nanyang Technological University

**Abstract**

> Accurate camera control is difficult in autoregressive video world models because small motion errors can accumulate across generated blocks. Supervised correction requires videos paired with reliable camera poses. We present WorldZero, which constructs supervision for post-training from the model's own rollouts. In each round, we estimate camera motion and depth, then reproject generated frames to target poses and supervise the regions supported by the warp. Our curriculum with two stages first uses corrected histories and absolute pose targets to reduce the initial rotation deficit. When an update fails to improve camera control, the next stage learns from recorded rollout histories and defines targets relative to the poses already reached. Color matching and a frequency-based detail constraint support visual quality during training. Across 60 held-out prompts, mean rotation error on the 44 prompts with rotation falls from $11.99^\circ$ to $4.13^\circ$, and return orientation error on the 52 prompts with a return leg falls from $12.73^\circ$ to $4.78^\circ$. WorldZero significantly outperforms the six evaluated baselines using the same backbone and records the lowest mean rotation and return orientation errors among evaluated models without 3D reconstruction at inference. It preserves imaging quality and keeps the base model's inference and runtime.

**Key findings**

- **Finding**: 在 60 个留出提示中，WorldZero 把含旋转的 44 个提示平均旋转误差从 11.99° 降到 4.13°，把含返回段的 52 个提示返回朝向误差从 12.73° 降到 4.78°，并优于 6 个同骨干基线。
- **Inference**: 自生成 rollout 经重投影后可充当相机控制的监督信号，无需额外提供带可靠相机位姿的视频配对。
- **Recommendation**: 若已有视频世界模型但相机控制漂移，可复现两阶段课程加重投影监督后训练，且不增加推理与运行时开销。

**Key figures**

*Framework - WorldZero learns more accurate camera control from its own videos. Top. With the same prompt, seed, and −78◦yaw command, minWM reaches −45.1◦and WorldZero reaches −79.5◦at latent frame 26. T*

![WorldZero: Mastering Camera Control from Its Own Dreams - framework](res/2612.31390_framework.png)

*Result - WorldZero training and inference. (Left) Stage 1 pairs corrected histories with absolute commanded targets. Stage 2 pairs recorded histories with targets relative to the pose reached. (Cente*

![WorldZero: Mastering Camera Control from Its Own Dreams - result](res/2612.31390_result.png)

**Why this ranks #6**: 用模型自身 rollout 做后训练监督：估计相机运动与深度后重投影到目标位姿并只在 warp 支持区监督，两阶段课程先在 60 个留出提示上把含旋转的 44 个提示平均旋转误差从 11.99° 降到 4.13°、含返回段的 52 个提示返回朝向误差从 12.73° 降到 4.78°，且优于 6 个同骨干基线。

---

### 7. UniTra: Learning Unified Transition Representations for Latent World Models

**arXiv**: [2612.31430](https://arxiv.org/abs/2612.31430) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, latent-world-model, transition-representation, masked-prediction, inverse-dynamics, planning, College of Computer Science | **Categories**: cs.CV, cs.LG | **Pages**: 27

**Authors**: Chensheng Wang; Yunfan Li; Boyun Li; Peng Hu; Yuanbiao Gou; Xi Peng

**Affiliation**: College of Computer Science, Sichuan University; School of Artificial Intelligence, Sichuan University; Tianfu Jincheng Laboratory; University of Macau

**Abstract**

> World models commonly learn forward dynamics by predicting future states from current states and actions. Yet the same interaction can also be formulated through inverse dynamics, which infers the action from the initial and resulting states, and backward dynamics, which infers the initial state from the action and resulting state. These formulations capture different environment dynamics underlying the same interaction, raising the question of whether they reveal a shared underlying dynamical structure. To answer this question, we propose UniTra, a transition-centric representation learning framework for latent world models. UniTra represents an interaction as a state transition and learns a unified representation across different dynamical formulations. By combining masked-transition prediction with cross-formulation consistency, UniTra encourages the learned representations to capture the underlying dynamical structure shared across different formulations. The resulting representation supports multiple dynamics readouts, including forward prediction, inverse action inference, and backward state inference. Extensive experiments provide empirical evidence for a shared, learnable dynamical structure across these formulations and demonstrate the effectiveness of UniTra in latent world modeling and goal-conditioned planning. Code will be available on GitHub.

**Key findings**

- **Finding**: UniTra 在 TwoRoom、Reacher、PushT、Cube 四个连续控制任务上与四个潜在世界模型基线同数据同测试对比，每个预算 50 试次；PushT 目标条件选动作的平均目标距离 4.6288 优于 LeWM 的 5.0903。
- **Inference**: 同一交互的前向、逆向与反向动力学共享可学习的动力学结构，跨形式一致性约束能改善潜在规划。
- **Recommendation**: 构建潜在世界模型时可加入掩码转移预测与跨形式一致性两项辅助目标，并同时评估前向预测、逆动作与反推状态三种读出。

**Key figures**

*Framework - Motivation. When a robot pushes a box, the initial state, action, and resulting state together define a single transition. Prior work studies how each component can be inferred from the othe*

![UniTra: Learning Unified Transition Representations for Latent World Models - framework](res/2612.31430_framework.png)

*Result - UniTra architecture. A shared observation encoder maps consecutive observations to latent states, which together with the action form a transition (zt, at, zt+1). Masking one component at a*

![UniTra: Learning Unified Transition Representations for Latent World Models - result](res/2612.31430_result.png)

**Why this ranks #7**: 把前向、逆向与反向三种动力学统一到状态转移表示：用掩码转移预测加跨形式一致性学习共享动力学结构，在 TwoRoom、Reacher、PushT、Cube 四个连续控制任务与 30–90 步交互预算下验证目标条件规划，PushT 目标条件选动作平均目标距离 4.6288 优于 LeWM 的 5.0903。

---

### 8. StateFlow: Modeling Out-of-Sight State Evolution of Video World Model

**arXiv**: [2612.31529](https://arxiv.org/abs/2612.31529) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, video-world-model, memory, state-evolution, camera-revisit, University of Hong Kong | **Categories**: cs.CV | **Pages**: 13

**Authors**: Sihui Ji; Tianyu Wang; Shaoteng Liu; Chongjian GE; Zonglin Di; Zhe Lin; Hengshuang Zhao

**Affiliation**: The University of Hong Kong; Adobe Research

**Abstract**

> Current world models can predict future videos conditioned on control signals and historical observations, but mostly focus on static scenes and fail to model how the world evolves out of sight. We study Out-of-Sight State Evolution, predicting how previously observed states have progressed when they return to view, requiring plausible state evolution and consistent static attributes. To address this, we propose StateFlow. First, Space-Time Aware Memory organizes historical frames in a spatio-temporal space indexed by camera pose and time. When generating each chunk, we select frames to maximize spatio-temporal coverage, providing spatial context and temporal evidence for consistent, plausible state prediction. Second, we introduce a two-stage training curriculum: video-splicing pretraining inserts unrelated clips into videos to simulate camera look-away during event progression, improving generalization across diverse types of state evolution; fine-tuning on a customized dataset then enables smooth world changes along camera-revisit trajectories. Experiments on our benchmark and public benchmarks show that our method outperforms existing baselines.

**Key findings**

- **Finding**: StateFlow 用按相机位姿与时间索引的时空感知记忆为每个生成块挑选固定长度历史帧，并通过视频拼接预训练（插入无关片段模拟镜头移开）加定制数据微调的两阶段课程训练。
- **Inference**: 镜头离开再返回时，世界状态与静态属性的演化需要时空索引记忆提供证据，而非仅依赖最近帧。
- **Recommendation**: 做交互式视频世界模型时，可把记忆检索改为位姿-时间覆盖度选择，并用拼接数据构造视外演化训练样本。

**Key figures**

*Framework - Out-of-sight state evolution under camera departures and returns. Given a two-second video prefix or an image, a text prompt, and a camera trajectory that looks away and returns, StateFlow ev*

![StateFlow: Modeling Out-of-Sight State Evolution of Video World Model - framework](res/2612.31529_framework.png)

*Result - Overall framework of StateFlow, an interactive video world model for out-of-sight state evolution. At each rollout step, Space-Time Aware Memory selects a fixed-size long-term memory from the*

![StateFlow: Modeling Out-of-Sight State Evolution of Video World Model - result](res/2612.31529_result.png)

**Why this ranks #8**: 研究视外状态演化：用按相机位姿与时间索引的时空感知记忆为每个生成块挑选覆盖度最高的历史帧，并以视频拼接预训练加定制数据微调的两阶段课程，让 2 秒视频前缀或单图生成离镜再回镜后一致的世界状态。

---

### 9. Learning Action-Conditioned World Model through Point Trajectory Forecasting

**arXiv**: [2612.31674](https://arxiv.org/abs/2612.31674) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-model, point-trajectory, multi-view, diffusion-forcing, manipulation, Computer Science and Engineering | **Categories**: cs.AI | **Pages**: 10

**Authors**: Yuanbin Man; Miao Yin

**Affiliation**: Department of Computer Science and Engineering, University of Texas at Arlington

**Abstract**

> Predicting how the dynamic world evolves in response to robotic actions is fundamental to policy learning and evaluation. In particular, accurate wrist-view prediction is essential for fine-gained manipulation. While recent video world models have explored joint prediction of external and wrist views, maintaining their geometric and temporal consistency remains challenging, as wrist-mounted cameras undergo continuous viewpoint changes during robotic manipulation, unlike fixed external cameras. Consequently, existing approaches often suffer from cross-view inconsistency, geometric drift, and blurry wrist-view predictions. To address these challenges, we propose an action-conditioned multi-view world model that jointly predicts future visual observations and 3D trajectories, explicitly modeling persistent 3D structure to enable geometrically and temporally consistent future state prediction. Specifically, we introduce a Mixture-of-Transformers (MoT) architecture that facilitates feature sharing and mutual information exchange between visual latent and 3D trajectory prediction. Furthermore, we integrate in-flight inference with diffusion forcing to enable efficient long-horizon autoregressive generation. Extensive experiments on the DROID dataset and our in-lab-collected dual-arm robotic manipulation dataset demonstrate that the proposed framework outperforms state-of-the-art world models by approximately 2.2 dB in PSNR and reduces 3D error by 38.9\%, highlighting its effectiveness in generating high-fidelity and geometrically consistent future observations.

**Key findings**

- **Finding**: 在 DROID 与自采双臂操作数据上，该动作条件多视角世界模型比现有最优世界模型 PSNR 高约 2.2 dB，3D 轨迹误差降低 38.9%。
- **Inference**: 显式预测持续 3D 点轨迹能约束腕部相机连续视角变化带来的跨视角不一致与几何漂移。
- **Recommendation**: 多视角机器人视频预测可把 3D 轨迹作为辅助输出流，并用 diffusion forcing 的块缓存做长时推演。

**Key figures**

*Framework - (a) Overview. Three-camera clips are encoded by the frozen Wan VAE and denoised by a diffusion transformer with alternating temporal (T) and spatial (S) blocks, conditioned on camera rays and robot actions. A track stream on the first 14 bl*

![Learning Action-Conditioned World Model through Point Trajectory Forecasting - framework](res/2612.31674_framework.png)

*Result - In-flight denoising. Every n steps, the complete chunk is cached, the oldest cached chunk is evicted, and a new noise chunk is appended, while persistent memory remains unchanged.*

![Learning Action-Conditioned World Model through Point Trajectory Forecasting - result](res/2612.31674_result.png)

**Why this ranks #9**: 把动作条件世界模型同时输出未来视觉与 3D 点轨迹：Mixture-of-Transformers 让视觉潜变量与轨迹流共享特征，结合 in-flight 推理与 diffusion forcing 做长时自回归，在 DROID 与自采双臂数据上比现有最优世界模型 PSNR 高约 2.2 dB、3D 误差降 38.9%。

---

### 10. I Feel How You See: A Dynamics Model for Predicting Forces and Kinematics for High-Touch Robotic Manipulation

**arXiv**: [2612.31969](https://arxiv.org/abs/2612.31969) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, force-prediction, contact-rich, flow-matching, dynamics-model, manipulation, Amazon Robotics | **Categories**: cs.LG, cs.RO | **Pages**: 20

**Authors**: Shivani Kamtikar; Ninad Khargonkar; Joao Marcos Correia Marques; Aditya Mehrotra; Mudit Agrawal; Harpreet Sawhney

**Affiliation**: Amazon Robotics; University of Illinois at Urbana-Champaign

**Abstract**

> In contact-rich manipulation, forces and torques are the fundamental drivers of contact dynamics, dictating how objects move and react to manipulation. Yet most world models today forgo the grounding that comes from predicting plausible force/torque (F/T) traces alongside their predicted robot trajectories. Addressing this gap, we present a Bin Dynamics Model, BDM, for robotic bin stowing via different space-creating sweep motions. Conditioned solely on pre-contact information (an RGB-D image, item segmentation, and the planned blade sweep), a single flow-matching velocity field jointly generates two latent streams: a physics latent that decodes to the full F/T trace and end-effector trajectory, and a vision latent that predicts the DINO embeddings of the post-contact scene. Evaluated on real-robot cycles, BDM reduces trajectory CRPS by ~75% (0.009 vs. 0.036) over the strongest generative action-model baseline and trajectory RMSE by ~26% (0.025 vs. 0.034 m) over the strongest baseline overall. Lightweight heads on the predicted latents further drive downstream tasks such as predicting the space created after a sweep, reaching sub-centimeter accuracy compared to a task-specific regression baseline.

**Key findings**

- **Finding**: 在真实机器人料箱扫掠任务上，BDM 将末端轨迹 CRPS 从 0.036 降到 0.009（约降 75%），RMSE 从 0.034 m 降到 0.025 m（约降 26%），并以轻量头预测扫掠后腾出空间达亚厘米精度。
- **Inference**: 把力/力矩轨迹与几何运动一起作为世界模型输出，可弥补多数世界模型忽略接触力学的缺口。
- **Recommendation**: 接触密集操作的世界模型应纳入力/力矩预测分支，并可用预测潜变量挂接下游回归头复用。

**Key figures**

*Framework - Blade-sweep stowing task. Top: pre- and post-contact RGB views of the bin, before and after the robot blade sweep. Bottom: the blade is inserted into a packed bin and swept to displace items*

![I Feel How You See: A Dynamics Model for Predicting Forces and Kinematics for High-Touch Robotic Manipulation - framework](res/2612.31969_framework.png)

*Result - BDM overview. A factored flow-matching DiT, conditioned only on pre-contact signals (frozen DINOv3 pre-stow image features, segmentation, depth, and the planned sweep), jointly generates a p*

![I Feel How You See: A Dynamics Model for Predicting Forces and Kinematics for High-Touch Robotic Manipulation - result](res/2612.31969_result.png)

**Why this ranks #10**: 面向高接触的料箱扫掠取放，只给接触前 RGB-D、物品分割与规划扫掠动作，用单一 flow-matching 速度场联合生成物理潜变量（解码为力矩轨迹与末端轨迹）和视觉潜变量（预测接触后 DINO 特征），轨迹 CRPS 降约 75%、RMSE 降约 26%。

---

### 11. SlotWorld: A Fast Object-Centric World Model for Robot Learning

**arXiv**: [2612.32619](https://arxiv.org/abs/2612.32619) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, object-centric, world-model, robot-learning, model-based-rl, air-hockey, New York University | **Categories**: cs.CV, cs.LG, cs.RO | **Pages**: 23

**Authors**: Liangguang Zhou; Charles Cheng Ji; Tianxing Zhou; Lerrel Pinto; Nicklas Hansen; Irmak Guzey

**Affiliation**: New York University; Tsinghua University

**Abstract**

> World models let robots plan and learn policies without costly trials on real hardware. Existing world models typically learn dynamics on top of a frozen visual representation that was never trained to be predictable, and are either too slow for policy learning or inaccurate over long horizons. We present SlotWorld, a world model that represents every frame with a few object slots and learns them jointly with their action-conditioned dynamics, predicting hundreds of steps from a single frame. This small object-centric state makes its rollouts up to two orders of magnitude faster than prior world models, fast enough to run as a real-time interactive simulator on a consumer GPU. SlotWorld predicts long rollouts of real bimanual manipulation and dynamics more accurately than prior world models, and makes reinforcement learning in imagination practical. An air-hockey policy trained inside SlotWorld in 29s beats one trained for over 15 hours inside a state-of-the-art video world model. SlotWorld also supports planning and behavior cloning, and renders 3-D scenes better than a recent 3-D world model.

**Key findings**

- **Finding**: SlotWorld 的物体中心状态让 rollout 比先前世界模型快至多两个数量级，在其内部 29 秒训练的气垫球策略超过在 SOTA 视频世界模型中训练 15 小时以上的策略。
- **Inference**: 把表示学成可预测的小型物体槽位，比在冻结视觉特征上拟合动力学更快也更准，足以支撑想象中强化学习。
- **Recommendation**: 做想象中强化学习或长时规划时，优先试物体 slot 状态加联合动力学训练，并在消费级 GPU 上验证实时性。

**Key figures**

*Framework - SlotWorld represents a scene by a few learned object slots. (Left) A 3D scene of a cloth held by two robot arms, fused from RGB-D cameras into voxels (top), and its learned division into obj*

![SlotWorld: A Fast Object-Centric World Model for Robot Learning - framework](res/2612.32619_framework.png)

*Result - Overview of SlotWorld. The encoder φ maps each frame to N slots on the unit hypersphere; on real air hockey, shown here, they bind to the two mallets, the puck, and the table. The dynamics m*

![SlotWorld: A Fast Object-Centric World Model for Robot Learning - result](res/2612.32619_result.png)

**Why this ranks #11**: 用少量物体 slot 表示每帧并与动作条件动力学联合学习，rollout 比先前世界模型快至多两个数量级，可在消费级 GPU 上当实时交互模拟器；在 SlotWorld 内 29 秒训出的气垫球策略胜过在视频世界模型中训练 15 小时以上的策略。

---

### 12. How World Models Misjudge Actions: A Case Study of LeWM

**arXiv**: [2612.32755](https://arxiv.org/abs/2612.32755) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-model, action-misjudgment, planner-analysis, diagnostic-study, Johns Hopkins University | **Categories**: cs.AI, cs.LG, cs.RO | **Pages**: 30

**Authors**: Yingjie Lei

**Affiliation**: Johns Hopkins University

**Abstract**

> World models guide planning by comparing predicted action consequences, yet the distinctions they make need not match those that matter for execution. We study this mismatch in LeWorldModel (LeWM) across Reacher, TwoRoom, Cube, and PushT through matched candidate executions and controlled interventions on physical states, commands, scoring, and output formation. Across all four tasks, realized-endpoint scoring ranks candidates better than predicted-endpoint scoring, and interventions reveal mismatches in both directions. Cube's action encoder nearly ignores differences that move the object, whereas TwoRoom predictions respond to command differences discarded by execution clipping. Reacher's single-frame input conceals velocities that alter future motion, and PushT scoring cross terms involving orientation edits and prediction error can reinforce or offset physical misrankings. Elite averaging can pass ignored action differences into execution or break equivalence between interchangeable commands, altering success without changing selected members. Guided by these diagnoses, three training-free planner changes improve 50-step success in Cube, Reacher, and PushT, whereas tested architectural and training changes yield no reliable gain over their controls. Beyond LeWM, realized-endpoint scoring also improves ranking over predicted endpoints for both DINO-WM and JEPA-WM on Wall and for JEPA-WM on PushT.

**Key findings**

- **Finding**: 在 Reacher、TwoRoom、Cube、PushT 四个任务上，真实终点打分对候选的排序一致优于预测终点打分，且 LeWM 在 Cube 的动作编码器几乎忽略会移动物体的动作差异。
- **Inference**: 世界模型对动作的区分与执行真正关心的区分并不一致，误判可来自动作编码、指令裁剪、单帧输入与打分整合多个环节。
- **Recommendation**: 评估世界模型规划器时同时对比预测终点与真实终点打分，并在替换架构前先试免训练的打分与候选处理修改。

**Key figures**

*Framework - Study design (schematic). The dashed branch executes the same candidates and encodes realized outcomes for offline comparison, outside native planning. Numbers mark intervention sites: (1) r*

![How World Models Misjudge Actions: A Case Study of LeWM - framework](res/2612.32755_framework.png)

*Result - Model responses and physical outcomes. (a) Cube: null-space exchanges preserve retained action components and barely change first-layer responses, but same-start executions leave block posit*

![How World Models Misjudge Actions: A Case Study of LeWM - result](res/2612.32755_result.png)

**Why this ranks #12**: 系统诊断 LeWorldModel 在 Reacher、TwoRoom、Cube、PushT 四个任务上的动作误判：真实终点打分始终优于预测终点打分，Cube 的动作编码器几乎忽略会移动物体的差异，据此提出的三项免训练规划器修改提升了 50 步成功率，而测试的架构与训练改动均无可靠收益。

---

### 13. ChangeJEPA: Learning and Planning in the Space of Changes

**arXiv**: [2612.32781](https://arxiv.org/abs/2612.32781) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, jepa, world-model, planning, change-prediction, Hohai University | **Categories**: cs.CV, cs.RO | **Pages**: 12

**Authors**: Liang Yao; Fan Liu; Hongbo Lu; Xiang Gu; Yijun Shen; Chuanyi Zhang; Pai Peng

**Affiliation**: Hohai University; Key Laboratory of Water Big Data Technology of the Ministry of Water Resources; Shanghai Jiao Tong University; COWARobot; East China Normal University

**Abstract**

> A world model for planning should focus its predictive capacity on the changes that determine whether an agent reaches its goal. Joint-embedding predictive architectures (JEPAs) abstract away pixel-level detail, yet predicting future embeddings can still reward a model for reproducing static scene features that do little to distinguish the outcomes of different actions. We theoretically show that, for a class of geometric planning tasks, predicting task-relevant changes alone is sufficient to recover the same plan rankings and optimal decisions as predicting full future states. Building on this result, we introduce ChangeJEPA, a world model that learns and plans in the same space of geometric changes. During training, ChangeJEPA uses visual observations and action sequences to predict only cumulative changes in position, angle, and apparent scale measured directly from RGB trajectories. At planning time, ChangeJEPA measures the desired change between the current and goal images and ranks candidate action sequences by how closely their predicted effects match that change. With just two to six predicted scalars per horizon, ChangeJEPA achieves 90.61\% mean success across TwoRoom, PushT, Reacher, and Cube. Code will be publicly available at https://github.com/1e12Leon/ChangeJEPA

**Key findings**

- **Finding**: ChangeJEPA 每个预测时域只输出 2 到 6 个几何变化标量，在 TwoRoom、PushT、Reacher、Cube 上取得 90.61% 平均成功率。
- **Inference**: 预测未来嵌入会奖励模型复现与动作区分无关的静态场景特征，改预测累积变化能更聚焦任务相关动力学。
- **Recommendation**: 几何与导航类规划任务可尝试用变化空间的少量标量替代高维未来状态预测，作为更轻的规划目标空间。

**Key figures**

*Framework - What should a world model predict? In TwoRoom,*

![ChangeJEPA: Learning and Planning in the Space of Changes - framework](res/2612.32781_framework.png)

*Result - Learning and planning with ChangeJEPA. The predictor accumulates changes across action blocks (left). The target branch*

![ChangeJEPA: Learning and Planning in the Space of Changes - result](res/2612.32781_result.png)

**Why this ranks #13**: 理论证明在几何规划任务中只预测任务相关变化即可恢复与预测完整未来状态相同的计划排序；实现上每个时域仅预测 2–6 个标量（位置、角度、表观尺度累积变化），在 TwoRoom、PushT、Reacher、Cube 上达到 90.61% 平均成功率。

---

### 14. FoCo-WAM: Force-Enhanced Counterfactual World Action Models for LLM-Based Robot Agents

**arXiv**: [2612.34891](https://arxiv.org/abs/2612.34891) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-action-model, force-prediction, counterfactual, llm-planner, contact-rich, OriginFlow | **Categories**: cs.RO | **Pages**: 19

**Authors**: Jiachen Zhang; Kexin Chen; Wei Cheng; Junlin Wu; Binbin Chen; Yongxiang Tang; Jingyuan Zhang; Yuyang Du; Shentao Qin

**Affiliation**: OriginFlow; Peking University; University of California, San Diego

**Abstract**

> Fine-grained manipulation is often decided by millimeters, yet robot agents built on large language models (LLMs) plan mainly from images and observe contact forces only after an action has failed. We introduce FoCo-WAM, a force-enhanced counterfactual world action model that equips an LLM planner with physical foresight before acting. Given a proposed motion, FoCo-WAM predicts how contact forces and physical outcomes (such as jamming, slip, or obstructed motion) will change relative to holding still, so the planner can identify failure modes and refine the action before execution. We pre-train visuo-tactile priors on 1,000 h of human demonstrations and transfer them into a single task-agnostic dual-arm model trained with scale-normalized objectives that prevent action-ignoring shortcuts. At inference time, FoCo-WAM evaluates local action perturbations at low latency, calibrates force scale online to unseen contact stiffnesses, and uses uncertainty gating to regulate when counterfactual guidance modifies a proposed action. Across five contact-rich bimanual tasks in RoboDojo, an LLM agent equipped with FoCo-WAM more than doubles average stage progress over vision alone (20.8 to 42.2 out of 100) and outperforms reactive force feedback (24.1) by 18.1 points; on a physical dual-arm robot, it lifts task success from 30% to 70% over vision alone. We will release our code, pre-trained models, and human visuo-tactile dataset.

**Key findings**

- **Finding**: 在 RoboDojo 五个接触密集双臂任务上，接入 FoCo-WAM 的 LLM 智能体平均阶段进度从纯视觉的 20.8 升到 42.2（满分 100），超过反应式力反馈的 24.1 达 18.1 点；真机双臂任务成功率从 30% 升到 70%。
- **Inference**: 在执行前用反事实力觉预判暴露卡滞、打滑与受阻等失效模式，比事后反应式力反馈更有效。
- **Recommendation**: 面向毫米级精度的 LLM 机器人代理可在动作前加入反事实力预测分支，并在线校准到未知接触刚度。

**Key figures**

*Framework - Overview of FoCo-WAM. Left: Human visuo-tactile pre-training (1,000 h; open-sourced) learns transferable five-finger force*

![FoCo-WAM: Force-Enhanced Counterfactual World Action Models for LLM-Based Robot Agents - framework](res/2612.34891_framework.png)

*Result - Architecture and counterfactual reasoning pipeline of FoCo-WAM. (a) Factorized human priors. Egocentric stereo video*

![FoCo-WAM: Force-Enhanced Counterfactual World Action Models for LLM-Based Robot Agents - result](res/2612.34891_result.png)

**Why this ranks #14**: 给 LLM 规划器装上接触前的反事实力觉预判：从 1,000 小时人类视触演示预训练先验并迁移到任务无关双臂模型，RoboDojo 五个接触密集任务上平均阶段进度从 20.8 升到 42.2（满分 100），超过反应式力反馈的 24.1 达 18.1 点，真机双臂成功率从 30% 升到 70%。

---

### 15. You Only Dream Once: Checking Where Imagination Errors Differ in World-Model Planning

**arXiv**: [2612.35444](https://arxiv.org/abs/2612.35444) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, planning, world-model, check-allocation, imagination-error, University of Central Florida | **Categories**: cs.AI | **Pages**: 43

**Authors**: Bo Yan; Qi Zhang; Ziwen Kan; Zhen Tan; Tianlong Chen; Song Wang

**Affiliation**: University of Central Florida; Independent Researcher; Stevens Institute of Technology; University of North Carolina at Chapel Hill

**Abstract**

> Planning with a learned world model has become a common way for robots to act: the planner imagines the outcomes of many candidate plans and executes the one with the best imagined score, called the leader. However, imagination is imperfect, and near contact a small imagination error can make the leader fail when executed. A slower but more accurate checker, such as a simulator, a digital twin or a larger world model, can expose such failures, yet its cost allows only a few checks per decision. The planner must therefore decide which candidates to check before knowing which of them can improve on the leader. Existing allocation rules check the candidates that the world model ranks highest, re-imagine them, or rerank them using the world model's own outputs. All of these share the world model's error, and a check can change the decision only where the checked candidate errs differently from the leader. To address this gap, we introduce YODO (You Only Dream Once), a training-free check-allocation algorithm that imagines every candidate once, checks the leader, and gives the remaining checks to candidates from other sources, such as scripts, policies or other planners, whose proposals are produced without the world model's ranking. When these sources compete for checks, YODO orders them by how weakly their errors correlate with the leader's on a few development episodes. Even a script that holds the arm still, which never succeeds on its own, becomes useful: at the steps where holding still beats the leader, the planner executes it instead. Across ten settings and five world models, YODO outperforms random checking, published check-allocation rules and a learned reranker at equal checks, raising average success by 22.7 points over planning without checks. On recorded real-world navigation, its routes also stay closer to the driven routes than those of the official planner.

**Key findings**

- **Finding**: 在十个设置与五个世界模型上，YODO 在相同检查预算下优于随机检查、已发表检查分配规则与学习重排器，相比无检查规划平均成功率提升 22.7 点。
- **Inference**: 一次检查只有在其候选与领导者误差不同源时才可能改变决策，所以检查预算应分配给误差相关性弱的不同来源候选。
- **Recommendation**: 世界模型规划器可把保持不动这类永不单独成功的朴素脚本也纳入候选池，并在少量开发回合上估计误差相关性来排序检查来源。

**Key figures**

*Framework - Checking candidates ranked by imagination repeats the leader’s failure, whereas YODO checks a candidate from another source. Both rows show one decision of the world model LeWM [55] on OGBen*

![You Only Dream Once: Checking Where Imagination Errors Differ in World-Model Planning - framework](res/2612.35444_framework.png)

*Result - The settings span planning from pixels, from states and on real-world video. Each cell shows one frame and, below it, the setting and its world model (Tab. S1). Frames of the four settings f*

![You Only Dream Once: Checking Where Imagination Errors Differ in World-Model Planning - result](res/2612.35444_result.png)

**Why this ranks #15**: 指出按世界模型自身排序去检查候选会重复领导者的同类错误，提出免训练检查分配算法 YODO：每个候选只想象一次、检查领导者，其余预算交给来自脚本、策略或其他规划器的候选，在十个设置与五个世界模型上把平均成功率较无检查规划提高 22.7 点。

---

### 16. Atlas: Persistent Spatial Memory for Map-Grounded World Generation

**arXiv**: [2612.35528](https://arxiv.org/abs/2612.35528) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-model, spatial-memory, map-grounding, video-generation, minecraft, Odyssey | **Categories**: cs.AI, cs.CV, cs.LG | **Pages**: 15

**Authors**: Alexander Pondaven; Jenny Seidenschwarz; Sirish Srinivasan; Philip Torr; Jeffrey Hawke; Fabio Pizzati; Jesse Allardice

**Affiliation**: Odyssey; University of Oxford; MBZUAI

**Abstract**

> Recent developments in video world modeling allow for interactive exploration of generated environments. However, those models struggle to maintain a consistent memory of the world: when returning to a previously explored area, they generate a different world from the one observed before. Retrieving past frames only partially solves this issue as its cost grows with generation length rather than world size, and stored frames become stale as the world changes. We propose Atlas to learn an implicit, map-grounded world memory. Atlas jointly generates the first-person view and an abstract top-down map of the world, conditioned on an expandable memory that spans the explored world. Because the model generates its own map, memory cells can be tied to map locations, so the memory is read and updated recurrently by location rather than by time. On Minecraft villages, Atlas outperforms baselines based on frame retrieval, 3D world states and latent registers, restoring the identity of the mob seen before in 77% of returns within the map, against at most 21% for the baselines. We further show that Atlas extends to dynamic scenes, updating its memory as the world changes. Anchored to the map, the same memory can also be shared between multiple characters.

**Key findings**

- **Finding**: 在 Minecraft 村庄任务中，Atlas 在返回地图内地点时恢复先前所见生物身份的比例达 77%，而基于帧检索、3D 世界状态与潜在寄存器的基线至多 21%。
- **Inference**: 把记忆锚定在自生成地图位置上，记忆成本随世界规模而非生成长度增长，也便于多角色共享同一记忆。
- **Recommendation**: 交互式视频世界模型若需长期一致性，可用联合生成俯视地图把记忆索引从时间换成空间位置，并支持动态场景更新。

**Key figures**

*Framework - Consistent world generation with Atlas. Atlas jointly generates first-person views and a schematic top-down map, using map locations to store and retrieve appearance memory. This supports co*

![Atlas: Persistent Spatial Memory for Map-Grounded World Generation - framework](res/2612.35528_framework.png)

*Result - Overview of Atlas. Given recent views, maps and action at, Atlas jointly generates the next view and map, conditioned on retrieved appearance memory and cached layout. Eligible revisited map*

![Atlas: Persistent Spatial Memory for Map-Grounded World Generation - result](res/2612.35528_result.png)

**Why this ranks #16**: 让模型同时生成第一人称视角与俯视地图，把记忆单元绑定到地图位置而非时间、按地点读写与更新，克服帧检索成本随生成长度膨胀与存储帧过期的问题；在 Minecraft 村庄上返回时恢复先前生物身份达 77%，而帧检索、3D 世界状态与潜在寄存器基线至多 21%。

---

## 具身智能与机器人学习 · `embodied` (16 papers)

### 17. Vision-Grounded Metric Primitives for Precise and Compositional Robotic Manipulation

**arXiv**: [2612.21781](https://arxiv.org/abs/2612.21781) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, manipulation, metric-primitives, vlm-planning, geometric-constraints, benchmark, College of Computer Science & Software | **Categories**: cs.RO | **Pages**: 24

**Authors**: Zhongben Gong; Zicheng Huang; Kangwen Sun; Xiaoqun Wu; Mingyang Zhou; Hui Huang

**Affiliation**: College of Computer Science & Software Engineering, Shenzhen University

**Abstract**

> Robotic manipulation requires both flexible instruction understanding and precise geometric execution, from numerical placement constraints and object-attribute comparisons to ordered multi-step operations. Despite advances in vision-language-action (VLA) models, satisfying explicit metric and compositional constraints remains challenging. We introduce VGMP (Vision-Grounded Metric Primitives), a framework for closed-loop manipulation that reconstructs object-centric geometry from calibrated multi-view RGB-D observations using visual semantic priors and instance segmentation. Each primitive records object geometry, supporting visual evidence, and associations across observations. A language model uses this representation to plan actions, which VGMP checks against geometric constraints before execution. We introduce MetricComp-Bench, a six-family benchmark for manipulation under geometric and compositional distribution shifts. Across 218 simulated conditions, VGMP achieves 83.9% strict physical success, compared with 61.9% for the same language model planning from annotated images and 50.9% for the strongest of four fully fine-tuned $π_{0.5}$ baselines. Metric inputs also yield higher success when the model generates policy programs (62.4% vs. 40.8%). In several settings, VLA policies perform better with visually marked targets than with numerical instructions. We further evaluate VGMP on language-constrained packing in RealPack, multi-layer packing in PackLab-Bench, and real-world manipulation with an xArm7 robot.

**Key findings**

- **Finding**: 在 MetricComp-Bench 的 218 个仿真条件下，VGMP 严格物理成功率 83.9%，高于同一语言模型从标注图像规划的 61.9% 及四个全微调 π0.5 基线中最强的 50.9%；模型生成策略程序时度量输入为 62.4% 对 40.8%。
- **Inference**: 把数值放置约束与物体属性比较交给显式度量几何表示，比让 VLA 直接从图像隐式满足几何约束更可靠。
- **Recommendation**: 涉及数值距离、属性比较与多步顺序的操作任务，可先构建物体中心度量基元再做规划与执行前几何校验。

**Key figures**

*Framework - Three representative manipulation tasks from our state- conditioned π0.5 evaluations, showing initial scenes, abbreviated language instructions, and task-family strict success rates. (a,b) P*

![Vision-Grounded Metric Primitives for Precise and Compositional Robotic Manipulation - framework](res/2612.21781_framework.png)

*Result - Overview of our framework, illustrated by a recorded height-sorting episode. Multi-view RGB-D observations are converted into metric primitives, which the language planner combines with the*

![Vision-Grounded Metric Primitives for Precise and Compositional Robotic Manipulation - result](res/2612.21781_result.png)

**Why this ranks #17**: 用标定多视角 RGB-D 重建以物体为中心的度量基元，让语言模型据此规划并在执行前做几何约束校验；在自建六族 MetricComp-Bench 的 218 个仿真条件下达 83.9% 严格物理成功率，同模型从标注图像规划为 61.9%，四个全微调 π0.5 基线中最强为 50.9%。

---

### 18. Scaling Embodiments for Robot Manipulation

**arXiv**: [2612.31577](https://arxiv.org/abs/2612.31577) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, cross-embodiment, robot-foundation-model, simulation, embodiment-token, Stanford University | **Categories**: cs.AI, cs.LG, cs.RO | **Pages**: 7

**Authors**: Bo Ai; Shresth Grover; Darin Djapri; Etienne Casanova; Marcel Torne; Yixuan Huang; Jiankai Sun; Tom Silver; Anirudha Majumdar; Dhruv Shah; Chelsea Finn

**Affiliation**: Stanford University; Princeton University

**Abstract**

> Robot foundation models underpin the vision of controlling any robot to perform any task, but existing robot datasets cover only a sparse set of embodiments, fundamentally limiting the breadth of cross-embodiment transfer. We introduce a training recipe that enables a single policy to control robots that differ in sensing, kinematics, dynamics, actuation, and control interfaces, seen or unseen during training. The core idea is to leverage simulation to generate demonstrations from many embodiment variations at scale, and to encode each embodiment as a token that conditions the policy, so that it learns control signals as an explicit function of the embodiment. Trained on public robot datasets and 1.4 million demonstrations across 86,000 generated embodiments from simulation, our policy, CORES, transfers zero-shot to embodiments absent from its training data, including two TidyBots with xArm and Kinova arms, respectively, and a static YAM. These results establish large-scale embodiment variation and explicit embodiment conditioning as a feasible route to generalist policies that broadly transfer across robot embodiments.

**Key findings**

- **Finding**: CORES 用公开机器人数据加仿真生成的 86,000 个形态与 1.4M 条演示训练单一策略，零样本迁移到训练中缺席的两种 TidyBot（xArm 与 Kinova 臂）以及静态 YAM 平台。
- **Inference**: 把形态显式编码成 token 并大规模覆盖传感、运动学与驱动差异的仿真形态，是通用机器人策略获得跨形态迁移的可行路径。
- **Recommendation**: 构建通用操作策略时可在仿真中扩展形态分布并用形态 token 条件化，再检验对未见硬件的零样本迁移。

**Key figures**

*Framework - One policy across the embodiment space. The surface illustrates a distribution over the high-dimensional embodiment space, where each point is a robot embodiment. Fitting this distribution to*

![Scaling Embodiments for Robot Manipulation - framework](res/2612.31577_framework.png)

*Result - Overview. (a) We fit a distribution over embodiments to commonly used robot arms, and the figure shows a schematic representation of this high-dimensional distribution. We create each robot by*

![Scaling Embodiments for Robot Manipulation - result](res/2612.31577_result.png)

**Why this ranks #18**: 提出跨形态单一策略训练配方：用仿真批量生成 86,000 个形态变体与 1.4M 条演示，并把每个形态编码为条件 token 让策略显式以形态为函数输出控制信号，零样本迁移到训练中未见的两台 TidyBot（xArm 与 Kinova 臂）以及静态 YAM。

---

### 19. CLEAR: Combining Scene Changes and Action Trajectories for Robot Control

**arXiv**: [2612.33052](https://arxiv.org/abs/2612.33052) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, world-action-model, effect-conditioning, flow-matching, policy-learning, University of Science and Technology of | **Categories**: cs.AI, cs.RO | **Pages**: 33

**Authors**: Jingxin Wang; Mingya Liu; Zhihao Xie; Junchao Huang; Feifan Huang; Shucheng Tu; Yan Xia; Li Jiang; Xinting Hu

**Affiliation**: University of Science and Technology of China; Huazhong University of Science and Technology; The Chinese University of Hong Kong, Shenzhen

**Abstract**

> World-action models guide robot control by anticipating how a scene will change. However, similar visual transitions can arise from trajectories with different motion paths, orientation changes, and gripper timing. Learning to reconstruct future observations therefore does not ensure that the resulting representation captures how the change is carried out. We introduce CLEAR, which combines representations of scene changes and action trajectories. Its geometry-regularized effect space encourages transitions with similar scene changes to have nearby effect representations. Differences between frozen current and future visual features define the similarity reference, adding relational supervision beyond reconstruction. An effect-conditioned ActionVAE learns action-trajectory representations from demonstrations. Through effect-guided policy learning, the policy predicts an effect, decodes it into future visual features, and uses dense transition features to predict an action latent that conditions a flow-matching expert. CLEAR achieves average success rates of 99.1% across the four LIBERO task suites and 93.86% / 90.92% under RoboTwin clean / randomized evaluation, respectively. On three real-world tasks with deliberately diverse demonstration trajectories, CLEAR achieves 68.9% average success and reduces mean successful execution time by 43.6--45.5% relative to $π_{0.5}$.

**Key findings**

- **Finding**: CLEAR 在 LIBERO 四个任务套件上平均成功率 99.1%，在 RoboTwin 干净与随机化评测下为 93.86% 与 90.92%，三个真机任务平均 68.9% 并把成功执行平均耗时相对 π0.5 降低 43.6–45.5%。
- **Inference**: 仅重建未来观测不足以刻画同一场景变化如何被不同动作轨迹实现，显式分离效果表示与动作轨迹表示可补上这一缺失。
- **Recommendation**: 研究世界动作模型时可按效果-动作双通路设计，并用冻结视觉特征差作为关系监督约束相似场景变化的效果表示。

**Key figures**

*Framework - Endpoint-similar, execution-different windows. (a) Two executions share endpoints but differ in intermediate motion. (b) Conditional densities p(ze | It, It+∆) and p(za | ze, st) illustrate*

![CLEAR: Combining Scene Changes and Action Trajectories for Robot Control - framework](res/2612.33052_framework.png)

*Result - Overview of our effect–action architecture. Stage 1 learns (a) the effect representation, then (b) the ActionVAE with the effect encoder fixed; ze, za are reconstruction samples. Stage 2 tra*

![CLEAR: Combining Scene Changes and Action Trajectories for Robot Control - result](res/2612.33052_result.png)

**Why this ranks #19**: 把场景变化表示与动作轨迹表示结合：几何正则化效果空间让相似场景变化靠近，ActionVAE 从演示学轨迹潜变量，效果引导策略预测效果、解码未来视觉特征再驱动 flow-matching 专家；LIBERO 四个套件平均 99.1%，RoboTwin 干净与随机化 93.86% 与 90.92%，三个真机任务平均 68.9% 且执行时间降 43.6–45.5%。

---

### 20. NoteVLA: Vision Language Models That Take Notes for Non-Markovian Manipulation Tasks

**arXiv**: [2612.33253](https://arxiv.org/abs/2612.33253) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, vla, long-horizon-memory, structured-notes, non-markovian, Harbin Institute of Technology | **Categories**: cs.CV, cs.RO | **Pages**: 9

**Authors**: Yaxin Zhao; Dianye Huang; Chenwei Wang; Yan Li; Zhongliang Jiang

**Affiliation**: Harbin Institute of Technology; Medical Intelligence and Robotic Cognition (MIRoC) Lab, Department of Mechanical Engineering, The University of Hong Kong (HKU); The Hong Kong University of Science and Technology (Guangzhou)

**Abstract**

> Most vision-language-action (VLA) models rely solely on the current observation, failing to capture the non-Markovian nature of long-horizon tasks where identical instructions and current observations demand different actions. Existing representations struggle to unify fidelity, efficiency, and interpretability, because semantic abstractions discard granular recent dynamics, full histories incur prohibitive overhead, and continuous latents remain opaque. In this work, we introduce \method, a framework that enables VLAs to actively ``take notes'' over long horizons by decoupling memory across timescales and modalities. For short-term memory, we track task-relevant objects online from RGB and annotate their trajectories over only the last action chunk directly on the current image. Grounded in this visual evidence, \method\ then progressively updates a three-level structured language memory from recording object motions (Action), checklist progress (Subtask) to termination status (Task). Moreover, because subtask transitions are formulated as explicit text edits, an off-the-shelf external VLM agent can verify completion claims against before-and-after images and rectify errors at test time without retraining the policy. Experimental results demonstrate substantial gains, compared with baseline, improving average success rates from 21.5\% to 58.5\% (64.6\% with external agent verification) across 26 tasks on \bench, from 65.2\% to 93.0\% across 10 tasks on LIBERO-Mem, and from 0\%--25\% to 65\%--90\% across three memory-dependent tasks on a physical Dobot arm. Project website: https://notevla-proj.github.io/

**Key findings**

- **Finding**: 在 26 个 RoboMemArena 任务上 NoteVLA 把平均成功率从 21.5% 提到 58.5%（加外部代理验证 64.6%），10 个 LIBERO-Mem 任务从 65.2% 提到 93.0%，Dobot 真机三个记忆相关任务从 0%–25% 提到 65%–90%。
- **Inference**: 用可编辑文本记录动作、子任务与任务进度，比连续潜变量或完整历史更省且能被外部 VLM 审查修正。
- **Recommendation**: 非马尔可夫长程操作可在策略内堆叠图上轨迹与结构化文本笔记，并在测试时接入外部 VLM 核对子任务完成。

**Key figures**

*Framework - Existing memory representations (a-c), and NoteVLA (d), which annotates the object trajectories of the last action chunk on the front image and updates a three-level structured language memory*

![NoteVLA: Vision Language Models That Take Notes for Non-Markovian Manipulation Tasks - framework](res/2612.33253_framework.png)

*Result - Task success rate (%) on RoboMemArena (26 tasks) and LIBERO- Mem (ten tasks), without and with the external agent. The baselines on RoboMemArena are the entries of its verified leaderboard.*

![NoteVLA: Vision Language Models That Take Notes for Non-Markovian Manipulation Tasks - result](res/2612.33253_result.png)

**Why this ranks #20**: 让 VLA 在长时程中主动记笔记：短期记忆把最近动作块内任务相关物体轨迹标在图上，长期用三级结构化语言记忆记录动作、子任务与终止状态，并可由外部 VLM 代理测试时比对前后图像纠错；26 个 RoboMemArena 任务平均成功率从 21.5% 提到 58.5%（外部代理 64.6%），LIBERO-Mem 从 65.2% 提到 93.0%，真机三个记忆任务从 0%–25% 提到 65%–90%。

---

### 21. DexWLA: Scaling Embodied Foundation Models for Agentic Dexterous Manipulation

**arXiv**: [2612.35449](https://arxiv.org/abs/2612.35449) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, dexterous-manipulation, vision-language-action, agentic-robotics, scaling-law, Sharpa Robotics & SJTU | **Categories**: cs.AI, cs.RO | **Pages**: 54

**Authors**: Sharpa; :; Shuai Chen; Yiming Chen; Yiyang Chen; Zhongxi Chen; Zhijie Deng; Xiaoyang Du; Haotian He; Xiao Huang; Jiachun Jin; Jiacheng Li

**Affiliation**: Sharpa Robotics & SJTU

**Abstract**

> Agentic robotics extends the capabilities of vision-language models (VLMs) from the digital realm to the physical world. However, directly relying on VLMs for physical execution often incurs high computational overhead and leads to open-loop control, which is particularly problematic in dexterous manipulation. We advocate for a two-level architecture for agentic dexterous manipulation, with a general-purpose VLM for semantic reasoning and an embodied foundation model for reactive physical control, and instantiate the latter as a Dexterous World-Language-Action (DexWLA) model. We design DexWLA around three core capabilities: (i) multi-granularity instruction following with diverse linguistic and visual prompts, (ii) heterogeneous data integration, from egocentric videos to teleoperated tactile recordings, and (iii) omni-world modeling with privileged information about physical dynamics across modalities. We also develop an agentic harness to connect DexWLA with the VLM through multimodal prompts and a critic, for real-time human-robot interaction and closed-loop recovery. As we scale egocentric video pre-training to 32k hours, DexWLA shows a more favorable scaling law on dexterous hand tasks than on parallel-jaw gripper tasks, with success rate gains 2.4x as large under matched downstream supervision. In simulation, DexWLA achieves state-of-the-art results on MoMaInf Kitchen10 with the 22-DoF Sharpa W01 hand, as well as Bench2Dex, DexJoCo, and RoboCasa-GR1. On the real-world Sharpa North platform, DexWLA runs at 25 Hz, achieves 65% zero-shot success rate on 10 diverse tasks, and outperforms the strongest baselines by up to 35% on 6 contact-rich tasks after fine-tuning. Our agentic system reacts to user interruptions in 146.6 ms on average. In a puzzle game with external disturbances, it completes 92.1% of puzzles, whereas a Code as Policy baseline completes only 55.6%.

**Key findings**

- **Finding**: DexWLA 以约 32,000 小时第一人称人类视频、2,800 小时跨形态机器人轨迹与 2,400 小时视触觉演示为训练语料，在 Sharpa North 平台以 25 Hz 运行，10 个任务零样本成功率 65%，微调后在 6 个接触密集任务上领先最强基线最多 35%。
- **Inference**: 把语义推理交给通用 VLM、把反应式控制交给灵巧世界-语言-动作模型，可兼顾计算开销与高频闭环恢复。
- **Recommendation**: 做灵巧手操作时可用 32k 小时级第一人称视频预训练并配 agentic harness，以支撑用户中断约 146.6 ms 响应的实时交互。

**Key figures**

*Framework - Overview of DexWLA. Left: Training corpus combining egocentric human videos (∼32,000 h), cross- embodiment robot trajectories (∼2,800 h), and Sharpa visuotactile demonstrations (∼2,400 h). Ce*

![DexWLA: Scaling Embodied Foundation Models for Agentic Dexterous Manipulation - framework](res/2612.35449_framework.png)

*Result - DexWLA training data. The manipulation pyramid (left) combines egocentric human data (∼32,000 h), cross-embodiment robot trajectories (∼2,800 h), and Sharpa visuotactile demonstrations (∼2,40*

![DexWLA: Scaling Embodied Foundation Models for Agentic Dexterous Manipulation - result](res/2612.35449_result.png)

**Why this ranks #21**: 提出通用 VLM 语义推理加具身基础模型反应式控制的两层架构，DexWLA 融合约 32,000 小时第一人称视频、2,800 小时跨形态机器人轨迹与 2,400 小时视触觉演示；第一人称视频预训练扩到 32k 小时后灵巧手任务增益是同规模平行夹爪任务的 2.4 倍，真机 25 Hz 运行、10 个任务零样本成功率 65%。

---

### 22. Auto-Insert: A Code-as-Policies Framework for Contact-Rich Manipulation

**arXiv**: [2612.22108](https://arxiv.org/abs/2612.22108) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, code-as-policies, contact-rich, insertion, calibration, coding-agent, Dexmal | **Categories**: cs.RO | **Pages**: 18

**Authors**: Shouzhi Zhao; Haoqiang Fan

**Affiliation**: Dexmal

**Abstract**

> Frontier coding agents make Code-as-Policies (CaP) an appealing route to robot manipulation, revising control code directly against hardware APIs without demonstrations or policy training. On contact-rich insertion tasks, however, multi-hour CaP sessions routinely stall in heavy token spend. Inspecting failed revisions shows that agents do not lack coding skill, as they write URDF gravity compensation, subpixel edge fits, and SIFT/ECC registration from scratch. Instead, they fail due to two root causes: hallucination (inferring poses through uncalibrated geometric chains and turning guesses or handful-of-run values into strict runtime assertions that prematurely abort viable trajectories) and ambiguity (relying on brittle pixel rules under shadows and occlusion while diagnosing failures from entangled full rollouts, causing parameter deadlocks and ad-hoc control-flow patches). To overcome both, we distill two principles: (1) use only proven methods, fixing a feed-forward stage topology and building perception on pretrained deep vision models; and (2) use only calibrated data, calibrating alignment references and vision-to-motion maps offline, validating force noise per phase, and forbidding uncalibrated assertions. Built around both principles, Auto-Insert raises unseen success with Codex (gpt-6-astra) from 6/10 to 10/10 on simulated brick assembly in 58% less active time (1.7 h vs. 4.1 h) and from 0/10 to 4/10 on flexible-connector insertion in 75% fewer rollouts (62 vs. 252), while synthesizing standalone controllers on a physical Dexmal Mint arm without a wrist F/T sensor in 4.9 h for flower-ring stacking and 7.5 h for unfixed USB insertion.

**Key findings**

- **Finding**: 用 Codex（gpt-6-astra）时，Auto-Insert 把仿真积木装配未见成功率从 6/10 提到 10/10，活动时间从 4.1 h 降到 1.7 h（少 58%），柔性连接器插入从 0/10 到 4/10 且 rollout 从 252 降到 62（少 75%）。
- **Inference**: 编码代理在接触密集任务失败的主因不是写码能力，而是未标定几何链导致幻觉断言与像素规则歧义造成参数死锁。
- **Recommendation**: 部署编码代理做机器人插入时，离线标定视觉到运动映射并禁止未标定运行时断言，可合成无需 LLM 的独立控制器。

**Key figures**

*Framework - Auto-Insert tasks and candidate convergence vs. token cost. Coding agents (gpt-6-astra) build standalone, zero-LLM controllers across simulated (a) rigid brick assembly and (b) deformable ri*

![Auto-Insert: A Code-as-Policies Framework for Contact-Rich Manipulation - framework](res/2612.22108_framework.png)

*Result - Overview of Auto-Insert around our two principles. Proven methods fix a five-stage feed-forward pipeline across pick and place and extract task landmarks with pretrained deep vision models (*

![Auto-Insert: A Code-as-Policies Framework for Contact-Rich Manipulation - result](res/2612.22108_result.png)

**Why this ranks #22**: 针对 Code-as-Policies 在接触密集插入任务中卡住的问题，提炼两条原则：只用已验证方法并固定前馈阶段拓扑，只用标定数据并禁止未标定运行时断言；用 Codex（gpt-6-astra）把仿真积木装配未见成功率从 6/10 提到 10/10、活动时间降 58%（1.7 h 对比 4.1 h），柔性连接器插入从 0/10 到 4/10 且 rollout 少 75%（62 对比 252）。

---

### 23. SuperDexGen: Generating Dexterous Manipulation Demonstrations from Egocentric Human Videos via Hand-Object Tracking and Contact-Guided Curriculum Learning

**arXiv**: [2612.22349](https://arxiv.org/abs/2612.22349) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, dexterous-manipulation, demonstration-generation, hand-object-tracking, curriculum-learning, State Key Laboratory of Multimodal | **Categories**: cs.RO | **Pages**: 9

**Authors**: Yixuan Li; Huangrui Li; Yongxin Liang; Yuhui Chen; Shengqian Chen; Ziheng Wang; Jian Su; Haoran Li; Dongbin Zhao

**Affiliation**: The State Key Laboratory of Multimodal Artificial Intelligence Systems, Institute of Automation, Chinese Academy of Sciences; University of Chinese Academy of Sciences; AGIBOT Innovation (Shanghai) Technology Co., Ltd.

**Abstract**

> Egocentric videos of human manipulation offer an accessible and diverse source of data for robot learning. However, unreliable hand-object references and the computational cost of physics-based optimization hinder efficient robot demonstration generation from human motions. To address these challenges, we propose SuperDexGen, a demonstration-generation framework for dexterous manipulation with two components: occlusion-robust hand-object tracking refinement and efficient contact-guided dynamics optimization. The tracking refinement combines geometric alignment and occlusion-aware temporal completion to suppress pose drift and maintain temporally consistent hand-object trajectories. The dynamics optimization combines contact-aware segmentation and reset optimization with a contact-guided unified curriculum that coordinates backward horizon expansion and performance-based assistance withdrawal to improve shared multi-reference training efficiency. The generated demonstrations are used to fine-tune a $π_{0.5}$ policy, which is then evaluated on a real robot in a zero-shot setting. Experiments show that SuperDexGen achieves higher hand-object IoU than AGILE-preprocess, reduces training GPU time per input reference by $47.36\%$ compared with FlashDexRetarget, and achieves $36.88\%$ zero-shot success across eight real-robot tasks. Project website: https://superdexgen-project.pages.dev/.

**Key findings**

- **Finding**: SuperDexGen 生成的手-物轨迹 IoU 高于 AGILE-preprocess，每条输入参考的训练 GPU 时间较 FlashDexRetarget 减少 47.36%，用它微调 π0.5 后在八项真机任务上取得 36.88% 零样本成功率。
- **Inference**: 遮挡鲁棒跟踪与接触引导课程分别补上了手物参考不可靠与基于物理优化成本高两个瓶颈。
- **Recommendation**: 从人类视频蒸馏灵巧演示时可加遮挡感知时序补全与性能驱动辅助撤除课程，以降低物理优化的 GPU 开销。

**Key figures**

*Framework - Overview of the SuperDexGen framework. Egocentric human videos are transformed into robot demonstrations through occlusion-robust hand–object refinement and physics-based simulation. The gener*

![SuperDexGen: Generating Dexterous Manipulation Demonstrations from Egocentric Human Videos via Hand-Object Tracking and Contact-Guided Curriculum Learning - framework](res/2612.22349_framework.png)

*Result - Hand–object tracking. RGB-D observations are used to reconstruct hand–object trajectories [18], [19], [20], [21], [22], [23], which are refined through geometric alignment and occlusion-aware*

![SuperDexGen: Generating Dexterous Manipulation Demonstrations from Egocentric Human Videos via Hand-Object Tracking and Contact-Guided Curriculum Learning - result](res/2612.22349_result.png)

**Why this ranks #23**: 从第一人称人类视频生成灵巧手演示：用遮挡鲁棒的手-物跟踪细化抑制位姿漂移，再用接触引导统一课程协调反向时域扩展与性能驱动辅助撤除；比 FlashDexRetarget 每条输入参考的训练 GPU 时间减少 47.36%，用它微调 π0.5 后在八项真机任务上零样本成功率 36.88%。

---

### 24. A Few Minutes of Robot Motion Make Location Words Usable for a VLA

**arXiv**: [2612.23524](https://arxiv.org/abs/2612.23524) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, vla, spatial-grounding, shortcut-learning, data-augmentation, [unverified] | **Categories**: cs.CV, cs.RO | **Pages**: 14

**Authors**: Zhengcheng Shen; Florian Fleckner; Volodymyr Shcherbyna; Jiaming Wang; Jens Lambrecht; Linh Kästner

**Affiliation**: [unverified]

**Abstract**

> Vision-language-action (VLA) policies fine-tuned on LIBERO-Object clear nearly every benchmark episode, yet each target item starts at almost the same table coordinate across its demonstrations, so a policy can memorize where to go without locating what to pick. When object positions swap, the released SimVLA and VLA-Adapter-Pro solve none of 400 test episodes, and SimVLA drives back to the target's training spot in 90.8% of trials (route replay). We address this shortcut without new human demonstrations by pairing two low-cost remedies. First, our location inputs give the policy gripper-relative direction words, which SAM 2 and depth compute from a single operator mark drawn at the beginning of the task, together with a camera crop that moves with the gripper to hide global table coordinates. Second, a scripted robot records 18 minutes of contact-free approaches and carries with no grasps. Neither remedy works alone. On SimVLA, motion data alone reach 0.4% swap success and location inputs reach 12.0%, whereas combining them reaches 67.8% (and pointing the words at a distractor redirects the hand in 81.2% of trials). When a motion planner brings the hand within 6 cm of the target, untouched SimVLA already grasps 78.2% (so the shortcut sits mainly in the reach), while our recipe further raises near-target grasping to 93.5%. Applied without new human grasps, the combined recipe lifts VLA-Adapter-Pro to 48.5% and fine-tuned $π_{0.5}$ to 83.2% on the swap (97.0% in domain on $π_{0.5}$), and location inputs lift physical hover grasping from 0.0% to 40.0% on a Franka arm.

**Key findings**

- **Finding**: 物体位置互换后，SimVLA 与 VLA-Adapter-Pro 在 400 个测试回合中成功率为 0，SimVLA 在 90.8% 的试次里回到目标训练位置；运动数据加方位词输入后 SimVLA 互换成功率达 67.8%，而单用运动数据 0.4%、单用方位词 12.0%。
- **Inference**: 基准演示里目标位置几乎固定，VLA 会走位置捷径；必须同时打破全局坐标线索并教它读懂指代方向的词。
- **Recommendation**: 低成本修复 VLA 位置捷径可给夹爪相对方向词与随动裁剪隐藏全局坐标，并补少量无抓取接近运动数据，两者缺一不可。

**Key figures**

*Framework - Location shortcut and synergistic repair. Left: Re-rendered gripper trajectories (solid reach, dotted carry) on a swapped RoboTwin 2.0 [4] scene (App. D) where the mouse and scale trade posi*

![A Few Minutes of Robot Motion Make Location Words Usable for a VLA - framework](res/2612.23524_framework.png)

*Result - Method overview on the RoboTwin 2.0 scene of Fig. 1. (1) In frame 0, a simulated operator circles the target and its goal (or draws an arrow to the basket on LIBERO-Object). (2) SAM 2 [38] a*

![A Few Minutes of Robot Motion Make Location Words Usable for a VLA - result](res/2612.23524_result.png)

**Why this ranks #24**: 诊断出 LIBERO-Object 上 VLA 靠记住训练桌上的固定坐标而非定位物体：物体位置互换后 SimVLA 与 VLA-Adapter-Pro 在 400 个测试回合中成功率为 0、SimVLA 有 90.8% 试次原路返回训练位；用 SAM 2 与深度给出夹爪相对方位词加随夹爪移动的裁剪图，再配 18 分钟无抓取运动数据，把 SimVLA 互换成功率提到 67.8%（单用运动 0.4%、单用方位词 12.0%）。

---

### 25. From States to Transitions: Revisiting Representation Alignment in World-Action Models

**arXiv**: [2612.24271](https://arxiv.org/abs/2612.24271) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, world-action-model, representation-alignment, latent-action, ood-generalization, Chinese University of Hong Kong | **Categories**: cs.RO | **Pages**: 17

**Authors**: Zhihao Xie; Yuanhao Wang; Jingxin Wang; Yuxin Cheng; Ziyang Ye; Haobo Li; Yanzhe Wu; Boyao Han; Evelyn Zhang; Junchao Huang; Junfeng Wu; Xinting Hu

**Affiliation**: The Chinese University of Hong Kong, Shenzhen; Huazhong University of Science and Technology; University of Science and Technology of China; Jilin University; Shanghai Jiao Tong University

**Abstract**

> World-Action Models (WAMs) adapt pretrained video generators for robot manipulation, but pixel-level future prediction entangles action-induced visual changes with scene appearances unrelated to the action, making control brittle under visual distribution shifts. Aligning policies with future static representation, such as semantic or geometric features, offers an alternative source of supervision, but these representations may still retain irrelevant background information. We propose DRAWAM, which disentangles physical dynamics from visual appearance through Dynamic Representation Alignment. DRAWAM uses learnable action queries to predict latent action targets provided by a pretrained Unified Latent Action Model (UniLAM). UniLAM integrates semantic and geometric transitions into a single latent action space for alignment, providing the policy with comprehensive and robust dynamic guidance. Experiments show that DRAWAM achieves strong in-distribution performance on the standard LIBERO benchmark and robust zero-shot OOD generalization on LIBERO-Plus and real-world robot deployments. In particular, DRAWAM attains an 83.7% average success rate on LIBERO-Plus, improving over the Fast-WAM-Joint baseline by 9.7%. Code will be released.

**Key findings**

- **Finding**: DRAWAM 在标准 LIBERO 上保持强域内表现，在 LIBERO-Plus 上取得 83.7% 平均成功率，比 Fast-WAM-Joint 基线高 9.7%，并在真实机器人部署上展示零样本 OOD 泛化。
- **Inference**: 用融合语义与几何转移的潜动作做对齐目标，比像素预测或静态特征对齐更不易受背景外观分布偏移影响。
- **Recommendation**: 提升世界动作模型抗视觉分布偏移时，可引入统一潜动作对齐分支，并同步在 LIBERO-Plus 与真机上验证 OOD 泛化。

**Key figures**

*Framework - Overview of DRAWAM. (Left): We extract a unified latent action by fusing semantic and geometric transitions. (Middle): The Action DiT aligns learnable queries with this unified target, decou*

![From States to Transitions: Revisiting Representation Alignment in World-Action Models - framework](res/2612.24271_framework.png)

*Result - DRAWAM policy training. Video and Action DiTs predict their respective flow velocities. Learnable queries in the action stream are projected and aligned with the frozen UniLAM target ¯𝑧extra*

![From States to Transitions: Revisiting Representation Alignment in World-Action Models - result](res/2612.24271_result.png)

**Why this ranks #25**: 指出像素级未来预测把动作引起的视觉变化与无关外观纠缠，改用预训练统一潜动作模型 UniLAM 融合语义与几何转移的潜动作作为对齐目标，让可学习动作查询学习动态表示；在 LIBERO 保持强域内性能，并在 LIBERO-Plus 上达 83.7% 平均成功率，比 Fast-WAM-Joint 基线高 9.7%。

---

### 26. Mind the Cache: Agentic KV Memory Control for World Action Models

**arXiv**: [2612.24836](https://arxiv.org/abs/2612.24836) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, world-action-model, kv-memory, agentic, long-horizon-memory, AIML | **Categories**: cs.CV, cs.RO | **Pages**: 22

**Authors**: Junyan Wang; Zheyuan Liu; Bo Miao; Kangyi Ji; Qi Chen; Yang Bai; Bingzhang Hu; Xinyu Zhang; Feng Zheng; Anton van den Hengel; Dong Gong

**Affiliation**: AIML, Adelaide University; Metacognition; A*STAR; CAS; Monash University

**Abstract**

> World action models (WAMs) jointly predict future video and actions. Most WAMs act from the current observation or a short history. In memory-dependent manipulation, the information that a later step depends on disappears from view before it is needed. Memory-augmented WAMs keep a memory of past frames inside the WAM and learn from demonstrations to update and reason over this memory. Agentic approaches instead assign this reasoning to an agent, which instructs a policy through language, points or bounding boxes. However, the policy receives the past only through this instruction, from which it does not reliably recover fine visual details, such as the exact pose that an object held earlier, even when stated precisely. To connect the reasoning and prediction of an agent directly to the execution of the WAM, we propose agentic KV memory control, in which, instead of instructing the policy, a reasoning agent controls the memory of a WAM by writing into and manipulating its native keys and values (KV), the cache that the action expert attends to. In the proposed method, termed AMiND, the agent, a vision-language model, maintains a long-term memory in text, as the task state. It decides what to remember by grounding a task schema in each episode, and when to update this memory by verifying whether a step has succeeded. Before every action chunk, the agent reasons over its long-term memory and writes a working memory for the current step into the native KV in three parts: the progress as KV encoded from text, the keyframes as the WAM's own KV of past frames, and the regions as marks on the current frame's KV. The action expert reads the working memory with its own attention, as it reads the current observation. The agent's reasoning and prediction are thus connected directly to the WAM's execution. AMiND achieves average success rates of 95.8% on RMBench and 92.1% on RoboTwin-MeM.

**Key findings**

- **Finding**: AMiND 让 VLM 代理直接写入并操作 WAM 的原始 KV 缓存，在 RMBench 与 RoboTwin-MeM 上的平均成功率分别为 95.8% 与 92.1%。
- **Inference**: 只通过语言、点或框把过去转交策略会丢失精确视觉细节，直接把记忆写进策略注意力的原生 KV 能保住位姿等信息。
- **Recommendation**: 长时程记忆操作可让推理代理维护文本任务状态，并在每个动作块前写入进度、关键帧与区域三类 KV 供动作专家读取。

**Key figures**

*Framework - A Cover Blocks episode (top) and the current step’s attention mask in three paradigms (bottom). Rows are queries (Q) and columns are keys (K), as in (a), and filled cells are attended. Chips*

![Mind the Cache: Agentic KV Memory Control for World Action Models - framework](res/2612.24836_framework.png)

*Result - Overview of AMiND. (a) In agentic memory reasoning, the agent induces the task schema from the demonstrations, grounds it in every episode, updates the task state from the detector and its o*

![Mind the Cache: Agentic KV Memory Control for World Action Models - result](res/2612.24836_result.png)

**Why this ranks #26**: 提出 agentic KV 记忆控制：让作为 VLM 的推理代理直接写入并操作世界动作模型动作专家所读的原生键值缓存，分为文本进度、历史关键帧 KV 与当前帧区域标记三部分，而非用语言或框指令策略；在 RMBench 与 RoboTwin-MeM 上平均成功率分别为 95.8% 与 92.1%。

---

### 27. GoWAM: World Action Models with Subgoal Imagination

**arXiv**: [2612.28160](https://arxiv.org/abs/2612.28160) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, world-action-model, subgoal-imagination, long-horizon, self-distillation, Sichuan University | **Categories**: cs.RO | **Pages**: 14

**Authors**: Jindi Lv; Junyi Bao; Chenxi Cheng; Peng Li; Guangqiang Wang; Yang Wang; Yun Ye; Xiaofeng Wang; Yuhao Zhou; Hongjie Wu; Chunlin Zhou; Jiancheng Lv

**Affiliation**: Sichuan University; Zhejiang University; GigaAI

**Abstract**

> World Action Models (WAMs) jointly predict future visual dynamics and robot actions, offering a promising paradigm for robotic manipulation. However, predicting how the environment evolves does not necessarily indicate what state the robot should reach to complete its current subtask, limiting progress awareness in long-horizon tasks. We propose GoWAM, a goal-aware World Action Model that introduces subgoal imagination to guide long-horizon action learning. By jointly predicting short-horizon future frames and subtask completion states, GoWAM complements local dynamics prediction with goal-directed visual supervision. We further incorporate subtask-structured historical memory to capture task progress and joint video--action self-distillation to transfer memory-conditioned knowledge to a memory-free student, enabling efficient action prediction without historical memory or video rollout at inference. Experiments on LIBERO-Plus and RoboDojo demonstrate competitive performance without prior robot-data pretraining, including an average score of 10.64 on RoboDojo. Across three real-world manipulation tasks, GoWAM achieves 90% overall success. Notably, on a challenging 20-subtask handbag-packing task involving deformable objects, GoWAM outperforms the robot-data-pretrained $π_{0.5}$ by 50 percentage points in success rate.

**Key findings**

- **Finding**: GoWAM 无需机器人数据预训练即在 RoboDojo 取得 10.64 平均分，三个真机任务总成功率 90%，在含 20 个子任务的可变形物体手袋装箱任务上比 π0.5 领先 50 个百分点。
- **Inference**: 仅预测环境如何演变不告诉机器人应到达什么状态，显式的子任务完成状态监督才能改善长时程进度感知。
- **Recommendation**: 长时程操作可让世界动作模型联合学习子目标完成状态，并用自蒸馏在推理时去掉历史记忆与视频 rollout 开销。

**Key figures**

*Framework - GoWAM: Subgoal Imagination for Goal-Aware Action Learning. (a) GoWAM jointly predicts short-horizon future frames and subtask completion states, providing complementary visual supervision fo*

![GoWAM: World Action Models with Subgoal Imagination - framework](res/2612.28160_framework.png)

*Result - Overview of GoWAM. (a) Training combines subgoal-guided visual supervision, subtask-structured historical memory, and joint video–action self-distillation with shared weights. Memory-conditi*

![GoWAM: World Action Models with Subgoal Imagination - result](res/2612.28160_result.png)

**Why this ranks #27**: 给世界动作模型加子目标想象：联合预测短期未来帧与子任务完成状态，补上目标导向视觉监督；并配子任务结构化历史记忆与视频-动作联合自蒸馏，把记忆条件知识迁移给无记忆学生；无需机器人数据预训练即在 RoboDojo 平均 10.64 分、三个真机任务总成功率 90%，20 子任务手袋装箱比预训练的 π0.5 高 50 个百分点。

---

### 28. CrossMemVLA: Anchor-Event Memory Coupling for Vision-Language-Action Models

**arXiv**: [2612.30283](https://arxiv.org/abs/2612.30283) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, vla, memory, long-horizon, anchor-memory, event-memory, Linkerbot EvoLabs | **Categories**: cs.CV, cs.RO | **Pages**: 8

**Authors**: Wei Chai; Jiahao Zhu; Hongqing Liu; Di Wu; Xuetao Xing; Huaxia Xia

**Affiliation**: Linkerbot EvoLabs; Beihang University; Southeast University

**Abstract**

> In long-horizon manipulation, task-relevant visual cues may disappear from view, while similar observations can correspond to different execution stages, requiring robots to recover historical visual evidence and infer task progress from past events. These two processes are interdependent: task progress determines which historical visual evidence is relevant, while that visual evidence, in turn, helps resolve ambiguities in progress inference. Jointly addressing visual evidence retrieval and task progress estimation under a limited memory budget therefore poses a key challenge. To address this challenge, we introduce CrossMemVLA, a sparse predictive memory framework that augments pretrained vision-language-action (VLA) models through anchor-event memory coupling. Visual anchor memory jointly learns keyframe selection and compact visual encoding, storing local candidate features paired with summaries of their source frames. Semantic event memory represents execution history as phase-status records and combines this history with current observations to construct progress-aware queries. The coupling mechanism is bidirectional: progress-aware queries guide dynamic selection of relevant local features within stored anchors, while selected visual evidence is fused with event history for current event recognition and multi-horizon future event prediction. Shared visual evidence and event prediction distributions jointly condition VLA action generation through bounded-length prefixes. Across 17 tasks in RMBench and RoboTwin-MeM, CrossMemVLA achieves mean success rates of 83.2% and 84.0%, respectively, outperforming the corresponding EventVLA configurations by 15.4 and 8.8 percentage points. On three real-robot tasks, CrossMemVLA achieves 70.7% mean success, compared with 1.3% for $π_{0.5}$ and 44.0% for EventVLA on the same bimanual platform.

**Key findings**

- **Finding**: 在 RMBench 与 RoboTwin-MeM 共 17 个任务上，CrossMemVLA 平均成功率 83.2% 与 84.0%，比对应 EventVLA 配置高 15.4 与 8.8 个百分点，三个真机任务平均成功率 70.7%。
- **Inference**: 任务进度决定哪些历史视觉证据相关，而历史证据又能消除进度推断歧义，二者必须双向耦合而非各自独立。
- **Recommendation**: 有限记忆预算的长时程 VLA 可同时建视觉锚点记忆与语义事件记忆，并用双向耦合生成有界前缀条件化动作。

**Key figures**

*Framework - Motivation and overview of CrossMemVLA. (a) Cover Blocks requires historical visual evidence to recover information about the target and event history to track task progress. (b) Bidirectional*

![CrossMemVLA: Anchor-Event Memory Coupling for Vision-Language-Action Models - framework](res/2612.30283_framework.png)

*Result - CrossMemVLA architecture. (a) Visual evidence retrieval and event inference couple the two memories in both directions. The visual and semantic prefixes jointly condition the pretrained VLA. (*

![CrossMemVLA: Anchor-Event Memory Coupling for Vision-Language-Action Models - result](res/2612.30283_result.png)

**Why this ranks #28**: 提出视觉锚点记忆与语义事件记忆的双向耦合框架：进度感知查询动态选取锚点局部视觉特征，选中的视觉证据再与事件历史联合识别当前事件并预测多时域未来事件，以有界长度前缀条件化预训练 VLA；在 RMBench 与 RoboTwin-MeM 共 17 个任务上平均成功率 83.2% 与 84.0%，分别比 EventVLA 配置高 15.4 与 8.8 个百分点。

---

### 29. $R^2$-WAM: Functional Reuse and Refinement of Historical Adaptations for WAMs

**arXiv**: [2612.20948](https://arxiv.org/abs/2612.20948) | **Score**: 8.1 (relevance 9 x 0.7 + quality 6 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, world-action-model, adapter-reuse, few-shot-adaptation, parameter-efficient, Institute of Automation | **Categories**: cs.RO | **Pages**: 32

**Authors**: Siting Wang; Huawei Ji; Cheng Deng; Minnan Pei; Xinyu Cui; Lei Ren; Kun Zhan; Yan Xie; Yuhui Wan; Haifeng Zhang; Jun Wang

**Affiliation**: Institute of Automation, Chinese Academy of Sciences; University of the Chinese Academy of Sciences; Shanghai Jiao Tong University; University of Edinburgh; Li Auto Inc.

**Abstract**

> World-Action Models (WAMs) deployed over long horizons must be repeatedly adapted as tasks and scenes change, yet each adaptation remains tied to its source task. We ask whether saved adapters can serve as reusable experience for new few-shot tasks. Because WAMs route world information, task context, and action generation through separate pathways, a target may benefit from different historical adapters along each pathway, yet still need capabilities absent from the bank. We propose $R^2$-WAM, built on a function-structured adapter with video, context, and action routes. It ranks historical residuals route by route with first-order target-loss scores, learns task-specific compositions, and adds a group-shared new residual with task-specific exposure for missing capabilities. It needs only saved adapters, not historical data. On 35 held-out LIBERO tasks with three demonstrations each, $R^2$-WAM reaches 72.2% success, exceeding a fresh adapter by 14.3 percentage points (pp), pooled-data initialization by 6.1 pp, and random historical support by 6.5 pp. Alone, the structured adapter outperforms LoRA by 5.2 pp on LIBERO-Object and 14.0 pp on RoboCasa365 with 80 demonstrations. On a real-robot task, $R^2$-WAM gains 50 pp over fresh adaptation with 30 demonstrations.

**Key findings**

- **Finding**: R²-WAM 在 35 个留出 LIBERO 任务、每个 3 条演示下取得 72.2% 成功率，比新训适配器高 14.3 个百分点、比合并数据初始化高 6.1 点、比随机历史支持高 6.5 点；单一结构化适配器在 LIBERO-Object 上比 LoRA 高 5.2 点、RoboCasa365 上高 14.0 点。
- **Inference**: 世界动作模型的世界信息、任务上下文与动作生成走不同通路，可按通路路由复用不同历史适配器并补新残差。
- **Recommendation**: 少样本适配世界动作模型时无需混合历史数据，可按功能路径组织适配器库并按目标损失打分组合复用。

**Key figures**

*Framework - R2-WAM deployment lifecycle. Task-group adapters build the historical bank from the anchor. For few-shot targets, R2-WAM recombines bank residuals across video, context, and action routes, l*

![$R^2$-WAM: Functional Reuse and Refinement of Historical Adaptations for WAMs - framework](res/2612.20948_framework.png)

*Result - Function-structured adapter in FastWAM. Six trainable modules on the frozen backbone form video, context, and action routes for world information, task conditioning, and action transfor- mat*

![$R^2$-WAM: Functional Reuse and Refinement of Historical Adaptations for WAMs - result](res/2612.20948_result.png)

**Why this ranks #29**: 把已保存的历史适配器当成可复用经验：按视频、上下文、动作三条功能路径分别用一阶目标损失对历史残差排序并学习任务特定组合，另加组共享新残差补能力空缺，只需保存的适配器不需历史数据；在 35 个留出 LIBERO 任务、每任务 3 条演示下取得 72.2% 成功率，比新训适配器高 14.3 个百分点。

---

### 30. InterHarness: Agentic Synthesis of Diverse Dexterous Humanoid Loco-Manipulation

**arXiv**: [2612.29980](https://arxiv.org/abs/2612.29980) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, humanoid, loco-manipulation, dexterous, data-synthesis, coding-agent, Noitom Robotics | **Categories**: cs.RO | **Pages**: 10

**Authors**: Yufei Zhu; Runyi Yu; Yinhuai Wang; Xingyu Chen; Tao Huang; Mengyang Li; Yushi Du; Qifeng Chen; Ping Tan; Ruoli Dai; Yuexin Ma; Lei Han

**Affiliation**: Noitom Robotics; ShanghaiTech University; The Hong Kong University of Science and Technology; The Hong Kong University of Science and Technology (Guangzhou); Shanghai Jiao Tong University

**Abstract**

> General-purpose humanoid loco-manipulation in human environments demands large-scale, diverse whole-body interaction data with dexterous hand-object contact. Teleoperation demands skilled operators, while motion capture or video retargeted to a robot imposes human contacts on a different body, leaving hands inside objects and feet sliding. We present InterHarness, a simulation harness where a coding agent synthesizes embodiment-native data without task demonstrations by writing programs over a growing skill library. Each skill pairs code-planned kinematic references with physics-validated grasps on the robot's own hand, a sparse whole-body tracker, and executable checks. A vision-language critic reviews rendered rollouts, and the agent turns each critique into a new check, so passing programs scale unattended. Our key insight is that composition lowers the cost of diversity: as the library grows, new complex tasks reuse existing skills and accumulated checks, requiring less new code and critique. In one week, the coding agent wrote more than 60 task programs for the G1 and H2 humanoids and SMPL-X, from pick-and-place to mopping three rooms in one 190 s rollout, and produced over 70 h of checked data on the G1 alone. Evaluated on the G1 and H2 against UMR-retargeted GRAB and OMOMO, InterHarness reduces hand-object penetration from 30-47% to under 1% of frames and object floating from 10-35% to at most 1% of transport frames, while achieving higher motion diversity. We hope InterHarness lowers the barrier to synthesizing functional dexterous loco-manipulation data, turning a specialized, labor-intensive process into a routine task anyone can accomplish effortlessly.

**Key findings**

- **Finding**: 一周内编码代理为 G1、H2 人形与 SMPL-X 写出 60 多个任务程序，仅 G1 就产出超过 70 小时通过检查的数据，包括一个 190 秒内拖三间房的连续 rollout；相较 UMR 重定向的 GRAB 与 OMOMO，手-物穿透从 30–47% 降到不足 1% 帧、物体漂浮从 10–35% 降到至多 1% 搬运帧。
- **Inference**: 把复杂任务拆成可复用且自带检查的技能组合能降低多样性数据的边际成本，让通过的程序无人值守地规模化。
- **Recommendation**: 合成灵巧人形数据时优先建带物理验证抓取与自动检查的技能库，并用 VLM 批评者驱动代理持续补检查。

**Key figures**

*Framework - A long-horizon task composed from reusable skills. The coding agent writes this task as one program that chains library skills (grasp, walk, mop and place), each with its checks. In one cont*

![InterHarness: Agentic Synthesis of Diverse Dexterous Humanoid Loco-Manipulation - framework](res/2612.29980_framework.png)

*Result - The InterHarness pipeline. A coding agent turns a task in words into a program over a library of skills, and each row is a worked example on one body. Tool I keeps the grasps that hold in si*

![InterHarness: Agentic Synthesis of Diverse Dexterous Humanoid Loco-Manipulation - result](res/2612.29980_result.png)

**Why this ranks #30**: 用编码代理在仿真里为 G1、H2 人形与 SMPL-X 写出可复用的技能程序，每个技能配对运动学参考、物理验证抓取与可执行检查，并由视觉-语言批评者把评语转成新检查；一周内写出 60 多个任务程序、仅 G1 产出 70 多小时通过检查的数据，手-物穿透帧比例从 30–47% 降到 1% 以下。

---

### 31. Act by Drawing: Robot Actions as Pixels for World Action Models

**arXiv**: [2612.32223](https://arxiv.org/abs/2612.32223) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, world-action-model, action-panel, video-generation, pixel-representation, Peking University | **Categories**: cs.CV, cs.RO | **Pages**: 20

**Authors**: Runzhong Huang; Jiayi Su; Xiaoqian Cheng; Mi Yan; Shengliang Deng; Xiaoguang Zhao; Zhizheng Zhang; He Wang

**Affiliation**: Peking University; Galbot; University of Science and Technology of China; The University of Hong Kong; Institute of Automation, Chinese Academy of Sciences

**Abstract**

> Existing World Action Models (WAMs) adapt pretrained video generators to robot control by attaching separate action modules or action tokens during embodied post-training. Because low-level states and actions lie outside the pixel space, these designs break modality consistency with video pretraining, introduce unpretrained parameters, and tie the policy to a specific embodiment. We formulate robot control as pure video generation and introduce the action panel, a canonical image tile inside the video canvas that renders current proprioceptive states in conditioning frames and future 6-DoF end-effector poses in predicted frames. Representing both observations and actions as pixels keeps the pretrained video generator intact without separate action modules or non-visual losses, allowing actions to be decoded analytically from generated frames. The action panel partitions the tile into 3 patch-aligned spatial bands in a canonical robot coordinate frame, surviving video autoencoder compression with millimeter-level accuracy while unifying single-arm, bimanual, and handheld embodiments under a single video objective. Through embodied post-training across 9 heterogeneous manipulation datasets on a Wan2.2-5B backbone, our panel-only model reaches 88.1% on LIBERO-Plus, 75.8% across 6 real-world Franka tasks, and 58.3% across 3 bimanual Galbot tasks, outperforming the OpenWAM baseline (+6.4, +14.2, and +28.3) as well as prior VLA and WAM methods. Notably, in a held-out-skill study on FLUX 3, the panel nearly doubles the closed-loop success of native action tokens trained on the same data.

**Key findings**

- **Finding**: 在 Wan2.2-5B 骨干上经 9 个异构操作数据集后训练后，仅用 action panel 的模型达 LIBERO-Plus 88.1%、6 个真机 Franka 任务 75.8%、3 个双臂 Galbot 任务 58.3%，分别超过 OpenWAM 基线 6.4、14.2 与 28.3 点。
- **Inference**: 观测与动作统一为像素可保持与视频预训练的模态一致，避免引入未预训练参数，并用同一目标统一单臂、双臂与手持形态。
- **Recommendation**: 基于视频生成器做机器人控制时可用规范化的像素面板表示动作，并在留出技能上对比原生动作 token 方案。

**Key figures**

*Framework - Act by drawing. Embodied post-training turns a pretrained video model (left) into a robot policy. Existing WAMs add action tokens or an action expert (dashed boxes) and an action loss, so po*

![Act by Drawing: Robot Actions as Pixels for World Action Models - framework](res/2612.32223_framework.png)

*Result - Overview of our panel-only WAM. (a) World action model. The panel renderer R encodes the measured end-effector pose and gripper state into a canonical pixel tile for 1 or 2 arms. The video b*

![Act by Drawing: Robot Actions as Pixels for World Action Models - result](res/2612.32223_result.png)

**Why this ranks #31**: 把动作当作像素：在视频画布内放一个规范化的 action panel，条件帧渲染当前本体状态、预测帧渲染未来 6-DoF 末端位姿，不添动作模块或非视觉损失即可从生成帧解析动作；在 Wan2.2-5B 骨干上经 9 个异构操作数据集后训练后达 LIBERO-Plus 88.1%、6 个真机 Franka 任务 75.8%、3 个双臂 Galbot 任务 58.3%。

---

### 32. Do as SIMON Says: Agentic Self-Improving Motion Synthesis for Humanoid Robots

**arXiv**: [2612.35514](https://arxiv.org/abs/2612.35514) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, humanoid, motion-synthesis, coding-agent, self-improvement, loco-manipulation, UIUC | **Categories**: cs.RO | **Pages**: 35

**Authors**: Runpei Dong; Xialin He; Saurabh Gupta; C. Karen Liu

**Affiliation**: UIUC; Amazon FAR; Stanford University

**Abstract**

> We study agentic humanoid robot learning through self-improving motion synthesis, leveraging coding agents' reasoning, tool use, and continual learning. Our approach rests on three insights: (1) high-DoF whole-body motion can be produced by editable code, (2) comparing kinematic references with physical execution reveals kinematic-dynamic mismatches, and (3) language-only recursive self-improvement distills verified reflections, tools, and skills into transferable context without weight updates. We present SIMON, built on code as self-improving motion synthesis: it writes 50 Hz whole-body motion programs, executes them via a physical verifier (our odometry-aware global tracker HERO-S), diagnoses failures, and distills skills. From scratch, with language specifications and no motion priors or walking policy, SIMON solves 98.4% of 1,856 simulated scenes in one session/group (100.0% across eight), beating a learned-walking agent (76.5%) and a local tracker (56.6%). Transferred context lifts first-attempt manipulation success from 34.7% to 77.3% (vs. 20.7% isolated). On public benchmarks with onboard vision, zero demos, and zero weight updates, SIMON solves 89/90 SIMPLE layouts agent-free over HERO-S (90/90 online, vs. 87/90 ATLAS, 84/90 best 100-demo policy) and reaches 48.3% on 40-task HumanoidDojo under disclosed low-level control (vs. 30.8% best 50-demo policy; 48.8% vs. 4.8% GPT-6-Astra on default starts). Beyond simulation, SIMON enables three applications: compiling skills into an agent-free generator yields ~600K episodes for agentic sim-to-real (53/60 real trials); running on hardware without simulation enables test-time RGB-D learning across six two-stage tasks (60.0% over 10 trials/task; 54.0% on five unseen tasks without task priors); and rollout revision improves agentic motion retargeting by +2.1% to +4.8%.

**Key findings**

- **Finding**: SIMON 从零开始仅凭语言规格、无运动先验与行走策略，在 1,856 个仿真场景的单会话中解决 98.4%（八组平均 100.0%），优于学习行走代理的 76.5% 与局部跟踪器的 56.6%；迁移上下文把首次操作成功从 34.7% 提到 77.3%。
- **Inference**: 高自由度全身运动可用可编辑代码表达，运动学参考与物理执行的比对能暴露运动学-动力学失配，语言级递归自改进即可在不更新权重下积累技能。
- **Recommendation**: 人形机器人运动与操作可把程序合成、物理验证器与失败诊断连成闭环，并把验证过的反思蒸馏为可迁移上下文与技能库。

**Key figures**

*Framework - Autonomous real-world executions on Unitree G1 without teleoperation. Left (agentic sim-to-real): SIMON’s synthesized data trains a vision- language planner over HERO-S that autonomously contr*

![Do as SIMON Says: Agentic Self-Improving Motion Synthesis for Humanoid Robots - framework](res/2612.35514_framework.png)

*Result - SIMON overview. (a) Given task x = (ℓ, s0, g), SIMON reads and updates local logs (log L, frontier F) and transferable context (experience E, skill library S) without weight updates, writing a*

![Do as SIMON Says: Agentic Self-Improving Motion Synthesis for Humanoid Robots - result](res/2612.35514_result.png)

**Why this ranks #32**: 用编码代理把 50 Hz 全身动作写成可编辑程序，经物理验证器（里程计感知全局跟踪器 HERO-S）执行、诊断失败并把技能蒸馏进可迁移上下文，全程不更新权重；从零起在 1,856 个仿真场景中单会话解决 98.4%（八组 100.0%），超过学习行走代理的 76.5% 与局部跟踪器的 56.6%。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- world_embodied axis final count: 32
- Wild-cards in this axis: 0
- Figure assets: 2026-12-22/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-22_world_embodied_entry.md`.
