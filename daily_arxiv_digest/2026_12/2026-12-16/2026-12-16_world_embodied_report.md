# Mine Arxiv Daily Digest - 2026-12-16 (具身智能与世界模型 Axis, 21 papers)

**Generated**: 2026-12-16 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-15 (announced 2026-12-16 01:00 UTC)

**Batch window**: 2026-12-09T19:00:00Z .. 2026-12-15T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: world_embodied (21 papers, base 18, cap 35)

**Directions**: world_model (10), embodied (11)

**Selection**: 21 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 世界模型、学习型模拟器与具身智能，含移动操作、人形控制、触觉反射、VLA 策略与真机部署

**Wild-card**: 0 篇 —— world_model 63 篇、embodied 268 篇够格候选都远超本轴 21 个席位，名额全部由同轴内更靠前的论文占满，没有启用任何补位名额。

本轴 21 篇 vs 基准 18，超基准 3：world_model 10 篇（基准 7，超 3）、embodied 11 篇（基准 11，正好打满）。world_model 的 2 篇 rel≥9 与 embodied 的 8 篇 rel≥9 全部入选，多出的 3 个名额来自其他轴让出——本轮 duplex_speech 让出 6 个、llm_mllm 让 1 个，由 rl（+4）与本轴（+3）平分，全轴没有 rel≥9 落选，未撞到轴上限 35。

---

## 世界模型与学习型模拟器 · `world_model` (10 papers)

10 篇继续修「规划器与世界模型的接口」。RoboWorld4D 用刚体运动耦合预测度量 4D 场景运动并引导策略，LIBERO 96.1%、比 DiT 基线快近 20 倍、真机 10 Hz；Planning from Imitation 给 JEPA 加慢特征闭式距离，PushT 成功率 84.6% 对 69.8%；LRTI 每步一次 Gauss-Newton 更新剩余计划，均值任务 69% 升到 83%；Bri4Dge 用 4D 点轨迹让 VLM 编辑几何计划，FurnitureBench 20.8% 升到 47.5%；AP-JEPA 用各向异性预测器解旋转歧义。

### 1. RoboWorld4D: A Coherent 4D World Model Toward Real-Time Scene Forecasting for Robotic Manipulation

**arXiv**: [2612.23210](https://arxiv.org/abs/2612.23210) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, 4d-world-model, robotic-manipulation, point-trajectory, rigid-motion-coupling, real-time-policy, Technical University of Munich | **Categories**: cs.CV, cs.RO | **Pages**: 19

**Authors**: Penglin Li; Weihang Li; Wanli Ma; Qizhen Ying; Yuan Feng; Brian Sheil; Guangming Wang; Benjamin Busam

**Affiliation**: Technical University of Munich; MCML; University of Cambridge; University of Oxford

**Abstract**

> Predictive world models for robotic manipulation face a trade-off between computational cost and physical fidelity. While generative video and latent models require heavy computation and lack metric 3D precision, point-based approaches either compute dense flow across static backgrounds or track isolated query points without capturing the coherent motion of interacting scenes. We introduce RoboWorld4D, a 4D world model that predicts metric 3D scene motion at arbitrary query locations in a single feed-forward pass. By separating scene encoding from trajectory decoding, RoboWorld4D focuses computation selectively on interacting bodies. To capture the intrinsic co-motion of the physical world without object masks, we introduce Rigid Motion Coupling (RMC), which estimates pairwise motion affinities and pulls point predictions towards shared rigid motions via differentiable registration. RoboWorld4D integrates physically coherent trajectories as an explicit 3D goal flow to guide a closed-loop action policy. Across simulation benchmarks, RoboWorld4D achieves success rates of 96.1% on LIBERO and 87.2% on ManiSkill3 while running nearly 20$\times$ faster than Diffusion Transformer-based baselines. On a Franka arm, RoboWorld4D turns coherent 3D scene forecasts into real-time guidance at 10 Hz, outperforming the evaluated real-world baselines in success rate and efficiency, with a success rate exceeding that of the Diffusion-Transformer baseline by over 2$\times$. Project page: https://cnlintum.github.io/RoboWorld4D/

**Key findings**

- **Finding**: 世界模型有 240M 参数（其中 124M 参与训练、116M 图像与文本编码器冻结），单次预测耗时 26 ms；LIBERO 上 DP 策略平均成功率 96.1%（0.39B 参数），ManiSkill3 上 87.2%，推理比 Diffusion Transformer 基线快近 20×。
- **Inference**: 把场景编码与轨迹解码解耦、只在交互体上分配算力并显式输出 3D goal flow，使 4D 预测能以 26 ms 量级进入闭环控制，因此可替代高开销的像素级视频世界模型做实时引导。
- **Recommendation**: 做实时操作引导时可直接复用其 goal-flow 接口；但需注意预测误差的相关结构：独立 1 cm 误差就把 DP 策略成功率从 42.3% 降到 34.3%、5 cm 降到 29.0%，而共享偏移在 10 cm 内仍保持 42.3–44.0%。

**Key figures**

*Framework - RoboWorld4D learns coherent future motion guidance for robotic policy. By separating scene encoding (F) from trajectory decoding, RoboWorld4D predicts metric 3D point trajectories at arbitra*

![RoboWorld4D: A Coherent 4D World Model Toward Real-Time Scene Forecasting for Robotic Manipulation - framework](res/2612.23210_framework.png)

*Result - RoboWorld4D pipeline. Top: four-frame agent-view history Ht, action history ah*

![RoboWorld4D: A Coherent 4D World Model Toward Real-Time Scene Forecasting for Robotic Manipulation - result](res/2612.23210_result.png)

**Why this ranks #1**: 面向机器人操作的 query-centric 4D 世界模型：单次前向即可在任意查询点预测度量级 3D 运动，并用 Rigid Motion Coupling（RMC）在无物体掩码下约束刚性共动；LIBERO 96.1%、ManiSkill3 87.2%，比 DiT 基线快近 20×，还以 10 Hz 的 3D goal flow 驱动 Franka 实机策略。

---

### 2. Planning from Imitation: Slow Features and On-Policy Data for JEPA World Models

**arXiv**: [2612.22322](https://arxiv.org/abs/2612.22322) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, jepa-world-model, goal-conditioned-planning, slow-features, on-policy-data, push-t, University of Electronic Science and | **Categories**: cs.LG, cs.RO | **Pages**: 21

**Authors**: Zihao Ren; Shuyuan Zhu; Feiyu Chen; Yajun Qiu; Jinyu Qiu; Jiamu Hu; Zihao Wang; Wanmin Wu

**Affiliation**: University of Electronic Science and Technology of China

**Abstract**

> Joint-embedding predictive architecture (JEPA) world models learn latent dynamics from offline trajectories without reconstruction, and reach a goal by searching for actions whose predicted embedding approaches the goal embedding. However, the same trajectories can also train a goal-conditioned imitation policy without search, and the standard protocol does not show in which cases planning outperforms such a policy. In experiments with LeWM on four tasks, we observe that imitation can outperform the planner by a wide margin under this protocol, in which the start and the goal lie on one training trajectory; on PushT, both fail on most episodes once the goal is taken from another trajectory, where planning is expected to help. We attribute these failures to two problems: the latent $L_2$ distance saturates beyond a short range and provides no search direction toward distant goals, and the learned predictor is optimistic about the plans that the search selects. To address both problems, we propose Planning from Imitation, a planner that initializes its search from the imitation policy, scores plans with a closed-form slow-feature distance on the frozen latent, and refines its predictor and policy on its own trajectories. At the planning cost of LeWM, it solves 84.6% of official and 59.4% of cross-trajectory goals on PushT, against 69.8% and 8.2% for imitation trained on the same data; it outperforms imitation in every PushT setting and is the best planner in every PushT and Cube setting. Code is available at https://github.com/rzh-98/planning-from-imitation.

**Key findings**

- **Finding**: PushT 上其规划器解出 84.6% 官方目标与 59.4% 跨轨迹目标，而同一数据训练的模仿策略为 69.8% 与 8.2%；潜在 L2 距离在 10 像素处已达最大值的 50%、30 像素处达 90%。
- **Inference**: 潜在距离饱和导致规划无法为远距离目标提供搜索方向，改成冻结表征上的慢特征距离并叠加 on-policy 自训练，即可在与 LeWM 相同的规划成本下把搜索导向远处目标。
- **Recommendation**: 在 JEPA 模型上做规划前，先测 start–goal 距离在 10–30 像素区间内 latent L2 是否已饱和；若饱和，应复现 SFA 慢特征代价与自采轨迹精修，而不是单纯加大搜索预算。

**Key figures**

*Framework - Three findings on planning with a JEPA world model. (1) PushT: imitation outperforms planning with the LeWM predictor on the training trajectories and falls behind beyond about 20 pixels fro*

![Planning from Imitation: Slow Features and On-Policy Data for JEPA World Models - framework](res/2612.22322_framework.png)

*Result - Imitation works near the training trajectories. (a) The five start–goal settings (Sec. 3.1). (b) PushT success against the distance of the start–goal pair from the training trajectories (250*

![Planning from Imitation: Slow Features and On-Policy Data for JEPA World Models - result](res/2612.22322_result.png)

**Why this ranks #2**: 指出 JEPA 世界模型的两个失效根源——潜在 L2 距离短程外饱和、预测器对搜索选出的计划过度乐观，并提出以模仿策略初始化搜索、在冻结表征上用解析慢特征（SFA）距离打分、再用自采轨迹精修；PushT 官方目标 84.6%、跨轨迹目标 59.4%，远高于同数据模仿策略的 69.8% 与 8.2%。

---

### 3. From Representation Learning to Reshaping Latent Geometry in World Models

**arXiv**: [2612.19374](https://arxiv.org/abs/2612.19374) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, latent-geometry, metric-consistency, goal-conditioned-planning, cem-planning, world-model, Carnegie Mellon University | **Categories**: cs.LG | **Pages**: 22

**Authors**: Rémi Al Ajroudi; Oumayma Bounou; Frederike Dümbgen

**Affiliation**: Carnegie Mellon University; New York University

**Abstract**

> Latent world models encode high-dimensional observations into compact representations, where the dynamics can be learned and used for planning. Their representation quality is typically evaluated based on few-step prediction accuracy, while goal-conditioned planning aims to minimize the distance between long-term predictions and an encoded goal. In this work, we show that without proper supervision, the representation's metric consistency is poor, meaning that latent distances do not align well with the optimal cost of reaching the goal. We then reshape latent geometry using these costs and generalize the method through temporal ordering within recorded trajectories. Next, we show that geometry reshaping does not require extensive visual representation learning. We introduce an inexpensive test for representation sufficiency, based on the recovery of task-relevant state variables. We show empirically that this test is an early indicator that adaptation in latent space may be worthwhile. After two epochs of visual training in TwoRoom, a checkpoint fixed in advance, the representation already passes our sufficiency test, but CEM planning success is only 11%. Freezing the encoder and continuing training in latent space raises success to 88% with proportional task-distance supervision and 90% with temporal ordering, compared with 27% using the base objective. Continued expensive visual training without reshaping plateaus at 37%.

**Key findings**

- **Finding**: TwoRoom 上 epoch-2 视觉检查点的 CEM 规划成功率仅 11%；冻结编码器、只训练预测器与适配器后升到 88.1%（最短路径监督）与 89.6%（时序排序），基线目标 27.4%、straightening 41.1%（300 个任务均值）。
- **Inference**: 世界模型规划弱不一定是视觉表征信息不足，而可能是潜在欧氏距离与真实任务代价的排序不对齐；把昂贵的视觉训练换成冻结编码器后的低维几何重塑，性价比高得多。
- **Recommendation**: 复现时可先跑 300 个固定 start–goal 对做 metric consistency 相关性检查，再决定投入方向：文中继续视觉训练到 3 小时量级仍只有 33–35%，而时序排序端到端 53 分钟就达 88–90%。

**Key figures**

*Framework - Distance correlation study. We plot latent distances before reshaping and after 10,000 adapter and predictor updates with Ls, Lgeo, or Lorder in TwoRoom. Each point shows the me- dian distan*

![From Representation Learning to Reshaping Latent Geometry in World Models - framework](res/2612.19374_framework.png)

*Result - Planning success study. We plot plan- ning success versus shortest-path distance from start to goal in TwoRoom. All methods use the same epoch-2 visual checkpoint and training bud- get. Base*

![From Representation Learning to Reshaping Latent Geometry in World Models - result](res/2612.19374_result.png)

**Why this ranks #3**: 提出 latent metric consistency 概念，并证明用任务最短距离或轨迹内时序顺序做监督即可重塑潜在几何；TwoRoom 的 epoch-2 视觉检查点 CEM 规划成功率仅 11%，冻结编码器做潜在空间重塑后到 88%（任务距离监督）与 90%（时序排序），基线目标 27%，继续视觉训练只停在 37%。

---

### 4. Bri4Dge: Bridging Agent Reasoning with World Model Prediction through 4D Point Steering

**arXiv**: [2612.19475](https://arxiv.org/abs/2612.19475) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, 4d-point-trajectory, video-world-model, agent-steering, geometric-plan-editing, robotic-manipulation, Stanford University | **Categories**: cs.CV, cs.RO | **Pages**: 17

**Authors**: Howard Ji; Yang Zheng; Chongkai Gao; Boyang Deng; Yining Hong; Gordon Wetzstein; Leonidas Guibas

**Affiliation**: Stanford University; National University of Singapore

**Abstract**

> Video world models predict the consequences of robot actions, but their predictions are difficult to inspect and correct through pixels alone. We present a world model that exposes its predicted future as metric 3D point trajectories over time, i.e. 4D points, providing an editable geometric plan. The model jointly generates video and point trajectories using a pretrained video diffusion transformer and decodes robot actions solely from the point latent. A vision-language agent inspects the generated trajectories alongside current observations, identifies anticipated task failures, and edits the relevant points. The world model then regenerates video and point trajectories from the edited plan and decodes actions from the regenerated point latent. This connects geometric corrections to both future prediction and action generation. In simulation, agent steering increases average success from 20.8% to 47.5% on four FurnitureBench assembly tasks and from 7.7% to 27.4% on RoboCasa365 composite tasks. These results show that an explicit metric plan lets agent reasoning correct anticipated failures before execution, with the largest gains on long tasks whose later steps depend on earlier ones.

**Key findings**

- **Finding**: 在四个 FurnitureBench 装配任务上，agent 对 4D 点轨迹的编辑把平均成功率从 20.8% 提升到 47.5%；在 RoboCasa365 复合任务上从 7.7% 提升到 27.4%，且后段依赖前段的长任务收益最大。
- **Inference**: 让世界模型的预测暴露为可读、可编辑的度量几何接口，能把 VLM 的高层纠错直接传到动作解码，而不必依赖像素空间里难以定位的修改。
- **Recommendation**: 若要在装配/操作上做 VLM 与世界模型协同，可把点轨迹编辑作为独立后处理层挂在现有点潜变量策略上（先做 30 trials/任务的阶段级完成率评估），不必重训视频骨干。

**Key figures**

*Framework - Steering a world model through its 4D points. (1) From the current observation, the world model generates the fu- ture video together with a metric 4D plan, shown as the tracks of points on*

![Bri4Dge: Bridging Agent Reasoning with World Model Prediction through 4D Point Steering - framework](res/2612.19475_framework.png)

*Result - Overview. Camera images are encoded by the video VAE and the metric point trajectories by our point autoencoder (Sec. 3.2). The point latent is added to the tokens of a pretrained video diff*

![Bri4Dge: Bridging Agent Reasoning with World Model Prediction through 4D Point Steering - result](res/2612.19475_result.png)

**Why this ranks #4**: 用预训练视频扩散 Transformer 联合生成未来视频与度量级 4D 点轨迹，动作仅由点潜变量解码，VLM agent 可检查并改写点轨迹后让世界模型重生成——把几何纠错同时连到未来预测与动作生成；四个 FurnitureBench 装配任务平均成功率 20.8%→47.5%，RoboCasa365 复合任务 7.7%→27.4%。

---

### 5. CoFa-Plan: Compact Factorized World Models for Generative Visual Planning

**arXiv**: [2612.24422](https://arxiv.org/abs/2612.24422) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, factorized-world-model, visual-planning, action-chunking, physical-corrections, parameter-efficient, Shenzhen Kaihong Digital Industry | **Categories**: cs.LG | **Pages**: 12

**Authors**: Yilun Wu; Yunjian Zhang; Aobo Li; Mu-Jiang-Shan Wang; Mikael Gidlund; Hong-Yu An

**Affiliation**: Shenzhen Kaihong Digital Industry Development Co., Ltd.; Harbin Institute of Technology; Mid Sweden University; University of Macau

**Abstract**

> Visual goal-conditioned planning depends on the state used for subsequent prediction and action construction. We present CoFa-Plan, a factorized world model and generative planner that carries physical corrections and predicted action consequences into subsequent computation. Training uses physical labels for configuration, dynamics, and relations. At deployment,the planner uses RGB observations, a goal image, and executed actions. Correction writeback retains jointly adjusted configuration, relations, and dynamics offsets in the recurrent state. Predicted-state decoding constructs each action chunk from the preceding chunk's predicted arrival state toward the next generated waypoint. We derive a weighted error decomposition for physical projection and test writeback under both training and rollout interventions. On shared Reacher paths, decoding each action chunk from its predicted arrival state raised selected-candidate success from 70% to 96% across two additional planner initializations. The compact system achieves 98.43% mean success across four environments and three independent training runs with approximately 6.6 million deployed parameters. On 250 long-horizon Cube-double tasks, the Large configuration achieves 81.2% success with a 53.22ms median end-to-end latency of a warmed first planning call.

**Key findings**

- **Finding**: 约 6.6M 部署参数在四个环境、三次独立训练上平均成功率 98.43%；250 个长程 Cube-double 任务上 Large 配置成功率 81.2%，热启动首次规划中位端到端延迟 53.22 ms（同一设置下 LeWM–CEM 为 774.53 ms）。
- **Inference**: 把物理纠错误差以写回方式保留在循环状态、并以预测到达状态解码每段动作，是紧凑世界模型能在长程规划上胜过更大生成式系统的关键机制。
- **Recommendation**: 复现时优先验证两个模块：在 Reacher 路径上从预测到达状态解码每段动作，可把候选成功率从 70% 提升到 96%；同时用 paired writeback vs output-only 对照确认纠错写回的即时与循环效应。

**Key figures**

*Framework - The planning architecture of CoFa-Plan. (a) Visual planning. RGB and action history initialize the factorized state. Flow proposes observable paths; predicted-state decoding alternates IDM act*

![CoFa-Plan: Compact Factorized World Models for Generative Visual Planning - framework](res/2612.24422_framework.png)

*Result - Physical correction has an immediate effect and a recurrent effect. Left: joint MSE over projected coordinates decreases in all four environments, averaging MSE over three frozen training mode*

![CoFa-Plan: Compact Factorized World Models for Generative Visual Planning - result](res/2612.24422_result.png)

**Why this ranks #5**: 提出因子化世界模型与生成式规划器，用物理标签监督 configuration/dynamics/relations 并把纠错写回循环状态，再用上一段的预测到达状态解码下一段动作；约 6.6M 部署参数在四个环境三次独立训练上平均成功率 98.43%，250 个长程 Cube-double 任务 81.2%、热启动首规划中位延迟 53.22 ms。

---

### 6. LRTI: Latent Real-Time Iteration for Per-Step Feedback in World-Model Planning

**arXiv**: [2612.19749](https://arxiv.org/abs/2612.19749) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, latent-planning, real-time-iteration, gauss-newton, action-blocks, model-based-control, University of Pennsylvania | **Categories**: cs.LG, cs.RO | **Pages**: 6

**Authors**: Miaomiao Dai; Yijie Liao; Siyuan Li; Ziyu Xu

**Affiliation**: University of Pennsylvania; National University of Singapore; Carnegie Mellon University

**Abstract**

> Searches with image world models are expensive, so many planners execute several actions between searches without visual feedback. We present latent real-time iteration (LRTI), an execution layer for frozen image world models that predict in action blocks. At every step between two searches, LRTI encodes the newest image and updates the remaining plan with one Gauss-Newton iteration, so later actions collect several corrections before they are executed. It uses only forward rollouts, without backpropagation or retraining, and attaches to existing planners. On LeWM's evaluation tasks in four simulated scenes, under action noise, pushes and a constant action bias, LRTI raises mean task success from 69% to 83%, averaged over five world models, ours and four public ones, each with one planner. With our model and planner it rises from 79% to 91%, against 87% when the same correction is applied only every 5 steps (1 block). In this setting, a search every 25 steps with LRTI reaches 91.0%, against 90.8% for a shrinking-horizon search at every step with about 14 times as many model calls.

**Key findings**

- **Finding**: 四个仿真场景、5 个世界模型（含 4 个公开模型）在动作噪声、推挤与常值偏置共 9 种扰动下，LRTI 把平均任务成功率从 69% 提到 83%；自有模型与规划器从 79% 提到 91%（每 5 步才校正一次为 87%）。
- **Inference**: 用现成图像做局部 Gauss–Newton 校正，可在不重训、不反向传播的前提下拿到接近每步重搜索的鲁棒性：每 25 步搜索 + 每步 LRTI 达 91.0%，而每步收缩时域重搜索以约 14 倍模型调用只有 90.8%。
- **Recommendation**: 若已有块级预测的潜空间规划器，可把 LRTI 直接作为执行层接入，并在有动作噪声/推挤/偏置的扰动集上对比 planner alone、每 5 步校正与每步校正三档，先量化增益再决定是否采用。

**Key figures**

*Framework - Closing the loop between world-model searches (sketch). Under a constant bias (one offset on every action, small arrows), a search-only plan gets no visual feedback between searches, a correct*

![LRTI: Latent Real-Time Iteration for Per-Step Feedback in World-Model Planning - framework](res/2612.19749_framework.png)

*Result - LRTI at one control step (a) and over successive steps (b). (a) The four operations of Sec. III-C give one row of (b). Operation 2 rolls out the plan (top bar) and its shifted copies (bars bel*

![LRTI: Latent Real-Time Iteration for Per-Step Feedback in World-Model Planning - result](res/2612.19749_result.png)

**Why this ranks #6**: 作为冻结图像世界模型的外挂执行层，在两次搜索之间的每个控制步用最新图像对剩余计划做一次 damped Gauss–Newton 迭代更新，只用前向 rollout、不反向传播也不重训；四个仿真场景、五个世界模型（四个公开模型）在 9 种扰动下平均任务成功率从 69% 提到 83%，自有模型与规划器 79%→91%。

---

### 7. WorldEdit: Agents Edit the Weights, a Differentiable World Model Checks and Refines Them

**arXiv**: [2612.21440](https://arxiv.org/abs/2612.21440) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, weight-editing, differentiable-world-model, policy-repair, llm-agents, policy-transfer, University of California | **Categories**: cs.AI, cs.LG, cs.RO | **Pages**: 49

**Authors**: Jia Luo; Jiaqi Bai

**Affiliation**: University of California, Berkeley; ShanghaiTech University

**Abstract**

> A control policy trained on one robot usually fails on a changed one. Two recent ideas repair such a policy from opposite ends: language-model agents that edit its weights, and gradient-based optimisation through a learned, differentiable world model. WorldEdit combines them. Agents write short edit programs for the source policy. A world model, relabelled from the source robot and fine-tuned on twenty seconds of target data, checks their hypotheses about the target's interface without a simulator step, ranks every program in imagination, and supplies gradients. We move a Unitree Go2 walking policy to eight changed quadrupeds in MuJoCo with 30,000 simulator steps per run. After a third of that budget WorldEdit reaches 70% of the source return, against at most 50% for agents alone, gradient loops alone, CMA-ES and a random-edit control; a replication on fresh seeds, read by rules fixed in advance, reproduced all five claims it tested. Not everything holds up: given the whole budget, training from scratch catches up (90% against 85%), on pure changes of dynamics random programs do as well as the agents, and one mixed target defeats the method in most runs. Unchanged on a Unitree G1 humanoid (six targets), WorldEdit reaches 61% after a third of the budget and 87% at its end (other methods: at most 33% and 35%). On a Sharpa Wave dexterous hand with 22 joints that turns an object in its fingers (seven targets) it reaches 62% and 79% (other methods: at most 49% and 62%), restores the source return on both interface targets in every run, and fails on an object of another shape. A brief side check found that the unchanged code also runs on four small systems that are not robots. All experiments are small and in simulation.

**Key findings**

- **Finding**: 在 8 个改动四足目标上（每目标 30,000 仿真步预算），WorldEdit 用前 1/3 预算达到源回报的 70%，而 agents 单用、梯度循环、CMA-ES 与随机编辑均 ≤50%；但给满预算时从头训练可追平（90% 对 85%），且纯动力学变化上随机程序与 agents 表现相当。
- **Inference**: 可微世界模型既能无仿真步地验证 agent 的权重编辑假设、又能为梯度步提供方向，因此中短期预算下的优势最明显，而长预算或纯动力学变化时问题本身可能被从头训练或随机编辑解决。
- **Recommendation**: 这类方法适合预算受限、需快速恢复的迁移场景；复现时应按文中固定规则读结果（20 秒目标数据、30,000 步预算、预先固定的判读规则），并注意一个混合目标在多数 run 中会令该方法失败。

**Key figures**

*Framework - WORLDEDIT at a glance. The four agents and the steps of one round (centre); measured gains and a humanoid target after adaptation (left); the eight quadruped targets after 5k, 10k and 30k si*

![WorldEdit: Agents Edit the Weights, a Differentiable World Model Checks and Refines Them - framework](res/2612.21440_framework.png)

**Why this ranks #7**: 把 LLM agent 写权重编辑程序与可微世界模型校验/提供梯度融合起来：世界模型用目标机器人 20 秒数据重标注并微调，能在无仿真步下检验接口假设、在想象中给程序排序；Unitree Go2 策略迁移到 8 个改动四足（每条 30,000 仿真步预算），前 1/3 预算达源回报 70%（其余方法 ≤50%），G1 人形 61%/87%，22 关节 Sharpa Wave 灵巧手 62%/79%。

---

### 8. ReWAM: A Unified Framework for Representation-Centric Analysis of World-Action Modeling

**arXiv**: [2612.22746](https://arxiv.org/abs/2612.22746) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-action-model, autonomous-driving, representation-analysis, action-conditional-prediction, efficient-inference, Westlake University | **Categories**: cs.CV, cs.RO | **Pages**: 30

**Authors**: Dongxu Wei; Minqing Huang; Tingguang Zhou; Hangning Zhou; Feiyang Tan; Mu Yang; Peidong Liu

**Affiliation**: Westlake University; Afari Intelligent Drive

**Abstract**

> World-action models (WAMs) learn future scene dynamics alongside actions for autonomous driving, yet how world representations affect planning remains unclear. We propose ReWAM, a unified framework for studying how world representations shape planning. Under a common architecture, ReWAM instantiates inverse dynamics model, world model, and world-action model across nine representations spanning VAE latents, visual foundation features, and driving-specific BEV features, while making even implicit foundation latents visually inspectable as videos. We evaluate these models progressively through action recovery, appearance-agnostic world-action consistency, and planning, revealing aligned representation trends and an advantage for visual foundation representations. Within the same framework, we further compare world-action interaction paradigms and introduce a new method that directs world-prediction supervision to action generation during training while retaining action-only inference. ReWAM achieves strong planning performance, reaching 91.6 PDMS on navtest and 39.3 EPDMS on navhard. Its efficient variant retains 91.6 PDMS on navtest at 59 ms, 3.6x faster than inference with future-world generation.

**Key findings**

- **Finding**: 在同一架构下比较 9 种世界表征，视觉基础模型特征在动作恢复与规划上整体占优；WAM 变体达 91.6 PDMS（navtest）与 39.3 EPDMS（navhard），其 ETI 高效变体以 59 ms 保留 91.6 PDMS，比带未来世界生成的推理快 3.6×（比 ITE 变体快 4.8×）。
- **Inference**: 对规划成绩而言，世界模型用什么表征比是否显式生成未来视频更关键；并可把未来世界监督在训练期注入动作分支、推理期只输出动作，从而在几乎不掉点的前提下压缩延迟。
- **Recommendation**: 选自动驾驶 WAM 表征时优先尝试视觉基础模型特征；同时保留“训练期用未来世界监督、推理期仅动作”的开关，用 59 ms / 3.6× 的延迟收益评估是否值得放弃生成式可视化。

**Key figures**

*Framework - Overview of ReWAM. ReWAM provides a unified framework for analyzing how world representations and world-action interaction shape planning. (a) A shared architecture instantiates inverse dyna*

![ReWAM: A Unified Framework for Representation-Centric Analysis of World-Action Modeling - framework](res/2612.22746_framework.png)

*Result - The ReWAM framework. Different clean conditions, prediction targets, and attention masks instantiate (a) IDM, (b) action-conditioned WM, and (c) WAM within a common architecture. Historical*

![ReWAM: A Unified Framework for Representation-Centric Analysis of World-Action Modeling - result](res/2612.22746_result.png)

**Why this ranks #8**: 在统一架构下对 9 种世界表征（VAE latent、视觉基础模型特征、驾驶专用 BEV 特征）实例化 IDM、WM 与 WAM，并用动作恢复、外观无关一致性、规划三阶段评测，发现视觉基础模型特征占优；最强配置达 navtest 91.6 PDMS、navhard 39.3 EPDMS，高效变体以 59 ms 保留 91.6 PDMS，比带未来世界生成的推理快 3.6×。

---

### 9. Just-in-Time Worlds: An Agentic World Model That Grows Where You Go

**arXiv**: [2612.22951](https://arxiv.org/abs/2612.22951) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, agentic-world-model, streaming-video, coding-agent, 2d-box-conditioning, world-building, Zhejiang University | **Categories**: cs.AI, cs.CV | **Pages**: 20

**Authors**: Canyu Zhao; Xunzhi Xiang; Zhu Yu; Wenbo Hu; Kunhao Liu; Hao Chen; Mingyu Liu; Weijie Wang; Hua Geng; Duochao Shi; Liyang Li; Ying Shan

**Affiliation**: Zhejiang University; Tencent ARC Lab; Nanjing University

**Abstract**

> We aim for a world that is not authored in advance but grows wherever the user goes. Such a just-in-time world must create new regions before the user arrives, respond to interactions, and keep evolving outside the current view. Video models generate realistic detail but keep no explicit world state to preserve such changes, whereas coding agents can build and update explicit worlds but cannot practically model every surface and motion in real time. Combining the two requires an interface that agents can construct fast enough to stay ahead of the user and video models can learn from, yet existing proxies such as coarse meshes are slow to build online and costly to pair with real videos for training. Our key insight is that agents only need to specify object-level spatial intent, leaving detailed geometry, appearance, and motion to video priors. Based on this insight, we propose JiT-World, an agentic world model that connects coding agents and a streaming video model through 2D boxes. Agents build 3D boxes and programs for NPCs on demand, and a world engine executes them and projects the boxes into 2D under the user's camera. The video model generates each clip from these 2D boxes together with past clips retrieved by camera pose. Because 2D boxes can be tracked from in-the-wild videos, the video model learns this without expensive 3D annotations or scene reconstruction. Experiments show that JiT-World brings on-demand world construction, persistent user and NPC interaction, and out-of-sight dynamics into one continuously explorable world, which neither video models nor coding agents achieve alone. By delegating world construction and behavior to coding agents and visual realization to video models, JiT-World can directly benefit from future progress in both, with stronger agents building richer and more interactive worlds and stronger video models rendering them more realistically.

**Key findings**

- **Finding**: 在 30 个场景上与 5 个视频生成基线对比，JiT-World 视觉质量评分 3.53（最强基线 3.33），VBench 质量分在最佳基线 1.61 分以内；在 30 个含 96 物体的配对场景上，用 2D 盒子比用 Three.js 粗网格少用 11.43× 输出 token。
- **Inference**: 把世界构建的语义层交给 agent、只把对象级 2D 盒子作为接口传给视频先验，既保留可持久化的显式世界状态，又把在线构建成本压到 agent 可实时产出、视频模型可训练的量级。
- **Recommendation**: 做可探索世界生成时可用“3D 盒子世界 + 2D 投影条件”作为 agent 与视频模型之间的最小接口；消融显示去掉区域注意力会使 keyframe IoU 从 0.960 降到 0.874，接口设计需保留区域条件。

**Key figures**

*Framework - A world that grows where you go. JiT-World builds the world just in time as the user explores. Agents lay out each new region with 3D boxes before the user arrives, and a video model renders*

![Just-in-Time Worlds: An Agentic World Model That Grows Where You Go - framework](res/2612.22951_framework.png)

*Result - Overview of JiT-World. The construction agent expands unexplored regions, while NPC agents and user actions update a shared 3D box world maintained by the world engine. Projected 2D boxes gu*

![Just-in-Time Worlds: An Agentic World Model That Grows Where You Go - result](res/2612.22951_result.png)

**Why this ranks #9**: 让编码 agent 按需构建 3D 盒子世界并投影为 2D 盒子条件，流式视频模型据此生成新区块，免去 3D 标注与在线重建；30 个场景上视觉质量评分 3.53（最强基线 3.33）、VBench 质量分与最佳基线相差 1.61 分以内，且在 30 个 96 物体配对场景上，用 2D 盒子比 Three.js 粗网格少用 11.43× 输出 token。

---

### 10. Resolving Rotational Ambiguity in JEPA World Models with Anisotropic Predictors

**arXiv**: [2612.24874](https://arxiv.org/abs/2612.24874) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, jepa, anisotropic-predictor, rotational-ambiguity, factor-recovery, regularization, Independent Researcher | **Categories**: cs.LG | **Pages**: 39

**Authors**: Carmen Wang; Xin Gao

**Affiliation**: Independent Researcher; Yale University

**Abstract**

> Joint-Embedding Predictive Architectures (JEPAs) learn latent world models, yet dense predictors and isotropic regularizers absorb arbitrary rotations, leaving physical factors entangled. Recovering one factor per coordinate therefore requires both the right subspace and basis. To fix the basis without adding parameters or raising linear predictive risk, we introduce a closed-form anisotropic predictor (AP-JEPA). Its loss provably splits into a rotation-invariant dense-predictor term that selects the subspace and a cross-talk term that aligns coordinates with factors of distinct timescales. However, nonlinear encoders can still fill this subspace with spurious features, such as squares of slow factors. We characterize when whitening and SIGReg prevent this and propose PairSIGReg to jointly regularize consecutive embeddings, recovering the factor subspace for any distinct timescale spectrum. Across six dynamical and image benchmarks, AP-JEPA with PairSIGReg raises average mean correlation coefficient (MCC) from $.636$ to $.778$ while achieving the highest linear readout ($R^2=.902$). Because cross-talk decouples from the subspace, minimizing it in closed form on frozen I-JEPA and V-JEPA preserves linear readout and lifts single-coordinate $R^2$ from~$.10$ to~$.81$. Finally, adding these terms to the LeWM world model improves both its native MCC and its goal-image planning success.

**Key findings**

- **Finding**: 在六个动力学与图像基准上，AP-JEPA + PairSIGReg 把平均 MCC 从 .636 提升到 .778 并取得最高线性读出 R²=.902；在冻结的 I-JEPA 与 V-JEPA 上以闭式方式最小化 cross-talk 可保持线性读出并把单坐标 R² 从约 .10 提到约 .81；加到 LeWM 后目标图像规划成功率 Two-Room 从 85% 升到 100%、Cube 从 72.7% 升到 78.0%。
- **Inference**: JEPA 预测器各向同性会吸收任意旋转导致坐标与物理因子错位，而只需一次不增参数的闭式基变换即可解耦子空间与基，因此改造代价很低且不牺牲线性可预测性。
- **Recommendation**: 若要对 JEPA 类世界模型做可解释性或规划改造，先检查预测器是否各向同性，再套用闭式各向异性基与 PairSIGReg 正则；消融显示在 Two-Room 上规划增益能直接反映到 LeWM 的成功率。

**Key figures**

*Framework - Anisotropic prediction and representation constraints. AP-JEPA fits one coefficient per coordinate. When these coefficients*

![Resolving Rotational Ambiguity in JEPA World Models with Anisotropic Predictors - framework](res/2612.24874_framework.png)

**Why this ranks #10**: 指出稠密预测器与各向同性正则化会吸收任意旋转、使物理因子纠缠，提出闭式各向异性预测器 AP-JEPA 与 PairSIGReg，损失可证分解为选子空间的旋转不变项与对齐时间尺度的 cross-talk 项；六个基准平均 MCC 从 .636 升到 .778、线性读出 R²=.902，冻结 I-JEPA/V-JEPA 上最小化 cross-talk 把单坐标 R² 从约 .10 提到约 .81，加入 LeWM 后规划成功率 Two-Room 85%→100%、Cube 72.7%→78.0%。

---

## 具身智能与机器人学习 · `embodied` (11 papers)

11 篇的重心是「少数据、少算力、少历史丢失」。DIRECT 把人形文本控制直接训成 motion diffusion，训练算力降超 1,000 倍并零样本部署 Unitree G1；Super Visual Mimic 单阶段不到 2 GPU 小时就超过训 41 GPU 小时的基线；DINO-v3 视觉优先 VLA 在 LIBERO 达 96.95%；PHASE 用冻结编码器缓存历史视觉 token，真实 xArm7 上从 20.0% 升到 72.5%；PhAIL 用 3,800 次真机试验排 8 个策略，世界-动作模型 61–68% 高于 VLA 37–52%。

### 11. Direct Text-Driven Humanoid Control as Motion Diffusion

**arXiv**: [2612.22772](https://arxiv.org/abs/2612.22772) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, humanoid-control, text-to-motion, motion-diffusion, differentiable-world-model, zero-shot-tracking, Khoury College of Computer Sciences | **Categories**: cs.CV, cs.GR, cs.RO | **Pages**: 22

**Authors**: Zichong Meng; Zeyu Han; Huaizu Jiang

**Affiliation**: Khoury College of Computer Sciences, Northeastern University; Institute for Experiential Robotics, Northeastern University

**Abstract**

> Text-driven humanoid control either pairs a kinematic motion generator with a separate tracking policy or trains a direct action-space policy via teacher imitation. Both paradigms still rely on a separately trained tracker, incurring heavy compute and semantic degradation when plans cannot be tracked, or imitation errors that guarantee neither physical stability nor text alignment. We eliminate the separate tracking policy with DIRECT, training a direct text-driven humanoid controller in motion space as a motion diffusion model. Combining a denoising Transformer, a closed-loop proprioceptive action head, and a SuperMimic-style differentiable world model into one composite denoiser allows closed-loop actions to be learned implicitly without tracking teachers or action demonstrations. Operating in motion space further unlocks training and post-training in a pretrained motion representation space: frozen text-to-motion retrieval (TMR) perceptual and text-alignment supervision accelerates convergence by 3x in motion quality (FID) and over 5x in text alignment, while extending Representation Distribution Matching (RDM) to the motion domain enables teacher-free post-training for direct one-step generation from text. In practice, DIRECT cuts training compute by over 1,000x relative to two-stage pipelines while supporting both fast generation and zero-shot tracking. On BONES-SEED, one-step DIRECT substantially outperforms UniPhys and surpasses KIMODO + SONIC across train-only (156.6 vs. 205.4 FID; 72.7% vs. 58.5% whole-set R@3) and held-out evaluators (92.0% vs. 88.3% full-data and 87.3% vs. 86.2% test-only R@3). DIRECT also deploys zero-shot on a real Unitree G1 and extends to the physics-based SOMA character, while the zero-noise base model achieves 99.3% zero-shot tracking success with lower local pose error than SONIC (21.0 vs. 28.7 mm MPJPE).

**Key findings**

- **Finding**: 单步 DIRECT 在 BONES-SEED 训练域评估器上 FID 156.6、整集 R@3 72.7%，优于 KIMODO+SONIC 的 205.4 与 58.5%；在留出全量评估器上 R@3 92.0% 对 88.3%；零噪声（τ=0）时同一权重作跟踪器，零样本跟踪成功率 99.3%、局部姿态误差 21.0 mm 对 SONIC 的 28.7 mm。
- **Inference**: 在运动表征空间做 diffusion、并用可微世界模型隐式学闭环动作，可以同时拿到生成质量与实机可部署性，省掉独立跟踪器这一带来语义退化与算力浪费的环节。
- **Recommendation**: 做文本驱动人形控制时，可优先复现“零噪声即跟踪策略”的用法（同权重兼顾生成与跟踪），再用 Motion RDM 后训练换 1 步推理（文中 1k 迭代即可），并复算相对 KIMODO+SONIC 约 1/1200 的训练算力。

**Key figures**

*Framework - DIRECT: direct text-driven humanoid control trained in motion space as an x0-prediction motion diffusion model. Left: Our composite motion denoiser learns closed-loop actions implicitly witho*

![Direct Text-Driven Humanoid Control as Motion Diffusion - framework](res/2612.22772_framework.png)

*Result - Composite motion denoiser. DIRECT composes a denoising Transformer Dθ, a closed-loop action head Aψ, and a differentiable world model Wϕ into one composite denoiser for motion-space diffusion*

![Direct Text-Driven Humanoid Control as Motion Diffusion - result](res/2612.22772_result.png)

**Why this ranks #11**: 把文本驱动人形控制做成运动空间 diffusion：复合去噪器由去噪 Transformer、闭环本体动作头与可微世界模型组成，去掉独立跟踪策略；训练算力比两阶段管线少 1,000× 以上，BONES-SEED 单步生成 FID 156.6 对 KIMODO+SONIC 的 205.4、R@3 72.7% 对 58.5%，零噪声下 99.3% 零样本跟踪成功、MPJPE 21.0 mm 优于 28.7 mm。

---

### 12. From Visual Priors to Actions: Vision-First Language-Conditioned Manipulation

**arXiv**: [2612.24082](https://arxiv.org/abs/2612.24082) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, vla, vision-first, mixture-of-transformers, dino-v3, language-conditioned-manipulation, Sun Yat-sen University | **Categories**: cs.RO | **Pages**: 12

**Authors**: Zijian Song; Jinyang Xiao; Dianmo Sheng; Jiaze Li; Zhenlong Yuan; Liang Lin; Guangrun Wang

**Affiliation**: Sun Yat-sen University; X-Era AI Lab; Kuaishou; Guangdong Key Laboratory of Big Data Analysis and Processing; Institute of Computing Technology, Chinese Academy of Sciences

**Abstract**

> Vision-Language-Action (VLA) models connect language instructions, visual observations, and robot actions, yet reliable manipulation still depends on representations that preserve fine-grained object structure and spatial relations. We study a vision-first language-conditioned policy in which pretrained Vision Transformers (ViTs) serve as the principal policy workspace, while language provides task-level conditioning. We instantiate this design with DINO-v3 and PE-Spatial, which provide dense correspondence and spatially structured visual features, respectively. A standard Mixture-of-Transformers mechanism lets the two visual backbones exchange information across depth, and a hierarchical action readout converts their visual representations into continuous action chunks. Without large-scale robot-action or embodied pretraining, our policy reaches 96.95\% average success on LIBERO and 68.3\% aggregate success on the complete LIBERO-Plus benchmark. On the first 12 RoboTwin tasks under single-task training, it reaches 69.25\% clean and 26.75\% randomized success. On a Franka real-robot platform, it achieves 73.64\% average success across five tasks and tested out-of-distribution scene variations, exceeding both baselines fine-tuned on the same demonstrations. These results support pretrained visual representations as a strong policy workspace for language-conditioned physical manipulation, while the remaining gap under language perturbations and broader multi-task evaluation identifies the next evidence needed for a complete robustness claim.

**Key findings**

- **Finding**: 不依赖大规模机器人动作或具身预训练，策略在 LIBERO 达 96.95% 平均成功率（LIBERO-Plus 完整基准 68.3%），在 Franka 实机 11 个任务条件行上平均 73.64%，高于同演示微调的 π0.5（65.00%）与 OpenVLA（14.55%）；报告的语言扰动子项仅 53.2%，低于 NORA 的 65.1% 与 UniVLA 的 69.6%。
- **Inference**: 预训练视觉基础表征可作为语言条件操作策略的主工作区，但语言指令扰动与更广的多任务评测仍是这套视觉优先设计的明确短板。
- **Recommendation**: 若采用视觉优先方案，应把语言扰动与多任务扩展单列做鲁棒性把关，并注意单任务 RoboTwin 随机化成功率只有 26.75%（干净 69.25%），上真实场景前需要针对随机化补测。

**Key figures**

*Framework - Visual representations carry manipulation. The loop emphasizes the computational path studied in this paper: visual representa- tions connect fine-grained grounding to robot actions, while l*

![From Visual Priors to Actions: Vision-First Language-Conditioned Manipulation - framework](res/2612.24082_framework.png)

*Result - Task-conditioned visual representations are converted into continuous actions. Multi-view observations, a projected language token, and learnable queries enter native DINO-v3 and PE-Spatial*

![From Visual Priors to Actions: Vision-First Language-Conditioned Manipulation - result](res/2612.24082_result.png)

**Why this ranks #12**: 以预训练 ViT（DINO-v3 与 PE-Spatial）作为策略主工作区、语言只作任务级条件，用 Mixture-of-Transformers 让两个视觉骨干在 24 个全局注意力阶段交换信息，再由层级动作读出产生动作块；无大规模机器人或具身预训练即达 LIBERO 96.95%、LIBERO-Plus 68.3%、Franka 实机 73.64%（π0.5 为 65.00%），但语言扰动子项仅 53.2%。

---

### 13. PHASE: History-Aware Perception for Memory-Dependent Robot Manipulation

**arXiv**: [2612.24579](https://arxiv.org/abs/2612.24579) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, memory-dependent-manipulation, history-aware-perception, vla, frozen-memory-encoder, plug-in, Fudan University | **Categories**: cs.RO | **Pages**: 17

**Authors**: Zhiwei Yang; Qingda Hu; Wanruo Zhang; Bingqian Wu; Shanshuai Yuan; Hanwen Huang; Bobin Niu; Zihan Li; Moyang Liu; Ziwei He; Jieru Zhao; Wenchao Ding

**Affiliation**: Fudan University; Shanghai Innovation Institute; Tars Robotics; Shanghai Jiao Tong University; Westlake University

**Abstract**

> In memory-dependent manipulation, the same view can arise at different stages of a task and call for different actions, which vision-language-action (VLA) policies acting on the present observation cannot tell apart. Inspired by one-shot perceptual learning in humans, where a single glimpse of a clear image reshapes how visual cortex represents an ambiguous one, we present PHASE (Perception with History-Aware State Encoding), which treats memory as a context of perception rather than as extra content for a planner or action model. A frozen auxiliary encoder writes the past once into a compact cache, and the current frame reads this history to modulate the policy's own visual tokens, leaving the host architecture intact. The native encoder can thus be fine-tuned or frozen independently of the memory, and training is a single stage with the host's own objective, without annotations or auxiliary losses. PHASE improves all five hosts we test, spanning visuomotor policies, VLAs and a WAM: PHASE-QwenOFT reaches 77.1% average success on RMBench, the state of the art among annotation-free VLA policies, and PHASE raises X-VLA from 12.8% to 58.2% with 0.3% added trainable parameters and OpenWAM from 26.0% to 61.6%. On a real xArm7, PHASE raises X-VLA from 20.0% to 72.5% over four memory-dependent tasks. It also raises X-VLA from 68.0% to 82.8% on the 50 standard RoboTwin 2.0 tasks in clean scenes. The same interface also reads demonstrations: given one RGB-only demonstration, a VLA's success on unseen tasks rises from 15.3% to 66.9%, showing the potential of PHASE for in-context imitation.

**Key findings**

- **Finding**: 在 RMBench 上 PHASE 以 0.3% 新增可训练参数把 X-VLA 从 12.8% 提到 58.2%、OpenWAM 从 26.0% 提到 61.6%，PHASE-QwenOFT 达 77.1% 平均成功率；实机 xArm7 四个记忆任务上 X-VLA 从 20.0% 升到 72.5%；带置信窗口的演示下未见任务成功率从 15.3% 升到 66.9%。
- **Inference**: 记忆依赖操作的瓶颈在于同一视图对应不同阶段的动作，把历史作为感知调制而非新增规划内容，无需改宿主架构就能跨 VLA、视觉运动策略与世界动作模型通用地补上时序信息。
- **Recommendation**: 若现有 VLA 在记忆任务上弱，可直接外挂 PHASE 的“冻结编码器 + 当前帧查询历史”接口（每三帧取一个 past token、单阶段训练），并保留原生编码器可独立微调或冻结的设计。

**Key figures**

*Framework - History-conditioned visual modulation. (a) In the real-robot task Retrieve Orange, the orange is seen before the drawers close; two episodes then pass through the same view and require diffe*

![PHASE: History-Aware Perception for Memory-Dependent Robot Manipulation - framework](res/2612.24579_framework.png)

*Result - PHASE. A frozen memory encoder turns every third past frame and the current frame into one global token each, written once to a cache. The current frame queries this history, and the retriev*

![PHASE: History-Aware Perception for Memory-Dependent Robot Manipulation - result](res/2612.24579_result.png)

**Why this ranks #13**: 把记忆当作感知上下文：冻结辅助编码器把过去帧写入紧凑 cache，当前帧查询历史来调制策略自身视觉 token，宿主架构不变、单阶段训练、无需标注或辅助损失，仅加 0.3% 可训练参数；提升全部五个宿主，PHASE-QwenOFT RMBench 77.1%（无标注 VLA 的 SOTA），X-VLA 12.8%→58.2%、OpenWAM 26.0%→61.6%。

---

### 14. PhAIL: Real-Robot Policy Benchmarking from First Principles

**arXiv**: [2612.16633](https://arxiv.org/abs/2612.16633) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, real-robot-benchmark, leaderboard, active-scheduling, additive-log-odds, droid, Positronic Robotics | **Categories**: cs.AI, cs.LG, cs.RO | **Pages**: 17

**Authors**: Sergey Arkhangelskiy; Dmitry Matov; Vladimir Yakunin; Alexander Sobol

**Affiliation**: Positronic Robotics

**Abstract**

> Benchmarking physical AI across fast reactive policies, slow-thinking language models, and human teleoperators faces a practical trilemma: fixed task suites require re-running every prior model when tasks are added, pairwise arenas discard tied runs and output shifting Elo scores instead of task completion rates, and raw averages confound policy skill with lucky task or session draws. We address this from first principles with a closed-loop real-robot benchmarking framework, deployed as PhAIL (https://phail.ai). By running multi-policy batches on shared tabletop setups, an $L_2$-regularized additive log-odds model separates policy capability from task complexity and session variation, producing calibrated completion rates and 95% confidence intervals across sparse, unequal runs -- even when policies specialize across skills. Using those uncertainty estimates, an active scheduler selects which task and policy subset to run next by maximizing expected information gained per minute of lab time, automatically pairing new models and unseen tasks with fast calibrated reference policies (anchors). Validated on a 10,000-run simulation bank and deployed across 3,800 physical trials on 289 DROID tasks, PhAIL places eight robot policies, four zero-shot large language models, and human teleoperation (95.6%) on one completion scale. Video- and world-action models (61-68%) outperform standard vision-language-action policies (37-52%) across every skill family, and zero-shot OpenAI GPT-6.2 Astra leads autonomous models at 81.1%, yet every autonomous paradigm stays at or below 37% on multi-step tasks. Meanwhile, public simulator leaderboards correlate weakly with physical rankings (Kendall $τ= 0.42$-$0.50$), underscoring why continuous real-robot evaluation is essential.

**Key findings**

- **Finding**: 在 3,800 次物理试次、289 个 DROID 任务上，人遥操作完成率 95.6%，零样本 GPT-6.2 Astra 以 81.1% 居自动化模型首位；视频/世界动作模型 61–68% 高于标准 VLA 的 37–52%，但所有自动化范式在多步任务上均 ≤37%；仿真榜与实机排名的 Kendall τ 仅 0.42–0.50。
- **Inference**: 原始平均成功率会混淆策略能力与任务/会话抽样，分层 log-odds 加主动调度才能在稀疏不等试次下给出带 95% 置信区间的可比完成率，而且仿真排名难以替代实机评测。
- **Recommendation**: 评估自家 VLA 时不要把仿真榜名次直接当实机结论；可参考其主动调度与锚点策略做法（用快而校准好的参考策略配对新任务与新模型）以缩短实验室时间，并用 9,960-run 仿真库做排期校验。

**Key figures**

*Framework - Closed-loop physical benchmark and DROID leaderboard. (a) Operators prepare tabletop scenes from the DROID catalog across cloth, articulated joints, and object manipulation while the orchestra*

![PhAIL: Real-Robot Policy Benchmarking from First Principles - framework](res/2612.16633_framework.png)

*Result - Non-adaptive ranking accuracy (Kendall 𝜏vs. reference order, 1 = identical) across equal random robot runs per policy on the 9,960-run RoboLab dataset (ours plotted to 360 runs). Pairwise BT a*

![PhAIL: Real-Robot Policy Benchmarking from First Principles - result](res/2612.16633_result.png)

**Why this ranks #14**: 闭环实机基准框架：用 L2 正则加性 log-odds 模型分离策略能力与任务复杂度、会话波动，并以“期望信息/分钟”做主动调度；在 3,800 次物理试次、289 个 DROID 任务上把 8 个机器人策略、4 个零样本 LLM 与人遥操作（95.6%）放到同一完成率尺度，发现视频/世界动作模型（61–68%）优于标准 VLA（37–52%），而仿真榜与实机排名 Kendall τ 仅 0.42–0.50。

---

### 15. REVEAL: Agentic In-Hand Manipulation for Visual Exploration

**arXiv**: [2612.16866](https://arxiv.org/abs/2612.16866) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, in-hand-manipulation, agentic-exploration, dexterous-hand, active-perception, pose-estimation, HKUST (Guangzhou) | **Categories**: cs.RO | **Pages**: 10

**Authors**: Jiaju Yin; Ke Zhang; Zhenhui Zhang; Lixin Xu; Heng Zhang; Jie Tan; Xiyue Dong; Menghao Yin; Renjing Xu

**Affiliation**: HKUST (Guangzhou); BrainCo; Carnegie Mellon University

**Abstract**

> Dexterous in-hand manipulation is an important skill for robots to reposition and use objects. However, a language-specified target is often hidden from the camera while the object sits in a dexterous hand, so the robot has to look before it can present anything. We introduce REVEAL, an agentic framework in which the agent decides where to turn the object and for how long, reads the mark from whatever view it produces, and picks the orientation the hand should present. Underneath, a local policy built on an occlusion-robust pose estimator keeps the object tracked and held steady through the seconds each decision takes. Because every view is chosen rather than scheduled, the hand keeps finding the mark while it holds the object; giving the same agent repeated chances with the first frame instead of the current one recovers little of that gain. On six simulated objects, REVEAL reaches 70.4% mean success against 44.2% for the strongest baseline, and on four physical objects it completes 87.5% of trials against 66.25%. What an agentic system contributes to a dexterous hand is therefore not a better goal but a better view.

**Key findings**

- **Finding**: 六个仿真物体上 REVEAL 平均成功率 70.4%，最强基线为 44.2%；四个实物上完成 87.5% 的试次，最强基线为 66.25%；把同一 agent 的重复机会改为读取第一帧而非当前帧时，增益大部分消失。
- **Inference**: agent 在灵巧手内操作中的主要贡献是主动选择观察视角以获取视觉证据，而不是提供更好的目标表征，因此“何时、从哪看”应是可学习决策。
- **Recommendation**: 做手内操作时把观察视角与时长的决策交给 agent、并确保读的是当前最新帧；底层配遮挡鲁棒位姿跟踪，避免数秒决策窗口内物体掉落或失跟踪。

**Key figures**

*Framework - Agentic in-hand manipulation for visual exploration. A language instruction guides inspection and presentation of the six-dot face. Top: simulated and physical objects. Bottom: real video fr*

![REVEAL: Agentic In-Hand Manipulation for Visual Exploration - framework](res/2612.16866_framework.png)

*Result - REVEAL overview. (a) A frozen teacher supervises training. (b) The agent chooses inspections and binds targets. (c) Its goal embedding is projected into the motor student’s latent input; RGB*

![REVEAL: Agentic In-Hand Manipulation for Visual Exploration - result](res/2612.16866_result.png)

**Why this ranks #15**: 针对“语言指定目标常被手遮挡”的问题，REVEAL 让 agent 自主决定把物体转到什么视角、看多久、再选呈现朝向，底层由遮挡鲁棒位姿估计的局部策略在数秒决策期间保持物体稳定；六个仿真物体平均成功率 70.4%（最强基线 44.2%），四个实物完成 87.5% 试次（66.25%）。

---

### 16. DexAnchor: Relation-Space Retargeting for Body-Referenced Geometry on Dexterous Humanoids

**arXiv**: [2612.18819](https://arxiv.org/abs/2612.18819) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, motion-retargeting, humanoid, relation-space, sign-language, monocular-video, ETH Zürich | **Categories**: cs.CV, cs.RO | **Pages**: 9

**Authors**: Gilbert Tanner; Matthias Heyrman; Mayank Mittal; Shengzhi Wang; Marco Hutter

**Affiliation**: ETH Zürich; NVIDIA; The Chinese University of Hong Kong

**Abstract**

> Humanoid motion retargeting often tracks independently mapped body landmarks. This representation is poorly suited to motions where meaning depends on spatial relationships between body parts rather than on individual landmark positions. For instance, in sign language, placing a hand at the chin rather than the chest changes the lexical meaning. We present DexAnchor, a video-to-robot system built around a relation-space retargeter that preserves these interactions across embodiments. The retargeter transfers semantic surface anchors from a parametric human model to the robot's own surface geometry. It then maps distances between anchor pairs so that contact is preserved while larger separations scale with reach. A sparse whole-trajectory optimization uses these relational targets to generate smooth motions while accounting for joint limits and self-collision. DexAnchor combines this with fused body and hand reconstruction from monocular video and a gloss-conditioned policy covering 5,348 signs, and we demonstrate execution on a physical humanoid. Compared to prior baselines, DexAnchor reaches 77% of the labeled body contacts against 50%, with contact error 41 to 60% lower in every relation class, while matching them on standard whole-body metrics. We further demonstrate the applicability of the same retargeting formulation to conversational co-speech gestures and two additional humanoid embodiments. Additional material can be found at: https://leggedrobotics.github.io/dexanchor/

**Key findings**

- **Finding**: 在 200 个邻近事件上 DexAnchor 复现 77% 的标注身体接触（最强基线 OmniRetarget 为 50%），空间误差降低 41–60%、时序滞后降低 32–56%，且在标准全身指标上与基线持平；共语手势上保持 62% 示范接触（基线 23%），并演示于实体人形与两个额外人形构型。
- **Inference**: 当动作语义取决于部位间空间关系（如手语中手相对下巴的位置）时，逐关键点跟踪会丢失语义；关系空间的距离映射能在不同构型机器人间同时保持接触与可及范围。
- **Recommendation**: 做跨形体动作迁移时优先在“接触对”与“需保持比例的距离”上建模目标而非逐关节回归；复现可用 Public DGS Corpus（约 50 小时德式手语视频）的 200 事件协议核对 77% 对 50%。

**Key figures**

*Framework - Relation-space retargeting. DexAnchor transfers fused body and hand motion from monocular video to a humanoid, preserving contact and adapting body-relative placement to the robot’s geometry.*

![DexAnchor: Relation-Space Retargeting for Body-Referenced Geometry on Dexterous Humanoids - framework](res/2612.18819_framework.png)

*Result - DexAnchor system overview. We fuse and refine body and hand reconstructions from monocular video, then retarget handshapes and body-relative interactions to the robot. The resulting motions ar*

![DexAnchor: Relation-Space Retargeting for Body-Referenced Geometry on Dexterous Humanoids - result](res/2612.18819_result.png)

**Why this ranks #16**: 指出独立关键点重定向无法表达“手在颌下还是在胸前”这类关系语义，提出关系空间重定向：把语义表面锚点迁移到机器人自身几何、对锚点对距离映射（保留接触、较大间距随臂展缩放）再做稀疏全轨迹优化；恢复 77% 标注身体接触（OmniRetarget 50%），各关系类空间误差低 41–60%，gloss 条件策略覆盖 5,348 个手语词并在实机人形演示。

---

### 17. Nav2Manip: Bridging Long-Horizon Navigation and Physical Manipulation with a Unified Model

**arXiv**: [2612.20732](https://arxiv.org/abs/2612.20732) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, mobile-manipulation, vision-language-navigation, asymmetric-temporal-memory, flow-matching, sim-to-real, Peking University | **Categories**: cs.RO | **Pages**: 25

**Authors**: Jiahang Liu; Tianyu Xu; Wenbo Cui; Renshuo Chi; Zhiyong Wang; Lu Yue; Minghan Li; Jiawei Chen; Ruochen Xu; Zhizheng Zhang; He Wang

**Affiliation**: Peking University; Tsinghua University; Galbot

**Abstract**

> General-purpose household robots are expected to follow language instructions across rooms, integrating long-horizon navigation with precise object interaction. However, the separation of navigation and manipulation introduces brittle execution handoffs, hindering reliable mobile manipulation and scalable learning from heterogeneous embodied data. We introduce Nav2Manip, to our knowledge the first unified model for Vision-Language Navigation and Manipulation (VLNM) that continuously follows route-level language instructions from long-horizon navigation across rooms through physical grasping, with zero-shot sim-to-real transfer. To reconcile the conflicting memory demands of navigation and manipulation, we introduce Asymmetric Temporal Memory, which channels historical context through current representations to guide action generation. Correlation-Aware Noise Forcing facilitates coordinated whole-body action generation by learning an observation-conditioned, full-covariance Gaussian source for flow matching. We establish Nav2Manip-Bench, a benchmark requiring robots to navigate to designated locations and physically grasp target objects under natural-language guidance. Trained on only simulated data, Nav2Manip improves Success Rate by 18.8 percentage points over the baseline on Nav2Manip-Bench and successfully transfers to physical robots without real-world fine-tuning. We will release the benchmark, the data and the model.

**Key findings**

- **Finding**: 仅用仿真数据训练，Nav2Manip 在自建 Nav2Manip-Bench（1,600 episodes、40 场景）上平均成功率比基线提高 18.8 个百分点，在 RoboCasa365 上达 32.9% SR（π0.5 为 16.9%），并在四个真实场景零样本达到 58% 成功率。
- **Inference**: 把导航与操作放进单一策略、并用非对称时序记忆与全协方差噪声源分别处理两类动作的时序与相关性需求，可避免分模块交接脆弱性并支撑跨房间长程任务。
- **Recommendation**: 复现时按消融顺序验证三个部件：CANF 使平均 SR 12.9%→16.8%、再加时序记忆到 18.6%、换非对称注意力到 25.6%，而去掉 CANF 非对角协方差项会回落到 20.4%；并优先建立含目标抓取的统一 VLNM 评测。

**Key figures**

*Framework - Nav2Manip enables language-guided long-horizon navigation and physical grasping with a unified policy trained in simulation and transferred zero-shot to real-world environments.*

![Nav2Manip: Bridging Long-Horizon Navigation and Physical Manipulation with a Unified Model - framework](res/2612.20732_framework.png)

*Result - Assets and task examples of Nav2Manip-Bench. Nav2Manip-Bench provides diverse scenes, support platforms, and objects for evaluating obstacle-aware manipulation, manipulation-aware navigation*

![Nav2Manip: Bridging Long-Horizon Navigation and Physical Manipulation with a Unified Model - result](res/2612.20732_result.png)

**Why this ranks #17**: 提出首个统一的视觉-语言导航与操作（VLNM）模型：Asymmetric Temporal Memory 调和对导航与操作冲突的记忆需求，Correlation-Aware Noise Forcing 学观测条件全协方差高斯源做 flow matching 全身动作；仅仿真数据训练，在自建 1,600 episode/40 场景基准上比基线提高 18.8 个百分点，RoboCasa365 达 32.9% SR，实机零样本 58%。

---

### 18. I-WAM: Data-Efficient In-Context Learning from Human Videos with Supervised Interaction Tokens

**arXiv**: [2612.21000](https://arxiv.org/abs/2612.21000) | **Score**: 8.1 (relevance 9 x 0.7 + quality 6 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, in-context-imitation, human-video, interaction-tokens, world-action-model, data-efficient, University of Macau | **Categories**: cs.RO | **Pages**: 22

**Authors**: Wenzhen Li; Haojian Huang; Chenxu Zhang; Xiaofang Wu; Pingrui Zhang; Yanrui Liu; Li Zhang; Dongfu Yin

**Affiliation**: University of Macau; The University of Hong Kong; The Hong Kong University of Science and Technology (GZ); Imperial College London; Hunan University

**Abstract**

> In-context robot imitation asks a policy to perform the manipulation task shown in a single human video within its own workspace, without updating weights at test time. Current world action models condition directly on raw human videos and infer the demonstrated interactions only indirectly through future-frame and action losses, which forces them to rely on large robot pretraining corpora and extensive human-robot paired datasets. We introduce I-WAM, a world action model that supervises these interactions explicitly. Given a human demonstration, I-WAM extracts structured tokens covering the interaction region (hand and object locations and appearances), interaction state (binary hand opening), and interaction relation (pairwise relative positions and their temporal changes). Each token group is trained with a dedicated auxiliary head using labels generated automatically from paired recordings, requiring no manual annotation. Conditioned on these global tokens together with progress-aligned local demonstration frames, the world model predicts robot dynamics and decodes closed-loop actions. To encourage reliance on cross-embodiment prompts, we use a progressive training schedule that transitions from robot to human prompts, masks the demonstrator's hand, up-weights contact regions, and swaps demonstrations across target locations, so deployment requires only a single human RGB video. Main training uses approximately 4.4K paired human-robot videos with no extra robot trajectories. After shared platform-specific post-training, I-WAM achieves 51.7% success on unseen RoboTwin 2.0 tasks prompted by recorded human videos; removing interaction supervision lowers success by 18.4 points, with larger drops as paired data shrinks. On a physical robot, I-WAM reaches 57.4% average success across 10 unseen manipulation tasks.

**Key findings**

- **Finding**: 主训练仅用约 4.4K 配对人-机器人视频，在 RoboTwin 2.0 的 7 个未见任务上达 51.7% 平均成功率，文本条件基线 π0.5 为 14.1%、LingBot-VA 为 17.3%；去掉交互 token 监督后下降 18.4 个百分点；实机（单条 Tianji 臂）10 个未见任务平均 57.4%。
- **Inference**: 用显式交互 token 取代“让世界模型自己从原始视频猜交互”，在配对数据很少时显著提升样本效率，也让策略必须真正读示范而不能靠场景物体猜测。
- **Recommendation**: 做低成本人类视频示范的 in-context 学习时，可先实现三组交互 token 与无需人工标注的自动标签，并保留 8 任务五分区评测（含新顺序/新组合/新目标/打乱）验证确实在看示范。

**Key figures**

*Framework - Overview of I-WAM. Given a single human RGB demonstration video, I-WAM extracts explicitly supervised interaction tokens (region, state, and relation) to condition a frozen video world action*

![I-WAM: Data-Efficient In-Context Learning from Human Videos with Supervised Interaction Tokens - framework](res/2612.21000_framework.png)

*Result - Inference with I-WAM. Extractor Q maps the full human video to global tokens Z. Progress selects local frames (shown before hand masking). Both conditions enter the control branch C; intermed*

![I-WAM: Data-Efficient In-Context Learning from Human Videos with Supervised Interaction Tokens - result](res/2612.21000_result.png)

**Why this ranks #18**: 从单条人类 RGB 视频显式抽取三组交互 token（区域：手与物体位置/外观；状态：手张开与否；关系：成对相对位置及其变化）并用自动生成标签配五个辅助头监督，条件化冻结视频世界动作模型；主训练仅约 4.4K 配对人-机器人视频，RoboTwin 2.0 未见任务 51.7%（去掉交互监督降 18.4 点），实机 10 个未见任务 57.4%。

---

### 19. Super Visual Mimic: Learning Perceptive Humanoid Control in Hours

**arXiv**: [2612.23596](https://arxiv.org/abs/2612.23596) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, humanoid-control, perceptive-policy, differentiable-world-model, single-stage-training, parkour, Yale University | **Categories**: cs.RO | **Pages**: 23

**Authors**: Yilang Liu; Haoxiang You; Xihang Yu; Eric Yang Yu; Yandong Ji; Songyuan Zhang; Chuchu Fan; Ian Abraham

**Affiliation**: Yale University; Massachusetts Institute of Technology; University of California San Diego

**Abstract**

> While recent model-based methods have made learning humanoid whole-body control highly efficient, learning generalist \textit{perceptive} controllers remains computationally expensive and typically relies on multi-stage training pipelines. We introduce Super Visual Mimic, an efficient model-based learning framework that trains image-conditioned humanoid controllers over challenging terrains in a single stage. Our approach learns a terrain-aware differentiable world model and jointly optimizes a privileged motion tracker and a visual policy with a shared motor decoder. On challenging parkour tasks, our method requires less than 2 GPU-hours to outperform the PHP baseline trained for 41 GPU-hours. With 7 hours of training on a single GPU, Super Visual Mimic learns a generalist perceptive controller capable of executing a diverse repertoire of highly dynamic whole-body motions. The learned policy generalizes to unseen terrains, autonomously selects and composes motor skills without a separate motion generator, and transfers zero-shot across multiple physics simulators.

**Key findings**

- **Finding**: 在 PHP 的 parkour 基准上，本方法在 1.3–1.6 GPU-hours 内完成全部 40 个评测试验（不到 2 GPU-hours），超过训练 41 GPU-hours 的 PHP 基线；在 185 项主基准上 7.6 GPU-hours 得 166.7 分，而两阶段基线经 40.8 GPU-hours 教师与学生训练只约 27 项成功试次；策略可零样本跨多个物理仿真器迁移。
- **Inference**: 用学习到的可微地形世界模型把特权动作跟踪器与视觉策略耦合在同一阶段训练，可以把“感知型全身控制”从多阶段管线压缩到小时级单卡预算。
- **Recommendation**: 复现时可先验证地形表征的必要性：世界模型改用手工高度图会使接触预测误差升高 1.6 倍且分数下降，完全移除地形信息则接触误差增至三倍、策略在主基准多数任务失败；再用单卡 RTX PRO 6000 约 7 小时的预算规划实验，并把跨仿真器评估当作上真机前的前置检验。

**Key figures**

*Framework - Parkour with a visual policy. We train a single depth-based generalist policy that performs highly dynamic motions, from vaults and hurdles to high climbs and drop-and-rolls.*

![Super Visual Mimic: Learning Perceptive Humanoid Control in Hours - framework](res/2612.23596_framework.png)

*Result - Overview of Super Visual Mimic. A. Data collection. The motion tracker and visual policy act in parallel simulated*

![Super Visual Mimic: Learning Perceptive Humanoid Control in Hours - result](res/2612.23596_result.png)

**Why this ranks #19**: 单阶段训练图像条件人形全身控制器：学地形感知可微世界模型，联合优化特权动作跟踪器与视觉策略并共享 motor decoder；在 PHP 的 parkour 任务上不到 2 GPU-hours 就超过训练 41 GPU-hours 的 PHP 基线，单卡 7 小时后在 185 项主基准得 166.7 分并零样本跨多个物理仿真器迁移。

---

### 20. Learning What Not to See: Saliency-Guided Counterfactual Recomposition for Robust Vision-Language-Action Policies

**arXiv**: [2612.24176](https://arxiv.org/abs/2612.24176) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, vla-robustness, counterfactual-augmentation, saliency-guidance, underspecification, robot-manipulation, China Mobile (Hangzhou) Information | **Categories**: cs.RO | **Pages**: 10

**Authors**: Lei Zhao; Yongsheng Zhao; Ji Ge; Han Gao; Gongxin Yao; Deng Liang; Huimin Chen; Jiayin Deng; Ze'an Liu; Jingyao Tang; Xuanzhang Wen; Baoping Cheng

**Affiliation**: China Mobile (Hangzhou) Information Technology Co., Ltd.

**Abstract**

> Vision-language-action (VLA) policies are fine-tuned on demonstrations recorded in tidy workspaces, yet often fail among clutter, unfamiliar surfaces and changing light. We argue that this failure is one of \emph{underspecification}: clean demonstrations say little about which visual content the action should ignore, so nothing prevents the policy from depending on it. We introduce \emph{Saliency-Guided Counterfactual Recomposition} (\method), which imposes the missing invariance through interventions chosen by the policy itself. The gradient of the action loss, a by-product of the training backward pass, noisily indicates which image regions matter for the current action; \method resamples the content of low-attribution regions from other training scenes, jointly perturbs the illumination, and requires the action to stay unchanged, without segmentation, generative models, simulators, external data or changes at inference. Trained only on clean demonstrations, \method raises clean-to-randomized success on the 50 RoboTwin~2.0 tasks from 40.0% to 61.5% for \dmz, from 48.1% to 64.0% for \pifive and from 14.1% to 25.3% for \groot with a frozen backbone, outperforming prior saliency- and overlay-based augmentation while maintaining or improving in-distribution success. On a real robot, it raises the average closed-loop success with unseen objects on the table from 41.4% to 88.0% over five task settings, while matching or improving clean success. Analyses show that attribution-guided placement outperforms random placement, and also an encoder saliency that localizes objects more accurately, and that on \pifive the gains grow with the number of frames the content can come from.

**Key findings**

- **Finding**: 仅在干净演示上训练时，SGCR 把 RoboTwin 2.0 50 个任务的 clean→randomized 成功率从 40.0% 提到 61.5%（DM0.5）、48.1% 到 64.0%（π0.5）、14.1% 到 25.3%（冻结骨干的 GR00T N1.5）；实机在桌面加入未见物体时平均闭环成功率从 41.4% 升到 88.0%，且干净场景持平或提升。
- **Inference**: 训练反向传播自带的视觉梯度就是以近零额外成本定位“该忽略内容”的信号，对低归因区做反事实重采样即可注入不变性，因此不必引入分割、生成模型或仿真器。
- **Recommendation**: 若 VLA 在杂乱场景掉点，可优先加入 SGCR 式低归因区替换（文中取 qlo=0.4、qhi=0.8，约保留每图 20–60% 相关区域），推理期零改动，可直接叠加在现有微调流程上。

**Key figures**

*Framework - Learning what not to see. A policy fine-tuned on clean demonstrations (a) is free to depend on any visible content, which breaks when the scene changes (d). SGCR keeps the regions that its a*

![Learning What Not to See: Saliency-Guided Counterfactual Recomposition for Robust Vision-Language-Action Policies - framework](res/2612.24176_framework.png)

*Result - Overview of SGCR. Each training sample takes two passes through the same VLA. ①The backward pass of the clean action loss already yields the gradient at the visual input; gradient times inpu*

![Learning What Not to See: Saliency-Guided Counterfactual Recomposition for Robust Vision-Language-Action Policies - result](res/2612.24176_result.png)

**Why this ranks #20**: 把 VLA 在杂乱场景、光照变化下的失败归因为欠规范，提出用动作损失对视觉输入的梯度定位低归因区域、从其他训练场景重采样其内容并联合扰动光照、要求动作不变，无需分割/生成模型/仿真器；在 RoboTwin 2.0 50 个任务上 clean→randomized 对 DM0.5 40.0%→61.5%、π0.5 48.1%→64.0%、冻结骨干 GR00T N1.5 14.1%→25.3%，实机未见物体 41.4%→88.0%。

---

### 21. PokeBot: Physics-Ready Digital Twins from a Phone and a Poke

**arXiv**: [2612.25144](https://arxiv.org/abs/2612.25144) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, real2sim, system-identification, digital-twin, force-probe, sim2real, [unverified] | **Categories**: cs.AI, cs.RO | **Pages**: 26

**Authors**: Yuze Cai; Zehao Wen; Justin Ely; Tuhin Basu; Yash Jangir; Homanga Bharadhwaj

**Affiliation**: [unverified]

**Abstract**

> Visual reconstruction tools for real2sim recover object shapes, but appearance alone does not uniquely determine interaction physics properties like friction or mass distribution. We introduce PokeBot, a cheap and accessible framework which turns human-driven pokes with force reading and single-phone captures into simulator assets rich in interaction physics that are useful for real2sim2real manipulation. PokeBot provides the missing interaction measurements: a person pushing objects with a US$20 force probe and a phone/tablet with LiDAR depth. Our key insight is that foundation vision models can now recover object geometry and motion from a phone's color video and depth, while humans can choose informative pushes from our strong object interaction intuitions. Together, these enable system identification with a single force sensor, without motion capture, multi-axis force/torque sensors or robots. PokeBot scales to complex environments and objects. Paired with recent advances in monocular agentic scene-reconstruction methods, PokeBot identifies and produces entire structured scenes with sliding and articulated objects, such as a kitchen counter or an office desk. Across 404 held-out pokes on 35 objects and articulated parts, 21 of them in 3 scanned scenes, the fitted twins reduce the interaction motion prediction error on unseen pokes by 58-72% compared with assets whose physics come from VLM guesses. We also demonstrate sim2real transfer of PokeBot assets in 129 real robot rollouts across three different embodiments.

**Key findings**

- **Finding**: 在 35 个物体与关节部件（其中 21 个位于 3 个扫描场景）的 404 次留出 poke 上，拟合出的数字孪生把未见 poke 的交互运动预测误差比“由 VLM 猜测物理参数”的资产降低 58–72%；并在三种不同本体的 129 次真实机器人 rollout 中完成 sim2real 迁移。
- **Inference**: 外观重建无法唯一确定摩擦与质量分布，少量带力读数的真实推挤比多视角视觉或 VLM 先验更能定出可交互物理参数，且硬件成本可低至 20 美元。
- **Recommendation**: 做 real2sim2real 时可用“人类推挤 + 单力传感器”采集接触力，不必上动捕或力/力矩传感器；并配合单目 agentic 场景重建扩展到滑动/铰接的整场景（如台面、抽屉），先用留出 poke 协议量化物理误差再训策略。

**Key figures**

*Framework - PokeBot overview. PokeBot turns a few monocular clips of a human poking objects, with the force of each poke measured by a handheld probe, into simulation assets with accurate interaction ph*

![PokeBot: Physics-Ready Digital Twins from a Phone and a Poke - framework](res/2612.25144_framework.png)

*Result - Planning in simulation with a digital twin is particularly critical for heavy, sharp or fragile objects, such as this hammer.*

![PokeBot: Physics-Ready Digital Twins from a Phone and a Poke - result](res/2612.25144_result.png)

**Why this ranks #21**: 用 20 美元手持力探针加手机/平板 LiDAR 深度，从人类推挤物体的单目片段恢复几何与运动并做系统辨识，产出含摩擦与质量分布的仿真资产；在 35 个物体与关节件（21 个位于 3 个扫描场景）的 404 次留出 poke 上，交互运动预测误差比 VLM 猜测物理的资产低 58–72%，并在三种本体的 129 次真实机器人 rollout 上完成 sim2real 迁移。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- world_embodied axis final count: 21
- Wild-cards in this axis: 0
- Figure assets: 2026-12-16/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-16_world_embodied_entry.md`.
