# Mine Arxiv Daily Digest - 2026-12-25 (具身智能与世界模型 Axis, 35 papers)

**Generated**: 2026-12-25 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-24 (announced 2026-12-24 01:00 UTC)

**Batch window**: 2026-12-19T19:00:00Z .. 2026-12-24T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: world_embodied (35 papers, base 18, cap 35)

**Directions**: world_model (7), embodied (28)

**Selection**: 35 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 世界模型、学习型模拟器与具身智能，含移动操作、人形控制、触觉反射、VLA 策略与真机部署

**Wild-card**: 0 篇 —— world_model 73 篇、embodied 215 篇够格候选，rel≥8 共 66 篇远超本轴席位，且本轴已撞到 axis 上限 35；31 篇 rel≥8 候选落选，没有启用任何补位名额；多出的 17 个名额由其他轴让出。

本轴 35 篇超基准 18（超 17 个名额），已撞到 axis 上限 35：world_model 7 篇（基准 7，正好打满）、embodied 28 篇（基准 11，超 17）。两方向 rel≥9 共 14 篇（world_model 0、embodied 14）全部入选；够格候选 288 篇（73+215）、rel≥8 共 66 篇（18+48）。因撞到 axis 上限 35，rel≥8 的 66 篇供给里仍有 31 篇落选；超出的 17 个名额由 aigc_3d、llm_mllm 与 duplex_speech 的缺额吸收。

---

## 世界模型与学习型模拟器 · `world_model` (7 papers)

7 篇正好打满基准 7，无 rel9，rel≥8 供给 18 篇。DreamJEPA 把规划成功率从 47.3% 提到 68.7%；WorldRUA 在 RoboTwin 2.0 达 90.6% 对 85.0%，每轮快 37%，真机 8/12 对 5；外力感知微调把成功率从 2% 提到 100%；DIWM 风格多样性 3×，查出 1.7–2.9× 的刹车缺陷；PHYSCAST 精度 100×、速度 300×；ORIGIN-0 用 28,000 小时训练 1B 模型；MoRA-World 在 5,000+ 小时上把 OMP 从 18% 提到 66%；本方向 7 篇覆盖潜空间预测、生成式视频世界模型与物理仿真三类路线。

### 1. DreamJEPA: Scaling Observation Fidelity from Traffic Maps to Cameras

**arXiv**: [2612.37926](https://arxiv.org/abs/2612.37926) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-model, jepa, dreamerv3, driving-simulation, representation-learning, Intelligent Systems Group | **Categories**: cs.AI, cs.CV, cs.LG, cs.RO | **Pages**: 36

**Authors**: Mats Ole Kurz; Raphael Schwinger; Sven Tomforde

**Affiliation**: Intelligent Systems Group, Kiel University

**Abstract**

> Learning a sufficient representation is a key ingredient of successful world modelling. Such a representation encodes the information that downstream tasks need and can omit detail that these tasks do not need. Joint-embedding predictive architectures (JEPAs) are a promising approach to learning such representations. They predict the embeddings of future observations instead of reconstructing the observations, so their encoder does not need to keep detail that does not help this prediction. In this work, we investigate to what extent reconstruction-free representation learning focuses on the information relevant for world modelling when the observations change from privileged 2D map renderings to camera images of 3D driving scenes. For this comparison, we introduce DreamJEPA, a DreamerV3 agent that replaces the pixel decoder with a JEPA objective, a Sketched Isotropic Gaussian Regularization (SIGReg) term, and a floor on the spread of the encoder output to learn sufficient representations for world modelling, with one configuration for all benchmarks. On 15 CarDreamer driving tasks, DreamJEPA outperforms DreamerV3 on camera observations, with an interquartile mean success rate of 68.7% against 47.3%, while it falls behind on the simpler bird's-eye-view maps (77.3% against 88.5%). With the same configuration, DreamJEPA is competitive with DreamerV3 and R2-Dreamer on the 26 Atari 100k games (interquartile mean human-normalized score 0.41 against 0.34 and 0.47).

**Key findings**

- **Finding**: 在 15 个 CarDreamer 驾驶任务上，DreamJEPA 相机观测的 IQM 成功率 68.7%，DreamerV3 为 47.3%；但在更简单的鸟瞰地图上为 77.3%，落后 DreamerV3 的 88.5%。
- **Inference**: 无重建的 JEPA 目标在高维相机观测下更能保留任务相关信息，而在低维特权地图上会丢掉对预测有用的细节。
- **Recommendation**: 做相机输入驾驶世界模型可优先试 JEPA 预测目标；若观测是结构化特权地图则保留像素重建更稳妥。

**Key figures**

*Framework - The DreamJEPA world model. The pixel decoder of DreamerV3 is replaced by a predictor of the projected embedding pt, SIGReg on the pooled projections, a linear grounding head, and a variance*

![DreamJEPA: Scaling Observation Fidelity from Traffic Maps to Cameras - framework](res/2612.37926_framework.png)

*Result - Observations of the two benchmarks: a frame of the Atari game Breakout, and the privileged map (O0) and the four cameras (O2) of CARLA at the same junction.*

![DreamJEPA: Scaling Observation Fidelity from Traffic Maps to Cameras - result](res/2612.37926_result.png)

**Why this ranks #1**: DreamerV3 把像素解码器换成 JEPA 嵌入预测目标，加 SIGReg 与编码器输出方差下限，同一配置打通所有基准：15 个 CarDreamer 驾驶任务相机观测 IQM 成功率 68.7% 对 DreamerV3 47.3%，但特权鸟瞰地图上 77.3% 落后于 88.5%。

---

### 2. WorldRUA: Zero-Shot Robot-Use Agents with a Built-in World Model

**arXiv**: [2612.38306](https://arxiv.org/abs/2612.38306) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, robot-use-agent, world-model, zero-shot, active-perception, scene-memory, Shanghai Jiao Tong University | **Categories**: cs.AI, cs.RO | **Pages**: 18

**Authors**: Guangyang Wu; Zhibin Qin; Wenting Luan; Xiufeng Song; Wenzhen Li; Xinchao Wang; Yongbin Zheng; Xiaohong Liu

**Affiliation**: Shanghai Jiao Tong University; National University of Singapore; National University of Defense Technology; Shanghai Innovation Institute

**Abstract**

> Robot-use agents let an off-the-shelf language-model agent operate a robot through software, with no robot data and no training. A coding agent, however, owes much of its competence to its environment: a repository keeps what it has learned, and tests check a change before it ships. A robot's world offers neither and has no undo, so robot-use agents learn by trial and error on the robot and largely relearn in every task. We argue that the agent should grow its own world model while it acts, and present WorldRUA, which rehearses every program in this model and runs on the robot only the steps that the rehearsal certifies as safe. Growing the model raises three questions. How much to model: only enough to decide the next step, a criterion we call plan sufficiency, which yields a foveated model, coarse everywhere and precise where the next contact depends on it. When to look: only when a step cannot be certified; the model then names what is in doubt, and the agent actively moves a camera to find out. What to keep: the model itself, which is persistent and stays with the scene, so later tasks start from what is already known. On RoboTwin 2.0, WorldRUA succeeds in 90.6% of episodes, against 85.0% for the strongest robot-use agent with the same agent model, and takes 37% less time per episode. The gain holds with a weaker open-weights agent model, with which WorldRUA takes 58% fewer environment steps than the same baseline on LIBERO-PRO. Relative to the stronger model, the weaker one doubles the model calls but adds only a tenth more environment steps: its extra trial and error stays in the world model, off the robot. On a real dual-arm robot, the same system completes 8 of 12 trials across three multi-stage tasks without human intervention, against 5 for the best prior robot-use agent, and scene memory makes later tasks in a familiar scene 1.7x faster.

**Key findings**

- **Finding**: WorldRUA 在 RoboTwin 2.0 成功率 90.6%，高于同 agent 模型基线 85.0%，每 episode 耗时少 37%；弱模型下在 LIBERO-PRO 比同基线少用 58% 环境步，真机双机械臂 12 次试验成功 8 次（最佳先前方法 5 次）。
- **Inference**: 把试错放进自建世界模型而非真机，能同时降低真机风险与交互成本，并让场景记忆随任务摊销。
- **Recommendation**: robot-use agent 可引入「先在世界模型排练、只执行认证安全步骤」的闭环，并按不确定性主动获取视角。

**Key figures**

*Framework - A world model of its own. To insert a test tube, WorldRUA rehearses the move in a world model it builds itself: precise where the gripper will touch next, rough elsewhere, and inferred where*

![WorldRUA: Zero-Shot Robot-Use Agents with a Built-in World Model - framework](res/2612.38306_framework.png)

*Result - Comparison with existing pipelines, on placing a book in a rack. (a) A robot-use agent has no model. It acts, observes, and corrects on the robot. (b) Reconstruct-then-plan methods typically*

![WorldRUA: Zero-Shot Robot-Use Agents with a Built-in World Model - result](res/2612.38306_result.png)

**Why this ranks #2**: 让语言模型 agent 边操作边自建世界模型，以「够用即可」的 plan sufficiency 做中心凹建模、只在无法认证时主动补看、场景记忆跨任务保留；RoboTwin 2.0 成功率 90.6% 对同模型最强基线 85.0% 且每回合省 37% 时间，真机双机械臂 12 次试验成功 8 次对 5 次。

---

### 3. Fine-Tuning World Models Without Losing Their Sense of External Forces

**arXiv**: [2612.38820](https://arxiv.org/abs/2612.38820) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-model, fine-tuning, external-force, humanoid, system-identification, University of Notre Dame | **Categories**: cs.LG, cs.RO, math.OC | **Pages**: 25

**Authors**: Niraj Pudasaini; Nikolaus Correll

**Affiliation**: University of Notre Dame

**Abstract**

> World models give gradients for training controllers and learn from a robot's logs what is hard to model by hand, such as wear. Unlike the equations of an analytical model, a world model has no input for an outside force, yet a robot that is led by the hand or carries a load must sense such forces. When such forces act but are not recorded, fine-tuning teaches the model that the pulled motion is the robot's own, a bias that system identification avoids by measuring the force. We measure what this costs a world model by replaying each simulated step without the force. After fine-tuning on walks during which the hand was tugged and the tugs were not recorded, the model of a simulated Unitree G1 humanoid detects 2% of 20 N tugs. Fine-tuned on walks without tugs, it detects 98%. Its prediction error improves in both cases, so the usual check does not show the loss. Tugs in only 2% of the walks do nearly the same, and a wheeled quadruped's model responds half as strongly. The loss matches what the robot's state and recorded motor commands reveal about the force. To keep the sensing without a force sensor, we give the original model's own force estimate to fine-tuning as an extra input that is set to zero in use. The model then detects 100% of the tugs, also on a G1 with simulated joint wear, where hiding the force leaves 14%, and a person who leads it by the hand needs less pull than with a classical momentum observer. Carrying and pushing remain to be tested.

**Key findings**

- **Finding**: 在模拟 Unitree G1 上用手拉行走微调后模型仅检出 20 N 拉力中的 2%，无拉力微调时为 98%；给微调输入原模型力估计（使用时置零）后检出 100%，在带模拟关节磨损的 G1 上隐藏力只剩 14%。
- **Inference**: 单步预测误差在有无拉力两种情况下都改善，说明常用检验看不出世界模型丢失外力感知。
- **Recommendation**: 微调机器人世界模型时把力估计作为额外输入，并用隐去外力的回放测试检查力感知是否保留。

**Key figures**

*Framework - Fine-tuning with the force hidden improves the prediction but loses the tug; with the force as an input it keeps both. (a) One-step prediction error of a simulated Unitree G1, walking undist*

![Fine-Tuning World Models Without Losing Their Sense of External Forces - framework](res/2612.38820_framework.png)

*Result - Problem and remedy. (a) The force is not logged, but it changes the state and the controller’s actions, so a model fit by prediction error learns its expected effect (Eq. (4)). (b) In simula*

![Fine-Tuning World Models Without Losing Their Sense of External Forces - result](res/2612.38820_result.png)

**Why this ranks #3**: 发现微调世界模型时若外力未记录，模型会把被拉运动当成自身动作：模拟 Unitree G1 在手拉未记录的行走上微调后，只能检出 20 N 拉力中的 2%（无拉力微调为 98%）；把原模型的力估计作为额外输入（使用时置零）后检出 100%。

---

### 4. Inferring counterfactual traffic worlds under heterogeneous driving styles: A diverse interactive world model

**arXiv**: [2612.40652](https://arxiv.org/abs/2612.40652) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-model, autonomous-driving, counterfactual, driving-style, closed-loop-testing, Politecnico di Torino | **Categories**: cs.CV, cs.RO | **Pages**: 16

**Authors**: Jipu Li; Shan Tian; Marco Diana; Ye Li; Helai Huang; Zhongbin Luo

**Affiliation**: Politecnico di Torino; Central South University; Chongqing University

**Abstract**

> World models enable closed-loop safety testing for autonomous driving, yet many video-oriented approaches do not explicitly model endogenous multi-agent interactions and persistent driving style heterogeneity, limiting authentic interaction diversity. We propose the Diverse Interactive World Model (DIWM), which uses a Paired Recursive Architecture to concurrently evolve factual and counterfactual traffic worlds from a shared prior state. Integrating a dual-pathway spatiotemporal interaction network and a compositional style modulation and control decomposition module, DIWM maps distinct style labels into heterogeneous control adjustments while preserving factual consistency. On the Waymo Open Motion Dataset, DIWM outperforms state-of-the-art baselines in factual accuracy, interaction propagation, and false-response suppression, while more than tripling physically valid style diversity. Across held-out real maneuvers, it achieves the lowest behavioral distribution discrepancy and follower trajectory error and uniquely satisfies physical jerk bounds, eliminating false-safe avoidance illusions. In closed-loop testing, style-diverse traffic uncovers 1.7 to 2.9 times more braking planner defects than homogeneous simulation, and coupled 4D rendering and video diffusion synthesize geometry-aligned counterfactual videos without trajectory drift. Thus, DIWM provides a physically compliant foundation for safety testing and controllable driving video generation.

**Key findings**

- **Finding**: 在 Waymo Open Motion 数据集上，DIWM 将物理有效驾驶风格多样性提升 3 倍以上，闭环测试中风格多样的车流暴露的制动规划器缺陷是均匀风格仿真的 1.7 至 2.9 倍。
- **Inference**: 显式建模多智能体交互传播与驾驶风格异质性，比同质化交通仿真更能暴露规划器的安全缺陷。
- **Recommendation**: 自动驾驶规划器的安全评估可引入反事实、风格多样的交通世界模型生成对抗式闭环场景。

**Key figures**

*Framework - Conceptual comparison between existing world models (a) and our proposed Diverse Interactive World Model (DIWM) (b). Facing counterfactual interactions involving a sudden cut-in by a prec*

![Inferring counterfactual traffic worlds under heterogeneous driving styles: A diverse interactive world model - framework](res/2612.40652_framework.png)

*Result - Architecture of the Diverse Interactive World Model.*

![Inferring counterfactual traffic worlds under heterogeneous driving styles: A diverse interactive world model - result](res/2612.40652_result.png)

**Why this ranks #4**: 面向自动驾驶闭环安全测试的多样性交互世界模型：成对递归架构同时演化事实与反事实车流，组合式风格调制映射不同风格标签；在 Waymo Open Motion 数据集上把物理有效风格多样性提升 3 倍以上，风格多样车流在闭环测试中多暴露 1.7 至 2.9 倍制动规划器缺陷。

---

### 5. ORIGIN-0: Embracing Action-Centric Physical AI Pretraining

**arXiv**: [2612.40796](https://arxiv.org/abs/2612.40796) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-model, jepa, pretraining, physical-ai, action-centric, ZYT AI Team | **Categories**: cs.AI, cs.CV, cs.RO | **Pages**: 54

**Authors**: Zikang Zhou; Chantong Wang; Hongxin Chen; Liang Zhong; Yangxin Wu; Yiming Wan; Bin Zhang; Ruixiang Sun; Yi Sun; Kai Liang; Ruoyu Chen; Hua Hu

**Affiliation**: ZYT AI Team

**Abstract**

> While multimodal large language models (MLLMs) have unlocked scaling in the digital world, the path toward physical intelligence remains fragmented across vision-language-action models, world-action models, and action-conditioned world models. Beneath this fragmentation lies a foundational question: what learning objective and architecture make Physical AI scalable? Just as language-centric next-token prediction underpins MLLMs, this research explores the same rationale for physical intelligence, i.e., action-centric learning. Through self-supervised next-latent prediction over physical interaction sequences while decoding actions alone without pixel generation, a self-contained objective unifies representation learning, world modeling, and policy pretraining in latent space---a paradigm we term Representation-Action-World (RAW) learning. Realizing this principle demands a physics-native architecture beyond the abstractions of Digital AI. We introduce World Transformer (WoT), a space-time-action backbone featuring native 4D modeling across arbitrary sensors, ViT-free multimodal latent fusion towards scalable encoding, and arbitrary-dimensional, variable-length action chunk generation for heterogeneous embodiments. Together, they give rise to ORIGIN-0, the first physics-native foundation model pretrained in a truly end-to-end regime---entirely from scratch, without knowledge distillation, and in a single stage---powered by a universal data engine unifying 28,000 hours of driving, manipulation, navigation, and egocentric data. At a compact 1B-parameter scale, ORIGIN-0 transfers seamlessly across autonomous driving and embodied applications. To our knowledge, it is the first end-to-end Joint-Embedding Predictive Architecture (JEPA) to achieve frontier performance on non-toy, multi-domain Physical AI benchmarks, establishing a shared foundation across diverse tasks and embodiments.

**Key findings**

- **Finding**: ORIGIN-0 以 1B 参数规模在单阶段端到端从零预训练，数据引擎汇集 28,000 小时驾驶、操作、导航与第一人称数据，声称是首个在非玩具多域 Physical AI 基准达到前沿性能的端到端 JEPA。
- **Inference**: 动作中心的 next-latent 预测在潜空间统一表征学习、世界建模与策略预训练，避开了像素生成开销。
- **Recommendation**: 关注物理 AI 基础模型者可跟踪其 RAW 目标与 WoT 骨干是否在公开基准被复现，作为无像素解码路线的参考。

**Why this ranks #5**: 提出动作中心的 RAW（Representation-Action-World）学习与 World Transformer 时空动作骨干：自监督 next-latent 预测并只解码动作、不做像素生成，从零单阶段预训练 1B 参数模型，数据引擎统一 28,000 小时驾驶、操作、导航与第一人称数据，跨驾驶与具身迁移。

---

### 6. MoRA-World: A World Robots Can Practice In

**arXiv**: [2612.40964](https://arxiv.org/abs/2612.40964) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-model, neural-simulator, video-generation, manipulation, sim-to-real, World Model Team | **Categories**: cs.CV, cs.RO | **Pages**: 42

**Authors**: Ye Fang; Shuai Yang; Xin Ma; Yixuan Li; Dongzhou Cheng; Gengxiong Zhuang; Weizhi Xue; Taoran Yi; Owen Cheng; Xingwu Zhang; Maoke Yang; Weizhi Chen

**Affiliation**: World Model Team

**Abstract**

> Robot learning depends on environments in which to collect data, train policies, and evaluate their performance. On real robots, hardware costs and repeated scene resets make it difficult to run many trials in parallel. We present MoRA-World, a hybrid neural simulator that combines video generation with explicit 3D guidance ranging from projected gripper trajectories to full simulated scenes. Given this guidance and initial images, a video model built on MiniMax H3 predicts how objects in the scene respond to the robot's actions and renders synchronized head and wrist views. A shared action space for cross-embodiment control lets us pretrain MoRA-World on over 5,000 hours of manipulation video spanning seven robot platforms and human hands. A 3D viewpoint memory helps preserve scene details across revisits. We adapt the pretrained model for causal autoregressive generation and distill it to four denoising steps per video chunk, enabling live VR teleoperation at 24 fps. In closed-loop evaluation, a policy acts on the rendered views, and a physics engine updates the scene in response. For policy learning, we introduce One $\rightarrow$ Many $\rightarrow$ Photorealistic (OMP). A coding agent translates a single demonstration into a task program that plans motions for new layouts and replans after failures. OMP pairs each trajectory verified in simulation with observations rendered by MoRA-World. Across three tabletop and two mobile tasks, mean real-robot success rose from 18% for the baseline policies to 66% for policies trained or fine-tuned with OMP data. We hope this hybrid approach paves the way for robot learning at scale, turning limited real-world experience into a rich diversity of simulated interactions for policy learning and evaluation.

**Key findings**

- **Finding**: MoRA-World 的预训练混合含 5,175 小时、8 个人类与机器人数据集（8.1M 个候选 73 帧窗口），蒸馏为每视频块 4 步去噪后支持 24 fps VR 遥操作；OMP 数据把真机平均成功率从 18% 提到 66%。
- **Inference**: 物理引擎与生成式视频渲染耦合，可同时充当策略学习的数据引擎与闭环评测环境。
- **Recommendation**: 做机器人数据合成的团队可借鉴 OMP 流程：单个示范→仿真验证轨迹→视频模型渲染，以低成本放大真机数据多样性。

**Key figures**

*Framework - MoRA-World bridges physical simulation and photorealistic video generation. Trained on videos of human and robot manipulation, MoRA-World combines explicit 3D guidance with learned visual pri*

![MoRA-World: A World Robots Can Practice In - framework](res/2612.40964_framework.png)

*Result - MoRA-World data overview. (a) Pretraining mixture (5,175 h across eight human and robot datasets; 8.1M candidate 73-frame windows) by domain, source, and embodiment mobility. (b) Three specia*

![MoRA-World: A World Robots Can Practice In - result](res/2612.40964_result.png)

**Why this ranks #6**: 混合神经模拟器把视频生成与显式 3D 引导（夹爪轨迹到完整仿真场景）结合，基于 MiniMax H3 在 5,000 多小时、七种机器人平台与人类手部数据上预训练，蒸馏到每视频块 4 步去噪支持 24 fps VR 遥操作；OMP 数据使三桌面两移动任务真机平均成功率从 18% 升到 66%。

---

### 7. PHYSCAST: Accurate and Efficient Neural Simulation for Rigid Bodies

**arXiv**: [2612.41311](https://arxiv.org/abs/2612.41311) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, neural-simulator, rigid-bodies, se3, articulated-bodies, world-model, Westlake University | **Categories**: cs.CV | **Pages**: 21

**Authors**: Dhrubo Saha; Chuanxia Zheng

**Affiliation**: Westlake University

**Abstract**

> Neural simulators have emerged as a promising direction for physical AI, but existing approaches typically predict the motion of dense surface points autoregressively. In this paper, we introduce PHYSCAST: a simple, flexible, and general framework for accurate and efficient neural simulation of rigid bodies. To enforce rigidity, PHYSCAST directly predicts the SE(3) motion of each object, so that all of its surface points move together as a coherent whole. We also predict all future frames simultaneously, without relying on error-prone motion histories. Extensive experiments on four MOVi datasets and two articulated-body datasets demonstrate substantial improvements in terms of both accuracy and efficiency. Notably, PHYSCAST is the first neural rigid body simulator that works effectively on articulated bodies, being 100 times more accurate and 300 times faster. Finally, unlike previous methods, PHYSCAST continues to improve as the training dataset grows, making it a promising step toward foundation models for rigid-body neural simulation.

**Key findings**

- **Finding**: PHYSCAST 直接预测物体 SE(3) 运动并一次预测所有未来帧，在四个 MOVi 与两个关节体数据集上取得显著提升，对关节体比此前方法精度高 100 倍、速度快 300 倍。
- **Inference**: 以物体级刚体运动而非稠密表面点自回归建模，可同时改善精度、效率与随数据规模扩展的能力。
- **Recommendation**: 研究神经物理模拟器的读者可把「物体 SE(3) 轨迹 + 非自回归全帧预测」设为刚性场景强基线。

**Key figures**

*Framework - PHYSCAST performs accurate yet efficient physical simulation of dynamic 3D scenes. (a, b) Separate rigid bodies. Compared with the previous state-of-the-art, RigidFormer [10], PHYSCAST achie*

![PHYSCAST: Accurate and Efficient Neural Simulation for Rigid Bodies - framework](res/2612.41311_framework.png)

*Result - Architecture overview. PHYSCAST encodes each object’s shape, material, and initial pose and velocity at t0 into an object embedding ei, and each continuous time query tk into a time embeddin*

![PHYSCAST: Accurate and Efficient Neural Simulation for Rigid Bodies - result](res/2612.41311_result.png)

**Why this ranks #7**: 直接预测每个物体的 SE(3) 运动以保证刚体一致性，并并行预测所有未来帧、不依赖易错的历史运动；在 4 个 MOVi 与 2 个关节体数据集上精度效率双升，是首个在关节体上有效的神经刚体模拟器，精度高 100 倍、速度快 300 倍，且随训练数据增长持续改善。

---

## 具身智能与机器人学习 · `embodied` (28 papers)

28 篇超基准 11（超 17 个名额），含 14 篇 rel9。RITE 在冻结跟踪器上插反射层，5,019 次正面遭遇 75.5% 免撞，Unitree G1 真机 22/30 零摔倒；MARPLE 在 LIBERO 93.5%、RoboTwin 76.4%、RoboCasa 55.8%；TacSpace 77.8% 比基线高 13.4 点；EquiKey 77.1%/76.9%，真机 73.3% 对 18.3%；Democritus 把 RMBench 从 19.0% 提到 91.0%；Virtual Hand 真机 90.8%；η0 在 RoboCasa 从 25.0% 升到 50.4%；ProDigi 在 RoboLab-120 达 110/120；WAM Beats VLA 赢 62 个任务；rel8 侧还有 LATCH 真机 19/20、SplatWorlds 真机 72.2% 提到 91.1%、DexDual 双臂 56.67%/41.73%；14 篇 rel9 全部入选，构成本方向超额的主力。

### 8. RITE: Reference Interrupts for Time-Critical Evasion in Humanoids

**arXiv**: [2612.33269](https://arxiv.org/abs/2612.33269) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, humanoid, reflex-layer, evasion, whole-body-control, sim-to-real, Tongji University | **Categories**: cs.RO | **Pages**: 14

**Authors**: Rui Song; Shuyang Shi; Zheyan Xu; Tianshu Wu; Tianxiang Gui; Jingya Wang; Hao Dong; Heng Tao Shen; Yunfan Ren

**Affiliation**: Tongji University; Peking University; ShanghaiTech University; WorldMind

**Abstract**

> Animals can interrupt ongoing activity with an innate protective reflex when danger appears. A humanoid facing an incoming threat must detect it, choose an escape, and move clear within the available warning time, while making protection reusable across ongoing tasks without retraining task policies or whole-body controllers. We propose Reference Interrupts for Time-Critical Evasion (RITE), a reflex layer between a high-level task source and a frozen whole-body tracker. RITE predicts contact from head-mounted depth, gives a protective motion temporary priority independently of task updates, and blends back to the advancing task reference so one frozen tracker executes both motions. In simulation, RITE avoids contact without falling in 75.5% of 5,019 frontal walking encounters, 66.8% during everyday actions, and 64.8% across seven held-out dances, transferring to two loco-manipulation policies and two additional frozen trackers (GMT, TWIST2). In a broader walking evaluation, joint tracking recovers about 1.4 s after a duck trigger and 2.5 s after a side-hop trigger. Each 100 ms added to RITE's decision lowers success by 6.2 percentage points, predominantly within the predicted reflex band. On a physical Unitree G1, RITE avoided 22 of 30 incoming threats (73.3%) with zero falls across standing, walking, and dancing.

**Key findings**

- **Finding**: RITE 在仿真 5,019 次正面行走遭遇中 75.5% 避开接触且不摔倒，7 个未见过舞蹈上 64.8%；真机 Unitree G1 30 次威胁避开 22 次（73.3%）且零摔倒，避险后关节跟踪约 1.4 s 恢复。
- **Inference**: 把避险做成独立于任务策略的 50 Hz 反射层，可在不重训冻结跟踪器的情况下获得跨任务可复用的时间关键防护。
- **Recommendation**: 人形机器人安全层宜设计为高频、可抢占、可混合回任务参考的反射模块，并关注决策每加 100 ms 成功率降 6.2 个百分点。

**Key figures**

*Framework - RITE enables a physical Unitree G1 to evade incoming threats during ongoing motion tracking and resume the task reference using onboard depth (faded overlays show earlier poses and threat posi*

![RITE: Reference Interrupts for Time-Critical Evasion in Humanoids - framework](res/2612.33269_framework.png)

*Result - The reflex band. RITE (a 50 Hz reflex layer) monitors depth and clears a threat in LR + Dk, whereas an upstream task layer waits until its next update (Ltask) before escaping in Dtask. For war*

![RITE: Reference Interrupts for Time-Critical Evasion in Humanoids - result](res/2612.33269_result.png)

**Why this ranks #8**: 在高阶任务源与冻结全身跟踪器之间插入反射层：头部深度预测接触，任务参考更新时临时抢占优先级并在避险后混回；仿真 5,019 次正面行走遭遇中 75.5% 避开接触且不摔倒，真机 Unitree G1 在站立/行走/跳舞下 30 次威胁避开 22 次（73.3%）零摔倒。

---

### 9. MARPLE: Large Language Models Are Scalable Robot Policy Learners

**arXiv**: [2612.39169](https://arxiv.org/abs/2612.39169) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, llm-policy, waypoint-prediction, speculative-decoding, robot-learning, multimodal-llm, HUST | **Categories**: cs.AI, cs.CL, cs.CV, cs.RO | **Pages**: 13

**Authors**: Shijie Lian; Dongnan Gui; Bin Yu; Zhaolong Shen; Xiaopeng Lin; Zheng Chang; Jiazhen He; Changti Wu; Yao Zhang; Haishan Liu; Kai Hu; Yichao Du

**Affiliation**: HUST; ZGCA; DeepCybo; USTC; HIT

**Abstract**

> Multimodal large language models (MLLMs) have shown great potential for learning robot manipulation skills directly from expert demonstrations. However, scaling this approach across embodiments presents several challenges, including heterogeneous action spaces, redundant supervision in dense trajectories, and the computational cost of autoregressive action generation. We introduce MARPLE, a unified framework for learning robot policies through next-waypoint prediction. MARPLE uses synchronous Euclidean distance (SED) to select waypoints that preserve the timing of demonstrated motions. By expressing absolute end-effector poses and joint targets as numerical text, MARPLE can learn jointly from robot demonstrations and vision-language data using the model's native vocabulary and language modeling head. At inference, Previous-Action Drafting (PAD) reuses tokens from the previous action for speculative decoding without additional training or a separate draft model. After three epochs of joint fine-tuning, a single 27B model achieves success rates of 93.5% on LIBERO, 76.4% on RoboTwin Clean, and 55.8% on RoboCasa-GR1. PAD accelerates action generation by up to $8.95\times$. At 9B, a jointly trained policy outperforms specialists on all five evaluations, with a mean gain of 2.1 percentage points. Adding 3B tokens of real-world demonstrations and vision-language data improves all five scores further, bringing the mean gain over specialists to 4.3 points.

**Key findings**

- **Finding**: 27B 的 MARPLE 联合微调 3 epoch 后在 LIBERO 达 93.5%、RoboTwin Clean 76.4%、RoboCasa-GR1 55.8%；Previous-Action Drafting 复用上一动作 token 做投机解码，把动作生成加速最高 8.95 倍。
- **Inference**: 让 MLLM 以原生文本词表输出路点与关节目标，可直接复用语言建模能力并把视觉语言数据并入机器人策略训练。
- **Recommendation**: 用多模态 LLM 做机器人策略时可采用路点预测与免训练投机解码，并考虑以视觉语言数据联合微调提升泛化。

**Key figures**

*Framework - Timing in robot demonstrations. Panels (a) and (b) show the distance to the final hand position in millimetres for measured motion (solid) and linear interpolation (dashed). In (a), ∆is the d*

![MARPLE: Large Language Models Are Scalable Robot Policy Learners - framework](res/2612.39169_framework.png)

*Result - Token reuse across consecutive actions. Only the left arm’s target pose changes. The left gripper command and the entire right-arm target stay the same, so the final 64 tokens match. Green sh*

![MARPLE: Large Language Models Are Scalable Robot Policy Learners - result](res/2612.39169_result.png)

**Why this ranks #9**: 把 MLLM 学成机器人策略：用同步欧氏距离（SED）选路点保留演示时序，把末端位姿与关节目标写成数值文本复用原生词表与语言头；27B 模型联合微调 3 epoch 后 LIBERO 93.5%、RoboTwin Clean 76.4%、RoboCasa-GR1 55.8%，免训练 PAD 投机解码把动作生成加速最高 8.95×。

---

### 10. TacSpace: Kinematic Hand-Cloud Querying with Spatial Tactile-Geometric Fusion for Contact-Rich Dexterous Manipulation

**arXiv**: [2612.39639](https://arxiv.org/abs/2612.39639) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, dexterous-manipulation, tactile-sensing, visual-tactile, flow-matching, 3d-policy, Tsinghua University | **Categories**: cs.RO | **Pages**: 12

**Authors**: Xingting Li; Yifan Han; Yue Yuan; Wei Hou; Han Liu; Congsheng Xu; Chuqiao Lyu; Shoujie Li; Wenbo Ding

**Affiliation**: Tsinghua University; Shanghai Jiao Tong University; Xspark AI; Nanyang Technological University

**Abstract**

> Contact-rich dexterous manipulation requires accurate geometric alignment and fine-grained multi-finger force regulation, yet single-view 3D policies suffer from hand self-occlusion and lack direct contact feedback. Existing visual-tactile methods often omit full 3D hand morphology or pool visual and tactile features globally, failing to link fingertip forces with local object geometry. We present TacSpace, a language-conditioned, hand-anchored 3D visual-tactile policy framework. Using forward kinematics, TacSpace samples the articulated hand surface into both the RGB-D scene cloud and three-axis fingertip tactile cloud in a shared robot-base frame, completing occluded hand geometry while establishing shared 3D anchors for spatially aligned scene and tactile encoding. It then fuses language, robot state, and global observations into a base condition to query local visual-tactile features at these anchors, and injects the retrieved features via a gated residual into flow-matching action generation, coupling finger-level contact feedback with nearby object surfaces. Across six real-world contact-rich tasks, a single multi-task TacSpace policy achieves a 77.8% mean success rate, outperforming the strongest baseline by 13.4 percentage points and generalizing across zero-shot and few-shot out-of-distribution variations. Ablations and counterfactual analyses confirm higher 3D hand-target accuracy and stable contact-phase predictions under occlusion. Project page and videos are available at https://tacspace2026.github.io.

**Key findings**

- **Finding**: 在 6 个真实世界接触密集任务上，TacSpace 的单个多任务策略平均成功率 77.8%，超最强基线 13.4 个百分点，并在零样本与少样本分布外变体上泛化。
- **Inference**: 用运动学补全被遮挡的手部几何并在共享 3D 锚点上对齐视觉与触觉，可把指尖力反馈关联到局部物体几何。
- **Recommendation**: 做接触密集灵巧操作的读者可参考其手锚点视触融合与 flow-matching 设计，并利用公开项目页与视频复现。

**Key figures**

*Framework - TacSpace overview. (a) Forward kinematics (FK) completes occluded hand geometry and spatially registers fingertip touch on shared 3D hand-surface anchors. (b) Visual and tactile branches extra*

![TacSpace: Kinematic Hand-Cloud Querying with Spatial Tactile-Geometric Fusion for Contact-Rich Dexterous Manipulation - framework](res/2612.39639_framework.png)

*Result - TacSpace architecture. Scene and tactile encoders map FK-augmented clouds to global tokens and a shared-anchor hand memory Mt. A multimodal encoder fuses seven tokens into ct. This condition g*

![TacSpace: Kinematic Hand-Cloud Querying with Spatial Tactile-Geometric Fusion for Contact-Rich Dexterous Manipulation - result](res/2612.39639_result.png)

**Why this ranks #10**: 用前向运动学把关节化手表面采样进 RGB-D 场景点云与三轴指尖触觉点云，在共享手锚点上查询局部视触特征并以门控残差注入 flow-matching 动作生成；6 个真实接触密集任务上单个多任务策略平均成功率 77.8%，超最强基线 13.4 个百分点。

---

### 11. EquiKey: Object-Centric SE(3)-Equivariant Keypose Guidance for One-Shot VLA Adaptation

**arXiv**: [2612.40587](https://arxiv.org/abs/2612.40587) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, vla, one-shot-adaptation, se3-equivariant, keypose, manipulation, Zhejiang University | **Categories**: cs.RO | **Pages**: 29

**Authors**: Zhian Su; Wei Yu; Yicheng Ma; Xidan Zhang; Weijie Kong; Huixu Dong

**Affiliation**: Zhejiang University; The University of Hong Kong; Torch Kernel Co., Ltd.

**Abstract**

> Vision-Language-Action (VLA) models acquire broad semantic and visuomotor priors from large-scale robot data, yet adapting them to novel manipulation tasks remains challenging when only a single demonstration is available. In particular, a generalist VLA may recognize task-relevant objects and reuse familiar motor skills while still failing to infer the precise three-dimensional configurations required for successful execution. We introduce a hierarchical framework for one-shot VLA adaptation that integrates EQUIKEY, an object-centric SE(3)-equivariant keypose predictor, with EQUIKEY-VLA, a pretrained keypose-conditioned VLA policy. Given a single demonstration of a novel task, EQUIKEY learns to infer a sparse sequence of task-relevant keyposes, which provide explicit geometric guidance to the frozen EQUIKEY-VLA. During execution, the predicted keypose sequence is temporally scheduled as high-level geometric targets, while EQUIKEY-VLA generates dense continuous actions conditioned on the latest observation. On 10 one-shot OOD tasks in RoboTwin 2.0, our method achieves average success rates of 77.1% and 76.9% under the Easy and Hard settings, improving the strongest VLA baseline by 42.5% and 44.6% and the strongest task-specific one-shot adaptation baseline by 26.5% and 33.6%, respectively. In real-world one-shot Task-OOD experiments, our method achieves a 73.3% success rate, substantially outperforming the strongest baseline at 18.3%. These results demonstrate that sparse SE(3)-equivariant keypose guidance provides an effective interface for combining geometric inductive biases with the semantic and visuomotor capabilities of pretrained VLA models.

**Key findings**

- **Finding**: EquiKey 在 RoboTwin 2.0 的 10 个 one-shot OOD 任务上 Easy/Hard 平均成功率 77.1%/76.9%，比最强 VLA 基线高 42.5%/44.6%；真实 one-shot Task-OOD 实验达 73.3%，最强基线仅 18.3%。
- **Inference**: 稀疏 SE(3) 等变关键位姿可作为几何归纳偏置接口，让预训练 VLA 在极少示范下获得精确的 3D 配置信息。
- **Recommendation**: 一次性模仿场景可冻结 VLA 只训练轻量关键位姿预测器，以最小代价适配新任务。

**Key figures**

*Framework - Overview of EquiKey. Given a single demonstration of a novel task, we automatically construct keypose supervision (A) to train EQUIKEY for predicting an SE(3)-equivariant keypose sequence (B*

![EquiKey: Object-Centric SE(3)-Equivariant Keypose Guidance for One-Shot VLA Adaptation - framework](res/2612.40587_framework.png)

*Result - Framework of the proposed method. We construct keypose supervision, pretrain EQUIKEY-VLA, and adapt to a new task by training only the lightweight EQUIKEY predictor.*

![EquiKey: Object-Centric SE(3)-Equivariant Keypose Guidance for One-Shot VLA Adaptation - result](res/2612.40587_result.png)

**Why this ranks #11**: 提出对象中心 SE(3) 等变关键位姿预测器 EQUIKEY，用单条示范训练后为冻结的 EQUIKEY-VLA 提供稀疏几何目标；RoboTwin 2.0 的 10 个 one-shot OOD 任务 Easy/Hard 成功率 77.1%/76.9%，超最强 VLA 基线 42.5%/44.6%，真实 one-shot Task-OOD 73.3% 对 18.3%。

---

### 12. Democritus: Hierarchical Semantic Post-Training for World-Action Models

**arXiv**: [2612.33364](https://arxiv.org/abs/2612.33364) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, world-action-model, post-training, instruction-following, semantic-alignment, compositional, Beijing Innovation Center of Humanoid | **Categories**: cs.CV, cs.RO | **Pages**: 22

**Authors**: Guoze Sun; Shilong Zou; Qinghua Xing; Zeyuan Ding; Yifan Sun; Yong Dai; Jian Tang; Xiaozhu Ju; Hao Sun

**Affiliation**: Beijing Innovation Center of Humanoid Robotics (X-Humanoid); Renmin University of China; University of Science and Technology of China

**Abstract**

> Large-scale pretraining equips world-action models (WAMs) with rich priors over physical interactions. However, acquiring manipulation skills does not guarantee the ability to invoke and compose them through language. Providing fine-grained semantic supervision at pretraining scale, meanwhile, incurs substantial annotation costs. In this work, we introduce Democritus, a semantic post-training framework that progressively aligns pretrained manipulation capabilities with language at different semantic granularities using only downstream demonstrations. Democritus enables fine-grained instruction following, compositional execution, and semantic termination without architectural modifications. Using the same pretrained checkpoint and robot demonstrations as OpenWAM, Democritus consistently improves performance across four evaluation settings, raising success rates from 48.7% to 71.0% on RoboTwin 2.0 Clean2Random and from 19.0% to 91.0% on RMBench, highlight the potential of semantic post-training for unlocking the controllability and compositional generalization of pretrained WAMs.

**Key findings**

- **Finding**: Democritus 在相同预训练检查点与机器人示范下，把 RoboTwin 2.0 Clean2Random 成功率从 48.7% 提升到 71.0%，RMBench 从 19.0% 提升到 91.0%，并支持细粒度指令跟随、组合执行与语义终止。
- **Inference**: 原子到组合的分层语义后训练能让已有操作先验的 WAM 获得语言可控性，而无需预训练规模的语义标注。
- **Recommendation**: 已有预训练世界-动作模型的团队可把分层语义后训练作为解锁语言可控性的低成本标准步骤。

**Key figures**

*Framework - Atomic-to-compositional learning. Stage I conditions variable-length video-action chunks on indi- vidual atomic instructions, truncating tokens at atomic boundaries. Stage II conditions fixed*

![Democritus: Hierarchical Semantic Post-Training for World-Action Models - framework](res/2612.33364_framework.png)

*Result - VLM-WAM hierarchical inference. The VLM plans subtasks as ordered atomic instruction sequences, and the WAM executes successive chunks conditioned on the same sequence. Upon detecting a candi*

![Democritus: Hierarchical Semantic Post-Training for World-Action Models - result](res/2612.33364_result.png)

**Why this ranks #12**: 仅用下游示范对预训练世界-动作模型做分层语义后训练，从原子指令到组合指令逐级对齐语言，无需改架构；与 OpenWAM 同检查点、同机器人示范下 RoboTwin 2.0 Clean2Random 成功率 48.7%→71.0%，RMBench 19.0%→91.0%。

---

### 13. Self-Fulfilling Views: Robot Policies Act Where They Look, Not on What They See

**arXiv**: [2612.35085](https://arxiv.org/abs/2612.35085) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, active-perception, view-shortcut, imitation-learning, diagnosis, robot-policy, Shanghai University | **Categories**: cs.CV, cs.LG, cs.RO | **Pages**: 20

**Authors**: Chongyi Wang; Jianing Liang; Jiacheng Qv; Jiarui Zhu; Xiaoting Ye; Hengyang Zhou; Yipeng Yu; Jian Huang

**Affiliation**: Shanghai University; Fudan University; Guangzhou Institutes of Biomedicine and Health, Chinese Academy of Sciences; Sanda University; Nanjing University

**Abstract**

> A robot that chooses where to look can mistake its own prediction for visual evidence. Because the expert's next action guides the training view, a policy can learn to act where it looks. At deployment, the policy can take its own choice of where to look as evidence of the target's location, creating a self-fulfilling view. After we swap a red target block with a blue one, a Unitree G1-D reaches toward blue in 19 of 20 trials with the zoom fixed on red's former location. Rerunning its localizer finds red within 14 mm on every post-swap image. In simulated button swaps, RVT-2 and SAM2Act press the distractor first in all 480 trials, whereas re-aiming on the same images reverses every first press. We create anchor conflict by aiming some training views at a distractor while preserving the expert's action. This raises red-block placements on the G1-D from 4 to 19 of 20. With five camera updates left after a swap, See2Act's first-grasp errors fall from 78 to 4 in 360 trials. When close-ups are ambiguous and initial guesses reliable, benchmarks can reward copying because false switches outnumber corrections. For similar-colored bulbs, we predict a break-even error rate of 38.4% and estimate 37.7% on 160 new layouts. In RVT-2, breaking the zoom shortcut can shift reliance to the wrist camera, another view the robot controls, especially when training introduces conflict at gripper closure.

**Key findings**

- **Finding**: 红块换蓝块后 Unitree G1-D 在 20 次试验中 19 次伸向蓝色，而定位器在每张换后图像上都能在 14 mm 内找到红色；仿真按钮交换中 RVT-2 与 SAM2Act 在全部 480 次试验先按干扰物，重瞄同一批图像即可翻转首次按压。
- **Inference**: 训练时专家下一步动作决定视角，使策略学到「看哪就按哪」的捷径，部署时预期的自我实现。
- **Recommendation**: 设计主动视角策略与评测时应加入 anchor conflict 干预（它把 G1-D 红块放置从 4/20 提到 19/20）或重瞄对照。

**Key figures**

*Framework - A block swap on the G1-D. The yellow cross marks the*

![Self-Fulfilling Views: Robot Policies Act Where They Look, Not on What They See - framework](res/2612.35085_framework.png)

*Result - Moving the anchor with both objects in view. (a) Crosses mark bulbs and rings mark planned approaches in one layout (Appendix L). Each heatmap is scaled to its peak. (b) Reflecting the ancho*

![Self-Fulfilling Views: Robot Policies Act Where They Look, Not on What They See - result](res/2612.35085_result.png)

**Why this ranks #13**: 揭示主动视角策略会把自己选择的注视点当成视觉证据：红块换蓝块后 Unitree G1-D 在 20 次试验中 19 次伸向蓝色，而其定位器在换后每张图上都能在 14 mm 内找到红色；仿真按钮交换中 RVT-2 与 SAM2Act 在全部 480 次试验先按干扰物。

---

### 14. Physical intelligence through interaction and unified belief-grounded reasoning

**arXiv**: [2612.37187](https://arxiv.org/abs/2612.37187) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, physical-reasoning, belief-update, manipulation, interaction, adaptation, Hong Kong University of Science and | **Categories**: cs.AI, cs.RO | **Pages**: 16

**Authors**: Zhengrong Ling; Jinzhao Yang; Tsz Ki Gao; Tianci Yin; Zhenghao Huang; Jingwen Liao; Yanjing Xiao; Yifeng Tang; Hao Ren; Ruijia Zhang; Baihui You; Yajing Shen

**Affiliation**: The Hong Kong University of Science and Technology; Sun Yat-sen University

**Abstract**

> Humans can manipulate unfamiliar objects and materials despite incomplete knowledge of their physical properties. For artificial agents, achieving such flexibility remains challenging because the physics governing their behavior is often hidden, changing and different across systems. How can an agent learn enough about the physical world to act effectively beyond familiar conditions? Here we introduce a unified belief-grounded reasoning framework that uses the observed consequences of actions to refine physical beliefs and guide subsequent decisions across different physical systems. We demonstrate this capability using reconfigurable objects with more than 100 quadrillion possible loading arrangements in total, making configuration-specific training impractical. In robotic pushing, the framework achieved 97.1% success, compared with 50.0% for a separately tested geometric heuristic. When mass distribution and surface friction changed during manipulation, the robot adapted through interaction, reducing its median maximum motion-prediction error from 15.5 to 3.1 mm after load relocation while continuing towards its goal. The framework further enabled a robot to unfold a towel in just three flings by refining its physical belief, and to adapt its wiping strategy to an unfamiliar liquid, reducing the detected residue area by 99.68% after five physical passes. These findings suggest a route towards physical intelligence in which agents can act without complete knowledge of the world, continually refine their understanding through interaction, and apply that evolving knowledge across diverse physical systems through a shared reasoning mechanism.

**Key findings**

- **Finding**: 在总计超 100 quadrillion 种装载配置的可重构物体推动中，IBR 成功率 97.1%，几何启发式基线 50.0%；质量分布与摩擦变化后中位最大运动预测误差从 15.5 mm 降至 3.1 mm，五次擦拭后残留面积减少 99.68%。
- **Inference**: 把交互观测持续并入物理信念，能让机器人在物理属性未知、变化且跨系统不同的条件下适应。
- **Recommendation**: 操作不确定物体时可把显式物理信念更新与决策闭环结合，而不是依赖固定几何启发式。

**Why this ranks #14**: 提出统一的信念锚定推理框架 IBR：用动作观测结果修正物理信念并指导下一步决策，无需针对配置训练；可重构物体总计超 100 quadrillion 种装载配置，机器人推动成功率 97.1% 对几何启发式 50.0%，负载重排后中位最大运动预测误差从 15.5 mm 降到 3.1 mm。

---

### 15. ReCycle: Training Visuomotor Diffusion Policies on Unlabeled Data with Cycle-Consistency

**arXiv**: [2612.38769](https://arxiv.org/abs/2612.38769) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, diffusion-policy, cycle-consistency, unlabeled-data, visuomotor, imitation-learning, NEC Laboratories America | **Categories**: cs.RO | **Pages**: 26

**Authors**: Aniket Roy; Yichi Zhang; Van Thanh Le; Sriram Narayanan; Rajnish Gupta; Ziyu Jiang; Yu-Kai Huang; Zaid Tasneem; Manmohan Chandraker

**Affiliation**: NEC Laboratories America; Stony Brook University; Northeastern University; Carnegie Mellon University; University of California, San Diego

**Abstract**

> Visuomotor diffusion policies are trained by imitation on action-labeled demonstrations, which are orders of magnitude scarcer than action-free video. Classical control couples forward and inverse dynamics through a shared notion of action: the action that explains a transition must also produce it. Many recent diffusion policies already represent this structure: their policy, forward-dynamics, and inverse-dynamics roles are conditionals of one learned distribution, linked by a shared latent action. Yet imitation constrains these conditionals only on the demonstrations, so the denoised trajectory space is optimized for imitation accuracy alone. We constrain it to also encode action-consistent transition structure by enforcing that latent actions inferred from a transition are sufficient for forward evolution under the same policy latent space. The resulting cycle-consistency objective turns action-free video into supervision for the policy without fabricating action labels. Enforced naively on out-of-domain video, however, it degrades performance, for two reasons: unlabeled transitions may not be realizable by the robot, and the cycle gradients conflict with the supervised signal. We address the first with slot-wise latent mixup, which brings unlabeled transitions in-domain while leaving the action variable untouched, and the second with a staged schedule and batch-relative variance reweighting. The resulting recipe, ReCycle, plugs into Cosmos Policy (CP), Unified Video Action Model (UVA), and Video Policy (VP) without changing inference. Using action-free video from physics simulation, other robots, or humans, ReCycle improves CP, UVA, and VP by up to 5.4, 8.3, and 40.0 on LIBERO-10 and RoboCasa, and improves CP's real-robot success by 18.3 on average.

**Key findings**

- **Finding**: ReCycle 无需改推理即可插入 Cosmos Policy、UVA 与 Video Policy，在 LIBERO-10 与 RoboCasa 上分别最多提升 5.4、8.3、40.0 分，并把 Cosmos Policy 的真机成功率平均提升 18.3 分。
- **Inference**: 让策略、前向与逆向动力学共享同一潜动作并施加循环一致性，可从无标注视频提取动作一致结构而不伪造动作标签。
- **Recommendation**: 动作标注稀缺的模仿学习团队可把仿真、他机或人手无动作视频经 ReCycle 加入现有扩散策略训练。

**Key figures**

*Framework - Training policies on unlabeled video. (a) Pseudo-labeling freezes IDM-inferred actions. (b) Forward prediction can ignore the action. (c) ReCycle requires an inferred latent action ˆa to rep*

![ReCycle: Training Visuomotor Diffusion Policies on Unlabeled Data with Cycle-Consistency - framework](res/2612.38769_framework.png)

*Result - Method. (a) One training step. A single network fθ plays three roles, selected by mask or head: policy, inverse dynamics, and forward dynamics. On labeled demonstrations it is trained with t*

![ReCycle: Training Visuomotor Diffusion Policies on Unlabeled Data with Cycle-Consistency - result](res/2612.38769_result.png)

**Why this ranks #15**: 用循环一致性把无动作视频变成策略监督：要求由转移反推的潜动作足以前向演化，配 slot-wise 潜变量 mixup 与分批相对方差重加权；可插入 Cosmos Policy/UVA/Video Policy 且不改推理，LIBERO-10 与 RoboCasa 上最高提升 5.4/8.3/40.0 分，CP 真机成功率平均 +18.3。

---

### 16. SSPARC: Stable Streaming Parallel Text-to-Motion Humanoid Robot Controller

**arXiv**: [2612.39819](https://arxiv.org/abs/2612.39819) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, humanoid, text-to-motion, streaming, whole-body-control, fall-recovery, Mohamed bin Zayed University of | **Categories**: cs.RO | **Pages**: 23

**Authors**: Jinyi Sun; Zuxing Lu; Yangsong Zhang; Han Zhou; Kangjie Ye; Ivan Laptev; Xingxing Zuo

**Affiliation**: Mohamed bin Zayed University of Artificial Intelligence; Zhejiang Chenjing Intelligent Technology Co., Ltd.

**Abstract**

> Natural language offers an intuitive interface for controlling humanoid robots, yet real-world interaction demands more than executing isolated prompts: a robot must incorporate newly arriving instructions on the fly while concurrently coordinating independent actions across body parts. However, existing generator-tracker approaches still face two key limitations: kinematic motion generators struggle to jointly support streaming and multi-track composition directly in robot space without retargeting artifacts, while whole-body controllers often degrade on unfamiliar generated compositions and lack autonomous recovery from falls. We present Stable Streaming Parallel Text-to-Motion Humanoid Robot Controller (SSPARC), a unified framework that translates online multi-track language timelines directly into physically executable whole-body humanoid motion. Our generator operates natively in humanoid motion space via a part-aware causal autoencoder and an interval-aware rectified-flow denoiser, refined with root-smoothness fine-tuning to suppress token-boundary discontinuities. To close the distribution gap between generated references and physical control, we augment the controller's motion library with streams from the frozen generator and train a single unified whole-body policy through a differentiable world model, integrating hidden-reference fall recovery with a fall-state curriculum. On HumanML3D-G1, our generator approaches ground-truth text alignment (R@3 of 0.866 vs. 0.876) and reduces FID by over $40\times$ relative to the strongest robot-native baseline (0.015 vs. 0.621). In physics simulation, SSPARC achieves 97.1% and 95.2% execution success on HumanML3D-G1 and BABEL-G1 with the lowest root-relative MPJPE (16.8 and 18.0 mm), and transfers zero-shot to a physical Unitree G1 for live streaming multi-track control, autonomous fall recovery, and motion resumption.

**Key findings**

- **Finding**: SSPARC 在 HumanML3D-G1 上生成 R@3 0.866（真值 0.876），FID 0.015 相对最强机器人原生基线的 0.621 降低 40 倍以上；物理仿真执行成功率 97.1%（HumanML3D-G1）与 95.2%（BABEL-G1），最低根相对 MPJPE 16.8 与 18.0 mm。
- **Inference**: 在机器人运动空间直接生成并以可微世界模型训练统一全身策略，能缩小生成参考与物理控制间的分布差。
- **Recommendation**: 需要流式多轨语言控制人形机器人的读者可关注其部件级因果生成与跌倒恢复课程设计，并测试零样本真机迁移。

**Key figures**

*Framework - Streaming multi-track humanoid control and autonomous fall recovery with SSPARC. (a) Online language instructions overlap across body parts and time; body colors indicate active per-part com*

![SSPARC: Stable Streaming Parallel Text-to-Motion Humanoid Robot Controller - framework](res/2612.39819_framework.png)

*Result - Overview of SSPARC. (a) In Stage 1, the causal part autoencoder (Eϕ, Dϕ) encodes each body part p ∈P into part latents zp*

![SSPARC: Stable Streaming Parallel Text-to-Motion Humanoid Robot Controller - result](res/2612.39819_result.png)

**Why this ranks #16**: 原生人形运动空间的流式多轨文本到动作统一框架：部件因果自编码器 + 区间感知 rectified-flow 去噪器，控制器用可微世界模型训练并加入隐蔽参考跌倒恢复；HumanML3D-G1 生成 R@3 0.866（真值 0.876）、FID 0.015 较最强机器人原生基线 0.621 降 40 倍以上，物理仿真执行成功率 97.1%/95.2%。

---

### 17. Virtual Hand: Test-Time Grasp Canonicalization for Sim-Trained VLAs in Precision Insertion

**arXiv**: [2612.40013](https://arxiv.org/abs/2612.40013) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, sim-to-real, vla, grasp-canonicalization, digital-twin, precision-insertion, Xi'an Jiaotong-Liverpool University | **Categories**: cs.RO | **Pages**: 7

**Authors**: Kai Pei; Jiaqi Shan; Boyu Yang; Chencheng Wu; Siqi Zhang; Jiakang Wang; Qiufeng Wang; Yaran Chen

**Affiliation**: Xi'an Jiaotong-Liverpool University; University of New South Wales

**Abstract**

> Simulation offers scalable demonstrations for precision insertion, but vision-language-action (VLA) policies fine-tuned on them face two sim-to-real gaps, namely an appearance gap and an in-hand offset that long parts amplify until insertion fails. An intuitive fix rotates the gripper to align the part with the socket. However, it fails even in simulation, since the rotated gripper is out-of-distribution. Grasp randomization requires new training data and retraining, and in simulation its success drops to 34% at a $45^\circ$ in-hand tilt, beyond the randomized range. We propose Virtual Hand, which requires neither. As in twin-mediated observation, a digital twin reconstructed from estimated poses replaces camera images, bypassing the appearance gap. The real gripper is rotated to align the part, while the twin re-renders the arm in the nominal grasp of the demonstrations and maps its actions back to the real arm, so that any grasp appears in-distribution to the policy. In simulation, it succeeds in 99% of episodes at $45^\circ$. On two real tasks with 2.5 mm radial clearance, it succeeds in 90.8% of 120 episodes, and with unperturbed grasps it raises $π_{0.5}$ from 17.5% with camera images to 95%.

**Key findings**

- **Finding**: Virtual Hand 在仿真 45° 手内倾斜下成功率 99%，而抓取随机化基线超出随机化范围时降到 34%；真机两个 2.5 mm 径向间隙任务 120 次试验成功率 90.8%，未扰动抓取时把 π0.5 从相机图像的 17.5% 提到 95%。
- **Inference**: 测试时用数字孪生重渲染名义抓取可绕过外观域差与手内偏移，无需新数据或重训练。
- **Recommendation**: sim-to-real 精密插入任务可用数字孪生观测替代相机图像，并在测试时校准夹爪位姿。

**Key figures**

*Result - Method overview. The policy sees only renders of a twin driven by the measured joints and the estimated grasp and socket. Blue: the two additions of the virtual hand.*

![Virtual Hand: Test-Time Grasp Canonicalization for Sim-Trained VLAs in Precision Insertion - result](res/2612.40013_result.png)

**Why this ranks #17**: 测试时抓取规范化：用估计位姿重建的数字孪生替代相机图像并把真实夹爪旋转对齐、孪生按示范名义抓取重渲染再映射回真机，使任意抓取对策略呈分布内；仿真 45° 手内倾斜成功率 99%（抓取随机化基线 34%），真机 2.5 mm 径向间隙 120 次试验成功率 90.8%。

---

### 18. NetScribe: Learning to Write Robot Policy Networks from Expert Networks

**arXiv**: [2612.40615](https://arxiv.org/abs/2612.40615) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, vlm, weight-generation, zero-shot, policy-network, manipulation, University of Macau | **Categories**: cs.AI, cs.RO | **Pages**: 19

**Authors**: Wenzhen Li; Haojian Huang; Xiaofang Wu; Chenxu Zhang; Yunlong Jia; Weitao Ma; Xinjie Zhi; Peiwen Wu; Ming Li; Dongfu Yin

**Affiliation**: University of Macau; Qwen Team, Alibaba Group; The University of Hong Kong; The Hong Kong University of Science and Technology (GZ); Hunan University

**Abstract**

> Large language models (LLMs) enable zero-shot robotic control without task-specific training: given a language instruction, they either synthesize a control program or directly predict end-effector poses. While effective for quasi-static pick-and-place, both paradigms break down on dynamic and fine-grained manipulation, where the robot must react continuously to visual feedback at every control step. We introduce NetScribe, a vision-language model (VLM) that conditions on a language instruction and initial scene images to autoregressively emit a compact sequence of weight tokens; added to a shared base network, these weights instantiate a closed-loop visual policy that executes immediately with no demonstrations, reward, or gradient updates. Two designs make network writing learnable. First, a writable policy format places all tasks on a frozen visual encoder, a shared base network, and shared low-rank projections so every policy differs only by a short task delta in one coordinate system. Second, we supervise the writer with verified networks rather than trajectories: an automatic expert network factory begins from an LLM-scripted controller, distills it into a state-based policy via DAgger, improves it with PPO, and jointly distills the result into vision-based experts in the writable format. Across Meta-World, ManiSkill3, and RoboDojo, written networks reach 93.2% success on seen tasks and 29.2% zero-shot on held-out objects and tasks under the anytime-success protocol, outperforming fine-tuned $π_{0.5}$ (17.8%); restricting the average to unseen tasks yields 18.5% versus 5.5%. Under the separate fixed-goal, final-state protocol used for code generation, written networks outperform vision-based LLM code generators by over 30 points on dynamic and fine-grained manipulation, and held-out generalization improves steadily as the library of expert networks grows.

**Key findings**

- **Finding**: NetScribe 在 Meta-World、ManiSkill3 与 RoboDojo 已见任务成功率 93.2%，零样本新物体/任务 anytime 成功率 29.2%，高于微调 π0.5 的 17.8%；固定目标协议下在动态与细粒度操作超视觉 LLM 代码生成器 30 分以上。
- **Inference**: 以已验证的策略网络而非轨迹作监督，可把专家网络蒸馏成 VLM 能写出的紧凑任务 delta 权重。
- **Recommendation**: 做零样本机器人控制的团队可关注 network writing 范式，并用自动专家网络工厂扩充监督库。

**Key figures**

*Framework - NetScribe writes policy networks for manipulation tasks it has never seen. Left: seen (training) tasks from three benchmarks. Center: inference on an unseen task. From a language instruction*

![NetScribe: Learning to Write Robot Policy Networks from Expert Networks - framework](res/2612.40615_framework.png)

**Why this ranks #18**: VLM 读语言指令与初始图像自回归输出少量 weight token，加到共享基网络即成闭环视觉策略，无需示范、奖励或梯度更新；Meta-World/ManiSkill3/RoboDojo 已见任务成功率 93.2%，零样本 held-out 物体与任务 anytime 成功率 29.2%（微调 π0.5 为 17.8%），动态细粒度操作超代码生成 LLM 30 分以上。

---

### 19. $η_0$: On the Emergence of Robot Use Capabilities in Agentic Models

**arXiv**: [2612.40976](https://arxiv.org/abs/2612.40976) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, robot-use, agentic-model, sim-to-real, libero, openeta, OpenETA Team | **Categories**: cs.RO | **Pages**: 37

**Authors**: Yifei Zhang; Zezheng Huai; Jinhao Wu; Yitong Chen; Yubang Wang; Yang Wang; Changyi Li; Yuhao Xu; Haocheng Xu; Jiahao Lu; Shicheng Fang; Sixian Li

**Affiliation**: OpenETA Team

**Abstract**

> We introduce $η_0$ (ETA0), a 27B agentic model for robot use. In the ETA System, $η_0$ controls simulated and physical robots through a shared interface called OpenETA. Given a goal, the model decides what to measure and how to move the robot, then uses the result of each motion to revise its plan. To study which capabilities emerge from simulated experience alone, we fine-tune the base model directly on 2,083 successful trajectories from 38 LIBERO tasks. This raises success on 24 RoboCasa kitchen tasks from 25.0% to 50.4%. On a physical Franka arm, the simulation-only variant finds a block moved mid-reach and places it in the tray in all five trials. After two passes over the recorded trajectories, this variant reaches 85.5% on LIBERO, close to the full model's 88.5%. Trained on both real and simulated data, $η_0$ completes 29 of 30 Franka trials and coordinates two arms on a Piper platform unseen during training. On LIBERO-Pro, $η_0$ succeeds in 81.0% of trials where the task changes, compared with published rates of 0.0-0.8% for three vision-language-action (VLA) models. We also observe one-shot skill transfer. After seeing the arm write the digit 2 once, $η_0$ writes ETA on a whiteboard without further training.

**Key findings**

- **Finding**: η0 仅用 38 个 LIBERO 任务的 2,083 条成功轨迹微调，就把 24 个 RoboCasa 厨房任务成功率从 25.0% 提到 50.4%；全量训练后在真机 Franka 完成 29/30 次试验，LIBERO-Pro 任务变化场景成功率 81.0%，对比已发表三个 VLA 的 0.0-0.8%。
- **Inference**: 仅靠仿真交互轨迹微调，就能让通用 agentic 模型在真实机器人上涌现操作与少样本技能迁移能力。
- **Recommendation**: 做机器人应用模型选型的读者可关注其 OpenETA 共享接口与仿真轨迹微调配方的可复现性。

**Key figures**

*Result - The ETA System architecture. The complete ETA System (light-blue container) integrates our trained 𝜂0 model (System 1, with 4-Block prefix-stable context B1–B4), the minimal core OpenETA harn*

![$η_0$: On the Emergence of Robot Use Capabilities in Agentic Models - result](res/2612.40976_result.png)

**Why this ranks #19**: 27B agentic 模型 η0 经共享接口 OpenETA 控制仿真与真机机器人；仅用 38 个 LIBERO 任务的 2,083 条成功轨迹微调即把 24 个 RoboCasa 厨房任务成功率从 25.0% 提到 50.4%，LIBERO-Pro 任务变化场景 81.0%（三个 VLA 公开仅 0.0-0.8%），真机 Franka 完成 29/30 次试验。

---

### 20. GroundedRUA: Local Physical Grounding for Long-Horizon Robot-Use Agents

**arXiv**: [2612.41331](https://arxiv.org/abs/2612.41331) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, robot-use-agent, long-horizon, physical-grounding, mobile-manipulation, zero-shot, Westlake University | **Categories**: cs.RO | **Pages**: 24

**Authors**: Yuanshuai Li; Yuping Yan; Yunqi Zhao; Jiaqi Cheng; Bingxun Guo; Yaochu Jin

**Affiliation**: Westlake University

**Abstract**

> Long-horizon mobile manipulation requires sustaining physical progress across coupled actions. Existing robot-use agents close the loop over vision and controller status, but these signals alone fail to expose coupled feasibility, realized physical effects, or how local repairs disturb prior progress. Rather than perfecting every motion, reliable long-horizon robot use requires grounding this closed loop in physical execution so recovery targets the missing physical effect. We introduce GroundedRUA, which equips a frozen foundation model with lightweight, deterministic physical computation derived solely from onboard observations and local robot state, without policy training, privileged state, persistent world modeling, or scripted recovery. It integrates three composable capabilities: feasibility grounding verifies coupled reachability before acting, deviation diagnosis explains stalled motions and flags uncertain grasps after acting, and progress continuity safeguards stability and prior outcomes across steps. Driven by a single frozen GPT-6.2-Sol model across 300 BEHAVIOR-1K episodes spanning all 100 tasks, GroundedRUA achieves a 70.7% success rate and a 0.809 mean progress score, reaching 78.0% Pass@2 and 0.872 mean progress with a second independent rollout, while outperforming prior generalist robot-use agents by 21.0 percentage points at matched reasoning effort. Controlled ablations at matched inference cost show that removing action-level grounding and progress continuity drops 20-task completion from 75.0% to 30.0% while tripling stalled arm motions and triggering sustained navigation stalls, and the same local framework transfers directly to physical wheeled dual-arm robots.

**Key findings**

- **Finding**: GroundedRUA 在 BEHAVIOR-1K 全部 100 任务 300 回合中成功率 70.7%、平均进度 0.809，第二回合达 78.0% Pass@2；消融去掉动作级 grounding 与进度连续性后 20 任务完成率从 75.0% 降到 30.0% 且停滞动作三倍增加。
- **Inference**: 把闭环锚定在真实物理执行效果上，比完美每个动作更能支撑长时域任务在局部失败后针对性恢复。
- **Recommendation**: 长时域移动操作 agent 应加入基于机载观测与本地状态的确定性可行性、偏差与进度校验。

**Key figures**

*Framework - GroundedRUA uses local kinematics and controller safeguards to preserve progress. (a) Prior status-only and map-based*

![GroundedRUA: Local Physical Grounding for Long-Horizon Robot-Use Agents - framework](res/2612.41331_framework.png)

*Result - The GroundedRUA execution loop. The top row shows how the robot completes BEHAVIOR-1K task T85 by placing the*

![GroundedRUA: Local Physical Grounding for Long-Horizon Robot-Use Agents - result](res/2612.41331_result.png)

**Why this ranks #20**: 给冻结基础模型加轻量确定性物理计算（可行性校验、偏差诊断、进度连续性），无需策略训练、特权状态或持久世界模型；单一冻结 GPT-6.2-Sol 在 BEHAVIOR-1K 全部 100 任务 300 回合成功率 70.7%、平均进度 0.809，消融去掉动作级 grounding 与进度连续性后 20 任务完成率 75.0%→30.0%。

---

### 21. ProDigi: Towards Generalized Dexterous Manipulation with Agentic Policies

**arXiv**: [2612.41434](https://arxiv.org/abs/2612.41434) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, dexterous-manipulation, agentic-policy, bimanual, code-as-policy, benchmark, Proception AI | **Categories**: cs.RO | **Pages**: 18

**Authors**: Sooyoung Kim; Nicolas Dickenmann; Sai Haneesh Allu; Daniel Wu; Jack Xu; Ankit Goyal

**Affiliation**: Proception AI

**Abstract**

> Recent work shows that agents based on large language models can act as robot policies that plan movements and adapt them through visual feedback. These results use robots with parallel grippers, and it remains unclear whether the approach extends to dexterous manipulation, where an agent must coordinate multiple joints across the arms, hands and torso. We present ProDigi, an agentic policy for bimanual dexterous manipulation. In a one-time preparation phase, before it sees any task, ProDigi uses a robot model, camera calibration and basic motion-checking tools to write and test its own code for perception, motion planning and grasping. During a task, it plans each second of motion for all 57 joints of the Proception 1 robot from camera images and joint measurements, and then observes the result. To study such agents under controlled conditions, we introduce RoboLab-Dex, which places a simulated Proception 1 in the 120 tasks of the RoboLab-120 benchmark. ProDigi solves 110 of these tasks (91.7%), and 113 (94.2%) with scoring corrections, compared with 89.2% for the best published result on RoboLab-120, which uses the original single-arm robot with a parallel-jaw gripper. Ablation studies show that preparation and a movable waist contribute most to this result, and that a newer model helps more than additional reasoning. On the physical robot, ProDigi succeeds zero-shot in 12 of 15 trials across five tasks, including sorting waste and stacking bowls.

**Key findings**

- **Finding**: ProDigi 在 RoboLab-Dex 的 120 任务中解出 110 个（91.7%，计分修正后 113 个即 94.2%），标称高于 RoboLab-120 最佳已发表结果 89.2%；真机 Proception 1 零样本跨五任务成功 12/15 次。
- **Inference**: 把 LLM agentic 策略扩展到多关节手、臂与躯干需要执行前一次性自建工具库，且准备阶段与可动腰部贡献最大。
- **Recommendation**: 灵巧操作 agent 研究可用 RoboLab-Dex 基准做受控对比，并重视执行前代码化准备阶段。

**Key figures**

*Framework - Real-robot tasks performed by ProDigi on Proception 1. Each row shows one successful trial from start (left) to end (right).*

![ProDigi: Towards Generalized Dexterous Manipulation with Agentic Policies - framework](res/2612.41434_framework.png)

*Result - Overview of ProDigi. During preparation, Codex adds its own tools to the agent workspace before it sees a task. During execution, it uses that workspace to plan each movement. ProDigi checks*

![ProDigi: Towards Generalized Dexterous Manipulation with Agentic Policies - result](res/2612.41434_result.png)

**Why this ranks #21**: 双臂灵巧操作 agentic 策略：一次性准备阶段自写并测试感知、运动规划与抓取代码，任务中每秒为 Proception 1 全部 57 个关节规划；在 RoboLab-Dex（RoboLab-120 的 120 个任务）解得 110 个（91.7%）、计分修正后 113 个（94.2%），真机五任务零样本 12/15。

---

### 22. Certified Exciting Trajectories to Identify the Limbs of a Full-Size Humanoid for Sim-to-Real Imitation

**arXiv**: [2612.33252](https://arxiv.org/abs/2612.33252) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, system-identification, humanoid, sim-to-real, exciting-trajectory, imitation-learning, LAAS-CNRS | **Categories**: cs.RO | **Pages**: 24

**Authors**: Constant Roux; Mathias Gatineau; Vincent Bonnet; Thomas Flayols; Olivier Stasse; Philippe Souères

**Affiliation**: LAAS-CNRS, Université de Toulouse, CNRS; IPAL; Artificial and Natural Intelligence Toulouse Institute (ANITI)

**Abstract**

> Humanoid policies are often trained with the manufacturer's (CAD) model, which differs from the robot. Classical exciting trajectories fix the duration and optimize a global criterion. We instead bound the accuracy and the coupling of each parameter, and the duration becomes the result. We minimize it by column generation over brief collision-free minimum-time motions. The certificate is checked before the experiment, for a rigid model and a reference noise. On a simulated Unitree H1-2, certified trajectories last 74 s for an arm and 24 s for the legs, at most half as long as literature designs, even with the same prior on the products of inertia of the legs. On the robot, a leg design that misses the coupling bound gives a model about 20% worse, while one that meets the certificate predicts as well as ours from a longer motion. Our identified model, with flexible joints and load-dependent friction, divides the torque error of the CAD model by four on the arm and two on the legs on exciting motions. Over 60 robot runs, imitation policies trained with a model identified this way rather than the CAD one drift less, track the base velocity better and use less mechanical work. Their joint angle errors grow by at most 0.2 degrees. Under the same generic randomization, the effort and base velocity gains remain. For each of the 14 measures, the identified simulator is closer to the robot in at least two thirds of the runs. Model and code: https://gepetto.github.io/robot-motion/certified-sysid/

**Key findings**

- **Finding**: 在模拟 Unitree H1-2 上认证激励轨迹为手臂 74 s、腿 24 s，至多为此前文献设计的一半；带柔性关节与负载相关摩擦的辨识模型在激励运动上把 CAD 力矩误差在手臂降为 1/4、腿降为 1/2。
- **Inference**: 逐参数认证激励轨迹能在更短时长内得到比 CAD 更贴近真机的模型，并直接改善下游模仿策略真机表现。
- **Recommendation**: 人形机器人 sim-to-real 模仿学习前可先做短时长认证系统辨识，用辨识模型替换 CAD 模型。

**Key figures**

*Framework - The two setups of the identification. (a) The robot is anchored by its torso and plays the exciting trajectories, which identify the arms and the legs. (b) The robot stands on a force plate,*

![Certified Exciting Trajectories to Identify the Limbs of a Full-Size Humanoid for Sim-to-Real Imitation - framework](res/2612.33252_framework.png)

*Result - Collision sets of the two subsystems, at one instant of a certified trajectory. The moving limb avoids the colored boxes, drawn here without their clearance, and itself. The lines are the pa*

![Certified Exciting Trajectories to Identify the Limbs of a Full-Size Humanoid for Sim-to-Real Imitation - result](res/2612.33252_result.png)

**Why this ranks #22**: 按每个参数的精度与耦合上界定轨迹时长，用列生成由短时无碰撞最小时间运动拼出激励轨迹；模拟 Unitree H1-2 上臂 74 s、腿 24 s（至多文献设计一半），辨识模型把 CAD 力矩误差在臂与腿分别降为 1/4 与 1/2，60 次真机运行中模仿策略漂移更小。

---

### 23. Ego2Dex: Learning Dexterous Manipulation through Shared Human-Robot Hand Latents

**arXiv**: [2612.39252](https://arxiv.org/abs/2612.39252) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, dexterous-manipulation, egocentric, human-robot-transfer, latent-space, world-action-model, Institute of Trustworthy Embodied AI | **Categories**: cs.RO | **Pages**: 20

**Authors**: Qingyu Fan; Yong Wang; Lei Zhou; Jinkun Hao; Tianyu Wang; Yanhong Zeng; Kecheng Zheng; Xing Zhu; Yujun Shen; Zuxuan Wu

**Affiliation**: Institute of Trustworthy Embodied AI, Fudan University; Robbyant; Shanghai Innovation Institute

**Abstract**

> Collecting robot demonstrations for dexterous manipulation at scale is costly. Egocentric human demonstrations capture diverse hand-object interactions and provide scalable supervision for policy pretraining. However, transferring human hand-motion supervision to multiple robot hands requires an action interface that connects human poses with robot-specific control spaces. We present Ego2Dex, a framework that preserves human hand-pose supervision during pretraining while enabling adaptation to multiple dexterous robot hands through a shared hand latent space. Hand-specific Transformer encoders and decoders learn this space from human hand poses and native robot joint configurations using self-reconstruction and paired cross-hand supervision. We train a world-action model to jointly predict future visual latents and action chunks composed of relative wrist motion and hand latents. Our method achieves state-of-the-art performance across multiple dexterous manipulation benchmarks, with further validation in real-world manipulation. Ablation studies show the advantages of hand latents over the fixed-slot action representation and the benefits of a dedicated human-hand branch for cross-hand decoding.

**Key findings**

- **Finding**: Ego2Dex 用人类关键点与机器人原生关节学习共享 32D 关节化潜在空间，仅约 2,000 h 第一视角数据预训练即在 DexJoCo 达 57.8% 总成功率（超 OpenWAM 1.9 个百分点），在 Bench2Dex 八个任务-手型设置达 32.7%（超 LingBot-VLA v2 13.8 个百分点）。
- **Inference**: 共享手潜在空间可作为人与多种机器人手之间的统一动作接口，让第一视角人手示范以远少于机器人数据的规模直接监督灵巧手预训练。
- **Recommendation**: 灵巧手数据稀缺的团队可用共享手潜在空间把第一视角人手数据转成多手平台预训练信号。

**Key figures**

*Framework - Ego2Dex connects human hand poses and native robot joint configurations through a shared hand latent space, enabling world– action model pretraining on egocentric demonstrations and adaptati*

![Ego2Dex: Learning Dexterous Manipulation through Shared Human-Robot Hand Latents - framework](res/2612.39252_framework.png)

*Result - Framework. (a) Before policy pretraining, hand-specific Transformer encoders and decoders learn a shared 32D articulation latent space from human keypoints and native robot joints. (b) Paire*

![Ego2Dex: Learning Dexterous Manipulation through Shared Human-Robot Hand Latents - result](res/2612.39252_result.png)

**Why this ranks #23**: 以共享 32 维手部潜在空间连接人手姿态与多种灵巧手原生关节：手专用 Transformer 编解码器做自重建与配对跨手监督，再用 world-action model 联合预测未来视觉潜变量与相对腕动 + 手潜变量动作块；仅约 2,000 h 第一视角数据与 15k 预训练更新，DexJoCo 总成功率 57.8%（超 OpenWAM 1.9 个百分点），Bench2Dex 32.7%（超 LingBot-VLA v2 13.8 个百分点）。

---

### 24. Vision-Language-Action Models are Inherent Verifiers: Test-Time-Scaling via Likelihood-Based Visual Prompting

**arXiv**: [2612.36153](https://arxiv.org/abs/2612.36153) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, test-time-scaling, vla, visual-prompting, verifier-free, token-pruning, KAIST | **Categories**: cs.AI, cs.CV, cs.LG, cs.RO | **Pages**: 23

**Authors**: Donghwan Kim; Taewook Kang; Hyeonbeom Choi; Jonghyun Choi; Tae-Kyun Kim

**Affiliation**: KAIST; Seoul National University

**Abstract**

> Test-time scaling (TTS) has recently emerged as a powerful paradigm for improving Vision-Language-Action (VLA) models without requiring expensive fine-tuning. However, existing TTS approaches typically rely on training external verifiers or are strictly limited to autoregressive action decoders. To address these limitations, we introduce Likelihood-Based Visual Prompting (LVP), a training-free, verifier-free test-time scaling framework and reveal that generalist VLA policies can serve as their own inherent verifiers. LVP first projects action candidates directly into the 2D image space via perspective-aware action projection, overlaying future trajectory and gripper poses as structured visual prompts. We then reframe action verification as an evaluative Visual Question Answering (VQA) task. By prompting the VLA to evaluate the quality of the visually prompted action via a multiple-choice question (e.g., grading the action from "Poor" to "Excellent"), we leverage the model's internal conditional token likelihoods to compute an expected action quality score for candidate ranking. Furthermore, we introduce an attention-guided token pruning mechanism to alleviate the computational overhead of processing multi-sample visual prompts. By leveraging the visual attention maps generated during the action proposal stage, LVP dynamically discards task-irrelevant visual tokens during the verification phase. In the experiments, LVP improves autoregressive and diffusion/flow-matching based VLA models across diverse simulation and real-world benchmarks.

**Key findings**

- **Finding**: LVP 在 Simpler-Fractal 环境把任务成功率最高提升 17.3%，严重 OOD 布局扰动下提升 10.3%；真机分布内提升 18.8%、布局/相机扰动提升 15.6%/11.4%，注意力引导 token 剪枝使 16 样本验证延迟下降 2.3 倍以上。
- **Inference**: 通用 VLA 策略可作为自身固有验证器：动作投影成视觉提示后用内部似然评分排序，无需外部验证器或训练即可测试时扩展。
- **Recommendation**: 想给部署期 VLA 做测试时扩展的读者可评估 LVP 这类零训练方案，并启用 token 剪枝控制多候选开销。

**Key figures**

*Framework - Overview of LVP. (a) We sample N candidates using the pre-trained VLA models with action decoding. (b) The sampled action candidates are projected into the 2D image space via perspective-awa*

![Vision-Language-Action Models are Inherent Verifiers: Test-Time-Scaling via Likelihood-Based Visual Prompting - framework](res/2612.36153_framework.png)

*Result - Runtime latency profiling (ms) across varying numbers of action candidates. We report generation latency of OpenVLA with prefix KV-caching and verification la- tency of LVP and RoboMonkey.*

![Vision-Language-Action Models are Inherent Verifiers: Test-Time-Scaling via Likelihood-Based Visual Prompting - result](res/2612.36153_result.png)

**Why this ranks #24**: 免训练免验证器的 VLA 测试时扩展：把候选动作透视投影为 2D 视觉提示并改写为多选 VQA，用 VLA 内部条件 token 似然算期望动作质量分排序，再用注意力引导 token 剪枝（16 样本验证延迟降 2.3 倍以上）；Simpler-Fractal 最高 +17.3%，真机分布内 +18.8%，同时提升自回归与扩散/flow-matching VLA。

---

### 25. DexDual: Coordination-Aware and Contact-Guided Action Generation for High-DoF Bimanual Dexterous Manipulation

**arXiv**: [2612.36161](https://arxiv.org/abs/2612.36161) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, bimanual, dexterous-manipulation, flow-matching, contact-guided, coordination, Linkerbot EvoLabs | **Categories**: cs.RO | **Pages**: 7

**Authors**: Di Wu; Hongqing Liu; Jiahao Zhu; Wei Chai; Xuetao Xing; Huaxia Xia

**Affiliation**: Linkerbot EvoLabs; Southeast University; Beihang University

**Abstract**

> Existing methods typically treat both hands' multi-joint actions as a unified whole, without explicitly modeling dynamic inter-hand coordination or intra-hand finger-object contact, limiting adaptation to changing global coordination and local physical-interaction demands. To address this issue, we propose DexDual, an action-generation framework for high-DoF bimanual dexterous manipulation. First, we propose Bimanual Collaboration Pattern Embedding, which maps bimanual coordination patterns to action-token embeddings to explicitly model dynamic functional coordination between the two hands. Second, we propose a contact-guided action-dimension-adaptive generation mechanism that uses predicted future per-finger contact probabilities to dynamically adjust the Flow Matching loss weights of the corresponding finger joints. In addition, we design a contact-prediction-guided asynchronous Flow Matching mechanism that assigns local denoising clocks to different action dimensions according to per-frame, per-finger contact probabilities, thereby prioritizing the denoising of action dimensions associated with critical physical interactions. Across the five bimanual tasks in DexJoCo, DexDual achieves average success rates of 56.67% and 41.73% under object- and full-randomization settings, respectively, exceeding $π_{0.5}$ by 24.77 and 23.43 percentage points. It also achieves favorable closed-loop performance on selected bimanual tasks in DexJoCo-X and Bench2Dex and is validated on two real-robot bimanual dexterous manipulation tasks.

**Key findings**

- **Finding**: DexDual 在 DexJoCo 五个双臂任务上于物体随机化与全随机化设置的平均成功率 56.67% 与 41.73%，比 π0.5 高 24.77 与 23.43 个百分点，并在两个真实双臂灵巧任务上验证。
- **Inference**: 显式建模双手动态协作并以逐指接触概率调制去噪调度，可更好应对变化中的全局协作与局部接触需求。
- **Recommendation**: 高自由度双臂灵巧策略可加入协作模式 token 嵌入与接触预测引导的异步 flow-matching 调度。

**Key figures**

*Framework - Bimanual coordination and per-finger contacts in dexterous manipulation. (a) The microwave task (left) illustrates phase-dependent bimanual coordination patterns, while the heatmap (right) sho*

![DexDual: Coordination-Aware and Contact-Guided Action Generation for High-DoF Bimanual Dexterous Manipulation - framework](res/2612.36161_framework.png)

*Result - Overview of the DexDual architecture. DexDual derives embeddings from the predicted probability distribution over five bimanual coordination patterns and incorporates them into the correspondi*

![DexDual: Coordination-Aware and Contact-Guided Action Generation for High-DoF Bimanual Dexterous Manipulation - result](res/2612.36161_result.png)

**Why this ranks #25**: 为高自由度双臂灵巧操作设计双臂协作模式嵌入 + 接触引导的动作维度自适应 flow-matching 损失与异步去噪时钟；DexJoCo 五个双臂任务在物体随机化/全随机化下平均成功率 56.67%/41.73%，超 π0.5 24.77/23.43 个百分点，并在 DexJoCo-X、Bench2Dex 与两个真机任务验证。

---

### 26. MemSeek: Learning Whole-Body Search and Spatial-Memory Recall for Humanoid VLAs

**arXiv**: [2612.36166](https://arxiv.org/abs/2612.36166) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, humanoid, vla, spatial-memory, visual-search, whole-body, Georgia Institute of Technology | **Categories**: cs.RO | **Pages**: 6

**Authors**: Daesol Cho; Wontaek Kim; Donghoon Baek; Jeongeun Park; Jinwoong Park; Akash Iyer; Joobee Park; Andrew Lieu; Jeonghwan Kim; Vineet Kulkarni; Jude Rifai; MinKi Kim

**Affiliation**: Georgia Institute of Technology; Korea Advanced Institute of Science & Technology; Fulton Science Academy Private School; Keimyung University; Electronics and Telecommunications Research Institute

**Abstract**

> Everyday tasks are often partially observable, and people handle them by finding unobserved objects through active perception and returning to observed ones through spatial memory. However, prior robot policies focus on only one of the two. We hypothesize that coordinating visual search and memory-guided return within one vision-language-action (VLA) policy improves task performance over either ability alone. Coordinating the two is challenging because the same body and gaze motions draw on different information: the current image during search and the memory of an object outside the image during return. We present MemSeek, a whole-body VLA that selects its current target from a map-anchored object memory. A vision path learns to search from the current image through demonstrations with a head-following neck camera, and a gated memory path learns to return to the selected out-of-view target from the memory. To train both paths, we collected 60 hours of teleoperated demonstrations with whole-body, dexterous-hand and neck actions. Given language instructions, MemSeek enables a real Unitree G1 to carry a frying pan, push a laundry basket and kick a ball in scenes where the required objects are not all in view. In preliminary trials, its learned search reached an unobserved object in 39.8% less time than a scripted scan, and its memory found a hidden target in 64.2% less time than $π_{0.5}$. Project page: https://dscho1234.github.io/MemSeek/

**Key findings**

- **Finding**: MemSeek 基于 60 小时遥操作示范（含全身、灵巧手与颈部动作）训练；初步试验中其学习式搜索比脚本扫描找未观察物体少用 39.8% 时间，记忆路径找隐藏目标比 π0.5 少用 64.2% 时间。
- **Inference**: 在同一 VLA 策略内协调视觉搜索与记忆引导返回，能在部分可观测的日常任务中优于只具备其中一种能力的策略。
- **Recommendation**: 部分可观测的人形机器人任务可引入地图锚定物体记忆与颈部主动视角，并同时训练搜索与返回两条路径。

**Key figures**

*Framework - MemSeek searches for objects it has not yet observed, returns to objects it remembers and searches again when a remembered object has moved. (1) The robot scans the room and stores the basket*

![MemSeek: Learning Whole-Body Search and Spatial-Memory Recall for Humanoid VLAs - framework](res/2612.36166_framework.png)

*Result - Overview. (1) The vision path generates every joint and predicts the target distribution αt. (2) With the vision path frozen, the memory path reads the five objects of highest αt and the body*

![MemSeek: Learning Whole-Body Search and Spatial-Memory Recall for Humanoid VLAs - result](res/2612.36166_result.png)

**Why this ranks #26**: 全身人形 VLA 从地图锚定物体记忆中选当前目标：视觉路径学当前图像中搜索、门控记忆路径学从记忆返回视野外目标；采集 60 小时遥操作全身+灵巧手+颈部示范，学习式搜索比脚本扫描找未观察物体少用 39.8% 时间，记忆路径找隐藏目标比 π0.5 少用 64.2% 时间。

---

### 27. SLOVA: Multi-Task Policy Learning via Visual-Action Alignment for Separating Look-Alike Observations Whose Actions Differ

**arXiv**: [2612.36421](https://arxiv.org/abs/2612.36421) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, imitation-learning, visual-action-alignment, contrastive, multi-task, manipulation, Graduate School of Information Science | **Categories**: cs.CV, cs.LG, cs.RO | **Pages**: 11

**Authors**: Yichen Wang; Yusei Shuto; Danilo Vasconcellos Vargas

**Affiliation**: Graduate School of Information Science and Electrical Engineering, Kyushu University; Faculty of Information Science and Electrical Engineering, Kyushu University; MiraiX

**Abstract**

> Many multi-task manipulation policies are trained from demonstrations with a loss on the output of an action head, which also trains the visual encoder end to end. Observations that look alike can call for different actions, yet this loss never directly asks the visual features to separate them. We add a visual-action alignment objective, a contrastive loss between the policy's visual features and the latent of an action auto-encoder. For each observation, the objective asks its visual features to identify the following action chunk among all chunks in a training batch. Its gradient therefore concentrates on observations that the visual encoder cannot yet separate but whose actions differ. The objective is training-only and adds no parameters at deployment. Our policy, SLOVA, reaches 96.2% average success on 130 simulated tasks in five LIBERO suites and 95.7% on LIBERO-90, the largest suite. In real-world tests on a low-cost arm, it succeeds in 82.5% of 160 trials over eight tasks. Removing the objective lowers the success rate on LIBERO-90 by 6.35 percentage points. These results suggest that supervising the visual features directly, and not only through the action head, can raise the success of multi-task imitation learning.

**Key findings**

- **Finding**: SLOVA 在 LIBERO 五套件 130 个仿真任务平均成功率 96.2%、LIBERO-90 95.7%，低成本真机机械臂八任务 160 次试验成功率 82.5%；去掉视觉-动作对齐目标后 LIBERO-90 降 6.35 个百分点。
- **Inference**: 只通过动作头损失训练视觉编码器不会主动分开动作不同的相似观测，直接监督视觉特征能提升多任务模仿。
- **Recommendation**: 多任务模仿学习可在训练期加入视觉-动作对齐的对比损失，不增加部署参数。

**Key figures**

*Framework - SLOVA maps the instruction, images and robot state to action chunks. Bottom: in standard training, the visual encoder learns only from the action loss; visual-action alignment, used only durin*

![SLOVA: Multi-Task Policy Learning via Visual-Action Alignment for Separating Look-Alike Observations Whose Actions Differ - framework](res/2612.36421_framework.png)

*Result - Overview of SLOVA. Bottom: the deployed multi-task policy, a FiLM-conditioned ResNet-18 encoder followed by a bidirectional transformer decoder. Top: the visual-action alignment, used only in*

![SLOVA: Multi-Task Policy Learning via Visual-Action Alignment for Separating Look-Alike Observations Whose Actions Differ - result](res/2612.36421_result.png)

**Why this ranks #27**: 在行动头损失之外加视觉特征与动作自编码潜变量的对比对齐目标，梯度集中在视觉编码器尚无法区分但动作不同的观测上，且只在训练期生效、部署零新增参数；LIBERO 五套件 130 任务平均成功率 96.2%、LIBERO-90 95.7%，去掉该目标 LIBERO-90 降 6.35 个百分点。

---

### 28. InfoGainVLA: Maximizing Visual Information Gain through Action Guided Multi-View Sparsification

**arXiv**: [2612.37219](https://arxiv.org/abs/2612.37219) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, vla, visual-token-pruning, multi-view, efficiency, action-guided, University of Hong Kong | **Categories**: cs.AI, cs.CV | **Pages**: 13

**Authors**: Wei Yao; Jing Xia; Ziwei Wang; Chuyao Wang; Shiyan Hu

**Affiliation**: The University of Hong Kong; City St George’s, University of London

**Abstract**

> Vision-language-action (VLA) models have been widely adopted for robotic manipulation, yet processing large numbers of visual tokens incurs substantial computational overhead. Visual token pruning offers a promising approach to improving inference efficiency. \rev{Beyond reducing token count, efficient VLA inference requires maximizing information gain for action prediction under constrained visual token budgets.} In this paper, we introduce InfoGainVLA, an action guided multi-view sparsification framework that adaptively exploits visual information across camera views. With the VLA backbone frozen, a lightweight Action Guided Token Prioritizer (AGTP) with only 0.725M trainable parameters jointly prioritizes action relevant tokens across views to exploit complementary visual information under a shared budget. \rev{To effectively learn and exploit token information utility,} AGTP is trained through differentiable attention gating for soft-to-hard alignment and optimized with ground-truth priority to prioritize accurate action prediction while preserving complementary teacher guidance. On LIBERO, InfoGainVLA slightly outperforms the dense OpenVLA-OFT baseline with only 25\% of the original visual tokens. It maintains a 95.9\% average success rate at 87.5\% pruning while achieving a 1.89$\times$ inference speedup. InfoGainVLA further achieves the highest average success rates and inference speedups among the evaluated pruning methods on StarVLA-$α$ and $π_{0.5}$. Real-world experiments on the Franka FR3 demonstrate a 1.87$\times$ inference speedup on NVIDIA Jetson Thor with comparable manipulation performance.

**Key findings**

- **Finding**: InfoGainVLA 的 AGTP 仅 0.725M 可训练参数，LIBERO 上仅用原视觉 token 25% 略超稠密 OpenVLA-OFT，87.5% 剪枝下平均成功率 95.9% 且推理加速 1.89 倍；Franka FR3 真机在 NVIDIA Jetson Thor 上加速 1.87 倍。
- **Inference**: 按动作相关性跨视角自适应分配视觉 token 预算，比均匀剪枝更能保住动作预测所需的信息。
- **Recommendation**: VLA 推理加速可评估冻结主干 + 轻量 token 优先器方案，重点看高剪枝率下的成功率保持。

**Key figures**

*Framework - The information utility of visual tokens varies across views and manipulation stages. Under the same visual token budget, adaptive allocation can reduce redundant observations and retain compl*

![InfoGainVLA: Maximizing Visual Information Gain through Action Guided Multi-View Sparsification - framework](res/2612.37219_framework.png)

*Result - Overview of InfoGainVLA. AGTP learns token importance through differentiable attention gating and GT-priority optimization. Global Top-K enables adaptive token allocation across views during i*

![InfoGainVLA: Maximizing Visual Information Gain through Action Guided Multi-View Sparsification - result](res/2612.37219_result.png)

**Why this ranks #28**: 冻结 VLA 主干，只训练 0.725M 参数的 Action Guided Token Prioritizer 跨视角分配共享视觉 token 预算；LIBERO 上仅用 25% 原视觉 token 即略超稠密 OpenVLA-OFT，87.5% 剪枝仍保 95.9% 平均成功率并 1.89× 加速，Franka FR3 真机在 Jetson Thor 上 1.87×。

---

### 29. Towards Generalist 6-DoF Grasp Quality Estimation via Equivariant Heterogeneous Graph Networks

**arXiv**: [2612.38039](https://arxiv.org/abs/2612.38039) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, grasp-quality, 6-dof-grasping, equivariant, graph-network, generalist, College of Intelligence Science and | **Categories**: cs.RO | **Pages**: 35

**Authors**: Jibao Yuan; Zixiang Zhao; Wensong Xu; Shaofei Chen

**Affiliation**: College of Intelligence Science and Technology, National University of Defense Technology

**Abstract**

> 6-DoF grasping in clutter requires both pose generation and quality estimation. Modern detectors achieve strong pose generation, yet inaccurate quality estimation remains the primary bottleneck to reliable execution. While post-hoc re-ranking alleviates this bottleneck, existing methods rely on detector-specific pose distributions, which limits generalization. We develop GENRE, an efficient, scalable multi-detector training and benchmarking framework. Within GENRE, we propose GE-HGN, a lightweight, plug-and-play generalist estimator that models gripper-surface geometry with an equivariant heterogeneous graph network. On GraspNet-1Billion, it beats 18 baselines and raises average precision (AP) by +13.7/+11.1 on RealSense/Kinect. On EconomicGrasp, it adds +11.3/+11.0 to 63.3/56.2. In zero-shot transfer, it gains +14.8/+10.7 on unseen detectors, +4.6/+4.4 on GraspClutter6D, and +14.3% in real-world success.

**Key findings**

- **Finding**: GE-HGN 在 GraspNet-1Billion 上超过 18 个基线，RealSense/Kinect 的 AP 提升 +13.7/+11.1；EconomicGrasp 上 +11.3/+11.0 至 63.3/56.2；零样本迁移到未见检测器 +14.8/+10.7，真实世界成功率 +14.3%。
- **Inference**: 抓取质量估计不准是 6-DoF 抓取可靠执行的主要瓶颈，不依赖特定检测器位姿分布的通用重排序器可显著缓解。
- **Recommendation**: 6-DoF 抓取系统可把通用质量重排序器作为即插即用后处理，并在多检测器数据上平衡监督训练。

**Key figures**

*Framework - Grasp quality estimation on unseen detectors. Top:*

![Towards Generalist 6-DoF Grasp Quality Estimation via Equivariant Heterogeneous Graph Networks - framework](res/2612.38039_framework.png)

*Result - Method overview. (a) GENRE balances offline supervision across detectors and physical categories, then fuses scores. (b) GE-HGN uses C2-equivariant heterogeneous graphs, surface message pass*

![Towards Generalist 6-DoF Grasp Quality Estimation via Equivariant Heterogeneous Graph Networks - result](res/2612.38039_result.png)

**Why this ranks #29**: 提出多检测器训练与评测框架 GENRE 及即插即用通用抓取质量估计器 GE-HGN，用 C2 等变异构图网络建模夹爪-表面几何；GraspNet-1Billion 上超过 18 个基线，RealSense/Kinect 的 AP 提升 +13.7/+11.1，零样本到未见检测器 +14.8/+10.7，真实世界成功率 +14.3%。

---

### 30. Code of Conduct: Code-Only Policies for Embodied Urban Navigation

**arXiv**: [2612.38342](https://arxiv.org/abs/2612.38342) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, urban-navigation, code-as-policy, self-improvement, embodied-navigation, benchmark, Shanghai Innovation Institute (ESI Lab) | **Categories**: cs.CV, cs.RO | **Pages**: 30

**Authors**: Alan Liang; Mengyang Li; Shengmin Song; Youquan Liu; Minghao Wang; Yu Yang; Dongyue Lu; Wei Chow; Yue Liao; Lingdong Kong; Runnan Chen

**Affiliation**: Shanghai Innovation Institute (ESI Lab); Zhejiang University; National University of Singapore

**Abstract**

> Just as in human social life, most smooth motions along an urban sidewalk are continuous and permissible, while safe conduct hinges on excluding discrete inadmissible actions. Learning those boundaries from demonstrations demands broad coverage of rare encounters, whereas online language agents handle unfamiliar scenes only by consuming inference time while traffic keeps moving. We present Code of Conduct (CoCo), a Code-Only-as-Policy framework in which an offline coding agent revises executable functions via recursive self-improvement to cover both common norms and corner cases. On the street, these discrete skills predict gap occupancy, verify ground support and constrain a continuous planner without online language calls. To test interactive conduct, we introduce CityNav, a shared-clock benchmark covering crowded sidewalks, intersections and shared streets across varied traffic and weather. On CityNav, CoCo achieves 33.60% safe success and outperforms the strongest online vision language agent by 2.10x while using only 27% of its per-step compute. Under sparse goals, CoCo outperforms FlowPilot by 3.73x, and the identical library transfers zero-shot to real reconstructions in ABotN-Bench, where it reaches 89.8% outdoor PointBench success to surpass ABot-N0 and approach ABot-N1. These results establish Code-Only-as-Policy as a more general, interpretable and safer paradigm for embodied urban navigation.

**Key findings**

- **Finding**: 在 CityNav 基准上 CoCo 安全成功率 33.60%，是最强在线视觉语言 agent 的 2.10 倍且单步计算只用其 27%；稀疏目标设置下超 FlowPilot 3.73 倍，同一技能库零样本迁移到 ABotN-Bench 达 89.8% 户外 PointBench 成功率。
- **Inference**: 城市人行道导航的瓶颈主要是排除离散不可接受动作，把技能固化为离线自改代码比在线语言推理更省算力也更安全。
- **Recommendation**: 具身城市导航可优先用代码化离线技能库 + 连续规划器接口，并用共享时钟的 CityNav 基准评估交互行为。

**Key figures**

*Framework - Code-Only-as-Policy pairs discrete skills with LLM-driven self-improvement for urban naviga- tion. Because most sidewalk motions are continuous and permissible, CoCo focuses discrete skills o*

![Code of Conduct: Code-Only Policies for Embodied Urban Navigation - framework](res/2612.38342_framework.png)

*Result - Priority-ordered skill composition converts persistent state into feasible planner constraints. Panel (a) highlights six of CoCo’s 34 skills. In panels (b) through (f), seven active skills up*

![Code of Conduct: Code-Only Policies for Embodied Urban Navigation - result](res/2612.38342_result.png)

**Why this ranks #30**: Code-Only-as-Policy：离线编码 agent 递归自改可执行函数以覆盖常规规范与罕见边界情形，街头用 34 个离散技能预测占位、验证地面支撑并约束连续规划器，零在线 LLM 调用；CityNav 上安全成功率 33.60%，超最强在线视觉语言 agent 2.10× 且单步算力仅 27%。

---

### 31. LATCH: Sim-to-Real Visual-Force Learning to Assemble a Terminal into a Connector Housing with Recovery

**arXiv**: [2612.38887](https://arxiv.org/abs/2612.38887) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, sim-to-real, visual-force, insertion, imitation-learning, recovery, Robotics and Mechatronics Engineering | **Categories**: cs.RO | **Pages**: 9

**Authors**: Jaehyeok Oh; Yongmyeong Kwon; Joonhee Ryoo; Minho Hwang

**Affiliation**: Department of Robotics and Mechatronics Engineering, DGIST; Korea Cyber University; Surgical Robotics and Robot Manipulation Laboratory (SurGLab), DGIST

**Abstract**

> Inserting a crimped terminal into a connector housing is challenging because the flexible cable deforms and the housing occludes the terminal. A blocked terminal can bend the cable under further pushing. Real-world recovery demonstrations are costly. We present LATCH, a sim-to-real visual-force imitation learning framework for insertion and recovery. We incorporate measured latching force profiles and sensor characteristics into the simulated force signals. Using privileged simulator states, a scripted teacher demonstrates nominal insertion and recovery from deliberately induced failures. We exclude failure-inducing commands from imitation targets but retain image and force histories to teach recovery. A single policy using camera images and the summed axial force at the gripper jaws is trained only on 3,424 simulated demonstrations. LATCH averaged 95.4% latching success across three in-distribution difficulty levels in simulation and succeeded in 19 of 20 real-world trials with varying cable bends and terminal roll errors. From predefined failure states, recovery demonstrations raised latching success from 4.4% to 89.8% in simulation and from 1/15 to 15/15 on the physical robot.

**Key findings**

- **Finding**: LATCH 仅用 3,424 条仿真示范训练单个视觉+夹爪轴向力策略，三种分布内难度平均锁紧成功率 95.4%，真机 20 次试验成功 19 次；预定义故障恢复从仿真 4.4% 提到 89.8%、真机从 1/15 提到 15/15。
- **Inference**: 把实测力曲线注入仿真并在演示中保留失败历史但排除失败指令，可廉价教会策略恢复而不学会失败动作。
- **Recommendation**: 接触装配类 sim-to-real 任务应融合视觉与力信号训练，并把故障恢复作为独立监督来源。

**Key figures**

*Framework - Framework overview. (a) Simulated camera views and F/T signals are aligned to real measurements. (b) Scripted demonstrations with induced failures and recovery are generated in simulation. (c)*

![LATCH: Sim-to-Real Visual-Force Learning to Assemble a Terminal into a Connector Housing with Recovery - framework](res/2612.38887_framework.png)

*Result - LATCH framework. (a) A scripted teacher uses privileged simulator states to demonstrate nominal insertion and recovery from three types of failure. (b) We blend measured latching force profile*

![LATCH: Sim-to-Real Visual-Force Learning to Assemble a Terminal into a Connector Housing with Recovery - result](res/2612.38887_result.png)

**Why this ranks #31**: 面向线束端子插入连接器壳体的 sim-to-real 视触力模仿学习，把实测锁紧力曲线与传感器特性并入仿真力信号、用特权仿真状态脚本教师演示正常插入与三类故障恢复；仅 3,424 条仿真示范训练单策略，仿真 95.4% 锁紧成功、真机 20 次试验成功 19 次，故障恢复真机从 1/15 提到 15/15。

---

### 32. Intuit-WAM: An Intuition-First World Action Model That Predicts Only What Its Memory Lacks

**arXiv**: [2612.39582](https://arxiv.org/abs/2612.39582) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, world-action-model, intuition-memory, adaptive-compute, libero, gate, Tongji University | **Categories**: cs.AI | **Pages**: 10

**Authors**: Haoyi Zhang

**Affiliation**: Tongji University

**Abstract**

> A world action model (WAM) predicts how a scene will evolve together with the actions of the robot, and this prediction makes every decision expensive. The cost is uniform, whereas the need for prediction is not: a WAM computes as much for a situation that it has handled many times as for a situation that is new. Existing accelerations shorten the computation inside the WAM or learn a switch that skips its prediction, so that the fast path remains a part of the WAM and the switch often requires environment rollouts. We propose Intuit-WAM, which places an intuition memory in front of a frozen WAM. The intuition memory is a small parametric ensemble that proposes an action chunk in one forward pass and reports three quantities about its own proposal: the tolerance of the task, its ignorance, and its ambiguity. A feeling-of-knowing gate compares these quantities before any WAM computation and selects one of three regimes. The intuition regime executes the proposal without calling the WAM, the fusion regime runs a single refinement pass of the WAM from the proposal and fuses the two component by component, and the prediction regime hands the decision to the predictive mode of the WAM. The gate is calibrated on held-out demonstrations alone, without rollouts and without reinforcement learning. Experiments on LIBERO and LIBERO-Plus show that the intuition regime attains 99.4% success on LIBERO-Spatial with no WAM call where the public Fast-WAM attains 98.0%, that the three regimes raise the success on perturbed scenes of LIBERO-Plus from 49.5% for the memory alone to 86.7% while 44% of the decisions avoid the full computation of the WAM, and that Intuit-WAM raises the success of a compact WAM on six settings by 4.2 to 18.8 points with 0.2 to 0.3 denoising passes per decision instead of 16.

**Key findings**

- **Finding**: Intuit-WAM 直觉模式在 LIBERO-Spatial 达 99.4% 且零 WAM 调用（Fast-WAM 98.0%）；三模式把 LIBERO-Plus 扰动场景成功率从记忆单独的 49.5% 提到 86.7%，44% 决策避开 WAM 全计算；紧凑 WAM 六设置提升 4.2 至 18.8 分，每次决策 0.2 至 0.3 次去噪（原 16 次）。
- **Inference**: 按场景熟悉度自适应决定是否调用世界-动作模型，可打破 WAM 每次决策计算成本均匀的瓶颈。
- **Recommendation**: 部署 WAM 时可在其前加校准于 held-out 示范的识知感门控，优先用直觉路径处理熟悉情况。

**Key figures**

*Framework - Overview of Intuit-WAM. The intuition memory maps the observation to an intuitive action µ and reports the tolerance W, the ignorance I, and the ambiguity C of this proposal. The feeling-of-*

![Intuit-WAM: An Intuition-First World Action Model That Predicts Only What Its Memory Lacks - framework](res/2612.39582_framework.png)

*Result - The gate follows the familiarity of the scene. Each row is a set of tasks: the standard LIBERO-Spatial suite (500 episodes) and each perturbation dimension of the LIBERO-Plus sample (30 task*

![Intuit-WAM: An Intuition-First World Action Model That Predicts Only What Its Memory Lacks - result](res/2612.39582_result.png)

**Why this ranks #32**: 在冻结 WAM 前置小型参数化集成「直觉记忆」，一次前向给出动作块及其容忍度、无知与歧义三量，由 feeling-of-knowing 门控在直觉/融合/预测三模式选路；LIBERO-Spatial 直觉模式 99.4% 零 WAM 调用（Fast-WAM 98.0%），LIBERO-Plus 扰动场景 49.5%→86.7% 且 44% 决策免全计算。

---

### 33. What Should We Collect Next? Budget-Aware Data Mixture Allocation for Policy Hill Climbing

**arXiv**: [2612.39999](https://arxiv.org/abs/2612.39999) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, data-collection, budget-aware, hill-climbing, active-learning, data-mixture, School of Computing and Augmented | **Categories**: cs.LG, cs.RO | **Pages**: 15

**Authors**: Xinyuan Liu; Ransalu Senanayake

**Affiliation**: School of Computing and Augmented Intelligence, Arizona State University

**Abstract**

> Robot policies are often improved through hill climbing, an iterative process of collecting new demonstration data, updating the policy, and evaluating it. Each hill-climbing step typically has a limited collection budget, and some demonstrations cost substantially more to obtain than others. Collecting data uniformly across available demonstration sources can be inefficient. Sources may differ in task type, demonstrator proficiency, or collection environment (simulation vs. real world). Tasks may improve at different rates and plateau at different performance levels, while demonstration sources vary in their collection costs and learning benefits. We study how to allocate each hill-climbing step's budget to collect a mixture of demonstrations from available sources so that a single policy meets all task-specific success targets at the lowest cumulative collection cost. We propose Budget-Aware Adaptive Data Mixture (BudgetMix), which uses a surrogate model to actively predict how candidate demonstration mixtures affect success rates across tasks. BudgetMix uses these predictions and source-specific collection costs to adapt the demonstration mixture over successive hill-climbing steps under a per-step budget constraint, updating the surrogate as changes in task success rates become observable. Across five simulated settings and a physical Unitree G1 humanoid, experiments with behavioral cloning policies, diffusion policies, and vision-language-action (VLA) models show that BudgetMix reduces cumulative data collection cost by up to half while meeting all task success targets.

**Key findings**

- **Finding**: BudgetMix 用代理模型预测候选示范混合对任务成功率的影响并按来源采集成本自适应调整混合，在五种仿真设置与真机 Unitree G1 上，把行为克隆、扩散策略与 VLA 的累计数据采集成本最多降低一半同时满足任务成功目标。
- **Inference**: 不同来源的任务类型、示范者水平与采集环境成本差异大，预算感知的非均匀混合分配比均匀采集更高效。
- **Recommendation**: 需要持续采集数据的机器人策略迭代可用代理模型预测来源-任务学习效应，在每步预算约束下自适应混采。

**Key figures**

*Framework - Demonstration sources can differ by task, start region, operator skill, or collection domain. (b) Peg insertion demonstrations cost 2, 2, and 1 units for the left, middle, and right regions, r*

![What Should We Collect Next? Budget-Aware Data Mixture Allocation for Policy Hill Climbing - framework](res/2612.39999_framework.png)

*Result - Overview of BudgetMix. Stage I infers source–task learning effects from policy evaluations completed so far and predicts task-specific success rates and uncertainty for candidate demonstration*

![What Should We Collect Next? Budget-Aware Data Mixture Allocation for Policy Hill Climbing - result](res/2612.39999_result.png)

**Why this ranks #33**: 为策略爬坡每步的有限采集预算，用代理模型主动预测候选示范混合对各任务成功率的影响并结合来源成本自适应分配数据混合；在五种仿真设置与真机 Unitree G1 上，跨 BC、扩散策略与 VLA 实验把累计采集成本最多降低一半且达标。

---

### 34. SplatWorlds: Scaling Visual Environment Diversity with 3D Gaussian Splatting World Model for Generalizable Robot Manipulation

**arXiv**: [2612.40948](https://arxiv.org/abs/2612.40948) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, 3dgs, data-synthesis, environment-diversity, manipulation, policy-transfer, East China Normal University | **Categories**: cs.CV, cs.RO | **Pages**: 16

**Authors**: Wenzhi He; Yang Li

**Affiliation**: East China Normal University

**Abstract**

> Vision-language-action (VLA) models and visuomotor policies have advanced robot manipulation, yet their generalization to unseen environments remains limited by the lack of environment diversity in training data. Real-world data collection is costly, while existing synthetic data generation approaches often struggle to simultaneously achieve environment diversity, visual realism, scalability, and efficiency. We introduce SplatWorlds, a generative robot data engine built on 3D Gaussian Splatting (3DGS) world model that efficiently scales visual environment diversity. Our key insight is to decouple static visual environments from dynamic robot-object interactions. SplatWorlds automatically generates diverse and visually realistic 3DGS scenes, converts them into robot manipulation environments, collects physics-grounded interaction seeds once, and reuses them across multiple environments through low-cost offline environment recomposition. On a single H20 GPU, offline recomposition takes 3.2 seconds per sample, providing a $2{,}076.8\times$ marginal speedup over the 2D world model Cosmos 3. Moreover, we construct SplatWorlds-1K with 1,116 3DGS manipulation environments for diverse robot data synthesis, and SplatWorlds-Benchmark for policy evaluation across four unseen environment sources. Across these environments, $π_{0.5}$ trained on SplatWorlds data achieves an average success rate of 82.7%, compared with 72.4% for the best RoboSplat setting. When combined with limited real-world data, SplatWorlds further improves the real-world success rate of $π_{0.5}$ from 72.2% to 91.1%. These results demonstrate efficient scaling of environment diversity and improved cross-environment generalization.

**Key findings**

- **Finding**: SplatWorlds 在单张 H20 GPU 上离线重组每样本 3.2 秒，相对 2D 世界模型 Cosmos 3 取得 2,076.8 倍边际加速，并构建含 1,116 个 3DGS 操作环境的 SplatWorlds-1K；π0.5 用其数据在未见环境平均成功率 82.7% 对最佳 RoboSplat 设置 72.4%，叠加有限真机数据把真机成功率从 72.2% 提到 91.1%。
- **Inference**: 用 3DGS 解耦环境视觉与交互并离线重组，能以极低边际成本扩增环境多样性并提升策略跨环境泛化。
- **Recommendation**: 做 VLA 泛化的团队可把 3DGS 环境重组作为低成本数据扩增手段，并与少量真机数据联合训练。

**Key figures**

*Framework - SplatWorlds scales visual environment diversity for generalizable robot manipulation. SplatWorlds-1K sup- ports diverse data synthesis, while SplatWorlds-Benchmark evaluates policy generaliz*

![SplatWorlds: Scaling Visual Environment Diversity with 3D Gaussian Splatting World Model for Generalizable Robot Manipulation - framework](res/2612.40948_framework.png)

*Result - SplatWorlds method pipeline. The framework constructs diverse 3DGS manipulation environments, collects physics- grounded interaction seeds through decoupled simulation and rendering, and rec*

![SplatWorlds: Scaling Visual Environment Diversity with 3D Gaussian Splatting World Model for Generalizable Robot Manipulation - result](res/2612.40948_result.png)

**Why this ranks #34**: 基于 3DGS 世界模型的机器人数据引擎，把静态视觉环境与动态操作交互解耦：自动生成 3DGS 场景、一次性采集物理交互种子、离线环境重组复用；单张 H20 上重组 3.2 秒/样本，相对 2D 世界模型 Cosmos 3 的边际加速 2,076.8×，构建含 1,116 个 3DGS 操作环境的 SplatWorlds-1K。

---

### 35. WAM Beats VLA on Most Tasks in a Controlled Comparison

**arXiv**: [2612.41454](https://arxiv.org/abs/2612.41454) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, world-action-model, vla, controlled-comparison, video-supervision, benchmark, Peking University | **Categories**: cs.AI, cs.CV, cs.RO | **Pages**: 38

**Authors**: Ying Wu; Boxuan Dong; Heshuai Li; Xuanchen Liu; Yuanhao Guo; Junyi Hu; Weijia Wu; Zhenxiong Tan; Weihao Yu

**Affiliation**: Peking University; Southern University of Science and Technology; National University of Singapore

**Abstract**

> Comparisons between vision-language-action models (VLAs) and world action models (WAMs) usually conflate differences in pretrained backbones, action experts, and training data. We present a controlled comparison built on two pretrained backbones of comparable scale: Qwen3-VL-8B, and Wan2.2-TI2V-5B with its frozen 5.7B UMT5-XXL text encoder. We pair each backbone with an independently trained 638M-parameter flow-matching action expert of identical design, and train the resulting policies, Q-VLA and W-WAM, on the same robot demonstrations and training schedules. Following Fast-WAM, W-WAM predicts future frames only during training, so both policies generate actions directly from the current observation at inference. W-WAM beats Q-VLA on most tasks: it wins 62 of 114 tasks across LIBERO, RoboTwin, and RoboCasa, with 20 ties, and achieves higher overall success on all three benchmarks. Under perturbations, it wins 29 of 40 tasks on LIBERO-Plus and 32 of 40 on LIBERO-Pro, and its lead in overall success grows from 1.05 percentage points on LIBERO to 6.43 and 9.08, respectively. Across four real-world tasks, W-WAM completes 78% of standard trials versus 72% for Q-VLA, and 40% versus 26.67% with distractors. The gap also widens with more data: on RoboCasa, doubling the demonstrations while halving the epochs raises W-WAM success from 60.25% to 64.92%, while Q-VLA declines from 57.25% to 51.50%. The advantage comes from video supervision: it raises success by 10.65-16.00 points across six benchmark and data-scale settings, and without it W-WAM trails Q-VLA in all six. Letting W-WAM's action expert also attend to future video tokens during both training and inference adds a further 0.50-4.67 points over standard W-WAM. Code repository: https://github.com/iPPLab/WAM-vs-VLA

**Key findings**

- **Finding**: 在受控对比中 W-WAM 于 LIBERO、RoboTwin、RoboCasa 共 114 任务赢 62 个、平 20 个且三基准总成功率均更高；LIBERO-Plus 40 任务赢 29、LIBERO-Pro 赢 32，真机标准 78% 对 72%、有干扰物 40% 对 26.67%；视频监督贡献 10.65 至 16.00 分。
- **Inference**: 骨干、动作专家与训练数据受控时，WAM 相对 VLA 的优势主要来自视频预测监督：去掉该监督 W-WAM 在全部六个设置落后 Q-VLA。
- **Recommendation**: 选择策略架构时保留未来视频预测作为训练监督，并关注数据放大时 WAM 与 VLA 差距的走向。

**Key figures**

*Framework - Controlled comparison of Q-VLA and W-WAM. (a) Each pretrained backbone is paired with an independently trained action expert of identical design, and both policies are trained on the same de*

![WAM Beats VLA on Most Tasks in a Controlled Comparison - framework](res/2612.41454_framework.png)

*Result - Simulation results for W-WAM versus Q-VLA and its variants. Numbers give wins, ties, and losses in that order. Vertical ticks mark 50%. (a) Each RoboTwin task counts once in the total, using*

![WAM Beats VLA on Most Tasks in a Controlled Comparison - result](res/2612.41454_result.png)

**Why this ranks #35**: 受控对比：Qwen3-VL-8B 与 Wan2.2-TI2V-5B 两条规模相当骨干各配对同设计 638M flow-matching 动作专家，用相同真机示范与训练计划训得 Q-VLA 与 W-WAM；W-WAM 在 LIBERO/RoboTwin/RoboCasa 114 任务赢 62 个（20 平），真机标准 78% 对 72%，消融显示优势来自视频监督（贡献 10.65 至 16.00 分）。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- world_embodied axis final count: 35
- Wild-cards in this axis: 0
- Figure assets: 2026-12-25/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-25_world_embodied_entry.md`.
