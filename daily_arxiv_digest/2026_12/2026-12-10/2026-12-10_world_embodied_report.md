# Mine Arxiv Daily Digest - 2026-12-10 (具身智能与世界模型 Axis, 20 papers)

**Generated**: 2026-12-10 23:00 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-12-09 (announced 2026-12-10 01:00 UTC)

**Batch window**: 2026-12-05T19:00:00Z .. 2026-12-09T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: world_embodied (20 papers, base 15, cap 20)

**Directions**: world_model (9), embodied_ai (11)

**Selection**: 20 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 世界模型、学习型模拟器与具身智能，含移动操作、人形控制、触觉反射、VLA 策略与面向具身任务的强化学习

**Wild-card**: 0 篇 —— world_model 72 篇、embodied_ai 305 篇够格候选都远超本轴 20 个席位，本轴已撞到 axis 上限 20，没有启用任何补位名额，且有 30 篇 rel≥9 因上限与让位约束落选。

本轴 20 篇超 base 15 五篇，并**撞到 axis 上限 20**：world_model 9 篇（基准 7）、embodied_ai 11 篇（基准 8，超 5）。embodied_ai 有 30 篇 rel≥9 供给、拿到 11 篇，落选 19 篇，是本轮最大的一个方向；world_model 的 9 篇 rel≥9 供给全部入选，超基准名额由 embodied_ai 让位。

---

## 世界模型与学习型模拟器 · `world_model` (9 papers)

9 篇主线是「世界模型怎么接进规划与省算力」。规划接口：JEPA-CTS 用潜几何定义状态等价、只用已记录动作标注转移定义连通性，把可达占用集编译一次后新任务只做值迭代，16 个设定全胜 CEM，潜距离陷阱成功率 2.5% 提到 45.7%；SLING 用符号抽象与具象化把冻结潜世界模型接进符号规划，OGBench Scene 成功率 3.7% 提到 57.8%。加速：FGA-WAM 指出动作去噪占单次延迟 54% 到 77%，用注意力指纹跳过 51.6% 到 60.2% 的动作块，LIBERO 只差 1.6 点却加速 1.45 倍；SceneTok 的空间化瓶颈给每个 latent slot 指定 3D 区域，PSNR +3.04 dB。生成器即记忆：JanusWorld 让生成器自己做记忆，MBench 超最强基线 7.56 分；Claws 从交互数据学神经游戏模拟器，1.19 亿帧上 99.999% 预测精度。

### 1. Zero-Shot Control from Latent World Models via Compiled Transition Memory

**arXiv**: [2612.09657](https://arxiv.org/abs/2612.09657) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, jepa, world-model, zero-shot-control, value-iteration, empirical-mdp, School of Cybersecurity | **Categories**: cs.AI, cs.CV, cs.RO | **Pages**: 19

**Authors**: Yong Zhao; Wen Sun; Jianhua He; Yueyue Dai; Qubeijian Wang

**Affiliation**: School of Cybersecurity, Northwestern Polytechnical University; School of Computer Science and Electronic Engineering, University of Essex; CYS, Huazhong University of Science and Technology

**Abstract**

> Control with JEPA-style world models typically relies on test-time planning that rolls out a frozen predictor for each task, compounding prediction error and leaving supported reachability unknown. We propose JEPA-CTS, a compile-then-solve control interface in which latent geometry defines state equivalences and recorded transitions alone define connectivity. JEPA-CTS merges observations within a calibrated latent radius into abstract states and admits only recorded action-labeled transitions as edges, producing a support-restricted empirical Markov decision process. Its attainable occupancy set is compiled once and reused across tasks. Each new task is expressed as a node-level reward and solved by value iteration without additional training. The same connectivity supports reachability checks before execution, while the frozen predictor is used only for single-step grounding rather than rollout. Experiments across four frozen JEPA backbones and four pixel-control domains show higher success rates than matched CEM planning in all 16 backbone-domain settings, while supporting diverse goal specifications and task objectives. In a latent-distance trap, JEPA-CTS improves success from 2.5% to 45.7% and reduces the lure rate from 62.3% to 16.7%. Code is available at https://github.com/fndrkanlayte/jepa_cts.

**Key findings**

- **Finding**: JEPA-CTS 把校准半径内的潜变量合并为抽象状态，只把带动作标签的记录转移当作边，在四个冻结 JEPA 骨干与四个像素控制域的 16 个组合上成功率全部高于匹配的 CEM 规划。
- **Inference**: 规划不再前向滚动预测器，预测误差就不会随深度累积，代价是可达性被限制在记录证据覆盖的范围内。
- **Recommendation**: 用冻结世界模型做零样本控制时，先编译一次转移记忆再用价值迭代求解节点奖励，不要为每个新任务重跑长程 rollout 搜索。

**Key figures**

*Framework - From rollout planning to compile-then-solve. (a) Planning as search over rollouts compounds predictor error over the horizon. (b) JEPA-CTS makes planning one solve over recorded memory, with*

![Zero-Shot Control from Latent World Models via Compiled Transition Memory - framework](res/2612.09657_framework.png)

*Result - JEPA-CTS: compile, solve, act. From a frozen JEPA encoder and predictor, ε-close latents merge and recorded κ-transitions become edges (no proximity edges), building the empirical MDP ˆ Mε.*

![Zero-Shot Control from Latent World Models via Compiled Transition Memory - result](res/2612.09657_result.png)

**Why this ranks #1**: 把 JEPA 式世界模型的测试时规划从「逐步 rollout 搜索」改成「一次编译 + 一次求解」：把校准半径内的观测合并成抽象状态、只保留记录到的动作转移作为边，得到支持受限的经验 MDP；四个冻结 JEPA 骨干 × 四个像素控制域共 16 个组合全部优于匹配的 CEM 规划，潜在距离陷阱任务成功率从 2.5% 提到 45.7%、诱导率从 62.3% 降到 16.7%。

---

### 2. QCG: Calibrated Directed Geometry for Planning with Visual World Models

**arXiv**: [2612.09709](https://arxiv.org/abs/2612.09709) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, visual-world-model, cost-to-go, quasimetric, goal-image-planning, calibration, Peking University | **Categories**: cs.AI | **Pages**: 17

**Authors**: Yuanpeng He; Pengqi Wang; Fangjing Li; Lijian Li; Qingsong Wen; Wenpin Jiao; Zhi Jin; Ceyao Zhang; Yaodong Yang; Yuanpei Chen

**Affiliation**: Peking University; Beijing Jiaotong University; University of Macau; PKU-PsiBot Joint Lab; Squirrel AI

**Abstract**

> Visual world models support goal-image planning by predicting the consequences of candidate actions. A short predicted trajectory may cover only the initial stage of a necessary detour, so endpoint similarity can undervalue a useful route. Evaluating this progress calls for an estimate of the remaining cost to reach the goal. We introduce Quasimetric Cost-to-Go (QCG), which learns a directed estimate of remaining steps from recorded trajectories and predicted states to evaluate this progress. QCG uses step-count targets from training trajectories to learn nonnegative weights for visual distance and continuation cost in action scoring. These weights determine how much visual error to accept for a lower continuation cost and remain fixed across goal and candidate-budget changes. Across five pixel-control tasks and five independent training runs, QCG achieves 93.20 +/- 0.40% mean success and surpasses recent state-of-the-art performance by 7.92 percentage points (9.29% relative). When all controllers use the minimum visual cost along each predicted rollout, QCG retains a 49.44-point fair gain on long-goal TwoRoom.

**Key findings**

- **Finding**: QCG 用训练轨迹的步数作上界学有向剩余步数，并在视觉距离与继续代价上拟合非负权重；五个像素控制任务、五个独立训练跑下平均成功率 93.20 ± 0.40%，RC-aux 为 85.28 ± 0.55%。
- **Inference**: 端点相似度会低估绕路型进展，只要给规划一个跨目标与候选预算固定的代价到终点估计，长目标场景就能被正确排序。
- **Recommendation**: 用视觉世界模型做目标图像规划时不要只比终点嵌入距离，额外加一个有向的剩余步数项，并对视觉距离与继续代价做尺度标定。

**Key figures**

*Framework - Calibrated progress for visual planning. (a) Encoded and imagined sources provide paired visual and directed features for joint calibration; the dashed arrow transfers encoded-source scores*

![QCG: Calibrated Directed Geometry for Planning with Visual World Models - framework](res/2612.09709_framework.png)

*Result - The QCG planning interface. Directed cost is learned on stopped encoded and predicted features. Training trajectories fit nonnegative scoring weights and a free intercept c before receding-h*

![QCG: Calibrated Directed Geometry for Planning with Visual World Models - result](res/2612.09709_result.png)

**Why this ranks #2**: 给视觉世界模型的规划补上「还有多少步才能到目标」这个有向估计：用训练轨迹的步数上界学非负权重，把视觉距离与继续代价标定到同一尺度；五个像素控制任务、五个独立训练跑下平均成功率 93.20 ± 0.40%，比最强匹配基线 RC-aux 高 7.92 个百分点，TwoRoom 长目标上在统一使用最小视觉代价的公平对比下仍保持 49.44 点优势。

---

### 3. Placing the Bottleneck: Spatial Latent Scene Representations for World Models

**arXiv**: [2612.11483](https://arxiv.org/abs/2612.11483) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, novel-view-synthesis, scene-tokens, spatial-placement, bottleneck, psnr, University of Manchester | **Categories**: cs.CV, cs.LG | **Pages**: 14

**Authors**: Maciej Lewandowski; Michael Pearce; Tsun-Yi Yang; Thomas J. Cashman

**Affiliation**: University of Manchester; Graphcore

**Abstract**

> Reliable models of the physical world must preserve geometric structure as they predict scenes across viewpoints. In novel view synthesis, highway architectures preserve observation-derived features and their camera provenance, achieving strong reconstruction quality at the cost of decoder-visible context that grows with the number of observations. Fixed bottlenecks compress observations into a bounded, reusable scene memory, often at the cost of reconstruction quality. We investigate how much of this gap arises from limited capacity and how much from losing the geometric relation between memory and renderer. In a scaled-down SVSM architecture, a fixed bottleneck still trails the highway by 1.5 dB even with the same number of tokens. We propose a spatially placed bottleneck variant of SceneTok that assigns each latent slot to a 3D region. A shared, parameter-free relation between patch-centre rays and latent cells guides both writes to memory and reads for rendering. On CLEVR-TR, spatial placement improves mean-scene PSNR by 3.04 dB with 500 scene tokens. Masking geometry-selected groups of cells produces localized changes in the rendered scene. On MultiShapeNet, spatial placement improves PSNR by 0.70 to 1.08 dB across six matched combinations of model scale and memory capacity. These results suggest that compact scene memories benefit from both capacity and a stable geometric relation to the renderer.

**Key findings**

- **Finding**: 在缩比 SVSM 架构里，把场景 token 加到与 highway 相同数量时差距仍有 1.5 dB；空间放置版本在 CLEVR-TR 上以 500 个场景 token 把平均场景 PSNR 提高 3.04 dB，且不增加可学习参数。
- **Inference**: 固定瓶颈的画质损失不只是压缩造成的，场景表示与渲染器之间缺少稳定几何关系是另一半原因。
- **Recommendation**: 设计有界场景记忆时，除了加大 token 数，还要让每个槽位绑定一个 3D 区域，并用同一套几何关系同时约束写入与读取。

**Key figures**

*Framework - Visual overview of the three scene-memory interfaces. (a) A highway preserves view- anchored context features and their camera provenance through the renderer. (b) A fixed bottleneck compres*

![Placing the Bottleneck: Spatial Latent Scene Representations for World Models - framework](res/2612.11483_framework.png)

*Result - Scaled-down SVSM on the CLEVR-TR dataset. Means over three training seeds; error bars and the shaded band show ±1 standard deviation.*

![Placing the Bottleneck: Spatial Latent Scene Representations for World Models - result](res/2612.11483_result.png)

**Why this ranks #3**: 定位世界模型固定瓶颈场景记忆的差距到底来自容量还是几何关系丢失：缩比 SVSM 上即使把场景 token 加到与 highway 相同数量，差距仍有 1.5 dB；改成「每个潜槽绑定一个 3D 区域」的空间放置瓶颈后，CLEVR-TR 上 500 场景 token 的平均场景 PSNR 提升 3.04 dB，MultiShapeNet 六组匹配配置提升 0.70 到 1.08 dB，且不增加可学习参数。

---

### 4. FGA-WAM: Flexible Grounded Acceleration Across Autoregressive and Non-Autoregressive World Action Models through Joint Video-Action Signals

**arXiv**: [2612.12151](https://arxiv.org/abs/2612.12151) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-action-model, acceleration, block-skipping, attention-fingerprint, latency, Duke University | **Categories**: cs.CV, cs.LG | **Pages**: 17

**Authors**: Jinhee Kim; Seokho Han; Dongwei Wang; Yuxi Zheng; Zijia Tang; Yudong Liu; Zishan Shao; Yuzhe Fu; Kang Eun Jeon; Yiran Chen; Jong Hwan Ko; Huanrui Yang

**Affiliation**: Duke University; Sungkyunkwan University; University of Arizona; Daegu Gyeongbuk Institute of Science and Technology (DGIST)

**Abstract**

> World action models (WAMs) couple video prediction with action generation, but their inference cost remains a major obstacle to high-frequency closed-loop control. This bottleneck is particularly pronounced in architectures with separate action experts, where iterative action denoising accounts for 54-77% of per-call latency. Across inference calls, an action block may rederive an update it has already computed when both its input and visual context have changed little. We refer to this as "reasoning redundancy" and show that detecting it reliably requires jointly accounting for changes in both the action state and visual context. Based on this observation, we propose Flexible Grounded Acceleration (FGA), which uses a lightweight cross-modal attention fingerprint to identify and skip redundant blocks. Across four autoregressive and non-autoregressive WAMs, FGA skips 51.6-60.2% of action-expert blocks while keeping LIBERO success rates within 1.6 percentage points of dense inference. FGA achieves up to a 1.45x per-chunk speedup with almost no change in closed-loop rollout length, complementing existing visual- and step-level acceleration methods.

**Key findings**

- **Finding**: 独立动作专家架构中迭代动作去噪占单次调用延迟的 54% 到 77%；FGA 用跨模态注意力指纹在四个 WAM 上跳过 51.6% 到 60.2% 的动作专家块，LIBERO 成功率与稠密推理相差不到 1.6 个百分点。
- **Inference**: 只看块输入相似度不足以判断冗余，动作块输出还会随视觉上下文变化，必须联合两个信号才能可靠跳过。
- **Recommendation**: 给世界动作模型做推理加速时，缓存判定要同时纳入动作状态与视觉上下文的联合指纹，否则视觉变化时跳过决策会失效。

**Key figures**

*Framework - Share of per-call inference latency by phase. All policies run on LIBERO except HY-VLA (RoboTwin 2.0) and DreamZero (DROID).*

![FGA-WAM: Flexible Grounded Acceleration Across Autoregressive and Non-Autoregressive World Action Models through Joint Video-Action Signals - framework](res/2612.12151_framework.png)

**Why this ranks #4**: 指出世界动作模型里的「思考冗余」必须同时看动作状态与视觉上下文才能可靠检测：用跨模态注意力指纹跳过冗余的动作专家块，在四个自回归与非自回归 WAM 上跳过 51.6% 到 60.2% 的块，LIBERO 成功率与稠密推理相差不超过 1.6 个百分点，每个 chunk 最高加速 1.45 倍，而闭环 rollout 长度几乎不变。

---

### 5. Exploring Visual Representations for World-Action Models

**arXiv**: [2612.12528](https://arxiv.org/abs/2612.12528) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-action-model, representation-study, feature-forcing, out-of-domain, pretraining, HKUST | **Categories**: cs.CV, cs.RO | **Pages**: 32

**Authors**: Jiacheng Dong; Lin-Zhuo Chen; Fangyi Xu; Jiayi Zhang; Yongkun Wen; Kecheng Zheng; Yinghao Xu

**Affiliation**: HKUST; Nanjing University; University of Nottingham; Robbyant, Ant Group

**Abstract**

> In this paper, we study which visual representation a world-action model should use as its state, the space in which it predicts how a scene evolves and which actions to take. Specifically, we conduct a controlled study (VR4WAM) that varies only this space and trains more than 100 world-action models of the same architecture from scratch. We first compare single spaces, two reconstruction latents from video and image generators and four representation latents from pretrained encoders, and evaluate each in and out of domain: representation latents provide a better state, predominantly out of domain. We then study how to couple a representation latent with a second space, through aligning or input couplings: the second space helps when it serves as a training target rather than as an input, and as a target it lets the model attain the strengths of both spaces. These findings yield a simple yet effective recipe, a representation latent aligned to a second space by Feature Forcing. Pretrained on about 24,000 hours of robot data, the recipe outperforms models pretrained on either space alone and achieves state-of-the-art results on RoboTwin, RoboCasa, and, among memory-free policies, RoboDojo.

**Key findings**

- **Finding**: VR4WAM 从零训练了 100 多个同架构世界动作模型且只改变状态空间；预训练动作损失与域内成功强相关（干净场景 r = −0.80），但与域外成功相关性弱（随机场景 −0.53，LIBERO-Plus −0.52）。
- **Inference**: 第二个空间只有在充当训练目标时才有帮助，作为额外输入反而会稀释表征潜变量本身的信号。
- **Recommendation**: 选世界动作模型的状态空间时以域外成功率为准，不要用预训练损失排序；并把表征潜变量用特征对齐方式绑到另一个空间上。

**Key figures**

*Framework - The world–action model. Left: a frozen encoder turns the current and future frames into states. Middle, in training only: the world Transformer (World DiT) denoises the future states. Right,*

![Exploring Visual Representations for World-Action Models - framework](res/2612.12528_framework.png)

*Result - The pretraining action loss mainly tracks in-domain success. Success of each configuration’s RoboTwin or LIBERO-Plus policy against the pretraining action loss of its AgiBot policy, for six*

![Exploring Visual Representations for World-Action Models - result](res/2612.12528_result.png)

**Why this ranks #5**: 用受控实验只改变「状态空间」这一变量，训练了 100 多个同架构的世界动作模型：表征潜变量整体优于重建潜变量，且优势主要出现在域外；把表征潜变量与第二个空间做对齐（而不是并列喂输入）的配方在约 24,000 小时机器人数据预训练后超过任何单空间方案，并在 RoboTwin、RoboCasa 与无记忆策略中的 RoboDojo 上取得最好结果。

---

### 6. Integrating Symbolic and World Model Planning via Learned Abstraction and Concretization

**arXiv**: [2612.12812](https://arxiv.org/abs/2612.12812) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, symbolic-planning, latent-world-model, abstraction, concretization, multi-stage, Sogang University | **Categories**: cs.RO | **Pages**: 6

**Authors**: Sungjin Park; Woojin Lee; Junho Lee; Changjoo Nam

**Affiliation**: Sogang University

**Abstract**

> We propose a planning framework for multi-stage robotic manipulation using latent world models. We consider tasks in which some operations must be performed before others can succeed. Solving such tasks requires both task planning (i.e., which operations to perform and in what order) and continuous action planning (i.e., how to execute each operation). Existing world model planners either plan directly toward the goal observation or decompose tasks into shorter-horizon or object-centric subproblems. In both cases, the planner does not explicitly consider what each operation requires and achieves. Symbolic planning represents these as the preconditions and effects of operations and orders operations accordingly. However, symbolic planning alone cannot determine continuous actions and requires symbolic states that are not directly available from observations. Our framework SLING connects symbolic planning with a frozen latent world model through two learned mappings. Abstraction maps latent representations of observations to symbolic states for task planning. Concretization maps each planned operation to a latent subgoal for continuous action planning. During execution, SLING updates the symbolic state from observations to monitor each operation and replan when necessary. On OGBench Scene and Cube-Triple, compared with using the frozen latent world model alone, SLING raises the success rates from 3.7% to 57.8% and from 3.3% to 65.2%, respectively. SLING also outperforms other world model planners by more than 20 percentage points in overall success rate on both benchmarks.

**Key findings**

- **Finding**: SLING 用学到的抽象器与具体化器连接符号规划与冻结潜世界模型，在 OGBench Scene 上把成功率从 3.7% 提到 57.8%、Cube-Triple 上从 3.3% 提到 65.2%，比最强基线 WorldDP 高 20.9 与 33.4 个百分点。
- **Inference**: 多阶段任务的主要难点是「先做哪个操作」，只靠潜空间距离做规划会低估前置条件，因此需要显式的符号层。
- **Recommendation**: 面对有操作顺序要求的多阶段机器人任务，先用符号层排出操作序列再让潜世界模型负责连续执行，并在执行中监控操作完成情况以触发重规划。

**Key figures**

*Framework - An example of a multi-stage manipulation task. The locked drawer can be opened only after the red button is pressed. Since unlocking reduces the latent distance to the goal observation only sl*

![Integrating Symbolic and World Model Planning via Learned Abstraction and Concretization - framework](res/2612.12812_framework.png)

*Result - SLING connects symbolic planning with a frozen latent world model. Left: ①Grounding adds role embeddings to the patches of zt covered by object masks. ②Abstraction predicts whether each ground*

![Integrating Symbolic and World Model Planning via Learned Abstraction and Concretization - result](res/2612.12812_result.png)

**Why this ranks #6**: 把符号规划的前置条件-效果结构与冻结潜世界模型接起来：用学到的抽象器把潜状态映到符号状态做任务规划，再用具体化器为每个操作生成潜子目标；OGBench Scene 成功率从 3.7% 提到 57.8%，Cube-Triple 从 3.3% 提到 65.2%，比最强基线 WorldDP 分别高 20.9 和 33.4 个百分点。

---

### 7. ActRefiner: Spatially Grounded Action Conditioning for Precise Action Following in World Models

**arXiv**: [2612.13170](https://arxiv.org/abs/2612.13170) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, action-conditioning, world-model, action-benchmark, keypoint-trajectory, plug-and-play, Beihang University | **Categories**: cs.AI, cs.CV | **Pages**: 25

**Authors**: Changhao Ju; Donghai Hong; Yangbo Bian; Yaodong Yang; Juntao Dai; Jiaming Ji; Boyuan Chen

**Affiliation**: Beihang University; Institute for Artificial Intelligence, Peking University; Physis AI

**Abstract**

> World models learn real-world causal dynamics from action-conditioned videos. Applications in robotic data generation, motion planning, and policy evaluation require faithful action-conditioned visual predictions. However, existing methods largely prioritize visual quality over modeling the causal consequences of input actions. As a result, these models may generate visually plausible futures that do not faithfully follow the given actions. To address this limitation, we propose ActRefiner, an efficient plug-and-play module that enables predicted futures to follow the given actions more faithfully. ActRefiner spatially reweights the model's existing action-conditioning signals, concentrating them in action-relevant regions. Implemented as a Transformer with at most 200M parameters, ActRefiner requires only a single training run and can then be deployed across diverse world models. Meanwhile, we introduce ActBench, the first trajectory-based benchmark for precise action following in action-conditioned world models. By comparing generated and simulator keypoint trajectories, ActBench directly evaluates action-following fidelity and sensitivity to action perturbations without relying on black-box VLM judges. Across 9 world models, ActBench reveals that existing models struggle to faithfully respond to subtle action changes, with average errors of 69.8% in direction and 108.8% in magnitude. Across 9 world models, the same ActRefiner improves the aggregate action-following score by 21.0% while preserving video quality in every setting. This improved action fidelity further translates into downstream utility, increasing the F1 score of VLA outcome prediction by 9.8% over the corresponding unrefined world models. Notably, ActRefiner also mitigates optimistic bias in world-model-based policy evaluation, reducing false-success predictions by 28.7% on average.

**Key findings**

- **Finding**: ActBench 收录 10,164 组配对评测，在每个末端执行器平移轴上施加 137 个扰动幅度覆盖 8 个代表性基准动作，并另含三种机型各 100 个动作；9 个世界模型扰动下的平均方向误差 69.8%、幅度误差 108.8%，最高余弦相似度也只有 0.780。
- **Inference**: 端点准确不代表轨迹准确（DreamDojo 14B 端点方向分 0.920 但扰动方向分仅 0.247），世界模型必须单独评测对动作扰动的敏感度。
- **Recommendation**: 评估动作条件世界模型时不要只看视频质量，用生成与仿真的关键点轨迹对比直接测动作跟随保真度，并把 ActRefiner 这类轻量重加权模块作为通用补丁试一下。

**Key figures**

*Framework - ActRefiner selectively strengthens conditioning around the robot and its interaction region while preserving the back- ground. Bottom left: the trajectory produced by ActRefiner (red) follow*

![ActRefiner: Spatially Grounded Action Conditioning for Precise Action Following in World Models - framework](res/2612.13170_framework.png)

*Result - Overview of ActRefiner. Left: SAM 3 masks are pooled into token support P and supervise the spatial module on noisy latent zσ, producing Pθ. Right: Pθ is converted into weight map W and inje*

![ActRefiner: Spatially Grounded Action Conditioning for Precise Action Following in World Models - result](res/2612.13170_result.png)

**Why this ranks #7**: 针对动作条件世界模型「画面好看但不跟动作走」的问题，提出即插即用的 ActRefiner 做空间重加权：在不超过 200M 参数、只需一次训练的条件下，9 个世界模型上的动作跟随综合分提升 21.0%，同时显著缓解扰动下 69.8% 的方向误差与 108.8% 的幅度误差，基于世界模型的策略评估虚假成功预测平均减少 28.7%。

---

### 8. JanusWorld: Your World Generator is Also a World Memorizer

**arXiv**: [2612.13205](https://arxiv.org/abs/2612.13205) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, video-world-model, memory, video-diffusion, scene-consistency, revisit, Nanjing University | **Categories**: cs.CV | **Pages**: 12

**Authors**: Zhengxuan Wei; Hanzhuo Huang; Xinghui Li; Xu Guo; Xunzhi Xiang; Shengbin Guo; Shaofeng Zhang; Qi Fan

**Affiliation**: Nanjing University; ShanghaiTech University; Tsinghua University; University of Science and Technology of China

**Abstract**

> Video world models must preserve scene content throughout camera exploration and revisits. Existing methods retain selected historical frames or compress history with a separate encoder. Frame selection relies on predefined rules that may omit information needed for subsequent generation, while separate encoders require aligning their outputs with the generator's feature space. In contrast to these approaches, our core idea is to make the world generator its own memorizer. Memory writing and reading share a pretrained video diffusion transformer, so memory is formed within the feature space of the model that later uses it for generation. Its generative priors from large-scale video pretraining help compress history into representations suited to generation, while sharing reuses the generator's full capacity without additional memory encoder parameters. We introduce JanusWorld with a two-pass training strategy that encodes historical chunks independently in parallel, then uses their accumulated memory for joint prediction and reconstruction to learn both the retention and use of historical information. At inference, the final denoising call integrates memory compression into generation by producing both video and compact memory without a separate encoding pass. On MBench, JanusWorld outperforms the strongest baseline by 7.56 points. On MIND, it reduces LPIPS by 16.7% over the strongest LPIPS baseline.

**Key findings**

- **Finding**: JanusWorld 的记忆读写与生成共享同一个预训练视频扩散 Transformer（Wan2.2-TI2V-5B），每个 chunk 的 7,800 个视频潜 token 只需 K = 500 个记忆 token；MBench 上超过最强基线 7.56 点，MIND 上 LPIPS 降低 16.7%。
- **Inference**: 把历史压缩交给生成器自身的生成先验，既省掉独立记忆编码器的对齐负担，也让记忆天然处在后续生成要用的特征空间里。
- **Recommendation**: 要做长程一致的视频世界模型，优先考虑让生成器同时承担记忆写入，而不是另加一个需要对齐的外部记忆编码器。

**Key figures**

*Framework - We present JanusWorld, which preserves scene appearance and spatial layout across exploration and revisits. The examples show a village revisited after about a minute, long-range indoor trav*

![JanusWorld: Your World Generator is Also a World Memorizer - framework](res/2612.13205_framework.png)

*Result - Memory formation in video world models. (a) Generated frames are retained as visual memory. (b) A separate encoder transforms them into compact memory. (c) JanusWorld uses the generator itse*

![JanusWorld: Your World Generator is Also a World Memorizer - result](res/2612.13205_result.png)

**Why this ranks #8**: 让视频世界模型自己当记忆器：读写共享同一个预训练视频扩散 Transformer，记忆写在生成器自己的特征空间里，因此不需要额外的记忆编码器对齐；两阶段训练（并行独立编码历史块，再用累积记忆做联合预测与重建）后，在 MBench 上超过最强基线 7.56 点，在 MIND 上 LPIPS 相对最强 LPIPS 基线降低 16.7%。

---

### 9. Cloning Atari Worlds: Learning Games in the Weights

**arXiv**: [2612.13841](https://arxiv.org/abs/2612.13841) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, atari, learned-simulator, exact-prediction, discrete-state, world-cloning, University of California | **Categories**: cs.CV | **Pages**: 19

**Authors**: Zaishuo Xia; Shawheen Naderi; Weyl Lu; Yubei Chen

**Affiliation**: University of California, Davis

**Abstract**

> Can a world model clone Atari games inside its weights faithfully enough to replace the original simulator? Such a clone would turn interaction data into a reusable environment for sustained play and policy learning. We introduce Cloning Atari Worlds (Claws), which learns neural game simulators from interaction data. Evaluation with agents unseen during world-model training covers 17,290 complete episodes across 26 Atari games, with episodes lasting up to 20,000 frames. Claws achieves 99.999% exact next-state prediction accuracy across 119 million frames, with 93.4% of complete episodes reproduced without a single incorrect state from the first frame to the last. Agents trained entirely within Claws transfer directly to the original games, matching the performance of agents trained in those games. The key is to commit predicted states to discrete values at every step. Correctly recovered states carry no residual approximation error into subsequent transitions, allowing models trained on single-step transitions to sustain exact rollouts for thousands of steps. These results demonstrate the feasibility of world cloning through learning and highlight its promise for building world models that can serve as simulators themselves.

**Key findings**

- **Finding**: 在 26 个 Atari 游戏、17,290 段完整回合（单回合最长 20,000 帧，SEAQUEST 的未截断回合可达 108,000 帧）上，Claws 在 119 million 帧上达到 99.999% 的下一状态精确率，93.4% 的回合全程没有一次错误状态。
- **Inference**: 每步把状态重新离散化提交是关键——正确恢复的状态不带残差，单步训练的世界模型因此能维持上万步的精确 rollout。
- **Recommendation**: 用学习出来的世界模型替代模拟器训练策略时，先检查它能否整回合零错误地跑完，而不只是单步预测准确率高。

**Key figures**

*Framework - A world model that is learned and exact. (a, left) Starting from the first state x1 and given only the actions at, our world model predicts each next state ˆxt+1 from its own previous predic*

![Cloning Atari Worlds: Learning Games in the Weights - framework](res/2612.13841_framework.png)

*Result - A learned world that runs on a digital state. From left to right. State: the world is a row of bytes xt ∈{0, . . . , 255}n that holds every quantity determining the next step, whether on scr*

![Cloning Atari Worlds: Learning Games in the Weights - result](res/2612.13841_result.png)

**Why this ranks #9**: 问世界模型能否在权重里忠实克隆 Atari 游戏到足以替代原模拟器：26 个游戏、17,290 段完整回合（单回合最长 20,000 帧）上，下一状态精确预测准确率达 99.999%（1.19 亿帧），93.4% 的完整回合从第一帧到最后一帧零错误；关键在于每步把预测状态重新离散化提交，正确恢复的状态不会把近似残差带入下一步。

---

## 具身智能与机器人学习 · `embodied_ai` (11 papers)

11 篇集中在「记忆、接触与真机 RL」。记忆与信用分配：RAEM 用语义索引做按需检索式关键帧记忆，把写入与释放决策建模为 RL 动作并以 hindsight reward 事后归因，RoboMemArena 达 50.0% TSR 与 63.1% CSR（基线 38.5% 与 55.2%）。真机 RL：DEPO 复用 SFT 示教预训练 dynamics model 与 value function 为 flow-matching 策略提供 model-based 梯度，接触密集任务在 SFT 近零时 75 分钟达 96.7%；Phycoder 用 SPARK 框架把 Qwen3.8-27B 训成原生机器人策略，LIBERO 40 任务 75.0% 超越 PEAR 74.4%，只用 3.1k H100 GPU 小时。免训练干预：把冻结 VLA 自身在指令与中性提示下的差分写回图像 key/value，抓取率从 50.8% 提到 94.2%。仿真与规模化：SpatialRT 用纯 CUDA 渲染解锁 65,535 并发世界与 1.01M FPS，1.1B VLA rollout 提速 397.7 倍；Steer-S1 用 6,500 小时 SteerData 预训练，扩展数据下成功率提升 55 个百分点。

### 10. RAEM: Retrieval-Aware Episodic Memory with Hindsight Credit Assignment for Long-Horizon Robotic Manipulation

**arXiv**: [2612.12668](https://arxiv.org/abs/2612.12668) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, episodic-memory, hindsight-credit, reinforcement-learning, long-horizon, manipulation, Fudan University | **Categories**: cs.LG, cs.RO | **Pages**: 16

**Authors**: Deshu Chen; Yuchen Liu; Xigui Li; Chao Qu; Yuan Qi

**Affiliation**: Fudan University; Shanghai Academy of Artificial Intelligence for Science

**Abstract**

> Long-horizon manipulation requires acting on information that is no longer visible in the current observation. We study episodic memory for hierarchical vision-language-action policies, in which a high-level model retains keyframes and retrieves them for later decisions. Prior systems organize memory as a flat buffer and use task-agnostic heuristics to decide what to store, without considering whether a frame will later be useful. We present RAEM (Retrieval-Aware Episodic Memory), built on two ideas. First, keyframe images remain the primary episodic evidence, while policy-generated labels and fixed text and visual representations form a lightweight semantic index that consolidates frames by meaning rather than temporal proximity and retrieves relevant images on demand; capacity-based eviction bounds the bank. Second, we formulate keyframe write and release decisions as reinforcement learning actions. An RL hindsight reward retroactively credits a write when its stored frame is retrieved in a successful later segment, while a storage cost encourages selective retention. We evaluate RAEM on two benchmarks with complementary long-horizon memory demands: RoboMemArena contains 26 tasks across four memory-dependent categories, while RoboMME standardizes 16 tasks spanning temporal, spatial, object, and procedural memory. The complete system improves over the strongest benchmark baselines: it achieves 50.0% TSR / 63.1% CSR versus 38.5% / 55.2% on RoboMemArena, and 41.63% versus 29.00% under SimpleSG and 60.00% versus 42.38% under GroundedSG on RoboMME. On RoboCerebra, it further raises average success from 16.55% to 25.43%. Under matched comparison settings, our method outperforms symbolic and context-integrated perceptual-memory baselines.

**Key findings**

- **Finding**: RAEM 把关键帧写入与释放建模为 PPO 动作，用后见奖励在后续成功片段检索到该帧时回溯给写入记功；RoboMemArena 上达 50.0% TSR / 63.1% CSR（最强基线 38.5% / 55.2%），RoboMME 的 SimpleSG 41.63%、GroundedSG 60.00%。
- **Inference**: 任务无关的启发式保留策略会存下以后用不到的画面，把「存不存」交给带后见信用的强化学习才能让有限记忆容量花在真正会被检索的帧上。
- **Recommendation**: 做长程机器人任务的分层记忆时，把记忆写入决策也纳入策略学习（用检索成功与否回溯记功），并给记忆库设硬容量上限做淘汰。

**Key figures**

*Framework - RAEM combines semantically indexed retrieval with learned memory control. (a) Semantic filtering and text– visual ranking recover the keyframe containing the cream cheese’s earlier location,*

![RAEM: Retrieval-Aware Episodic Memory with Hindsight Credit Assignment for Long-Horizon Robotic Manipulation - framework](res/2612.12668_framework.png)

*Result - Hindsight credit assignment across PPO seg- ments. A keyframe written in an earlier segment receives retrospective credit when it is retrieved in a successful later segment. The recall term*

![RAEM: Retrieval-Aware Episodic Memory with Hindsight Credit Assignment for Long-Horizon Robotic Manipulation - result](res/2612.12668_result.png)

**Why this ranks #10**: 把「要不要存这一帧」变成可学习的强化学习动作：关键帧图像仍是一手证据，策略生成的标签与固定文本、视觉表征只做轻量语义索引与按需检索，写入与释放由 PPO 决策并用后见奖励回溯记功；RoboMemArena 上 TSR/CSR 达 50.0%/63.1%（最强基线 38.5%/55.2%），RoboMME 的 SimpleSG 与 GroundedSG 分别达 41.63% 与 60.00%。

---

### 11. Efficient Real-World RL Post-Training in OOD Environments

**arXiv**: [2612.15351](https://arxiv.org/abs/2612.15351) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, real-world-rl, dynamics-model, value-function, flow-matching, post-training, University of Michigan | **Categories**: cs.RO | **Pages**: 8

**Authors**: Fan Yang; Ziqian Wang; Jialan Wu; Dmitry Berenson

**Affiliation**: University of Michigan; Samsung Research America

**Abstract**

> Pretrained robot policies, such as Vision-Language-Action (VLA) models, can fail after supervised fine-tuning (SFT) when the task setup changes, especially on contact-rich tasks. Real-world reinforcement learning (RL) is widely used to adapt such policies, but when the SFT policy rarely succeeds in the target environment, existing real-world RL methods become inefficient and can fail to improve the policy. We study real-world RL in such out-of-distribution (OOD) target environments. Unlike most real-world RL methods, we collect no additional demonstrations in the OOD target environment, and instead reuse the demonstrations already collected for SFT. Our key insight is that the dynamics and the task progress captured by the demonstrations transfer to the OOD target environment even when the demonstrated actions do not. We propose DEPO, Dynamics-guided Exploration and Policy Optimization, which pretrains a dynamics model and a value function from the demonstrations, and uses both models to steer the exploration of the policy and to provide model-based gradients for optimizing flow-matching policies. On two contact-rich real-world tasks where the SFT policy has a near-zero success rate, DEPO reaches a success rate of 96.7% within 75 minutes of wall-clock training time and 73.3% within 54 minutes, while the strongest baseline reaches 56.7% and 13.3% with the same number of training episodes. Project page: https://um-arm-lab.github.io/DEPO/

**Key findings**

- **Finding**: DEPO 在两个接触丰富的真实任务上分别于 75 分钟内达到 96.7%、54 分钟内达到 73.3% 的成功率，而同样训练回合数下最强基线只有 56.7% 与 13.3%；仿真中 SFT 成功率为 0% 的两个任务上 DEPO 在 320 个训练回合内到 69% 与 91%，无基线超过 20%。
- **Inference**: 演示里真正可迁移的是动力学与任务进度而不是具体动作，所以即便动作在新环境失效，预训练的动力学模型仍能给出有效的探索方向。
- **Recommendation**: 在分布外真实环境做策略后训练时，先用原演示环境的数据预训练一个轻量动力学模型和价值函数，再用它们引导探索，而不是直接采新演示。

**Key figures**

*Framework - DEPO uses demonstrations beyond imitation for real-world RL post-training. In addition to the policy, DEPO pretrains a dynamics model and a value function from the demonstrations, and uses bot*

![Efficient Real-World RL Post-Training in OOD Environments - framework](res/2612.15351_framework.png)

*Result - Top: for exploration, DEPO steers the policy toward high-value action chunks: the policy samples N candidate action chunks, the dynamics model predicts the latent state reached by each candida*

![Efficient Real-World RL Post-Training in OOD Environments - result](res/2612.15351_result.png)

**Why this ranks #11**: 针对 SFT 策略在分布外真实环境几乎不成功、导致真实世界 RL 低效的问题，DEPO 不再采集新演示，而是从已有演示预训练动力学模型与价值函数，用它们引导策略探索并为流匹配策略提供基于模型的梯度；两个接触丰富的真实任务上 75 分钟内成功率达 96.7%、54 分钟内达 73.3%，而同样训练回合数下最强基线只有 56.7% 与 13.3%。

---

### 12. Phycoder: Physical Coding Model via Efficient Reinforcement Learning for Generalizable and Native Robot-Use

**arXiv**: [2612.15470](https://arxiv.org/abs/2612.15470) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, physical-coding, reinforcement-learning, vla, libero, context-length, Tsinghua University | **Categories**: cs.LG, cs.RO | **Pages**: 16

**Authors**: Xvyuan Liu; Honglin Zhang; Zhiheng Zheng; Zhaolu Wang; Zhuohang Li; Jingbo Xu; Yuwei Du; Jianjie Fang; Xin Zhang; Rongze Tang; Wentao Jiang; Zinuo Zhang

**Affiliation**: Tsinghua University; Manifold AI; Zhongguancun Academy; Xi’an Jiaotong University

**Abstract**

> Turning generalist vision-language models into native robot-use agents via online reinforcement learning promises to unify reasoning and physical control without demonstrations or bespoke action heads. Yet existing end-to-end RL pipelines concatenate every past frame and thought into one growing transcript, spending 33k H100 GPU-hours on LIBERO while hitting 256k context limits, whereas distillation pipelines rely on closed-source teachers and external 3D tools that sacrifice native reasoning. We trace this bottleneck to two root causes: conflating per-turn deliberation depth with cross-turn transcript length, and applying single-state text RL across branching physical trajectories. We present Phycoder, a physical coding model trained directly from binary simulation rewards via SPARK, our efficient robot-use RL framework. Inside a constant Markov state of live RGB views and verified physical receipts, Phycoder compiles scene understanding into executable 6-DoF motion chunks while preserving native <think>, optimized by SPARK through state-aligned credit assignment, balanced thought-action gradients, and frontier self-replay with zero demonstrations, zero 3D tools, and zero manual curricula. Trained from the Qwen3.8-27B base model across all 40 LIBERO tasks from Step 0, Phycoder surpasses PEAR at 75.0% versus 74.4% in 3.1k H100 GPU-hours, using over 10x less compute, 6.8x fewer interaction rounds, and zero context overflow. It further reaches 72.5% zero-shot on LIBERO-Plus, leading PEAR by 10.3 percentage points overall and doubling initial-state robustness to 80.0%.

**Key findings**

- **Finding**: 全历史式机器人 RL 平均每回合 19.7 轮、94k token，在 LIBERO 上耗 33k H100 GPU 小时并在 256k 窗口上溢出；Phycoder 用低于 14k token 的常数提示做到 0.0% 溢出，3.1k H100 GPU 小时达 75.0%（PEAR 74.4%），每胜一次只用 2.89 轮。
- **Inference**: 把每轮推理深度与跨轮历史长度解耦后，随回合数增长的算力开销被砍掉，机器人 RL 才有可能真正规模化。
- **Recommendation**: 做机器人 RL 时把上下文裁成常数大小的实时状态提示，并单独均衡思维 token 与动作 token 的梯度质量分配，否则推理文本会吃掉绝大部分梯度。

**Key figures**

*Framework - Training Phycoder, a physical coding model for native robot-use, via SPARK reinforcement learning. Panel a: Full-history robot RL re-encodes every past frame and reasoning trace, hitting a 2*

![Phycoder: Physical Coding Model via Efficient Reinforcement Learning for Generalizable and Native Robot-Use - framework](res/2612.15470_framework.png)

*Result - Overview of the Phycoder physical coding loop and SPARK reinforcement learning engine. Panel a: At each turn, Phycoder reads only live Main and Wrist RGB views, proprioception 𝑞𝑡, and verifi*

![Phycoder: Physical Coding Model via Efficient Reinforcement Learning for Generalizable and Native Robot-Use - result](res/2612.15470_result.png)

**Why this ranks #12**: 把机器人 RL 的上下文从「不断增长的全历史」改成常数大小的马尔可夫提示：只保留实时 RGB 视图、本体感知与已验证的物理回执，提示上限 14k token 且溢出率为 0.0%；用 SPARK 做状态对齐的信用分配与均衡的思维-动作梯度，从 Qwen3.8-27B 基座在 40 个 LIBERO 任务上从零训练，3.1k H100 GPU 小时达 75.0%，比 PEAR 的 74.4% 省下 10 倍以上算力与 6.8 倍交互轮次。

---

### 13. Hy-Embodied-Apexio-1.0: Always-On Perceptual Embodied X-agent for Interactive Operations

**arXiv**: [2612.13810](https://arxiv.org/abs/2612.13810) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, embodied-agent, mixture-of-transformers, always-on, latency, escalation, Tencent Robotics X | **Categories**: cs.AI, cs.RO | **Pages**: 37

**Authors**: Weijie Zhou; Yuyang Zhang; Zibo Zhang; Chengwei Zhu; Yufei Huang; Zeyu Huang; Yuchun Guo; Haitao Lin; Minghui Wang; Yubo Dong; Kaixuan Wang; Xingyu Zhou

**Affiliation**: Tencent Robotics X; Futian Laboratory; Tencent Hy Team

**Abstract**

> Autonomous robots operating continuously in open environments must organize behavior around extrinsic and intrinsic goals, deciding when to act, wait, or re-plan. This requires an uninterrupted perception-action loop balancing cognitive capability, responsiveness, and compute cost, avoiding per-step deliberation and fixed schedules that waste idle calls or miss critical events. We present Hy-Embodied-Apexio-1.0, a stratified embodied architecture decoupling an on-demand cognition tier from an always-on perception-action (PerAction) core via top-down delegation and bottom-up escalation. Cognition-Sys2 handles deliberative planning for complex tasks and escalated events, while Cognition-Sys1 grounds routine requests and subgoals in the current scene as goal tokens cached outside the control loop. PerAction unifies three experts in a latent Mixture-of-Transformers (MoT) backbone: a goal-blind Perception Expert, a goal-conditioned Action Expert for control and progress estimation, and an action-conditioned, goal-isolated Prediction Expert forecasting physical consequences during execution and standby. Prediction discrepancies or subgoal completion wake cognition on demand to reassess and re-plan. We pre-train this model family on up to 30.6k effective hours of cross-embodiment robot and human data. In continuous real-world operation, it matches periodic polling at 95% success while cutting Cognition-Sys2's input-token rate by 74%, and detects every scene event with only 5% empty-scene standby wake-ups. Out-of-loop goal caching keeps action latency at 7.8-28.1 ms across scales, faster than all compared VLAs and WAMs. On RoboTwin 2.0, with Cognition-Sys2 guidance, our flagship model reaches 79.4% average success (71.3% Clean-to-Random) at low latency, leading all compared baselines; in real-robot manipulation, it surpasses $π_{0.5}$ by 16.6 percentage points (83.3% vs. 66.7%).

**Key findings**

- **Finding**: Hy-Embodied-Apexio-1.0 在最多 30.6k 有效小时的跨本体机器人与人类数据上预训练；连续真实运行中按需升级与定期轮询同为 95% 成功率，却把 Cognition-Sys2 输入 token 速率降低 74%，且只有 5% 的空场景待机唤醒，动作延迟维持 7.8 到 28.1 ms。
- **Inference**: 预测误差与子目标完成度信号能替代人工设定的轮询周期，说明常开核里的「动作后果预测」分支才是判断何时该叫醒认知层的依据。
- **Recommendation**: 设计常开机器人系统时，把「何时需要深度思考」交给模型内部的预测误差与进度信号触发，而不是固定周期轮询或每步都调用大模型。

**Key figures**

*Framework - Stratified embodied architecture of Hy-Embodied-Apexio-1.0. Three tiers operate across distinct timescales, linked by top-down delegation (green arrows) and bottom-up escalation (red arrows).*

![Hy-Embodied-Apexio-1.0: Always-On Perceptual Embodied X-agent for Interactive Operations - framework](res/2612.13810_framework.png)

*Result - Functional architecture and cross-tier information flow of Apexio. Expanding Figure 1 into explicit module interfaces across three tiers: an on-demand Cognition tier (Router, Cognition-Sys2 wi*

![Hy-Embodied-Apexio-1.0: Always-On Perceptual Embodied X-agent for Interactive Operations - result](res/2612.13810_result.png)

**Why this ranks #13**: 把具身智能体拆成「按需认知层 + 常开感知-动作核」：Cognition-Sys2 只处理复杂任务与升级事件，Cognition-Sys1 把常规请求落地为控制环外缓存的目标 token，PerAction 用潜空间混合 Transformer 统一感知、动作与预测三个专家；连续真实运行时成功率与定期轮询持平（95%）而把认知层输入 token 速率降低 74%，动作延迟维持在 7.8 到 28.1 ms。

---

### 14. Steering Frozen Vision-Language-Action Policies via Training-Free Instruction Write-Back

**arXiv**: [2612.14234](https://arxiv.org/abs/2612.14234) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, vla, training-free, kv-cache, instruction-following, steering, University at Albany | **Categories**: cs.CV, cs.RO | **Pages**: 25

**Authors**: Yu-Fan Lin; Chih-Chung Hsu; Xin Li; Ming-Ching Chang

**Affiliation**: University at Albany, SUNY; National Yang Ming Chiao Tung University

**Abstract**

> Vision-language-action (VLA) policies follow instructions reliably on training scenes. However, given a new instruction in a familiar scene, a frozen policy often starts toward the named object and drifts back to the side its training prior prefers in closed loop. On two mugs differing only in color, $π_{0.5}$ aims its first action at the named mug on every start, yet picks it in only half of episodes, failing on the same side as visual feedback overwhelms the language cue. Probing nine VLA families, we find two regimes: instruction-infused (Type A) models carry language features into the image keys and values read by the action expert, while text-confined (Type B) models do not. In Type A models like $π_{0.5}$, this visual cue is too weak to resist the prior. Leveraging this property, instruction write-back amplifies the differential signal in image keys and values attended by the action expert without retraining, masks, or action-space guidance. At every call, it writes the frozen model's own difference between the instruction and a neutral prompt back at a fixed norm, needing no competing prompt. On fresh held-out starts, it lifts named-mug picks from 50.8% to 94.2% (a same-size random direction does nothing), outperforms tuned action guidance and Pathway-Separated Guidance in paired runs, and doubles LIBERO-CF success (11.4% to 22.8%) at a 4.05-point cost on original LIBERO.

**Key findings**

- **Finding**: 训练无关的 write-back 把指令与中性提示的差分按固定范数 r = 0.45 写回冻结模型读取的图像 K/V，在新起点上把 π0.5 的指定杯子抓取率从 50.8% 提到 94.2%，LIBERO-CF 三套件平均从 11.4% 提到 22.8%，原始 LIBERO 的代价是 4.05 个百分点。
- **Inference**: 指令感知的模型把语言信息带进了图像 K/V，只是幅值太弱；放大幅值就能压过训练先验，而文本受限的模型无法用同样办法。
- **Recommendation**: 冻结 VLA 在闭环里被先验带偏时，先判断该模型是否把指令写进了图像 K/V；若是，可用写回差分的方式零训练地放大语言信号。

**Key figures**

*Framework - A frozen VLA encodes the instruction in its image keys too weakly to resist its prior. Unsteered π0.5 picks the white mug under weak ∥∆K∥; training-free WriteBack (r=0.45) am- plifies it to*

![Steering Frozen Vision-Language-Action Policies via Training-Free Instruction Write-Back - framework](res/2612.14234_framework.png)

*Result - Overview of WriteBack, a training-free inference-time intervention on the frozen prefix K/V cache. (1) Input: Main/wrist RGB ot and referring prompt l paired with neutral prompt l0. (2) Froz*

![Steering Frozen Vision-Language-Action Policies via Training-Free Instruction Write-Back - result](res/2612.14234_result.png)

**Why this ranks #14**: 定位冻结 VLA 在闭环里跟不住指令的原因：π0.5 在两个只差颜色的杯子上首步总瞄向指定杯子，却只有一半回合真的抓住，说明语言信号弱而非缺失；训练无关的 write-back 把「指令与中性提示」的差分按固定范数写回动作专家读取的图像 K/V，新起点上指定杯子抓取率从 50.8% 提到 94.2%，LIBERO-CF 成功率从 11.4% 翻倍到 22.8%。

---

### 15. InteractVLA: Self-Improving Autonomous Driving through Imagined Interaction

**arXiv**: [2612.14504](https://arxiv.org/abs/2612.14504) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, driving-vla, world-model, imagined-interaction, grpo, planning, MoE Key Lab of Artificial Intelligence | **Categories**: cs.CV | **Pages**: 22

**Authors**: Pin Tang; Guoqing Wang; Xiangxuan Ren; Haoyu Zhao; Guodongfang Zhao; Liping Hou; Chao Ma

**Affiliation**: MoE Key Lab of Artificial Intelligence, AI Institute, Shanghai Jiao Tong University; National University of Singapore; Huawei Noah’s Ark Lab

**Abstract**

> Vision-Language-Action (VLA) models have shown strong potential for autonomous driving, yet their learning remains largely confined to fixed offline demonstrations. Such offline training provides little supervision from the states and consequences induced by the policy's own decisions, limiting continual self-improvement. We present InteractVLA, a framework for self-improving autonomous driving through imagined interaction. Rather than using predicted futures only for reasoning or action evaluation, InteractVLA converts action-conditioned future transitions into multi-step policy-induced experience for policy optimization. To enable efficient imagined interaction, we introduce an Asymmetric Action-Transition Dual Transformer that jointly performs action generation and transition modeling within a single forward pass, while compact transition tokens capture action-induced changes without reconstructing complete future observations. We further propose interaction-aware feedback to maintain reliable supervision as imagined states deviate from logged traffic, together with an interaction-specific return-to-go objective for temporal credit assignment under GRPO. On NAVSIM v1, NAVHARD, and Bench2Drive, InteractVLA achieves 93.2 PDMS, 41.2 EPDMS, and a Driving Score of 91.13, respectively. Under 5-second continued planning on NAVSIM, it achieves 88.3 PDMS, outperforming DynVLA by 8.4 points. These results demonstrate the effectiveness of learning from imagined interactions for self-improving autonomous driving.

**Key findings**

- **Finding**: InteractVLA 在 NAVSIM 上达 93.2 PDMS、NAVHARD 上 41.2 EPDMS、Bench2Drive 驾驶分 91.13；在 NAVSIM 做 5 秒持续规划得 88.3 PDMS，比 DynVLA 高 8.4 点，且相对标准 4 秒规划只掉 4.9 点（DynVLA 掉 11.8 点）。
- **Inference**: 持续交互时性能只小幅下降，说明动作条件转移学到的是对策略决策真正有约束力的后果，而不是单步视觉拟合。
- **Recommendation**: 让驾驶 VLA 自我提升时，把动作条件的未来转移直接转成多步策略经验做优化，并按交互回合给回报到终点做时序信用分配。

**Key figures**

*Framework - From decision-centric world modeling to imagined interaction. Existing approaches primarily use imagined futures within the current planning step, including (a) visual reasoning, (b) candida*

![InteractVLA: Self-Improving Autonomous Driving through Imagined Interaction - framework](res/2612.14504_framework.png)

*Result - Asymmetric Action-Transition Dual Transformer. The VLA predicts action tokens, which are decoded into a continuous driving trajectory. Transition queries attend to action representations and*

![InteractVLA: Self-Improving Autonomous Driving through Imagined Interaction - result](res/2612.14504_result.png)

**Why this ranks #15**: 把驾驶世界模型的想象未来从「只用于推理或评估动作」变成策略自身的训练经验：非对称动作-转移双 Transformer 在一次前向里同时做动作生成与动作条件转移建模，紧凑转移 token 代替完整未来观测重建，再配合交互感知反馈与 GRPO 下的交互专用回报到终点目标；NAVSIM 上 93.2 PDMS，5 秒持续规划下仍有 88.3 PDMS，比 DynVLA 高 8.4 点。

---

### 16. SpatialRT: Over 200x Acceleration for Photorealistic Embodied Simulation

**arXiv**: [2612.14607](https://arxiv.org/abs/2612.14607) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, cuda-renderer, simulator, throughput, rl-training, sim-to-real, Shanghai Artificial Intelligence | **Categories**: cs.AI, cs.LG | **Pages**: 22

**Authors**: Xukun Qin; Pingrui Zhang; Haotian Wang; Xianqiang Gao; Zhongrui You; Junli Liu; Delin Qu; Jiacheng Bao; Haoran Yang; Dong Wang; Zhigang Wang; Bin Zhao

**Affiliation**: Shanghai Artificial Intelligence Laboratory; Northwestern Polytechnical University

**Abstract**

> Training generalist embodied agents requires massive closed-loop interaction across manipulation, legged locomotion, indoor navigation, and 3D flight in one physical world. Yet existing simulators lock physics to heavy graphics pipelines, creating a visual concurrency wall: opening photorealistic cameras collapses single-GPU concurrency to ~1,000 worlds and stalls online training on headless compute clusters. We present SpatialRT, a standalone pure-CUDA rendering engine that completely decouples physics from visual rendering, paired with SpatialWorld, a city-scale interactive world connecting streets and airspace to enterable two-story interiors. SpatialRT compiles static geometry and global illumination in seconds into one shared O(1) GPU scene cache, fusing it in CUDA registers by metric depth with dynamic robots, objects, and peer agents stepped by any physics backend. Compatible with Unreal Engine 5, Isaac Lab, RoboLab, and MuJoCo in two lines of Python, SpatialRT unlocks 65,535 concurrent worlds (64x over workstation peaks) at 1.01M FPS (208x-2,466x over complex-scene simulators) across datacenter and desktop GPUs. SpatialWorld unites 17,288 indoor venues, 50,202 automatic doors, and 2.07M+ graspable objects with Matterport3D, InternScenes, OpenFlyV2, and SpatialWorld-Bench. Across multi-GPU clusters, SpatialRT delivers 342x-1,427x photorealistic simulation acceleration (378x on 48 GPUs; 397.7x on 1.1B OpenFlyV2 VLA rollouts), speeds up online RL and interactive imitation by 41.3x-140.9x, and enables co-resident 6B world-action model post-training on headless 80 GiB GPUs (5.6x render, 3.3x coupled speedup) with zero-shot transfer to live Unreal Engine 5.8.2.See the code and project page: https://github.com/xkqin/SpatialRT

**Key findings**

- **Finding**: SpatialRT 在 RTX 4090 上以 65,535 个并发世界跑到 1.01M FPS，在 A800 上为 543.8K FPS；多 GPU 集群上整体仿真加速 342 到 1,427 倍（48 卡 378 倍，1.1B OpenFlyV2 rollout 397.7 倍），在线 RL 与交互模仿提速 41.3 到 140.9 倍。
- **Inference**: 渲染不再绑定图形管线后，并发上限的瓶颈从图形调用转移到物理与显存，纯 CUDA 融合核才可能做到共享的 O(1) 场景缓存。
- **Recommendation**: 需要大规模在线 RL 的具身训练时，先把观测合成从物理后端里拆出来独立成渲染器，否则并发数会被图形管线锁死在千级。

**Key figures**

*Framework - SpatialRT overview. Completely decoupling physics from pure-CUDA rendering unlocks 65,535 concurrent photorealistic worlds across flight, manipulation, doorway traversal, and legged locomoti*

![SpatialRT: Over 200x Acceleration for Photorealistic Embodied Simulation - framework](res/2612.14607_framework.png)

*Result - Overview of the physics-decoupled SpatialRT pure-CUDA architecture. Offline baking (left) compiles complex 3D environments into one shared, read-only O(1) GPU scene cache of 360◦RGB-D probes*

![SpatialRT: Over 200x Acceleration for Photorealistic Embodied Simulation - result](res/2612.14607_result.png)

**Why this ranks #16**: 把物理仿真与视觉渲染彻底解耦成独立的纯 CUDA 渲染引擎，静态几何与全局光照在数秒内烘焙进共享的 O(1) GPU 场景缓存，从而在单卡上解锁 65,535 个并发世界与 1.01M FPS（较复杂场景仿真器快 208 到 2,466 倍），并把在线 RL 与交互模仿提速 41.3 到 140.9 倍。

---

### 17. RoboLive: Real-Time Robot Manipulation with Vision Language Models through Latent Grounding

**arXiv**: [2612.15093](https://arxiv.org/abs/2612.15093) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, latent-grounding, vlm, real-time, manipulation, attention-probe, University of Illinois Urbana-Champaign | **Categories**: cs.RO | **Pages**: 13

**Authors**: Bingxuan Li; Yizhuo Wu; Siqi Song; Rui Yang; Tong Zhang; Huan Zhang

**Affiliation**: University of Illinois Urbana-Champaign

**Abstract**

> General-purpose vision-language models (VLMs) enable robots to follow novel instructions without task-specific policy training, yet existing VLM-based agentic robots frameworks or robot use agents are too slow for dynamic environments, because they pause to generate code or invoke tools. Motivated by the hypothesis that the frozen VLM's internal attention already encodes rich spatial and action information, we present Latent2Target, a control interface that reads continuous action targets directly from VLM latents. The lightweight probe extracts these targets from attention maps after the prefill, requiring neither token decoding nor external perception models. The trained probe with Latent2Target localizes targets more accurately than decoded bounding boxes, decoded points, and VLM-assisted SAM~3, while running 17 times faster than decoded boxes. Built around Latent2Target, we develop RoboLive to leverage the VLM to compose compact motion blocks into task-specific plans, executed by a multi-rate harness that decouples event-driven composition, continuous latent grounding, and 20\,Hz control. On LIBERO-PRO evaluated without pausing the simulator, \SystemName{} succeeds 6 times faster than the strongest robot use agent baseline, and achieves the highest success rate at every time budget. On a real-time benchmark for grasping moving objects, RoboLive succeeds where all baselines fail, and it transfers zero-shot to a real robot without retraining.

**Key findings**

- **Finding**: Latent2Target 探针在留出帧上的定位精度优于解码边界框、解码点与 VLM 辅助的 SAM 3，速度是解码边界框的 17 倍；RoboLive 在不暂停模拟器的 LIBERO-PRO 上于 20 秒与 50 秒预算内分别解出 69.0% 与 80.2% 的回合，而没有任何基线解出一段，中位成功时间 11.7 秒对基线的 68.7 到 356.5 秒。
- **Inference**: 把离散决策解码与连续目标读取分离后，VLM 只需在事件时做推理，控制环里的连续部分不再被解码与外部感知拖慢。
- **Recommendation**: 做实时机器人操作时，让大模型只在事件层做任务编排，定位目标直接从冻结模型的注意力里用小探针读出，不要每步解码坐标或调用外部检测器。

**Key figures**

*Framework - RoboLive lets the frozen VLM control the real robot in real time: We present Latent2Target, where we train a learnable visual probe with relative small dataset in simulation to read action t*

![RoboLive: Real-Time Robot Manipulation with Vision Language Models through Latent Grounding - framework](res/2612.15093_framework.png)

*Result - Overview of RoboLive. (1) At events, the frozen VLM composes a short plan of motion blocks. (2) Four to five times per second, one prefill of the same VLM and a small probe on its attention*

![RoboLive: Real-Time Robot Manipulation with Vision Language Models through Latent Grounding - result](res/2612.15093_result.png)

**Why this ranks #17**: 主张冻结 VLM 的注意力里已经编码了空间与动作信息，于是绕过解码坐标与外部感知模型：Latent2Target 用轻量探针从 prefill 后的注意力图直接读出连续动作目标并用深度抬升到 3D，比解码边界框快 17 倍且定位更准；由此搭出的 RoboLive 用多速率框架把事件驱动的任务编排、连续潜定位与 20 Hz 控制解耦，LIBERO-PRO 上比最强机器人使用智能体基线快 6 倍。

---

### 18. GeoAuto: Output-Level Geometry Supervision for Driving VLAs

**arXiv**: [2612.15210](https://arxiv.org/abs/2612.15210) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, driving-vla, geometry-supervision, point-map, nuscenes, occupancy, XPeng Motors | **Categories**: cs.AI, cs.CV, cs.RO | **Pages**: 18

**Authors**: Feng Qiao; Wei Liu; Mingdian Liu; Chongruo Wu; Chenxi Lin; Qirui Wu; Jinyun Zhou; Yikai Wang; Yifeng Xiong; Nathan Jacobs; Jian Huang; Xianming Liu

**Affiliation**: XPeng Motors; Washington University in St. Louis; University of California, Irvine

**Abstract**

> Vision-Language-Action (VLA) models bring the world knowledge of vision-language models (VLMs) to end-to-end autonomous driving, but they are pre-trained on 2D image-text alignment and encode little metric 3D structure. Existing methods provide geometry to the VLM either at the input level, as LiDAR or estimated depth, or at the feature level, as the features of a frozen 3D foundation model. However, they share two drawbacks: the VLM receives geometry instead of learning it, and the external geometry source remains in the inference loop. GeoAuto instead supervises geometry at the output level: the VLM predicts a metric point map from its own visual tokens, and an occupancy expert predicts class-agnostic occupancy and its scene flow. The targets are built offline from LiDAR and 3D boxes, and all geometry heads are removed after training, so GeoAuto remains a camera-only VLA with the inputs and latency of its base model. In our ablation studies, output-level supervision improves planning at no inference cost, whereas input- and feature-level injection fail to improve planning despite adding 37-62% latency and nearly doubling memory usage. Moreover, output-level supervision is effective only when the target is class-agnostic and its gradients reach a fully trained vision encoder. GeoAuto achieves the best planning results among compared methods on nuScenes without ego status, the highest driving score on Bench2Drive, and the highest PDMS on NAVSIM.

**Key findings**

- **Finding**: 消融显示输入级与特征级几何注入额外增加 37% 到 62% 延迟并几乎翻倍显存，却未提升规划；输出级监督零推理开销且有效，但在冻结编码器下只能保留不到 60% 的收益，nuScenes 无 ego 状态时 ST-P3 协议下 L2 为 0.49 m、碰撞率 0.09%。
- **Inference**: 几何信息在 2D 预训练编码器里就已大量丢失，后层再学也补不回来，所以几何必须通过输出级监督逼出可用的度量结构。
- **Recommendation**: 给驾驶 VLA 加几何时，优先试输出级的点图与场景流监督并保证几何梯度能到达已充分训练的视觉编码器，而不是把 LiDAR 或 3D 特征塞进推理链。

**Key figures**

*Framework - Where geometry enters a driving VLA. (a) Input-level methods feed LiDAR or estimated depth into the VLM. (b) Feature-level methods inject the features of a frozen 3D foundation model. Both k*

![GeoAuto: Output-Level Geometry Supervision for Driving VLAs - framework](res/2612.15210_framework.png)

**Why this ranks #18**: 换了个位置给驾驶 VLA 补几何：不再把 LiDAR 或冻结 3D 基础模型的特征喂进 VLM，而是让 VLM 自己从视觉 token 预测度量点图，再用占据专家预测类无关占据与场景流，训练后把所有几何头移除；消融显示输入级与特征级注入虽然带来 37% 到 62% 的额外延迟和近两倍显存却没提升规划，输出级监督则在零推理开销下反而有效。

---

### 19. LoNG: Learning Unified Humanoid Locomotion, Navigation, and Gaze

**arXiv**: [2612.15247](https://arxiv.org/abs/2612.15247) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, humanoid, locomotion, navigation, gaze, multi-critic, Robotic Systems Lab | **Categories**: cs.RO | **Pages**: 26

**Authors**: Fan Yang; David Hoeller; Mitja Alge; Dylan Vogel; Julian Nubert; Nikita Rudin; Cesar Cadena; Marco Hutter

**Affiliation**: Robotic Systems Lab, ETH Zurich; Flexion Robotics AG

**Abstract**

> Humanoid navigation on rough terrain often uses perception, planning, and locomotion modules with fixed interfaces, or multi-stage teacher-student training. We present LoNG, which learns locomotion, navigation, and gaze in one policy and one training stage, without human motion references, a teacher policy, or pretrained modules. Learning them at once is hard: decisions range from subsecond balance corrections to route choices rewarded seconds later, and no label says where to look. LoNG separates these time scales in the objective: a dense stability channel and a sparse navigation channel each have their own critic and horizon. Navigation is learned from a goal reward that prescribes no path. Gaze is part of the action, guided by a self-supervised hindsight prior that rewards the head for having looked where the robot walked next. Each depth frame is reprojected into a robot-centric height grid that stays aligned as the head moves. In simulation, LoNG reaches 80.9% of goals on terrain with obstacles and mazes, against at most 20.2% with the same reward at a shared horizon. On the robot, one policy walks over stairs, detours around obstacles, and reaches goals beyond 20 m.

**Key findings**

- **Finding**: 分离视野后，同样奖励、同一 actor 与样本预算在带障碍地形上达到 80.9%（其中 77% 是 6 m 以外的目标）、迷宫 64.6%；而在共享视野下，单 critic PPO 只有 20.2%、分离奖励只有 12.1%，两者都到不了 6 m 以外的目标。
- **Inference**: 把不同时间尺度的决策塞进同一个 critic 会让稀疏的长程回报被稠密的短期信号淹没，导致机器只会站稳不会走路。
- **Recommendation**: 训人形导航策略时给稠密稳定与稀疏导航各配一个 critic 和各自的视野长度，并用自监督后见先验让头看向下一步要走的方向。

**Key figures**

*Result - Time scales of the task (top) and of the objective (bottom). Each kind of decision spans the approximate time until its outcome shows. Each reward channel extends to the return horizon of its*

![LoNG: Learning Unified Humanoid Locomotion, Navigation, and Gaze - result](res/2612.15247_result.png)

**Why this ranks #19**: 把人形机器人的平衡修正（亚秒级）与路线选择（数秒后才有回报）拆成各自的通道与各自的时间尺度：稠密稳定通道配稠密 critic，稀疏导航通道配稀疏 critic 和更长的视野，注视由自监督后见先验引导；仿真中带障碍与迷宫的地面上成功率达 80.9%，同样奖励但在共享视野下最多只有 20.2%，真机上单策略即可越过楼梯、绕开障碍并抵达 20 m 以外的目标。

---

### 20. Steer-S1: Scaling World-Action Models via Steerability Pretraining

**arXiv**: [2612.15277](https://arxiv.org/abs/2612.15277) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, world-action-model, steerability, vlm-guidance, pretraining, robo-twin, Hong Kong University of Science and | **Categories**: cs.CV, cs.RO | **Pages**: 27

**Authors**: Hanyang Yu; Haitao Lin; Qijin She; Wun Lam Yeung; Yu Liu; Yutong Wang; Jingbo Zhang; Zeyu Huang; He Zhang; Zeming Li; Ping Tan

**Affiliation**: The Hong Kong University of Science and Technology; Tencent Robotics X; Jilin University

**Abstract**

> Robotic manipulation requires both task-level reasoning and precise, efficient action execution. Vision-language models (VLMs) provide strong task understanding and long-horizon reasoning, but using them for direct robot control is costly and imprecise. World-action models (WAMs) and vision-language-action models (VLAs) execute manipulation efficiently through learned action priors, yet struggle to generalize to novel tasks. We introduce Steer-S1, a steerable WAM that combines these strengths by using an external VLM to specify what to do, which object to interact with, and how to move. Steer-S1 translates this guidance into precise actions while retaining the efficiency of learned action priors. We enable this capability through Steerability Pretraining on our 6,500-hour SteerData corpus, which aligns heterogeneous robot demonstrations with subtask instructions, target boxes, and 2D end-effector trajectories. We further propose Guidance Progress Modeling (GPM), which jointly predicts actions and future visual states to capture scene dynamics and progress toward the guided objective. As pretraining data scales, downstream success rises by 55 percentage points with our approach versus 11 points with standard WAM pretraining. In simulation, Steer-S1 achieves 80.1% overall success on RoboTwin 2.0 (+13.8 points in randomized scenes via VLM guidance) and leads on RoboDojo while using over 96% fewer VLM tokens and up to $22\times$ less wall-clock time per episode than direct VLM control. In real-world experiments, it performs fine manipulation independently and achieves over 85% success on complex reasoning and in-context learning tasks with VLM guidance.

**Key findings**

- **Finding**: SteerData 语料约 700K 回合、6,500 小时；预训练规模从 750 小时增到 6,500 小时时随机化 RoboTwin 任务成功率提升 55 个百分点，标准 WAM 预训练同预算下只提升 11 点；RoboTwin 2.0 总体 80.1%，干净场景 90.4%。
- **Inference**: 预训练时让动作流同时对齐子任务指令、目标框与 2D 末端轨迹，等于把「可被 VLM 引导」这件事写进了权重，所以推理时外部指引才接得上。
- **Recommendation**: 想让世界动作模型接受外部 VLM 指引，就在预训练阶段把演示与指令、目标框、末端轨迹对齐，而不是只在推理时拼提示词。

**Key figures**

*Framework - Steer-S1 translates high-level VLM guidance into fine-grained robot actions. Top: Frontier VLMs interpret complex tasks, while embodied policies provide fast, precise control. Bottom left: St*

![Steer-S1: Scaling World-Action Models via Steerability Pretraining - framework](res/2612.15277_framework.png)

*Result - Steer-S1 overview. (a) Steer-S1 predicts actions and future frames that show guidance progress. (b) At inference, it acts independently or follows VLM guidance updated from new observations.*

![Steer-S1: Scaling World-Action Models via Steerability Pretraining - result](res/2612.15277_result.png)

**Why this ranks #20**: 用「可转向性预训练」把外部 VLM 的高层指引对齐到世界动作模型的动作先验上：在 6,500 小时、约 700K 回合的 SteerData 语料里把异构机器人演示对齐到子任务指令、目标框与 2D 末端轨迹；预训练数据从 750 小时扩到 6,500 小时时，下游成功率提升 55 个百分点（标准 WAM 预训练只有 11 个点），RoboTwin 2.0 总体成功率达 80.1%。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- world_embodied axis final count: 20
- Wild-cards in this axis: 0
- Figure assets: 2026-12-10/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-10_world_embodied_entry.md`.
