# Mine Arxiv Daily Digest - 2026-12-14 (具身智能与世界模型 Axis, 26 papers)

**Generated**: 2026-12-14 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-11 (announced 2026-12-14 01:00 UTC)

**Batch window**: 2026-12-07T19:00:00Z .. 2026-12-11T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: world_embodied (26 papers, base 18, cap 35)

**Directions**: world_model (9), embodied (17)

**Selection**: 26 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 世界模型、学习型模拟器与具身智能，含移动操作、人形控制、触觉反射、VLA 策略与真机部署

**Wild-card**: 0 篇 —— world_model 65 篇、embodied 261 篇够格候选都远超本轴 26 个席位，本轴没有启用任何补位名额；超基准的 8 个名额来自两格 rel≥9 供给本身超基准。

本轴 26 篇超基准 18 八篇，未撞到上限 35：world_model 9 篇（基准 7，超 2）、embodied 17 篇（基准 11，超 6）。两格的 rel≥9 供给（9 与 17）本身就分别超基准 2 与 6，且全部入选；多出的名额由本轴自身的富余量吸收，没有转给其他轴，也没有任何 rel≥9 因配额落选。

---

## 世界模型与学习型模拟器 · `world_model` (9 papers)

9 篇全部 rel≥9，主线是「世界模型要自己摸清隐藏物理，并把状态与记忆显式化」。守恒与接触：CoMo-WM 把动量守恒写成硬结构约束，未见质量比的质量跟踪单调性做到 ρ=1.00；MT-RWM 显式预测足端接触，四足策略只用 4 million 次仿真交互就超过用 200 million 次交互的 PPO 基线。适配与泛化：JaCA 用模型自身的雅可比反推隐藏质量与摩擦，2 次与 4 次交互即取得 58.2% 与 60.5% 的规划成功率；DejaWorld 靠上下文检索跨本体共享模型，高 2.60 dB PSNR。记忆：WorldMemory 用一份记忆兼顾回溯与预测，四个真实任务平均 70.83%，领先最强基线 30 个点；BodyFutures 让模型预测自身剩余能力，FAC 与实测扭矩权限在 68,921 个状态上相关 ρ=0.847。

### 1. CoMo-WM: Conservation-Structured Hybrid World Models for Free-Floating Coupled Manipulation

**arXiv**: [2612.14830](https://arxiv.org/abs/2612.14830) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, free-floating-manipulation, momentum-conservation, hybrid-world-model, inertia-identification, Astroup Lab | **Categories**: cs.RO | **Pages**: 13

**Authors**: Zizhe Wang; Jia Deng; Yunjian Zhang; Mengyi Yan

**Affiliation**: Astroup Lab; University of Chinese Academy of Sciences; Shandong University

**Abstract**

> Most learned world models assume a fixed base and frictional surfaces. In free-floating coupled manipulation (orbital servicing, underwater ROVs, and aerial manipulators), arm motion drives non-holonomic base recoil via momentum conservation, while slight bumps can eject floating targets. Unstructured models and soft penalties accumulate horizon drift and degrade on out-of-distribution (OOD) mass ratios, whereas smooth physics networks struggle with contact impulses. We present CoMo-WM, a conservation-structured hybrid world model on $SE(3) \times \mathfrak{se}(3)^*$ combining coadjoint Strang splitting, a compact-support Newton's Third Law impulse gate, an SPD Schur-complement manipulator inertia, and Differentiable In-Context Conservation Least-Squares (IC-CLS) for label-free base inertia estimation. Across three MuJoCo/MJX domains and a full-CAD NASA CALIPSO + Kinova Gen3 benchmark with four unseen targets, CoMo-WM beats black-box, soft-penalty, and Deep Lagrangian baselines, tracks unseen mass ratios monotonically ($ρ= 1.00$), and extracts a >1 kHz learned Generalized Jacobian controller (CoMo-GJM) matching a fair CAD oracle on SpaceCapture and doubling OOD NASA capture SR over uncoupled GJM.

**Key findings**

- **Finding**: CoMo-WM 在 MuJoCo/MJX 三个域与 NASA CALIPSO + Kinova Gen3 全 CAD 基准上，把未见质量比的质量跟踪单调性做到 ρ=1.00，并从中抽出 >1 kHz 的 CoMo-GJM 控制器。
- **Inference**: 把动量守恒写成硬结构约束，比软惩罚网络更能在自由基座场景下抑制时域漂移并扛住 OOD 质量比。
- **Recommendation**: 做轨道/水下 ROV 类自由漂浮操作时，优先用守恒结构混合模型，并用 CAD oracle 对照检查基座惯量估计。

**Key figures**

*Framework - Free-floating capture under 2.5×-lighter OOD base coupling. On an unseen 16 kg NASA CALIPSO bus with a Kinova Gen3 arm and Robotiq 2F-85 grip- per, BLACKBOX-MLP+MPPI mispredicts base recoil*

![CoMo-WM: Conservation-Structured Hybrid World Models for Free-Floating Coupled Manipulation - framework](res/2612.14830_framework.png)

*Result - Overview of CoMo-WM. (1) Label-Free Physics ID: A unit-mass parallel-axis arm network (marm ≡1) feeds closed-form IC-CLS to estimate unknown base inertia ˆθb = ( ˆmb, ˆIb) without mass label*

![CoMo-WM: Conservation-Structured Hybrid World Models for Free-Floating Coupled Manipulation - result](res/2612.14830_result.png)

**Why this ranks #1**: 自由漂浮耦合操作中机械臂运动会通过动量守恒引发基座反冲，CoMo-WM 在 SE(3)×se(3)* 上用 coadjoint Strang 分裂与紧支撑牛顿第三定律冲量门建模，并在 MuJoCo/MJX 三个域与 NASA CALIPSO + Kinova Gen3 全 CAD 基准上把未见质量比的跟踪单调性做到 ρ=1.00。

---

### 2. MT-RWM: A Multi-Terrain Robotic World Model for Sample-Efficient Training of Quadrupedal Locomotion Policies

**arXiv**: [2612.14899](https://arxiv.org/abs/2612.14899) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, quadrupedal-locomotion, terrain-encoder, contact-correction, sample-efficiency, South China University of Technology | **Categories**: cs.AI, cs.RO | **Pages**: 12

**Authors**: Yifan Liu; Fangyi Dai; Shiyuan Wang; Jiacai Wang; Changxin Huang; Yang Cong

**Affiliation**: South China University of Technology; Shenzhen University

**Abstract**

> Robotic world models can reduce the physics-simulator interactions and time required to train quadrupedal locomotion policies. However, learning accurate world models across diverse terrains remains challenging because of diverse contact dynamics. Terrain geometry also changes foot contact timing, making abrupt joint-velocity changes at touchdown difficult to predict. To address these challenges, this paper presents the Multi-Terrain Robotic World Model (MT-RWM) and an associated policy training framework. MT-RWM comprises a variational autoencoder-based terrain geometry encoder, the Action-Query-Based Primary World Model (AQPWM), and the World Model Local Corrector (WMLC). AQPWM combines encoded terrain representation with recent state-action history through a causal Transformer encoder and an action-query decoder to predict the next robot state, foot contacts, and terrain latent. WMLC then corrects the initial predicted state to improve consistency with foot contact constraints. We further develop the training framework for proprioceptive locomotion policies by integrating MT-RWM, Proximal Policy Optimization (PPO), and the teacher-student framework. Results show that MT-RWM achieves the lowest prediction error among the evaluated baselines and substantially reduces the physics-simulator interactions required for policy training. In real-world experiments, the resulting policy, trained with only 4 million physics-simulator interactions, achieves better control performance than a PPO baseline trained with 200 million interactions.

**Key findings**

- **Finding**: MT-RWM 在评估基线中预测误差最低，训练出的四足策略只用 4 million 次物理仿真交互，真实多地形上的前向速度跟踪误差优于 200 million 次交互的 PPO 基线。
- **Inference**: 把地形几何作为独立潜变量并显式预测足端接触，才能在触地瞬间的关节速度突变上不丢信息。
- **Recommendation**: 训四足多地形策略时先用世界模型替代大部分仿真交互，再补一层接触一致性投影修正。

**Key figures**

*Framework - Illustration of prediction errors around foot-terrain contact transitions.*

![MT-RWM: A Multi-Terrain Robotic World Model for Sample-Efficient Training of Quadrupedal Locomotion Policies - framework](res/2612.14899_framework.png)

*Result - Overview of the proposed MT-RWM and world-model-based policy training framework*

![MT-RWM: A Multi-Terrain Robotic World Model for Sample-Efficient Training of Quadrupedal Locomotion Policies - result](res/2612.14899_result.png)

**Why this ranks #2**: MT-RWM 用 VAE 地形几何编码器加因果 Transformer 的动作查询解码器预测下一状态、足端接触与地形潜变量，再用投影式 WMLC 修正接触切换处的预测误差；其策略仅用 4 million 次物理仿真交互训练，就在真实多地形上超过用 200 million 次交互的 PPO 基线。

---

### 3. DejaWorld: Scaling Action-Conditioned World Models through In-Context Dynamics Grounding

**arXiv**: [2612.15199](https://arxiv.org/abs/2612.15199) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, action-conditioned-video, in-context-learning, heterogeneous-robots, test-time-adaptation, UMass Amherst | **Categories**: cs.CV, cs.RO | **Pages**: 26

**Authors**: Zheng Cao; Yuncong Yang; Jiaben Chen; Kushaan Naskar; Haoyu Zhen; Chuang Gan

**Affiliation**: UMass Amherst

**Abstract**

> Scaling action-conditioned world models across robots and environments requires interpreting what actions mean in each setup. The same numerical command can produce different visual consequences across embodiments, camera configurations, and control conventions, complicating both learning from heterogeneous robot data and adaptation to unfamiliar setups. We introduce DejaWorld, a framework for training and adapting action-conditioned video world models through in-context dynamics grounding. During training, DejaWorld learns to select relevant video-action examples from each query's setup and use them as context for prediction, enabling a shared model to learn across heterogeneous robot data. At inference time, the same mechanism enables in-context adaptation to unseen setups without parameter updates or dedicated calibration. Experiments show that prediction quality improves as experience accumulates during deployment. Policy experiments further show that DejaWorld improves task success by enabling a GPT-based vision-language policy to preview the visual consequences of candidate actions before deciding which to execute. DejaWorld thus extends world-model scaling beyond training, turning accumulated experience into more accurate predictions and better robot decisions.

**Key findings**

- **Finding**: 在 AnchorZ 真实机器人集上，DejaWorld 相比始终读取最近 8 段的 Recent-8 基线最高提升 2.60 dB PSNR，全部评测共 1,485 条查询。
- **Inference**: 动作的视觉语义是 setups 相关的，把上下文选择做成可学习的检索器就能同时解决跨本体训练与零样本适配。
- **Recommendation**: 做动作条件视频世界模型时，把上下文选择器单独训练并冻结，再在部署期持续往经验库追加片段。

**Key figures**

*Framework - DejaWorld scales with experience at both training and test time. (a) Training-time scaling: one model learns from heterogeneous recordings of any robot, camera, and action convention. (b) Te*

![DejaWorld: Scaling Action-Conditioned World Models through In-Context Dynamics Grounding - framework](res/2612.15199_framework.png)

**Why this ranks #3**: DejaWorld 让动作条件视频世界模型在训练与推理时都从经验库检索同设定的视频-动作片段作为上下文，跨本体共享一个模型；在 AnchorZ 真实机器人集上比固定取最近 8 段的基线高最多 2.60 dB PSNR，评测覆盖 1,485 条查询。

---

### 4. The Answer Lies Within: Inferring Hidden Physics from a World Model's Own Jacobian

**arXiv**: [2612.16033](https://arxiv.org/abs/2612.16033) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, hidden-physics, world-model-jacobian, closed-form-estimation, planning-adaptation, South China University of Technology | **Categories**: cs.AI, cs.CV | **Pages**: 34

**Authors**: Chenxu Zhang; Yirui Yuan; Chenyang Zheng; Wolin Liang; Chen Li; Zhanpeng Jin; Yang Gao

**Affiliation**: South China University of Technology; Tianjin University of Technology

**Abstract**

> Latent world models plan by predicting action outcomes, but in a new environment, physical properties such as mass and friction cannot be read from images, and predictions degrade. Existing adaptation methods can raise planning success without reliably using evidence from the current environment. We ask what a world model lacks. Analyzing trained models, we find that it lacks conditions, not laws: adjusting only the environment condition of a frozen predictor is comparable to retraining it and recovers the error reduction obtained with the true physical parameters, and the model's own local response to the condition indicates how to correct it. JaCA uses the model's Jacobian with respect to an environment latent to turn each prediction residual into a linear constraint, aggregates the constraints into a closed-form Gaussian estimate, and conditions the full nonlinear predictor on it. Training through this inference shapes the model's sensitivities for identification, without a separate context encoder or physical labels. The resulting adaptation is order-invariant and improves as evidence accumulates. Across Reacher, Two-Puck, PushT, and PointMaze, JaCA reaches mean planning success of 58.2% and 60.5% with two and four interactions, exceeding the strongest baseline by 7.9 and 9.6 points, respectively. With four interactions on Reacher, it recovers 96.6% of the prediction gain available with known physics.

**Key findings**

- **Finding**: JaCA 在 Reacher、Two-Puck、PushT、PointMaze 上用 2 次与 4 次交互取得 58.2% 与 60.5% 的平均规划成功率，分别超过最强基线 7.9 与 9.6 个点。
- **Inference**: 世界模型缺的是环境条件而不是物理规律，因此可以直接用模型自身的局部响应反推隐藏质量与摩擦。
- **Recommendation**: 换到新环境做少样本适配时，先用模型对环境潜变量的雅可比做闭式估计，而不是训练额外上下文编码器。

**Key figures**

*Framework - Adaptation as physical inference. Visually identical environments can differ in hidden physics, such as the centre of mass. JaCA reads each interaction through the world model’s own Jacobian*

![The Answer Lies Within: Inferring Hidden Physics from a World Model's Own Jacobian - framework](res/2612.16033_framework.png)

*Result - b compares two error fractions: the error re- moved by fitting the condition directly (horizontal axis) and the error explained through the model’s own local Jacobian (vertical axis). On LeWM,*

![The Answer Lies Within: Inferring Hidden Physics from a World Model's Own Jacobian - result](res/2612.16033_result.png)

**Why this ranks #4**: JaCA 把世界模型自身对环境条件的雅可比当作物理推断通道，把每次交互残差转成线性约束并闭式聚合为高斯估计，再条件化非线性预测器；在 Reacher、Two-Puck、PushT、PointMaze 上用 2 次与 4 次交互即达 58.2% 与 60.5% 的平均规划成功率。

---

### 5. Mitigating Feature Suppression in JEPA through Temporal Discrimination and Difficulty Prediction

**arXiv**: [2612.16728](https://arxiv.org/abs/2612.16728) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, feature-suppression, temporal-discrimination, difficulty-prediction, latent-prediction, University of Surrey | **Categories**: cs.CV | **Pages**: 12

**Authors**: Adarsh Kappiyath; Xiatian Zhu; Lu Yin

**Affiliation**: University of Surrey

**Abstract**

> Joint Embedding Predictive Architectures (JEPAs) learn representations through latent-space prediction, but can favor easy-to-predict features while suppressing other task-relevant information. Prior approaches to mitigate feature suppression are typically modality-specific and either use supervised signals or rely on pixel-derived signals. In contrast, we present a unified self-supervised framework for images and videos that supplements representation learning with auxiliary classification objectives with supervisory targets derived from temporal proximity and the model's own alignment errors. For video, temporal discrimination (TD) classifies whether two frames from the same sequence are adjacent or distant, encouraging the encoder to retain features that change over time. For images, where temporal structure is unavailable, Corrective Attribute Recovery via Error (CARE) trains an auxiliary classifier to predict whether each token's alignment error is high or low; when weakly encoded features help predict this difficulty, the auxiliary task encourages their retention. On BridgeData V2, adding TD and CARE to LeWM reduces average linear- and MLP-probe NMSE for robot-state decoding by 4\% and 18%, respectively, relative to MotionJEPA, including a 45% reduction in gripper-state NMSE with an MLP probe. On Colored MNIST and Shapes3D, CARE improves DINOv2's mean attribute-wise linear-probe accuracy by 3.16 and 9.16 percentage points, respectively.

**Key findings**

- **Finding**: 在 BridgeData V2 上给 LeWM 加上 TD 与 CARE 后，相对 MotionJEPA 的平均线性探针与 MLP 探针 NMSE 分别下降 4% 与 18%，其中夹爪状态 NMSE 下降 45%。
- **Inference**: 用时间邻近性和模型自身对齐误差构造弱监督目标，能以统一自监督方式缓解特征抑制而不引入额外标注。
- **Recommendation**: 训练 JEPA 类模型时，务必同时加上 TD/CARE 辅助头并监控探针 NMSE，避免只看去噪损失。

**Key figures**

*Framework - Auxiliary self-supervision for feature retention. Context and next-frame embeddings are computed separately with shared encoder weights. (a) Temporal discrimination (TD) classifies concatena*

![Mitigating Feature Suppression in JEPA through Temporal Discrimination and Difficulty Prediction - framework](res/2612.16728_framework.png)

*Result - Selective error–feature correlation on Colored MNIST. Absolute Pearson correlations between alignment error and I-JEPA representation projections onto class-specific linear-probe direc- tion*

![Mitigating Feature Suppression in JEPA through Temporal Discrimination and Difficulty Prediction - result](res/2612.16728_result.png)

**Why this ranks #5**: 这篇针对 JEPA 只保留易预测特征、压制任务相关信息的通病，用时序判别 TD（视频）与按对齐误差分难度的 CARE（图像）两类自监督辅助分类补充表示学习；在 BridgeData V2 上让 LeWM 相对 MotionJEPA 的线性/MLP 探针 NMSE 分别下降 4% 与 18%。

---

### 6. DONK: Multiplayer World Models with Generative World State

**arXiv**: [2612.17162](https://arxiv.org/abs/2612.17162) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, multiplayer-simulation, shared-state-tokens, one-step-distillation, state-editing, National University of Singapore | **Categories**: cs.CV | **Pages**: 19

**Authors**: Guian Fang; Dongyue Lu; Shengju Qian; Xin Wang; Mike Zheng Shou

**Affiliation**: National University of Singapore; The Chinese University of Hong Kong

**Abstract**

> Multiplayer world models must synthesize consistent views of a shared environment while preserving the consequences of each player's actions. Existing approaches either leave physical state implicit in visual features or separate its evolution from video generation through an external state model. We present DONK, a multiplayer world model that jointly generates multi-view video and explicit entity states. Shared-state diffusion represents each entity as a token in a shared state row and denoises these tokens together with the video in one network. This formulation couples physical dynamics with visual synthesis, grounds all views in a common world state, and enables state readout and editing throughout a rollout. Shared-state distillation combines flow-map learning with on-policy distribution matching to produce video and state in a single step, and aligns every view with the generated state. On four-player Rocket League, our method achieves state-of-the-art performance, and its one-step model runs in real time while surpassing every compared method in visual quality, control, and cross-view consistency and giving the best one-minute rollouts. Edits of the generated state carry over to all four views, and experiments on Counter-Strike 2 show that the same design transfers to a second multiplayer game.

**Key findings**

- **Finding**: DONK 的共享状态扩散一步模型在四人对战 Rocket League 上每视角达到 26.7 FPS，并在跨视角一致性、控制与一分钟 rollout 上优于所有对比方法。
- **Inference**: 把物理状态显式做成 token 并与视频一起去噪，比用隐式特征交换或外挂状态模型更容易保持多视角一致。
- **Recommendation**: 做多人环境世界模型时，把实体状态与多视角视频放进同一去噪网络，并单独评估跨视角一致性指标。

**Key figures**

*Framework - Multiplayer world simulation with a generative world state. Unlike multiplayer world models that exchange implicit features between views or render them from a separately simulated state, DO*

![DONK: Multiplayer World Models with Generative World State - framework](res/2612.17162_framework.png)

*Result - Overview of DONK. Top: the generator denoises all player views and one shared row of entity tokens at the same noise level. Spatial attention couples the views with the state, causal attenti*

![DONK: Multiplayer World Models with Generative World State - result](res/2612.17162_result.png)

**Why this ranks #6**: DONK 把每个实体写成共享状态行中的一个 token，与四个玩家视角的视频在同一网络里共同去噪，使物理状态显式可读可编辑；四人对战 Rocket League 上一步模型每视角跑到 26.7 FPS，跨视角一致性和一分钟 rollout 都最好，并迁移到 Counter-Strike 2。

---

### 7. BodyFutures: Predictive Interoception for Preserving Future Action Capacity Under Self-Induced Degradation

**arXiv**: [2612.17733](https://arxiv.org/abs/2612.17733) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, predictive-interoception, action-capacity, thermal-degradation, capability-preservation, University of California San Diego | **Categories**: cs.AI, cs.LG, cs.RO | **Pages**: 8

**Authors**: Rahath Malladi; Rajesh K. Gupta; Tauhidur Rahman

**Affiliation**: University of California San Diego

**Abstract**

> Robots do not remain the same as they act. Sustained effort heats motors, depletes energy, accumulates damage, and can gradually reduce the physical action delivered by the same command. Yet most learned dynamics models focus on how actions change the external world while implicitly treating the robot's own action interface as fixed. We ask instead whether a robot can predict how its actions will change what its body is capable of doing next. We call this predictive interoception: action-conditioned prediction of future internal body state and embodied capability. To study it, we introduce Future Action Capacity (FAC), a normalized scalar proxy for remaining capability, and BodyFutures-Bench, which augments four simulated control morphologies with usage-dependent body dynamics and capability loss. We fit an Interoceptive World Model (IWM), freeze it, and combine its predicted future-capacity cost with current-body and reserve terms in a predictive-preservation objective for subsequent policy learning. In a standardized FeverAnt comparison with 5 training seeds and 50 evaluation episodes per seed, PPO trained with predictive preservation achieves 11.5% higher task reward and 9.8% higher final FAC, increases integrated FAC by 5.1%, and reduces effort-plus-contact cost by 20.5% relative to task-only PPO. FAC also tracks independently computed delivered-torque authority across 68,921 body states ($ρ=0.847$). Finally, using 69 measured permanent-magnet synchronous motor sessions spanning 184.8 hours, an identified thermal law achieves a median rollout $R^2=0.931$ across eight held-out sessions, while IWM-style forecasts increasingly outperform temporal baselines at longer horizons. These results suggest that a useful robot model should predict what an action will do to the world and what that action will leave the body capable of doing next.

**Key findings**

- **Finding**: 在 5 个训练种子、每种子 50 回合的 FeverAnt 对比中，加入预测保持后 PPO 的任务奖励高 11.5%、最终 FAC 高 9.8%、努力加接触代价低 20.5%，FAC 与实测扭矩权限在 68,921 个身体状态上相关系数 ρ=0.847。
- **Inference**: 机器人自身状态会随使用退化，所以世界模型除了预测外部世界还要预测自身能力边界。
- **Recommendation**: 做长时程或高磨损任务的具身学习时，把能力保持项显式写进策略目标，并单独评测输出扭矩权限。

**Key figures**

*Framework - BodyFutures in five stages. Actions create body load, which changes body state, delivered action, and FAC. IWM predicts future body state and supplies the future-capacity term to the complete*

![BodyFutures: Predictive Interoception for Preserving Future Action Capacity Under Self-Induced Degradation - framework](res/2612.17733_framework.png)

*Result - Seed-wise standardized FeverAnt comparison. Each bar is one trained policy averaged over 50 deterministic evaluation episodes. Paired bars share the same training seed (n = 5 per method). The*

![BodyFutures: Predictive Interoception for Preserving Future Action Capacity Under Self-Induced Degradation - result](res/2612.17733_result.png)

**Why this ranks #7**: BodyFutures 提出的预测性内感受要求模型预测动作会让身体还剩多少能力：以 FAC 归一化代理量化剩余能力，用冻结的 IWM 给出未来能力代价并接入 PPO 目标；在 FeverAnt 上任务奖励提高 11.5%、最终 FAC 提高 9.8%，且 FAC 与实测输出扭矩权限在 68,921 个身体状态上相关 ρ=0.847。

---

### 8. WorldMemory: Unifying Recall and Prediction in World Action Models

**arXiv**: [2612.18403](https://arxiv.org/abs/2612.18403) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, long-horizon-memory, diffusion-transformer, memory-pretraining, world-action-model, SKL-MAIS | **Categories**: cs.RO | **Pages**: 13

**Authors**: Jiahao Liu; Yupeng Zheng; Chaoyue Li; Yuhang Zheng; Zhongpu Xia; Haoran Li; Dongbin Zhao

**Affiliation**: SKL-MAIS, Institute of Automation, Chinese Academy of Sciences; School of Advanced Interdisciplinary Sciences, University of Chinese Academy of Sciences; National University of Singapore; Anyverse Dynamics

**Abstract**

> World action models (WAMs) generate robot actions while predicting how these actions will change the scene. Nearly identical scenes may call for very different actions depending on what happened earlier. In long-horizon manipulation, a robot may need to keep an event in memory to choose the right action many steps later. During the intervening steps, a WAM can accurately predict scene changes and act correctly yet fail to retain the information needed for that decision. To address this problem, we introduce WorldMemory, an efficient WAM with native memory, in which a single visual diffusion transformer (World DiT) unifies historical recall and future prediction. The World DiT updates its memory recurrently based on the current observation. During training, it uses the same memory to predict future scenes and reconstruct video clips from different points in the past. Past observations thus provide direct supervision for memory updates, helping to reduce forgetting over long interactions. We also use roughly 3,500 hours of diverse robot manipulation trajectories for memory pretraining. At inference, the model reads a fixed number of memory tokens to predict future scenes and generate actions without recall queries, so the cost of processing history per decision does not grow with trajectory length. WorldMemory achieves task success rates of 86.67% on RMBench and 82.46% on RoboMemArena, surpassing the strongest baseline on each benchmark. Across four real-world manipulation tasks, it achieves a mean success rate of 70.83%, outperforming the strongest baseline by 30 percentage points. Project page: https://worldmemory-anonymous.github.io/

**Key findings**

- **Finding**: WorldMemory 用约 3,500 小时机器人操作轨迹做记忆预训练，在 RMBench 上取得 86.67%、RoboMemArena 上 82.46% 的任务成功率，并在四个真实任务上以 70.83% 平均成功率领先最强基线 30 个百分点。
- **Inference**: 让过去片段的重建与未来预测共用同一份记忆，等于给记忆更新提供了直接监督，能显著缓解长交互中的遗忘。
- **Recommendation**: 做长时程记忆任务时，优先考虑把回忆与预测合并进同一个扩散主干，而不是外挂检索器。

**Key figures**

*Framework - After each pour, the robot brings the bottle back upright. WorldMemory uses its memory of earlier interactions to decide when*

![WorldMemory: Unifying Recall and Prediction in World Action Models - framework](res/2612.18403_framework.png)

**Why this ranks #8**: WorldMemory 用单个视觉 diffusion transformer 同时承担历史回溯与未来预测，记忆按当前观测递归更新，训练时用同一份记忆重建过去片段以抑制遗忘；模型用约 3,500 小时机器人操作轨迹做记忆预训练，在 RMBench 达 86.67%、RoboMemArena 达 82.46%。

---

### 9. Action-Conditioned Video World Model as a Generalist Robotic Data Platform

**arXiv**: [2612.18985](https://arxiv.org/abs/2612.18985) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, synthetic-robot-data, action-conditioned-video, counterfactual-action, world-model-data, University of Hong Kong | **Categories**: cs.CV | **Pages**: 37

**Authors**: Weiyang Jin; Haoyu Wu; Songchun Zhang; Jun-hao Zhuang; Yaowei Li; Zihan Su; Yuming Li; Haoran Li; Xinyu Lian; Xiaoxiao Ma; Sihan Xu; Shuai Liu

**Affiliation**: The University of Hong Kong; The Hong Kong University of Science and Technology; Joy Future Academy, JD; University of Science and Technology of China; University of Michigan

**Abstract**

> A realistic robot video does not tell a learner which actions were commanded or whether task success was verified. We build Echo-RoboWorld, a robotic data platform that adapts an action-conditioned video world model to head-camera views and projects synchronized end-effector targets into each view to guide both arms. Each audited H-pack pairs the complete generated clip with its original commanded actions and source provenance, without assigning a task success label. On shared WorldArena scenes, Echo-RoboWorld achieves higher aesthetic quality (AQ) and lower FID and FVD than open baselines conditioned on text and an initial frame. In ERWBench's motion-focused evaluation, it outperforms DreamDojo with an Overall score of 75.32 versus 58.79. To probe action following, we hold or reverse the commanded trajectory and generate counterfactual futures from the same initial frame. During continued world-action pretraining at a fixed update count, expanding Mixture-H from 10k to 982k distinct windows monotonically reduces held-out action loss from 0.02561 to 0.00781. In a RoboTwin fine-tuning pilot, replacing 20% of simulator head views raises clean Elo by +52 over simulator-only training, whereas larger quotas hurt clean performance despite gains under randomization. Together, these results point to a single world model as a data platform for both pretraining and task fine-tuning.

**Key findings**

- **Finding**: Echo-RoboWorld 在 ERWBench 上 Overall 得分 75.32，超过 DreamDojo 的 58.79；Mixture-H 从 10k 扩到 982k 个窗口时留出动作损失从 0.02561 降到 0.00781。
- **Inference**: 带动作标注的生成片段能同时承担预训练数据与任务微调数据两种角色，但必须保留原始指令动作与来源信息。
- **Recommendation**: 造机器人视频数据时务必保留动作与来源溯源，并用冻结或反转动作生成反事实未来来检验动作跟随能力。

**Key figures**

*Framework - Echo-RoboWorld turns generated futures into training data. (1) The initial view, EEF trajectory, and scene text condition generation. (2) The same interface produces open-loop futures (H) a*

![Action-Conditioned Video World Model as a Generalist Robotic Data Platform - framework](res/2612.18985_framework.png)

*Result - Open-loop futures across robot families. From top to bottom: two EEF-conditioned examples each for AgiBot, Galaxea, and RoboCOIN, followed by an out-of-domain human-ego example conditioned*

![Action-Conditioned Video World Model as a Generalist Robotic Data Platform - result](res/2612.18985_result.png)

**Why this ranks #9**: Echo-RoboWorld 把动作条件视频世界模型改造成机器人数据平台，把同步末端执行器目标投影进头部相机视角；Mixture-H 从 10k 扩到 982k 个不同窗口时，留出动作损失从 0.02561 单调降到 0.00781，ERWBench 上 Overall 75.32 对 DreamDojo 的 58.79。

---

## 具身智能与机器人学习 · `embodied` (17 papers)

17 篇全部 rel≥9，主线是「把身体、接触与失败显式建模，而不是堆更大的策略」。物理接口：EXSM 从机器人描述编译出带类型的自身模型，跟踪误差降到静态 URDF 编码的 1/4.0–1/5.4；TACT 把抓握力编码进初始噪声，四个未知负载任务稳定抓握比例 85.7%；DSAL 把连续动力学下沉到监督层，动作头推理加速 8.93–12.56 倍。主动感知：PhysGuide 用受控视触交互估计物理属性，精度 98.00%，八个任务平均成功率比最强基线高 47.63 点。失败与恢复：CoEvoDAgger 教师修正成功率 79.2%、API 成本降 12.6%；SAVER 的 ROC-AUC 92.70%；CollaParte 揭出动作泄漏，π0.5 成功率从 46.4% 掉到 9.8%。持续学习：ALTER 把新任务成功率从 20.0% 提到 73.7%，四次会话把遗忘削减 88%–94%。

### 10. TACT: Tactile Adaptive Control by Tuning Generative Noise for Dexterous Hands

**arXiv**: [2612.14276](https://arxiv.org/abs/2612.14276) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, tactile-feedback, flow-matching, grip-force-control, dexterous-hand, Sharpa Robotics | **Categories**: cs.AI, cs.LG, cs.RO | **Pages**: 13

**Authors**: Jingliang Li; Jindou Jia; Yuman Gao; Jiahua Dong; Yuxuan Hu; Tuo An; Jinpeng Liu; Daoyuan Zhu; Bofan Lyu; Jiayi Li; Jianfei Yang

**Affiliation**: Sharpa Robotics; Nanyang Technological University

**Abstract**

> Dexterous hands could let robots handle everyday objects as humans do. Toward this goal, flow-matching policies are increasingly used to imitate dexterous skills from diverse demonstrations. However, when the load, friction, or fragility of an object changes beyond the demonstrations, even policies with tactile input often fail to adapt their grip force, since imitation alone cannot handle such changes. This paper introduces TACT, which adaptively controls the grip force of a flow-matching policy by tuning its initial noise. During training, each demonstration is paired with an initial noise whose component along a fixed force axis increases with its grip force. For an optimally trained policy, we prove that each value of this component commands a fixed quantile of the demonstrated grip forces, so moving the noise along this axis changes how firmly the hand grasps. During execution, TACT moves the noise along this axis toward the grip force that the load requires, in a closed loop with fingertip tactile feedback. With further real-time chunk interpolation, each correction takes effect within the current action chunk, so sudden load changes need not wait for the next policy inference. In simulation, on four tasks with unknown load, friction, and fragility, TACT keeps a stable grasp in 85.7% of episodes, against 57.3% to 73.0% for the same architecture trained with prevalent flow matching, tactile input, or a force condition. On a real hand, it succeeds in 81.3% of 80 trials across two tasks with unknown loads, against at most 51.3% for the baselines.

**Key findings**

- **Finding**: 在负载、摩擦与易碎度未知的四个仿真任务上，TACT 保持稳定抓握的比例为 85.7%，对比同架构的流匹配、触觉输入或力条件变体为 57.3% 到 73.0%；真手两个任务 80 次试验成功率 81.3%。
- **Inference**: 把连续物理量注入流匹配的初始噪声，比新增条件通道或重训策略更省，且能借实时分块插值在当前动作块内生效。
- **Recommendation**: 做灵巧手抓力自适应时，优先改造初始噪声的语义轴并配合分块插值，而不是改动策略网络。

**Key figures**

*Framework - Overview of TACT. (a) Force-indexed noise. The demonstrations of each grasp mode are ranked by grip force, and the normal score of the rank becomes the force coordinate s of the initial noise*

![TACT: Tactile Adaptive Control by Tuning Generative Noise for Dexterous Hands - framework](res/2612.14276_framework.png)

*Result - Success rates in simulation. Five random seeds and 4,800 episodes per method. Whiskers show the standard deviation over the seeds.*

![TACT: Tactile Adaptive Control by Tuning Generative Noise for Dexterous Hands - result](res/2612.14276_result.png)

**Why this ranks #10**: TACT 不改动策略结构，而是把抓握力编码进流匹配策略初始噪声在一个固定力轴上的分量，训练时按示教抓力排序确定该分量，运行时用指尖触觉闭环移动噪声，从而适应负载与摩擦变化；仿真四个未知负载任务稳定抓握率 85.7%，真手 80 次试验成功率 81.3%。

---

### 11. Live Imitation: Robot Learning in Minutes

**arXiv**: [2612.16126](https://arxiv.org/abs/2612.16126) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, human-in-the-loop, wall-clock-efficiency, bimanual-manipulation, residual-rl, Stanford University | **Categories**: cs.RO | **Pages**: 31

**Authors**: Aneesh Muppidi; Lars Ankile; John Hua Yao; Ajay Sridhar; Brian Kim; Chelsea Finn

**Affiliation**: Stanford University

**Abstract**

> Learning a reliable policy for a new manipulation task still takes hours or days of wall-clock time. Prior research has made significant progress optimizing for sample-efficient rather than time-efficient learning, often by collecting offline demonstrations and then using online human interventions and experience to improve the policy with imitation or reinforcement learning (RL). We find that a strikingly simple algorithm, which we call live imitation, can improve both the time and sample efficiency of learning over more complex prior approaches. Its core principle is to update the policy as quickly as possible: performing gradient steps concurrently with intervention collection and deploying the latest weights at every policy query, even mid-episode. We start this process from a randomly initialized policy, bypassing offline demonstration collection and pretraining. When precise human corrections are hard to provide, the data collected during live imitation can also seed residual RL, again without offline data. Across nine real-world bimanual tasks, live imitation, with optional RL, reaches 88 to 100% success on seven tasks in 17 to 40 minutes from robot power-on, and 63 to 69% on the two hardest tasks within an hour. On three of the four tasks where we compare against prior methods, it reaches high success before they even begin online learning. With the same online learning time, live imitation, with optional RL, outperforms prior human-in-the-loop imitation and RL methods by 12 to 25 percentage points with comparable or fewer online samples, even though these past methods use significant offline data and training.

**Key findings**

- **Finding**: 在九个真实双臂任务上，Live Imitation 在七个任务中用 17 到 40 分钟达到 88% 到 100% 成功率，两个最难任务一小时内达到 63% 到 69%，同等在线学习时间下比既有方法高 12 到 25 个百分点。
- **Inference**: 交互式模仿学习的瓶颈往往是墙钟时间而非样本量，把训练与采集并行并即时部署权重即可同时改善两者。
- **Recommendation**: 评估新任务上手速度时用从开机到达到目标成功率的分钟数做指标，并允许策略中途热更新权重。

**Key figures**

*Framework - Live imitation learns bimanual manipulation tasks to high success in under an hour from robot power-on, while prior methods (offline imitation and online HG-DAgger) incur substantial wall-cl*

![Live Imitation: Robot Learning in Minutes - framework](res/2612.16126_framework.png)

*Result - Two opportunities to reduce wall-clock learning time. (a) Eliminate idle time by training concurrently with data collection (a.2), and skip separate offline training (a.3). (b) Improve the s*

![Live Imitation: Robot Learning in Minutes - result](res/2612.16126_result.png)

**Why this ranks #11**: Live Imitation 让梯度更新与人工干预采集并行，并在每次策略查询时部署最新权重甚至中途换权重，从随机初始化直接起步、免去离线示教与预训练；九个真实双臂任务中七个在开机后 17 到 40 分钟达到 88% 到 100% 成功，比既有方法高 12 到 25 个百分点。

---

### 12. SHADOW: Steering Generalist Humanoid Control through Terrain and Contact Gradients

**arXiv**: [2612.18505](https://arxiv.org/abs/2612.18505) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, humanoid-control, terrain-gradient, contact-head, motion-tracking, Hong Kong Embodied AI Lab. | **Categories**: cs.RO | **Pages**: 19

**Authors**: Haitong He; Hairuo Wei; Xinrong Yang; Zikang Zhu; Yangsheng Ye; Qun Wang; Kecheng Qin; Zike Yan; Zhongyu Li

**Affiliation**: Hong Kong Embodied AI Lab.; Wuhan University; The Chinese University of Hong Kong; SEER Robotics

**Abstract**

> Imitating human motion helps humanoid robots learn diverse whole-body skills. Most reference motions are recorded on flat ground, but uneven terrain requires adjustments to foot placement and timing. We hypothesize that terrain- and contact-related gradients help the robot make these adjustments. We present SHADOW, a single controller trained through a terrain-grounded differentiable world model using flat-ground references on independently sampled terrains. A planar foothold gradient guides the feet away from stair edges. At each rollout step, forward kinematics computes terrain geometry from the predicted pose, preserving the link gradient from contact rewards back to earlier actions. A contact head estimates the probability that each foot bears load, giving gait rewards a smooth signal. Training continues after falls, and a dense stand-up recovery cost helps the robot get back up. With the model fixed, blocking the link gradient reduced the cosine similarity between predicted and simulated changes in gait reward from 0.48 to 0.12 over 16 steps. Among separately trained height-map teachers, the teacher without this gradient had the lowest tracking success (84.3%, against 88.0% or more for the other variants). Our controller was trained using 44 flat-ground reference clips. Compared with P-BFM, it reduces root-relative MPJPE by 29% across seven terrain families on LaFAN. During stair descent, whole-sole support on steps across height changes rises from 55.2% to 78.3% across LaFAN and BONES-SEED. On LaFAN, five-second push recovery rises from 40.2% to 66.4%, with a lead of 31.8 percentage points under actuator randomization. The controller succeeds in 98.1% of 77,098 tracking trials covering 9,016 held-out BONES-SEED clips. A depth-image student runs on a physical Unitree G1, using onboard depth to sense the terrain as it walks, rolls, and flips.

**Key findings**

- **Finding**: 冻结模型后阻断连向梯度，会让预测与仿真步态奖励变化的余弦相似度从 0.48 掉到 0.12（16 步）；SHADOW 只用 44 段平地参考，在 77,098 次跟踪试验上成功率 98.1%，相对 P-BFM 的根相对 MPJPE 降低 29%。
- **Inference**: 地形几何必须由预测位姿实时算出，梯度通路才是人形策略能在不平地面调整步态与落脚时机的原因。
- **Recommendation**: 复现地形自适应人形控制时，务必保留正运动学算地形与接触头这两条梯度通路再做消融。

**Key figures**

*Framework - A single policy controls a physical Unitree G1 using onboard depth for terrain perception. The first four rows show motion tracking. Times are relative to the first frame of each sequence. The*

![SHADOW: Steering Generalist Humanoid Control through Terrain and Contact Gradients - framework](res/2612.18505_framework.png)

**Why this ranks #12**: SHADOW 用地形接地的可微世界模型训练单一通用人形控制器，每步由预测位姿经正运动学算出地形几何，把接触奖励的梯度回传到更早动作，并加平面落足梯度避免踩台阶边；只用 44 段平地参考，跨七类地形把相对 P-BFM 的根相对 MPJPE 降低 29%，真机 Unitree G1 验证通过。

---

### 13. Visual Thought Action Model: Grounding Video Foundation Models for Generalizable Robot Manipulation

**arXiv**: [2612.19032](https://arxiv.org/abs/2612.19032) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, video-foundation-model, semantic-subtask, inverse-dynamics-memory, manipulation-transfer, ByteDance Seed | **Categories**: cs.RO | **Pages**: 28

**Authors**: Juncheng Mu; Chengyu Bai; Longfei Li; Chenxiao Zhang; Youliang Zhang; Shaoting Qiao; Heyuan Yao; Hao Luo; Zhilong Zhang; Guanghao Li; Shanghang Zhang; Boyi Li

**Affiliation**: ByteDance Seed; Tsinghua University; Peking University; The Chinese University of Hong Kong

**Abstract**

> Powerful general-purpose video foundation models offer a promising source of transferable manipulation knowledge beyond costly robot demonstrations. Yet visual instruction following does not directly translate into effective closed-loop robot control. We introduce Visual Thought Action (VTA), an agentic framework that grounds pretrained video priors in robot manipulation through visual thought, a dense spatiotemporal representation capturing both what to accomplish and how to accomplish it. VTA organizes manipulation into agent-defined semantic subtasks, each imagined as a coherent visual event, preserving the native joint generation paradigm of pretrained video models. An inverse dynamics model compiles each visual plan into compact, action-grounded memory, which a vision-language-action expert reuses for high-frequency feedback control. This design decouples the semantic horizon of visual planning from the frequency of physical execution. With only approximately 20 hours of target-embodiment adaptation data, the MiniMax H3 video expert achieves 88.13% visual instruction following on RoboDojo-Open. VTA achieves 83.8% success on RoboTwin Clean2Random and 81% across five unseen real-world tasks without task-specific fine-tuning. Compared with GPT-6 Astra direct control, VTA achieves comparable success (81% vs. 84%) with an approximately 36x speedup, reducing average task completion time from approximately 15 minutes to 25 seconds. Beyond execution, visual thought serves as a reusable interface for multimodal in-context learning, dense reward guidance, and synthetic demonstration generation. These results suggest that broad manipulation knowledge can be acquired through large-scale video pretraining and grounded in efficient robot control with limited embodiment-specific data.

**Key findings**

- **Finding**: 仅约 20 小时目标本体数据，MiniMax H3 视频专家在 RoboDojo-Open 上取得 88.13% 视觉指令跟随率；VTA 在 RoboTwin Clean2Random 达 83.8%，五个未见真实任务平均 81%，相比 GPT-6 Astra 直控有约 36 倍加速。
- **Inference**: 视频模型的语义规划能力与 VLA 的高频执行能力可以通过动作接地的计划记忆解耦，不必让一个模型两头兼顾。
- **Recommendation**: 复用视频预训练做操作时，先补一个逆动力学编译层把视觉计划转成动作记忆，再交给现成 VLA 执行。

**Key figures**

*Framework - Visual Thought links video planning, feedback control, and robot learning. The video expert generates a visual plan, the IDM expert compiles it into action-grounded plan memory, and the VLA ex*

![Visual Thought Action Model: Grounding Video Foundation Models for Generalizable Robot Manipulation - framework](res/2612.19032_framework.png)

*Result - Planning units and visual conditioning in VLA, WAM, and VTA. VLA predicts action chunks conditioned on the instruction and current observations at each control step. WAM concatenates ego and w*

![Visual Thought Action Model: Grounding Video Foundation Models for Generalizable Robot Manipulation - result](res/2612.19032_result.png)

**Why this ranks #13**: VTA 把预训练视频基础模型转成操作策略：先用视觉思维把任务拆成语义子任务并想象成连贯视觉事件，再用逆动力学模型把视觉计划编译成紧凑的动作接地记忆交给 VLA 专家高频控制；仅约 20 小时本体数据就让 MiniMax H3 在 RoboDojo-Open 上达到 88.13% 的视觉指令跟随率。

---

### 14. Safety-Aware Diffusion Policies via Denoising-Time CBF Filtering for Robotic Manipulation

**arXiv**: [2612.12245](https://arxiv.org/abs/2612.12245) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, control-barrier-function, safety-filtering, diffusion-policy, manipulation, University of Michigan | **Categories**: cs.RO | **Pages**: 8

**Authors**: Huayang Cui; Jianing Zhao; Ruijia Liu; Qifeng Yuan; Mingyang Feng; Xiang Yin

**Affiliation**: University of Michigan; Shanghai Jiao Tong University

**Abstract**

> Ensuring collision avoidance while maintaining task progress remains a challenge for diffusion-based manipulation control. Constrained state-space plans remain sensitive to inverse-dynamics and tracking errors during execution, while path-preserving safety filters can stop unsafe motion but cannot redirect a blocked trajectory. To address these limitations, we propose a control barrier function (CBF) safety filter that enforces constraints directly within the action-denoising process of a pretrained diffusion policy. Our method combines trajectory-level projection under discrete-time CBF constraints with task-conditioned denoising to reshape nominal action chunks around obstacles without retraining the policy. At selected denoising steps, intermediate chunks are projected to satisfy CBF constraints and fed back into subsequent denoising steps. The controller executes a short action prefix and replans from updated observations. We evaluate our method on the Can, Square, and Lift tasks from robomimic and on a real UR3 manipulator. Across 300 simulation trials per method, our filter achieves an aggregate joint success-and-safety rate of 42.7%, exceeding the best constrained state-space diffusion baseline by 25.4 percentage points and path-preserving safety filtering by 32.4 percentage points. On Can and Square, denoising-time projection improves joint success and safety by up to 22.5 percentage points over final-output filtering, while adding obstacle-aware CBF constraints yields gains of up to 50.0 percentage points over action bounds alone. UR3 demonstrations further show obstacle-aware passage while the obstacle remains in the workspace. Project page: https://dasf-project.github.io/.

**Key findings**

- **Finding**: 每方法 300 次仿真试验中，联合成功与安全率 42.7%，比最佳约束状态空间扩散基线高 25.4 个百分点、比保路径安全过滤高 32.4 个百分点；加入障碍感知 CBF 约束相对仅用动作边界最高再提升 50.0 个百分点。
- **Inference**: 把约束插在去噪中间步而不是最终输出，才能在保持任务推进的同时真正改变被阻挡轨迹的形状。
- **Recommendation**: 给扩散策略加安全层时，优先做去噪期投影并保留动作前缀重规划，而不是只在末端过滤。

**Key figures**

*Framework - Motivating example scenario. A robotic manipulator transports a blue block toward the goal region (gold) while navigating around a spherical obstacle. Our method applies CBF projections during*

![Safety-Aware Diffusion Policies via Denoising-Time CBF Filtering for Robotic Manipulation - framework](res/2612.12245_framework.png)

*Result - Overview of the proposed denoising-time safety-filtering pipeline. A frozen diffusion policy generates an action chunk; its future Cartesian motion is rolled out from the measured state and jo*

![Safety-Aware Diffusion Policies via Denoising-Time CBF Filtering for Robotic Manipulation - result](res/2612.12245_result.png)

**Why this ranks #14**: 该方法把控制屏障函数约束直接放进预训练扩散策略的去噪过程：在选定的去噪步把中间动作块投影到满足离散时间 CBF 约束后再送回后续去噪步，从而无需重训策略即可绕开障碍；每方法 300 次仿真试验的联合成功与安全率达 42.7%，比最强约束状态空间扩散基线高 25.4 个百分点。

---

### 15. PhysGuide: Steering Robotic Actions through Active Physical Perception

**arXiv**: [2612.13239](https://arxiv.org/abs/2612.13239) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, physical-property-estimation, active-perception, visuo-tactile, llm-agent, Peking University | **Categories**: cs.RO | **Pages**: 19

**Authors**: Xiyu Zhu; Yunfan Lou; Boxian Yao; Weile Li; Zinuo Jin; Xuan Han; Zhibo Pang

**Affiliation**: Peking University; National University of Singapore; ShanghaiTech University; Institute of AI for Industries

**Abstract**

> Vision-language-action (VLA) models and world-action models (WAMs) enable versatile manipulation, yet tasks sensitive to physical properties require quantitative information that visual and tactile observations do not directly specify. Large language model (LLM) agents possess physical priors and reasoning capabilities, but need task-relevant property estimates to apply them effectively. Inspired by human exploratory actions, we develop an active physical perception approach that couples controlled visuo-tactile interactions with a shared global Transformer estimator, achieving 98.00% tolerance-based validation accuracy. We present PhysGuide, an agent framework whose harness connects an LLM agent, active perception tools, this estimator, and a shared robot executor. The agent invokes active perception tools, uses the resulting property estimates to select actions, and updates its decisions from execution feedback. We also introduce PhysVarBench to assess different policy paradigms on manipulation tasks with individual and coupled physical dependencies. Its eight simulation tasks support training and evaluation of agent, VLA, and WAM policies, with property-labeled interaction data and synchronized manipulation demonstrations. PhysGuide achieves 68.00% average success on PhysVarBench, outperforming the strongest VLA/WAM baseline by 47.63 percentage points, and achieves 51.25% average success across four real-world tasks, exceeding the strongest baseline by 38.75 percentage points.

**Key findings**

- **Finding**: 主动物理感知的共享全局 Transformer 估计器在容差判定下达到 98.00% 验证精度；PhysGuide 在 PhysVarBench 八个任务上平均成功率 68.00%，比最强 VLA/WAM 基线高 47.63 个百分点，四个真实任务平均 51.25%，领先 38.75 个百分点。
- **Inference**: 物理属性无法从单帧视觉或触觉直接读出，必须像人一样用受控的试探交互去测。
- **Recommendation**: 任务依赖物理属性时，先搭属性估计与主动感知工具链，再让策略或智能体去调用，而不是直接堆更大策略模型。

**Key figures**

*Framework - Overview of PhysGuide. Visually similar scenes with different physical properties can produce different outcomes un- der the same action. PhysGuide actively interacts with the envi- ronment,*

![PhysGuide: Steering Robotic Actions through Active Physical Perception - framework](res/2612.13239_framework.png)

**Why this ranks #15**: PhysGuide 让 LLM 智能体主动做受控视觉-触觉交互，用共享全局 Transformer 估计器读取质量、摩擦等物理属性，再据此选动作并按执行反馈更新决策；估计器在容差判定下达到 98.00% 精度，PhysVarBench 八个仿真任务上平均成功率 68.00%，比最强 VLA/WAM 基线高 47.63 个百分点。

---

### 16. CoEvoDAgger: A Self-Improving Agentic DAgger Framework for Robot Manipulation

**arXiv**: [2612.13474](https://arxiv.org/abs/2612.13474) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, dagger, agentic-teacher, reversible-exploration, catastrophic-forgetting, CFCS | **Categories**: cs.RO | **Pages**: 8

**Authors**: Hangtian Hu; Zhekai Wang; Hongcheng Wang; Yan Shen; Shutian Zheng; Jiafeng Xu; Xiaoqi Li; Nuowei Han; Shui Jie; Ruihai Wu; Hao Dong

**Affiliation**: CFCS, School of Computer Science, Peking University; QYRO; UC Berkeley

**Abstract**

> Pretrained vision-language-action (VLA) policies often fail to recover once compounding errors push them into out-of-distribution states. DAgger addresses this distribution shift through expert interventions, but online human takeover is hard to scale. Replacing humans with agentic teachers in simulation raises two challenges. Unlike a human expert, an imperfect teacher makes mistakes during recovery and struggles to adapt across failures with static knowledge. Meanwhile, when the teacher takes over the rest of the episode, its programmatic trajectories diverge from the student's pretrained distribution, and fine-tuning on them degrades prior skills. We introduce CoEvoDAgger, an agentic DAgger framework that addresses both challenges in a single loop, co-evolving the teacher and a standalone student without online human supervision. Because recovery involves trial and error, CoEvoDAgger builds a reversible exploration tree where the teacher tries repairs, fails, and backtracks. Contrasting successful and failed branches from the same simulator snapshot turns these errors into reusable skills and code. To minimize intervention and distribution mismatch, the same tree alternates takeover with reversible handback, returning control to the student once a local failure is fixed and stepping in again only at new failures. Successfully recovered trajectories then update the student through agentic, retention-aware fine-tuning. On RoboCasa365, continual teacher evolution achieves higher correction success on transfer tasks at lower API cost than a static teacher, and the standalone pi0.5 student improves out-of-distribution success on eight target tasks while preserving retention-task performance. In real-world drawer and bowl-stacking tasks trained through digital twins, the CoEvoDAgger policy improves end-to-end drawer success and grasp success over a co-trained policy without DAgger.

**Key findings**

- **Finding**: 在 RoboCasa365 上，持续进化的教师修正成功率达 79.2%，相对静态教师每次修正的 API 成本下降 12.6%、回滚次数减少 23.4%；真实抽屉任务上端到端成功率 69.0%，对比无 DAgger 联合训练的 41.0% 提升 28.0 个百分点。
- **Inference**: 用可回溯的探索树把教师的失败也变成资产，才能在无人类在线接管的情况下同时提升教师与学生。
- **Recommendation**: 排查 VLA 在分布外状态下无法恢复的问题时，先复现教师接管失败并把其纳入可复用技能库。

**Key figures**

*Framework - Overview of CoEvoDAgger. (a) Example recovery episode on RoboCasa365 (HeatMug): after the student stalls before closing the microwave door, the teacher takes over from a saved simulator snapsh*

![CoEvoDAgger: A Self-Improving Agentic DAgger Framework for Robot Manipulation - framework](res/2612.13474_framework.png)

*Result - Cross-task teacher learning curves. API cost per verified correction in each 10-episode batch, pooled over the four transfer tasks. Labels give the values of Warm-Start Continual.*

![CoEvoDAgger: A Self-Improving Agentic DAgger Framework for Robot Manipulation - result](res/2612.13474_result.png)

**Why this ranks #16**: CoEvoDAgger 让智能体教师在可逆探索树上试错修复并回溯，用同一模拟器快照下的成功与失败分支对比把错误转成可复用技能，再交替接管与可逆交还以减少分布错配；在 RoboCasa365 上持续进化的教师修正成功率达 79.2%，每次修正的 API 成本比静态教师低 12.6%。

---

### 17. Dynamics-Supervised Continuous Action Learning

**arXiv**: [2612.14443](https://arxiv.org/abs/2612.14443) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, continuous-action, ode-supervision, inference-speedup, policy-distillation, University of Science and Technology of | **Categories**: cs.AI, cs.RO | **Pages**: 21

**Authors**: Qishen Wang; Jisong Cai; Yitian Liu; Zanxin Chen; Hengtao Li; Pengxiang Ding; Dahua Lin; Weinan Zhang; Feng Zhao; Yao Mu

**Affiliation**: University of Science and Technology of China; Shanghai AI Laboratory; Shanghai Jiao Tong University; The Hong Kong University of Science and Technology (Guangzhou); Zhejiang University

**Abstract**

> Robot imitation learning typically supervises discrete action samples, whereas physical execution is a continuous dynamical process. This raises a fundamental question: should policies learn continuous action dynamics instead, and at which level should continuity enter action learning? Existing continuous action learning introduces continuity at either the representation level, restricting expressiveness to preset function families, or the generation level, where sequential numerical integration incurs latency and error accumulation. We propose Dynamics-Supervised Continuous Action Learning (DSAL), positing continuous dynamical evolution as a more fundamental learning object than discrete samples and placing continuity at the supervision level for the first time. Modeling action evolution with an ordinary differential equation, DSAL uses its closed-form analytic solution as integration-error-free supervision at arbitrary query times. This removes basis constraints and sequential integration, enabling general policies to learn the solution map and generate action chunks in parallel via a batched forward pass. Across visuomotor, vision-language-action, and world action models in simulation, DSAL achieves the highest standard success rate, improves mean success rate under distribution shift by up to 19.00 percentage points, cuts training cost by 48.6%, accelerates action-head inference by 8.93x-12.56x, and leads in convergence, data and parameter efficiency, and smoothness. Extensive real-robot experiments further confirm joint gains in success rate, speed, and trajectory quality; ablations validate our design, and mechanistic analyses confirm that DSAL enables policies to learn continuous dynamics.

**Key findings**

- **Finding**: DSAL 在仿真中把分布偏移下的平均成功率最多提高 19.00 个百分点、训练成本下降 48.6%，动作头推理加速 8.93 到 12.56 倍，动作模块被压缩时仍能到 93.04% 成功率。
- **Inference**: 连续性放在监督层比放在表示层或生成层更优，既摆脱基函数约束又避免串行积分的延迟与误差累积。
- **Recommendation**: 要同时拿到动作平滑度与并行推理加速时，把动作生成的连续性约束下沉到监督目标而不是改动作头结构。

**Key figures**

*Framework - Overview of Dynamics-Supervised Continuous Action Learning (DSAL). Top left: a robot manipulation demonstration and its continuous end-effector trajectory. Top center: supervision-level contin*

![Dynamics-Supervised Continuous Action Learning - framework](res/2612.14443_framework.png)

*Result - Conceptual comparison of three levels at which continuous-time inductive bias enters action learning. Centered on the same policy Action Head over a shared physical time window t ∈[s, s+T], th*

![Dynamics-Supervised Continuous Action Learning - result](res/2612.14443_result.png)

**Why this ranks #17**: DSAL 把连续动力学演化当作学习对象，用常微分方程的解析解作为任意查询时刻的无积分误差监督，去掉基函数约束与串行积分，让通用策略并行生成整块动作；在仿真中分布偏移下平均成功率最高提升 19.00 个百分点、训练成本降 48.6%，动作头推理加速 8.93 到 12.56 倍。

---

### 18. EXSM: A Compiled Physical Self-Model Framework for Embodied Foundation Models

**arXiv**: [2612.14455](https://arxiv.org/abs/2612.14455) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, self-model, embodied-foundation-model, online-physics-inference, urdf-replacement, Nanjing Tech University | **Categories**: cs.AI, cs.RO | **Pages**: 30

**Authors**: Qibin Gu; Yunfeng Yan

**Affiliation**: Nanjing Tech University; Zhejiang University

**Abstract**

> Embodied foundation models---including vision-language-action (VLA) and world-action models (WAMs)---achieve broad semantic generalization yet remain tethered to brittle embodiment interfaces, such as per-robot indices, static URDF embeddings, or black-box residual adapters. Such interfaces relearn known mechanics from data, lose observability under stiff low-level control, and conflate persistent body changes with external forces. We introduce EXSM (Extended Self-Model), a compiled physical self-model framework for embodied foundation models. Guided by the principle of computing what prior physical specifications determine and learning only what they leave open, EXSM compiles an executable, dimensionally typed self-model directly from a robot description, physical law library, and controller configuration, updates it online via physics- and relation-supervised joint body-world inference, and replaces both sides of a frozen host interface without target-robot retraining. Across six frozen VLAs and WAMs (0.9B--7.7B) on unseen arms, EXSM reduces tracking error $4.0\times$--$5.4\times$ over static URDF encoding with zero wrong-body writes under 0.21 ms/step. Bilateral input-output conditioning lifts frozen VLM semantic task success from 8.9% (50.0% output-only) to 78.9%, while confidence-gated generative calibration eliminates nominal-plant inversion, cuts severe nonlinear mismatch error by 17.3% zero-shot, and generalizes across legged, aerial, dexterous, and physical hardware platforms.

**Key findings**

- **Finding**: 在六个 0.9B 到 7.7B 的冻结 VLA 与 WAM 上，EXSM 把跟踪误差相对静态 URDF 编码降低 4.0 到 5.4 倍，每步开销低于 0.21 ms 且没有错写身体；双向输入输出条件化把冻结 VLM 的语义任务成功率从 8.9% 提升到 78.9%。
- **Inference**: 已知的物理规格能算出的部分不该再让模型从数据里学，把身体编译成可执行模型既准又便宜。
- **Recommendation**: 换本体或改控制器时优先编译一份带类型的自身模型并做置信门控校准，而不是继续微调黑盒适配器。

**Why this ranks #18**: EXSM 从机器人描述、物理定律库与控制器配置直接编译出可执行且带维度类型的自身模型，再以物理与关系监督在线更新，从而替换冻结 VLA/WAM 接口两侧且无需针对目标机器人重训；在六个 0.9B 到 7.7B 的冻结模型上把跟踪误差降到静态 URDF 编码的 1/4.0 到 1/5.4。

---

### 19. Genius-Holo: Unified Robot Learning with Semantic World Prediction

**arXiv**: [2612.15208](https://arxiv.org/abs/2612.15208) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, mixture-of-transformers, world-prediction, representation-autoencoder, unified-tasks, Jingshuo.ai | **Categories**: cs.AI, cs.CV, cs.RO | **Pages**: 32

**Authors**: Jianyu Wang; Qian Ye; Xinlin Wang; Siran Xianyu; Zhen Wang; Lu Chen

**Affiliation**: Jingshuo.ai

**Abstract**

> World-action models (WAMs) enhance dynamics modeling in robotic policies by predicting physical world changes. However, their visual prediction representations struggle to balance physical fidelity with action relevance. Moreover, existing WAMs encode task semantics and given actions through separate conditioning pathways. Their understanding module remains isolated from prediction and control objectives, which decouples task semantics from action-induced state changes. We propose Genius-Holo, a Mixture-of-Transformers (MoT) model that jointly learns vision-language understanding, world prediction, and action generation. First, we introduce the Temporally Consistent Representation Autoencoder (T-RAE), which combines pretrained visual semantic features with temporally consistent reconstruction to construct a semantically rich, decodable video latent space. This space maintains video generation fidelity while providing more effective visual prediction supervision for action learning. Second, Genius-Holo encodes all task conditions in a single understanding tower, jointly optimized for vision-language understanding, world prediction, and action generation. This representation integrates task semantics with action-induced state changes and conditions a separately parameterized generation tower. Following joint pretraining on multiple data sources and post-training on target tasks, the model supports independent or joint generation of actions and future videos. Genius-Holo achieves state-of-the-art performance on the LIBERO and RoboTwin 2.0 simulation benchmarks and four real-world robotic manipulation tasks.

**Key findings**

- **Finding**: Genius-Holo 在 LIBERO 上平均成功率 99.2%、RoboTwin 上 92.6%，四个真实任务平均 80.0%、比 π0.5 高 17.5 个百分点；预训练混合了 1600M 视觉语言样本、7K 小时人类数据、12K 小时机器人数据与 2K 小时通用视频。
- **Inference**: 把任务语义与给定动作放进同一个理解塔并联合优化理解、预测与生成，可避免语义与物理状态变化脱钩。
- **Recommendation**: 训世界动作模型时，让理解塔与生成塔共享同一条件表示，并用语义加物理的混合数据做联合预训练。

**Key figures**

*Framework - Overview of Genius-Holo. Left: heterogeneous training data. Center: the dual-tower model and T-RAE. Right: unified tasks and evaluations.*

![Genius-Holo: Unified Robot Learning with Semantic World Prediction - framework](res/2612.15208_framework.png)

**Why this ranks #19**: Genius-Holo 用 Mixture-of-Transformers 统一视觉语言理解、世界预测与动作生成，用 T-RAE 把预训练语义特征与时序一致重建合成可解码视频潜空间；LIBERO 平均成功率 99.2%、RoboTwin 92.6%，四个真实任务平均 80.0%，比 π0.5 高 17.5 个百分点。

---

### 20. BodyHarness: An Efficient Path Toward General-Purpose Humanoid Autonomy

**arXiv**: [2612.16041](https://arxiv.org/abs/2612.16041) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, humanoid-autonomy, vlm-subgoal-planning, motor-expert-adapter, differentiable-rollout, Chinese University of Hong Kong | **Categories**: cs.RO | **Pages**: 6

**Authors**: Zhen Yang; Peizhong Ge; Muzi Wang; Yihan Fang; Ruixiang Wang; Hengyan Liu; Yuxin Tian; Hai Zhang; Haochen Song; Yabin Zhang; Kui Jia

**Affiliation**: The Chinese University of Hong Kong, Shenzhen; DexForce Technology Co., Ltd.; The University of Hong Kong; Harbin Institute of Technology, Shenzhen

**Abstract**

> Enabling humanoid robots to perform diverse real-world tasks autonomously often requires carefully designed control hierarchies and large-scale model training, making it costly to deploy these capabilities on new humanoid embodiments. Building on the perception and planning capabilities of pretrained vision-language models (VLMs), we introduce BodyHarness, a simple, unified two-level framework that pairs a pretrained VLM with efficiently trained motor experts for diverse whole-body tasks. Given an instruction and the current observation, the VLM identifies task-relevant objects, decomposes the task into subgoals, and invokes a motor expert for each subgoal with arguments grounded in the scene. These experts share a pretrained generative controller backbone and learn their skills through lightweight task-specific adapters, which are efficiently trained using rollouts in a differentiable world model. For subtasks that require precise execution, BodyHarness uses the same world model to preview the expert's proposed motion, allowing the VLM to revise selected motor tokens before the robot acts. Our BodyHarness achieves success rates of 96.7% and 85% on simulation benchmarks and real-world tasks, respectively. With only 100 A800 GPU-hours to train its motor experts, BodyHarness offers a practical path to whole-body autonomy on new humanoid embodiments.

**Key findings**

- **Finding**: BodyHarness 的电机专家只训练了约 100 A800 GPU 小时，在仿真基准与真实任务上分别取得 96.7% 与 85% 的成功率；五个选定 SIMPLE 任务的平均成功率达 99.3%，而对照的 GPC 只有 21.4%。
- **Inference**: 把通用语义规划与局部运动技能分层，并用可微世界模型的 rollout 训练轻量适配器，可大幅压低新本体的落地成本。
- **Recommendation**: 部署到新的人形本体时，先复用共享生成式控制器骨干，只用可微世界模型里的 rollout 训练任务适配器。

**Key figures**

*Framework - BodyHarness performs diverse real-world humanoid tasks spanning locomotion, dynamic tracking, and loco-manipulation. A single pretrained vision-language model selects and sequences motor skill*

![BodyHarness: An Efficient Path Toward General-Purpose Humanoid Autonomy - framework](res/2612.16041_framework.png)

*Result - Overview of BodyHarness. (a) A pretrained VLM plans subgoals, invokes motor experts with scene-grounded arguments, and optionally refines their proposals. (b) The iGPC experts learn through ro*

![BodyHarness: An Efficient Path Toward General-Purpose Humanoid Autonomy - result](res/2612.16041_result.png)

**Why this ranks #20**: BodyHarness 把预训练 VLM 与一组高效训练的电机专家组合成两级框架：VLM 识别物体、分解子目标并调用专家，专家共享预训练生成式控制器骨干、只用轻量任务适配器并在可微世界模型里靠 rollout 学习；电机专家只花 100 A800 GPU 小时，仿真与真实任务成功率 96.7% 与 85%。

---

### 21. SAVER: Leveraging Successful Demonstrations for Anomaly Diagnosis and Factor-Guided VLA Execution Recovery

**arXiv**: [2612.16278](https://arxiv.org/abs/2612.16278) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, anomaly-detection, factor-attribution, recovery-planning, vla-runtime, University of Science and Technology | **Categories**: cs.AI, cs.CV, cs.RO | **Pages**: 10

**Authors**: Boxiang Wang; Huizhi Chen; Zhiquan Wang; Zhaolin Yuan; Chao Yao

**Affiliation**: University of Science and Technology Beijing

**Abstract**

> Recent advances in vision-language-action (VLA) models have demonstrated strong generalization in robotic manipulation, yet long-horizon execution remains vulnerable to perception and control disturbances. Existing monitors detect anomalies but lack physical attribution, while rollback recovery can discard valid progress. Moreover, failure annotations remain costly despite the availability of successful demonstrations. To address these challenges, we propose a runtime diagnosis-to-recovery framework, that leverages successful executions as both priors for learning execution consistency and references for corrective recovery. We construct pseudo-inconsistent samples from successful trajectories to learn joint execution consistency, while independently modeling factor-wise marginal deviations. At runtime, joint consistency scoring detects execution anomalies, while calibrated marginal evidence identifies the affected physical factors. The resulting diagnosis guides recovery target selection from successful execution experience, enabling targeted local corrections while preserving valid task progress. Extensive experiments on LIBERO-10, SimplerEnv, and real-world manipulation tasks demonstrate that SAVER achieves 92.70\% ROC-AUC on LIBERO-10, outperforming the strongest reported baseline by 12.50 percentage points, and 84.13\% factor-level attribution accuracy, while improving end-to-end task success from 85.46\% to 92.24\% without retraining the underlying VLA policy.

**Key findings**

- **Finding**: SAVER 在 LIBERO-10 上取得 92.70% 的 ROC-AUC，比最强已报道基线高 12.50 个百分点，因子级归因准确率 84.13%，并在不重训底层 VLA 的前提下把端到端成功率从 85.46% 提升到 92.24%。
- **Inference**: 成功轨迹既能提供一致性先验又能提供合法的恢复参考，因此无需昂贵的失败标注也能做精确纠错。
- **Recommendation**: 给长时程 VLA 加运行时保障时，优先做因子级诊断再选局部恢复目标，而不是一律回滚到早期状态。

**Key figures**

*Framework - Comparison between existing recovery methods and our runtime diagnosis-to-recovery framework SAVER. After an execution anomaly occurs, rollback returns the robot to an earlier state, discard*

![SAVER: Leveraging Successful Demonstrations for Anomaly Diagnosis and Factor-Guided VLA Execution Recovery - framework](res/2612.16278_framework.png)

*Result - Overview of our runtime diagnosis-to-recovery framework SAVER. Observations and robot states are jointly encoded for threshold-based anomaly detection, while factor-wise evidence identifies*

![SAVER: Leveraging Successful Demonstrations for Anomaly Diagnosis and Factor-Guided VLA Execution Recovery - result](res/2612.16278_result.png)

**Why this ranks #21**: SAVER 只用成功执行做学习：从成功轨迹构造伪不一致样本以学到联合执行一致性，同时独立建模轨迹、朝向与夹爪的因子级边缘偏差，运行期由一致性打分检出异常、由校准后的边缘证据定位受影响物理因子，再据诊断选恢复目标；LIBERO-10 上 ROC-AUC 达 92.70%，因子级归因准确率 84.13%。

---

### 22. Learn, Then Edit: LLM-Agent Weight-Space Programming for Continual VLA Learning

**arXiv**: [2612.16706](https://arxiv.org/abs/2612.16706) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, continual-learning, lora-editing, llm-agent, catastrophic-forgetting, School of Mechanical and Aerospace | **Categories**: cs.RO | **Pages**: 8

**Authors**: Zirui Li; Zhiqi Mao; Dongming Wu; Qihang Huang; Yangang Ren; Boyu Ma; Ziwei Liu; Chen Lv

**Affiliation**: School of Mechanical and Aerospace Engineering, Nanyang Technological University; MMLab, The Chinese University of Hong Kong; S-Lab, College of Computing and Data Science, Nanyang Technological University

**Abstract**

> Vision-language-action (VLA) policies must keep acquiring skills after deployment, but fine-tuning them on a new task can erase the skills they already have. We present, to the best of our knowledge, the first study of weight-space programming (WSP) for continual learning of VLA manipulation policies, in which a language-model agent reads and edits network weights directly. In our learn-then-edit method, ALTER (Agent-Led Tuning-free Editing for Robots), gradient-based LoRA fine-tuning learns the new task; an LLM agent, GPT-6 Astra, then writes a short, gradient-free program that keeps the low-rank update active on new-task inputs and suppresses it on old-task inputs, using seven tools and a fixed budget of closed-loop practice rollouts. On $π_{0.5}$ with LIBERO-PRO tasks that swap the objects of a known instruction, LoRA raises new-task success from 20.0% to 73.7% but lowers old-task success from 97.5% to 26.0%. In four independent agent sessions of under one hour each, editing cuts this forgetting by 88-94%. Fixed editing programs retain 30-58 points more old-task success than EWC-, O-LoRA- and InfLoRA-style training at comparable new-task success, and the effect holds across tasks, seeds and a two-task sequence.

**Key findings**

- **Finding**: 在 π0.5 的 LIBERO-PRO 换物体任务上，LoRA 把新任务成功率从 20.0% 提到 73.7%，却让旧任务从 97.5% 掉到 26.0%；四次一小时内智能体会话的权重编辑把这段遗忘削减了 88% 到 94%，并比 EWC、O-LoRA、InfLoRA 类训练多保住 30 到 58 个点。
- **Inference**: 把遗忘问题转成权重空间的编程问题，用一个强度参数在保持与遗忘之间连续调节，比再训一套正则化更省数据。
- **Recommendation**: 需要在部署后不破坏旧技能时，先做梯度微调再让智能体读权重统计并写编辑程序，而非叠加正则项。

**Key figures**

*Framework - Learn-then-edit. (a) Gradient LoRA learns a new task but erases old skills; an LLM agent edits the LoRA weights with a closed-form program, without gradients, and restores them. Bars: held-out*

![Learn, Then Edit: LLM-Agent Weight-Space Programming for Continual VLA Learning - framework](res/2612.16706_framework.png)

*Result - Overview. Gradient LoRA learns the new task; in a budgeted session, marked by the dashed box, an LLM agent reads layer statistics, writes a program that edits A, and verifies it on practice ro*

![Learn, Then Edit: LLM-Agent Weight-Space Programming for Continual VLA Learning - result](res/2612.16706_result.png)

**Why this ranks #22**: ALTER 用先学后改做 VLA 持续学习：梯度 LoRA 先学会新任务，再由 GPT-6 Astra 智能体写一段无梯度程序直接编辑低秩更新，使其在新任务输入上保持激活、在旧任务输入上被抑制；π0.5 上新任务成功率从 20.0% 升到 73.7%，四次一小时内会话把旧任务遗忘削减 88% 到 94%。

---

### 23. Benchmarking and Improving Robot Policies under Timing Shifts of Uncontrolled Partners

**arXiv**: [2612.17541](https://arxiv.org/abs/2612.17541) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, bimanual-collaboration, timing-shift, action-chunking-leakage, policy-benchmark, Seoul National University of Science and | **Categories**: cs.AI, cs.RO | **Pages**: 41

**Authors**: Hyeongmin Lee; Seonghu Jeon; Sunghwan Hong; Jaeyoon Jung; Suhwan Choi; Jin Hyeon Kim; Seungryong Kim; Yunsung Lee

**Affiliation**: Seoul National University of Science and Technology; KAIST; ETH Zurich; maum.ai; Seoul National University

**Abstract**

> A robot arm that works with an uncontrolled partner, such as another robot or a person, must keep pace with that partner. We ask whether a policy learned from demonstrations can keep pace with a partner whose timing differs from that of its demonstrations. To find out, we introduce CollaParte, a benchmark built from bimanual demonstrations in which the two arms no longer share one policy. The learned policy controls only the left arm, and the right arm moves on its own as the partner. The partner keeps its role and trajectory but changes its timing by pausing or by moving slower or faster. We find that the success rates of current policies drop sharply under these changes. When the partner takes a long pause at a point where the left arm must wait for it, as in a handover, the success rate of $π_{0.5}$ falls from 46% to 10%. Yet the same policy recovers its full 46% success if held still until the partner is ready. The policies know what to do, but not when. They follow the timing of their demonstrations rather than their partner's. We trace this to action leakage in action chunking. While a policy waits, the chunk of actions it learns to predict already contains the departure that follows the wait, so it learns to guess when to move on instead of waiting for its partner. We propose Fermata, three simple remedies that prevent early departures: they replace the leaked departure with the held waiting pose, mask it from the loss, or hold the left arm with a learned wait detector. Each remedy more than doubles the success rate of $π_{0.5}$ under long pauses, from 10% to between 27% and 34%. On a physical bimanual robot, replacing this departure with the held waiting pose raises success under an 8 s pause from 22% to 50%.

**Key findings**

- **Finding**: π0.5 在搭档保持演示时序时成功率 46.4%，一旦搭档停顿 8 到 16 秒便跌到 9.8%；Fermata 的三种修补把长停顿成功率抬到 27% 到 34%，真机上把 8 秒停顿下的成功率从 22% 提到 50%。
- **Inference**: 等待期间被预测的动作块里已经包含了随后的起步动作，策略因此学会猜时机而不是等搭档。
- **Recommendation**: 训练协作或交接任务时，检查动作分块是否把等待后的动作泄漏进了等待段，必要时用保持位替换或屏蔽该项。

**Key figures**

*Framework - Timing shifts of an uncontrolled partner in CollaParte. (a) The ego (L) is the learned policy under test, and the partner (R) replays its recorded motion with the Original timing, a pause, o*

![Benchmarking and Improving Robot Policies under Timing Shifts of Uncontrolled Partners - framework](res/2612.17541_framework.png)

*Result - Test partner conditions. The right arm (R, partner) follows the demonstrated timing (Original),*

![Benchmarking and Improving Robot Policies under Timing Shifts of Uncontrolled Partners - result](res/2612.17541_result.png)

**Why this ranks #23**: CollaParte 把双臂演示拆成受测左臂与不受控搭档右臂，只改搭档的时序（停顿 1 到 2 秒或 8 到 16 秒、速度 0.5 倍或 1.5 倍）；π0.5 成功率从原时序的 46.4% 掉到 9.8%，根源是动作分块中的动作泄漏，Fermata 三种修补把长停顿成功率拉回 27% 到 34%，真机 8 秒停顿从 22% 升到 50%。

---

### 24. $Σ$-0: Learning Humanoid Dexterous Whole-Body Manipulation from Any Demonstration

**arXiv**: [2612.18396](https://arxiv.org/abs/2612.18396) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, humanoid-dexterity, cross-embodiment-data, fingertip-supervision, whole-body-control, Shanghai Jiao Tong University | **Categories**: cs.CV, cs.LG, cs.RO | **Pages**: 13

**Authors**: Sheng Yin; Rui Li; Jiabao Tang; Yingzhu Wang; Hanfang Liang; Qingyao Xu; Zibo Zhou; Jiayue Du; Weixin Li; Yue Hu; Yunhong Wang; Siheng Chen

**Affiliation**: Shanghai Jiao Tong University; Beihang University; Beijing Zhongguancun Academy; University of Michigan

**Abstract**

> Humanoid demonstrations now come from diverse sources, including teleoperation through different whole-body controllers, wearable human motion capture, and public online datasets. However, existing interfaces tie each demonstration to how it was collected: hardware-matched geometric interfaces such as UMI transfer across robots only when the capture gripper and wrist camera are replicated on the robot, while controller-native interfaces such as SONIC's motion tokens are tied to their source robot-controller configuration and require frequent re-adaptation as that configuration changes. This limits direct pooling of demonstrations across systems. To address this limitation, we present $Σ$-0, which learns from achieved geometry: head, root, and wrist poses and ten fingertip positions, computed from measured states by forward kinematics or from human motion tracking. Each source provides these labels without matching hardware or converting data into a controller's action space. To make such lossy labels sufficient, $Σ$-0 supervises fingertips where they act in the scene and executes predicted chunks continuously under inference and tracking delays, using one whole-body controller fixed across all tasks and sources. On three local G1 tasks, adding human demonstrations and a second teleoperation source raises mean success from 53.3% to 83.3% in distribution and from 8.3% to 61.7% on objects unseen in the initial teleoperation pool. Policies trained entirely on public demonstrations achieve 65-100% success across five evaluated tasks, including the first stage of a longer sorting sequence. These results show that dexterous whole-body demonstrations can be reused across collection systems without matching hardware or controllers.

**Key findings**

- **Finding**: 在三个本地 G1 任务上，Σ-0 加入人体示教与第二种遥操作来源后，同分布平均成功率从 53.3% 提升到 83.3%，未见物体上从 8.3% 提升到 61.7%；完全用公开示教训练的策略在五个任务上取得 65% 到 100% 成功率。
- **Inference**: 用已达几何而非控制器原生动作作为接口，能把不同采集系统、不同硬件的示教直接池化而无需重放转换。
- **Recommendation**: 汇集跨来源的人形示教时，优先统一到头根腕位姿加指尖位置的已达几何标签，而不是逐个适配控制器。

**Key figures**

*Result - Overview of Σ-0. Stage 1: every source is converted to achieved geometry rt (head, root, and wrist poses with wrist-local fingertips) by forward kinematics of measured states or by human tra*

![$Σ$-0: Learning Humanoid Dexterous Whole-Body Manipulation from Any Demonstration - result](res/2612.18396_result.png)

**Why this ranks #24**: Σ-0 不再绑定示教来源，而是统一从已达几何学习：头、根、腕位姿加十个指尖位置，各来源用正向运动学或人体动作捕捉给出标签，再用同一个全身控制器执行；三个本地 G1 任务上加入人体示教与第二种遥操作来源后，同分布平均成功率从 53.3% 升到 83.3%，未见物体从 8.3% 升到 61.7%。

---

### 25. Lento 1.0: Unlocking Real-time Generalist Robot-Use Agents via Minimal-Complete Interfaces

**arXiv**: [2612.18627](https://arxiv.org/abs/2612.18627) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, agent-robot-interface, inverted-u-effect, real-time-latency, open-weight-vlm, Tsinghua University | **Categories**: cs.RO | **Pages**: 48

**Authors**: Yixian Zhang; Yi Nie; Zuojun Li; Huanming Zhang; Jing Wei; Zhipeng Hu; Wenbo Li; Jiakai Zhou; Ke Cheng; Xu Fu; Zhijun Chen; Chunyang Zhu

**Affiliation**: Tsinghua University; Striding AI; Infinigence; Zhongguancun Academy

**Abstract**

> Robot-use agents (RUAs) built on large proprietary vision-language models (VLMs) generalize beyond specialist visuomotor policies, yet remain too slow for real-time control due to remote APIs, verbose chain-of-thought (CoT) code, and growing visual histories. Compact open-weight VLMs run far faster but lag sharply on manipulation, while direct training over unconstrained coding obscures what drives generalist control. We study the action-and-feedback layer between a VLM and robot hardware, termed the Agent-Robot Interface (ARI), and uncover a bias-variance trade-off. Missing primitives or closed-loop feedback cause approximation bias, whereas redundant APIs and unconstrained coding inflate finite-data learning variance. Balancing both reveals an inverted-U effect of ARIs favoring a Minimal-Complete ARI (Min ARI) regime near expressivity saturation. Within this regime, manipulation reduces to core primitives governed by semantic-spatial grounding, 3D relative motion, and closed-loop self-correction, enabling zero-shot transfer to unseen benchmarks and physical robots. Guided by these findings, we introduce Lento 1.0, an open-weight RUA built on Qwen3.8-27B at a concrete Min ARI via pure-simulation closed-loop SFT on 6.6k trajectories without RL or real-robot data. Lento internalizes all three capabilities without explicit CoT over compact structured inputs and outputs. At runtime, RUAInfer combines cloud and cloud-edge acceleration to cut turn-to-turn latency. Across eight simulation benchmarks spanning four seen and six unseen splits, six general multimodal benchmarks, and three physical robots covering cluttered manipulation, disturbance recovery, and unseen tasks such as Sudoku, Lento outperforms open-weight RUAs and approaches GPT-6 Astra while preserving general knowledge, achieving 0.89s network-excluded real-world end-to-end latency, over 10x faster than GPT-6 Astra.

**Key findings**

- **Finding**: 最小完备接口保留接近无约束上限的成功率（61.3% 对 63.5%），Lento 1.0 用约 6.6k 条纯仿真闭环轨迹 SFT 而不用 RL 与真机数据，达成 0.57 秒中位仿真交互延迟与 0.89 秒网络外真机端到端延迟，比 GPT-6 Astra 快 10 倍以上。
- **Inference**: 接口缺原语会带来逼近偏差、接口冗余会带来有限数据下的学习方差，二者平衡出的倒 U 顶点才是通用控制的最优点。
- **Recommendation**: 选机器人接口时先枚举必需原语并补上闭环自校正，再用零样本权重曲线验证是否落在最小完备区间。

**Key figures**

*Framework - Overview of Lento 1.0. (a) Trained purely in simulation across four benchmark sources, Lento transfers zero-shot to six unseen simulation splits and three physical robots (Franka, ARX X5, an*

![Lento 1.0: Unlocking Real-time Generalist Robot-Use Agents via Minimal-Complete Interfaces - framework](res/2612.18627_framework.png)

*Result - The Inverted-U Effect of Agent-Robot Interfaces (ARIs). Dashed curve: empirical weighted success rate of zero-shot GPT-6 Astra across LIBERO-Pro, RoboTwin, and RoboCasa (Figure 3a) as ARI ex*

![Lento 1.0: Unlocking Real-time Generalist Robot-Use Agents via Minimal-Complete Interfaces - result](res/2612.18627_result.png)

**Why this ranks #25**: Lento 1.0 把 VLM 与机器人之间的动作与反馈层定义为 Agent-Robot Interface，并发现接口表达力的倒 U 效应，据此在最小完备接口处构建基于 Qwen3.8-27B 的开源权重机器人使用智能体，仅用 6.6k 条纯仿真闭环轨迹做 SFT；配合 RUAInfer 与云边协同加速，网络外真机端到端延迟 0.89 秒，比 GPT-6 Astra 快 10 倍以上。

---

### 26. NetVLA: Networked Vision-Language-Action Models for Coordinated Multi-Robot Manipulation

**arXiv**: [2612.17748](https://arxiv.org/abs/2612.17748) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, multi-robot, edge-server-reasoning, persistent-3d-scene, collaborative-manipulation, University of Nebraska-Lincoln | **Categories**: cs.RO | **Pages**: 13

**Authors**: Jiahe Cao; Qiang Liu

**Affiliation**: University of Nebraska-Lincoln

**Abstract**

> Coordinated manipulation among independently controlled robots requires shared task understanding and compatible action execution, under partial observations and evolving workspace dynamics. However, independently executed VLA policies lack a shared reasoning basis for consistent team coordination, whereas centralized joint-action policies make local action updates dependent on varying robot-server communication delays. In this paper, we propose NetVLA, a new networked VLA model for temporally and spatially coordinated multi-robot manipulation. The fundamental idea is to centralize team reasoning over a common scene representation on an edge server, while retaining robot-specific action generation in individual robots. We design a persistent 3D scene that fuses partial observations across robots and time, while preserving useful spatial evidence and limiting stale information. We adopt a shared reasoning backbone to produce common coordination information and robot-specific contexts, and develop local 3D action experts to generate individual action chunks. Moreover, we design a three-stage training procedure with complementary losses to align shared reasoning with local action generation and promote task coordination through collaboration-phase supervision. We evaluate NetVLA in RoboFactory involving two to four robots, where results show that NetVLA achieves 80.9% mean success, exceeding pi0.5 by 17.7 percentage points.

**Key findings**

- **Finding**: 在 RoboFactory 的两到四机器人协作上，NetVLA 平均成功率 80.9%，超过 π0.5 的 17.7 个百分点，八个任务中六个取得最高成功率；仅有部分腕部观测时成功率 70.5%，最强基线为 19.0%。
- **Inference**: 把共享推理与本地动作生成分离，既避免中央式联合动作受通信延迟牵制，又能让各机器人共享同一任务理解。
- **Recommendation**: 做多机器人协作时，先建好跨机器人与时间的持续 3D 场景表示，再把动作头留在各机器人本地以抵抗网络抖动。

**Key figures**

*Framework - Overview of NetVLA. Each robot uploads 3D tokens to the edge server, which returns a coordination state and a per-robot context. Orange and blue mark data from Robot 1 and Robot N, and dashed*

![NetVLA: Networked Vision-Language-Action Models for Coordinated Multi-Robot Manipulation - framework](res/2612.17748_framework.png)

**Why this ranks #26**: NetVLA 把团队级推理集中到边缘服务器、动作生成留在各机器人本地：服务器维护跨机器人与时间融合的持续 3D 场景并给出协同信息与机器人专属上下文，本地 3D 动作专家各自生成动作块；在 RoboFactory 的两到四机器人任务上平均成功率 80.9%，比 π0.5 高 17.7 个百分点。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- world_embodied axis final count: 26
- Wild-cards in this axis: 0
- Figure assets: 2026-12-14/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-14_world_embodied_entry.md`.
