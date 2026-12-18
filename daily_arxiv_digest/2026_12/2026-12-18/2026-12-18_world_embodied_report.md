# Mine Arxiv Daily Digest - 2026-12-18 (具身智能与世界模型 Axis, 25 papers)

**Generated**: 2026-12-18 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-17 (announced 2026-12-18 01:00 UTC)

**Batch window**: 2026-12-11T19:00:00Z .. 2026-12-17T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: world_embodied (25 papers, base 18, cap 35)

**Directions**: world_model (7), embodied (18)

**Selection**: 25 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 世界模型、学习型模拟器与具身智能，含移动操作、人形控制、触觉反射、VLA 策略与真机部署

**Wild-card**: 0 篇 —— world_model 74 篇、embodied 242 篇够格候选都远超本轴 25 个席位，名额全部由同轴内更靠前的论文占满，没有启用任何补位名额。

本轴 25 篇 vs 基准 18，超基准 7：world_model 7 篇（基准 7，正好打满）、embodied 18 篇（基准 11，超 7）。world_model 的 5 篇 rel≥9 与 embodied 的 18 篇 rel≥9（该方向入选全部为 rel9）全部入选；多出的 7 个名额来自其他轴让出——本轮 aigc_3d 让 13 个、duplex_speech 让 5 个，由 llm_mllm（+11）与本轴（+7）吸收，全轴没有 rel≥9 落选，未撞到轴上限 35。

---

## 世界模型与学习型模拟器 · `world_model` (7 papers)

7 篇正好打满基准。DangerWorld 做可控安全关键驾驶世界模型，用少量真实危险视频加合成危险续写生成安全/不安全未来，安全基准与恢复轨迹微调使不安全驾驶行为减少近 80%；WAMology 用 200+ 策略、300 万次闭环试验解耦 WAM 设计，1.3B 仅 DROID 训练即 RoboLab 49.9% 与 MolmoSpaces 53.6% 双第一；CoWM 仅 10.65M 参数的动作选择头达 98.25% 成功率；RoboForcing 在 7,227 小时人-机器人视频上训练 30B MoE 流式世界模型；Pelican-Sim 2.0、MEO-WM、AMoMo 分攻统一仿真、效率与非生成式运动预测。

### 1. DangerWorld for Safer Policy: Learning Safety-critical World Models for Safer Autonomous Driving Policies

**arXiv**: [2612.29367](https://arxiv.org/abs/2612.29367) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, autonomous-driving, world-model, safety-critical, video-generation, policy-finetuning, NVIDIA | **Categories**: cs.AI, cs.CV, cs.LG, cs.RO | **Pages**: 32

**Authors**: Shuhong Zheng; Sushant Veer; Thomas Tian; Han Qi; Yulong Cao; Chaowei Xiao; Yan Wang; Igor Gilitschenski; Boris Ivanovic; Marco Pavone; Xinshuo Weng

**Affiliation**: NVIDIA; University of Toronto; Vector Institute; Harvard University; Johns Hopkins University

**Abstract**

> World models offer a scalable way to generate autonomous driving scenarios for policy training and evaluation. However, current world models are predominantly trained on safe driving clips and are therefore biased towards generating nominally safe future rollouts, even when the observed driving history indicates unsafe behavior in safety-critical scenarios. To address this, we present DangerWorld, a controllable safety-critical world model that can generate safe and unsafe driving futures conditioned on visual history, ego meta-action, and a desired safety label. Specifically, we first adapt a pretrained world model to a limited collection of real unsafe videos and use it to generate hazardous continuations from nominal driving histories, expanding the available safety-critical training data. We then combine the simulated unsafe videos with real safe videos to train the final model for controllable generation of safe and unsafe futures. Beyond simulating hazardous scenarios, DangerWorld provides a framework for evaluating and improving the safety of driving policies. Using our generated safety-critical driving videos, we curate an open-loop safety benchmark for evaluating the safety of driving policies, and derive a safety-critical training set with ego vehicle's recovery trajectories for policy fine-tuning. Comprehensive experiments demonstrate that fine-tuning on our curated safety-critical data substantially improves the safety of existing driving policies across both open-loop and closed-loop evaluation benchmarks, including a nearly 80% reduction in unsafe driving behaviors. Our project website is available at https://zsh2000.github.io/dangerworld/.

**Key findings**

- **Finding**: 用 DangerWorld 生成的安全关键视频构造训练集微调现有驾驶策略后，在开环与闭环评测中不安全驾驶行为降低近 80%。
- **Inference**: 现有驾驶世界模型偏向生成名义安全未来，通过适配少量真实不安全视频做条件可控生成可补齐危险场景并反哺策略安全。
- **Recommendation**: 训练与评测自动驾驶策略时，可用按安全标签可控生成近失/碰撞场景的世界模型，配套构建开环安全基准与带恢复轨迹的微调数据。

**Key figures**

*Framework - DangerWorld for Safer Policy. Left: DangerWorld is a controllable safety-critical world model for autonomous driving that simulates diverse near-miss and collision scenarios. Right: The gene*

![DangerWorld for Safer Policy: Learning Safety-critical World Models for Safer Autonomous Driving Policies - framework](res/2612.29367_framework.png)

*Result - Current world models such as Cosmos 3 [75] exhibit a bias toward safe rollouts even under unsafe ego actions. In this example, the white car (red bounding boxes) is unrealistically dis- plac*

![DangerWorld for Safer Policy: Learning Safety-critical World Models for Safer Autonomous Driving Policies - result](res/2612.29367_result.png)

**Why this ranks #1**: 可控安全关键驾驶世界模型，基于 Cosmos 3，按视觉历史、ego 元动作与期望安全标签条件生成安全/危险未来；先适配少量真实危险视频扩增危险续写，再与真实安全视频混合训练，并用所造安全关键数据微调现有驾驶策略，不安全驾驶行为降低近 80%。

---

### 2. WAMology: What Matters in World Action Modeling

**arXiv**: [2612.29375](https://arxiv.org/abs/2612.29375) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-action-model, design-space, video-pretraining, robot-policy, empirical-study, [unverified] | **Categories**: cs.AI, cs.CV, cs.LG, cs.RO | **Pages**: 61

**Authors**: Elie Aljalbout; Moritz Reuss; Alperen Degirmenci; Jenai Xuning Yang; Yashraj Narang; Fabio Ramos

**Affiliation**: [unverified]

**Abstract**

> World action models (WAMs) jointly predict future video and actions, typically building on pretrained language-conditioned video models to yield generalist robot policies. Because WAMs are expensive to train, their numerous design choices remain largely under-studied, and new models often inherit them from prior work. We perform a large-scale study of WAMs, training over 200 policies and running over 3 million closed-loop trials on four benchmarks: LIBERO-based suites, RoboDojo, RoboLab, and MolmoSpaces. We first disentangle the three components that define WAMs: video pretraining, the joint video loss, and the conditioning of actions on the predicted future. Our findings show that, first, removing the video loss barely affects LIBERO but reduces RoboLab success from 38% to 3% when training on DROID. Second, video pretraining matters most under strong visual perturbations in low-data regimes, but its importance relative to the other components diminishes as data scales. Third, conditioning on future observations matters most for generalization. We also find that the choice of architecture for coupling video and action barely affects success but affects computational cost, whereas observation history and frozen vision-language model features strongly improve success. Visual representations also matter: heavy spatial compression in the video encoder hides the benefit of larger backbones, and semantic targets yield strong WAMs even without video pretraining. Combining these findings, our 1.3B WAM trained only on DROID reaches 49.9% on RoboLab and 53.6% on MolmoSpaces, ranking first on both and outperforming larger policies that rely on robot mid-training, with 15x less training compute than the next-best model. On RoboDojo, the same recipe ranks first among policies without robot pretraining. We hope that our findings and recipe help the community build strong and efficient WAMs.

**Key findings**

- **Finding**: 在 DROID 上训练时移除视频损失对 LIBERO 影响甚微，但 RoboLab 成功率从 38% 降到 3%；仅用 DROID 训练的 1.3B WAM 达 RoboLab 49.9%、MolmoSpaces 53.6%。
- **Inference**: 联合视频损失与对预测未来的条件化是 WAM 泛化的关键，而架构耦合方式影响算力开销、对成功率影响很小，观测历史与冻结 VLM 特征则显著增益。
- **Recommendation**: 构建 WAM 时优先保留视频损失、未来观测条件与历史/VLM 特征，并避免视频编码器过度空间压缩，同时在 RoboLab 等分布外基准做消融。

**Key figures**

*Framework - We study the design space of world action models (WAMs) along six axes. Removing the video loss makes WAMs collapse, and removing video pretraining or the conditioning of the action head on*

![WAMology: What Matters in World Action Modeling - framework](res/2612.29375_framework.png)

*Result - Simulation benchmarks. Example scenes from the main static camera of each simulation benchmark: LIBERO (single-arm Franka; LIBERO-Long tasks shown, frames from the public demonstrations), R*

![WAMology: What Matters in World Action Modeling - result](res/2612.29375_result.png)

**Why this ranks #2**: 系统研究世界动作模型设计空间：训练 200+ 策略、跑 300 万次闭环试验，覆盖 LIBERO、RoboDojo、RoboLab、MolmoSpaces 四个基准；发现去掉视频损失在 DROID 上使 RoboLab 成功率从 38% 跌至 3%，组合出的 1.3B WAM 仅用 DROID 训练达 RoboLab 49.9%、MolmoSpaces 53.6%。

---

### 3. CoWM: Budget-Adaptive Latent Planning with Action-Coherent World Model

**arXiv**: [2612.28519](https://arxiv.org/abs/2612.28519) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-model, latent-planning, jepa, flow-matching, edge-deployment, Sun Yat-sen University | **Categories**: cs.CV, cs.LG, cs.RO | **Pages**: 23

**Authors**: Xin Wen; Jiahua Ma; Wangxin Liu; Ruimao Zhang

**Affiliation**: Sun Yat-sen University; Sunnymist World

**Abstract**

> JEPA-based world models have emerged as a promising approach to visual planning by learning environment dynamics in latent space. However, translating predicted dynamics into control actions often relies on computationally expensive online planning, such as Model Predictive Control (MPC), limiting their applicability on resource-constrained platforms. In this work, we propose CoWM, a lightweight action-coherent world model that enables budget-adaptive planning by replacing iterative proposal-distribution optimization with learned action proposal generation and parallel future evaluation. CoWM integrates a flow-matching-based Action Head and an action-conditioned Latent Head within a shared diffusion transformer (DiT), promoting compatibility between generated actions and their predicted futures through shared representations and estimated-action inputs during training. To accommodate varying computational budgets, CoWM introduces a budget-adaptive inference framework with three modes, namely CoWM-Prediction for direct action execution, CoWM-Selection for parallel proposal evaluation and selection, and CoWM-Refinement for bounded gradient-based refinement. This framework enables flexible latency-quality trade-offs without retraining. We evaluate CoWM on eight visual-control tasks across four computing platforms. On the standard benchmark, CoWM-Selection achieves a mean success rate of 98.25% with only 10.65M parameters, while delivering a 2.87-9.23x speedup over LeFlow in decision latency across all four platforms.

**Key findings**

- **Finding**: CoWM-Selection 仅 10.65M 参数在八个视觉控制任务上取得 98.25% 平均成功率，并在四个平台上比 LeFlow 决策延迟快 2.87-9.23 倍。
- **Inference**: 以共享 DiT 联合学习动作提议与未来评估、配合 Prediction/Selection/Refinement 三档预算模式，可在不重训的情况下实现延迟与质量弹性权衡。
- **Recommendation**: 在树莓派等资源受限平台部署 JEPA 类规划器时，优先用学习式提议生成加并行未来评估替换在线 MPC 迭代优化。

**Key figures**

*Framework - Faster planning with higher success. Four-task aver- ages of Raspberry Pi 5 CPU decision latency (left) and standard- benchmark success rate (right). Error bars show the standard devia- tion*

![CoWM: Budget-Adaptive Latent Planning with Action-Coherent World Model - framework](res/2612.28519_framework.png)

*Result - One shared DiT for action generation and future prediction. A visual encoder maps observations to latent embeddings. Action mode uses current and goal latents with noisy action tokens, whose*

![CoWM: Budget-Adaptive Latent Planning with Action-Coherent World Model - result](res/2612.28519_result.png)

**Why this ranks #3**: 面向 JEPA 潜空间规划的动作连贯世界模型：在共享 DiT 内整合流匹配 Action Head 与动作条件 Latent Head，用学习式动作提议生成加并行未来评估替代迭代 MPC；在八个视觉控制任务、四个平台上，CoWM-Selection 仅 10.65M 参数达 98.25% 平均成功率，决策延迟比 LeFlow 快 2.87-9.23 倍。

---

### 4. RoboForcing: Streaming Action-Conditioned World Models across Embodiments

**arXiv**: [2612.28590](https://arxiv.org/abs/2612.28590) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-model, action-conditioned, video-generation, mixture-of-experts, consistency-distillation, Riemann Dynamics | **Categories**: cs.CV | **Pages**: 18

**Authors**: Runjia Qian; Yunhan Zhou; Fan Wu; Jiaxing Li; Fan Xie; Zile Wang; Guanjie Chen; Kai Zou; Yaokun Li; Zidong Wang; Jihai Zhang; Yunyi Li

**Affiliation**: Riemann Dynamics; NTU; SJTU; USTC; CUHK

**Abstract**

> Action-conditioned video world models offer a promising approach to simulating physical interactions for embodied AI. To support applications such as policy learning, evaluation, and planning, these models need to learn from diverse sources of physical interactions, faithfully follow commanded actions, and efficiently generate future observations. However, learning from diverse sources is challenging due to differences in their action spaces and camera configurations. We propose RoboForcing, a streaming action-conditioned video world model trained jointly on human and robot interaction videos. We represent both human and robot actions as 2D trajectories by projecting hand and gripper keypoints onto the image plane using per-frame camera poses. We train a mixture-of-experts (MoE) diffusion transformer with 30B total parameters and 2.9B active parameters per token on 7,227 hours of videos. To enable efficient streaming generation, we combine block-causal training with consistency distillation, and further optimize the generator on its own rollouts using a higher-fidelity bidirectional model as the target distribution. We evaluate video prediction across human and robot interactions and measure action controllability on an egocentric human video benchmark. Across 99 held-out cases spanning human and robot interactions, our distilled 4-step generator outperforms its 40-step causal teacher by a median of 0.45 dB in PSNR. On our benchmark for egocentric human video generation, RoboForcing outperforms Cosmos3 Nano and Super, reducing the median hand keypoint error by 67.4% and 69.4%, respectively.

**Key findings**

- **Finding**: 4 步一致性蒸馏生成器在 99 个留出人机交互案例上，PSNR 中位数比 40 步因果教师高 0.45 dB，且 ego 人手基准关键点误差比 Cosmos3 Nano 与 Super 低 67.4% 与 69.4%。
- **Inference**: 把异构人类与机器人动作统一为图像平面 2D 轨迹并叠加块因果训练、一致性蒸馏与自 rollout 优化，可同时实现跨具身数据规模化与实时流式生成。
- **Recommendation**: 需要跨具身动作可控视频预测时，采用关键点投影+相机几何的统一动作表示，并以蒸馏与高保真双向教师的目标分布进一步优化生成器。

**Key figures**

*Framework - Training recipe. The bidirectional SFT model (Bi-SFT) and the block-causal teacher forcing model (Causal-TF) start from the same pretrained initialization. Consistency distillation trains Cau*

![RoboForcing: Streaming Action-Conditioned World Models across Embodiments - framework](res/2612.28590_framework.png)

*Result - Action conditioning and MoE architecture. Human hands and robot grippers use a shared keypoint layout. The action encoder uses an MLP, a zero-initialized projection Wi, and a gate g to inject*

![RoboForcing: Streaming Action-Conditioned World Models across Embodiments - result](res/2612.28590_result.png)

**Why this ranks #4**: 流式动作条件视频世界模型：以 2D 关键点轨迹投影+相机位姿统一人类手部与机器人夹爪动作，在 7,227 小时人机交互视频上训练 30B 总参/2.9B 激活的 MoE 扩散 Transformer；4 步蒸馏生成器在 99 个留出案例上 PSNR 中位数比 40 步因果教师高 0.45 dB，ego 人手视频关键点误差比 Cosmos3 Nano/Super 降 67.4% 与 69.4%。

---

### 5. Pelican-Sim 2.0: A Unified World Model Simulator for Open-World Embodied Interaction

**arXiv**: [2612.28983](https://arxiv.org/abs/2612.28983) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-model, embodied-simulation, diffusion-transformer, long-horizon-memory, multi-task, Beijing Innovation Center of Humanoid | **Categories**: cs.CV, cs.RO | **Pages**: 17

**Authors**: Shilong Zou; Qinghua Xing; Guoze Sun; Shilin Zhang; Zeyuan Ding; Yi Zhang; Yuhang Huang; Lingfeng Tan; Junwei Liao; Zebin Huang; Wei Li; Ke Cheng

**Affiliation**: Beijing Innovation Center of Humanoid Robotics (X-Humanoid)

**Abstract**

> Scaling embodied intelligence requires extensive interaction with the physical world, yet collecting robot experiences and repeatedly executing candidate behaviors in real environments remain costly. Generative world models offer a complementary route to scalable interaction, but extending them from localized manipulation to open-world settings requires composable control, learning from heterogeneous supervision, and persistent scene context. We introduce Pelican-Sim 2.0, a unified world model simulator that predicts the visual consequences of specified actions or instructions across navigation, autonomous driving, robotic manipulation, and mobile manipulation. We represent global movement and local manipulation as composable visual action videos and model their coupled consequences with a three-stream diffusion transformer. A three-stage training strategy progressively adapts visual dynamics to general and embodied videos, learns factorized controls through cross-domain multi-task supervision, and models their coupled effects using jointly annotated mobile-manipulation trajectories. Our Agentic Keyframe Memory (AKM) module retrieves earlier views of relevant scenes and objects to guide generation beyond the recent observation window. Benefiting from these designs, Pelican-Sim 2.0 ranks first among the compared models on WorldOracle (SV Score on Core, Policy, and Long), WorldSimProbe (RMFA on RoboTwin T2 and T3), and HTEWorld (EWMScore), and leads the official TriWorldBench rankings for tri-view consistency (87.68) and task alignment (87.65). Its SV Score exceeds that of the best listed baseline by 5.53 to 10.53 points across the five WorldOracle settings. Its EWMScore of 64.50 surpasses WEM (Wan2.2) by 3.02 points. We will release our training code and model weights.

**Key findings**

- **Finding**: Pelican-Sim 2.0 在 TriWorldBench 官方排名取得三视角一致性 87.68 与任务对齐 87.65 的双项第一，并在 WorldOracle、WorldSimProbe、HTEWorld 上领先对比模型。
- **Inference**: 共享视频空间内组合 waypoint 与操作两类视觉动作流，再辅以跨观测窗口检索历史视角的关键帧记忆，可把世界模型从局部操作扩展到开放世界多域交互。
- **Recommendation**: 做开放世界具身仿真时，采用可组合动作流+三阶段渐进训练+关键帧记忆的配方，并优先在多视角一致性与任务对齐基准上验证。

**Key figures**

*Framework - Overview of Pelican-Sim 2.0. The left panel traces training from visual dynamics to individual and joint control of movement and manipulation. The right panels show the simulator’s capabilit*

![Pelican-Sim 2.0: A Unified World Model Simulator for Open-World Embodied Interaction - framework](res/2612.28983_framework.png)

*Result - provides an overview of Pelican-Sim 2.0. We factorize visual actions into waypoint and manipulation videos and use the Tri-stream DiT to model their coupled eﬀects on the scene (Sections 3.1–*

![Pelican-Sim 2.0: A Unified World Model Simulator for Open-World Embodied Interaction - result](res/2612.28983_result.png)

**Why this ranks #5**: 统一世界模型模拟器，把全局移动与局部操作分解为可组合视觉动作视频并用三流扩散 Transformer 建模耦合效应，配三阶段训练与 Agentic Keyframe Memory；在 TriWorldBench 官方排名以三视角一致性 87.68、任务对齐 87.65 居首，并在 WorldOracle、WorldSimProbe、HTEWorld 领先。

---

### 6. MEO-WM: Multi-view Efficiency-Oriented World Model for Better Zero-Shot Robotic Planning

**arXiv**: [2612.29441](https://arxiv.org/abs/2612.29441) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-model, jepa, multi-view, zero-shot-planning, efficiency, Meta Reality Labs | **Categories**: cs.CV, cs.RO | **Pages**: 40

**Authors**: Yiwei Lyu; Stefano Ambrogio; Ziyun Li; Anxhelo Diko; Honglak Lee; Todd C. Hollon; Chiao Liu; Barbara De Salvo; Jieyu Lin

**Affiliation**: Meta Reality Labs; University of Michigan

**Abstract**

> Zero-shot robotic planning with latent world models is a promising approach towards enabling manipulation without task-specific training. Existing approaches typically rely on a single camera view, limiting the precision of three-dimensional perception and robustness to occlusion. Extending these models to multiple views can improve planning accuracy, but substantially increases computational cost, making repeated world-model inference prohibitively expensive. In this work, we introduce Multi-view Efficiency-Oriented World Model (MEO-WM), an efficient action-conditioned V-JEPA-based world model that jointly predicts future representations of multiple camera views using a computationally efficient predictor architecture. MEO-WM achieves approximately 6x lower predictor FLOPs than a naive three-view extension of V-JEPA-AC baseline, while requiring 2x less predictor computation than the original single-view V-JEPA-AC. Extensive experiments on both simulated and real-world robotic environments demonstrate that MEO-WM maintains strong planning accuracy and task success rates while reducing inference latency. Furthermore, we introduce Dynamic View Weighting (DVW), which adaptively adjusts the relative contributions of individual views to the planning objective to enable non-greedy, U-shaped manipulation trajectories without explicitly specified intermediate subgoals or hierarchical planning. Together, our results demonstrate that MEO-WM can simultaneously improve planning accuracy, computational efficiency, and task-solving capabilities for zero-shot robotic manipulation.

**Key findings**

- **Finding**: MEO-WM 的预测器 FLOPs 比朴素三视角 V-JEPA-AC 扩展低约 6 倍，仅为原始单视角 V-JEPA-AC 预测器计算的 1/2。
- **Inference**: 通过先聚合再预测的高效多视角预测器与动态视角加权，多视角世界模型可在降低推理延迟的同时保持或提升零样本操作规划精度与成功率。
- **Recommendation**: 做多视角零样本操作规划时，用压缩预测器抵消多视角算力开销，并以动态视角权重调度替代显式中间子目标来诱导非贪心轨迹。

**Key figures**

*Result - An illustration of MEO-WM’s methodology. MEO-WM adapts V-JEPA-AC (Assran et al., 2025)’s training pipeline to support 3 input views. The predictor reduces computational cost by first aggregat*

![MEO-WM: Multi-view Efficiency-Oriented World Model for Better Zero-Shot Robotic Planning - result](res/2612.29441_result.png)

**Why this ranks #6**: 多视角动作条件 V-JEPA 世界模型，以高效预测器联合预测多相机未来表征：预测器 FLOPs 约为朴素三视角 V-JEPA-AC 扩展的 1/6，且比原始单视角版本还少 2 倍计算；并提出动态视角加权，在无显式子目标下实现非贪心 U 形操作轨迹。

---

### 7. AMoMo: The Future as a Query for World Motion Models

**arXiv**: [2612.29449](https://arxiv.org/abs/2612.29449) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-model, motion-prediction, video-diffusion, lora, 3d-trajectory, Westlake University | **Categories**: cs.CV | **Pages**: 18

**Authors**: Xiaoqian Liang; Hongyuan Chen; Yongshan Zhu; Binbin Huang; Anpei Chen

**Affiliation**: Westlake University; The University of Hong Kong

**Abstract**

> We introduce AMoMo, a world motion model that uses the future as a query to predict contact and the subsequent metric 3D motion from a single RGB image and a language instruction. In one forward pass of a pretrained video diffusion transformer, we aggregate the attention from future tokens to the observed tokens on the image grid and fuse it with instruction-conditioned features from observed frame, without generating any future image. A decoder combines this readout with the observed depth to predict a heatmap and a depth map for each waypoint, and camera geometry lifts them into 3D. We train the decoder jointly with LoRA adapters in the video DiT, using trajectory supervision only. Across seven test sets, AMoMo lowers the average displacement error to 13.8 cm from 24.7 cm for the strongest baseline, and runs in 0.35 s per prediction. The code and data are available at https://yubel426.github.io/AMoMo

**Key findings**

- **Finding**: 在七个测试集上，AMoMo 将平均位移误差从最强基线的 24.7 cm 降到 13.8 cm，且每次预测耗时 0.35 s。
- **Inference**: 不做未来像素生成、而是把视频 DiT 未来 token 的注意力读出当作运动查询，能以极低开销获得语言指令条件下的接触点与度量 3D 轨迹。
- **Recommendation**: 做语言条件操作运动预测时，可复用预训练视频扩散 Transformer 的注意力读出并用 LoRA 与轨迹监督联合训练轻量解码器。

**Key figures**

*Framework - Ask, and the scene moves. Given an RGB image and a text instruction, AMoMo predicts a contact point and a 3D trajectory starting at that point. The main panel overlays predictions for multip*

![AMoMo: The Future as a Query for World Motion Models - framework](res/2612.29449_framework.png)

*Result - Method overview. Given image I and instruction ℓ, AMoMo processes the observed latent and noise-initialized future tokens ϵ in one DiT forward pass, without generating future images. Observe*

![AMoMo: The Future as a Query for World Motion Models - result](res/2612.29449_result.png)

**Why this ranks #7**: 把「未来作为查询」：在预训练视频扩散 Transformer 单次前向中聚合未来 token 对观测 token 的注意力并与指令条件特征融合，不生成任何未来图像；解码器结合观测深度输出逐路点热图与深度图并由相机几何抬升到 3D；七个测试集上平均位移误差从 24.7 cm 降至 13.8 cm，单次预测 0.35 s。

---

## 具身智能与机器人学习 · `embodied` (18 papers)

18 篇全部 rel≥9。世界动作模型与 VLA 最密：Sage-DexMan 联合预测视频与手物交互 3D 点流，真机成功率 +16.7 个百分点；CoLa-WAM 与 SwiftWAM 用紧凑潜空间动作模型实现 15–60 Hz 闭环，SwiftWAM 0.85B 在 LIBERO-Para 达 97.1%；GAF-WAM 直接用 VGGT 几何条件化 action expert，RoboTwin 2.0 92.37%；FOCUS 用互信息筛选可观测示范，成功率 +20.5 个百分点；TSV 双时间尺度策略 450 条真机演示达 71.7%；Uni-MapX 用腕部 RGB 在线点云作共享状态，RoboDojo 成功率 98.7%；GrimoDex 双手灵巧操作 80.3%；WISP 让 VLM 直接写策略权重；EgoCraft 用 10 万+小时第一视角视频预训练 VLA。

### 8. Action-Free Spatial Supervision Boosts Hand-Eye Generalization

**arXiv**: [2612.19323](https://arxiv.org/abs/2612.19323) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, visuomotor-policy, spatial-supervision, behavior-cloning, cross-embodiment, view-generalization, Shanghai Innovation Institute | **Categories**: cs.RO | **Pages**: 36

**Authors**: Yingrui Huang; Jiaguo Tian; Junkai Yang; Bingyi Kang; Minghuan Liu

**Affiliation**: Shanghai Innovation Institute

**Abstract**

> Visuomotor policies learn to predict robot actions from visual observations, but the spatial correspondence between the observed scene and end-effector actions is often left implicit by behavior cloning. We present Spatially Aligned Policy (SAP), which explicitly grounds visual representations in the robot's spatial configuration through action-free camera-frame end-effector (camera EEF) pose supervision. SAP uses a shared visual representation to predict the camera EEF pose and condition an action expert that predicts action chunks from visual features and proprioception. Crucially, camera EEF labels can be obtained independently of robot action demonstrations: robot kinematics and camera geometry in high-fidelity simulation provide spatial supervision for rendered images from additional viewpoints and target embodiments. This allows SAP to learn spatially grounded representations beyond the views and embodiments covered by action demonstrations, while requiring only RGB images and proprioception at deployment, without depth perception or camera calibration. Across four RoboSuite tasks, SAP improves held-out-view success by 31\% and target-embodiment success by 15\% compared with visuomotor baselines; on two RoboTwin tasks spanning five embodiments, SAP raises mean novel-embodiment success from 47.3\% to 64.6\% with action demonstrations from Aloha alone. Experiments on three bimanual tasks further demonstrate consistent improvements under viewpoint shifts in simulation and on real robots. SAP also enables transfer from YAM to Flexiv using target-embodiment camera EEF supervision without target-robot action demonstrations, improving 11\% mean task progress compared with the behavior cloning baseline.

**Key findings**

- **Finding**: 在两个 RoboTwin 任务（五种具身）上，SAP 仅用 Aloha 的动作示教将新具身平均成功率从 47.3% 提升到 64.6%，RoboSuite 留出视角成功率提升 31%。
- **Inference**: 相机系 EEF 位姿监督可把视觉特征锚定到机器人空间构型，使策略在动作示教未覆盖的视角与具身上泛化。
- **Recommendation**: 有高保真仿真或相机几何时，为视觉运动策略加入一路无动作标签的 camera-EEF 姿态预测辅助监督，即可在部署期不增传感器的前提下提升手眼泛化。

**Key figures**

*Framework - Action-free camera-frame end-effector (camera EEF) supervision enables transfer across views and embodiments. Source demonstrations provide action labels. Rendering across views, embodiments a*

![Action-Free Spatial Supervision Boosts Hand-Eye Generalization - framework](res/2612.19323_framework.png)

*Result - Why auxiliary camera EEF prediction enables hand-eye generalization. (a) Visual observations locate objects in the camera frame (T cam*

![Action-Free Spatial Supervision Boosts Hand-Eye Generalization - result](res/2612.19323_result.png)

**Why this ranks #8**: 提出空间对齐策略 SAP，用无动作标注的相机系末端位姿监督视觉表征，仅需 RGB 与本体感觉、不需深度或相机标定；在四个 RoboSuite 任务上留出视角成功率 +31%、目标具身 +15%，两个 RoboTwin 任务（五种具身）仅用 Aloha 示教把新具身平均成功率从 47.3% 提至 64.6%，YAM 到 Flexiv 提升 11% 任务进度。

---

### 9. SG-Drift: Training-Time Action Refinement for One-Step Visuomotor Policies

**arXiv**: [2612.21461](https://arxiv.org/abs/2612.21461) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, visuomotor-policy, one-step-generation, imitation-learning, semantic-geometric, drifting, School of Future Science and Engineering | **Categories**: cs.RO | **Pages**: 10

**Authors**: Lang Gao; Jiaying Tang; Jin Wang; Siao Liu; Yuhui Duan; Wei Gao

**Affiliation**: School of Future Science and Engineering, Soochow University; UnoMove

**Abstract**

> Despite recent advances in generative modeling, learning an efficient visuomotor policy remains challenging. Diffusion-based policies model multimodal action distributions but typically rely on iterative denoising, while flow- and consistency-based methods reduce action generation to one or a few steps, leaving limited scope for action refinement at inference. Moreover, existing semantic-rich visual representations do not reliably preserve the geometric cues required for robotic manipulation. To address these, we propose Semantic-Geometric Drifting Policy (SG-Drift), a visuomotor imitation learning framework that combines semantic-geometric visual conditioning with training-time action refinement for one-step generation. During training, SG-Drift constructs an observation-local drifting field using attraction toward the paired expert and interactions among generated action particles. A distance-aware gate adjusts particle interaction kernels according to proximity to the expert target. The resulting drifted targets supervise a direct noise-to-trajectory mapping, incorporating refinement into training without iterative updates at inference. In addition, we introduce a semantic-geometric fusion module (SGF) that integrates semantic-rich DINOv3 features with geometry-aware cues extracted by Depth Anything 3 from RGB observations, providing spatially enhanced RGB conditioning without explicit 3D inputs. Experiments on ten simulated tasks show that SG-Drift achieves the highest average success rate on RoboTwin and Meta-World, outperforming all baselines by at least 10.50 and 7.83 percentage points, respectively. Real-world experiments on four manipulation tasks using the AgiBot G01 robot demonstrate the effectiveness of SG-Drift across grasping, placement, insertion, and hanging.

**Key findings**

- **Finding**: 在十个仿真任务中，SG-Drift 在 RoboTwin 与 Meta-World 的平均成功率分别超出所有基线至少 10.50 与 7.83 个百分点，并在四个真机操作任务验证。
- **Inference**: 将动作精化从推理期搬到训练期、用 drifted 目标监督单步噪声到轨迹映射，可在保持一步低延迟的同时保留多模态动作分布建模能力。
- **Recommendation**: 设计一步式视觉运动策略时，用预训练语义特征叠加深度模型几何特征作为 RGB 条件，并在训练期引入粒子间 drifting 精化。

**Key figures**

*Framework - Schematic comparison of action-generation mechanisms. Conventional flow-based policies model instantaneous velocity, whereas MP1 learns interval-averaged velocity. SG-Drift constructs refineme*

![SG-Drift: Training-Time Action Refinement for One-Step Visuomotor Policies - framework](res/2612.21461_framework.png)

*Result - (a) At inference, SGF fuses semantic and geometric features from RGB observations. Conditioned on these features and proprioceptive history, the generator predicts an action sequence in one forward pass. (b) During training, attraction towa*

![SG-Drift: Training-Time Action Refinement for One-Step Visuomotor Policies - result](res/2612.21461_result.png)

**Why this ranks #9**: 把动作细化前置到训练期：构造观测局部 drifting 场（吸引到配对专家+生成粒子间交互，距离感知门控调节核）监督直接噪声到轨迹映射，推理时单步生成；语义-几何融合模块结合 DINOv3 语义与 Depth Anything 3 几何线索；十个仿真任务上，RoboTwin 与 Meta-World 平均成功率分别高出所有基线至少 10.50 与 7.83 个百分点。

---

### 10. Uni-MapX: Metric Point Clouds as Shared State for Robot-Use Agents

**arXiv**: [2612.22483](https://arxiv.org/abs/2612.22483) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, robot-use-agent, point-cloud, metric-state, wrist-camera, manipulation, Zhejiang University | **Categories**: cs.AI, cs.CV, cs.RO | **Pages**: 15

**Authors**: Zhaolin Sun; Fengyu Yang; Sifan Zhou; Ziyao Zeng; Zhi Tao; Zequn Qin; Hanbin Zhao; Hui Qian; Alex Wong

**Affiliation**: Zhejiang University; UniX AI; Yale University

**Abstract**

> Language models can now operate robots: they look through the robot's cameras, write control code, and read back what happened. Yet manipulation is metric. A plug meets its socket within millimetres, and images do not say where things are. We present Uni-MapX, a robot-use agent whose perception, planning and manipulation share one state: a metric 3D point cloud built online from RGB wrist-camera motion, without a depth sensor. Each point records its precision and recency; contradicted points are removed, and unseen space stays empty. The controller acts and previews against this cloud, while the planner queries it as measurements and metric views before committing to motion. On the RoboDojo Agent tasks without task-specific training, Uni-MapX scores 98.58/100 with GPT-6.3 Astra (98.7% success) and 92.36 with Gemini 4 Neon, both above all entries on the public Agent board. Complete code and raw evaluation data are available at https://github.com/zhaolin-Sun-AI/Uni-MapX.

**Key findings**

- **Finding**: 在 RoboDojo Agent 任务无任务专项训练设定下，Uni-MapX 配 GPT-6.3 Astra 得 98.58/100（98.7% 成功率）、配 Gemini 4 Neon 得 92.36，均超过公开 Agent 榜全部条目。
- **Inference**: 让规划器把点云当作测量与度量视角查询、控制器在点云上预演，可补足纯视觉语言模型无法给出毫米级位置信息的短板。
- **Recommendation**: 构建机器人使用智能体时，用带精度与时效标记、可剔除矛盾点的在线度量点云作为跨模块共享状态，且仅凭腕部 RGB 即可实现。

**Key figures**

*Framework - One metric map, built from RGB wrist motion and shared by the whole agent. Left: RGB frames of one recorded episode. Centre: the map at the end of that episode, drawn from its stored points*

![Uni-MapX: Metric Point Clouds as Shared State for Robot-Use Agents - framework](res/2612.22483_framework.png)

*Result - Uni-MapX. The robot has RGB cameras only. As the arms move, pairs of wrist views give depth with an uncertainty σ (Section 3.1), which is fused into a persistent map that removes what has be*

![Uni-MapX: Metric Point Clouds as Shared State for Robot-Use Agents - result](res/2612.22483_result.png)

**Why this ranks #10**: 机器使用智能体以在线构建的度量 3D 点云作为感知、规划、操作的唯一共享状态，仅靠腕部 RGB 相机运动建图、无需深度传感器，点记录精度与时效并删除被推翻的点；在 RoboDojo Agent 任务且免任务专项训练时，搭配 GPT-6.3 Astra 得 98.58/100（98.7% 成功率），搭配 Gemini 4 Neon 得 92.36，均高于公开 Agent 榜所有条目。

---

### 11. Think, SteerACT, and Verify: Orchestrating Intent-Driven Robot Systems in Real Time

**arXiv**: [2612.24688](https://arxiv.org/abs/2612.24688) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, long-horizon, frozen-backbones, dual-timescale, real-time-control, manipulation, Hong Kong University of Science and | **Categories**: cs.RO | **Pages**: 6

**Authors**: Qianpu Sun; Jiajun Li; Ying Li; Ning Chen; He Zhang; Shanghang Zhang; Sirui Han

**Affiliation**: The Hong Kong University of Science and Technology; University of Hong Kong; Peking University; Tencent Robotics X; Futian Lab

**Abstract**

> End-to-end robot foundation models, such as vision-language-action (VLA) and world action models (WAMs), face two bottlenecks in long-horizon manipulation. First, fine-tuning pretrained backbones on robot data causes catastrophic forgetting. Second, jointly training vision, language, and action in one model creates prohibitive data demands. Meanwhile, existing hierarchical or modular pipelines remain cumbersome, relying on heavy VLA/WAM controllers or complex external toolchains with high latency. To address these limitations, we present Think, SteerACT, and Verify (TSV), a lightweight dual-timescale framework that keeps pretrained backbones frozen. Outside the control loop, Think plans instruction-focus subtasks and is invoked on demand only for goal review and replanning. At control rate, SteerACT guides a frozen visual encoder with spatial attention bias and anchored temporal memory (16.6 ms per call; $11.5\times$ and $34\times$ lower per-call latency than $π_{0.5}$ and Fast-WAM), while Verify runs asynchronously on the same features to drive transitions and flush stale chunks. Across 7,050 simulation trials, our 470M-parameter policy achieves 98.70% on LIBERO, 48.07% on LIBERO-CF ($>2\times$ $π_{0.5}$), and 52.28% on LIBERO-Dynamic. Moreover, trained on 450 real-robot demonstrations without VLA pretraining, TSV reaches 71.7% across eight generalization probes (480 trials), outperforming $π_{0.5}$ by 27.1%.

**Key findings**

- **Finding**: SteerACT 单次调用 16.6 ms，比 π0.5 与 Fast-WAM 低 11.5 倍与 34 倍；7,050 次仿真试验中 470M 策略 LIBERO 98.70%，LIBERO-CF 48.07% 为 π0.5 的 2 倍以上。
- **Inference**: 冻结预训练骨干、以轻量空间-时间注意力控制器按控制频率执行并异步校验，可在避免灾难性遗忘的同时满足长程操作实时性与数据效率。
- **Recommendation**: 长程操作可参考双时间尺度架构：慢速 LLM 仅做目标审查/重规划，快速控制器在冻结特征上以 16 ms 级延迟出动作，并用 450 量级真机示教检验泛化探针。

**Key figures**

*Framework - TSV overview. Think plans (ak, fk) stages, SteerACT predicts action chunks, and Verify drives transitions (Continue: blue, Complete: green, Recover: yellow). Colors mark overhead/wrist vision*

![Think, SteerACT, and Verify: Orchestrating Intent-Driven Robot Systems in Real Time - framework](res/2612.24688_framework.png)

*Result - Temporal memory fusion. Current Rt + mt appears above three progressively older aligned histories (paler: older) inside brackets denoting temporal concatenation; self-attention retains the cur*

![Think, SteerACT, and Verify: Orchestrating Intent-Driven Robot Systems in Real Time - result](res/2612.24688_result.png)

**Why this ranks #11**: 冻结预训练骨干的双时间尺度框架：Think 仅在目标审查与重规划时调用；SteerACT 用空间注意力偏置+锚定时间记忆引导冻结视觉编码器，单次调用 16.6 ms（比 π0.5、Fast-WAM 分别低 11.5×、34×）；7,050 次仿真试验中 470M 策略 LIBERO 98.70%、LIBERO-CF 48.07%、LIBERO-Dynamic 52.28%，450 条真机示教达 71.7%、超 π0.5 27.1%。

---

### 12. Grounding Dexterous World Action Models in Physical Representations

**arXiv**: [2612.24998](https://arxiv.org/abs/2612.24998) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, dexterous-manipulation, world-action-model, point-flow, hand-topology, action-grounding, Shanghai Artificial Intelligence | **Categories**: cs.RO | **Pages**: 31

**Authors**: Chaojian Shi; Xulan Qiu; Hangxu Liu; Kaipeng Fang; Xuekun Jiang; Jinghao Yan; Jiafei Cao; Zhaoyang Lyu; Jiarong Xu; Yunsong Zhou

**Affiliation**: Shanghai Artificial Intelligence Laboratory

**Abstract**

> World action models (WAMs) learn robot policies from the physical priors of video generators by jointly predicting future videos and actions, yet leave the correspondence between the two to be learned implicitly. This suffices for parallel grippers, whose actions translate almost directly into visible motion, but breaks down for dexterous hands, where pixels reflect an action only through hand-object interaction and finger articulation, two processes that images expose only partially. Our key insight is that dexterous video-action correspondence can be physically factorized along these two processes, rather than inferred from underdetermined pixel observations. We present Sage-DexMan, a physically grounded world action model for dexterous manipulation that jointly predicts the chain mediating this correspondence: video, 3D point flow of hand-object interaction, kinematically defined hand topology, and robot actions. Camera projection, local 3D motion, and forward kinematics constrain the three adjacent links, respectively, holding every joint command accountable for the hand and object motion it produces. On 22 simulated and six real-world dexterous manipulation tasks, Sage-DexMan outperforms state-of-the-art VLAs and WAMs, with absolute gains in average success rate over the strongest baseline of 5.6 percentage points in simulation and 16.7 percentage points in real-world experiments.

**Key findings**

- **Finding**: 在 22 个仿真任务与 6 个真实灵巧操作任务上，Sage-DexMan 平均成功率分别比最强基线高 5.6 与 16.7 个百分点。
- **Inference**: 灵巧手动作到像素的对应关系必须经由手-物交互点流与手指拓扑显式约束，无法像平行夹爪那样从欠定像素中隐式学得。
- **Recommendation**: 做灵巧手世界动作模型时，联合预测视频、3D 点流、手部拓扑与动作，并分别用相机投影、局部 3D 运动与正向运动学对相邻环节施加约束。

**Key figures**

*Framework - A glance of Sage-DexMan. (a) Existing world action models (WAMs) learn the video– action link implicitly. For dexterous hands, actions affect pixels only through finger articulation and hand*

![Grounding Dexterous World Action Models in Physical Representations - framework](res/2612.24998_framework.png)

*Result - Overview of Sage-DexMan. (1) Interaction–Articulation Modality Incorporation adds 3D point flow and hand topology to video and actions, and tokenizes each modality with a dedicated encoder.*

![Grounding Dexterous World Action Models in Physical Representations - result](res/2612.24998_result.png)

**Why this ranks #12**: 面向灵巧手的世界动作模型：把视频-动作对应沿手-物交互 3D 点流与运动学手部拓扑物理分解，用相机投影、局部 3D 运动、正运动学约束相邻环节，使每个关节命令都可归责；在 22 个仿真与 6 个真实灵巧操作任务上，平均成功率分别超过最强基线 5.6 与 16.7 个百分点。

---

### 13. CoLa-WAM: Learning Compact Task-Aware Latents for Real-Time World Action Models

**arXiv**: [2612.26488](https://arxiv.org/abs/2612.26488) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, world-action-model, latent-prediction, real-time-control, manipulation, mixture-of-transformers, National University of Defense Technology | **Categories**: cs.AI, cs.CV, cs.RO | **Pages**: 19

**Authors**: Zhinan Yu; Yuhang Huang; Yijie Tang; Xuan Lv; Zhiyuan Yu; Junyan Xu; Zheng Qin; Jiazhao Zhang; Yongjun Wang; Renjiao Yi; Chenyang Zhu; Ruizhen Hu

**Affiliation**: National University of Defense Technology; CFCS, Peking University; Defense Innovation Institute, Academy of Military Sciences; Wuhan University; Shenzhen University

**Abstract**

> World action models (WAMs) improve robotic action generation by jointly modeling future observations and actions, enabling policies to anticipate the consequences of their actions and act more robustly. Pixel-space WAMs, however, incur high inference latency by synthesizing future frames, hindering real-time control. Recent latent-space WAMs avoid pixel-level synthesis by predicting in the feature space of pretrained visual foundation models, but their dense scene representations retain task-irrelevant information and remain costly to process because of their large token counts. To address these limitations, we present CoLa-WAM, which learns a compact latent space that preserves task-aware information for future prediction and action generation. CoLa-WAM extracts object-centric features with DINOv3 and geometric features with Depth Anything 3, then uses language- and state-conditioned attention to aggregate them into compact latents. Historical features are also fused into the current latents to capture temporal dependencies across observations. A Mixture-of-Transformers jointly predicts future latents and action chunks from these compact latents. Benefiting from compact latent prediction, CoLa-WAM generates an action chunk at about 60\,Hz on a single RTX 4090D GPU, achieving real-time closed-loop inference without post-training distillation or quantization. Furthermore, CoLa-WAM achieves state-of-the-art performances on both the LIBERO and LIBERO-Plus benchmarks and substantially outperforms strong baselines in real-world evaluations.

**Key findings**

- **Finding**: 得益于紧凑潜变量预测，CoLa-WAM 在单张 RTX 4090D 上以约 60 Hz 生成动作块，且无需后训练蒸馏或量化即可闭环实时推理。
- **Inference**: 像素空间 WAM 的延迟瓶颈可通过预测任务感知压缩后的物体级与几何潜特征而非生成未来帧来消除。
- **Recommendation**: 部署实时世界动作模型时，用冻结视觉基础模型提取 object-centric 与几何特征，经任务条件注意力压缩后再由 MoT 联合预测未来与动作。

**Key figures**

*Framework - Comparison of representation paradigms for world action models. (a) Pixel-space WAMs predict future images, whereas (b) latent-space WAMs predict dense scene features. (c) CoLa-WAM selective*

![CoLa-WAM: Learning Compact Task-Aware Latents for Real-Time World Action Models - framework](res/2612.26488_framework.png)

*Result - Overview of our framework. (a) Frozen DINOv3 and DA3 encoders extract object-centric and geometric features from multi-view observations. (b) Each compression module combines task-conditione*

![CoLa-WAM: Learning Compact Task-Aware Latents for Real-Time World Action Models - result](res/2612.26488_result.png)

**Why this ranks #13**: 世界动作模型 CoLa-WAM 用 DINOv3 物体级特征与 Depth Anything 3 几何特征，经语言与状态条件注意力聚合成紧凑任务感知潜变量并融合历史特征，Mixture-of-Transformers 联合预测未来潜变量与动作块；单张 RTX 4090D 上约 60 Hz 生成动作块、无需蒸馏或量化，在 LIBERO 与 LIBERO-Plus 达 SOTA。

---

### 14. SwiftWAM: Rolling Multi-Horizon Latent World-Action Models from Scratch for Real-Time Manipulation

**arXiv**: [2612.29342](https://arxiv.org/abs/2612.29342) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, world-action-model, latent-flow-matching, real-time-control, manipulation, from-scratch, Peking University | **Categories**: cs.AI, cs.RO | **Pages**: 23

**Authors**: Hao Chen; Guodong Lv; Kewei Zhang; Wenbo Huang; Yintianrun Zhang; Daquan Zhou

**Affiliation**: Peking University

**Abstract**

> While robot-use agents (RUAs) generalize broadly across tasks but run slowly, world-action models (WAMs) are better suited for fast, domain-specific execution. Yet recent WAMs rely on multi-billion-parameter pretrained video or vision-language backbones, incurring heavy inference latency that hinders high-frequency closed-loop control on consumer GPUs. To find the most efficient form of a WAM, we present SwiftWAM (and its low-latency asynchronous variant SwiftWAM-Async), a minimal latent flow-matching WAM trained from scratch on frozen compact visual features. At each step, SwiftWAM advances dense near-term and sparse far-horizon slots with a single rolling denoising step and passes only the near-term plan to a language-blind inverse dynamics model (IDM), while natively supporting feature canonicalization and full-episode memory. On RoboTwin 2.0 C2R, SwiftWAM outperforms matched from-scratch baselines across clean, 2D-augmented, and same-trajectory 3D re-rendered protocols, reaching 78.7% average and surpassing several multi-billion pretrained models (including $π_{0.5}$ fine-tuned on the same 3D re-rendered data). Across the LIBERO family, a 0.85B SwiftWAM outperforms all standard-trained pretrained models on natural-language paraphrasing without paraphrase augmentation (80.7%), matches or surpasses the 12.4B Fast-WAM across visual perturbation, relayout, and paraphrase suites, and reaches 97.1% on LIBERO-Para with SwiftWAM-Async. With full-episode history, a 55M-WM SwiftWAM reaches 66.4% on MIKASA-Robo-VLA hidden-cue tasks, outperforming the memory-augmented MME-VLA baseline (21.0%). Deployed on a single RTX 4090, a 0.63B SwiftWAM-Async runs closed-loop at 15-30 Hz, smoothly completing long-horizon manipulation tasks.

**Key findings**

- **Finding**: 0.63B SwiftWAM-Async 在单张 RTX 4090 上以 15-30 Hz 闭环运行；55M 世界模型配完整回合历史在 MIKASA-Robo-VLA 隐藏线索任务达 66.4%，远超 MME-VLA 的 21.0%。
- **Inference**: 世界动作模型无需依赖数十亿参数预训练视频骨干，从零训练于冻结紧凑视觉特征即可在多项基准追平或超越大模型并保持实时控制。
- **Recommendation**: 自建高效 WAM 时采用「稠密近程+稀疏远程」滚动多时域单步去噪，并用完整回合记忆与异步执行在消费级 GPU 上达成高频闭环。

**Key figures**

*Framework - SwiftWAM at a glance. Top: Real-time bimanual tabletop cleanup on COBOT MAGIC driven by a single RTX 4090 (0.63B SwiftWAM-Async). Bottom-left: Compact from-scratch architecture combining froz*

![SwiftWAM: Rolling Multi-Horizon Latent World-Action Models from Scratch for Real-Time Manipulation - framework](res/2612.29342_framework.png)

*Result - Overview of SwiftWAM and SwiftWAM-Async. (a) A frozen-feature rolling multi-horizon world model produces near-term visual plans ˆZnear*

![SwiftWAM: Rolling Multi-Horizon Latent World-Action Models from Scratch for Real-Time Manipulation - result](res/2612.29342_result.png)

**Why this ranks #14**: 从零训练的最小化潜空间流匹配世界动作模型，滚动推进稠密近程与稀疏远程槽位并只做单步去噪，仅把近程计划交给语言盲 IDM；RoboTwin 2.0 C2R 平均 78.7%，0.85B 版 LIBERO-Para 80.7%、异步版 97.1%，55M 世界模型配完整回合记忆在 MIKASA-Robo-VLA 隐藏线索任务 66.4%（基线 MME-VLA 21.0%），0.63B 异步版单卡 RTX 4090 闭环 15-30 Hz。

---

### 15. What Your Policy Cannot See: Robot Data Curation via Observability Estimation

**arXiv**: [2612.29411](https://arxiv.org/abs/2612.29411) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, data-curation, observability, mutual-information, imitation-learning, manipulation, Stanford University | **Categories**: cs.AI, cs.RO | **Pages**: 13

**Authors**: Tian Gao; Zhengxu Yan; Anubha Mahajan; Rohan Tan Bhowmik; Joey Hejna; Dorsa Sadigh; Chelsea Finn

**Affiliation**: Stanford University

**Abstract**

> Robot imitation learning performance depends critically on the quality of demonstration data. Even successful demonstrations may omit action-relevant information, an aspect of data quality that remains underexplored in robot data curation. We introduce FOCUS, an information-theoretic framework for quantifying observability in offline robot demonstrations, defined as the extent to which policy observations contain the action-relevant information needed to determine an appropriate action. Our key idea is to test whether an auxiliary observation provides information about the demonstration action beyond what is contained in the policy observation. We instantiate this idea using conditional mutual information between the auxiliary observation and actions given policy observations. We use the resulting observability scores to rank demonstrations, filter those with low observability, and train imitation learning policies on the retained data. Empirically, our scores generally rank demonstrations in agreement with human observability judgments across two simulated and four real-robot manipulation tasks. Across six manipulation tasks, FOCUS improves closed-loop policy success by an average of 20.5 percentage points over training on the full dataset while retaining only 60% of the demonstrations.

**Key findings**

- **Finding**: 在六个操作任务上，FOCUS 仅保留 60% 的示教数据就使闭环策略成功率较全量数据训练平均提升 20.5 个百分点。
- **Inference**: 「动作相关但策略观测中缺失」的信息缺口是被忽视的数据质量维度，按可观测性过滤优于仅按成功与否筛选示教。
- **Recommendation**: 做示教筛选时，用额外相机视角或同轨迹早期帧作为辅助观测估计条件互信息，优先剔除低可观测性轨迹再训练模仿策略。

**Key figures**

*Framework - Observability in tool insertion. (a) When the insertion region is occluded in the policy’s views, two human demonstrations can pair similar observations with opposite corrections. (b) In a d*

![What Your Policy Cannot See: Robot Data Curation via Observability Estimation - framework](res/2612.29411_framework.png)

*Result - Overview of FOCUS. The auxiliary observation Oaux can be an extra camera view (shown) or an earlier observation from the same trajectory. FOCUS scores each transition by the negative KL dive*

![What Your Policy Cannot See: Robot Data Curation via Observability Estimation - result](res/2612.29411_result.png)

**Why this ranks #15**: 信息论框架 FOCUS 用条件互信息量化离线机器人示教的「可观测性」，即策略观测是否包含决定动作所需信息；以辅助视角或早期帧为参照给示教打分排序，在 2 个仿真与 4 个真机操作任务上排序与人类判断基本一致，六个操作任务上仅保留 60% 示教即令闭环策略成功率平均提升 20.5 个百分点。

---

### 16. Which VLAs Learn a Grasp That Transfers to New Object Positions?

**arXiv**: [2612.21161](https://arxiv.org/abs/2612.21161) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, vla, evaluation, grasp-transfer, out-of-distribution, shortcut-analysis, [unverified] | **Categories**: cs.RO | **Pages**: 9

**Authors**: Zhengcheng Shen; Florian Fleckner; Jiaming Wang; Van Minh Do; Volodymyr Shcherbyna; Huajian Zeng; Jens Lambrecht; Linh Kastner

**Affiliation**: [unverified]

**Abstract**

> Vision-language-action (VLA) models are commonly evaluated end to end, where one policy must locate the target, reach it, grasp it, and complete the task. When such a policy fails under a distribution shift, the final score does not reveal which part of this chain failed. For instance, on the position swap of LIBERO-PRO, eight policies that achieve 96.8 to 100% on LIBERO-Object fall to 0 to 18%, and this collapse does not show whether their grasping ability itself fails to generalize. To isolate this ability, we introduce Sketch, a modular evaluation harness that grounds the target, moves the gripper next to it, and leaves only the grasping stage to the evaluated policy. When only the pick is delegated to the policy, final benchmark task success ranges from 21% to 87%. Moreover, six of the eight policies encode the robot's location more strongly than the target object, which suggests that position-dependent shortcuts contribute to poor transfer. Across models, stronger target-directed motion is associated with higher transfer performance in the harness. For $π_{0.5}$, the transferable grasp is acquired within about two epochs of fine-tuning and can be learned from about five demonstrations per object. A real-robot experiment shows the same pattern, since the policy grasps an object at unseen positions when initialized nearby, even when it fails to reach those positions from the ready pose. Thus, end-to-end failure does not imply failure of the learned grasp skill, and modular evaluation can reveal transferable abilities that conventional benchmarks hide.

**Key findings**

- **Finding**: 八个在 LIBERO-Object 达 96.8-100% 的 VLA 在 LIBERO-PRO 位置交换下跌至 0-18%，而用 Sketch 仅委托抓取时任务成功率为 21%-87%；六个策略对机器人位置的编码强于目标物体。
- **Inference**: 端到端评测的崩塌混入了接近与定位失败，不能等同于抓取技能无法迁移，且多数策略存在依赖位置编码的捷径。
- **Recommendation**: 评估 VLA 迁移能力时用模块化夹具隔离抓取阶段并分析注意力/编码偏差，同时可用每物体约 5 条示教、约 2 个 epoch 的微调激发可迁移抓取。

**Key figures**

*Framework - End-to-end scores cannot show which VLAs learn a grasp that transfers. Top left: one VLA runs every stage, and success is scored only at the end. Bottom left: in SKETCH, the circled object is*

![Which VLAs Learn a Grasp That Transfers to New Object Positions? - framework](res/2612.21161_framework.png)

*Result - Only the pick is handed to the VLA; the rest is identical for every policy. The harness brings the hand close to the circled object, the policy acts until the object is held and has risen 5 cm*

![Which VLAs Learn a Grasp That Transfers to New Object Positions? - result](res/2612.21161_result.png)

**Why this ranks #16**: 模块化评测夹具 Sketch 只把抓取阶段交给被测 VLA：在 LIBERO-Object 上得 96.8-100% 的八个策略在 LIBERO-PRO 位置交换下崩塌到 0-18%，把 pick 隔离后最终任务成功率为 21%-87%；六个策略对机器人位置的编码强于目标物体，且 π0.5 约 2 个 epoch、每物体约 5 条示教即可学会可迁移抓取。

---

### 17. $Σ_0$: From Human Interaction and Motion to Humanoid Loco-Manipulation

**arXiv**: [2612.23701](https://arxiv.org/abs/2612.23701) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, humanoid, loco-manipulation, human-prior, egocentric-video, vla, Harbin Institute of Technology | **Categories**: cs.RO | **Pages**: 10

**Authors**: Zerong Guan; Xuhua Song; Duo Liu; Erxin Guo; Jiaxu Kang; Feifan Wen; Shuo Yang; Weili Guan

**Affiliation**: Harbin Institute of Technology, Shenzhen

**Abstract**

> Humanoid loco-manipulation requires a robot to preserve a hand-object interaction while adapting its whole-body motion across varying initial states. Collecting synchronized whole-body teleoperation demonstrations is costly, yet egocentric videos offer scalable supervision at different action granularities: fine-grained wrist and fingertip trajectories capture object interaction, whereas sparse skeletal motion describes whole-body coordination. This supervision-execution asymmetry motivates learning the two priors separately and coupling them during robot control. We present $Σ_0$, a vision-language-action framework that learns an interaction prior through hand-action prediction and a coordination prior by jointly reconstructing observed skeletal motion and forecasting its future evolution. During robot-supervised post-training, the policy integrates both priors through proprioception-conditioned serial cross-attention, directly predicting robot-native body and hand actions without retargeting human pretraining trajectories. Across six SIMPLE tasks, $Σ_0$ achieves 92.8% success, surpassing the strongest baseline by 8.1 percentage points. With matched UnifoLM robot post-training, $Σ_0$ achieves 83.3% success using 10 task-specific demonstrations per task, versus 75.0% for the variant without human-prior pretraining using 100. These results support data-efficient humanoid control from complementary human priors.

**Key findings**

- **Finding**: Σ0 在六个 SIMPLE 任务上达 92.8% 成功率（超最强基线 8.1 个百分点），匹配机器人后训练下每任务 10 条示教达 83.3%，而无人类先验预训练用 100 条仅 75.0%。
- **Inference**: 把第一视角人类视频的可扩展监督拆为手-物交互与全身协调两个先验分别预训练再耦合，可显著降低人形机器人真机示教需求。
- **Recommendation**: 做人形 loco-manipulation 时，以交互与运动双专家分别预训练并用串行交叉注意力融合，后训练直接预测机器人原生动作用以避免重定向损失。

**Key figures**

*Framework - Overview of Σ0. Human hand-action and skeletal-motion supervision separately establish interaction and whole-body coordination priors. Robot post-training jointly adapts both priors with a u*

![$Σ_0$: From Human Interaction and Motion to Humanoid Loco-Manipulation - framework](res/2612.23701_framework.png)

*Result - Training and architecture of Σ0. (1) The Interaction and Motion Experts are separately pretrained through hand-action token prediction and whole-body motion reconstruction and forecasting. B*

![$Σ_0$: From Human Interaction and Motion to Humanoid Loco-Manipulation - result](res/2612.23701_result.png)

**Why this ranks #17**: 面向人形 loco-manipulation 的 VLA 框架 Σ0：从第一视角人类视频分别学交互先验（手部动作预测）与协调先验（骨骼运动重建+未来预测），机器人后训练阶段用本体感觉条件串行交叉注意力直接预测机器人原生身体与手部动作；SIMPLE 六个任务成功率 92.8%、超最强基线 8.1 个百分点，每任务仅 10 条示教达 83.3%，无人类先验预训练用 100 条仅 75.0%。

---

### 18. Improving Generalist Policies via Contrastive Flow at Test-Time

**arXiv**: [2612.27445](https://arxiv.org/abs/2612.27445) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, test-time-method, flow-matching, vla, distribution-shift, attention-grounding, University of Illinois Urbana-Champaign | **Categories**: cs.CV, cs.RO | **Pages**: 29

**Authors**: Dwip Dalal; Chahit Jain; Aditya Potnis; Paul Pamichev; Yanlin Chen; Svetlana Lazebnik; Unnat Jain

**Affiliation**: University of Illinois Urbana-Champaign; Apple; University of California, Irvine

**Abstract**

> Generalist robot policies often generate actions that follow the action distribution learned in the training scenes, even when the current observation differs. We make an interesting observation: such a policy already localizes the action-relevant visual regions in its text-to-vision attention, yet the generated actions remain under-conditioned on those regions. To ground the actions in these regions, we propose ContrastFlow, a test-time method that needs no additional training and no auxiliary models. ContrastFlow masks the attended visual tokens to obtain a negative reference from the policy itself, and amplifies the contrast between the velocity predictions with and without those tokens during flow integration. We show that ContrastFlow substantially improves the vision-language-action model $π_{0.5}$ and the world action model Cosmos3 on the out-of-distribution tests of LIBERO-PRO and the 120 tasks of RoboLab in simulation. In real-world evaluations across four fine-grained manipulation tasks, our method improves the performance of five models ($π_{0.5}$, MolmoAct2, Anchor-Align, Cosmos3-Edge, and Qwen-GR00T) spanning three architectures while incurring minimal inference overhead. We further show, through a detailed analysis, that ContrastFlow shifts action plans toward the target and reduces their variance by about half. Project Page: contrastflow.github.io

**Key findings**

- **Finding**: 无需额外训练与辅助模型，ContrastFlow 同时改善 π0.5 与 Cosmos3 在 LIBERO-PRO 分布外测试和 RoboLab 120 个任务上的表现，并在真机四任务五种模型上普遍提升且动作方差约减半。
- **Inference**: 通用策略的注意力已定位动作相关区域但动作条件不足，用掩码对照放大速度差异即可把动作拉向目标区域而几乎不增推理开销。
- **Recommendation**: 面对场景分布偏移时，可在现有 flow、VLA 或 WAM 策略上零训练接入注意力掩码对比积分作为轻量测试时增强。

**Key figures**

*Framework - Rollouts under distribution shift. A) Train setup. B) Test setup, with the plate and the ramekin swapped. C) The base policy (π0.5) and ContrastFlow during approach, transport, and placement*

![Improving Generalist Policies via Contrastive Flow at Test-Time - framework](res/2612.27445_framework.png)

*Result - Overview of ContrastFlow. Given the instruction, the flow policy predicts the base velocity v from the observation o and the contrastive velocity v−from o−, in which the most attended visual*

![Improving Generalist Policies via Contrastive Flow at Test-Time - result](res/2612.27445_result.png)

**Why this ranks #18**: 零训练测试时方法 ContrastFlow：掩掉策略文本到视觉注意力最关注的视觉 token 得到自身负参考，在流积分时放大有无这些 token 的速度预测差，使动作落地到任务相关区域；在仿真中提升 π0.5 与 Cosmos3 在 LIBERO-PRO 分布外测试与 RoboLab 120 个任务的表现，真机四个任务上五种模型（三种架构）均提升，动作规划方差约减半。

---

### 19. Scaling Unattended Evolution of Robot-Use Agents in the Real World

**arXiv**: [2612.27471](https://arxiv.org/abs/2612.27471) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, robot-use-agent, self-evolution, hierarchical-agents, asynchronous-reflection, bimanual-manipulation, Zhejiang University | **Categories**: cs.RO | **Pages**: 8

**Authors**: Ting Mao; Bin Qiu; Kai Cheng; Hao Shi; Yiming Meng; Yanming Shao; Yao Mu; Ping Luo

**Affiliation**: Zhejiang University; Kinetix AI; Southeast University; The University of Hong Kong; Shanghai Jiao Tong University

**Abstract**

> Robot-use agents (RUAs) control robots by building and refining programmatic tools and distilling skills from experience, offering a path to continual self-improvement without retraining. In the real world, however, self-evolution faces four bottlenecks: manual scene resets, a single agent overloaded with planning and execution, inference latency that stalls the robot, and synchronous reflection that pauses execution while relying on the acting agent's limited memory. We present COHERE, where an Executor and a Resetter, each with a dedicated planner as System 2, issue anonymized subgoals to a shared System 1 agent on a pipelined, low-latency runtime. Operating through the same System 1, the Resetter arranges scenes, removing human resets while turning restoration into practice. Additionally, COHERE separates reflection from manipulation through an asynchronous Writer-Reviewer loop in the background. By analyzing full episode traces beyond what any acting agent retains in memory, these dedicated agents systematically identify recurring failure modes and inefficiencies to produce targeted, validated skills and composite tools. By separating manipulation strategies from embodiment-specific control, COHERE allows robots with different arm designs to share and build on one another's experience. COHERE operated five robots for over 200 robot-hours and 311 episodes with zero human intervention. Agents on other embodiments consulted 44 of the 51 evolved skills and executed 29 of the 33 evolved tools. With the evolved library, fresh agents completed demanding tasks approaching the hardware limits of bimanual parallel-jaw grippers. Demonstrations are availale at https://hydrofoooil.github.io/COHERE/

**Key findings**

- **Finding**: COHERE 在五台机器人上运行超过 200 机器人小时、311 个回合且零人工干预，其他具身智能体参考了演化出的 51 项技能中的 44 项、执行了 33 个工具中的 29 个。
- **Inference**: 用专用 Resetter 取代人工场景重置、把反思与操作解耦到后台异步 Writer-Reviewer，才能让真机自演化无人化并跨具身共享经验。
- **Recommendation**: 搭建真机自演化系统时，让执行与重置共享底层 Agent 并把操作策略与具身控制分离，由独立后台代理从完整轨迹生成经验证的工具与技能库。

**Key figures**

*Framework - COHERE in the real world. Bimanual robots with different embodiments evolve in parallel with no human resets. Their thoughts merge into one shared library of skills and tools, which keeps grow*

![Scaling Unattended Evolution of Robot-Use Agents in the Real World - framework](res/2612.27471_framework.png)

*Result - Overview of COHERE. On each robot, the System 2 planners of the Executor and the Resetter alternate control over a shared System 1 agent that operates the robot. System 1 calls tools and retri*

![Scaling Unattended Evolution of Robot-Use Agents in the Real World - result](res/2612.27471_result.png)

**Why this ranks #19**: 面向真机双臂操作的自演化机器人使用智能体框架：Executor 与 Resetter 各配独立 System 2 规划器、共享同一 System 1 执行者，Resetter 自动重置场景，异步 Writer-Reviewer 在后台基于完整回合轨迹提炼经过验证的技能与工具；五台机器人运行 200+ 机器人小时、311 个回合零人工干预，其他具身参考了 51 项技能中的 44 项、执行 33 个工具中的 29 个。

---

### 20. GrimoDex: How Far Can Robot-Use Agents Reach in Cross-Embodiment Dexterous Manipulation?

**arXiv**: [2612.28344](https://arxiv.org/abs/2612.28344) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, robot-use-agent, code-as-policy, dexterous-manipulation, cross-embodiment, tactile-feedback, Sharpa Robotics | **Categories**: cs.RO | **Pages**: 12

**Authors**: Wenhui Huang; Tianyu Li; Yuman Gao; Daoyuan Zhu; Jianfei Yang

**Affiliation**: Sharpa Robotics; Nanyang Technological University

**Abstract**

> Recent work has shown that robot-use agents (RUA) can develop policies for gripper-based manipulation through online exploration and recursive self-improvement (RSI). Yet it remains unclear how far RUA can reach in dexterous manipulation across embodiments. A central challenge is that coordinating multiple fingers for stable manipulation requires physical knowledge of each dexterous hand, which varies across embodiments, and inference of contact states that vision alone cannot reliably reveal. To bridge this gap, we present GrimoDex, a physically grounded RUA framework for cross-embodiment dexterous manipulation that follows the code-as-policy (CaP) paradigm. Our key idea is to guide exploration across embodiments with physical knowledge while leveraging tactile feedback to refine policies. GrimoDex combines this knowledge with object-agnostic gestures and robot-agnostic primitives to discover object-centric grasps and accumulate reusable skills across tasks. At test time, the resulting policies run as standalone programs without demonstrations or language model calls. Across all 26 contact-rich bimanual tasks and 12 arm--hand configurations in Bench2Dex, GrimoDex achieves the state-of-the-art success rate of 80.3%, outperforming all the existing vision-language-action models, world action models, and RUA on the leaderboard. Our primary aim, however, is to understand what determines this performance. By tracing policy revisions across trials and conducting targeted ablations, we derive four insights into what enables and limits RUA in dexterous manipulation. At this early stage of RUA research, we hope our findings guide efforts to scale dexterous manipulation for agentic robots with fewer human demonstrations and that our programs can in turn generate demonstrations for cross-embodiment policy learning.

**Key findings**

- **Finding**: 在 Bench2Dex 的 26 个接触密集双臂任务与 12 种臂-手配置上，GrimoDex 取得 80.3% 的当前最佳成功率，超过榜单全部 VLA、WAM 与 RUA。
- **Inference**: 灵巧操作中接触状态无法仅凭视觉可靠推断，需要把各具身手部物理知识与触觉反馈显式注入 code-as-policy 探索循环才能跨具身稳定泛化。
- **Recommendation**: 用机器人使用智能体做灵巧操作时，先积累具身手部物理事实与物体/机器人无关原语，并以触觉信号驱动跨回合策略修订。

**Key figures**

*Framework - Overview of GrimoDex. We ask how far code-as-policy can reach for cross-embodiment dexterous manip- ulation, and what determines the reach. (a) The agent learns the physical facts of the embo*

![GrimoDex: How Far Can Robot-Use Agents Reach in Cross-Embodiment Dexterous Manipulation? - framework](res/2612.28344_framework.png)

*Result - The GrimoDex framework. (a) Agentic exploration: agents explore each task, refine their policy over rounds of trial and observation, discovering object-centric grasps along the way. (b) Physi*

![GrimoDex: How Far Can Robot-Use Agents Reach in Cross-Embodiment Dexterous Manipulation? - result](res/2612.28344_result.png)

**Why this ranks #20**: code-as-policy 式跨具身灵巧操作机器人使用框架：以各具身手部物理知识引导探索、用触觉反馈精化策略，并结合物体无关手势与机器人无关原语积累可复用技能；在 Bench2Dex 全部 26 个接触密集双臂任务、12 种臂-手配置上取得 80.3% 当前最佳成功率，超过榜单上所有 VLA、WAM 与 RUA，并总结四条关于 RUA 能力边界的洞见。

---

### 21. GAF-WAM: Geometry-Aligned Features for Direct Geometric Conditioning within the Action Expert in World Action Models

**arXiv**: [2612.28387](https://arxiv.org/abs/2612.28387) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, world-action-model, geometry-conditioning, vggt, cross-attention, dual-arm, Tsinghua University | **Categories**: cs.RO | **Pages**: 20

**Authors**: Ying Chai; Chenghong Li; Yu Li; Rong Zhang; Yushuo Chen; Kaida Shi; Wei Min; Yebin Liu

**Affiliation**: Tsinghua University; Beihang University; Shadow AI

**Abstract**

> Robotic manipulation requires precise 3D spatial reasoning, yet world action models (WAMs) built on pretrained video generators operate on appearance-centric representations that are poorly matched to the 3D space in which actions are defined. Geometry naturally bridges this gap, but many existing geometry-aware WAMs primarily introduce geometric information through auxiliary supervision on the video backbone, leaving the action expert to access geometric cues indirectly through visual representations rather than direct geometric conditioning. We propose GAF-WAM, a world action model in which geometry serves as an explicit interface between future prediction and action generation. A frozen VGGT encodes current geometry, while a lightweight Geometry Adapter maps predictive video features to future geometric features; both directly condition the action expert through parallel cross-attention. GAF-WAM achieves average success rates of 99.15% on LIBERO and 92.37% on RoboTwin 2.0, and ablations show that both geometric anchoring and action-driven adaptation contribute. Real-world dual-arm experiments further show effective manipulation as spatial relationships evolve.

**Key findings**

- **Finding**: GAF-WAM 在 LIBERO 与 RoboTwin 2.0 上平均成功率分别达 99.15% 与 92.37%，消融表明几何锚定与动作驱动适配都对性能有贡献。
- **Inference**: 相比仅在视频骨干上加几何辅助监督，把当前与预测几何特征直接作为动作专家并行交叉注意力输入，能更有效弥补外观表征与 3D 动作空间错配。
- **Recommendation**: 构建几何感知世界动作模型时，用冻结几何基础模型提供当前几何锚点、轻量适配器预测未来几何，并以并行交叉注意力同时注入动作专家。

**Key figures**

*Framework - Overview of GAF-WAM. (a) Observed geometry from a frozen VGGT and future geometry predicted from video-expert features by a Geometry Adapter directly condition the action expert via parallel*

![GAF-WAM: Geometry-Aligned Features for Direct Geometric Conditioning within the Action Expert in World Action Models - framework](res/2612.28387_framework.png)

*Result - Comparison of GAF-WAM with representative geometry-enhanced policies. Spatial Forcing [18] aligns VLM visual features with VGGT [36] features of current observations, while WAM4D [21] superv*

![GAF-WAM: Geometry-Aligned Features for Direct Geometric Conditioning within the Action Expert in World Action Models - result](res/2612.28387_result.png)

**Why this ranks #21**: 让几何成为未来预测与动作生成的显式接口：冻结 VGGT 编码当前几何，轻量 Geometry Adapter 把预测视频特征映射到未来几何特征，二者通过并行交叉注意力直接条件化动作专家；LIBERO 平均成功率 99.15%、RoboTwin 2.0 92.37%，消融显示几何锚定与动作驱动适配均有贡献，真机双臂实验有效。

---

### 22. WISP: Dexterous Manipulation Policies from Scratch via Weight Space Programming

**arXiv**: [2612.29333](https://arxiv.org/abs/2612.29333) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, weight-space-programming, vlm-agent, dexterous-hand, gradient-free, in-hand-manipulation, University of Michigan | **Categories**: cs.RO | **Pages**: 6

**Authors**: Ziqian Wang; Haoyang Wu; Fan Yang; Dmitry Berenson

**Affiliation**: University of Michigan; Samsung Research America

**Abstract**

> Can a vision-language model (VLM) use its knowledge of a task to control a dexterous hand without being queried at every control step? We introduce WISP (Weight-space Iterative Synthesis of Policies), in which a VLM designs a small neural network and writes its weights from scratch. During each rollout, the network controls the hand using joint and tactile feedback. Between rollouts, the VLM reviews camera images and sensor traces to revise the policy without gradients, demonstrations, rewards, or success labels. In simulation, WISP used at most 32 rollouts per task and achieved success rates within 2.5 percentage points of those of proximal policy optimization on all three tasks, which required tens of thousands of rollouts. On real hardware, WISP developed policies for six tasks in 2--13 rollouts (3.3--20 minutes) per task, with three policies succeeding in all 30 evaluation runs.

**Key findings**

- **Finding**: 仿真中 WISP 每任务最多用 32 个回合就达到与需数万回合的 PPO 相差 2.5 个百分点以内的成功率；真机六任务在 2-13 回合（3.3-20 分钟）内学出策略，三个策略 30 次评测全成功。
- **Inference**: 让视觉语言模型在权空间直接合成并迭代闭环神经策略，可绕开强化学习的海量交互与梯度训练，在真实灵巧手上实现少回合手内操作学习。
- **Recommendation**: 需快速为特定灵巧手定制控制器时，可让 VLM 在数值沙箱中写权重、运行中仅靠网络以关节与触觉反馈控制，并依据相机与传感器轨迹迭代修订。

**Key figures**

*Framework - Six tasks on a real dexterous hand. A VLM agent writes the weights of a neural policy that controls the hand. The agent developed each policy from scratch in 2–13 rollouts (3.3–20 minutes) on*

![WISP: Dexterous Manipulation Policies from Scratch via Weight Space Programming - framework](res/2612.29333_framework.png)

*Result - WISP for screwdriver turning. Between rollouts, the VLM agent uses a numerical sandbox to design the policy network and compute its weights. During a rollout, the network alone controls the ha*

![WISP: Dexterous Manipulation Policies from Scratch via Weight Space Programming - result](res/2612.29333_result.png)

**Why this ranks #22**: VLM 直接设计小型策略网络并由数值沙箱写出权重，回合之间只看相机图像与传感器轨迹修订，不用梯度、示教、奖励或成功标签；仿真中每任务最多 32 个回合即达与需数万回合的 PPO 相差 2.5 个百分点以内的成功率，真机六任务每任务 2-13 回合（3.3-20 分钟）学出策略，三个策略在全部 30 次评测运行中成功。

---

### 23. Metamorphysics: A GPU Physics Engine for Real2Sim2Real Robotics

**arXiv**: [2612.29337](https://arxiv.org/abs/2612.29337) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, physics-engine, gpu-simulation, real2sim2real, digital-twin, cuda-ppo, NVIDIA | **Categories**: cs.RO | **Pages**: 24

**Authors**: Erwin Coumans; Eric Heiden; Stan Birchfield

**Affiliation**: NVIDIA

**Abstract**

> Metamorphysics (MMP) is a GPU physics engine for real-to-sim modeling, policy training in simulation and sim-to-real transfer. It combines Bullet 4, the next generation of Bullet Physics, with articulated dynamics from the Tiny Differentiable Simulator and supports analytical and neural solvers. MMP runs a calibrated digital twin alongside a real robot. The twin tracks the robot and objects online, comparing observed and predicted motion to reveal gaps between simulation and reality. The robot can preview policies and select camera views to recover the pose of an occluded part. Under simulated occlusion, active viewing reduced median translation error from 21.9 to 1.08 mm. From one snapshot of an AgileX Piper cell with NIST Task Board 1, we ran 4,096 parallel rollouts of a gear-lifting policy. In a half-speed open-loop replay, the arm reproduced a regrasp predicted in an earlier preview. A prototype bridge connects the Piper simulation to RoboSimStudio. By replacing PyTorch PPO with custom CUDA PPO, we capture the CUDA physics engine, CUDA environment and PPO updates in a single CUDA graph. On one RTX 5090, training throughput increased by at least an order of magnitude on three tasks. The speedup over MuJoCo Warp + PyTorch PPO was 15.0x for Unitree Go2 locomotion. Against Isaac Lab + PyTorch PPO, speedups were 20.3x for NVIDIA Dex lifting with matched network widths and 10.2x for Wuji Hand 2 cube reorientation. In MMP, simulations can morph along a continuum of cost and fidelity during training and inference. A physics curriculum can vary the level of detail, tune solver iteration counts, switch solvers or combine analytical and neural models. In single-seed trials, our curricula cut training-loop time by 35.4% on MicroDuck and 11.1% on Wuji Hand 2 compared with using the final physics throughout. We also compare direct state prediction with iterative learned optimization using NeDO.

**Key findings**

- **Finding**: 用自定义 CUDA PPO 把物理引擎、环境与 PPO 更新捕获进单个 CUDA 图后，单张 RTX 5090 上 Go2 运动任务较 MuJoCo Warp+PyTorch PPO 加速 15.0 倍，Dex 举升较 Isaac Lab+PyTorch PPO 加速 20.3 倍。
- **Inference**: 将高保真含接触数字孪生、可微/神经求解器与端到端 GPU 训练统一在一个引擎内，可让 real2sim2real 在保真度与训练吞吐间连续调谐。
- **Recommendation**: 做 sim-to-real 大规模并行训练时，可把物理+环境+PPO 图化到单卡 CUDA，并用数字孪生在线比对观测与预测运动定位 sim-real 差距、用主动视角恢复遮挡部位位姿。

**Key figures**

*Result - The digital twin uses camera observations and joint measurements to estimate the state of the cell. Before a motion, the twin can preview the policy or evaluate a new camera view. During the m*

![Metamorphysics: A GPU Physics Engine for Real2Sim2Real Robotics - result](res/2612.29337_result.png)

**Why this ranks #23**: GPU 物理引擎，融合 Bullet 4 与 Tiny Differentiable Simulator 关节动力学并支持解析与神经求解器，可运行与真机并行的校准数字孪生；主动视角把模拟遮挡下平移误差中位数从 21.9 mm 降至 1.08 mm，单张 RTX 5090 上 CUDA 图化自定义 PPO 相比 MuJoCo Warp+PyTorch PPO 在 Go2 运动任务快 15.0×，相比 Isaac Lab+PyTorch PPO 在 Dex 举升与 Wuji Hand 2 立方体重定向快 20.3× 与 10.2×。

---

### 24. EgoCraft: A Recipe for Turning Human Experience into Robot Skills

**arXiv**: [2612.29351](https://arxiv.org/abs/2612.29351) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, egocentric-video, vla-pretraining, human-to-robot, data-pipeline, embodied-grounding, [unverified] | **Categories**: cs.RO | **Pages**: 39

**Authors**: Yan Huang; Linqing Zhong; Yang Zhao; Yingqiao Wang; Xinyue Zhang; Yuan Xu; Ziyu Xiong; Jing Wu; Renxue Wan; Bingcheng Peng; Aogelijiang Niyazi; Daizhen Lv

**Affiliation**: [unverified]

**Abstract**

> Egocentric human videos capture everyday manipulation at scale, providing diverse interactions and environmental contexts for robot policy learning. However, unlike robot teleoperation data, they lack reliable action labels and differ in visual perspective and end-effector kinematics. Hence, careful design is required to harness the full potential of egocentric data. In this work, we investigate how to comprehensively incorporate egocentric data to effectively transfer human experience into robot skills. To begin with, we devise an automated data processing pipeline, which transforms raw recordings into a comprehensive training corpus spanning multiple dimensions of supervision: visual sequences capturing environmental dynamics, diverse visual question answering (VQA) pairs supporting semantic understanding and embodied grounding, and reliable action trajectories representing manipulation behaviors. Building on this pipeline, we introduce EgoCraft, a vision-language-action (VLA) model pre-trained on over 100,000 hours of egocentric human videos. A unified architecture is designed to enable joint, end-to-end learning of visual dynamics, language grounding, and manipulation from these heterogeneous data sources. Then, we perform extensive simulation and real-world evaluations, covering zero-shot transfer, few-shot adaptation, long-horizon execution, and dexterous manipulation. EgoCraft achieves 58.56% average success rate on RoboCasa365 and 87.08% on RoboCasa GR1 Tabletop, demonstrating the effectiveness of our approach. Moreover, detailed ablation studies are conducted to further evaluate the contributions of visual prediction and embodied grounding, as well as the effects of action supervision quality and representation granularity. These findings provide empirical guidance, from supervision design to training strategy, for effective use of egocentric data.

**Key findings**

- **Finding**: EgoCraft 预训练语料含超过 10 万小时第一视角人类视频与 33.18M 条 VQA 对，在 RoboCasa365 与 RoboCasa GR1 Tabletop 上分别达 58.56% 与 87.08% 平均成功率。
- **Inference**: 把第一视角视频加工成视觉动态预测、具身定位 VQA 与动作轨迹三类异构监督做联合预训练，可同时缓解人类视频缺少可靠动作标签及视角/末端运动学差异问题。
- **Recommendation**: 拥有大规模第一视角人类数据时，先建自动化多监督语料管线再端到端联合预训练，并重点消融视觉预测与具身定位目标的贡献。

**Key figures**

*Framework - EgoCraft turns human experience into transferable robot skills. Left: Our raw data sources consist of egocentric human videos, a limited amount of real-robot data, and publicly available dat*

![EgoCraft: A Recipe for Turning Human Experience into Robot Skills - framework](res/2612.29351_framework.png)

*Result - The EgoCraft pre-training corpus combines over 100K hours of egocentric data and 33.18M VQA pairs generated from our automated data processing pipeline. Top: we present the scale of each dat*

![EgoCraft: A Recipe for Turning Human Experience into Robot Skills - result](res/2612.29351_result.png)

**Why this ranks #24**: 在超过 10 万小时第一视角人类视频与 33.18M 条 VQA 对上预训练的统一 VLA，自动化管线把原始录像转成视觉动态序列、支持语义理解与具身定位的 VQA 及可靠动作轨迹并端到端联合学习；在 RoboCasa365 取得 58.56% 平均成功率，在 RoboCasa GR1 Tabletop 达 87.08%。

---

### 25. "Subtask Is All You Need" (and some more): A Subtask-Conditioned Control DiT for Robot Manipulation on VLABench

**arXiv**: [2612.20742](https://arxiv.org/abs/2612.20742) | **Score**: 8.1 (relevance 9 x 0.7 + quality 6 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, subtask-planning, flow-matching, vlm-planner, vlabench, modular-pipeline, ragento.ai | **Categories**: cs.RO | **Pages**: 10

**Authors**: Amrit Lal Singh; Smarak Kanjilal

**Affiliation**: ragento.ai

**Abstract**

> Manipulation needs two different capabilities: knowing what objects are and what an instruction asks for, and moving a gripper precisely in a closed loop. Vision-language-action models get both from one large network fine-tuned end to end, and agentic systems keep a frontier language model inside the loop of every task. We separate the two. A frontier vision-language model, prompted with a short library of training examples, does the knowledge work once per episode: from the first image and the instruction it writes a typed plan whose subtasks each name a step kind, an object and a destination, and never a coordinate. Perception assembled from existing models (Depth Anything 3, SAM 3, LLMDet and CoTracker3) binds each name to a 3-D position. A flow-matching controller, Control DiT, does the action work from frozen C-RADIOv4 image features and SigLIP 2 text features, predicting end-effector poses rather than joint angles, which may let one controller learn from the demonstrations of other robots. It executes one subtask at a time and never sees the original instruction, while rules on the robot's state decide when each subtask ends. Nothing outside the controller is trained or fine-tuned: the controller has about 0.3 B trained parameters on its test-time path and was trained on a single GPU, next to about 4.1 B frozen parameters of encoders and perception models used as released. Because the large model is called once, planning costs about 0.015 USD per episode and never stalls the 10 Hz control loop. On all 2,460 VLABench test episodes the system succeeds in 70.3%, a new state of the art, 7.8 points (12.5% relative) above the previous best published result, reached with about 0.3 B trained parameters, and it is highest on three of the five tracks, by the widest margin on cross-category.

**Key findings**

- **Finding**: 系统仅训练约 0.3B 参数的 Control DiT，其余约 4.1B 规划与感知模型全部冻结使用；在全部 2,460 个 VLABench 测试回合上成功率达 70.3%，较此前最佳高 7.8 个百分点。
- **Inference**: 把 VLM 限制为每回合一次输出带类型无坐标的子任务接口，可让大模型远离控制环、成本约 0.015 美元/回合，同时让小型流匹配控制器专注闭环动作精度。
- **Recommendation**: 构建操作策略时可将指令解析与动作执行解耦：用 VLM 产出子任务步骤语法并由现成感知绑定 3D 坐标，再用冻结基础特征的 Control DiT 逐子任务闭环执行。

**Key figures**

*Framework - RageVLA 2.0. A hosted vision-language model writes the plan once per episode. A step grammar expands each step into subtasks. Perception, built from existing models, binds the names to start p*

!["Subtask Is All You Need" (and some more): A Subtask-Conditioned Control DiT for Robot Manipulation on VLABench - framework](res/2612.20742_framework.png)

*Result - colours every model in the system by whether we train it. Exactly one is trained: Control DiT. The hosted planner, the four perception models and the two encoders are used as released. The inte*

!["Subtask Is All You Need" (and some more): A Subtask-Conditioned Control DiT for Robot Manipulation on VLABench - result](res/2612.20742_result.png)

**Why this ranks #25**: 分离知识工作与动作工作：前沿 VLM 每回合仅从首帧与指令写一次带类型、不含坐标的子任务计划，现成感知模型绑定 3D 位置，由约 0.3B 可训练参数的流匹配 Control DiT 逐子任务预测末端位姿（其余约 4.1B 参数冻结，规划约 0.015 美元/回合、不阻塞 10 Hz 控制环）；VLABench 全部 2,460 个测试回合成功率 70.3%，较此前最佳高 7.8 个百分点（相对 12.5%）。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- world_embodied axis final count: 25
- Wild-cards in this axis: 0
- Figure assets: 2026-12-18/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-18_world_embodied_entry.md`.
