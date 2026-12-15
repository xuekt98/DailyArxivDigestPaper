# Mine Arxiv Daily Digest - 2026-12-15 (具身智能与世界模型 Axis, 31 papers)

**Generated**: 2026-12-15 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-14 (announced 2026-12-15 01:00 UTC)

**Batch window**: 2026-12-08T19:00:00Z .. 2026-12-14T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: world_embodied (31 papers, base 18, cap 35)

**Directions**: world_model (7), embodied (24)

**Selection**: 31 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 世界模型、学习型模拟器与具身智能，含移动操作、人形控制、触觉反射、VLA 策略与真机部署

**Wild-card**: 0 篇 —— world_model 60 篇、embodied 260 篇够格候选都远超本轴 31 个席位，名额全部由同轴内更靠前的论文占满，没有启用任何补位名额。

本轴 31 篇 vs 基准 18，超基准 13 个名额：world_model 7 篇（基准 7，正好打满）、embodied 24 篇（基准 11，超 13）。world_model 的 6 篇 rel≥9 与 embodied 的 17 篇 rel≥9 全部入选，多出的名额来自其他轴让出——本轮 aigc_3d 让出 9 个、llm_mllm 让 1 个、duplex_speech 让 3 个，全轴没有 rel≥9 落选，未撞到轴上限 35。

---

## 世界模型与学习型模拟器 · `world_model` (7 papers)

7 篇几乎都在修「冻结世界模型的规划器不好用」。Preplay 用逆动力学提议动作、世界模型只做可达性验证，长绕路成功率 8.0% 升到 85.0%、模型调用少约 1,400 倍；Forward Proposals, Backward Anchors 不微调世界模型即让 Cube 从 56.5% 到 96.8%、AntMaze 从 68.7% 到 96.3%；FCP 用预测的未来上下文生成可执行子目标，Scene2 从 48.67% 升到 70.67%。表示侧 EgoExoWM 把智能体与环境拆开，OGBench 上高 13 个百分点且参数约为基线三分之一；FAWN 直接解码未来隐状态为路点，比 RAE-NWM 快约 8,300 倍。

### 1. EgoExoWM: Agent-Environment Factorization for World Models

**arXiv**: [2612.13857](https://arxiv.org/abs/2612.13857) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, agent-environment-factorization, analytical-ego-model, jepa, world-model, Advanced Machine Intelligence Labs | **Categories**: cs.RO | **Pages**: 17

**Authors**: Raktim Gautam Goswami; Prashanth Krishnamurthy; Mike Rabbat; Farshad Khorrami; Yann LeCun

**Affiliation**: Advanced Machine Intelligence Labs; Tandon School of Engineering, New York University; Courant Institute, New York University

**Abstract**

> World models learn system dynamics from observation, typically by training large networks to predict future states from the current state and actions. Most natural systems, however, split into an agent (ego) and the environment (exo) it acts on, such as a robot arm manipulating objects on a table. The full system may be high-dimensional and noisy, but the agent itself is low-dimensional and well defined, and its motion follows well-known deterministic equations. As such, learning the agent's dynamics from data spends capacity on a solved problem. We, therefore, propose EgoExoWM, a world model in which the agent predicts its own future states with a minimal analytical ego model, and these predictions condition a learned model that captures the agent-environment interaction. We show that this reduces the complexity of the dynamics the overall model must learn, so it needs significantly fewer parameters. In fact, on the OGBench Cube and Scene robotic tasks, EgoExoWM outperforms established baselines by 13 percentage points with roughly a third of their predictor parameters. Beyond saving compute, its ego model lets EgoExoWM adapt to changes in the agent, such as controller gains and frequencies, with minimal performance drop. Project Page: https://raktimgg.github.io/egoexowm-website/

**Key findings**

- **Finding**: 在 OGBench 的 Cube 与 Scene 任务上，EgoExoWM 以约三分之一的预测器参数超越既有基线 13 个百分点。
- **Inference**: 把智能体本身已知的解析动力学从学习中剥离，可显著降低学得交互模型的复杂度，从而用更少参数取得更高精度。
- **Recommendation**: 若世界模型中的机器人本体运动可解析描述，应先用解析模型预测本体状态，再只学习本体与环境的交互项，并把 ego 模型作为应对控制器参数变化的接口。

**Key figures**

*Framework - EgoExoWM (ours) leverages the natural split between an agent (ego) and its environment (exo): the agent predicts its own future states with a minimal ego model, and these predictions conditi*

![EgoExoWM: Agent-Environment Factorization for World Models - framework](res/2612.13857_framework.png)

*Result - EgoExoWM. The analytical ego model rolls the actions ak→k+K forward from rk to intended agent states, which condi- tion the environment interaction model to predict ˆek+K and ˆrk+K.*

![EgoExoWM: Agent-Environment Factorization for World Models - result](res/2612.13857_result.png)

**Why this ranks #1**: 把世界模型拆成智能体（ego）与环境（exo）：ego 用解析模型预测自身未来状态，学得模型只建模智能体-环境交互。在 OGBench 的 Cube 与 Scene 任务上比基线高 13 个百分点，且预测器参数约为基线的三分之一，并对控制器增益与频率变化更鲁棒。

---

### 2. Imagine Beyond, Plan the Next: Future-Context Planning with Latent World Models

**arXiv**: [2612.18243](https://arxiv.org/abs/2612.18243) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, latent-world-model, long-horizon-planning, subgoal-generation, closed-loop-planning, Beijing University of Posts and | **Categories**: cs.RO | **Pages**: 11

**Authors**: Zichen Ai; Shaobo Yang; Yuhao Sun; Hongtong Li; Ziyang Ma; Jiatong Du; Shixian Wang; Bin Fang

**Affiliation**: Beijing University of Posts and Telecommunications

**Abstract**

> Latent world models support visual planning by predicting action consequences in compact representation spaces. In long-horizon tasks, longer action-conditioned rollouts accumulate model error, while matching a distant goal over a short horizon provides insufficient guidance for intermediate behavior. To guide planning with latent world models toward long-horizon task completion, we propose Future Context Planning (FCP), which uses predicted future context to generate locally executable subgoals consistent with subsequent task progress. A Future Context Generator jointly predicts sparse later states, and an independent Future-Guided Subgoal Solver holds them fixed to condition every velocity update that generates the next target. The frozen world model scores candidate action sequences against this target to select local actions. Observation feedback updates both stages after execution. Across six simulated manipulation and navigation settings, readout analyses show the predictive utility of future context, structural comparisons support decomposed solving, and executed trajectories connect these improvements to subsequent progress and task completion. For manipulation, FCP-Generated improves Scene2 success from 48.67% with SAGE, the strongest evaluated existing baseline, to 70.67%. For navigation on FourRoom at H = 100, FCP-True achieves 100% success compared with 26% for H-JEPA. FCP completes 39 of 50 physical PushT trials.

**Key findings**

- **Finding**: 在 Scene2 操作任务上，FCP-Generated 把成功率从最强基线 SAGE 的 48.67% 提升到 70.67%；FourRoom 导航 H=100 时 FCP-True 达 100%，而 H-JEPA 为 26%。
- **Inference**: 长时程规划瓶颈不在近端动作搜索，而在于缺少与后续任务进度一致的子目标引导，预测未来上下文能补上这一信号。
- **Recommendation**: 使用冻结隐世界模型做长时程规划时，可先滚动预测稀疏远期状态作为固定条件，再由独立的子目标求解器生成近端目标，并在执行后用观测反馈更新两级。

**Key figures**

*Framework - Future-guided subgoal generation in latent space. Current and goal observations are encoded as zt and zgoal. Predicted future latent states (purple) provide fixed conditions for the generati*

![Imagine Beyond, Plan the Next: Future-Context Planning with Latent World Models - framework](res/2612.18243_framework.png)

**Why this ranks #2**: FCP 用预测的未来上下文生成局部可执行子目标，将未来上下文生成与近端子目标求解解耦，在冻结隐世界模型上闭环规划。Scene2 操作任务成功率从最强基线 SAGE 的 48.67% 提升到 70.67%，FourRoom 导航 H=100 时 FCP-True 达 100%（H-JEPA 为 26%）。

---

### 3. Don't Shoot from One End: A Preplay Planner for Frozen JEPA World Models

**arXiv**: [2612.21260](https://arxiv.org/abs/2612.21260) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, jepa-world-model, feasibility-test, graph-planning, long-horizon-planning, University of Southern California | **Categories**: cs.AI, cs.LG, cs.RO | **Pages**: 26

**Authors**: Zihan Jin; Shawn Li; Yuehan Qin; Defu Cao; Yue Zhao

**Affiliation**: University of Southern California

**Abstract**

> Pretrained JEPA world models predict latent dynamics accurately, yet planning with them fails on long-horizon tasks that require a detour. The cause lies in how planning is posed: existing planners fix only the current state and push the predicted future toward the goal, but latent distance does not measure reachability, so paths that must first move away from the goal lose to staying stuck at the obstacle. Fixing both the current state and the goal removes this bias but raises a harder question: in a frozen, unlabeled latent space, which transitions can actually be executed? We introduce Preplay, a planner built around a world-model-consistent feasibility test: a lightweight inverse dynamics model proposes the action for a latent step, and the frozen world model verifies whether it reaches its target. This one test lets Preplay stitch training trajectories into a graph of executable transitions, plan without backpropagating through the world model, and detect and replan around obstacles that are invisible in the image, using a single planner configuration shared across all environments and world models. Across four benchmarks and two families of world models, Preplay raises long-detour success from 8.0% to 85.0% with about 1,400x fewer world-model calls than sampling-based planning, outperforms a planner trained jointly with its world model, and lifts success under invisible obstacles from near zero to up to 66%.

**Key findings**

- **Finding**: 在四个基准、两类世界模型上，Preplay 把长绕路任务成功率从 8.0% 提升到 85.0%，同时世界模型调用次数比采样式规划少约 1,400 倍。
- **Inference**: 隐空间距离不能度量可达性，在冻结无标注隐空间里加入「逆动力学提议动作 + 世界模型验证目标」这一可行性检验，即可绕开单端 shooting 朝目标收敛的偏置。
- **Recommendation**: 用冻结 JEPA 做存在障碍或需绕路的规划时，优先采用可执行转移图加无反向传播搜索，并用单一规划器配置覆盖多个环境以利复用。

**Key figures**

*Framework - Preplay at a glance. Left: pixel observations (𝐼0, 𝐼𝑔) are encoded by a frozen JEPA world model with zero weight updates and zero backpropagation through the model (𝑃=0). Center: single-end*

![Don't Shoot from One End: A Preplay Planner for Frozen JEPA World Models - framework](res/2612.21260_framework.png)

*Result - How Preplay works (illustrated on a two-room navigation task). (a) Single-end shooting fixes only the start and optimizes the rollout’s end point; on a detour task every rollout ends at the*

![Don't Shoot from One End: A Preplay Planner for Frozen JEPA World Models - result](res/2612.21260_result.png)

**Why this ranks #3**: 针对冻结 JEPA 世界模型单端 shooting 偏向停滞不动的问题，Preplay 用逆动力学提议动作、世界模型验证可达性，将训练轨迹拼成可执行转移图且无需反传。四个基准、两类世界模型上长绕路成功率从 8.0% 升至 85.0%，世界模型调用约少 1,400 倍。

---

### 4. ExFlow: Learning Executable Control Plans through Rollout-Grounded Training across Diverse World Models

**arXiv**: [2612.16079](https://arxiv.org/abs/2612.16079) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, action-conditioned-world-model, flow-matching, rollout-grounded-training, visual-planning, Zhejiang University | **Categories**: cs.AI, cs.RO | **Pages**: 10

**Authors**: Jiaxiang Zhou; HaoRan Wang; Qiyuan Zhang; Xiao Liu; Yiqun Zhou; Fanqi Kong; Dehai Zhao; Ruoxiang Li; Ziming Zhao

**Affiliation**: Zhejiang University; Northwest Polytechnical University; Xi'an University of Technology; Shenzhen University

**Abstract**

> Effective visual planning with limited candidate budgets requires both executable control plans and goal-conditioned proposals that lead to favorable outcomes. We present ExFlow, a two-stage rollout-grounded framework for frozen action-conditioned world models. Stage 1 learns compact executable plans through a trajectory recognizer and history-aware decoder, supervised by action reconstruction and recursive multi-step rollouts. With this interface fixed, Stage 2 trains a goal-conditioned Flow through complete candidate rollouts, combining soft best-of-$N$ optimization with Flow Matching and paired-teacher regularization. At inference, ExFlow generates candidates in parallel, evaluates their predicted consequences, and executes the lowest-cost plan with observation feedback. On PushT, interface grounding reduces held-out recursive trajectory and endpoint errors by 59.8% and 74.7%, respectively. With the grounded interface fixed, proposal grounding raises Reacher success from 90.0% to 98.8%, averaged equally over candidate budgets $N \in \{2, 4, 8, 16, 32\}$. Across five LeWM tasks, ExFlow achieves 98.37% macro-average success, outperforming all compared methods on every task. On four tasks, it delivers $61.8\times$ to $84.0\times$ speedups over LeWM+CEM in batch-amortized cumulative online inference time. Adaptations to DINO-WM and JEPA-WM further demonstrate strong control performance and substantially reduced inference costs across diverse world-model architectures.

**Key findings**

- **Finding**: 在 PushT 上，接口接地把留出集的递归轨迹误差与端点误差分别降低 59.8% 和 74.7%；在五个 LeWM 任务上 ExFlow 取得 98.37% 宏平均成功率。
- **Inference**: 冻结世界模型下候选预算有限，先把「可执行计划接口」固定住、再训练目标条件提议，才能把提议质量稳定转化为控制收益。
- **Recommendation**: 在有限候选预算的视觉规划里分两步训练——先以动作重建和递归多步 rollout 学紧凑计划，再以完整候选 rollout 优化提议，并可并行生成候选后执行代价最低者。

**Key figures**

*Framework - Two-stage training: Stage 1 learns the executable plan interface, and Stage 2 trains the grounded Flow proposal with a frozen decoder and LeWM. The trajectory labels in (a) count action bloc*

![ExFlow: Learning Executable Control Plans through Rollout-Grounded Training across Diverse World Models - framework](res/2612.16079_framework.png)

*Result - Iterative raw-action CEM versus batched ExFlow inference.*

![ExFlow: Learning Executable Control Plans through Rollout-Grounded Training across Diverse World Models - result](res/2612.16079_result.png)

**Why this ranks #4**: 两阶段框架：阶段 1 用轨迹识别器与历史感知解码器学紧凑可执行计划接口，阶段 2 用完整候选 rollout 训练目标条件 Flow（soft best-of-N + Flow Matching）。PushT 上接口接地使递归轨迹与端点误差分别降 59.8% 和 74.7%，五个 LeWM 任务宏平均成功 98.37%，推理提速 61.8–84.0 倍。

---

### 5. Forward Proposals, Backward Anchors: Bidirectional Planning in Hierarchical World Models

**arXiv**: [2612.19224](https://arxiv.org/abs/2612.19224) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, hierarchical-world-model, jepa, backward-anchor, bidirectional-planning, Tsientang Institute for Advanced Study | **Categories**: cs.AI, cs.LG | **Pages**: 18

**Authors**: Yican Zhao; Haoyu Liu; Ruizhe Wang; Bolin Yang; Miao Xu; Fuji Yang; Bingo Wing-Kuen Ling; Zelin Zang

**Affiliation**: Tsientang Institute for Advanced Study; Zhejiang University; Southern University of Science and Technology; Institute of Automation, Chinese Academy of Sciences

**Abstract**

> Hierarchical world models plan from pixels by searching for action sequences whose predicted outcome matches a goal. Every plan grows forward from the current state, so when the direct route is blocked the most promising candidates all lead into the obstacle. We introduce FoBA, a planner for frozen hierarchical JEPA models that pairs learned forward proposals with a backward module. The module generates backward anchors, candidate plan endings conditioned on the goal that are spliced onto forward prefixes, and a reachability head that rejects splices moving away from the goal and ranks all candidates with a penalty calibrated to its held-out error. Without fine-tuning the world model, FoBA beats every released LeWM, H-JEPA and HWM model with its official planner on all seven standard and hard tasks of Push-T, Cube, AntMaze and FourRoom. On the same frozen model it lifts the official planner's success rate by up to 47 percentage points (pp), from 56.5% to 96.8% on Cube, 68.7% to 96.3% on AntMaze, 55.0% to 95.8% on a hard FourRoom layout and 3.5% to 50.5% on the hardest one, using no more model FLOPs per episode than the official planner (63% of them on AntMaze). With search budgets of up to eight times the default, the official planner's best tested configuration stays 5 to 39 pp below FoBA. On harder task variants the backward module adds up to 12.7 pp and cuts closed-door stalls by a quarter.

**Key findings**

- **Finding**: 在冻结的 LeWM、H-JEPA 与 HWM 上，FoBA 把官方规划器成功率最高提升 47 个百分点：Cube 56.5%→96.8%、AntMaze 68.7%→96.3%、最难 FourRoom 3.5%→50.5%，且每回合模型 FLOPs 不多于官方规划器（AntMaze 仅为其 63%）。
- **Inference**: 纯前向提议在直路被封时会集体撞向障碍，引入由目标反推的后向锚点能改变候选分布，而无需微调世界模型。
- **Recommendation**: 遇到冻结分层世界模型「候选全朝同一直路」的失败模式时，可为前向提议加目标条件后向锚点与可达性过滤，并用留出误差校准排序惩罚。

**Key figures**

*Framework - Overview of FOBA. Top: offline, from reward-free training data only, we fit a forward proposal policy πf, a backward policy πb*

![Forward Proposals, Backward Anchors: Bidirectional Planning in Hierarchical World Models - framework](res/2612.19224_framework.png)

*Result - Gain of the backward module by difficulty level. Success of FOBA with forward proposals only (blue) and the full FOBA (red) on the levels of Table 2, six runs per level; the red area is the*

![Forward Proposals, Backward Anchors: Bidirectional Planning in Hierarchical World Models - result](res/2612.19224_result.png)

**Why this ranks #5**: 面向冻结分层 JEPA 模型，把学得前向提议与目标条件后向锚点拼接，并以可达性头过滤和按留出误差校准的惩罚排序。不微调世界模型即全面超越 LeWM/H-JEPA/HWM 官方规划器，Cube 56.5%→96.8%、AntMaze 68.7%→96.3%，最高提升 47 个百分点且每回合模型 FLOPs 不增。

---

### 6. FAWN: Future-Aligned World-Model Navigation

**arXiv**: [2612.14854](https://arxiv.org/abs/2612.14854) | **Score**: 8.1 (relevance 9 x 0.7 + quality 6 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, image-goal-navigation, latent-world-model, waypoint-prediction, zero-shot-generalization, Sapienza University of Rome | **Categories**: cs.CV, cs.RO | **Pages**: 17

**Authors**: Shunmei Dong; Kristjan Jurij Tarantelli; Simone Ferrari; Giorgio Grisetti; Luca Di Giammarino

**Affiliation**: Sapienza University of Rome

**Abstract**

> Image-goal visual navigation requires predicting navigation trajectories toward visually specified targets while generalizing across diverse environments. Existing navigation world models often rely on future visual generation and candidate trajectory evaluation, introducing substantial computational overhead. In this paper, we propose FAWN (Future-Aligned World-Model Navigation) to directly predict navigation waypoints from future latent visual states. Given a goal image and a history of visual observations, a goal-conditioned transition model and an autoregressive forward model predict future latent representations without explicit action inputs or RGB reconstruction. A future-aligned decoder then maps each future latent state to its corresponding waypoint, directly connecting visual dynamics prediction with navigation trajectory generation. The framework is jointly trained using waypoint supervision and latent future prediction objectives. FAWN achieves competitive or superior performance across diverse benchmarks, generalizing effectively to the unseen EgoWalk dataset. In zero-shot closed-loop navigation on Habitat MP3D, it raises success rates at the 1 m and 0.2 m thresholds by about 11 and 30 percentage points over the strongest world-model baseline, RAE-NWM, while running $\sim$8,300$\times$ faster.

**Key findings**

- **Finding**: 在 Habitat MP3D 零样本闭环导航中，FAWN 在 1 m 与 0.2 m 阈值上成功率比最强世界模型基线 RAE-NWM 高约 11 与 30 个百分点，运行速度快约 8,300 倍。
- **Inference**: 导航世界模型不必生成未来图像或逐候选评估轨迹，直接在隐空间预测未来状态并解码为路点，既保精度又大幅降低开销。
- **Recommendation**: 做图像目标导航时，可用目标条件隐世界模型配合未来对齐解码器直接输出路点，并以路点监督与隐未来预测联合训练以泛化到未见环境。

**Key figures**

*Framework - Illustrative example of FAWN. From recent observations It−P :t and a goal image Ig, FAWN’s goal-conditioned world model predicts future latent states ˆzt+1:t+H, which are decoded into waypoi*

![FAWN: Future-Aligned World-Model Navigation - framework](res/2612.14854_framework.png)

*Result - Overview of the FAWN framework. A shared encoder Eθ maps the goal, past, and current images to latent feature maps of size C × h × w, with C = 512 and h = w = 7. The world model then rolls f*

![FAWN: Future-Aligned World-Model Navigation - result](res/2612.14854_result.png)

**Why this ranks #6**: 从目标图像与观测历史自回归预测未来隐视觉状态并直接解码为导航路点，不需动作输入或 RGB 重建。Habitat MP3D 零样本闭环中，1 m 与 0.2 m 阈值成功率比最强世界模型基线 RAE-NWM 高约 11 与 30 个百分点，同时快约 8,300 倍。

---

### 7. Deletion Tuning for JEPA World Models: Subtractive Adaptation for Robot Control

**arXiv**: [2612.20225](https://arxiv.org/abs/2612.20225) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, jepa, model-adaptation, binary-mask, robot-control, Applied Mathematics | **Categories**: cs.AI, cs.RO | **Pages**: 14

**Authors**: Jonathan Gallagher

**Affiliation**: Department of Applied Mathematics, University of Waterloo

**Abstract**

> Generalist pretrained robot world models may fail zero-shot when deployed under new camera viewpoints, lighting conditions, or visual settings. Existing remedies are largely additive, with Full Fine-Tuning (FFT) and Low-Rank Adaptation (LoRA) leveraging direct perturbations to model weights, sometimes inadvertently corrupting physical priors valuable to source-domain task performance. We ask whether large world models truly lack the representations necessary to accomplish downstream tasks, or whether potentially reusable dynamics are merely obfuscated by interfering circuits. We apply \emph{Deletion Tuning} to pretrained RoboJEPA predictors ($300\text{M}$--$4\text{B}$), learning only elementwise binary masks $\{0,1\}$ over MLP up-projections; changing none of the pretrained weights. Purely subtractive adaptation exhibits a clear scaling law: as model size grows, held-out adaptation performance converges to FFT while the fraction of MLP up-projection weights deleted decays monotonically. At $4\text{B}$, deleting $<1\%$ of total weights attains $96.7\%$--$98.5\%$ of the FFT improvement across held-out LIBERO test splits, while requiring only a $29.1$--$41.2\,\text{MiB}$ compressed binary mask at inference and matching FFT within $\pm 1.0\,\text{cm}$ in closed-loop MuJoCo rollouts. At $4\text{B}$, Deletion Tuning alone incurs $5.5\times$ less source-domain (DROID-100) forgetting than FFT and $3.3\times$ less than parameter-matched LoRA ($r{=}16$, single-seed), while reducing $3.75\,\text{s}$ ($15$-step) target-domain rollout error by $14.0\%$ relative to $4\text{B}$ FFT. We note that deletions concentrate in the final third of predictor blocks, and that independent seeds converge on overlapping deleted subnetworks ($12.2$--$12.7\times$ random chance).

**Key findings**

- **Finding**: 在 4B RoboJEPA 上，Deletion Tuning 只删除 <1% 的总权重即达到全量微调改进的 96.7%–98.5%，推理仅需 29.1–41.2 MiB 压缩二值掩码，源域遗忘比 FFT 少 5.5 倍、比 LoRA(r=16) 少 3.3 倍。
- **Inference**: 预训练世界模型并非缺少下游任务所需表征，而是被干扰回路遮蔽；模型越大、纯减法式适配越接近全量微调且删得更少。
- **Recommendation**: 在需保留源域物理先验的机器人世界模型适配中，可先尝试减法式掩码调优（只删不增），并注意删除集中在预测器最后三分之一块且不同种子收敛到重叠子网络。

**Key figures**

*Framework - Cross-scale transfer and inverse sparsity (300M →4B). Deletion Tuning converges to full fine-tuning with scale while deleting less. (a) Held-out 2-step rollout L1 on LIBERO-SPATIAL: Deletion*

![Deletion Tuning for JEPA World Models: Subtractive Adaptation for Robot Control - framework](res/2612.20225_framework.png)

**Why this ranks #7**: 对 300M–4B 的 RoboJEPA 预测器只学 MLP 上投影的二值掩码、不改预训练权重，呈现缩放律。4B 上删除 <1% 权重即达全量微调改进的 96.7%–98.5%，推理仅需 29.1–41.2 MiB 压缩掩码，源域遗忘比 FFT 少 5.5 倍、比参数匹配 LoRA 少 3.3 倍。

---

## 具身智能与机器人学习 · `embodied` (24 papers)

24 篇的主线是「换数据、换数据格式」。预训练数据：Lend Me Your Hands 用 17.5k 小时第一人称人类视频，不用机器人数据就拿到机器人预训练增益的约 90%；Ego-MINT 在 11,128 小时异质数据上训练通用 VLA；SPAR 用约 500K 真机轨迹打通预训练到多轮 RL。数据即策略：Dataset as Policy 把 300 小时触觉遥操作切成 contact snippet 连图，真机未见任务成功率 80% 对 18%。物理与接触：NablaEngine 在 4,096 个并行环境上比 MuJoCo Warp 快约 5 倍，0.6 秒内完成 90% 方块搬运；Beyond Force History 把力与位移联合编码，卡死按钮安全退出 73.3% 对 35.6%。

### 8. NablaEngine: Efficient Differentiable Simulation with Exact Gradients of Convex Soft-Contact Dynamics for Robotics

**arXiv**: [2612.14423](https://arxiv.org/abs/2612.14423) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, differentiable-simulation, contact-dynamics, exact-gradients, gpu-simulation, University of California | **Categories**: cs.AI, cs.RO | **Pages**: 6

**Authors**: Weyl Lu; Shaoxiong Yao; Gao Zhu; Weijie Lai; Yubei Chen

**Affiliation**: University of California, Davis; University of Illinois Urbana-Champaign

**Abstract**

> Differentiable simulation promises to make robot learning, planning and system identification more efficient by optimizing directly through dynamics. In practice, contact gradients can be expensive to compute, computed for a different contact model than the one used for simulation, uninformative before contact, and difficult to use through stiff dynamics or contact transitions. These challenges have motivated smoothed models and sampling-based methods. We introduce NablaEngine, a GPU physics engine for MuJoCo's convex soft-contact dynamics. We combine implicit differentiation of the converged contact solve with bitwise replay of collision geometry, a one-warp-per-world forward pass, and a single kernel that runs the adjoint of a whole control step. The exact backward pass differentiates the forward dynamics with respect to states, controls and physical parameters, and supported MuJoCo models run unchanged. On a humanoid benchmark, forward simulation is about five times as fast as MuJoCo Warp on the same GPU at matched batch sizes up to 4,096 worlds, and the backward pass takes less time than one forward step. Across the tested contact regimes, the dynamics closely match float64 MuJoCo and the gradients agree with float64 finite differences. These gradients enable planning through frictional contact (90% success on cube carrying within 0.6 s of optimization; 17% lower in-hand reorientation error than the best sampling planner by refining its plans with the gradient), fast training of humanoid tracking and in-hand reorientation policies (whole-body tracking in under 6 minutes on one GPU), trajectory correction through contact (a humanoid onto a 0.86 m platform in 16 of 18 trials, versus none for the policy alone), and accurate system identification (40 humanoid parameters to 0.16% error in 8 s).

**Key findings**

- **Finding**: 在最多 4,096 个并行 world 的匹配批大小下，NablaEngine 前向仿真约比 MuJoCo Warp 快 5 倍，反向传播耗时少于一次前向；基于梯度的规划在 0.6 s 内达 90% 方块搬运成功率。
- **Inference**: 用精确隐式微分对收敛的软接触求解做反向、且不改前向接触模型本身，就能让接触梯度同时可用于规划、策略训练与系统辨识。
- **Recommendation**: 需要在摩擦接触上做梯度优化时，优先选择前向与反向完全一致的精确可微引擎，而非平滑接触近似或纯采样规划；并可用其梯度精修采样规划器输出的计划。

**Key figures**

*Framework - Exact gradients of convex soft-contact dynamics in use. (a) In-hand cube reorientation with a policy trained through gradients (translucent: goal). (b) Gradient-based trajectory correction: fa*

![NablaEngine: Efficient Differentiable Simulation with Exact Gradients of Convex Soft-Contact Dynamics for Robotics - framework](res/2612.14423_framework.png)

*Result - One forward tape serves an exact reverse pass. Forward kernels (grey) record the converged step; one adjoint kernel per control step (blue) reuses stored factors and replays poses and contact*

![NablaEngine: Efficient Differentiable Simulation with Exact Gradients of Convex Soft-Contact Dynamics for Robotics - result](res/2612.14423_result.png)

**Why this ranks #8**: GPU 物理引擎，对 MuJoCo 凸软接触动力学做隐式微分，配合几何逐位重放与单 kernel 伴随求解给出精确梯度。最多 4,096 worlds 时前向约比 MuJoCo Warp 快 5 倍且反向少于一次前向；梯度规划 0.6 s 内 90% 方块搬运成功，8 s 内 40 个人形参数辨识到 0.16% 误差。

---

### 9. Lend Me Your Hands: Exploring Egocentric-Only Pretraining of World Action Models

**arXiv**: [2612.15069](https://arxiv.org/abs/2612.15069) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, egocentric-video, world-action-model, robot-pretraining, cross-embodiment, Shanghai Artificial Intelligence | **Categories**: cs.RO | **Pages**: 24

**Authors**: Kaiwen Song; Tenghui Wang; Kerui Ren; Yuping He; Jinkai Cui; Haoyu Guo; Chunhua Shen; Tao Lu; Junting Dong; Mulin Yu; Juyong Zhang

**Affiliation**: Shanghai Artificial Intelligence Laboratory; University of Science and Technology of China; Shanghai Jiao Tong University; Zhejiang University

**Abstract**

> Egocentric human video is becoming an increasingly abundant source of manipulation data, yet its value for robot learning remains poorly understood. Existing studies establish that egocentric pretraining benefits robot policies and that the benefit grows with scale, but they differ in how the data is used, which makes it difficult to determine what drives the benefit and how it compares with that of robot data. We therefore first determine how egocentric data should be used, through a controlled study of egocentric pretraining for world action models that varies one design choice at a time under a fixed model and robot post-training protocol. The study covers two aspects, how human actions should be represented and what role egocentric video plays, including the reference frame of actions, joint supervision, video-only pretraining, human appearance, and camera motion. We then apply the resulting recipe at scale, pretraining on 17.5k hours of egocentric data, and compare it against pretraining on 8.3k hours of robot data with the same number of training samples on LIBERO-Plus and RoboTwin. Without any robot data, egocentric pretraining achieves about 90% of the improvement that robot pretraining provides over training from scratch.

**Key findings**

- **Finding**: 在 17.5k 小时第一人称数据上预训练且完全不用机器人数据时，在 LIBERO-Plus 与 RoboTwin 上可达到机器人数据（8.3k 小时、同等训练样本数）预训练增益的约 90%。
- **Inference**: 第一人称人类视频能提供可迁移的操纵先验，收益关键更多在于动作如何表示以及视频在训练中扮演什么角色，而非数据来源本身。
- **Recommendation**: 若机器人数据稀缺，可先统一手/夹爪动作表示（如腕部参考系）做大规模第一人称预训练，再以固定的机器人后训练配方评估域外成功率。

**Key figures**

*Framework - Overview of the study design. (a) The video and action experts share attention, and the frozen understanding expert conditions the action expert. (b) Human and robot data share one 80-dimens*

![Lend Me Your Hands: Exploring Egocentric-Only Pretraining of World Action Models - framework](res/2612.15069_framework.png)

*Result - Egocentric data processing. (a) For sources without 3D hand annotations, we segment hands with SAM3 and reconstruct 3D hands and cameras with HaWoR. (b) Every hand is expressed as a wrist en*

![Lend Me Your Hands: Exploring Egocentric-Only Pretraining of World Action Models - result](res/2612.15069_result.png)

**Why this ranks #9**: 系统对照研究第一人称人类视频用于世界行动模型预训练的设计选择（动作表示、动作参考系、视频角色等），再在 17.5k 小时数据上规模化预训练，与 8.3k 小时机器人数据对比。完全不用机器人数据即达到机器人预训练相对从零训练增益的约 90%（LIBERO-Plus 与 RoboTwin）。

---

### 10. Emelia: An Exploration-Mastery-Distillation Loop for Generalizable Humanoid Locomanipulation

**arXiv**: [2612.16207](https://arxiv.org/abs/2612.16207) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, humanoid-locomanipulation, self-improvement-loop, dagger, reference-library, Zhejiang University | **Categories**: cs.LG, cs.RO | **Pages**: 7

**Authors**: Tongye Xu; Yumeng Liu; Yijun Fan; Jian Deng; Haojian Lu; Yiyi Liao; Rong Xiong; Yue Wang

**Affiliation**: Zhejiang University

**Abstract**

> Humanoid locomanipulation controllers act largely as reference trackers, so their capability is bounded by their reference library. Yet references from teleoperation, mocap, or generative models are costly, require retargeting, and may fail on the robot. We present Emelia, a self-improving loop that builds a destination-only policy and its robot-executable reference library jointly. Each round, an exploration policy attempts sparse targets, and executions passing outcome and process checks join the library. A mastery policy then rehearses these references in closed loop, and DAgger distills that feedback mastery back into the explorer. Unlike outcome-only filtering, tightened process checks prevent gait degradation and preserve cross-simulator transfer, while a diffusion world-action explorer accelerates OOD discovery. From 651 demonstrations, three rounds expand coverage from 32% to 100% and raise OOD success from 52.9% to 77.9%. On a Unitree G1, a policy distilled from the expanded library succeeds in 122/128 trials across six tasks with zero falls. Project page: https://nangongyeee.github.io/Emelia/

**Key findings**

- **Finding**: 从 651 条演示出发，Emelia 经三轮循环把参考动作库覆盖度从 32% 扩展到 100%，OOD 成功率从 52.9% 提升到 77.9%，在 Unitree G1 上六项任务成功 122/128 次且零跌倒。
- **Inference**: 把每次罕见成功当作「新的参考动作」而非直接模仿动作，并在闭环中掌握后再蒸馏回探索器，可同时扩展动作库与目的导向策略，收紧过程检查还能防止步态退化。
- **Recommendation**: 做稀疏奖励的全身人形 locomanipulation 时，可用探索-掌握-蒸馏循环替代一次性结果过滤，并加入过程检查以保持跨仿真器迁移能力。

**Key figures**

*Framework - Emelia. An exploration–mastery–distillation loop jointly expands a robot-executable reference library (32%→100% coverage, 52.9%→77.9% OOD) and destination-only control, transferring to Unitree*

![Emelia: An Exploration-Mastery-Distillation Loop for Generalizable Humanoid Locomanipulation - framework](res/2612.16207_framework.png)

*Result - The Emelia loop. πk*

![Emelia: An Exploration-Mastery-Distillation Loop for Generalizable Humanoid Locomanipulation - result](res/2612.16207_result.png)

**Why this ranks #10**: 面向人形全身 locomanipulation 的自提升闭环：探索策略尝试稀疏目标，通过结果与过程检查的执行加入参考库，掌握策略闭环复训后由 DAgger 蒸馏回探索者。从 651 条演示出发，三轮把覆盖度由 32% 升至 100%、OOD 成功率 52.9%→77.9%；Unitree G1 上六项任务 122/128 次成功零跌倒。

---

### 11. DexReach: GPU-Accelerated, Task-Driven Whole-Body Grasp and Contact-Aware Motion Generation with Online Safety Filtering

**arXiv**: [2612.17331](https://arxiv.org/abs/2612.17331) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, dexterous-manipulation, whole-body-grasp, task-wrench, contact-aware-motion, University of Maryland | **Categories**: cs.RO, eess.SY, math.OC | **Pages**: 29

**Authors**: Clinton Enwerem; John S. Baras; Calin Belta

**Affiliation**: University of Maryland

**Abstract**

> Task-driven multifingered manipulation requires contacts sustaining prescribed task wrenches within friction cones and effort bounds at the reached posture, alongside collision-free acquisition, waypoint transport, receptacle placement, release, and withdrawal. Because contact Jacobians and gravity torques vary across the chain, floating-hand load checks can fail after arm inverse kinematics (IK), leaving downstream constraints unverified until trajectories and feedback barriers are evaluated. We present DexReach, a GPU-accelerated, task-driven whole-body grasp, contact-aware motion, and online safety formulation. DexReach runs batched GPU signed-distance closure, arm IK, posture re-closure, and a batched GPU interior-point LP to certify polyhedral task-wrench sets ($3.01\times$ faster than C++ HiGHS at 3,584 LPs), ranks grasps lexicographically over receptacle-filtered GPU transfers ($15\times$ faster detours, 0.72 ms/query) and parallel perturbed rollouts, co-optimizes motion and forces in $O(Tn_b^3)$ work via a banded GPU Gauss-Newton solver over $T$ paired-knot blocks of dimension $n_b$, and reuses the shared GPU primitives in an online tilt, barrier, and wrench safety filter. Across 177 objects and four embodiments, DexReach completed 24% to 182% more transfers than decoupled floating-hand selection (10.9% to 14.6% gain), exceeded static capacity ranking by 2.6% to 9.4% and BODex/FRoGGeR by 12.5% to 45.8%, solved 99.2% vs. 87.5% of constrained motion queries (CAMP), lifted 88% vs. 56% of HOPE trials (GraspGen-X), and raised perturbed concurrent bimanual completion from 49.4% to 65.4%. On a physical 26-DoF bimanual robot, DexReach fused depth onboard an 8 GB Jetson Orin NX in 1.51 s, gated displaced grasps via tactile feedback, and completed closed-loop relocation around moving obstacles on an RTX 5070 Ti (4.3 ms solve, 24.3 ms RTT) and 8 GB Orin NX (36.0 ms solve, 54.2 ms RTT).

**Key findings**

- **Finding**: 在 177 个物体、四种本体上，DexReach 完成的转移数比解耦浮动手选择多 24%–182%，约束运动查询求解率达 99.2%（CAMP 为 87.5%），HOPE 抬起成功率 88%（GraspGen-X 为 56%）。
- **Inference**: 把手部接触与手臂 IK 后的重力矩变化放进统一的批量求解（姿势再闭包 + 内点 LP 认证 + 运动/力联合优化），比先选浮动抓取再做 IK 更可靠。
- **Recommendation**: 多指抓取与放置流水线可将旋量可行性与运动/力联合优化收拢到同一 GPU 批处理契约中，并在物理机上配合在线倾覆、障碍与旋量安全过滤器。

**Why this ranks #11**: GPU 加速的任务驱动全身抓取、接触感知运动生成与在线安全框架：批量 SDF 闭包、IK 后再闭包、批量内点 LP 认证多面体任务旋量集（3,584 个 LP 比 C++ HiGHS 快 3.01 倍），带状 Gauss-Newton 联合优化运动与力。177 物体四种本体上转移完成数比解耦浮动手选择多 24%–182%，约束运动查询求解 99.2% vs 87.5%。

---

### 12. Gesture-in-the-Loop: Continuous and Compositional Human-Robot Interaction with Vision-Language-Action Policies

**arXiv**: [2612.17870](https://arxiv.org/abs/2612.17870) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, vla-policy, gesture-guidance, online-interaction, action-chunk-stitching, China Mobile (Hangzhou) Information | **Categories**: cs.RO | **Pages**: 14

**Authors**: Deng Liang; Jiayin Deng; Gongxin Yao; Ji Ge; Yongsheng Zhao; Ziyi Yang; Han Gao; Lei Zhao; Baoping Cheng

**Affiliation**: China Mobile (Hangzhou) Information Technology Co., Ltd.

**Abstract**

> Executing a predefined task for a human is fundamentally different from interacting continuously with one. Despite advances in vision-language-action (VLA) models, how learned behaviors can be composed and adapted as human intentions and physical conditions evolve during execution remains underexplored. We introduce Gesture-in-the-Loop (GiL), a paradigm in which natural human gestures provide ongoing visual guidance to VLA policies, enabling online interaction switching under semantic dynamics and dynamic interaction matching under physical dynamics. Through atomic-to-compositional learning, unified VLA policies fine-tuned solely on independent atomic demonstrations generalize to interaction sequences and mid-execution switches unseen during fine-tuning, without explicit gesture classifiers or symbolic skill routing. Asynchronous inference and constrained feedforward-PD action-chunk stitching support responsive and continuous execution. We establish GiL-Bench, comprising 2,608 real-robot evaluation units across four VLA backbones and three interaction suites, supported by 3,074 recorded demonstrations. Experiments reveal a competence-adaptability gap: two backbones with identical static grasp success (82.3%) differ by 28.3 percentage points in mid-reach redirection. Across backbones, mean mid-execution gesture-switching success ranges from 81.3% to 95.3%, while reset-free four-gesture composition achieves 70.8%-87.5% success across all 24 tested permutations. Further results demonstrate adaptation to moving hands, direction-dependent contact switching, and improved task completion with asynchronous execution. Together, these findings highlight continuous interactive adaptation as a distinct dimension of VLA competence beyond fixed-goal task success.

**Key findings**

- **Finding**: 在 GiL-Bench（2,608 个真机评估单元、四种 VLA 骨干）上，静态抓取成功率同为 82.3% 的两个骨干在中途改向成功率上相差 28.3 个百分点；跨骨干的中途中止-切换成功率在 81.3%–95.3% 之间。
- **Inference**: 静态任务成功率无法反映 VLA 的在线交互适应能力，「能力-适应性差距」是独立于固定目标任务成功的另一维能力。
- **Recommendation**: 训练统一 VLA 时只需收集独立原子演示并把手势作为执行中的持续条件输入，同时用异步推理与受约束的 PD 动作块拼接保证响应与连续性。

**Key figures**

*Framework - Gesture-in-the-Loop (GiL). A human partner can revise the requested interaction or its spatial target while the robot is moving. Semantic dynamics require online interaction switching, where*

![Gesture-in-the-Loop: Continuous and Compositional Human-Robot Interaction with Vision-Language-Action Policies - framework](res/2612.17870_framework.png)

*Result - Multi-granularity atomic demonstrations and online composition. Each row shows a unified policy trained and deployed within one setting: stage-level primitives composed during handover to a*

![Gesture-in-the-Loop: Continuous and Compositional Human-Robot Interaction with Vision-Language-Action Policies - result](res/2612.17870_result.png)

**Why this ranks #12**: 以自然人手势为 VLA 策略提供持续视觉引导，支持语义动态下的在线交互切换与物理动态下的交互匹配；只用独立原子演示微调的统一策略可泛化到未见交互序列。建立 GiL-Bench（2,608 个真机评估单元、4 种骨干、3 套交互），中途手势切换成功率 81.3%–95.3%，四手势组合 70.8%–87.5%。

---

### 13. Ego-MINT: Learning Generalist Manipulation Policies from Ego-Centric Human and Robot Data

**arXiv**: [2612.19892](https://arxiv.org/abs/2612.19892) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, vision-language-action, heterogeneous-data, behavior-tokenization, cross-embodiment, Shanghai Jiao Tong University | **Categories**: cs.RO | **Pages**: 6

**Authors**: Renming Huang; Junxi Lai; Panpan Cai; Cewu Lu

**Affiliation**: Shanghai Jiao Tong University; Shanghai Innovation Institute

**Abstract**

> Training a foundational vision-language-action (VLA) policy across robot demonstrations, human demonstrations, and unlabeled egocentric videos faces embodiment mismatch and asymmetric supervision. Under this heterogeneity, exact trajectories rarely transfer, whereas abstract behaviors do. To this end, we introduce Ego-MINT, trained on 11,128 h of heterogeneous robot and human data. Ego-MINT maps human hands to virtual parallel-jaw grippers, anchors actions in the initial head-camera frame, and encodes videos and actions into a shared coarse-to-fine behavior vocabulary via latent alignment and cross-modal reconstruction. The policy performs next-scale autoregressive behavior-token prediction, trained with adaptive prefixes for videos and full sequences for actions, and uses a flow-matching expert to ground the behavior tokens in continuous actions. Experiments show that Ego-MINT outperforms representative foundation policies such as $π_{0.5}$ and GR00T in multi-task learning across LIBERO, RoboTwin, and RoboCasa365 and achieves significantly stronger out-of-distribution performance. Real-robot experiments show that Ego-MINT learns effectively from new human-robot data mixture.

**Key findings**

- **Finding**: Ego-MINT 在 11,128 小时异质数据上训练，包括 3,218 h 真机演示、4,077 h 仿真、1,933 h 带动作人类视频与 1,900 h 无标注第一人称视频，并在 LIBERO、RoboTwin、RoboCasa365 多任务学习上优于 π0.5 与 GR00T。
- **Inference**: 异质数据下精确轨迹难以迁移、抽象行为可以迁移，共享行为词表配合跨模态重建能把人类视频也纳入统一策略训练。
- **Recommendation**: 融合人类与机器人数据时，先把人的手映射为虚拟平行夹爪并把动作锚定到初始头部相机坐标系，再用流匹配专家把行为 token 落地为连续动作。

**Key figures**

*Framework - Overview of Ego-MINT. (a) A unified tokenizer maps videos and actions into shared behavior tokens, from coarse intent to fine execution details. (b) The policy learns from reliable video token*

![Ego-MINT: Learning Generalist Manipulation Policies from Ego-Centric Human and Robot Data - framework](res/2612.19892_framework.png)

*Result - Visual–action representation alignment. t-SNE of video and action latents (fv, fa) from 512 validation pairs. Colored pairs (128): move up, move down, rotate, and grasp.*

![Ego-MINT: Learning Generalist Manipulation Policies from Ego-Centric Human and Robot Data - result](res/2612.19892_result.png)

**Why this ranks #13**: 在 11,128 小时异质数据上训练通用 VLA（3,218 h 真机、4,077 h 仿真、1,933 h 带动作人类视频、1,900 h 无标注第一人称视频）：人类手映射为虚拟夹爪、动作锚定在初始头相机帧，并以粗细粒度共享行为词表做 next-scale 自回归预测。在 LIBERO、RoboTwin、RoboCasa365 上优于 π0.5 与 GR00T。

---

### 14. Beyond Force History: Coupled Force-Displacement Encoding and Active Probing for Contact-Rich VLAs

**arXiv**: [2612.21396](https://arxiv.org/abs/2612.21396) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, force-sensing, contact-rich-manipulation, active-probing, vla-policy, [unverified] | **Categories**: cs.RO | **Pages**: 7

**Authors**: Xuyu Fan; Jiaqi Fan; Jiarui Zhang; Xu Li; Yili Fu

**Affiliation**: [unverified]

**Abstract**

> Robots rely on force feedback for manipulation when contact is hard to observe. Yet policies interpreting force history in isolation overlook end-effector motion under load. Initial resistance buildup and end-travel jams can generate nearly identical short force trajectories despite requiring opposite actions. For a button-pressing robot, releasing before the click fails the press, while pushing a jammed button risks damaging the mechanism. To address this, we develop a vision-language-action (VLA) policy that relates the force a robot feels to the motion it achieves. Starting at contact onset, the policy jointly encodes wrist force and torque with measured end-effector displacement in its first temporal layer, preserving how load and motion evolve together. For contact regimes where passive observations remain ambiguous, the controller triggers a brief, task-specific probe via observable contact rules, such as unloading and reloading along the contact axis. It stores the resulting response in memory so that the policy can use it even after the probe has left the observation window. We evaluate the policy on five simulated manipulation tasks and analyze held-out trajectories from a Flexiv robot. In simulated wiping, first-layer coupling increases the fraction of time within the target force range by over 41 percentage points on both in-distribution and out-of-distribution tests compared with matched separate encoders. On the Flexiv trajectories, coupled pretraining reduces five-step displacement prediction MSE by 48.7% relative to force-only pretraining. When a simulated button is jammed beyond recovery, the policy with active probing and memory achieves a qualified safe exit in 73.3% of trials, compared with 35.6% for its passive counterpart. Code and models will be released to facilitate future work. https://github.com/fanxuyu02/CoFD

**Key findings**

- **Finding**: 在仿真擦拭任务中，第一层力-位移耦合把处于目标力范围内的时间占比提升超过 41 个百分点；在 Flexiv 机器人留出轨迹上，耦合预训练相对仅力预训练把五步位移预测 MSE 降低 48.7%。
- **Inference**: 只看孤立力历史无法区分「阻力建立」与「末端卡死」这类短力轨迹相似但需相反动作的接触状态，力与位移必须作为耦合量一起编码。
- **Recommendation**: 接触丰富任务的 VLA 应联合编码腕部力/力矩与实测位移；对被动观测仍歧义的接触，可按可观测接触规则触发卸载-再加载等短探测并把响应存入记忆供后续决策。

**Key figures**

*Framework - Three-regime contact dynamics and active primitives. Top shows a Pump HOLD_RELAX trajectory across force–displacement (A1), time (A2)–(A3), and 3D (A4) views with initial loading (I),*

![Beyond Force History: Coupled Force-Displacement Encoding and Active Probing for Contact-Rich VLAs - framework](res/2612.21396_framework.png)

*Result - Architecture across experiment arms. PaliGemma encodes images, the instruction, and discretized state into a shared prefix. A two-branch TCN couples force and displacement in its first layer o*

![Beyond Force History: Coupled Force-Displacement Encoding and Active Probing for Contact-Rich VLAs - result](res/2612.21396_result.png)

**Why this ranks #14**: 从接触开始就把腕部力/力矩与末端实测位移在时间第一层联合编码，并在被动观测有歧义时按接触规则触发一次短探测、把响应存入记忆。仿真擦拭中目标力范围内时间占比提升超 41 个百分点，Flexiv 轨迹五步位移预测 MSE 降低 48.7%，卡死按钮安全退出 73.3% vs 被动版 35.6%。

---

### 15. Don't Retrain, Re-Frame: Kinematic Re-Anchoring as a Geometric Interface for Spatial Generalization of Frozen VLAs

**arXiv**: [2612.22954](https://arxiv.org/abs/2612.22954) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, frozen-vla, coordinate-frame, training-free, spatial-generalization, Université Paris-Saclay | **Categories**: cs.RO | **Pages**: 30

**Authors**: Wenxuan Hu; Zhiguo Zeng

**Affiliation**: Université Paris-Saclay, CentraleSupélec

**Abstract**

> Dual-system robot architectures pair a slow planner (System 2) that knows what to manipulate and where it is with a fast vision-language-action (VLA) policy (System 1) that knows how. VLAs fine-tuned from a few demonstrations fail when an object is moved from its demonstrated position, yet current interfaces carry no coordinate frame, require training the low-level policy, or take the skill away from it. We propose a geometric interface. Once per episode, System 2 sends the identities of the grasped object and the placement target and their offsets from the demonstrated positions. System 1 is the frozen VLA inside a test-time kinematic re-anchoring wrapper that maps the policy's state and images into the training frame, maps its actions back through the robot's kinematics, and hands the anchor from the object to the target as transport progresses. The interface is training-free and model-agnostic; with real images it adds under 1% to per-step latency. On LIBERO-PRO's pure position shifts of 7-28 cm, the state-reading pi0.5 rises from 335 to 713 of 750 scenes (95%) when a consistent view is synthesized from one fixed camera with true masks and offsets, and to 706 with deployable perception and no large language model (LLM). Under the official LIBERO-PRO position protocol, which swaps objects, true offsets raise the same policy from 269 to at least 1151 of 2000 episodes with simulator-rendered training-frame views, and a state-free pi0.5 from 692 to 1133 with real images; on a simulated 5-DoF arm, with such views, they raise a single-position SmolVLA from 26 to 235 of 256. Offset errors of 5 mm caused no measurable loss. On an agentic harness's scenes, a two-call harness on the interface solves 10 of a step-by-step planner's 17 at a twentieth of its LLM cost. Geometric messages are a training-free first tier for frozen VLAs, to try before step-by-step planning.

**Key findings**

- **Finding**: 在 LIBERO-PRO 的 7–28 cm 纯位置偏移上，运动学重锚定把 state-reading π0.5 的成功场景数从 335/750 提升到 713/750（95%）；使用真实图像时每步延迟增加不到 1%。
- **Inference**: 对只在单一位置演示过的物体，冻结 VLA 的失败主要来自训练帧与部署帧的不一致，而非缺少操作技能，因此不必重训。
- **Recommendation**: 部署冻结 VLA 时先把 System 2 的「物体/目标身份 + 相对演示位置偏移」做成几何消息接口，并在训练帧与部署帧之间加无需训练、模型无关的包装器，再考虑逐步规划。

**Key figures**

*Framework - Overview of the mechanism. (a) Once per episode, System 2 identifies the grasped object g and the placement target to and measures their offsets from the anchors at which the frozen policy was*

![Don't Retrain, Re-Frame: Kinematic Re-Anchoring as a Geometric Interface for Spatial Generalization of Frozen VLAs - framework](res/2612.22954_framework.png)

*Result - The frame error and its correction on the simulated SO-100 arm (frozen F50 policy, Appendix B-A; one recorded scene, block displaced by 6.4 cm). (a) Without the wrapper, the policy returns to*

![Don't Retrain, Re-Frame: Kinematic Re-Anchoring as a Geometric Interface for Spatial Generalization of Frozen VLAs - result](res/2612.22954_result.png)

**Why this ranks #15**: 指出冻结 VLA 在物体移位后的失败多是坐标框误差而非技能缺失：System 2 每回合只告知抓取物与目标相对演示位置的偏移，测试时用运动学重锚定把状态与图像映回训练帧并把动作映回。LIBERO-PRO 7–28 cm 位置偏移下 state-reading π0.5 从 335/750 提升到 713/750（95%），真实图像每步延迟增加不到 1%。

---

### 16. Dynamism of a Trajectory: Encoding Coarse Intent into the Source of Flow-Matching Policies

**arXiv**: [2612.13884](https://arxiv.org/abs/2612.13884) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, flow-matching, source-noise, coarse-to-fine, trajectory-control, University of Illinois Urbana-Champaign | **Categories**: cs.AI, cs.LG, cs.RO | **Pages**: 20

**Authors**: Denis Liu; Johnathan Tucker; Hang Liu; Shaoting Peng; Javier Yu; Yu Zeng; Rowan McAllister; Mac Schwager; Katherine Driggs-Campbell

**Affiliation**: University of Illinois Urbana-Champaign; Stanford University; University of California, Berkeley; Toyota Research Institute

**Abstract**

> Robot policies are often trained on a relatively small corpus of demonstrations of a few tasks. In such low-data regimes, generative policies do not need to learn how their embodiments move because reproducing demonstrated trajectories is enough to fit the data. As a result, such policies tend to be competent only along those routes. To make best use of limited demonstrations, we separate where the robot goes from how it moves by writing the coarse motion of an action chunk into the source noise of a flow-matching policy. We fix an orthonormal basis whose coordinates, which we call the \textit{command}, represent displacement over time, and replace the component of the sampled Gaussian noise along this basis with the command. The command is constructed to be unchanged along the training path and absent from the regression target, leaving the flow to learn the residual, fine motion. A learned head predicts the command by default, an external planner or human operator can override it, and a scalar input sets how closely the policy follows it. On quadrotor gate navigation in simulation under visual shift, our policy improves success on the demonstrated tasks from 45\% to 73\% with $π_0$ and from 58\% to 92\% with $π_{0.5}$. Sketched commands steer the policy through out-of-distribution maneuvers such as orbits and figure-eights, in simulation and on hardware. Finally, we show a preliminary demonstration in which an agent pilots the policy by approving or overriding its proposed commands.

**Key findings**

- **Finding**: 在视觉偏移的仿真四旋翼过门导航中，把粗运动写入流匹配源噪声使演示任务成功率从 45% 提升到 73%（π0 骨干）以及从 58% 提升到 92%（π0.5 骨干）。
- **Inference**: 把「去哪里」与「怎么动」解耦后，生成式策略在少量演示下也能学到可复用的本体运动能力。
- **Recommendation**: 低数据量下训练流匹配策略时，可固定一个表示位移随时间的正交基，把规划器或人给出的粗轨迹作为 command 注入源噪声，并用标量系数控制跟随程度。

**Key figures**

*Framework - Overview of our approach. Our method modifies a pretrained flow-matching VLA through a coarse-to-fine manipulation of the sampled Gaussian noise, ϵ, used by the flow matching action expert.*

![Dynamism of a Trajectory: Encoding Coarse Intent into the Source of Flow-Matching Policies - framework](res/2612.13884_framework.png)

*Result - Coupled generation vs. coarse-to-fine factorization. (a) A typical denoiser generates the route and the flight motion together from the observation and instruction. When given a new goal out*

![Dynamism of a Trajectory: Encoding Coarse Intent into the Source of Flow-Matching Policies - result](res/2612.13884_result.png)

**Why this ranks #16**: 把动作块的粗运动写入流匹配策略的源噪声：固定正交基上以 command 表示位移随时间变化，替换采样高斯噪声在该基上的分量，流模型只学残差细运动，且 command 可由学习头预测或外部覆盖。视觉偏移下四旋翼过门演示任务成功率从 45%→73%（π0）与 58%→92%（π0.5），并能执行轨道、8 字等分布外机动。

---

### 17. Dataset as Policy: Generalizing Dexterity through Agentic Composition

**arXiv**: [2612.14378](https://arxiv.org/abs/2612.14378) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, contact-snippets, coding-agent, dexterous-manipulation, graph-composition, Sharpa Robotics | **Categories**: cs.AI, cs.LG, cs.RO | **Pages**: 10

**Authors**: Jingliang Li; Daoyuan Zhu; Jindou Jia; Jiahua Dong; Tuo An; Yuxuan Hu; Yuman Gao; Jianfei Yang

**Affiliation**: Sharpa Robotics; Nanyang Technological University

**Abstract**

> Imitation learning has brought fine manipulation to multi-fingered robot hands, but every new object, scene, or task still calls for new teleoperated demonstrations and further training. Coding agents built on large language models follow new instructions without robot data, yet they struggle to produce the contact-rich finger motion that dexterous manipulation requires. We present Dataset as Policy (DaP), in which a coding agent adapts and composes contact motions from human demonstrations into programs for new tasks. We segment a public 300-hour teleoperation dataset of two 22-DoF tactile hands at changes in hand-object contact into contact snippets, short segments in which a hand grasps, manipulates, or releases an object. Snippets with compatible hand states are linked into a graph, so that motions from different demonstrations can be composed. Given a new instruction, the agent plans a path on this graph, fits each snippet to the object with stereo vision and fingertip touch, and writes the motions that no snippet covers. On a real robot, DaP unscrews the caps of three unseen bottles, picks and places under flashing colored light, and completes an eight-stage task absent from the dataset, without policy training or new demonstrations. Over these tasks, it succeeds in 80% of trials, against 18% for a coding agent without contact snippets and 0% for a VLA model fine-tuned on the same dataset. DaP also turns verified runs into demonstrations that teach a VLA model a new task, which the model then performs faster than DaP.

**Key findings**

- **Finding**: 在真机未见任务（旋开三个未见瓶盖、闪烁彩光下抓放、数据集中不存在的八阶段任务）上，Dataset as Policy 成功率 80%，而无接触片段的编码智能体 18%、在同一数据集上微调的 VLA 为 0%。
- **Inference**: 灵巧操作的知识可以「可组合的接触运动片段」而非策略权重形式存储，编码智能体负责图上规划与补写缺失片段。
- **Recommendation**: 若已有大规模触觉遥操作数据，可先按接触状态变化切成片段并建兼容图，用编码智能体做任务规划与贴合，再把验证过的运行结果反哺成 VLA 的专家演示。

**Key figures**

*Framework - Dataset as Policy (DaP). We segment a public teleoperation dataset into contact snippets, which a coding agent composes into programs for new tasks without policy training. Left: the dataset,*

![Dataset as Policy: Generalizing Dexterity through Agentic Composition - framework](res/2612.14378_framework.png)

**Why this ranks #17**: 把 300 小时双 22-DoF 触觉手遥操作数据集按接触变化切为 contact snippet，并按手部状态兼容性连成图，由编码智能体为新指令在图上规划路径、用立体视觉与指尖触觉把片段贴合目标物体。真机上无需策略训练即可完成未见任务，成功率 80% vs 无片段编码智能体 18%、同数据集微调 VLA 0%。

---

### 18. Physical-Action Distillation: Learning VLA Policies from Heterogeneous Black-Box Teachers

**arXiv**: [2612.14407](https://arxiv.org/abs/2612.14407) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, black-box-distillation, vla-policy, on-policy-distillation, action-normalization, NVIDIA | **Categories**: cs.RO | **Pages**: 13

**Authors**: Linglin Jing; Junpan Wu; Yuki Huang; bin Hu; Jun Yang

**Affiliation**: NVIDIA

**Abstract**

> Specialist robot policies often outperform generalist vision-language-action (VLA) models on hard tasks, which makes distilling them back into the generalist attractive. A common approach is on-policy distillation, and recent methods for VLAs supervise the student with the teacher's internal outputs, such as action-token distributions or flow-matching velocities. This requires white-box access to a teacher whose outputs have the same form as the student's, which excludes teachers from other model families or without a velocity field. It also requires both policies to share one action normalization, which does not hold even for two public pi0.5 checkpoints fine-tuned on the same benchmark. To remove both constraints, we propose Physical-Action Distillation (PAD), which treats the teacher purely as a black-box source of physical actions. PAD queries the teacher only for the actions it would execute at states visited by mixed teacher-student rollouts, normalizes these actions with the student's own statistics, and uses them as targets for the student's native flow-matching loss, so the training target is independent of the teacher's normalization, architecture and action chunking. Training jointly on general-skill demonstrations preserves the student's existing capabilities. On LIBERO-Long, PAD raises a pi0.5 student that has never seen a LIBERO-Long demonstration from 0.2% to 91.9%, close to its 93.8% teacher, and loses only 4 points under mismatched normalization, whereas velocity distillation loses 11 even with a static affine adapter. The same recipe distills pi0, GR00T N1.5, RL-refined and OpenVLA-OFT teachers without modifying the teachers.

**Key findings**

- **Finding**: 在 LIBERO-Long 上，PAD 把一个从未见过该任务演示的 π0.5 学生从 0.2% 提升到 91.9%，接近其 93.8% 的教师；归一化失配时仅损失 4 分，而速度蒸馏即便配静态仿射适配器也损失 11 分。
- **Inference**: 不同策略真正共享的是控制器执行的物理动作，而非内部表示或归一化坐标，因此以物理动作为蒸馏目标可同时解除白盒访问与归一化一致两项限制。
- **Recommendation**: 蒸馏异构专家（pi0、GR00T N1.5、RL 精炼模型、OpenVLA-OFT 等）时，仅查询黑盒教师在学生访问状态下的动作、按学生统计重新归一化，并混入通用技能演示以保留既有能力。

**Key figures**

*Result - Overview of PAD. Step 1 (rollout): at every turn k, the student πθ and the black-box teacher πT both propose an action chunk for ok, and a switch zk executes the teacher’s chunk with probabi*

![Physical-Action Distillation: Learning VLA Policies from Heterogeneous Black-Box Teachers - result](res/2612.14407_result.png)

**Why this ranks #18**: 把专家仅当作黑盒物理动作来源：在师生混合 rollout 访问的状态查询教师动作，用学生自身统计归一化后作为学生原生流匹配损失目标，摆脱白盒与归一化一致性的双重约束。LIBERO-Long 上从未见过演示的 π0.5 学生从 0.2% 升至 91.9%（教师 93.8%），归一化失配时仅掉 4 分（速度蒸馏掉 11）。

---

### 19. Practice to Recover, Learn to Practice: Recursive Self-Improvement of Assembly Recovery through Real-to-Sim Practice

**arXiv**: [2612.18043](https://arxiv.org/abs/2612.18043) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, assembly-recovery, real-to-sim-to-real, self-improvement, laser-inspection, University of Connecticut | **Categories**: cs.AI, cs.RO | **Pages**: 18

**Authors**: Zhiling Chen; Jingzhan Ge; Guanxiang Jing; Ruimin Chen; Mohsen Imani; Farhad Imani

**Affiliation**: University of Connecticut; University of California, Irvine

**Abstract**

> Precision assembly can leave parts tilted or partially seated even when visual observations suggest success. Learning to recover requires practice that captures these physical failures and adapts to the robot's changing capabilities. We present RePract, a real-to-sim-to-real framework that couples recovery skill learning with adaptive practice generation. Starting from a frozen nominal assembly program, RePract uses laser inspection to identify geometric deviations and collect deployment failure records. These records guide the selection of simulation models whose rollouts reproduce the observed failure classes. Executing the nominal program from perturbed layouts in the selected models generates recovery states, with practice prioritizing those the current recovery program cannot solve. Independent coding agents refine candidate recovery programs, and held-out simulation states select the program for the next round. RePract then updates the practice generator: recovery gains in simulation and reductions in corresponding deployment failures jointly guide simulation model sampling, while remaining failure frequencies determine practice allocation. This practice to recover, learn to practice loop connects recovery improvement with adaptation of the experience used for subsequent learning. Across six precision assembly tasks, RePract achieves 71.7% success in sim-to-sim evaluation from Isaac Sim to MuJoCo, compared with 52.3% for the strongest baseline. On physical robots, one round of recovery practice achieves 8/10 successes on Gear Mesh Insertion and 10/10 on Dual-Shaft Cover Assembly.

**Key findings**

- **Finding**: 在六项精密装配任务的 sim-to-sim 评测（Isaac Sim→MuJoCo）中，RePract 成功率 71.7%、最强基线为 52.3%；真机上经一轮恢复练习，Gear Mesh Insertion 成功 8/10、Dual-Shaft Cover Assembly 成功 10/10。
- **Inference**: 视觉看似成功但零件倾斜/半插入的装配失败需以实测偏差（激光）筛选能复现失败类的仿真模型，并把恢复结果反过来调整练习分布，形成双向闭环。
- **Recommendation**: 学习装配恢复时，先用真实失败记录筛选仿真模型，再按当前恢复程序解不出的难度优先采样练习状态，并用恢复增益与剩余失败频率联合分配后续练习。

**Key figures**

*Framework - Practice to Recover, Learn to Practice. An assembly may appear successful in RGB observations while laser inspection reveals a seating error. RePract uses real-world failures to generate div*

![Practice to Recover, Learn to Practice: Recursive Self-Improvement of Assembly Recovery through Real-to-Sim Practice - framework](res/2612.18043_framework.png)

*Result - Overview of RePract. (1) A coding agent develops an initial assembly program in simulation built from workstation calibration and task-specific CAD models. (2) Real-world deployment provides*

![Practice to Recover, Learn to Practice: Recursive Self-Improvement of Assembly Recovery through Real-to-Sim Practice - result](res/2612.18043_result.png)

**Why this ranks #19**: 用激光检测识别几何偏差并以真实部署失败记录选择能复现相应失败类的仿真模型，优先练习当前恢复程序解不出的状态，再由编码智能体改进程序并据恢复收益与失败频率更新练习生成器。六项精密装配任务 sim-to-sim（Isaac Sim→MuJoCo）成功率 71.7% vs 最强基线 52.3%，真机 8/10 与 10/10。

---

### 20. DexGS: Learning Dynamic Dexterous Grasping via Large-Scale Reverse Trajectory Pre-Training

**arXiv**: [2612.18062](https://arxiv.org/abs/2612.18062) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, dexterous-grasping, reverse-trajectory, synthetic-data, pretraining, Computer Science and Technology | **Categories**: cs.RO | **Pages**: 8

**Authors**: Fuqiang Zhao; Wenjun Zhu; Qian Liu

**Affiliation**: Department of Computer Science and Technology, Dalian University of Technology

**Abstract**

> Dynamic multi-fingered grasping is limited by scarce sequence data and costly planning in high-DoF hand-arm spaces. Synthesizing such data via forward-chaining reinforcement learning often exploits simulation loopholes, yielding unnatural and physically unexecutable hand configurations. To circumvent these limitations, we introduce the Reverse Trajectory Strategy (RTS), an efficient data synthesis framework that generates physically feasible sequences by planning backward from verified, high-quality static grasps. Utilizing RTS, we develop DexGS, a large-scale synthetic dataset of 5 million dynamic multi-fingered grasp-approaching trajectories. To bridge the sim-to-real gap, we propose a pre-training scheme utilizing DexGS. Experimental results demonstrate that pre-training on our synthesized dynamic priors reduces reliance on real-world data -- fine-tuning with 25% of human demonstrations outperforms baselines trained entirely from scratch on full real-world datasets. Furthermore, we develop a goal-free adaptation of MotionNet and deploy it on physical hardware after fine-tuning on the full RealDex set for both tabletop grasping and human-to-robot handover without an explicit target grasp. Code and data are available at https://github.com/wmtlab/DexGS .

**Key findings**

- **Finding**: DexGS 通过逆轨迹策略 RTS 从验证过的静态抓取反向规划，合成了 5 百万条动态多指抓取接近轨迹；用该合成数据预训练后再用 25% 人类演示微调，即可超过用全部真实数据从零训练的基线。
- **Inference**: 前向链式 RL 容易利用仿真漏洞产生不可执行手势，而「从优质静态抓取反推接近轨迹」由构造保证终点有效且物理可行。
- **Recommendation**: 高自由度灵巧手序列数据稀缺时，可用逆向规划从静态抓适合成接近轨迹做大规模预训练，再以少量真实演示微调并迁移到真机。

**Key figures**

*Framework - Comparison of our proposed reverse strategy and the conventional forward approach. While forward synthesis struggles to guarantee a valid terminal grasp, our strategy initializes from a verifi*

![DexGS: Learning Dynamic Dexterous Grasping via Large-Scale Reverse Trajectory Pre-Training - framework](res/2612.18062_framework.png)

*Result - Overview of the proposed Reverse Trajectory Synthesis framework. (a) Environment setup featuring a dual-target configuration (p1*

![DexGS: Learning Dynamic Dexterous Grasping via Large-Scale Reverse Trajectory Pre-Training - result](res/2612.18062_result.png)

**Why this ranks #20**: 提出逆轨迹策略 RTS，从已验证的静态抓取反向规划，避开前向链式 RL 易钻仿真漏洞的问题，合成 500 万条物理可行的动态多指抓取接近轨迹 DexGS。预训练后用 25% 人类演示微调即超过用全部真实数据从零训练的基线，并在 RealDex 全量微调后部署真机做桌面抓取与人到机器人交接。

---

### 21. Kin-$π$: Physics-Normalized Policies for Zero-Shot Humanoid Control

**arXiv**: [2612.18220](https://arxiv.org/abs/2612.18220) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, humanoid-control, zero-shot-transfer, cross-embodiment, physics-normalization, NaturalPad | **Categories**: cs.RO | **Pages**: 7

**Authors**: Mohamed Adjel

**Affiliation**: NaturalPad

**Abstract**

> Zero-shot motion tracking across unseen humanoids typically relies on randomly generating thousands of synthetic robots on multi-GPU clusters. Much of this gap comes from ar- bitrary robot-file choices: physical units, floating-base placement, and joint-axis signs. Removing these choices by construction lets one 3.25M-parameter Transformer trained on 40 parametric humans and 6 robots (under 6 hours on one RTX 4070) transfer zero-shot to new humanoids without finetuning. Our policy, Kin- $Π$, combines four physics normalizations: automatic pelvis re- rooting, dimensionless Buckingham-$Π$ scaling, exact joint-axis sign symmetry, and kinematic-tree attention with random joint locking. We validate zero-shot transfer in MuJoCo on 28 bodies (12--52 active joints): 6 training robots, 9 held-out humans, 4 unseen same-family variants, and 9 unseen-manufacturer robots (16.1--171.7 kg). On the eight standard unseen-manufacturer robots (Unseen-8), Kin-$Π$ achieves 89.6% no-fall completion and 73.4% strict pose tracking on our 24-clip suite, while completing 100% of clips on Unitree G1. Scaling training to 1,168 clean clips lifts 100-clip performance on those eight unseen robots to 93.4% no-fall and 80.9% strict tracking, completing all 30 s walking trials. Two hours of noise-and-delay fine-tuning further raises unseen-robot completion under 33.3 ms command delay with noise and pushes by +32.5 percentage points, at a modest clean- tracking cost. Controlled ablations show each normalization prevents a distinct failure mode.

**Key findings**

- **Finding**: 3.25M 参数的 Kin-π 在单张 RTX 4070 上训练不足 6 小时，零样本迁移到 8 个未见厂商人形机器人时达 89.6% 无跌倒完成率与 73.4% 严格位姿跟踪，并在 Unitree G1 上完成 100% 片段。
- **Inference**: 跨本体零样本迁移的障碍很多来自机器人文件的任意选择（单位、浮动基、关节轴符号），在架构层面做物理归一化后就不再依赖成千上万随机合成机器人。
- **Recommendation**: 做跨本体人形控制时，先把单位、浮动基与关节轴符号归一化并利用运动链注意力与随机关节锁定，再考虑扩大合成本体规模。

**Key figures**

*Framework - One physics-normalized policy controlling diverse humanoids and humans zero-shot. Kin-π is a single 3.25M-parameter kinematic-tree Transformer trained on 40 parametric humans and 6 robots in u*

![Kin-$π$: Physics-Normalized Policies for Zero-Shot Humanoid Control - framework](res/2612.18220_framework.png)

*Result - All 19 evaluated humanoids plus a held-out human tracked at 960 Hz by one shared 3.25M-parameter policy (Kin-π). Trained in under 6 h on one RTX 4070 (40 humans, 6 robots), it transfers zero-s*

![Kin-$π$: Physics-Normalized Policies for Zero-Shot Humanoid Control - result](res/2612.18220_result.png)

**Why this ranks #21**: 3.25M 参数运动链 Transformer，训练于 40 个参数化人与 6 个机器人（单卡 RTX 4070 不足 6 小时），靠骨盆再根、Buckingham-Π 无量纲化、关节轴符号精确对称与运动链注意力实现物理归一化，零样本迁移到新本体。MuJoCo 28 个本体验证：Unseen-8 上 89.6% 无跌倒完成、73.4% 严格位姿跟踪，Unitree G1 完成 100% 片段。

---

### 22. DuplexWAM: Memory Deserves Its Own Expert in World Action Models

**arXiv**: [2612.20826](https://arxiv.org/abs/2612.20826) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, world-action-model, memory-expert, mixture-of-transformers, long-horizon-manipulation, Shenzhen International Graduate School | **Categories**: cs.RO | **Pages**: 16

**Authors**: Xinyu Wang; Yuzhuo Chen; Huafeng Shi; Yucheng Wang; Ruicheng Zhang; Zexuan Yan; Yinhan Zhang; Jiahang Tu; Yikun Miao; Songlin Tang; Yulong Xu; Teng Xi

**Affiliation**: Shenzhen International Graduate School, Tsinghua University; KlingAI Research; Shanghai Jiao Tong University; The Hong Kong University of Science and Technology; Zhejiang University

**Abstract**

> World action models (WAMs) harness video generation priors for robot control, yet current-window policies break down in long-horizon manipulation when goal cues vanish or completed subtasks resemble the start. Existing memory-augmented WAMs keep history inside the video backbone, yet long-horizon memory is intrinsically heterogeneous: anchoring initial goal locations demands full-resolution spatial detail, whereas tracking multi-step progress within a bounded budget requires spatially compressed keyframes and semantic state text spread across time, both at odds with a video backbone built to denoise a contiguous, noisy current window. Forcing history through one backbone therefore either restricts memory to a few full-resolution frames that miss intermediate progress, or causes representation clash and redundant re-computation at every denoising pass. We argue that memory deserves its own expert, and present DuplexWAM: a prospective VideoDiT models only the current window, while a retrospective MemoryDiT, initialized from VideoDiT but with independent weights, joins the mixture-of-transformers (MoT) as a third expert to read the past. Using slot-indexed 3D RoPE on a bounded timeline, MemoryDiT encodes full-resolution first and recent reference frames alongside up to $K$ intermediate keyframes of region-pooled visual tokens and VLM text descriptors; because memory is clean and never attends to noisy tokens, its keys and values are computed once per replanning step and reused across all denoising steps. On RMBench, a single co-trained DuplexWAM policy reaches 72.6\% Avg-9 and ranks first on eight of nine tasks, improving over memory-free Fast-WAM-J by 64.6 points, Mem-0 by 30.6 points, co-trained LingBot-VA by 47.7 points, in-backbone anchor concatenation by 15.2 points, and in-backbone heterogeneous concatenation by 29.6 points; it also achieves 85.0\% real-robot success.

**Key findings**

- **Finding**: 在 RMBench 上，单个联合训练的 DuplexWAM 策略达 72.6% Avg-9 并在九项任务中八项排名第一，比无记忆 Fast-WAM-J 高 64.6 个百分点、比 Mem-0 高 30.6 个百分点，真机成功率 85.0%。
- **Inference**: 长时程记忆在分辨率与语义上是异质的，强行塞进负责去噪连续噪声窗口的视频骨干会引发表示冲突与重复计算。
- **Recommendation**: 为世界行动模型加长时程记忆时，可把记忆做成独立专家接入 MoT，并利用其干净、不关注噪声 token 的特点在每步重规划时算一次 KV 供所有去噪步复用。

**Key figures**

*Framework - DuplexWAM across real-world and simulated memory-dependent manipulation. Left: Closed-loop deployment on a 14-DoF bimanual AgileX Piper platform. Center: In physical SWAP-BLOCKS (top), Duple*

![DuplexWAM: Memory Deserves Its Own Expert in World Action Models - framework](res/2612.20826_framework.png)

*Result - Historical heterogeneity and temporal-duplex decoupling. (a) Past memory (τ=0) mixes full-resolution anchors with pooled visual–textual keyframes, differing sharply from the noisy current wi*

![DuplexWAM: Memory Deserves Its Own Expert in World Action Models - result](res/2612.20826_result.png)

**Why this ranks #22**: 提出时序双工世界行动模型：前向 VideoDiT 只建模当前窗口，独立权重的 MemoryDiT 作为 MoT 第三专家读取过去（全分辨率首/近参考帧 + 最多 K 个池化关键帧 + VLM 文本），记忆 KV 每步重规划只算一次并复用于所有去噪步。RMBench 上单个联合训练策略达 72.6% Avg-9、九项任务八项第一，真机成功率 85.0%。

---

### 23. CAPE-VLA: Correntropy-Based Progressive Robust Learning for Continuous-Action VLA Models

**arXiv**: [2612.21666](https://arxiv.org/abs/2612.21666) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, vla-robustness, correntropy, curriculum-training, perturbation-robustness, Institute of Artificial Intelligence and | **Categories**: cs.RO | **Pages**: 25

**Authors**: Dakai Wang; Shuanghao Bai; Lei Xing; Haoran Zhang; Wanqi Zhou; Yicong He; Badong Chen

**Affiliation**: Institute of Artificial Intelligence and Robotics, Xi'an Jiaotong University

**Abstract**

> Vision-Language-Action (VLA) models remain vulnerable to multi-source perturbations, including visual degradation, action disturbances, and environmental changes, which can impair closed-loop execution during deployment. Training with heterogeneous perturbations introduces two challenges: complex perturbations may interfere with nominal skill acquisition, while extreme residuals may dominate optimization under quadratic objectives. We propose CAPE-VLA, a training framework that jointly regulates perturbation exposure and residual influence. Action-Chunk Maximum Correntropy Criterion (AC-MCC) applies a position-wise correntropy penalty that preserves locally quadratic supervision while providing bounded, redescending influence in residual space. Structured Robust Curriculum Training (SRCT) progressively introduces atomic and compositional perturbations after clean behavior acquisition, followed by clean-dominant recovery. Furthermore, we theoretically establish that SRCT modulates the residual-gradient bound of AC-MCC through perturbation exposure, providing a principled basis for balancing perturbation robustness and nominal task performance. Experiments on LIBERO show that AC-MCC improves clean-task performance across Transformer-, diffusion-, and flow-matching-based policies. With a Qwen-$π_0$ backbone, CAPE-VLA improves average task success rates from 33.3\% to 86.0\% under ten medium-severity atomic perturbations, from 39.9\% to 94.0\% under seven low-severity compositional perturbations, and from 59.3\% to 85.2\% under six low-severity held-out perturbations, while maintaining a clean-task success rate of 96.8\%. Real-robot experiments across four manipulation tasks and four perturbations show an improvement from 26.6\% to 65.6\%. CAPE-VLA requires no modification to the inference-time architecture.

**Key findings**

- **Finding**: 在 LIBERO 上以 Qwen-π0 为骨干，CAPE-VLA 在十种中等严重度原子扰动下把平均任务成功率从 33.3% 提升到 86.0%，在七种低严重度组合扰动下从 39.9% 提升到 94.0%，同时保持 96.8% 干净任务成功率。
- **Inference**: 扰动鲁棒性与名义技能学习之间的冲突可通过「有界下降的残差影响 + 渐进暴露课程」来协调，而不是均匀混入扰动数据。
- **Recommendation**: 训练带扰动的 VLA 时可用相关熵残差惩罚替代纯二次损失以免极端残差主导优化，并按洁净→原子→组合→干净主导恢复的课程安排，且不改推理架构。

**Key figures**

*Framework - Overview and motivation. Left: observation perturbations arise from sensor degradation or camera motion; action perturbations from transmission, timing, or execution errors; environment pertu*

![CAPE-VLA: Correntropy-Based Progressive Robust Learning for Continuous-Action VLA Models - framework](res/2612.21666_framework.png)

*Result - Overview of CAPE-VLA. Left: SRCT progresses from clean behavior acquisition through atomic and compositional perturbation adaptation to clean-dominant recovery. Middle: the VLA policy maps vi*

![CAPE-VLA: Correntropy-Based Progressive Robust Learning for Continuous-Action VLA Models - result](res/2612.21666_result.png)

**Why this ranks #23**: 提出 AC-MCC（按位置的最大相关熵惩罚，保持局部二次同时残差影响有界下降）与 SRCT（先干净行为、再原子/组合扰动、最后干净主导恢复）训练框架，并理论证明 SRCT 通过扰动暴露调节残差梯度界。LIBERO 上 Qwen-π0 骨干在十种原子扰动下 33.3%→86.0%、七种组合扰动下 39.9%→94.0%，干净任务 96.8%。

---

### 24. AuxGeoWAM: Auxiliary Geometry Denoising for World Action Models

**arXiv**: [2612.21728](https://arxiv.org/abs/2612.21728) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, world-action-model, geometric-supervision, auxiliary-denoising, manipulation-policy, Tsinghua University | **Categories**: cs.CV, cs.RO | **Pages**: 16

**Authors**: ZhiYuan Feng; Zhenhua Liu; Yu Deng; Jianfeng Xiang; Sicheng Xu; Qixiu Li; Sen Ye; Chengbo Yuan; Zelong Lv; Lin Luo; Jiaolong Yang; Baining Guo

**Affiliation**: Tsinghua University; Microsoft Research Asia; Peking University

**Abstract**

> World action models (WAMs) learn robotic manipulation through joint visual prediction and action generation. Yet reconstructing scene appearance does not explicitly constrain the relative 3D positions of the gripper, the object, and the placement target. A depth error of just a few centimeters can lead to a missed grasp or a misplaced object. Geometry can provide complementary supervision, but studying it through estimated targets can conflate the effect of supervision with reconstruction errors. We build on high-quality geometric supervision to study its contribution to policy learning while limiting the influence of estimation errors. In simulation, we construct these targets from ground-truth depth. Our method, AuxGeoWAM, adds an auxiliary geometry diffusion transformer that denoises current and future XYZ point maps conditioned on the backbone's visual features. Fixed asymmetric attention allows geometry to read visual features but prevents the policy from reading geometry tokens throughout training. Geometric gradients thereby supervise the backbone without creating a forward dependency on the auxiliary branch. Removing the branch at inference preserves the original inputs and inference architecture, avoiding additional requirements for accurate geometric observations at deployment. AuxGeoWAM achieves 99.25% success on LIBERO and 93.17% on RoboTwin 2.0. On LIBERO-Plus, the LIBERO-trained policy outperforms Fast-WAM-Joint by 6.35 percentage points without adaptation. With Clean-only training on RoboTwin, the gains over the same baseline are 6.80 points on Random and 6.46 on Clean. Across four real-world pick-and-place tasks, AuxGeoWAM achieves 75.0% success, 22.5 percentage points above the strongest evaluated baseline. Ablations compare ground-truth XYZ and teacher features under head-only and three-view supervision.

**Key findings**

- **Finding**: AuxGeoWAM 在 LIBERO 上达 99.25% 成功率、在 RoboTwin 2.0 上达 93.17%；在 LIBERO-Plus 上超过 Fast-WAM-Joint 6.35 个百分点，四个真机抓放任务成功率 75.0%，高于最强基线 22.5 个百分点。
- **Inference**: 几何监督的收益可通过「训练时只写梯度、推理时删分支」获得，无需在部署时依赖估计深度的质量。
- **Recommendation**: 为世界行动模型加几何监督时，可用固定非对称注意力保证几何分支只读视觉特征、不被策略读取，并用真值 XYZ 构建目标以隔离估计误差的影响。

**Key figures**

*Framework - AuxGeoWAM recipe. The geometry branch (dashed box) denoises XYZ point maps during training and is removed at inference.*

![AuxGeoWAM: Auxiliary Geometry Denoising for World Action Models - framework](res/2612.21728_framework.png)

*Result - AuxGeoWAM training architecture. The training-only Geometry DiT (orange) reads keys and values from the video stream to denoise XYZ point maps; the video–action backbone does not read geomet*

![AuxGeoWAM: Auxiliary Geometry Denoising for World Action Models - result](res/2612.21728_result.png)

**Why this ranks #24**: 训练时增加辅助几何扩散 Transformer，以骨干视觉特征为条件去噪当前与未来 XYZ 点图，固定非对称注意力只允许几何读视觉特征、策略不读几何 token，推理时删去分支不增部署需求。LIBERO 99.25%、RoboTwin 2.0 93.17%，LIBERO-Plus 比 Fast-WAM-Joint 高 6.35 个百分点，四个真机抓放任务 75.0%（高 22.5 个百分点）。

---

### 25. How Far Next: Interaction-Guided Adaptive Action Chunking for Vision-Language-Action Policies

**arXiv**: [2612.16123](https://arxiv.org/abs/2612.16123) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, action-chunking, adaptive-horizon, vla-policy, hidden-semi-markov, [unverified] | **Categories**: cs.RO | **Pages**: 11

**Authors**: Ruoyu Wang; Mingyu Ma; Xintong Liu; Shengyao Zhou; Ying Wang; Rui Qian; Dawen Tian; Wenqi Ren

**Affiliation**: [unverified]

**Abstract**

> In vision-language-action (VLA) models, action chunking is a key technique for improving robotic manipulation capabilities. However, longer action chunks slow the model's response to new information, whereas shorter chunks are more prone to motion discontinuities due to mode switching. Therefore, selecting the optimal chunk length remains a major challenge. Existing methods based on empirically selected chunk lengths constrain the performance and scalability of VLA models across different manipulation tasks during inference. To address this issue, we propose Interaction-Guided Action Chunking (IGAC), an adaptive action chunking strategy. This strategy determines the initial execution horizon based on the degree of disagreement among candidate actions and uses gripper feedback and wrist-view visual observations to drive a hidden semi-Markov model that adaptively adjusts the execution horizon. Results across multiple simulation environments and real robots demonstrate that our method significantly outperforms existing state-of-the-art methods. The source code and pretrained models will be publicly released upon acceptance.

**Key findings**

- **Finding**: IGAC 基于冻结视觉-语言-动作模块生成的 H=16 动作块，用并行候选分歧度确定初始执行时域，并以夹爪反馈与腕部视角观测驱动隐半马尔可夫模型动态调整，在 LIBERO、RoboCasa、LIBERO-Pro 与真机实验上均优于固定时域基线。
- **Inference**: 固定动作块时域无法兼顾响应速度与运动连续性，交互结果（夹爪、腕视角）比经验设定的步长更能指示当前应执行多长。
- **Recommendation**: 使用 VLA 动作分块时，可在推理端用并行候选分歧度估计配合交互触发的隐半马尔可夫模型动态决定执行步长，无需重训策略。

**Key figures**

*Framework - A LIBERO-Object example. The first three rows show failures with fixed horizons (h = 2/8/16); the last row shows IGAC. Below, the execution horizon varies over time; red intervals indicate i*

![How Far Next: Interaction-Guided Adaptive Action Chunking for Vision-Language-Action Policies - framework](res/2612.16123_framework.png)

*Result - Overview of IGAC. (a) Frozen visual, language, and action modules predict chunks of length H = 16. (b) Parallel candidates provide event-weighted disagreement costs; gripper and wrist-view e*

![How Far Next: Interaction-Guided Adaptive Action Chunking for Vision-Language-Action Policies - result](res/2612.16123_result.png)

**Why this ranks #25**: 提出交互引导动作分块 IGAC：由并行候选动作的分歧度决定初始执行步长，并用夹爪反馈与腕部视角观测驱动隐半马尔可夫模型自适应调整执行时域，作用于冻结的 H=16 动作块预测。在 LIBERO、RoboCasa、LIBERO-Pro 与真机实验上均显著优于固定时域等现有方法。

---

### 26. Visual State-Attention Stagnation for Detecting and Escaping VLA Failures

**arXiv**: [2612.16143](https://arxiv.org/abs/2612.16143) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, failure-detection, training-free, vla-steering, attention-stagnation, Seoul National University | **Categories**: cs.CV, cs.LG, cs.RO | **Pages**: 24

**Authors**: Hyeonbeom Choi; Daechul Ahn; Taewook Kang; Jonghyun Choi

**Affiliation**: Seoul National University

**Abstract**

> Vision-Language-Action (VLA) models may enable general-purpose robotic manipulation, yet current state of the arts are often trapped in loops of ineffective actions, repeating similar actions from nearly unchanged observations until the execution budget runs out, leading to task failure. Existing approaches to detect or recover from failures typically rely on auxiliary models, labeled failure data, or repeated policy forward passes, limiting their practicality at deployment. In such loops, we instead look inside the policy and observe that its visual state and action-related visual attention jointly change little across decisions, a phenomenon we coin Visual State-Attention Stagnation (VSAS). Building on this, we propose a training-free failure detector that accumulates a per-decision VSAS score over time and raises a failure alarm when VSAS persists. To break these loops, we further propose AVS (Amplified Visual State), a training-free method that amplifies the small differences in the visual state, gated by the stagnation score, aiming to make the outcome of the policy's attempts stand out and shift its attention and, with it, its action. Experiments with four VLA policies show that our detector outperforms existing failure detectors, including training-based ones, and that AVS improves task success in in-distribution and out-of-distribution settings and on a real robot, rivaling training-based mitigation methods, both with a single forward pass per decision.

**Key findings**

- **Finding**: 在四种 VLA 策略上，基于视觉状态-注意力停滞（VSAS）的免训练失败检测器优于现有检测器（包括需要训练的方法），且每次决策只需一次前向；AVS 在同分布、分布外与真机设置上均提升任务成功率。
- **Inference**: 失败循环在策略内部表现为视觉状态与动作相关视觉注意力的低变化，因此无需外部模型、失败标注或重复前向即可从内部控制面识别并打破。
- **Recommendation**: 部署冻结 VLA 时可在不训练的前提下累积 VSAS 分数做早期失败报警，并用门控的 AVS 放大视觉状态微小差异以跳出无效动作循环。

**Key figures**

*Framework - Visual state–attention stagnation (VSAS) in VLA models. (a) Ineffective actions, whether physically blocked or with nearly zero motion, leave the visual state nearly unchanged and make littl*

![Visual State-Attention Stagnation for Detecting and Escaping VLA Failures - framework](res/2612.16143_framework.png)

*Result - Overview of VSAS-based failure detection and steering with AVS. (a) At each decision, we measure the changes of the visual state (∆ft) and the action-related visual attention (∆vt) from thei*

![Visual State-Attention Stagnation for Detecting and Escaping VLA Failures - result](res/2612.16143_result.png)

**Why this ranks #26**: 观察到 VLA 陷入无效动作循环时视觉状态与动作相关视觉注意力都几乎不变（称 VSAS），据此提出累积每步 VSAS 分数的免训练失败检测器与放大视觉状态差异的免训练纠偏方法 AVS，每决策仅一次前向。在四种 VLA 策略上检测器优于含训练式方法，AVS 在同分布、分布外与真机上均提升成功率。

---

### 27. LAXE: Learning a Unified Latent Action Space across Embodiments

**arXiv**: [2612.17745](https://arxiv.org/abs/2612.17745) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, latent-action-space, cross-embodiment, world-action-model, behavior-tokenization, University of California | **Categories**: cs.CV, cs.RO | **Pages**: 25

**Authors**: Xinxuan Lu; Zhe Wang; Shanlin Sun; Yuanhao Zhai; Wenyi Wu; Mengmeng Xu; Wei Liu; Charless Fowlkes

**Affiliation**: University of California, Irvine; Meta

**Abstract**

> Training one robot policy on data from robots with different action spaces and human videos without actions at all is difficult. Prior work keeps a separate action head for each robot, or learns latent actions from video that still need a decoder trained for each robot. We instead learn a cross-embodiment latent action space for all of them by training a latent action encoder and adapting a world action model (WAM) as its decoder. The encoder compresses video frames of any embodiment into latents, and the WAM decodes the latents into videos and embodiment-specific actions. The learned latents represent actions better than those of previous latent action models, and they transfer across camera viewpoints and embodiments, from one robot to another and even from hand videos we recorded at home to robots. A latent policy that only predicts these latents outperforms the open-source state of the art on RoboLab-120. We also demonstrate that one shared latent head scales up to multi-embodiment pretraining and performs better than per-embodiment action heads. Together, these results point to a simple recipe for robot learning: learn the latent action space first, train latent policies in it on data from any robot or human, and let the general decoder turn latents into any robot's actions.

**Key findings**

- **Finding**: LAXE 学得的隐动作空间能跨相机视角与本体迁移，包括机器人到机器人以及家庭录制人手视频到机器人；仅预测这些隐变量的策略在 RoboLab-120 上超过现有开源最优模型，且单一共享隐头在多本体预训练中优于分本体动作头。
- **Inference**: 把动作学习与本体特定动作解码分离后，可为所有机器人及无动作人类视频定义一个统一的策略输出空间。
- **Recommendation**: 多本体预训练时先学隐动作空间，再在任意机器人或人类数据上训练预测隐变量的策略，最后用世界行动模型作通用解码器转成各本体原生命令。

**Key figures**

*Framework - Overview. Top: an encoder Eϕ maps a demonstration clip of any embodiment to a latent z, which the decoder Dθ, initialized from a world action model, decodes into the clip’s video and native a*

![LAXE: Learning a Unified Latent Action Space across Embodiments - framework](res/2612.17745_framework.png)

*Result - Ways to turn an instruction into actions. (a) An end-to-end policy (e.g., a VLA) outputs one action per control step (0.03–0.2 s). (b) A planner writes language subtasks of 1–3 s (Shi et al.,*

![LAXE: Learning a Unified Latent Action Space across Embodiments - result](res/2612.17745_result.png)

**Why this ranks #27**: 学习跨本体统一隐动作空间：编码器把任意本体演示视频压缩为隐变量，以适配的世界行动模型作解码器还原视频与各本体动作。学到隐变量比已有潜动作模型更能表示动作并跨视角、跨本体迁移（含家庭人手视频到机器人）；仅预测隐变量的策略在 RoboLab-120 上超过开源最优模型，单一共享隐头在多本体预训练优于分本体动作头。

---

### 28. PLAMI: Efficient Robot Agents for Long-Horizon Manipulation

**arXiv**: [2612.19034](https://arxiv.org/abs/2612.19034) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, agentic-manipulation, frozen-vla, failure-recovery, long-horizon-task, Inria | **Categories**: cs.AI, cs.CV, cs.RO | **Pages**: 27

**Authors**: Sara Pieri; Paul Pacaud; Josef Sivic; Shizhe Chen; Cordelia Schmid

**Affiliation**: Inria, École normale supérieure, CNRS, PSL Research University; Czech Institute of Informatics, Robotics and Cybernetics, Czech Technical University in Prague

**Abstract**

> Vision-language-action models (VLAs) provide efficient action execution but remain limited in long-horizon reasoning and failure recovery. General-purpose agents offer complementary reasoning and adaptation capabilities, yet direct robot control incurs substantial inference overhead. Combining these approaches requires an effective interface for coordinating execution, feedback, and recovery. We introduce PLAMI, an agentic framework that PLAns, Monitors, and Intervenes with a frozen VLA policy. It delegates subtasks to the policy and constructs structured execution reports and compact visual summaries to assess progress and diagnose failures. When execution fails, the agent decides whether to retry the policy or make targeted corrections through direct control. This enables our approach to exploit efficient learned motor skills while selectively engaging more costly agent-driven manipulation. All decisions rely solely on robot-accessible information, without privileged environment state or task success signals. We evaluate PLAMI on RoboCasa365, RoboVoLo, and a real UR5 robot. Our approach achieves state-of-the-art performance, with particularly strong gains on long-horizon tasks. On RoboCasa365, PLAMI improves task success by 16.7 points while reducing inference cost by a factor of 3.6 compared with an agent using basic observation and control tools. Extensive ablations demonstrate the benefits of execution feedback for monitoring and selective intervention.

**Key findings**

- **Finding**: 在 RoboCasa365 上，PLAMI 把任务成功率提高 16.7 个百分点，同时相对使用基础观测与控制工具的智能体降低推理成本 3.6 倍；在 50 项目标任务上把冻结 VLA 的成功率从 53.8% 提升到 71.4%。
- **Inference**: 让通用智能体只负责高层规划、监控与选择性介入，而非直接逐动作控制，可在保留 VLA 高效执行能力的同时获得长时程推理与恢复能力。
- **Recommendation**: 长时程操作中可为冻结 VLA 加一层智能体外壳：用结构化执行报告与压缩视觉摘要做监控，仅在失败时决定重试或做针对性直接控制，且不依赖特权状态或成功信号。

**Key figures**

*Framework - Overview of PLAMI. Our vision-language agent plans subtasks for a frozen VLA, monitors execution through structured reports and compact visual summaries, and selectively intervenes through p*

![PLAMI: Efficient Robot Agents for Long-Horizon Manipulation - framework](res/2612.19034_framework.png)

*Result - Agentic approaches to robotic manipulation. (a) The agent plans execution through predefined skills or motion planners. (b) The agent directly controls the robot without a learned policy. (c*

![PLAMI: Efficient Robot Agents for Long-Horizon Manipulation - result](res/2612.19034_result.png)

**Why this ranks #28**: 规划-监控-干预框架：把子任务委托给冻结 VLA，用结构化执行报告与紧凑视觉摘要评估进度、诊断失败，失败时由智能体决定重试或直接控制做针对性修正，全程只用机器人可获取信息。RoboCasa365 上成功率提升 16.7 个百分点且推理成本比基础工具智能体低 3.6 倍（50 项任务 53.8%→71.4%）。

---

### 29. MemoryDP: Memory-Augmented Causal Diffusion Policy for State-Ambiguous Manipulation

**arXiv**: [2612.20459](https://arxiv.org/abs/2612.20459) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, diffusion-policy, memory-augmented, state-ambiguity, benchmark, Fudan University | **Categories**: cs.RO | **Pages**: 8

**Authors**: Zhiwei Yang; Qingda Hu; Ke Wu; Ziheng Qiu; Shanshuai Yuan; Jieru Zhao; Wenchao Ding

**Affiliation**: Fudan University; Shanghai Innovation Institute; TARS Robotics; Shanghai Jiao Tong University

**Abstract**

> Modern visuomotor policies have made rapid progress in robotic manipulation, but typically rely on short-term observations and struggle to capture non-Markovian dependencies. This limitation becomes critical in state-ambiguous manipulation, where visually recurring observations appear at different task phases and require different subsequent actions. We propose MemoryDP, a memory-augmented causal diffusion policy that organizes observation history into anchor, working, and episodic memory stores and conditions causal action denoising jointly on retrieved memory tokens and a historical-action prefix. To evaluate this disambiguation capability, we further introduce SABench, a controlled simulation benchmark that evaluates history-based disambiguation under recurring observations without relying on color, digit, or language recognition. Experiments spanning simulation and real-world robotic tasks show that MemoryDP outperforms representative baselines, while detailed ablations quantify how individual memory stores and key design choices affect performance, providing empirical insights for memory-aware visuomotor policy design. Project page: https://memorydp.github.io/

**Key findings**

- **Finding**: MemoryDP 把观测历史组织为锚点、工作、情节三类记忆库，并将因果扩散去噪联合条件化于检索到的记忆 token 与历史动作前缀，在仿真与真实机器人任务上优于代表基线；其配套 SABench 在 SAPIEN 中构造视觉重复观测但需按阶段执行不同动作的任务。
- **Inference**: 当视觉上重复出现的观测在不同任务阶段需要不同后续动作时，非马尔可夫依赖只能靠显式的分层历史记忆结构来消解。
- **Recommendation**: 面对视觉重复观测的状态歧义任务，可按锚点/工作/情节分层存储历史，并以历史动作前缀配合检索记忆 token 作为扩散策略条件，同时在无颜色或数字线索的基准上验证。

**Key figures**

*Framework - Overview of MemoryDP for state-ambiguous manipulation. (a) Visually recurring observations appear across task phases while requiring different subsequent actions. (b) MemoryDP organizes struct*

![MemoryDP: Memory-Augmented Causal Diffusion Policy for State-Ambiguous Manipulation - framework](res/2612.20459_framework.png)

*Result - MemoryDP policy architecture. RGB images (MemoryDP) or point clouds (MemoryDP3) are encoded with proprioception into an observation token that independently queries the pre-update anchor, work*

![MemoryDP: Memory-Augmented Causal Diffusion Policy for State-Ambiguous Manipulation - result](res/2612.20459_result.png)

**Why this ranks #29**: 把观测历史组织为锚点、工作、情节三类记忆库，并将因果动作去噪同时条件化于检索到的记忆 token 与历史动作前缀；同时提出 SABench，在排除颜色/数字/语言线索的设定下评测历史消歧能力。在仿真与真实机器人任务上优于代表基线，并系统消融各记忆库与关键设计选择的贡献。

---

### 30. WindowWorld0: The Interface Between Video Prediction and Robot Control

**arXiv**: [2612.22650](https://arxiv.org/abs/2612.22650) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, robot-foundation-model, video-prediction, action-chunk, interface-design, [unverified] | **Categories**: cs.RO | **Pages**: 21

**Authors**: Bingye Chen; Hao Dong; Hongfei Niu; Houlong Xiong; Naiting Zhong; Peisen Jia; Qian Zhu; Ran Cheng; Travis Davies; Wenqun Wang; Xinyi Xie; Xiuxiu Zhang

**Affiliation**: [unverified]

**Abstract**

> WindowWorld0 is a robot foundation model that denoises, with one transformer, two future video latents per camera and a 32-step action chunk under a shared flow time, and its design is organized around three interface decisions: each camera is encoded by its own pass through a shared frozen autoencoder, so a missing view contributes no tokens instead of padding; a "2+2" window holds 1.6 s of visual context as four latents per view while state and action remain dense at the 30 Hz control rate, which makes the model a closed-loop feedback law rather than an open-loop visual predictor (noising the state history raises rollout error 2.30); and actions are end-effector poses relative to the current flange, supervised on the measured trajectory, which removes a source-dependent two-frame command lead by construction. Pretraining mixes 31 open video corpora (25.75 TB, 281,524 episodes) one-to-one with about 7,000 h of dual-arm teleoperation across 225.3 M windows on 88 B300 GPUs. At the same interface, adding robot video helps far less than fixing the interface: the layout alone moves real-robot success from 39.7% to 62.7%, while robot pretraining adds 2.4 points on top of it. With per-task post-training, WindowWorld0 reaches 65.1% mean success over seven tasks, against 56.6% for π0.5 with 2,100 h of in-domain pretraining; one multi-task checkpoint gives up 1.6 points. Open-loop error over 32 steps is 17.5 mm, 54% of holding the pose, and its advantage grows with motion while static windows drift by about 5 mm. We report these findings together with the failure modes that remain: warmup-edge optimizer instability localized to the action head, static drift, and long-horizon sorting on which every method stays at or below 26%.

**Key findings**

- **Finding**: 在 WindowWorld0 的同一接口下，仅修正接口布局就把真机成功率从 39.7% 提升到 62.7%，而加入机器人预训练只再贡献 2.4 个百分点；逐任务后训练后平均成功率达 65.1%（π0.5 为 56.6%）。
- **Inference**: 视频预测到机器人控制的收益瓶颈更多在接口设计（缺失视角处理、状态历史噪声敏感度、动作参考系）而非数据量。
- **Recommendation**: 构建视频-动作联合模型时应先审视接口：每相机独立编码避免填充、按控制率保持状态与动作稠密、动作采用相对当前法兰的位姿以消除两帧命令滞后。

**Key figures**

*Framework - One sequence, three time scales. Each camera passes through the same frozen video autoencoder with its own camera index; the three latent grids are concatenated along width, so an absent vie*

![WindowWorld0: The Interface Between Video Prediction and Robot Control - framework](res/2612.22650_framework.png)

*Result - Token interface. A tiled canvas encodes absent views as grey padding that is attended to and supervised (18.7% of video tokens; 35% of a head-only window). Tri-view encodes each camera with*

![WindowWorld0: The Interface Between Video Prediction and Robot Control - result](res/2612.22650_result.png)

**Why this ranks #30**: 单个 Transformer 在共享流时间下去噪每相机两个未来视频隐变量与 32 步动作块，并归结为三个接口决策（每相机独立编码、2+2 窗口、相对当前法兰的末端位姿动作）。预训练混合 31 个开放视频语料（25.75 TB、281,524 集）与约 7,000 h 双臂遥操作（225.3M 窗口、88 张 B300）；仅修接口就把真机成功率从 39.7% 提到 62.7%，逐任务后训练达 65.1%（π0.5 为 56.6%）。

---

### 31. Scaling Native Robot Control in Foundation Models from Pre-Training to Real-Time Deployment

**arXiv**: [2612.22941](https://arxiv.org/abs/2612.22941) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied` | **Tags**: embodied, robot-use-agent, continual-pretraining, agentic-rl, edge-deployment, Meituan | **Categories**: cs.RO | **Pages**: 38

**Authors**: Manyuan Zhang; Pingrui Zhang; Jinjia Lin; Guanglu Wan; Jie Hu

**Affiliation**: Meituan

**Abstract**

> Frontier models such as GPT-6 Astra show that vision-language models (VLMs) can control robots natively as robot-use agents (RUAs), directly outputting end-effector pose targets in native token space without external harnesses or continuous action heads. Yet existing open-weight RUAs apply RL directly to base VLMs without embodied pre-training or multi-task SFT, limiting generalization while requiring slow, multi-second chain-of-thought (CoT) reasoning at every step. We present SPAR (Scaling Pre-training for native Agentic Robot-use), a full-pipeline training paradigm and real-time inference system spanning Continual Pre-Training (CPT), Multi-Task Multimodal Co-SFT, Multi-Turn Agentic RL, and Sub-100 ms Edge Deployment. Our closed-loop physical data engine converts ~500K real-robot trajectories across 7 hardware platforms (~16B unique robot tokens) and 7 simulation suites into replay-verified multi-turn action dialogues. Starting from Qwen3.5-9B, we train SPAR via two-stage embodied CPT (~45B joint tokens), 278K-context Co-SFT, and KL-regularized multi-turn RL with Frontier-Discounted Policy Optimization (FDPO). Despite 3x fewer parameters than PEAR-27B, SPAR-9B reaches 99.55% (zero-CoT Fast) and 99.15% (Think) on LIBERO, 89.71% on LIBERO-Plus, 80.25% on OOD LIBERO-Pro (+27.0 pp over pi_0.5), and 12.27% overall on full dual-arm RoboDojo with non-zero success on 24/54 tasks (2.95x PEAR-27B), while improving 16-benchmark VLM accuracy by +5.09 pp over Base. Scaling to Qwen3.8-27B lifts full RoboDojo to 16.20% overall with non-zero success on 26/54 tasks and VLM accuracy to 76.85% (+6.18 pp over Base). Full-lifecycle training internalizes 3D spatial control from System 2 into System 1: zero-CoT outperforms Think mode on LIBERO and LIBERO-Pro, and runs at 92.0 ms/step (>10 Hz, 12.3x speedup) on one consumer RTX 5090D GPU.

**Key findings**

- **Finding**: SPAR-9B 在 LIBERO 上达 99.55%（零 CoT Fast）与 99.15%（Think）、LIBERO-Plus 89.71%、OOD LIBERO-Pro 80.25%（比 π0.5 高 27.0 个百分点），零 CoT 模式在单张 RTX 5090D 上运行 92.0 ms/step（>10 Hz，12.3 倍加速）。
- **Inference**: 原生机器人控制的能力提升依赖全生命周期训练（具身 CPT + 多任务 Co-SFT + 多轮 agentic RL），能把 3D 空间控制从 System 2 内化到 System 1，从而零 CoT 胜出并实现实时部署。
- **Recommendation**: 构建原生输出末端位姿 token 的机器人基础模型时，先建立把轨迹转为回放验证多轮动作对话的数据引擎，再依次做具身持续预训练、长上下文 Co-SFT 与 KL 正则多轮 RL，并优先优化零 CoT 实时推理。

**Key figures**

*Framework - Overview of SPAR: scaling native robot control across the full foundation-model pipeline. Top: Without continuous action heads or external tool harnesses, SPAR converts trajectories from 7 r*

![Scaling Native Robot Control in Foundation Models from Pre-Training to Real-Time Deployment - framework](res/2612.22941_framework.png)

*Result - Multi-embodiment physical setpoint data engine. Raw 15–30 Hz trajectories from 7 physical robot platforms (∼500K episodes) and 7 simulation suites (left) are converted into replay-verified m*

![Scaling Native Robot Control in Foundation Models from Pre-Training to Real-Time Deployment - result](res/2612.22941_result.png)

**Why this ranks #31**: 提出 SPAR 全流程范式：闭环物理数据引擎把约 500K 真机轨迹（7 个硬件平台、约 16B robot token）与 7 个仿真套件转成回放验证的多轮动作对话，从 Qwen3.5-9B 经两阶段具身 CPT（约 45B tokens）、278K 上下文 Co-SFT 与 KL 正则多轮 RL（FDPO）。SPAR-9B 在 LIBERO 达 99.55%（零 CoT）与 99.15%（Think）、LIBERO-Pro 80.25%，单张 RTX 5090D 上 92.0 ms/step（>10 Hz）。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- world_embodied axis final count: 31
- Wild-cards in this axis: 0
- Figure assets: 2026-12-15/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-15_world_embodied_entry.md`.
