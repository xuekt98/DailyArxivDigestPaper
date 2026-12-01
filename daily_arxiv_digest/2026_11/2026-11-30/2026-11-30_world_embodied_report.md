# Mine Arxiv Daily Digest - 2026-11-30 (具身智能与世界模型 Axis, 20 papers)

**Generated**: 2026-12-01 18:41 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-11-26,2026-11-27 (announced 2026-11-30 01:00 UTC)

**Batch window**: 2026-11-25T19:00:00Z .. 2026-11-27T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: world_embodied (20 papers, base 15, cap 20)

**Directions**: world_model (7), embodied_ai (13)

**Selection**: 20 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 世界模型、学习型模拟器与具身智能，含移动操作、人形控制、触觉反射、VLA 策略与面向具身任务的强化学习

**Wild-card**: 0 篇 —— world_model 69 篇、embodied_ai 259 篇够格候选都远超本轴 20 个席位，本轴已撞到 axis 上限 20，且有 5 篇 rel≥9 因上限落选，没有启用任何补位名额。

本轴 20 篇撞到上限，world_model 停在基准 7，embodied_ai 吃到 13（基准 8）——多出的 5 个名额全部由 embodied_ai 吸收，因此该 direction 有 5 篇 rel≥9 落选。本轮这一轴的主线是「世界模型变成动作先验」：Dianjing 冻结 33B 视频基座只训 0.34% 参数、GroundedDream 用可微 critic 对齐物理动力学后做 model-based RL，而 embodied_ai 侧则用 PROVE、TRIAGE 与 ε̃ 发现的扩散偏置给这条路做体检。

---

## 世界模型与学习型模拟器 · `world_model` (7 papers)

7 篇把世界模型从「预测画面」改造成「提供动作先验」。Dianjing 最有代表性：冻结 MiniMax H3 这个 33B 视频基座，只训 0.34% 参数且把训练集中在高噪声层，用约 65 小时机器人视频就得到 action-conditioned 世界模型；GroundedDream 走另一条路——在预测潜空间学一个可微 critic 区分自身多 chunk rollout 与参考 rollout，对齐后做 model-based RL，真机成功率比初始 SFT 策略高 20.0 个百分点。其余五篇解决跑得动与可控：CompactWAM 用 Dynamic Forcing 学稀疏动态表征，推理只需单次视觉前向，LIBERO 98.4%、只用 9.2% 稠密 token 预算；ShowNow 提前准备 1 到 8 个动作未来，5B 模型单卡 H100 维持 480p@16fps，输入到显示延迟从 620 ms 降到 208 ms；EponaX 在 NAVSIM v1 拿到 92.5 PDMS，实车 10 Hz 跑约 240 km 仅每 100 km 接管 3 到 5 次；OnCue 把骑车人场景碰撞率从 59.1% 压到 5.5%。

### 1. Most of the Way There: Turning a Strong Video Prior into an Action-Conditioned World Model

**arXiv**: [2611.34435](https://arxiv.org/abs/2611.34435) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, action-conditioned-world-model, video-prior-adaptation, flow-matching, robot-manipulation, worldoracle, UC San Diego | **Categories**: cs.AI, cs.CV | **Pages**: 11

**Authors**: Zanyi Wang; Xia Chen; Liu Liu; Xianglong Guo; Dengyang Jiang; Haodong Li; Tingyang Xiao; Wenhao Hu; Zhizhong Su

**Affiliation**: UC San Diego; Horizon Robotics; Nanjing University; HKUST; Zhejiang University

**Abstract**

> Modern video generators excel at producing visually plausible futures guided by text and image prompts. Yet their emphasis on semantic plausibility does not guarantee fidelity to the physical consequences of specific actions. Action-conditioned world models (ACWMs), in contrast, aim to simulate how the world responds to robot actions, enabling scalable policy evaluation and improvement without costly real-world rollouts. The challenge is not merely to generate a plausible future, but to predict what follows from a specific physical action. As video priors grow stronger, we ask how little adaptation is truly needed to bridge this gap. We introduce Dianjing, a minimal recipe that preserves and unlocks the capabilities of strong video priors through unified physical action conditioning, training concentrated at the high noise levels where motion and layout, and thus the consequences of actions, are decided, and native history conditioning. Built upon MiniMax H3, a 33B video foundation model, Dianjing freezes the pretrained backbone and trains only 0.34% of its parameters using approximately 65 hours of robot video across two embodiments, without additional robot-specific pretraining or camera calibration. Controlled ablations show that where training is allocated across noise levels matters more than how actions enter the network. On WorldOracle, which evaluates predictions against paired real-world executions, Dianjing achieves the best scores on four of the five evaluation tracks and ranks second on AgiBot-Long. Our findings suggest that strong video priors already bring us most of the way to world modeling; lightweight physical action grounding can unlock their potential for real-world prediction.

**Key findings**

- **Finding**: Dianjing 冻结 MiniMax H3 这套 33B 视频基础模型，只训练 0.34% 参数、用约 65 小时覆盖两个本体的机器人视频，在 WorldOracle 上五条评测轨道中四条第一（AgiBot-Core 73.48、YAM-Core 70.71、Policy 64.25），AgiBot-Long 排第二。
- **Inference**: 消融显示把训练预算集中在高噪声层级比动作如何进入网络更关键，说明瓶颈在动作接地而非先验容量。
- **Recommendation**: 复用预训练视频先验做机器人世界模型时，优先在高噪声段加帧对齐的动作监督，不要先去改动作注入结构。

**Key figures**

*Framework - Most of the way there: from rich video priors to action-grounded prediction. (a) Modern video generators exhibit rich visual and semantic capabilities acquired through large-scale pretrainin*

![Most of the Way There: Turning a Strong Video Prior into an Action-Conditioned World Model - framework](res/2611.34435_framework.png)

*Result - Dianjing: minimal adaptation of a strong video prior for action-conditioned world modeling. Starting from an initial observation and native text conditioning, we retain the frozen video prio*

![Most of the Way There: Turning a Strong Video Prior into an Action-Conditioned World Model - result](res/2611.34435_result.png)

**Why this ranks #1**: 在 33B 视频基础模型上只训练 0.34% 参数、用约 65 小时两种本体的机器人视频，就在 WorldOracle 五条评测轨道中拿到四条第一（AgiBot-Core 73.48、YAM-Core 70.71、Policy 64.25），是轻量动作接地路线的标杆，故排本 direction 首位。

---

### 2. GroundedDream: Aligning Physical Dynamics in World Models for Policy Optimization

**arXiv**: [2611.36926](https://arxiv.org/abs/2611.36926) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-model-post-training, physical-dynamics-alignment, model-based-rl, wasserstein-critic, vla-policy-optimization, Hong Kong University of Science and | **Categories**: cs.RO | **Pages**: 26

**Authors**: Hui Liu; Fangqi Zhu; Junhao Li; Xiaoyi Pang; Huang Jiarui; Zhuo Han; Yue Lin; Ying Chen; Hongrui Yin; Xuanzhi Feng; Jie Zhang; Song Guo

**Affiliation**: The Hong Kong University of Science and Technology; The Chinese University of Hong Kong, Shenzhen

**Abstract**

> Generative world models hold great promise for scalable robot policy evaluation and optimization in imagined environments. However, their pixel-level training objectives emphasize appearance, so rollouts often look realistic but mispredict the outcomes of actions, especially when errors unfold across multiple video chunks. We introduce GroundedDream, a post-training framework for video world models based on Physical Dynamics Alignment (PDA). Instead of comparing rollouts in pixel space, PDA learns a conditional critic in a predictive latent space that distinguishes the model's own multi-chunk rollouts from reference rollouts. Because the critic is differentiable, the world model can directly minimize the Wasserstein distance estimated by the critic, aligning all chunks of a rollout jointly while flow matching preserves visual fidelity. The aligned model then serves as an imagined environment for policy evaluation and model-based reinforcement learning (RL) of vision-language-action models (VLAs) and world action models (WAMs). Experiments in simulation and on four real-robot tasks show that GroundedDream (1) improves both the physical correctness and the visual quality of long-horizon predictions, (2) evaluates policies more accurately, and (3) yields better policies from model-based RL than other world models, improving real-robot success by 20.0 percentage points over the initial supervised fine-tuned (SFT) policy.

**Key findings**

- **Finding**: GroundedDream 在冻结 V-JEPA 2 编码器的潜空间里训练条件 critic 估计 Wasserstein 距离，联合对齐整段 K-chunk rollout；模型式 RL 得到的策略在实机上比初始 SFT 策略高 20.0 个百分点，比 Unaligned 世界模型里的 RL 高 12.0 个百分点。
- **Inference**: 像素级训练目标只能保证外观真实，把 critic 放到预测潜空间才能把动作后果错这一类误差变成可优化信号。
- **Recommendation**: 想用世界模型评估策略时，先保证 rollout 的物理正确性再做排序，并考虑用潜空间 critic 做后训练对齐。

**Key figures**

*Result - Overview of GroundedDream. (a) Physical Dynamics Alignment. A conditional critic aligns generated and reference K- chunk trajectories in the latent space of a frozen V-JEPA 2 encoder under m*

![GroundedDream: Aligning Physical Dynamics in World Models for Policy Optimization - result](res/2611.36926_result.png)

**Why this ranks #2**: 在冻结的 V-JEPA 2 潜空间里学可微 critic 估计 Wasserstein 距离，让视频世界模型的多段 rollout 物理结果对齐参考，再作为想象环境做模型式 RL，实机成功率比初始 SFT 策略高 20.0 个百分点，是世界模型反哺策略优化的典型工作。

---

### 3. OnCue: Generating Safety-Critical Driving Scenarios under Occlusion with Temporal Control

**arXiv**: [2611.33439](https://arxiv.org/abs/2611.33439) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, driving-scenario-generation, occlusion-timing, planner-evaluation, safety-critical, waymo-open-motion, Korea Advanced Institute of Science & | **Categories**: cs.CV, cs.RO | **Pages**: 27

**Authors**: Kailang Ma; Li Song; Weining Ren; Zirui Li; Xianjie Dai; Jingguang Li; Zuyi Guo; Benwang Chen; Heye Huang

**Affiliation**: Korea Advanced Institute of Science & Technology; Zhijia Technology; The Chinese University of Hong Kong; Nanyang Technological University

**Abstract**

> Occluded hazards challenge autonomous driving because visibility timing determines available avoidance actions. Existing scenario generators control hazard motion without jointly specifying exposure and reference-contact times. We propose OnCue, a framework that generates safety-critical encounters in real driving logs with these temporal conditions. Scene geometry provides hidden starts and timed waypoints for pedestrian, cyclist, and vehicle trajectory generation. An offline response oracle labels encounters as Reactive (avoidable after exposure) or Anticipatory (avoidable only with earlier visibility) and stores safe maneuvers as training demonstrations. On the Waymo Open Motion Dataset, 90.1-96.6% of valid trajectories meet both requested times within +/-0.2 s. OnCue matches the requested reaction window between them in 92.8% of shared vehicle requests versus at most 42.1% for adapted adversarial generators. Across matched cyclist encounters, longer windows lower PDM-Closed collision from 59.1% to 5.5%, while the learned planner LatentDriver shows the opposite trend. OnCue demonstrations reduce LatentDriver target collision by 54.8 points on held-out Reactive tests, but reduce overall no-target progress by 12.7 m. These results highlight the value of temporal control for evaluating and improving planners under occlusion.

**Key findings**

- **Finding**: 在 Waymo Open Motion 数据集上，OnCue 有 90.1–96.6% 的有效轨迹同时满足两个请求时刻、误差在正负 0.2 s 内；共享车辆请求中 92.8% 复现了指定反应窗口，改编后的对抗式生成器最多只到 42.1%。
- **Inference**: 匹配骑行者场景时更长的反应窗口把 PDM-Closed 碰撞率从 59.1% 降到 5.5%，说明遮挡下的安全性主要由可见时机而非轨迹几何决定。
- **Recommendation**: 评测遮挡场景的规划器要按反应窗口分层构造，并注意这类演示虽让目标碰撞降 54.8 点，却让无目标行驶进展少了 12.7 m。

**Key figures**

*Framework - OnCue controls when a hidden hazard becomes visible. (a) Two requests with the same reference contact and requested reaction windows W ∗= 2.0 s and 0.5 s. (b) Target and ego speeds under the*

![OnCue: Generating Safety-Critical Driving Scenarios under Occlusion with Temporal Control - framework](res/2611.33439_framework.png)

*Result - OnCue framework. Timed conditions guide generation, followed by response labeling and planner evaluation.*

![OnCue: Generating Safety-Critical Driving Scenarios under Occlusion with Temporal Control - result](res/2611.33439_result.png)

**Why this ranks #3**: OnCue 把障碍何时可见变成可控条件，在 Waymo Open Motion 上 90.1–96.6% 的有效轨迹能把两个请求时刻对齐到正负 0.2 s 内，共享车辆请求的反应窗口匹配率 92.8%，远高于改编对抗式生成器最多 42.1%，是可按时间轴取样的驾驶仿真方案。

---

### 4. Dynamic Forcing: Learning Action-Grounded Sparse Dynamic Representations with Dense Future Guidance for World Action Models

**arXiv**: [2611.33799](https://arxiv.org/abs/2611.33799) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-action-model, sparse-dynamic-tokens, action-grounded-representation, dense-future-guidance, token-efficiency, Shanghai Jiao Tong University | **Categories**: cs.CV, cs.RO | **Pages**: 19

**Authors**: Ziqiang Li; Shisheng Chen; Yunnan Wang; Wenyao Zhang; Zili Lin; Yuyang Zhang; Xudong Yang; Fangzhuo Jin; Chenyu Zhou; Wenjun Zeng; Xin Jin

**Affiliation**: Shanghai Jiao Tong University; Columbia University; Nanjing University; Eastern Institute of Technology, Ningbo; Beijing Zhongguancun Academy

**Abstract**

> World action models (WAMs) support robot control through visual prediction, but dense future modeling repeatedly encodes static context already available in the current observation, while action-relevant changes are often spatially sparse. We study sparse dynamic representation learning, retaining the current observation as a contextual anchor and using a small set of compact dynamic tokens to represent anticipated changes. We develop CompactWAM, a sparse-dense joint predictive framework that enables sparse representation learning within a video-supervised shared backbone, without requiring a reconstruction objective for the sparse pathway. Since a limited token budget alone does not specify which information to retain, we introduce Dynamic Forcing, which pairs direct action supervision with privileged dense future guidance to promote action relevance and dynamic fidelity. While action prediction gradients directly drive compact tokens to capture control-relevant cues, dense future guidance further shapes them via action functional guidance that matches sparse and dense contributions to the action expert, and dynamics-aware distribution matching, which aligns temporal relational changes relative to a static reference. At inference, a single visual forward pass encodes current observations and compact dynamic tokens for action generation, eliminating dense future modeling. CompactWAM achieves 98.4\% success on LIBERO and 77.9\% on LIBERO-Plus, retaining respective success rates of 98.3\% and 76.6\% with only 9.2\% of the dense future token budget. Evaluations on RoboTwin~2.0 and real-world manipulation further demonstrate the effectiveness of the learned sparse predictive representations.

**Key findings**

- **Finding**: CompactWAM 在 LIBERO 上成功率 98.4%、LIBERO-Plus 77.9%；把预测上下文压到密集未来 token 预算的 9.2% 后仍保留 98.3% 与 76.6%，推理时单次视觉前向就完成动作生成。
- **Inference**: 稀疏 token 预算本身不指定该留什么，直接动作监督加特权密集未来引导共同把紧凑 token 推向控制相关信息。
- **Recommendation**: 部署世界动作模型时先把密集未来 token 砍到一成左右做成本收益拐点测试，再决定是否保留完整未来建模。

**Key figures**

*Framework - Sparse dynamic representation learning via Dynamic Forcing. (a) Dense future modeling repeatedly encodes static context already present in the current observation, whereas action-expert atte*

![Dynamic Forcing: Learning Action-Grounded Sparse Dynamic Representations with Dense Future Guidance for World Action Models - framework](res/2611.33799_framework.png)

*Result - Overview of Our Method. (a) CompactWAM jointly learns dense futures and sparse dynamic representations within a video- supervised shared backbone, where direct action supervision (LD*

![Dynamic Forcing: Learning Action-Grounded Sparse Dynamic Representations with Dense Future Guidance for World Action Models - result](res/2611.33799_result.png)

**Why this ranks #4**: CompactWAM 只用密集未来 token 预算的 9.2% 就保住 LIBERO 98.3% 与 LIBERO-Plus 76.6% 的成功率，推理时单次视觉前向即可出动作，是稀疏动态表示加密集未来引导的完整配方，故排世界模型侧靠前。

---

### 5. ShowNow: Fine-Grained Speculative Streaming for Responsive World Models

**arXiv**: [2611.34693](https://arxiv.org/abs/2611.34693) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, speculative-streaming, interactive-world-model, latency-optimization, single-latent-commitment, viidoom, Show Lab | **Categories**: cs.CV | **Pages**: 23

**Authors**: Yiren Song; Guian Fang; Mike Zheng Shou

**Affiliation**: Show Lab, National University of Singapore

**Abstract**

> Interactive world models must generate video continuously while responding promptly to user actions. Real-time throughput alone leaves input latency unresolved: coarse generation blocks delay action updates, and generation after input adds work to the response path. We introduce ShowNow, a fine-grained speculative streaming framework that uses computation available during playback to prepare action-conditioned futures before input arrives. Single-latent commitment enables frequent decisions, while configurable preparation covers one to eight actions. We construct a matched multi-future dataset to train alternative continuations from a common state; shared-history tree execution and fused commitment make their preparation efficient. On a single H100, our 5B model sustains 480p generation at 16 fps with eight prepared futures. In ViZDoom, the complete ShowNow deployment reduces median input-to-display latency from 620 to 208 ms relative to the native-block SolarWM-FT deployment. Matched-policy experiments reduce restart empty ticks from 1.56% to 0.09% (94%) and improve on-time responses to action changes. These results establish complementary roles for fine-grained commitment and advance preparation, with measured trade-offs in visual fidelity and long-horizon consistency. ShowNow turns playback-time computation into responsive visual interaction. Project: https://github.com/showlab/ShowNow.

**Key findings**

- **Finding**: ShowNow 在单张 H100 上让 5B 模型维持 480p、16 fps 并预置八条未来分支；ViZDoom 中输入到显示的中位延迟由原生分块 SolarWM-FT 的 620 ms 降到 208 ms，P90 从 983 ms 降到 345 ms。
- **Inference**: 单潜变量提交让决策点变密、提前准备把生成挪到输入之前，两者叠加才把尾延迟一起压住，重启空帧同时从 1.56% 降到 0.09%。
- **Recommendation**: 搭交互式世界模型时先量输入到显示而不只是吞吐，并用播放期空算力预生成候选未来来换响应速度。

**Key figures**

*Framework - Prepare before input for responsive world-model streaming. Left: matched dataset branches illustrate action-dependent outcomes. Right, top: single-H100 complete-system presentation P50/P90/P*

![ShowNow: Fine-Grained Speculative Streaming for Responsive World Models - framework](res/2611.34693_framework.png)

*Result - Overview of ShowNow. (a) Preparation moves generation before the user action. Input-to-commit ends after selection; input- to-display includes decoding and queueing. Both rows share a presen*

![ShowNow: Fine-Grained Speculative Streaming for Responsive World Models - result](res/2611.34693_result.png)

**Why this ranks #5**: ShowNow 把响应延迟压到交互世界模型的硬指标上：单卡 H100 上 5B 模型维持 480p 16 fps 并预置八条未来分支，ViZDoom 端到端输入到显示中位延迟从 620 ms 降到 208 ms，因此入选世界模型方向的实时交互子类。

---

### 6. EponaX: Recipes for Training and Deploying World-Action Models in the Real World

**arXiv**: [2611.35081](https://arxiv.org/abs/2611.35081) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-action-model, autonomous-driving, multi-view-representation, navsim-benchmark, onboard-planning, Horizon Robotics | **Categories**: cs.CV | **Pages**: 31

**Authors**: Mingxiao Li; Zhijian Shu; Wei Yin; Jiawei Xu; Mingkai Jia; Alan Liang; Zhizhou Zhong; Shiyao Li; Dongyue Lu; Liang Yue; Zeyuan Xu; Kaicheng Zhang

**Affiliation**: Horizon Robotics

**Abstract**

> World-action models promise to turn predictive scene representations directly into driving decisions. Deploying these models on real vehicles requires processing multi-camera context and long-horizon dynamics within the onboard computation budget. The planner must also retrieve the right evidence as its trajectory hypothesis evolves. We introduce EponaX, which scales world-action modeling by rethinking how driving evidence is represented and converted into action. Our approach preserves fine-grained visual evidence, compresses calibrated surround observations into a compact multi-view representation, and jointly models these visual features with semantically aligned structured navigation. Predicting future appearance, geometry, and semantics during training encourages the shared backbone to encode long-horizon scene dynamics, while deployment retains only the trajectory pathway. For action generation, EponaX couples a compact trajectory latent with the complete backbone hierarchy, while TrajLoop updates block-local conditions as the trajectory hypothesis evolves. Trained on approximately 35K hours of real-world driving data, EponaX achieves 91.9 PDMS on NAVSIM v1 before GRPO and 92.5 PDMS after GRPO. On NAVSIM v2, it achieves 91.8 EPDMS on navtest after GRPO and a combined 48.3 EPDMS on navhard. EponaX sustains onboard planning at 10 Hz over approximately 240 km across four urban routes, averaging 3-5 safety-related driver interventions per 100 km.

**Key findings**

- **Finding**: EponaX 用约 35K 小时真实驾驶数据训练，NAVSIM v1 得 91.9 PDMS、GRPO 后 92.5 PDMS；NAVSIM v2 navtest 上 GRPO 后 91.8 EPDMS，navhard 合并 48.3 EPDMS。
- **Inference**: 训练时同时预测未来 RGB、深度与语义以逼出长时场景动态，部署只保留轨迹通路，这套训练期多任务、部署期瘦身的做法让同一模型能上车。
- **Recommendation**: 做车端世界动作模型时按 10 Hz 预算压推理延迟，并用真实路测接管率（每 100 km 3–5 次）而不只看板载分数验收。

**Key figures**

*Framework - at a glance. On the left, multi-view camera history and structured navigation provide scene and route context. In the center, future RGB, depth, and semantics supervise training on 35K hours*

![EponaX: Recipes for Training and Deploying World-Action Models in the Real World - framework](res/2611.35081_framework.png)

*Result - Architecture of . At the bottom, frozen encoders tokenize camera history and structured navigation for the causal backbone. At the top, the RGB, depth, and semantic heads predict observations*

![EponaX: Recipes for Training and Deploying World-Action Models in the Real World - result](res/2611.35081_result.png)

**Why this ranks #6**: EponaX 在约 35K 小时真实驾驶数据上训练世界-动作模型，NAVSIM v1 达 91.9 PDMS、GRPO 后 92.5，v2 navtest 91.8 EPDMS，并以 10 Hz 在约 240 km 四条城市路线上车运行、平均每 100 km 仅 3–5 次安全相关接管。

---

### 7. BoschDreams-7V: Controllable Surround-View Video World Model for Long-Horizon Autonomous Driving

**arXiv**: [2611.36334](https://arxiv.org/abs/2611.36334) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, surround-view-video, closed-loop-simulation, causal-diffusion-transformer, driving-world-model, few-step-distillation, Bosch | **Categories**: cs.AI, cs.CV | **Pages**: 33

**Authors**: Chaokang Jiang; Yucai Bai; Peng Zhou; Frank Zhang

**Affiliation**: Bosch

**Abstract**

> Closed-loop validation of autonomous driving requires surround-camera video streams that preserve 3D geometric coherence across overlapping views, remain visually stable over multi-minute rollouts, respond faithfully to counterfactual maneuvers, and run at real-time sensor rates. We present BoschDreams-7V, a controllable seven-camera world model that decouples physical state evolution from neural sensor synthesis. An explicit 3D simulator advances traffic dynamics and projects HDMap vectors and oriented 3D bounding boxes into each calibrated camera. This lets a 28-block causal Diffusion Transformer focus on photorealistic rendering over a sparse 7-edge (14-directed-edge) physical rig adjacency graph. A four-stage curriculum progresses from a bidirectional surround teacher and a block-causal student through few-step self-forcing distillation to Antiphon Forcing. This final stage combines a Layout-Aware Kernel Score (LAK) with role-decoupled writer and denoiser low-rank adapters and decoder vector-Jacobian memory backpropagation to resolve inter-role gradient conflict. Paired with exact in-place rotary position rebasing and compiled FP8 kernels, BoschDreams-7V delivers two operating points on a 600-scene surround benchmark. In the real-time 480p 1-step tier, it streams seven cameras synchronously at 10.85 FPS per camera (exceeding the 10 Hz camera clock) with 80.19 seven-view FVD, 7.02 m ego-trajectory ADE, and 119.53 late-window FVD (-68.0% vs. Stage III). In the high-fidelity 720p 4-step tier, it achieves 84.35 seven-view FVD (99.67 late-window FVD), 4.90 m ADE, and 380.50 cross-view LoFTR matches. As a stochastic flow-bridge fixer, it improves degraded 3D Gaussian Splatting renders by a mean of +1.26 dB PSNR (up to +2.12 dB) while reducing FID by 29.6% (up to 38.0%), FVD by 34.7% (up to 45.7%), and BEV feature distance (FBD) by 17.5% (up to 25.6%).

**Key findings**

- **Finding**: 实时 480p 单步档下七路相机同步流式生成达每相机 10.85 FPS，七视图 FVD 80.19、自车轨迹 ADE 7.02 m、末段 FVD 119.53（较第三阶段降 68.0%）；720p 四步档 FVD 84.35、末段 99.67、ADE 4.90 m、跨视角 LoFTR 匹配 380.50。
- **Inference**: 把物理状态演化交给显式 3D 仿真、把神经传感器渲染交给因果 DiT，再叠加四阶段课程与 Antiphon Forcing，才同时拿到实时性和长时一致性。
- **Recommendation**: 评估驾驶世界模型时同时看末段 FVD 与自车 ADE，并用 LoFTR 跨视角匹配数检查多相机几何是否真的自洽。

**Key figures**

*Framework - BoschDreams7V 28-block causal DiT architecture. Video latents zt,v and causal-VAE-encoded HDMap/3D-box layout latents zlayout*

![BoschDreams-7V: Controllable Surround-View Video World Model for Long-Horizon Autonomous Driving - framework](res/2611.36334_framework.png)

*Result - Multi-camera 3D layout projection from a unified world state. (a) Bird’s-eye view of a held-out urban intersection showing HDMap polylines, 62 tracked dynamic agents with 1.5 s motion trails*

![BoschDreams-7V: Controllable Surround-View Video World Model for Long-Horizon Autonomous Driving - result](res/2611.36334_result.png)

**Why this ranks #7**: BoschDreams-7V 用显式 3D 仿真推进交通动态、再由 28 块因果 DiT 渲染七路相机，480p 单步档在每相机 10.85 FPS 下拿到 80.19 七视图 FVD 与 7.02 m 轨迹 ADE，是把视频先验当驾驶世界模型用的工业级样本。

---

## 具身智能与机器人学习 · `embodied_ai` (13 papers)

13 篇可分四组。第一组装记忆与先验，5 篇：M2AdaptVLA 用 TTT 快权重存视觉记忆，八任务平均成功率 82.71%、比最强基线提升 31.46%；X-World 把视频扩散先验压成 token 交给 flowmatching 动作专家，真机双臂任务平均成功 81.7%；Cairn 用物体中心的 SE(3) 轨迹先验引导冻结的 pi0.5，成功率 24.5% 升到 95.1%。第二组是自我改进闭环：RoboEvo2 的 LIBERO-PRO 单独成功率 11.0% 升到 84.1%；SEEK 用执行知识库让 RoboDojo 平均分 27.0 升到 54.4。第三组是评测与体检：PROVE 在 6500 条人工标注 rollout 上一致率 96.83%；VLA 扩散动作生成那篇发现定向偏置，修掉后 pi0.5 真机平均成功率 40% 升到 68%。第四组压延迟与成本：iMFPO 在 Go2 上把延迟从 15.57 ms 降到 0.41 ms；SOLVE 只写稀疏有序的 6-DoF 末端关键位姿，每回合仅 1.7 美元。

### 8. M$^{2}$AdaptVLA: Multimodal Memory-Augmented Vision-Language-Action Model with Predictive Test-Time Adaptation

**arXiv**: [2611.34560](https://arxiv.org/abs/2611.34560) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, vision-language-action, test-time-training, wrench-memory, context-gate, contact-dynamics, X SQUARE ROBOT | **Categories**: cs.CV, cs.RO | **Pages**: 16

**Authors**: Liufan Tan; Tong Wang; Yuehao Yin; Jian Chen; Yihang Yin; Ying Qu; Wenyu Li; Ruyi Gan; Hao Wang

**Affiliation**: X SQUARE ROBOT; Chongqing University; University of Science and Technology of China; University of Edinburgh

**Abstract**

> Effective robotic manipulation calls for multimodal memory and rapid adaptation to shifts in contact dynamics. However, many existing policies, which retain either visual or wrench history, may miss key cues from the other modality. Moreover, even with wrench memory, fixed policies can struggle when contact conditions shift at deployment. To this end, we introduce M$^{2}$AdaptVLA, a vision-language-action model that integrates visual and wrench memories with predictive test-time adaptation. For visual memory, the model uses test-time training (TTT) to encode observation history in fast weights. Each entry in the bounded TTT bank combines the corresponding frame's features with a readout from these weights, preserving cues that predate the oldest retained frame. For wrench memory, a context gate controls how much the action expert draws on wrench history as it jointly denoises future actions and wrenches. For predictive test-time adaptation, the auxiliary wrench prediction loss also provides online self-supervision. Using measured wrenches as targets, we update low-rank policy adapters by backpropagating only through the final denoising step. Real-world experiments show that the TTT bank outperforms visual memory baselines on progress tracking, scene recall, and demonstration following. On contact-sensitive tasks, the context gate yields higher success rates than direct injection or gated cross-attention. Predictive test-time adaptation improves robustness to shifts in contact dynamics. On eight tasks requiring visual and wrench memory, M$^{2}$AdaptVLA achieves a mean success rate of 82.71%, a 31.46% absolute gain over the strongest baseline. The project page is available at https://tlf-tlf.github.io/M2AdaptVLAPage/.

**Key findings**

- **Finding**: M2AdaptVLA 在 8 个需要视觉与扳手记忆的真机任务上平均任务分 82.71%，相对最强基线 51.25% 绝对提升 31.46 个百分点；消融显示 TTT bank 在任务进度跟踪、初始场景复述与演示跟随上优于所评视觉记忆基线。
- **Inference**: 只保留视觉或只保留扳手历史都会丢掉另一半线索，且固定权重在接触动力学变化时更难恢复。
- **Recommendation**: 面对接触敏感任务优先补齐另一模态的历史并用实测扳手做在线自监督，而不是直接加大策略网络。

**Key figures**

*Framework - Multimodal memory and predictive test-time adaptation in M2AdaptVLA. (a) Visual memory cues the next key, while wrench memory signals a completed press. With direct injection, the action exp*

![M$^{2}$AdaptVLA: Multimodal Memory-Augmented Vision-Language-Action Model with Predictive Test-Time Adaptation - framework](res/2611.34560_framework.png)

*Result - M2AdaptVLA architecture. (a) Each bank entry combines current visual features with a gated fast-weight readout. (b) At each full-attention layer, VLM context and TCN-encoded wrench history g*

![M$^{2}$AdaptVLA: Multimodal Memory-Augmented Vision-Language-Action Model with Predictive Test-Time Adaptation - result](res/2611.34560_result.png)

**Why this ranks #8**: M2AdaptVLA 把视觉记忆放进 test-time training 的快权重、把扳手记忆交给上下文门控，并用实测扳手做预测式测试时适配，在 8 个真机任务上拿到 82.71% 平均成功率，比最强基线 51.25% 绝对高 31.46 个百分点。

---

### 9. SAGE-3D: Semantic-Aware 3D Representations for Generalizable Vision-Language-Action Models

**arXiv**: [2611.36815](https://arxiv.org/abs/2611.36815) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, vision-language-action, 3d-representation, semantic-aware-features, film-decoder, libero-benchmark, Zhejiang University | **Categories**: cs.CV, cs.RO | **Pages**: 17

**Authors**: Pengxiang Ding; Xuanxuan An; Kexian Yu; Haoying Wang; Minghui Lin; Xuhao Wan; Wenxuan Song; Han Zhao; Yihao Wang; Donglin Wang; Ning Ding

**Affiliation**: Zhejiang University; Westlake University; State Key Laboratory of Human-Machine Hybrid Augmented Intelligence, Institute of Artificial Intelligence and Robotics, Xi’an Jiaotong University; Zhengzhou University; HKUST(GZ)

**Abstract**

> Vision-Language-Action (VLA) models have shown strong potential for language-conditioned robotic manipulation, but their reliance on 2D visual backbones limits precise reasoning about depth, spatial relations, and contact-rich actions. We propose SAGE-3D, a semantic-aware 3D VLA framework that aligns geometric structure with task semantics for instruction-conditioned action prediction. Motivated by representation analysis, our key insight is that effective 3D VLA policies require both transferable geometric cues and instruction-relevant semantic grounding: geometry should not be injected as an isolated modality, but organized around objects, relations, and affordances relevant to the task. To realize this, SAGE-3D introduces a 3D Semantic-Aware Feature Generator (SAFG), which integrates RGB semantics, depth information, and task instructions to produce 3D Reasoning Tokens. These tokens are injected into the action head through a FiLM-based geometry-conditioned decoder, allowing semantic-aware spatial context to directly modulate action generation. Extensive experiments in simulation and real-world manipulation show that SAGE-3D improves overall benchmark performance and training efficiency, with the largest gains on spatially demanding tasks. Notably, SAGE-3D reaches 100% success on LIBERO-Spatial, establishing a new state-of-the-art result and, to our knowledge, the first result to saturate this benchmark.

**Key findings**

- **Finding**: SAGE-3D 在 LIBERO 四个套件上成功率为 100.0/99.8/99.2/97.0（Spatial/Object/Goal/Long），其中 LIBERO-Spatial 达 100% 饱和；LIBERO-Pro 零样本下平均成功率由基线 OpenVLA-OFT 的 0.23 提到 0.44。
- **Inference**: 把几何当作孤立模态注入效果有限，只有按物体、关系与可供性组织成指令相关 token 才能直接调制动作生成。
- **Recommendation**: 给现有 VLA 补 3D 能力时优先在动作头前加一个语义感知的几何 token 模块，并在分布外基准上验证泛化。

**Key figures**

*Framework - Overview of the proposed SAGE-3D. Compared to (a) existing methods, (b) SAGE-3D integrates a semantic-aware 3D foundation model to couple 3D semantics and spatial geometry with strong OOD ge*

![SAGE-3D: Semantic-Aware 3D Representations for Generalizable Vision-Language-Action Models - framework](res/2611.36815_framework.png)

*Result - Depth probing across validation scenarios. Comparison of implicit SF, explicit GeoVLA, and VGGT depth predictions against pseudo-GT across ID, noisy, OOD, and real-world scenarios.*

![SAGE-3D: Semantic-Aware 3D Representations for Generalizable Vision-Language-Action Models - result](res/2611.36815_result.png)

**Why this ranks #9**: SAGE-3D 用 SAFG 把 RGB 语义、深度与指令融成 3D Reasoning Token 再经 FiLM 几何条件解码器注入动作头，LIBERO 四个套件成功率 100.0/99.8/99.2/97.0、LIBERO-Spatial 首次打满，是 3D 化 VLA 的代表作。

---

### 10. PROVE: Predict-to-Specify and Observe-to-Verify for Human-Aligned Evaluation of Mobile Manipulation

**arXiv**: [2611.33733](https://arxiv.org/abs/2611.33733) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, success-evaluation, ml-as-judge, mobile-manipulation, ppo-reward, human-agreement, [unverified] | **Categories**: cs.RO | **Pages**: 24

**Authors**: Bowen Lyu; Yunan Liu; Liaoyuan Fan; Qinchuan Cheng; Jiafei Duan; Cheston Tan; Shijie Li

**Affiliation**: [unverified]

**Abstract**

> Judging open-world robot manipulation is hard because layouts, articulated fixtures, and valid goal configurations vary widely. On RoboCasa365, simulator predicates agree with human judgments on only 69.09\% of rollouts, and a frontier VLM judge on 86.12\%. We present \textbf{PROVE} (Predict-to-Specify, Observe-to-Verify), which first specifies what success should look like and then checks the outcome. PROVE refines success conditions from the instruction, the initial scene, a target-object reference image, and a generated goal image. The goal image only sharpens the conditions and never serves as evidence. On 6,500 human-annotated rollouts over 65 atomic actions, PROVE reaches \textbf{96.83\%} agreement. Applied to open-source policies, it reports far lower success than native checks and changes their ranking. To reduce evaluation overhead in policy learning, we distill PROVE into \textbf{PROVE-Lite}, a 4B evaluator that needs no reference images. In one forward pass, PROVE-Lite predicts the outcome and the terminal state of each task condition. It reaches \textbf{91.20\%} agreement while running about 38$\times$ faster than PROVE. Mapped to a severity-aware reward, its diagnoses improve PPO post-training over both simulator and binary rewards.

**Key findings**

- **Finding**: 在 6500 条 RoboCasa365 rollout（65 个原子动作）上，PROVE 与人工判断一致率 96.83%，而仿真谓词只有 69.09%、前沿 VLM 评委 86.12%；蒸馏出的 PROVE-Lite 为 4B、无需参考图，一致率 91.20% 且约快 38 倍。
- **Inference**: 目标图只用于收紧成功条件而不作为证据，因此评估不会因为看起来像成功而放过假阳性。
- **Recommendation**: 给移动操作策略做 RL 后训练时，把评判器的诊断映射成严重度加权奖励，比二元奖励更能引导策略改进。

**Key figures**

*Framework - Native checks accept failures that humans reject. RoboCasa passes all three because each check tests only part of the task. In (b), only a before/after comparison shows that the knob was tur*

![PROVE: Predict-to-Specify and Observe-to-Verify for Human-Aligned Evaluation of Mobile Manipulation - framework](res/2611.33733_framework.png)

*Result - Overview of PROVE. (a) Inputs: the instruction, the initial scene Iinit, an object reference Iobj, and a goal image ˆIgoal predicted by image editing. (b) One frozen MLLM M refines the succe*

![PROVE: Predict-to-Specify and Observe-to-Verify for Human-Aligned Evaluation of Mobile Manipulation - result](res/2611.33733_result.png)

**Why this ranks #10**: PROVE 用先规定成功、再核对结果的流程评估移动操作，在 6500 条 RoboCasa365 rollout 上与人工一致率 96.83%，远高于仿真谓词 69.09% 与前沿 VLM 评委 86.12%，并能纠正开源策略的成功率排序。

---

### 11. Triage Before Fine-Tuning: Feasibility-Gated Selection and Monitored Adaptation of Embodied Foundation Models for a Fixed Physical Platform

**arXiv**: [2611.33772](https://arxiv.org/abs/2611.33772) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, foundation-model-selection, deployment-gates, latency-budget, sensing-gap, closed-loop-validation, University of Wisconsin–Madison | **Categories**: cs.AI, cs.CV, cs.RO | **Pages**: 49

**Authors**: Zilin Huang; Zhengyang Wan; Zihao Sheng; Boyue Wang; Ruolin Yang; Yuhao Luo; Sikai Chen

**Affiliation**: University of Wisconsin–Madison

**Abstract**

> Embodied foundation models are increasingly deployed by selection: a practitioner picks a public checkpoint by benchmark rank and fine-tunes it on local data. The platform is fixed before the model is chosen, with little or no local data. We ask what such a checkpoint loses on a fixed platform and which part of the loss local data can buy back. We split the gap by what can repair it. A sensing gap, information the sensors do not capture, cannot be closed with their data; a latency gap, output arriving after the control loop needs it, belongs to the loop, not the weights; only a distribution gap is fine-tuning's to repair. TRIAGE turns this into feasibility-gated selection and monitored adaptation in five stages: gates on the sensor contract and on end-to-end latency that no score can override, probes on ten minutes of local logs, a ranking by target-relevant score among the candidates that pass, and fine-tuning that is monitored and checked in closed loop before release. On driving benchmarks, a deadline below a leading closed-loop model's latency makes it collide on 80 to 90% of routes, and losing field of view moves plans 2.2 to 5.7 times more than losing resolution at equal pixels. Local frames close 75% of a stability gap but raise perturbation sensitivity at small budgets, and picking by score violates a gate in two of four deployment profiles. On a full-scale vehicle, the factory camera failed the sensing gate and an added camera repaired it. The latency gate removed the two highest-scoring candidates, neither of which completed a closed-loop trip. The selected model passed acceptance in 4 of 5 closed-loop trips, and the closed-loop check withheld a fine-tuned model that had improved offline. TRIAGE lets organizations that cannot train foundation models from scratch find out whether a public checkpoint can run on the robot or vehicle they own, and what to fix if not.

**Key findings**

- **Finding**: TRIAGE 用五阶段流程做可行性门控选择与受监控适配：驾驶基准上把截止期压到头部闭环模型延迟以下会让它在 80–90% 的路线上发生碰撞，同等像素下损失视野比损失分辨率让规划偏移多 2.2–5.7 倍。
- **Inference**: 传感差距靠本地数据补不上、延迟差距属于控制回路，只有分布差距才是微调能修复的，因此按可修复性分诊比按分数选模型更可靠。
- **Recommendation**: 部署公开具身基座模型前先跑传感与端到端延迟门控，再用十分钟本地日志探针排序，选型不要只按榜单名次。

**Key figures**

*Framework - The repairability principle. (a) Sensing gap: no local data closes it. (b) Latency gap: damage depends on how stale outputs are consumed. (c) Distribution gap: local data repairs it. (d) TRI*

![Triage Before Fine-Tuning: Feasibility-Gated Selection and Monitored Adaptation of Embodied Foundation Models for a Fixed Physical Platform - framework](res/2611.33772_framework.png)

*Result - The sensing gate (RQ1, RQ3, RQ9). (a, b) At equal pixels a crop costs more than a resolution drop in every model. (c, d) A moderate crop raises TCP’s and SimLingo’s collisions and costs ORIO*

![Triage Before Fine-Tuning: Feasibility-Gated Selection and Monitored Adaptation of Embodied Foundation Models for a Fixed Physical Platform - result](res/2611.33772_result.png)

**Why this ranks #11**: TRIAGE 指出公开具身基座模型落到固定平台会因传感、延迟、分布三类差距失效：截止期紧于头部闭环模型延迟会让其在 80–90% 路线上撞车，同像素下视野损失的影响是分辨率损失的 2.2–5.7 倍，是选型方法论上的重要一文。

---

### 12. $\widetilde{\varepsilon}$: Does Initial Noise Induce Directional Bias in Vision-Language-Action Models?

**arXiv**: [2611.33816](https://arxiv.org/abs/2611.33816) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, diffusion-policy, initial-noise-bias, antithetic-training, inference-time-correction, vla-robustness, Yonsei University | **Categories**: cs.RO | **Pages**: 19

**Authors**: Junmyeong Lee; Dongmin Shin; Wooseok Jeon; JunGyu Lee; Seunghyun Shin; Hae-Gon Jeon

**Affiliation**: Yonsei University; Korea Electronics Technology Institute (KETI); Gwangju Institute of Science and Technology (GIST)

**Abstract**

> Vision-language-action models (VLAs) have widely adopted diffusion-based action generation for continuous robot motions, enabling fine-grained control across diverse tasks. However, recent studies have shown that their performance is highly sensitive to initial noise, with resulting action errors that make recovery difficult during execution. Existing approaches search for favorable noise initializations to improve performance, yet the action expert itself remains sensitive to noise. In this work, we reveal that initial noise induces a consistent directional bias in action space that closely aligns with the noise's temporal mean. We thus introduce a simple yet effective framework that improves robustness to initial noise through interventions during both training and inference. During training, we enforce consistent action predictions from antithetic noise pairs $(ε, -ε)$ and, at inference, remove the noise's temporal mean. Our method substantially reduces action deviation and improves task performance across simulation benchmarks. In real-robot experiments, our method increases the average task success rate of $π_{0.5}$ from 40% to 68%, with more stable and consistent execution.

**Key findings**

- **Finding**: 初始噪声在动作空间引入的偏置方向与噪声的时间均值高度一致；对反噪声对 (ε, −ε) 施加一致性约束并在推理端去掉时间均值后，π0.5 在 LIBERO 平均成功率由 93.8% 升到 98.6%、LIBERO-Plus 由 71.8% 升到 77.3%，真机成功率由 40% 升到 68%。
- **Inference**: 既然偏置可由时间均值解释，修正就不必重训大模型，改采样起点就能拿回大部分稳定性。
- **Recommendation**: 用扩散式 VLA 上真机前先量一遍不同初始噪声下的动作偏差方向，优先试训练加反噪声对与推理端去均值这两个低成本改动。

**Key figures**

*Framework - Initial noise sensitivity and directional bias. (a) Differ- ent initial noise samples ϵ1 and ϵ2 can induce directional action de- viations that cause stacking failures. (b) Our method reduce*

![$\widetilde{\varepsilon}$: Does Initial Noise Induce Directional Bias in Vision-Language-Action Models? - framework](res/2611.33816_framework.png)

*Result - Observations. Across π0, π0.5, and GR00T N1.7, we visualize (a) action deviations from the mean trajectory, showing that (b) the same noise induces similar bias directions across conditions*

![$\widetilde{\varepsilon}$: Does Initial Noise Induce Directional Bias in Vision-Language-Action Models? - result](res/2611.33816_result.png)

**Why this ranks #12**: 论文证明扩散式 VLA 的初始噪声会带来与噪声时间均值同向的动作偏置，用反噪声对训练加推理端去均值两步修正，把 π0.5 真机平均成功率从 40% 抬到 68%，是少见的把扩散采样起点当作可控变量的分析。

---

### 13. X-World: Transferring Video Priors to Cross-Embodiment Robot Control

**arXiv**: [2611.33914](https://arxiv.org/abs/2611.33914) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, video-prior-transfer, flow-matching, action-chunking, cross-embodiment, asynchronous-control, School of Data Science | **Categories**: cs.RO | **Pages**: 15

**Authors**: Chun Gu; Xiaofei Wei; Yiming Chen; Juntong Zhang; Li Zhang

**Affiliation**: School of Data Science, Fudan University; Shanghai Innovation Institute; Logos Intelligence Lab

**Abstract**

> Language-instructed manipulation requires robust closedloop policies, yet action-labeled robot trajectories are costly and limited in coverage. Human and robot videos provide complementary spatiotemporal priors for crossembodiment control. We propose X-World, which adapts pretrained video diffusion to variable views. A Q-Former compresses hidden states into tokens for a shared flowmatching expert that predicts action chunks. Datasetspecific projections map native states and actions. We adapt the backbone on large-scale robot and human videos, freeze it for action-only pretraining of the Q-Former and action expert, then post-train on the target platform. At inference, X-World responds at 20 Hz and overlaps updates with execution via asynchronous real-time chunking. X-World performs strongly on LIBERO and under zero-shot shifts on LIBERO-Plus. On hardware, it averages 81.7% success across six bimanual tasks on the side-mounted dual-arm UR5e, one of three real-robot configurations presented.

**Key findings**

- **Finding**: X-World 在侧装双臂 UR5e 的六个双臂任务上成功率介于 75%–95%、平均 81.7%，强于 X-VLA 的 58.3%、Genie-Envisioner 的 51.7% 与 π0.5 的 45.0%，每个任务领先最强基线 10–20 个百分点。
- **Inference**: 先在机器人与人类视频上适配预训练视频扩散骨干、再冻结它只训动作侧，既拿到了视频先验又避免了在动作任务上遗忘。
- **Recommendation**: 跨本体迁移可复用适配先验、冻结骨干、只训动作头的三段式，并在部署侧用异步实时分块让控制与推理重叠。

**Key figures**

*Framework - Task examples on three real-robot configurations. Two dual-arm UR5e setups illustrate bimanual manipulation, and the Unitree G1 illustrates whole-body manipulation.*

![X-World: Transferring Video Priors to Cross-Embodiment Robot Control - framework](res/2611.33914_framework.png)

*Result - Overview of X-World. The video backbone is first adapted on robot and human videos with one to three camera views (left). A layer-aligned Q-Former then compresses its features into fixed-len*

![X-World: Transferring Video Priors to Cross-Embodiment Robot Control - result](res/2611.33914_result.png)

**Why this ranks #13**: X-World 把预训练视频扩散先适配到一到三路视角、再冻结骨干只训 Q-Former 与 flow-matching 动作专家，在侧装双臂 UR5e 六个任务上平均成功率 81.7%（单任务 75%–95%），并以 20 Hz 异步分块与执行重叠。

---

### 14. SEEK: Self-Evolution through Execution Knowledge for Agentic Robot Manipulation

**arXiv**: [2611.33915](https://arxiv.org/abs/2611.33915) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, execution-knowledge, programmatic-policy, self-evolution, agent-memory, manipulation, Nanyang Technological University | **Categories**: cs.CV, cs.RO | **Pages**: 17

**Authors**: Zeyang Guan; Qihao Zhao; Rui Gong; Zhang Haitian; Yalun Dai; Yangyu Huang; Lingao Xiao; Haozhe Du; Xuehui Yu; Ye Lu; Jianjun Gao; Ruoyu Wang

**Affiliation**: Nanyang Technological University; Microsoft Research; National University of Singapore

**Abstract**

> General-purpose multimodal foundation models enable robots to adapt during deployment from observations and execution feedback, without task-specific demonstrations or training. However, the robot retains what it learns only in the model's working context. Once the task ends, it loses this execution knowledge, such as how to carry a bowl between two grippers. On the next attempt at the task, the robot may take just as long and repeat the same mistakes. To avoid this repetition, robots must retain execution knowledge across attempts. Yet replaying past actions is insufficient, because their effects depend on the current conditions. Procedures that determine actions from the current scene address this, but when they meet conditions that earlier attempts did not cover, revising them requires the measured effects of earlier actions. We therefore propose SEEK, an agentic framework that retains both, enabling robots to improve across attempts while keeping the underlying model fixed. To adapt retained knowledge to the current scene, SEEK adopts a Self-Evolving Programmatic Policy (SEPP) that encodes manipulation as executable procedures and determines each action from current observations. As the robot executes these procedures, SEEK records the measured effects of its actions, including those from failed attempts, in a Persistent Action-Effect Bank (PAEB). Where a retained procedure applies, it acts without a model request; where it meets a condition it does not cover, this evidence guides its revision. On RoboDojo, knowledge retained over ten attempts raises SEEK's average task score from 27.0 to 54.4 and its success rate from 19.7% to 48.0% across all 42 tasks. On 34 of these tasks with GPT-6.2 Astra, SEEK reaches 80.1 after five attempts, against 49.6 for the same model acting directly, and uses 77.6% fewer model requests. https://zeyangguan.github.io/SEEK-Agentic-Robot-Manipulation/

**Key findings**

- **Finding**: SEEK 在 RoboDojo 全部 42 个任务上经过十次尝试把平均任务分从 27.0 提到 54.4、成功率从 19.7% 提到 48.0%；在其中 34 个任务上用 GPT-6.2 Astra 五次尝试拿到 80.1，同一模型直接操作只有 49.6，且模型请求少 77.6%。
- **Inference**: 把动作的实际效果与决定动作的程序同时留存，才能在新条件下靠实测证据修订程序而不是重放旧动作。
- **Recommendation**: 长时程操作任务应把失败尝试也写进记忆库，并让程序按当前观测重新决策，而不是简单回放历史动作。

**Key figures**

*Framework - Motivation and central idea of SEEK. Top: GPT-6 Astra [29] acting directly keeps what the robot learns only in its working context and loses it once the task ends, so the next attempt may re*

![SEEK: Self-Evolution through Execution Knowledge for Agentic Robot Manipulation - framework](res/2611.33915_framework.png)

*Result - Execution and self-evolution in SEEK. SEPP grounds reusable procedures in the current observation 𝑥𝑡 and controls execution, while PAEB accumulates the resulting evidence. At step 𝑡, 𝑐𝑡denot*

![SEEK: Self-Evolution through Execution Knowledge for Agentic Robot Manipulation - result](res/2611.33915_result.png)

**Why this ranks #14**: SEEK 用可执行程序化策略 SEPP 加持久动作-效果库 PAEB 跨次尝试保留执行知识，在 RoboDojo 全部 42 个任务上十次尝试后平均分从 27.0 升到 54.4、成功率从 19.7% 升到 48.0%，并省下 77.6% 的模型调用。

---

### 15. iMFPO: Improving Mean Flow Policy Optimization with Drift-Aware Velocity Alignment for Embodied Control

**arXiv**: [2611.33922](https://arxiv.org/abs/2611.33922) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, flow-policy, one-step-generation, policy-optimization, jvp-correction, inference-latency, School of Computer Science | **Categories**: cs.CV, cs.RO | **Pages**: 15

**Authors**: Lisiyu Pan; Ting Huang; Zeyu Zhang; Hao Tang

**Affiliation**: School of Computer Science, Peking University

**Abstract**

> Flow-based generative policies offer expressive action modeling for embodied control, yet achieving efficient one-step generation under reward-driven policy optimization remains challenging. In particular, evolving action distributions during online reinforcement learning may introduce inconsistencies between instantaneous-velocity learning and interval-averaged action generation. To address this challenge, we propose iMFPO, a one-step generative policy optimization framework with decoupled velocity learning and drift-aware velocity alignment. A shared interval-conditioned actor supports instantaneous-velocity supervision and interval-averaged action generation. JVP-corrected velocity regression is jointly optimized with reward-driven policy objectives, with action-level guidance from a frozen PPO teacher during training. At inference, iMFPO directly generates actions through interval-averaged velocity prediction, achieving one-step control without iterative flow integration. Across Go2, G1, H1, and Spot, zero-latent evaluation yields mean returns of 35.69, 34.44, 416.23, and 29.86. On Go2, action-generation latency drops from 15.57 ms to 0.41 ms relative to 64-step RFPO. Code: https://github.com/AIGeeksGroup/iMFPO. Website: https://aigeeksgroup.github.io/iMFPO.

**Key findings**

- **Finding**: iMFPO 直接一步生成动作，零潜变量评测在 Go2、G1、H1、Spot 上平均回报分别为 35.69、34.44、416.23、29.86；Go2 上动作生成延迟从 64 步 RFPO 的 15.57 ms 降到 0.41 ms。
- **Inference**: 在线 RL 中动作分布不断漂移，会让瞬时速度学习与区间均值生成互相打架，解耦加漂移感知对齐才能保住一步生成。
- **Recommendation**: 需要低延迟流策略时，可用 JVP 修正的速度回归加冻结 PPO 教师做动作级引导，再按区间均值直接输出一段动作。

**Key figures**

*Framework - iMFPO for one-step Go2 control. Real-robot locomotion frames, two language-guided navigation prompts, and real/simulation control examples accompany the shared actor’s instantaneous- and int*

![iMFPO: Improving Mean Flow Policy Optimization with Drift-Aware Velocity Alignment for Embodied Control - framework](res/2611.33922_framework.png)

*Result - Overview of iMFPO. The shared actor supports instantaneous-velocity learning and one-step action generation. Training combines JVP-corrected velocity regression, reward-driven policy updates*

![iMFPO: Improving Mean Flow Policy Optimization with Drift-Aware Velocity Alignment for Embodied Control - result](res/2611.33922_result.png)

**Why this ranks #15**: iMFPO 用共享区间条件 actor 解耦瞬时速度学习与区间均值动作生成，配合 JVP 修正的速度回归把流策略压到一步，Go2 上动作生成延迟从 64 步 RFPO 的 15.57 ms 降到 0.41 ms，而 Go2/G1/H1/Spot 平均回报仍有 35.69/34.44/416.23/29.86。

---

### 16. Nav4Manip: From Navigation to Dexterous Mobile Manipulation through Co-Evolution

**arXiv**: [2611.34655](https://arxiv.org/abs/2611.34655) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, mobile-manipulation, navigation-manipulation-coupling, world-action-model, rft-rlaif, vln-benchmark, Peking University | **Categories**: cs.RO | **Pages**: 48

**Authors**: Yusen Feng; Zixi Kang; Zhijun Yin; Changxiao Liu; Tianhong Gao; Jiazhao Zhang; Jiahang Liu; Libin Liu; Zhizheng Zhang; He Wang

**Affiliation**: Peking University; Galbot

**Abstract**

> Dexterous mobile manipulation is essential for robots to perform useful tasks in complex, unstructured environments. However, existing systems face two challenges. First, navigation remains too coarse for downstream manipulation, which often requires a precise base position and approach orientation rather than merely reaching a meter-scale goal region. Second, navigation and manipulation are commonly trained in isolation, lacking a feedback loop that enables the two capabilities to co-evolve. These limitations prevent current systems from reliably executing long-horizon dexterous mobile-manipulation tasks in real-world environments. To address them, we introduce Nav4Manip, a bidirectionally coupled co-evolution system for long-horizon dexterous mobile manipulation. It comprises two complementary architectures: Nav4Manip-N learns long-horizon navigation and refines its policy through manipulation feedback, while Nav4Manip-M trains a world-action model (WAM) for downstream dexterous manipulation. We train Nav4Manip-N in three stages: multi-task co-tuning learns navigation behavior and manipulation-aware affordance prediction; rejection sampling fine-tuning (RFT) rejects low-quality policy-generated paths and fine-tunes the model on retained trajectories; and reinforcement learning from AI feedback (RLAIF) uses counterfactual preferences to further improve navigation decisions. To support this framework, we establish the Nav-N-Manip benchmark and construct Nav4Manip-Pairs from benchmark rollouts, providing large-scale paired navigation--manipulation trajectories and affordance supervision. Extensive experiments on public vision-language navigation (VLN) benchmarks and Nav-N-Manip demonstrate state-of-the-art performance, while real-world evaluations show that Nav4Manip completes diverse dexterous mobile-manipulation tasks. Project website: https://nav4manip-web.github.io/.

**Key findings**

- **Finding**: Nav4Manip 在 NAV-N-MANIP 上指令跟随取得 71.3% SR@0.6 与 56.31% 端到端成功率、ObjectNav 取得 71.7% SR@0.6 与 48.15% 端到端成功率；Nav4Manip-Pairs 是 233 小时的配对导航操作数据，系统导航延迟 14 s 而 GPT-6 Astra 为 445 s。
- **Inference**: 操作需要精确的基座位姿与接近朝向，只走到米级目标区域就停，因此导航必须以操作反馈作为训练信号。
- **Recommendation**: 移动操作系统应先让导航策略学会判断这个终点能不能操作，并用操作验证过的轨迹反哺导航端。

**Key figures**

*Framework - Overview of NAV4MANIP and its distinction from prior mobile-manipulation paradigms. (a) The NAV-N-MANIP benchmark provides generated navigation and manipula- tion data, alongside real-world*

![Nav4Manip: From Navigation to Dexterous Mobile Manipulation through Co-Evolution - framework](res/2611.34655_framework.png)

*Result - Nav4Manip-Pairs data-generation pipeline. The pipeline constructs paired navigation trajectories, manipulation-validated endpoints, and aligned vision–language annotations.*

![Nav4Manip: From Navigation to Dexterous Mobile Manipulation through Co-Evolution - result](res/2611.34655_result.png)

**Why this ranks #16**: Nav4Manip 把导航与操作双向耦合，用多任务协同微调加拒绝采样微调与 RLAIF 三阶段训练导航策略，并产出 233 小时的 Nav4Manip-Pairs 配对数据；NAV-N-MANIP 上指令跟随端到端成功率 56.31%，导航延迟 14 s 对 GPT-6 Astra 的 445 s。

---

### 17. RoboEvo$^2$: Recursive Robot Self-Improvement via Harness-Policy Co-Evolution

**arXiv**: [2611.34675](https://arxiv.org/abs/2611.34675) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, self-improvement, coding-agent, harness-policy-coevolution, counterfactual-preference, libero-pro, University of Hong Kong | **Categories**: cs.AI, cs.CV, cs.RO | **Pages**: 19

**Authors**: Chenzhi Liu; Jiehong Lin; Wei Huang; Xuzhao Huang; Haoyuan Li; Yang Zhang; Junchao Huang; Chenyeyang Cai; Bo Wang; Kazuhiro Kosuge; Zhongrui Wang; Xiaojuan Qi

**Affiliation**: The University of Hong Kong; Zhejiang University; Southern University of Science and Technology; The Chinese University of Hong Kong, Shenzhen; City University of Hong Kong

**Abstract**

> Robots should adapt to unfamiliar environments and acquire new skills through interaction, then execute those skills efficiently with practice. Vision-language-action policies provide efficient control, but often need additional human demonstrations to handle unfamiliar settings; reasoning agents can discover solutions using broad prior knowledge and robot-control APIs, but repeated deliberation and repair are costly. Inspired by human learning through reasoning and practice, we propose RoboEvo$^2$, a framework for recursive harness-policy co-evolution. In Policy-to-Harness (P2H) evolution, policy failures guide a coding agent to search complementary Code, Code+ICL, and Code+Policy routes, consolidating verified solutions into reusable skills, routing strategies, and experience memory. In Harness-to-Policy (H2P) evolution, verified trajectories provide supervised training, while Counterfactual Preference Distillation (CPD) teaches the policy to favor successful corrections over failures from the same starting state. The improved policy provides stronger motor skills for subsequent search, while its remaining failures redirect harness evolution, closing the reciprocal loop. Through recursive co-evolution without additional human demonstrations, RoboEvo$^2$ improves standalone success from 11.0% to 84.1% and hybrid success from 30.4% to 90.5% on LIBERO-PRO, with similar gains and reduced agentic costs on RoboTwin C2R. Further experiments demonstrate autonomous task acquisition, cross-embodiment harness transfer, and 95.0% hybrid success on the Unitree G1-D. Our models and code will be publicly released.

**Key findings**

- **Finding**: RoboEvo2 在 LIBERO-PRO 上经过 8 轮共进化把独立策略成功率从 11.0% 提到 84.1%、混合成功率从 30.4% 提到 90.5%，对应混合成本从 430.63 美元降到 98.92 美元（降 77.0%）；RoboTwin C2R 上 5 轮从 46.0% 提到 77.5%。
- **Inference**: 策略失败同时暴露执行程序的漏洞和策略本身的短板，让这两侧互为对方的目标函数，比单纯堆演示数据更省。
- **Recommendation**: 想在少的人类演示下提升机器人策略，可让编码代理按 Code、Code+ICL、Code+Policy 三条路线并行搜修 harness，再用反事实偏好蒸馏回策略。

**Key figures**

*Framework - Overview of RoboEvo2. Co-evolution loop (top): the policy is rolled out on a task batch, and failed tasks are passed to a coding agent, which repairs the harness through parallel Code, Code+*

![RoboEvo$^2$: Recursive Robot Self-Improvement via Harness-Policy Co-Evolution - framework](res/2611.34675_framework.png)

*Result - P2H and H2P evolution. (a) P2H: for each failure in Fr, the VLM coding agent retrieves memory, diagnoses the failure, and searches Code, Code+ICL, and Code+Policy routes in parallel; it keep*

![RoboEvo$^2$: Recursive Robot Self-Improvement via Harness-Policy Co-Evolution - result](res/2611.34675_result.png)

**Why this ranks #17**: RoboEvo2 用 P2H 让编码代理按三条路线修 harness、H2P 用验证轨迹与反事实偏好蒸馏回策略的递归共进化，在 LIBERO-PRO 上把独立策略成功率从 11.0% 推到 84.1%、混合成功率从 30.4% 推到 90.5%，混合成本还降了 77.0%。

---

### 18. SOLVE: Sparse, Ordered Keyposes Make LLM Agents Versatile and Efficient Robot Manipulator

**arXiv**: [2611.34750](https://arxiv.org/abs/2611.34750) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, keypose-policy, training-free-agent, motion-planning, cost-efficiency, droid, Electronic Engineering | **Categories**: cs.CV, cs.RO | **Pages**: 23

**Authors**: Xiang Li; Hongyu Zhou; Ya-Li Li; Tao Li; Rui Zhang; Junjie Lai; Weihua Zhang; Shengjin Wang

**Affiliation**: Department of Electronic Engineering, Tsinghua University; NVIDIA

**Abstract**

> LLM agents have made remarkable progress in robot manipulation, yet they suffer from expensive inference, dense step-by-step control, and tool bottlenecks. We introduce SOLVE, a training-free, versatile and efficient agent policy: a multimodal LLM agent writes a sparse, ordered sequence of 6-DoF end-effector keyposes per call, observes the result, and writes the next, while a motion planner interpolates between them. The agent decides the number and spacing of keyposes for both fast long-range motion and fine-grained manipulation. This granularity matches the sparsity of teleoperated manipulation: most demonstrations in DROID can be compressed into a few keyposes instead of dense actions. SOLVE grounds keyposes with sparse depth queries answered by noisy sources, such as multi-view triangulation, stereo, or monocular depth, and copes with that noise itself. It also improves from execution feedback, reflecting on its own rollouts and distilling a few rules per task. SOLVE reaches state-of-the-art performance of 74.5% on RoboDojo and 84.5% on RoboLab, with only $1.7 per episode on average, 12x less than previous dense-control agent policies. On a real robot, the same agent achieves an 88% success rate (75 of 85 episodes) over 16 challenging zero-shot tasks. Our project page is at https://serenos.github.io/solve-website.

**Key findings**

- **Finding**: SOLVE 在 RoboDojo 与 RoboLab 上分别取得 74.5% 与 84.5% 成功率，平均每集成本 0.5 美元（GPT-6.1 Sol）或 1.7 美元（GPT-6 Astra），相对 21.1 美元的 GPT-6 Astra 逐步代理便宜 42 倍与 12 倍；真机 16 个零样本任务成功 75/85 即 88%。
- **Inference**: 遥操作演示本身是稀疏的，把这一稀疏性写进代理的输出粒度，就能用更少的模型调用换取同等成功率。
- **Recommendation**: 用 LLM 代理做操控时把控制接口设计成关键位姿序列并用稀疏深度查询定位目标，比逐步调用更省也更稳。

**Key figures**

*Framework - Manipulation is sparse, and an LLM agent can exploit it. (a) VLAs/WAMs emit dense action chunks, code-as-policy runs a program with little feedback, and LLM agents spend one call per small s*

![SOLVE: Sparse, Ordered Keyposes Make LLM Agents Versatile and Efficient Robot Manipulator - framework](res/2611.34750_framework.png)

*Result - Overview of SOLVE. At each call, the multimodal LLM agent queries a few pixels, which return depth through epipolar matching across cameras or monocular depth estimation, and writes an order*

![SOLVE: Sparse, Ordered Keyposes Make LLM Agents Versatile and Efficient Robot Manipulator - result](res/2611.34750_result.png)

**Why this ranks #18**: SOLVE 让多模态 LLM 每次调用只写一组稀疏有序的 6-DoF 末端关键位姿、由运动规划器插值，RoboDojo 74.5%、RoboLab 84.5%，每集成本仅 1.7 美元、比逐步控制代理低 12 倍，真机 16 个零样本任务成功率 88%（75/85）。

---

### 19. Cairn: Object-Centric 3D Trajectory Priors for Steering Frozen VLAs

**arXiv**: [2611.34914](https://arxiv.org/abs/2611.34914) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, frozen-vla, test-time-steering, se3-trajectory-prior, hierarchical-planning, libero-pro, University of Pennsylvania | **Categories**: cs.CV, cs.RO | **Pages**: 13

**Authors**: Agelos Kratimenos; Kostas Daniilidis; Evangelos Chatzipantazis

**Affiliation**: University of Pennsylvania; Robotics Institute, Athena RC

**Abstract**

> Vision-language-action models (VLAs) are capable low-level controllers, but they tie where objects go to the layouts they were trained on: when objects are moved or obstacles block the way, they carry them to the wrong place or into collisions. Fine-tuning on new layouts needs robot data for each one and erodes skills the model already has. We introduce Cairn, which keeps the VLA frozen and steers it at test time along learned 3D trajectories of the object in its gripper. A small prior reads point clouds of the scene and the held object, along with its pose when grasped and the instruction, and samples SE(3) trajectories up to its release that lead it around obstacles and turn it to fit through gaps. The prior and the VLA form the two levels of a hierarchical planner in which feedback runs both ways: the VLA's intended motion chooses and reshapes the trajectories, and the chosen one guides the VLA's denoising. Its predicted actions, mapped to the held object's poses through the grasp, are pulled toward the next waypoint, while the VLA's weights stay untouched. Across 1,941 held-out LIBERO scenes with displaced objects and obstacles, Cairn raises the success rate of a frozen π0.5 from 24.5% to 95.1%, above that of a π0.5 fine-tuned on our training layouts, without hurting standard LIBERO. On the third-party LIBERO-PRO benchmark, it raises success from 27.3% to 38.0%, and from 54.4% to 81.1% on the episodes it steers. On a real Franka, with a prior trained purely in simulation, it guides the frozen DROID π0.5 around an obstacle and to a placement at the limit of the arm's reach, where it otherwise fails. All code, models and data will be made public.

**Key findings**

- **Finding**: 在 1941 个含位移物体与障碍的留出 LIBERO 场景中，Cairn 把冻结的 π0.5 成功率从 24.5% 提到 95.1%，超过在同样布局上微调的 π0.5 且不损伤标准 LIBERO；LIBERO-PRO 上从 27.3% 提到 38.0%，被引导回合从 54.4% 提到 81.1%。
- **Inference**: 先验输出的是搬运物体自身的 SE(3) 轨迹而不是末端速度，因此绕障与转向的决策可以与 VLA 的低层控制解耦。
- **Recommendation**: 遇到布局变化先试冻结策略加物体轨迹先验的测试时引导，比为每个新布局重新采机器人数据微调更省。

**Key figures**

*Framework - A 3D object route steers a frozen VLA. (a) Cairn’s selected SE(3) route ξ⋆(dots: waypoints) carries the box from grasp pose A past the pillar; each track follows one box point as the box tur*

![Cairn: Object-Centric 3D Trajectory Priors for Steering Frozen VLAs - framework](res/2611.34914_framework.png)

*Result - Overview. (a) From scene points S, object points G at grasp pose A and instruction ℓ, the prior samples routes of SE(3) waypoints attending to nearby scene tokens (Sec. 3.1). Each track of t*

![Cairn: Object-Centric 3D Trajectory Priors for Steering Frozen VLAs - result](res/2611.34914_result.png)

**Why this ranks #19**: Cairn 冻结 VLA，只用学到的物体三维轨迹先验在测试时引导它，在 1941 个含位移物体与障碍的 LIBERO 场景中把 π0.5 成功率从 24.5% 抬到 95.1%，LIBERO-PRO 上从 27.3% 到 38.0%、被引导回合从 54.4% 到 81.1%。

---

### 20. VIRGO: A Visuomotor Generalist for Whole-Body Humanoid Interaction

**arXiv**: [2611.35328](https://arxiv.org/abs/2611.35328) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, humanoid, sim-to-real, motion-capture-distillation, visuomotor-policy, dagger, Carnegie Mellon University | **Categories**: cs.RO | **Pages**: 19

**Authors**: Jinxian Zhou; Lin Wu; Xiangyu Huang; Yifan Sun; Siyuan Li; Peiqi Yu; Ziyu Xu; Changliu Liu

**Affiliation**: Carnegie Mellon University; University of Glasgow

**Abstract**

> A key open challenge in humanoid robotics is learning a single policy that autonomously performs diverse whole-body interactions using onboard perception. Existing motion trackers often lack visual feedback, whereas perceptive policies typically specialize in individual task families. Contact-rich robot data remains costly to collect. We introduce VIRGO, a visual sim-to-real framework that learns diverse interactions from human demonstrations without teleoperated robot training data. Our approach trains state-based Reinforcement Learning (RL) experts on retargeted motion-capture (MoCap) trajectories and distills them into one reference-conditioned visuomotor diffusion policy through mixed Behavior Cloning (BC) and online DAgger. The resulting policy follows MoCap or video-derived references, using egocentric visual feedback to maintain the intended interaction in a closed loop. Experiments span moving-object interaction, climbing, and sitting, with a mean trajectory completion ratio of 0.828 on held-out object-interaction references, outperforming the evaluated deployable baselines. The same frozen policy transfers zero-shot to a Unitree G1 across human references and scene variations, without task-specific fine-tuning. Project website: https://virgo-humanoid.github.io/.

**Key findings**

- **Finding**: VIRGO 在留出物体交互参考上平均轨迹完成率达 0.828，优于所评可部署基线；同一冻结策略零样本迁移到 Unitree G1，覆盖移动物体交互、攀爬与坐下三类全身交互且无需任务专属微调。
- **Inference**: 把 MoCap 参考统一成接口后，多个运动组专家可以汇入同一个视觉策略，从而免去昂贵的接触数据采集。
- **Recommendation**: 全身交互任务可先做状态化 RL 专家再蒸馏成视觉策略，用动作捕捉参考替代真机遥操作数据。

**Key figures**

*Framework - VIRGO enables a single visuomotor policy to perform diverse whole-body interactions, transferring zero-shot from simulation: (a) object interaction, (b) sitting, and (c) climbing, shown as t*

![VIRGO: A Visuomotor Generalist for Whole-Body Humanoid Interaction - framework](res/2611.35328_framework.png)

*Result - VIRGO overview. 1) Human demonstrations are retargeted into robot references. 2) The references are tracked by state-based RL experts. 3) The experts’ rollouts are then distilled into one re*

![VIRGO: A Visuomotor Generalist for Whole-Body Humanoid Interaction - result](res/2611.35328_result.png)

**Why this ranks #20**: VIRGO 用状态化 RL 专家跟踪重定向 MoCap，再经 BC 与在线 DAgger 蒸馏成单一参考条件的视觉运动扩散策略，不需要遥操作机器人数据；在留出物体交互参考上平均轨迹完成率 0.828，同一冻结策略零样本迁移到 Unitree G1。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- world_embodied axis final count: 20
- Wild-cards in this axis: 0
- Figure assets: 2026-11-30/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-11-30_world_embodied_entry.md`.
