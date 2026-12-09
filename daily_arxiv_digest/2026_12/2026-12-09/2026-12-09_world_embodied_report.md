# Mine Arxiv Daily Digest - 2026-12-09 (具身智能与世界模型 Axis, 20 papers)

**Generated**: 2026-12-09 23:00 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-12-08 (announced 2026-12-09 01:00 UTC)

**Batch window**: 2026-12-04T19:00:00Z .. 2026-12-08T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: world_embodied (20 papers, base 15, cap 20)

**Directions**: world_model (7), embodied_ai (13)

**Selection**: 20 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 世界模型、学习型模拟器与具身智能，含移动操作、人形控制、触觉反射、VLA 策略与面向具身任务的强化学习

**Wild-card**: 0 篇 —— world_model 82 篇、embodied_ai 275 篇够格候选都远超本轴 20 个席位，本轴已撞到 axis 上限 20，没有启用任何补位名额，且有 32 篇 rel≥9 因上限与让位约束落选。

本轴 20 篇超 base 15 五篇，并**撞到 axis 上限 20**：world_model 7 篇（基准 7）、embodied_ai 13 篇（基准 8，超 5）。embodied_ai 有 32 篇 rel≥9 供给、拿到 13 篇，落选 19 篇，是本轮最大的一个方向。本轴主线是「让接触、人形与真机落地」，其中 4 篇带真机验证。

---

## 世界模型与学习型模拟器 · `world_model` (7 papers)

7 篇的主线是「世界模型要么更可信、要么更省」。可信度：SlipWM 从几秒光流与指令推断隐藏传动状态，提前 1 秒预测卡顿的 AUC 0.93；RoboWorld100 用人类 play 数据训评，覆盖 10 类操作交互与 100 多个任务-平台设定，还测动作一致性与任务进度一致性。长程规划：复现 Hamiltonian JEPA 后发现目标从 25 步移到 50/75 步时成功率从 92% 掉到 31%/17%，改短跳规划后 50 步从 29% 提到 70%、75 步从 15% 提到 63%，全程免训练。效率：PhotoKoopman-ODE 用 Koopman 全局加神经 ODE 局部双尺度，22 场景平均 22.70 dB、训练快 489 倍。接触接口：ContactWM 用成对接触 token 统一地形与物体，攀爬 56.0%，同仿真步数 80.3% 对 PPO 的 26.4%。驾驶：DriveMoT 的 navhard 达 41.0 EPDMS、较最强 WAM 高 7.6%。

### 1. SlipWM: A Transmission-Aware World Model for Robotic Colonoscopy

**arXiv**: [2612.08226](https://arxiv.org/abs/2612.08226) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, transmission-aware, robotic-colonoscopy, two-stage-diffusion, stall-prediction, em-tracking, University of Houston | **Categories**: cs.AI, cs.CV, cs.RO | **Pages**: 27

**Authors**: Tuan-Anh Le; Anh Mai Vu; Son Thai Ly; Vishal M. Patel; Farshid Alambeigi; Hien Van Nguyen

**Affiliation**: University of Houston; Johns Hopkins University; Rice University

**Abstract**

> A world model can follow a command faithfully and still be wrong about a flexible robot: between the motor that pushes the insertion tube of an endoscope and the camera at its tip lies a hidden transmission state, such as roller slip, shaft buckling or tip contact, that decides whether a push moves the tip at all. We study this problem on a public robotic colonoscopy dataset that records commands, motor encoders, endoscopic video and an electromagnetically (EM) tracked tip, and use the tracker as physical ground truth for what each command did. In 21% of the seconds in which the robot pushes at full command, the tip moves less than 2 mm while the motor turns at its usual speed. We propose SlipWM, a world model that infers the hidden state from a few seconds of optical flow, encoders and commands, and samples the future in two stages with diffusion: first the image motion the camera will see, then the tip trajectory given it. Because its first stage needs no tracker, it adapts to a new acquisition set from episodes without EM; when stalls are rare in training and no such episodes exist, slip augmentation, counterfactual stalls made from recorded pushes, supplies the missing regime. Used as a virtual sensor that needs no tip tracker at deployment, it predicts stalls one second ahead on held-out episodes with an AUC of 0.93 (0.88 for new stalls), ahead of a classifier with the same encoder and of optical-flow and privileged EM baselines. Models trained on acquisition sets in which stalls are rare predict tip advance for most stalls in other sets; a fine-tuned 4B-parameter video world model does so for 76% of them with the EM history as input and 86% without it. With episodes of the new sets without EM, SlipWM predicts advance for 29% of the stalls, against 43% for the video model, and raises the stall AUC on held-out episodes of these sets from 0.82 to 0.92.

**Key findings**

- **Finding**: 在 OpenRC 公开机器人结肠镜数据上，机器人在满指令推进的秒数中有 21% 出现尖端移动不足 2 mm，而电机转速照常。
- **Inference**: 命令被忠实执行并不等于动作被物理传递，滑移、屈曲这类隐藏传动状态必须被显式建模，否则世界模型会系统性高估末端运动。
- **Recommendation**: 做柔性器械或柔性管线的世界模型时，先统计「指令满量程而末端位移不足」的失效率，再决定是否需要单独的隐藏状态分支。

**Key figures**

*Framework - The tip does not always follow the push. (a) When a push transmits, the tip of the robotic colonoscope advances and its camera view changes. (b) The same push, with the motor turning at the*

![SlipWM: A Transmission-Aware World Model for Robotic Colonoscopy - framework](res/2612.08226_framework.png)

**Why this ranks #1**: 面向柔性内窥镜的传动感知世界模型：先从光流、编码器与指令推断隐藏的传动状态，再用两阶段扩散先预测图像运动、再预测镜头尖端轨迹。在 OpenRC 结肠镜数据上，机器人满指令推进时有 21% 的秒数尖端移动不足 2 mm；作为部署期无需 EM 追踪的虚拟传感器，提前一秒预判停滑的 AUC 达 0.93。

---

### 2. PhotoKoopman-ODE: Photometrically Calibrated Dual-Scale 3D Gaussian World Models for Causal Future Forecasting

**arXiv**: [2612.08790](https://arxiv.org/abs/2612.08790) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, 3d-gaussian-splatting, koopman-dynamics, neural-ode, future-forecasting, photometric-calibration, University of Science and Technology of | **Categories**: cs.CV | **Pages**: 18

**Authors**: Ke Luo; Wei Zhai; Yang Cao

**Affiliation**: University of Science and Technology of China

**Abstract**

> Predicting how a dynamic 3D scene moves and appears from novel viewpoints in the future using only historical video frames is a central problem for robotic planning, physical simulation, and embodied world models. Most dynamic 3D Gaussian Splatting (3DGS) methods focus on temporal interpolation. In causal future forecasting without future supervision, per-particle neural ODEs amplify observation noise at high computational cost, whereas linear extrapolators smooth sharp local articulation or diverge under shifting specular reflections. We present PhotoKoopman-ODE, a dual-scale 3D Gaussian world model that separates scene-wide smooth motion from localized deformation. Its global branch extracts shared motion modes from past trajectories, calibrates them against historical RGB images, and evolves them through a spectrally bounded 2x2 Real-Schur Koopman family. Its local branch models localized non-rigid deformation on a sparse foreground control graph via a damped second-order neural ODE and transfers displacements via skinning weights. A lightweight spatial gate learned solely from history blends both predictions convexly across space and time. Across 22 scenes from four synthetic and real-world benchmarks, PhotoKoopman-ODE achieves the highest 22-scene average (22.70 dB PSNR, 0.740 SSIM, 0.185 LPIPS; +2.20 dB over ODE-GS, +1.42 dB over 4DGaussians), ranks first on D-NeRF (28.59 dB, 22.4% lower foreground 3D error), NeRF-DS (20.31 dB), and HyperNeRF-VRIG (18.20 dB), and attains the lowest LPIPS on HyperNeRF-Interp (0.296). It trains the dynamical stage in 22.3 s/scene (489x faster than ODE-GS) and reaches 458.3 FPS online inference (422.1 FPS on real captures, 334x faster than ODE-GS, 1.48x faster than 4DGaussians). Project page: https://fateaxs.github.io/PhotoKoopman-ODE/

**Key findings**

- **Finding**: PhotoKoopman-ODE 在四个基准的 22 个场景上取得 22.70 dB PSNR、0.740 SSIM 与 0.185 LPIPS，比 ODE-GS 高 2.20 dB、比 4DGaussians 高 1.42 dB。
- **Inference**: 把「全局平滑运动」与「局部剧烈形变」拆成两个时间尺度的分支，可以同时拿到 Koopman 的长时稳定性和神经 ODE 的局部表达力。
- **Recommendation**: 做无未来监督的 3D 未来预测时，优先用低秩全局演化加稀疏控制节点，而不是给每个高斯单独积分一个神经 ODE。

**Key figures**

*Framework - Overview of PhotoKoopman-ODE. (I) Historical observations reconstruct 3DGS trajectories S(tu) and estimate each Gaussian’s visual importance wi. (II) Two branches run in parallel: a photomet*

![PhotoKoopman-ODE: Photometrically Calibrated Dual-Scale 3D Gaussian World Models for Causal Future Forecasting - framework](res/2612.08790_framework.png)

*Result - Qualitative comparison on unseen future views (t ≥0.80) across synthetic D-NeRF (bouncingballs, mutant) and handheld real-world videos (vrig-chicken, chickchicken). PhotoKoopman-ODE (green)*

![PhotoKoopman-ODE: Photometrically Calibrated Dual-Scale 3D Gaussian World Models for Causal Future Forecasting - result](res/2612.08790_result.png)

**Why this ranks #2**: 双尺度 3D 高斯世界模型：全局分支用 2×2 Real-Schur 谱有界 Koopman 族演化全局运动模态并与历史 RGB 做光度标定，局部分支在稀疏前景控制图上用二阶阻尼神经 ODE 建模非刚性形变。在 22 个场景上取得 22.70 dB PSNR、0.740 SSIM、0.185 LPIPS，比 ODE-GS 高 2.20 dB，动力学阶段每场景训练仅需 22.3 秒。

---

### 3. RoboWorld100: Learning and Evaluating Robot World Models from Diverse Play

**arXiv**: [2612.11069](https://arxiv.org/abs/2612.11069) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, human-play-data, action-conditioned, world-model-eval, multi-platform, task-progress-consistency, Simate | **Categories**: cs.RO | **Pages**: 42

**Authors**: Haowen Gong; Qiming Qiu; Mazeyu Ji; Zhongyuan Bao; Zijian Wu; Kaiyan Xiao; Zhe Cheng; Shengzhe Gan; Xinglei Yu; Fangneng Zhan

**Affiliation**: Simate; Shanghai Jiao Tong University; Fudan University; Nanjing University; Tongji University

**Abstract**

> Action-conditioned world models promise learned simulators for robot policy evaluation and reinforcement learning, but must capture physical interactions beyond the execution patterns of individual tasks. Task-relevant play broadens interaction coverage beyond prescribed solutions, yet existing play datasets remain limited in task, robot platform, and observation diversity. We introduce RoboWorld100, a framework and benchmark integrating human-play data collection with world-model training and evaluation. It covers ten categories of manipulation and physical interaction and over 100 task-platform settings across real and simulated environments, spanning diverse robots, collection schemes, and camera configurations. Beyond visual quality, our evaluation measures action consistency and task-progress consistency to assess whether predictions faithfully reflect supplied actions and execution outcomes. Closed-loop policy evaluation and in-model reinforcement learning further examine whether learned dynamics support policy optimization and whether improvements transfer to real robots.

**Key findings**

- **Finding**: RoboWorld100 覆盖 10 类交互、104 个任务-平台设置、9 个采集平台与 6 类相机视角，共约 13k 条轨迹，单条训练片段约 20 秒。
- **Inference**: 只看画面相似度会漏掉动作后果错误，必须把「动作是否被物理执行」与「任务进度是否一致」拆成独立指标一起报告。
- **Recommendation**: 评估动作条件世界模型时，至少同时报告画质、动作一致性与进度一致性三项，并把长程 rollout 的早晚期衰减单独列出。

**Key figures**

*Framework - RoboWorld100 Overview. A framework integrating task-relevant human-play collection with robot world-model training and evaluation, assessing visual quality, action consistency, and task-progr*

![RoboWorld100: Learning and Evaluating Robot World Models from Diverse Play - framework](res/2612.11069_framework.png)

*Result - RoboWorld100 pipeline. (a) Collection platforms, camera views, and action representations. (b) Action-conditioned generation and evaluation. (c) Learned-simulator applications for policy eval*

![RoboWorld100: Learning and Evaluating Robot World Models from Diverse Play - result](res/2612.11069_result.png)

**Why this ranks #3**: 把人类「玩」的数据采集与世界模型训练评测打通的基准框架：覆盖 10 类交互、104 个任务-平台设置、9 个采集平台、6 类相机视角，共约 13k 条轨迹，单条训练片段约 20 秒。评测除画质外还给出动作一致性与任务进度一致性，并用闭合回路策略评估与模型内强化学习检验学到的动力学能否真正支撑策略优化。

---

### 4. Short Hops, Long Plans: Training-Free Long-Horizon Planning with JEPA World Models

**arXiv**: [2612.11606](https://arxiv.org/abs/2612.11606) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, jepa, long-horizon-planning, graph-waypoints, training-free, latent-saturation, Tel Aviv University | **Categories**: cs.AI, cs.CV, cs.LG, cs.RO, eess.IV | **Pages**: 19

**Authors**: Tal Oved; Lior Wolf

**Affiliation**: Tel Aviv University

**Abstract**

> JEPA world models plan well from pixels at the short horizon of their benchmarks. We reproduce Hamiltonian JEPA and find its success on PushT drops from 92% to 31% and 17% (500 test episodes) when the goal is moved from 25 to 50 and 75 environment steps away. The simulator reveals two failures. With the standard short horizon, the planner makes little progress toward a distant goal, even with the true simulator as its model; with a horizon long enough to reach the goal, prediction errors grow quickly and the planner exploits them. In our tests, planning further ahead, searching beyond the default budget and averaging trained models do not help at long horizons. We therefore plan over a graph of offline data and let the world model plan only short hops toward its waypoints. The latent decides which states are linked, but paths cost one per recorded transition and two per neighbour edge: summed latent distances make far goals look close where the latent saturates (TwoRoom) and favour routes that keep switching episodes (PushT). Without additional training, the planner raises HamJEPA's success on 200 paired episodes at 50 steps from 29% to 70% and at 75 steps from 15% to 63% (three seeds), within one point of direct planning in the standard setting. It also improves TwoRoom and transfers with the same settings to LeWM and Sub-JEPA.

**Key findings**

- **Finding**: 把 PushT 目标从 25 步移远到 50 和 75 步时，Hamilton JEPA 的成功率从 92% 掉到 31% 与 17%（500 条测试回合）。
- **Inference**: 长程规划失败有两处来源——短视界让代价函数几乎不产生进展，长视界则让预测误差被规划器主动利用。
- **Recommendation**: 用 JEPA 一类潜空间世界模型做长程任务时，先把规划拆成离线数据图上的短跳路点，并显式区分模型误差与规划器误差。

**Key figures**

*Framework - Short hops, long plans. (a) Planning straight at a distant goal fails: a short horizon gives a weak cost, and a long one compounds model error. (b) We plan over a graph of encoded dataset fr*

![Short Hops, Long Plans: Training-Free Long-Horizon Planning with JEPA World Models - framework](res/2612.11606_framework.png)

**Why this ranks #4**: 复现 Hamilton JEPA 并定位其长程失效：PushT 目标从 25 步移到 50、75 步时成功率从 92% 掉到 31% 和 17%（500 条测试回合）。作者改为在离线数据构成的图上规划、只让世界模型负责 h=5 个 block 的短跳，训练-free 地把 50 步成功率从 29% 提到 70%、75 步从 15% 提到 63%（三个种子）。

---

### 5. Kinodynamic Motion Diffusion via Temporal-Difference Learning

**arXiv**: [2612.12040](https://arxiv.org/abs/2612.12040) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, motion-diffusion, temporal-difference, value-function, goal-conditioned, kinodynamic, FAIR at Meta | **Categories**: cs.LG, cs.RO | **Pages**: 42

**Authors**: Firas Al-Hafez; Matteo Pirotta; Jan Peters; Alessandro Lazaric

**Affiliation**: FAIR at Meta; Intelligent Autonomous Systems, TU Darmstadt

**Abstract**

> Autoregressive motion diffusion models act as kinematic world models, typically controlled through in-distribution conditioning such as a future pose of the same recorded trajectory. Such models must generalise to compose motions that do not appear together in one demonstration, and their plans ignore what a robot can execute. We introduce Temporal-Difference Motion Diffusion (TD-MD), which treats the world model as the transition of a goal-conditioned decision problem. Recorded motion provides reward only for goals that a clip itself reaches, and TD learning propagates this reward to the rest of the state space. The resulting value function steers the world model towards goals far beyond its prediction window, through its conditioning and through Rolling Value Guidance, a value-gradient step on its noisy frames. Since the value function carries the horizon, the world model can be small. Our kinematic world model, F$^2$OMO, has a fifth of the parameters of the state-of-the-art planner Ardy and 20 times lower latency, at comparable motion quality. Placing a whole-body tracker and the robot's physics inside the transition makes planning kinodynamic, since the value function is then learned on what the robot executes rather than on the generated plan. With start and goal drawn independently from BONES, a simulated Unitree G1 humanoid reaches 94.6% of the goals on flat ground within 10 cm and $10^\circ$ and 85.7% within 5 cm and $5^\circ$, against 85.0% and 54.6% for closed-loop Ardy with the same tracker. The gain holds across three trackers of different quality, and the method also learns to avoid obstacles in two furnished rooms and transfers to the real robot.

**Key findings**

- **Finding**: F2OMO 的参数量只有规划器 Ardy 的五分之一、延迟低 20 倍；起点终点独立采样时，仿真 Unitree G1 在平地上 94.6% 的目标落入 10 cm 与 10 度误差内，Ardy 同条件为 85.0%。
- **Inference**: 奖励经时序差分传播到整个状态空间后，价值函数本身就承担了长程视野，世界模型因而可以保持很小的规模。
- **Recommendation**: 想让自回归运动扩散模型走出同一条演示的分布，可先学一个目标条件价值函数，再用它替换生成器的条件输入并配合滚动价值引导。

**Key figures**

*Framework - Overview of TD Motion Diffusion (TD-MD). The agent, a critic and a request policy trained by TD learning, steers a frozen transition that consists of the kinematic world model F2OMO, the trac*

![Kinodynamic Motion Diffusion via Temporal-Difference Learning - framework](res/2612.12040_framework.png)

*Result - Overview of F2OMO. Time runs to the right. Each column is a frame xn, one whole-body pose of the robot, and each row is one component of the frame state in equation (1). The track above (a) s*

![Kinodynamic Motion Diffusion via Temporal-Difference Learning - result](res/2612.12040_result.png)

**Why this ranks #5**: 把运动扩散世界模型当作目标条件决策问题的转移来做：用时序差分学习把「轨迹自身达到过的目标」的奖励传播到整个状态空间，得到承担长程视野的价值函数，再经条件输入与 Rolling Value Guidance 引导世界模型。其运动学世界模型 F2OMO 参数量只有规划器 Ardy 的五分之一、延迟低 20 倍，仿真 Unitree G1 在平地上 10 cm 与 10 度内到达率 94.6%，同条件 Ardy 为 85.0%。

---

### 6. Contact as a Unified World-Model Interface for Humanoid Whole-Body Interaction

**arXiv**: [2612.12429](https://arxiv.org/abs/2612.12429) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, contact-tokens, differentiable-geometry, humanoid-tracking, world-model-interface, policy-gradients, Singapore Management University | **Categories**: cs.CV, cs.LG, cs.RO | **Pages**: 6

**Authors**: Yifei Yang; Yueyue Hou; Cheng Xu; Zhexin Zhang; Zhixin Wu; Yangyang Xu; Jiannan Li; Shengfeng He

**Affiliation**: Singapore Management University; Harbin Institute of Technology, Shenzhen; Hangzhou Dianzi University

**Abstract**

> World models offer an efficient path to humanoid motion tracking compared to costly model-free reinforcement learning. However, existing humanoid world models observe only the robot state, or add local ground height and clearance, which describe static terrain but not movable objects. We introduce ContactWM, a world model that represents the environment through pairwise contact tokens. Our key insight is that diverse interactions share the same physical mechanism of local body-surface contact, enabling a uniform token representation across scenes and objects. At each imagined state, a differentiable geometry query finds the nearest body-surface pairs among robot links, objects, and the scene, and encodes each pair as a token, including surfaces that are close but not yet touched. The world model can therefore anticipate contact before impact, predict robot and object states from the same tokens, and pass policy gradients through the approaching geometry. We hypothesize that contact tokens serve as a unified world-model interface across terrain, static scenes, and movable objects, while achieving substantially higher training efficiency than model-free reinforcement learning. We train one policy per dataset from scratch, using 2,031 OmniRetarget clips, 3,185 GRAIL clips, and 201 multi-object clips adapted from OmniRetarget. On OmniRetarget platform climbing, tracking success reaches 56.0% with contact tokens, compared with 38.6% with foot and pelvis clearance, 18.4% with a height grid, and 3.5% with geometry omitted from the world-model input. Across the full OmniRetarget training set, ContactWM achieves 80.3% success versus 26.4% for PPO at equal simulator steps.

**Key findings**

- **Finding**: 在 OmniRetarget 平台攀爬任务上，接触 token 的跟踪成功率为 56.0%，而足部与骨盆间隙基线为 38.6%、高度栅格为 18.4%、世界模型输入中完全去掉几何只有 3.5%。
- **Inference**: 静态地形描述（高度图、间隙）无法表达可动物体，因为它们都通过同一个局部接触机制作用于机器人。
- **Recommendation**: 做全身交互的世界模型时，可用可微几何查询生成成对接触 token，并把「接近但未接触」的配对也一并编码以获得撞击前的梯度。

**Key figures**

*Framework - Contact tokens as a unified world-model interface. Each mark shows an active or approaching contact pair, colored by contact type, and the zoom-in lens illustrates the local geometry encoded i*

![Contact as a Unified World-Model Interface for Humanoid Whole-Body Interaction - framework](res/2612.12429_framework.png)

*Result - Overview of ContactWM. (a) Contact query: given the robot and object state x = (s, o) and environment geometry G, the differentiable query Φ encodes each pair of a body A (robot link or object*

![Contact as a Unified World-Model Interface for Humanoid Whole-Body Interaction - result](res/2612.12429_result.png)

**Why this ranks #6**: 用成对接触 token 统一表示环境的世界模型：每个想象状态都做一次可微几何查询，在机器人连杆、物体与场景之间找最近表面配对，连「接近但尚未接触」的表面也编码进去，从而能在撞击前预判接触并把几何梯度透传给策略。在 OmniRetarget 攀爬上用接触 token 达 56.0% 跟踪成功率，对比足部与骨盆间隙 38.6%、高度栅格 18.4%、完全去掉几何 3.5%。

---

### 7. DriveMoT: A Mixture of Transformers with Plug-in Visual Experts for Driving World Action Modeling

**arXiv**: [2612.12541](https://arxiv.org/abs/2612.12541) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-action-model, mixture-of-transformers, plug-in-visual-expert, driving-planning, frozen-teacher, Uber AV Labs | **Categories**: cs.CV | **Pages**: 26

**Authors**: Jiaming Liu; Xin Ye; Philip Jacobson; Sungheon Park; Liam Merino; Zhen Li; Yimeng Zhang; Burhan Yaman

**Affiliation**: Uber AV Labs

**Abstract**

> Despite the promising results of world action models (WAMs) for planning in autonomous driving, their training objectives mainly target the generated video and trajectories. The semantic and geometric content of their intermediate features, which is crucial for planning, typically receives no direct supervision. We introduce DriveMoT, a unified framework that efficiently incorporates additional visual supervision into planning-oriented WAMs. Its mixture-of-transformers (MoT) backbone jointly denoises future video latents and ego trajectories. A plug-in visual expert explicitly supervises the future representations used for planning with the outputs of a frozen teacher, either DINOv3 features or metric depth. Because the backbone never reads the visual expert, such an expert is needed only during training. It can be omitted at inference without introducing any planning latency. Under matched NAVSIM-only training conditions, both instantiations improve planning on NAVSIM and NAVSIM-v2. On navhard, DriveMoT-DINO reaches 41.0 EPDMS, 7.6% above the strongest compared driving WAM. Scaling to 1,000 additional hours of driving videos without human annotations or trajectory supervision further raises this score by 7.1% to 43.9. Further evaluations demonstrate zero-shot planning on nuScenes and in closed-loop HUGSIM driving, as well as robust planning under visual corruptions.

**Key findings**

- **Finding**: 在 navhard 上 DriveMoT-DINO 取得 41.0 EPDMS，比最强对照驾驶 WAM 高 7.6%；再加入 1,000 小时既无人工标注也无轨迹监督的 PAI 驾驶视频后升至 43.9。
- **Inference**: 规划真正依赖的是中间特征里的语义与几何内容，而现有 WAM 的训练目标只约束生成出来的视频和轨迹本身。
- **Recommendation**: 改造既有驾驶 WAM 时可优先在中间状态上加冻结教师监督，训练结束后移除视觉专家即可获得零推理延迟的规划增益。

**Key figures**

*Framework - Plug-in visual experts without human annotations. Our visual expert only receives the future states of a video–action MoT and predicts the outputs of frozen teachers. It can therefore be remo*

![DriveMoT: A Mixture of Transformers with Plug-in Visual Experts for Driving World Action Modeling - framework](res/2612.12541_framework.png)

*Result - DriveMoT overview. In each MoT block, video and action experts interact through joint attention. A plug-in visual expert receives the world action states f (ℓ) and a(ℓ) of the selected MoT bl*

![DriveMoT: A Mixture of Transformers with Plug-in Visual Experts for Driving World Action Modeling - result](res/2612.12541_result.png)

**Why this ranks #7**: 在驾驶世界动作模型的中间特征上加一个即插即用的视觉专家：MoT 主干同时去噪未来视频潜变量与自车轨迹，视觉专家用冻结教师（DINOv3 特征或 DVGT-2 度量深度）监督用于规划的中间表示，主干推理时不读它，因此零额外延迟。navhard 上 DriveMoT-DINO 达 41.0 EPDMS，比最强对照驾驶 WAM 高 7.6%，再用 1,000 小时无标注 PAI 视频可提到 43.9。

---

## 具身智能与机器人学习 · `embodied_ai` (13 papers)

13 篇集中在「接触、人形与真机」。接触作为一等公民：ConAct 给 3D 关键点加接触强度并标注约 100 万段第一视角视频，20 条遥操作演示把平均成功率从 17.2% 提到 41.7%、5 条时从 12.5% 提到 53.1%；CIVI 把力与力矩渲染成 RGB 残差跨策略复用，π0 在 Weight Sort 上 44.5% 提到 79.0%；TouchCompass 三时间尺度闭环配 32,081 条 TouchAtlas，真机均分 73.75、比最强基线高 23 点。真机落地：SharpSurg 自主完成活体胆囊切除，3 只活猪 25 个子任务全成、解 41 个术中异常，操作一致性较专家提升 56%。数据与纠错：Ego2Multi 把人类第一视角演示扩成多视角配对数据，真机零样本 76.7%；Dex-DAgger 用主动手套 20 次纠正回合把 GR00T 2 从 0.29 提到 0.69。harness：Kinex 零样本 77.4%、API 成本降 49%；Robota-RSI 把 Opus 5.5 成功率从 9.1% 提到 49.4%。

### 8. Fully autonomous long-horizon robotic in vivo surgery enabled by structural priors and embodied foundation model

**arXiv**: [2612.09684](https://arxiv.org/abs/2612.09684) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, robotic-surgery, in-vivo, vision-language-action, confidence-quantification, long-horizon, School of Advanced Manufacturing and | **Categories**: cs.RO | **Pages**: 25

**Authors**: Yanran Wei; Fan Qiao; Shuo Zhang; Weiping Liu; Qi Yao; Xiaoliu Ding; Yongnan Ji; Meng Guo; Xiaoyu Guo; Jiayin Wang; Ren Zhao; Chao He

**Affiliation**: School of Advanced Manufacturing and Robotics, Peking University; Shanghai MicroPort MedBot (Group) Co., Ltd.; NVIDIA; Department of Mechanical Engineering, City University of Hong Kong; Ruijin Hospital

**Abstract**

> Embodied foundation models have enabled robots to acquire versatile surgical skills. However, deploying these models for long-horizon in vivo surgery remains challenging, as respiratory motion and anatomical variation amplify intraoperative uncertainty and in vivo data are scarce owing to high costs and ethical constraints. Here we present SharpSurg, the first foundation-model-based surgical system to autonomously conduct long-horizon in vivo laparoscopic workflows on a commercial Toumai multi-arm surgical robot. The system integrates a trustworthy task planner guided by surgical structural priors, a confidence-quantification-based anomaly management module for diagnosis and recovery, and a phase-conditioned vision-language-action model to execute surgical skills adapting to respiratory motion directly from laparoscopic observations. With in vivo data comprising less than 2% of the training set, SharpSurg successfully completed 25-subtask cholecystectomy workflows in all three unseen live pigs. It resolved all 41 intraoperative anomalies without continuous supervision, autonomously recovering from 36 execution anomalies and proactively requesting surgeon takeover for five events requiring human intervention. Rather than acting blindly under low confidence, SharpSurg recognizes when to proceed on its own and when to seek assistance. SharpSurg generated respiration-synchronized motion patterns matching human demonstrations (speed correlation r = 0.925) while improving operational consistency by 56% compared with an expert surgeon. These results show that foundation models guided by structural priors offer a promising path toward greater surgical autonomy.

**Key findings**

- **Finding**: SharpSurg 在 3 头未见活猪上完成了全部 25 子任务的胆囊切除流程，在体数据不足训练集 2% 的条件下化解了 41 个术中异常，其中 36 个执行异常由系统自主恢复。
- **Inference**: 决定长程手术能否闭环的不是单项技能的强度，而是模型能否可靠量化自身置信度并据此决定继续还是请求接管。
- **Recommendation**: 把长程自主系统落到真实高风险场景时，应优先建可信规划器与置信度量化模块，并把「请求人类接管」当成一等输出。

**Key figures**

*Result - Closed-loop framework of SharpSurg. a, Task planning combines learning-based task recognition with prior-guided subtask planning, using progress and confidence criteria to determine whether*

![Fully autonomous long-horizon robotic in vivo surgery enabled by structural priors and embodied foundation model - result](res/2612.09684_result.png)

**Why this ranks #8**: 首个基于基础模型、完全自主完成长程在体腹腔镜流程的手术系统：在商业 Toumai 多臂手术机器人上，用结构先验引导的可信任务规划器、基于置信度量化的异常管理模块和呼吸相位条件化的 VLA（基于 GR00T N1.5）执行 25 个子任务的胆囊切除流程，3 头未见活猪全部完成，41 个术中异常全部化解，其中 36 个执行异常靠自主恢复。

---

### 9. Ego2Multi: Zero-Shot Transfer from Human Egocentric Demonstrations to Multi-View Robot Manipulation

**arXiv**: [2612.09895](https://arxiv.org/abs/2612.09895) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, human-video-transfer, zero-shot, mujoco-replay, multi-view-policy, occlusion-robust, Peking University | **Categories**: cs.RO | **Pages**: 7

**Authors**: Juyi Sheng; Jinquan Zhang; Lihao Lin; Yue Mo; Jinglei Liang; Haojie Zhang; Dongfu Yin; Mengyuan Liu

**Affiliation**: Peking University; Shenzhen University

**Abstract**

> Single-camera egocentric human videos capture rich manipulation skills without robot hardware, yet policies deployed on a single static camera suffer from arm self-occlusion and depth ambiguity. Recording humans with calibrated external cameras resolves occlusion but sacrifices wearable portability. We present Ego2Multi, a robot-data-free framework that bridges single-view human capture and multi-view robot deployment via lightweight simulation replay. By anchoring 3D hand--object trajectories in a shared tabletop marker frame, Ego2Multi replays each demonstration in an agent-built MuJoCo scene to render calibrated, synchronized side views with shared action labels. Using 50 human demonstrations per task, we post-train a dual-view flow-matching policy on paired real egocentric and simulated side-view RGB using a unified virtual-gripper representation, enabling zero-shot transfer from a moving head camera to fixed front and side robot cameras. Under heavy front-view occlusion, Ego2Multi achieves a mean success rate of 76.6% across three tasks and four simulated manipulators, exceeding the single-view baseline (8.1%) by 68.5 percentage points. Deployed zero-shot on physical xArm and ARX R5 robots, it achieves 76.7% overall success and 70.8% under physical occlusion (+56.7 percentage points over the baseline), demonstrating occlusion-robust, cross-embodiment control from human video alone. Code is available at https://github.com/LogSSim/Ego2Multi.

**Key findings**

- **Finding**: 每任务 50 条人类演示且完全不用机器人数据，Ego2Multi 在仿真重遮挡下平均成功率 76.6%，单视角基线只有 8.1%；真机 xArm 与 ARX R5 上零样本总成功率 76.7%。
- **Inference**: 人手与机器手可以共享同一套关键点动作表示，单目人类视频唯一缺的是第二视角，而这可以用轻量仿真回放补齐。
- **Recommendation**: 只有单相机采集条件时，可先把 3D 手-物轨迹统一到桌面 marker 坐标系再回放渲染，用合成的第二视角补齐遮挡。

**Key figures**

*Framework - Overview of Ego2Multi. (a) A demonstrator records tasks with one head-mounted RGB-D camera in a shared marker frame M. (b) Ego2Multi replays 3D trajectories in an agent-built MuJoCo scene to r*

![Ego2Multi: Zero-Shot Transfer from Human Egocentric Demonstrations to Multi-View Robot Manipulation - framework](res/2612.09895_framework.png)

*Result - Ego2Multi framework. Post-training (top) pairs recorded egocentric frames and calibrated MuJoCo side views with shared ICT in marker frame M to supervise flow-matching action prediction. Zero-*

![Ego2Multi: Zero-Shot Transfer from Human Egocentric Demonstrations to Multi-View Robot Manipulation - result](res/2612.09895_result.png)

**Why this ranks #9**: 无机器人数据的跨视角迁移框架：把单目头戴 RGB-D 采集的人手-物体 3D 轨迹锚定到统一的桌面 marker 坐标系，在智能体自建的 MuJoCo 场景中回放并渲染出带标定的同步侧视图，配共享动作标签后训练双视角 flow-matching 策略。每个任务用 50 条人类演示，仿真重遮挡下平均成功率 76.6%，单视角基线仅 8.1%；真机 xArm 与 ARX R5 上零样本总成功率 76.7%。

---

### 10. ConAct: Contact as Action for Multi-Fingered Robot Hand Policies from Human Videos

**arXiv**: [2612.09925](https://arxiv.org/abs/2612.09925) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, contact-intensity, human-video, multi-fingered-hand, flow-matching-policy, few-teleop, KAIST | **Categories**: cs.RO | **Pages**: 23

**Authors**: Beomjun Kim; Seong Hyeon Park; Seunghoon Sim; Seungjun Moon; Jinwoo Shin

**Affiliation**: KAIST

**Abstract**

> Policies for multi-fingered robot hands are typically trained on teleoperated demonstrations, which are slow and costly to collect, especially for bimanual tasks. Human videos offer a scalable alternative, yet they show where the hands move but not how firmly they press. We argue that this missing contact is a key reason why policies pretrained on human videos still rely on many teleoperated demonstrations. To address this limitation, we introduce ConAct (Contact as Action), a bimanual policy for multi-fingered hands that learns from human videos with few teleoperated demonstrations. Specifically, our key idea is to extend the point-based action representation shared by human and robot hands with contact, i.e., a contact intensity at each 3D keypoint, which we label automatically on about 1M egocentric video episodes without any tactile sensor or manual annotation. This design not only lets the policy learn from human videos how firmly to press, but also lets the predicted contact displace the keypoint targets of the robot hand at deployment, without any force sensing. On a real bimanual robot with two 20-DoF hands, ConAct outperforms three Vision-Language-Action models pretrained on human videos on all three tasks at every amount of teleoperated demonstrations. For example, with only 20 teleoperated demonstrations in total, it more than doubles the average success rate of the strongest baseline (17.2% $\rightarrow$ 41.7%) and already matches a baseline trained with ten times more. Our ablations further show that both the contact intensity and the displacement it drives contribute substantially to this gain. Moreover, on a bimanual task, ConAct more than quadruples the success rate of the best baseline with only five teleoperated demonstrations (12.5% $\rightarrow$ 53.1%). Videos are available at https://beomjun02.github.io/conact.

**Key findings**

- **Finding**: 接触强度被自动标注在约 100 万条第一视角视频片段上，无需触觉传感器或人工标注；在真机双臂任务上仅 20 条遥操作演示就把最强基线的平均成功率从 17.2% 提到 41.7%。
- **Inference**: 人类视频缺的不是手部轨迹而是「按得多用力」，把这个缺失量补进动作维度，模型才能在部署时无传感器地调整施力。
- **Recommendation**: 用人类视频预训练多指手策略时，显式把接触强度加进动作表示，并让它在部署时能反向修改关键点目标。

**Key figures**

*Framework - ConAct. (Left) We learn from egocentric human videos, i.e., a large pretraining corpus and our own demonstrations. (Middle) From each video, we extract the 3D points of the hands and the obj*

![ConAct: Contact as Action for Multi-Fingered Robot Hand Policies from Human Videos - framework](res/2612.09925_framework.png)

**Why this ranks #10**: 把接触强度扩展进点式动作表示：在每个 3D 关键点上给出手与物之间的接触强度，约 100 万条第一视角视频片段上的接触标签由视频手部追踪器自动标出，无需触觉传感器或人工标注；部署时预测出的接触还会直接顶开机器人手的关键点目标。在两只 20-DoF 手的真机双臂任务上，仅用 20 条遥操作演示就把最强基线的平均成功率从 17.2% 提到 41.7%。

---

### 11. Dex-DAgger: Correcting Dexterous Hand Policies with a Compliant Active Leader Glove

**arXiv**: [2612.10550](https://arxiv.org/abs/2612.10550) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, dagger, compliant-control, active-leader-glove, dexterous-manipulation, remote-correction, NVIDIA | **Categories**: cs.RO | **Pages**: 17

**Authors**: Alvin Zhu; Mengda Xu; Yifan Hou; Shenli Yuan; Ken Goldberg; Pieter Abbeel; Linxi "Jim" Fan; Yuke Zhu

**Affiliation**: NVIDIA; UC Berkeley; UT Austin

**Abstract**

> Human-in-the-loop DAgger improves a robot policy by training on human corrections of its failures. Correcting a dexterous hand requires feedback of the policy's intended action and of the hand's contact with the object. A takeover replaces the policy's command with the human's and conveys nothing about the policy's intention. The command can then jump and disturb a grasped object, and the human can introduce large motion strategy changes. We present Dex-DAgger, a remote compliant DAgger system for long-horizon, contact-rich dexterous hand tasks such as tool use and in-hand rotation. Dex-DAgger leverages compliance control to render policy-intention and environment-contact feedback through an active glove. The human can thus correct the hand while the policy keeps running, and return toward it before hand-back. The 16-degree-of-freedom glove is kinematically matched to joints of the target robot hand and synchronized to the running policy. With one round of 20 corrective episodes per task, Dex-DAgger raises the average end-to-end success of a post-trained GR00T 2 world-action model on six real-robot tasks from 0.29 to 0.69. The same number of additional demonstrations reaches 0.30, and takeover DAgger on the same synchronized glove reaches 0.48. These results show that remote compliant correction and kinematically matched hardware together enable learning for highly dexterous manipulation. Videos are available at: https://research.nvidia.com/labs/gear/dex-dagger/

**Key findings**

- **Finding**: 每任务一轮 20 条纠正回合，就把 GR00T 2 世界动作模型在 6 个真机灵巧手任务上的平均端到端成功率从 0.29 提到 0.69；同样数量的额外演示只到 0.30，同一手套上的接管式 DAgger 只到 0.48。
- **Inference**: 关键差别在于接管会丢掉策略的意图信息并让指令跳变，而柔顺纠正能在策略继续运行的同时把意图与接触两路信息传给人类。
- **Recommendation**: 采集灵巧手纠正数据时优先用与目标手关节匹配的柔顺主从手套，而不是直接接管，避免指令跳变破坏已抓持的物体。

**Key figures**

*Framework - Dex-DAgger. (a) Remote compliant correction, illustrated on In-hand screwdriving. The human corrects the robot hand through the kinematically matched active glove while the policy keeps runn*

![Dex-DAgger: Correcting Dexterous Hand Policies with a Compliant Active Leader Glove - framework](res/2612.10550_framework.png)

*Result - Overview of Dex-DAgger. (a) During an intervention, the 16-DoF active glove worn by the human (leader) commands the robot hand. (b) The commanded hand, 𝑞cmd = 𝑞glove, with the policy target*

![Dex-DAgger: Correcting Dexterous Hand Policies with a Compliant Active Leader Glove - result](res/2612.10550_result.png)

**Why this ranks #11**: 用柔顺主动手套做远程 DAgger 纠正：16 自由度手套与目标机器人手的关节运动学匹配并与运行中的策略同步，柔顺控制把「策略意图」和「环境接触」两路力矩反馈给人类，策略全程不停机。6 个真机灵巧手任务上，每任务一轮 20 条纠正回合就把后训练过的 GR00T 2 世界动作模型成功率从 0.29 提到 0.69；同样数量的额外演示只到 0.30，接管式 DAgger 只到 0.48。

---

### 12. PhysQuant: A Study of Quantitative Physical Understanding, Control, and Planning in Vision-Language-Action Models

**arXiv**: [2612.11964](https://arxiv.org/abs/2612.11964) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, vla-benchmark, quantitative-physics, metric-grounding, domain-randomization, long-horizon-planning, AICV Lab | **Categories**: cs.RO | **Pages**: 24

**Authors**: Phu Loc Nguyen; Hao Vo; Cuong Ngo; Duy Minh Ho Nguyen; Anh Nguyen; Khoa Vo; Ngan Le

**Affiliation**: AICV Lab, University of Arkansas; University of Stuttgart; German Research Center for AI; Max Planck Research School for Intelligent Systems; University of Liverpool

**Abstract**

> Quantitative physical understanding refers to a model's ability to perceive and reason about measurable properties of the physical world, such as object dimensions, spatial distances, and geometric relationships, in metric units. This capability is essential for robotic manipulation, where agents must ground numerical instructions in physical environments and translate them into precise actions. However, existing Vision-Language-Action (VLA) benchmarks primarily focus on semantic and relative spatial understanding, leaving quantitative manipulation capabilities largely unexplored. We introduce PhysQuant, a large-scale dataset and benchmark comprising 50K demonstration trajectories across nine task families spanning Spatial Understanding, Spatial Control, and Long-Horizon Planning. Unlike prior benchmarks, PhysQuant employs an autonomous data collection pipeline under expert design with parametric object generation, controlled domain randomization, and collision-aware motion planning, enabling scalable and diverse quantitative manipulation tasks. Evaluating seven representative VLAs reveals substantial limitations, with the strongest model achieving only 3.6% overall success. Further analyses show that environmental diversity significantly degrades performance, while explicit 3D spatial and physical information significantly improves task success. These findings highlight the limitations of current VLAs in quantitative physical grounding and provide a foundation for developing more precise and reliable robotic agents.

**Key findings**

- **Finding**: PhysQuant 含 50K 条演示轨迹与 9 个任务族，评测 7 个代表性 VLA 后，最强模型的整体成功率也只有 3.6%。
- **Inference**: 现有 VLA 基准偏重语义与相对空间关系，厘米级、米制单位的定量物理落地几乎既无训练数据也无评测覆盖。
- **Recommendation**: 要评估 VLA 的定量物理能力，必须给带度量单位的数值指令，并在固定随机种子下单独报告环境多样性带来的性能衰减。

**Key figures**

*Framework - Overview of PhysQuant. Nine task families span spatial understanding, spatial control, and long-horizon planning. The illustrated instructions require grounding physical and spatial measurem*

![PhysQuant: A Study of Quantitative Physical Understanding, Control, and Planning in Vision-Language-Action Models - framework](res/2612.11964_framework.png)

*Result - Dataset statistics of PhysQuant. Distributions of demonstration episodes across task families, object counts per scene, and language instruction characteristics, highlighting the diversity o*

![PhysQuant: A Study of Quantitative Physical Understanding, Control, and Planning in Vision-Language-Action Models - result](res/2612.11964_result.png)

**Why this ranks #12**: 面向 VLA 定量物理理解的大规模基准：50K 条演示轨迹、9 个任务族，覆盖空间理解、空间控制与长程规划三类，用参数化物体生成、受控域随机化和碰撞感知运动规划做自动化采集。评测 7 个代表性 VLA 后发现最强模型整体成功率也只有 3.6%，且环境多样性显著拉低表现，而显式 3D 空间与物理信息则显著提升任务成功率。

---

### 13. HumanoidDojo: A Comprehensive Humanoid Loco-Manipulation Benchmark for Whole-Body Coordination and Long-Horizon Tasks

**arXiv**: [2612.11989](https://arxiv.org/abs/2612.11989) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, humanoid-benchmark, loco-manipulation, whole-body-coordination, tactile-feedback, stage-wise-scoring, Harbin Institute of Technology | **Categories**: cs.RO | **Pages**: 27

**Authors**: Erxin Guo; Jiaxu Kang; Yucheng Huang; Jiangbo Pei; Feifan Wen; Senrong Chen; Maosheng Sun; Yujie Wei; Zerong Guan; Kaiyang Li; Xuhua Song; Wenxun Zheng

**Affiliation**: Harbin Institute of Technology, Shenzhen; PengCheng Laboratory; Shenzhen Loop Area Institute; Tsinghua University; Imperial College London

**Abstract**

> Despite significant advances in humanoid locomotion and manipulation, existing benchmarks primarily evaluate individual skills or their sequential compositions, overlooking the demands of whole-body coordination over long horizons. Hand dexterity and tactile perception, both central to human manipulation, also remain underrepresented. To address this gap, we introduce HumanoidDojo, a comprehensive humanoid loco-manipulation benchmark with tasks designed directly from practical workflows to preserve their inherent dependencies and physical constraints. HumanoidDojo consists of four evaluation settings. HumanoidDojo-Main includes 40 tasks across three difficulty levels in four realistic simulated environments, with diverse challenges in long-horizon execution and whole-body coordination. To broaden the scope of evaluation, HumanoidDojo-Dex introduces four whole-body dexterous manipulation tasks using a 20-DoF hand, while HumanoidDojo-Tac investigates the role of tactile feedback across eight tasks. HumanoidDojo-Real further extends evaluation beyond simulation through four real-world tasks. Beyond overall task success, we provide a fine-grained evaluation protocol with stage-wise assessments of task progress. We systematically benchmark representative VLA, WAM and agentic policies, establishing baselines and characterizing the capabilities and limitations of existing approaches. The datasets and source code are publicly available on the project website.

**Key findings**

- **Finding**: HumanoidDojo 主集含 40 个任务、三个难度等级与四个仿真环境，另有 4 个 20-DoF 手的全身灵巧操作任务、8 个触觉任务和 4 个真机任务，并提供 2,800 条全身遥操作演示。
- **Inference**: 把任务按真实工作流反推设计才能保留其中的物理依赖与阶段顺序，单项技能或顺序拼接的评测会漏掉全身协调这一层。
- **Recommendation**: 评测人形策略时除了总成功率，还应报告分阶段加权的进度得分，以区分「完全没做」与「只做了一半」。

**Key figures**

*Framework - Overview of HumanoidDojo. HumanoidDojo is a comprehensive humanoid loco-manipulation benchmark with tasks derived directly from practical workflows, emphasizing long-horizon execution and wh*

![HumanoidDojo: A Comprehensive Humanoid Loco-Manipulation Benchmark for Whole-Body Coordination and Long-Horizon Tasks - framework](res/2612.11989_framework.png)

*Result - HumanoidDojo-Main Scene Overview. The four environments are the apartment (top left), office (top right), retail store (bottom left), and industrial facility (bottom right). Each panel pairs*

![HumanoidDojo: A Comprehensive Humanoid Loco-Manipulation Benchmark for Whole-Body Coordination and Long-Horizon Tasks - result](res/2612.11989_result.png)

**Why this ranks #13**: 以实际工作流直接反推任务的人形 loco-操作基准，含四个评测设置：主集 40 个任务、三个难度等级、四个真实感仿真环境；Dex 用 20-DoF 手做 4 个全身灵巧操作任务；Tac 在 8 个任务上考察触觉反馈的作用；Real 提供 4 个真机任务，另附 2,800 条全身遥操作演示与分阶段加权的细粒度评测协议。

---

### 14. Scalable Simulation of Humanoid Walking on Sand with Learned Contact

**arXiv**: [2612.12146](https://arxiv.org/abs/2612.12146) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, granular-contact, learned-surrogate, humanoid-locomotion, mpm, sim-to-real, NVIDIA | **Categories**: cs.AI, cs.LG, cs.RO | **Pages**: 7

**Authors**: Mohammad Amin Nabian; Mohammadmehdi Ataei; Junnosuke Kamohara; Clemens Schwarke; Yunrong Guo; Yashraj Narang; Gilles Daviet; Sanjay Choudhry

**Affiliation**: NVIDIA; Georgia Institute of Technology; ETH Zurich

**Abstract**

> Training humanoid walking policies on sand requires predicting how yielding terrain changes foot contact forces. The material point method (MPM) resolves this interaction accurately, but simulating particles makes policy training expensive. We test whether explicit particles can be replaced during training by the deforming local sand surface, the geometry of the intruding body, and its recent motion. We introduce Neural Sand Contact (NeSC), a learned contact surrogate coupled to a rigid-body simulator. Trained only on scripted MPM contacts, NeSC updates a terrain elevation map, predicts for each surface element of the foot the maximum force the sand can resist in a given direction of motion, and applies the contact force and torque within these limits that most reduce the foot's kinetic energy (maximum dissipation). On held-out MPM contacts with prescribed body motions, NeSC nearly halves force prediction error relative to resistive force theory (RFT), a widely used reduced-order model of granular resistive forces, fitted to MPM contacts (32.1 % versus 60.7 % normalized RMSE). Humanoid policies trained with NeSC on planar sand transfer zero-shot to a full MPM sand bed across flat, sloped, and unseen uneven terrains without falling, matching policies trained in local moving-patch MPM in speed tracking (89-96 % versus 85-90 % of commanded speed). In three hardware trials, a NeSC-trained policy walks on real sand tilted up to 20 degrees. These results suggest that a learned contact model can replace particle simulation for humanoid walking on sand, and its higher throughput accelerates policy training 60-fold (120 to 2 GPU-hours).

**Key findings**

- **Finding**: 在留出的 MPM 接触上 NeSC 的力预测归一化 RMSE 为 32.1%，而拟合 MPM 接触的降阶模型 RFT 为 60.7%；训练同样策略的 GPU 成本从 120 小时降到 2 小时。
- **Inference**: 决定沙地行走难度的其实只是局部自由表面与侵入体的相对运动，因此显式粒子在训练回路里并非必需。
- **Recommendation**: 需要在松散颗粒地形上训练人形策略时，可先用 MPM 生成少量接触数据训练代理模型，再把训练切回刚体仿真。

**Key figures**

*Framework - A humanoid controlled by a NeSC-trained policy walks on sand in MPM. The blue side shows the MPM surface on a 4 cm grid, colored by depth. Black arrows show MPM forces, and blue arrows show*

![Scalable Simulation of Humanoid Walking on Sand with Learned Contact - framework](res/2612.12146_framework.png)

*Result - NeSC in the simulation loop. (a) The limit network takes each element’s depth from the elevation map and its motion from the simulator and predicts its force limit fi. The contact solver pro*

![Scalable Simulation of Humanoid Walking on Sand with Learned Contact - result](res/2612.12146_result.png)

**Why this ranks #14**: 用学习到的接触代理替代粒子模拟来训练沙地人形步态：NeSC 只读形变沙面高程图、足端侵入几何与近期运动，更新高程图并预测每个表面元在某运动方向上沙面可承受的最大力，再在该上限内取最能降低足端动能的接触力与力矩。在留出的 MPM 接触上把归一化 RMSE 从 RFT 的 60.7% 降到 32.1%，策略训练成本从 120 GPU 小时降到 2 GPU 小时。

---

### 15. Kinex: One Self-Improving Agent for Every Robot

**arXiv**: [2612.12448](https://arxiv.org/abs/2612.12448) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, robot-harness, self-improving, ros2, code-as-skill, sim-to-real, Georgia Institute of Technology | **Categories**: cs.AI, cs.LG, cs.RO | **Pages**: 30

**Authors**: Chenxiao Gao; Rushi Qiang; Haitong Ma; Yizhou Zhao; Huijie Tang; Yuyang Zhang; Lening Li; Na Li; Bo Dai

**Affiliation**: Georgia Institute of Technology; Harvard University

**Abstract**

> Coding agents now excel at software engineering, yet controlling physical robots remains difficult without a general embodied harness. Existing harnesses rely on rigid task-specific wrappers, suffer from timing mismatches between simulation and hardware, and expose static tools that cannot accumulate experience. We present the Kinex agent, which equips any foundation model with a general and self-improving robotics harness, allowing it to operate across diverse robot morphologies in both simulation and the real world. Kinex structures robot control into three layers, comprising a Device layer of modular ROS 2 interfaces, an Execution layer orchestrating them via Python asyncio over a persistent runtime with a unified world clock for sim-to-real alignment, and a Skill layer of progressively disclosed procedural guidance. Beyond interactive control, Kinex supports two self-improving deployment modes: Code-as-Policy distills a standalone task program that runs with zero LLM calls, while Code-as-Skill distills a reusable, task-agnostic library of tools and skills that an LLM agent invokes at runtime, transferring across unseen tasks and models. Empirically, on RoboDojo at the highest reasoning effort, Kinex with only raw primitives operates purely zero-shot without prior task knowledge and reaches 77.4% success at up to 4.8x lower API cost than baseline harnesses, while self-improvement via Code-as-Skill raises this to 79.8%. On RoboCasa, Code-as-Skill doubles zero-shot success from 41% to 82% and transfers directly across unseen models. In real-world trials on a physical bimanual robot, Kinex simplifies hardware onboarding and achieves zero-shot control with 32% lower wall time and 49% lower API cost on average than baseline harnesses, while simulation-distilled Code-as-Policy programs transfer zero-shot to cut execution time by over 3x with zero LLM calls at runtime.

**Key findings**

- **Finding**: Kinex 在 RoboDojo 上仅凭原始原语零样本达到 77.4% 成功率，API 成本比基线 harness 低至 4.8 分之一；Code-as-Skill 自改进后升到 79.8%，在 RoboCasa 上把 50 个目标任务的成功率从 41% 提到 82%。
- **Inference**: 机器人智能体缺的不是更强的模型，而是一个能抽象异构硬件、对齐仿真与真实时钟、并把经验固化成可复用技能库的通用 harness。
- **Recommendation**: 换新机器人时优先投资 harness 层，把设备做成带 schema 的类型化接口，并让执行层用统一世界时钟对齐仿真与实机。

**Key figures**

*Framework - The KINEX agent. KINEX pairs any foundation model with a three-layer harness that connects it to physical and simulated robots. This architecture enables self-improvement, allowing the agen*

![Kinex: One Self-Improving Agent for Every Robot - framework](res/2612.12448_framework.png)

*Result - From robot hardware to typed KINEX devices. Each component shows its device name above its profile type (e.g., both wheeled and quadruped bases share locomotion), drawn from the eleven type*

![Kinex: One Self-Improving Agent for Every Robot - result](res/2612.12448_result.png)

**Why this ranks #15**: 给任意基础模型配的通用可自改进机器人 harness：Device 层用模块化 ROS 2 接口（支持 11 种设备类型）、Execution 层用 Python asyncio 编排并以统一世界时钟对齐仿真与硬件、Skill 层做渐进披露的程序性指导。RoboDojo 上仅用原始原语零样本即达 77.4% 成功率，API 成本比基线 harness 低至 4.8 分之一，Code-as-Skill 自改进后升到 79.8%。

---

### 16. RoboRAS: A Unified Calibration and Domain Randomization System for Zero-Shot Sim-to-Real

**arXiv**: [2612.12589](https://arxiv.org/abs/2612.12589) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, calibration, domain-randomization, sim-to-real, product-manifold, uncertainty-quantification, [unverified] | **Categories**: cs.RO | **Pages**: 11

**Authors**: Zengxiang Huang; Zhexiong Wang; Zhengyi Fang; Yuchen Bian; Hanbing Zhang; Qimai Yan; Guangxin Yang; Shengze Xu; Jianjie Chen; Haoyang Luo; Mingzhe Liu; Haifeng Zhang

**Affiliation**: [unverified]

**Abstract**

> Collecting real-world interaction data is expensive, limiting the scalability of robotic manipulation policies; synthesizing data at scale in simulation for zero-shot real-world transfer is a key path to overcoming this bottleneck. However, real robots and simulators suffer from simultaneous kinematic, sensing, and control mismatches, and existing work lacks an end-to-end Real-to-Sim-to-Real (R2S2R) pipeline connecting calibration with domain randomization (DR). To address this gap, we present RoboRAS (Robot Reality-Alignment System), a unified cross-embodiment R2S2R calibration and posterior-driven DR system requiring no external metrology -- relying solely on onboard sensors and low-cost calibration boards. In calibration, RoboRAS performs robust MAP estimation on a product manifold with second-moment covariance calibration to eliminate posterior collapse. In transfer, we introduce Sim-Admissible Equivalent Projection (SAEP) to optimally map the high-dimensional calibrated posterior onto simulator-tunable parameters, yielding a tuning-free joint DR distribution and theoretical bounds linking calibration error to real-world transfer success. Across dual-arm, wheeled-arm, and humanoid platforms, RoboRAS cuts reprojection error by up to 84% over open-source tools, reduces closed-loop 3D tracking error by nearly an order of magnitude, and restores 90% confidence coverage from <2% to 93.3% overall. The resulting DR achieves 88% zero-shot manipulation success, outperforming hand-tuned DR and other baselines.

**Key findings**

- **Finding**: RoboRAS 在双臂、轮臂与人形平台上把重投影误差最多降低 84%，把 90% 置信覆盖率从不足 2% 恢复到 93.3%，最终零样本操作成功率达到 88%。
- **Inference**: 域随机化的范围不该手工设定，而应从标定得到的后验分布里投影出来，这样标定误差与迁移成功率之间才有可解释的联系。
- **Recommendation**: 做零样本 sim-to-real 时，先把标定参数的后验算出来再让域随机化跟随其后验，而不是直接手调随机化区间。

**Key figures**

*Framework - Overview of RoboRAS real-to-sim-to-real results. (a) Geometric calibration aligns predicted ChArUco corners with detections on a held-out view. (b) Controller calibration eliminates trajecto*

![RoboRAS: A Unified Calibration and Domain Randomization System for Zero-Shot Sim-to-Real - framework](res/2612.12589_framework.png)

*Result - Overview of RoboRAS. (a) Self-collected static board views and dynamic trajectories. (b) Command-decoupled Real-to-Sim calibration via static manifold MAP with bias-separated*

![RoboRAS: A Unified Calibration and Domain Randomization System for Zero-Shot Sim-to-Real - result](res/2612.12589_result.png)

**Why this ranks #16**: 打通 Real-to-Sim-to-Real 的标定与域随机化系统：只依赖机载传感器与低成本标定板，在乘积流形上做 MAP 标定并用二阶矩协方差标定消除后验坍缩，再用 Sim-Admissible Equivalent Projection 把高维标定后验最优映射到仿真可调参数，得到免调参的联合 DR 分布。双臂、轮臂与人形平台上重投影误差最多降 84%，90% 置信覆盖率从不足 2% 恢复到 93.3%，零样本操作成功率 88%。

---

### 17. Structured Experience Distillation for VLA Self-Improvement

**arXiv**: [2612.12927](https://arxiv.org/abs/2612.12927) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, vla-self-improvement, mcts, experience-distillation, action-value, embodied-bench, Nanjing University | **Categories**: cs.RO | **Pages**: 23

**Authors**: Yuchen Yang; Yue Wu; Shilin Zhang; Wenhao Wu; Xinyi Xie; Rui Wang; Pichao Wang; Junyan Wang; Zhenhong Sun; Zhi Wang

**Affiliation**: Nanjing University; Ningbo University; NVIDIA; University of Adelaide; Australian National University

**Abstract**

> Recursive self-improvement (RSI) of vision-language-action (VLA) models requires turning limited interactions into effective supervision. Homogeneous collection and uniform imitation underuse the structure of successful experience, restricting behavioral coverage across trajectories and overlooking action-value differences among alternatives from the same state. Our diagnostic study shows that broader behavioral coverage and evaluation-guided supervision both promote subsequent policy improvement. Building on this observation, we propose StED (Structured Experience Distillation), which converts search experience into structured supervision, capturing diverse successful behaviors and their relative action values to support recursive VLA self-improvement. StED uses Monte Carlo tree search with enhanced branch exploration to efficiently acquire diverse successful behaviors and record the outcomes of alternative actions from shared states. It distills this experience through the policy's native supervised objective, using empirical action values backed up during search to give higher-value actions greater influence while retaining multiple successful alternatives. The updated policy proposes actions for the next round, while a Q-evaluator trained on search outcomes guides further search. StED improves direct-policy success by 8.1 points on RoboTwin 2.0 and 27.2 points on EB-Habitat. After three rounds, Qwen3.5-4B surpasses Qwen3.5-27B by 6.7 points on EB-Habitat. On an AgileX PiPER-X dual-arm robot, StED raises success from 38.3% to 57.8% (+19.5 points) across six real-world manipulation tasks.

**Key findings**

- **Finding**: StED 在 RoboTwin 2.0、EB-Habitat 与 EB-Navigation 上分别把直接策略成功率提高 8.1、27.2 与 16.2 点；真机双臂 6 个任务上成功率从 38.3% 提升到 57.8%。
- **Inference**: 同质化收集与统一模仿会浪费成功经验里的结构信息——既丢掉了行为多样性，也丢掉了同一状态下备选动作之间的价值差异。
- **Recommendation**: 做策略自改进时，用带分支探索的搜索同时攒「多样成功轨迹」与「同状态备选动作结果」两类数据，再按动作价值加权蒸馏。

**Key figures**

*Framework - VLA self-improvement through structured experi- ence distillation. (a) Homogeneous successful rollouts restrict be- havioral coverage, while uniform imitation overlooks action-value differen*

![Structured Experience Distillation for VLA Self-Improvement - framework](res/2612.12927_framework.png)

*Result - Overview of StED. (a) Experience acquisition: the VLA policy proposes candidate actions for MCTS with enhanced branch exploration, and the buffer stores two structures: distinct successful t*

![Structured Experience Distillation for VLA Self-Improvement - result](res/2612.12927_result.png)

**Why this ranks #17**: 把搜索经验转成结构化监督以实现 VLA 递归自改进：用带增强分支探索的蒙特卡洛树搜索采集多样的成功行为，并记录同一状态下备选动作的结果，再用策略自身的监督目标蒸馏，让经验证的动作价值给高价值动作更大权重。RoboTwin 2.0 上直接策略成功率提升 8.1 点、EB-Habitat 提升 27.2 点，真机 AgileX PiPER-X 双臂 6 个任务成功率从 38.3% 提到 57.8%。

---

### 18. Robota-RSI: Toward Unified Harness Pre-Training, Consolidation, and Post-Training for Robot-Use Agents

**arXiv**: [2612.13193](https://arxiv.org/abs/2612.13193) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, robot-harness, harness-rsi, skill-consolidation, tool-library, code-agent, NVIDIA | **Categories**: cs.RO | **Pages**: 21

**Authors**: Yunze Liu; Jing Wang; Jin Cao; Haonan Ge; Wenkun He; Zhuoyang Zhang; Dantong Niu; Yunong Liu; Boyi Li; Zhen Dong; Yuke Zhu; Linxi "Jim" Fan

**Affiliation**: NVIDIA

**Abstract**

> Robota-RSI automates recursive self-improvement of robot-use harnesses. Coding agents revise harness instructions and executable tools using execution feedback while model weights remain fixed. Pre-training learns one shared strategy and executable library across source tasks. Consolidation packages tool compositions, checks, and recovery into skills exposed as native tools, producing Robota-Harness. Post-training adapts the strategy of a separate copy to each target task, retaining the inherited skills. On 34 RoboDojo configurations, Robota-Harness raises Opus 5.5 success from 9.1% to 49.4%. On jointly successful layouts, it runs 1.49 times faster and reduces model cost by 45.5% relative to the pretrained harness. The Opus-pretrained and consolidated harnesses transfer unchanged to PEAR and GPT-6.2 Astra. Direct reuse of Robota-Harness yields 24.4% and 65.3% success, respectively. With a platform adapter, the same strategy and tools also transfer to LIBERO-Long, raising Opus 5.5 success from 56% to 80% on unseen initial states. On ten RoboWild tasks, post-training from Robota-Harness reaches mean final task progress of 0.488 versus 0.293 from scratch after 30 updates per task. Post-training in a real-to-sim reconstruction of a dual-arm YAM cell transfers to the real robot for Mahjong Kong and Logo Assembly.

**Key findings**

- **Finding**: 在 34 个 RoboDojo 配置上 Opus 5.5 成功率从无 harness 的 9.1% 升到预训练后的 38.5%、固化后的 49.4%；两个学到的 harness 共同解出的 101 个布局上，平均完成时间从 10.12 分钟降到 6.81 分钟、模型成本下降 45.5%。
- **Inference**: 固化阶段把散落的工具组合、检查与恢复逻辑变成原生技能，才能让 harness 既更快又更省，而不是简单堆更多工具。
- **Recommendation**: 想让机器人智能体跨任务迁移，应把可复用能力固化成工具级技能，再对每个目标任务单独做策略后训练。

**Key figures**

*Framework - Robota-RSI evolves one shared Robota-Harness through pre-training and consolidation. Its skills, exposed as native tools, combine perception, motion, veriﬁcation, and recovery, allowing a f*

![Robota-RSI: Toward Unified Harness Pre-Training, Consolidation, and Post-Training for Robot-Use Agents - framework](res/2612.13193_framework.png)

*Result - Pre-training and consolidation produce one shared Robota-Harness, and post-training adapts a separate copy to each target task. The upper row compares these stages with model training, and*

![Robota-RSI: Toward Unified Harness Pre-Training, Consolidation, and Post-Training for Robot-Use Agents - result](res/2612.13193_result.png)

**Why this ranks #18**: 自动化机器人 harness 的递归自改进：预训练阶段学一份跨任务共享的策略与可执行库，固化阶段把工具组合、检查与恢复打包成以原生工具形式暴露的技能得到 Robota-Harness，后训练再把策略适配到各目标任务。34 个 RoboDojo 配置上 Opus 5.5 成功率从 9.1% 经预训练升到 38.5%、固化后到 49.4%，共同解出的 101 个布局上平均完成时间从 10.12 分钟降到 6.81 分钟、模型成本降 45.5%。

---

### 19. Contact-Informed Visuomotor Interface: Learning Force-Vision Fusion in Image Space for Contact-Rich Manipulation

**arXiv**: [2612.13510](https://arxiv.org/abs/2612.13510) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, force-vision-fusion, image-space, teacher-student, contact-rich, visuomotor-policy, Northwestern Polytechnical University | **Categories**: cs.RO | **Pages**: 9

**Authors**: Chenxi Liu; Haorun Jia; Guoshai Yang; Feng Wang; Chenyu Liu

**Affiliation**: Northwestern Polytechnical University; China University of Geosciences

**Abstract**

> Visually similar observations can correspond to different contact states and interaction loads in contact-rich manipulation. We present CIVI, a Contact-Informed Visuomotor Interface that learns to encode force and torque information into RGB observations for reuse across visuomotor policies. An action-supervised teacher fuses wrench histories with visual tokens to learn contact-sensitive representations. A student renderer distills these representations into image residuals by matching the teacher's feature responses to paired wrench histories, with images and contact switches held fixed. The rendered images are supervised through a frozen visual pathway using response alignment and an auxiliary absolute-context loss. Contact gating activates rendering during interaction. Within each task, the frozen renderer is shared across downstream policies trained or fine-tuned with their original architectures and action-learning objectives. Experiments on LIBERO-FT, ForceBench, and three real-world tasks evaluate CIVI across visual backbones and policy families. On Weight Sort, CIVI increases $π_0$ success from 44.5% to 79.0%. On the real-world tasks, CIVI improves average success by 20.0 percentage points for $π_0$ and 18.3 percentage points for Diffusion Policy.

**Key findings**

- **Finding**: CIVI 在 Weight Sort 上把 π0 的成功率从 44.5% 提到 79.0%；在真机任务上 π0 的平均成功率提高 20.0 个百分点，Diffusion Policy 提高 18.3 个百分点。
- **Inference**: 视觉上几乎一样的两帧可能对应完全不同的接触状态，把接触信息渲染进图像空间才能让原本只用 RGB 的策略直接复用。
- **Recommendation**: 同一套接触增强渲染器可跨策略共享，无需改动下游架构或重训融合模块，只需用新增的图像残差替换原始观测。

**Key figures**

*Framework - Overview of CIVI. (a) Visually similar observations can correspond to different contact states: the frames just before contact (t1) and just after contact (t2) look nearly identical in RGB,*

![Contact-Informed Visuomotor Interface: Learning Force-Vision Fusion in Image Space for Contact-Rich Manipulation - framework](res/2612.13510_framework.png)

*Result - How physical signals reach a visuomotor policy. (a) In-policy fusion separates them only inside the latent space of the policy it was trained with, so the fusion must be redesigned and retra*

![Contact-Informed Visuomotor Interface: Learning Force-Vision Fusion in Image Space for Contact-Rich Manipulation - result](res/2612.13510_result.png)

**Why this ranks #19**: 把力与力矩信息编码进 RGB 观测以复用给任意视觉运动策略：动作监督的教师把末端 wrench 历史与视觉 token 融合学出接触敏感表示，学生渲染器在图像与接触开关固定的条件下把该表示蒸馏成图像残差，并用冻结视觉通路做响应对齐与绝对上下文辅助损失，接触门控只在交互期间开启渲染。同一个冻结渲染器可被不同下游策略共享，Weight Sort 上 π0 成功率从 44.5% 提到 79.0%。

---

### 20. Touch in the Loop: Hierarchical Visuo-Tactile World Action Models for Contact-Rich Manipulation

**arXiv**: [2612.13532](https://arxiv.org/abs/2612.13532) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, visuo-tactile, world-action-model, hierarchy, tactile-feedback, action-chunking, Beihang University | **Categories**: cs.CV, cs.RO | **Pages**: 25

**Authors**: Moyang Liu; Chen Gao; Yuhang Zheng; Yujie Zang; Qingda Hu; Yupeng Zheng; Yizhou Hong; Zhiwei Yang; Shuicheng Yan; Si Liu; Wenchao Ding

**Affiliation**: Beihang University; National University of Singapore; TARS Robotics; Fudan University; Institute of Automation, Chinese Academy of Sciences

**Abstract**

> We introduce TouchAtlas, a large-scale vision-tactile-language-action dataset of 32,081 multimodal trajectories across 105 tasks and 26 contact behaviors, capturing diverse within-task strategies, shared contact behaviors under different task constraints, and outcomes spanning success, recovery, partial success, and failure. We further propose TouchCompass, a hierarchical visuo-tactile world action modeling paradigm that closes the tactile feedback loop at both the execution and prediction levels. Specifically, touch is integrated across three timescales. A slow visuo-tactile world action model jointly predicts future visual observations, tactile signals, and actions. A fast module corrects current actions with live touch. An intermediate module aggregates live touch and the resulting corrections into an Interaction State that modulates the ongoing denoising of the next chunk. In real-world experiments, TouchCompass achieves an average task score of 73.75, outperforming the strongest baseline by 23 points, and additional pretraining on TouchAtlas further raises it to 79.75. Experiments show robustness to contact perturbations, as well as generalization to unseen objects and initial positions. Project Page (Data, Code & Models): https://bl9cksheep.github.io/touch-in-the-loop/

**Key findings**

- **Finding**: TouchAtlas 含 32,081 条轨迹、105 个操作任务与 26 种接触行为；TouchCompass 在真机上取得 73.75 的平均任务分，比最强基线高 23 分，加 TouchAtlas 预训练后升到 79.75。
- **Inference**: 触觉只在执行层闭环时能纠正当前动作块，却无法修正对未来的预测，因此必须在预测层也把触觉接进生成过程。
- **Recommendation**: 做接触密集操作时把触觉接入做成三层——慢速预测层、快触觉执行纠正层与跨块汇总的交互状态层，并准备带失败与恢复标注的数据集。

**Key figures**

*Framework - TouchAtlas and TouchCompass. Left: TouchAtlas comprises diverse 32,081 trajectories across 105 manipulation tasks and 26 contact behaviors. Middle: TouchCompass introduces a new hierarchical*

![Touch in the Loop: Hierarchical Visuo-Tactile World Action Models for Contact-Rich Manipulation - framework](res/2612.13532_framework.png)

*Result - Comparison of tactile feedback paradigms. (a) Tactile-conditioned policies use touch as inputs, and each chunk is predicted and executed open-loop. (b) High-frequency tactile feedback closes*

![Touch in the Loop: Hierarchical Visuo-Tactile World Action Models for Contact-Rich Manipulation - result](res/2612.13532_result.png)

**Why this ranks #20**: 同时补数据与闭环的视触觉方案：TouchAtlas 收集 32,081 条多模态轨迹，覆盖 105 个操作任务与 26 种接触行为并标注成功、恢复、部分成功与失败；TouchCompass 用慢速视触觉世界动作模型联合预测未来视觉、触觉与动作，叠加快速模块用实时触觉纠正当前动作，再由中间模块汇总成 Interaction State 调制下一动作块的在线去噪。真机平均任务分 73.75，比最强基线高 23 分，加 TouchAtlas 预训练后升到 79.75。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- world_embodied axis final count: 20
- Wild-cards in this axis: 0
- Figure assets: 2026-12-09/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-09_world_embodied_entry.md`.
