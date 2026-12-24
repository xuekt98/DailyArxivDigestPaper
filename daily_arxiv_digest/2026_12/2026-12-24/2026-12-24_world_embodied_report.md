# Mine Arxiv Daily Digest - 2026-12-24 (具身智能与世界模型 Axis, 19 papers)

**Generated**: 2026-12-24 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-23 (announced 2026-12-23 01:00 UTC)

**Batch window**: 2026-12-18T19:00:00Z .. 2026-12-23T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: world_embodied (19 papers, base 18, cap 35)

**Directions**: world_model (8), embodied (11)

**Selection**: 19 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 世界模型、学习型模拟器与具身智能，含移动操作、人形控制、触觉反射、VLA 策略与真机部署

**Wild-card**: 0 篇 —— world_model 63 篇、embodied 207 篇够格候选，rel≥8 共 55 篇远超本轴 19 个席位，名额全部由同轴内更靠前的论文占满，没有启用任何补位名额。

本轴 19 篇超基准 18：world_model 8 篇（基准 7，超 1）、embodied 11 篇（基准 11，正好打满）。两方向 rel≥9 共 13 篇（world_model 3、embodied 10）全部入选；够格候选 270 篇、rel≥8 共 55 篇，供给充裕但方向基准已把席位分完。多出的 1 个名额由其他轴让出吸收，全轴没有 rel≥9 落选，未撞到 axis 上限 35。

---

## 世界模型与学习型模拟器 · `world_model` (8 papers)

8 篇超基准 7（超 1 个名额），含 3 篇 rel9。DR-JEPA 用 30M 世界模型在一图/50 步设定下 LIBERO 仍 75.7%、LIBERO-VPro 58.9%；MV-JEPA 训练跨视角一致的世界模型，观测条件不匹配时规划成功率 28.6% 对 LeWorldModel 1.2%；L2WM 发现动作诱导的潜变化是低维子空间，四个视觉控制基准规划成功率 93.3%、较 LeWM +10.0 pp、延迟降 9.66×；PAVE 用免训练 inpainting 引导与 3D 锚点驱动冻结视频世界模型，WorldScore-Static 物体控制 53.50→88.12；ERP-JEPA 把世界模型搬进 ERP 软件，发布 218,509 条轨迹，选对动作 68.9%；Roll-JEPA 20M 参数 LIBERO 96.7%。

### 1. DR-JEPA: Dead Reckoning with JEPA World Models for Long-Horizon Manipulation under Unreliable Vision

**arXiv**: [2612.35193](https://arxiv.org/abs/2612.35193) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, jepa-world-model, long-horizon-planning, dead-reckoning, unreliable-vision, manipulation, School of Automation Science and | **Categories**: cs.RO | **Pages**: 20

**Authors**: Yonghao Wang; Yunpeng Zhang; Dalong Du; Shuai Shen; Yang Li

**Affiliation**: School of Automation Science and Electrical Engineering, Beihang University; SynapX; School of Biological Science and Medical Engineering, Beihang University

**Abstract**

> JEPA world models learn to predict the consequences of actions in a compact latent space. However, most existing methods focus on short-horizon visual goal reaching. Recent methods combine JEPA with behavior cloning to solve more complex tasks, making it difficult to isolate the contribution of the world model itself. Moreover, the predictive ability of JEPA remains underused during execution, which still relies heavily on the latest observation. We propose DR-JEPA, a lightweight JEPA world model that jointly learns forward and inverse dynamics to build a shared latent space for prediction and control. In this space, DR-JEPA decomposes long-horizon language-conditioned tasks into subgoals and reaches them through inverse dynamics, without imitating expert actions or performing online search. During execution, the forward predictor estimates the robot's current state from executed actions, as in dead reckoning. This estimate, which we call the belief state, is corrected by new observations and guides both subgoal prediction and action generation. The robot can thus continue acting when frames are missing, delayed, or corrupted. With only 30M parameters, a single DR-JEPA model handles all 40 tasks across four LIBERO suites and is further validated on OGBench and Push-T. Even with one image every 50 steps, twice the subgoal horizon, it still achieves 75.7% average success on LIBERO. Under stale camera streams in LIBERO-VPro, it achieves the highest success rate (58.9%) among vision-language-action models and world action models, using only a single camera. Code is available at https://anonymous.4open.science/r/DR-JEPA.

**Key findings**

- **Finding**: 在 LIBERO 上每 50 步仅提供一帧图像（为子目标时域的两倍）时，DR-JEPA 平均成功率仍为 75.7%；在 LIBERO-VPro 陈旧相机流下以 58.9% 成为视觉-语言-动作模型与世界动作模型中最高。
- **Inference**: 前向预测器根据已执行动作递推信念状态并由新观测校正，使模型在帧缺失、延迟或损坏时仍能依靠动作历史维持长程操控，而不只依赖最新观测。
- **Recommendation**: 面向相机延迟或缺帧的长程语言条件操作任务，可复现仅 30M 参数的 DR-JEPA，并用逆向动力学子目标分解加秩保持项，避免预测权重压缩潜在空间而削弱控制。

**Key figures**

*Framework - Existing JEPA world models (a, b) use the predictor to*

![DR-JEPA: Dead Reckoning with JEPA World Models for Long-Horizon Manipulation under Unreliable Vision - framework](res/2612.35193_framework.png)

*Result - Overview of DR-JEPA. (a) Frames can be missing, delayed, corrupted, or perturbed during execution. (b) DR-JEPA acts from a*

![DR-JEPA: Dead Reckoning with JEPA World Models for Long-Horizon Manipulation under Unreliable Vision - result](res/2612.35193_result.png)

**Why this ranks #1**: 提出轻量 JEPA 世界模型 DR-JEPA，联合学习前向与逆向动力学构建共享潜在空间用于预测与控制；仅 30M 参数的单模型覆盖 LIBERO 四个套件的全部 40 个任务，在每 50 步仅有一帧（子目标时域两倍）时 LIBERO 平均成功率仍达 75.7%，LIBERO-VPro 陈旧相机流下以 58.9% 居首。

---

### 2. MV-JEPA: A World Model for Planning across Observation Conditions

**arXiv**: [2612.39254](https://arxiv.org/abs/2612.39254) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, jepa-world-model, cross-view-prediction, goal-conditioned-planning, observation-invariance, latent-world-model, Hosei University | **Categories**: cs.AI, cs.LG, cs.RO | **Pages**: 14

**Authors**: Kaibo Xiang; Qingfeng Liu

**Affiliation**: Hosei University

**Abstract**

> Goal-conditioned planning can fail when the current observation and the goal image differ in camera pose or background, even if the world model has encountered both observation conditions during training. We propose the Multi-View Joint-Embedding Predictive Architecture (MV-JEPA), a latent world model for planning across observation conditions. The key idea is cross-view prediction. Given synchronized views of a trajectory, MV-JEPA makes a single action-conditioned prediction per view at each time step and matches it to the latent representations of the next world state across all views. We show that the resulting prediction loss decomposes exactly into a consensus prediction term and a pairwise alignment term, explaining how cross-view prediction encourages invariance to observation conditions. At planning time, MV-JEPA requires only a single current view and one goal image. Across three simulated environments, mean planning success under mismatched observation conditions is 1.2% for the original LeWorldModel and 0.6% for a baseline trained on both views without cross-view prediction. With the same paired training data, MV-JEPA outperforms this baseline under mismatched conditions in all 18 combinations of environment, model capacity and training seed. Its mean success rate reaches 28.6% under mismatched conditions, close to its 27.4% under matched conditions.

**Key findings**

- **Finding**: 在三种仿真环境的观测条件错配下，MV-JEPA 平均规划成功率为 28.6%，接近其匹配条件下的 27.4%；而 LeWorldModel 仅 1.2%、用同样配对数据但无跨视角预测的基线仅 0.6%。
- **Inference**: 跨视角预测把同一状态在不同观测条件下的表示互相拉近，因此模型在规划时只需单个当前视角加一张目标图，也能跨位姿与背景差异匹配目标。
- **Recommendation**: 若起始视角与目标图的相机位姿或背景不一致时目标条件规划失效，可用同步多视角轨迹训练跨视角预测目标，并优先对比同数据同容量的同视角基线以隔离增益来源。

**Key figures**

*Framework - Planning across observation conditions. (a) Each column shows two views of the same world state under conditions A (top) and B (bottom). Only the background changes in FourRoom and Push-T, a*

![MV-JEPA: A World Model for Planning across Observation Conditions - framework](res/2612.39254_framework.png)

*Result - Cross-view prediction for N = 2 (AI-assisted diagram). Aug uses only same-view targets (solid lines). MV-JEPA adds cross-view targets (dashed lines), giving four errors from two predictions.*

![MV-JEPA: A World Model for Planning across Observation Conditions - result](res/2612.39254_result.png)

**Why this ranks #2**: 提出多视角联合嵌入预测世界模型 MV-JEPA，每个时间步对每个视角做一次动作条件预测并匹配下一世界状态的全部视角潜在表示，预测损失可精确分解为共识预测项与成对对齐项；在三个仿真环境观测条件错配下平均规划成功率 28.6%，远超 LeWorldModel 的 1.2% 与同数据基线 0.6%，且在全部 18 种环境、容量与种子组合中占优。

---

### 3. The Geometry of Action-Induced Change in World Models

**arXiv**: [2612.39633](https://arxiv.org/abs/2612.39633) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, latent-world-model, low-rank-transition, action-conditioned-prediction, visual-planning, planning-efficiency, Pennsylvania State University | **Categories**: cs.LG, cs.RO | **Pages**: 20

**Authors**: Yupu Yao; Lu Cheng

**Affiliation**: Pennsylvania State University

**Abstract**

> World models (WMs) for visual planning must retain rich state information to distinguish physical configurations while predicting the effects of thousands of candidate actions efficiently. We show that these two requirements need not share the same dimensionality. Counterfactual simulator probes across four visual control benchmarks reveal that immediate action-induced latent responses are locally low-dimensional even when states are high-dimensional, and that the dominant response subspaces rotate across physical configurations. Motivated by this geometry, we introduce the Locally Linear WM (L$^2$WM), which preserves the full latent state through a residual connection while factoring each transition into a history-conditioned low-rank update subspace and an action-dependent coordinate mixer. This separation lets candidate actions be encoded in parallel without discarding recurrent state updates. Across four benchmarks, L$^2$WM reaches 93.3% average planning success across three seeds, improving on LeWM by 10.0 percentage points while cutting mean planning latency by a factor of 9.66. Holding the learned update subspace fixed along a rollout lowers planning success by 5.9 percentage points and degrades multi-step action ranking. The local geometry of action-induced change thus offers a practical principle for designing fast, accurate WMs.

**Key findings**

- **Finding**: L2WM 在四个视觉控制基准、三个随机种子上达到 93.3% 平均规划成功率，较 LeWM 提升 10.0 个百分点，同时把平均规划延迟降低为原来的 1/9.66。
- **Inference**: 沿 rollout 固定学到的更新子空间会使规划成功率下降 5.9 个百分点并恶化多步动作排序，表明动作诱导变化的低维子空间必须随物理构型随历史变化，而不能共享固定基。
- **Recommendation**: 构建高效视觉规划世界模型时，可用「完整状态残差 + 历史条件低秩更新子空间 + 动作条件坐标混合器」的分解，使候选动作可并行编码而不丢弃循环状态更新。

**Key figures**

*Framework - High-dimensional states can have low-dimensional, state-dependent responses to action. Each pose receives the same 128 held-out action blocks. Colors identify poses and diamonds track the sa*

![The Geometry of Action-Induced Change in World Models - framework](res/2612.39633_framework.png)

*Result - A shared basis discards locally important directions. (a) Squared perpendicular residual of a unit direction, sin2 𝜃𝑖. (b) Fraction of the sharing cost accounted for by the lower bound at ra*

![The Geometry of Action-Induced Change in World Models - result](res/2612.39633_result.png)

**Why this ranks #3**: 用反事实模拟器探针在四个视觉控制基准上发现动作诱导的潜在响应局部低维且响应主子空间随物理构型旋转，据此提出 L2WM：以残差连接保留完整状态，将每步转移分解为历史条件低秩更新子空间与动作条件坐标混合器；四个基准三个种子平均规划成功率 93.3%，较 LeWM 提升 10.0 个百分点，并把平均规划延迟降至原来的 1/9.66。

---

### 4. Bidirectional Latent World Models

**arXiv**: [2612.34388](https://arxiv.org/abs/2612.34388) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, jepa-world-model, bidirectional-dynamics, backward-subgoals, long-horizon-planning, latent-world-model, Humboldt Universität zu Berlin | **Categories**: cs.AI, cs.LG | **Pages**: 17

**Authors**: Filipe Laitenberger; Patrick Haller; Alan Akbik

**Affiliation**: Humboldt Universität zu Berlin

**Abstract**

> Latent world models plan by imagining the future from the current observation, a search that becomes unreliable when the goal lies far away. We introduce ReWorldModel, a joint-embedding predictive world model that learns the dynamics of an environment in both directions of time and uses both directions to plan. ReWorldModel (1) trains a single predictor to predict the next latent from the current one and the previous latent from the next one, and (2) plans with subgoals that it generates itself by rolling out actions backward from the (given or imagined) goal. This planner requires neither stored observations nor a learned distance, a subgoal generator or a policy. Furthermore, a backward predictor can be added to a world model that has already been trained, which leaves the original model unchanged. Across all four environments of LeWorldModel (Two-Room, PushT, Reacher and Cube) and a nine-room maze, ReWorldModel reaches distant goals more often than forward planners given the same number of predictions, with the largest gains in navigation and PushT. More broadly, learning dynamics in both directions of time offers a simple, general way to unlock long-horizon planning in joint-embedding world models without pixel decoders, replay buffers or extra networks.

**Key findings**

- **Finding**: 在同一模型上改用反向子目标，PushT 远距离目标成功率由 45.7% 升至 68.0%，Two-Room 由 51.8% 升至 82.7%，Reacher 由 45.0% 升至 59.5%，而同预测预算的最优前向规划器在 Reacher 仅 53.7%。
- **Inference**: 远距目标失败的瓶颈在采样搜索而非动力学学习，因为仅改为双向训练而不改变搜索在 PushT 上并未提升成功率；反向 rollout 生成的近门状态子目标让搜索得以分步推进。
- **Recommendation**: 已有前向 JEPA 世界模型可直接追加反向预测器而保持原模型不变，再用反向子目标引导前向规划，以很低改动解锁长程目标规划。

**Key figures**

*Framework - Planning towards distant goals. (a) A forward planner imagines action sequences from the current state, but none of them reaches a goal that lies beyond its horizon. (b) ReWorldModel imagine*

![Bidirectional Latent World Models - framework](res/2612.34388_framework.png)

*Result - Overview of ReWorldModel. (a) A single predictor learns to predict the next latent from the current one and, with an embedding of the opposite direction, the previous latent from the next on*

![Bidirectional Latent World Models - result](res/2612.34388_result.png)

**Why this ranks #4**: 提出 ReWorldModel，用单一预测器同时学习正向与反向时间动力学（预测下一潜在与上一潜在），并在规划时从给定或想象的目标反向 rollout 自生成子目标，无需存储观测、学习距离函数或额外策略；在四环境与九室迷宫上，反向子目标把 PushT 远距离目标成功率从 45.7% 提到 68.0%、Two-Room 从 51.8% 提到 82.7%，且优势随目标距离增大。

---

### 5. Roll-JEPA: Compressing the World Without Losing Control

**arXiv**: [2612.37438](https://arxiv.org/abs/2612.37438) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, jepa-world-model, representation-compression, manipulation, action-chunking, robot-learning, Tianjin University | **Categories**: cs.RO | **Pages**: 25

**Authors**: Fan Yang; Yuting Su; Yuncheng You; Zesen Gan; Fugui Fan; Ningyuan Zhao; Xiaobo Wang; Peiguang Jing

**Affiliation**: Tianjin University; The Hong Kong University of Science and Technology; Shenzhen University of Advanced Technology

**Abstract**

> Learning compact representations for robot manipulation requires suppressing task-irrelevant variation while preserving information essential for control. We introduce Roll-JEPA, a simple and efficient Joint-Embedding Predictive Architecture for implicit representation compression. Roll-JEPA jointly optimizes two complementary objectives. Future prediction encourages compactness by suppressing unpredictable variations, while action supervision preserves control-relevant information and counteracts representation collapse. This design enables end-to-end training without separate target networks or explicit anti-collapse regularization. Roll-JEPA factorizes future latent prediction into successive updates conditioned on short blocks of expert actions. We establish conditions under which a constant encoder is suboptimal and bound the fraction of feature variance attributable to appearance changes. We evaluate Roll-JEPA on five simulation benchmarks and two real-world tasks. With 20M parameters at inference, Roll-JEPA achieves 96.7\% success across 40 LIBERO tasks after two hours of training on one RTX~5090. It also achieves 64.3\% on DexJoCo and 86.3\%/83.7\% on RoboTwin~2.0. On LIBERO, future prediction reduces the effective rank of the feature covariance by 79\% while improving success by 4.17 percentage points. Using only the top 32 of 384 principal components, the policy succeeds in 113 of 120 trials. These findings suggest that small robot policies can achieve competitive performance with compact representations of the world. Homepage: \href{https://teee000.github.io/Roll-JEPA/}{https://teee000.github.io/Roll-JEPA/} \quad Code: \href{https://github.com/teee000/Roll-JEPA/}{https://github.com/teee000/Roll-JEPA}

**Key findings**

- **Finding**: 在 LIBERO 上，未来预测目标把特征协方差有效秩降低 79% 同时把成功率提高 4.17 个百分点；仅保留 384 个主成分中的前 32 个，策略在 120 次试验中成功 113 次。
- **Inference**: 未来预测与动作监督两个目标互补，前者压掉外观等不可预测变化，后者把控制相关信息集中到低维子空间，因此端到端训练即可隐式完成表示压缩。
- **Recommendation**: 小规模机器人策略可优先尝试该配方：用动作块条件化的多步潜在预测加动作监督做端到端表示压缩，再用有效秩与主成分截断评估可部署的最低维特征。

**Key figures**

*Framework - Roll-JEPA learns compact representations of the world for efficient robot control.*

![Roll-JEPA: Compressing the World Without Losing Control - framework](res/2612.37438_framework.png)

*Result - Overview of Roll-JEPA. A shared encoder maps current and future observations into latent representations zt and zt+h. A shared action head predicts the corresponding expert action chunks fro*

![Roll-JEPA: Compressing the World Without Losing Control - result](res/2612.37438_result.png)

**Why this ranks #5**: 提出端到端 Roll-JEPA，将未来潜在预测分解为按短专家动作块条件的逐步更新，并与动作监督联合优化：未来预测抑制不可预测变化以获紧凑性，动作监督保留控制相关信息并防止表征坍缩，无需目标网络或显式防坍缩正则；推理仅 20M 参数，单张 RTX 5090 训练两小时后 40 个 LIBERO 任务成功率达 96.7%，DexJoCo 64.3%、RoboTwin 2.0 为 86.3%/83.7%。

---

### 6. PAVE: Prompt-Aligned Video Exploration via Training-Free Inpainting-to-Video World Model

**arXiv**: [2612.37847](https://arxiv.org/abs/2612.37847) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, video-world-model, training-free, image-inpainting, 3d-anchors, long-horizon-exploration, University of Chicago | **Categories**: cs.CV | **Pages**: 15

**Authors**: Cheng Yang; Chen Shi; Li Jiang

**Affiliation**: University of Chicago; The Chinese University of Hong Kong, Shenzhen; Shenzhen Loop Area Institute

**Abstract**

> Generating explorable photorealistic worlds that faithfully follow text instructions while remaining consistent over long camera trajectories is essential for interactive world generation. Explicit 3D methods coupled with inpainting offer strong geometric grounding, camera control, and control over newly synthesized content, but often accumulate rendering artifacts and appearance inconsistencies as the world expands. Video diffusion models produce realistic and temporally coherent transitions, yet provide limited control over the content and spatial layout of newly revealed regions. We formulate multi-segment text-guided world generation and present PAVE, a training-free framework that bridges text-guided image inpainting and a frozen video world model through virtual 3D anchors. For each camera-motion segment, an inpainting model synthesizes prompt-specified content in a coverage-guided target view. We align the completed view with the current reconstruction, lift newly authored regions into a posed RGB-D virtual anchor, and reproject the anchor along the trajectory to guide video generation. For long-horizon exploration, generated observations are incrementally registered into a persistent global 3D map, complementing the video model's native short-range memory with a reusable world representation for subsequent generation and revisitation. On the photorealistic split of WorldScore-Static, PAVE raises Object Control from 53.50 to 88.12 over the same video backbone. In 81 multi-segment rollouts with static objects, PAVE improves insertion and retention at the cost of lower photographic consistency. Tracking individual objects shows a larger advantage over FantasyWorld during continued exploration than on return visits.

**Key findings**

- **Finding**: 在 WorldScore-Static 写实划分上，PAVE 将同一视频骨干的 Object Control 从 53.50 提升到 88.12；在 81 条静态物体多段 rollout 中，对象插入与保持均改善，但代价是照片一致性降低。
- **Inference**: 用虚拟 3D 锚点承载并重投影新作者区域，可在保持冻结视频扩散模型时序一致性的同时，补上其对新增内容与空间布局的控制能力。
- **Recommendation**: 需要按分段文本指令扩展可探索场景时，可用冻结深度、修复与视频扩散模型加全局 3D 地图增量配准来构建系统，无需微调；若重视照片一致性需权衡内容控制增益。

**Key figures**

*Framework - Step-wise text-guided world generation. Starting from a single image, the camera follows a sequence of motion segments. Each prompt describes new content for the corre- sponding segment. A v*

![PAVE: Prompt-Aligned Video Exploration via Training-Free Inpainting-to-Video World Model - framework](res/2612.37847_framework.png)

*Result - Overview of PAVE. We select a target view and complete its uncovered region using the segment prompt. Depth alignment on known surfaces places the new content in a temporary 3D anchor. Repro*

![PAVE: Prompt-Aligned Video Exploration via Training-Free Inpainting-to-Video World Model - result](res/2612.37847_result.png)

**Why this ranks #6**: 提出免训练框架 PAVE，把文本引导图像修复与冻结视频世界模型通过虚拟 3D 锚点衔接：每段相机运动由修复模型在覆盖引导目标视角合成提示指定内容，对齐并提升为新区域 RGB-D 虚拟锚点再沿轨迹重投影以引导视频生成；在 WorldScore-Static 写实划分上把 Object Control 从 53.50 提升到 88.12，81 条静态物体多段 rollout 中对象插入与保持改善但照片一致性下降。

---

### 7. ERP-JEPA: A Latent World Model for Planning in Enterprise Software

**arXiv**: [2612.38630](https://arxiv.org/abs/2612.38630) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, jepa-world-model, enterprise-software, action-conditioned-prediction, hidden-state, gui-agent, Runtime Agent Labs | **Categories**: cs.AI, cs.LG | **Pages**: 36

**Authors**: Ayush Adarsh; Harshit Samrat; Abhay Shukla; Shivam Kumar; Devyesh Tandon; Abhipray Dohane

**Affiliation**: Runtime Agent Labs

**Abstract**

> Enterprise resource planning (ERP) software hides most of its state: one click can change the visible form while also moving stock or posting ledger entries in the database, so a world model of ERP software must predict both the next page and the hidden business state. We present ERP-JEPA, an action-conditioned joint-embedding world model that predicts learned latents of the next page and of the database, without generating text. We also release ERP-200k, 218,509 ERPNext transitions recorded with the database before and after every action in a self-hosted deployment with synthetic records; to our knowledge it is the first public dataset that pairs enterprise GUI actions with hidden business states. We evaluate on four document types never seen in training. In Planning, choosing which candidate action produces a given database change, ERP-JEPA picks the correct action in 68.9% of cases on average over three runs and ranks it above each wrong candidate 94.8% of the time; the same network trained to predict values instead of latents, and a fine-tuned 2-billion-parameter language model, pick it in only 1.6% and 1.0% of cases. Our results suggest that planning on unseen parts of an ERP system requires predicting hidden state in a learned latent space.

**Key findings**

- **Finding**: ERP-JEPA 在四种未见文档类型的规划任务中平均选对产生指定数据库变化的动作 68.9%，并以 94.8% 的比例把正确动作排在每个错误候选之上；预测值而非潜在表示的同类网络仅 1.6%，微调 2B 参数语言模型仅 1.0%。
- **Inference**: 一次点击会同时改变可见页面与库存、账务等隐藏状态，因此只有预测隐藏业务状态潜在表示的模型才能规划未见过的 ERP 界面，标量值预测或文本生成模型难以奏效。
- **Recommendation**: 研究企业软件 GUI 智能体时可直接使用 ERP-200k 数据集，采用潜在空间动作条件预测而非文本生成，并同时在页面与数据库两类目标上评测。

**Key figures**

*Framework - ERP-JEPA in brief. (a) From the current page, the action and episode memory, the predictor outputs latents for the next page and for queried database keys; training matches them to an EMA ta*

![ERP-JEPA: A Latent World Model for Planning in Enterprise Software - framework](res/2612.38630_framework.png)

*Result - One ERPNext step as slot tokens. Clicking Yes on a Material Request’s submit dialog changes the visible page (dialog gone, indicator Submitted, five new buttons) and three of 169 tracked dat*

![ERP-JEPA: A Latent World Model for Planning in Enterprise Software - result](res/2612.38630_result.png)

**Why this ranks #7**: 把企业 ERP 软件建模为动作条件联合嵌入世界模型 ERP-JEPA，同时预测下一页面的潜在表示与数据库隐藏业务状态，不生成文本，并发布 218,509 条 ERPNext 转移的 ERP-200k 数据集；在四种训练未见文档类型的规划任务上平均选对动作 68.9%、把正确动作排在每个错误候选之上的比例 94.8%，而预测值的同类网络仅 1.6%、微调 2B 参数语言模型仅 1.0%。

---

### 8. WorldVerse: Any Views To Compose, One World To Traverse

**arXiv**: [2612.39578](https://arxiv.org/abs/2612.39578) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, video-diffusion-world-model, camera-control, novel-view-synthesis, 3d-rendering-guidance, spatial-memory, School of Artificial Intelligence | **Categories**: cs.CV | **Pages**: 20

**Authors**: Yuxue Yang; Chenjie Cao; Yisu Zhang; Xuhui Zuo; Yuyang Yin; Junta Wu; Lue Fan; Chunchao Guo; Tengfei Wang; Zhaoxiang Zhang

**Affiliation**: School of Artificial Intelligence, University of Chinese Academy of Sciences; Institute of Automation, Chinese Academy of Sciences; Tencent Hunyuan

**Abstract**

> Generative world modeling transforms limited observations into a coherent 3D world for traversal across sparse views, continuous trajectories, and multiple routes. View-based models synthesize separated views without guaranteeing trajectory smoothness, whereas trajectory-based video models waste computation on transition frames and weaken consistency across routes and revisits. We introduce WorldVerse, a versatile video-diffusion world model unifying precise camera control, flexible view organization, and consistent cross-view synthesis through three designs. First, frame-wise VAE latents and bidirectional joint attention decouple views from sequential clips to compose discrete, continuous, and hybrid layouts in one pass. Second, Rank-Based Rotary Positional Encoding (RankRoPE) replaces frame indices with pose ranks for trajectory smoothness, permutation invariance, and spatial memory across revisits. Third, unified 3D rendering guidance injects point-cloud or 3D Gaussian Splatting (3DGS) priors alongside Plücker rays and camera-only training to preserve generative priors across unobserved and corrupted regions. We further adapt WorldVerse into a 4-step autoregressive variant for streaming, long-horizon exploration. Experiments show that WorldVerse excels in single-image exploration with precise camera control and spatial memory, sparse-view novel view synthesis, and 3DGS enhancement. Our project page is available at https://world-verse.github.io.

**Key findings**

- **Finding**: WorldVerse 用逐帧 VAE 潜变量和双向联合注意力把离散、连续与混合视角布局统一到单次前向，RankRoPE 按 3D 相机位姿排序取代帧索引，统一 3D 渲染引导可注入点云或 3DGS 先验，4 步自回归变体用于流式长程探索。
- **Inference**: 把跨视角注意力组织从帧序号解耦为位姿排名，使同一扩散世界模型同时适用于稀疏视角新视角合成、单图探索与 3DGS 增强，而无需为每种布局单独训练。
- **Recommendation**: 构建可交互探索的生成式世界模型时，可采用位姿排序位置编码与统一 3D 渲染引导，并仅在需要长轨迹时切换到少步自回归采样。

**Key figures**

*Framework - Versatile world generation with WorldVerse. WorldVerse unifies precise camera control, flexible view organization, and consistent cross-view synthesis across freely composed view layouts: (a)*

![WorldVerse: Any Views To Compose, One World To Traverse - framework](res/2612.39578_framework.png)

*Result - Overview of WorldVerse. Left (Pose Ranking): reference and target poses are jointly sorted per component into integer ranks centered at the first target view T0. Center (Rendering Guidance): a*

![WorldVerse: Any Views To Compose, One World To Traverse - result](res/2612.39578_result.png)

**Why this ranks #8**: 提出统一视频扩散世界模型 WorldVerse，三项设计解耦视角与序列：逐帧 VAE 潜变量加双向联合注意力在一次前向中组合离散、连续与混合视角布局；RankRoPE 用 3D 相机位姿排名替代帧索引以获得轨迹平滑、置换不变与重访空间记忆；统一 3D 渲染引导注入点云或 3DGS 先验与 Plücker 射线；并可改为 4 步自回归变体支持流式长程探索。

---

## 具身智能与机器人学习 · `embodied` (11 papers)

11 篇正好打满基准，含 10 篇 rel9。MirrorMan 把单目视频到人形模仿整链闭环，30 fps、0.26 s 滞后，摔倒比两阶段级联少 2.6–14 倍，零样本上 Unitree G1；4DTac 从几何合成伪触觉，UniVTAC 78.8%→82.8%、LIBERO 98.7%、真机 63.3%→73.3%；ShiftBack 推理期校正起始位姿，LIBERO-Pro 16/46/34/7%→74/70/50/17%；OmniCone 以 2.8 GMAC/帧全景几何在板载 10 Hz 飞 3.1 m/s，160 任务 95.0%；KIT 用生成人类视频保接触，G1 实机 83.8–92.5%；JEPA 动作学习把 LIBERO 54.77%→86.82%、真机 101/120；SafeRobo 放出 500 小时 38,148 条真机安全轨迹；OpenXNav 野外 16 次共 5.270 km 并完成 1.723 km 配送。

### 9. MirrorMan: Closing the Loop from Monocular Video to Real-Time Humanoid Imitation

**arXiv**: [2612.34555](https://arxiv.org/abs/2612.34555) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, humanoid-imitation, monocular-video, differentiable-world-model, real-time-control, zero-shot-deployment, Nanjing University | **Categories**: cs.RO | **Pages**: 8

**Authors**: Yi Lu; Tianyu Xiong; Qiu Shen; Xun Cao

**Affiliation**: Nanjing University

**Abstract**

> Monocular video-driven humanoid imitation typically chains human pose estimation, motion retargeting, and motion tracking. Because the first two stages optimize separate objectives open-loop and only the tracker observes robot execution, estimation and retargeting errors compound along the chain and cap physical stability, while multi-frame optimization over future video adds seconds of latency. We propose MirrorMan, an end-to-end framework that closes the loop over the entire video-to-action chain under one system-level objective -- the consistency between executed robot motion and the true human -- while demoting pose estimation and retargeting from hard targets to guiding priors. Specifically, a video encoder maps frozen visual motion features directly into a compact motion token for a pretrained motion controller and receives closed-loop analytic gradients through a learned differentiable world model alongside motion-token prior distillation. To resolve monocular foot-ground ambiguity and subtle upper-body attenuation without deployment tactile sensors, we introduce asymmetric pressure-guided contact and fine-motion optimization during training using synchronized plantar pressure carpets and torso-relative upper-limb supervision. Adapted to causal streams, frame drops, control delays, and onboard IMU yaw and root feedback, MirrorMan reduces falls by 2.6-14x over two-stage cascades, surpasses pure prior distillation and general-purpose offline cascades while running causally at 30 frames/s (0.26 s lag), and deploys zero-shot on a Unitree G1 with one RGB camera and a laptop GPU. Project page: https://yeelou.github.io/MirrorMan-web

**Key findings**

- **Finding**: MirrorMan 相对两阶段级联将摔倒次数减少 2.6–14 倍，即使给级联输入真值人体动作也降低 45%–85%；因果运行速度 30 帧/秒、延迟 0.26 秒，并零样本部署到 Unitree G1、单个 RGB 相机与笔记本 GPU 上。
- **Inference**: 让重定向只作先验并通过可微世界模型把视频级闭环梯度传回感知，可避免开环链条中姿态估计与重定向误差逐级累积，从而同时改善精度、摔倒率与长程漂移。
- **Recommendation**: 部署单目视频驱动的仿人模仿时，应在训练期利用同步足底压力地毯与躯干相对上肢监督消除足地歧义和上肢衰减，并把感知与控制器放在同一系统目标下端到端优化。

**Key figures**

*Framework - Closing the loop over video-driven humanoid imitation. (a) Traditional pipelines decouple pose estimation, motion retargeting, and tracking under separate objectives, propagating open-loop err*

![MirrorMan: Closing the Loop from Monocular Video to Real-Time Humanoid Imitation - framework](res/2612.34555_framework.png)

*Result - System architecture of MirrorMan. Top: (Stage I) A factorized motion controller (𝐸𝑚, 𝐸𝑝, 𝐷) and differentiable world model 𝑊are pretrained on robot motion data via imagined rollouts. (Stage II*

![MirrorMan: Closing the Loop from Monocular Video to Real-Time Humanoid Imitation - result](res/2612.34555_result.png)

**Why this ranks #9**: 提出端到端 MirrorMan，把姿态估计与重定向从硬目标降级为引导先验，以执行机器人动作与真实人体的系统级一致性为单一目标，用视频编码器把冻结视觉运动特征映射为预训练控制器运动 token 并经可学可微世界模型闭环回传梯度；相对两阶段级联把摔倒减少 2.6–14 倍（级联即使有真值人体动作仍减少 45%–85%），因果运行 30 帧/秒、延迟 0.26 秒，零样本部署于 Unitree G1。

---

### 10. 4DTac: Imagining Touch from Visual Geometry for Contact-Rich Manipulation

**arXiv**: [2612.36281](https://arxiv.org/abs/2612.36281) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, tactile-sensing, pseudo-tactile-rendering, world-action-model, contact-rich-manipulation, sensor-free, Arizona State University | **Categories**: cs.CV, cs.RO | **Pages**: 25

**Authors**: Haoming Li; Yezhou Yang; Taha Shaheen; Xuechao Zhang; Tingyu Zhang; Heni Ben Amor; Yu Zhang; Xu Xie

**Affiliation**: Arizona State University; Neural Motion Inc.; Physical AI Stealth Startup

**Abstract**

> Tactile sensing is critical for contact-rich manipulation, yet tactile sensors remain costly, fragile, and absent from most robot datasets. We present 4DTac, which lets robot policies perceive and predict contact without tactile hardware by treating touch as 3D geometry. 4DTac introduces three components. (i) A geometry-driven procedure that synthesizes pseudo-tactile signals from object geometry and pose. (ii) A lightweight 3D-aware renderer that infers these signals from camera-derived scene geometry and robot kinematics alone, enabling sensor-free deployment. (iii) A dedicated tactile expert that integrates the rendered signals into a world action model as a 4D tactile modality, jointly predicting tactile dynamics, video, 3D pointmaps, and actions. Without a tactile sensor, adding 4DTac raises the world action model flex-$π$ on the touch-centric UniVTAC benchmark from 78.8% to 82.8%, above the sensor-reading TacDyn-WAM, and a Code-as-Policies pipeline from 64.0% to 97.4%; flex-$π$ + 4DTac reaches 98.7% and 92.3% on LIBERO and LIBERO-Plus. On real tactile data, rendered images keep the open-loop errors of the visuo-tactile policy VTAM far closer to those with its GelSight input than with no contact. Fine-tuned only in a digital twin, flex-$π$ + 4DTac raises zero-shot success over flex-$π$ on a real UR5 arm without tactile sensors from 63.3% to 73.3%.

**Key findings**

- **Finding**: 不装触觉传感器时，加入 4DTac 把世界动作模型 flex-π 在 UniVTAC 上从 78.8% 提升至 82.8%（高于带传感器读数的 TacDyn-WAM），把 Code-as-Policies 从 64.0% 提升至 97.4%，并在 LIBERO/LIBERO-Plus 上达到 98.7% 与 92.3%；真机 UR5 零样本从 63.3% 提升至 73.3%。
- **Inference**: 触觉信号可由相机推导的场景几何加机器人运动学渲染出来，因此触觉可作为 4D 模态进入世界动作模型的联合预测，在无硬件与无触觉读数条件下仍提供接触信息。
- **Recommendation**: 缺少触觉传感器的接触密集操作场景，可用仿真特权几何训练伪触觉渲染器，再在数字孪生中微调世界动作模型后零样本迁移真机，并保持输入与训练目标均无触觉读数。

**Key figures**

*Framework - 4DTac renders touch from 3D geometry in each pad’s frame, and a world action model predicts it with video, pointmaps, and actions. With no tactile sensor, adding 4DTac raises success in simu*

![4DTac: Imagining Touch from Visual Geometry for Contact-Rich Manipulation - framework](res/2612.36281_framework.png)

*Result - Overview of 4DTac. Stage 0 computes a pseudo-tactile canvas (d, sx, sy) for each pad from privileged simulator geometry. Stage 1 trains a 1.9M-parameter renderer fψ to reproduce it from pad-*

![4DTac: Imagining Touch from Visual Geometry for Contact-Rich Manipulation - result](res/2612.36281_result.png)

**Why this ranks #10**: 提出 4DTac，把触觉视为 3D 几何：由特权几何与位姿合成伪触觉画布，训练 1.9M 参数轻量 3D 感知渲染器仅凭相机几何与机器人运动学推断，并设专门触觉专家将其作为 4D 触觉模态并入世界动作模型，联合预测触觉动态、视频、3D 点图与动作；无触觉传感器时把 flex-π 在触觉密集的 UniVTAC 上从 78.8% 提到 82.8%（超过带传感器读数的 TacDyn-WAM），把 Code-as-Policies 从 64.0% 提到 97.4%，UR5 真机零样本从 63.3% 提到 73.3%。

---

### 11. Not Your Average Joe: Role-Guided Robot Acclimation at Deployment

**arXiv**: [2612.38641](https://arxiv.org/abs/2612.38641) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, robot-acclimation, deployment-exploration, value-of-information, role-prior, planner-specialization, Stanford University | **Categories**: cs.AI, cs.RO | **Pages**: 21

**Authors**: Jadelynn Dao; Milan Ganai; Yasmina Abukhadra; Mozhgan Nasr Azadani; Clark Barrett; Jiajun Wu; Marco Pavone

**Affiliation**: Stanford University; University of Waterloo; NVIDIA

**Abstract**

> Generalist robot policies transfer skills across environments, but effective deployment requires site-specific knowledge, such as where things are kept, that can only be acquired by physically exploring the site. Exploration before any task is given is typically task-agnostic and aims at coverage, which spends a limited budget on knowledge no future decision will use. We propose to condition this pre-task exploration, a stage we call acclimation, on coarse prior knowledge of the decisions the robot will face. Even information as generic as the robot's role suffices: a foundation model turns it into a prior over the object categories future tasks will involve, and a value-of-information objective under this prior decides which places to inspect and which experiences to retain to specialize the embodied planner, with the skill policy unchanged. Across about 440,000 simulated task evaluations and 255 real-world trials on a Franka DROID arm and a GALAXEA R1 Pro, conditioning on anticipated decisions yields its largest gains exactly when budgets are tight, nearly tripling task success over coverage-based exploration at the smallest warehouse budget and approaching exploration that knows the future tasks. Our findings suggest that coarse information about anticipated decisions is an effective and inexpensive way to specialize exploration to a deployment.

**Key findings**

- **Finding**: 在约 440,000 次仿真任务评估及 Franka DROID 与 GALAXEA R1 Pro 的 255 次真机试验中，角色条件化探索在预算最紧时增益最大，最小仓储预算下任务成功率接近覆盖式探索的三倍，并逼近知道未来任务的探索。
- **Inference**: 任务无关的覆盖式预探索会把有限预算花到后续决策用不上的知识上，而仅用机器人角色这种廉价先验配合决策加权价值信息量，即可把勘察集中到与未来任务相关的对象类别与位置。
- **Recommendation**: 把通用机器人部署到新场地前，可先给出角色或任务类别先验，再用检查信念下的价值信息量选择勘察地点并保留经验来特化规划器，无需改动已有技能策略。

**Key figures**

*Framework - Role-guided acclimation at deployment. Generalist robots are actively being deployed in diverse, previously unseen environments with different responsibilities. We introduce acclimation as a s*

![Not Your Average Joe: Role-Guided Robot Acclimation at Deployment - framework](res/2612.38641_framework.png)

*Result - Acclimation. Before receiving any tasks, the robot explores its environment under a limited budget, guided by its intended role. It then consolidates the acquired knowledge and incorporates it*

![Not Your Average Joe: Role-Guided Robot Acclimation at Deployment - result](res/2612.38641_result.png)

**Why this ranks #11**: 提出部署前的「适应期（acclimation）」探索阶段，用机器人角色这类粗粒度先验经基础模型转为未来任务涉及物件类别分布，再以决策加权价值信息量目标选择要勘察的地点与要保留的经验来特化具身规划器，技能策略不变；在约 440,000 次仿真任务评估与 Franka DROID、GALAXEA R1 Pro 上的 255 次真机试验中，按预期决策条件化的探索在预算最紧时增益最大，最小仓储预算下任务成功率接近覆盖式探索的三倍。

---

### 12. ShiftBack: Coordinated Spatial and Visual Correction for Imitation-Learned Robot Manipulation

**arXiv**: [2612.32225](https://arxiv.org/abs/2612.32225) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, inference-time-adaptation, out-of-distribution-robustness, manipulation, policy-frozen, no-retraining, National University of Singapore | **Categories**: cs.RO | **Pages**: 11

**Authors**: Xinjian Deng; Zhixiang Wang; Yifeng Zhang; Jingsong Liang; Shizhe Zhang; Zhenxi Dai; Maurice Alexander Purnawan; Junkai Lu; Yuhong Cao; Chengyang He; Guillaume Sartoretti

**Affiliation**: National University of Singapore; Nanyang Technological University

**Abstract**

> In robotic manipulation, imitation-learned policies typically perform well in in-distribution (ID) layouts but struggle with out-of-distribution (OOD) object configurations. Adapting these policies to new layouts often requires substantial additional data collection and policy retraining, even when the manipulation task remains unchanged. We propose ShiftBack, an inference-time method that brings the inputs of a frozen manipulation policy back within its training distribution through inexpensive, coordinated corrections to the robot's starting pose and visual observations. ShiftBack first extracts spatial references for grasping and placement from gripper events in the original demonstrations. At test time, we use an open-vocabulary object detector (OWLv2) to localize the target object and placement destination, and estimate their spatial displacements using a calibrated third-person camera and the demonstrated grasp and release heights, without requiring depth sensing or additional manual annotations. Based on the estimated displacement, we reposition the robot arm's starting pose and translate the third-person images to align the target object with its location in the demonstrations. Once the object is grasped, the same procedure is applied to the placement destination. Across the four LIBERO-Pro relocation suites, ShiftBack substantially improves the OOD success rates of frozen $π_{0.5}$ from 16/46/34/7\,\% to 74/70/50/17\,\% with no measurable loss on ID layouts, with gains extending to four other manipulation policies. On a real Franka robot, ShiftBack increases successful trials from 1/10 to 7/10 under object relocation and from 0/10 to 7/10 under placement-target relocation, without additional demonstrations or retraining. Code and videos: https://github.com/ThoughtToTorque/ShiftBack.

**Key findings**

- **Finding**: 在四个 LIBERO-Pro 重定位套件上，ShiftBack 把冻结 π0.5 的 OOD 成功率从 16/46/34/7% 提升到 74/70/50/17% 且原始布局无可观测损失，并同样改善另外四种操作策略；真机 Franka 上物体重定位成功从 1/10 升到 7/10，放置目标重定位从 0/10 到 7/10。
- **Inference**: 操作任务本身不变时 OOD 失败主要源于输入分布漂移，用起始位姿与视角的协同校正即可把冻结策略的输入拉回训练分布，而无需补采数据重训。
- **Recommendation**: 冻结操作策略在新布局下失效时，可先用开放词表检测器与标定相机估计空间位移，再同步平移机器人起点与第三人称图像；抓取后再对放置目标重复同一流程。

**Key figures**

*Framework - Shifting the input back on the robot, seen by the third-person camera. Top: when the tape is moved by 10 cm (blue ring: taught position; red ring: detected position), the frozen policy closes*

![ShiftBack: Coordinated Spatial and Visual Correction for Imitation-Learned Robot Manipulation - framework](res/2612.32225_framework.png)

**Why this ranks #12**: 提出推理期方法 ShiftBack，无需额外示范或重训，从原示范的夹爪事件提取抓取与放置空间参考，测试时用开放词表检测器 OWLv2 与标定第三人称相机及示范抓放高度估计位移（不需要深度），再协调平移机器人起始位姿与第三人称图像使目标对齐示范位置；在四个 LIBERO-Pro 重定位套件上把冻结 π0.5 的 OOD 成功率从 16/46/34/7% 提到 74/70/50/17% 且 ID 无损失，真机 Franka 物体重定位从 1/10 提到 7/10、放置目标重定位从 0/10 提到 7/10。

---

### 13. OmniCone: Beyond Dense Depth with Compact Panoramic Geometry for Lightweight Omnidirectional Autonomous Flight

**arXiv**: [2612.33360](https://arxiv.org/abs/2612.33360) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, omnidirectional-navigation, free-space-field, panoramic-geometry, lightweight-uav, collision-avoidance, Nanyang Technological University | **Categories**: cs.RO | **Pages**: 18

**Authors**: Jianping Li; Pengfei Wan; Shaonan Yu; Zhongyuan Liu; Xinhang Xu; Muqing Cao; Sebastian Scherer; Lihua Xie

**Affiliation**: Nanyang Technological University; Singapore University of Technology and Design; Carnegie Mellon University

**Abstract**

> We present OmniCone, a framework for omnidirectional flight on small aerial robots. A single compact panoramic free-space field supports local guidance, trajectory generation, and verification. For each angular cone, an ordinal survival function estimates the probability that free space extends to a queried distance. We reduce swept-volume containment in this field to one distance comparison per intersected cone and bound the additional clearance required by finite angular and radial resolution. From four fisheye images, a network predicts the field and proposes stopping trajectories using 2.8\,GMAC per frame. A verification-aware loss penalizes candidates that exceed the predicted bounds. We train the network solely on simulated scenes and public panoramas and deploy it without fine-tuning on the test scenes. We conducted real-world flight experiments in a parking garage and building passages unseen during training. Our quadrotor flew safely at speeds up to 3.1\,m/s. On board, a single low-power RK3588 chip with a 6-TOPS neural processor ran OmniCone at 10\,Hz alongside visual--inertial odometry and flight control. OmniCone reached the goal without collision in 95.0\,\% of 160 closed-loop tasks in Gaussian-splatting twins of eight real scenes, compared with 80.0\,\% for the best of seven baselines. We will open-source our implementation at https://kafeiyin00.github.io/OmniCone/

**Key findings**

- **Finding**: OmniCone 在八个真实场景的高斯泼溅数字孪生共 160 个闭环任务中无碰撞到达率 95.0%，而七个基线中最好者为 80.0%；板载单颗 RK3588 芯片以 10 Hz 运行，真机在停车楼与建筑通道等未见场景安全飞行速度最高 3.1 m/s。
- **Inference**: 以每个角锥一条自由距离界的紧凑全景场替代稠密深度图，可在 2.8 GMAC/帧的网络预算下同时支撑局部引导、轨迹生成与可验证的扫掠体安全判定，适合算力受限的小型飞行器。
- **Recommendation**: 小型无人机做全向避障与自主飞行时，可采用这种角锥序数自由空间场配验证感知损失，并仅用仿真场景与公开全景图训练后直接迁移到真实未见场景。

**Key figures**

*Framework - Inspired by the directional sampling of a dragonfly’s compound eye (bottom), OmniCone encodes a 360◦panorama with one free-distance bound per cone. Blue diamonds mark the same cone on the sphe*

![OmniCone: Beyond Dense Depth with Compact Panoramic Geometry for Lightweight Omnidirectional Autonomous Flight - framework](res/2612.33360_framework.png)

*Result - OmniCone overview. (a)–(e) Onboard planning uses recent free-space fields for guidance and the current and two preceding fields for verification. (f)–(i) We train on simulated scenes and publi*

![OmniCone: Beyond Dense Depth with Compact Panoramic Geometry for Lightweight Omnidirectional Autonomous Flight - result](res/2612.33360_result.png)

**Why this ranks #13**: 提出 OmniCone，用单张紧凑全景自由空间场表示全向飞行所需几何：每个角锥用序数生存函数估计自由空间延伸到查询距离的概率，把扫掠体包含判定化为每个相交角锥一次距离比较并给出有限角度与径向分辨率所需附加间隙界；四张鱼眼图预测该场并提议停止轨迹仅需 2.8 GMAC/帧，在 RK3588 低功耗芯片以 10 Hz 板载运行，八个真实场景高斯泼溅孪生 160 个闭环任务无碰撞到达 95.0%，真机最高 3.1 m/s。

---

### 14. Keep-In-Touch (KIT): Preserving Task-Critical Contact in Humanoid Loco-Manipulation Using Generated Human Video

**arXiv**: [2612.37691](https://arxiv.org/abs/2612.37691) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, humanoid-loco-manipulation, contact-representation, generated-video, differentiable-world-model, dexterous-grasp, Stanford University | **Categories**: cs.RO | **Pages**: 10

**Authors**: Hojune Kim; Vishal Subbiah; Kota Kondo; Evonne Johnson; Timothy Chen; Mac Schwager

**Affiliation**: Stanford University; Rovo Labs

**Abstract**

> Recording human demonstrations for every new humanoid loco-manipulation task is costly. A video model can instead generate one from an image and an instruction. Errors in 3D reconstruction and retargeting can shift the hands away from the demonstrated contacts, leaving the policy to rediscover how to grasp each object. We present Keep-In-Touch (KIT), which represents when and where the body contacts objects and the floor in a generated demonstration. The same contacts guide 3D human reconstruction, retargeting to a humanoid with dexterous hands, and policy learning through a differentiable world model of the robot and multiple objects. We evaluate KIT on three multi-object tasks, each learned from one generated video. The humanoid loads a box onto a wheeled carrier and moves the carrier by its handle. The retargeted hands meet the reference proximity and penetration criteria in over 99% of evaluated hand-frames. Successful delivery alone can conceal substantial differences in grasp fidelity. On the suitcase task, policies trained on KIT and OmniRetarget references both deliver the load in 98.1% of trials, yet only 92.5% and 17.2%, respectively, also reproduce the demonstrated grasps. Across all three tasks, KIT achieves 83.8-92.5% success. Removing contact supervision during training lowers success on all three tasks. KIT averages 2.7 GPU hours per policy. With the same number of simulator steps, PPO completes no deliveries in testing. In extended runs with modified settings, PPO first delivers both objects in validation after 10-18 times as many steps. We demonstrate all three tasks on a real Unitree G1 humanoid. Project website: https://hojjunekim.github.io/kit

**Key findings**

- **Finding**: KIT 在三项多物体任务上达到 83.8–92.5% 成功率且平均每条策略 2.7 GPU 小时；同样模拟步数下 PPO 测试期零交付，需 10–18 倍步数才在验证中首次交付双物体。
- **Inference**: 交付成功率会掩盖抓取保真度差异——行李箱任务中 KIT 与 OmniRetarget 参考交付率同为 98.1%，但复现示范抓取的比例分别为 92.5% 与 17.2%，说明接触监督保留了对任务关键的抓取信息。
- **Recommendation**: 从单图加指令生成示教视频训练仿人搬运任务时，应显式提取并监督接触块，并在评测中把物体交付与抓取保真度分开报告。

**Key figures**

*Framework - Starting from one image and a task instruction, we generate a human demonstration, extract task-critical contact patches and human motion priors from the video, retarget them to the robot, and*

![Keep-In-Touch (KIT): Preserving Task-Critical Contact in Humanoid Loco-Manipulation Using Generated Human Video - framework](res/2612.37691_framework.png)

*Result - From one generated video to a loco-manipulation policy. From a scene image I and an instruction ℓ, we construct start and end frames and a prompt for video generation (1). We reconstruct the p*

![Keep-In-Touch (KIT): Preserving Task-Critical Contact in Humanoid Loco-Manipulation Using Generated Human Video - result](res/2612.37691_result.png)

**Why this ranks #14**: 提出 Keep-In-Touch，在由图像与指令生成的示范视频中显式表示身体与物体/地面的接触时间和位置，并用同一组接触引导 3D 人体重建、带灵巧手的仿人重定向及基于机器人与多物体可微世界模型的策略学习；在三项多物体任务中每项仅从一个生成视频学习即达 83.8–92.5% 成功率，重定向手的参考邻接与穿透判据在超过 99% 手部帧上满足，平均每条策略 2.7 GPU 小时，而同样模拟步数下 PPO 测试无一次交付。

---

### 15. DexGauge: Benchmarking Dexterous Manipulation Beyond Task Success

**arXiv**: [2612.38303](https://arxiv.org/abs/2612.38303) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, dexterous-manipulation, benchmark, tactile-sensing, constraint-violation, simulation, LinkerBot Evolabs | **Categories**: cs.RO | **Pages**: 42

**Authors**: Langyong Shi; Pengfei Wang; Runru Zhang; Chengjin Pi; Yulong Zhao; Zhengxu Hou; Shuo Gao; Wenli Li; Lingfei Liao; Qiangang Zhu; Wei Cheng; Chaojie Dong

**Affiliation**: LinkerBot Evolabs

**Abstract**

> A robot can prevent an object from falling either by gripping it tightly from the start or by tightening its grip when tactile sensors detect slippage. Task success alone cannot distinguish between these strategies. We introduce DexGauge, a simulation benchmark for evaluating vision-tactile-language-action policies in dexterous manipulation. Seven tasks cover single-hand control, bimanual coordination, and manipulation of deformable objects. We provide 700 scripted demonstrations for two hand designs, LinkerHand L20 and O6. An independent evaluator tracks task progress and detects constraint violations through measurements of contact forces, object motion, and deformation. Across all 11 controllers on the O6 leaderboard, only cup stacking and ball grasping yielded successful trials, leaving success rates unable to distinguish controllers on the remaining five tasks. To examine how policies rely on touch, we conduct paired trials from identical initial states with tactile feedback intact or removed. In ten paired handover trials, an imitation policy never completed the transfer. With tactile feedback, the receiving hand secured the box in every trial. Without it, the two hands never supported the box together. In 20 paired slip recovery trials, removing tactile feedback increased the number of trials reaching every stage from 13 to 15. However, the number of trials with excessive initial grip force also rose from five to 20. The controller passed no trials after tactile feedback was removed, whereas a controller trained without touch passed four. These findings demonstrate how DexGauge reveals differences in manipulation strategies that task success alone cannot capture.

**Key findings**

- **Finding**: DexGauge 含三类共七个任务、两种灵巧手设计（LinkerHand L20 与 O6）和 700 条脚本示范；在 O6 榜单全部 11 个控制器中，仅叠杯与抓球有成功试验，其余五个任务上成功率无法区分控制器。
- **Inference**: 在 20 次配对滑移恢复试验中移除触觉反馈后，达到各阶段的试次从 13 增至 15，但过度初始握力的试次从五增至 20，说明只看任务成功会把紧握式策略误判为会利用触觉。
- **Recommendation**: 评估灵巧操作策略时应同时报告中间进度与接触力、形变等约束违反，并用相同初始状态的触觉开/关配对试验检验策略是否真正依赖触觉。

**Key figures**

*Framework - DexGauge tests how dexterous policies use touch across seven tasks and two hand designs. In the simulated S4 demon- stration, the left hand steadies the bottle while the right hand turns the ca*

![DexGauge: Benchmarking Dexterous Manipulation Beyond Task Success - framework](res/2612.38303_framework.png)

*Result - Scenes and tactile observations in DexGauge. The three groups cover single-hand control (a), bimanual coordination (b) and deformation control (c). Each task pairs a camera view with a sample f*

![DexGauge: Benchmarking Dexterous Manipulation Beyond Task Success - result](res/2612.38303_result.png)

**Why this ranks #15**: 提出 DexGauge，面向视觉-触觉-语言-动作策略的灵巧操作仿真基准，覆盖单手控制、双手协调与变形物体三类共七个任务、LinkerHand L20 与 O6 两种手型及 700 条带视觉、本体与触觉观测的脚本示范；独立评估器基于接触力、物体运动与形变同时度量任务完成、中间进度与物理约束违反，O6 榜单 11 个控制器仅在叠杯与抓球上产生成功试验，其余五个任务成功率无法区分控制器。

---

### 16. TrackMotif: Compositional Generalization for Visual Navigation on Nano-Quadrotors

**arXiv**: [2612.38358](https://arxiv.org/abs/2612.38358) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, visual-navigation, nano-quadrotor, compositional-generalization, onboard-inference, gate-track, University of Illinois at Urbana-Champaign | **Categories**: cs.RO | **Pages**: 11

**Authors**: Ege Yuceel; Abhishek Pai; Teodor Tchalakov; Sayan Mitra

**Affiliation**: University of Illinois at Urbana-Champaign

**Abstract**

> Quadrotor policies today fly gate tracks at the level of human champions. Flying a new track, however, still requires either retraining or access to the drone's actual velocity and attitude, which in real flights usually come from motion capture. We address the problem of flying unseen gate tracks without any estimate of the drone's state. Our policy makes observations only via an onboard monocular camera and a gyroscope, and runs within the compute budget of a nano-quadrotor. Our key hypothesis is that training on a fixed family of primitives, short sequences of two or three gates, may be enough to fly any track composed of primitives from the same family. This is possible because a policy that sees only the next few gates receives roughly the same input on a primitive as on the matching segment of the full track, modulo changes in the environment. Building on this idea, we present TrackMotif, a framework for generalizable visual navigation in which a vision-based policy learns maneuvers on primitives. During flight, the policy composes these maneuvers to fly full tracks, guided by the given track layout and a learned switch that advances to the next gate once the current one is passed. TrackMotif achieves a 100% success rate (190/190 gates) over 40 trials on all unseen tracks at speeds of up to 2.8 m/s in real flights on a nano-quadrotor, while running entirely onboard. We also probe the limits of this generalization in simulation, tracing failures to out-of-distribution segments and indistinguishable states.

**Key findings**

- **Finding**: TrackMotif 在纳米四旋翼上全程机载运行，对全部未见赛道的 40 次真机飞行 190/190 道门全部通过（100% 成功率），速度最高 2.8 m/s，观测仅来自机载单目相机与陀螺仪。
- **Inference**: 仅在两到三道门基元上训练能泛化到同类基元组成的整条赛道，因为只观察接下来几道门的策略在基元与完整赛道对应片段上输入近乎一致，差异只来自环境变化。
- **Recommendation**: 无动捕与速度姿态估计时飞新赛道，可用结构一致的短基元组合训练加学习式门间切换器，并借助仿真探针定位分布外片段与不可区分状态以界定泛化边界。

**Key figures**

*Framework - TrackMotif training pipeline. (a) The policy is trained only on primitives of two or three gates, with distractor gates (gray) placed around them. (b) Two-stage learning: In the first stage, a*

![TrackMotif: Compositional Generalization for Visual Navigation on Nano-Quadrotors - framework](res/2612.38358_framework.png)

*Result - TrackMotif’s onboard pipeline. A U-Net on the GAP8 segments each camera frame, and the last three masks are downscaled to 3 × 40 × 30. A CNN encodes these masks, and a GRU combines the encodin*

![TrackMotif: Compositional Generalization for Visual Navigation on Nano-Quadrotors - result](res/2612.38358_result.png)

**Why this ranks #16**: 提出 TrackMotif，在无任何状态估计（仅机载单目相机与陀螺仪）且满足纳米四旋翼算力预算的前提下飞未见门赛道：视觉策略只在两到三道门的短序列基元上学习机动，飞行时按给定赛道布局组合基元并由学习式切换器在通过当前门后推进；在全部未见赛道 40 次真机飞行中 190/190 道门通过（100% 成功率），速度最高 2.8 m/s，全程机载，并指出泛化失败源于分布外片段与不可区分状态。

---

### 17. Beyond Representation Collapse: How Action Learning Reshapes JEPA Features for Robot Manipulation

**arXiv**: [2612.39328](https://arxiv.org/abs/2612.39328) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, jepa-world-model, representation-collapse, action-head, manipulation, end-to-end-finetuning, Zhejiang University | **Categories**: cs.LG, cs.RO | **Pages**: 8

**Authors**: Kunyi Tang; Shupei Gong; Haojie Zhang; Jing Wang; Shuailong Mou; Jun Wu; Qiuguo Zhu

**Affiliation**: Zhejiang University

**Abstract**

> Representation collapse is a central challenge in training joint-embedding predictive architectures (JEPAs). LeWorldModel (LeWM) uses sketched isotropic Gaussian regularization (SIGReg) to prevent collapse. Whether a closer Gaussian match yields more useful visual features for manipulation remains unclear. We study a compact LeWM variant pretrained on robot demonstrations. Across four adaptation settings, neither a closer Gaussian match nor higher effective rank consistently predicts better control. Retaining SIGReg during fine-tuning improves the match but lowers success in all three training runs. Paired trials on three tasks indicate that projector adaptation mainly affects contact, whereas full adaptation mainly improves completion after contact. To adapt the visual encoder end-to-end, we design a compact action head that combines consecutive observations with a separate task token and decodes action chunks through a conditional mixer. Training the 17M-parameter base policy end-to-end raises mean success on 40 LIBERO tasks from 54.77% with frozen features to 86.82%, compared with 83.08% for OFT-style regression (58M) and 81.13% for flow matching (83M). With history and gripper readers, the full policy achieves 91.54% under the main protocol and 95.25% in a separate full-data experiment. On three Piper tasks, it succeeds in 101 of 120 trials versus 83 for a PSG-JEPA baseline.

**Key findings**

- **Finding**: 端到端训练 17M 参数基础策略把 40 个 LIBERO 任务平均成功率从冻结特征的 54.77% 提升到 86.82%，高于 58M 的 OFT 式回归（83.08%）与 83M 的流匹配（81.13%）；带历史与夹爪读取器的主协议达 91.54%，另一全数据实验达 95.25%。
- **Inference**: 更接近高斯匹配或更高有效秩并不等于更好的操控特征——投影器适应主要影响接触阶段、全适应主要提升接触后完成——因此动作学习本身会重塑 JEPA 特征，应让视觉编码器端到端参与适应。
- **Recommendation**: 复用预训练 JEPA 编码器做操作策略时，微调阶段可去掉 SIGReg 约束并端到端训练紧凑动作头；三任务 Piper 真机上该策略以 101/120 优于 PSG-JEPA 基线的 83/120。

**Key figures**

*Framework - Picking up the black bowl on the stove (Spatial 7). Top: paired trajectories rendered from logged states for the first official start, with identical viewpoint and crop. Bottom: median and int*

![Beyond Representation Collapse: How Action Learning Reshapes JEPA Features for Robot Manipulation - framework](res/2612.39328_framework.png)

*Result - LIBERO policy architecture. (a) The frozen and fine-tuned policies start from the same pretrained JEPA encoder. The action head combines two visual observations, proprioception, and a task ID*

![Beyond Representation Collapse: How Action Learning Reshapes JEPA Features for Robot Manipulation - result](res/2612.39328_result.png)

**Why this ranks #17**: 系统研究紧凑 LeWM 的 SIGReg 高斯匹配程度及有效秩与操控性能的关系：在四种适应设定下二者都不能稳定预测控制效果，微调期保留 SIGReg 还在三次训练中全部降低成功率；据此设计紧凑动作头（拼接连续观测、独立任务 token 与条件混合器解码动作块），端到端训练 17M 参数基础策略把 40 个 LIBERO 任务平均成功率从冻结特征 54.77% 提到 86.82%，高于 58M 的 OFT 式回归（83.08%）与 83M 流匹配（81.13%），带历史与夹爪读取器的主协议达 91.54%。

---

### 18. SafeRobo: Real-World Data for Training Generalist Robots in Safe Manipulation

**arXiv**: [2612.35137](https://arxiv.org/abs/2612.35137) | **Score**: 8.1 (relevance 9 x 0.7 + quality 6 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, safety-dataset, robot-manipulation, continued-pretraining, embodied-foundation-model, real-world-data, Ant Group | **Categories**: cs.AI, cs.RO | **Pages**: 43

**Authors**: Pengteng Li; Ruxue Wen; Xijie Wang; Xiqin Zhou; Dong Fan; Bowen Sun; Mingyang Yang; Hui Xiong

**Affiliation**: Ant Group; Ant AI Security Lab; HKUST(GZ)

**Abstract**

> Embodied foundation models are advancing rapidly, yet learning safe physical behavior remains constrained by the scarcity of large-scale real-world robot data that connect risk handling with task execution. We introduce SafeRobo, the first real-world safety dataset for robot manipulation. To establish a consistent basis for SafeRobo, we develop a manipulation safety framework that specifies the physical risks to address and the expected robot responses. SafeRobo comprises 500 hours of real-world manipulation data, organized into 38,148 complete trajectories across four robot platforms, covering bare-hand interference, hand-held-object interference, and non-target obstacle avoidance. These trajectories connect motion adjustment, stopping, and task resumption after clearance, preserving safety responses within complete, general manipulation. We then study how embodied foundation models learn from this safety experience through continued pretraining (CPT) followed by task-specific post-training. Real-robot experiments show improvements in safety responses and autonomous recovery alongside broad gains in task performance. We further examine how this safety experience generalizes to unfamiliar interference, downstream tasks, and different robot embodiments. SafeRobo CPT also supports safety adaptation with limited downstream safety data. Increasing training scale improves safety-constrained success and generalization, while studies of data diversity show further gains in scene generalization and cross-robot transfer. These findings guide the use and expansion of real-world safety data, providing a data foundation for training general-purpose robots that combine safe behavior with broad manipulation competence.

**Key findings**

- **Finding**: SafeRobo 汇集 500 小时真实世界操作数据、38,148 条完整轨迹与 14,924 条不同指令，覆盖四类机器人平台及徒手干扰、手持物干扰与非目标障碍回避三类风险。
- **Inference**: 把运动调整、停止与清障后恢复等安全响应保留在完整通用操作轨迹中而非孤立安全片段，才能使具身基础模型在做继续预训练与任务后训练时同时获得安全行为与通用操作能力。
- **Recommendation**: 训练安全通用操作机器人时，可先用 SafeRobo 做继续预训练再做任务后训练；扩展数据时同时提升训练规模与数据多样性，以改善安全约束下的成功率、场景泛化与跨本体迁移。

**Key figures**

*Framework - Introducing SafeRobo. SafeRobo is the first real-world safety dataset for robot manipulation. It comprises 500 hours of demonstrations spanning 14,924 unique instructions and 38,148 trajecto*

![SafeRobo: Real-World Data for Training Generalist Robots in Safe Manipulation - framework](res/2612.35137_framework.png)

*Result - Safety framework for robot manipulation. The framework groups risks into harm to people, damage to surroundings, and damage to the robot itself. Robustness challenges are shown separately as*

![SafeRobo: Real-World Data for Training Generalist Robots in Safe Manipulation - result](res/2612.35137_result.png)

**Why this ranks #18**: 提出首个机器人操作真实世界安全数据集 SafeRobo，含 500 小时真实操作数据、38,148 条完整轨迹、14,924 条不同指令，覆盖四类机器人平台与徒手干扰、手持物干扰、非目标障碍回避三类风险，并把运动调整、停止与清障后恢复等安全响应嵌入完整通用操作轨迹；继续预训练加任务后训练后真机实验显示安全响应与自主恢复改善并伴随广泛任务性能提升，且支持用少量下游安全数据做安全适配。

---

### 19. OpenXNav: A Generalist Physical Agent for Any Open-World Navigation

**arXiv**: [2612.39195](https://arxiv.org/abs/2612.39195) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, open-world-navigation, generalist-agent, foundation-model, field-trials, pixel-goal, Shanghai Jiao Tong University | **Categories**: cs.RO | **Pages**: 15

**Authors**: Han Zheng; Zhe Chen; Yijian Li; Guli Zhang; Kaixuan Wang; Xiaozhi Chen; Shaojie Shen; Ming Yang; Tong Qin

**Affiliation**: Shanghai Jiao Tong University; Zhuoyu Technology

**Abstract**

> How much navigational intelligence must we build into a robot, and how much do foundation models already possess? We introduce OpenXNav, a generalist physical agent for open-world navigation across any environments and any tasks. Without predefined task categories or explicit subtask decomposition, the model decides what information to seek and where to move. It uses a history of panoramic views and robot poses as context, queries digital maps and guides motion through pixel goals. Across 16 field trials totalling 5.270 km, the robot navigated at night using daytime photographs, independently found and read a site map to locate multiple buildings, negotiated stairs, escalators, lifts and footbridges, navigated metro stations, boarded a bus and completed a 1.723-km indoor-outdoor meal delivery. Foundation models already exhibit strong semantic generalization. Overengineering agent harnesses or skills constrains the model's inherent intelligence. Appropriate context, digital tools and physical interfaces unlock this intelligence for various open-world navigation.

**Key findings**

- **Finding**: OpenXNav 在 16 次共 5.270 km 的实地试验中完成任务，包括夜间用白天照片导航、自主找到并阅读站点地图定位多栋建筑、通过楼梯扶梯电梯与天桥、乘公交，并完成 1.723 km 室内外送餐。
- **Inference**: 基础模型本身已具备较强语义泛化，过度工程化的智能体外壳或技能库反而约束其固有智能，提供恰当上下文、数字工具与物理接口即可释放开放世界导航能力。
- **Recommendation**: 构建开放世界导航智能体时，可优先给基础模型提供全景历史与位姿上下文、数字地图查询工具及像素目标接口，而不是预先枚举任务类别和子任务分解。

**Key figures**

*Framework - OpenXNav architecture for open-world navigation. A, The foundation model uses multimodal context to select a digital or physical tool. B, The fast system converts the selected pixel (red circ*

![OpenXNav: A Generalist Physical Agent for Any Open-World Navigation - framework](res/2612.39195_framework.png)

*Result - Asinglearchitecturefornavigationacrossenvironmentsandtasks. a, OpenXNav navigates ten indoor and outdoor environments without site-specific adaptation. b, Users can describe a destination in n*

![OpenXNav: A Generalist Physical Agent for Any Open-World Navigation - result](res/2612.39195_result.png)

**Why this ranks #19**: 提出通用物理智能体 OpenXNav，不设预定义任务类别或显式子任务分解，以全景观测与机器人位姿历史为上下文，自行决定查询哪些数字地图或物理工具并用像素目标引导运动；在 16 次共 5.270 km 的实地试验中夜间借助白天照片导航、自主找到并阅读站点地图定位多栋建筑，完成 1.723 km 室内外送餐，途中过楼梯、扶梯、电梯、天桥、地铁站并登上公交。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- world_embodied axis final count: 19
- Wild-cards in this axis: 0
- Figure assets: 2026-12-24/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-24_world_embodied_entry.md`.
