# Mine Arxiv Daily Digest - 2026-12-01 (具身智能与世界模型 Axis, 20 papers)

**Generated**: 2026-12-01 23:00 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-11-28,2026-11-29,2026-11-30 (announced 2026-12-01 01:00 UTC)

**Batch window**: 2026-11-27T19:00:00Z .. 2026-11-30T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: world_embodied (20 papers, base 15, cap 20)

**Directions**: world_model (9), embodied_ai (11)

**Selection**: 20 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 世界模型、学习型模拟器与具身智能，含移动操作、人形控制、触觉反射、VLA 策略与面向具身任务的强化学习

**Wild-card**: 0 篇 —— world_model 93 篇、embodied_ai 301 篇够格候选都远超本轴 20 个席位，本轴已撞到 axis 上限 20，且有 10 篇 rel≥9 因上限落选，没有启用任何补位名额。

本轴 20 篇撞到上限，world_model 9 篇（基准 7）、embodied_ai 11 篇（基准 8）——多出的 5 个名额由这两个 direction 吸收，因此有 2 篇 world_model 与 8 篇 embodied_ai 的 rel≥9 落选。本轮主线是「世界模型变成可规划的先验」：S-JEPA 把规划写成似然评估、RS-JEPA 用自模型预测下层落点、LeMémoire 用跨 episode 的转移记忆读出动力学码。

---

## 世界模型与学习型模拟器 · `world_model` (9 papers)

9 篇把世界模型往「可规划、可适应」推。规划侧：S-JEPA 把联合嵌入世界模型的规划重写成去噪得分匹配下的目标似然评估，一次前向替代 rollout 与手写距离，CALVIN 验证窗完成率 63% 对 31%，真机 100 次试验完成 85 次；RS-JEPA 用自模型预测下层规划器的落点，LIBERO-Long 达 50.7% 且每次决策模型评估少 44 倍。适应侧：LeMémoire 让 JEPA 世界模型跨 episode 记住自己执行过的转移并读出动力学码，PushT 域外成功率从 50% 提到 72%；SE-JEPA 自动分组轨迹各训一个慢预测器，未见形状上比 AdaJEPA 高 15.4 到 17.1 个百分点。表征侧：E2EWAM 端到端联合学世界-动作模型与潜空间，LIBERO-Plus 84.46%；World-R0 用不对称蒸馏得到因果世界表征，LIBERO 动作生成成功率 97.75%。

### 1. Predicting Sight and Sound for Audio-Visual Perception, World Modeling and Intuitive Physics

**arXiv**: [2611.37579](https://arxiv.org/abs/2611.37579) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, joint-embedding-predictive, audio-visual, world-model, intuitive-physics, Meta Superintelligence Labs | **Categories**: cs.CV, cs.RO, cs.SD | **Pages**: 53

**Authors**: Angel Villar-Corrales; Phillip Rust; Or Tal; Revant Teotia; Dongyan Lin; Jiaang Li; Mahi Luthra; Yosuke Higuchi; Jiayi Shen; Tom Fizycki; Charles-Éric Saint-James; Surya Parimi

**Affiliation**: Meta Superintelligence Labs; Hebrew University of Jerusalem; New York University; University of Copenhagen; Université Paris Dauphine-PSL

**Abstract**

> Sight and sound provide complementary supervision on a shared time axis. Yet, audio-visual (AV) self-supervised methods commonly encode the two streams separately and align them only per clip, and few benchmarks require integrating them; we address both gaps. We introduce JEP-AV, a joint-embedding predictive architecture whose single transformer encodes video, audio, or both over a shared time axis. It predicts a teacher's assignments to learned prototypes (ProtoLoss) within and across modalities, using token-level and 500 ms chunk-level targets. Building on JEP-AV, we explore world modeling over its representation space: AVJ-WM, an autoregressive world model with modules designed for its features, predicts future AV states and plans through lightweight action adapters, and we compare it with diffusion world models (CDiT) trained on the same features. To evaluate cross-modal integration, we introduce two benchmarks: IntPhys-X, whose intuitive physics tasks can only be solved by combining sight and sound, from matching the two streams to reasoning over sound-action associations in context, and AVNav-Bench, in which the world model itself plans toward image or sound goals. JEP-AV sets the state of the art among frozen self-supervised encoders on audio and AV classification and on sound-prompted segmentation. On AVNav-Bench, AVJ-WM reaches the highest success on distant and sound goals, scoring 39.6% and 19.1% vs. at most 26.9% and 5.1% for diffusion world models. On IntPhys-X, JEP-AV averages 65.5% on the no-context scenarios, ahead of all representation models and on par with Gemini-4 Argon (65.3%). Humans reach 84-99%, whereas the best model in each scenario trails them by over 20 points on average. Cross-modal physical understanding remains an open challenge.

**Key findings**

- **Finding**: JEP-AV 以 ProtoLoss 取代特征回归作为 JEPA 目标，音频与视频共享时间轴并按 500 ms chunk 跨模态对齐；在 IntPhys-X 无上下文场景平均 65.5%，与 Gemini-4 Argon 的 65.3% 持平，人类为 84–99%。
- **Inference**: 跨模态直觉物理仍远未解决——每个场景下最好的模型都落后人类 20 分以上，说明把视与听拼在同一条时间轴上还不足以让世界模型形成可用的因果直觉。
- **Recommendation**: 要做音视频世界模型，先照 JEP-AV 用原型分类式目标而非特征回归，并用 500 ms 级别的密集跨模态对齐验证收益，否则极易复制出退化的表示。

**Key figures**

*Result - Overview of JEP-AV. The student predicts EMA teacher targets from masked inputs: per token within modalities and per 500 ms chunk across modalities, both with ProtoLoss.*

![Predicting Sight and Sound for Audio-Visual Perception, World Modeling and Intuitive Physics - result](res/2611.37579_result.png)

**Why this ranks #1**: JEP-AV 用单个 transformer 在共享时间轴上编码视频与音频，并以 ProtoLoss 在 token 级与 500 ms chunk 级预测教师原型；其上构建的 AVJ-WM 在 AVNav-Bench 的 9 秒图像/声音目标上分别取得 39.6% 与 19.1%，而扩散世界模型最高只到 26.9% 与 5.0%，是当日 world_model 方向里把跨模态感知与世界模型规划真正接上的一篇。

---

### 2. LeMémoire: Memory-Conditioned JEPA World Models for Planning in Changing Worlds

**arXiv**: [2611.38780](https://arxiv.org/abs/2611.38780) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, jepa, memory-conditioning, dynamics-shift, test-time-adaptation, Concordia University | **Categories**: cs.AI, cs.CV, cs.LG, cs.RO | **Pages**: 24

**Authors**: Sadman Rakib Pinon; Adamo Orsini; Linlian Jiang; Zhixiang Chi; Jacob Kingi; Yang Wang; Xinxin Zuo

**Affiliation**: Concordia University; Mila – Quebec AI Institute; University of Toronto

**Abstract**

> JEPA world models plan by predicting the consequences of actions in a learned latent space. However, the dynamics of an environment often depend on factors the agent cannot observe, such as friction or the response of its actuators. Because these models predict from only a few recent frames, they cannot distinguish environments that differ only in these factors, and their plans degrade under dynamics shifts. We propose LeMémoire, a JEPA world model that plans by conditioning its predictor on a memory of every transition it has executed in its current world, kept across episodes. As the agent acts, the memory stores each action together with the outcome it produced. From these transitions the model reads a dynamics code, which conditions its predictions of the effects of its next actions. At test time, the model adapts by writing its transitions into its memory, without accessing the hidden factors or changing any weight. In three environments, memory raises planning success under dynamics shifts outside the training range above that of the same model trained on the same data without memory. On PushT, it raises out-of-range success from 50% to 72% and success under unseen dynamics by 18 points, and it significantly outperforms test-time training out of range and under combined shifts in 11 of 12 paired comparisons across environments and backbones. A history encoder limited to the current episode recovers less than half of the gain, so the gain comes from the experience kept across episodes. A JEPA world model can thus adapt to dynamics shifts from a memory of its own transitions.

**Key findings**

- **Finding**: 在 PushT 上，仅更新该世界最近 50 条转移记忆即可把预测落点与真实落点的中位距离从空记忆时的 31 px 降到 10 px；DROID 上 64 个留出 episode 中，记忆让腕部 9 步 rollout 误差在 60 个 episode 里下降，平均降幅 1.3%。
- **Inference**: 收益来自跨 episode 的经验而不是 episode 内历史——只保留当前 episode 的历史编码器只能拿到不到一半的增益，说明世界模型的适应需要一条独立于权重的持久状态通道。
- **Recommendation**: 做 JEPA 规划时把「读过哪些转移」显式建成可持久化的记忆条，而不是每换一个环境就重做梯度微调或只保留窗口内的历史。

**Key figures**

*Framework - LeM´emoire adapts a JEPA world model to dynamics shifts by reading a memory of its own transitions. Each column is one illustrative condition of OGBench-Cube [23], with the same start and go*

![LeMémoire: Memory-Conditioned JEPA World Models for Planning in Changing Worlds - framework](res/2611.38780_framework.png)

*Result - Overview of LeM´emoire. (a) Training on many worlds. The frozen encoder E maps frames to latent states z. The memory M holds earlier transitions from the same world. Each row stores three la*

![LeMémoire: Memory-Conditioned JEPA World Models for Planning in Changing Worlds - result](res/2611.38780_result.png)

**Why this ranks #2**: LeMémoire 让 JEPA 预测器读取跨 episode 保留的自身转移记忆来推断当前世界的动力学编码，测试时只写记忆、不改任何权重：在 PushT 上把训练范围外成功率从 50% 提到 72%，未见动力学下再提升 18 个点，并在 12 组环境×骨干的配对比较中 11 次显著优于 test-time training。

---

### 3. Recursive Self-Models for Efficient and Long-Horizon JEPA Planning

**arXiv**: [2611.39342](https://arxiv.org/abs/2611.39342) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, hierarchical-planning, self-model, jepa, long-horizon, New York University | **Categories**: cs.CV, cs.LG, cs.RO | **Pages**: 21

**Authors**: Zhewen He; Junyi Hu; Jiazhao Liang; Haomian Huang; Zhenhua Li; Shuaihang Yuan; Yi Fang

**Affiliation**: New York University

**Abstract**

> Latent world models plan by searching for actions whose imagined outcome approaches a goal, but this signal is reliable only a few steps ahead. Hierarchical planners extend reach by proposing subgoals with a coarser world model, yet the lower-level planner often cannot reach those subgoals. We argue that the upper level should model where its own lower-level planner lands when pursuing a subgoal, rather than how the world evolves under abstract actions. We call this a self-model, and the resulting recursive planner RS-JEPA. Since reach can only be measured by execution, the self-improvement loop trains the self-model only on executed pursuits and their hindsight relabels, and the hierarchy improves with use. Under deterministic dynamics, a perfect world model and exact search, we prove that an optimistic self-model collapses a hierarchy of any depth to its flat planner and that a calibrated hierarchy of depth K has the reach of a flat planner whose horizon is exponential in K at compute linear in K. Training on executed outcomes provably reaches a unique fixed point within K rounds, while training on imagined outcomes leaves an optimistic self-model in place. Because each level searches a short subproblem the level below can solve, and a prior learned from past plans warm-starts that search, the planner needs far fewer model evaluations per decision than flat search. It applies to any JEPA world model; we instantiate it on V-JEPA 2-AC and LeWM. Under the language-conditioned protocol for LIBERO and RoboCasa, with about 10,000 self-improvement episodes per suite, RS-JEPA reaches 50.7% success on LIBERO-Long, with about 44x fewer model evaluations per decision than V-JEPA 2-AC at equal success and 18x fewer at their operating points. Within the same system, a world-model upper level in place of the self-model loses most of the gain. On a real robot, self-improvement also raises success.

**Key findings**

- **Finding**: RS-JEPA 在 LIBERO-Long 上达到 50.7% 成功率，强于最强基线 Metro-WM 的 37.2%；同等成功率下每次决策的模型评估次数比 V-JEPA 2-AC 少约 44 倍，在各自工作点上少约 18 倍，自改进预算约 1 万 episode 每套件。
- **Inference**: 把上层从「抽象动作下的世界演化」换成「下层规划器的落点」后，深度 K 的层级其可达半径相当于指数级加长的扁平规划，但计算量只随 K 线性增长——瓶颈不在层级结构本身，而在上层预测错了落点。
- **Recommendation**: 搭长时程规划时先实现「下层落点」自模型并只用真实执行轨迹训练；论文证明用想象出来的结果训练会留下过于乐观的上层，LIBERO-Long 成功率会掉到 27.4%。

**Key figures**

*Framework - Aim versus arrival. HWM pulls a cup-blocked drawer toward an unreachable aim; RS-JEPA first moves the cup aside, then opens the drawer. Frames from real robot recordings are shown on either*

![Recursive Self-Models for Efficient and Long-Horizon JEPA Planning - framework](res/2611.39342_framework.png)

*Result - RS-JEPA pipeline. (A) Stage 1 trains the world model and pretrains the other modules on demonstrations. (B) Each decision encodes the observation and the goal. (C) Upper levels search subgoa*

![Recursive Self-Models for Efficient and Long-Horizon JEPA Planning - result](res/2611.39342_result.png)

**Why this ranks #3**: RS-JEPA 主张上层应预测「自己的下层规划器追 subgoal 时会落到哪里」，而不是抽象动作下世界如何演化，且只用真实执行过的轨迹与事后重标注来训练自模型：每个套件约 1 万次自我改进 episode 就在 LIBERO-Long 上拿到 50.7%，比最强基线 Metro-WM 的 37.2% 高 13.5 个点，每次决策的模型评估次数还比 V-JEPA 2-AC 少约 44 倍。

---

### 4. Planning as Likelihood Evaluation: A Score-Based Theory of Joint-Embedding World Models

**arXiv**: [2611.39990](https://arxiv.org/abs/2611.39990) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, score-matching, likelihood-planning, jepa, goal-conditioning, New York University Abu Dhabi | **Categories**: cs.RO | **Pages**: 22

**Authors**: Junyi Hu; Zhewen He; Shuaihang Yuan; Haomian Huang; Jiazhao Liang; Zhenhua Li; Yi Fang

**Affiliation**: New York University Abu Dhabi

**Abstract**

> Joint-embedding world models predict the future in representation space, and a robot plans with them by scoring imagined outcomes against a goal. The score is written by hand: a distance between the latent rolled out to the horizon and the goal latent. It treats an implausible goal like a likely one, sees the goal at one fixed scale, accepts only image goals, and costs a rollout per candidate. We take a different view of the same model. Under denoising score matching, the predictor's objective at a goal bounds the negative log-likelihood of that goal under the candidate actions, and the hand-written distance is this bound's term at the highest noise level. Planning is then likelihood evaluation: one forward pass per candidate, with no rollout and no distance function. The noise level sets the resolution of the cost, the training horizon sets its range, and goals multiply, so an image, several views and a language instruction condition one energy. The same reading says how to train the predictor: predict the clean target at the noise levels where the actions are read. The resulting model, S-JEPA, plans CALVIN manipulation through a frozen video encoder from the instruction alone, completing 63% of the validation windows against 31% for the hand-written distance from a goal image. Where the actions leave the future undetermined, it reaches the goal in 0.86 of instances against 0.38. Read from the released navigation world model without training, the energy reaches the official rollout planner's error in a fortieth of its time, and on PointMaze it matches the DINO-WM planner in a sixteenth. On a real robot arm it completes 85 of 100 trials from a goal image against 60 for the hand-written distance, and 94 from typed instructions.

**Key findings**

- **Finding**: S-JEPA 在 CALVIN 场景 D 的 1,011 个验证窗口上从指令出发完成 63%，手写潜变量距离只有 31%；真机以目标图像完成 85/100 次、键入指令完成 94/100 次，而距离基线为 60/100 次。
- **Inference**: 动作未唯一决定未来的场景最能说明差别——在两个门槽的 Wall 变体上能量规划成功 0.86，距离基线 0.42、rollout 基线 0.38，区分可达 chunk 的 AUROC 为 0.96 对 0.71 与 0.68。
- **Recommendation**: 为 JEPA 写规划器时优先按分数匹配给出的能量给目标打分，并在动作被读取的噪声级别上训练预测器，而不是先训好预测器再手写一个潜空间距离。

**Key figures**

*Framework - Planning as likelihood evaluation. (a) Existing planners roll the predictor out along each candidate and score the endpoint with a distance written after training. (b) S-JEPA reads the cost*

![Planning as Likelihood Evaluation: A Score-Based Theory of Joint-Embedding World Models - framework](res/2611.39990_framework.png)

*Result - The energy reads a likelihood from the conditional score field (closed-form example). Action a (blue) allows two futures, one of them the goal g; a′ (orange) allows one, closer to g than the*

![Planning as Likelihood Evaluation: A Score-Based Theory of Joint-Embedding World Models - result](res/2611.39990_result.png)

**Why this ranks #4**: S-JEPA 指出去噪分数匹配下预测器在目标处的训练能量就是该目标的负对数似然上界，于是规划可以退化为「似然评估」：每个候选只做一次前向、不再 rollout 也不用手写距离，在 CALVIN 场景 D 的 1,011 个验证窗口上从指令出发完成 63%，而手写潜变量距离只有 31%。

---

### 5. Elucidating the Design Space of End-to-end Latent Representation Learning in World Action Models

**arXiv**: [2611.41351](https://arxiv.org/abs/2611.41351) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, end-to-end-latent, slow-feature, world-action-model, manipulation, Tsinghua University | **Categories**: cs.RO | **Pages**: 51

**Authors**: Junming Zhao; Shi Sheng; Jiacheng You; Chenxi Li; Bowen Hu; Chengbo Yuan; Yingdong Hu; Weirui Ye; Yang Gao

**Affiliation**: Tsinghua University; Shanghai Qi Zhi Institute; Spirit.AI; Peking University; Zhejiang University

**Abstract**

> World-Action Models (WAMs) rely on visual latent spaces for both policy perception and future prediction. Yet most prevailing WAMs inherit frozen latents from pixel VAEs or general vision encoders, which are optimized independently of action. In this paper, we explore a direct alternative: jointly learning a WAM and its latent space representation end-to-end. We elucidate this design space from a manipulation-oriented perspective, exposing differences between embodied control and previous general visual representation learning. Through controlled studies, we derive empirical insights into shaping manipulation-relevant representations in WAM. Notably, we find that existing anti-collapse techniques are insufficient: a slow-feature shortcut in end-to-end learning impairs downstream manipulation by eroding temporal dynamics, and we introduce targeted remedies to mitigate this shortcut. We distill these findings into E2EWAM and scale it to 1.6B parameters using approximately 6,400 hours of robot and egocentric human data. E2EWAM outperforms frozen-latent WAMs under matched pretraining conditions. It achieves 84.46% success on LIBERO-Plus and 56.78% on RoboTwin 2.0 (clean-to-randomized), alongside strong real-world manipulation performance and favorable data-scaling behavior.

**Key findings**

- **Finding**: 论文把未来潜变量分解为静态成分、动作相关动态与不可预测噪声，发现即使表示多样性被保住，端到端训练仍会收缩动态系数抹掉时间动态；加入针对性正则后 LIBERO 成功率从 69.95% 升到 94.05%，LIBERO-Plus 从 2.18% 升到 30.43%。
- **Inference**: 动作梯度会经由帧中占多数的静态 patch 反过来塑造表示，把结果拖向慢特征，因此通用视觉表示里的抗坍塌正则并不够用，必须显式保留动态信息。
- **Recommendation**: 想端到端学操作潜空间时，先做「静态/动态/噪声」分解诊断并单独加动态保持项，否则抗坍塌指标看起来正常，拿到的却是一个没有时间动态的表示。

**Key figures**

*Framework - End-to-end latent learning in WAMs. (a) Overview of our progressive design framework. (b) Starting from a latent world model, how should action be integrated to shape the learned representati*

![Elucidating the Design Space of End-to-end Latent Representation Learning in World Action Models - framework](res/2611.41351_framework.png)

*Result - Model architecture overview and action integration study. (a) Overview of our architecture. (b) Action-expert connection topology. (c) Action gradient routing. Using stop-gradient, we progres*

![Elucidating the Design Space of End-to-end Latent Representation Learning in World Action Models - result](res/2611.41351_result.png)

**Why this ranks #5**: E2EWAM 主张把 WAM 的潜空间与策略感知一起端到端学，而不是继承像素 VAE 或通用视觉编码器的冻结潜变量：论文指出现有抗坍塌手段不够，端到端学习会出现「慢特征捷径」侵蚀操作所需的时间动态；据此得到的 1.6B 模型在 LIBERO-Plus 上 84.46%、RoboTwin 2.0 clean-to-randomized 上 56.78%，预训练数据约 6,400 小时。

---

### 6. World-R0: A Unified Representation for World Modeling

**arXiv**: [2611.37003](https://arxiv.org/abs/2611.37003) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, causal-encoder, asymmetric-distillation, video-generation, action-generation, Ke Holdings | **Categories**: cs.CV | **Pages**: 34

**Authors**: Yifeng Shi; Mingwei Xing; Xinliang Wang; Jinrang Jia; Zhenjia Li

**Affiliation**: Ke Holdings Inc.

**Abstract**

> World models support video generation, action generation, and 3D scene generation, but these tasks often rely on different visual representations. Existing methods adapt foundation representations separately for each task, hindering a unified, reusable interface and potentially discarding information. We propose World-R0, a general-purpose world representation that supports causal updates and serves as a unified interface across world-modeling tasks. We compare representation adaptation strategies and develop a simple yet effective post-training approach based on asymmetric distillation. A causal encoder is supervised by a bidirectional video teacher with full spatiotemporal context and an image teacher that processes frames independently. It captures temporal dynamics and fine-grained semantics while accessing only current and past frames. Across five frozen-encoder probing tasks, World-R0 achieves performance broadly comparable to bidirectional V-JEPA2.1-L, while supporting causal updates and temporal compression. We also find that generation quality depends on the alignment between the noise schedule and the representation's energy distribution. Based on feature covariance spectra and feature recoverability after noise addition, we propose feature-energy-aware shift modulation to adapt the noise schedule to each representation. Finally, we evaluate World-R0 on three types of world-modeling tasks. For video generation, it obtains gFVD scores of 114.96, 66.07, and 51.51 on UCF101, Diving48, and K600, outperforming V-RAE under matched DiT settings on all three datasets. For action generation, it achieves a 97.75% average success rate on LIBERO. For 3D Gaussian scene generation, it achieves a gFVD of 93.21 on RE10K without explicit camera-pose inputs. These results show that World-R0 supports video, action, and 3D scene generation while retaining its understanding capabilities.

**Key findings**

- **Finding**: World-R0 用双向 V-JEPA2.1 与逐帧 DINOv3 做非对称蒸馏，得到的因果编码器在 5 个冻结探测任务上与双向 V-JEPA2.1-L 大体相当且支持因果更新；视频生成 gFVD 为 114.96/66.07/51.51，优于 V-RAE 的 117.86/87.96/52.26。
- **Inference**: 生成质量与噪声调度是否匹配表示的能量分布直接相关——特征协方差谱与加噪后可恢复性显示，能量结构不匹配时再好的表示也会在生成环节掉分。
- **Recommendation**: 复用一套冻结表示支撑多种世界建模任务时，优先做非对称蒸馏得到因果接口，并按表示的能量分布调整噪声调度，而不是每个任务各训一套适配器。

**Key figures**

*Framework - World-R0 is a general-purpose world representation that supports causal updates and can serve as a unified interface across different world models.*

![World-R0: A Unified Representation for World Modeling - framework](res/2611.37003_framework.png)

*Result - Comparison framework for the three representation adaptation methods explored in this paper.*

![World-R0: A Unified Representation for World Modeling - result](res/2611.37003_result.png)

**Why this ranks #6**: World-R0 用非对称蒸馏把双向视频教师 V-JEPA2.1 的时空先验与单帧 DINOv3 教师的细粒度语义一起蒸进一个只读当前与过去帧的因果编码器，从而同时服务视频生成、动作生成与 3D 高斯场景生成：UCF101/Diving48/K600 的 gFVD 为 114.96/66.07/51.51，LIBERO 平均成功率 97.75%，RE10K 上 gFVD 93.21。

---

### 7. SE-JEPA: Self-Evolving Latent World Models

**arXiv**: [2611.39434](https://arxiv.org/abs/2611.39434) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, continual-learning, predictive-domains, world-model, test-time-adaptation, Tongji University | **Categories**: cs.AI, cs.RO | **Pages**: 30

**Authors**: Chen Lin; Tu Yiyang; Jiacheng Zhou; Haotian Pu; Bin Li; Longtai Zhang; Shuangkang Fang; Hongwei Wang

**Affiliation**: Tongji University; Zhejiang University of Technology; Fudan University; Shenzhen Institutes of Advanced Technology; Beihang University

**Abstract**

> We propose SE-JEPA, a framework that turns deployment experience into reusable predictive knowledge, enabling world models to learn continually under recurring environmental changes. The method decouples fast within-episode adaptation from cross-episode learning, building predictive capabilities by replaying observed interaction trajectories rather than directly inheriting episode-specific weight updates. SE-JEPA automatically groups predictively compatible trajectories into predictive domains and trains a separate slow predictor for each domain in a fixed representation space. Prediction errors guide experience selection and predictor validation, while current interactions determine which predictor to use for planning. The framework requires neither predefined domain labels nor domain-switch signals and supports both gradient-based and sampling-based planners. Experiments show that SE-JEPA improves test success over AdaJEPA by 15.4-17.1 percentage points on unseen PushObj shapes during pretraining and 15.9-18.7 points on PushT visual shifts. In a repeated-goal stream spanning 14 shape and visual conditions, online success increases from 65.3% to 75.5% over five deployment rounds. Furthermore, with DINO-WM as the backbone, a predictor trained through a single consolidation pass reduces Chamfer distance by 47% on rope instances excluded from learning, without within-episode adaptation. These results demonstrate that SE-JEPA not only corrects current predictions but also enables world models to continually improve subsequent planning. Project Website: https://celveen.github.io/SE-JEPA-Page.

**Key findings**

- **Finding**: SE-JEPA 在未见 PushObj 形状的预训练阶段比 AdaJEPA 高 15.4–17.1 个点，在 PushT 视觉偏移上高 15.9–18.7 个点；跨 14 个形状与视觉条件的重复目标流里，在线成功率五轮部署从 65.3% 升到 75.5%，以 DINO-WM 为骨干时单次巩固把未参与学习的绳状实例 Chamfer 距离降低 47%。
- **Inference**: 关键不在于把 episode 内的权重更新带到下一个 episode，而在于把观测轨迹重放成持久、可按预测域组织的知识——框架既不需要预定义域标签也不需要域切换信号。
- **Recommendation**: 做持续适应时把经验按「预测兼容性」而非时间顺序归档，为每个域单独维护一个预测器，并让规划时按当前交互选择对应预测器，再配合预测误差做经验筛选。

**Key figures**

*Framework - From episodic adaptation to reusable predictive knowledge. Rather than carrying episode-specific parameter updates forward, SE-JEPA consolidates interaction trajectories into persistent, va*

![SE-JEPA: Self-Evolving Latent World Models - framework](res/2611.39434_framework.png)

*Result - Overview of SE-JEPA. Given test-time observations and goals (left), the latent world model performs MPC planning and fast adaptation using observed transitions (middle). After each episode,*

![SE-JEPA: Self-Evolving Latent World Models - result](res/2611.39434_result.png)

**Why this ranks #7**: SE-JEPA 把部署经验变成可复用的预测知识：把快性的 episode 内适应与慢性的跨 episode 巩固解耦，把预测兼容的轨迹自动归入预测域并为每域训练一个慢速预测器；相对 AdaJEPA 在未见 PushObj 形状上提升 15.4–17.1 个点、在 PushT 视觉变化上提升 15.9–18.7 个点，14 个形状与视觉条件的重复目标流上在线成功率从 65.3% 升到 75.5%。

---

### 8. ActTrail: Action-Faithful Video World Modeling with Predicted Point Trajectories

**arXiv**: [2611.40621](https://arxiv.org/abs/2611.40621) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, action-conditioned, point-trajectory, video-world-model, motion-fidelity, University of Science and Technology of | **Categories**: cs.CV | **Pages**: 19

**Authors**: Ao Tian; Yibo Qiu; Shu'ang Sun; Mingzhai Sun

**Affiliation**: University of Science and Technology of China

**Abstract**

> Video world models enable robots to anticipate action consequences, yet visually realistic predictions can still depict motion that differs from actual execution. We introduce ActTrail, which predicts cumulative 2D displacements for a dense set of initial-frame points from an initial RGB image and an action sequence. This translates low-dimensional robot controls into explicit multi-step motion guidance for video generation. Point tracks and adjacent-frame optical flow extracted from training videos provide complementary supervision for cumulative displacement and stepwise motion, respectively. A trajectory fusion module aggregates visual features along predicted paths, writes per-step updates back to their spatial locations, and merges them within the latent time slots of a video diffusion transformer, preserving action-step motion guidance under temporal compression. Experiments on BridgeData V2 and LIBERO demonstrate improved motion fidelity and visual quality in dynamic regions, including a 42.4% reduction in mean cumulative displacement error on BridgeData V2 relative to DreamDojo. Across 52 real-robot trials, human success/failure judgments based on ActTrail's predicted videos agree with recorded execution outcomes in 94.2% of cases, compared with 82.7% for DreamDojo.

**Key findings**

- **Finding**: ActTrail 在 BridgeData V2 上的平均累积位移误差比 DreamDojo 低 42.4%；在 52 次真机试验中，人类依据其预测视频给出的成功/失败判断与真实执行结果的吻合率为 94.2%，DreamDojo 为 82.7%。
- **Inference**: 视觉逼真并不等于动作忠实——点轨迹与相邻帧光流分别约束累积位移与逐步运动，把低维控制显式转成轨迹后才让视频模型在动态区域对齐真实执行。
- **Recommendation**: 做动作条件视频世界模型时给预测器加一条显式的稠密点轨迹分支，并在真机上用「人看视频判断成败」的一致率而不是 FVD 来评估动作忠实度。

**Key figures**

*Framework - Action-conditioned video prediction on BridgeData V2. All methods receive the same initial frame and action sequence. Rows show steps 8 and 12. Overlaid trajectories track a gripper point in*

![ActTrail: Action-Faithful Video World Modeling with Predicted Point Trajectories - framework](res/2611.40621_framework.png)

*Result - Overview of ActTrail. (a) The initial RGB image and actions condition dense cumulative 2D displacement prediction, visualized as selected point trajectories. Point tracks and adjacent-frame*

![ActTrail: Action-Faithful Video World Modeling with Predicted Point Trajectories - result](res/2611.40621_result.png)

**Why this ranks #8**: ActTrail 从初始 RGB 图像与动作序列预测稠密 2D 点的累积位移，把低维机器人控制转成显式的多步运动引导再写回视频扩散 transformer 的潜时间片；在 BridgeData V2 上相对 DreamDojo 把平均累积位移误差降低 42.4%，52 次真机试验中依据其预测视频判断的成功失败与实际执行一致率 94.2%，DreamDojo 只有 82.7%。

---

### 9. Four Logged Interactions for Control of New Shapes: A Frozen Vision-Language Model Meets Latent World Models

**arXiv**: [2611.41017](https://arxiv.org/abs/2611.41017) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, few-shot, latent-world-model, prompting, control, Sun Yat-sen University | **Categories**: cs.CV, cs.LG, cs.RO | **Pages**: 12

**Authors**: Shicheng Yin; Yueyang Ou; Chen Ming Chun; Kaixuan Yin; Yang Liu

**Affiliation**: Sun Yat-sen University; Tianjin University; X-Era AI Lab

**Abstract**

> We study how a frozen vision-language model uses a small record of physical experience to control objects beyond those in the record. PREP turns four logged action sequences into forecasting exchanges with outcome feedback, freezes the transcript, and reuses it for direct goal-image control. On 350 PushObj episodes, adding this record to Claude Opus 5.5 raises success from 12.9% to 65.4%, with unchanged weights and control queries. On three shapes excluded from task-specific data, success reaches 62.7%, versus 14.7-28.7% for DINO-WM, LeWM, and JEPA-WM trained on 20,000 trajectories. The strongest world model remains competitive on training shapes: 63.0% versus PREP's 67.5%. Thus useful control already emerges from logged transitions, with the full practice record performing best. A seven-photograph instantiation on a Franka arm achieves 10/20 successes versus 7/20 without the record and 11/20 for V-JEPA 2-AC; identical-input replay localizes the benefit to lateral action commands.

**Key findings**

- **Finding**: 在 350 个 PushObj episode 上，冻结的 Claude Opus 5.5 不带记录成功 45 次（12.9%），加入四问四答的冻结记录后成功 229 次（65.4%）；在三个训练中未出现的形状上为 62.7%，而用 20,000 条轨迹训练的三个潜世界模型只有 14.7%–28.7%。
- **Inference**: 控制能力可以从极少量自身转移记录中直接涌现——记录同时提供了形状先验与动作后果，因此不必为新形状重训一个潜世界模型，训练形状上最强世界模型 63.0% 与 PREP 的 67.5% 也仅相差 4.5 个点。
- **Recommendation**: 需要为新形状快速拿到控制能力时，先把四段真实交互做成「预测-反馈」记录塞进上下文，再考虑训练潜世界模型，后者在这种冷启动场景性价比明显更低。

**Key figures**

*Framework - PREP at work, with actual model outputs. Left, top: one of the four simulation practice exchanges that form the record P (labeled context in the figure): from the frames and the actions a1:2*

![Four Logged Interactions for Control of New Shapes: A Frozen Vision-Language Model Meets Latent World Models - framework](res/2611.41017_framework.png)

*Result - PREP in outline, and the main result. Left: before deployment, a frozen VLM answers four forecasting problems cut from logged trajectories and is shown the true outcomes and its errors; the*

![Four Logged Interactions for Control of New Shapes: A Frozen Vision-Language Model Meets Latent World Models - result](res/2611.41017_result.png)

**Why this ranks #9**: PREP 把四段已记录的动作序列变成带结果反馈的预测问答记录并冻结，再让同一个冻结的 VLM 直接做目标图像控制：350 个 PushObj episode 上成功率从 12.9% 提到 65.4%，在完全没见过的三个形状上仍有 62.7%，而用 2 万条轨迹训练的 DINO-WM、LeWM、JEPA-WM 只有 14.7%–28.7%。

---

## 具身智能与机器人学习 · `embodied_ai` (11 papers)

11 篇可分四组。训得起：VLA 的在线 RL 逐层研究发现只更新 π0.5 较深位置的动作专家单层即可媲美全 transformer 微调，三个真实精密操作任务各 30/30 成功；NablaPO 把 PPO 六小时的平台收益压到 1.5 分钟。数据从哪来：FreeAct 用生成视频当伪标签把目标域迁移成功率从 2% 提到 57%；DemoFlow 用 3D flow 作一次性模仿的媒介，单条编辑演示把成功率从 21.1% 提到 73.1%。闭环与冷启动：Metric-VLA 每步用跟踪器更新位姿残差，LIBERO-Pose 成功率从 17.4% 升到 71.3%；CaAP 把 code-as-policy 冷启动做到 LIBERO-PRO 零样本 53.9%。难动作：RoboPSer 把 10 个转笔任务从 0% 做到平均 98% 并持续旋转超过 30 分钟；DFM-WAM 用离散流匹配视频加动作专家，LIBERO 95.35%、在线 RL 后 99.7%。

### 10. Reinforcement Learning for VLAs Requires Updating Only a Single Layer

**arXiv**: [2611.37735](https://arxiv.org/abs/2611.37735) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, online-rl, layer-wise, vla, parameter-efficiency, Peking University | **Categories**: cs.LG, cs.RO | **Pages**: 15

**Authors**: Yueru Jia; Perry Dong; Dorsa Sadigh; Chelsea Finn; Shanghang Zhang

**Affiliation**: Peking University; Stanford University

**Abstract**

> Online reinforcement learning (RL) has shown promise for improving vision-language-action (VLA) models and unlocking new manipulation capabilities. While selective VLA fine-tuning has been studied under supervised learning, the trainable capacity required during online RL remains less understood. Unlike behavior cloning on fixed demonstrations, the action distribution used to train the VLA continually evolves through environment interaction. This raises the question: How much of a pretrained VLA must remain trainable during online RL? To investigate this question, we conduct a systematic layer-wise study in an online RL framework, where the VLA is fine-tuned alongside an edit policy and critic. Across five LIBERO tasks, updating a single action expert layer of $π_{0.5}$ at higher relative depth achieves performance comparable to full VLA transformer-block fine-tuning, with several layers exhibiting competitive results. Further analyses show that individual components within a single layer can support online adaptation, while localized updates induce attention redistribution across downstream frozen layers, revealing changes in network computation beyond the updated layer. We observe similar trends across two additional VLA architectures, MolmoAct2 and GR00T-N1.6. On three real-world precision manipulation tasks, single-layer adaptation achieves 30/30 successful trials per task, matching full VLA fine-tuning under the same online RL framework.

**Key findings**

- **Finding**: 在初始成功率 40–60% 的五个 LIBERO-90 任务（2、28、29、60、79）上，单层 AE L14 的最终成功率与全量微调相当并在任务 2、28、29 上更优，L13–L16 多层都有竞争力，任务 79 上各层最终成功率落在 88.00%–95.33%。
- **Inference**: 局部更新会让注意力在下游冻结层之间重新分配，说明单层适配带来的变化不局限于被更新的那一层，「少参数」并不等于「少改变行为」。
- **Recommendation**: 在线 RL 微调 VLA 时先做层扫描挑一个较深的动作专家层作为可训练容量，把算力留给采样与 rollout，通常比默认的全量微调更划算。

**Key figures**

*Framework - Illustration of the different adaptation dynamics in offline BC and online RL. Starting from a pretrained policy (b) in the scene shown in (a), offline BC fits a fixed demonstration distribu*

![Reinforcement Learning for VLAs Requires Updating Only a Single Layer - framework](res/2611.37735_framework.png)

*Result - Overview of single-layer VLA adaptation under EXPO-FT. (a) Online RL with flow-matching VLA updates. (b) One trainable transformer block in the vision-language backbone or action expert, wit*

![Reinforcement Learning for VLAs Requires Updating Only a Single Layer - result](res/2611.37735_result.png)

**Why this ranks #10**: 这篇论文系统回答在线 RL 到底需要让 VLA 的多少容量保持可训练：在五个 LIBERO 任务上，只更新 π0.5 的一个动作专家层（AE L14）即可达到与全量微调相当的最终成功率，在任务 2、28、29 上还更好；三个真机精密操作任务上单层适配每个任务 30/30 成功，与全量微调持平。

---

### 11. Metric-VLA: Closing the Loop Between 3D Object Pose and Action

**arXiv**: [2611.37830](https://arxiv.org/abs/2611.37830) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, metric-instruction, 3d-pose, vla, closed-loop, Technical University of Munich | **Categories**: cs.CV, cs.RO | **Pages**: 12

**Authors**: Weihang Li; Junwen Huang; Muayad Chalabi; Yuan Feng; Yuming Li; Junsheng Ding; Yuan Tian; Can Lin; Slobodan Ilic; Benjamin Busam

**Affiliation**: Technical University of Munich; MCML; SavorCode; Meta; Siemens AG

**Abstract**

> Vision-language-action (VLA) policies learn diverse manipulation skills from large-scale, task-oriented datasets, yet often struggle with metric instructions such as "move the bottle 10 cm to the right". Following these commands requires tracking the object's motion and determining how much remains to reach the target, quantities that current VLAs typically leave implicit. We present Metric-VLA, which closes the loop directly between 3D object pose and action. A goal reasoner combines visual grounding with geometric composition to translate the instruction into a 3D object goal pose. Two continuous pose tokens provide the action expert with the current pose of the commanded object and its remaining residual to the goal. After each action chunk, a CAD-free tracker fuses visual tracks with gripper kinematics to update the object pose and goal residual. The consequence of acting becomes the next condition for planning. We evaluate metric instructions, spatial relations, and their compositions using the achieved object pose. For this, we introduce LIBERO-Pose and ROP to benchmark simulated and real robot actions. On LIBERO-Pose, Metric-VLA outperforms the strongest of seven learned baselines, raising overall success from 17.4% to 71.3%; on ROP, it improves over $π_{0.5}$ from 24.0% to 72.7%. Project page: https://colin-de.github.io/Metric-VLA/

**Key findings**

- **Finding**: LIBERO-Pose 上 Metric-VLA 总体成功率 71.3%，π0.5 仅 4.4%、七个学习基线中最强的 Cosmos Policy 为 17.4%；分命令类型为度量 67.8%、语义 78.3%、复合 67.8%，未见物体上 60.6% 对基线最高 7.2%。
- **Inference**: 度量指令的失败根源是视觉歧义——度量命令下没有任何一张图能说明物体从哪开始，而「当前位姿到目标位姿的残差」恰好能区分「待执行」与「已完成」，所以位姿必须闭环更新。
- **Recommendation**: 要让 VLA 听懂「向右移动 10 厘米」这类指令，必须把位姿与残差做成显式输入并逐动作块更新；论文消融显示冻结位姿 token 会让成功率从 71.3% 掉到 26.7%，只喂 RGB-D 则不超过 3.9%。

**Key figures**

*Framework - Metric-VLA bridges 3D object pose with VLA action generation, making the object manipulation metrically evaluable. ❶The semantic goal reasoner maps language to an object goal pose. ❷Pose tok*

![Metric-VLA: Closing the Loop Between 3D Object Pose and Action - framework](res/2611.37830_framework.png)

*Result - Metric-VLA. (a) At command time, the goal reasoner grounds the instruction ℓin the external RGB-D image, the pose estima- tor [38] returns the start pose ˆT0 from the subject mask, and the r*

![Metric-VLA: Closing the Loop Between 3D Object Pose and Action - result](res/2611.37830_result.png)

**Why this ranks #11**: Metric-VLA 把 3D 物体位姿直接接进 VLA 的回路：目标推理器把指令翻译成 3D 目标位姿，两个连续位姿 token 给出当前位姿与剩余残差，动作块执行后再用无 CAD 跟踪器更新位姿；新建的 LIBERO-Pose（540 个任务、1.5 万条示范）上总体成功率从七个学习基线里最强的 17.4% 提到 71.3%，真机 ROP 上从 π0.5 的 24.0% 提到 72.7%。

---

### 12. $\nabla$PO: Ultra-Efficient Policy Optimization Through Environment Gradients

**arXiv**: [2611.39503](https://arxiv.org/abs/2611.39503) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, first-order-rl, physics-adjoint, gpu-simulator, whole-body-control, UC Davis | **Categories**: cs.AI, cs.RO | **Pages**: 26

**Authors**: Weyl Lu; Gao Zhu; Weijie Lai; Zaishuo Xia; Yubei Chen

**Affiliation**: UC Davis

**Abstract**

> Zeroth-order reinforcement learning methods such as PPO treat the simulator as a black box and require hours to days of compute for whole-body robot control, while existing first-order methods fail on contact-rich dynamics due to exploding gradients and slow differentiable simulators. We introduce NablaPO ($\nabla$PO), a first-order policy optimization framework built on three pillars: per-sample gradient clipping relative to the batch median, multi-step action-target regression that forms an automatic action-space trust region, and ultrafast exact adjoints in NablaEngine, our GPU physics engine that computes exact MuJoCo contact adjoints 8-12x faster and forward dynamics 5x faster than MuJoCo Warp on current GPUs. Training a single policy across all 40 LAFAN1 humanoid motion clips on one GPU, NablaPO matches the plateau return of a 6-hour PPO run in 1.5 minutes (200x faster), SuperMimic's reported 3-hour score in 5.3 minutes (34x faster), and InstantTrack's 2.6-hour plateau in 17 minutes (9x faster), while achieving a higher asymptotic return (0.929 vs. 0.890) with zero falls and 2.1-7.6x lower root drift over 200 s horizons; the tracker deploys directly from simulation to a physical Unitree G1 without real-world fine-tuning. Across 16 DeepMind Control and Brax benchmarks, NablaPO reaches 80% of peak return faster than PPO on 14 of 16 tasks, achieves the highest final return on 13 of 16, and exceeds the final return of prior first-order methods on every task they were run on (SHAC: 16, AHAC: 15). The same learner acquires humanoid velocity tracking in 3 minutes, 2 kg box lifting in 10 minutes, joint joystick-and-motion control in 11 minutes, and 10-terrain traversal in 20 minutes. By collapsing multi-hour training into minutes on a single GPU, NablaPO removes the compute bottleneck in whole-body robot learning and makes systematic scaling studies practical.

**Key findings**

- **Finding**: NablaEngine 计算精确 MuJoCo 接触伴随比 MuJoCo Warp 快 8–12 倍、正向动力学快 5 倍；∇PO 在单卡上 1.5 分钟达到 6 小时 PPO 的平台回报（200 倍）、5.3 分钟达到 SuperMimic 报告的 3 小时成绩（34 倍）、17 分钟达到 InstantTrack 的 2.6 小时平台（9 倍）。
- **Inference**: 全身机器人控制的瓶颈过去主要是仿真吞吐而非算法——一旦一阶梯度能拿到精确伴随，「每个任务重新训练数小时」的惯例被抹平，16 个 DeepMind Control 与 Brax 任务里有 14 个达到 80% 峰值回报比 PPO 更快、13 个最终回报最高。
- **Recommendation**: 做接触丰富的全身控制时值得引入带精确伴随的一阶优化器，配合按 batch 中位数做的逐样本梯度裁剪与多步动作目标回归，把算力预算从「天」压到「分钟」。

**Why this ranks #12**: ∇PO 用一阶梯度替代 PPO 的零阶估计，配自研 GPU 物理引擎 NablaEngine 提供精确的 MuJoCo 接触伴随（比 MuJoCo Warp 快 8–12 倍、正向动力学快 5 倍）：单个策略同时追 40 段 LAFAN1 动作，1.5 分钟就达到 6 小时 PPO 的平台回报（200 倍加速），渐近回报 0.929 对 0.890 且零摔倒。

---

### 13. FreeAct: Demonstration-Free Robot Adaptation via Action-Grounded Generated Videos

**arXiv**: [2611.40406](https://arxiv.org/abs/2611.40406) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, latent-action, generated-video, domain-adaptation, vla, BNRist | **Categories**: cs.RO | **Pages**: 22

**Authors**: Zhe-Han Mo; Jia-Ning Li; Jiaxi Song; Meng-Hao Guo; Shi-Min Hu

**Affiliation**: BNRist, Department of Computer Science and Technology, Tsinghua University

**Abstract**

> Adapting pretrained Vision-Language-Action (VLA) policies to new deployment environments typically requires collecting expert demonstrations in each target domain, which is costly and difficult to scale. In this paper, we present FreeAct, a framework for demonstration-free robot adaptation that converts generated videos into physically grounded supervision. A key challenge is that generated manipulation videos, while visually plausible, often contain embodiment artifacts and kinematic inconsistencies that make direct inverse-dynamics labeling unreliable. FreeAct addresses this challenge by learning a discrete latent action space from large-scale multi-lab robot videos and aligning it with camera-frame end-effector SE(3) motion and gripper-state changes. The resulting latent action tokenizer captures task-relevant motion while reducing reliance on embodiment-specific visual artifacts, enabling generated target-domain videos to be pseudo-labeled with reliable latent action tokens. These tokens are first injected into VLA pretraining and then used, together with source-domain action supervision, to adapt the policy to unseen environments. Empirically, FreeAct improves success from 2% to 57% under target-domain shift using generated videos alone, and further to 74% through self-evolution guided by a multimodal large language model (MLLM) on the policy's own rollouts, without expert demonstrations. Further analysis shows that the learned latent action space forms a kinematically structured and transferable representation, establishing generated videos as a scalable source of supervision for robot manipulation. Code and data are available at https://freeact.pages.dev

**Key findings**

- **Finding**: 仅用生成视频适配时，目标域偏移下的成功率从 2% 升到 57%；再由多模态大模型裁判在策略自身 rollout 上做自我进化，提到 74%，全程不需要任何专家示范。
- **Inference**: 生成视频直接做逆动力学标注不可靠，因为它带具身伪影与运动学不一致；把离散潜动作码本锚定到相机系末端执行器 SE(3) 与夹爪状态后，伪标签才既覆盖任务相关运动又摆脱特定具身的视觉特征。
- **Recommendation**: 想用生成数据适配机器人策略，先学一个与末端执行器运动学对齐的离散潜动作空间再打伪标签，并配套检查其码本邻域是否具有可线性解码的运动学结构。

**Key figures**

*Framework - Stage-1 latent action model. A frozen DINOv3 encoder maps a frame pair to continuous latents ze, vector-quantized into discrete tokens zq against codebook C. A reconstruction decoder predict*

![FreeAct: Demonstration-Free Robot Adaptation via Action-Grounded Generated Videos - framework](res/2611.40406_framework.png)

*Result - Stages 2 and 3 of FreeAct. The frozen stage-1 latent action model (top-left) tokenizes a frame pair into a discrete sequence, which the VLA backbone is trained to autoregressively predict fr*

![FreeAct: Demonstration-Free Robot Adaptation via Action-Grounded Generated Videos - result](res/2611.40406_result.png)

**Why this ranks #13**: FreeAct 免示范地把生成视频变成物理上有依据的监督：从多实验室机器人视频学一个离散潜动作空间，并把它与相机系末端执行器 SE(3) 运动和夹爪状态变化对齐，再用这些 token 给生成的目标域视频打伪标签；在目标域偏移下仅用生成视频就把预训练 VLA 成功率从 2% 提到 57%，再靠 MLLM 引导的自我进化提到 74%。

---

### 14. RoboPSer: Reliable and Diverse Robotic Pen Spinning via Guided Model-to-Policy Refinement

**arXiv**: [2611.41908](https://arxiv.org/abs/2611.41908) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, sim-to-real, pen-spinning, contact-rich, residual-policy, Tsinghua University | **Categories**: cs.AI, cs.CV, cs.RO | **Pages**: 79

**Authors**: Xueyi Liu; Haozhe Cui; Xizhe Feng; He Wang; Li Yi

**Affiliation**: Tsinghua University; Galbot; ShanghaiTech University; Peking University; Shanghai Qi Zhi Institute

**Abstract**

> Simulation-trained policies can fail entirely on real robots when dexterous manipulation requires precisely timed forces and contact transitions, even after actuator, delay, and contact calibration. We present a three-stage framework that advances such policies from zero success to reliable execution across ten pen-spinning tasks spanning rapid motion, changing frictional contacts, and geometrically constrained finger gaiting. The framework uses real-world experience to improve both the training simulator and the deployed controller. Offline human guidance and coarse-physics-guided analysis identify targeted corrections, which we optimize through physical trials to establish initial success. The resulting trajectories support learning a hybrid simulator with shared per-contact neural compensation, reducing contact-model mismatch and enabling policy refinement in simulation. The refined controller provides a stronger high-frequency feedback base, while its rollouts define a structured action representation for learning coordinated residual sequences through real-world reinforcement learning. This enables direct real-world optimization without further dynamics-model refinement. Across six dynamic and four slower tasks on two hand embodiments, mean success rises from 0% to 98% over 50 trials per task (all $\geq 90\%$, nine $\geq 96\%$, six 100%). Sustained rotation exceeds 20 minutes on selected tasks and 30 minutes ($268π$ radians) beyond pen spinning. Selected policies partially generalize zero-shot to new objects; 250-500 additional real-world rollouts yield 96-100% success on seven variants and 16+ minutes of continuous rotation on an eighth. These results suggest a practical sim-to-real path from zero success under direct transfer to reliable real-world execution of challenging, dynamic, contact-sensitive dexterous skills. Website: https://robopser.pages.dev/

**Key findings**

- **Finding**: 十个笔旋转任务在两种手型上各做 50 次试验，平均成功率从直接迁移的 0% 提到 98%，全部任务 ≥90%、其中六个达到 100%；三个循环任务的平均累计旋转达到 79.8π、80.2π 与 21.4 弧度，最长两次超过 20 分钟。
- **Inference**: 接触密集的动态技能失败的主因是仿真接触模型偏差而非控制器本身——先用真机轨迹学出带共享每接触神经补偿的混合仿真器，才让后续策略精修与真机残差学习有立足点。
- **Recommendation**: 做笔旋转这类高速动态技能时，先用少量真机试错换取接触补偿数据并重建混合仿真器，再进入真机残差强化学习；直接迁移与单纯调参都拿不到成功率。

**Key figures**

*Framework - Diverse Pen Spinning Skills. (A) Thumb-Around (2.4𝜋–3.1𝜋rad/s; left) and a variant (right). (B) Sonic (down) (1.5𝜋–2.6𝜋 rad/s). (C–F) Pass variants with different initial pen poses and cycle*

![RoboPSer: Reliable and Diverse Robotic Pen Spinning via Guided Model-to-Policy Refinement - framework](res/2611.41908_framework.png)

*Result - Sim-to-Real Challenges and Real-World Evaluation of Ten Pen-Spinning Tasks. (A) Columns denote tasks; rows show eight challenge subcategories grouped into four color-coded categories. Defini*

![RoboPSer: Reliable and Diverse Robotic Pen Spinning via Guided Model-to-Policy Refinement - result](res/2611.41908_result.png)

**Why this ranks #14**: RoboPSer 给出从零成功到可靠执行的笔旋转 sim-to-real 路径：先用离线人工指导与粗物理分析定位接触建模偏差，再通过物理试验优化得到初始成功轨迹，用这些轨迹训练带共享每接触神经补偿的混合仿真器，最后在真机上用残差序列强化学习直接优化；十个笔旋转任务（两种手型）各 50 次试验的平均成功率从 0% 提到 98%。

---

### 15. TEEM: Task-Guided Event Evidence Memory for Long-Horizon Manipulation

**arXiv**: [2611.37109](https://arxiv.org/abs/2611.37109) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, external-memory, keyframe-sampling, vla, long-horizon, Fudan University | **Categories**: cs.CV | **Pages**: 18

**Authors**: Bang Hu; Jiacheng Liu; Ping Chen; Fan Zhang; Wei Cao

**Affiliation**: Fudan University; Westlake University

**Abstract**

> Memory remains a challenge in long-horizon robotic manipulation, particularly for VLA policies that must rely on visual information that may disappear before a later action requires it. We introduce \textbf{TEEM} (\emph{Task-Guided Event Evidence Memory}), which uses subtask-linked targets to guide the sampling of task-relevant visual evidence. At initialization, a VLM planner organizes the instruction into ordered, subtask-linked targets and evidence descriptions. During execution, we use motion prominence $P$ to identify observations near deceleration-to-stability transitions, target-conditioned visual quality $Q$ evaluates the active target regions, and temporal stability $S$ selects a representative RGB observation for each plan node. TEEM supplies these observations through the receiving policy's native memory pathway without changing its backbone or action-generation mechanism. We evaluate TEEM with MemoryVLA on LIBERO-Long, with EventVLA on RoboTwin-MeM, and on three physical-robot tasks. On LIBERO-Long, TEEM matches or improves success on every evaluated task, raising mean success from 90.0\% to 91.8\% on Long-10 and from 93.4\% to 94.2\% on the selected Long-90 subset. On RoboTwin-MeM, TEEM reaches an 86.0\% mean success rate, compared with 77.1\% for EventVLA under the same evaluation. On a DOBOT CR5V, TEEM also achieves remarkable improvement with the 5$π_{0.5}$ policy. These results show that TEEM can improve access to earlier visual evidence across distinct VLA memory pathways and physical-robot execution.

**Key findings**

- **Finding**: TEEM 在 LIBERO-Long 的 Long-10 上把平均成功率从 90.0% 提到 91.8%，Long-90 选定子集从 93.4% 提到 94.2%，其中 Two Moka Pots 从 62% 提到 70%；在 RoboTwin-MeM 上平均 86.0%，而原生 EventVLA 为 77.1%。
- **Inference**: 三个打分项各司其职——去掉运动显著度 P 后 Press Button Keyframe 从 100% 掉到 0%，因为目标条件质量 Q 只说明该看哪里、定位不出那个转瞬即逝的交互时刻；而去掉 Q 的 Find Seal Stamp 仍保留 34%。
- **Recommendation**: 给带记忆通道的 VLA 做长时程任务时，把证据采样拆成「用物理事件线索定窗口」与「用目标条件质量定帧」两件事并保留时间稳定性筛选，否则关键交互时刻会被直接错过。

**Key figures**

*Framework - TEEM focuses target memory through task-guided evidence focusing. (a) Earlier evidence may disappear before a later decision, so identical current observations can call for different actions*

![TEEM: Task-Guided Event Evidence Memory for Long-Horizon Manipulation - framework](res/2611.37109_framework.png)

*Result - Overview of the TEEM framework. (a) At initialization, the Planning Module maps the instruction, initial RGB image, and task-family specification to an ordered plan of grounded, subtask-link*

![TEEM: Task-Guided Event Evidence Memory for Long-Horizon Manipulation - result](res/2611.37109_result.png)

**Why this ranks #15**: TEEM 用子任务关联的目标来引导采样任务相关的视觉证据：初始化时 VLM 规划器把指令拆成有序的子任务目标与证据描述，执行时用运动显著度 P、目标条件视觉质量 Q 与时间稳定性 S 选出每个计划节点的代表帧，再通过接收策略自带的记忆通道注入；LIBERO-Long 的 Long-10 平均成功率从 90.0% 升到 91.8%，RoboTwin-MeM 上 86.0% 对 EventVLA 的 77.1%。

---

### 16. DFM-WAM: Discrete Flow Matching World-Action Models from Pretraining to Post-Training

**arXiv**: [2611.39651](https://arxiv.org/abs/2611.39651) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, discrete-flow-matching, world-action-model, reinforcement-learning, pretraining-scale, Shanghai Jiao Tong University | **Categories**: cs.RO | **Pages**: 23

**Authors**: Yitian Liu; Yuhao Wu; Weijie Shen; Zhixuan Liang; Congsheng Xu; Haotian Liang; Wenjie Xu; Sheng Zhang; Zhongshan Liu; Yinan Mao; Lei Xu; Xinping Guan

**Affiliation**: Shanghai Jiao Tong University; Tsinghua Shenzhen International Graduate School, Tsinghua University; Baidu AI Cloud; Princeton University; University of Hong Kong

**Abstract**

> World-Action Models (WAMs) empower robot manipulation by using training-time future visual supervision to learn action-relevant dynamics, yet prevailing WAMs rely on continuous formulations for both their video backbones and action heads. However, as discrete video generators using iterative global refinement now rival continuous diffusion in spatiotemporal modeling, a natural question arises: can a pretrained discrete video backbone with discrete future-frame supervision equally internalize physical dynamics for control? Meanwhile, for action generation, discrete representations avoid the temporal over-smoothing of continuous policies, enhance state reactivity, and naturally align with reinforcement learning (RL). To explore this unified discrete paradigm, we present DFM-WAM, a compact 2.3B model pairing a 1.7B Discrete Flow Matching (DFM) Video Expert with a 0.6B DFM Action Expert under joint cross-entropy training. We find that generic discrete video priors effectively transfer to visuomotor control, achieving 95.35% on LIBERO without embodied pretraining, while scaling embodied pretraining boosts average success across clean and randomized scenes on the 50-task RoboTwin 2.0 benchmark to 91.47% (Full) and 54.74% (Clean-to-Random). Furthermore, we derive exact path-level importance sampling ratios for multi-step DFM denoising via transition-kernel cancellation, enabling online RL that elevates LIBERO success to 99.7% and RoboTwin eight-task success from 83.25% to 92.97%. Finally, we combine dense visual-change consistency rewards with sparse task rewards, enabling joint optimization of both Video and Action experts through a single PPO objective and pushing RoboTwin eight-task success to 93.75%.

**Key findings**

- **Finding**: 仅 2.3B 参数的 DFM-WAM 在不做具身预训练时于 LIBERO 达 95.35%；在 557.9M 窗口语料上做具身预训练后，RoboTwin 2.0 的 50 个任务 Full 平均 91.47%、clean-to-randomized 为 54.74%，可与 5B–8B 的连续 WAM 相当或更好。
- **Inference**: 通用离散视频先验可以直接迁移到视觉运动控制——论文用转移核抵消推出多步离散流匹配去噪的精确路径级重要性采样比，使 PPO 能直接校准离散去噪策略，才把 LIBERO 从 95.35% 推到 99.7%、RoboTwin 八任务从 83.25% 推到 92.97%。
- **Recommendation**: 想在离散视频生成骨干上做控制时，先确认多步去噪的路径级重要性采样比可解析求出，否则 PPO 类后训练在离散动作空间上无法稳定套用。

**Key figures**

*Framework - Base DFM-WAM architecture and discrete generation. (a) The Video and Action Experts predict future head-frame tokens and an action chunk, with actions conditioned on the state and current-co*

![DFM-WAM: Discrete Flow Matching World-Action Models from Pretraining to Post-Training - framework](res/2611.39651_framework.png)

*Result - Pretraining corpus composition over 557.9M windows spanning human egocentric videos and simulated/real robot data.*

![DFM-WAM: Discrete Flow Matching World-Action Models from Pretraining to Post-Training - result](res/2611.39651_result.png)

**Why this ranks #16**: DFM-WAM 把世界动作模型整体换成离散范式：1.7B 离散流匹配视频专家加 0.6B 离散流匹配动作专家共 2.3B 参数，在 5.579 亿训练窗口的语料上做联合交叉熵预训练；不接触具身预训练即可在 LIBERO 拿到 95.35%，加具身预训练后在 RoboTwin 2.0 的 50 个任务上 Full 为 91.47%、clean-to-randomized 为 54.74%，在线 RL 把 LIBERO 再推到 99.7%。

---

### 17. WorldAug: Augmenting Robot Demonstrations through Physical-World Randomization and Controlled Perturbations

**arXiv**: [2611.40282](https://arxiv.org/abs/2611.40282) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, data-augmentation, robot-randomization, vla, sim-to-real, College of Information Sciences and | **Categories**: cs.CV, cs.LG, cs.RO | **Pages**: 10

**Authors**: Imran Kabir; Yaoyu He; Md Alimoor Reza; Syed M. Billah

**Affiliation**: College of Information Sciences and Technology, Pennsylvania State University; Department of Mathematics and Computer Science, Drake University

**Abstract**

> Learning from demonstration requires data that cover the visual and physical conditions a robot will encounter. Collecting this variation manually is labor-intensive, while augmentation must preserve consistency between observations and executable actions. We present WorldAug, a system that turns a verified seed demonstration into a repeatable physical data-generation process. For each task variant, the system reuses the authored task structure: a Doer robot executes the task with controlled perturbations and resets the target, while a Randomizer robot adds and relocates physical objects between episodes. Each additional episode records observations and actions from the same physical interaction. Our prototype pairs a fixed-base Trossen WidowX arm with a Stretch 3 mobile manipulator and supports variation in target placement, distractors, illumination, and pre-grasp approaches. In a pick-and-place study with eight target objects, eight seed demonstrations produce 480 additional physical episodes. Fine-tuning $π_{0.5}$, a vision-language-action (VLA) model, on the generated dataset increases success from 8.33% to 95.83% under target-position variation and from 4.17% to 66.67% with 11 distractors, compared with a 16-demonstration manual baseline. MT-ACT, a policy trained from scratch, also benefits from the generated data. With varied target positions, its success rate increases from 0.00% to 45.83% without distractors and from 0.00% to 29.17% with 11 distractors.

**Key findings**

- **Finding**: 八个种子演示自动生成 480 个物理回合（连种子共 488 条）；微调 π0.5 后目标位置变化下成功率从 8.33% 升到 95.83%，11 个干扰物下从 4.17% 升到 66.67%，都优于 16 条人工示范的基线；从头训练的 MT-ACT 也从 0.00% 升到 45.83% 与 29.17%。
- **Inference**: 扩展示示的关键不是图像层面的增强，而是让机器人本体去改变真实物理条件——干扰物逐步加到 11 个、光照每两回合变化一次，从而覆盖策略真正会遇到的观测与可执行动作分布。
- **Recommendation**: 缺数据时先搭「双机器人」扩采系统，用固定基座臂做受控执行、用移动机械臂做场景扰动，八条种子演示即可把 π0.5 类微调基线拉到 90% 以上。

**Key figures**

*Framework - Physical demonstration augmentation. (1–2) The Randomizer initializes the scene. (3–5) The Doer performs the pick-and-place task. (6) The Doer resets the target at a new location. (7–9) The Ra*

![WorldAug: Augmenting Robot Demonstrations through Physical-World Randomization and Controlled Perturbations - framework](res/2611.40282_framework.png)

**Why this ranks #17**: WorldAug 把一条验证过的种子演示变成可重复的物理数据生成流程：Doer 机器人在受控扰动下执行任务并复位目标，Randomizer 机器人每三回合加入并挪动一个干扰物，八个种子演示自动产出 480 个额外物理回合；用这批数据微调 π0.5 后，目标位置变化下成功率从 8.33% 升到 95.83%，11 个干扰物时从 4.17% 升到 66.67%。

---

### 18. CaAP: Code as Adaptive Policies for Cold-Start Robot Manipulation

**arXiv**: [2611.40563](https://arxiv.org/abs/2611.40563) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, code-as-policy, cold-start, llm-agent, online-adaptation, Harbin Institute of Technology | **Categories**: cs.RO | **Pages**: 19

**Authors**: Pianran Huang; Ziyi Liu; Zhaoxin Luo; Qichen Tan; Jiajie Xu; He Huang; Min Zhang; Zhijun Li

**Affiliation**: Harbin Institute of Technology; Soochow University

**Abstract**

> Code-as-policy methods enable robot manipulation without task-specific training, but they often achieve low zero-shot success and require extensive interaction to adapt to new tasks. We present CaAP, a framework that improves both zero-shot performance and few-trial adaptation efficiency. Within a trial, Self-Adaptive Process Monitoring lets the agent specify when and how to observe execution, while Heritable Handoff deliberately suspends the program when its assumptions no longer hold, preserving the scene and program state for subsequent recovery. Across trials, LoreCraft consolidates successes and failures into declarative lessons and reusable executable tools, enabling subsequent attempts to build on prior experience. On LIBERO-PRO, CaAP achieves 53.9% average zero-shot success, about three times that of the strongest code-based baseline, CaP-Agent0 (18.0%), and 10.3 percentage points above the strongest evaluated vision-language-action baseline. After 15 online adaptation trials per task, validation-based program selection raises the average success rate to 73.1%. This exceeds the 61.7% reported by ASPIRE with Opus 4.6 while using about one-sixth of its rollouts and one-tenth of its cost. Experiments on a real bimanual mobile manipulator further demonstrate the applicability of CaAP to physical robot manipulation.

**Key findings**

- **Finding**: LIBERO-PRO 六个 split 上 CaAP 零样本平均最终成功率 49.6%、ever-success 53.9%，代码基线 CaP-Agent0 为 18.0%、最强 VLA 基线 Continuous Reasoning 为 43.6%；每任务 15 次在线适应后平均成功率升到 73.1%，超过 ASPIRE 报告的 61.7%，且只用了约六分之一 rollout 与十分之一成本。
- **Inference**: 代码策略的失败常来自「跑到底才发现前提已失效」而不是生成能力不足——能主动挂起程序、保留现场并把失败写成可复用经验，比让程序一次跑完更关键。
- **Recommendation**: 用大模型写机器人代码时务必内建挂起与交接机制，并把每次失败整理成显式的声明式经验条目，否则下一轮仍会重复同样的错误前提。

**Key figures**

*Framework - Prior code-as-policy versus CaAP. Top: a prior agent runs each turn’s code to the end, tips the object over and later turns cannot grasp the fallen object. Bottom: CaAP captures the uncertai*

![CaAP: Code as Adaptive Policies for Cold-Start Robot Manipulation - framework](res/2611.40563_framework.png)

*Result - CaAP overview. Within a trial, generated code selects action intervals for visual monitoring and can deliberately hand off control when further decisions are needed. Witness evidence and han*

![CaAP: Code as Adaptive Policies for Cold-Start Robot Manipulation - result](res/2611.40563_result.png)

**Why this ranks #18**: CaAP 让生成的程序掌握自己的执行过程：trial 内用 Self-Adaptive Process Monitoring 指定何时观测、用 Heritable Handoff 在假设失效时挂起程序并保留现场，trial 间用 LoreCraft 把成败沉淀为声明式经验与可复用工具；在 LIBERO-PRO 的 60 个任务上零样本平均成功率 53.9%，是最强代码基线 CaP-Agent0（18.0%）的三倍，每任务 15 次在线适应后升到 73.1%。

---

### 19. DemoFlow: From One Demonstration to Unseen Interactions via 3D Flow

**arXiv**: [2611.40688](https://arxiv.org/abs/2611.40688) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, one-shot-imitation, 3d-flow, data-augmentation, bimanual, Korea Institute of Science and Technology | **Categories**: cs.RO | **Pages**: 21

**Authors**: Sangjun Noh; Dongwoo Nam; Seunghyeok Hyun; Kangmin Kim; Kyoobin Lee

**Affiliation**: Korea Institute of Science and Technology (KIST); Gwangju Institute of Science and Technology (GIST)

**Abstract**

> Imitation learning trains a robot policy directly from human demonstrations and has become a common way to teach manipulation skills. However, a learned policy rarely succeeds beyond the scenes that its demonstrations cover, so every new object placement, instructed target, or object state calls for more demonstrations, which are costly to collect. Existing one-shot methods edit a single demonstration into new ones by transforming segmented objects with rigid poses, which suits new placements but does not change which part moves or the shape it starts in. Meanwhile, 3D flow, which records where each point in the scene moves over the next steps, has been used to transfer motion across embodiments or to strengthen the observation features of a policy. Our key insight is that 3D flow can be the medium of one-shot imitation itself. Since a flow records how every point moves without grouping the points into objects, one point-wise edit of the points, their flow, and the robot hands creates a new demonstration, such as a moved scene, another drawer of the same cabinet, or a new rope shape. We present DemoFlow, which edits the 3D flow of a single demonstration and trains a policy that predicts its actions only from the flow. On 12 bimanual RLBench2 tasks, one edited demonstration raises the average success rate from 21.1% to 73.1%, and its average is close to that of 25 unedited demonstrations. On a real bimanual robot, one edited demonstration outperforms 25 unedited demonstrations on all four tasks, with an average success rate of 71% against 35%. Project page: https://gistailab.github.io/demoflow/

**Key findings**

- **Finding**: 12 个 RLBench2 双臂任务上单条编辑演示把平均成功率从 21.1% 提到 73.1%，逼近 25 条专家演示的 73.3% 并高于 10 条的 54.8%；真机四个任务上一条编辑演示以 71% 平均成功率全面胜过 25 条未编辑演示的 35%。
- **Inference**: 刚体位姿编辑只能造出「换个摆放」，而对流做点级编辑才能改变「哪部分在动、动成什么样」——关节与颜色编辑相对位姿编辑分别多带来 39.3 与 29.3 个点，说明编辑的是运动语义而非外观。
- **Recommendation**: 做单样本模仿时优先选择能同时改写运动本身的中间表示（如 3D 流），再训练只从该表示预测动作的策略，这样一条演示就能覆盖此前必须重新采集的场景。

**Key figures**

*Framework - From one demonstration to unseen interactions. DemoFlow edits the 3D flow and the action of one demonstration into new demonstrations, such as a moved cabinet or another drawer. A policy tha*

![DemoFlow: From One Demonstration to Unseen Interactions via 3D Flow - framework](res/2611.40688_framework.png)

*Result - Edit skills change the 3D flow and the action of one demonstration to train the 3D flow generator and the action generator. (Left) Each edit yields a flow label, with edited points, flow, or*

![DemoFlow: From One Demonstration to Unseen Interactions via 3D Flow - result](res/2611.40688_result.png)

**Why this ranks #19**: DemoFlow 把 3D 流当作单样本模仿的载体：流记录了场景每个点在接下来若干步如何移动，一次点级编辑同时改写点、其流与机器人手部就能生成新演示（换位置、换抽屉、换绳形），策略只从流预测动作；12 个双臂 RLBench2 任务上单条编辑演示把平均成功率从 21.1% 提到 73.1%，接近 25 条未编辑演示的水平。

---

### 20. TwinScaler: Scaling Up Real-world Robot Demonstrations via Automated Digital Twin Reconstruction, Identification, and Simulation

**arXiv**: [2611.41005](https://arxiv.org/abs/2611.41005) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, digital-twin, physics-identification, synthetic-data, sim-to-real, University of Sydney | **Categories**: cs.RO | **Pages**: 11

**Authors**: Wenbo Wang; Fangyun Wei; Siyu Xu; Chenghan Lyu; Shengjie Wang; Jianyi Wang; Jinjing Zhao; Yunke Wang; Jiaolong Yang; Baining Guo; Chang Xu

**Affiliation**: University of Sydney; Microsoft Research Asia

**Abstract**

> Robot learning requires scalable robot data; however, real-world data collection is costly and simulation data suffer from sim-real gaps in visual appearance, spatial geometry, interaction outcomes, and physical properties. We propose TwinScaler, an automated framework that narrows these four gaps through digital twin reconstruction and identification from real-world robot demonstrations, enabling scalable synthetic data generation without additional scans. First, a VLM agent provides scene and task understanding with initial object physical priors. Then, iterative texture, scale, and pose optimization aligns the reconstructed assets with real observations, while replay-based physics identification further calibrates object physical parameters using real interaction outcomes and tracked object masks and poses. Supporting rigid, articulated, and deformable objects, our digital twins enable automated initial-state sampling, trajectory generation, and scene augmentation across in-distribution and out-of-distribution conditions. Experiments demonstrate correlated policy performance between our digital twins and the real world, with scaled synthetic data providing comparable learning benefits to additional real-world demonstrations. Specifically, scaling 10 real-world robot demonstrations to 300 synthetic trajectories per task yields absolute success-rate gains of 35.39% in simulation and 39.06% in the real world across in-distribution and out-of-distribution evaluation settings. Project page: https://dexhand.github.io/TwinScaler_Official/.

**Key findings**

- **Finding**: 每任务把 10 条真机演示扩成 300 条合成轨迹后，仿真平均绝对成功率提升 35.39%、真机提升 39.06%，且覆盖分布内与分布外两种评测设置；孪生体覆盖刚体、铰接体与可变形体三类对象，并支持自动初始状态采样与场景增广。
- **Inference**: 合成数据的价值取决于孪生体是否同时补齐外观、几何、交互结果与物理属性四类差距——论文用真实交互轨迹反推质量与摩擦、铰接关节摩擦阻尼、变形体刚度阻尼，才让合成轨迹的学习收益接近真机数据。
- **Recommendation**: 想扩大真机数据又负担不起额外扫描时，直接用真机演示本身做重建与物理辨识的输入源，并同时验证仿真与真机两条曲线的相关性，再大规模生成合成轨迹。

**Key figures**

*Framework - From (a) real-world robot demonstrations, TwinScaler automates (b) digital twin reconstruction, identification, and trajectory scaling. (c) Scaling 10 real demonstrations to 300 synthetic tr*

![TwinScaler: Scaling Up Real-world Robot Demonstrations via Automated Digital Twin Reconstruction, Identification, and Simulation - framework](res/2611.41005_framework.png)

*Result - Overview of our automated digital twin reconstruction and identification pipeline. VLM-based understanding guides asset recon- struction and provides object physical priors. Iterative optimi*

![TwinScaler: Scaling Up Real-world Robot Demonstrations via Automated Digital Twin Reconstruction, Identification, and Simulation - result](res/2611.41005_result.png)

**Why this ranks #20**: TwinScaler 用自动化的数字孪生重建与辨识替代额外扫描：VLM 智能体给出场景理解与物体物理先验，迭代优化纹理、尺度与位姿对齐真实观测，再用基于重放的物理辨识配合真实交互结果与物体掩码位姿标定参数；支持刚体、铰接与可变形物体，每任务把 10 条真机演示扩成 300 条合成轨迹后，仿真与真机绝对成功率分别提升 35.39% 与 39.06%。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- world_embodied axis final count: 20
- Wild-cards in this axis: 0
- Figure assets: 2026-12-01/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-01_world_embodied_entry.md`.
