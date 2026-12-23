# Mine Arxiv Daily Digest - 2026-12-23 (具身智能与世界模型 Axis, 27 papers)

**Generated**: 2026-12-23 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-22 (announced 2026-12-23 01:00 UTC)

**Batch window**: 2026-12-12T19:00:00Z .. 2026-12-22T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: world_embodied (27 papers, base 18, cap 35)

**Directions**: world_model (15), embodied (12)

**Selection**: 27 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 世界模型、学习型模拟器与具身智能，含移动操作、人形控制、触觉反射、VLA 策略与真机部署

**Wild-card**: 0 篇 —— world_model 120 篇、embodied 396 篇够格候选，rel≥8 共 76 篇远超本轴 27 个席位，名额全部由同轴内更靠前的论文占满，没有启用任何补位名额。

本轴 27 篇超基准 18：world_model 15 篇（基准 7，超 8）、embodied 12 篇（基准 11，超 1）。两方向 rel≥9 共 7 篇（world_model 0、embodied 7）全部入选；够格候选 516 篇、rel≥8 共 76 篇，供给较为充裕。多出的 9 个名额由其他轴让出吸收，全轴没有 rel≥9 落选，未撞到 axis 上限 35。

---

## 世界模型与学习型模拟器 · `world_model` (15 papers)

15 篇超基准 7（超 8 个名额），无 rel9，全部为 rel8。LaDrive 在冻结 VFM 特征上学紧凑预测空间做驾驶世界-动作模型；LR-JEPA 把推理步当动作在潜空间预测下一句嵌入并用 TD 训练能量头；EgoUniVerse 以 canonical body map 统一视频、相机与全身运动生成；HWM-0 用 10 万小时人类/机器人/仿真数据，单检查点覆盖 5 个机器人基准；LARO 用单一潜在世界模型双模式做视觉导航，仿真 41.5%；LeShell 在冻结 LeWM 高斯壳上规划，提升 14.6–38.3 点并快 49.3 倍；Moonwalk 在冻结 DINO-WM 做递归反向后缀嫁接，90 组对比赢 83 组；WorldState 用对数增长隐式记忆提升长程一致性；W⁴Mem 在 Minecraft 500 帧上 MSE 降 36.1%；当世界模型 stall 时 ECP 把 PushObj 成功率 43.7%→72.3%。

### 1. LaDrive: End-to-End Driving Can Be Simpler Than You Think with World-Action Models

**arXiv**: [2612.25437](https://arxiv.org/abs/2612.25437) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-action-model, driving-planning, latent-prediction-space, frozen-vfm, end-to-end-driving, Archimedes | **Categories**: cs.CV | **Pages**: 24

**Authors**: Efstathios Karypidis; Eloi Zablocki; Alexandre Boulch; Andrei Bursuc; Nikos Komodakis; Matthieu Cord; Spyros Gidaris

**Affiliation**: Archimedes, Athena Research Center; valeo.ai; National Technical University of Athens; University of Crete; IACM-Forth

**Abstract**

> Planning a safe trajectory requires anticipating how the driving scene will evolve. World-action models (WAMs) predict the future scene together with the ego actions, so that the future itself supervises planning. A central choice is the space in which the future is predicted, since it determines what the model learns to anticipate and, in turn, what the plan can rely on. Many recent WAMs predict in the latent space of a video generator, learned to reconstruct pixels. Vision Foundation Model (VFM) features provide a more semantic representation, but are likewise learned without planning in mind. We therefore propose LaDrive, which learns a compact prediction space on top of frozen, general-purpose VFM features, shaped jointly by forecasting and planning. A tokenizer and a single transformer are trained end-to-end to predict future scene latents and ego actions, while a reconstruction loss preserves information from the VFM features. LaDrive learns from driving demonstrations alone, using a single front camera. Experiments show that the learned latent space is key to strong planning, outperforming raw VFM features and representations learned for reconstruction or forecasting alone. Despite its simplicity, LaDrive achieves strong performance on NAVSIM, generalizes zero-shot to HUGSIM, and drives well in closed loop on Odyssey and AlpaSim, often outperforming substantially more complex models. We provide the implementation code and model weights at https://github.com/Sta8is/LaDrive.

**Key findings**

- **Finding**: LaDrive 冻结 DINOv2 / V-JEPA 2.1 主干，只训练 tokenizer 与单个 transformer，可训练参数约 0.4B，同时预测未来场景潜变量与自车动作。
- **Inference**: 由预测与规划联合塑形出的潜空间，比纯重构或纯预测学到的表征更适合作为规划目标空间。
- **Recommendation**: 做端到端驾驶世界动作模型时，先试冻结 VFM 加轻量潜空间，而不是从头适配视觉主干。

**Key figures**

*Framework - Learning the prediction space enables strong driving. (a) Rather than adapting the visual backbone to driving, LaDrive keeps it frozen and jointly learns a compact latent prediction space sh*

![LaDrive: End-to-End Driving Can Be Simpler Than You Think with World-Action Models - framework](res/2612.25437_framework.png)

*Result - LaDrive keeps the VFM frozen and learns the prediction space. A frozen VFM (DINOv2 or V-JEPA 2.1) extracts features from the front-camera frames, and the tokenizer encoder Eϕ compresses them*

![LaDrive: End-to-End Driving Can Be Simpler Than You Think with World-Action Models - result](res/2612.25437_result.png)

**Why this ranks #1**: 在冻结的通用视觉基础模型特征（DINOv2 / V-JEPA 2.1）之上联合学习紧凑预测潜空间与规划，仅约 0.4B 可训练参数、单次前向即可规划；NAVSIM 表现强，零样本迁移到 HUGSIM，并在 Odyssey 与 AlpaSim 闭环驾驶中常胜过更复杂模型。

---

### 2. Language-Reasoning JEPA: A Latent World Model for Planning over Language

**arXiv**: [2612.35332](https://arxiv.org/abs/2612.35332) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, jepa, latent-world-model, language-reasoning, td-learning, planning, Humboldt-Universität zu Berlin | **Categories**: cs.AI, cs.LG | **Pages**: 29

**Authors**: Filipe Laitenberger; Patrick Haller; Alan Akbik

**Affiliation**: Humboldt-Universität zu Berlin

**Abstract**

> Language models solve reasoning problems by generating one step after another, each according to its likelihood, without an explicit prediction of what a step would lead to before it is taken. In visual planning, such predictions are provided by action-conditioned joint-embedding predictive architectures (JEPAs), which predict the latent representation of the state that follows an action, so that a planner can search for actions with an outcome close to the goal. We transfer this approach to language, where a single sentence reveals only part of the problem state and where many different sentences can describe the same state. We introduce Language-Reasoning JEPA (LR-JEPA), which treats each derivation step as an action and is trained from scratch to predict the embedding of the sentence that results from it. Its energy head is trained jointly by temporal-difference learning and estimates how many steps remain until the problem is solved. At test time, a planner imagines the outcomes of candidate step sequences in latent space and executes the first step of the sequence for which the imagined states receive the lowest energy. We evaluate the method on chains of deductions and on arithmetic over dependency graphs, both presented as text. LR-JEPA solves all deduction problems with few unnecessary steps, including problems longer than those seen during training, whereas language models trained on the same solutions are optimal at the trained lengths and rarely solve the longer problems within the same step budget. The latent space is informative for planning even without this head, since a planner that only minimizes the distance to the embedding of the solved problem solves more arithmetic problems than a random policy and an untrained network. These results are a first step toward world models with which the consequences of a reasoning step can be evaluated before the step is taken.

**Key findings**

- **Finding**: LR-JEPA 把每个推导步当作动作，训练预测下一句嵌入，并用时序差分学习的能量头估计剩余步数，测试时在潜空间搜索能量最低的步骤序列。
- **Inference**: 显式在潜空间预测一步后果，比按 token 似然逐步生成的 LM 更能外推到训练时未见的更长演绎链。
- **Recommendation**: 研究语言推理规划时，可先复现「句嵌入 + 预测器 + 能量头」的轻量潜空间规划器，再考虑与语言模型结合。

**Key figures**

*Framework - Accuracy of LR-JEPA, which plans with an energy head trained by temporal-difference learning, and of language models on chains of deductions. (a) Problems solved within 1.25 times the shorte*

![Language-Reasoning JEPA: A Latent World Model for Planning over Language - framework](res/2612.35332_framework.png)

*Result - Overview of LR-JEPA. (a) During training, the encoder embeds each sentence and each candidate step, and the predictor estimates the embedding of the next sentence from them. SIGReg prevents*

![Language-Reasoning JEPA: A Latent World Model for Planning over Language - result](res/2612.35332_result.png)

**Why this ranks #2**: 把每个推导步视为动作，从零训练预测下一步句子嵌入的 JEPA，能量头用时序差分学习估计距解决的剩余步数；在演绎链上解决全部问题，并能处理长于训练分布的链，而同等步数预算下语言模型在超长链上难以解出。

---

### 3. EgoUniVerse: Unified Egocentric World Modeling via Video-Like Embodied Representations

**arXiv**: [2612.37754](https://arxiv.org/abs/2612.37754) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, egocentric, world-model, video-generation, flow-matching, body-motion, Seoul National University | **Categories**: cs.CV | **Pages**: 30

**Authors**: Kyungwon Cho; Byungjun Kim; Shengze Wang; Taeksoo Kim; Hyunsoo Cha; Alex Trevithick; Shalini De Mello; Hanbyul Joo

**Affiliation**: Seoul National University; NVIDIA

**Abstract**

> In an egocentric video, the wearer's motion shapes both the camera trajectory and the visual observations, inherently coupling video, camera, and full-body motion. We present EgoUniVerse, a unified egocentric world model that jointly models video, metric head-camera trajectory, and gravity-aligned full-body motion. A single model handles three tasks: it generates all three signals from only a first frame and a text prompt, recovers camera and body motion from a video alone, and synthesizes video that follows a given camera and body motion. Our key idea is to represent camera and body pose as video-like 2D maps. We introduce a canonical body map that stores the full body, including the parts outside the view, and process the maps with an embodied tower coupled to a pretrained video transformer to leverage its strong priors. We further apply flow matching on the manifold of camera and body poses, tightly coupling the three signals through these maps. On NymeriaPlus and Ego-Exo4D, EgoUniVerse outperforms specialized estimators and video generators in reconstruction and simulation and generates consistent video, camera, and body motion.

**Key findings**

- **Finding**: EgoUniVerse 用同一个模型完成三件事：从首帧加文本生成视频/相机/身体运动、从视频恢复相机与身体运动、按给定运动合成视频。
- **Inference**: 把相机与身体位姿编码成类视频 2D 图并复用预训练视频 transformer 先验，比对每种信号单独建模更统一。
- **Recommendation**: 做第一人称世界模型时，可借鉴 canonical body map 加位姿流形流匹配的表示，把相机与身体运动纳入同一生成接口。

**Key figures**

*Framework - EgoUniVerse jointly generates the egocentric video, head-camera trajectory, and full-body motion from only a first frame and a text prompt, with a different future for each prompt (top). The*

![EgoUniVerse: Unified Egocentric World Modeling via Video-Like Embodied Representations - framework](res/2612.37754_framework.png)

*Result - Overview. EgoUniVerse represents the camera as a raymap XC and the body as an egocentric rendering XR and a canonical body map XB (left). An embodied tower coupled to the video tower process*

![EgoUniVerse: Unified Egocentric World Modeling via Video-Like Embodied Representations - result](res/2612.37754_result.png)

**Why this ranks #3**: 单一模型联合建模第一人称视频、公制头戴相机轨迹与重力对齐全身运动，把相机与身体位姿表示为类视频 2D 图，并用流匹配在位姿流形上耦合三路信号；在 NymeriaPlus 与 Ego-Exo4D 上超过专用估计器与视频生成器。

---

### 4. HWM-0 Technical Report: Scaling Robot Learning through Unified World Modeling

**arXiv**: [2612.24933](https://arxiv.org/abs/2612.24933) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-model, robot-learning, egocentric-video, scaling, action-prediction, Horizon Robotics World Model Team | **Categories**: cs.RO | **Pages**: 51

**Authors**: Xinjiang Wang; Xia Chen; Zhihao Sun; Taojun Ding; Wenhao Hu; Tingyang Xiao; Wei Feng; Yuhan Guo; Haoyi Jiang; Yu Zhong; Wenkang Hu; Jiawei Li

**Affiliation**: Horizon Robotics World Model Team

**Abstract**

> Building generalist robots requires learning from diverse world experience beyond robot demonstrations. We introduce HWM-0 (Horizon World Model), a unified world model that integrates embodied understanding, world prediction, and action prediction. By jointly modeling task semantics, visual dynamics, and shared task-space actions, HWM-0 learns from over 100,000 hours of human, robot, and simulated experience. A single checkpoint achieves competitive performance across five robot benchmarks without benchmark-specific post-training. Scaling egocentric experience improves action prediction and closed-loop robot execution. HWM-0 achieves leading performance across multiple robot benchmarks and demonstrates strong instruction following in understanding, prediction, and execution. Real-world experiments further demonstrate generalist manipulation, dexterous adaptation, and agent-guided execution. These results support unified world modeling as a scalable foundation for robot learning.

**Key findings**

- **Finding**: HWM-0 从超过 100,000 小时的异构经验训练，单一 checkpoint 在五个机器人基准上无需 benchmark 特定后训练即取得有竞争力的结果。
- **Inference**: 增加第一人称人类经验能同时提升动作预测与闭环执行，说明统一世界建模是可扩展的机器人学习底座。
- **Recommendation**: 若在大规模异构数据上预训练机器人策略，可把理解、世界预测、动作预测放在同一多分支模型中联合训练。

**Key figures**

*Framework - HWM-0 overview. HWM-0 learns from diverse world experience at scale by integrating embod- ied understanding, world prediction, and action prediction within a unified world model. HWM-0 achie*

![HWM-0 Technical Report: Scaling Robot Learning through Unified World Modeling - framework](res/2612.24933_framework.png)

*Result - HWM-0 architecture. HWM-0 integrates embodied understanding, world prediction, and action prediction within a unified multi-branch architecture. Task-grounded semantic representations condit*

![HWM-0 Technical Report: Scaling Robot Learning through Unified World Modeling - result](res/2612.24933_result.png)

**Why this ranks #4**: 统一具身理解、世界预测与动作预测的世界模型，从超过 100,000 小时人类、机器人与仿真经验中联合学习任务语义、视觉动力学与共享任务空间动作；单个 checkpoint 无需逐基准后训练即可在五个机器人基准上具备竞争力。

---

### 5. LARO: Look-Ahead and Roll-Out with a Dual-Mode World-Action Model for Visual Navigation

**arXiv**: [2612.26008](https://arxiv.org/abs/2612.26008) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-action-model, visual-navigation, latent-space, diffusion-policy, real-time, Zhejiang University | **Categories**: cs.RO | **Pages**: 8

**Authors**: Zonghui Hua; Hao Su; Yuehao Huang; Jingke Wang; Xiaoman Wang; Yong Liu; Jiajun Lv

**Affiliation**: Zhejiang University

**Abstract**

> Image-goal visual navigation requires balancing fast reactive control with forward planning: end-to-end policies lack action verification, whereas generative world models incur high diffusion latency. We propose LARO (Look-Ahead and Roll-Out), a dual-mode world-action model that uses one latent world model to guide trajectory generation and evaluate candidates in real time. Look-Ahead predicts goal-conditioned future states and decodes a draft via inverse dynamics to guide diffusion sampling and fusion. Roll-Out masks the goal to predict all candidates' visual outcomes in one pass, then ranks them by similarity to the goal image. To avoid costly pixel reconstruction, we learn a compact latent space for navigation in two stages. Stage I combines spatiotemporal fusion, navigation supervision, and VGGT distillation to encode ego-motion and 3D geometry. Stage II freezes an encoder copy to provide stable future latent targets. LARO reaches 1.13/0.33 macro ATE/RPE across four real-world navigation datasets, 41.5% simulation and 86.7% zero-shot quadruped success rates with substantially fewer collisions, and 10 Hz onboard deployment.

**Key findings**

- **Finding**: LARO 在四个真实世界导航数据集上达到 1.13/0.33 的 macro ATE/RPE，仿真成功率 41.5%、零样本四足机器人成功率 86.7%，并实现 10 Hz 机载部署。
- **Inference**: 一个共享潜世界模型经不同条件掩码即可同时承担轨迹生成引导与候选评估，无需像素级重建即可兼顾实时性与前瞻。
- **Recommendation**: 做图像目标视觉导航时，可复现其两阶段潜空间学习（VGGT 蒸馏加冻结编码器提供稳定目标）来替代扩散世界模型。

**Key figures**

*Framework - Overview of LARO. A shared latent world model guides trajectory generation and evaluation. In Look-Ahead mode, a goal-conditioned draft guides diffusion sampling and is fused with each sampled*

![LARO: Look-Ahead and Roll-Out with a Dual-Mode World-Action Model for Visual Navigation - framework](res/2612.26008_framework.png)

*Result - Overview of the LARO Architecture and Two-Stage Pipeline. Stage I trains the spatiotemporal encoder and diffusion policy on top of a frozen visual backbone with action diffusion, temporal-dist*

![LARO: Look-Ahead and Roll-Out with a Dual-Mode World-Action Model for Visual Navigation - result](res/2612.26008_result.png)

**Why this ranks #5**: 用同一个轻量潜世界模型通过互补条件掩码实现 Look-Ahead 与 Roll-Out 双模式，分别引导扩散轨迹生成与并行候选评估；四个真实导航数据集 macro ATE/RPE 为 1.13/0.33，仿真成功率 41.5%、零样本四足 86.7%、10 Hz 机载部署。

---

### 6. LeShell: Planning on the Gaussian Shell of LeWorldModel

**arXiv**: [2612.27309](https://arxiv.org/abs/2612.27309) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, latent-planning, jepa, beam-search, gaussian-shell, offline-planning, School of Computer Science | **Categories**: cs.AI, cs.LG | **Pages**: 14

**Authors**: Kai Lv; Heng Fan; Xingping Dong

**Affiliation**: School of Computer Science, Wuhan University; Department of Computer Science and Engineering, University of North Texas

**Abstract**

> LeWorldModel (LeWM) uses SIGReg to regularize visual embeddings toward a standard isotropic Gaussian, stabilizing latent dynamics. In high dimensions, embeddings concentrate on a thin Gaussian shell of radius $\sqrt{d_z}$. Distant states are nearly orthogonal, so ambient $\ell_2$ distances plateau near $\sqrt{2d_z}$ and static angular distances saturate. We find that temporal progress remains recoverable from frozen embeddings even on this plateau. Building on this finding, we introduce LeShell, an offline latent planner for frozen single-step LeWM that requires no world-model retraining, rewards, or online interaction. LeShell leverages the goal-directed information retained in frozen embeddings to learn both action proposals and progress estimates from the same offline trajectories. Action-Proposal Beam Search uses a goal-conditioned Gaussian mixture $π_θ$ to expand candidate trajectories in groups under a fixed budget. Progress-Aware Guidance uses a remaining-step estimator $V_φ$ for far-field pruning and ambient $\ell_2$ distance for terminal alignment. Across all four LeWM benchmarks, LeShell improves mean closed-loop success over LeWM + CEM by 14.6-38.3 percentage points and achieves a $49.3\times$ planning speedup (7.0 ms). As goal offsets increase, LeShell maintains high success rates and widens its lead over recent learned planners.

**Key findings**

- **Finding**: LeShell 作为冻结单步 LeWM 的离线潜规划器，在四个基准上平均闭环成功率提升 14.6-38.3 个百分点，并实现 49.3 倍规划加速（7.0 ms）。
- **Inference**: 即使注入 SIGReg 后潜变量落在半径约 sqrt(dz) 的薄球壳上、环境 l2 距离近饱和，时间进度信息仍可从冻结嵌入中读出。
- **Recommendation**: 使用冻结 LeWM 做规划时，可用目标条件高斯混合做分组 beam 扩展，并结合剩余步数估计器做远场剪枝。

**Key figures**

*Framework - Gaussian-shell geometry of frozen LeWorldModel latents across all four benchmarks (dz = 192). (a) Empirical embedding*

![LeShell: Planning on the Gaussian Shell of LeWorldModel - framework](res/2612.27309_framework.png)

*Result - Closed-loop success and latency for selected world-*

![LeShell: Planning on the Gaussian Shell of LeWorldModel - result](res/2612.27309_result.png)

**Why this ranks #6**: 在冻结单步 LeWorldModel 上做离线潜空间规划，无需重训世界模型、奖励或在线交互；四个 LeWM 基准上平均闭环成功率比 LeWM 加 CEM 提升 14.6-38.3 个百分点，规划加速 49.3 倍（7.0 ms）。

---

### 7. Can Action-Free Vision Mislead World-Action Models?

**arXiv**: [2612.30659](https://arxiv.org/abs/2612.30659) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-action-model, action-free-video, robustness, evaluation, failure-mode, Hong Kong Polytechnic University | **Categories**: cs.CV | **Pages**: 11

**Authors**: Zihang Lyu; Rui Zhang; Feng Ye; Zhuoyuan Li; Rui Zhao; Hanwei Zhu; Wenrui Li; Kin-Man Lam; Cong Zhang

**Affiliation**: The Hong Kong Polytechnic University; Harbin Institute of Technology; Peking University; Nanyang Technological University; Jiangxi University of Finance and Economics

**Abstract**

> World-action models (WAMs) are trained to predict future observations alongside actions and can therefore leverage action-free videos to improve policy learning. Such videos may contain visual conditions absent from action-labelled demonstrations. In this work, we study whether future supervision alone can mislead a WAM. When fine-tuning a WAM in simulation, we add a visual marker to selected training examples, remove their action labels, and replace their future targets with a static scene, leaving all other action labels unchanged. Training on static rather than true future targets reduces success under the marker from 95.5% to 0.2%, while preserving clean-task success. Through this training, the failing model learns to associate the marker with a static future. To test whether this association necessarily leads to policy failure, we vary action-label placement. At a fixed label budget, labels on marked examples suppress the failure, whereas the same number of labels placed on unmarked examples does not. Yet the suppressed models still predict near-static futures under the marker. The failure and its suppression also recur across WAM architectures and in real-robot experiments. These findings show that future supervision alone can silently mislead WAM policies and that action-label placement determines whether the learned association is expressed in behaviour. Future prediction and policy reliability are therefore distinct dimensions of WAM evaluation. Code will be made publicly available.

**Key findings**

- **Finding**: 把带标记样本的未来目标换成静态场景后，WAM 在标记下的成功率从 95.5% 降至 0.2%，同时干净任务成功率保持；该失败与抑制在多架构与真机实验中均复现。
- **Inference**: 同样的动作标签预算放在带标记样本上能抑制行为失败，但模型仍预测近乎静态的未来，说明学到的关联与行为表达可以分离。
- **Recommendation**: 评估 WAM 时应把未来预测准确性与策略可靠性分开检验，并谨慎使用含未知视觉条件的动作无关视频。

**Key figures**

*Framework - Similar predicted futures, different behaviour. Fast- WAM [41] is fine-tuned with static future targets on marked exam- ples, whose action loss is disabled (left) or enabled (right). Under t*

![Can Action-Free Vision Mislead World-Action Models? - framework](res/2612.30659_framework.png)

*Result - Independent control of future targets and action supervision in WAMs. Conditioned windows receive true or static future targets, while their recorded actions remain unchanged. The mask µw co*

![Can Action-Free Vision Mislead World-Action Models? - result](res/2612.30659_result.png)

**Why this ranks #7**: 提出 future-supervision poisoning 干预来检验动作无关视频是否会误导 WAM：给选定样本加视觉标记、移除动作标签并把未来目标替换为静态场景，标记下成功率从 95.5% 降到 0.2%，而干净任务几乎不受影响。

---

### 8. ORBIT: On-Manifold Bayesian Rollout Inference and Planning for World Models

**arXiv**: [2612.32033](https://arxiv.org/abs/2612.32033) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-model, test-time-calibration, bayesian-inference, planning, physics-parameters, Intuit | **Categories**: cs.LG | **Pages**: 24

**Authors**: Swapnil Parekh

**Affiliation**: Intuit

**Abstract**

> Physical world models that adapt instantaneously when hidden physical parameters shift at deployment are essential for reliable simulation, model-based control, and future imagined reinforcement learning. Yet under unfamiliar friction, mass, joint damping, or restitution, standard test-time calibration breaks down: averaging physics embeddings and running test-time gradients both degrade accuracy and fail under mismatched clips. Across four 2D/3D domains and three world-model architectures, mechanistic diagnostics and manifold-projection tests uncover the practical consequences of two established squared-error bias-variance principles in frozen world models. First (Law 1), physics encoders concentrate representations along a curved, low-dimensional structure where curvature and mismatch distort latent averaging in some regimes, whereas behavior-space aggregation stays on valid clips and captures variance reduction ($-\mathrm{Var}_w$) and reliability weighting. Second (Law 2), averaging trajectories before scoring quadratic goal costs drops the variance penalty $\mathrm{Var}_w$, letting planners exploit disagreement instead of hedging against it. Guided by both principles, we introduce ORBIT (On-Manifold Bayesian Rollout Inference and Planning), a training-free, zero-backpropagation framework using scale-bounded, median-floored cross-clip consistency with generalized Gibbs weighting and two iterative reliability reweighting steps. Operating purely in trajectory space, ORBIT applies natively to token-conditioned, prefix-conditioned, and JEPA world models, outperforming representation averaging, aggregate tuned TTO, and compute-matched baselines across clean, contaminated, and OOD regimes while achieving competitive closed-loop control with a privileged oracle without simulator parameters.

**Key findings**

- **Finding**: ORBIT 完全在轨迹空间操作，使用尺度有界、中位数下界的跨片段一致性加广义 Gibbs 加权与两步迭代可靠性重加权，适用于 token 条件、前缀条件与 JEPA 等多类世界模型。
- **Inference**: 对嵌入做线性平均或测试时梯度会因表示落在弯曲低维流形而偏离流形，按整条轨迹聚合与评分才能保留方差缩减收益。
- **Recommendation**: 遇到摩擦、质量、关节阻尼等物理参数失配时，可优先使用免训练的轨迹级贝叶斯加权，而非表征平均或测试时梯度。

**Key figures**

*Framework - Overview of ORBIT. (a) Physics encoders concentrate dynamics along a curved, low- dimensional structure Mz; linear chords and gradient steps drift off-manifold under mismatch. (b) ORBIT stay*

![ORBIT: On-Manifold Bayesian Rollout Inference and Planning for World Models - framework](res/2612.32033_framework.png)

*Result - Mechanistic diagnostics of test-time physics calibration. (a) Push-T zphy forms a curved structure Mz with architecture-invariant PR across Token-Cond. and JEPA-AdaLN (inset). (b) Same-physi*

![ORBIT: On-Manifold Bayesian Rollout Inference and Planning for World Models - result](res/2612.32033_result.png)

**Why this ranks #8**: 针对部署时隐藏物理参数漂移下的世界模型测试时校准，提出无需训练、无反向传播的 ORBIT，在四个 2D/3D 域、三类世界模型架构上，用广义 Gibbs 加权与两步迭代可靠性重加权在轨迹空间做推断与规划。

---

### 9. WorldState: Scalable Implicit Memory for Interactive Video World Models

**arXiv**: [2612.34122](https://arxiv.org/abs/2612.34122) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, video-world-model, implicit-memory, long-horizon, interactive-generation, attention, Beihang University | **Categories**: cs.CV | **Pages**: 23

**Authors**: Wenbo Nie; Xuanyang Zhang; Lehan He; Wei Cheng; Xianfang Zeng; Gang Yu; Lv Sheng

**Affiliation**: Beihang University; Stepfun

**Abstract**

> Interactive video world models generate videos conditioned on user inputs and camera movements. Long-horizon interaction requires these models to preserve previously generated environments and recover historically consistent content during spatial revisits. Explicit memories either require growing storage and retrieval or rely on potentially inaccurate geometric estimates. Recurrent linear memory offers a compact alternative but suffers from imbalanced frame-wise updates and fixed capacity: spatial normalization weakens erasure relative to writing, while a single state cannot scale with video length, forcing a growing amount of historical information to compete for limited memory capacity. To address these limitations, we propose \textbf{WorldState}, a scalable implicit memory model built upon a hybrid attention backbone. WorldState decouples memory erasing and writing for fine-grained memory editing and uniformly organizes history into a logarithmically growing set of temporally isolated states. Completed historical states remain subject to channel-wise decay but are excluded from subsequent erasure and writing, preserving separately addressable historical components. Context-aware memory routing further retrieves relevant historical states according to the current generation context. Extensive experiments demonstrate that WorldState substantially improves long-term memory retention and spatial revisit consistency while maintaining scalable long-horizon generation efficiency, enabling high-fidelity and spatially coherent video generation over extended interaction horizons.

**Key findings**

- **Finding**: WorldState 把历史均匀划分为对数增长的时间隔离状态，已完成状态只保留通道衰减、不再参与擦写；在 961 帧 16 FPS 设定下复访 PSNR 由 14.27/14.33 升至 16.76/16.25，LPIPS 更低。
- **Inference**: 限制长期记忆的不是单纯存储量，而是帧级更新不平衡与固定容量，解耦擦写并隔离历史状态才能支持空间复访一致性。
- **Recommendation**: 做长时程交互视频生成时，可用对数增长的历史状态加路由替代固定大小循环记忆或显式几何缓存。

**Key figures**

*Result - Overview of WorldState architecture. (a) Scalable memory organization and routing: History is uniformly partitioned into logarithmically growing temporal states, with context-aware routing f*

![WorldState: Scalable Implicit Memory for Interactive Video World Models - result](res/2612.34122_result.png)

**Why this ranks #9**: 面向交互式视频世界模型的可扩展隐式记忆：解耦记忆擦写、按对数增长的时间隔离状态组织历史并用上下文感知路由检索；对比 SANA-WM，把简单/困难轨迹的复访 PSNR 从 14.27/14.33 提升到 16.76/16.25，并降低 LPIPS。

---

### 10. KinePart: Self-Discovered Kinematic Part States for 4D Controllable Video World Models

**arXiv**: [2612.34143](https://arxiv.org/abs/2612.34143) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, video-world-model, 4d-control, part-level, kinematic-part-state, diffusion, Fudan University | **Categories**: cs.CV | **Pages**: 37

**Authors**: Quanhui Tang; Daiguo Zhou; Peng Zhang; Fei Wang; Jian Luan; Siyu Zhu

**Affiliation**: Fudan University; MiLM Plus, Xiaomi Inc.

**Abstract**

> Video world models require precise, disentangled 3D control over both camera ego-motion and dynamic foreground objects. However, existing 3D-aware frameworks typically represent each object as a single monolithic proxy, leaving fine-grained articulated motion to the generative prior, while point-based and parametric alternatives either lack compact part-level handles or remain restricted to specific categories. We introduce KinePart, a video world model for part-level 4D control that jointly directs camera trajectories and articulated part dynamics from a reference image. At the core of our approach is the Kinematic Part State (KPS), a compact representation pairing a static background point cloud with oriented part ellipsoids governed by continuous-time SE(3) trajectories in a shared world frame. Given monocular videos, we discover category-agnostic, piecewise-rigid parts by partitioning 3D point tracks via motion-rigidity spectral clustering, and parameterize each part trajectory with a dual polynomial-Fourier basis to suppress tracking jitter and interpolate occlusions. Using canonical principal-axis color coding to resolve axial rotational ambiguities, we then project the KPS into pixel-aligned RGB, depth, and mask control maps, conditioning a frozen video diffusion backbone via a lightweight adapter. This explicit formulation naturally supports training-free part-level edits, including motion freezing, amplification, and temporal retiming. For scalable training and benchmarking, we build an automated monocular annotation pipeline and curate KineParts-106K, a dataset of 106.5K real-world video clips annotated with captions and 4D part trajectories. Extensive experiments show that KinePart achieves an FVD of 28.8 and reduces endpoint tracking error by 65.4% and 67.2% relative to 4Director and VerseCrafter, respectively, while preserving object identity and camera fidelity.

**Key findings**

- **Finding**: KinePart 通过运动刚性谱聚类从单目视频发现类别无关的分段刚体部件，用双多项式-傅里叶基参数化部件轨迹，并构建 106.5K 片段的 KineParts-106K 数据集。
- **Inference**: 显式的部件级 3D 控制表示比单体代理或点轨迹更自然支持冻结、放大与时间重定向等免训练编辑。
- **Recommendation**: 若需要相机轨迹与关节化物体同时可控的视频生成，可采用 KPS 这类紧凑几何控制并配轻量 adapter 接入冻结视频扩散模型。

**Key figures**

*Framework - Part-level 4D control. Left: inputs; right: source frames (top), KPS controls (middle), and generated frames (bottom). Given an input image and a camera trajectory, KinePart animates every ob*

![KinePart: Self-Discovered Kinematic Part States for 4D Controllable Video World Models - framework](res/2612.34143_framework.png)

*Result - Control representations. 3D bbox, object Gaussian, and rigid mesh move each object as a whole; unit spheres lack extent and orientation; point tracks require per-point editing; and SMPL-X cov*

![KinePart: Self-Discovered Kinematic Part States for 4D Controllable Video World Models - result](res/2612.34143_result.png)

**Why this ranks #10**: 用运动学部件状态（KPS：静态背景点云加 SE(3) 轨迹驱动的部件椭球）实现部件级 4D 可控视频世界模型，并构建含 106.5K 真实视频片段的 KineParts-106K 数据集；FVD 28.8，端点跟踪误差比 4Director / VerseCrafter 分别降低 65.4% / 67.2%。

---

### 11. Moonwalk: Recursive Backward Suffix Grafting in a Frozen Visual World Model

**arXiv**: [2612.34362](https://arxiv.org/abs/2612.34362) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-model, mpc-planning, bidirectional-search, frozen-model, tree-search, [unverified] | **Categories**: cs.AI, cs.LG, cs.RO | **Pages**: 29

**Authors**: Zeev Hananis; Guy Nachshon; Gil Zorenstein

**Affiliation**: [unverified]

**Abstract**

> With a limited budget of model calls per MPC round, forward search in visual world models can miss goal-reaching actions as the planning horizon grows. Searching backward from the goal suggests how to finish, but errors accumulate over backward steps. We show that an imperfect backward predictor (20.12M parameters in a 26.52M-parameter auxiliary stack) improves planning under a fixed call budget. Moonwalk grows a backward tree from the goal to propose short action suffixes and uses latent proximity to shortlist attachment points in an independent forward tree. Within a verification budget, the frozen forward model replays the closest complete candidate joins, competing against the best forward-only branch. Across frozen DINO-WM benchmarks (PushT, PointMaze, Wall), Moonwalk achieves higher observed success than Forward RRT, KPIECE, and iCEM in 83 of 90 matched comparisons (64 surviving within-family Holm-Bonferroni correction, one significant loss; conditioned on one auxiliary training run per environment). On the independently generated Fresh120 PushT cohort, Moonwalk solves 69.4% and 70.3% of trials at 256 calls/round under state and goal-conditioned priors, matching the 69.2% and 69.7% of the strongest forward baselines at 1,250 calls (54.7%-69.7% across all six forward arms). On PushT 200, goal-conditioned KPIECE leads at 256 calls (34.5% vs. 28.2%) before plateauing near 43.5%, while goal-conditioned Moonwalk reaches 57.0% at 1,250 calls. On PushT, open-loop backward validity declines with depth, yet conditional on Moonwalk's shortlisted suffixes, random same-depth or goal-only host selection reduces success by 6.7 and 13.7 pp (shuffling within the shortlist changes success by 0.8 pp). In a separate default-cost ablation, forward replay with a fallback improves success by 7.3 pp over choosing the closest latent pair.

**Key findings**

- **Finding**: Moonwalk 训练 20.12M 参数的离线辅助反向预测器（辅助栈共 26.52M），在冻结 DINO-WM 基准 PushT/PointMaze/Wall 的 90 组匹配对比中 83 组观测成功率高于 Forward RRT、KPIECE 与 iCEM。
- **Inference**: 即使反向预测器并不精确，它提议的后缀经冻结前向模型回放验证后，仍能在有限模型调用预算下补足前向搜索漏掉的目标动作。
- **Recommendation**: 在固定模型调用预算下做视觉世界模型规划时，可用「反向提议 + 前向回放验证」的非对称分工，并注意候选后缀匹配质量的影响。

**Key figures**

*Framework - Overview of Moonwalk (illustrated with the 4-round PushT setup). Left: frozen DINO-WM encoder and forward ViT alongside offline auxiliary networks (26.52M trainable parameters in total; 20.1*

![Moonwalk: Recursive Backward Suffix Grafting in a Frozen Visual World Model - framework](res/2612.34362_framework.png)

**Why this ranks #11**: 在冻结 DINO-WM 的 MPC 中，用 20.12M 参数的辅助反向预测器（辅助栈共 26.52M）从目标反向长树提议动作后缀，在独立前向树中按潜近似度匹配并回放验证；90 组匹配对比中 83 组成功率高于 Forward RRT / KPIECE / iCEM。

---

### 12. W$^4$Mem: Relevance, Reliability, and Timing for Long-Horizon Video World Memory

**arXiv**: [2612.35621](https://arxiv.org/abs/2612.35621) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, video-world-model, long-horizon, memory-retrieval, denoising-routing, scene-consistency, Mohamed bin Zayed University of | **Categories**: cs.AI, cs.CV | **Pages**: 30

**Authors**: Bonan Ding; Abdelrahman M. Shaker; Mubarak Shah; Salman Khan; Fahad Shahbaz Khan

**Affiliation**: Mohamed bin Zayed University of Artificial Intelligence; University of Central Florida; Linköping University

**Abstract**

> Video world models can generate realistic short sequences. However, they often lose scene identity as observations leave the local context and generation errors accumulate. We argue that effective long-horizon memory is not only a storage problem, since its utility depends on which observations are retrieved, how reliable the memory is, and when it is read during denoising. We introduce W$^4$Mem, a memory framework that collectively addresses these three factors through Role-factorized Retrieval, Diffused Memory Conditioning, and Denoising-Stage Routing. W$^4$Mem retrieves stable anchors, target-view revisits, and complementary views, and combines them with role and target-relative geometry. During training, our Diffused Memory Conditioning trains the model to use memories with query-dependent fidelity without expensive autoregressive rollouts. Denoising-Stage Routing allocates memory roles across denoising stages, reducing unnecessary computation. With the same backbone and memory budget as the baseline, our W$^4$Mem reduces MSE by 36.1%, LPIPS by 35.6%, and FID by 82.0%, while improving PSNR by 3.68 dB over Minecraft 500-frame rollouts. It also reduces inference time by 23.5% and peak memory of the GPU by 36.9%. On 300-frame forward-and-return RealEstate10K trajectories, W$^4$Mem also improves long-horizon scene consistency. Our results show that long-horizon world modeling benefits from jointly controlling memory relevance, reliability, and timing.

**Key findings**

- **Finding**: 在相同主干与记忆预算下，W4Mem 于 Minecraft 500 帧 rollout 将 MSE 降低 36.1%、LPIPS 降低 35.6%、FID 降低 82.0%，PSNR 提升 3.68 dB，推理时间减少 23.5%、GPU 峰值内存减少 36.9%。
- **Inference**: 长时程记忆的关键不在存储量，而在于检索哪些历史帧、如何容忍不完美记忆、以及在去噪的哪个阶段读入。
- **Recommendation**: 为视频世界模型加记忆模块时，可分别设计锚点/互补视角/复访的角色化检索，并让模型在训练中学会使用带噪声的生成记忆。

**Key figures**

*Framework - W4Mem preserves scene identity over long rollouts and revisiting. In Minecraft (top), Oasis [6] and WorldMem [23] tend to accumulate artifacts or lose the structure of previously seen scenes*

![W$^4$Mem: Relevance, Reliability, and Timing for Long-Horizon Video World Memory - framework](res/2612.35621_framework.png)

*Result - Overview of W4Mem. W4Mem organizes memory use around relevance, reliability, and timing. Role-factorized retrieval first retrieves anchors, complementary views, and revisits from the causal*

![W$^4$Mem: Relevance, Reliability, and Timing for Long-Horizon Video World Memory - result](res/2612.35621_result.png)

**Why this ranks #12**: 把长时程视频世界模型的记忆问题分解为相关性、可靠性与读取时机，用角色分解检索、扩散记忆条件与去噪阶段路由；在 Minecraft 500 帧 rollout 上 MSE 降 36.1%、FID 降 82.0%、PSNR 升 3.68 dB，推理时间降 23.5%。

---

### 13. State-Readout Decoupling for Latent World Models

**arXiv**: [2612.36436](https://arxiv.org/abs/2612.36436) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, latent-world-model, rollout, recurrent-state, efficiency, goal-reaching, University of Hong Kong | **Categories**: cs.AI | **Pages**: 9

**Authors**: Xianxin Lai; Ziyi Ding; Weiyu Chen; Xiao-Ping Zhang; Jiayu Chen

**Affiliation**: The University of Hong Kong; Tsinghua Shenzhen International Graduate School, Tsinghua University; INFIFORCE Intelligent Technology

**Abstract**

> Reconstruction-free latent world models commonly construct multi-step trajectories by recursively feeding each predicted latent into a one-step transition model. Because the same latent serves as both a predictor readout and the input to the next transition, prediction errors are directly returned to later dynamics. We propose State-Readout Decoupling (SRD), which reformulates rollout around a planning-horizon sequence of recurrent hidden states and reads out future latents from this sequence without reusing them as inputs to subsequent transitions. SRD therefore changes the native prediction object from a recursively constructed chain of latent predictions to a horizon-level hidden state trajectory. We realize this formulation with a matched hidden state rollout predictor: a GRU advances the hidden state sequence over the full action horizon, while a shared readout maps every hidden state to a planner-facing latent prediction under horizon-aligned supervision. Across LeWM and PLDM on four visual goal-reaching tasks, SRD achieves higher mean success in seven of eight backbone-task settings while using 53-58% fewer predictor parameters and 44% less evaluation time on average. In the long-horizon stress test, SRD's success advantage over autoregressive rollout widens from 8 to 32 percentage points; at the longest horizon, it reduces open-loop error by 17.2% and evaluation time by 86.8%.

**Key findings**

- **Finding**: SRD 用 GRU 在完整动作时域上推进隐状态序列、共享 readout 输出每个隐状态对应的潜预测；八个骨干-任务设置中七个平均成功率高于自回归 rollout，参数少 53-58%、评估时间平均省 44%。
- **Inference**: 把循环隐状态与规划器读取的潜变量解耦，能阻断一步预测误差在递归 rollout 中逐层放大。
- **Recommendation**: 在长时程潜规划任务中可把自回归 rollout 替换为时域级隐状态展开加 horizon 对齐监督，并重点看开环误差与评估开销。

**Key figures**

*Framework - Comparison of the original autoregressive rollout and our SRD rollout. SRD replaces AR as the sole rollout module, while all other components of the goal-conditioned planning pipeline remain*

![State-Readout Decoupling for Latent World Models - framework](res/2612.36436_framework.png)

*Result - Long-horizon analysis on TwoRoom. (a) Goal-reaching success rate under different planning horizons. (b) Open-loop latent prediction error over raw environment steps. (c) Evaluation time unde*

![State-Readout Decoupling for Latent World Models - result](res/2612.36436_result.png)

**Why this ranks #13**: 把多步 rollout 改为在规划时域上展开循环隐状态、再由共享 readout 输出规划器用潜变量，避免预测误差回流到后续转移；在 LeWM / PLDM 四个任务八个设置中七个平均成功率更高，预测器参数少 53-58%，评估时间省 44%。

---

### 14. World Representation Policy: Predictive World Modeling for Scalable Robot Learning Beyond Visual Reconstruction

**arXiv**: [2612.36783](https://arxiv.org/abs/2612.36783) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-action-model, representation-learning, robot-learning, pretraining, egocentric-video, THU | **Categories**: cs.RO | **Pages**: 6

**Authors**: Nan Sun; Runze Suo; Yongkun Yang; Lishan Yang; Wenxuan Song; Qinlei Xie; Ryan Ruihan Gao; Yujia Zeng; Qiwei Li; Jiaxi Song; Kangchen Lv; Jun Guo

**Affiliation**: THU; SII; Fudan; U. of Adelaide; HKUST(GZ)

**Abstract**

> Scaling robot learning requires models that can extract transferable knowledge from diverse sources of interaction experience. Yet, existing predictive world models largely rely on reconstruction-oriented visual representations, potentially allocating modeling capacity to appearance details rather than dynamics relevant to control. We argue that the key to scalable robot learning lies not in reconstructing the visual future, but in learning what aspects of the future matter for action. To this end, we introduce World Representation Policy (WRP), a unified world-action model that learns future dynamics directly in semantic, spatiotemporal, and geometric representation spaces. By shifting future prediction from visual reconstruction to action-relevant representation learning, WRP enables scalable pretraining across heterogeneous interaction data. Notably, pretraining WRP exclusively on 10,000 hours of egocentric videos achieves downstream policy performance comparable to pretraining on 1,000 hours of real-world robot trajectories, while joint pretraining on both sources yields further improvements. Extensive evaluations demonstrate that WRP achieves competitive performance on LIBERO-Plus and RoboTwin 2.0, alongside superior generalization across diverse real-world manipulation tasks. The dataset, model weights, and code will be released.

**Key findings**

- **Finding**: WRP 在语义、时空与几何表征空间直接学习未来动力学，仅在 10,000 小时第一人称视频上预训练即可达到 1,000 小时真实机器人轨迹预训练相当的下游表现。
- **Inference**: 对可扩展机器人学习而言，预测对动作有意义的未来表征比重建像素外观更能把建模容量分配给控制相关动力学。
- **Recommendation**: 若缺乏机器人轨迹数据，可先用大规模第一人称视频与动作相关表征目标预训练世界动作模型，再与真实轨迹联合微调。

**Key figures**

*Framework - Future world-prediction paradigms for world-action models. We categorize world-prediction targets and representation inter- faces independently of the action output, which is common to these*

![World Representation Policy: Predictive World Modeling for Scalable Robot Learning Beyond Visual Reconstruction - framework](res/2612.36783_framework.png)

*Result - Overview of World Representation Policy. WRP jointly predicts future semantic, spatiotemporal, and 3D geometric features with a Wan-based world backbone and robot actions with a DiT action e*

![World Representation Policy: Predictive World Modeling for Scalable Robot Learning Beyond Visual Reconstruction - result](res/2612.36783_result.png)

**Why this ranks #14**: 将世界动作模型的未来预测目标从视觉重建改为语义、时空与 3D 几何等动作相关表征；仅用 10,000 小时第一人称视频预训练即达到 1,000 小时真实机器人轨迹预训练的下游策略水平，两者联合预训练进一步提升。

---

### 15. When World Models Stall: Execution-Conditioned Planning in Latent Space

**arXiv**: [2612.37206](https://arxiv.org/abs/2612.37206) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, latent-planning, world-model, stall-detection, execution-history, jepa, Tongji University | **Categories**: cs.AI, cs.LG, cs.RO | **Pages**: 27

**Authors**: Chen Lin; Hongwei Wang; Yiyang Tu; Jiacheng Zhou; Shuangkang Fang; Bin Li

**Affiliation**: Tongji University; Zhejiang University of Technology; Fudan University; Beihang University; Shenzhen Institutes of Advanced Technology

**Abstract**

> Latent world models can plan directly from image goals, yet their objective remains Markovian and memoryless: it measures only the predicted distance to the goal and keeps no record of what the controller has already tried. When model mismatch, non-convex latent geometry, or multi-branch scale asymmetries prevent a plan from making progress, replanning from nearly the same state minimizes the same cost and reproduces the failed actions, trapping the active controller in a closed-loop limit cycle we call a stall. We propose Execution-Conditioned Planning (ECP), a framework that turns an episode's own execution history into a corrective planning signal. ECP detects stalls by comparing recent latent movement with remaining goal distance. It remembers stalled states to discourage revisits without penalizing the goal, and temporarily increases the weight of unfinished proprioceptive goal components. Inspired by DART and ACT, we pair noisy, interaction-biased training data with sustained planning corrections at inference. ECP adds no learned parameters, acts entirely through the existing action optimizer, and applies to both frozen and online-adapted world models. On PushObj, success rises from 43.7% to 72.3% (+28.6 points) with a frozen ResNet world model, surpassing online-adapting AdaJEPA (69.4%). With AdaJEPA, success reaches 77.7%. On PushT, we achieve 63.7% mean success across six visual shifts, 7.4 points above the strongest baseline. ECP improves Maze navigation without regressions and reduces Rope Chamfer distance by 30.2% with DINO-WM.

**Key findings**

- **Finding**: ECP 通过比较近期潜空间移动与剩余目标距离检测停滞，并仅在现有动作优化器上施加修正、不新增任何可学习参数；PushObj 上冻结 ResNet 世界模型成功率从 43.7% 升至 72.3%。
- **Inference**: 潜世界模型的失败常源于无记忆的马尔可夫目标函数在模型失配或非凸潜几何下反复给出同一失败动作。
- **Recommendation**: 若视觉潜规划出现重复失败，可在推理时加入基于执行历史的停滞检测与目标重加权，并配合带噪声的交互偏置训练数据。

**Key figures**

*Framework - Execution-Conditioned Planning (ECP) at a glance. Center: a native planner replans from nearly the same state, minimizes the same cost, and repeats the same actions, so its goal distance d fl*

![When World Models Stall: Execution-Conditioned Planning in Latent Space - framework](res/2612.37206_framework.png)

*Result - Training data and ECP are complemen- tary. PushObj success (%) of a ResNet world model with weights fixed (Frozen) or updated online (Ada- JEPA), and of LeWM. Each group adds our interaction-*

![When World Models Stall: Execution-Conditioned Planning in Latent Space - result](res/2612.37206_result.png)

**Why this ranks #15**: 用执行历史检测规划停滞极限环并修正目标：记住停滞状态、临时提高未完成本体目标权重；不增加学习参数，PushObj 上冻结 ResNet 世界模型成功率由 43.7% 升到 72.3%（+28.6 点），超过在线自适应的 AdaJEPA（69.4%）。

---

## 具身智能与机器人学习 · `embodied` (12 papers)

12 篇超基准 1，含 7 篇 rel9（rel≥8 供给 59 篇，入选 12 篇）。INSIDE 以系统辨识推断 embodiment 上下文，五种机器人仿真 52.0% 对 40.0%，真机 42.6%→60.7%；WBC-Agent 三类 agent 扩展人形全身控制，1,300 agent 小时习得 200 技能并在 G1 真机验证；TSAF 用 real-to-sim-to-real 把前沿 agent 蒸馏为实时视动策略，真机接球/投掷 75%/65%/45%；TARGET-VLA 用 SAM3 掩码引导检索，CALVIN 平均链长 4.68、真机 83.3% 对 π0.5 的 70.6%；JEPA 表征注入冻结 π0.5 动作专家，组合任务成功率约 4 倍基线；Cardea 学按状态调节对想象未来的依赖，RoboTwin2.0 63.8%；Canonical Observation Pretraining 使 LIBERO-Goal 新视角 78% 对 50%。

### 16. Identifying Embodiment Gaps as Context for Cross-Embodiment Robotic Policy Learning

**arXiv**: [2612.24804](https://arxiv.org/abs/2612.24804) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, cross-embodiment, system-identification, in-context-learning, imitation-learning, manipulation, Beihang University | **Categories**: cs.RO | **Pages**: 27

**Authors**: Zhaolong Shen; Chenyu Su; Xiaopeng Lin; Shijie Lian; Bin Yu; Haipeng Cao; Zishen Zhuang; Cong Huang; Kai Hu; Zhirui Zhang; Kai Chen; Quan Quan

**Affiliation**: Beihang University; Beijing Zhongguancun Academy; DeepCybo; University of Science and Technology of China; The Hong Kong University of Science and Technology (Guangzhou)

**Abstract**

> Demonstrations from diverse robots offer complementary task knowledge for learning cross-embodiment manipulation policies. However, this knowledge is entangled with embodiment-dependent observation and dynamics characteristics, hindering transfer across systems even under a unified action representation. We propose INSIDE (IN-context learning with System IDentification for Embodiment adaptation), a system-identification-inspired method that infers system information from robot interactions. Leveraging measured motion as a common reference, INSIDE encodes command-response and motion-image relationships into complementary dynamics and observation contexts. These contexts condition a shared generative policy, enabling action generation to account for system-specific observation and dynamics characteristics. We construct a cross-embodiment simulation benchmark spanning five robot embodiments with varied observation and dynamics configurations. INSIDE achieves 52.0% mean success across three training seeds in the mixed-embodiment evaluation, compared with 40.0% for the strongest evaluated baseline. Across three real-world bimanual platforms, it increases mean success from 42.6% to 60.7% over pooled training using the same demonstrations. Further experiments demonstrate transfer to unseen configurations and task-embodiment combinations, together with cross-task context reuse.

**Key findings**

- **Finding**: INSIDE 在覆盖五种机器人具身、观测与动力学配置各异的仿真基准上以三个种子取得 52.0% 平均成功率（最强基线 40.0%），并在三个真实双臂平台上把平均成功率从 42.6% 提到 60.7%。
- **Inference**: 把具身差异显式表示为从交互中推断的上下文、而不是依赖统一动作空间，能缓解跨具身演示数据的知识纠缠。
- **Recommendation**: 做跨具身策略学习时，可用实测运动作为公共参照构造动力学与观测两种上下文，并验证对未见配置与任务-具身组合的迁移。

**Key figures**

*Framework - Overview of cross-embodiment policy learning. A policy interacts with the physical world through system dynamics and observation mappings (center), both of which vary across embodiments. These*

![Identifying Embodiment Gaps as Context for Cross-Embodiment Robotic Policy Learning - framework](res/2612.24804_framework.png)

*Result - INSIDE architecture. Top: from independent same-configuration records, measured motion queries frozen VGGT features to produce 15 observation tokens; a temporal dynamics encoder summarizes res*

![Identifying Embodiment Gaps as Context for Cross-Embodiment Robotic Policy Learning - result](res/2612.24804_result.png)

**Why this ranks #16**: 以实测运动为共同参照，将指令-响应与运动-图像关系编码为动力学与观测上下文来条件化共享生成策略；在五机器人具身仿真基准上混合具身平均成功率 52.0%（最强基线 40.0%），三个真实双臂平台从 42.6% 提升到 60.7%。

---

### 17. WBC-Agent: Scaling Self-Improving Agents for Humanoid Whole-Body Control

**arXiv**: [2612.32725](https://arxiv.org/abs/2612.32725) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, humanoid, whole-body-control, self-improvement, agentic-framework, skill-library, University of Southern California | **Categories**: cs.AI, cs.CV, cs.LG, cs.RO | **Pages**: 10

**Authors**: Siheng Zhao; Toan Nguyen; Ting-Hsuan Chen; Louison Lu; Daniel Seita; Yue Wang

**Affiliation**: University of Southern California

**Abstract**

> Scaling autonomous self-improvement offers a path toward general-purpose humanoids whose capabilities continually expand through experience. Existing agentic frameworks developed primarily for robotic manipulation struggle to bridge the gap between agent reasoning and the real-time, high-dimensional demands of whole-body control. We introduce WBC-Agent, a framework for scaling humanoid self-improvement through open-ended exploration. A Skill Development Agent uses simulation feedback to develop and refine skill programs that selectively specify body-part goals, while a promptable whole-body foundation policy provides real-time coordination. The evolving skill library guides an Exploration Agent to generate new learning challenges, simulation environments, and success criteria for the Skill Development Agent. To deploy these skills in the real world, we propose Agentic Grounding, in which a Grounding Agent iteratively adapts privileged-state skill programs to perception-based execution using simulation feedback. We also explore Program-to-Policy Distillation, using skill programs to generate data for training deployable policies. To evaluate the agents' evolving capabilities, we build WBC-Bench, a comprehensive benchmark spanning whole-body locomotion and manipulation, including tasks that require long-horizon reasoning. Over 1,300 agent-hours of self-improvement, WBC-Agent acquires around 200 individual and long-horizon skills. Real-world demonstrations on a Unitree G1 illustrate perception-based execution of whole-body skills and long-horizon tasks.

**Key findings**

- **Finding**: WBC-Agent 在超过 1,300 agent 小时的自改进中获得约 200 个单项与长时程技能，并构建覆盖全身运动与操作的 WBC-Bench，在 Unitree G1 上实现基于感知的全身技能与长时程任务执行。
- **Inference**: 面向人形全身控制时，让技能程序只选择性指定身体部位目标、由可提示全身基础策略负责实时协调，比通用操作型 agent 框架更匹配高维实时需求。
- **Recommendation**: 若要把 agent 自改进扩展到人形机器人，可分离技能开发、探索、grounding 与策略蒸馏职责，并先用仿真反馈迭代技能程序再迁移到感知执行。

**Key figures**

*Framework - Real-world whole-body execution and capability scaling with WBC-Agent. On a Unitree G1, orange rows show two long-horizon tasks: crawling under a bar to pick up and deliver a box to a person,*

![WBC-Agent: Scaling Self-Improving Agents for Humanoid Whole-Body Control - framework](res/2612.32725_framework.png)

*Result - Overview of WBC-Agent. (a) Library-conditioned exploration and feedback-driven skill development form an open-ended self-improvement loop, with a frozen whole-body controller providing real-ti*

![WBC-Agent: Scaling Self-Improving Agents for Humanoid Whole-Body Control - result](res/2612.32725_result.png)

**Why this ranks #17**: 用技能开发 Agent、可提示全身基础策略、探索 Agent 与 grounding Agent 构成开放式自改进闭环，并建 WBC-Bench；超过 1,300 agent 小时自改进获得约 200 个单项与长时程技能，在 Unitree G1 上演示感知驱动的全身长时程任务。

---

### 18. Think Slow, Act Fast: Distilling Slow Frontier Agents for Dynamic Manipulation

**arXiv**: [2612.32909](https://arxiv.org/abs/2612.32909) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, real-to-sim-to-real, dynamic-manipulation, distillation, frontier-agent, visuomotor-policy, National Taiwan University | **Categories**: cs.RO | **Pages**: 6

**Authors**: Yu Chan; Shao-Xiang Yuan; Wen-Ai Ho; Chen-Yu Lin; Shao-Hua Sun

**Affiliation**: National Taiwan University

**Abstract**

> Frontier agents can solve manipulation tasks without task-specific training, but their inference latency prevents them from handling moving objects. We introduce Think Slow, Act Fast (TSAF): a real-to-sim-to-real framework that distills frontier agents into real-time visuomotor policies for dynamic manipulation. Our key insight is that pausing the simulation while the agent reasons lets it demonstrate dynamic tasks regardless of its latency. From a short real-world recording without expert demonstrations, TSAF reconstructs the task in simulation, where the agent demonstrates it while deciding how long the simulation advances between decisions. We augment demonstrations with perturbed object motion and distill them into a latency-aware policy deployed with simulated background patching. With 20 agent demonstrations per task, TSAF achieves 75%, 65%, and 45% real-world success when catching a rolling ball, tossing a cube into a moving basket, and catching a bouncing ball. Thus, frontier agents can teach robots dynamic skills by reasoning at their own pace. Project page: https://think-slow-act-fast.github.io/.

**Key findings**

- **Finding**: TSAF 仅用每任务 20 条前沿 Agent 演示（仿真中按决策推进时间）训练，在接滚球、投掷方块入移动篮与接弹跳球三个真实动态任务上分别取得 75%、65% 与 45% 成功率。
- **Inference**: 在 Agent 推理时暂停仿真，把前沿 Agent 的高延迟从障碍变成可用的慢思考演示来源。
- **Recommendation**: 缺乏专家演示的动态操作任务，可先用短视频做 real-to-sim 重建并让前沿 Agent 在可暂停仿真中演示，再用扰动物体运动增广后蒸馏延迟感知策略。

**Key figures**

*Framework - Framework overview. Think Slow: (1) A coding agent reconstructs the workspace, camera views, and object motion in simulation from a short real-world recording that contains no expert robot dem*

![Think Slow, Act Fast: Distilling Slow Frontier Agents for Dynamic Manipulation - framework](res/2612.32909_framework.png)

*Result - Iterative refinement improves simulation fidelity. The top panels compare simulated Rolling Ball trajectories at selected iterations with real overhead and wrist camera views (rightmost column*

![Think Slow, Act Fast: Distilling Slow Frontier Agents for Dynamic Manipulation - result](res/2612.32909_result.png)

**Why this ranks #18**: real-to-sim-to-real 框架：在仿真中暂停物理让高延迟前沿 Agent 按自身节奏演示动态任务，再从无专家演示的短视频重建场景并蒸馏实时策略；每任务 20 条 Agent 演示下接滚球、投掷入移动篮、接弹跳球真实成功率 75%/65%/45%。

---

### 19. TARGET-VLA: Mask-Guided Visual Retrieval for Robotic Manipulation

**arXiv**: [2612.32937](https://arxiv.org/abs/2612.32937) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, vla, visual-retrieval, mask-guided, segmentation, manipulation, Fudan University | **Categories**: cs.CV | **Pages**: 22

**Authors**: Zhiying Du; Junke Wang; Yaobo Liang; Zhihao Sun; Jiaqi Leng; Haidong Cao; Chengtang Yao; Bei Liu; Ziyi Ye; Jiaolong Yang; Zuxuan Wu

**Affiliation**: Fudan University; Microsoft Research Asia; ByteDance Seed

**Abstract**

> Vision--language--action (VLA) policies can benefit from the fine-grained object-level and geometric information encoded by pretrained vision models. A key challenge is to retrieve information relevant to the current task and interaction from their dense, scene-wide representations. To address this challenge, we introduce \textbf{TARGET-VLA}, a vision--language--action (VLA) framework that integrates dense visual features into action prediction through task-guided retrieval. It adopts SAM3 to generate object and end-effector masks from text prompts. A mask-guided query transformer (MGQT) uses the masks to guide aggregation of SAM3 segmentation and DA3 depth features. Finally, an action expert combines the retrieved visual tokens with vision--language model (VLM) outputs to predict actions. Without robot-action pretraining, TARGET-VLA achieves an average task-chain length of 4.68 on CALVIN ABC$\rightarrow$D and 88.8\% success in zero-shot transfer from LIBERO to LIBERO-Plus. On three real-world manipulation tasks, it reaches 83.3\% task-averaged success, compared with 70.6\% for $π_{0.5}$. Ablation studies further show that the complete MGQT interface outperforms unguided query retrieval and the evaluated pooling and query interfaces with mask inputs.

**Key findings**

- **Finding**: TARGET-VLA 不依赖机器人动作预训练，在 CALVIN ABC→D 取得 4.68 平均任务链长、LIBERO 到 LIBERO-Plus 零样本 88.8% 成功率，三个真实操作任务平均 83.3%（π0.5 为 70.6%）。
- **Inference**: 冻结视觉模型（SAM3 分割与 DA3 深度）的密集特征需经任务引导的空间检索才适合注入动作预测，而非直接池化。
- **Recommendation**: 为 VLA 引入视觉先验时，可用掩码引导的 query 接口检索物体与末端区域特征，并用消融对比无引导检索与池化基线。

**Key figures**

*Framework - Task-guided visual retrieval. (a) Masks guide SAM3 and DA3 query-to-feature attention toward task objects and the end effector in CALVIN (top) and real-world tasks (bottom). Red text marks p*

![TARGET-VLA: Mask-Guided Visual Retrieval for Robotic Manipulation - framework](res/2612.32937_framework.png)

*Result - Overview of TARGET-VLA. (a) MGQT uses task-object and end-effector masks to retrieve compact visual tokens from frozen SAM3 and DA3 features. These tokens condition the action expert alongsi*

![TARGET-VLA: Mask-Guided Visual Retrieval for Robotic Manipulation - result](res/2612.32937_result.png)

**Why this ranks #19**: 用 SAM3 文本提示生成物体与末端执行器掩码，再由掩码引导 query transformer 聚合 SAM3 分割与 DA3 深度特征供动作专家使用；无需机器人动作预训练，CALVIN ABC→D 任务链长 4.68、LIBERO→LIBERO-Plus 零样本 88.8%、真实任务 83.3%（π0.5 为 70.6%）。

---

### 20. Boosting Compositional Generalization in VLAs with World Understanding from JEPA

**arXiv**: [2612.33834](https://arxiv.org/abs/2612.33834) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, vla, jepa, compositional-generalization, world-understanding, robocasa, ZigLeap | **Categories**: cs.RO | **Pages**: 19

**Authors**: Miao Jin; Xin Zhou; Zhaoyang Shi; Xinzhu Dong; Wuxuan Gong; Chen Wei; Xiaobo Liu; Guoping Du; Jitong Huo; Pengbo Wang; Weiran Xu

**Affiliation**: ZigLeap Inc.; Beijing University of Posts and Telecommunications; Beijing University of Technology

**Abstract**

> Vision--language--action (VLA) models often rely on the current observation to generate actions. Yet generalizing learned skills to new compositions depends on what that observation alone may not reveal: how earlier actions have changed the task state and the condition of the next interaction. What can supply this missing information, and how should a policy use it? In this paper, we study this question with the Joint Embedding Predictive Architecture (JEPA), which brings world knowledge from video pretraining and captures the current task state from recent observations. We supply JEPA representations to the action expert of a frozen $π_{0.5}$ policy and compare them with video-reconstruction and latent-action alternatives on atomic skills and their compositions in RoboCasa365. A clear pattern emerges: gains on atomic skills do not necessarily translate into gains on compositions. While latent-action representations nearly match JEPA on atomic skills, only JEPA substantially improves pooled composition success, achieving roughly four times the baseline success rate. Nor does added history alone explain these gains: longer observation windows bring no consistent benefit, randomly sampled past frame pairs underperform recent inputs, and action-history and conventional visual-memory controls fall short on atomic tasks. Furthermore, injecting JEPA as a vision--language model prefix preserves most atomic-task gains but yields weaker compositional generalization than direct action-expert conditioning. These findings suggest that compositional generalization benefits not merely from observation history, but from representations that combine pretrained world knowledge with the current task state and directly inform action generation.

**Key findings**

- **Finding**: 在 RoboCasa365 上，只有 JEPA 表征显著提升池化组合任务成功率（约为基线四倍），潜动作表征在原子技能上接近 JEPA 但组合优势不明显；更长观测窗口与随机历史帧均无一致收益。
- **Inference**: 组合泛化需要把预训练世界知识与当前任务状态结合的表征，并把这类信息直接送入动作专家，而非仅堆叠观测历史。
- **Recommendation**: 为冻结 VLA 增强组合泛化时，可比较 JEPA 直接条件化动作专家与作为 VLM 前缀两种接法，并以组合任务而非仅原子技能为准。

**Key figures**

*Framework - World understanding guides action generation. Given the same instruction and initial grasp, JEPA’s world knowledge and task-state information guide motion consistent with the door’s hinge an*

![Boosting Compositional Generalization in VLAs with World Understanding from JEPA - framework](res/2612.33834_framework.png)

*Result - Our direct-AE method and a routing ablation. Two-frame interfaces are shown. (a) Our method combines JEPA features with an executed-action embedding and directly conditions each AE layer thr*

![Boosting Compositional Generalization in VLAs with World Understanding from JEPA - result](res/2612.33834_result.png)

**Why this ranks #20**: 把预训练 V-JEPA 2 表征直接注入冻结 π0.5 的动作专家；在 RoboCasa365 上，JEPA 让组合任务成功率约为基线四倍，而潜动作表征在原子技能上接近 JEPA 却无法带来组合增益，说明组合泛化依赖预训练世界知识加当前任务状态。

---

### 21. Cardea: Learning How Much Robot Policies Should Rely on Imagination

**arXiv**: [2612.27229](https://arxiv.org/abs/2612.27229) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, world-action-model, imagination-gate, robot-policy, robocasa, real-robot, University of Massachusetts Amherst | **Categories**: cs.CV, cs.RO | **Pages**: 12

**Authors**: Xiuyu Yang; Haoyu Zhen; Yuncong Yang; Junyi Cao; Xueyang Yu; Chuang Gan

**Affiliation**: University of Massachusetts Amherst

**Abstract**

> Joint video-action models, or world action models, generate an imagined future with each action chunk, which their actions attend to. The joint-modeling policy always fully relies on it and the video-free policy never does, yet neither is best on every task. We present Cardea, which learns how much to rely on the imagined future in each state. An imagination gate scales the attention from action tokens to the imagined future and leaves the future itself unchanged. Its two ends recover the two fixed policies exactly, and training only at these ends yields plausible actions at every gate in between. A lightweight gate policy, learned from task success on top of the frozen model, then sets the gate before each action chunk. On RoboTwin 2.0, Cardea reaches a success rate of 63.8% on seven hard tasks, outperforming the best endpoint policies (59.7%) and best-of-three fixed gate oracle (61.3%). On a real robot, Cardea (45%) also outperforms both fixed policies (25.0% and 30.0%). Moreover, the learned gates reveal how the reliance on the imagined future changes as the state evolves. Code and models will be released at https://orangesodahub.github.io/Cardea/

**Key findings**

- **Finding**: Cardea 的想象力门只在两端 gamma 取 0 或 1 时训练即可在全区间产生合理动作，再由冻结模型上的轻量门策略按状态设定；RoboTwin 2.0 七个困难任务达 63.8%，高于最佳端点 59.7% 与三选一 oracle 61.3%，真机 45% 对比固定策略 25.0%/30.0%。
- **Inference**: 对想象未来的最佳依赖度随任务乃至同一回合内的状态变化，固定全依赖或全不依赖都不是最优。
- **Recommendation**: 使用世界动作模型时，可把对想象未来的注意力依赖做成连续可学门控，并用任务成功信号在冻结模型上训练轻量门策略。

**Key figures**

*Framework - Overview. Experiments show that the optimal reliance on the imagined future differs across tasks and even within an episode, which reveals the key problem: the value of imagination is state-*

![Cardea: Learning How Much Robot Policies Should Rely on Imagination - framework](res/2612.27229_framework.png)

*Result - Reliance on the imagined future. The video-free (a) and joint-modeling (b) policies fix it at none and full, while (c) makes it a continuous variable γ.*

![Cardea: Learning How Much Robot Policies Should Rely on Imagination - result](res/2612.27229_result.png)

**Why this ranks #21**: 在联合视频-动作策略中用可学习的 imagination gate 按状态缩放动作 token 对想象未来的注意力；RoboTwin 2.0 七个困难任务成功率 63.8%，超过最佳端点策略 59.7% 与三选一固定门 oracle 61.3%，真机 45% 也高于两种固定策略 25.0%/30.0%。

---

### 22. Canonical Observation Pretraining for Visuomotor Control

**arXiv**: [2612.31736](https://arxiv.org/abs/2612.31736) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, visuomotor-control, viewpoint-generalization, self-supervised-pretraining, behavior-cloning, so3, New York University | **Categories**: cs.RO | **Pages**: 34

**Authors**: Yuen-Hei Yeung; Christopher Hoang; Zifan Zhao; Mengye Ren

**Affiliation**: New York University

**Abstract**

> Visuomotor policies learned from human demonstrations are brittle to camera viewpoint changes. Existing remedies each make a different assumption: novel-view synthesis requires a rendering pipeline, equivariant architectures require 3D inputs or symmetry hard-coded into the network, and view-invariant pretraining requires only multi-view RGB but does not model how a viewpoint change acts on the features. We present \textbf{\name}, a self-supervised pretraining method that instead keeps viewpoint as a recoverable latent factor. It models camera viewpoint change as a rotation in SO(3) and warps features into a shared canonical frame before passing them to a standard behavior cloning policy that needs no viewpoint-specific changes. In pretraining, the model receives multi-view RGB and one rotation label per camera. At deployment, an angle predictor recovers the rotation from the image itself, requiring no pose information. On vision-only LIBERO-Goal, \name generalizes to viewpoints unseen by the policy, reaching $78\%$ success on completely novel views versus 50\% for the strongest multi-view baseline. On MetaWorld, \name is the only tested visual representation that does not degrade a proprioceptive policy under viewpoint shift. When extended to a real-world xArm robot, it remains the strongest method from viewpoints unseen during policy training.

**Key findings**

- **Finding**: Canonical 以多视角 RGB 加每相机一个旋转标签自监督预训练，部署时仅凭图像预测旋转；在 vision-only LIBERO-Goal 的全新视角上成功率 78%，对比最强多视角基线 50%。
- **Inference**: 保留视角作为可恢复潜因子并把特征变换到正则坐标系，比追求视角不变性或依赖 3D 输入的等变架构更适合标准行为克隆策略。
- **Recommendation**: 若策略需部署在未见相机角度，可用旋转标签做轻量自监督预训练，使策略无需任何视角特定改动就能泛化。

**Key figures**

*Framework - Canonical pretraining and inference. (Top) Pretraining. Paired views are encoded. The view pre- dictor 𝑔𝜔(“View Projector”) estimates each camera’s rotation R𝑘relative to the canonical view*

![Canonical Observation Pretraining for Visuomotor Control - framework](res/2612.31736_framework.png)

*Result - Evaluation benchmarks. (Left) MetaWorld. (Middle) LIBERO-Goal. (Right) xArm real-world setup.*

![Canonical Observation Pretraining for Visuomotor Control - result](res/2612.31736_result.png)

**Why this ranks #22**: 把相机视角变化建模为 SO(3) 旋转，预训练时用每相机一个旋转标签把特征变换到共享正则坐标系，部署时由角度预测器从图像恢复旋转；纯视觉 LIBERO-Goal 未见视角成功率 78%（最强多视角基线 50%），MetaWorld 与真实 xArm 同样保持最强。

---

### 23. Anneal: Hand Pose, Camera Trajectory, and Action Language from a Single World Model for Egocentric Video

**arXiv**: [2612.24835](https://arxiv.org/abs/2612.24835) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, egocentric-video, hand-pose, camera-trajectory, action-language, world-model, Tongji University | **Categories**: cs.CV, cs.RO | **Pages**: 25

**Authors**: Pingxin Ku; Runze Lv; Siyuan Chen; Jiahong Zhang; Irvine Lu; Xinlei Yi

**Affiliation**: Tongji University; DexGEM Lab; Shanghai Jiao Tong University

**Abstract**

> Scaling dexterous robot manipulation from human egocentric video requires converting raw RGB recordings into frame-aligned supervision: metric 3D poses for both hands and the head camera, paired with per-hand action language on the same timeline. Existing multi-model pipelines chain independent detectors, SLAM, depth estimators, and VLMs that compound occlusion dropouts, scale drift, and cross-modal desynchronization. We present Anneal, a unified egocentric video annotator built by parameter-efficient adaptation of a single frozen Cosmos 3 Mixture-of-Transformers (MoT) world model to predict action language, bimanual 3D hand pose, and metric head-camera trajectory at once across monocular and synchronized stereo RGB streams. Processing a video clip at a time in one pass amortizes the 15.2B backbone into 6.7 s per 16-second clip on one GPU via deterministic single-forward action readout, while bidirectional temporal context and pretrained world priors provide implicit infilling against occlusion without any hand detector. The generation tower regresses continuous 3D hand skeletons and metric camera motion with camera-intrinsics conditioning; the understanding tower emits untimed macro activities interleaved with dual-slot per-hand timelines. Across ARCTIC, HOT3D, and EgoStandard, Anneal achieves 1.000 / 0.992 / 1.000 hand frame accuracy, 15.33 / 15.22 / 9.19 mm penalized 3D pose error (MP-p), and native metric camera trajectories (0.941 / 0.987 arc-length ratio; 14.4 and 13.3 mm translation RPE with lightweight KLT bundle adjustment). We introduce AnnealBench (49 egocentric manipulation clips), where Anneal scores 69.33 overall (+7.47 over unadapted Cosmos 3, comparable to GPT-6.3 Astra at 72.39, with top 0.820 transition precision). Scaling training data to 20,000 hours cuts wrist error by 61% (57.9 to 22.5 mm) and finger error by 48% (12.7 to 6.6 mm) log-linearly without saturation.

**Key findings**

- **Finding**: Anneal 把 15.2B 冻结 Cosmos 3 MoT 单次前向摊薄为每 16 秒片段 6.7 s（单 GPU），在 ARCTIC/HOT3D/EgoStandard 达到 1.000/0.992/1.000 手部帧准确率与 15.33/15.22/9.19 mm 惩罚 3D 姿态误差。
- **Inference**: 用单个视频世界模型双向时序上下文做隐式补全，可替代检测器、SLAM、深度估计与 VLM 串联流水线，避免遮挡掉帧与跨模态不同步。
- **Recommendation**: 需要从第一人称视频提取机器人监督时，可优先考虑单模型 clip 级适配；并按论文结论将训练数据扩至 20,000 小时以显著降低腕/指误差。

**Key figures**

*Framework - Anneal unifies geometric and semantic annotation of egocentric video on one timeline. From monocular or synchronized stereo egocentric video, one adapted Cosmos 3 world model produces (a) te*

![Anneal: Hand Pose, Camera Trajectory, and Action Language from a Single World Model for Egocentric Video - framework](res/2612.24835_framework.png)

*Result - Clip‑level Mixture‑of‑Transformers architecture of Anneal. Parameter‑efficient adaptation of one frozen 15.2B Cosmos 3 backbone unifies monocular and stereo RGB processing into structured pe*

![Anneal: Hand Pose, Camera Trajectory, and Action Language from a Single World Model for Egocentric Video - result](res/2612.24835_result.png)

**Why this ranks #23**: 对单个冻结 15.2B Cosmos 3 MoT 世界模型做参数高效适配，单次前向统一输出双手 3D 姿态、公制头部相机轨迹与逐手动作语言；单个 16 秒片段单 GPU 耗时 6.7 s，ARCTIC/HOT3D/EgoStandard 手部帧准确率 1.000/0.992/1.000，并引入 49 段视频的 AnnealBench（69.33 分）。

---

### 24. Benchmarking Embodied Fluid Intelligence

**arXiv**: [2612.29393](https://arxiv.org/abs/2612.29393) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, embodied-benchmark, fluid-intelligence, first-person, physical-puzzles, frontier-models, Apple | **Categories**: cs.AI, cs.CV | **Pages**: 30

**Authors**: Boyang Deng; Carl Vondrick; Raja Giryes; Santhosh Kumar Ramakrishnan; Kevin Chen; Gordon Wetzstein; Philipp Krähenbühl; Vladlen Koltun

**Affiliation**: Apple; Stanford University

**Abstract**

> We study embodied fluid intelligence, the capacity to efficiently infer and exploit the actionable structure of an unfamiliar environment from first-person perspective in immersive three-dimensional environments. We present Flint, a benchmark of 283 physical puzzles staged in immersive environments. The agent perceives each environment from first-person perspective, using vision, with no privileged information. The agent must infer the environment's objective from the layout and appearance of the environment itself -- and then achieve the objective by physically manipulating the environment's mechanisms. Our experimental results indicate that embodied fluid intelligence in frontier models has undergone a dramatic transformation. The success rate of frontier models on Flint went from 25.6% for Claude Opus 4.8 (released in late May 2026) to 98.1% for Gemini 4 Neon (released in November 2026) -- a 39x reduction in failure rate in six months. In comparison, human testers solved 92.9% of Flint environments on average. We perform extensive analyses that shed light on this transformation and highlight opportunities for further advancing embodied fluid intelligence.

**Key findings**

- **Finding**: Flint 包含 283 个沉浸式 3D 物理谜题，智能体仅以第一人称视觉观测、无特权信息；前沿模型成功率由 Claude Opus 4.8 的 25.6% 升至 Gemini 4 Neon 的 98.1%，人类测试者平均 92.9%。
- **Inference**: 最新前沿模型在具身流体智能上的进步主要来自对所见场景的理解与目标推断，而非操作能力本身。
- **Recommendation**: 评估具身 agent 时可用 Flint 这类需自主推断目标的谜题环境，并关注模型在哪些感知或操作环节仍有差距。

**Key figures**

*Framework - We introduce Flint, a benchmark for embodied fluid intelligence. Flint comprises 283 immersive three- dimensional environments based on a variety of physical mechanisms. This figure shows a n*

![Benchmarking Embodied Fluid Intelligence - framework](res/2612.29393_framework.png)

*Result - An agent (Claude Opus 5.5) solving an optical beam routing task in Flint, without being told its goal.*

![Benchmarking Embodied Fluid Intelligence - result](res/2612.29393_result.png)

**Why this ranks #24**: 提出 283 个沉浸式 3D 物理谜题的第一人称具身流体智能基准 Flint：智能体仅靠视觉推断环境目标并物理操作机关；前沿模型成功率从 Claude Opus 4.8 的 25.6% 升至 Gemini 4 Neon 的 98.1%（六个月失败率降 39 倍），人类平均 92.9%。

---

### 25. MatVLA: Material Knowledge to Action in Vision-Language-Action Models

**arXiv**: [2612.33271](https://arxiv.org/abs/2612.33271) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, vla, material-awareness, grasping, force-control, robocasa, Sookmyung Women’s University | **Categories**: cs.CV, cs.RO | **Pages**: 11

**Authors**: Minjoo Kim; Chaewon Park; Seongbeen Lee; Subin Kim; Gina Yoon; Soohyun Park; Joo Yong Sim; Kibeom Hong

**Affiliation**: Sookmyung Women’s University

**Abstract**

> When people pick up an object, the material they see shapes where the hand goes and how firmly it closes, without conscious thought. Vision-language-action (VLA) models inherit knowledge of materials from their vision-language model (VLM), yet every object is gripped with the same default force. The knowledge stays in words about whole objects, whereas a grasp needs it for each part and as a force. We present MatVLA, which delivers material knowledge to action without retraining the policy. We build a dataset of 2,742 objects with 5,772 automatically labeled parts and train adapters and heads on the VLM inside the VLA to predict the material and fragility of every part and the mass of the object. The predictions give each part a window of safe grip forces. This force map guides the flow-matching sampler toward the part with the widest window and keeps the grip force within it, while a short lift measures the load from joint torques alone and updates the window. On our benchmark of 160 RoboCasa scenes with fragile, slippery, narrow-window, and look-alike objects, MatVLA raises the damage-free success of a frozen $π_{0.5}$ from 18.1% to 61.9%, against 32.5% for the strongest of eight baselines, and ranks first on all four sets.

**Key findings**

- **Finding**: MatVLA 的标注数据集含 2,742 个物体、5,772 个自动标注部件；在 160 个 RoboCasa 场景基准上把冻结 π0.5 的无损成功率从 18.1% 提升到 61.9%，最强八基线之一为 32.5%。
- **Inference**: VLA 的 VLM 已具备材质语义词，只要预测到部件级并转成力区间、引导采样器与握力控制，就能在不重训策略下显著减少损坏与滑落。
- **Recommendation**: 需要处理易碎或易滑物体时，可在 VLM 上加轻量适配器输出部件级安全力窗口，并用短时抬升的关节力矩反馈在线更新窗口。

**Key figures**

*Framework - Overview of MatVLA. (Left) Our dataset labels 5,772 parts of 2,742 objects with a material and an admissible force. (Middle) The VLM predicts these properties per image patch, guidance steer*

![MatVLA: Material Knowledge to Action in Vision-Language-Action Models - framework](res/2612.33271_framework.png)

*Result - The MatVLA pipeline. (a) Labels for material, grade, mass, and PBR supervise the heads in training only. (b) In a separate property pass, a [PHYS] token with one-way attention and LoRA on th*

![MatVLA: Material Knowledge to Action in Vision-Language-Action Models - result](res/2612.33271_result.png)

**Why this ranks #25**: 在 VLA 内的 VLM 上训练适配器与头，预测每个部件材质/脆性与物体质量并转换为安全抓取力窗口；构建 2,742 物体 5,772 部件的标注数据集，160 个 RoboCasa 场景上把冻结 π0.5 无损成功率从 18.1% 提到 61.9%（最强基线 32.5%）。

---

### 26. Visual Memory as Evidence: Persistent Task-State Reasoning in World-Action Models

**arXiv**: [2612.36341](https://arxiv.org/abs/2612.36341) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, world-action-model, visual-memory, task-state, recurrent-reasoning, manipulation, Nanyang Technological University | **Categories**: cs.CV, cs.RO | **Pages**: 17

**Authors**: Junjie Gao; Zixuan Zhang; Zhonghua Wu; Siyuan Song; Zengrong Lin; Jiaxin Liu; Qingyi Tao; Yicheng Wu; Wen Nuan; Chen Change Loy; Mir Feroskhan

**Affiliation**: Nanyang Technological University; SenseTime Research; Tongji University; Imperial College London; S-Lab, Nanyang Technological University

**Abstract**

> Video-pretrained World-Action Models (WAMs) leverage learned visual dynamics for robotic control, while recent memory-augmented approaches extend their access to interaction history through visual memory. However, preserving historical observations does not explicitly ensure the persistent maintenance and updating of instruction-relevant task states. Historical observations provide evidence of what happened, but subsequent actions depend on what that evidence implies for the evolving task state. This motivates integrating new evidence with previously maintained task information across successive control requests. To this end, we propose State-WAM, which complements visual memory with a Recurrent State Reasoner (RSR) for persistent task-state reasoning. State-WAM retains a sampling-based visual KV cache while extracting instruction-grounded evidence from history-conditioned Video DiT features. Guided by structured task-state supervision, recurrent states integrate this evidence across interactions and modulate the Action DiT, complementing visual history with persistent task-state information for action generation. On RoboMME, State-WAM achieves 53.75% overall success, outperforming the strongest WAM baseline RTP (48.63%). Removing the recurrent task-state pathway reduces success to 41.58%, demonstrating its benefit beyond visual memory alone. It further achieves a mean success rate of 61.7% across four real-world tasks, demonstrating superior performance in practical robotic manipulation.

**Key findings**

- **Finding**: State-WAM 在 RoboMME 达到 53.75% 总成功率，高于最强 WAM 基线 RTP 的 48.63%；移除循环任务状态通路后降至 41.58%，四个真实世界任务平均成功率 61.7%。
- **Inference**: 保留历史观测的视觉记忆只记录发生了什么，策略还需要持续维护这些证据对当前任务状态意味着什么。
- **Recommendation**: 为长时程 WAM 策略加记忆时，应在视觉 KV 缓存之外增加显式的循环任务状态通路并用结构化状态监督训练。

**Key figures**

*Framework - Motivation for State-WAM: Complementing visual memory with persistent task-state reasoning. (a) Short- context WAMs rely on current observations, limiting access to task-relevant history. (b)*

![Visual Memory as Evidence: Persistent Task-State Reasoning in World-Action Models - framework](res/2612.36341_framework.png)

*Result - Overview of State-WAM. (1) History block sampling combines anchor, uniformly sampled, and recent observations to preserve long-range visual context. (2) An instruction-grounded evidence reade*

![Visual Memory as Evidence: Persistent Task-State Reasoning in World-Action Models - result](res/2612.36341_result.png)

**Why this ranks #26**: 在 WAM 的采样式视觉 KV 缓存之外加入循环状态推理器（指令 grounding 证据读取加循环状态更新），以结构化任务状态监督驱动动作生成；RoboMME 总成功率 53.75% 高于最强 WAM 基线 RTP 的 48.63%，去除循环状态通路降至 41.58%。

---

### 27. Raiden: Multi-Modal Data Collection and Digital-Twin Policy Evaluation for Bimanual YAMs

**arXiv**: [2612.36361](https://arxiv.org/abs/2612.36361) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, bimanual-manipulation, digital-twin, data-collection, policy-evaluation, benchmark, Toyota Research Institute | **Categories**: cs.CV, cs.LG, cs.RO | **Pages**: 33

**Authors**: TRI Raiden Team; Anthony Liang; Isabella Huang; Shun Iwase; Muhammad Zubair Irshad; Arsh Tangri; Chen Xu; Ge Yan; Basile Van Hoorick; Swati Gupta; Haruki Nishimura; John Shepherd

**Affiliation**: Toyota Research Institute

**Abstract**

> Progress in robot learning relies on collecting demonstrations and evaluating policies, and both demand substantial engineering effort before producing results. We present Raiden, an open-source toolkit for bimanual YAM arms that lowers this cost on both sides. For data collection, it handles camera calibration, multi-modal perception, and teleoperation. For evaluation, it provides policy serving, controlled initial conditions, scoring, and statistically rigorous comparisons. We also present its counterpart, Raiden-Sim, which runs the same pipeline unchanged on a digital twin of the station, so operators can collect demonstrations without robot hardware and policies can be evaluated automatically. We release the twins already tuned to their real stations, along with a benchmark of nine bimanual tasks, each with 200 teleoperated demonstrations. We evaluate two vision-language-action models (VLAs), two world-action models (WAMs), and an agentic vision-language model (VLM) system on all nine tasks, in and out of distribution, totaling 3,150 real rollouts, each repeated in simulation from the same initial condition. Without any simulation finetuning or co-training, the twins agree strongly with real evaluation, with a mean per-task Pearson r of 0.82 for in-distribution initial conditions and 0.86 out of distribution. Pooled over all tasks, the twins also rank the five policies in the same order as the real evaluation. This suggests that Raiden-Sim can identify the most promising policies before real-robot evaluation. Beyond evaluation, the twins let slow agentic systems produce training data for fast policies. Finetuning a VLA on the agent's successful rollouts in simulation raises its real-robot success rate from 13% to 30% while running 9x faster than the agent.

**Key findings**

- **Finding**: Raiden 发布九个双臂任务、每任务 200 条遥操作演示的基准，并在 3,150 次真实 rollout 上验证孪生评测：逐任务 Pearson r 均值 0.82（ID）与 0.86（OOD），五策略排名与真实一致。
- **Inference**: 无需仿真微调或协同训练，调好的数字孪生即可在真实评测前筛选有前景的策略，并让慢 agent 的成功 rollout 经仿真为快速策略生成训练数据。
- **Recommendation**: 搭建双臂数据采集与评测时，可复用开放孪生与统一初始条件设计，并可用 agent 仿真成功轨迹微调 VLA 以提高真机成功率。

**Key figures**

*Result - Real and simulated evaluation share the same initial conditions, placed inside the demonstrated object positions (ID) or deliberately outside them (OOD). Initial conditions of ToastBread (top) and PlaceTeaBagInTeapot (bottom) on a real phot*

![Raiden: Multi-Modal Data Collection and Digital-Twin Policy Evaluation for Bimanual YAMs - result](res/2612.36361_result.png)

**Why this ranks #27**: 开源双臂 YAM 数据采集与数字孪生评测工具链 Raiden/Raiden-Sim，含九个双臂任务各 200 条遥操作演示；共 3,150 次真实 rollout 与同初始条件仿真对照，逐任务 Pearson r 均值 0.82（分布内）与 0.86（分布外），且评测排名与真机一致。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- world_embodied axis final count: 27
- Wild-cards in this axis: 0
- Figure assets: 2026-12-23/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-23_world_embodied_entry.md`.
