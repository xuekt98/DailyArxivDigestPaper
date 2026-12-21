# Mine Arxiv Daily Digest - 2026-12-21 (具身智能与世界模型 Axis, 26 papers)

**Generated**: 2026-12-21 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-18 (announced 2026-12-21 01:00 UTC)

**Batch window**: 2026-12-12T19:00:00Z .. 2026-12-18T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: world_embodied (26 papers, base 18, cap 35)

**Directions**: world_model (11), embodied (15)

**Selection**: 26 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 世界模型、学习型模拟器与具身智能，含移动操作、人形控制、触觉反射、VLA 策略与真机部署

**Wild-card**: 0 篇 —— world_model 92 篇、embodied 243 篇够格候选都远超本轴 26 个席位，名额全部由同轴内更靠前的论文占满，没有启用任何补位名额。

本轴 26 篇超基准 8：world_model 11 篇（基准 7，超 4）、embodied 15 篇（基准 11，超 4）。两方向 rel≥9 共 24 篇（world_model 10、embodied 14）全部入选，embodied 入选的 15 篇全部 rel9；够格候选 335 篇、rel≥8 共 94 篇。多出的 8 个名额由其他轴让出吸收，全轴没有 rel≥9 落选，未撞到 axis 上限 35。

---

## 世界模型与学习型模拟器 · `world_model` (11 papers)

11 篇超基准 4，含 10 篇 rel9。DualWM 让同一扩散网络既是特征空间世界模型（首步去噪即预测 DINOv2 特征，规划运动误差从 4.3 cm 降到 2.6 cm）又是视频世界模型；Solis 以 block-causal 注意力与滚动扩散做流式统一世界模型，LIBERO 四套平均闭环成功率 98.4%；PALM 把状态当显式变量做一阶 multiple shooting 规划，借增广拉格朗日穿越不可行区；Res-JEPA 只预测动作条件潜残差，四个视觉目标规划基准均 92.20%、OGBench-Cube 95.40%（比 Delta-JEPA 高 16.13 点）；Inertial-JEPA 用惯性残差做物体中心建模，仅 2% CLEVRER 样本即达 SOTA；GC-WAM 改用度量深度作主监督，LIBERO Plus 79.7%（+29.8 点）、RobotTwin 85.4%；ForceWorld 联合生成视觉与力反馈，高负载力矩 RMSE 降 26.6%；VAJP 把帧与动作交错成一条序列做掩码预测，1.15M 参数单次 1.8 ms 前向即完成规划；WorldAtlas 给出 5,000 规格、44 模型 113 次榜单的统一世界生成基准。

### 1. DualWM: Feature-Space Planning and Video Generation from a Single Diffusion Network

**arXiv**: [2612.29191](https://arxiv.org/abs/2612.29191) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-model, video-diffusion, feature-space-planning, goal-conditioned-planning, dino-features, Czech Institute of Informatics | **Categories**: cs.CV, cs.LG, cs.RO | **Pages**: 42

**Authors**: Jai Bardhan; Elizaveta Isianova; Josef Sivic; Vladimir Petrik

**Affiliation**: Czech Institute of Informatics, Robotics and Cybernetics, Czech Technical University in Prague

**Abstract**

> Feature-space world models predict image features that a planner can compare with a goal image, but they do not generate video. Video diffusion world models generate video, but need tens of denoising steps per prediction, too many for a planner that compares thousands of candidates. We show that one network can be both a feature-space world model, for planning, and a video world model, for generation. First, we introduce DualWM, a video diffusion world model that also predicts the features of a vision foundation model (DINOv2) in its first denoising step, from the past frames and the candidate actions alone. These features capture the content and layout of the scene rather than its exact appearance, so a planner can compare the prediction directly with the goal image after a single denoising step, without generating the video. Second, we show that DualWM plans more accurately than three feature-space world models. On held-out DROID episodes, it reduces the error of the planned motion from 4.3 cm for the best of them to 2.6 cm, and it reaches the goal more often in closed loop, both in simulation and on a real robot. Third, we show that the network also generates better video than the same model trained for video alone, most clearly on the wrist camera, by feeding the predicted features back during generation.

**Key findings**

- **Finding**: DualWM 在首个去噪步从历史帧与候选动作直接预测 DINOv2 特征，使规划器无需生成视频即可单步比较，在 held-out DROID 回合上把规划运动误差从 4.3 cm 降到 2.6 cm。
- **Inference**: 特征空间规划与视频生成可在同一扩散网络内互相增强，单步特征预测足以支撑候选动作打分，从而绕开每步数十次去噪的代价。
- **Recommendation**: 做基于视频扩散世界的 MPC 或规划时，可先试在首个去噪步读出视觉基础模型特征作为代价信号，再按需回退到完整视频生成。

**Key figures**

*Framework - One network acting as two world models. Left: As a feature-space world model, DUALWM plans toward a goal image (top left) with a single denoising step per prediction without generating video*

![DualWM: Feature-Space Planning and Video Generation from a Single Diffusion Network - framework](res/2612.29191_framework.png)

*Result - One network plans with its DINO forecast and generates video. (a) Planning. From the context c (the current observation ot and a short history), the candidate actions a and pure noise xσmax,*

![DualWM: Feature-Space Planning and Video Generation from a Single Diffusion Network - result](res/2612.29191_result.png)

**Why this ranks #1**: 提出 DualWM，让单个视频扩散世界模型在首个去噪步同时预测 DINOv2 特征供规划器单步比对目标图，在 held-out DROID 回合把规划运动误差从 4.3 cm 降到 2.6 cm，视频生成也优于仅训练视频的同一模型。

---

### 2. Solis: Streaming Unified World Models for Robotic Interaction

**arXiv**: [2612.30630](https://arxiv.org/abs/2612.30630) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-action-model, streaming-inference, video-diffusion, rolling-diffusion, closed-loop-control, Xi'an Jiaotong University | **Categories**: cs.RO | **Pages**: 19

**Authors**: Chenming Zhang; Wenzhao Zheng; Ruiqi Song; Ruilin Wang; Long Chen; Nanning Zheng

**Affiliation**: Xi'an Jiaotong University; University of California, Berkeley; Institute of Automation, Chinese Academy of Sciences

**Abstract**

> Robotic interaction couples actions, changes in the environment, and progress toward a task. Modeling these modalities jointly offers a foundation for both generating actions toward desired outcomes and anticipating the consequences of actions. We present Solis, a streaming unified world model that learns a joint distribution over observations, actions, and progress-derived values using a single video diffusion transformer. Using different inputs as conditions, the same model can be used for simulation, planning, or evaluation. For practical deployment, closed-loop feedback is important for adapting to changes in the environment, yet restarting diffusion sampling after every observation makes frequent feedback costly. To address this, we employ temporal block-causal attention and natively pretrain our model with independently sampled chunk noise levels. At inference, we adopt a rolling diffusion schedule to maintain future video, action, and value chunks at progressively increasing noise levels: the leading chunk becomes executable while later chunks remain partially denoised. After execution, the horizon shifts with a new observation and a fresh noise chunk enters. This design raises feedback frequency without extra computational cost. With cross-embodiment pretraining and per-benchmark post-training, Solis achieves an average closed-loop success rate of 98.4% across the four LIBERO suites. Across all 50 RoboTwin 2.0 tasks, its average success rates are 88.94% and 87.60% in clean and randomized scenes, respectively. Furthermore, Solis shows strong future prediction and accurate value estimation for task evaluation.

**Key findings**

- **Finding**: Solis 用单个视频扩散 Transformer 学习观测、动作与进度价值的联合分布，靠滚动扩散调度让首块先可执行、后续块保持部分去噪，在四个 LIBERO 套件上达到 98.4% 平均闭环成功率。
- **Inference**: 把反馈更新做成滚动噪声调度而非每次重启扩散采样，可在不增加额外计算的前提下提高闭环反馈频率。
- **Recommendation**: 需要高频闭环反馈的世界动作模型，可优先考虑块因果注意力加滚动扩散调度，并配合跨具身预训练做每基准后训练。

**Key figures**

*Framework - One trajectory and three conditional tasks. Observed video, state, and instruction condition a shared video transformer. Each future chunk contains frame, action, and value slots. Supplying*

![Solis: Streaming Unified World Models for Robotic Interaction - framework](res/2612.30630_framework.png)

*Result - Rolling horizon across two control queries. After the clean leading chunk supplies actions, the remaining chunks persist at progressively increasing noise levels. The next observation refres*

![Solis: Streaming Unified World Models for Robotic Interaction - result](res/2612.30630_result.png)

**Why this ranks #2**: Solis 用单个视频扩散 Transformer 联合建模观测、动作与进度价值，配合时间块因果注意力与滚动扩散调度实现连续闭环控制，在四个 LIBERO 套件达 98.4% 平均成功率，RoboTwin 2.0 全部 50 任务干净/随机场景为 88.94%/87.60%。

---

### 3. Multiple Shooting for Gradient-Based Planning with World Models

**arXiv**: [2612.27954](https://arxiv.org/abs/2612.27954) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-model-planning, multiple-shooting, gradient-based-planning, augmented-lagrangian, latent-dynamics, NYU | **Categories**: cs.LG, cs.RO | **Pages**: 29

**Authors**: Oumayma Bounou; Yann LeCun

**Affiliation**: NYU; AMI Labs

**Abstract**

> Planning with world models is typically framed as a trajectory optimization problem where the goal is to find an action sequence that drives a system from an initial to a target state. Since world models are trained purely for prediction, the task-specific objective is specified only at inference, making the planner a key determinant of success. Standard approaches formulate this as a single shooting problem, where actions are the only optimization variables and the objective is evaluated by unrolling a learned latent dynamics model. However, optimizing through these rollouts compounds model errors, exposes the optimizer to many local minima, and is inherently sequential. Multiple shooting formulations sidestep these issues by treating states as additional optimization variables but traditionally rely on second-order methods that scale poorly to high-dimensional latent spaces. We propose PALM, a first-order multiple shooting planner for learned latent spaces. PALM treats latent states as explicit optimization variables and enforces dynamics consistency through an augmented Lagrangian. By relaxing dynamics constraints during optimization, PALM can move through infeasible regions and find better solutions on tasks where single shooting methods stall. We evaluate PALM on navigation (Wall, PointMaze) and manipulation (PushT) tasks. On Wall and PointMaze, PALM outperforms gradient-based baselines on average and degrades more slowly as the goal gets further: on the longest Wall crossing tasks, it succeeds on $82\%$ of tasks, against at most $31\%$ for other gradient-based planners. CEM achieves higher final success, but PALM reaches competitive success in less wall-clock time. On PushT, all planners reach similar success rates.

**Key findings**

- **Finding**: PALM 以增广拉格朗日放松动力学一致性约束、把潜状态纳入优化变量，在最长 Wall 穿越任务上成功率为 82%，而其他梯度类规划器至多 31%。
- **Inference**: 多打靶的一阶化能缓解单打靶展开时的误差累积与局部极小，且随目标距离增大性能衰减更慢。
- **Recommendation**: 高维潜空间世界模型的规划器可尝试把 PALM 作为推理期即插即用的一阶多打靶求解器，并在目标较远时与 CEM 对比墙钟时间。

**Key figures**

*Framework - PALM on a pendulum swing-up with known dynamics in the (θ, ˙θ) plane. Points are the shooting nodes, colored by timestep; the purple line is the rollout of the current actions from the start*

![Multiple Shooting for Gradient-Based Planning with World Models - framework](res/2612.27954_framework.png)

*Result - Success rate as a function of the goal distance k (environment steps), with planning horizon T = k/5. Wall crossing: start and goal are on opposite sides of the wall. PointMaze passthrough:*

![Multiple Shooting for Gradient-Based Planning with World Models - result](res/2612.27954_result.png)

**Why this ranks #3**: PALM 把学习潜空间中的规划写成多打靶问题，将潜状态作为显式优化变量并用增广拉格朗日放松动力学约束，只需一阶优化；在最长 Wall 穿越任务上成功率达 82%，而其他梯度规划器至多 31%。

---

### 4. See as I Move, Move as I See: World Modeling with Human Motion

**arXiv**: [2612.28024](https://arxiv.org/abs/2612.28024) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, human-motion, egocentric-vision, motion-conditioned-generation, frozen-generators, bidirectional-conditioning, University of Pennsylvania | **Categories**: cs.AI, cs.CV | **Pages**: 17

**Authors**: Jungbin Cho; Minsu Kim; Yiming Huang; Jiho Park; Sihaeng Lee; Seung Hwan Kim; Jinhyung Kim; Lingjie Liu

**Affiliation**: University of Pennsylvania; Yonsei University; Korea Advanced Institute of Science & Technology; Carnegie Mellon University; LG AI Research

**Abstract**

> Human motion and egocentric vision are inherently coupled, allowing humans to anticipate what they see from how they move, and infer how they move from what they see. Yet existing approaches largely model these two directions separately, overlooking their reciprocal dependencies. In this paper, we introduce SeeMo, a human motion world model that unifies motion-conditioned future video generation (See as I Move) and 3D motion reconstruction from egocentric video (Move as I See). Our key insight is that these complementary capabilities can emerge by learning only how independently pretrained video and motion generators interact, without jointly retraining them. To this end, we propose Visuomotor Bridges (VMBs), a bidirectional conditioning mechanism that connects frozen generators through joint attention, allowing either modality to serve as a condition or generation target while mutually exchanging information. Furthermore, VMB exploits temporal correspondence through Temporally Local Grouped (TLG) Attention, improving both performance and computational efficiency. By keeping both generators frozen, SeeMo preserves their pretrained generative priors and retains their original conditioning capabilities, enabling flexible inference pipelines such as text-guided motion reconstruction without additional training. Extensive experiments show that SeeMo achieves 6.6% lower PA-MPJPE than the strongest GT camera conditioned baseline without requiring camera trajectories, while reducing motion conditioned video FVD by 28.9% compared with EgoControl.

**Key findings**

- **Finding**: SeeMo 通过 Visuomotor Bridges 与 Temporally Local Grouped Attention 仅训练冻结视频/运动生成器之间的交互，在无相机轨迹条件下 PA-MPJPE 比最强 GT 相机条件基线低 6.6%，动作条件视频 FVD 比 EgoControl 降 28.9%。
- **Inference**: 保留双方预训练先验即可让第一视角视频与 3D 人体运动互为条件，还能零训练支持文本引导的运动重建。
- **Recommendation**: 多模态世界模型可优先复用冻结生成器加轻量桥接，而不是联合重训整条生成链路。

**Key figures**

*Framework - SeeMo unifies egocentric vision and 3D human motion, enabling (1) motion-controlled video generation, (2) egocentric motion reconstruction, (3) video-and-text-guided motion reconstruction, a*

![See as I Move, Move as I See: World Modeling with Human Motion - framework](res/2612.28024_framework.png)

*Result - Concept of SeeMo. (a) Prior methods train seperate models for each tasks. (b) Studies suggest that for humans, per- ception and action share underlying representations that mutually inform a*

![See as I Move, Move as I See: World Modeling with Human Motion - result](res/2612.28024_result.png)

**Why this ranks #4**: SeeMo 用双向 Visuomotor Bridges 连接冻结的视频与运动生成器，统一动作条件视频生成与第一视角 3D 运动重建；无需相机轨迹即比最强 GT 相机基线低 6.6% PA-MPJPE，生成 FVD 比 EgoControl 降 28.9%。

---

### 5. PhyState: From RGB to Physics-Grounded 4D Latent World Models

**arXiv**: [2612.28870](https://arxiv.org/abs/2612.28870) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, latent-world-model, physics-prediction, 4d-perception, rgb-only, point-tracking, Stability AI | **Categories**: cs.CV | **Pages**: 21

**Authors**: Yuqun Wu; Vikram Voleti; Mallikarjun Byrasandra Ramalinga Reddy; Henry Che; Wei Cao; Derek Hoiem; Shenlong Wang; Shimon Vainer; Mark Boss

**Affiliation**: Stability AI; University of Illinois Urbana-Champaign

**Abstract**

> We present PhyState, a world model that forecasts the physics-grounded 4D future from RGB. Instead of predicting pixels, PhyState predicts where things will be in 3D, how fast they move, and when they collide. Our key idea is to construct a compact latent space from a pretrained visual encoder for 4D perception and roll it forward to generate diverse futures. From the predicted latents, we decode future 3D point tracks, velocities, and collisions with a 4D perception model. A good latent must both perceive and forecast well. We test five pretrained encoders, frozen and finetuned, on synthetic and real robot data. We find that good perception does not imply good forecasting, and that 4D supervision, not RGB reconstruction, makes a better latent. From a single RGB frame, PhyState matches PointWorld-L, which takes 3D points as input, on 3D point prediction. It also beats a video generation baseline on real-world rope manipulation with model-predictive control. Project page: https://phystate.github.io/.

**Key findings**

- **Finding**: PhyState 比较五种预训练编码器（冻结与微调）在合成和真实机器人数据上的表现，得出好的感知不蕴含好的预测，4D 监督而非 RGB 重建才能学到更优潜变量，单帧 RGB 可在 3D 点预测上匹配 PointWorld-L。
- **Inference**: 世界模型的潜空间质量应按预测目标而非重建目标来选型或约束。
- **Recommendation**: 构建以物理属性（点轨迹、速度、碰撞）为读出的世界模型时，可用 4D 监督微调视觉编码器，并在真实绳操作 MPC 上验证。

**Key figures**

*Framework - Physics-grounded future prediction from RGB. Left: given a few video frames, our world model predicts future 3D point tracks, velocities, and collisions. Right: our approach predicts 3D moti*

![PhyState: From RGB to Physics-Grounded 4D Latent World Models - framework](res/2612.28870_framework.png)

*Result - Tokenizer architecture. A pretrained encoder followed by a channel bottleneck (adapter) maps each frame to a compact latent, which serves as the world-model state. Following D4RT [47], the d*

![PhyState: From RGB to Physics-Grounded 4D Latent World Models - result](res/2612.28870_result.png)

**Why this ranks #5**: PhyState 从 RGB 构建紧凑 4D 潜空间并滚动预测 3D 点轨迹、速度与碰撞；测试五种预训练编码器发现 4D 监督优于 RGB 重建，单帧 RGB 即可在 3D 点预测上匹配需 3D 点输入的 PointWorld-L。

---

### 6. GeoFirst: Learning World-Consistent Geometry for Robust Robot Manipulation

**arXiv**: [2612.29886](https://arxiv.org/abs/2612.29886) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-action-model, geometric-representation, depth-prediction, cross-view-consistency, robot-manipulation, Institute of Automation | **Categories**: cs.CV, cs.RO | **Pages**: 10

**Authors**: Hongxiao Yu; Tianyi Yan; Zhenxin Zhu; Bing Wang; Guang Chen; Hangjun Ye; Lue Fan; Zhaoxiang Zhang

**Affiliation**: Institute of Automation, Chinese Academy of Sciences; University of Macau; Xiaomi Communications Co Ltd

**Abstract**

> World-action models (WAMs) have shown promise for embodied intelligence, but their core value lies in the latent representations learned through prediction rather than explicit future imagination. Existing WAMs rely on RGB video prediction, which lacks 3D geometric structure, while depth-based approaches treat depth as an auxiliary task from limited viewpoints---yielding representations that lack cross-view consistency and degrade under observation perturbations. We present \textbf{GC-WAM} (Geometry Consistent World-Action Model), which replaces RGB video prediction with metric depth prediction as the primary future-state supervision signal, encouraging the video foundation model to learn geometry-grounded latent representations rather than appearance-centric ones. GC-WAM introduces per-view depth normalization to preserve geometric detail across camera views, cross-view world consistency via an InfoNCE-based loss for viewpoint-invariant representations, and a geometry-first curriculum that first learns geometry then jointly learns geometry and action. Experiments on LIBERO Plus show that GC-WAM achieves \textbf{79.7\%} average success rate (\textbf{+29.8 pp} over the RGB baseline) and \textbf{82.3\%} with embodied pre-training, and reaches \textbf{85.4\%} Clean2Clean on RobotTwin; controlled analyses show that frozen-feature geometry readouts track policy success and that the gains stem primarily from our objective design rather than pretraining initialization. \textbf{Different Views, Same World.

**Key findings**

- **Finding**: GC-WAM 以度量深度预测为主监督信号，加入逐视角深度归一化、InfoNCE 跨视角一致性与两阶段几何优先课程，在 LIBERO Plus 上达 79.7%（比 RGB 基线 +29.8 pp），具身预训练后 82.3%，RobotTwin 的 Clean2Clean 达 85.4%。
- **Inference**: 世界-动作模型的收益来自几何化潜表示而非未来外观想象，冻结特征上的几何读出可追踪策略成功率。
- **Recommendation**: 提升 WAM 在观测扰动下的鲁棒性时，可把未来深度预测设为第一监督目标，并加入跨视角一致性约束。

**Key figures**

*Result - Overview of GC-WAM architecture. The model takes a single RGB first-frame observation and a language instruction as input, and jointly predicts future depth video frames and action trajector*

![GeoFirst: Learning World-Consistent Geometry for Robust Robot Manipulation - result](res/2612.29886_result.png)

**Why this ranks #6**: GC-WAM 用度量深度预测替代 RGB 未来监督，配合逐视角深度归一化、InfoNCE 跨视角一致性损失与几何优先课程；LIBERO Plus 上达 79.7% 平均成功率（比 RGB 基线 +29.8 pp），具身预训练后 82.3%。

---

### 7. Masked Video-Action Prediction

**arXiv**: [2612.29977](https://arxiv.org/abs/2612.29977) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, bidirectional-transformer, masked-prediction, search-free-planning, video-action-joint, lightweight, University of Southern California | **Categories**: cs.AI, cs.CV | **Pages**: 16

**Authors**: Zihan Jin; Dongze Ye; Shawn Li; Yuehan Qin; Defu Cao; Yue Zhao

**Affiliation**: University of Southern California

**Abstract**

> Actions are not merely conditions of a world model; they are part of the world being modeled. Today's latent world models learn a single mapping: given the current frame and an action, predict the next frame. Inferring the action behind a transition then needs a separate inverse dynamics model, and planning needs a policy head or thousands of sampled rollouts. We introduce the Video-Action Joint Predictor (VAJP), which writes a trajectory as one interleaved sequence of frames and actions and trains a single bidirectional Transformer to fill in whatever is masked. Masking the future gives forward prediction, masking the actions gives action inference, and keeping only the start and the goal gives planning: one model, different masks. Planning thus becomes masked inference rather than search. Naive joint training, however, collapses into action blindness: the model predicts frames accurately while its predictions become insensitive to the actions. We identify two causes of this collapse and eliminate both with block-span masking and visual-only regularization. The resulting 1.15M model plans in a single 1.8 ms forward pass without CEM, and this search-free plan already beats the CEM planners of matched and larger baselines on 3D Cube (76-78% vs. at most 66%) and on a Navier-Stokes fluid task (98% vs. 74%); when more accuracy is needed, the same plan warm-starts CEM. Overall, VAJP beats a matched forward-only predictor on three of four core domains and outperforms the 17x larger DINO-WM by 11% on average. It reaches 94% under a moving camera and 100% under brightness and noise shifts, and, trained from raw pixels with the same ViT-Tiny encoder as LeWM at less than half its size, beats LeWM on both tested domains.

**Key findings**

- **Finding**: VAJP 仅 1.15M 参数，靠 block-span masking 与 visual-only regularization 消除动作盲视后，单次 1.8 ms 前向即可无 CEM 规划，在 3D Cube 上得 76-78%（匹配及更大基线的 CEM 至多 66%），Navier-Stokes 任务 98%（基线 74%）。
- **Inference**: 规划可由搜索转为掩码补全推理，动作作为世界状态的一部分而非单纯条件能统一前向预测、逆向推断与规划。
- **Recommendation**: 轻量世界模型可试交错帧-动作序列加双向掩码训练，并把该规划解作为 CEM 的热启动以兼顾精度。

**Key figures**

*Framework - VAJP: one model, different masks. A trajectory is written as one interleaved sequence of frame tokens 𝑢𝑡 and action tokens 𝑎𝑡, and a single bidirectional Transformer predicts whatever is mas*

![Masked Video-Action Prediction - framework](res/2612.29977_framework.png)

*Result - End-to-end from raw pixels (224×224 RGB, same from-scratch ViT-Tiny encoder, 𝑁=300, 50 tasks per domain). (a) Closed-loop success; (b) total evaluation time over 50 tasks. With less than hal*

![Masked Video-Action Prediction - result](res/2612.29977_result.png)

**Why this ranks #7**: VAJP 把轨迹写成帧/动作交错序列，用单个双向 Transformer 靠不同掩码完成前向预测、动作推断与规划；1.15M 模型单次 1.8 ms 前向免 CEM 规划，3D Cube 达 76-78%（基线至多 66%），Navier-Stokes 达 98%（基线 74%）。

---

### 8. ForceWorld: A Force World Simulator with Visual and Force Feedback

**arXiv**: [2612.30334](https://arxiv.org/abs/2612.30334) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-simulator, force-feedback, video-diffusion, contact-rich-manipulation, policy-evaluation, Current Robotics | **Categories**: cs.RO | **Pages**: 17

**Authors**: Yefei Chen; Yaxuan Li; Zhongyi Zhou; Junjie Wen; Jinming Li; Minjie Zhu; Yaxin Peng; Chaomin Shen; Yichen Zhu

**Affiliation**: Current Robotics; East China Normal University; Shanghai University

**Abstract**

> Many existing world models focus on predicting future visual observations conditioned on robot actions. In contact-rich manipulation, however, distinct physical outcomes can appear visually similar. In such cases, force signals can provide key information about how the robot interacts with its environment. Therefore, we present ForceWorld, an action-conditioned world simulator that provides visual and force feedback to support closed-loop rollouts and evaluation of force-aware policies. Built on a pretrained video diffusion transformer, ForceWorld jointly denoises video and force representations to generate multi-view RGB observations and external joint-torque. To capture evolving contact conditions and their dependence on robot actions, we therefore augment framewise torque embeddings with a temporal encoder and directly modulate torque denoising with action inputs. Across four real-world contact-rich manipulation tasks, ForceWorld reduces high-load torque prediction RMSE by 26.6% compared with TACO, while also outperforming both evaluated video-prediction baselines. The predicted feedback enables closed-loop policy rollouts over minute-scale task horizons. This supports downstream policy evaluation, with success rates strongly correlated with those in real-world execution (Pearson r = 0.956).

**Key findings**

- **Finding**: ForceWorld 用共享 Wan DiT 联合去噪视频与外力矩表示，配合 TARE 时间编码、AMP 动作调制与 PACE 接触步加权，在四个真实接触密集操作任务上把高载力矩预测 RMSE 较 TACO 降低 26.6%，仿真评估成功率与真机执行 Pearson r=0.956。
- **Inference**: 在接触密集操作中仅预测视觉不足以区分的物理结果，引入力信号可作为可靠的策略评估代理。
- **Recommendation**: 做力感知策略的离线评估或闭环 rollout 时，可在视频扩散骨干上并行力或力矩头，并用与真机相关性校验仿真器。

**Key figures**

*Framework - ForceWorld jointly imagines visual and force observations for closed-loop policy evaluation. Left: real observations and joint torques from four contact-rich tasks. Center: joint video–force*

![ForceWorld: A Force World Simulator with Visual and Force Feedback - framework](res/2612.30334_framework.png)

*Result - ForceWorld architecture. (a) Video and force tokens are jointly denoised in a shared Wan DiT, conditioned on the current observation and actions. TARE adds temporal context to force embedding*

![ForceWorld: A Force World Simulator with Visual and Force Feedback - result](res/2612.30334_result.png)

**Why this ranks #8**: ForceWorld 在预训练视频扩散 Transformer 中联合去噪多视角视频与外力矩，提供视觉+力反馈的闭环仿真；四个真实接触密集任务上高载力矩预测 RMSE 比 TACO 降 26.6%，仿真评估成功率与真机执行的 Pearson r=0.956。

---

### 9. Res-JEPA: Residual Prediction for Latent World Modeling

**arXiv**: [2612.30832](https://arxiv.org/abs/2612.30832) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, jepa, latent-world-model, residual-dynamics, goal-conditioned-planning, action-grounding, Southern University of Science and | **Categories**: cs.CV, cs.RO | **Pages**: 15

**Authors**: Dongao Cai; Bohan Hou; Jiahua Dong; Jiuning Gu; Xianjing Han; Na Zheng; Jianfei Yang; Xuemeng Song

**Affiliation**: Southern University of Science and Technology; Nanyang Technological University; Singapore Management University

**Abstract**

> Latent world models enable visual goal-conditioned planning by predicting future latent representations conditioned on candidate action sequences. Existing latent world models typically predict complete future latent representations entangling persistent scene content with action-induced changes and making it less direct to focus on the changes that determine task progress. To address this limitation, we propose Res-JEPA, a latent world model built on residual latent dynamics modeling, which retains the current representation and explicitly predicts action-conditioned latent residuals. To enhance action-related residual representation learning, we introduce Dual-Residual Action Grounding and Vision-Driven Dual-Level Physical Grounding. The former recovers executed actions from both observed latent differences and predicted latent residuals, while the latter jointly supervises observed latent representations and predicted residuals with vision-derived physical states and their changes, respectively. Across four visual goal-conditioned planning benchmarks, Res-JEPA achieves an average success rate of 92.20%, with particularly strong gains in 3D object manipulation: 95.40% success on OGBench-Cube, exceeding Delta-JEPA by 16.13 percentage points.

**Key findings**

- **Finding**: Res-JEPA 在四个视觉目标条件规划基准上平均成功率 92.20%，其中 OGBench-Cube 达 95.40%，超过 Delta-JEPA 16.13 个百分点；其做法是保留当前潜表示并显式预测动作条件残差。
- **Inference**: 把持续场景内容与动作引发的变化分离，能让有限容量更集中于决定任务进展的局部动力学。
- **Recommendation**: 基于 JEPA 的潜世界模型可将预测目标改为残差动态，并加入由观测潜差与预测残差双向恢复动作的约束。

**Key figures**

*Framework - Comparison of latent dynamics modeling. (a) Direct future-latent prediction. (b) Res-JEPA explicitly predicts an action-conditioned latent residual, with complemen- tary action and physical g*

![Res-JEPA: Residual Prediction for Latent World Modeling - framework](res/2612.30832_framework.png)

*Result - Overview of Res-JEPA. The framework combines explicit residual latent dynamics with complementary action and physical grounding. The figure illustrates a latent transition from ot to ot+T con*

![Res-JEPA: Residual Prediction for Latent World Modeling - result](res/2612.30832_result.png)

**Why this ranks #9**: Res-JEPA 保留当前表示并显式预测动作条件潜残差，配合双重残差动作 grounding 与视觉驱动双层物理 grounding；四个目标条件规划基准平均成功率 92.20%，OGBench-Cube 95.40%，比 Delta-JEPA 高 16.13 个百分点。

---

### 10. Inertial-JEPA: Efficient Object-Centric World Modeling Based on Inertial Residuals

**arXiv**: [2612.26477](https://arxiv.org/abs/2612.26477) | **Score**: 8.1 (relevance 9 x 0.7 + quality 6 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, jepa, object-centric, physics-informed, interaction-modeling, sample-efficient, College of Urban and Environmental | **Categories**: cs.CV | **Pages**: 14

**Authors**: Tianchi Xu; Yuanxin Zhong; Wenbo Zhao; Zhecheng Wang

**Affiliation**: College of Urban and Environmental Sciences, Peking University; RIMBOT

**Abstract**

> Object-centric world models learn object-state transitions, but most do not explicitly model how interactions alter them. Routine motion dilutes rare interactions, making learning inefficient. To overcome these challenges, we introduce Inertial-JEPA (In-JEPA), a physics-informed, interaction-aware joint-embedding predictive architecture (JEPA) with an inertial prior and a single future-state objective. Inspired by Newton's law of inertia, In-JEPA linearly extrapolates each latest object representation from earlier history and calculates the deviation from this counterfactual continuation, denoted as "inertial residual". An attention-based residual mixer further relates these residuals across objects to capture interactions. This mechanism enables efficient learning: interaction-aware data sampling focuses training on samples in which motion changes, while stochastic residual-token concatenation provides a random subset of additional cues without altering observed history. With approximately 2% of CLEVRER training samples, In-JEPA matches or exceeds object-centric state of the art on CLEVRER reasoning and Push-T planning. On the more complex MOVi-C benchmark, its final-step rollout error is approximately 20% lower than a comparable object-centric model, alongside consistent gains in scale-independent latent error and decoded foreground mIoU. These results show that inertial residuals provide an explicit inductive bias for efficiently learning object interactions.

**Key findings**

- **Finding**: Inertial-JEPA 用约 2% 的 CLEVRER 训练样本即在 CLEVRER 推理与 Push-T 规划上匹配或超过物体级 SOTA，在 MOVi-C 上最终步 rollout 误差比同类物体模型低约 20%。
- **Inference**: 物体级世界模型中大部分常规运动稀释了罕见交互，以惯性残差为信号可把学习集中在运动改变的时刻。
- **Recommendation**: 训练物体中心世界模型时可用交互感知采样加残差 token 随机拼接提高样本效率，并以最终步 rollout 误差检验动力学质量。

**Key figures**

*Framework - Inertial residual modeling and training efficiency. (a) Interaction-aware data sampling retains histories in which object motion changes. (b) The inertial residual measures the deviation bet*

![Inertial-JEPA: Efficient Object-Centric World Modeling Based on Inertial Residuals - framework](res/2612.26477_framework.png)

*Result - In-JEPA training. A frozen encoder extracts object slots. The mixer shares deviations from each slot’s linear continuation across objects. A random subset of mixed residual tokens is appende*

![Inertial-JEPA: Efficient Object-Centric World Modeling Based on Inertial Residuals - result](res/2612.26477_result.png)

**Why this ranks #10**: Inertial-JEPA 以惯性先验对每个物体表示做线性外推并计算惯性残差，用残差混合器捕获交互；仅用约 2% CLEVRER 训练样本即匹配或超过物体级 SOTA，MOVi-C 最终步 rollout 误差约低 20%。

---

### 11. WorldAtlas: A Unified Large-Scale Benchmark for World Generation toward World Intelligence

**arXiv**: [2612.29238](https://arxiv.org/abs/2612.29238) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, benchmark, world-generation, long-horizon-memory, controllability, evaluation, OpenEnvision | **Categories**: cs.CV | **Pages**: 74

**Authors**: Juanxi Tian; Jiadong Hou; Xin Lin; Baiang Li; Boxue Yang; Hanqing Wang; Zhenhao Zhang; Haitian Zheng; Zhifei Zhang; Truong Nguyen; Jianfei Yang; Yeying Jin

**Affiliation**: OpenEnvision

**Abstract**

> World generation aims to synthesize persistent worlds whose states endure across viewpoints and time, evolve under physically plausible dynamics, and respond faithfully to camera and action control. Yet video synthesis, camera-conditioned video generation, explicit 3D and 4D generation, and interactive world models are evaluated with different tasks, interfaces, and metrics, obscuring whether visual quality reflects a consistent world. We present WorldAtlas, a unified benchmark with 5,000 core image-conditioned world specifications, 960 duration-specific memory inputs, and 4,961 evaluator-side reference videos. A shared next-state protocol maps each specification to a model's native interface, records unsupported controls, and evaluates all outputs as videos, enabling capability-level comparison across paradigms. WorldAtlas measures generative quality, spatiotemporal consistency, physical plausibility, and controllability, with additional long-horizon revisitation tests for memory. We audit metrics for discriminative power, robustness, redundancy, and agreement with human judgments, and introduce complementary measures where existing metrics leave gaps. Across 44 models/variants and 113 leaderboard runs, we find a recurring tension between perceptual fidelity and world consistency: strong visual quality often accompanies weak camera control or implausible dynamics. Interactive rollouts can remain locally smooth while losing action fidelity and scene recoverability. Among 19 models evaluated at both 30 and 60 seconds, strict action accuracy decreases for 18 and rendering recovery for 17. WorldAtlas reframes progress toward world intelligence as reconciling open-ended generation with the physical and causal constraints of a persistent world.

**Key findings**

- **Finding**: WorldAtlas 以共享 next-state 协议把 5,000 条图像条件规格、960 条记忆输入与 4,961 条参考视频统一为视频级评审，在 44 个模型/变体与 113 次榜单运行中显示 19 个同测 30/60 秒的模型中 18 个严格动作准确率下降、17 个渲染恢复下降。
- **Inference**: 视觉逼真度并不能代表世界一致性，长时程交互 rollout 会局部平滑但动作保真与场景可恢复性退化。
- **Recommendation**: 选型或报告世界生成模型时应在 WorldAtlas 上同时看生成质量、时空一致性、物理合理性与可控性，并用长时程重访测试检验记忆。

**Key figures**

*Framework - WorldAtlas: A unified, large-scale benchmark for advancing world intelligence through world generation.*

![WorldAtlas: A Unified Large-Scale Benchmark for World Generation toward World Intelligence - framework](res/2612.29238_framework.png)

*Result - Design overview of WorldAtlas Arena. (1) Each specification among over 10,000 curated assets comprises an observed image, a next-state target, a camera trajectory, and optional object or acti*

![WorldAtlas: A Unified Large-Scale Benchmark for World Generation toward World Intelligence - result](res/2612.29238_result.png)

**Why this ranks #11**: WorldAtlas 统一评测世界生成，含 5,000 条核心图像条件规格、960 条时长相关记忆输入与 4,961 条参考视频；审计 44 个模型/变体共 113 次榜单运行，发现感知质量与相机控制/动力学一致性反复背离。

---

## 具身智能与机器人学习 · `embodied` (15 papers)

15 篇全部 rel9（超基准 4）。世界-动作模型的部署效率是主线：DirectAct 把动作专家改为一次前向直接预测整个动作块，Fast-WAM/RoboTwin 上只比十步去噪低 0.25 点（一步流匹配与 MeanFlow 低 12 点以上）；DAWN 把世界模型只当训练期教师、部署纯动作模型，RTX 4090 推理延迟从 148.5 ms 降到 79.6 ms；SLAP 后训练改为预测未来 DINO 语义潜变量；WM-Horizon 用注意力密度比自适应决定何时重新观测，RoboTwin 80.53%→89.22%、真机 51/60 对 37。表示与交互：RoLT 直接用标准 VLM 把动作当文本预测，LIBERO 99.1%、RoboTwin 2.0 88.9%、RoboCasa-GR1 61.0%，15–20 Hz；ST-ICL 从单条示范做时空上下文学习，真机 65.0% 对 π0.5 42.5%；TacFRS 用流反转做高频触觉修正；URA 用 5–10 分钟真机 rollout 把全身跟踪误差降 5–21%；另有 FRAME、Bayesian-RUA、AOE、SkillGEM、动力学正则动作抽象，以及 FetchBench++ 六范式审计（最佳开源模块化管线 21.2%、三个零样本 VLA 全 0.0%）。

### 12. Worlds Teach, Actions Execute: Decoupled World-to-Action Distillation for Robot Manipulation

**arXiv**: [2612.23828](https://arxiv.org/abs/2612.23828) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, world-action-model, distillation, robot-manipulation, efficient-inference, appearance-disentanglement, School of Data Science | **Categories**: cs.RO | **Pages**: 19

**Authors**: Yajie Li; Bozhou Zhang; Chun Gu; Xiaofei Wei; Nan Song; Xiatian Zhu; Li Zhang

**Affiliation**: School of Data Science, Fudan University; Shanghai Innovation Institute; University of Surrey

**Abstract**

> World action models improve robot control by learning to predict future scenes alongside robot actions. However, running a large video model during control is costly. Recent methods reduce or skip video generation, but still need to run the video backbone at deployment. We introduce DAWN (Decoupled Action from World kNowledge), which uses a world model only as a training-time teacher and deploys a standalone action model. However, the teacher's future-scene features encode both object and gripper motion and visual appearance, such as background textures. Direct feature matching can therefore divert the action model's capacity toward visual details irrelevant to control. We address this by introducing an auxiliary image-generation branch to model appearance. During training, this branch and the action model jointly reconstruct the teacher's future-scene features, encouraging the action model to focus on changes relevant to manipulation. After training, both the world model and the auxiliary branch are dropped; the action model predicts actions directly from current observations and language instructions. Experiments on LIBERO, LIBERO-Plus, RoboTwin 2.0, and six real-world tasks demonstrate competitive manipulation performance. In our RTX 4090 comparison, DAWN reduces the reported inference latency from 148.5 to 79.6 ms (a 46.4% reduction) in comparison to a variant that always runs the world model, while achieving similar benchmark success rates.

**Key findings**

- **Finding**: DAWN 用冻结世界模型作训练期教师，并引入基于 InstructPix2Pix 的辅助外观分支与动作模型共同重建未来场景特征，推理时两者均丢弃；在 RTX 4090 上推理延迟由 148.5 ms 降至 79.6 ms（降 46.4%），LIBERO、LIBERO-Plus、RoboTwin 2.0 与六个真实任务表现有竞争力。
- **Inference**: 直接将教师未来特征蒸馏给动作模型会迫使动作模型拟合背景纹理等无关外观，解耦外观可让容量聚焦于控制相关变化。
- **Recommendation**: 想在部署时省去视频骨干，可把世界模型仅作训练期教师并在蒸馏时显式分配外观分支。

**Key figures**

*Framework - World Action Model inference paradigms. (a) Standard WAMs synthesize explicit future video at inference, providing spatiotemporal context but incurring substantial cost from iterative denoisin*

![Worlds Teach, Actions Execute: Decoupled World-to-Action Distillation for Robot Manipulation - framework](res/2612.23828_framework.png)

*Result - Overview of DAWN. During training, a frozen world model generates future structural features from the current observation and language instruction. The dynamics-appearance disentangled distill*

![Worlds Teach, Actions Execute: Decoupled World-to-Action Distillation for Robot Manipulation - result](res/2612.23828_result.png)

**Why this ranks #12**: DAWN 只在训练期用世界模型当教师，借辅助图像生成分支吸收外观信息，部署时仅保留独立动作模型；在 RTX 4090 上把推理延迟从 148.5 ms 降到 79.6 ms（-46.4%），各基准成功率相近。

---

### 13. DirectAct: Action Experts Can Just Predict the Action Chunk without Denoising

**arXiv**: [2612.29037](https://arxiv.org/abs/2612.29037) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, action-expert, flow-matching, single-pass-inference, vision-language-action, robot-manipulation, Peking University | **Categories**: cs.LG, cs.RO | **Pages**: 28

**Authors**: Yuanhao Guo; Junhao Tan; Hejun Zhang; Boxuan Dong; Bin Xiao; Junyi Hu; Zhenxiong Tan; Weihao Yu

**Affiliation**: Peking University; Southern University of Science and Technology; National University of Singapore

**Abstract**

> Flow-matching action experts in world action models (WAMs) and vision-language-action models (VLAs) typically generate action chunks through iterative denoising. Can direct prediction reduce computation while preserving control performance? We introduce DirectAct, a deterministic approach that preserves the architecture of both the conditioning backbone and the action expert. We set the projected action content embeddings to zero and directly supervise the full action chunk using robot demonstrations. DirectAct requires a single forward pass, with no noise sampling, velocity integration, or teacher distillation. We compare action generation methods in two Mixture-of-Transformers (MoT) models, Fast-WAM and a $π$-style VLA based on $π_{0.5}$. We match training data and budgets within each setting and retain the video prediction objective in Fast-WAM. On Fast-WAM/RoboTwin, both one-step integration of conventional flow matching and MeanFlow trail the ten-step baseline by over 12 percentage points in mean success rate, whereas DirectAct falls short by less than 0.25 points. On $π$-style VLA/LIBERO, DirectAct trails the best method by just 0.5 percentage points. With Fast-WAM, DirectAct and ten-step flow matching achieve similar mean success rates across four real-world Franka tasks. On RoboTwin, DirectAct also reaches high closed-loop success rates earlier in training than the ten-step baseline. In controlled multi-route tests, DirectAct achieves comparable or higher closed-loop success than ten-step flow matching when each scene has one demonstrated route. Relative to ten-step flow matching, DirectAct speeds up the action expert by $7.74$ to $9.47\times$ and the full policy by $1.19$ to $1.98\times$ at a similar cost per training update. In both architectures, direct prediction combines strong control performance with efficient learning and inference without iterative denoising.

**Key findings**

- **Finding**: DirectAct 置零投影后的动作内容嵌入并直接监督整个动作块，在 Fast-WAM/RoboTwin 上比十步流匹配基线仅低不到 0.25 个百分点（一步流匹配与 MeanFlow 均落后超 12 点），π 风格 VLA/LIBERO 上仅低 0.5 个百分点。
- **Inference**: 在保留条件骨干与动作专家架构的前提下，流匹配的迭代去噪对动作块生成并非必要。
- **Recommendation**: 部署 WAM 或 VLA 动作专家时可直接用 DirectAct 式确定性单步预测替换多步去噪以获得 7.74-9.47× 的动作专家加速。

**Key figures**

*Framework - Overview of DirectAct. (a) DirectAct preserves the architecture of the conditioning backbone and action expert. It predicts the full action chunk from fixed zero content embeddings without s*

![DirectAct: Action Experts Can Just Predict the Action Chunk without Denoising - framework](res/2612.29037_framework.png)

*Result - Fast-WAM (left) and the π-style VLA (right). All four action generation methods preserve the architecture of the conditioning backbone and the action expert. K/V denotes attention keys and v*

![DirectAct: Action Experts Can Just Predict the Action Chunk without Denoising - result](res/2612.29037_result.png)

**Why this ranks #13**: DirectAct 把动作内容嵌入置零并用专家演示直接监督整段动作块，单次前向即可预测动作块；Fast-WAM/RoboTwin 上仅落后十步基线不到 0.25 点（一步流匹配/MeanFlow 落后超 12 点），动作专家加速 7.74-9.47×。

---

### 14. FRAME: Fact-Grounded Reasoning and Arbitration for Multiple Embodied Agents on Edge Devices

**arXiv**: [2612.22655](https://arxiv.org/abs/2612.22655) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, multi-agent, small-vlm, edge-devices, coordination, embodied-agents, Yuanpei College | **Categories**: cs.AI, cs.MA, cs.RO | **Pages**: 8

**Authors**: Yaxuan Wang; Zeming Li; Ruizi Yu; Yaoming Li; Yangyujia Wang; BoWen Ye; Ruiqi Ma; Wenming Zhou; Tong Yang

**Affiliation**: Yuanpei College, Peking University; School of Computer Science, Peking University; School of Software & Microelectronics, Peking University; School of Mathematical Sciences, Peking University; School of Information and Communication Engineering, Beijing University of Posts and Telecommunications

**Abstract**

> Multi-agent embodied systems can accomplish complex tasks through coordinated perception and action. However, when these systems are deployed on resource-constrained edge devices, small vision-language models (VLMs) must reason over growing interaction histories while handling inter-agent task dependencies and resource conflicts. We propose FRAME, a semi-centralized coordination framework designed for small VLMs. FRAME couples context management with execution scheduling through a shared coordination memory grounded in observations and execution feedback. This design provides compact, agent-specific decision contexts and allows local VLMs to select actions independently while the framework coordinates inter-agent dependencies and resource conflicts. Using Qwen3-VL-4B-Instruct, FRAME achieves higher task completion than the native methods across four simulation benchmarks, increasing task completion from 63.91% to 90.97% on MAP-THOR and from 71.25% to 79.17% on TDW-MAT. On MAP-THOR, TDW-MAT, and COHERENT, FRAME with a 4B model surpasses both ReAct and the native methods using 32B models in success rate and task completion. In real-world collaborative search, FRAME finds all five targets, compared with three for ReAct, while reducing task time by approximately 9.3%, lowering the intersection over union of the robots' explored areas from 34.27% to 16.96%, and increasing exploration coverage by 23.47 percentage points. These results demonstrate improved coordination performance and execution efficiency with small on-device VLMs, highlighting the potential to reduce reliance on larger models and cloud-based planning for the evaluated tasks. Code is available at https://anonymous.4open.science/r/tdw-mat-04E5.

**Key findings**

- **Finding**: FRAME 用共享协调记忆与协调总督为每个智能体提供紧凑决策上下文并仲裁依赖和资源冲突，Qwen3-VL-4B-Instruct 在 MAP-THOR 将任务完成率由 63.91% 升至 90.97%，TDW-MAT 由 71.25% 升至 79.17%。
- **Inference**: 小模型在长交互历史的多智能体具身任务上的瓶颈可通过结构化协调状态而非扩大模型规模缓解。
- **Recommendation**: 边缘多智能体部署可引入全局协调记忆与执行请求调度，并先在真实协作搜索中检验探索重叠与时延收益。

**Key figures**

*Framework - Real-world collaborative search with G1 and Go2. The scene is approximately reconstructed from photos and a sketch, showing five targets (T1–T5); the inset shows T2 behind the wall.*

![FRAME: Fact-Grounded Reasoning and Arbitration for Multiple Embodied Agents on Edge Devices - framework](res/2612.22655_framework.png)

*Result - Overview of FRAME. Persistent coordination memory supplies agent-specific dashboards for local planning. The Coordination Governor reviews action proposals against shared state and resource co*

![FRAME: Fact-Grounded Reasoning and Arbitration for Multiple Embodied Agents on Edge Devices - result](res/2612.22655_result.png)

**Why this ranks #14**: FRAME 为边缘小 VLM 设计半中心化协调框架，用共享协调记忆连接上下文管理与执行调度；Qwen3-VL-4B-Instruct 在 MAP-THOR 把任务完成率从 63.91% 提到 90.97%，TDW-MAT 从 71.25% 提到 79.17%。

---

### 15. Bayesian-RUA: Posterior-Guided Epistemic Control Across Robot-Use Agents

**arXiv**: [2612.22791](https://arxiv.org/abs/2612.22791) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, robot-use-agent, bayesian-control, epistemic-uncertainty, depth-calibration, failure-recovery, IDEA Research | **Categories**: cs.LG, cs.RO | **Pages**: 23

**Authors**: Xiaojun Wu; Cehao Yang; Chengjin Xu; Jia Li; Jian Guo

**Affiliation**: IDEA Research; The Hong Kong University of Science and Technology (Guangzhou); DataArcTech Ltd.

**Abstract**

> Robot-Use Agents (RUAs) control physical manipulators by coupling vision-language models with 3D perception APIs and executable code. Existing RUAs, however, treat RGB-D back-projections and execution feedback as exact point estimates. Under realistic depth calibration drift, sensor noise, or mask dropouts, even online-RL-trained models suffer steep drops in success rate and fall into repetitive empty-grasp loops. We introduce \textbf{Bayesian-RUA}, a posterior-guided, model-agnostic epistemic control layer that operates without simulator ground truth or episode resets. In \textbf{Phase~1} (zero training), a Bayesian controller runs four unified primitives through a thin harness adapter: Step-0 1D mixture depth calibration, five-mode discrete failure tracking, failure-gated Bayesian Experimental Design for active wrist verification, and local GP-UCB grasp search with M-open escalation. In \textbf{Phase~2} (optional post-training), we expose compact \texttt{[BayesState]} telemetry and adapt open-weight backbones with KL-anchored Bayesian Advantage-Weighted Regression (B-AWR). Across \textbf{1,992 paired simulation episodes} spanning Fast-RUA (4B, 9B, 27B-RL) on LIBERO-PRO and RoboCasa~365 plus zero-training transfer to PyRUA-Lean, Bayesian-RUA raises 27B-RL Hard-Drift success from 45.8\% to 79.2\% ($+33.3$\,pp, $p=0.0215$) with zero clean regression, enables 4B Phase~2 distillation to match 6.75$\times$ larger 27B-RL on clean tasks (70.8\%) while outperforming it by $+11.1$\,pp on degraded RGB-D, and boosts PyRUA-Lean 3D pick-and-place by $+20.4$\,pp ($p=0.0347$). Code is available at https://github.com/DataArcTech/Bayesian-RUA

**Key findings**

- **Finding**: Bayesian-RUA 在覆盖 LIBERO-PRO 与 RoboCasa 365 的 1,992 对配对仿真回合中，把 27B-RL 的 Hard-Drift 成功率从 45.8% 提升到 79.2%（+33.3 pp，p=0.0215），且干净条件无回退，并让 4B 经 Phase 2 蒸馏在退化 RGB-D 上超过 6.75× 更大的 27B-RL 11.1 个百分点。
- **Inference**: 把 RGB-D 反投影与执行反馈当作精确点估计是深度标定漂移下空抓循环的根源，显式建模不确定性可让现有 RUA 在无仿真真值时恢复。
- **Recommendation**: 使用基于 VLM 与 3D 感知 API 的机器人使用代理时，可外挂后验不确定性层做深度校准与主动腕部验证，而不必重训骨干。

**Key figures**

*Framework - Overview of Bayesian-RUA. Conventional RUAs treat 3D perception outputs as exact point estimates (ˆb ≡0), causing empty-grasp loops under optical-axis depth drift (center left). Bayesian-RUA*

![Bayesian-RUA: Posterior-Guided Epistemic Control Across Robot-Use Agents - framework](res/2612.22791_framework.png)

*Result - Bayesian-RUA Architecture. Top (Phase 1): Multi-view RGB-D frames feed a zero-step 1D inlier– outlier mixture depth calibrator (≈40 ms), while an MDA filter tracks five physical failure hypo*

![Bayesian-RUA: Posterior-Guided Epistemic Control Across Robot-Use Agents - result](res/2612.22791_result.png)

**Why this ranks #15**: Bayesian-RUA 是免训练的后验引导认知控制层，含深度混合校准、五模式失败跟踪、失败门控实验设计与 GP-UCB 抓取搜索；1,992 对仿真回合中把 27B-RL 在 Hard-Drift 下成功率从 45.8% 提到 79.2%（+33.3 pp）。

---

### 16. UViP: Learning Action-Aligned Sensor Utility for Adaptive Visuotactile Manipulation

**arXiv**: [2612.23979](https://arxiv.org/abs/2612.23979) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, visuotactile, sensor-utility, imitation-learning, feature-modulation, contact-rich-manipulation, Tsinghua University | **Categories**: cs.RO | **Pages**: 16

**Authors**: Zihao Wang; Xinlei Xu; Shutong Liu; Ruizhe Liu; Ruoqu Chen; Yifan Chen; Haolun Wang; Liu Cao; Mengdi Xu; Yanchao Yang

**Affiliation**: Tsinghua University; The Chinese University of Hong Kong; Beihang University; The University of Hong Kong

**Abstract**

> Effective visuotactile manipulation requires robots to adaptively exploit vision and touch as contact conditions evolve. However, imitation learning supervises what action to take without explicitly supervising which sensory observations are informative for that action. We introduce UViP, a framework that extracts continuous, signed sensor utility from expert demonstrations without additional annotation. UViP measures how masking each sensor group changes a frozen teacher's loss on the demonstrated action. A student policy predicts these window-level utilities from its observation history and uses them to modulate sensory features and guide attention. On ManiFeel, aligning utility targets with their demonstration windows improves mean success by 7 percentage points over shuffling targets within tasks. Conditioning both feature modulation and attention on predicted utility outperforms conditioning attention alone on all nine tasks. UViP improves mean success across three simulation benchmarks spanning three policy architectures, with gains of 11.4 and 22.5 percentage points over Diffusion Policy on ManiFeel and real-world dual-arm tasks, respectively.

**Key findings**

- **Finding**: UViP 用冻结教师在遮蔽某传感器组后对专家动作的损失变化定义窗口级带符号传感器效用，在 ManiFeel 上对齐效用目标比任务内打乱提升 7 个百分点，并使特征调制与注意力联合条件化在全部九个任务上优于仅条件化注意力。
- **Inference**: 模仿学习只监督动作不监督哪些感知对当前动作有信息量，显式效用监督可让视觉与触觉随接触状态自适应切换。
- **Recommendation**: 接触密集操作策略可加入基于教师损失变化的免费传感器效用标签，并同时调节特征与注意力以改善多模态融合。

**Key figures**

*Framework - UViP addresses the changing relevance of vision and touch during contact-rich manipulation. It learns signed, action-aligned sensor utility from expert demonstrations to adapt sensory represen*

![UViP: Learning Action-Aligned Sensor Utility for Adaptive Visuotactile Manipulation - framework](res/2612.23979_framework.png)

*Result - Action-aligned utility supervision without manual annotation. To quantify the contribution of each sensor group to expert action prediction, a frozen teacher evaluates the same expert action w*

![UViP: Learning Action-Aligned Sensor Utility for Adaptive Visuotactile Manipulation - result](res/2612.23979_result.png)

**Why this ranks #16**: UViP 通过遮蔽各传感器组观察冻结教师在演示动作上的损失变化，提取连续带符号传感器效用，无需额外标注；使特征调制与注意力同时受效用条件化，在 ManiFeel 与真实双臂任务上比 Diffusion Policy 提升 11.4 与 22.5 个百分点。

---

### 17. Predicting Semantic Latents for Robust and Efficient World-Action Models

**arXiv**: [2612.24777](https://arxiv.org/abs/2612.24777) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, world-action-model, semantic-latent, inverse-dynamics-model, post-training, robustness, Carnegie Mellon University | **Categories**: cs.RO | **Pages**: 15

**Authors**: Yiming Gong; Peter Schaldenbrand; Sandeep Zachariah; Kaihua Chen; Tarasha Khurana; Deva Ramanan

**Affiliation**: Carnegie Mellon University; Bosch; Oxford University

**Abstract**

> World-Action Models (WAMs) adapt pretrained video generative models for robot control by jointly predicting future pixels and actions. But pixel generation can be sensitive to nuisance factors such as lighting and appearance that are irrelevant to robot control. We argue that pixel generation is the right pre-training objective because it scales well and teaches models general priors about dynamics, but the wrong post-training objective because sensitivity to nuisance factors can reduce policy robustness. We introduce Semantic Latent Action Post-Training (SLAP), a pipeline for post-training video generation models to predict future semantic latents (e.g., encodings of future frames from a frozen DINO model) and actions. We explore design choices that enable post-training with limited robot data and real-time deployment on a robot. We design SLAP as an inverse dynamics model (IDM) that first regresses future semantic latents in a single forward pass, eliminating the need for expensive iterative video denoising during deployment. SLAP then conditions action denoising on the intermediate keys and values cached during semantic latent prediction. We further show that reading out features from intermediate layers of the video transformer and discarding the remaining layers improves both the accuracy and efficiency of action generation. On real-world manipulation tasks with 30 demonstrations per task, SLAP outperforms the vision-language-action model $π_{0.5}$, particularly under out-of-distribution perturbations. On LIBERO-Plus, a challenging out-of-distribution simulation benchmark, SLAP achieves near-state-of-the-art results, matching the performance of Flex-$π$ (joint) while running over twice as fast and using only 1/50 as much robot training data.

**Key findings**

- **Finding**: SLAP 将 WAM 的后训练目标从未来像素改为冻结 DINO 的未来语义潜，单次前向回归语义潜并复用缓存的中间 KV 条件化动作去噪；在每任务 30 条演示的真实操作上优于 π0.5，LIBERO-Plus 上匹配 Flex-π（联合版）而速度超过 2 倍、机器人训练数据仅用其 1/50。
- **Inference**: 像素生成预训练可扩展且提供动力学先验，但对光照与外观等干扰敏感的后训练目标会拖累策略鲁棒性。
- **Recommendation**: 用视频生成模型做控制时可把后训练目标换成语义潜预测并裁掉后续层读中间特征，以兼顾分布外鲁棒与部署效率。

**Key figures**

*Framework - Overview of SLAP. (left) SLAP is a WAM that repurposes a pretrained video model to predict future semantic visual represen- tations (e.g., frozen DINO embeddings) rather than future pixels.*

![Predicting Semantic Latents for Robust and Efficient World-Action Models - framework](res/2612.24777_framework.png)

**Why this ranks #17**: SLAP 把视频生成模型后训练为预测未来 DINO 语义潜变量与动作的逆动力学模型，单次前向完成未来语义潜预测；每任务仅 30 条演示即可在真实操作上超过 π0.5，LIBERO-Plus 上以 1/50 机器人训练数据接近 Flex-π 且速度超两倍。

---

### 18. ST-ICL: Spatiotemporal In-Context Learning from Demonstrations for Robotic Manipulation

**arXiv**: [2612.28200](https://arxiv.org/abs/2612.28200) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, in-context-learning, demonstration-conditioned, robotic-manipulation, temporal-alignment, optical-flow, Xiamen University | **Categories**: cs.RO | **Pages**: 8

**Authors**: Yiding Tian; Yixiang Chen; Shixiong Xu; Changyuan Wen; Hongyuan Yu; Yan Huang

**Affiliation**: Xiamen University; Xiaomi Corporation; University of Chinese Academy of Sciences; FiveAges

**Abstract**

> Adapting robotic manipulation policies to new tasks often requires additional data collection and training. In-context learning allows robots to adapt to new tasks from a single demonstration without task-specific training. However, extracting task-relevant information requires understanding both the temporal structure and spatial content of the demonstration. To address this challenge, we propose ST-ICL, a spatiotemporal in-context learning approach that trains policies to exploit demonstration context during execution. Specifically, Temporal Alignment aligns the current execution stage with relevant demonstration segments, and Motion-Guided Perception highlights motion-relevant regions via optical flow. To evaluate in-context generalization, we introduce RoboCasa-ICL, a benchmark covering novel compositions of seen task components and unseen objects or placement targets. ST-ICL achieves the best performance on both seen and unseen tasks, reaching 28.9% average success on unseen tasks, 7.3 percentage points above the strongest baseline. In real-world Franka Research 3 experiments, it achieves 65.0% success on unseen tasks, outperforming $π_{0.5}$ (42.5%).

**Key findings**

- **Finding**: ST-ICL 以时间对齐匹配当前执行阶段与演示片段，并用光流突出运动相关区域；在自建 RoboCasa-ICL 基准上未见任务平均成功率 28.9%（比最强基线高 7.3 个百分点），真实 Franka Research 3 上达 65.0%，高于 π0.5 的 42.5%。
- **Inference**: 单演示上下文泛化需要同时利用演示的时间结构与空间运动线索，而非仅作整体视觉条件。
- **Recommendation**: 探索单演示适应新任务时可加入阶段级时间对齐与运动引导注意，并用成分新组合的基准检验真正泛化。

**Key figures**

*Framework - Overview of ST-ICL. The policy uses a single demonstration to predict the robot’s next actions. (a) The encoder maps each demonstration chunk to visual, state, and action tokens. (b) Tokens fo*

![ST-ICL: Spatiotemporal In-Context Learning from Demonstrations for Robotic Manipulation - framework](res/2612.28200_framework.png)

*Result - Soft-DTW alignment matrix [pik] between two training episodes of placing bread in a stand mixer bowl, one used as the trajectory (vertical axis) and the other as its demonstration. Each row is*

![ST-ICL: Spatiotemporal In-Context Learning from Demonstrations for Robotic Manipulation - result](res/2612.28200_result.png)

**Why this ranks #18**: ST-ICL 用时间对齐把当前执行阶段匹配到演示片段，并以光流做运动引导感知，从单条演示上下文学习新任务；新基准 RoboCasa-ICL 未见任务平均成功率 28.9%，比最强基线高 7.3 个百分点，真机 Franka 上 65.0% 胜过 π0.5 的 42.5%。

---

### 19. Act, Observe, Evolve: Dynamics-Grounded Real2Sim2Real for Adaptive Deformable Manipulation

**arXiv**: [2612.28265](https://arxiv.org/abs/2612.28265) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, real2sim2real, deformable-manipulation, physics-calibration, agentic-experimentation, world-model, Tsinghua University | **Categories**: cs.CV, cs.LG, cs.RO | **Pages**: 30

**Authors**: Jingchen Nie; Ningyue Wang; Rongjin Zheng; Guangqi Jiang; Yuxuan Xu; Kunqi Xu; Mengdi Xu; Mingyu Ding; Xueyan Zou

**Affiliation**: Tsinghua University; University of North Carolina at Chapel Hill

**Abstract**

> How can robots learn to manipulate complex deformable objects through scalable physical experimentation? Real-world trials are costly and difficult to reproduce, while simulation requires accurate predictions of object responses to new actions. Our key insight is that object dynamics connects physical world modeling and manipulation policy learning. We introduce Act, Observe, Evolve (AOE), a dynamics-grounded Real2Sim2Real framework that enables AI agents to conduct physical experiments across both learning processes. AOE combines structural priors with action-conditioned 4D supervision from real interactions to build reusable simulation assets. Agents test modeling assumptions through recorded action replay and conduct parallel experiments from shared simulation states to refine executable skills and manipulation policies. Real-world feedback drives the co-evolution of models and policies. Measured object responses guide model refinement, while agents revisit challenging decisions in simulation to improve policies. In turn, policy experiments reveal which physical predictions matter most for subsequent decisions, guiding model calibration. In simulated rope routing, agents with physical experimentation tools solve 7 or 8 of 8 development layouts after one revision, while those without solve none. Across four real-world manipulation tasks, one round of deployment feedback raises overall success from 69.2% to 84.6%.

**Key findings**

- **Finding**: AOE 让 AI 智能体用记录动作回放检验物理假设并从共享仿真状态并行实验，在仿真绳索布线中带物理实验工具的智能体一次修正后解出 8 个开发布局中的 7 或 8 个（无工具者全为 0），真实四项变形体操作一轮部署反馈把整体成功率从 69.2% 升到 84.6%。
- **Inference**: 物体动力学同时连接物理世界建模与策略学习，让模型校准与策略改进互为反馈可突破纯仿真或纯真机试错的局限。
- **Recommendation**: 操作变形物体时可用真实交互校准 Real2Sim 资产，并让策略实验反过来指出最需校准的物理预测。

**Key figures**

*Framework - Act, Observe, Evolve. Real interactions calibrate deformable assets (left) for agentic policy learning in simulation (top center). Robot trials (right) provide feedback for model and policy*

![Act, Observe, Evolve: Dynamics-Grounded Real2Sim2Real for Adaptive Deformable Manipulation - framework](res/2612.28265_framework.png)

*Result - Framework overview. Measured robot actions drive Newton rollouts and multi-view RGB-D tracks supervise material identification across representations. The top row shows the 1D, 2D, and 3D a*

![Act, Observe, Evolve: Dynamics-Grounded Real2Sim2Real for Adaptive Deformable Manipulation - result](res/2612.28265_result.png)

**Why this ranks #19**: AOE 以结构性先验加真实交互的动作条件 4D 监督构建可复用仿真资产，让智能体通过回放与并行实验迭代模型与策略；仿真绳索布线一次修正后解出 8 个开发布局中的 7 或 8 个，真实四项任务一轮部署反馈把成功率从 69.2% 提到 84.6%。

---

### 20. URA: Universal Real-World Adaptation for Humanoid Motion Tracking in Minutes

**arXiv**: [2612.29055](https://arxiv.org/abs/2612.29055) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, humanoid, sim-to-real, world-action-value, online-adaptation, motion-tracking, Galbot | **Categories**: cs.RO | **Pages**: 30

**Authors**: Haozhe Jia; Yufan Zhou; Chunlin Peng; Youcheng Fan; Yuan Zhang; Boyu Yue; Haofei Lu; Chenghuai Lin; Yuxuan Ma; Xudong Xu; Jilong Wang; Li Yi

**Affiliation**: Galbot; Shandong University; The University of Hong Kong; Zhongguancun Academy; Shanghai Jiao Tong University

**Abstract**

> Humanoid motion trackers trained in simulation can lose accuracy on real hardware due to dynamics mismatches. We present URA (Universal Real-World Adaptation), which improves existing trackers from minutes of real experience without repeated simulator tuning. Our key idea is to retain dynamics knowledge acquired across humanoid embodiments as a reusable adaptation prior. URA builds on a privilege-free World-Action-Value (WAV) transformer pretrained across 61 humanoids to infer dynamics from proprioceptive history and robot physical descriptors. Limited real rollouts calibrate its world model, and differentiable imagined rollouts improve both its own actor and independently trained trackers, including GEAR-SONIC and ScaleBFM. On a healthy and an aged Unitree-G1, 5-10 minutes of rollouts reduce global tracking error on held-out motions by 5-21% across all 12 settings. Even calibration on a single walk improves other motions, demonstrating that physical experience can benefit a broader motion repertoire. A challenging dance specialist also benefits: four minutes of rollouts reduce global tracking error by 69%, addressing a remaining deployment gap without returning to a physics simulator. In simulation, URA recovers failing aerial skills, adapts to unseen humanoids, and outperforms a single-robot world model. Together, these results demonstrate data-efficient real-world improvement of both generalist and specialist humanoid trackers.

**Key findings**

- **Finding**: URA 的世界-动作-价值 Transformer 跨 61 个人形与约 8,000 小时重定向运动数据预训练，在健康与老化 Unitree-G1 上仅 5-10 分钟真机 rollout 即让全部 12 个设置的留出动作全局跟踪误差降低 5-21%，舞蹈专家仅 4 分钟 rollout 降误差 69%。
- **Inference**: 跨具身预训练获得的动力学先验可作为可复用适配先验，使真机校准无需反复调试物理仿真器。
- **Recommendation**: 人形动作跟踪器上真机时可先用少量在线 rollout 校准世界模型并做可微想象微调，再检验跨动作泛化。

**Key figures**

*Framework - Pretrained across embodiments, URA adapts humanoid motion trackers to real hardware in minutes. Top: one privilege-free World–Action–Value (WAV) model is pretrained across 61 humanoids (a sel*

![URA: Universal Real-World Adaptation for Humanoid Motion Tracking in Minutes - framework](res/2612.29055_framework.png)

*Result - Overview of URA. (a) The world model and policy are roles of one sequence transformer (WAV), and the value head reads its history encoding. WAV is conditioned on the dimensionless physical de*

![URA: Universal Real-World Adaptation for Humanoid Motion Tracking in Minutes - result](res/2612.29055_result.png)

**Why this ranks #20**: URA 基于跨 61 个人形预训练的无特权 World-Action-Value Transformer，用有限真机 rollout 校准世界模型并以可微想象 rollout 改进跟踪器；健康与老化 Unitree-G1 上 5-10 分钟 rollout 在全部 12 个设置降低全局跟踪误差 5-21%。

---

### 21. TacFRS: Plug-in Flow Reversal for High-Frequency Tactile Revision of VLA Models

**arXiv**: [2612.30045](https://arxiv.org/abs/2612.30045) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, vision-language-action, tactile-feedback, flow-reversal, high-frequency-control, plug-in, Tsinghua University | **Categories**: cs.RO | **Pages**: 31

**Authors**: Chaoyi Liu; Kaiyue Chen; Junlai Li; Rongxuan Zhang; Tianjian Xu; Qin Huang; Hao Su; Rui Chen; Jing Xu

**Affiliation**: Tsinghua University; Xi’an Jiaotong-Liverpool University; Shanghai Jiao Tong University; Sudo AI; Huazhong University of Science and Technology

**Abstract**

> Vision-language-action (VLA) models offer strong behavioral priors for robotic manipulation, but contact-rich tasks demand rapid feedback that infrequent visual policy updates cannot readily provide. We introduce Tactile Flow Reversal Steering (TacFRS), a lightweight framework that equips pretrained flow-based VLAs with high-frequency tactile action correction while keeping the base policy frozen. TacFRS uses finite-step flow reversal as an action encoding mechanism, mapping predicted action chunks into observation-conditioned structured noise. This representation connects a slow VLA to a fast tactile-conditioned decoder through an asymmetric encoding--decoding architecture. Using this representation, the latest tactile observations, and proprioception, the decoder revises each action between base-policy updates without requiring the VLA to learn a new latent action space. To preserve pretrained behavior while enabling contact-dependent adaptation, we introduce tactile-gated supervision that interpolates between base-policy actions and expert demonstrations according to tactile deviation from a contact-free reference, together with conditional flow matching and endpoint reconstruction objectives. Across four real-world single-arm and bimanual manipulation tasks, TacFRS improves every evaluated task for both backbones, increasing average success from 28.75% to 41.25% for SmolVLA and from 53.75% to 67.50% for $π_{0.5}$. Offline analyses further show that low tactile deviations leave base-policy actions nearly unchanged, whereas high deviations induce larger corrections that reduce ground-truth action error on average.

**Key findings**

- **Finding**: TacFRS 通过有限步 flow reversal 把冻结 VLA 预测的动作块映射为观测条件结构化噪声，由轻量触觉解码器结合触觉历史与本体感知在基础策略更新之间修订每个动作，四个真实单臂与双臂任务上把 SmolVLA 平均成功率从 28.75% 提到 41.25%、π0.5 从 53.75% 提到 67.50%。
- **Inference**: 稀疏的视觉策略更新难以满足接触密集任务的快速反馈需求，无需重训 VLA 的触觉旁路可在不破坏预训练行为的前提下补足高频修正。
- **Recommendation**: 已有流匹配 VLA 的接触任务可外挂流反转加触觉门控解码器，并只在触觉偏离无接触参考时施加较大修正。

**Key figures**

*Framework - Overview of TacFRS. Flow reversal encodes a frozen VLA’s predicted actions into struc- tured noise, which a tactile-conditioned decoder uses for high-frequency action revision. The inser- ti*

![TacFRS: Plug-in Flow Reversal for High-Frequency Tactile Revision of VLA Models - framework](res/2612.30045_framework.png)

*Result - TacFRS architecture and execution. (a) VLA flow reversal produces structured noise for tactile revision. (b) A Transformer decoder combines tactile-history features and robot state to genera*

![TacFRS: Plug-in Flow Reversal for High-Frequency Tactile Revision of VLA Models - result](res/2612.30045_result.png)

**Why this ranks #21**: TacFRS 用有限步流反转把冻结 VLA 的预测动作编码为结构化噪声，再由触觉条件解码器在两次基础策略更新间高频修正；四个真实单臂与双臂任务上 SmolVLA 平均成功率 28.75%→41.25%、π0.5 53.75%→67.50%。

---

### 22. RoLT: Robot Learning with Text

**arXiv**: [2612.30082](https://arxiv.org/abs/2612.30082) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, vlm, text-action, sparse-actions, real-time-control, robot-manipulation, Meta | **Categories**: cs.AI, cs.RO | **Pages**: 14

**Authors**: Zhipeng Cai; Shugao Ma; Xitong Yang; Beibei Liu; Sizhe An; Robert Wang; Jakob Julian Engel

**Affiliation**: Meta

**Abstract**

> Language models achieve impressive general intelligence leveraging universal text supervisions and large scale training. However, direct robot learning with text is still considered sub-optimal. State-of-the-art (SOTA) relies on vision language action models (VLAs) with extra architectures/losses not compatible with standard vision language model (VLM) training. This work rethinks the necessity of VLAs and proposes RoLT, a surprisingly simple and strong method for robot learning with text. We reveal two bottlenecks for text-based approaches: 1) Model task-irrelevant details with text hurts performance. 2) Consume single time-step inputs is sub-optimal. RoLT solves them by: 1) Predicting sparse Ramer-Douglas-Peucker actions. 2) Using 2 time-step visual inputs. With standard VLM training, RoLT achieves 99.1%, 88.9% and 61.0% success rates on LIBERO, RoboTwin 2.0 and RoboCasa-GR1, outperforming SOTA VLAs with similar or more training budgets. Leveraging standard LLM acceleration techniques and a simple plan-while-execute strategy, RoLT fully removes robot idle time, achieving max control rates (15-20 Hz) on all three benchmarks.

**Key findings**

- **Finding**: RoLT 直接用标准 VLM 训练预测稀疏 Ramer-Douglas-Peucker 文本动作并喂入两时间步图像，在 LIBERO、RoboTwin 2.0、RoboCasa-GR1 上分别达到 99.1%、88.9%、61.0% 成功率，借助 LLM 加速与 plan-while-execute 达成三个基准 15-20 Hz 控制频率。
- **Inference**: 预测任务无关的密集文本细节会伤害文本式机器人学习，用稀疏动作表示加多步输入即可无需专用动作头达到 SOTA。
- **Recommendation**: 若团队已熟悉标准 VLM 训练栈，可先试文本稀疏动作方案而非引入额外 VLA 架构与损失。

**Key figures**

*Framework - Robot Learning with Text (RoLT). (a) RoLT learns to predict robot actions as plain text using standard VLMs. No complex VLA designs such as special action tokens or action heads are required.*

![RoLT: Robot Learning with Text - framework](res/2612.30082_framework.png)

*Result - RoLT pipeline. Given the input images and the task prompt, RoLT simply trains a standard VLM to predict robot actions as plain text. Instead of predicting dense actions, RoLT represents actio*

![RoLT: Robot Learning with Text - result](res/2612.30082_result.png)

**Why this ranks #22**: RoLT 直接用标准 VLM 以文本预测稀疏 Ramer-Douglas-Peucker 动作并输入两个时间步视觉；LIBERO 99.1%、RoboTwin 2.0 88.9%、RoboCasa-GR1 61.0%，配合计划-执行并行达到 15-20 Hz 控制频率且消除机器人空闲时间。

---

### 23. When to Observe Again: Adaptive Execution Horizons for World Action Models

**arXiv**: [2612.24268](https://arxiv.org/abs/2612.24268) | **Score**: 8.1 (relevance 9 x 0.7 + quality 6 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, world-action-model, execution-horizon, attention-analysis, training-free, adaptive-control, Tsinghua Shenzhen International Graduate | **Categories**: cs.RO | **Pages**: 21

**Authors**: Xinyu Shao; Xiu Li

**Affiliation**: Tsinghua Shenzhen International Graduate School, Tsinghua University

**Abstract**

> World Action Models (WAMs) jointly generate robot actions and imagined visual futures. Each generated chunk leaves one decision open: when should the robot observe again? Our analysis of Motus reveals that mean per-token attention density decreases for observed visual tokens and increases for imagined-future tokens along a chunk. The log-ratio of these densities varies across planning decisions, even at the same action position. We introduce WM-Horizon (WMH), a training-free method that uses this relative attention sequence to adapt each chunk's execution horizon, reusing policy attention already available at inference time. We evaluate WMH using Motus on RoboTwin and Cosmos-Policy on RoboCasa, alongside three real robot manipulation tasks using a shared Motus policy. Compared with Fixed-16, WMH increases success from 80.53% to 89.22% on RoboTwin and from 67.50% to 75.25% on RoboCasa, where it also reduces policy invocations by 29.5%. In real robot experiments, WMH succeeds in 51 of 60 trials, compared with 37 for Fixed-16. Together, these results demonstrate that relative attention provides a signal for selecting when a robot should stop executing and observe again.

**Key findings**

- **Finding**: WMH 复用推理期已有的相对注意力序列自适应选择动作块执行时域，在 RoboTwin 上相比 Fixed-16 将成功率从 80.53% 升至 89.22%，RoboCasa 上从 67.50% 升至 75.25% 同时减少 29.5% 策略调用，真机 60 次试验成功 51 次而 Fixed-16 为 37 次。
- **Inference**: 动作查询对已观测与想象未来视觉 token 的注意力密度比携带了何时应停止执行并重新观测的信号，且随规划决策变化。
- **Recommendation**: 使用 World Action Model 控制时可将注意力对数比作为免费的自适应执行时域判据，无需重新训练策略。

**Key figures**

*Framework - Effect of the execution horizon on task success in RoboTwin. Each curve represents one of eight selected tasks eval- uated at H ∈{4, 8, 12, 16}. Red stars mark all tested horizons at which e*

![When to Observe Again: Adaptive Execution Horizons for World Action Models - framework](res/2612.24268_framework.png)

*Result - WM-Horizon overview. A WAM jointly generates actions and imagined visual futures. Ci, Fi denote observed-token and imagined-token mean per-token attention densities. Their layer-averaged log*

![When to Observe Again: Adaptive Execution Horizons for World Action Models - result](res/2612.24268_result.png)

**Why this ranks #23**: WMH 训练无关地利用 Motus 中观测 token 与想象未来 token 的平均注意力密度对数比，动态调节每个动作块的执行时域；RoboTwin 上比 Fixed-16 把成功率从 80.53% 提到 89.22%，RoboCasa 从 67.50% 提到 75.25% 且策略调用减 29.5%。

---

### 24. SkillGEM: Agentic Skill Discovery through Action-Effect Mining - A Case Study on Real-World Robot Garment Manipulation

**arXiv**: [2612.25417](https://arxiv.org/abs/2612.25417) | **Score**: 8.1 (relevance 9 x 0.7 + quality 6 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, skill-discovery, deformable-manipulation, vision-language-agent, action-effect-mining, real-world-robot, National University of Singapore | **Categories**: cs.RO | **Pages**: 22

**Authors**: Jieao Shi; Yudi Lin; Chongkai Gao; Yoonchang Sung; Lin Shao

**Affiliation**: National University of Singapore; Nanyang Technological University; RoboScience

**Abstract**

> Recent advances in vision-language agents have enabled strong zero-shot performance on semantically grounded robot manipulation tasks, such as long-horizon pick-and-place tasks. However, their effectiveness remains limited in more complex tasks like real-world garment unfolding, where severe self-occlusion and complex deformable dynamics lead to inefficient exploration and low success rates. To address these challenges, we present SkillGEM, a framework for Generalizable Skill Discovery through Action-Effect Mining (GEM). It discovers and consolidates reusable manipulation skills from an agent's own zero-shot garment unfolding experience. Our key insight is to identify transitions with discrepancies between the agent's stated intentions and observed outcomes, then consolidate them into reusable observation-conditioned manipulation skills after assessing their capability to solve previously encountered challenging observations. Real-world garment unfolding experiments demonstrate that SkillGEM largely improves task success rates and expands the range of challenging configurations the agent can resolve. With the skill library frozen after acquisition on a single source T-shirt, SkillGEM achieves a 93.3% unfolding success rate on seven unseen T-shirts, compared with 52.4% for the zero-shot base agent.

**Key findings**

- **Finding**: SkillGEM 挖掘代理声明意图与实际观测效果之间的不一致转移并按其对反复失败观测的解决能力巩固为观测条件技能，在单件源 T 恤上获取技能库后冻结，于七件未见 T 恤上达到 93.3% 展开成功率，而零样本基座代理为 52.4%。
- **Inference**: 真实衣物操作中自遮挡与可变形动力学导致探索低效，从意外交互中提炼技能比继续提示工程更有效。
- **Recommendation**: 长时程可变形操作可考虑从智能体自身失败轨迹挖掘可复用技能，并检验技能库在未见物体与配置上的泛化。

**Key figures**

*Framework - SkillGEM turns surprising interactions into reusable skills. (a) The agent intends a local fix (blue), pulling a sleeve cuff outward, but the far side of the*

![SkillGEM: Agentic Skill Discovery through Action-Effect Mining - A Case Study on Real-World Robot Garment Manipulation - framework](res/2612.25417_framework.png)

*Result - The real-world garment unfolding task in this paper. A representative execution sequence showing a crumpled T-shirt (left), eight successive robot manipulations (middle), and the final unfol*

![SkillGEM: Agentic Skill Discovery through Action-Effect Mining - A Case Study on Real-World Robot Garment Manipulation - result](res/2612.25417_result.png)

**Why this ranks #24**: SkillGEM 从代理自身零样本折叠衣物经验中挖掘意图与观测结果的落差并固化为可复用观测条件技能；在单件源 T 恤获取并冻结技能库后，对七件未见 T 恤折叠成功率 93.3%，远超零样本基座代理的 52.4%。

---

### 25. Unsupervised Discovery of Kinematics-Regularized Action Abstractions for Robotic Manipulation

**arXiv**: [2612.28315](https://arxiv.org/abs/2612.28315) | **Score**: 8.1 (relevance 9 x 0.7 + quality 6 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, skill-discovery, variational-inference, mixture-of-experts, unsupervised-segmentation, long-horizon-manipulation, School of Mechanical Engineering | **Categories**: cs.RO | **Pages**: 12

**Authors**: Weiyuan Liu; Zhexi Wen; Zhi Hou; Bing Han; Zelin Nie; Zhibin Zhao; Xuefeng Chen

**Affiliation**: School of Mechanical Engineering, Xi’an Jiaotong University; ACE Robotics

**Abstract**

> Robots can perform increasingly diverse manipulation tasks, yet bridging short action chunks and whole processes for long-horizon execution remains challenging. In this work, we propose a variational framework for the unsupervised discovery of action abstractions from unsegmented demonstrations. Our central insight is that an effective action abstraction should capture a manipulation segment that is both learnable by the action policy and consistent in its local kinematic process. To realize this, we jointly infer variable-length skill segments and assignments by coupling action reconstruction with shared motion templates. These discovered abstractions in turn supervise specialized action experts and a causal router, enabling adaptive, coherent skill execution across long horizons. On RoboTwin, our method discovers four reusable skills, each parameterized by a 65M-parameter MLP expert, achieving a 90.7% average success rate. Real-robot evaluations across four tasks further yield a 79.5% mean success rate, outperforming $π_{0.5}$ by 14.5 percentage points while enabling multi-stage towel manipulation and few-shot cross-task adaptation.

**Key findings**

- **Finding**: 该方法在 RoboTwin 上自动发现 4 个可复用技能（每个为 65M 参数 MLP 专家）并取得 90.7% 平均成功率，真实机器人四项任务平均成功率 79.5%，比 π0.5 高 14.5 个百分点，且支持多阶段毛巾操作与少样本跨任务适配。
- **Inference**: 语义技能与运动策略并非一一对应，按运动学一致性变分分割演示比按语义标签划分更能避免专家间的梯度干扰。
- **Recommendation**: 长时程操作可用未分段演示的无监督技能发现替代启发式预分段或语义聚类，并让因果路由在测试期组合技能。

**Key figures**

*Framework - Non-unique mapping between semantic skills and manipulation strategies: one semantic skill maps to diverse manipulation strategies (top), while different skills may share*

![Unsupervised Discovery of Kinematics-Regularized Action Abstractions for Robotic Manipulation - framework](res/2612.28315_framework.png)

*Result - provides an overview of our method. We apply this variational construction in two stages. Initial discovery replaces pθ and ρϕ with a discovery predictor pψ and a fixed temporal-continuity prio*

![Unsupervised Discovery of Kinematics-Regularized Action Abstractions for Robotic Manipulation - result](res/2612.28315_result.png)

**Why this ranks #25**: 该工作用变分框架从未分段演示中无监督发现变长技能段与专家分配，以动作重建耦合共享运动模板，再用专门动作专家与因果路由器执行；RoboTwin 发现 4 项技能达 90.7% 平均成功率，真机 79.5% 高于 π0.5 14.5 个百分点。

---

### 26. Where Does Cluttered Manipulation Stand? A Six-Paradigm SOTA Audit on FetchBench++

**arXiv**: [2612.25782](https://arxiv.org/abs/2612.25782) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, benchmark, cluttered-manipulation, motion-planning, grasp-generation, computer-use-agent, IRMV Lab | **Categories**: cs.RO | **Pages**: 19

**Authors**: Yixuan Zhou; Tianyu Huang; Hesheng Wang

**Affiliation**: IRMV Lab, Shanghai Jiao Tong University

**Abstract**

> How reliably can robots retrieve objects from cluttered shelves, drawers, and deep bins without collisions? We audit six manipulation paradigms on 52 FetchBench tasks in 74 runs, including 64 open-source runs on NVIDIA GeForce RTX 4090 GPUs and 10 local runs (five pairs) with computer-use agents powered by two cloud model families. We measure strictly collision-free retrieval (StrictCF) using exact triangle-mesh checks with FCL. With partial point clouds and no ground-truth grasps, the best open-source modular pipeline, GraspGen + VAMP RRT-Connect, solves 21.2% of tasks (11/52). Given oracle grasps, OMPL RRT-Connect leads on exact meshes at 63.5% (33/52). On partial point clouds, Neural MP (30.8%), OMPL (28.8%), and VAMP (26.9%) differ by at most two tasks. With OMPL held fixed, VN-EdgeGraspNet leads 6-DoF grasp generation on exact meshes (48.1%) and ties EdgeGraspNet on partial point clouds (17.3%). Under occlusion, three GraspNet-1Billion detectors score 7.7% to 13.5%. Three zero-shot vision-language-action models score 0.0%, while Fast-RUA-4B and Fast-RUA-9B each reach 15.4% (8/52) with VAMP. Computer-use agents relying on Cartesian GUI clicks alone achieve 0.0% to 3.8% and solve none of 22 shelf tasks. Adding depth-based pregrasp poses, lateral alignment, and VAMP planning raises gpt-6.3-astra's StrictCF score from 3.8% to 25.0% (13/52, including 6/22 shelf tasks) via Codex CLI. With streaming Freefall, the same model scores 42.3% under the original protocol but only 13.5% under StrictCF, a gap of 28.8 percentage points. DeepSeek-V4.1-Flash reaches 9.6% StrictCF with maximum reasoning and no time cap, versus 0.0% with low reasoning and a 300 s cap. These results suggest combining closed-loop control with semantic and geometric planning and local contact skills. We release FetchBench++, our drop-free 35 N MuJoCo evaluation stack, and a signed public leaderboard.

**Key findings**

- **Finding**: 该审计覆盖 52 个任务与 74 次运行（64 次 RTX 4090 开源运行加 10 次本地运行），用 FCL 精确三角网格判定严格无碰撞成功率；部分点云下最佳开源流水线 GraspGen+VAMP RRT-Connect 解 21.2%（11/52），oracle 抓取下 OMPL RRT-Connect 为 63.5%（33/52），三个零样本 VLA 均为 0.0%。
- **Inference**: 杂乱取物失败主要来自规划、几何抓取与局部接触技能的耦合缺口，单靠大模型语义规划或 GUI 点击难以可靠解决（仅靠 GUI 点击型代理 0.0%-3.8%，22 个货架任务全失败）。
- **Recommendation**: 评测杂乱操作应采用严格三角网格无碰撞口径并组合闭环控制、语义几何规划与局部接触技能，可用 FetchBench++ 与公开榜单做可复现对比。

**Key figures**

*Framework - 2026 six-paradigm SOTA landscape on FetchBench++ (v2.1.0, 52 fixed tasks, MuJoCo 35 N, 0/52 settling drops). Comparing Original Protocol (z ∧x ∧e, slate) against exact-mesh StrictCF (teal) e*

![Where Does Cluttered Manipulation Stand? A Six-Paradigm SOTA Audit on FetchBench++ - framework](res/2612.25782_framework.png)

*Result - Track A motion planning audit (v2.1.0). (a) Speed–accuracy Pareto frontier across Exact-Mesh (filled) and Partial-PC (hollow, dashed connectors); OMPL RRT-Connect leads Exact-Mesh (63.5%) wh*

![Where Does Cluttered Manipulation Stand? A Six-Paradigm SOTA Audit on FetchBench++ - result](res/2612.25782_result.png)

**Why this ranks #26**: FetchBench++ 审计六大操作范式在 52 个 FetchBench 杂乱取物任务上的表现；无真值抓取时最佳开源模块化流水线 GraspGen+VAMP RRT-Connect 仅解 21.2%（11/52），三个零样本 VLA 为 0.0%，而 Fast-RUA-4B/9B 各达 15.4%（8/52）。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- world_embodied axis final count: 26
- Wild-cards in this axis: 0
- Figure assets: 2026-12-21/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-21_world_embodied_entry.md`.
