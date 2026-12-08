# Mine Arxiv Daily Digest - 2026-12-08 (具身智能与世界模型 Axis, 18 papers)

**Generated**: 2026-12-08 23:00 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-12-05,2026-12-06,2026-12-07 (announced 2026-12-08 01:00 UTC)

**Batch window**: 2026-12-04T19:00:00Z .. 2026-12-07T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: world_embodied (18 papers, base 15, cap 20)

**Directions**: world_model (10), embodied_ai (8)

**Selection**: 18 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 世界模型、学习型模拟器与具身智能，含移动操作、人形控制、触觉反射、VLA 策略与面向具身任务的强化学习

**Wild-card**: 0 篇 —— world_model 132 篇、embodied_ai 456 篇够格候选都远超本轴 18 个席位，本轴没有启用任何补位名额，且有 44 篇 rel≥9 因上限与让位约束落选。

本轴 18 篇超 base 15 三篇：world_model 10 篇（基准 7）、embodied_ai 8 篇（基准 8）。world_model 超基准 3 个名额，由同轴内 embodied_ai 让位（它有 44 篇 rel≥9 供给、拿到 8 篇）。本轴主线是「让人形与世界模型规模化、并让评测可信」。

---

## 世界模型与学习型模拟器 · `world_model` (10 papers)

10 篇的主线是「让世界模型既算得起、又敢用」。效率与规模化：LinearEWM 用 RPE 加多视角 Plücker 的 URAE 适配器驱动四步蒸馏，RoboTwin 从 71.5% 升到 98.0%、LIBERO 从 88.1% 升到 96.8%。物理接地：PhySpark 用理想刚体仿真作物理先验、共享 diffusion transformer 联合预测视频与 3D 运动，Physics-IQ 相对提升最高 10.8%，16B 追平 64B 的 Super，RoboTwin 2.0 成功率从 81.6% 升到 89.9%；FieldProbe 让世界模型从短探针视频读出隐藏力场并按耦合强度组合，805 组评测上固定物理定律比学习式组合高 0.42 TDS。安全：CS-WAM 配免 QP 求解器的 conformal 安全包络，2400 次闭环里 OOD 碰撞从 49.0% 降到 0.0%。记忆：PanoPact 让同一未观测空间在两个视频间一致性达 32.9 dB（既有最好 19.4 dB）；AnyWM 读任意 VLA 轨迹预测遮挡物再出现位置，Peekaboo 从 52.9% 升到 78.2%。

### 1. FieldProbe: Evidence-Grounded Composition of Hidden Force Fields in World Models

**arXiv**: [2612.07343](https://arxiv.org/abs/2612.07343) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-model, latent-dynamics, jepa, force-field-inference, probe-video, Physics | **Categories**: cs.AI, cs.CV, cs.LG | **Pages**: 48

**Authors**: Ruiqi Wang; Jingtong Hu

**Affiliation**: Department of Physics, University of California San Diego; Department of Mathematics, University of California, Riverside

**Abstract**

> Video and world models observe moving objects but not the invisible fields, such as gravity or electric fields, that move them at a distance. We introduce FieldProbe, which makes such fields readable to a world model. A reader turns a short probe video, in which a few probes move through the field, into acceleration maps. We compose these maps with the known physical law for each object's coupling, the strength and sign with which it responds to the field. The reader learns only from the probes' own measurements, separately from any predictor, so one reader serves several world models; true field maps are the oracle reference (perfectly read maps). The hard case is a coupling that no probe shares: in $a=g+ηE$, the two probe species (neutral and unit-charge) reveal $g$ and $g+E$, and every other coupling needs a combination of the two. We score predictions with the twin difference score (TDS): 1 when the change in motion caused by changing only the field or only the coupling is predicted exactly, 0 when it is ignored. In a latent world model on frozen V-JEPA 2.1 features, a pre-registered evaluation on 805 new groups passed all three primary tests: the fixed law beat learned composition by 0.42 TDS at couplings $\pm 1.5$, outside the training range (0.32 at the training couplings); the reader beat interpolation by 0.37 with six probes per species on new fields from the training families; and the predictor responded to true maps (0.53). In a separate development experiment, the same probe-video fields, measured at every probe site and given to two object-centric world models, extend the method to several objects (TDS of the object whose coupling changes: 0.77 for a model given object masks and 0.27 for one that must find the objects; 0.03 and -0.05 without the field); with six probes per species, the unchanged reader adds 0.15 and an unresolved 0.03 TDS over interpolation.

**Key findings**

- **Finding**: 固定物理定律的组合方式在训练范围外的耦合 ±1.5 上比学出来的组合高 0.42 TDS（训练耦合上高 0.32）；每种探针 6 个时读者比插值高 0.37 TDS；喂入真场时预测器响应 0.53；整套评估在冻结的 V-JEPA 2.1 特征上预注册于 805 组新数据。
- **Inference**: 场与耦合的组合本身是可解析的线性关系，写死成物理定律就能外推，而让网络从数据里学组合会在训练范围外崩掉——世界模型缺的不是容量，而是把不可观测量组合进来的那一步。
- **Recommendation**: 要让潜空间世界模型处理不可见的场，先用探针视频测出加速度图再按已知耦合组合，不要端到端让网络隐式学组合；把读者单独冻结复用，一个读者即可同时服务多个世界模型。

**Key figures**

*Framework - Read, compose, act. (1) A sparse probe video shows neutral and unit-charge probes released from rest in hidden fields; a tracker gives one point measurement per probe. (2) A masked-probe rea*

![FieldProbe: Evidence-Grounded Composition of Hidden Force Fields in World Models - framework](res/2612.07343_framework.png)

**Why this ranks #1**: 世界模型看不见重力、电场这类「看不见的场」，它只看到被推动的物体。它让一段探针视频变成加速度图，再按物体与场之间的已知耦合（强度与符号）把图组合回去；读者只从探针自己的测量里学、不依赖任何预测器，因此一个读者能同时服务多个世界模型。在冻结的 V-JEPA 2.1 特征上做的潜空间世界模型里，预注册的 805 组新数据上三项主检验全部通过：固定物理定律在训练范围外的耦合 ±1.5 上比学出来的组合高 0.42 TDS（训练耦合上高 0.32），每种探针 6 个时读者比插值高 0.37，喂入真场时预测器响应 0.53。

---

### 2. PhySpark: Physics-Aligned Post-Training for Video World Models

**arXiv**: [2612.08573](https://arxiv.org/abs/2612.08573) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, video-world-model, physics-post-training, diffusion-transformer, joint-3d-prediction, rigid-body-sim, Johns Hopkins University | **Categories**: cs.CV | **Pages**: 26

**Authors**: Deming Li; Shuang Wu; Yuke Zhu; Yilun Du; Hongyuan Yuan

**Affiliation**: Johns Hopkins University; NVIDIA; The University of Texas at Austin; Harvard University

**Abstract**

> While modern video world models generate visually realistic videos, they often struggle to predict object motion and physical interactions accurately. To address this limitation, we propose PhySpark, a novel post-training framework that leverages simple, idealized rigid-body simulations, analogous to physicists' thought experiments, to improve physical understanding in video world models. PhySpark jointly predicts video and 3D motion through a shared diffusion transformer, allowing physical constraints on 3D outputs to improve the physical accuracy of generated videos. Video generation at inference requires neither explicit physical parameters nor a dedicated 3D branch; when physical parameters are available, parameter-conditioned PhySpark uses them to guide generation. Our training pipeline uses 11.29 hours of simulated physical events captured from different viewpoints. Evaluations on held-out simulated episodes demonstrate improved physical understanding across diverse scenarios, reflected in more accurate motion predictions. Across three video backbones, PhySpark achieves relative gains of up to 10.8% over video-only fine-tuning on Physics-IQ Solid Mechanics. PhySpark-tuned Cosmos 3 Nano (16B) matches Cosmos 3 Super (64B) on this benchmark, with parameter conditioning and scale selection further increasing its relative gain to 27.1%. On seven RoboTwin 2.0 tasks, a PhySpark-tuned policy improves mean success from 81.6% to 89.9% over the pretrained-model policy.

**Key findings**

- **Finding**: 训练只用了 5,469 个 episode、合计 11.29 小时理想刚体仿真；模型在 Physics-IQ 固体力学上相对纯视频微调最高提升 10.8%，16B 的 Cosmos 3 Nano 调优后持平 64B 的 Cosmos 3 Super，叠加参数条件与规模选择把相对增益推到 27.1%。
- **Inference**: 物理一致性不需要专用的物理参数分支或 3D 分支，只要让 3D 预测与视频在同一个扩散骨干里联合去噪，3D 侧施加的约束就会反过来约束生成视频——监督信号比画面本身更便宜也更有约束力。
- **Recommendation**: 想给视频世界模型补物理正确性，先别改架构，按它的做法用刚体仿真造「视频 + 3D 状态」成对数据做联合微调；推理时不需要显式物理参数，参数可得时再叠加参数条件。

**Key figures**

*Framework - We present PhySpark, a post-training framework that improves the physical understanding of video world models. In- spired by physicists’ thought experiments, our training data depict simple,*

![PhySpark: Physics-Aligned Post-Training for Video World Models - framework](res/2612.08573_framework.png)

*Result - PhySpark overview. (a) Co-training. A simulated video and its 3D state, represented as a geometry video in physical units, are encoded by frozen VAEs and denoised jointly by one shared DiT.*

![PhySpark: Physics-Aligned Post-Training for Video World Models - result](res/2612.08573_result.png)

**Why this ranks #2**: 视频世界模型画面像但物理不对，它把「物理学家思想实验」搬进后训练：用理想刚体仿真生成同时含视频与 3D 状态的训练数据，让一个共享 DiT 同时去噪 RGB 与以物理单位表示的几何视频，把 3D 侧的物理约束传导到生成视频上。训练只用了 5,469 个训练 episode、共 11.29 小时仿真（整个集合 6,201 个 episode、28 个场景类别、十二个物理族）。在 Physics-IQ 固体力学上相对纯视频微调最高提升 10.8%，调优后的 Cosmos 3 Nano（16B）持平 Cosmos 3 Super（64B），叠加参数条件与规模选择后相对增益达 27.1%；在 RoboTwin 2.0 七个任务上，策略平均成功率从 81.6% 升到 89.9%。

---

### 3. LinearEWM: Linear-Time Action-Conditioned Embodied World Model as Robot Simulator

**arXiv**: [2612.10559](https://arxiv.org/abs/2612.10559) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-model, action-conditioning, linear-attention, robot-simulator, action-chunking, Peking University | **Categories**: cs.RO | **Pages**: 18

**Authors**: Hongyu Yan; Jiahang Cao; Hang Lai; Hangjun Ye; Tao Kong; Xinghang Li; Yadong Mu

**Affiliation**: Peking University; Shanghai Jiao Tong University; Xiaomi Corporation; Beijing Key Laboratory of Intelligent Driving Foundation Models and Simulation

**Abstract**

> Robot policy learning requires extensive interaction, yet exploration on physical hardware is costly and poses safety risks. A substantial sim-to-real gap limits the transfer of policies trained in physics-based simulators. To address these challenges, we introduce LinearEWM, a video world model that acts as a fast, closed-loop simulator for robot manipulation. Given a sequence of end-effector poses and gripper states, it predicts what the head camera and the two wrist cameras will see next. Our robot action positional embedding RPE encodes dual-wrist poses using per-token ray-coordinate transforms with linear complexity. Multiview Plücker encodes robot actions as dense ray fields aligned with the head and wrist views and injects the resulting features as per-token residuals. Together, these encodings form Unified Robot Action Encoding URAE, a lightweight adapter (0.2x the backbone parameters) that conditions a pretrained video transformer on robot actions. Furthermore, LinearEWM pairs the hybrid-attention Sana Video 2.0 backbone with four-step distillation for closed-loop video generation. On the official TriWorldBench benchmark for video generation quality, LinearEWM achieves the state-of-the-art score. We also validate LinearEWM as a simulator for improving downstream robot policies. Policies trained on its generated videos gain 26.5 points on RoboTwin (from 71.5% to 98.0%) and 8.7 points on LIBERO (from 88.1% to 96.8%) over their SFT baselines. Finally, real-robot experiments show that a policy trained on LinearEWM rollouts achieves improvements comparable to one trained on real-robot data.

**Key findings**

- **Finding**: URAE 只是主干 0.2 倍参数的适配器，四步蒸馏后在单张 RTX 4090 上约 1 秒生成 40 帧 480p 片段，相对全注意力在 40 帧处快 2.80 倍；用它生成的视频训策略，RoboTwin 成功率从 71.5% 升到 98.0%，LIBERO 从 88.1% 升到 96.8%。
- **Inference**: 机器人仿真真正稀缺的不是渲染保真度而是闭环延迟——只要每步交互能压到秒级，「用世界模型当模拟器」就比物理仿真器多出真实数据分布，而线性注意力加多步蒸馏是同时压住质量与延迟的可行组合。
- **Recommendation**: 想用视频世界模型替代物理仿真器做策略训练，先按它的路线把动作编码做成线性复杂度的适配器（RPE 加多视角 Plücker），再用四步蒸馏把闭环延迟压到秒级，否则闭环采样的成本会吃掉全部收益。

**Key figures**

*Framework - Linear-time action-conditioned world simulation. Given one observation and a policy action sequence, LinearEWM predicts synchronized tri-view futures in RoboTwin (a) and with π0.5 (b), retur*

![LinearEWM: Linear-Time Action-Conditioned Embodied World Model as Robot Simulator - framework](res/2612.10559_framework.png)

*Result - LinearEWM architecture. (a) The denoiser repeats three gated linear-attention blocks and one softmax block. In closed loop, the policy proposes an action chunk and LinearEWM generates the ne*

![LinearEWM: Linear-Time Action-Conditioned Embodied World Model as Robot Simulator - result](res/2612.10559_result.png)

**Why this ranks #3**: 物理仿真器有 sim-to-real 差距、真实硬件交互又贵，它把视频世界模型改造成机器人闭环仿真器：输入一段末端执行器位姿与夹爪状态序列，预测头部相机与两路腕部相机接下来会看到什么。关键是把动作编码做成线性复杂度——RPE 用逐 token 的光线坐标变换编码双腕位姿，多视角 Plücker 把机器人动作表示成与头部/腕部视角对齐的稠密光线场，两者合成 URAE 这个只有主干 0.2 倍参数的轻量适配器；再配 Sana Video 2.0 的混合注意力骨干与四步蒸馏，单张 RTX 4090 约 1 秒生成 40 帧 480p 片段。

---

### 4. CLoSe-WAM: Closed-Loop Self-Correction for World-Action Driving Models

**arXiv**: [2612.05381](https://arxiv.org/abs/2612.05381) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-action-model, closed-loop, driving, self-correction, execution-calibration, University of Southern California | **Categories**: cs.CV, cs.RO | **Pages**: 9

**Authors**: Fengcheng Yu; Dhruv Parikh; Thang Vu; Maulik Bhatt; Yu Zeng; Junjie Ye; Igor Vasiljevic; Rowan Thomas McAllister; Charles C Ochoa; Yue Wang; Vitor Campagnolo Guizilini

**Affiliation**: University of Southern California; Woven by Toyota; Toyota Research Institute

**Abstract**

> Driving world-action models (WAMs) jointly generate future video and vehicle trajectories. A WAM trained on human driving logs sees the outcomes of the driver's actions but receives no feedback on its own plans. We introduce CLoSe-WAM, which uses closed-loop self-correction to improve both the plans it generates and how closely the vehicle follows them. During training, the WAM drives in scenes reconstructed from real logs until a privileged teacher takes over. This slow loop trains the WAM on both the teacher's recovery trajectory and the video rendered along it. In a second round, we train on counterfactual pairs of drives through the same scene. For example, the teacher demonstrates how to respond both when a lead vehicle brakes and when it keeps moving. At deployment, the fast loop compares requested turns with measured heading changes and increases the lateral displacement of the next plan when the vehicle consistently turns less than requested. This calibration requires neither retraining nor a controller model. On the NavSafe closed-loop benchmark, our 16B model achieves a mean driving score of 75.8 across three evaluation seeds, setting a new state of the art for both world-action models and end-to-end planners.

**Key findings**

- **Finding**: 16B 模型在 NavSafe 闭环基准上三个随机种子平均驾驶分 75.8，刷新世界-动作模型与端到端规划器的最好成绩；4B 版本平均 71.0；其中慢环训练带来 14.3 分提升，部署时免重训的执行校准再补 4.0 分。
- **Inference**: 只学人类日志的模型无法知道自己动作的后果，而教师接管产生的补救轨迹恰好覆盖了「自己开错会怎样」这段分布；把这个分布补回去，比继续加日志或换更大骨干更能修掉规划与执行之间的错位。
- **Recommendation**: 做驾驶世界-动作模型时，先造「教师接管 + 沿接管轨迹渲染视频」的慢环训练数据，再加一轮同场景反事实配对；部署侧不必重训，用请求转向与实测航向的差值在线校准横向位移即可。

**Key figures**

*Framework - A world-action model trained on human logs is never corrected by the consequences of its own behavior. (a) Along a logged human trajectory, the plans of the model (dots) follow the log but are*

![CLoSe-WAM: Closed-Loop Self-Correction for World-Action Driving Models - framework](res/2612.05381_framework.png)

*Result - CLoSe-WAM uses driving feedback during training (slow loop, a–c) and deployment (fast loop, d). (a) A teacher takes over and demonstrates a recovery. (b) Changing one vehicle’s behavior create*

![CLoSe-WAM: Closed-Loop Self-Correction for World-Action Driving Models - result](res/2612.05381_result.png)

**Why this ranks #4**: 驾驶世界-动作模型只看过人类驾驶日志的后果，却从不知道自己开的方案会怎样，于是它在弯道与让行上会漂。它用闭环自纠同时改善「规划的方案」和「车实际走得多贴方案」：训练阶段让 WAM 在真实日志重建的场景里自己开，直到特权教师接管，把教师的补救轨迹与沿该轨迹渲染的视频一起训；第二轮再用同一场景的反事实配对训练（教师分别演示前车刹车与继续行驶两种情形）；部署时的快环只比较「请求的转向」与「实测航向变化」，若持续转不够就加大下一段方案的横向位移，全程不需重训练也不需控制器模型。

---

### 5. SirenScene: Evaluating Video World Models in Emergency-Vehicle Scenarios

**arXiv**: [2612.06567](https://arxiv.org/abs/2612.06567) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, benchmark, video-world-model, autonomous-driving, traffic-simulation, emergency-vehicle, Rochester Institute of Technology | **Categories**: cs.CV | **Pages**: 26

**Authors**: Yang Chen; Yicheng Zhu; Tianmu Zhao; Fan Zuo; Zhenning Li; Tao Li; Zilin Bian

**Affiliation**: Rochester Institute of Technology; CVS Health; New York University; University of Macau; City University of Hong Kong

**Abstract**

> Recent video world models can generate visually convincing driving scenes, but their ability to reproduce realistic traffic interactions remains uncertain. In particular, it is unclear whether these models can capture how surrounding vehicles adapt their behavior when an event changes their driving obligations. We investigate this question through emergency-vehicle (EMV) encounters, where appropriate responses depend on warning signals, road geometry, and the positions of nearby vehicles. We introduce SirenScene, an image-to-video benchmark containing eight CARLA scenarios with controlled emergency conditions and simulation-grounded road geometry. For conditions involving an EMV, matched inputs share the same initial frame and differ only in the description of its lights and siren without specifying how surrounding vehicles should respond. We develop a map-based evaluation pipeline that reconstructs vehicle movements from generated videos and assesses three dimensions: visual plausibility, traffic realism, and physical consistency. The evaluation is validated using scripted CARLA trajectories and supported by reference interactions from SUMO-CARLA co-simulation. Across ten open-weight models and 1,160 generated videos, activating the EMV's lights and siren produces no statistically distinguishable improvement in strict yielding in the chase-camera view (paired difference -0.004, 95% CI [-0.026, 0.017]). These results reveal a gap between generating emergency-vehicle scenes and generating the corresponding traffic responses.

**Key findings**

- **Finding**: 跨十个开放权重模型、1,160 段生成视频，打开应急车辆的灯光与鸣笛在跟车视角下对严格让行没有统计可辨的提升——配对差 -0.004，95% 置信区间 [-0.026, 0.017]，合并后的严格让行率是信号关闭 0.087、双信号全开 0.084。
- **Inference**: 生成「应急车辆场景」与生成「对应的交通反应」是两种不同能力，当前模型把前者的视觉线索学会了，却没有把它变成周围车辆的让行行为，所以靠提示词加条件根本补不上这个缺口。
- **Recommendation**: 评估驾驶世界模型时别只看画面质量，用应急车辆这类「行为义务随事件改变」的场景配对输入直接测交通反应；条件遵循率在跟车视角只有 0.30 到 0.72，提示词根本不是瓶颈。

**Why this ranks #5**: 视频世界模型能生成像样的驾驶场景，却不确定它们会不会让周围车辆做出正确反应。它用八个 CARLA 场景做图像到视频基准，覆盖可控的应急车辆条件，并配仿真真值的道路几何：涉及应急车辆时，配对输入共享同一初始帧、只改灯光与鸣笛的描述，不规定周围车辆该怎么反应。评测管线从生成视频里重建车辆运动，分视觉合理性、交通真实性、物理一致性三个维度打分，用脚本化 CARLA 轨迹验证，并以 CARLA 与 SUMO 协同仿真的参考交互作支撑。

---

### 6. Being Before Seeing: Persistent Video Worlds on Geometric Scaffolds

**arXiv**: [2612.07009](https://arxiv.org/abs/2612.07009) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-model, 3d-scaffold, persistent-memory, few-step-video, scene-authoring, University of Hong Kong | **Categories**: cs.CV | **Pages**: 14

**Authors**: Yi-Hua Huang; Peter Hedman; Tuotuo Li; Ziyi Yang; Jan-Michael Frahm; Johannes Kopf; Xiaojuan Qi

**Affiliation**: University of Hong Kong; Meta

**Abstract**

> Interactive video worlds for self-driving, embodied AI, and entertainment require controllable navigation, persistent appearance, and dynamic environments that respond to actions and simulation. Existing camera-conditioned causal, few-step video models often drift from commanded trajectories, especially during turns, mislocalize memory inferred from generated frames, and render inconsistent revisits. Onto grounds its causal, few-step renderer in an explicit 3D scaffold established before rendering: it conditions on scaffold depth to follow commanded cameras, stores generated appearance in memory attached to the scene and moving objects, and retrieves this memory on revisits and during object motion. The scaffold also provides a common interface for user actions, physics simulation, and game logic, enabling shared exploration and editing, dynamic objects with persistent appearance, programmable gameplay, and simulations of fluids, fire, and smoke. Across our experiments, Onto precisely tracks commanded cameras, renders consistent revisits, and shows little image-quality degradation, outperforming the causal few-step video world models we evaluate and baselines that place memory with the same scaffold. The same simulated robot trajectory can be rendered under different prompts, offering a route to visual data generation for embodied AI. Scaffolds can be authored from a single photo or text prompt via coding agents, or imported from real-world captures and game engines. We introduce Scene Harness, an optional outdoor authoring tool that encapsulates construction at every level behind semantic parameters set by a lightweight LLM. It builds a 500,m tile in under five minutes on average at low per-tile cost, spanning cities, towns, villages, and natural landscapes in ancient, modern, and futuristic settings.

**Key findings**

- **Finding**: Scene Harness 的场景语言从 50 个场景函数展开到 260 个布局函数、516 个建筑、植物与物体函数以及 431 个地面与水体函数，轻量 LLM 平均不到五分钟就能生成一个 500 米场景块；视频渲染器用 Wan2.2-TI2V-5B 骨干。
- **Inference**: 少步因果视频模型的漂移与重访不一致，本质是几何没有独立于像素存在——一旦让 3D 脚手架承担相机约束与记忆寻址，轨迹跟随与一致性就不再依赖模型记住自己生成过什么。
- **Recommendation**: 要做可交互的持久世界，先把 3D 脚手架建出来再渲染，让深度驱动相机、让外观记忆挂在脚手架上；脚手架同时作为动作与物理仿真的接口，同一条轨迹即可批量产出不同提示词的训练视频。

**Key figures**

*Framework - World Generated by ONTO. Our method (ONTO) creates a persistent 3D world and then renders views from it with spatial memory. The 3D scaffold (insets) also serves as a proxy for editing, simu*

![Being Before Seeing: Persistent Video Worlds on Geometric Scaffolds - framework](res/2612.07009_framework.png)

*Result - ONTO follows the orbit trajectory; MosaicMem§*

![Being Before Seeing: Persistent Video Worlds on Geometric Scaffolds - result](res/2612.07009_result.png)

**Why this ranks #6**: 相机可控的少步因果视频模型在转弯时会偏离指令轨迹、把生成帧里的记忆放错位置、重访时画面不一致。它的做法是把几何放在外观之前：在渲染之前先建立显式的 3D 脚手架，用脚手架深度约束相机按指令走，把生成的外观挂到场景与运动物体上存取，重访和物体运动时再取回记忆；同一脚手架还充当用户动作、物理仿真与游戏逻辑的公共接口，于是同一条机器人轨迹可以换不同提示词渲染，直接变成具身 AI 的视觉数据源。配套的 Scene Harness 用轻量 LLM 生成 500 米见方的场景块，平均不到五分钟一块。

---

### 7. CS-WAM: Conformal Safety-Shielded Latent World-Action Models for Real-Time Out-of-Distribution Autonomous Driving

**arXiv**: [2612.07204](https://arxiv.org/abs/2612.07204) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-action-model, conformal-prediction, safety-filter, ood-driving, real-time, School of Transportation Science and | **Categories**: cs.LG, cs.RO | **Pages**: 7

**Authors**: Jianxun Cui; Ping Wu; Tianhao Yang

**Affiliation**: School of Transportation Science and Engineering, Harbin Institute of Technology; Chongqing Research Institute of HIT; Chongqing Changan Automobile Co., Ltd.; Faculty of Computing, Harbin Institute of Technology

**Abstract**

> End-to-end driving planners and latent world-action models (WAMs) achieve strong open-loop accuracy in nominal traffic, yet suffer severe safety degradation under closed-loop out-of-distribution (OOD) shifts such as dense traffic, sensor blindspots, and actuator degradation. A real-world audit on paired 3D semantic occupancy reveals a primary failure mode: learned clearance predictors exhibit overconfident hallucination when perception degrades, while iterative quadratic-programming (QP) safety filters incur high tail latency and fail under unmodeled OOD dynamics. We propose CS-WAM, a Conformal Safety-Shielded Latent World-Action Model equipping compact latent WAMs with distribution-free online safety envelopes and millisecond-level longitudinal shielding. CS-WAM couples unclipped Online Adaptive Conformal Inference (ACI) over max-over-horizon optimistic residuals with an exact closed-form box-constrained longitudinal KKT shield via batched gradient-free rollouts. We prove a delayed-feedback O(H/(T gamma)) miscoverage bound under arbitrary non-stationary OOD shifts, zero intervention during nominal safe cruise, and O(H) complexity without a QP solver. Across five seeds on Occ3D-nuScenes and OccStress-nuScenes, CS-WAM maintains 89.8%-90.5% coverage where static conformal prediction collapses to 42.5%-51.4%; across 2,400 closed-loop MetaDrive episodes, CS-WAM eliminates collisions across all four ID/OOD suites (49.0% to 0.0% in OOD traffic, cutting total violations from 59.0% to 31.0%) at 1.59 ms median latency (618 Hz, 3.56x lower P99 than CBF-QP). By uniting distribution-free online uncertainty quantification with exact closed-form control projection, CS-WAM establishes a verifiable, real-time blueprint for deploying learned WAMs on safety-critical vehicles.

**Key findings**

- **Finding**: 在五个随机种子的 Occ3D-nuScenes 与 OccStress-nuScenes 上，CS-WAM 保持 89.8% 到 90.5% 的安全覆盖率，而静态保形预测塌到 42.5% 到 51.4%、无屏蔽时更只有 24.4% 到 26.4%；2,400 段 MetaDrive 闭环 episode 里四个 ID/OOD 套件全部零碰撞，密集车流 OOD 从 49.0% 降到 0.0%，总违规从 59.0% 降到 31.0%，中位延迟 1.59 ms（618 Hz），P99 比 CBF-QP 低 3.56 倍。
- **Inference**: 保形预测在分布漂移下失效不是因为方法本身错，而是静态标定假设了校准集与测试集可交换；在线自适应地更新分位数、再配一个不需要迭代求解的闭式投影，才可能同时拿到分布无关的覆盖与毫秒级的控制频率。
- **Recommendation**: 给学习式规划器做安全兜底时，优先解决净空预测器在感知退化时的过度自信问题——用在线自适应保形推断管覆盖、用闭式 KKT 投影替代迭代 QP，才能同时守住安全包络与 600 Hz 以上的控制频率。

**Key figures**

*Framework - Overview of the proposed CS-WAM architecture. (1) A compact two-stream encoder Eψ maps 3D occupancy or LiDAR observations into a latent state zt and nominal action ˜ut. (2) Residual latent dyn*

![CS-WAM: Conformal Safety-Shielded Latent World-Action Models for Real-Time Out-of-Distribution Autonomous Driving - framework](res/2612.07204_framework.png)

*Result - Real-world single-frame 3D semantic occupancy clearance audit and Theorem 1 verification on Occ3D-nuScenes and OccStress-nuScenes (5 random seeds, mean ± std). (a) Empirical safety coverage (α*

![CS-WAM: Conformal Safety-Shielded Latent World-Action Models for Real-Time Out-of-Distribution Autonomous Driving - result](res/2612.07204_result.png)

**Why this ranks #7**: 端到端规划器和潜空间世界-动作模型在常规交通里开得好，一遇分布外场景（密集车流、传感器盲区、执行器退化）安全性就崩。审计发现症结是学出来的净空预测器在感知退化时会「过度自信地幻觉」，而迭代式 QP 安全滤波器既有长尾延迟又在未建模动力学下失效。它的做法是给紧凑潜空间 WAM 套一层推理期安全层：用未裁剪的在线自适应保形推断对「跨时域乐观残差的最大值」做在线安全包络，再用一个精确闭式的箱式约束纵向 KKT 屏蔽器做控制投影，并证明在任意非平稳分布外漂移下的延迟反馈失覆盖界为 O(H/(Tγ))。

---

### 8. PanoPact: Grounding Video World Models with Panoramic Memory

**arXiv**: [2612.08809](https://arxiv.org/abs/2612.08809) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-model, panoramic-memory, scene-consistency, video-generation, walkthrough, TUM | **Categories**: cs.CV | **Pages**: 16

**Authors**: Victor Tipkemper; Nedko Savov; Luc Van Gool; Daniel Cremers; Xi Wang

**Affiliation**: TUM; INSAIT, Sofia University “St. Kliment Ohridski”; MCML; University of Ulm

**Abstract**

> Video world models generate realistic walkthrough videos of diverse scenes, given input images or videos. Where the new camera looks at space the input never observed, models invent content, and a model that invents it independently for every video shows a different scene each time. Memories such as point-cloud caches or retrieved frames address this by carrying generated content from one video to the next, but they hold only what earlier videos happened to pass. We instead propose PanoPact, which generates unobserved content once, before any new video, and stores it as panoramas. In a first stage, a video model turns one input video of an indoor scene into 360-degree panoramas along its camera path, which reproduce what the video observed and fill in the rest. In a second stage, a video model generates videos along new camera paths conditioned on these panoramas. On held-out houses, two videos that pass through the same unobserved space agree at 32.9 dB PSNR, against 19.4 dB for the most consistent existing method, and remain the most consistent when the trajectories are shifted by up to 50 cm (LPIPS 0.29 against 0.48). PanoPact thus acts as a persistent scene memory and allows the video world model to show the same scene along different trajectories, even in space the input video never observed. Project page: https://panopact.github.io/

**Key findings**

- **Finding**: 在留出的房屋上，两段穿过同一未被观察空间的视频一致性达到 32.9 dB PSNR，而一致性最强的现有方法只有 19.4 dB、去掉全景记忆则降到 16.9 dB；把轨迹错开最多 50 cm 后 LPIPS 为 0.29，对照方法为 0.48。
- **Inference**: 场景一致性的瓶颈不在生成质量而在「未观察空间由谁决定」——点云缓存这类记忆只能复述已见内容，把生成责任前移到生成之前的全景阶段，未见空间才有唯一的一份真值。
- **Recommendation**: 做 walkthrough 类视频世界模型时，把「未观察空间的真值」单独生成一次并存成全景（每张八个 90 度视角、45 度步长），再让视频生成以全景为条件；否则换一条轨迹就会看到另一个房间。

**Key figures**

*Framework - PanoPact creates consistency across trajectories in previously unseen space. Panoramic grounding generates panoramas P1–P3 that keep what the input video saw and fill in the rest. Grounded v*

![PanoPact: Grounding Video World Models with Panoramic Memory - framework](res/2612.08809_framework.png)

*Result - Method overview. Stage 1: panoramic grounding generates panorama j as eight views: the input video V and the earlier panoramas Π<j are warped into the views, and eight frames of V enter as r*

![PanoPact: Grounding Video World Models with Panoramic Memory - result](res/2612.08809_result.png)

**Why this ranks #8**: 点云缓存、检索帧这类记忆只装得下先前视频恰好路过的地方，模型每生成一个新视频就自己重新编一遍没见过的空间，于是「同一个房间」每次都长得不一样。它反过来：先把没被观察到的内容一次性生成出来、存成全景图，再让视频模型沿新相机路径、以这些全景图为条件生成。第一阶段把一段室内输入视频沿相机路径转成 360 度全景（每张全景由八个 90 度视角、步长 45 度构成），既复现视频看到的部分也补齐其余；第二阶段再沿新路径生成视频。

---

### 9. SealWM: Structured Visual World Model for Reinforcement Learning

**arXiv**: [2612.10177](https://arxiv.org/abs/2612.10177) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-model, model-based-rl, rssm, representation-learning, dreamer, Case Western Reserve University | **Categories**: cs.CV | **Pages**: 10

**Authors**: Rui Yang; Yiren Lu; Yiran Qiao; Yunlai Zhou; Jing Ma

**Affiliation**: Case Western Reserve University

**Abstract**

> Many model-based reinforcement learning (MBRL) methods improve sample efficiency by training policies on trajectories imagined by a learned world model rather than relying solely on real environment interactions. Effective imagination requires capturing how the environment evolves in response to actions. Most existing methods rely on RGB reconstruction to learn world-model representations. However, accurate visual reconstruction does not guarantee that the model captures the underlying mechanisms governing how the world evolves. Inspired by the functional specialization and interaction of human visual pathways, we introduce SealWM, a structured world model that learns complementary Semantic and physical representations. SealWM organizes the deterministic recurrent state of a recurrent state-space model (RSSM) around semantic and physical representations, with the physical representation further divided into geometry and motion components. These specialized components capture different aspects of the environment while exchanging information to jointly model its evolution. In this way, SealWM integrates semantic context with physical information to model the consequences of actions, providing a structured basis for policy learning through imagination. Experiments on Atari100k and the DeepMind Control Suite show consistent gains over DreamerV3, improving Atari100k IQM by 65.1% and DMC mean return by 31.6%. These results suggest that learning complementary semantic and physical representations can make world-model imagination more effective for policy learning.

**Key findings**

- **Finding**: 在 Atari100k 全部 26 个游戏与 DMC 的 10 个任务上，SealWM 相对 DreamerV3 把 Atari100k 的 IQM 提升 65.1%，人类归一化均值从 1.150 提到 2.589，DMC 平均回报提升 31.6%；论文还给出 t=15 时 DreamerV3 预测漂移与 SealWM 分解表示的定性对照图。
- **Inference**: 重建损失低只保证像素可复原，不保证潜状态里含有「动作如何改变世界」的信息；把语义与物理分工并显式连起来，模型式强化学习的想象轨迹才不会被重建误差带偏。
- **Recommendation**: 做模型式强化学习的世界模型时，不要只用 RGB 重建当监督；按它的思路把确定性状态拆成语义、物理（几何加运动）多流并加语义到物理的循环连接，再看 Atari100k 与 DMC 上的 IQM 变化。

**Key figures**

*Framework - SealWM structures world-model representations to improve both imagination and control. (a) World model imagination. Given an observation embedding, an action, and a discrete latent represent*

![SealWM: Structured Visual World Model for Reinforcement Learning - framework](res/2612.10177_framework.png)

*Result - Overview of SealWM. At each time step, the observation ot is encoded to infer a categorical stochastic latent zt conditioned on the recurrent state ht, and the decoder reconstructs ˆot from*

![SealWM: Structured Visual World Model for Reinforcement Learning - result](res/2612.10177_result.png)

**Why this ranks #9**: 多数模型式强化学习的世界模型靠 RGB 重建来学表示，可重建得准不代表抓住了「环境如何随动作演化」的机制。它借鉴人类视觉通路的功能分工，把 RSSM 的确定性循环状态拆成语义流与物理流，物理流再分成几何与运动三个成分，各成分互相交换信息、共同建模演化，并给语义到物理的循环记忆连接提供直接通路，让腹侧流的语义信息去指导动作。

---

### 10. AnyWM: One World Model Reads Any VLA's Trajectory to Anticipate Hidden Motion

**arXiv**: [2612.11135](https://arxiv.org/abs/2612.11135) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-model, vla, occlusion, trajectory-generation, flow-matching, Computer Science and Technology | **Categories**: cs.RO | **Pages**: 7

**Authors**: Chongkei Chang; Zhidong Deng

**Affiliation**: Department of Computer Science and Technology, THUAI, Tsinghua University

**Abstract**

> When a ball rolls into a tunnel, a person does not wait for it to come out, but reaches for the exit. Vision-language-action (VLA) models, despite rapid progress in general-purpose manipulation, still struggle with such objects that keep moving while temporarily out of sight. The robot must infer the object's motion before it disappears, move in advance to where it will reappear, and grasp it the moment it does. We present AnyWM, a standalone world model that enables any VLA to manipulate such objects without modifying the VLA. VLAs differ widely inside, yet the action trajectory they output is a language they all share. AnyWM takes only this trajectory from the VLA, observes how the scene is evolving, and regenerates actions that account for where the object will be. At its core is our Trajectory Intent Decomposer, which reads from a trajectory what the VLA intends to do. Rather than learning a separate representation for each VLA, it breaks every trajectory into short motion segments and processes each with experts selected by the motion it contains, so that all VLAs share the same experts. A trajectory from an unseen VLA is then a new combination of familiar segments and can be understood without further training. For evaluation we design Peekaboo, a benchmark of 33 tasks in which every target must pass through an occluder before it can be grasped. At each tuning extent, a single set of AnyWM weights improves all six VLAs we evaluate. Average success rises from 52.9% to 78.2% for fully fine-tuned VLAs, and from 11.8% to 72.0% for VLAs that have barely been fine-tuned. AnyWM also generalizes zero-shot to GR00T N1.7, a VLA absent from its training, raising its success rate from 69.8% to 78.0%. With AnyWM, a real robot sorts parcels on a conveyor with an average success rate of 76.7%.

**Key findings**

- **Finding**: 在自建的 Peekaboo 基准（33 个任务、目标必须先经过遮挡物才能抓取、共 1,650 条人工演示）上，同一套 AnyWM 权重同时提升全部六个被测 VLA：完全微调的平均成功率从 52.9% 升到 78.2%，几乎没微调的从 11.8% 升到 72.0%；对训练中没见过的 GR00T N1.7 零样本从 69.8% 升到 78.0%，真机分拣包裹平均成功率 76.7%。
- **Inference**: VLA 之间的差异在动作轨迹这一层反而是共同的接口，因此世界模型不必为每个 VLA 学一套表示，只要把轨迹切成可复用的运动片段、对未见过的 VLA 做组合式泛化，就能一份权重覆盖所有 VLA。
- **Recommendation**: 要给任意 VLA 补「遮挡期预判」能力，不要改 VLA 本体——按它的做法把 VLA 轨迹切段并按运动选专家、在轨迹层面重生成动作，评测时用一个「目标必须先被遮挡」的任务集才能测出真实差距。

**Key figures**

*Framework - One world model for any VLA. Top: a moving target disappears into a tunnel and must be grasped right after it reappears. A VLA alone aims at where the target was last seen and arrives too late*

![AnyWM: One World Model Reads Any VLA's Trajectory to Anticipate Hidden Motion - framework](res/2612.11135_framework.png)

*Result - Architecture of AnyWM. (a) Three branches answer three questions, and a flow-matching generator regenerates the trajectory from noise under their conditions. (b) Once cut into short segments,*

![AnyWM: One World Model Reads Any VLA's Trajectory to Anticipate Hidden Motion - result](res/2612.11135_result.png)

**Why this ranks #10**: 物体滚进隧道后，人会提前伸手去出口接它；VLA 却只盯着最后一次看到的位置，等物体消失就抓空。它给任意 VLA 配一个独立的世界模型，且不改 VLA：把 VLA 输出的动作轨迹当作所有 VLA 共享的「语言」，让模型观察场景演化并重新生成计入物体将会出现在哪里的动作。核心是轨迹意图分解器——不学每个 VLA 的私有表示，而是把每条轨迹切成短运动片段、按片段包含的运动选择专家，于是未见过的 VLA 只是熟悉片段的新组合。

---

## 具身智能与机器人学习 · `embodied_ai` (8 papers)

8 篇集中在「规模化与人形」。规模化：Isaac 0.5 是 36B 开放权重具身模型，用离散 FAST 动作 token 加条件于 backbone 状态的 Flow expert 输出连续动作，提出 null-expert 路由与视频 percepts——通用视频从 1,000 小时扩到 100 万小时后，遥操作阈值从 5,884 小时降到 28 小时；WE-Dream 用 1 万小时第一人称视频做潜动作预训练，16B 人形模型真机基准上比最强基线高 42.2、51.7、65.0 个点。数据自动化：Agentic Data Curation 让 coding agent 迭代写代码、训策略并复盘失败，25 个任务 9 个基准上单任务平均成功率 98.0%，公开配方只有 39.7%。评测可信度：RoboShadow 用真机工作台的仿真影子建 51 个双臂任务、按实测物理状态判分，六个策略的仿真-真机相关系数 0.98。

### 11. Agentic Data Curation: Coding Agents Can Train Policies to Privileged-Code Success Rates

**arXiv**: [2612.06252](https://arxiv.org/abs/2612.06252) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, imitation-learning, coding-agent, data-curation, vla, teacher-student-gap, UC Berkeley | **Categories**: cs.RO | **Pages**: 16

**Authors**: Xinyue Zhu; Shuangyu Xie; Kaiyuan Chen; Uksang Yoo; Yuke Zhu; Linxi Fan; Spencer Huang; Ken Goldberg

**Affiliation**: UC Berkeley; NVIDIA

**Abstract**

> Many imitation learning robot policies are trained in simulation on demonstrations from a teacher, privileged code that reads ground-truth object states and contacts. However, these policies can perform poorly and substantially underperform the privileged code that generated their data. We call the gap between the success of privileged code and that of the policies trained on its data the teacher-student performance gap. To address this gap, we introduce Agentic Data Curation, a novel, fully autonomous Agentic Robotics paradigm that uses coding agents to iteratively write code that generates demonstrations, trains policies, evaluates and analyzes their failures and refines the code, the data and the training recipe to maximize policy success. The agents autonomously discover and fix subtle data flaws such as long pauses, ambiguous strategies and error-prone motions. Across 25 tasks on nine benchmarks, with policies from state-based BC-RNN to the vision-language-action models SmolVLA and $π_{0.5}$, average robot policy success on the eleven single tasks reaches 98.0% with Agentic Data Curation, compared with 39.7% with the benchmarks' published data and training recipes on the nine tasks that provide them, and some policies trained in simulation can transfer to real robots zero-shot. All code, data and policy checkpoints are open-sourced at https://xinyuezhu.com/agentic-data-curation/

**Key findings**

- **Finding**: 跨 25 个任务、九个基准，涵盖从状态输入 BC-RNN 到 SmolVLA 与 π0.5 的各类策略，十一个单任务上的平均策略成功率从各基准官方数据与配方在九个任务上的 39.7% 提升到 98.0%；另一组 15 个任务上平均成功率从 63.5% 提升到 94.7%，部分仿真训练的策略还能零样本转到真机。
- **Inference**: 特权代码与策略之间的差距未必是算法差距，而常常是演示数据里那些「看起来无所谓」的瑕疵——停顿、歧义、易错动作被忠实复制进了数据，所以让 agent 去改数据比改算法更直接。
- **Recommendation**: 怀疑模仿学习策略不及它的教师时，先别换算法——按它的做法让 coding agent 接管「写生成演示的代码、训策略、分析失败、改代码与数据」的循环，把隐蔽的数据瑕疵当成第一嫌疑。

**Key figures**

*Framework - Agentic Data Curation, a novel, fully autonomous Agentic Robotics paradigm that uses coding agents to iteratively write*

![Agentic Data Curation: Coding Agents Can Train Policies to Privileged-Code Success Rates - framework](res/2612.06252_framework.png)

*Result - The Teacher–Student Performance Gap. For each of*

![Agentic Data Curation: Coding Agents Can Train Policies to Privileged-Code Success Rates - result](res/2612.06252_result.png)

**Why this ranks #11**: 模仿学习里策略是在仿真里学特权教师（能读真值物体状态与接触的代码）生成的演示，可策略常常明显不及那份特权代码本身——它把这个「教师-学生性能差」命名为 teacher-student performance gap，并提出一个完全自主的 Agentic Robotics 范式：让 coding agent 反复写生成演示的代码、训策略、评估并分析失败、再改代码、数据与训练配方，直到策略成功率高为止。agent 自己发现并修掉的是很隐蔽的数据缺陷：长时间停顿、策略歧义、易出错的运动。

---

### 12. Isaac 0.5: Percepts Scale Control

**arXiv**: [2612.07098](https://arxiv.org/abs/2612.07098) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, robot-foundation-model, sparse-moe, video-pretraining, flow-expert, embodied-reasoning, [unverified] | **Categories**: cs.CV | **Pages**: 55

**Authors**: Perceptron Team

**Affiliation**: [unverified]

**Abstract**

> We introduce Isaac 0.5, a 36B-parameter open-weight embodied foundation model that unifies video perception, embodied visual reasoning, and robot control in one sparse backbone. Every output reads from one shared representation. The model emits language and grounding outputs, discrete FAST action tokens, and continuous actions through a dedicated Flow expert conditioned on backbone states. We also introduce null-expert routing, which lets each token use 0 to 8 of the model's 256 routed experts as needed. Teleoperation provides direct control supervision. Video is cheaper and more abundant but lacks robot actions and proprioception. Isaac 0.5 uses a proprietary self-supervised video objective that predicts the semantic content of future observations from preceding frames. We call the predicted task-relevant visible states and changes percepts. We construct targets automatically from video, without human annotation or action labels. The target construction and loss implementation remain proprietary. Video and autoregressive action supervision update the shared representation, while continuous actions train a Flow expert conditioned on its states. To our knowledge, this is the first study to scale general action-free video to one million hours alongside egocentric, handheld-gripper (UMI), and robot data. Increasing general video from 1,000 to one million hours at a fixed 80:30:30 ratio of general, egocentric, and UMI video moves the within-grid teleoperation crossing for a well-calibrated offline action-loss threshold from 5,884 hours to 28, a 210.3-fold reduction. The adjacent measured teleoperation rungs bound this ratio at 83 to 300. Additional video reduces action loss more when paired with more teleoperation data. We release the weights, inference and adaptation code, evaluation settings, and robot-specific deployment configurations for more than 35 embodiments represented in training.

**Key findings**

- **Finding**: 把通用视频从 1,000 小时增加到一百万小时、同时固定通用、第一视角与 UMI 视频为 80:30:30 时，达到同一离线动作损失阈值所需的遥操作量从 5,884 小时降到 28 小时，缩小 210.3 倍，相邻实测档位把这个比值界定在 83 到 300 倍之间；数据混合共 529 路来源，机器人占直接调度质量的 30.3%、占打包 token 的 79.6%。
- **Inference**: 无动作视频之所以能替代大量遥操作，是因为它提供的 percepts 覆盖的是「同一个世界怎么变」而不是「这个机器人怎么动」，因此可以与少量真机动作数据做交换——但这种交换在遥操作数据本来就很少时才划算。
- **Recommendation**: 手上只有少量遥操作数据时，按它的配比（通用、第一视角、UMI 为 80:30:30）堆通用视频，并用 null-expert 路由把每个 token 的激活专家数控制在 0 到 8 个；开放超稀疏设置下每 token 仅 2.5B/36B 参数激活。

**Key figures**

*Framework - partitions the same direct scheduler mass by modality and primary supervision type. Because one stream can carry several task labels, a chart that counted every label would double-count the m*

![Isaac 0.5: Percepts Scale Control - framework](res/2612.07098_framework.png)

*Result - Egocentric supervision combines raw first-person video with time-aligned task and hand–object labels. Two frames from a sandwich sequence at 8 and 20 seconds, cropped to the annotated region*

![Isaac 0.5: Percepts Scale Control - result](res/2612.07098_result.png)

**Why this ranks #12**: 它把视频感知、具身视觉推理和机器人控制统一到一个 36B 参数的开放权重稀疏骨干里，所有输出都读同一份共享表示：语言与定位输出、离散 FAST 动作 token，以及由一个以骨干状态为条件的 Flow 专家输出的连续动作；配套的 null-expert 路由让每个 token 按需使用 256 个路由专家中的 0 到 8 个。遥操作提供直接的控件监督，视频虽然便宜量多却没有动作与本体感觉，它用一个专有的自监督视频目标——从先前帧预测未来观测的语义内容（称之为 percepts）自动构造目标，无需人工标注或动作标签。

---

### 13. RoboShadow: Benchmarking Bimanual Manipulation Policies in the Simulated Shadow of a Real Workbench

**arXiv**: [2612.09980](https://arxiv.org/abs/2612.09980) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, benchmark, bimanual-manipulation, sim-to-real, vlm-policy, wall-clock-eval, Tsinghua University | **Categories**: cs.RO | **Pages**: 25

**Authors**: Jia-Peng Zhang; Kui Huang; Kejin Wang; Dong Han; Geng-Chen Cao; Dong-Yang Li; Tuo Chen; Zi-Xuan Zhu; Song-Hai Zhang; Meng-Hao Guo; Shi-Min Hu

**Affiliation**: Tsinghua University; Beihang University; Nankai University

**Abstract**

> Generalist manipulation policies -- vision-language-action models (VLAs), world action models (WAMs) and, increasingly, vision-language models (VLMs) acting as policies -- are now ranked on purely simulated benchmarks. Two questions are left open: do these simulated scores transfer to the real robot, and are policies with very different inference speeds compared fairly? We present RoboShadow, a benchmark whose simulator is the calibrated shadow of a real dual-arm workbench. We calibrate the workbench, teleoperate real tasks, and rebuild them in simulation with an agentic real-to-sim pipeline that matches the recorded trajectories frame by frame, while hardware-consistent joint limits keep simulated motion executable on the real arms. On this simulator we design 51 bimanual RS-Exam tasks, 17 task families at three levels, that emphasize millimeter precision, time-critical dynamics, semantics, memory, and tools and deformables, and that shrink the provided demonstrations from 50 to 5 to none. Policies are judged only from measured physical state, under a wall-clock-aligned protocol that charges inference time to the simulated clock. This gives the first paired sim-real evaluation of frontier VLM policies alongside VLAs and WAMs. On the nine RS-Real tasks, real and simulated success rates correlate with r=0.98 across six policies, and scores on their RS-Shadow copies predict those on RS-Exam (r=0.99 over six VLM policies). Eleven fine-tuned VLAs and WAMs are far from solving RoboShadow: the best succeeds in 12.6% of episodes with 50 demonstrations per task, in 1.2% with 5 and never without, while the best zero-shot VLM policy reaches 47.1% over all levels. Speed turns out to be a capability: running GPT-6-Astra at its ultrafast instead of its typical speed raises the success rate from 20.1% to 31.5%. All tasks, assets and evaluation code will be released at https://cscg.fit/roboshadow/

**Key findings**

- **Finding**: 在九个 RS-Real 任务上，真机与仿真的成功率在六个策略上相关系数 r=0.98，RS-Shadow 的分数对 RS-Exam 的预测相关系数 r=0.99；十一个微调过的 VLA 与 WAM 离解决该基准还很远，最好者在每任务 50 条演示时只有 12.6% 成功率、5 条时 1.2%、无演示时 0%，而最好的零样本 VLM 策略全难度平均 47.1%；同一个 GPT-6-Astra 策略改用超快档，成功率从 20.1% 升到 31.5%。
- **Inference**: 把推理时间按墙钟计入仿真时钟后，推理速度本身就是能力的一部分——同一个 GPT-6-Astra 策略改用超快档，成功率就从 20.1% 升到 31.5%，说明此前纯仿真榜单的排序很大一部分由服务配置而非策略能力决定。
- **Recommendation**: 评估策略时把推理时间算进仿真钟（论文用 200 秒上限），并用真机标定过的影子仿真器对齐硬件关节限位；否则你测到的差距很可能只是 API 速度的差距。

**Key figures**

*Framework - RoboShadow at a glance. RS-Real is the set of nine tasks on the real workbench, RS-Shadow is their reconstruction in simulation, and RS-Exam is the 51 simulated exam tasks (17 task families at*

![RoboShadow: Benchmarking Bimanual Manipulation Policies in the Simulated Shadow of a Real Workbench - framework](res/2612.09980_framework.png)

*Result - Overview of RoboShadow. Left: the real-to-sim-to-real loop on the nine RS-Real tasks and their RS-Shadow counterparts. (1) A task is teleoperated on the real workbench, (2) agentic real-to-sim*

![RoboShadow: Benchmarking Bimanual Manipulation Policies in the Simulated Shadow of a Real Workbench - result](res/2612.09980_result.png)

**Why this ranks #13**: 现在的 VLA、世界-动作模型甚至当策略用的 VLM 都只在纯仿真基准上排名，剩下两个问题没人答：这些分数能不能转到真机，以及推理速度差很多的策略之间是不是被公平比较。它的做法是把仿真器做成真实双臂工作台的「影子」：标定工作台、遥操作真实任务，再用 agentic real-to-sim 管线逐帧对齐重建回仿真，并按硬件限制设关节限位让仿真动作在真机上可执行。在此仿真器上设计 51 个双臂 RS-Exam 任务、17 个任务族三个难度，强调毫米精度、时限动态、语义、记忆与工具形变物，并把演示量从 50 降到 5 再降到 0。

---

### 14. WE-Dream: Generalizable Humanoid World-Action Models with Latent-Action Pretraining and Routed Attention

**arXiv**: [2612.10741](https://arxiv.org/abs/2612.10741) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, humanoid-control, world-action-model, latent-action-pretraining, routed-attention, real-time-inference, WorldEngine AI | **Categories**: cs.RO | **Pages**: 16

**Authors**: Liang Heng; Boqian Li; Weiduo Yuan; Hongyi Jing; Songlin Wei; Jionghao Wang; Xiawei Liu; Muchen Xu; Haoyi Lin; Henghui Bao; Haonan Chang; Di Huang

**Affiliation**: WorldEngine AI; University of Southern California

**Abstract**

> We introduce WE-Dream, a 16B-parameter humanoid world-action foundation model that transfers experience from up to 10k hours of human egocentric video to whole-body control through latent-action pretraining. We equip WE-Dream with routed attention to enable efficient action-only inference without generating future video. To evaluate both task acquisition and generalization, we introduce a room-scale real-robot benchmark built around nine long-horizon household tasks. We jointly post-train WE-Dream on these tasks to obtain a single generalist policy for Unitree G1, and evaluate its in-distribution performance (ID), generalization to new positions, objects, and backgrounds (L1), and ability to execute unseen compositions of learned skills (L2). On this benchmark, WE-Dream outperforms the strongest external baseline in each setting by 42.2, 51.7, and 65.0 percentage points on ID, L1, and L2, respectively. Scaling latent-action pretraining from 2k to 10k hours improves downstream performance. On the same 2k-hour dataset, latent-action pretraining yields stronger humanoid transfer than hand-pose supervision and action-free video pretraining, improving success over hand-pose supervision by 20.0, 33.3, and 40.0 percentage points on ID, L1, and L2, respectively. In a separate ID ablation, efficient action-only inference achieves similar aggregate success to joint video-action inference within the same mixed-routing checkpoint, while mixed training improves both modes over their fixed-route counterparts. With FP8 quantization and real-time chunking, action-only inference enables the 16B-parameter policy to run on a single RTX 5090 with ~260 ms latency (2.9x speedup over joint mode) with otherwise identical settings, while maintaining a continuous 30 Hz whole-body action stream. Code, model weights, pretraining data, and real-robot data are available for research purposes on the project page.

**Key findings**

- **Finding**: 在房间尺度真机基准上，WE-Dream 在 ID、L1、L2 三个设定上分别比最强的外部基线高 42.2、51.7、65.0 个百分点；同样 2k 小时数据下，潜在动作预训练比手部姿态监督在三个设定上高 20.0、33.3、40.0 个百分点；FP8 量化加实时分块后，仅动作推理让 16B 策略在单张 RTX 5090 上以约 260 ms 延迟运行（比联合模式快 2.9 倍），保持 30 Hz 全身动作流，每次 DiT 前向只更新 25 个 token 而非 465 个。
- **Inference**: 无动作的人类视频之所以能教会人形机器人，是因为潜在动作把「视觉状态如何变化」翻译成了可迁移的动作先验；但部署时并不需要真的预测视频，所以把联合路线与仅动作路线分开路由能把推理开销压掉一个量级。
- **Recommendation**: 想用人类第一视角视频迁移到人形控制，按它的做法用冻结潜在动作模型提供监督并把预训练规模从 2k 往 10k 小时扩；部署端务必做路由注意力并只用动作路线，再配 FP8 量化与实时分块。

**Key figures**

*Framework - Overview of WE-Dream. (1) Human-video pretraining: a frozen latent-action model provides supervision from human video; the inset compares pretraining objectives at the 2k-hour scale, with Wan*

![WE-Dream: Generalizable Humanoid World-Action Models with Latent-Action Pretraining and Routed Attention - framework](res/2612.10741_framework.png)

**Why this ranks #14**: 它想让机器人从大量人类第一视角视频里学到经验，但视频没有动作和本体感觉。它用潜在动作预训练补这个缺口：一个冻结的潜在动作模型从人类视频提供监督，最多用到 10k 小时的人类第一视角数据，迁移到 16B 参数的人形世界-动作基础模型做全身控制；再用路由注意力在训练时混「联合」与「仅动作」两条路线，部署时只走仅动作路线、不生成未来视频。评测建了一个房间尺度真机基准，围绕九个长时程家务任务。

---

### 15. ToaSt: Touch as a State for Agentic Robot Manipulation

**arXiv**: [2612.10533](https://arxiv.org/abs/2612.10533) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, tactile-sensing, vlm-agent, code-as-policies, state-representation, cost-reduction, KAIST | **Categories**: cs.CV, cs.RO | **Pages**: 28

**Authors**: Jaewon Youm; Jimin Lee; Jinwoo Shin

**Affiliation**: KAIST; Physics Sim Lab

**Abstract**

> Frontier vision-language models (VLMs) such as GPT-6 Astra have recently emerged as capable robotic agents, but it remains unclear how best to provide them with tactile sensing, which is essential for contact-rich manipulation. While recent work shows that providing raw tactile images directly to the VLM improves performance, doing so increases the cost of every decision. More fundamentally, raw tactile images are poorly suited for code-generating robotic agents as programs cannot directly evaluate or branch on raw images. To address these limitations, we introduce ToaSt (Touch as a State), where a trained tactile interpreter maps each tactile image into a compact physical state that the VLM can read as text and that its code can use directly. We integrate ToaSt into a direct-action agent, in which the VLM outputs robot actions itself, and a Code-as-Policies (CaP) agent, in which the VLM writes code that composes robot primitives. Across 16 simulated tasks on the UniVTAC and OpenViTac benchmarks, ToaSt improves the success rate of CaP agents over raw tactile images from 73.6% to 85.3% with GPT-6 Astra and from 78.9% to 96.7% with Claude Fable 5.2, while reducing the cost per episode by 15% and 31%, respectively. Beyond these benchmarks, we introduce two reactive tasks in which the simulation continues running while the VLM is queried. The CaP agent with ToaSt reacts to tactile feedback in closed loop during execution, raising the success rate over raw tactile images from 60% to 95% and from 0% to 85%, with 3.0x and 2.4x fewer VLM calls, respectively.

**Key findings**

- **Finding**: 在 UniVTAC 与 OpenViTac 的 16 个仿真任务上，ToaSt 把 Code-as-Policies agent 的成功率从 73.6% 提到 85.3%（GPT-6 Astra）、从 78.9% 提到 96.7%（Claude Fable 5.2），同时每 episode 成本分别下降 15% 与 31%，平均提升 17.8 个百分点、16 个任务里 15 个持平或超过原始触觉图像；两个反应式任务上成功率从 60% 提到 95%、从 0% 提到 85%，VLM 调用次数减少 3.0 倍与 2.4 倍。
- **Inference**: 原始触觉图像的问题不只是贵，而是与代码生成这一交互范式不兼容——把图像先压成可被程序读取的物理状态，触觉才第一次能参与 if/else 分支，从而支持执行中的闭环反应。
- **Recommendation**: 给 VLM agent 接触觉时，不要直接把原图放进 prompt（它会让每次查询的输入 token 增加 27%、每 episode 成本增加 19%）；先训一个把触觉图像映射到物理状态的解释器，再让代码读这个状态。

**Key figures**

*Framework - Touch as a state. (a) Previous approaches place raw tactile images in the agent’s input at every query, whereas ToaSt converts each tactile image into a compact physical state with a tactile*

![ToaSt: Touch as a State for Agentic Robot Manipulation - framework](res/2612.10533_framework.png)

*Result - Tactile Interpreter Architecture. Tactile images are processed by the frozen UniVTAC encoder, and trained MLP heads map the resulting features to the tactile state.*

![ToaSt: Touch as a State for Agentic Robot Manipulation - result](res/2612.10533_result.png)

**Why this ranks #15**: GPT-6 Astra 这类前沿 VLM 已经是能干的机器人 agent，但怎么把触觉喂给它不清楚：直接把原始触觉图像塞进 VLM 有效，却让每次决策都变贵，而且原始图像对写代码的 agent 根本没法用——程序没法对一张图做判断或分支。它的做法是让触觉不再以图像而以状态进入 agent：训练一个触觉解释器把每张触觉图像映射成紧凑的物理状态，VLM 可以当文本读，生成的代码也能直接拿来判断。

---

### 16. OneExo: From One Demonstration to Generalizable Humanoid Loco-Manipulation with Exocentric Imagination

**arXiv**: [2612.10940](https://arxiv.org/abs/2612.10940) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, humanoid-control, sim-to-real, 3d-gaussian-splatting, exocentric-vision, data-synthesis, Sun Yat-sen University | **Categories**: cs.AI, cs.RO | **Pages**: 18

**Authors**: Xuhang Chen; Yinghao Li; Zhizhao Liang; Yuanxiao Liu; Tianyu Li; Dan Niu; Yi-Lin Wei; Wei-Shi Zheng

**Affiliation**: Sun Yat-sen University; Shenzhen Loop Area Institute; Fudan University; Southeast University

**Abstract**

> Achieving generalizable humanoid loco-manipulation across diverse workspaces remains constrained by the scarcity of high-quality robot interaction data and limited onboard observations. Existing methods, often relying on costly real-world data collection and predominantly egocentric observations, struggle to acquire data efficiently and fail to handle body-aware spatial reasoning. This paper proposes OneExo, a real-to-sim-to-real framework that enables scalable humanoid whole-body trajectory synthesis and body-anchored exocentric representation learning through a shared digital twin, using only a single real-world manipulation-only demonstration per task. By integrating 3D Gaussian Splatting with physics simulation, OneExo allows Coarse-Fine Loco-Manipulation Synthesis to efficiently generate global locomotion trajectories while densely augmenting object-centric interactions, with closed-loop whole-body tracking and visual constraints preserving execution fidelity and task observability. To enhance egocentric perception with whole-body spatial context, we introduce Body-Anchored Cross-View Alignment that embeds rendered whole-body poses as visual queries to aggregate body-relevant scene features. Guided by privileged exocentric supervision from the digital twin, the model learns to imagine exocentric robot-scene representations while relying solely on onboard observations and proprioception at deployment. Across four tasks, OneExo synthesizes over 3,200 demonstrations. Fine-tuned solely on this synthetic dataset, GR00T-N1.7 transfers zero-shot to physical Unitree G1 humanoids, outperforming policies trained on limited real-world data by 17.5%. Moreover, integrating BACA into VLA policies consistently boosts average task success across both simulation and real-world evaluations.

**Key findings**

- **Finding**: 四个任务上 OneExo 合成了超过 3,200 条演示，只用这套合成数据微调出的 GR00T-N1.7 零样本转到实物 Unitree G1，比用有限真机数据训练的策略高 17.5%；框架用 3D 高斯泼溅加物理仿真构建交互式数字孪生，并把动作交给 29 自由度全身控制。
- **Inference**: 单条真机演示的信息量瓶颈不在轨迹本身，而在于它没有覆盖「身体处在物体哪个方位」的观测；用数字孪生补出特权第一视角监督，等于把一条演示同时变成了几何监督与视点监督两份数据。
- **Recommendation**: 人形数据稀缺时，可按它的 real-to-sim-to-real 路线用一条真机演示搭出交互式数字孪生、粗-细合成扩到数千条轨迹，再把身体锚定的跨视角对齐接进 VLA（BACA）而不是直接换更大的策略骨干。

**Key figures**

*Framework - Given a single real-world manipulation demonstration, OneExo synthesizes diverse full-body trajectories in a digital twin (top-left) and learns to imagine body-anchored exocentric representa*

![OneExo: From One Demonstration to Generalizable Humanoid Loco-Manipulation with Exocentric Imagination - framework](res/2612.10940_framework.png)

*Result - Overview of the OneExo framework. Upper row: Given a single manipulation-only demonstration D0, our pipeline extracts object-centric motions, constructs an interactive 3DGS digital twin, and*

![OneExo: From One Demonstration to Generalizable Humanoid Loco-Manipulation with Exocentric Imagination - result](res/2612.10940_result.png)

**Why this ranks #16**: 人形 loco-操作要泛化，但高质量机器人交互数据稀缺、真机采集贵，而且 onboard 只有第一视角观测，缺身体周边的空间信息。它的 real-to-sim-to-real 框架只靠每个任务一条真机「纯操作」演示：把 3D 高斯泼溅与物理仿真合成共享数字孪生，粗-细式 loco-操作合成高效生成全局移动轨迹、密集增广物体中心的交互，配合闭环全身跟踪与视觉约束保住执行保真度与任务可观测性；再用身体锚定的跨视角对齐，把渲染出的全身姿态当作视觉 query 去聚合与身体相关的场景特征，训练时用数字孪生给的特权第一视角监督。

---

### 17. Humanoid World: A Comprehensive Benchmark for Humanoid Loco-Manipulation from Simulation to the Real World

**arXiv**: [2612.11498](https://arxiv.org/abs/2612.11498) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, benchmark, humanoid-control, sim-to-real, loco-manipulation, 3d-gaussian-splatting, MARS Lab | **Categories**: cs.RO | **Pages**: 23

**Authors**: Kuangji Zuo; Jiaqi Bai; Zhuoyuan Yu; Wenqi Liang; Chuhao Zhou; Bofan Lyu; Hengyu Dai; Junpeng Zhang; Tong Li; Yiyan He; Zhiqin Zhang; Fengrui Huang

**Affiliation**: MARS Lab, Nanyang Technological University; University of Trento; Sharpa; Singapore’s Embodied AI Centre

**Abstract**

> Humanoid robots need to coordinate locomotion, posture, and dexterous hand actions in human environments, yet collecting demonstrations by teleoperation is costly and hard to scale across embodiments. Simulation is a scalable alternative, but existing humanoid benchmarks assemble scenes from modeled assets rather than real deployment spaces, lack visual and geometric fidelity, focus on rigid and articulated objects, and rarely support cross-embodiment or cross-scene evaluation. To address these challenges, we propose Humanoid World, a comprehensive sim-to-real benchmark for whole-body loco-manipulation and dexterous manipulation. Specifically, we reconstruct 50 scenes from real-world homes, hotels, restaurants, and offices with LiDAR and 3D Gaussian Splatting, and a coding agent builds 1K physically validated assets spanning rigid, articulated, deformable, granular, and liquid interactions. A coding agent also generates demonstrations in these scenes, physically verifying each stage and reusing validated skills across tasks and embodiments. The benchmark provides 100 tasks for multiple humanoids, including 40 foundational interaction, 20 dexterous manipulation, and 40 long-horizon compositional tasks, and supports within-scene, cross-scene, and sim-to-real evaluation. On Humanoid World, representative imitation-learning policies, vision-language-action models, and world action models struggle with long-horizon execution and dexterous manipulation and achieve limited success in unseen scenes. On the real Unitree G1, policies trained in simulation transfer zero-shot to foundational interaction tasks, whereas long-horizon compositional tasks require few-shot fine-tuning on real demonstrations for deployment.

**Key findings**

- **Finding**: 基准共 100 个任务（40 个基础交互、20 个灵巧操作、40 个长时程组合任务），横跨 50 个真实重建场景与 1K 交互资产；跨 50 个场景重建的 PSNR 为 25.74、SSIM 0.92、LPIPS 0.18，五点李克特视觉真实感由 96 名参与者盲评；对照基线里最长任务常常只在 50 次里成功 2 次。
- **Inference**: 人形机器人真正的短板是长时程组合与灵巧操作——单个基础交互可以在仿真里零样本转到真机，但多个技能串起来时误差逐步累积，长时程任务必须靠少量真机演示微调才敢部署。
- **Recommendation**: 做人形策略评估时不要只在建模资产拼出的场景里测；用真实重建场景加长时程组合任务，并把「单任务零样本转移」与「长时程需少样本微调」分开报告，才能看清瓶颈在哪一段。

**Key figures**

*Framework - Overview of Humanoid World. It comprises 100 tasks across 50 reconstructed scenes and 1K interactive assets, with G1-Inspire and H2-Sharpa configurations. Lower panels show example foundation*

![Humanoid World: A Comprehensive Benchmark for Humanoid Loco-Manipulation from Simulation to the Real World - framework](res/2612.11498_framework.png)

*Result - Visual realism across humanoid simulation plat- forms. (a) A photograph of the real scene. (b) A simulated view of the same scene reconstructed in Humanoid World. (c)-(f) Published simulation*

![Humanoid World: A Comprehensive Benchmark for Humanoid Loco-Manipulation from Simulation to the Real World - result](res/2612.11498_result.png)

**Why this ranks #17**: 人形 benchmark 的场景大多是用建模资产拼出来的，不是真实部署空间，缺视觉与几何保真度，也不支持跨本体与跨场景。它反着来：用 LiDAR 与 3D 高斯泼溅重建 50 个来自真实住宅、酒店、餐厅与办公室的场景，coding agent 搭出 1K 个经过物理校验的资产，覆盖刚体、铰接、可变形、颗粒与液体交互；coding agent 还在这些场景里生成演示，每一阶段都做物理验证，并把验证过的技能跨任务、跨本体复用。

---

### 18. SpaVLA: From Explicit 3D Spatial Understanding to Robotic Manipulation

**arXiv**: [2612.11628](https://arxiv.org/abs/2612.11628) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, vla-model, spatial-reasoning, 3d-understanding, spatial-qa, action-expert, Zhejiang University | **Categories**: cs.RO | **Pages**: 41

**Authors**: Bin Wang; Xinyi Chen; Mengchen Ma; Pingrui Zhang; Weipeng Zhong; Xiaoxu Xu; Jingli Lin; Shuai Yang; Jiafei Cao; Jingbo Wang; Kailin Li; Weinan Zhang

**Affiliation**: Zhejiang University; Shanghai Artificial Intelligence Laboratory; Fudan University; Southeast University; Shanghai Jiao Tong University

**Abstract**

> Vision-language-action (VLA) models inherit rich semantic knowledge from pretrained vision-language models (VLMs), yet developing 3D spatial understanding and using it to guide action generation remain challenging. We propose SpaVLA, a spatially enhanced VLA model that connects geometric perception to action generation through explicit, manipulation-relevant 3D spatial understanding. To provide manipulation-relevant spatial supervision, we construct ManiSpatial-565K, a trajectory-aligned 3D spatial question-answering (QA) dataset covering scene-level geometry and target-disambiguating manipulation instructions. Complementing this supervision, a 3D-aware module fuses geometric representations into SpaVLA's VLM backbone, while a progressive training strategy aligns the resulting spatial understanding with robotic control. At execution time, the VLM resolves spatial instructions into explicit target- or destination-level answers that directly condition the action expert. To evaluate how well this spatial understanding supports manipulation, we further introduce SimplerEnv-Spatial, a 20-task benchmark for spatial referring and reasoning. SpaVLA achieves 48.6% on MMSI-Bench and 95.1% on MindCube, with manipulation success rates of 83.1% on Google Robot under SimplerEnv's Visual Matching and 65.6% on SimplerEnv-Spatial. Real-world experiments further demonstrate spatial instruction following under object rearrangement, destination relocation, and illumination changes. SpaVLA also serves as an effective System 1 executor for large-model planners in multi-step manipulation.

**Key findings**

- **Finding**: ManiSpatial-565K 含 565K 条细粒度空间问答、来自 54K 条机器人演示；SpaVLA 在 MMSI-Bench 上 48.6%、MindCube 上 95.1%，SimplerEnv 的 Visual Matching 下 Google Robot 操作成功率 83.1%，自建的 20 任务 SimplerEnv-Spatial 上 65.6%（比最强基线高 28.3 分）；真机上 Franka Research 3 的遮挡序数重排成功率 83.3%，目标点位移超过 20 厘米时 68.8% 而基线为 0.0%。
- **Inference**: VLA 的空间理解问题一部分不是表征问题而是接口问题——把空间推理的答案显式化成文本再喂给动作专家，等于给动作模块一个可解释、可反事实干预的中间变量。
- **Recommendation**: 想提升 VLA 的空间指令遵循能力，按它的做法先做轨迹对齐的空间 QA 监督（565K 量级）、再在推理时让 VLM 输出显式目标级答案去条件化动作专家，并配一个 20 任务级别的空间评测集单独验收。

**Key figures**

*Framework - SpaVLA grounds robot actions in explicit 3D spatial understanding. ManiSpatial-565K pro- vides manipulation-relevant supervision with 565K fine-grained spatial QA pairs from 54K robot demon-*

![SpaVLA: From Explicit 3D Spatial Understanding to Robotic Manipulation - framework](res/2612.11628_framework.png)

*Result - SpaVLA architecture. Visual–geometric fusion enhances manipulation-relevant 3D understanding. The action expert generates continuous action chunks from visual–geometric scene tokens and laye*

![SpaVLA: From Explicit 3D Spatial Understanding to Robotic Manipulation - result](res/2612.11628_result.png)

**Why this ranks #18**: VLA 从预训练 VLM 继承了语义知识，却难把 3D 空间理解真正用来生成动作。它的做法是把几何感知和动作生成接起来，靠显式的、与操作相关的 3D 空间理解：先构造轨迹对齐的 3D 空间问答数据集 ManiSpatial-565K，覆盖场景级几何和能消歧的目标指令；再用一个 3D 感知模块把几何表示融进 VLM 骨干，配合渐进式训练把空间理解对齐到机器人控制；执行时 VLM 把空间指令解析成显式的目标级或目标点级答案，这些答案直接作为动作专家的条件。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- world_embodied axis final count: 18
- Wild-cards in this axis: 0
- Figure assets: 2026-12-08/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-08_world_embodied_entry.md`.
