# Mine Arxiv Daily Digest - 2026-12-17 (具身智能与世界模型 Axis, 29 papers)

**Generated**: 2026-12-17 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-16 (announced 2026-12-17 01:00 UTC)

**Batch window**: 2026-12-10T19:00:00Z .. 2026-12-16T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: world_embodied (29 papers, base 18, cap 35)

**Directions**: world_model (8), embodied (21)

**Selection**: 29 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 世界模型、学习型模拟器与具身智能，含移动操作、人形控制、触觉反射、VLA 策略与真机部署

**Wild-card**: 0 篇 —— world_model 67 篇、embodied 255 篇够格候选都远超本轴 29 个席位，名额全部由同轴内更靠前的论文占满，没有启用任何补位名额。

本轴 29 篇 vs 基准 18，超基准 11：world_model 8 篇（基准 7，超 1）、embodied 21 篇（基准 11，超 10）。world_model 的 1 篇 rel≥9 与 embodied 的 15 篇 rel≥9 全部入选，多出的 11 个名额来自其他轴让出——本轮 aigc_3d 让出 11 个、llm_mllm 让 10 个、duplex_speech 让 4 个，由 rl（+14）与本轴（+11）吸收，全轴没有 rel≥9 落选，未撞到轴上限 35。

---

## 世界模型与学习型模拟器 · `world_model` (8 papers)

8 篇继续推长时间与评测可靠性。EtherWM 用 33B MiniMax-H3 加 Motion Tower 做 110 秒机器人世界模型，末段 90–110 秒 PSNR 20.2 dB 高于 MiniWorld 17.6，真机候选轨迹 rerank 成功率 +25 个百分点；OLM 用 JEPA 学 PDE 算子潜空间，覆盖 30 类方程、误差校正到 10^-11；TwinTrial 在 419 次 Franka DROID 真机试验上揭示动作条件世界模型的策略评估相关不等于一致（τ=1 却有 46% 判定错误）；TP-WM 用短程世界模型想象中间子目标，平均成功率 70.3% 对 55.1%。

### 1. EtherWM: Large Video Models for Minute-Long Robot World Modeling

**arXiv**: [2612.26939](https://arxiv.org/abs/2612.26939) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, robot-world-model, video-diffusion, flow-matching, long-horizon, action-conditioning, THU | **Categories**: cs.AI, cs.RO | **Pages**: 24

**Authors**: Shiqin Nie; Junyu Wu; Youyi Kou; Xiang Liu; Brian Qiu; Yinchen Tian; Baohua Yin; Jiajun Liu; Jingheng Ma; Shiji Zhou; Guocai Yao; Zhiwei Yu

**Affiliation**: THU; HUST; CityUHK (DG); BJTU; UCAS

**Abstract**

> Adapting large video models to robot world modeling requires action following and interaction consistency to persist over minutes. We present EtherWM, which adapts 33B MiniMax-H3 through explicit transition prediction and learned flow correction. A lightweight Motion Tower forecasts latent state changes from visual history and execution trajectories. Transition disagreement with H3's clean-video estimate yields an analytic denoising correction with learned strength. Corrected flow matching jointly trains the Motion Tower, correction gate, and H3 adapters while keeping the backbone frozen. Shared short-term references, a long-term archive, and generated-prefix training sustain this process across autoregressive chunks. On 200 held-out DROID and AgiBot episodes covering 110 seconds, EtherWM reaches 20.2 dB PSNR in the final 90-110-second window versus 17.6 for MiniWorld. Across 8,654 episodes, Trajectory Accuracy is 61.02 under cross-episode transfer versus 63.51 under matched pairing. EtherWM leads on five of seven WorldArena metrics and achieves a single-view score of 81.79 on WorldOracle-Core (AgiBot G2), the highest reported among 18 entries. Real-robot candidate-trajectory reranking with the same $π_{0.5}$ policy improves success over MiniWorld by 25 percentage points on both cloth placement and tabletop cleanup.

**Key findings**

- **Finding**: 在 200 个 DROID 与 AgiBot 留出 episode 上覆盖 110 秒，EtherWM 在末段 90-110 秒窗口 PSNR 达 20.2 dB，高于 MiniWorld 的 17.6 dB。
- **Inference**: 冻结 33B 视频主干配合轻量 Motion Tower 的显式转移预测与流校正，足以支撑分钟级自回归滚动而不必微调整个骨干。
- **Recommendation**: 做长时程机器人视频预测时可复现其短时参考与长期归档记忆、生成前缀训练配方，并注意跨 episode 动作迁移下 Trajectory Accuracy 从 63.51 降到 61.02 的落差。

**Key figures**

*Framework - EtherWM overview. (a) Action-conditioned latent transitions guide the denoising velocity of frozen 33B H3 with trainable LoRA. (b) Long-horizon predictions and interaction close-ups. (c) Act*

![EtherWM: Large Video Models for Minute-Long Robot World Modeling - framework](res/2612.26939_framework.png)

*Result - EtherWM overview. Once per continuation chunk, the Motion Tower predicts latent increments from history, execution trajectories, and H1/H2 memory. At each denoising step, disagreement with H*

![EtherWM: Large Video Models for Minute-Long Robot World Modeling - result](res/2612.26939_result.png)

**Why this ranks #1**: 把 33B MiniMax-H3 冻结主干加 LoRA 适配为分钟级机器人世界模型，用轻量 Motion Tower 预测潜状态转移并以解析去噪校正修正流匹配；末段 90-110 秒窗口 PSNR 达 20.2 dB（MiniWorld 17.6），真机候选轨迹重排成功率较 MiniWorld 高 25 个百分点。

---

### 2. Operator Language Model: a world model of PDEs with the precision of numerical solvers

**arXiv**: [2612.22806](https://arxiv.org/abs/2612.22806) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, pde-world-model, jepa, predictor-corrector, operator-learning, neural-simulator, Division of Applied Mathematics | **Categories**: cs.AI, cs.LG, math.NA, physics.comp-ph | **Pages**: 83

**Authors**: Juan Diego Toscano; Qile Jiang; George Em Karniadakis

**Affiliation**: Division of Applied Mathematics, Brown University

**Abstract**

> Partial differential equations (PDEs) express the laws of nature, which reach us in many forms: written descriptions, sparse measurements, and example solutions. Obtaining PDE solutions from these forms requires experts or large language models (LLMs) to write dedicated code for every problem, a costly and error-prone process. Here we introduce the operator language model (OLM), a world model of PDEs that obtains solutions across 30 families of equations directly from written descriptions, sparse measurements, or a few examples. Trained under a joint-embedding predictive architecture (JEPA), OLM learns an operator latent space that organizes itself by the characteristics of the equations without any labels. Since this space identifies the governing equation of each problem, OLM operates as a predictor-corrector: it returns a fast prediction, which a classical solver then corrects by imposing the identified equation, lowering the error from a few percent to as low as $10^{-11}$. This scheme can be read as a Bayesian update, in which the operator latent space is the prior over PDEs and the solver gives the posterior. As a result, OLM reaches solver precision at a small fraction of the time and cost of frontier LLM agents, identifies the equation even when it changes in time, recovers coupled fields that were never observed, and reconstructs experimental flows, from the wake of a cylinder to the motion of cerebrospinal fluid in the brain of a living mouse. These results suggest that AI for the physical world should embed its equations rather than only describe them, combining the reliability of numerical solvers with the accessibility of written descriptions and measurements.

**Key findings**

- **Finding**: OLM 在 30 类方程上仅凭书面描述、稀疏测量或少量样例即可求解，经经典求解器校正后误差从百分之几降至最低 10^-11。
- **Inference**: 联合嵌入预测架构学到的算子潜空间自发按方程特征与边界组织，可读作对 PDE 的先验、数值求解器给出后验的贝叶斯更新。
- **Recommendation**: 需要跨方程族泛化求解物理场时，可优先考虑「神经快速预测 + 方程识别 + 经典求解器校正」的混合路线，而非让 LLM 为每个问题单独写求解代码。

**Key figures**

*Result - The latent space organizes the problems by boundaries, equations and coefficients. Principal components of the latent space of the 1D expert, one point per training operator. (A) The 19 fami*

![Operator Language Model: a world model of PDEs with the precision of numerical solvers - result](res/2612.22806_result.png)

**Why this ranks #2**: 在联合嵌入预测架构下把 30 类偏微分方程组织进统一算子潜空间，充当 PDE 世界模型：直接由文字描述、稀疏测量或少量样例给出快速预测，再由经典求解器按识别出的方程校正，误差从百分之几降到最低 10^-11。

---

### 3. Correlation Is Not Agreement: Rethinking World Models as Robot Policy Evaluators

**arXiv**: [2612.26425](https://arxiv.org/abs/2612.26425) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-model-evaluation, robot-policy, video-world-model, policy-evaluation, benchmark, Zhejiang University | **Categories**: cs.CV, cs.RO | **Pages**: 25

**Authors**: Qin Zhao; Haobo Li; Yanhong Zeng; Xinyang Wang; Zeyu Lou; Yujun Shen; Bo Dai

**Affiliation**: Zhejiang University; Ant Group; Shanghai Jiao Tong University; Nanjing University; The University of Hong Kong

**Abstract**

> Action-conditioned world models are increasingly used to evaluate robot policies without real rollouts, and recent systems report near-perfect correlation between imagined and real success rates. Yet prior work scores open-loop replay by video fidelity and closed-loop rollouts by aggregate correlation, leaving unclear whether individual verdicts agree with the real robot and which imagined rollouts can be trusted. We introduce TwinTrial, a paired protocol on a Franka DROID setup in which open-loop replay and closed-loop rollouts start from the initial frames of the same 419 real trials of three policies and are scored by one judge calibrated on real video (97.1% agreement with human labels). To study what makes such an evaluator reliable, we design Ego-100k, a world model pretrained on egocentric human video that needs no camera calibration. With its controlled variants and Ctrl-World as an external reference, it separates the effects of human-video pretraining, post-training length, and real policy rollouts. We find that correlation is not agreement: a world model can rank policies in the exact real order ($τ=1$) while getting 46% of its verdicts wrong and underestimating success rates by 43 points. Even on measured motion, world models reproduce only 39-61% of real verdicts, and almost all errors are real successes rendered as clean failures, contrary to the optimism reported in prior work. In closed loop, agreement is only 48-52%, well below the 71% between repeated real trials. Human-video pretraining and longer post-training reduce these false failures, and real policy rollouts improve agreement in the setting they come from. Finally, single-rollout trust signals catch degraded videos and hesitant verdicts but miss the clean false failures on which the judge is most confident, so they must be validated against real outcomes for each world model.

**Key findings**

- **Finding**: 在 419 个真实试次上，世界模型可把三种策略排出与真机完全相同的顺序（τ=1），但 46% 的单条判定错误、成功率低估 43 个百分点；判据是经真实视频校准、与人工标签 97.1% 一致的评审器。
- **Inference**: 聚合相关系数不能代表逐条判定一致性，闭环一致率 48-52% 明显低于真机重复实验间 71% 的水平，且错误几乎都是把真实成功渲染成干净的失败，与此前报告的乐观结论相反。
- **Recommendation**: 把世界模型当作策略评估器时应采用 TwinTrial 式配对协议，并用真实结果逐模型校验单次 rollout 的信任信号，因为它会漏掉评审器最自信的干净假失败。

**Key figures**

*Framework - A world model can rank policies correctly while disagreeing with many individual verdicts. Open-loop replay on our robot. (a) A real trial of placing the green block in the white plate succe*

![Correlation Is Not Agreement: Rethinking World Models as Robot Policy Evaluators - framework](res/2612.26425_framework.png)

*Result - The world model under study. (a) Pretraining on egocentric human video (Stage 1) and post-training on one robot (Stage 2). Human and robot motion share the slots of a unified action represen*

![Correlation Is Not Agreement: Rethinking World Models as Robot Policy Evaluators - result](res/2612.26425_result.png)

**Why this ranks #3**: 在 Franka DROID 的 419 个真实试次上建立成对评测协议 TwinTrial，并设计基于第一视角人类视频预训练、无需相机标定的世界模型 Ego-100k；结果显示排序相关不等于逐条一致：策略排序完全正确（τ=1）时仍有 46% 的判定错误、成功率低估 43 个百分点，闭环一致率仅 48-52%。

---

### 4. Planning Far by Imagining Near: Long-Horizon Control with Short-Horizon World Models

**arXiv**: [2612.20149](https://arxiv.org/abs/2612.20149) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-model, long-horizon-planning, diffusion-prior, subgoal, visual-planning, Rutgers University | **Categories**: cs.RO | **Pages**: 16

**Authors**: Shilong Xiang; Kevin Zhang; Zirui Zhang; Yibin Wang; Ruoshi Liu; Chengzhi Mao

**Affiliation**: Rutgers University; University of Maryland

**Abstract**

> We introduce Trajectory Prior World Model (TP-WM), a framework that learns which intermediate visual goals to pursue. Long-horizon planning with world models is expensive and error-prone, while short-horizon planning can miss the steps needed to reach distant goals. Instead of predicting an entire trajectory, our approach learns a denoising prior that imagines an intermediate subgoal and future keyframes from the current observation and goal image. The same prior serves two purposes. During training, it improves the visual representations learned by an action-conditioned world model. During execution, it proposes subgoals that guide short-horizon action planning. By repeatedly updating these subgoals from new observations, the model can plan toward distant goals without knowing how long the task will take. Experiments across three navigation and manipulation benchmarks show 70.3% average success, compared with 55.1% for the strongest baseline. With only four to five demonstrations per task, our approach achieves 59.5-75.6% success on two full-episode manipulation benchmarks, substantially outperforming goal-conditioned behavior cloning (35.6-35.7%). Although the model is never shown recovery examples during adaptation, we observe it regrasping an object dropped during execution. These results suggest that learning to imagine intermediate goals can enable long-horizon behavior from short-horizon world models.

**Key findings**

- **Finding**: 在三个导航与操作基准上 TP-WM 平均成功率 70.3%，最强基线 55.1%；每任务仅 4-5 条示范时两个全 episode 操作基准成功率达 59.5-75.6%，目标条件行为克隆仅 35.6-35.7%。
- **Inference**: 同一去噪先验在训练时改善世界模型表征、执行时反复从新观测更新子目标，使短时程世界模型无需预知任务时长也能完成长时程规划。
- **Recommendation**: 面对长时程视觉目标条件任务可借鉴其「想象近处子目标、反复更新」的做法，并注意论文观察到未给恢复示例时模型会自发重抓取掉落的物体。

**Key figures**

*Framework - From short-horizon prediction to full-episode robot manipulation. TP-WM jointly learns a world model and a trajectory diffusion prior: denoising the trajectory between a start and goal train*

![Planning Far by Imagining Near: Long-Horizon Control with Short-Horizon World Models - framework](res/2612.20149_framework.png)

*Result - Architecture of TP- WM. Given the current obser- vation ot and a goal observa- tion og, the trajectory prior Gϕ denoises a short-horizon sub- goal ˆxt+h jointly with relative keyframes ˆxt+r*

![Planning Far by Imagining Near: Long-Horizon Control with Short-Horizon World Models - result](res/2612.20149_result.png)

**Why this ranks #4**: 提出轨迹先验世界模型 TP-WM，用去噪先验想象中间子目标与未来关键帧来引导短时程世界模型规划；三个导航与操作基准平均成功率 70.3%（最强基线 55.1%），每任务仅 4-5 条示范时全 episode 操作成功率达 59.5-75.6%，远超目标条件行为克隆的 35.6-35.7%。

---

### 5. Contact-Aware Neural Reduced Dynamics for Robot Policy Learning

**arXiv**: [2612.21354](https://arxiv.org/abs/2612.21354) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, neural-reduced-dynamics, contact-modeling, learned-simulator, sim-to-real, policy-learning, Mechanical Engineering | **Categories**: cs.AI, cs.RO | **Pages**: 20

**Authors**: Harry Zhang; Hongyu Wang; Kyle Arron Sha; Hanwen Wang; Yourong Zang; Dan Negrut

**Affiliation**: Department of Mechanical Engineering, University of Wisconsin-Madison; Department of Electrical and Computer Engineering, University of Wisconsin-Madison; Department of Computer Sciences, University of Wisconsin-Madison; Department of Mathematics, University of Wisconsin-Madison

**Abstract**

> Robot policies can exploit errors in how learned simulators predict contact. We present a contact-aware neural reduced dynamics (NRD) model that follows the structure of a numerical contact solver. One network predicts each body's free motion, a second identifies pairs in contact, and a third predicts a velocity correction for each active pair. We distill a source simulator into this reduced-state model, freeze it for parallel policy training on one GPU, and evaluate policies in the source simulator or on real robots. Across six systems, we compare one- and three-network models with similar parameter counts using Transformers or multilayer perceptrons (MLPs). In 4,800 simulated pool shots, we measured the pre-impact drift of a stationary ball. The drift matched the direction of the subsequent deflection in 83-84% of shots with single networks and in 50% with three networks. Both three-network models had a median pre-impact position error of 0.0004 mm. State-based pick-and-place policies trained in the three-Transformer NRD solved 251-253 of 256 MuJoCo development tasks. The best single-network baseline solved about 30 tasks, and the best three-MLP baseline solved 5. For humanoid walking, a single Transformer had lower open-loop prediction error than three. A vision policy trained on NRD-rendered images placed a cube in 36 of 50 trials on a real robot arm. We fine-tuned four quadruped policies in NRD models fitted to data from two simulators. When commanded to move sideways at 0.5 m/s, a real Go2 quadruped crossed 1.2 m of sand in 2.4-5.3 s with these policies, compared with 5.8-7.2 s with the base policy.

**Key findings**

- **Finding**: 三网络 NRD 在 4,800 次模拟台球杆击球中预碰撞漂移方向与后续偏折一致率为 50%（单网络 83-84%），但中位预碰撞位置误差 0.0004 mm；状态策略解出 256 个 MuJoCo 开发任务中的 251-253 个，单网络基线约 30 个、三 MLP 基线 5 个。
- **Inference**: 把接触作为显式约化变量预测具有更强结构归纳偏置，可避免策略利用接触预测误差；而方向一致率并非越高越好，单网络在人形行走开环误差上反而更低。
- **Recommendation**: 需要并行训练接触敏感操作策略时，可用该 NRD 蒸馏源仿真器并在单 GPU 上冻结做并行策略训练；在沙地四足实验中命令 0.5 m/s 横移，1.2 m 沙地耗时从基线 5.8-7.2 秒降到 2.4-5.3 秒。

**Key figures**

*Framework - Contact-aware NRD. Top: one NRD step and the two policy-learning paths. Bottom, upper row, Go2 on sand: the Chrono CRM image, the NRD worlds, and the video frame show the released policy, fi*

![Contact-Aware Neural Reduced Dynamics for Robot Policy Learning - framework](res/2612.21354_framework.png)

**Why this ranks #5**: 按数值接触求解器结构设计三网络（自由运动 / 接触识别 / 速度修正）接触感知神经约化动力学模型并从源仿真器蒸馏；三网络模型在 4,800 次开球中预碰撞位置误差中位数 0.0004 mm，256 个 MuJoCo 开发任务解出 251-253 个（单网络基线约 30 个），真机视觉策略 50 次成功 36 次。

---

### 6. GaLaDrive: An Efficient World-Action Model in Semantic Gaussian Latent Space

**arXiv**: [2612.22137](https://arxiv.org/abs/2612.22137) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-action-model, autonomous-driving, gaussian-splatting, latent-space, planning, University of Tokyo | **Categories**: cs.CV | **Pages**: 16

**Authors**: Sibing Yang; Haoang Lu; Zhenye Wang; Junnan Qi; Jianbo Zhao; Jie Cheng

**Affiliation**: The University of Tokyo; Xi'an Jiaotong University; Yinwang Intelligent Technologies Co., Ltd.; Peking University

**Abstract**

> World-action models (WAMs) support predictive planning for autonomous driving by jointly learning future world states and driving actions. Most existing WAMs build on video generation models, which must capture both scene dynamics and visual appearance. These methods typically rely on large pretrained video generation models, resulting in high parameter counts and inference costs. We therefore ask whether a compact 3D semantic scene representation can provide more direct information about world dynamics for planning, without making visual appearance the prediction target. We propose GaLaDrive, an efficient WAM that models world dynamics in semantic Gaussian latent space. GaLaDrive first fuses multi-view camera observations into a unified 3D semantic Gaussian scene. An autoencoder then compresses this scene into a compact latent representation. A Mixture-of-Transformers architecture connects world and action experts through world-to-action attention. With 421M online parameters, GaLaDrive achieves 90.0 and 36.7 EPDMS on NAVSIM v2 Navtest and Navhard, respectively. These results show that compact semantic Gaussian latents can provide useful predictive information for driving, offering a lightweight and efficient alternative to video-based world-action modeling.

**Key findings**

- **Finding**: GaLaDrive 以 421M 在线参数在 NAVSIM v2 Navtest 与 Navhard 上分别取得 90.0 与 36.7 EPDMS。
- **Inference**: 在语义高斯潜空间建模世界动态、不把视觉外观作为预测目标，可在参数与推理开销远低于视频生成式世界-动作模型的前提下保留规划所需信息。
- **Recommendation**: 预算受限的自动驾驶世界-动作模型可优先尝试语义高斯潜空间与 world-to-action 注意力结构，而非继续放大视频生成骨干。

**Key figures**

*Framework - Efficient world–action modeling with semantic Gaussian latents. (a) A video-latent WAM with front-view input and GaL- aDrive with multi-view input. GaLaDrive fuses and compresses the scene b*

![GaLaDrive: An Efficient World-Action Model in Semantic Gaussian Latent Space - framework](res/2612.22137_framework.png)

*Result - Overview of GaLaDrive. Gaussian Perception fuses surround-view images into a 3D semantic Gaussian scene, which GaussianAE compresses into a compact latent representation. WorldDiT predicts f*

![GaLaDrive: An Efficient World-Action Model in Semantic Gaussian Latent Space - result](res/2612.22137_result.png)

**Why this ranks #6**: 把多视角相机观测融合为统一 3D 语义高斯场景并用自编码器压成紧凑潜表示，再用 Mixture-of-Transformers 经世界到动作注意力连接世界与动作专家；在线参数仅 421M，在 NAVSIM v2 的 Navtest 与 Navhard 上取得 90.0 与 36.7 EPDMS。

---

### 7. Drift-JEPA: Drift-Aware Joint-Embedding Predictive World Models for Long-Horizon Visual Planning

**arXiv**: [2612.22331](https://arxiv.org/abs/2612.22331) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, jepa, latent-world-model, long-horizon-planning, autoregressive-drift, visual-planning, Hong Kong University of Science and | **Categories**: cs.RO | **Pages**: 8

**Authors**: Menghao Yin; Jiaju Yin; Ke Zhang; Kangye Ji; Zhenhui Zhang; Taoguang Dai; Xiyue Dong; Renjing Xu

**Affiliation**: The Hong Kong University of Science and Technology (Guangzhou); Tsinghua University

**Abstract**

> Action-conditioned latent world models enable visual planning without pixel reconstruction, but their long-horizon predictions suffer from a mismatch between training and autoregressive inference. The predictor is trained on clean encoder features and must then consume its own increasingly drifted predictions during planning. This mismatch causes errors to accumulate throughout autoregressive rollouts, preventing accurate prediction of distant future states. To address this problem, we present Drift-JEPA, a drift-aware latent world model for robust long-horizon prediction. Drift-JEPA combines a drift experience pool that captures model-specific self-conditioning drift with a drift risk estimator that identifies state-dependent vulnerabilities from the current context and actions. The recovery training built on these two components further teaches the predictor to forecast future states from observations affected by autoregressive drift, thereby reducing cumulative error during long-horizon autoregressive inference and improving future-prediction accuracy. As a result, Drift-JEPA substantially improves inference-time planning success across six goal-conditioned navigation and manipulation tasks while retaining the same planner and adding no inference-time module.

**Key findings**

- **Finding**: 在 MetaWorld、Push-T 与 Wall 六个任务上 Drift-JEPA 平均规划成功率 69.9%，分别超出 JEPA-WM 和 DINO-WM 22.2 与 29.2 个百分点；四个 MetaWorld 操作任务平均 65.2%，对比 34.4% 与 28.6%。
- **Inference**: 把自回归漂移建模为按 horizon 检索的风险与恢复训练，可在不增加推理模块、规划器不变的情况下显著缓解长时程误差累积。
- **Recommendation**: 使用潜世界模型做长时程 CEM 规划时值得采用该漂移感知后训练：在 MetaWorld 上仅需 2 个 epoch，而基线训练 50 个 epoch（仅为后者的 4%）。

**Key figures**

*Framework - Difference between Drift-JEPA and DINO/JEPA- WM. With the additional learnable drift risk estimator mod-*

![Drift-JEPA: Drift-Aware Joint-Embedding Predictive World Models for Long-Horizon Visual Planning - framework](res/2612.22331_framework.png)

*Result - Overview of Drift-JEPA. In both training phases (black arrows), the frozen encoder maps observations to latent representations and the action-conditioned predictor forecasts the next observa*

![Drift-JEPA: Drift-Aware Joint-Embedding Predictive World Models for Long-Horizon Visual Planning - result](res/2612.22331_result.png)

**Why this ranks #7**: 针对潜世界模型训练用干净编码特征、推理却要自回归消化自身漂移预测的错配，提出漂移经验池与漂移风险估计器并做恢复训练；六个导航与操作任务平均规划成功率 69.9%，高出 JEPA-WM 22.2、DINO-WM 29.2 个百分点。

---

### 8. 360°-JEPA: Latent Prediction Is All You Need

**arXiv**: [2612.22573](https://arxiv.org/abs/2612.22573) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, jepa, panoramic-vision, latent-prediction, representation-learning, self-supervised, Wuhan University | **Categories**: cs.AI, cs.CV | **Pages**: 44

**Authors**: Yao Zhang; Shijie Lian; Bin Yu; Haishan Liu; Changti Wu; Hang Phung; Zheng Hu; Ruoqi Yang; Tao Luo; Kai Hu; Yichao Du; Zhirui Zhang

**Affiliation**: Wuhan University; Zhongguancun Academy; Huazhong University of Science and Technology; Harbin Institute of Technology; Nanjing University

**Abstract**

> Can plain pretrained visual encoders master $360^\circ$ panoramic geometry through latent prediction alone? On a sphere, 3D camera rotation neither occludes surfaces nor depends on scene depth: every viewing direction retains its physical identity while undergoing nonlinear deformation on the 2D equirectangular grid. Exploiting this exact ray correspondence, $360^\circ$-JEPA adapts unmodified visual encoders to unlabeled panoramas via a remarkably simple objective---predicting momentum-teacher representations along aligned physical rays, instantiated as either continuous embeddings or learned prototype distributions. One pass over 85k panoramas takes just 1.5 GPU-hours, leaves deployment inference cost unchanged, and more than doubles polar semantic retention while boosting depth accuracy by over 10 points on DINOv3-L. Disentangling target form from coordinate transport reveals that predicting already visible rays across rotated frames drives most of the gain by directly suppressing projection-induced feature drift. Without task priors or architectural customization, the same recipe improves rotated segmentation across 15 of 16 diverse pretrained backbones---and even upgrades task-distilled panoramic encoders---while scaling monotonically across six DINOv3 capacities from 21M to 6.7B parameters to reach 54.98 upright and 54.49 rotated mIoU, virtually closing the orientation gap. Finally, we introduce 360RepBench, evaluating frozen representations across 14 perception, geometric, and restoration tracks powered by our 30,000-pair PanoEnhance-10K dataset.

**Key findings**

- **Finding**: 360°-JEPA 在 85k 张全景上单遍训练仅耗 1.5 GPU 小时；DINOv3-L 深度精度提升超过 10 分，15/16 个预训练骨干旋转分割改善，最大的 DINOv3（6.7B）达 54.98 直立与 54.49 旋转 mIoU，几乎消除朝向差距。
- **Inference**: 增益主因是在旋转帧之间预测已经可见的射线对应表示、直接抑制投影引起的特征漂移，而非依赖球面算子、像素重建或任务伪标签。
- **Recommendation**: 做全景/全向视觉表示时可直接套用该射线对齐潜预测目标，并用其发布的 360RepBench（14 条感知、几何与复原评测赛道，基于 30,000 对 PanoEnhance-10K 数据）评测冻结表征。

**Key figures**

*Framework - 360°-JEPA: Learning general-purpose panoramic representations through ray-aligned latent prediction. By predicting latent representations at corresponding physical rays, 360°-JEPA adapts pretr*

![360°-JEPA: Latent Prediction Is All You Need - framework](res/2612.22573_framework.png)

*Result - Predictive task design on the sphere. (a) Context support Ω𝐶specifies which physical directions are observed, either as distributed blocks or contiguous caps. (b) Target support Ω𝑇distinguishe*

![360°-JEPA: Latent Prediction Is All You Need - result](res/2612.22573_result.png)

**Why this ranks #8**: 利用球面相机旋转不遮挡、射线精确对应的性质，仅以沿对齐物理射线的潜预测目标让未改动的预训练编码器适配无标注全景；85k 张全景单遍训练仅 1.5 GPU 小时，DINOv3-L 深度精度提升超 10 分，16 个预训练骨干中 15 个在旋转分割上受益。

---

## 具身智能与机器人学习 · `embodied` (21 papers)

21 篇里跨本体数据、世界动作模型与真机零样本最密。WAIM 用约 7,000 小时跨具身示教，无基准后训练就在 LIBERO、RoboTwin 2.0、RoboColiseum 达 SOTA，真机超 π0.5 10.84 个百分点；Web-VLA 从 150 万小时网络视频蒸出 8.5 万小时动作监督，RoboTwin 2.0 C2R 76.22% 居首；STAR 用 0.59M 参数在 LIBERO 达 96.45%、击败全部统一 7B VLA；ProBE 无需演示把 UR10e 真机从 54.2% 提到 92.4%；MATCHA 在 Unitree G1 上 28/30 对 14。

### 9. WAIM: Scaling Cross-Embodiment Manipulation with World Action Image Models

**arXiv**: [2612.26898](https://arxiv.org/abs/2612.26898) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, world-action-model, cross-embodiment, manipulation, video-diffusion, mixture-of-transformers, National University of Defense Technology | **Categories**: cs.RO | **Pages**: 19

**Authors**: Xuan Lv; Yuhang Huang; Junyan Xu; Yijie Tang; Zhiyuan Yu; Zhinan Yu; Shilong Zou; Jiazhao Zhang; Xinwang Liu; Wei Chen; Renjiao Yi; Chenyang Zhu

**Affiliation**: National University of Defense Technology; Wuhan University; Beijing Humanoid Robot Innovation Center; CFCS, Peking University; Shenzhen University

**Abstract**

> Learning from experience collected across embodiments can improve manipulation capabilities and reduce the need to demonstrate every skill on each platform. Video-based World Action Models (WAMs) pursue this goal through joint observation and action prediction, with action representations shaping both cross-robot knowledge sharing and the use of pretrained video priors. We present World Action Image Models (WAIM), which render end-effector poses and gripper states as action-image sequences. A consistent rendering convention provides a common motion target across embodiments, while placing motion in the same visual domain as future observations provides a route for applying pretrained dynamics priors. WAIM jointly predicts action images and future RGB observations with a pretrained video diffusion backbone. Within a jointly trained Mixture-of-Transformers architecture, lightweight embodiment-specific decoders read shared visual features to generate numerical actions. WAIM benefits from additional cross-embodiment demonstrations with target-embodiment action-labeled data held fixed, and transfers skills to target-robot tasks demonstrated only by other robots. Trained on around 7,000 hours of cross-embodiment demonstrations, a single model achieves state-of-the-art performance on LIBERO, LIBERO-Plus, RoboTwin 2.0, and RoboColiseum without benchmark-specific post-training. Across three real-world tasks on Franka and AgiBot G2, one jointly trained WAIM model outperforms the separately trained $π_{0.5}$ by 10.84 percentage points in average success rate.

**Key findings**

- **Finding**: 约 7,000 小时跨具身示范训练的单个 WAIM 在 LIBERO、LIBERO-Plus、RoboTwin 2.0 与 RoboColiseum 上无需基准专属后训练即达 SOTA；Franka 与 AgiBot G2 上三个真机任务平均成功率比单独训练的 π0.5 高 10.84 个百分点。
- **Inference**: 统一的动作图像渲染约定让动作成为跨具身共享的运动目标，同时与未来观测同处视觉域使预训练视频动力学先验可直接复用。
- **Recommendation**: 跨机器人平台整合数据时可优先考虑动作图像这种共享视觉动作空间，并用各具身专用解码器从共享视觉特征读出数值动作。

**Key figures**

*Framework - Illustration of WAIM. Unlike conventional WAMs, which predict future observations and embodiment-specific numerical actions in separate spaces, WAIM predicts action images as a shared visual*

![WAIM: Scaling Cross-Embodiment Manipulation with World Action Image Models - framework](res/2612.26898_framework.png)

*Result - Overview of WAIM. A shared video branch jointly predicts future RGB observation sequences and action-image sequences representing end-effector trajectories and gripper states. Each embodimen*

![WAIM: Scaling Cross-Embodiment Manipulation with World Action Image Models - result](res/2612.26898_result.png)

**Why this ranks #9**: 把末端执行器位姿与夹爪状态渲染为动作图像序列，与未来 RGB 观测在同一视觉域由预训练视频扩散骨干联合预测，并用 Mixture-of-Transformers 让共享视觉分支配各具身轻量解码器；约 7,000 小时跨具身示范训练后，单模型在 LIBERO、LIBERO-Plus、RoboTwin 2.0、RoboColiseum 上无需基准专属后训练即达 SOTA，真机三任务平均成功率比单独训练的 π0.5 高 10.84 个百分点。

---

### 10. CoMaR: Collecting Contact Map Representation for Cross-Embodiment Dexterous Manipulation

**arXiv**: [2612.22294](https://arxiv.org/abs/2612.22294) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, dexterous-manipulation, contact-representation, wearable-sensing, cross-embodiment, data-collection, BrainCo | **Categories**: cs.RO | **Pages**: 6

**Authors**: Jia Zuo; Tianhao Long; Yuyang Cai; Shiqi Pan; Junyi Chen; Jitong Li; Bo Huang; Jiazheng Liao; Meiqiang Shi; Zhengpeng Zhai; Wenjun Chen; Wensheng Wang

**Affiliation**: BrainCo

**Abstract**

> Morphological differences across human and robot hands break motion-centric transfer of dexterous demonstrations: copying joint angles misplaces contacts, while matching fingertips ignores the rest of the hand. Since hands act on objects only through surface contact, we introduce CoMaR (Contact Map Representation), a morphology-agnostic interface encoding timed 3D contact positions, normals, and forces (t, p, n, f) in the head-camera frame. To capture CoMaR with high fidelity, broad capability, and high efficiency simultaneously, we build a wearable system rigidly mounting 241 full-finger taxels per hand onto a 21-joint lateral exoskeleton on a single clock. On a unified benchmark across these three axes, it achieves 5.26 mm contact-point error (vs. 19.82 mm for egocentric video), 98.5% success over 75 tasks (vs. 99.6% bare-hand), and 4.4$\times$ faster collection than teleoperation (4.6 vs. 20.5 h per 1,000 successes). We open-source $\approx$100 h of CoMaR data (104 tasks, $\approx$18,000 demonstrations), whose non-fingertip load (22%/35%) and grasp-side asymmetry inform future dexterous hand design.

**Key findings**

- **Finding**: 可穿戴系统每手刚性安装 241 个全指触觉单元于 21 关节外骨骼并共用时钟，接触点误差 5.26 mm（第一视角视频 19.82 mm），75 项任务成功率 98.5%（裸手 99.6%），每 1,000 次成功采集 4.6 小时而遥操作为 20.5 小时。
- **Inference**: 由于手只通过表面接触作用于物体，编码带时间戳的 3D 接触位置、法向与力可绕过人手与机器手的形态差异实现动作迁移。
- **Recommendation**: 构建跨形态灵巧操作数据时可直接使用其开源约 100 小时 CoMaR 数据（104 项任务、约 18,000 条示范），并留意非指尖负载占比 22%/35% 与抓握侧不对称性对灵巧手设计的启示。

**Key figures**

*Framework - Overview. Left: wearable capture system. Center: CoMaR (t, pk, nk, fk) in the head-camera frame, benchmarked against egocentric video and teleoperation. Right: contact-driven Real-to-Sim repla*

![CoMaR: Collecting Contact Map Representation for Cross-Embodiment Dexterous Manipulation - framework](res/2612.22294_framework.png)

*Result - Wrist tracker (a–d) and joint encoder (e, f) accuracy. (a–c) Bar test, device and mocap reference on a 500 mm bar: 1 marker cluster, 2 bar, 3 adapter, 4 Vive Tracker 3.0, 5 Quest 3, 6 optical*

![CoMaR: Collecting Contact Map Representation for Cross-Embodiment Dexterous Manipulation - result](res/2612.22294_result.png)

**Why this ranks #10**: 提出形态无关的接触图表示 CoMaR，以头部相机系下带时间的 3D 接触位置、法向与力（t,p,n,f）跨人手与机器手迁移灵巧操作；可穿戴系统每手 241 个全指触觉单元固定在 21 关节外骨骼上，接触点误差 5.26 mm（第一视角视频 19.82 mm），75 项任务成功率 98.5%，每 1,000 次成功采集 4.6 小时对比遥操作 20.5 小时。

---

### 11. LinkAgent 1.0: Bridging Continuous Human-Robot Interaction and Long-Horizon Embodied Task Execution

**arXiv**: [2612.22771](https://arxiv.org/abs/2612.22771) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, embodied-agent, long-horizon-task, human-robot-interaction, multi-agent, voice-interaction, AGIBOT | **Categories**: cs.RO | **Pages**: 22

**Authors**: Fan Bai; Zhe Wang; Yu Gu; Wuyang Li; Junqi Yang; Shuailin Li; Yang Zeng; Linsheng Zhou; Boquan Zheng; Tianze Wang; Yanliang Wang; Xudong Li

**Affiliation**: AGIBOT

**Abstract**

> As robots are deployed at scale in real-world services, they must track evolving requirements from multiple users across interleaved topics and execute long-horizon tasks from environmental feedback. However, speaker switching and interruptions often cause requirements to be misattributed and unfinished topics to be lost, while long-horizon execution demands tracking step dependencies, adapting to mid-task changes, and verifying goal completion. To bridge this gap, we propose LinkAgent 1.0, an embodied multi-agent framework that closes the loop between user interaction and physical execution. Within LinkAgent, an Omni Agent tracks associations across users, topics, and tasks to attribute multi-user requirements, resume interrupted topics, and route follow-up inputs to active tasks. In parallel, a Task Agent organizes long-horizon execution as a hierarchical task graph, dynamically replanning actions from visual observations, task memory, and goal verification while returning execution feedback to guide subsequent dialogue. Regarding voice interaction, LinkAgent scores 79.12% on FDB v3 versus 74.02% for Gemini Live and achieves 85.00% timing recall on RealTalk-CN versus 51.80% for Qwen3.8 Omni Flash Realtime. On voice-based service tasks, LinkAgent averages 58.11% success across $τ^2$-Bench Voice and VitaBench versus 52.14% for the strongest integrated baseline, Qwen-Audio-Agent. On long-horizon embodied tasks in TARSphere-Bench, LinkAgent achieves 31.67% success on Navigate-and-Report and 36.11% on Fetch-and-Deliver, outperforming Codex and OpenClaw and exceeding the 28.89% and 28.33% from PhyAgentOS, the strongest embodied baseline. Finally, real-robot deployments on the AgiBot A3 Ultra humanoid robot in hotel reception and guided tour scenarios demonstrate the feasibility of coordinating continuous interaction with long-horizon execution in practice.

**Key findings**

- **Finding**: LinkAgent 在 FDB v3 上得 79.12%（对比 Gemini Live 的 74.02%）、RealTalk-CN 时序召回 85.00%（对比 51.80%）；在 τ²-Bench Voice 与 VitaBench 上平均成功率 58.11%，最强集成基线 Qwen-Audio-Agent 为 52.14%。
- **Inference**: 通过用户-话题-任务关联把多用户需求归属与长时程执行双向闭环，可减少发言切换与打断造成的需求错配和未完成话题丢失。
- **Recommendation**: 部署服务型具身智能体时应显式维护用户-话题-任务关联层与执行反馈回路；可参考其在 TARSphere-Bench 上 Navigate-and-Report 31.67%、Fetch-and-Deliver 36.11% 的表现及 AgiBot A3 Ultra 真机部署。

**Key figures**

*Framework - Performance overview of LinkAgent 1.0. (a) Continuous human–robot interaction: task success rate on τ 2-Bench Voice, VitaBench, and ServiceFlowBench, and per-user task completion on FDB v3 (*

![LinkAgent 1.0: Bridging Continuous Human-Robot Interaction and Long-Horizon Embodied Task Execution - framework](res/2612.22771_framework.png)

*Result - Overview of the LinkAgent architecture. LinkAgent connects continuous user interaction to skill execution across the Agent, Communication, Runtime, and Backend Layers. In the Agent Layer, th*

![LinkAgent 1.0: Bridging Continuous Human-Robot Interaction and Long-Horizon Embodied Task Execution - result](res/2612.22771_result.png)

**Why this ranks #11**: 具身多智能体框架 LinkAgent 1.0 用 Omni Agent 追踪用户-话题-任务关联并路由多用户需求，用 Task Agent 以分层任务图从视觉观测、任务记忆与目标验证动态重规划；FDB v3 得 79.12%（Gemini Live 74.02%），RealTalk-CN 时序召回 85.00%（Qwen3.8 Omni Flash Realtime 51.80%），τ²-Bench Voice 与 VitaBench 平均成功率 58.11%（Qwen-Audio-Agent 52.14%）。

---

### 12. Playing to Their Strengths: Matching Task Objectives to Humanoid Motion-Tracker Capabilities

**arXiv**: [2612.22832](https://arxiv.org/abs/2612.22832) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, humanoid-control, motion-tracking, tracker-scheduling, long-horizon, sim-to-real, Amazon FAR (Frontier AI & Robotics) | **Categories**: cs.RO | **Pages**: 28

**Authors**: Xialin He; Runpei Dong; Wentao Ni; Saurabh Gupta; Ruihan Yang; C. Karen Liu

**Affiliation**: Amazon FAR (Frontier AI & Robotics); UIUC; UCSD; Stanford University

**Abstract**

> Long-horizon humanoid tasks need diverse capabilities, such as accurate wrist tracking for manipulation, whole-body interaction to carry large objects, and precise foot placement on stairs. Many pretrained motion trackers exist, but each excels at only some. We introduce MATCHA, a scheduler that takes the best of existing trackers to finish a task as the user wants. A user or an LLM agent states what matters as weights over four objectives (world-frame body position, posture, wrist pose, box position and tilt), without naming a tracker. Because handovers between trackers succeed only from suitable states and disturbances can leave the robot behind its reference, MATCHA learns to pick, from the robot's state, which frozen tracker to run and where in the reference to start, rewinding it when the robot lags. On long tasks from clips unused in MATCHA's training, it completes 84.1% in IsaacSim and 68.5% in MuJoCo, 37.6 and 27.7 points above the strongest single tracker, and exceeds three adapted scheduling methods and a hand-written switch told where each activity begins. An LLM agent completes more tasks by stating weights than by picking trackers. On tabletop hand motion in simulation and on a real Unitree G1, the weights steer tracker selection and trade wrist against world-frame accuracy. Rewinding raises completion under strong backward pushes for all six training seeds. On the real G1, MATCHA completes 28 of 30 online runs, against 14 for the hand-written switch.

**Key findings**

- **Finding**: 在训练未使用的长任务片段上 MATCHA 在 IsaacSim 完成 84.1%、MuJoCo 完成 68.5%，分别高出最强单一跟踪器 37.6 与 27.7 个百分点；真机 Unitree G1 上 30 次在线运行完成 28 次，手写切换仅完成 14 次。
- **Inference**: 让用户或 LLM 代理以目标权重而非指定跟踪器来表达意图，并按机器人状态调度和回退参考起点，能把多个各有所长的冻结跟踪器组合成更强的长时程能力；LLM 代理用权重表达也比直接挑跟踪器完成更多任务。
- **Recommendation**: 构建多技能人形控制器时不必重训全能跟踪器，可采用「权重表达目标 + 状态条件调度 + 滞后回退」方案，并在强向后推力下验证回退机制（六个训练种子完成率均提升）。

**Key figures**

*Framework - Temporal composites of four long-horizon motions tracked online on the G1 under MATCHA, which hands control among frozen trackers as the motion changes; path and tag colors mark the tracker in*

![Playing to Their Strengths: Matching Task Objectives to Humanoid Motion-Tracker Capabilities - framework](res/2612.22832_framework.png)

*Result - System overview. (a) Input: reference motion with one-hot weights over the four objectives per segment; the shaded box marks the candidate start frames that (b) scores. (b) Every 0.2 s, MATCHA*

![Playing to Their Strengths: Matching Task Objectives to Humanoid Motion-Tracker Capabilities - result](res/2612.22832_result.png)

**Why this ranks #12**: MATCHA 把用户或 LLM 代理的意图写成四项权重（世界系身体位置、姿态、腕部位姿、箱体位置与倾斜），从机器人状态学习在冻结运动跟踪器之间选择并决定参考起点、滞后时回退；未用于训练的长任务片段上完成率 IsaacSim 84.1%、MuJoCo 68.5%，高出最强单一跟踪器 37.6 与 27.7 个百分点，真机 Unitree G1 在线 30 次完成 28 次（手写切换 14 次）。

---

### 13. CR-Grasp: Dexterous Grasp Optimization via Differentiable Contact Refinement

**arXiv**: [2612.23841](https://arxiv.org/abs/2612.23841) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, dexterous-grasping, contact-refinement, differentiable-optimization, training-free, closed-loop, School of Instrument Science and | **Categories**: cs.RO | **Pages**: 15

**Authors**: Xiangyu Zhang; Zhiyuan Wu; Aiguo Song; Yongqiang Zhao; Xuyang Zhang; Emmanouil Spyrakos-Papastavridis; Jiankang Deng; Shan Luo

**Affiliation**: School of Instrument Science and Engineering, Southeast University; Department of Engineering, King's College London; Imperial College London; Department of Computer Science, University of Oxford

**Abstract**

> Recent dexterous grasp planners can predict diverse grasp poses from visual observations. However, perception errors or object motion can lead to a mismatch between planned grasps and actual hand-object contacts. Existing refinement methods use contact feedback during execution, but they regulate finger closure or contact forces without optimizing the grasp pose, require retraining for different hands and sensor layouts, or are limited to predefined contact features or two-finger grasps. To address these limitations, we propose CR-Grasp, a training-free dexterous grasp optimization framework that refines grasp poses using contact feedback during execution. By fixing the binary contact readings within each refinement iteration, CR-Grasp obtains a differentiable contact-based objective through forward kinematics and optimizes the wrist pose and finger joint angles toward force closure. A closed-loop grasping system then executes the optimized grasp and repeats the optimization with updated contacts. Real-robot experiments show that CR-Grasp improves the average success rate over open-loop execution by 34.7 to 39.3 percentage points across three grasp planners, compared with at most 9.3 for a force-regulation baseline with the same sensing. Without retuning, it raises the average success rate on a second dexterous hand from 55.7% to 90.0%, paving the way for reliable dexterous grasping with binary contact sensing.

**Key findings**

- **Finding**: 真机实验中 CR-Grasp 将三个抓取规划器的平均成功率比开环执行提高 34.7 到 39.3 个百分点，而同传感配置的力调节基线最多 9.3 个百分点；不重新调参直接用于第二只灵巧手时成功率从 55.7% 升到 90.0%。
- **Inference**: 固定二值接触读数后构造可微目标同时优化腕部姿态与手指关节角，比只调节闭合力或接触力更接近力闭合，且无需针对不同手和传感器布局重训。
- **Recommendation**: 已有视觉抓取规划器但接触误差大时，可外挂此类免训练闭环接触细化模块，仅需二值接触传感即可显著提高执行成功率。

**Key figures**

*Framework - Key concept of CR-Grasp, which refines a visually planned grasp using the contacts observed during execution. (Left) The initial grasp g0 from an upstream planner is computed from a noisy poin*

![CR-Grasp: Dexterous Grasp Optimization via Differentiable Contact Refinement - framework](res/2612.23841_framework.png)

**Why this ranks #13**: 免训练灵巧抓取优化框架 CR-Grasp 在执行中固定每轮二值接触读数，经正运动学构造可微接触目标优化腕位姿与手指关节角趋向力闭合；三个抓取规划器上平均成功率比开环执行提高 34.7 至 39.3 个百分点（同传感的力调节基线最多 9.3），免调参换第二只灵巧手从 55.7% 提到 90.0%。

---

### 14. INVAR: Randomization-Invariant Visual Representations for Zero-Shot Sim-to-Real

**arXiv**: [2612.23888](https://arxiv.org/abs/2612.23888) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, sim-to-real, visual-representation, self-distillation, domain-randomization, zero-shot-transfer, Amazon FAR | **Categories**: cs.AI, cs.RO | **Pages**: 26

**Authors**: Sunshine Jiang; Shuo Cheng; Francois Robert Hogan; Matthew Chang; Tingfan Wu; Jitendra Malik; Karen Liu; Nur Muhammad Mahi Shafiullah; Akash Sharma

**Affiliation**: Amazon FAR; Stanford University; UC Berkeley; Georgia Tech

**Abstract**

> Humans know to act consistently across real and simulated environments because they can abstract away visual appearance to what matters for the task. Can robots achieve similar visual invariance? We present INVAR, a visual representation for zero-shot sim-to-real transfer. While classic sim-to-real methods rely on task-specific domain randomization (DR) to train visual encoders and action policies, INVAR distills diverse simulation randomizations into an invariant visual encoder that is self-supervised and scalable. It leverages self-distillation over an unlabeled corpus of simulated play data and robot rollouts without requiring real-world images during representation learning. A policy trained purely on nominal simulation data with a frozen INVAR encoder transfers zero-shot to the real world. INVAR nearly doubles the success rate of identical policies built on state-of-the-art pretrained encoders trained with standard DR, across both dexterous manipulation (0.61 vs. 0.30 mean success) and parallel-gripper manipulation (0.65 vs. 0.32). These results demonstrate that decoupling visual invariance into a task-agnostic encoder unlocks scalable, zero-shot sim-to-real transfer, similar to humans. Our website is available at https://xinyunsunshine.github.io/INVAR/.

**Key findings**

- **Finding**: 冻结 INVAR 编码器且仅用标称仿真数据训练策略时，灵巧操作平均成功率 0.61（标准域随机化预训练编码器 0.30），平行夹爪操作 0.65（对比 0.32），表征学习过程不需要任何真实世界图像。
- **Inference**: 域随机化的本质是表征学习工具而非策略正则项，利用仿真器独有的同状态配对渲染可把视觉不变性解耦进可扩展的任务无关编码器。
- **Recommendation**: 做零样本 sim-to-real 时，把随机化用于预训练不变编码器而非仅在策略训练时在线增强，可让同一冻结编码器跨任务复用。

**Key figures**

*Framework - Prior sim-to-real approaches regenerate randomized simulation data and relearn visual invariance per new task. INVAR instead learns a task-agnostic, randomization-invariant visual representa*

![INVAR: Randomization-Invariant Visual Representations for Zero-Shot Sim-to-Real - framework](res/2612.23888_framework.png)

*Result - INVAR self-distillation. INVAR learns generalizable visual representations from state- matched renders across three robot embodiments (dexterous hand, parallel gripper, humanoid), di- verse*

![INVAR: Randomization-Invariant Visual Representations for Zero-Shot Sim-to-Real - result](res/2612.23888_result.png)

**Why this ranks #14**: INVAR 把仿真中同一底层状态的配对渲染做自蒸馏，训练任务无关的随机化不变视觉编码器，无需任何真实图像；冻结编码器、仅在标称仿真数据上训练的策略零样本真机迁移把灵巧操作平均成功率从 0.30 提到 0.61、平行夹爪从 0.32 提到 0.65。

---

### 15. Cosmos-Latent-Policy: Video Foundation Model is Action Policy Learner in Latent Space

**arXiv**: [2612.23913](https://arxiv.org/abs/2612.23913) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, world-action-model, latent-policy, video-foundation-model, robot-manipulation, efficient-inference, NVIDIA | **Categories**: cs.RO | **Pages**: 69

**Authors**: Ziyu Shan; Xiao Ma; Gaoyuan Wu; Dikai Liu; Yatian Pang; Lu Shi; Daquan Zhou; Ruihua Zhang; Duomin Wang; Ming-Yu Liu; Ziwei Wang

**Affiliation**: NVIDIA; Nanyang Technological University; Peking University

**Abstract**

> World-action models (WAMs) couple future forecasting with robotic control, but their reliance on large video generators makes training costly and slows inference with iterative future synthesis. Our key insight is that the latent states that condition the generator of a video world model carry the motion priors it needs from the prompt, so a policy can exploit these states without generating videos. We therefore present Cosmos-Latent-Policy, an efficient two-stage framework that trains a lightweight latent gateway through the generator of the world model and learns to act through it, saving training resources while remaining competitive with WAMs. First, learnable queries with only about 1M parameters form the sole conditioning interface between the frozen vision-language reasoner and video generator of Cosmos3-Nano. Trained with the generator's native denoising objective on curated web, egocentric, and robot videos, this gateway matches the original model in video quality and caption following. Second, a lightweight action expert reads task semantics from the query states and spatial details from the visual states without attending to the text, and is midtrained across embodiments with action supervision alone. As a result, Cosmos-Latent-Policy is the most robust to perturbed robot initial states on LIBERO-Plus (88.1%), surpasses all compared WAMs on SimplerEnv, and is on par with the best on LIBERO (99.1%) and RoboTwin 2.0 (90.8%). It also outperforms its 16B base WAM with 9B parameters, 2.7x/1.9x fewer post-training FLOPs/GPU-hours at matched SimplerEnv success, and up to 5x lower action-chunk latency. On five real-world tasks, it reaches 81.0% average success versus 54.5% for the best baseline.

**Key findings**

- **Finding**: Cosmos-Latent-Policy 在 LIBERO 达 99.1%、RoboTwin 2.0 达 90.8%、LIBERO-Plus 88.1% 且在 SimplerEnv 超过所有对比 WAM；以 9B 参数超过 16B 基座 WAM，后训练 FLOPs/GPU 小时少 2.7/1.9 倍，动作块延迟最多低 5 倍，五个真机任务平均 81.0%（最佳基线 54.5%）。
- **Inference**: 条件视频生成器的潜状态本身已携带运动先验，策略无需真正生成视频即可利用这些状态，从而同时节省训练与推理成本。
- **Recommendation**: 若已有视频世界模型基座，可尝试用少量可学习查询搭潜网关再在机器人数据上训动作专家，而不必端到端训练大规模世界-动作模型。

**Key figures**

*Framework - Cosmos-Latent-Policy learns a latent gateway into a video world model and reuses it to act. Left: diverse videos train Stage 1, and robot data train Stage 2. Middle: learnable queries are th*

![Cosmos-Latent-Policy: Video Foundation Model is Action Policy Learner in Latent Space - framework](res/2612.23913_framework.png)

*Result - Overview of Cosmos-Latent-Policy. Stage 1 (Imagine): learnable queries 𝑄0 appended to the caption form the latent gateway between the frozen reasoner and generator, and only 𝑄0 is trained by*

![Cosmos-Latent-Policy: Video Foundation Model is Action Policy Learner in Latent Space - result](res/2612.23913_result.png)

**Why this ranks #15**: 复用视频世界模型 Cosmos3-Nano 生成器的潜条件状态，用仅约 1M 参数的可学习查询构成冻结推理器与生成器之间唯一的条件接口，动作专家无需生成未来视频即可输出动作；9B 参数超过其 16B 基座 WAM，后训练 FLOPs/GPU 小时少 2.7/1.9 倍，LIBERO 99.1%、RoboTwin 2.0 90.8%、真机平均 81.0%（最强基线 54.5%）。

---

### 16. STAR: Stratified Invariance and Action Refinement Empower Tiny Policies to Rival Billion-Parameter VLAs

**arXiv**: [2612.23995](https://arxiv.org/abs/2612.23995) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, lightweight-vla, robustness, self-distillation, visual-invariance, action-refinement, Hunan University | **Categories**: cs.CV, cs.RO | **Pages**: 16

**Authors**: Yukun Zuo; Xinyuan Yuan; Wandong Zhang; Kailun Yang; Zhao Chen; Jie Fu

**Affiliation**: Hunan University; Research Institute of Hunan University In Chongqing; Nanjing University of Posts and Telecommunications

**Abstract**

> Billion-parameter vision-language-action (VLA) models demand server GPUs yet degrade under visual shifts, while sub-million-parameter policies fail under appearance changes despite distillation, and augmentation leaves intra-group collapse and action drift unresolved. We present STAR (STratified invariance and Action Refinement), learning robustness from clean demonstrations alone by using each clean view to teach its online-corrupted copy. Stratified Invariance Distillation (SID) aligns clean and corrupted pre-fusion features with task-camera-stratified variance and covariance penalties to prevent collapse. Self-Distilled Action Refinement (SDAR) refines action chunks through cross-attention over unpooled spatial maps and distills stop-gradient clean actions into corrupted ones before and after refinement. Trained from scratch on LIBERO, STAR-0.5M (0.59M, 4.28 ms) reaches 96.45% clean and 65.95% LIBERO-Plus success, beating MINERVA-0.5M by 29.50 points and every unified 7B VLA on Plus, while STAR-5M (4.96M) reaches 97.80% clean and 66.88% perturbed success, surpassing four-checkpoint RL-tuned RIPT-VLA.

**Key findings**

- **Finding**: STAR-0.5M 仅 0.59M 参数、推理 4.28 ms，LIBERO 干净成功率 96.45%、LIBERO-Plus 65.95%，比 MINERVA-0.5M 高 29.50 个百分点并超过所有对比的统一 7B VLA；STAR-5M（4.96M）达 97.80% 干净与 66.88% 扰动成功率。
- **Inference**: 视觉偏移下的失败源于组内表征坍缩与动作漂移，按任务-相机分层做不变性蒸馏并细化动作块，可让亚百万参数策略获得接近十亿级 VLA 的鲁棒性。
- **Recommendation**: 边缘端部署若受显存限制，可参考其仅依赖干净示范的分层自蒸馏方案，不必为鲁棒性引入十亿级 VLA 或额外损坏数据。

**Key figures**

*Framework - VLA-level robustness with nearly 13,000× fewer parameters. (a) STAR retains high clean success while matching the perturbed success of billion-parameter VLAs. (b) Trained from scratch on cle*

![STAR: Stratified Invariance and Action Refinement Empower Tiny Policies to Rival Billion-Parameter VLAs - framework](res/2612.23995_framework.png)

*Result - STAR: privileged self-distillation inside one tiny policy. Each clean demonstration view Ic and its state-preserving corrupted counterpart In share physical state s, task k, random crop, tar*

![STAR: Stratified Invariance and Action Refinement Empower Tiny Policies to Rival Billion-Parameter VLAs - result](res/2612.23995_result.png)

**Why this ranks #16**: STAR 只用干净示范让干净视图教学在线损坏副本，通过分层不变性蒸馏（按任务-相机分层施加方差与协方差惩罚防坍缩）与自蒸馏动作细化提升鲁棒性；STAR-0.5M（0.59M 参数、4.28 ms）达 96.45% 干净与 65.95% LIBERO-Plus 成功率，比 MINERVA-0.5M 高 29.50 个百分点，参数量比十亿级 VLA 少近 13,000 倍。

---

### 17. ARISE: Rehearsing Robot Actions with a Self-Evolving Stage-Structured Skill Tree

**arXiv**: [2612.24235](https://arxiv.org/abs/2612.24235) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, agentic-manipulation, skill-tree, self-improvement, vlm-planning, trajectory-rehearsal, Fudan University | **Categories**: cs.AI, cs.RO | **Pages**: 7

**Authors**: Mu Huang; Yubin Hu; Liangjun Xing; Kerui Ren; Tao Lu; Bo Dai; Yinghao Xu

**Affiliation**: Fudan University; Robbyant, Ant Group; Shanghai Jiao Tong University; Brown University; University of Hong Kong

**Abstract**

> Recent agentic manipulation systems pair pretrained robot policies with vision-language models (VLMs) for high-level planning and failure recovery. However, even with accurate planning, execution remains bottlenecked by imprecise action proposals causing irreversible failures beyond post-hoc intervention. In this work, we propose ARISE (Action Rehearsal with Iterative Stage-wise Evolution), in which a VLM inspects each proposed tool-center-point (TCP) trajectory before execution. Using images and on-demand 3D point queries, the VLM assesses the trajectory's expected physical consequences and decides whether to execute it unchanged or revise it. To guide rehearsal, we organize natural-language instructions into a stage-structured skill tree that shares physical stage modules across tasks, specifying what to check, how to revise proposed motions, and when each stage is complete. ARISE automatically builds and evolves this tree from logged rollouts via offline recursive self-improvement (RSI), attributing failures to their causal stages, consolidating recurring corrections into shared modules, and selectively validating revisions before retaining them. After three RSI rounds, ARISE improves frozen $π_{0.5}$ on RoboTwin 2.0 Hard to 94.2% (+17.4 pp) and InternW0-$Δ$ on RoboDojo to 58.1% (+34.1 pp), while maintaining a skill tree with only 42% of the words in equivalent flat per-task prompts. The evolved skill tree also transfers zero-shot to unseen action sources, lifting LingBot-VLA2 to 96.0% on RoboTwin and even a frontier VLM (GPT-6.2) from 3/10 under direct control to 10/10 when rehearsing its own action proposals on a physical Franka FR3.

**Key findings**

- **Finding**: 经三轮离线递归自改进后，ARISE 把冻结 π0.5 在 RoboTwin 2.0 Hard 提到 94.2%（+17.4 个百分点），InternW0-Δ 在 RoboDojo 提到 58.1%（+34.1 个百分点），进化出的技能树词数仅为等效每任务扁平提示的 42%。
- **Inference**: 把反复出现的修订固化为跨任务共享的阶段模块、并在执行前以因果阶段归因审查轨迹，比事后恢复更能避免不可逆的执行失败。
- **Recommendation**: 已有冻结机器人策略时可外挂此类执行前预演与技能树自演进层；其技能树还能零样本迁移到新动作源（LingBot-VLA2 达 96.0%）并把 GPT-6.2 在真机 Franka FR3 上从 3/10 提到 10/10。

**Key figures**

*Framework - ARISE overview. (a) Stage-Structured Skill Tree & Evolution: category nodes, task skills, and shared stage modules evolve offline from logged rollout traces via S1–S3 and gated promotion (T1 →*

![ARISE: Rehearsing Robot Actions with a Self-Evolving Stage-Structured Skill Tree - framework](res/2612.24235_framework.png)

**Why this ranks #17**: ARISE 在执行前让 VLM 用图像与按需 3D 点查询审查 TCP 轨迹，并以阶段结构化技能树承载「检查什么、如何修订、阶段何时完成」，经三轮离线递归自改进演进；冻结 π0.5 在 RoboTwin 2.0 Hard 提升 17.4 个百分点至 94.2%，InternW0-Δ 在 RoboDojo 提升 34.1 个百分点至 58.1%，技能树词数仅为等效扁平提示的 42%。

---

### 18. Knowing Where to Go: Generalizing Mobile Manipulation to Unseen Environments from a Single Video

**arXiv**: [2612.24470](https://arxiv.org/abs/2612.24470) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, mobile-manipulation, vla-generalization, video-tour, 3d-spatial-reasoning, hierarchical-planning, Georgia Institute of Technology | **Categories**: cs.CV, cs.RO | **Pages**: 37

**Authors**: Albert Wilcox; Carl Brander; Isar Meijer; Animesh Garg; Marc Pollefeys; Oier Mees

**Affiliation**: Georgia Institute of Technology; ETH Zurich; Microsoft

**Abstract**

> A key limitation of current vision-language-action models (VLAs) for mobile manipulation is that even policies that reliably perform a task in familiar environments often fail to generalize to unseen multi-room layouts. We find that providing these policies with oracle spatial guidance largely prevents this degradation. Motivated by this observation, we propose a hierarchical approach in which a high-level policy infers spatial guidance from a single video tour of an unfamiliar environment, enabling a frozen VLA to reuse its navigation and manipulation skills in new layouts. Specifically, we systematically study how to represent the video tour to enable a vision-language model to predict subtasks and the relative locations of navigation targets. We find that the spatial representations that yield the most accurate in-distribution predictions transfer poorly to new environments, whereas explicitly predicting the 3D structure of the environment yields the strongest generalization. Across ten simulated mobile manipulation tasks, our approach more than doubles the performance of two state-of-the-art VLAs, $π_{0.5}$ and XR-1, in our most challenging unseen layouts. With XR-1 as the low-level policy, our approach increases the task success rate from 4.0% to 18.5% and the fraction of completed object placements from 19.5% to 49.6%, matching oracle spatial guidance and more than doubling that of a zero-shot GPT-6 Astra planner. Videos are available at https://pairlab.github.io/know-where-to-go.

**Key findings**

- **Finding**: 在十个仿真移动操作任务的最难未见布局中，以 XR-1 为低层策略时该方法把任务成功率从 4.0% 提到 18.5%、物体放置完成比例从 19.5% 提到 49.6%，追平 oracle 空间引导，放置率是零样本 GPT-6 Astra 规划器的两倍以上。
- **Inference**: 分布内预测最准的空间表示在未见环境中迁移很差，而显式预测视频导览的 3D 结构泛化最强，说明冻结 VLA 的主要短板是空间引导而非底层技能。
- **Recommendation**: 把移动操作 VLA 部署到新户型时，可额外用一段视频导览配 3D 结构预测生成子任务与导航目标位置，而不必端到端重训 VLA。

**Key figures**

*Framework - Knowing where to go. (1) State-of-the-art vision-language-action models (VLAs) often fail to generalize to unfamiliar multi-room layouts. Here, XR-1 (Team et al., 2026) enters the wrong room*

![Knowing Where to Go: Generalizing Mobile Manipulation to Unseen Environments from a Single Video - framework](res/2612.24470_framework.png)

**Why this ranks #18**: 高层策略只凭一段新环境视频导览推断子任务与导航目标的相对位置，并显式预测环境 3D 结构以泛化到未见多房间布局；十个仿真移动操作任务中最难未见布局上，以 XR-1 为底层策略把任务成功率从 4.0% 提到 18.5%、物体放置完成比例从 19.5% 提到 49.6%，追平 oracle 空间引导并超过零样本 GPT-6 Astra 规划器两倍以上。

---

### 19. Camera is All You Need: Teaching VLA Contact-rich Manipulation without Force Sensors

**arXiv**: [2612.24864](https://arxiv.org/abs/2612.24864) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, contact-rich-manipulation, vla, force-estimation, residual-adaptation, sensorless, Lund University | **Categories**: cs.RO | **Pages**: 17

**Authors**: Wenrui Xie; Ziyu Wan; Jialong Li; Davide Tateo; Maj Stenmark; Lin Zhao; Volker Krueger

**Affiliation**: Lund University; National University of Singapore

**Abstract**

> Vision-language-action models (VLAs) have become remarkably capable at visually guided manipulation, yet they still struggle with contact-rich tasks such as insertion and pressing, which depend on how hard the robot presses as well as where it moves. The usual remedy is to add force/torque sensors or tactile skins and feed their readings to the policy, adding cost and hardware. We argue that the force is already in the demonstrations. On a compliant arm, pressing means commanding a position the arm cannot reach, so the demonstrations record a small contact offset between the commanded and the reached position. We present ExTra (External-Torque Residual Adaptation), which uses this offset to decouple motion from contact: a VLA trained on reached positions predicts where to move from images and language, and a lightweight residual predicts the contact offset from external joint torque, estimated from the robot's own joint motion and motor effort. ExTra needs no force sensors, few demonstrations, and no change to the VLA architecture. On four real-robot contact-rich tasks, it more than doubles the success rate of $π_{0.5}$, from 40% to 85%, improves all three VLAs we tested, and carries over to a second robot with a different compliant controller.

**Key findings**

- **Finding**: ExTra 在四个真机接触密集任务上把 π0.5 的成功率从 40% 提到 85%（提升超过一倍），同时改善测试的三个 VLA，并可迁移到另一台采用不同柔顺控制器的机器人。
- **Inference**: 接触力信息其实隐含在柔性臂示范的接触偏移中，仅用关节运动与电机出力估计外部力矩即可提供接触反馈，而直接把力传感器读数喂给 VLA 并不能弥补这一缺陷。
- **Recommendation**: 在无 F/T 传感器或触觉皮肤的接触密集操作中，可从柔顺臂的命令与到达位置差及外部关节力矩估计提取接触偏移并加轻量残差头，无需改动 VLA 架构。

**Key figures**

*Framework - Concept of ExTra. (a) A VLA alone reaches the target but does not press hard enough. (b) On a compliant arm, the command is the reached motion plus a contact offset proportional to the force*

![Camera is All You Need: Teaching VLA Contact-rich Manipulation without Force Sensors - framework](res/2612.24864_framework.png)

*Result - Overview of ExTra. The base VLA, fine-tuned on reached positions and then frozen, predicts a motion plan from images, language, and robot state. ExTra adds two components: a torque estimator*

![Camera is All You Need: Teaching VLA Contact-rich Manipulation without Force Sensors - result](res/2612.24864_result.png)

**Why this ranks #19**: 利用柔性臂上按压等于命令不可达位置、示范中已记录「命令位置-实际到达位置」接触偏移的现象，把运动与接触解耦：VLA 由图像与语言预测到达运动，轻量残差从外部关节力矩估计接触偏移；四项真机接触密集任务上成功率从 π0.5 的 40% 提到 85%，无需力/力矩传感器。

---

### 20. EgoTrack: Learning Humanoid Loco-Manipulation from Human Egocentric Demonstrations

**arXiv**: [2612.25410](https://arxiv.org/abs/2612.25410) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, humanoid-loco-manipulation, egocentric-video, world-action-model, imitation-learning, retargeting, Zhejiang University | **Categories**: cs.RO | **Pages**: 30

**Authors**: Bin Wang; Zenghao Tang; Pingrui Zhang; ZiRui Wang; Zhangrui Chen; Furui Xu; Liangjun Xing; Yufei Xue; Xinyi Chen; Kaixu Chen; Xiaoxu Xu; Jingbo Wang

**Affiliation**: Zhejiang University; Shanghai Artificial Intelligence Laboratory; Shanghai Jiao Tong University; Fudan University; Tsinghua University

**Abstract**

> We present EgoTrack, a two-stage framework for learning humanoid loco-manipulation from egocentric human demonstrations with limited teleoperation. A shared whole-body action space connects public videos, task demonstrations recorded without a robot, and teleoperated episodes. In public videos, we preserve the recorded viewpoint and replace the demonstrator's arms with robot arms that follow the retargeted motion. We use the resulting 308K rendered episodes to pretrain a 6B-parameter world action model that jointly predicts future video and motion. When a humanoid follows a demonstration, tracking errors can shift both its hands and its viewpoint. For task adaptation, we replay the retargeted motion through the deployment controller in simulation and correct wrist and pelvis commands with iterative learning control. We pair the corrected commands with simulated body states and images reconstructed from the head-camera poses of the same rollout. We adapt the model on these examples and a few teleoperated demonstrations. EgoInfra connects capture, alignment, training, and closed-loop deployment through a common episode format. We evaluate a Unitree G1 on three real-world tasks, giving partial credit for completing intermediate stages. With the same teleoperation budget, EgoTrack achieves a mean process success rate of 63.2%, compared with 32.9% for teleoperation alone. Our code and demo are coming soon.

**Key findings**

- **Finding**: 同等遥操作预算下 EgoTrack 在 Unitree G1 的三项真机任务上平均过程成功率 63.2%，而仅用遥操作时为 32.9%；预训练使用 308K 渲染合成 episode 训练 6B 参数世界-动作模型。
- **Inference**: 把公开第一视角视频、无机器人任务示范与遥操作统一到共享全身动作空间，并用仿真中的迭代学习控制补偿人形跟随的腕部与视角偏差，可大幅降低人形数据采集成本。
- **Recommendation**: 做人形 loco-manipulation 时可借鉴 EgoInfra 的统一 episode 格式，采用「视频重定向预训练 + ILC 仿真回放校正 + 少量遥操作适配」流程，并在评测中给中间阶段部分分数。

**Key figures**

*Framework - EgoTrack overview. We pretrain a world action model on public egocentric video and adapt it using human demonstrations replayed in simulation and a few teleoperated episodes. At deployment,*

![EgoTrack: Learning Humanoid Loco-Manipulation from Human Egocentric Demonstrations - framework](res/2612.25410_framework.png)

*Result - Human-data pipelines. (1) Public data keep the recorded viewpoint, and the human arms are replaced by kinematically retargeted G1 arms. (2) Task data pair ILC-compensated commands with simul*

![EgoTrack: Learning Humanoid Loco-Manipulation from Human Egocentric Demonstrations - result](res/2612.25410_result.png)

**Why this ranks #20**: 两阶段人形 loco-manipulation 框架：用 308K 渲染合成第一视角 episode 预训练 6B 参数世界-动作模型联合预测未来视频与运动，再以迭代学习控制修正腕部与骨盆命令、把校正命令与仿真状态及重建图像配对用于适配；Unitree G1 三项真机任务平均过程成功率 63.2%，同等遥操作预算下仅 32.9%。

---

### 21. Web-VLA: Pretraining Generalist Vision-Language-Action Models on In-the-Wild Internet Videos

**arXiv**: [2612.25745](https://arxiv.org/abs/2612.25745) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, vla-pretraining, internet-video, manipulation, data-curation, recursive-self-improvement, Peking University | **Categories**: cs.CV, cs.LG, cs.RO | **Pages**: 22

**Authors**: Feng Jiang; YuAn Wang; Yuntian Wang; Yue Zhang; Shawn Xie; Yu Sun; Yifan Xie; Qian Li; Ruijun Zhang; Siyuan Ma; Xueyu Song; Yunpeng Mei

**Affiliation**: Peking University; ByteDance; University of California, Berkeley

**Abstract**

> Generalist Vision-Language-Action (VLA) models remain bottlenecked by manipulation data scale and diversity: robot-aligned sources such as teleoperation, handheld interfaces, and curated egocentric recordings ease domain alignment but face high collection cost and limited scene coverage, whereas open Internet videos offer rich objects, scenes, and skills yet consist largely of uncontrolled third-person footage, challenging action supervision extraction and cross-viewpoint, cross-embodiment transfer. We present Web-VLA to systematically investigate whether third-person-rich in-the-wild Internet videos provide effective, complementary supervision for VLA action pretraining. We build an automated curation pipeline integrating coarse-to-fine manipulation clip extraction, 3D hand motion estimation, quality filtering, and distribution resampling to distill 85K hours of pretraining data with explicit action supervision from 1.5M hours of raw videos. Within a unified state-action space, Web-VLA follows a three-stage training paradigm: action pretraining on the 85K-hour Internet corpus, heterogeneous mid-training on open-source egocentric human, real-robot, and simulation trajectories to bridge toward physical robot control, and downstream adaptation via agent-guided recursive self-improvement (RSI) that optimizes multi-source fine-tuning mixtures from task feedback. Ablations show that even atop large-scale egocentric human and robot data, third-person-dominated Internet pretraining yields substantial complementary gains across domain gaps. Web-VLA achieves a 76.22% mean success rate on RoboTwin 2.0 C2R---ranking first among evaluated VLA methods---and consistently outperforms $π_{0.5}$ in real-world out-of-distribution evaluations across tabletop arm and dexterous hand platforms. Project page: https://fffstrong.github.io/Web-VLA/.

**Key findings**

- **Finding**: Web-VLA 的数据管线从 1.5M 小时原始野生视频中蒸馏出 85K 小时带显式动作监督的预训练数据，在 RoboTwin 2.0 C2R 取得 76.22% 平均成功率、所评测 VLA 方法中排名第一，并在桌面机械臂与灵巧手平台的分布外真机评测中优于 π0.5。
- **Inference**: 即使已有大规模第一视角人类与机器人数据，以第三人称视角为主的互联网视频预训练仍能跨域间隙提供显著互补增益。
- **Recommendation**: 扩充 VLA 预训练数据时可把野生互联网视频作为互补监督源，并配合粗到细筛选、3D 手部运动估计与 agent 引导递归自改进的多源微调配比。

**Key figures**

*Framework - Overview of Web-VLA. Leveraging in-the-wild Internet manipulation videos rich in third-person viewpoints as the primary*

![Web-VLA: Pretraining Generalist Vision-Language-Action Models on In-the-Wild Internet Videos - framework](res/2612.25745_framework.png)

*Result - Automated Internet video data preprocessing pipeline of Web-VLA. Starting from 1.5M hours of raw in-the-wild Internet videos,*

![Web-VLA: Pretraining Generalist Vision-Language-Action Models on In-the-Wild Internet Videos - result](res/2612.25745_result.png)

**Why this ranks #21**: 从 1.5M 小时野生互联网视频自动蒸馏出 85K 小时带显式动作监督的预训练数据（由粗到细操作片段抽取、3D 手部运动估计、质量过滤与分布重采样），再经动作预训练、异构 mid-training 与 agent 引导递归自改进三阶段训练；在 RoboTwin 2.0 C2R 取得 76.22% 平均成功率，所评测 VLA 中排名第一，真机分布外评测稳定超过 π0.5。

---

### 22. Demonstration-Free VLA Adaptation by Inferring Actions from Task-Agnostic Probing

**arXiv**: [2612.25949](https://arxiv.org/abs/2612.25949) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, vla-adaptation, demonstration-free, inverse-dynamics, probing, layer-regularization, Seoul National University | **Categories**: cs.RO | **Pages**: 17

**Authors**: Donghyun Shin; Jimin Ryu; Byeonghwi Kim; Yejun Kim; Seongwon Cho; Jonghyun Choi

**Affiliation**: Seoul National University; Sungkyunkwan University

**Abstract**

> Vision-language-action (VLA) policies degrade under different deployment configurations such as repositioned cameras or reoriented robot bases even when tasks remain unchanged. Adapting to new configurations often requires new demonstrations. Some demonstration-free methods instead train auxiliary predictors that adapt the policy's representations while leaving the task action expert unchanged. To address these, we propose Probing-Based Environment Adaptation for VLAs (ProBE), which combines policy-based inverse dynamics learning from task-agnostic probing with task-preserving layer regularization. A robot records its actions and resulting observations during simple motions in the new configuration. The policy then learns inverse dynamics by inferring executed actions from observation pairs with the same action expert used for manipulation. To retain manipulation skills, we allow layers likely to encode knowledge common to manipulation and inverse dynamics to adapt more freely, while tempering the others. Without demonstrations, ProBE improves average success rates of 54.0% -> 87.7% across six configuration changes in LIBERO and 54.2% -> 92.4% on a real UR10e robot. Project page: https://donghyun1228.github.io/projects/probe/

**Key findings**

- **Finding**: 在无目标演示条件下，ProBE 把 LIBERO 上六种配置变化的平均成功率从 54.0% 提升到 87.7%，真机 UR10e 上从 54.2% 提升到 92.4%。
- **Inference**: 相机移位或机器人底座重定向时，用与操作共享的动作专家在任务无关探测数据上学逆动力学，是在不引入新演示的情况下恢复策略性能的有效途径。
- **Recommendation**: VLA 部署到新相机或新底座配置前可先执行随机探测轨迹并用逆动力学加分层次正则做自监督适配；其在 LIBERO 最大幅度相机与底座变化上也优于基于演示的方法。

**Key figures**

*Framework - Adapting a VLA policy to new configurations without demonstrations. (a) A policy fails when the camera is repositioned or the robot base is reoriented. (b) The robot executes random probing*

![Demonstration-Free VLA Adaptation by Inferring Actions from Task-Agnostic Probing - framework](res/2612.25949_framework.png)

*Result - Overview of our approach. (a) We jointly train the source VLA on two datasets, each with its own loss. On probing data, it predicts the executed actions from an observation pair given an IDM*

![Demonstration-Free VLA Adaptation by Inferring Actions from Task-Agnostic Probing - result](res/2612.25949_result.png)

**Why this ranks #22**: ProBE 让机器人在新配置下做简单探测运动并记录动作与观测，用与操作共享的同一动作专家从观测对学逆动力学，并以任务保持的分层正则让可能编码通用知识的层自由更新、其余层加权约束；无演示条件下 LIBERO 六种配置变化平均成功率 54.0%→87.7%，真机 UR10e 54.2%→92.4%。

---

### 23. HOI2ROI: Toward Reliable Indoor Humanoid Loco-Manipulation from Generated Human-Object Interaction

**arXiv**: [2612.26246](https://arxiv.org/abs/2612.26246) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, humanoid-loco-manipulation, human-object-interaction, motion-tracking, latent-steering, benchmark, German Research Center for Artificial | **Categories**: cs.RO | **Pages**: 30

**Authors**: Tuan Anh Tran; Phan Trong Dai; Quoc Bao Pham; Viet-Thanh Nguyen; Mai Thanh Nhat Truong; Hieu Cao; Omair Shahzad Bhatti; Alexander Fabisch; Erwin Wu; Melya Boukheddimi; An Thai Le; Vien Anh Ngo

**Affiliation**: German Research Center for Artificial Intelligence (DFKI); University of Science, VNU-HCM; Swinburne University of Technology; VinRobotics; Institute of Science Tokyo

**Abstract**

> Teaching humanoids human-like whole-body interactions in everyday rooms is bottlenecked by data: robot teleoperation is costly to scale, and motion capture covers few objects and scenes. Two recent advances could lift this bottleneck. Generative human-object interaction (HOI) models synthesize diverse rearrangement motions in 3D scenes, and foundation trackers such as SONIC imitate unseen human motions on real humanoids. Together, they would turn any HOI generator into a zero-shot skill planner. Yet chaining them fails: generated motions contain penetrations and floating objects, and the tracker drifts in pace and position, so the robot closes its hands next to the box and bumps into furniture. Rather than retraining the generator for each robot, we keep it frozen and make the execution robust. Our method, HOI2ROI, builds on SONIC with two simple components. Online latent steering shifts SONIC's tokens along a calibrated basis to keep pace with the plan and avoid obstacles, without any training. Instead of engineering rewards, flaw-aware augmentation fine-tunes SONIC on references corrupted the way generators fail, so it recovers the intended interaction rather than copying the flaws; a gate uses this fine-tuned SONIC for interaction and the original one for walking. To evaluate this setting, we introduce HOI2ROI-Bench, 346 tasks from three HOI generators in rooms reconstructed from real scans. Trained only on OMOMO pick-and-place, HOI2ROI raises the pickup success rate from 0% to 88.7% in single rooms and 87.1% in multi-room houses, generalizes to unseen generators and rooms, and reaches 88.3% on a real Unitree G1. To our knowledge, this is the first work to pose, solve, and benchmark the direct execution of off-the-shelf generated HOI, on a real humanoid in real indoor scenes.

**Key findings**

- **Finding**: 仅在 OMOMO 拾取放置数据上训练后，HOI2ROI 把 HOI2ROI-Bench（三个 HOI 生成器、280 个真实扫描重建房间共 346 项任务）的拾取成功率从 0% 提到 88.7%（单房间）与 87.1%（多房间），并泛化到未见生成器与房间，真机 Unitree G1 达 88.3%。
- **Inference**: 生成式 HOI 与基础跟踪器直接串联失败的原因是生成动作含穿透与漂浮物、跟踪器存在节奏与位置漂移，保持生成器冻结并加固执行端比逐机器人重训生成器更可行。
- **Recommendation**: 要让人形直接执行现成 HOI 生成动作，可组合在线潜转向（借机载 LiDAR 定位）与缺陷感知增强微调，并用门控在交互与行走间切换跟踪器。

**Key figures**

*Framework - HOI2ROI enables reliable execution of off-the-shelf generated human–object interactions on a real humanoid. (a) Given a route in a scanned room (walk: orange; carry: green), a frozen HOI gen*

![HOI2ROI: Toward Reliable Indoor Humanoid Loco-Manipulation from Generated Human-Object Interaction - framework](res/2612.26246_framework.png)

*Result - Physical artifacts in generated HOI motions break naive tracking. Because off-the-shelf generators (e.g., HOIFHLI [59] on HOI2ROI-Bench) optimize perceptual plausi- bility rather than contac*

![HOI2ROI: Toward Reliable Indoor Humanoid Loco-Manipulation from Generated Human-Object Interaction - result](res/2612.26246_result.png)

**Why this ranks #23**: 冻结现成生成式人-物交互（HOI）规划器而加固执行端：在 SONIC 上做在线潜转向（按校准基偏移 token 以跟上节奏并避障，无需训练）与缺陷感知增强（按生成器失效方式损坏参考来微调，并用门控在交互与行走间切换）；HOI2ROI-Bench 346 项任务仅在 OMOMO 拾取放置上训练后拾取成功率从 0% 提到 88.7%（单房间）/87.1%（多房间），真机 Unitree G1 达 88.3%。

---

### 24. InSpatio-R2S2R: An Open-Source Real-to-Sim-to-Real System for Learning Robot Manipulation from Simulation

**arXiv**: [2612.21930](https://arxiv.org/abs/2612.21930) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, real-to-sim-to-real, sim-to-real, manipulation, open-source, simulation-assets, [unverified] | **Categories**: cs.RO | **Pages**: 31

**Authors**: InSpatio Team; Bo Xu; Buqing Nie; Chupeng Liu; Guofeng Zhang; Haomin Liu; Haoyang Li; Haoyu Ji; Heng Zhang; Jialin Liu; Miaoyue Wang; Nan Wang

**Affiliation**: [unverified]

**Abstract**

> Simulation scales robot manipulation data with compute rather than human labor. Given a task scene and a privileged-state planning expert, demonstrations can be generated in parallel without per-trajectory teleoperation. We introduce InSpatio-R2S2R, an open-source real-to-sim-to-real system for developing manipulation policies in simulation and deploying them zero-shot on physical robots. The system automatically estimates arm base poses and camera extrinsics to build calibrated workcell twins, and converts real objects into physics-checked simulation assets from a few photos. It also offers a photo-based alternative for workcell reconstruction. Simulated demonstrations are used to train vision-language-action and world action models, while coding agents write and verify training-free control policies in simulation. We evaluate all three policy paradigms on a real dual-arm robot in tabletop pick-and-place tasks across a range of objects, placements, and lighting conditions. All three paradigms are deployed on the real robot without any real-world demonstrations and generalize to objects excluded from training, highlighting the potential of real-to-sim-to-real as a scalable path to robot manipulation. To support the embodied AI community, we release the system codebase, a simulation evaluation suite, and a library of over 1,000 simulation assets for supermarket products. We generated the entire library with Topos, our proprietary engine, and validated each asset for collision fidelity, drop stability, and grasp hold. A separate coding-agent pipeline enables users to create new assets from photographs. Together, these open tools and assets advance simulation as a scalable paradigm for training the next generation of embodied AI systems.

**Key findings**

- **Finding**: InSpatio-R2S2R 在真双机械臂桌面拾放任务上零真实世界示范部署了视语动作模型、世界-动作模型与编码智能体三类策略，并泛化到训练中排除的物体；系统同时开源超过 1,000 个经碰撞保真、跌落稳定与抓取保持校验的仿真商品资产。
- **Inference**: 用仿真以算力而非人力扩增操作演示、再经由标定后的工位孪生做零样本真机部署，是缓解真机数据瓶颈的可行路径。
- **Recommendation**: 需自建仿真数据流水线的团队可直接采用该系统代码库与评测套件，或复用其拍照建资产的编码智能体流水线与 Topos 生成的资产库。

**Key figures**

*Framework - INSPATIO-R2S2R: real-robot manipulation without real-world demonstrations of the target task.*

![InSpatio-R2S2R: An Open-Source Real-to-Sim-to-Real System for Learning Robot Manipulation from Simulation - framework](res/2612.21930_framework.png)

**Why this ranks #24**: 开源 real-to-sim-to-real 系统：自动估计机械臂基座位姿与相机外参构建标定过的工位数字孪生，并由几张照片把真实物体转为经物理校验的仿真资产；在真双机械臂桌面拾放任务上零真实示范部署视语动作模型、世界-动作模型与编码智能体三类范式并泛化到训练外物体，同时开源 1,000 多个仿真商品资产与评测套件。

---

### 25. LIBERO-Belt: Benchmarking Vision-Language-Action Models When the World Keeps Moving

**arXiv**: [2612.25945](https://arxiv.org/abs/2612.25945) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, benchmark, vla, moving-objects, latency-aware, conveyor-belt, Physical Intelligence Lab | **Categories**: cs.CV, cs.LG, cs.RO | **Pages**: 26

**Authors**: Jinhyung Kim; Dowon Kim; Jung Min Lee; Gunhee Lee; Hyunmin Lee; Jisung Kim; Sihaeng Lee; Seung Hwan Kim

**Affiliation**: Physical Intelligence Lab, LG AI Research

**Abstract**

> In real-world robot deployment, objects are often in motion and the same task repeats, so a policy must act on targets that move. Existing tabletop benchmarks for vision-language-action models mostly run in worlds that hold still. We present LIBERO-Belt, a simulated benchmark that extends LIBERO along two time axes to measure where current models stand. Objects, or their goal container, ride a conveyor belt at controlled speeds, and multi-instance scenes demand repeated cycles under an instruction that does not state the count. Every policy runs as an asynchronous server and is charged its measured inference latency in simulated time. The evaluation of six general-purpose models, two-frame variants, and two models built for moving objects yields three findings. First, a second input frame is the largest single improvement we measure on two of the three models. Second, charged latency changes the ranking of the models. Third, no model generalizes far beyond its training range on either held-out axis. The public $π_{0.5}$, finetuned with two differenced-image channels and served on an optimized path, which we call $π_Δ$, has the highest mean over the ten evaluation settings, 13.7 points above the strongest VLA baseline, the two-frame $π_{0.5}$, with the largest margins on held-out speeds and unseen repetition depths. On a real conveyor belt, $π_Δ$ has the most successes of the five deployed policies.

**Key findings**

- **Finding**: 在 LIBERO-Belt 十个评测设置上，公开 π0.5 微调双差分图像通道并优化推理路径得到的 πΔ 平均最高，高出最强 VLA 基线（两帧 π0.5）13.7 个百分点，在留出速度与未见重复深度上优势最大，真传送带上也为五种部署策略中成功最多。
- **Inference**: 现有桌面基准世界静止的假设会高估 VLA 的运动感知能力：计入真实推理延迟后模型排名改变，且没有模型在任一留出轴上泛化远超训练范围。
- **Recommendation**: 评测或训练面向动态场景的 VLA 时应加入第二帧/差分帧输入并把推理延迟折算进仿真时钟；可把 πΔ 作为动态桌面任务的强基线。

**Key figures**

*Framework - The LIBERO-Belt benchmark. Left, the moving-object axis, where in pick the objects ride the belt and in place the deposit basket does, at five trained speeds and held-out speeds on both side*

![LIBERO-Belt: Benchmarking Vision-Language-Action Models When the World Keeps Moving - framework](res/2612.25945_framework.png)

*Result - The six general-purpose models on the three axes; pick and place averaged in (b, c). (a) Belt success versus the delay index k; diamonds mark the deployment k of Tab. 2, interpolated between*

![LIBERO-Belt: Benchmarking Vision-Language-Action Models When the World Keeps Moving - result](res/2612.25945_result.png)

**Why this ranks #25**: 把 LIBERO 沿两条时间轴扩展成传送带基准：物体或目标容器以受控速度移动，多实例场景要求同一指令下重复循环（指令不给次数），且每个策略按实测推理延迟计入仿真时间；六个通用模型、两帧变体与两个运动物体专用模型的评测显示第二帧输入是最大单项改进，计入延迟会改变排名，双差分通道 πΔ 平均高出最强 VLA 基线 13.7 个百分点。

---

### 26. World-Model-Based System Identification and Adaptive Humanoid Control

**arXiv**: [2612.25700](https://arxiv.org/abs/2612.25700) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, system-identification, world-model, humanoid-control, sim-to-real, differentiable-simulation, Foundation Future Industries | **Categories**: cs.RO, eess.SY | **Pages**: 15

**Authors**: Wenxi Chen; Vittorio Pastore; Alessandro Roncone; Mac Schwager

**Affiliation**: Foundation Future Industries, Inc.; Purdue University; University of Colorado Boulder; Stanford University

**Abstract**

> Efficient and reliable system identification is essential for bridging the sim-to-real gap and adapting robot policies to changing physical conditions. We present WMsysID, which leverages differentiable world models for system identification in both model-based and model-free reinforcement learning. By optimizing dynamics parameter inputs to minimize multi-step prediction errors on hardware rollouts, WMsysID enables gradient-based identification without requiring simulator evaluations. WMsysID generalizes across diverse robot morphologies, including humanoids, quadrupeds, and robotic manipulators, achieving accurate identification within seconds in simulation. WMsysID scales from 5 to 94 domain randomization (DR) parameters with only a modest increase in computation time, achieving a normalized identification error of 0.073 when jointly estimating 65 humanoid dynamics parameters. Through an extensive identifiability analysis, we demonstrate that calibrated loss curvature provides a meaningful measure of identification uncertainty and enables the detection of unreliable parameter estimates. On humanoid hardware, uncertainty-aware DR refinement facilitates real-to-sim iteration, reducing unwanted stepping from 24.9\% to 5.9\%. The computational efficiency of WMsysID further enables online payload identification and provides updated dynamics parameter estimates as privileged observations to a dynamics-conditioned policy, reducing post-stop stepping from 32.2\% to 19.0\% when carrying a payload.

**Key findings**

- **Finding**: WMsysID 联合估计 65 个人形动力学参数时归一化辨识误差 0.073，可从 5 个扩展到 94 个域随机化参数而计算时间仅小幅增长；真机不确定性感知域随机化细化把不必要踏步从 24.9% 降到 5.9%，携带负载时把停步后踏步从 32.2% 降到 19.0%。
- **Inference**: 校准后的损失曲率可作为有意义的辨识不确定性度量，用于识别不可靠的参数估计并指导 real-to-sim 迭代。
- **Recommendation**: 做 sim-to-real 参数校准或在线负载辨识时，可用可微世界模型的多步预测误差梯度做辨识，并把更新后的动力学参数作为特权观测喂给动力学条件策略。

**Key figures**

*Framework - Adaptive humanoid control with World-Model-based system IDentification (WMsysID). Left: WMsysID identifies dynamics parameters, such as hand payload mass, by minimizing multi-step world-model*

![World-Model-Based System Identification and Adaptive Humanoid Control - framework](res/2612.25700_framework.png)

*Result - Overview of WMsysID and its applications. WMsysID uses a differentiable world model trained in simulation for system identification, optimizing dynamics parameters ζ through gradient descent t*

![World-Model-Based System Identification and Adaptive Humanoid Control - result](res/2612.25700_result.png)

**Why this ranks #26**: WMsysID 用可微世界模型优化动力学参数输入以最小化硬件 rollout 的多步预测误差，实现无需仿真器采样的梯度系统辨识，覆盖人形、四足与机械臂；可从 5 扩展到 94 个域随机化参数，联合估计 65 个人形动力学参数归一化误差 0.073，并以校准后的损失曲率度量辨识不确定性，真机减少不必要踏步 24.9%→5.9%。

---

### 27. ADAPT-M: Adaptive Observation-Conditioned Priors for Multi-Task Robotic Manipulation

**arXiv**: [2612.25728](https://arxiv.org/abs/2612.25728) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, vla-action-head, cvae, adaptive-prior, robotic-manipulation, residual-refinement, Computer Science | **Categories**: cs.AI, cs.LG, cs.RO | **Pages**: 15

**Authors**: Litao Liu; Qi Zhang; Sixu Lin; Yunpeng Qing; Haoran Zhang; Yifan Han; Pengfei Yi; Shaopeng Zhai; Jingjin Yu

**Affiliation**: Department of Computer Science, Rutgers University–New Brunswick; Shanghai AI Laboratory; The Chinese University of Hong Kong, Shenzhen; Zhejiang University

**Abstract**

> Conditional variational autoencoder (CVAE) action heads enable single-pass continuous action generation, but have largely been replaced in recent vision-language-action (VLA) systems by diffusion, flow-matching, or discrete-token heads. ACT-style CVAE heads deploy a fixed, observation-independent latent prior, creating a train-inference mismatch. We propose ADAPT-M, a CVAE action head with an adaptive prior that predicts latent statistics from deployable observations. For a fixed posterior and decoder, the expected posterior-prior Kullback-Leibler (KL) divergence splits into an irreducible conditional-information term and a reducible prior-approximation term, and any adaptive prior family containing the fixed prior attains a KL no larger than it. Changing only the prior, ADAPT-M improves average supervised fine-tuning (SFT) success from 94.8% to 97.5% on LIBERO and from 58.3% to 65.8% on RoboTwin2.0 before any reinforcement learning. Residual refinement over the frozen adaptive-prior policy reaches 98.6% and 79.5% while cutting steps to success by 16.2%, and transfers to a physical dual-arm platform without real-robot fine-tuning. Under a matched budget, the adaptive-prior head also outperforms diffusion, flow-matching, and normalizing-flow heads, positioning adaptive-prior CVAEs as competitive and extensible VLA action heads.

**Key findings**

- **Finding**: 只把固定先验换成自适应先验，ADAPT-M 把 SFT 平均成功率从 LIBERO 的 94.8% 提到 97.5%、RoboTwin2.0 的 58.3% 提到 65.8%；在冻结策略上做残差细化后达 98.6% 与 79.5%，同时成功步数减少 16.2%，并可无真机微调迁移到实体双臂平台。
- **Inference**: 固定且观测无关的先验造成训练-推理错配，任何包含该固定先验的自适应先验族期望 KL 都不更大，因此在同等预算下可与扩散、流匹配等头竞争。
- **Recommendation**: 现有 ACT 式 CVAE 策略只需把部署可观测信息接入先验头即可获得稳定增益，作为 VLA 动作头时值得与扩散/流匹配/归一化流头做匹配预算对比。

**Key figures**

*Framework - Latent posteriors under three CVAE prior choices. Each panel t-SNE-embeds validation posterior means from the corresponding SFT run, colored by task for five RoboTwin2.0 tasks. The fixed iso*

![ADAPT-M: Adaptive Observation-Conditioned Priors for Multi-Task Robotic Manipulation - framework](res/2612.25728_framework.png)

*Result - ADAPT-M pipeline. The VLM is pretrained, adapted, and frozen. SFT trains the adaptive-prior CVAE head, and RFT learns a bounded residual on its chunk. The prior and the decoder both take ot*

![ADAPT-M: Adaptive Observation-Conditioned Priors for Multi-Task Robotic Manipulation - result](res/2612.25728_result.png)

**Why this ranks #27**: ADAPT-M 给 ACT 式 CVAE 动作头换上由部署可观测信息预测潜统计量的自适应先验，并证明期望后验-先验 KL 可分解为不可约条件信息项与可约先验近似项；仅改先验即把 SFT 平均成功率从 LIBERO 94.8% 提到 97.5%、RoboTwin2.0 58.3% 提到 65.8%，加残差细化后达 98.6% 与 79.5% 并把成功步数减少 16.2%。

---

### 28. Narcissus: Any-Video, Any-Robot Real-to-Sim for Sim-to-Real Agent Evolution

**arXiv**: [2612.26114](https://arxiv.org/abs/2612.26114) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, real-to-sim, sim-to-real, digital-twin, physics-simulation, embodied-agent, NVIDIA | **Categories**: cs.CV, cs.RO | **Pages**: 18

**Authors**: Jin Cao; Wenkun He; Shixun Huang; Haonan Ge; Yunze Liu; Jing Wang; Yunong Liu; Peter Yichen Chen; Zhen Dong; Yuke Zhu; Linxi "Jim" Fan; Song Han

**Affiliation**: NVIDIA

**Abstract**

> A visually convincing real-to-sim replay does not guarantee a controller will survive on physical hardware. For embodied agents, a digital twin pays off when it serves real-to-sim for sim-to-real--letting agents practice under realistic hardware quirks, deploy to the robot, and use real logs to refine the twin. We present Narcissus, an open-source framework for any-video, any-robot real-to-sim built for sim-to-real agent evolution. From ordinary robot video and known robot geometry (with joint or depth logs when available), Narcissus decouples fast physics from offline path-traced camera optics, unifies rigid bodies with elastic plush, cables, and thin sheets in one weld-free friction solver, and pairs a configurable hardware stress suite and autonomous recovery with real-feedback calibration. Across diverse tabletop, bimanual, mobile, and humanoid robots, Narcissus builds faithful twins where blind vision-language judges classify real and rendered frames near chance, an unmodified $π_{0.5}$ policy runs zero-shot, and a harness-equipped coding agent passes physics and visual checks that the base model fails unaided. On our bimanual YAM workstation, failure-driven rule evolution solves full-board tile assembly in simulation without weight updates, and calibrating once on a single physical mosaic transfers unmodified to five unseen layouts with zero safety halts or human resets, while zero-shot and one-shot real-to-sim baselines fail on hardware.

**Key findings**

- **Finding**: 在双臂 YAM 工位上，Narcissus 的失败驱动规则演化无需权重更新即在仿真中解决整板拼图，单次在实体拼图上校准后免修改迁移到五个未见布局、零安全停机与人工重置，而零样本与单样本 real-to-sim 基线在硬件上失败；其孪生让盲视视觉语言裁判区分真实与渲染帧接近随机，未修改的 π0.5 可零样本运行。
- **Inference**: 视觉逼真的 real-to-sim 回放不足以保证控制器在真机存活，只有把真实硬件怪癖、可自主恢复的压力测试与真实日志反馈校准纳入闭环，数字孪生才能真正服务于 sim-to-real 智能体演化。
- **Recommendation**: 在真机训练策略前可用该开源框架把普通机器人视频与已知几何（有联合或深度日志更好）转为可校准孪生，并让带 harness 的编码智能体通过物理与视觉检查。

**Key figures**

*Framework - Overview of Narcissus. From robot video and known robot geometry (with joint or depth logs when available), a structured harness reconstructs metric geometry, refines rigid and deformable c*

![Narcissus: Any-Video, Any-Robot Real-to-Sim for Sim-to-Real Agent Evolution - framework](res/2612.26114_framework.png)

*Result - Five-stage reconstruction workflow and decoupled execution in Narcissus. Four pre-rehearsal verification gates certify registration, assets, contacts, and optics before a fifth stress-and-r*

![Narcissus: Any-Video, Any-Robot Real-to-Sim for Sim-to-Real Agent Evolution - result](res/2612.26114_result.png)

**Why this ranks #28**: 开源 any-video、any-robot 的 real-to-sim 框架：把快速物理与离线路径追踪相机光学解耦，用无焊接摩擦求解器统一刚体与弹性毛绒、线缆、薄片，配合可配置硬件压力测试、自主恢复与真实反馈校准；在自制双臂 YAM 工位上靠失败驱动规则演化在仿真中解成整板拼图，单次真机拼图校准后免改迁移到五个未见布局且零安全停机与人工重置。

---

### 29. You Only Denoise Once: $L_1$ Fine-Tuning for One-Step Action Prediction in World Action Models

**arXiv**: [2612.27170](https://arxiv.org/abs/2612.27170) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, world-action-model, one-step-prediction, action-denoising, fine-tuning, inference-efficiency, UCSD | **Categories**: cs.CV, cs.RO | **Pages**: 10

**Authors**: Haodong Li; Shaoteng Liu; Wei Huang; Tianyu Wang; Chongjian Ge; Shuai Yang; Chenzhi Liu; Zanyi Wang; Xi Chen; Xiaojuan Qi; Yukang Chen; Zhe Lin

**Affiliation**: UCSD; Adobe

**Abstract**

> Recent advances in world action models (WAMs) have reduced the time spent on future imagination at inference. Yet many of these methods still retain iterative action denoising, which is becoming a major bottleneck of WAMs' inference efficiency. Simply reducing action denoising to one step can substantially degrade task success. We introduce L1FT ($L_1$-based one-step fine-tuning), a simple fine-tuning recipe that turns pretrained WAMs from iterative action denoising to one-pass prediction. L1FT directly supervises one-step denoised actions with only an $L_1$ loss against demonstrated action chunks. It retains the architecture, task conditioning, and non-action training objectives, without relying on teacher distillation or additional critic models. We evaluate L1FT on FastWAM, ImageWAM, and FasterWAM, where multi-step action denoising dominates the inference time. On LIBERO and RoboTwin 2.0, L1FT matches or exceeds all three models' original multi-step success rates with one-pass action prediction. On RoboTwin 2.0, it improves success over native one-step denoising by 22.2, 57.4, and 24.6 percentage points, respectively, and achieves 3.3$\sim$4.3$\times$ speedups over the original multi-step policies. With hardware acceleration, the speedup further becomes 15.6$\sim$24.4$\times$ (I/O excluded). Real-world dynamic grasping results with FastWAM also support L1FT's ability to replace iterative action denoising with one-pass prediction while preserving task success. Project page: https://haodong2000.github.io/L1FT.

**Key findings**

- **Finding**: 在 RoboTwin 2.0 上 L1FT 相对各自原生一步去噪分别把 FastWAM、ImageWAM、FasterWAM 的成功率提高 22.2、57.4、24.6 个百分点，并在 LIBERO 与 RoboTwin 2.0 匹配或超过原多步成功率；相对原多步策略加速 3.3~4.3 倍，配合硬件加速为 15.6~24.4 倍（不含 I/O）。
- **Inference**: 预训练 WAM 的动作去噪压到一步时受损的成功率，简单 L1 监督微调即可恢复，说明迭代动作去噪是 WAM 推理效率的主要瓶颈而非能力必需；真机动态抓取结果亦支持该结论。
- **Recommendation**: 已有 WAM 若被多步动作去噪拖慢推理，可优先尝试一步 L1 微调这种无需蒸馏或额外 critic 的简单配方，并在真机任务上复核成功率。

**Key figures**

*Framework - L1FT (L1-based one-step fine-tuning) turns iterative action denoising into one step while preserving task success. (A) Iterative action denoising remains a major bottleneck to the efficient*

![You Only Denoise Once: $L_1$ Fine-Tuning for One-Step Action Prediction in World Action Models - framework](res/2612.27170_framework.png)

*Result - Overview of L1FT. L1FT fine-tunes a pretrained WAM to predict the next action chunk of length H with one-step action denoising. An L1 loss supervises the native one-step denoised actions aga*

![You Only Denoise Once: $L_1$ Fine-Tuning for One-Step Action Prediction in World Action Models - result](res/2612.27170_result.png)

**Why this ranks #29**: L1FT 只用对示范动作块的 L1 损失直接监督预训练世界-动作模型的原生一步去噪动作，把迭代动作去噪改为单次预测，不依赖教师蒸馏或额外 critic，保留架构、任务条件与非动作训练目标；在 LIBERO 与 RoboTwin 2.0 上追平或超过三个 WAM 的多步成功率，RoboTwin 2.0 较原生一步去噪提升 22.2/57.4/24.6 个百分点，较原多步策略加速 3.3~4.3 倍（加硬件加速后 15.6~24.4 倍）。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- world_embodied axis final count: 29
- Wild-cards in this axis: 0
- Figure assets: 2026-12-17/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-17_world_embodied_entry.md`.
