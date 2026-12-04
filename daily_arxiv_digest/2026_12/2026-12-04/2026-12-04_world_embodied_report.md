# Mine Arxiv Daily Digest - 2026-12-04 (具身智能与世界模型 Axis, 20 papers)

**Generated**: 2026-12-04 23:00 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-11-30,2026-12-01,2026-12-02,2026-12-03 (announced 2026-12-04 01:00 UTC)

**Batch window**: 2026-11-29T19:00:00Z .. 2026-12-03T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: world_embodied (20 papers, base 15, cap 20)

**Directions**: world_model (12), embodied_ai (8)

**Selection**: 20 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 世界模型、学习型模拟器与具身智能，含移动操作、人形控制、触觉反射、VLA 策略与面向具身任务的强化学习

**Wild-card**: 0 篇 —— world_model 122 篇、embodied_ai 432 篇够格候选都远超本轴 20 个席位，本轴已撞到 axis 上限 20，且有 34 篇 rel≥9 因上限落选，没有启用任何补位名额。

本轴 20 篇撞到 axis 上限 20，结构是 world_model 12 篇（基准 7）、embodied_ai 8 篇（基准 8）。world_model 超基准 5 个名额，由本轴 axis_surplus = 5 承接。本轴主线是「把想象算省、把判断做准」：LeVJEPA 首次给出 JEPA 预训练的标度律，DyWAM 把每回合 FLOPs 减少 11.1 倍而成功率守住 98.85%。

---

## 世界模型与学习型模拟器 · `world_model` (12 papers)

12 篇的主线是「把想象算得更省、把判断做得更准」。效率：DyWAM 把推理冗余拆成三层并用学到的路由跳算，LIBERO 上每回合 FLOPs 减少 11.1 倍、中位延迟从 788.1 毫秒降到 159.6 毫秒而成功率仍 98.85%；LeanWAM 把训练 FLOPs 压到原来的三分之一，RoboTwin 2.0 成功率反从 91.8% 升到 93.3%；CodecMem 用运动补偿 tubelet 编解码在 60 秒上下文上以 18 倍更少的 FLOPs 排到 12 个基线之首。监督与表征：JudgeJEPA 让潜世界模型接受语义评判，EgoDex 联合准确率从 38.24% 提到 59.75%；MinSu-WAM 先审计出 73.80% 的时序三维变化来自外生背景，闭环路线完成率 61.0%；LeVJEPA 首次给出 JEPA 预训练标度律，编码器从 5.49M 到 1,011.1M 参数、约 17 万小时视频，测试损失与下游表现相关系数 0.87 到 0.99。

### 1. DyWAM: World Action Models with Imagination Dynamics for Efficient Robotic Manipulation

**arXiv**: [2612.01719](https://arxiv.org/abs/2612.01719) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-action-model, dynamic-computation, inference-acceleration, learned-router, manipulation, Hong Kong University of Science and | **Categories**: cs.CV, cs.RO | **Pages**: 47

**Authors**: Haotian Zheng; Evan Zhang; Haoyuan Chen; Yue Su; Weidong Tang; Bin Xu; Pengfei Zhou; Zhenglin Wan; Wei Wang; Wangbo Zhao

**Affiliation**: The Hong Kong University of Science and Technology; National University of Singapore; University of Chinese Academy of Sciences; MMLab@HKU; InfRec

**Abstract**

> World Action Models (WAMs) have demonstrated strong generalization in robotic manipulation by imagining how scenes will evolve and using these imagined futures to guide their actions. However, their limited inference efficiency has been a barrier to real-world applications. To address this limitation, we systematically analyze WAM inference at three levels, the denoising steps, the world and action branches, and the world tokens, and find that they contribute unevenly to accurate action generation. This reveals substantial imagination redundancy, computation that the action does not need, in the static inference paradigm used by standard WAMs. Existing accelerators each reduce the redundancy at only one of these levels, with a hand-crafted rule. However, redundancy spans all three levels and varies with the scene. We therefore propose the Dynamic World Action Model (DyWAM), which replaces static inference with dynamic computation at all three levels, decided hierarchically from the whole step down to single tokens. These decisions are learned by lightweight routers trained jointly with the model under a shared objective that balances action error and computation cost. Experiments across diverse WAMs and benchmarks demonstrate that DyWAM reduces per-episode FLOPs by 3.2x to 11.1x and is cheaper than all five compared accelerators at comparable success. Notably, with OpenWAM on LIBERO, DyWAM uses 11.1x fewer FLOPs per episode and has 4.9x lower latency per action chunk than its base model, while maintaining a competitive success rate of 98.85%.

**Key findings**

- **Finding**: 在 LIBERO 上以 OpenWAM 为基线，DyWAM 每回合 FLOPs 减少 11.1 倍、每个动作块的中位延迟从 788.1 ms 降到 159.6 ms（4.9 倍），成功率保持 98.85%；官方缓存要多花 4.4 倍 FLOPs 才达到 99.25%，最低成本的 TeaCache 也要 3.4 倍 FLOPs。
- **Inference**: 三层冗余同时存在且随场景变化，把世界分支挪到只在第一步计算就能少 8.5 倍 FLOPs 而不增动作误差、还有 25% 的世界 token 可跳，说明跳步规则没法用固定手写策略，必须让模型自己学。
- **Recommendation**: 复现时先在单个 WAM 上分别量三层可跳比例，再决定路由器粒度；论文自己的对比里，学到的路由拿到 97.45% 成功率，而固定位置只有 95.20%、随机选择 90.65%、整层跳过 80.15%。

**Key figures**

*Framework - Imagination redundancy of OpenWAM [5] on LIBERO (a–c), its dependence on the task (d), and DyWAM across WAMs (e). (a) Cosine similarity of the flows predicted at adjacent denoising steps, in*

![DyWAM: World Action Models with Imagination Dynamics for Efficient Robotic Manipulation - framework](res/2612.01719_framework.png)

*Result - Overview of DyWAM. (a) At each denoising step, the step router RStep and the branch router RBranch decide whether DyWAM skips the whole step (SDS, Section 3.2), skips only the world branch (*

![DyWAM: World Action Models with Imagination Dynamics for Efficient Robotic Manipulation - result](res/2612.01719_result.png)

**Why this ranks #1**: 它把世界动作模型的推理冗余拆成去噪步、世界与动作分支、世界 token 三层来量化，再用学出来的路由逐层决定跳过哪些计算，在 LIBERO 上把每回合 FLOPs 压到基线的十一分之一、成功率仍有 98.85%，是这条 direction 里把「想象冗余」讲得最细的一篇。

---

### 2. LeanWAM: Lean Imagination for Efficient World Action Model Training

**arXiv**: [2612.02077](https://arxiv.org/abs/2612.02077) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-action-model, sparse-depth-routing, training-efficiency, video-backbone, asymmetric-computation, National University of Singapore | **Categories**: cs.CV, cs.RO | **Pages**: 13

**Authors**: Ruonan Yu; Junyi Hu; Zigeng Chen; Zhenxiong Tan; Heshuai Li; Weihao Yu; Songhua Liu; Xinchao Wang

**Affiliation**: National University of Singapore; Peking University; School of Artificial Intelligence, Shanghai Jiao Tong University

**Abstract**

> World action models (WAMs) typically leverage pretrained video generation backbones to couple robot action prediction with future visual dynamics modeling, enabling policies to anticipate how the environment may evolve. Although WAMs differ in how predicted futures are used at inference, future visual prediction remains a common training objective that encourages the model to learn how the scene may evolve from the current observation. We argue that, since scene evolution is inferred from the current observation and the observation stream is already updated throughout the video backbone to support action prediction, future tokens can leverage its progressively refined representations through attention to predict future frames without being updated at every layer. However, existing WAMs largely inherit full-depth future-token processing from pretrained video generators, incurring substantial training cost. Building on this insight, we introduce LeanWAM, an efficient imagination framework that employs boundary-anchored sparse depth routing to enable asymmetric computation within a shared backbone. LeanWAM preserves the original video prediction objective and supervision while substantially reducing training cost. Experiments across three action-future coupling schemes, including joint prediction, inverse-dynamics modeling, and representation-only designs, on LIBERO, RoboTwin 2.0, and real-world robotic manipulation tasks show that LeanWAM can reduce the computational cost of training by up to 2.04$\times$ while improving task success.

**Key findings**

- **Finding**: 用稀疏深度路由（K=5）后，Fast-WAM 与 Joint-WAM 的训练 FLOPs 减少 2.01–2.04 倍、训练步耗时提速 1.83–1.90 倍、峰值显存降到 1.68–1.73 倍，IDM-WAM 对应为 1.36–1.37 倍、1.29–1.33 倍和 1.26–1.27 倍。
- **Inference**: 观测 token 在每一层都被更新，未来 token 完全可以用注意力读取这些逐步精化的表征，因此省掉的是重复计算而不是有效信息。
- **Recommendation**: 迁移到自己的世界动作模型前先做注意力可视化，确认未来 token 确实主要在读观测 token，再按 K 值扫一遍 FLOPs 与成功率的拐点，别直接照抄 K=5。

**Key figures**

*Framework - Overview of LeanWAM. (a) In a full-depth WAM, observation tokens ho, action tokens ha and future tokens hf all pass through every one of the L backbone layers, and the future tokens read the*

![LeanWAM: Lean Imagination for Efficient World Action Model Training - framework](res/2612.02077_framework.png)

*Result - Analysis of future-token processing on LIBERO. (a) Attention between video tokens in full-depth models, averaged over heads, layers, clips, and noise levels. Rows represent attending tokens*

![LeanWAM: Lean Imagination for Efficient World Action Model Training - result](res/2612.02077_result.png)

**Why this ranks #2**: 它论证未来 token 不必逐层更新，靠边界锚定的稀疏深度路由就能在共享骨干里做非对称计算，把训练 FLOPs 最多降到原来的三分之一，同时在 RoboTwin 2.0 上把 Fast-WAM 的平均成功率从 91.8% 抬到 93.3%。

---

### 3. Wander-VAG: Unified Video-Action-Geometry World Modeling for Causal Panoramic Exploration

**arXiv**: [2612.03099](https://arxiv.org/abs/2612.03099) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, panoramic-generation, video-action-geometry, mixture-of-transformers, flow-matching, erp-projection, Hong Kong University of Science and | **Categories**: cs.CV | **Pages**: 30

**Authors**: Dongli Wu; Yinrui Ren; Jing OU; Hongye Hou; Tongyan Hua; Xiaobao Wei; Zhuoxiao Li; Wufan Zhao

**Affiliation**: The Hong Kong University of Science and Technology (Guangzhou); Peking University

**Abstract**

> Panoramic exploration predicts future 360-degree observations as the camera moves through a scene. It requires appearance, motion, and structure to remain coherent over the equirectangular projection (ERP) sphere. Existing panoramic generators treat camera trajectories as external controls, predicting the visual consequence of prescribed motion without generating motion as part of the evolving history. Although World Action Models jointly generate observations and actions, their perspective-oriented action representations do not explicitly establish spatial correspondence with the periodic spherical topology of ERP observations, while geometry commonly remains an auxiliary output rather than a persistent state. We therefore formulate each generated segment as a joint video-action-geometry transition state whose components share the ERP sphere as a common spatial manifold and are propagated across predictions. To realize this formulation, we propose Wander-VAG, a triple-flow Mixture-of-Transformers with separate state representations, Transformer experts, and flow heads coupled by Causal Mixture Attention. An ERP-aligned action representation and ERP-aware RoPE establish a shared spherical reference for cross-state interaction, while a depth-centric geometry state carries scene structure across transitions. Masked-action training further enables motion recovery when an external action is unavailable, supporting both controlled and action-free rollout. Experiments show that Wander-VAG reduces generation FVD by 16.6%, action-recovery error by 33.3%, and GT-guided rollout FVD by 26.6% over the strongest competing methods.

**Key findings**

- **Finding**: 64 帧全景过渡上 Wander-VAG 的 FVD 为 24.13、FID 为 44.66，而次优的 PanoWorld 分别是 28.92 与 57.45；过渡保真度表里 PSNR'25 为 23.55（Matrix-3D 18.61）、循环一致性 2.31 对 1.09。
- **Inference**: 几何状态只要随转移一起传播，动作轨迹就不再只是贴着图像走，长程漂移才会被压住，这也是全景场景比透视场景更吃结构的原因。
- **Recommendation**: 评估全景生成时不要只报 FVD，一定同时报循环一致性和后半段 PSNR'55，否则分不清「画面更干净」和「世界更连贯」这两种不同改进。

**Key figures**

*Framework - Overview of Wander-VAG. Starting from an ERP panorama, the model jointly generates video, action, and geometry states and carries them forward for continued exploration. The action state plac*

![Wander-VAG: Unified Video-Action-Geometry World Modeling for Causal Panoramic Exploration - framework](res/2612.03099_framework.png)

*Result - Overview of Wander-VAG. (A) The Triple-Flow MoT generates four temporally ordered VAG transition states. CMA couples the three experts under causal visibility, while the action heatmap and ER*

![Wander-VAG: Unified Video-Action-Geometry World Modeling for Causal Panoramic Exploration - result](res/2612.03099_result.png)

**Why this ranks #3**: 它把全景探索改写成视频、动作、几何三流联合生成的转移状态，64 帧 ERP 生成上 FVD 24.13 优于最强基线 PanoWorld 的 28.92、FID 44.66 优于 57.45，轨迹对齐后的循环一致性也从 1.09 提到 2.31。

---

### 4. Mid-JEPA: Learning Representations and Control through Multiscale Goal Decomposition

**arXiv**: [2612.03235](https://arxiv.org/abs/2612.03235) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, jepa, goal-decomposition, visual-representation, offline-trajectories, latent-planning, Peking University | **Categories**: cs.LG, cs.RO | **Pages**: 16

**Authors**: Jiazhe Hu; Donghai Hong; Jingqi Wang; Chenlong Song; Yaodong Yang; Juntao Dai; Jiaming Ji; Boyuan Chen

**Affiliation**: Peking University; Physis AI

**Abstract**

> Visual goal-conditioned control is a fundamental problem in embodied intelligence, bridging visual perception and goal-directed control. Prior work has used planning and goal decomposition to improve control, and dynamics modeling to learn visual representations; we explore whether goal decomposition and dynamics modeling can jointly shape representations for control. We introduce the Midpoint Joint-Embedding Predictive Architecture (Mid-JEPA), a method that jointly learns visual representations and control from offline trajectories through multiscale goal decomposition in latent space. The model recursively decomposes a start-to-goal trajectory by predicting latent representations at temporal midpoints as subgoals, with action prediction across temporal scales providing supervision. We evaluate Mid-JEPA across a range of navigation and robotic manipulation tasks. The learned representations improve average control success rates by 13.1 percentage points, while using learned goal decomposition for coarse-to-fine planning and control at deployment yields an average improvement of 11.7 percentage points. These results highlight the potential of combining representation learning with goal decomposition to learn both control representations and planning capabilities.

**Key findings**

- **Finding**: 用同一个视觉目标条件读出头评测时，Mid-JEPA 在 PointMaze、Ant、Cube、LIBERO-Goal 上的成功率为 80.93、94.00、99.73、39.80，对应 Direct 基线的 59.73、76.53、93.60、32.13，平均提升 13.1 个百分点。
- **Inference**: 子目标预测既是表征学习的监督也是部署时的规划结构，所以 13.1 个点的表征收益和 11.7 个点的规划收益来自同一套机制而不是两套工程。
- **Recommendation**: 复现时把「表征好」和「会用」分开量：先冻结编码器只换读出头比成功率，再单独测用学到的子目标做粗到细规划的提升，两个数字不要混着报。

**Key figures**

*Framework - Complete-tree training of control representations. (a) A shared encoder maps real observations to embeddings. A shared midpoint predictor recursively fills each interval; predicted endpoints*

![Mid-JEPA: Learning Representations and Control through Multiscale Goal Decomposition - framework](res/2612.03235_framework.png)

*Result - Recursive latent subgoal prediction and closed-loop execution. (a) A shared midpoint predictor recursively refines the interval between encoded observation and goal endpoints into ordered la*

![Mid-JEPA: Learning Representations and Control through Multiscale Goal Decomposition - result](res/2612.03235_result.png)

**Why this ranks #4**: 它把目标分解直接塞进 JEPA 编码器训练，用冻结表征加统一读出头把四个视觉目标条件环境的平均控制成功率抬高 13.1 个百分点，再把学到的潜空间子目标用于部署时粗到细规划还能再提 11.7 个百分点。

---

### 5. MemE-WAM: Memory-Efficient World Action Models with Multiscale Context and Latent Transition Supervision

**arXiv**: [2612.03426](https://arxiv.org/abs/2612.03426) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-action-model, memory-efficiency, latent-transition, long-horizon, manipulation, Tsinghua University | **Categories**: cs.RO | **Pages**: 12

**Authors**: Mingxin Wang; Enyi Wang; Yikun Wang; Haoning Wu; Chuxi Xu; Bowen Jing; Bin Qian; Yingdong Hu; Yan Wang; Houde Liu

**Affiliation**: Tsinghua University; Spirit AI; University of Science and Technology of China; Shanghai Jiao Tong University; University of Manchester

**Abstract**

> World action models (WAMs) have demonstrated promising capabilities in robotic manipulation, yet their limited access to historical observations hinders performance on memory-dependent tasks. Retaining extensive history incurs substantial computational costs, while aggressive compression risks discarding crucial temporal dynamics and fine-grained spatial details. To address these challenges, we propose MemE-WAM, a memory-efficient world action model that combines multiscale visual context with latent transition (LT) supervision. Our multiscale representation preserves recent observations at higher spatiotemporal resolutions while progressively compressing distant history, enabling efficient long-term context modeling. Crucially, rather than jointly generating latent actions for policy inference, we employ a training-only latent-action expert to predict past and future transitions, shaping compressed historical representations to retain task-relevant spatiotemporal information without additional inference-time computation. Extensive experiments demonstrate strong performance on RMBench (87.0%), RoboMME (69.5%), and real-world manipulation tasks. For action-chunk inference, MemE-WAM achieves a 2.8$\times$ speedup over LingBot-VA by default and a 4.0$\times$ speedup when both models use the same optimizations. These results highlight the effectiveness of LT-supervised multiscale memory for efficient long-horizon robotic manipulation.

**Key findings**

- **Finding**: MemE-WAM 在 RMBench 取得 87.0% 的平均成功率（九个任务中五个 100%），RoboMME 上 69.5%（对照 π0.5 17.93%、TacitVLA 48.10%、LTM-π 58.54%），真机三个任务平均 76.7%；动作块推理延迟 244 ms 对 LingBot-VA 的 687 ms。
- **Inference**: 用潜转移监督去压历史比直接丢帧更能保住任务相关细节，因为压缩后的记忆被要求能同时还原过去与未来的状态转移。
- **Recommendation**: 评估长程记忆一定要把「长期上下文开/关」和「潜转移监督开/关」的消融一起看：论文报告长期上下文在无潜转移监督时把成功率从 28.75% 提到 59.25%，而潜转移监督在有长期上下文时多带来 10.25 个点。

**Key figures**

*Framework - Inference efficiency on RMBench. We compare MemE-WAM with baselines in terms of action-chunk inference latency and task success rate. With inference acceleration, MemE- WAM achieves both hig*

![MemE-WAM: Memory-Efficient World Action Models with Multiscale Context and Latent Transition Supervision - framework](res/2612.03426_framework.png)

*Result - Overview of MemE-WAM. (a) During training, latent transition (LT) supervision shapes multiscale historical representations through gradients from past and future LT prediction, without intro*

![MemE-WAM: Memory-Efficient World Action Models with Multiscale Context and Latent Transition Supervision - result](res/2612.03426_result.png)

**Why this ranks #5**: 它用多尺度上下文加只在训练期生效的潜转移监督来压缩历史，RMBench 上平均成功率 87.0%、九个任务里五个拿到 100%，动作块推理延迟 244 ms 对 LingBot-VA 的 687 ms，是这条 direction 里少见的「更省还更强」。

---

### 6. JudgeJEPA: Outcome-Aware Latent World Modeling via Group-Relative Feedback

**arXiv**: [2612.04116](https://arxiv.org/abs/2612.04116) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, jepa, outcome-supervision, flow-matching, group-relative-preference, visual-planning, Tsinghua University | **Categories**: cs.CV | **Pages**: 20

**Authors**: Qingchen Xie; Shengwen Zheng; Fan Yang; Yufei Guo

**Affiliation**: Tsinghua University; National University of Defense Technology; Intelligent Science & Technology Academy of CASIC

**Abstract**

> Learning predictive world models in latent space has emerged as a prominent paradigm for physical reasoning and control. However, conventional future representation matching relies on largely uniform supervision: pointwise regression treats patches, timesteps, and feature dimensions indiscriminately, diluting learning signals across task-irrelevant variations while underemphasizing the physical interactions and task-relevant dynamics that determine embodied outcomes. We term this limitation the uniform supervision problem. To address it, we introduce JudgeJEPA, a framework that enables latent world models to learn from semantic judgments of their own predictions. A conditional flow-matching decoder generates diverse trajectory hypotheses from JEPA-predicted representations, which are rendered into interpretable visual outcomes for a multimodal large language model to assess their physical plausibility and task relevance. To transform these evaluative, potentially miscalibrated judgments into effective supervision while exploiting the informative contrasts offered by unsuccessful hypotheses, we further propose JudgeGRFO, which integrates semantic judgments and geometric feedback into group-relative preferences. These preferences guide reward-weighted flow matching toward higher-quality trajectories, propagating outcome-level feedback back into latent predictive learning. Extensive experiments on EgoDex, Physion, Maze, and MazeR demonstrate state-of-the-art or competitive performance in egocentric trajectory forecasting, physical reasoning, and visual planning, establishing outcome-aware predictive learning as a promising paradigm for advancing latent world models beyond conventional representation matching.

**Key findings**

- **Finding**: 在 EgoDex 上 JudgeJEPA 把 ADE 从 0.0719 m 降到 0.0553 m、联合准确率从 38.24% 升到 59.75%；Physion 准确率 79.67%、ROC-AUC 0.866；Maze 与 MazeR 成功率 100% 与 96%，相对 V-JEPA 2 + FM 基线各提升 16 与 12 个百分点。
- **Inference**: 逐 patch 的特征回归会把任务无关的变化一并当成误差，稀释学习信号；只有评判整条轨迹的后果，才能把物理交互重新纳入监督。
- **Recommendation**: 复现时务必把语义反馈与几何反馈分开消融：论文报告 MazeR 上只用语义反馈是 90%、只用几何是 88%，两者合并才是 96%，单做一路会高估它的作用。

**Key figures**

*Framework - From latent agreement to outcome-aware predictive learning. (a) Conventional latent matching supervises predicted future representations through an aggregated feature-space loss, without exp*

![JudgeJEPA: Outcome-Aware Latent World Modeling via Group-Relative Feedback - framework](res/2612.04116_framework.png)

*Result - Overview of JudgeJEPA. JEPA-predicted visual features condition diverse trajectory hypotheses. Observable consequences are evaluated through complementary multimodal and geometric judgments;*

![JudgeJEPA: Outcome-Aware Latent World Modeling via Group-Relative Feedback - result](res/2612.04116_result.png)

**Why this ranks #6**: 它让潜世界模型接受对自己预测结果的语义评判，用多模态大模型加几何反馈做组相对偏好，把 EgoDex 联合准确率从 38.24% 提到 59.75%、Maze 与 MazeR 成功率提到 100% 与 96%，是「结果感知」这条支线里最完整的一篇。

---

### 7. Fast and Adaptive Visual Memory for Video and World Models

**arXiv**: [2612.04174](https://arxiv.org/abs/2612.04174) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, codec-memory, video-memory, long-context, motion-compensation, world-action-model, NVIDIA | **Categories**: cs.AI, cs.CV | **Pages**: 25

**Authors**: Liyuan Zhu; Chao Liu; Julius Berner; Tao Sun; Ying Shen; Shengyu Huang; Tianye Li; Amrita Mazumdar; Rafał Karp; Enting Liu; Haithem Turki; Gordon Wetzstein

**Affiliation**: NVIDIA; Stanford University; UIUC

**Abstract**

> We present CodecMem, a fast (100+ fps) and adaptive codec for long-context video and world models. We introduce the first motion-compensated tubelet codec designed for generative video models: to encode an observation, it warps its own reconstruction of the previous frame with estimated flow and stores additional multi-scale tubelets only where this warping fails. We condition video models on this codec memory, which spans the whole history, in place of dense attention over every token of every past frame. On our benchmark that jointly tests retrieval, tracking, and spatial memory with up to 60 s of context, CodecMem ranks first among 12 compressed-memory baselines with 18$\times$ fewer inference FLOPs than dense attention, surpassing it on tracking beyond the training length. It also learns the best long-context policy among world action models (WAMs) on RoboMME, enables in-context learning over multiple trials, and preserves subject consistency better than dense attention in long video generation at lower cost.

**Key findings**

- **Finding**: CodecMem 的编解码速度是 1024×576 下 118 fps、640×544 下 126 fps，在含检索、追踪与空间记忆的基准上以 18 倍更少的推理 FLOPs 排到 12 个压缩记忆基线之首；RoboMME 成功率 71.3%，对照方法分别为 48.6、40.4、28.8。
- **Inference**: 记忆不必保留每一帧的每个 token，用光流把上一帧的重建搬过来、只在搬不动的地方补存多尺度 tubelet，就能拿到既完整又压缩的视觉记忆。
- **Recommendation**: 做长上下文记忆评测时把「追踪超过训练长度」单独列出来，论文强调正是在这一项上压缩记忆反超了稠密注意力，而整体平均分会把这个差异摊平。

**Key figures**

*Framework - CodecMem stores the memory of a video or world action model as an adaptive set of motion-compensated tubelets. Left: the tubelet codec adaptively turns past context into codec tokens, and an*

![Fast and Adaptive Visual Memory for Video and World Models - framework](res/2612.04174_framework.png)

*Result - CodecMem overview The codec keeps the full sink frame, predicts each later window by warping its previous reconstruction, and selects tubelets (green boxes) where the prediction error E∅(ora*

![Fast and Adaptive Visual Memory for Video and World Models - result](res/2612.04174_result.png)

**Why this ranks #7**: 它用运动补偿的 tubelet 编解码替代对历史 token 的稠密注意力，在最长 60 秒上下文的基准上以 18 倍更少的推理 FLOPs 在 12 个压缩记忆基线中排第一，RoboMME 机器人操作成功率 71.3% 也高于全部对照。

---

### 8. Synchro: Learning a Unified Video World Model with View-Time Autoregression

**arXiv**: [2612.04228](https://arxiv.org/abs/2612.04228) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, video-world-model, multi-view, view-time-autoregression, distillation, real-time, UNC Chapel Hill | **Categories**: cs.AI, cs.CV | **Pages**: 32

**Authors**: Zun Wang; Yicong Hong; Chongjian Ge; Jialu Li; Sihui Ji; Yidong Huang; Hao Tan; Yang Zhou; Mohit Bansal

**Affiliation**: UNC Chapel Hill; Adobe Research; Roblox

**Abstract**

> Single-player, multi-player, and source-video-based world exploration share a common challenge in modeling and managing observation context across views and time. We introduce Synchro, a video world model that unifies these settings through view-time autoregression. Synchro generates one video chunk of any view at a time, conditioned on a shared memory of all given and generated observations. This formulation facilitates joint learning of single- and multi-view generation, using shared context to maintain long-term consistency and cross-view synchronization. To support open-domain learning, we construct SyncOpenVid by re-rendering real-world videos into synchronized multi-view groups. We further introduce sparse view-time attention for efficient memory retrieval and marginal distribution matching distillation, which enables learning a many-view student from a two-view teacher. Together, these allow Synchro to generate up to four views in real time from open-domain images or videos over long rollouts, with only a 1.3B backbone. The same model also supports applications such as sparse-view and panorama-based exploration, joint first- and third-person generation, and out-of-sight dynamics. Synchro matches or outperforms recent models in memory consistency, cross-view synchronization, and camera control. Strong length extrapolation also emerges, as Synchro sustains consistent 60-second single-view rollouts despite training on clips of up to 20 seconds.

**Key findings**

- **Finding**: Synchro 用 1.3B 骨干，两张 B200 上 20 秒四人 rollout 的稳态吞吐为 63 FPS（每人 15.8 FPS）、单玩家 84 FPS；训练片段最长 20 秒却能维持 60 秒一致的单视角 rollout，训练集保留约 1 万组、平均 3.7 个视角。
- **Inference**: 只要生成过一个视角，它就为其它视角提供了具体参照，跨视角同步与长期一致性都能靠「与已有观测一致」来追，不必在未知视角之间联合求解。
- **Recommendation**: 需要实时多视角一致性时，先看它是用两视角教师蒸馏出多视角学生、以及稀疏视图-时间注意力的实际开销，再决定是否值得换成这个统一接口。

**Key figures**

*Framework - Synchro lets multiple players explore one shared world in sync and in real time, from a single image or a source video. The same model supports 60-second rollouts, panorama and sparse-view in*

![Synchro: Learning a Unified Video World Model with View-Time Autoregression - framework](res/2612.04228_framework.png)

*Result - View-time autoregression. Each cell is one chunk of one view. (a) Lockstep autoregression generates all views per shared step, conditioned on chunks at earlier times. (b) View-time autoregres*

![Synchro: Learning a Unified Video World Model with View-Time Autoregression - result](res/2612.04228_result.png)

**Why this ranks #8**: 它用视图-时间自回归把单人、多人与源视频探索统一进一个 1.3B 模型，四人 20 秒 rollout 在两张 B200 上跑出 63 FPS 总吞吐，而且只在 20 秒以内的片段上训练却能撑住 60 秒单视角一致 rollout。

---

### 9. Nostos: Towards Place Permanence in Interactive World Generation

**arXiv**: [2612.04759](https://arxiv.org/abs/2612.04759) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, place-permanence, streaming-video, projective-memory, view-alignment, diffusion-transformer, School of Computer Science and Digital | **Categories**: cs.AI, cs.CV, cs.GR, cs.RO | **Pages**: 29

**Authors**: Guoxi Huang

**Affiliation**: School of Computer Science and Digital Technologies, Aston University

**Abstract**

> When a user explores an interactive video world and returns to an earlier viewpoint, the surrounding scene should still be there even as characters and vehicles move on. Current streaming world models lack this place permanence: even with a full lifelong key-value (KV) cache, past tokens remain in their original camera views, so the scene drifts upon return. We present Nostos, a view-aligned projective memory for streaming video diffusion transformers (DiTs) that adds only 0.115% trainable parameters without modifying the backbone or its KV cache. At each segment, Nostos retrieves recent and long-lag past views by 3D frustum overlap, warps them into the live camera in pixel space, and re-encodes them with causal reliability cues. Simply injecting warped views would drag moving subjects back to past poses. Instead, a reader trained on causal past prefixes uses a static-surface prior and Null-slotted cross-attention to reuse static structure and keep foreground actors coherent and moving. Conditioning only the high-noise denoising steps anchors coarse 3D layout, while unconditioned low-noise steps avoid blurring fine texture under monocular warp errors. Nostos raises revisit background PSNR over native Hy-Nomas from 10.78 to 16.46 dB on third-person game loops and 8.55 to 14.46 dB in CARLA, and lifts held-out first-person endpoint PSNR from 9.72 to 13.67 dB. Across these benchmarks, it also outperforms Matrix-Game 3.5, Memorizon, and SANA-WM in revisit fidelity, even when they receive the initial frame on text-only prompts, and generalizes to single-image-initialized worlds.

**Key findings**

- **Finding**: Nostos 在第三人称游戏循环上把重访背景 PSNR 从 Hy-Nomas 的 10.78 dB 提到 16.46 dB、LPIPS 从 0.607 降到 0.374；CARLA Town07 从 8.55 到 14.46 dB，留出第一人称端点 PSNR 从 9.72 到 13.67 dB，而可训练参数只增加 0.115%。
- **Inference**: 静态背景约占视频 token 的 92%、移动前景只占 3–5%，均匀的流匹配 MSE 几乎不给动态区域梯度，所以必须靠视锥对齐的检索加静态表面先验把两者分开。
- **Recommendation**: 复现时注意它只在高噪声步做条件注入、低噪声步放开，否则单目 warp 误差会把细节纹理抹糊，这一步比调参更关键。

**Key figures**

*Result - Streaming memory paradigms alongside complete native KV. Native KV attends sequentially to past segments in their generation-time viewpoints and drifts upon return. Frame / KV Retrieval appen*

![Nostos: Towards Place Permanence in Interactive World Generation - result](res/2612.04759_result.png)

**Why this ranks #9**: 它只增加 0.115% 的可训练参数、不动骨干与 KV 缓存，就用 3D 视锥重叠检索并把过去视角 warp 回当前相机，把第三人称游戏循环的重访背景 PSNR 从 10.78 提到 16.46 dB，是「地点恒存」问题目前最省的做法。

---

### 10. HiDi: Long-Horizon World Model Pretraining in High-Dimensional Semantic Space

**arXiv**: [2612.04834](https://arxiv.org/abs/2612.04834) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, driving-world-model, semantic-features, flow-matching, self-rollout, dinov2, ETH Zurich | **Categories**: cs.CV | **Pages**: 25

**Authors**: Mirlan Karimov; Boyang Zheng; Julian Wiederer; Marc Pollefeys

**Affiliation**: ETH Zurich; New York University; Mercedes-Benz AG; Microsoft

**Abstract**

> Driving world models typically operate in highly compressed latent spaces learned with a reconstruction objective, trading away semantic structure for compactness. The high-dimensional features of frozen foundation encoders carry strong semantics, and representation autoencoders have shown that they can be generated directly for images. However, they are widely believed to be unsuited to long-horizon autoregressive generation, as rollouts degrade rapidly. In this work, we challenge this belief. We introduce HiDi, the first world model to generate long-horizon driving video autoregressively in the uncompressed 768-dimensional feature space of a frozen DINOv2-B encoder, with a single flow matching transformer and no feature compression. High dimensionality does not preclude long-horizon generation: short-chunk rollouts deteriorate in both 768- and 16-dimensional spaces. Predicting chunks of frames jointly lowers FVD at 16 s about eightfold over single-frame targets, and self-rollout fine-tuning reduces the remaining exposure bias. On four driving evaluation sets, HiDi is on par with the strongest prior model, Orbis 2, and surpasses it after self-rollout fine-tuning with a single predictor, 2.4x fewer parameters, about 40% less training data, and 2.1x faster generation. Its internal features retain the semantics of the encoder, reaching 61.6 mIoU on Cityscapes and 3.67 RMSE on KITTI depth, outperforming Orbis 2. Code and model weights will be released.

**Key findings**

- **Finding**: 成块预测把 16 秒 FVD 从单帧目标的 985–1411 压到 C=5 的 304–402、C=10 的 180–240、C=20 的 101–164，约 8–9 倍下降；自 rollout 微调后 HiDi 用 2.4 倍更少参数、约 40% 更少训练数据、2.1 倍更快生成超过 Orbis 2，内部特征线性探针在 Cityscapes 达 61.6 mIoU、KITTI 深度 3.67 RMSE。
- **Inference**: 长程自回归退化并非高维特征空间的固有缺陷，论文在 16 维潜空间里也复现了同样的失败，说明问题出在单帧预测目标而不是维度本身。
- **Recommendation**: 在高维语义空间做长程生成时先扫成块长度：论文显示 C 超过 20 后收益饱和、甚至在两个数据集上变差，而每步成本还在继续上升。

**Key figures**

*Framework - Left: Given five ground-truth context frames, HiDi predicts the future directly in uncompressed DINOv2-B feature space (middle; PCA only for visualization). From the same predicted features,*

![HiDi: Long-Horizon World Model Pretraining in High-Dimensional Semantic Space - framework](res/2612.04834_framework.png)

*Result - Overview of HiDi. (a) A frozen DINOv2-B encoder maps K context frames to uncompressed h×w×768 tokens (averaged intermediate layers; 14 × 24 at 196 × 336, 20 × 37 at 280 × 518). A Latent DiT j*

![HiDi: Long-Horizon World Model Pretraining in High-Dimensional Semantic Space - result](res/2612.04834_result.png)

**Why this ranks #10**: 它第一次在冻结 DINOv2-B 的 768 维未压缩特征空间里自回归生成长程驾驶视频，成块预测把 16 秒 FVD 压到单帧目标的八分之一，自 rollout 微调后还以 2.4 倍更少参数、约 40% 更少训练数据、2.1 倍更快生成超过 Orbis 2。

---

### 11. Why Reconstruction Hurts Driving: Minimal Sufficient World-Action Models via Action-Sensitive Bisimulation Flow Matching

**arXiv**: [2612.05187](https://arxiv.org/abs/2612.05187) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-action-model, autonomous-driving, bisimulation, information-bottleneck, closed-loop, School of Transportation Science and | **Categories**: cs.CV, cs.LG, cs.RO | **Pages**: 12

**Authors**: Jianxun Cui; Ping Wu; Tianhao Yang; Xiaoji Zhou; Shen Zhang; Jiabao Zhang

**Affiliation**: School of Transportation Science and Engineering, Harbin Institute of Technology; Chongqing Research Institute of HIT; Chongqing Changan Automobile Co., Ltd.; Faculty of Computing, Harbin Institute of Technology; China Automotive Engineering Research Institute Co., Ltd.

**Abstract**

> World-Action Models (WAMs) unify predictive world modeling with closed-loop policy generation for autonomous driving, yet prevailing pixel-level and unconstrained latent reconstruction objectives suffer from a severe objective mismatch in complex urban scenes. We propose MinSu-WAM, a decoder-free Minimal Sufficient World-Action Model replacing generative observation reconstruction with Action-Sensitive Bisimulation Metric (ASBM) contraction, deterministic information bottleneck regularization, decoupled residual rectified-flow latent dynamics, and zero-initialized residual world guidance. Modeling driving as an Exogenous-Endogenous Block MDP, we prove that observation reconstruction induces exogenous mutual information that strictly inflates Conditional Flow Matching (CFM) action velocity variance (Theorem 1), whereas an ASBM-contracted latent flow WAM admits a closed-loop suboptimality bound independent of exogenous dimension and entropy (Theorem 2). Auditing 850 real-world Occ3D-nuScenes scenes shows that 73.8% of temporal 3D dynamics stem from exogenous background; across real-world probing and 1,800 closed-loop MetaDrive evaluations, MinSu-WAM cuts CFM velocity variance by 2.82x and achieves the highest route completion (61.0%) and success rate (29.0%) at 248 Hz. By substituting generative observation fidelity with provably exogenous-invariant, control-sufficient latent geometry, this work establishes a principled foundation for safe, lightweight, and shift-resilient driving world models.

**Key findings**

- **Finding**: 审计 850 个 Occ3D-nuScenes 场景（5,100 帧、4,250 对时序）显示 73.80% 的时序三维体素变化能量与 63.4% 的非空闲语义熵来自外生背景，动态交通参与者只占相机可见体素的 5.53%；MinSu-WAM 把 CFM 动作速度方差压掉 2.82 倍，路线完成率 61.0%、成功率 29.0%，每步 4.03 ms（248 Hz）、1.63M 参数。
- **Inference**: 重建目标会把外生互信息灌进潜空间，严格抬高条件流匹配的动作速度方差，而闭环任务其实只需要与控制相关的充分信息。
- **Recommendation**: 复现时把重建权重扫一遍，论文报告 λrec=0 时路线完成率 42.4%，一旦加大到 2.0–30.0 就掉到 31.1%–33.0%，这是「重建有害」最直接的证据。

**Key figures**

*Framework - Architecture of MinSu-WAM. (1) High-entropy 2-frame BEV imagery oimg*

![Why Reconstruction Hurts Driving: Minimal Sufficient World-Action Models via Action-Sensitive Bisimulation Flow Matching - framework](res/2612.05187_framework.png)

*Result - Empirical diagnosis of the reconstruction–planning mismatch. (a) Full audit of 850 real-world Occ3D-nuScenes scenes shows 73.8% of temporal 3D change energy originates from exogenous backgro*

![Why Reconstruction Hurts Driving: Minimal Sufficient World-Action Models via Action-Sensitive Bisimulation Flow Matching - result](res/2612.05187_result.png)

**Why this ranks #11**: 它先审计 850 个真实 Occ3D-nuScenes 场景，发现 73.8% 的时序三维变化来自外生背景，再据此把生成式重建换成动作敏感双模拟度量收缩，在 1800 次 MetaDrive 闭环评测里拿到最高路线完成率 61.0% 与成功率 29.0%。

---

### 12. Scaling Laws for End-to-End LeVJEPA Pretraining: Compute- and Data-Efficient Representation Learning

**arXiv**: [2612.06223](https://arxiv.org/abs/2612.06223) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, jepa, scaling-law, pretraining, video-representation, compute-optimal, Yale University | **Categories**: cs.AI, cs.CV, cs.LG, stat.ML | **Pages**: 50

**Authors**: Andy Zeyi Liu; Haoran Sun; Yagiz Devre; Lukas Kuhn; Michael Li; Lucas Maes; Lucas Baker; Randall Balestriero; John Sous

**Affiliation**: Yale University; German Cancer Research Center & German Cancer Consortium; Mila & Université de Montréal; Jump Trading; Brown University & Advanced Machine Intelligence (AMI Labs)

**Abstract**

> The Joint-Embedding Predictive Architecture (JEPA) is a new paradigm of machine learning that learns and predicts in representation space rather than input space, and has thus received wide interest due to its promise in vision and robotics. However, until now, there has been no systematic study of how JEPA pretraining scales. In this work, we study a video JEPA model, LeVJEPA, and derive its scaling laws for encoders of 5.5M--1.01B parameters pretrained on approximately 170,000 hours of video data. We establish an empirical scaling law for training to convergence, a protocol that reflects the current practice of training for more than one pass over data mixtures due to the limited amount of available data. We show that the test loss correlates strongly with downstream performance on tasks across image recognition, video understanding, and robotic manipulation as a function of scale, indicating that the reduction in test loss predicted by our scaling law translates into improved capabilities. We further study the limit of fresh data by fitting a scaling law over one nominal pass, composed mostly of fresh data, and make contact with scaling laws found in the prior literature. Both scaling laws show that LeVJEPA is data efficient, more so on fresh data, and that its compute-optimal allocation assigns a larger share of additional compute to model size than to data. On fresh data, the compute-optimal data size grows nearly as the square root of the model size, suggesting that training on fresh data at larger scales may be possible with aggressive scaling of model parameters, which becomes more useful as fresh data become harder to obtain.

**Key findings**

- **Finding**: LeVJEPA 预训练了 6 个尺寸的编码器（ViT-T 5.49M 到 ViT-G 1,011.1M 参数）、约 170,000 小时视频，测试损失与下游任务表现之间的 Pearson |r| 在 0.87–0.99 之间；新数据上的计算最优数据量随模型规模近似平方根增长。
- **Inference**: JEPA 的测试损失能当单一标量代理来预测下游能力，这让「先把表征做大」这种粗放预训练路线第一次有了可算的依据。
- **Recommendation**: 规划预算时记住它的结论是算力应更多分配给模型规模而非数据，并且在数据受限的现实配方（多轮过混合数据）下要用那条主 scaling law，而不是名义单遍那条。

**Key figures**

*Framework - LeVJEPA compute-optimal scaling on fresh data. (a) A global view and local views of the same video clip are passed through a shared encoder, which learns to predict the global embedding from*

![Scaling Laws for End-to-End LeVJEPA Pretraining: Compute- and Data-Efficient Representation Learning - framework](res/2612.06223_framework.png)

*Result - LeVJEPA pretraining architecture. One global view (224 × 224) and six local views (96 × 96) are constructed from each 16-frame clip. For each view, 95% of the patch tokens are randomly dropp*

![Scaling Laws for End-to-End LeVJEPA Pretraining: Compute- and Data-Efficient Representation Learning - result](res/2612.06223_result.png)

**Why this ranks #12**: 它首次系统给出 JEPA 预训练的标度律，编码器从 5.5M 到 1.01B 参数、预训练约 17 万小时视频，测试损失与下游表现的相关系数在 0.87 到 0.99 之间，并指出算力最优分配应更多给模型规模。

---

## 具身智能与机器人学习 · `embodied_ai` (8 papers)

8 篇先修诊断，再谈提升。诊断：Phase_Level_Error_Cost_Model 用打断与修正两个受控量证伪了「关键步骤在接触事件」——接近阶段约 4 厘米的横向推挤要赔 7.4 到 34.1 个百分点的成功率，抓握阶段只有 4.4 到 13.6 个点。视角鲁棒性：ViCoL 改用动作后果判定对错，24 个 RoboCasa 任务上 π0 的新视角成功率从 14.6% 提到 39.2%，真机晃动相机从 0 到 8% 升到 26% 到 40%。世界动作模型：Next-WAM 把理解、生成与动作三个专家装进一个 MoT，LIBERO 98.4%、LIBERO-Plus 72.5% 比 Fast-WAM 高 21.0 个点；NaviX-WAM 用交错潜序列直接优化视觉-动作一致性，OpenFly 未见集成功率从 26.2% 提到 64.3%。开源替代：Fast-RUA 让开源代理直接调用 3D 感知工具，LIBERO 上 30 次 RL 更新约 10 小时收敛到 88.76%，超过 GPT-6 Astra 的 80.6%。

### 13. Not Where You Think: Which Steps Matter to Robot Policies

**arXiv**: [2612.03212](https://arxiv.org/abs/2612.03212) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, robot-policy-analysis, error-attribution, vla, world-action-model, simulator-diagnostics, Tsinghua University | **Categories**: cs.AI, cs.CV, cs.LG, cs.RO | **Pages**: 79

**Authors**: Haoyun Yang; Ziheng Huang; Ruixi Zhou; Junhao Wu; Xueyang Zhou; Yi Ding; Yongchao Chen

**Affiliation**: Tsinghua University; Chongqing University; Zhejiang University; Dalian University of Technology; Huazhong University of Science and Technology

**Abstract**

> A common assumption in robot learning is that the steps that matter are the contact events, such as grasping an object and releasing it. We test it for closed-loop vision-language-action models and world action models with two measures at each phase of an episode. Breaking measures what an error costs: two branches from the same saved simulator state differ only by a brief horizontal push of the hand. Fixing measures what a correction can recover: a residual policy trained with reinforcement learning may act only inside one short window. The assumption does not hold. A push costs the most during the approach before contact, not at the grasp: 7.4 to 34.1 percentage points of success against 4.4 to 13.6 across eight task suites from four benchmarks, significantly more on six. Corrections are hardest to learn at the grasp. We find the cause of this reversal in the closed loop. After a push the hand recovers at most 3.9% of the offset per control step, and the gripper closes once the hand looks close to the object, without waiting for alignment. An offset made just before the grasp is thus still there when the gripper closes; an earlier one has time to shrink. A model built from these measured parts predicts how often an approach push fails: what an error costs depends on how much of it is left when the gripper closes, not on the contact event itself.

**Key findings**

- **Finding**: 在 4 个基准的 8 个任务套件、4 个 VLA 与 2 个 WAM 上，约 4 cm 的横向推挤在接近阶段造成 7.4–34.1 个百分点成功率损失，抓握阶段只有 4.4–13.6 个点，8 个套件里有 6 个差异显著；推挤后手部每个控制步最多只收回 3.9% 的偏移。
- **Inference**: 关键步骤取决于偏移还剩多少而不是接触本身；夹爪在看起来靠近时就闭合、不等对齐，所以接近期的误差会被一路带进抓握。
- **Recommendation**: 做策略诊断时别只统计齐齐的接触时刻，先从同一个保存的仿真状态分叉出「推一下」的对照分支，才能定位真正吃成本的阶段。

**Key figures**

*Framework - Assumed vs. measured. Five phases of one LIBERO-Long episode (OpenVLA-OFT). Upper bars: success lost when the hand is pushed by about 4 cm at each phase (4 VLAs and 2 WAMs × 10 tasks; –: no*

![Not Where You Think: Which Steps Matter to Robot Policies - framework](res/2612.03212_framework.png)

*Result - Breaking and fixing on one OpenVLA-OFT run (LIBERO-Long task 0, initial state 0). (a) Phase starts (dots) at query steps (ticks); hand-to-object distance and gripper bar are schematic; tints*

![Not Where You Think: Which Steps Matter to Robot Policies - result](res/2612.03212_result.png)

**Why this ranks #13**: 它用「打断」和「修正」两个受控量直接证伪了「关键步骤在接触事件」的常识：接近阶段的一次推挤要赔 7.4 到 34.1 个百分点的成功率，抓握本身只有 4.4 到 13.6 个点，而且修正恰恰在抓握最难学。

---

### 14. CrossWAM: Imagine, Execute, Refine for Zero-Shot Cross-Embodiment Manipulation

**arXiv**: [2612.05268](https://arxiv.org/abs/2612.05268) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, world-action-model, cross-embodiment, zero-shot-transfer, camera-shift, closed-loop-refinement, Wangxuan Institute of Computer Technology | **Categories**: cs.RO | **Pages**: 24

**Authors**: Qiwei Li; Jun Guo; Xicheng Gong; Nan Sun; Peiyan Li; Xinghang Li; Tao Kong; Yadong Mu; Jiahuan Zhou

**Affiliation**: Wangxuan Institute of Computer Technology, Peking University; Xiaomi Robotics; Beijing Key Laboratory of Intelligent Driving Foundation Models and Simulations; Tsinghua University; CASIA

**Abstract**

> Generalist robot policies, including vision-language-action (VLA) models and world-action models (WAMs), are typically pre-trained on data from many embodiments and then fine-tuned for one fixed robot, camera, and control interface. This coupling makes a trained policy difficult to reuse once the robot morphology or the camera configuration changes, even when the task and the underlying object dynamics are unchanged. We therefore study zero-shot cross-embodiment transfer, in which a policy trained on a single source embodiment must control robots never seen during training, under camera configurations never seen either, without collecting any target demonstration. Our starting point is that, how a task should unfold (how objects move and how contacts form) is largely independent of the robot that executes it, whereas the source robot's appearance is tightly bound to one particular arm and camera. Building on this observation, CrossWAM comprises three components. First, we make the imagined future of a world-action model embodiment-agnostic, removing the source arm by video inpainting and re-expressing its motion as an abstract gripper trace. Second, because a viewpoint change reprojects the same world state onto different pixels and thereby biases the predicted actions, we close the loop with an \textit{imagination--observation refiner} that compares the imagined future against what actually happened after execution and corrects the actions not yet executed. Third, an asynchronous denoising schedule assigns fewer denoising steps to near-future frames, reducing first-video latency by $48.5\%$. On the bimanual RoboTwin~2.0 benchmark, which jointly varies embodiment and camera pose, CrossWAM improves success rate by up to $22.1\%$ over the strongest prior method, and real-robot experiments on two platforms confirm that it transfers under simultaneous embodiment and viewpoint shift.

**Key findings**

- **Finding**: 在同时改变本体与相机位姿的 RoboTwin 2.0 上，CrossWAM 对未见 ARX 加偏移相机领先最好基线 20.9% 与 22.1%，所有未见本体列平均至少领先 17.6%；四个条件的平均成功率从 67.5% 升到 85.0%（取放）、从 30.0% 升到 45.0%（白板擦拭）。
- **Inference**: 任务如何展开主要取决于物体与接触而不是执行它的机械臂，所以把源手臂从想象中抹掉、把运动改写成抽象夹爪轨迹，想象未来就能跨本体复用。
- **Recommendation**: 迁移到新本体前先确认源机器人外观已被 inpainting 去掉、动作被改写成抽象轨迹表示，否则闭环修正器没有可对齐的参照，收益会打折。

**Key figures**

*Framework - A conventional policy predicts a within-chunk action and executes it open loop, so errors caused by embodiment and camera shifts cannot be corrected until the chunk ends. CrossWAM retains th*

![CrossWAM: Imagine, Execute, Refine for Zero-Shot Cross-Embodiment Manipulation - framework](res/2612.05268_framework.png)

*Result - CrossWAM pipeline. During training, source demonstration videos are converted into embodiment-agnostic future targets. At deployment, the WAM predicts the imagined future and an action chunk*

![CrossWAM: Imagine, Execute, Refine for Zero-Shot Cross-Embodiment Manipulation - result](res/2612.05268_result.png)

**Why this ranks #14**: 它做的是同时换本体与换相机的零样本迁移，在 RoboTwin 2.0 的未见本体列相对最强基线领先 20.9% 与 22.1%，异步去噪调度又把首帧视频延迟压低 48.5%，是跨本体方向里少见的双变量同时验证。

---

### 15. DexTacHIL-RL: Task-Constrained Human Intervention for Visuo-Tactile Dexterous Reinforcement Learning

**arXiv**: [2612.05756](https://arxiv.org/abs/2612.05756) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, human-in-the-loop, dexterous-manipulation, tactile-sensing, reinforcement-learning, shared-autonomy, Graduate School of Information Sciences | **Categories**: cs.RO | **Pages**: 8

**Authors**: Ruiqiang Wang; Fucai Zhu; Yanhou Lai; Koichi Hashimoto

**Affiliation**: Graduate School of Information Sciences, Tohoku University

**Abstract**

> Human-in-the-loop (HIL) reinforcement learning is promising for robotic manipulation, but applying it to dexterous hands remains difficult due to high-dimensional hand control and limited contact-state observability. We propose DexTacHIL-RL, a real-world visuo-tactile HIL-RL framework that represents task-relevant dexterity as progress along a task-specific path of semantic 16-DoF hand configurations. The path is constructed from a small set of key hand states collected through hand-over-hand teaching, allowing both the human operator and the policy to control dexterous motion through a shared one-dimensional progress coordinate. Fingertip tactile sensing provides direct contact information to complement vision and improve learning reliability in contact-rich tasks. Across four real-world contact-rich tasks, DexTacHIL-RL outperforms offline and interactive imitation-learning baselines. Tactile feedback increases average success from 43% to 90% and reduces training time by 26% versus vision only. A controlled user study further shows higher task completion and improved usability, targeting, and fine adjustment with lower physical workload than direct dexterous teleoperation.

**Key findings**

- **Finding**: 加入指尖触觉后平均成功率从 43% 提升到 90%、训练时间减少 26%，四个真实任务分别达到 85%、85%、90%、100%，物体翻转 1.5 小时训练就到 90%；对照 HGAgger 23%、DP 45%；用户研究里完成率 91% 对直接遥操作的 60%，主观评分从 3.38±1.51 降到 1.25±0.46（p=0.031）。
- **Inference**: 灵巧手高维控制下人类直接遥操作会引入冗余动作，而沿一条低维语义手型路径推进既让人和策略共享同一进度坐标，也让示教更可复现。
- **Recommendation**: 做人在回路的灵巧实验时把人类接口单独列为变量，它同时影响成功率与训练时长，不能只当成采集示教数据的手段。

**Key figures**

*Framework - Overview of DexTacHIL-RL. (a) Direct dexterous teleoperation can introduce redundant or task-irrelevant motions, making human manipulation less repeatable and less consistent for intervention.*

![DexTacHIL-RL: Task-Constrained Human Intervention for Visuo-Tactile Dexterous Reinforcement Learning - framework](res/2612.05756_framework.png)

*Result - Task-specific hand-state representation and low-dimensional arm-hand correction in DexTacHIL-RL. (a) Key LEAP hand configurations define a task-specific piecewise-linear path in the 16-DoF han*

![DexTacHIL-RL: Task-Constrained Human Intervention for Visuo-Tactile Dexterous Reinforcement Learning - result](res/2612.05756_result.png)

**Why this ranks #15**: 它把灵巧操作的人类介入压缩成一条 16 自由度手型的任务语义路径坐标，在四个真实接触任务上把平均成功率从 43% 提到 90%、训练时间还省 26%，并用用户研究证明触觉反馈比直接遥操作更好用。

---

### 16. The Camera Changes the Image, Not the Physics: Learning Robot Policies from View-Independent Consequences

**arXiv**: [2612.05956](https://arxiv.org/abs/2612.05956) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, view-robustness, consequence-learning, video-world-model, camera-shift, policy-learning, Mohamed bin Zayed University of | **Categories**: cs.CV, cs.RO | **Pages**: 29

**Authors**: Tuan Van Vo; Anamika J H; Ian Reid

**Affiliation**: Mohamed bin Zayed University of Artificial Intelligence

**Abstract**

> Move the camera away from its training view, and a robot policy often fails, although the task has not changed. The move changes what the policy sees, not what its actions do to the scene. Existing methods treat this failure as a problem of perception. They imitate rendered views, re-render the test image, or align features and actions across views or with 3D geometry, but none judges whether the policy's own action is still correct under a novel view. Our key idea is to judge actions by the consequence of an action, i.e. what it does to the scene, which is the same from every view. Surprisingly, we observe that an action-conditioned video world model trained only on canonical views still predicts this consequence faithfully under novel views, so its predictions can supervise the policy under views the model has never seen. We propose ViCoL. A Consequence Teacher pools these predictions across cameras into a view-independent consequence, and a Consequence Critic learns to predict it from the state and action alone. The frozen critic judges each proposed action by its consequence, and the policy learns to produce the demonstrated consequence from two training views of the same state. Only the policy runs at test time. On 24 RoboCasa tasks, ViCoL makes Diffusion Policy, $π_0$ and GR00T N1.6 more robust to novel views than imitation on the same training views, without losing canonical success. ViCoL also outperforms prior methods built for camera changes under novel views. On a real robot, it raises success several-fold on three challenging multi-step tasks, with a moved or shaking camera. Beyond camera changes, it also raises success under all seven perturbation types of LIBERO-Plus. Our analysis shows that ViCoL keeps actions consistent across views. These results suggest that policies become more robust to novel views when they learn what their actions do, not how the scene looks.

**Key findings**

- **Finding**: 24 个 RoboCasa 任务（每任务 30 回合、共 720 回合）上，新视角成功率从 π0 的 14.6% 升到 39.2%、Diffusion Policy 从 7.6% 升到 31.1%、GR00T N1.6 从 47.4% 升到 60.3%；真机上带移动或晃动相机的三个多步任务成功率从 10–16% 升到 38–54%，晃动相机从 0–8% 升到 26–40%。
- **Inference**: 只在标准视角上训练的动作条件视频世界模型，在新视角下仍能忠实预测动作后果，所以它可以反过来监督在没见过的视角上采样的策略。
- **Recommendation**: 复现时保留「世界模型也只用规范视角训练」的设定，若让它见过新视角，就无法证明收益来自后果监督而不是数据覆盖。

**Key figures**

*Framework - A moving camera changes what the policy sees, but not what its actions do to the scene, and ViCoL (View-independent Consequence Learning) learns from the latter. Top: the real robot with its*

![The Camera Changes the Image, Not the Physics: Learning Robot Policies from View-Independent Consequences - framework](res/2612.05956_framework.png)

*Result - Learning view-independent consequences makes poli- cies more robust to novel views without losing canonical suc- cess. Success on 24 RoboCasa tasks with canonical cameras (x) and under novel*

![The Camera Changes the Image, Not the Physics: Learning Robot Policies from View-Independent Consequences - result](res/2612.05956_result.png)

**Why this ranks #16**: 它换了判据：不再问策略在新视角下看得对不对，而问它的动作在新视角下是否仍然正确，用动作后果当监督，在 24 个 RoboCasa 任务上把 π0 的新视角成功率从 14.6% 提到 39.2%。

---

### 17. Next-WAM: Any-to-any World Action Model for Robotic Manipulation

**arXiv**: [2612.05971](https://arxiv.org/abs/2612.05971) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, world-action-model, mixture-of-transformers, any-to-any, future-image-supervision, manipulation, MMLab | **Categories**: cs.CV, cs.RO | **Pages**: 14

**Authors**: Dongming Wu; Xilin He; Yijia Fan; Hangjian Ye; Jiaxu Wang; Ryan Ji; Shuo Jiang; Runwei Guan; Peiwen Sun; Fei Zhou; Chuang Yu; Mingxing Wen

**Affiliation**: MMLab, The Chinese University of Hong Kong; CPII under InnoHK; Fudan University; NovaXBot; The Hong Kong University of Science and Technology (Guangzhou)

**Abstract**

> Vision-Language-Action (VLA) models and World-Action Models (WAMs) have advanced robot manipulation by leveraging multimodal understanding and predictive modeling, respectively. Nevertheless, both paradigms struggle to jointly reason over task intent, forecast visual outcomes, and output precise actions. In this work, we introduce Next-WAM, an any-to-any World-Action Model that unifies these capabilities within a single multimodal framework. Built upon a Mixture-of-Transformers (MoT) architecture, our model consists of understanding, generation, and action experts with disjoint parameters and structured joint attention. It fuses modality-specific encodings while enabling cross-modal information exchange. Powered by this design, Next-WAM consumes visual history, produces subtask text as control guidance, predicts future observations, and outputs continuous action chunks. Notably, by masking future-image latents from the action attention stream, Next-WAM leverages visual prediction to supervise control representations, without needing to generate future images at action inference time. Trained without extra embodied pretraining, Next-WAM attains 98.4\% success on LIBERO and 72.5\% on LIBERO-Plus, outperforming Fast-WAM by 0.8\% and 21.0\%, respectively. Real-robot experiments further validate Next-WAM's capacity to reason from task instructions for manipulation. Source code and checkpoints will be made public.

**Key findings**

- **Finding**: Next-WAM 在 LIBERO 平均成功率 98.4%（Spatial 98.6%、Object 99.8%、Goal 98.2%、Long 97.0%），LIBERO-Plus 聚合成功率 72.5%，比 Fast-WAM 分别高 0.8 与 21.0 个点；去掉未来图像监督后平均掉到 96.4%，Long 从 97.0% 掉到 92.4%。
- **Inference**: 把未来图像潜变量从动作注意力流里掩蔽掉之后，视觉预测只承担表征监督，不必在动作推理时真的生成未来图像。
- **Recommendation**: 评估这类 any-to-any 模型时要把「文本引导」和「视觉引导」分开测，论文里只给图像偏移时平均成功率会从 98.4% 掉到 97.4%。

**Key figures**

*Framework - Comparison of VLA, WAM, and Next-WAM. (a) VLAs map visual observations, language instructions, and robot states to actions, with some also generating language [23, 32, 56]. (b) WAMs jointly*

![Next-WAM: Any-to-any World Action Model for Robotic Manipulation - framework](res/2612.05971_framework.png)

*Result - Overview of Next-WAM. It supports flexible combinations of text, images, videos, and robot states/actions as inputs and outputs. Three experts, i.e., understanding expert, generation expert,*

![Next-WAM: Any-to-any World Action Model for Robotic Manipulation - result](res/2612.05971_result.png)

**Why this ranks #17**: 它把理解、生成与动作三个专家放进一个 Mixture-of-Transformers，用掩蔽未来图像潜变量的方式让视觉预测去监督控制表征，LIBERO 拿到 98.4%、LIBERO-Plus 拿到 72.5%，后者比 Fast-WAM 高 21.0 个百分点。

---

### 18. Beyond Joint Generation: Learning Visual--Action Consistency in World Action Models for Cross-Embodiment Navigation

**arXiv**: [2612.05977](https://arxiv.org/abs/2612.05977) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, navigation-world-model, cross-embodiment, visual-action-consistency, diffusion, rl-post-training, Zhejiang University | **Categories**: cs.CV, cs.RO | **Pages**: 24

**Authors**: Yingnan Guo; Jintao Kong; Zedong Chu; Minghua Luo; Zhicheng Liu; Yanfen Shen; Weihuang Chen; Yu Zhang; Xiaolong Wu; Mu Xu

**Affiliation**: Zhejiang University; AMAP, Alibaba Group; Xi'an Jiaotong University

**Abstract**

> World action models (WAMs) jointly generate future observations and actions, yet individually plausible outputs may not describe the same physical transition. Existing consistency objectives mainly compare predicted transitions with externally specified or executed actions, leaving mismatches within freely generated visual--action pairs without a direct training objective. We call this the Visual--Action Consistency Gap (VACG) and introduce NaviX-WAM, a navigation WAM that learns within-sample consistency during pre-training and reinforcement-learning post-training. NaviX-WAM represents visual observations and waypoint actions as an interleaved latent sequence in a single diffusion backbone. After bootstrapping locomotion priors from pseudo-trajectories recovered from egocentric videos, Transition-Consistent Anchor Conditioning (TCAC) randomly reveals sparse visual and action anchors and requires the model to complete the remaining sequence under a shared physical transition. Visual--Action Intra-Sample Trajectory Alignment (VISTA) recovers ego-motion from freely generated videos and aligns it with the jointly generated action trajectory, while task-specific rewards preserve navigation performance. The same text-conditioned architecture is separately adapted to ground robots, UAVs, and autonomous vehicles. Across CityWalker, OpenFly, and nuScenes, NaviX-WAM achieves leading or competitive performance, including a $9.3^\circ$ scenario-mean MAOE on CityWalker. On OpenFly test-unseen, it improves success rate from $26.2\%$ to $64.3\%$ and SPL from $18.0\%$ to $52.4\%$ over the benchmark baseline. Ablations in factual and counterfactual settings show that the full model yields the lowest trajectory error, the highest directional agreement, and the strongest response to action interventions, confirming that the gains arise from reducing VACG rather than improving either modality in isolation.

**Key findings**

- **Finding**: OpenFly 测试未见集上成功率从 26.2% 提到 64.3%、SPL 从 18.0% 提到 52.4%、OSR 78.9%，分别超过此前最好 38.1 与 10.1 个点；CityWalker 场景平均 MAOE 9.3°，优于 SocialNav 的 10.2°；nuScenes 的 UniAD 协议下 L2 误差 0.83 m、碰撞率 0.34%。
- **Inference**: 自由生成的视觉与动作各自合理，却可能描述不同的物理转移，所以一致性必须在同一样本内部被直接优化，而不是拿外部动作当参照。
- **Recommendation**: 做消融时务必把 TCAC 与 VISTA 分开量：只加 TCAC 时平均 MAOE 从 14.7° 降到 11.1°，说明视觉-动作对齐那一路贡献不小。

**Key figures**

*Framework - Cross-embodiment performance of NaviX-WAM. Comparison with metric-wise prior state of the art on City- Walker, OpenFly test-unseen, and nuScenes. Driving results use goal-conditioned NaviX-W*

![Beyond Joint Generation: Learning Visual--Action Consistency in World Action Models for Cross-Embodiment Navigation - framework](res/2612.05977_framework.png)

*Result - Overview of NaviX-WAM. (a) A unified interleaved latent representation jointly models visual observations and actions within the same diffusion process. (b) TCAC introduces sparse visual and*

![Beyond Joint Generation: Learning Visual--Action Consistency in World Action Models for Cross-Embodiment Navigation - result](res/2612.05977_result.png)

**Why this ranks #18**: 它指出了世界动作模型里「联合生成不等于同一物理转移」这个缺口，用交错潜序列加 TCAC 与 VISTA 直接优化视觉-动作一致性，在 OpenFly 测试未见集上把成功率从 26.2% 提到 64.3%、SPL 从 18.0% 提到 52.4%。

---

### 19. Fast-RUA: Post-Training a Real-Time Robot-Use Agent

**arXiv**: [2612.06021](https://arxiv.org/abs/2612.06021) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, robot-use-agent, tool-use, reinforcement-learning, inference-latency, open-source-model, [unverified] | **Categories**: cs.RO | **Pages**: 13

**Authors**: Yanjiang Guo; Haodong Yan; Zhide Zhong; Tun Ban; Xiang Ji; Chenxin Liu; Yichen Liu; Qingzhou Lu; Yibo Ma; Chengming Shi; Qingyuan Yang; Puzhen Yuan

**Affiliation**: [unverified]

**Abstract**

> Robot-use agents (RUAs) have demonstrated strong capabilities in robotic manipulation, yet two major barriers hinder their practical deployment: strong performance often relies on frontier proprietary models, and high inference latency can stretch the completion time of a single task to tens of minutes. As an initial effort toward locally deployable, real-time robot-use agents, we introduce Fast-RUA, an agent based on an open-source model. Our approach makes two key design choices. First, we observe that frontier models often perform extensive spatial reasoning and computation, including calculations involving camera intrinsics, extrinsics, and geometric relationships. We enable the model to directly invoke dedicated 3D perception tools to reduce this burden. Second, while reasoning is critical for strong performance, lengthy reasoning traces introduce substantial latency. We train a Qwen model to reason concisely through supervised fine-tuning (SFT) on expert traces with concise reasoning, followed by reinforcement learning (RL) in simulated environments. Together, the tool harness and concise expert traces shorten rollouts, accelerating RL training, and enable the agent to make tool calls in less than one second. On LIBERO, the Fast-RUA learning curve reaches 88.76\% after 30 RL updates in about 10 hours, above GPT-6 Astra's 80.6\% reference. On the held-out RoboLab benchmark, the base model achieves 20.0\%, and LIBERO RL improves paired zero-shot success from 42.1\% after SFT to 50.8\%. Fast-RUA also operates zero-shot in real time on long-horizon, real-world tasks.

**Key findings**

- **Finding**: Fast-RUA 在 LIBERO 上 30 次 RL 更新、约 10 小时（合计约 650 GPU 小时、比其他方法少约 30 倍）收敛到 88.76%，高于 GPT-6 Astra 在最高推理强度下的 80.6%；留出的 RoboLab-120 上基座 20.0%、SFT 后 42.1%、RL 后 50.8%；真机 Franka Research 3 的五个未见任务整体成功率 70%（35/50），对比带工具基座的 18%（9/50）。
- **Inference**: 前沿模型的强度很大一部分来自显式的相机内外参与几何推算，把这些交给专用 3D 感知工具之后，模型就不需要冗长的推理链也能保持表现。
- **Recommendation**: 迁移到自己的机器人时先量一遍「推理链长度 vs 成功率」的曲线，并沿用论文的两步顺序：先用简洁专家轨迹做 SFT，再在仿真环境里做 RL。

**Key figures**

*Framework - We aim to develop a robot-use agent that runs locally in real time while maintaining performance. To this end, we design*

![Fast-RUA: Post-Training a Real-Time Robot-Use Agent - framework](res/2612.06021_framework.png)

*Result - Input and output of robot-use agent. At each round, the model receives new observations and feedback from previous tool*

![Fast-RUA: Post-Training a Real-Time Robot-Use Agent - result](res/2612.06021_result.png)

**Why this ranks #19**: 它把机器人代理从闭源前沿模型挪到开源模型上，让模型直接调用 3D 感知工具并用简洁推理轨迹训练，在 LIBERO 上 30 次 RL 更新、约 10 小时就收敛到 88.76%，超过 GPT-6 Astra 的 80.6%。

---

### 20. SeeingTouch: Grounding Touch in Vision for Contact-Rich Manipulation

**arXiv**: [2612.06044](https://arxiv.org/abs/2612.06044) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, tactile-sensing, visuotactile-fusion, led-display, contact-rich, world-action-model, Purdue University | **Categories**: cs.RO | **Pages**: 9

**Authors**: Zhiyuan Zhang; Md Rakibul Islam Prince; Katherine Pesetski; Davood Soleymanzadeh; Bihao Zhang; Jiuzhou Lei; Yicong Wang; Parth Yadav; Adyaa Khera; Cyrus Chan; Beiwen Li; Xiao Liang

**Affiliation**: Purdue University; Texas A&M University; University of Georgia

**Abstract**

> Tactile sensing is crucial for contact-rich manipulation, yet conventional approaches rely on dedicated tactile encoders and explicit visuotactile fusion, often coupling policies to sensor-specific representations. We introduce SeeingTouch, a tactile-to-visual grounding framework that makes touch directly observable in the robot's visual environment. SeeingTouch converts heterogeneous tactile measurements into a canonical contact representation and renders them on a physical RGB display mounted on the gripper, allowing a vision-based policy to perceive touch through its cameras without dedicated tactile encoders or fusion modules. To encourage contact-aware visual representations, we further introduce action-conditioned predictive learning with tactile supervision, used exclusively during training without additional inference overhead. Across 1,400 real-world trials, SeeingTouch achieves 52.5% average success on six contact-rich tasks, increasing to 68.3% with predictive learning, compared with 49.2% for the strongest pretrained tactile-encoder baseline, while deploying only 14.9M versus 102.6M parameters. On two unseen tactile sensors, SeeingTouch-WAM achieves 65.0% average success without policy fine-tuning, compared with 7.5-21.3% for tactile-encoder baselines. These results highlight physical tactile-to-visual grounding as a lightweight and transferable alternative to conventional visuotactile fusion.

**Key findings**

- **Finding**: 1400 次真实机器人试验中 SeeingTouch 在六个接触密集任务上平均成功率 52.5%，加动作条件预测式学习后 68.3%，最强触觉编码器基线 49.2%、纯视觉 38.3%；部署参数 14.9M 对 102.6M，接触定位误差最低 21.7 px；换两种未见触觉传感器时 SeeingTouch-WAM 无需微调即达 65.0%，触觉编码器基线只有 7.5–21.3%。
- **Inference**: 把异构触觉统一成规范接触表征再渲染到物理显示屏后，触觉就变成了视觉分布内的问题，既摆脱传感器特有编码，也让触觉信号在相机视野里天然对齐。
- **Recommendation**: 若预算只够装一块屏，优先做 RGB LED 阵列这类物理渲染方案；论文的消融还显示把记录到的 LED 信号换成未点亮的显示屏会抬高动作预测误差，说明信号必须真的可见。

**Key figures**

*Framework - SeeingTouch grounds tactile feedback in vision. Heterogeneous tactile signals are mapped to a shared contact representation and displayed on a gripper-mounted RGB LED matrix observed by the ro*

![SeeingTouch: Grounding Touch in Vision for Contact-Rich Manipulation - framework](res/2612.06044_framework.png)

*Result - Overview of SeeingTouch. (a) Conventional visuotactile policies fuse visual and tactile features. (b) SeeingTouch conveys touch through a physical LED display observed by the cameras, without*

![SeeingTouch: Grounding Touch in Vision for Contact-Rich Manipulation - result](res/2612.06044_result.png)

**Why this ranks #20**: 它把触觉直接画到夹爪上的 RGB 显示屏上让相机看见，用完全视觉的策略替换专用触觉编码器，1400 次真机试验里六任务平均 52.5%、加预测式学习到 68.3%，部署参数只有 14.9M 对 102.6M。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- world_embodied axis final count: 20
- Wild-cards in this axis: 0
- Figure assets: 2026-12-04/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-04_world_embodied_entry.md`.
