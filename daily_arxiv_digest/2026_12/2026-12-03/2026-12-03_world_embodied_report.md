# Mine Arxiv Daily Digest - 2026-12-03 (具身智能与世界模型 Axis, 20 papers)

**Generated**: 2026-12-03 23:00 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-11-27,2026-11-28,2026-11-29,2026-11-30,2026-12-01,2026-12-02 (announced 2026-12-03 01:00 UTC)

**Batch window**: 2026-11-26T19:00:00Z .. 2026-12-02T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: world_embodied (20 papers, base 15, cap 20)

**Directions**: world_model (12), embodied_ai (8)

**Selection**: 20 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 世界模型、学习型模拟器与具身智能，含移动操作、人形控制、触觉反射、VLA 策略与面向具身任务的强化学习

**Wild-card**: 0 篇 —— world_model 138 篇、embodied_ai 495 篇够格候选都远超本轴 20 个席位，本轴已撞到 axis 上限 20，且有 33 篇 rel≥9 因上限落选，没有启用任何补位名额。

本轴 20 篇撞到 axis 上限 20，结构是 world_model 12 篇（基准 7）、embodied_ai 8 篇（基准 8）。world_model 超基准 5 个名额，正好等于本轴 axis_surplus = 5。本轴主线是「先把评测的地板量出来」：Elo_Unified_Scale 用 395,092 次试验把 44 个策略统一到一条 Elo 尺度，Controlled_VLA_Diagnostics 证明成功率差在评测条件而不在模型。

---

## 世界模型与学习型模拟器 · `world_model` (12 papers)

12 篇把世界模型推向「可规划、可审计」。评测侧：GOALPOST 用闭环诊断拆解潜世界模型测试时自适应的 25.4 分 PushObj 增益，发现 94% 来自一个对所有候选动作共有的共享位移；WM-TRUST 提出外观、运动、鲁棒性、隐私、幻觉、误差传播、公平性、因果性八维审计，因果模型在 GridWorld 的干净与对抗输入下都保持 93% 两步预测准确率，而非因果基线低于 30%、受攻击时低至 3.7%。建模侧：Social-JEPA 指出文本渲染在第 5 步就丢掉 89% 到 100% 的信号，R 方由 0.033 到 0.045 提到 0.128、rollout 快 1059 到 2314 倍；Contact-WAM 用 10.5B 参数把触觉并入世界动作模型，真机 USB 插接 90% 对 π0.5 的 23%。

### 1. Plan Where You Land: Closed-Loop Adaptation for Hierarchical World Models

**arXiv**: [2612.04158](https://arxiv.org/abs/2612.04158) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, hierarchical-world-model, closed-loop-adaptation, competence-gap, landing-model, Shenyuan Robotics | **Categories**: cs.LG | **Pages**: 47

**Authors**: Jinhao Li; Xinche Zhang; Shanghong Xie; Annan Wang; Zirong Ma; Zhiyuan Ma; Yixuan Liu; Zhongye Xia; Tianlin Huo; Sen Song; Xueqiao Han

**Affiliation**: Shenyuan Robotics; Tsinghua University; Peking University

**Abstract**

> Hierarchical latent world models plan long-horizon behaviour by letting a high level propose subgoals that a low-level planner pursues. Because the high level is trained offline, it learns where the demonstrator goes, not where the agent's own low-level planner lands. We call this mismatch the competence gap, prove that offline data cannot identify it once the agent leaves the demonstrations' support, and find it in both HWM-style hierarchies and H-JEPA, where subgoals miss the agent's actual landing by 2-210x the high level's error on held-out demonstrations. We introduce Landing-Aware Planning and Adaptation (LAPA), which closes the gap with the agent in the loop: a landing model of "world plus my own controller", learned from a few hundred practice episodes, lets the high level plan by where the agent will actually land, and failure attribution, computed from the low-level planner's own prediction, decides which level learns from the practice. A minimal model predicts, and the planners' logs agree, that correcting the high level's model of the agent beats penalising unreachable subgoals or relabelling the high level. Across two families of hierarchical world models with two or three levels, sampling- and gradient-based planners and seven domains, LAPA improves on the offline hierarchy in seventeen hierarchy-task combinations, by 6 to 52 points within two rounds and including released H-JEPA and HWM checkpoints; the same landing model trained on 100k demonstrator transitions does not help. On two domains held out until every setting was fixed, attribution chose opposite levels to update before any update was evaluated, in both the chosen update helped more than the other, and success on the held-out maze rose from 9% to 61%.

**Key findings**

- **Finding**: 高层子目标与智能体实际落点的偏差是高层在留出示范上误差的 2-210 倍；同一落地模型用 100k 示范转移训练平均让成功率降 5 分，改用 200-600 段自身练习则平均升 15 分（数据量少 24-80 倍）。
- **Inference**: 失效的根源不是预测精度不足，而是高层对「自己这一级控制器会落到哪」的模型与真实控制器脱节，因此离线数据再多也无法辨识这个差距。
- **Recommendation**: 做层级世界模型时应把低层规划器自己预测的落点记进日志并做失败归因，把练习数据路由到该更新的层级，而不是继续堆示范数据或惩罚不可达子目标。

**Key figures**

*Framework - A few hundred practice episodes beat 100k demonstrator transitions. (a) The same landing model Φ lowers success by 5 points on average when trained on 100k demonstrator transitions, and raise*

![Plan Where You Land: Closed-Loop Adaptation for Hierarchical World Models - framework](res/2612.04158_framework.png)

*Result - How LAPA learns from the agent’s own practice. (a) Failure attribution. The high level commands a subgoal c, the low level predicts that it will end at ˆzterm, and the agent lands at zreal. T*

![Plan Where You Land: Closed-Loop Adaptation for Hierarchical World Models - result](res/2612.04158_result.png)

**Why this ranks #1**: 把层级潜世界模型的「能力差距」量化：子目标与智能体真实落点的偏差是高层在留出示范上误差的 2-210 倍；LAPA 用 200-600 段自身练习学到落地模型，17 个层级—任务组合在两轮内提升 6-52 分，留出迷宫成功率由 9% 升到 61%，而同一模型用 100k 示范转移训练反而平均降 5 分。

---

### 2. GOALPOST: Where Does the Planning Gain from Test-Time Adaptation Come From?

**arXiv**: [2611.41101](https://arxiv.org/abs/2611.41101) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, test-time-adaptation, shared-shift, planning-diagnostic, latent-world-model, Sun Yat-sen University | **Categories**: cs.AI, cs.CV, cs.RO | **Pages**: 22

**Authors**: Peng Zou; Shicheng Yin; Ziang Ni; Kaixuan Yin; Xiyuan Zhang; Yanshen Xie; Yang Liu

**Affiliation**: Sun Yat-sen University; Delft University of Technology; Harbin Institute of Technology, Shenzhen; X-Era AI Lab

**Abstract**

> Test-time adaptation, a gradient step on recent prediction errors after each replan, raises the success of latent world models at reaching goals by 25.4 points on PushObj. One explanation is that the adapted model better predicts how the outcome changes with the action. However, on the planner's candidates, its predictions improve mostly in a shared shift, a change common to all candidates, and barely in how they differ between candidates. Under a latent goal-reaching cost, this shift has the same effect as moving the goal. GOALPOST, our closed-loop diagnostic, adds this shift to the frozen model or removes it from the adapted one. On PushObj, adding the shift recovers 94% of the gain and removing it leaves little. Random shifts of the same norm do not help, and negating the shift hurts. We apply GOALPOST across learning rates, success criteria, search budgets, update objectives, three world models and two adaptation codebases. Adding the shift helps in every setting where adaptation does. Removing it shows that in some settings other parts of the update also contribute. Therefore, planning gains can come mostly from the shared shift, which is equivalent to re-aiming the planner at every replan. The shared shift also tracks how planning gains change with search.

**Key findings**

- **Finding**: 测试时自适应把潜世界模型在 PushObj 上的目标到达成功率提高 25.4 分；把共享位移加回冻结模型可恢复 94% 的增益，而从自适应模型里去掉该位移则几乎不剩增益，随机同范数位移无效、反向位移反而有害。
- **Inference**: 自适应的规划增益主要来自一个对所有候选动作共有的位移，其效果等价于每次重规划时重新瞄准目标，而不是让模型更懂动作与结果之间的差异。
- **Recommendation**: 评估潜世界模型的自适应收益时必须做「加位移／减位移」的闭环对照，否则容易把「重新瞄准目标」误读成「预测变得更准」。

**Key figures**

*Framework - Adding and removing the shared shift in one PushObj episode (ResNet, shape Z), run four ways from the same start. Bottom, the real states after replans 2, 5, 8 and 11 and the goal image. The*

![GOALPOST: Where Does the Planning Gain from Test-Time Adaptation Come From? - framework](res/2611.41101_framework.png)

*Result - GOALPOST in one replan. (1) The frozen and the adapted predictor roll out the same planner candidates. (2) GOALPOST computes the shared shift from their difference and runs two arms, Frozen*

![GOALPOST: Where Does the Planning Gain from Test-Time Adaptation Come From? - result](res/2611.41101_result.png)

**Why this ranks #2**: 用闭环诊断拆解潜世界模型测试时自适应的 25.4 分 PushObj 增益：把共享位移加回冻结模型可恢复 94% 的增益，从自适应模型去掉它则几乎不剩增益；在跨三个世界模型、两套代码库的 32 个设定中，加位移在全部 32 个都有帮助，去位移在 18 个拿掉大部分收益。

---

### 3. ForeSay: Reading World-Model Predictions with Language

**arXiv**: [2611.41120](https://arxiv.org/abs/2611.41120) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, vjepa2-ac, siglip-projection, goal-image-planning, sentence-readout, Sun Yat-sen University | **Categories**: cs.AI, cs.CV, cs.RO | **Pages**: 25

**Authors**: Yanshen Xie; Shicheng Yin; Kaixuan Yin; Yang Liu

**Affiliation**: Sun Yat-sen University; X-Era AI Lab

**Abstract**

> Goal-image planners built on action-conditioned world models score each predicted outcome by its feature distance to a goal image. For a frozen V-JEPA 2-AC predictor, we ask what changes when its predicted features are compared with the same goal image in another space, and whether sentences can then take the place of goal images. To answer both questions, we map these features into SigLIP's image-text space with ForeSay, a head trained on demonstration frames without text or task-outcome labels. In rearranged LIBERO layouts, a held object must go into a basket without displacing the basket or other objects, and every planner receives a release point above the basket. A planner guided only by distance to this point places no object safely. With the same final goal image, safe placement rises from 35.6% in raw features to 70.1% after projection. On raw features, changing the distance metric or pooling does not close this gap. Raw distance restricted to obstacle patches recovers contact information that whole-frame distance dilutes. In the projected space, scoring the predictions with phrases fixed before testing separates the basket relations reached by candidates executed from new states. Target sentences written by a VLM from the current frame reach 84.1% safe placement without any goal image. Staged goal images, which require a prior execution in the same layout, reach 86.4%.

**Key findings**

- **Finding**: 在重排的 LIBERO 布局中，同一张最终目标图像下安全放置率从原始特征的 35.6% 升到投影后的 70.1%，而在原始特征上更换距离度量或池化方式无法补齐；VLM 写的目标句子达到 84.1%，分阶段目标图像达到 86.4%。
- **Inference**: 动作条件世界模型的潜特征本就含有空间信息，问题出在目标比对所用的度量空间错了，改用图文空间或直接用句子打分即可解锁同样的信息。
- **Recommendation**: 用冻结的动作条件世界模型做目标图像规划时，先把预测特征投影到图文空间再打分，或直接让 VLM 写一句目标描述，通常比反复调原始特征距离更省事。

**Key figures**

*Framework - Reading the predictions of a frozen V-JEPA 2-AC predictor. With one goal image, raw features and projection into SigLIP’s space give 35.6% and 70.1% live safe placement (Q1). VLM-written sen*

![ForeSay: Reading World-Model Predictions with Language - framework](res/2611.41120_framework.png)

*Result - One planning step with the sentence readout. ForeSay, a head h trained without text or task-outcome labels, maps the predictions for K = 500 sampled motions into SigLIP’s space, where the te*

![ForeSay: Reading World-Model Predictions with Language - result](res/2611.41120_result.png)

**Why this ranks #3**: 把冻结的 V-JEPA 2-AC 动作条件预测特征投到 SigLIP 图文空间后，同一张目标图像下的安全放置率从原始特征的 35.6% 升到 70.1%，换距离度量或池化方式都补不上这段差距；再让 VLM 写目标句子可不用任何目标图像达到 84.1%，分阶段目标图像为 86.4%。

---

### 4. LoopCA: Joint Embodied 4D World Modeling with Looped Computation and Aligned Camera-Action Control

**arXiv**: [2611.41903](https://arxiv.org/abs/2611.41903) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, looped-transformer, dual-stream, camera-action-control, 4d-world-model, University of Wisconsin–Madison | **Categories**: cs.CV, cs.RO | **Pages**: 13

**Authors**: Shu Han; Bohan Li; Shuaiwei Wang; Gen Li; Hangyu Li; Yu Dong; Ji Wu; Hao Zhao; Xiaopeng Li

**Affiliation**: University of Wisconsin–Madison; Shanghai Jiao Tong University; Jilin University; Zhejiang University; Wuhan University

**Abstract**

> Anticipating how actions and cameras reshape the observed world is central to embodied intelligence. Joint embodied 4D world models achieve this by predicting future appearance and 3D geometry, serving as learned simulators for policy training and data generation. Video diffusion Transformers have become the mainstream backbone for such models, but face two challenges in robotics. First, joint appearance-geometry generation increases both parameters and latency with depth, making deployment on robots costly. Second, generalized camera-action control remains challenging, as actions and cameras are heterogeneous modalities lacking unified alignment. We present LoopCA, a looped dual-stream diffusion Transformer for efficient and accurate 4D world modeling under generalized camera-action control. LoopCA jointly generates RGB videos and pointmaps through dual streams that share a backbone, using stop-gradient laterals to pass RGB context to geometry. A looped core with logical-depth-specific conditioning and multi-exit supervision reduces backbone parameters and enables adjustable inference depth for lower latency. We render camera parameters and robot motion onto a shared pixel grid as per-pixel Plücker ray fields and Rendering-Aligned Action Fields (RAAFs), aligning camera and action conditions. On a camera-diverse RoboTwin benchmark, LoopCA achieves 27.91 dB PSNR and 3.67 cm 3D point error while reducing parameters by 35.7% relative to the non-looped baseline. Furthermore, two-loop inference reduces latency by 25.7% with only a 0.15 dB PSNR drop, and augmenting policies with LoopCA-generated views raises manipulation success by 61.8 percentage points. These results establish LoopCA as an efficient, accurate, and controllable 4D world model for robotics.

**Key findings**

- **Finding**: LoopCA 在 camera-diverse RoboTwin 上达到 27.91 dB PSNR 和 3.67 cm 三维点误差，参数比非循环基线少 35.7%；改用两轮循环推理延迟降低 25.7%，PSNR 只下降 0.15 dB，FVD 55.1 优于 DW05 的 63.4 与 BWM 的 64.8。
- **Inference**: 循环复用视频扩散主干并加多出口监督，可以让同一份权重在算力与画质之间换档，而不必为每个延迟预算单独训练一个模型。
- **Recommendation**: 需要同时输出外观与几何又要在机器人上部署时，可参考双流加循环主干的多出口结构，但必须把相机与动作渲染到同一像素网格，否则控制精度会先崩掉。

**Key figures**

*Framework - LoopCA predicts RGB videos and pointmaps under diverse camera and robot motion, from a single checkpoint with selectable inference depth. (a) Generated views under different cameras and acti*

![LoopCA: Joint Embodied 4D World Modeling with Looped Computation and Aligned Camera-Action Control - framework](res/2611.41903_framework.png)

*Result - Overview of LoopCA. (a) Rendering-aligned camera-action control: per-pixel Plücker ray fields represent camera geometry, and RAAFs are rendered on the same image grid. (b) Coupled dual-strea*

![LoopCA: Joint Embodied 4D World Modeling with Looped Computation and Aligned Camera-Action Control - result](res/2611.41903_result.png)

**Why this ranks #4**: 面向机器人部署的联合 4D 世界模型：RoboTwin 上 27.91 dB PSNR 与 3.67 cm 点误差，参数比非循环基线少 35.7%，改用两轮循环推理延迟降 25.7% 而 PSNR 只掉 0.15 dB，用其生成的视图增广策略让操作成功率提升 61.8 个百分点。

---

### 5. World Turing Machine: Learning Read-Write Memory for 3D Worlds

**arXiv**: [2612.00140](https://arxiv.org/abs/2612.00140) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, read-write-memory, address-content, scene-memory, inverse-view-matching, University of Chinese Academy of Sciences | **Categories**: cs.CV | **Pages**: 20

**Authors**: Mingrui Wu; Zhaozhi Wang; Shiping Fu; Kaicheng Yu; Qixiang Ye; Tong Zhang

**Affiliation**: University of Chinese Academy of Sciences; Westlake University

**Abstract**

> Spatial world modeling requires collecting evidence across viewpoints and maintaining it in a persistent state for predictions at unobserved views. However, organizing and accessing such accumulated information over time remains a central challenge. In this study, we introduce the World Turing Machine (WTM), which addresses this through learned read-write computation over an Address-Content memory. This memory evolves with observations, while the learned read-write operations remain fixed at inference. Before each write, the Reader predicts incoming visual features from the current memory and the condition. The Writer reuses the Reader's access weights to correct Content with prediction residuals and update Address with observation-derived geometric evidence. Local and global predictive objectives train acquisition, retention, and inference across viewpoints without directly supervising memory. The same Reader supports forward prediction at unvisited poses and inverse pose matching against target-frame features, without an additional localization head. On ScanNet, WTM outperforms evaluated novel-view synthesis and feed-forward 3D reconstruction baselines in held-out feature prediction. With a simple search over candidate poses, WTM achieves 68.5% success on ViewSuite tasks without task-specific policy training, surpassing ViewAgent by 15.9 percentage points, with lower computation and latency. Analyses reveal emergent spatial organization during online memory formation and show that the learned read-write mechanism generalizes across 3D environments. Project page: https://mingrui-wu.github.io/worldtm/

**Key findings**

- **Finding**: WTM 在 ViewSuite 全部任务上平均得分 68.5%，比 ViewAgent 高 15.9 个百分点；在 ViewSuite IVP 上不做任务特定训练即达 56.8%，而任务训练的 ViewAgent 为 47.8%。
- **Inference**: 把「在哪个视角看到什么」当作可读写的记忆问题来做，能让新视角推断与反解位姿共用同一个 Reader，且测试时无需梯度或逐场景参数优化。
- **Recommendation**: 做跨视角空间记忆时可先试「预测引导的写入」：写入前先用记忆预测即将到来的观测，再用预测残差修正内容、用几何证据更新地址。

**Key figures**

*Framework - World Turing Machine (WTM). The Writer incorporates each observation into memory by updating Address and Content with geometric and visual evidence, respectively. The Reader queries the memo*

![World Turing Machine: Learning Read-Write Memory for 3D Worlds - framework](res/2612.00140_framework.png)

*Result - WTM diagram. At step t, when the observation It arrives, the Reader first queries Mt under condition ξt and predicts target features ˆYt. The Writer then uses the observation at time t and r*

![World Turing Machine: Learning Read-Write Memory for 3D Worlds - result](res/2612.00140_result.png)

**Why this ranks #5**: 把空间世界建模化为可读写的 Address-Content 记忆：测试时参数全冻结、不做逐场景优化，ScanNet 上留出视角特征预测优于所评估的新视角合成与前馈 3D 重建基线；ViewSuite 全部任务平均 68.5% 分，比 ViewAgent 高 15.9 个百分点，IVP 上无任务训练即达 56.8%（ViewAgent 47.8%）。

---

### 6. WM-TRUST: Beyond Perceptual Fidelity, Auditing World Model Trustworthiness and Causal Consistency

**arXiv**: [2612.00270](https://arxiv.org/abs/2612.00270) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, trustworthiness-audit, causal-consistency, adversarial-robustness, eight-dimensions, Middle East Technical University | **Categories**: cs.CV | **Pages**: 57

**Authors**: Tarık Buğra Akbaş; Sude Önder; Omer Burak Cinar; Yağmur Türkmen; Sinan Kalkan; Jiaee Cheong

**Affiliation**: Middle East Technical University; Bilkent University; Texas A&M University – College Station; Massachusetts Institute of Technology; Harvard University

**Abstract**

> Existing works attempting to evaluate world model trustworthiness chiefly do so from a robustness perspective. Furthermore, they are evaluated almost exclusively using performance-measures such as perceptual or consistency-based qualities. In this work, we introduce WM-TRUST to (1) systematically evaluate world model trustworthiness across eight dimensions: appearance fidelity, motion fidelity, robustness, privacy, hallucination, error propagation, fairness, and causality. Our audit spans high-stakes domains, surgery, driving and robotics, as well as simulated environments, covering both video-generative and causal world models (CWMs). We (2) propose measures to evaluate world model trustworthiness appropriate to its task and (3) further propose two strategies to improve world model trustworthiness. Our results show that causal mechanisms can improve prediction accuracy, adherence to environmental dynamics, and robustness in some settings, maintaining 93% two-step prediction accuracy in GridWorld under both clean and adversarial inputs, compared to below 30% for non-causal baselines under clean inputs and as low as 3.7% under attack. We further demonstrate that input denoising recovers 5.8 of the 8.9 object-recall points an encoder attack removes from a driving world model, and that steering its activations cuts low-motion videos from 14.7% to 0.7%. These findings highlight critical gaps between WM capabilities, deployment contexts, and evaluation practices, which can lead to misleading assessments of trustworthiness. Despite their promise, CWMs and mitigation strategies remain limited by the disentanglement of environmental factors in latent representations, motivating modular causal decompositions and localized latent-space interventions. Code and project page: https://github.com/yagmurtrkmn/WM-Trust and https://sudeonder.github.io/wm-trust/

**Key findings**

- **Finding**: 因果世界模型在 GridWorld 的干净与对抗输入下都维持 93% 的两步预测准确率，而非因果基线干净输入下低于 30%、受攻击时最低至 3.7%；输入去噪能挽回编码器攻击抹掉的 8.9 个目标召回点中的 5.8 点。
- **Inference**: 只用 PSNR、LPIPS、FVD 这类感知指标与时间一致性会掩盖世界模型在因果一致性、隐私、公平性等维度上的系统性差距，可信度必须分维度审计。
- **Recommendation**: 部署世界模型前先做对抗与因果一致性审计，并准备轻量兜底手段，如激活引导把低运动视频比例从 14.7% 压到 0.7%。

**Key figures**

*Framework - Overview of contributions. We (i) introduce two measures for evaluating world model trustworthiness beyond perceptual fidelity, (ii) systematically investigate generalization, causal consist*

![WM-TRUST: Beyond Perceptual Fidelity, Auditing World Model Trustworthiness and Causal Consistency - framework](res/2612.00270_framework.png)

*Result - WM-TRUST: Eight trust dimensions across four application domains. (1) Appearance fidelity compares a predicted driving scene with the recorded continuation. (2) Motion fidelity compares pred*

![WM-TRUST: Beyond Perceptual Fidelity, Auditing World Model Trustworthiness and Causal Consistency - result](res/2612.00270_result.png)

**Why this ranks #6**: 提出覆盖外观、运动、鲁棒性、隐私、幻觉、误差传播、公平性、因果性八个维度的世界模型可信度审计，覆盖手术、驾驶、机器人与仿真四域：因果模型在 GridWorld 干净与对抗输入下都保持 93% 两步预测准确率，非因果基线干净输入低于 30%、受攻击时低至 3.7%。

---

### 7. Contact-WAM: Unifying Geometry and Touch in World Action Models

**arXiv**: [2612.01086](https://arxiv.org/abs/2612.01086) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, visuotactile, world-action-model, mixture-of-transformers, ode-decoder, RoboForce | **Categories**: cs.CV, cs.RO | **Pages**: 18

**Authors**: Arman Akbari; Fan Zhang; Christopher Hazard; Haoming Li; Mahimana Bhatt; Cheng Fei; Yu Ding; Jian Zheng

**Affiliation**: RoboForce; Northeastern University; University of Houston; Arizona State University

**Abstract**

> World action models learn how the world responds to a robot's motion by generating future observations together with actions. Most of them, however, predict only future camera images, while contact-rich manipulation also depends on the 3D geometry needed to align parts and on contact that only touch reveals. We present Contact-WAM, a 10.5B-parameter unified world action model that jointly predicts the future appearance, 3D geometry, semantic features and touch of a scene together with actions. To give touch its own capacity, a tactile expert is connected to a shared transformer through a Mixture of Transformers, and touch remains an optional input. To train it at scale, we curate visuotactile demonstrations from open-source datasets through our filtering pipeline, mid-train Contact-WAM on 1,354 hours of multi-embodiment data, and continue training it on contact-rich data with diverse tactile sensors. To reduce the latency of generating actions, Contact-WAM is trained with an ODE decoder that generates each action chunk in a single forward pass, 4.3x faster than few-step flow decoding. With a single checkpoint for all tasks, Contact-WAM reaches 90.3% on UniVTAC and 77.1% on OpenViTac, outperforming prior methods that train a separate policy for each task. On UniVTAC, the ODE decoder also raises success over flow decoding of the same model from 82.2% to 90.3%. In the real world, Contact-WAM succeeds in 90% of USB and 80% of Ethernet insertions against 23% and 13% for $π_{0.5}$, and removing touch lowers its success to 30% and 27%.

**Key findings**

- **Finding**: Contact-WAM 用单一权重在 UniVTAC 达 90.3%、OpenViTac 达 77.1%；真实 USB 插接成功 90%（27/30）、以太网插接 80%（24/30），而 π0.5 分别为 23%（7/30）与 13%（4/30），去掉触觉输入后降到 30% 和 27%。
- **Inference**: 接触密集任务里决定成败的状态既不在 RGB 也不在深度里，把触觉单独放进一个 tactile expert 而不混进主干，既保住了视觉表征又提供了接触信息。
- **Recommendation**: 做接触丰富的世界动作模型时应把触觉设为可选输入并用 MoT 式独立 expert 隔离；同模型的 ODE 解码比少步流解码快 4.3 倍，成功率还从 82.2% 升到 90.3%。

**Key figures**

*Framework - Overview. Multi-embodiment visuotactile demonstrations (top left), curated by our filtering pipeline (bottom left), train Contact- WAM to predict future RGB, pointmap, DINO features and touc*

![Contact-WAM: Unifying Geometry and Touch in World Action Models - framework](res/2612.01086_framework.png)

*Result - Contact-WAM architecture. Each input is encoded by a frozen encoder or a learned projection, and every generated stream is noised at its own level σ. After five private layers per stream, th*

![Contact-WAM: Unifying Geometry and Touch in World Action Models - result](res/2612.01086_result.png)

**Why this ranks #7**: 10.5B 参数的统一世界动作模型，联合预测未来外观、3D 几何、语义特征与触觉；先用 1354 小时多本体数据中期训练、再用 88 小时接触数据后训练，单一权重在 UniVTAC 达 90.3%、OpenViTac 达 77.1%，真机 USB 插接 90%（27/30）对比 π0.5 的 23%（7/30）。

---

### 8. Imagine, Don't Narrate: The Generative Bottleneck in World Models of Interaction Dynamics

**arXiv**: [2612.01242](https://arxiv.org/abs/2612.01242) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, interaction-dynamics, representation-predictive, text-bottleneck, latent-forecast, Flybits Labs | **Categories**: cs.CL | **Pages**: 53

**Authors**: Daniel Platnick; Marjan Alirezaie; Hossein Rahnama

**Affiliation**: Flybits Labs, Creative AI Hub; Toronto Metropolitan University; MIT Media Lab

**Abstract**

> Modern AI agents can plan, reflect, reason, and act over long-horizon digital tasks. Even so, they cannot plan to steer a social interaction in real time. Doing so requires anticipating how latent factors like trust and resistance will evolve under the agent's actions, fast enough to plan within a conversational turn. Generative world models approach this by narrating possible futures, but autoregressive text generation is both too slow for real-time planning and fundamentally lossy. Representation-predictive methods can be superior, but are underexplored for interaction. We build LID-Bench, the first controlled testbed with oracle latent states for interaction dynamics, enabling systematic comparison of generative and representation-predictive world models against known dynamics. A bottleneck decomposition on three generative models spanning 124M-350M parameters reveals that all learn interaction dynamics internally, with text-rendering signal losses of 89-100% observed by horizon k=5. Our representation-predictive model (Social-JEPA, 125M params, 500K trainable) bypasses text entirely, forecasting latent dynamics 2.8-3.9x more accurately (R^2 = 0.128 vs. 0.033-0.045) while performing rollouts 1,059-2,314x faster--making real-time planning within conversational turn-taking latencies feasible.

**Key findings**

- **Finding**: 三个 124M-350M 的生成式模型内部都学到了交互动力学，但文本渲染在第 k=5 步就丢掉 89-100% 的信号；Social-JEPA（125M 参数、50 万可训练）把 R 方从 0.033-0.045 提到 0.128，预测准 2.8-3.9 倍，rollout 快 1059-2314 倍。
- **Inference**: 瓶颈在观测空间的文本通道而不在模型容量不足——把参数量放大 2.8 倍并不能补回被文本渲染丢掉的信号。
- **Recommendation**: 需要实时规划社会交互时应直接预测隐状态而不要先写文本再编码回去，同时给自建 benchmark 配上 oracle 隐状态，否则这类瓶颈无法被定位。

**Key figures**

*Framework - Interaction world models. The agent imagines how its actions would shift the person’s hidden state.*

![Imagine, Don't Narrate: The Generative Bottleneck in World Models of Interaction Dynamics - framework](res/2612.01242_framework.png)

*Result - One LID-Bench trajectory and the Social-JEPA components. The hidden state evolves under each action and time gap (Eq. 4). Descriptors of Zt+1 condition GPT-4o’s rendering of Yt+1. Social-JEP*

![Imagine, Don't Narrate: The Generative Bottleneck in World Models of Interaction Dynamics - result](res/2612.01242_result.png)

**Why this ranks #8**: 用带 oracle 隐状态的 LID-Bench 定位交互世界模型的瓶颈：对 124M-350M 的三个生成式模型做瓶颈分解，发现它们内部都学到动力学，但文本渲染在第 k=5 步就丢掉 89-100% 的信号；Social-JEPA 仅 125M 参数、50 万可训练，把 R 方从 0.033-0.045 提到 0.128，rollout 快 1059-2314 倍。

---

### 9. AeroOcc: Geometry-Aware 4D Occupancy Generation for Aerial World Modeling

**arXiv**: [2612.01672](https://arxiv.org/abs/2612.01672) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, aerial-occupancy, 4d-occupancy-generation, latent-diffusion, geometry-aware, Harbin Institute of Technology | **Categories**: cs.AI, cs.CV, cs.RO | **Pages**: 25

**Authors**: Jianqiang Xiao; Zhengyang Han; Xiang Deng; Zhekai Zhang; Changfeng Sun; Liqiang Nie

**Affiliation**: Harbin Institute of Technology, Shenzhen

**Abstract**

> Three-dimensional semantic occupancy provides a structured representation of scene geometry, free space, and unobserved regions, offering a promising foundation for unmanned aerial vehicle (UAV) motion planning. However, onboard sensors provide only partial observations, motivating generative models that learn the spatiotemporal distribution of aerial occupancy as a foundation for future predictive world models. Existing 4D occupancy generation methods target autonomous driving, whose planar motion and constrained viewpoints differ from aerial environments. To address this gap, we introduce AeroOcc, a benchmark and geometry-aware framework for unconditional aerial 4D semantic occupancy generation. AeroOcc contains 41,497 frames from 431 flight episodes across 11 simulated environments, represented as 64*64*32 semantic occupancy grids with explicit free and unknown states. To address the limitations of fixed HexPlane feature fusion under spatially heterogeneous aerial observations, we propose Geometry-Adaptive Explicit Spatial Synthesis (GA-ESS), which adaptively modulates spatial plane features to improve semantic occupancy reconstruction. To enhance geometric interactions during latent diffusion, we introduce a 4D Geometric Anchor that explicitly establishes correspondence among factorized plane tokens through shared space-time coordinates. A complementary Vertical-Motion Bridge models self-predicted vertical displacement without external motion conditions. Extensive experiments demonstrate a 4.07-percentage-point improvement in masked semantic reconstruction mIoU (59.80% to 63.87%) and a 38.1% reduction in generative FID (85.48 to 52.95) over a retrained baseline.

**Key findings**

- **Finding**: AeroOcc 含 431 段飞行、41,497 帧与 11 个仿真环境，GA-ESS 把掩码语义重建 mIoU 从 59.80% 提到 63.87%，生成式 FID 从 85.48 降到 52.95；4D 几何锚点只增加 0.96M 参数。
- **Inference**: 无人机与驾驶场景的核心差别在垂直运动：65.96% 的 16 帧窗口净垂直位移至少 1 米、约 20% 超过 4 米，四个高度带的占据比例最多相差 6.5 倍，平面化特征融合难以覆盖。
- **Recommendation**: 做无人机世界建模可沿用六平面分解加显式几何锚点建立跨时刻对应、再用自预测垂直位移桥补齐运动条件的结构，并沿用 16 帧序列与 64x64x32 网格的评测协议以便横向比较。

**Key figures**

*Framework - Overview of the AeroOcc benchmark. (a) Semantic occupancy aggregated from multi-view observations along UAV trajectories, in 3D and top-down views. (b) Diverse environments with ten semantic*

![AeroOcc: Geometry-Aware 4D Occupancy Generation for Aerial World Modeling - framework](res/2612.01672_framework.png)

*Result - AeroOcc benchmark construction and statistics. (1) Five-camera RGB-D and semantic observations collected along UAV flights. (2) Episode-level semantic voting into a world-aligned map. (3) Fr*

![AeroOcc: Geometry-Aware 4D Occupancy Generation for Aerial World Modeling - result](res/2612.01672_result.png)

**Why this ranks #9**: 面向无人机的无条件 4D 语义占据生成基准与方法：11 个环境、431 段飞行、41,497 帧，64x64x32 体素网格；GA-ESS 把掩码语义重建 mIoU 从 59.80% 提到 63.87%（+4.07 个百分点），生成式 FID 从 85.48 降到 52.95（降 38.1%），几何锚点仅增加 0.96M 参数。

---

### 10. Towards Self-Supervised, Generalizable and Decomposable 4D Driving Scene Reconstruction

**arXiv**: [2612.02742](https://arxiv.org/abs/2612.02742) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, 4d-reconstruction, self-supervised, instance-decomposition, multi-modal, Waabi | **Categories**: cs.CV | **Pages**: 23

**Authors**: James Tu; Anqi Joyce Yang; Jingkang Wang; Siva Manivasagam; Raquel Urtasun

**Affiliation**: Waabi; University of Toronto

**Abstract**

> Reconstructing high-fidelity and controllable digital twins from multi-modal sensory observations is a fundamental problem in physical AI applications. While existing per-scene optimization methods handle dynamic driving scenes well, they are slow to optimize, have artifacts at novel viewpoints, and require costly manual annotations for decomposing the scene into controllable instances. Self-supervised generalizable reconstruction methods enable faster and more scalable reconstructions by learning from large datasets, but existing approaches do not fully leverage multi-modal inputs (e.g., camera and LiDAR) and lack decomposition capabilities. To address these limitations, we propose STRIDE, a self-supervised, generalizable and decomposable 4D driving scene reconstruction method. By processing multi-modal sensory inputs in a common 3D space with a Point-Transformer, STRIDE efficiently discovers spatio-temporal correspondences necessary for accurate flow prediction. By incorporating latent instance tokens, STRIDE is the first to perform feed-forward reconstruction and learnable decomposition without manual annotations. Experiments on public driving datasets show STRIDE achieves state-of-the-art performance on recovering geometry, appearance, and 3D flow. Moreover, we demonstrate how learned decompositions can enable dynamic instance manipulation and controllable simulation. Project website is at https://waabi.ai/stride/.

**Key findings**

- **Finding**: STRIDE 在 Waymo Open Dataset 上全图 PSNR 23.16、SSIM 0.698、深度 RMSE 3.89，动态区三维端点误差 EPE3D 为 0.161，优于自监督 STORM 的 0.276 与只用 LiDAR 的 Flux4D-ff 的 0.246；PandaSet 插值 18.92 对 18.62、外推深度 MAE 1.74 对 2.62。
- **Inference**: 用 LiDAR 校准深度把像素抬升到 3D 再用 point transformer 建模，既补上了纯相机方法缺失的深度信息，又保住了 LiDAR 方法在稀疏区域的稳健性。
- **Recommendation**: 需要可编辑的动态场景时用可学习实例 token 替代 DBSCAN 后处理——本文 2D 实例精确率均值 53.40 略高于 DBSCAN 的 51.03，但完全免去逐场景调参与人工标注。

**Key figures**

*Result - Overview of STRIDE. Given multi-view images and LiDAR depths over T source timestamps, STRIDE predicts dense depths, sky masks and image features with a vision transformer. We then lift and*

![Towards Self-Supervised, Generalizable and Decomposable 4D Driving Scene Reconstruction - result](res/2612.02742_result.png)

**Why this ranks #10**: 自监督、可泛化、可分解的 4D 驾驶场景重建：Waymo 上全图 PSNR 23.16、SSIM 0.698、深度 RMSE 3.89，动态区三维端点误差 0.161，优于 STORM 的 0.276 与 Flux4D-ff 的 0.246；PandaSet 插值 18.92/0.444/1.54/0.131 对 Flux4D-ff 的 18.62/0.454/2.06/0.181，且无需人工标注即可学习分解。

---

### 11. To Imagine Is to Decide: Post-Training World-Action Models with Hierarchical Credit Assignment

**arXiv**: [2612.03011](https://arxiv.org/abs/2612.03011) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, world-action-model, hierarchical-credit-assignment, post-training, future-selection, Tsinghua University | **Categories**: cs.CV, cs.RO | **Pages**: 18

**Authors**: Shengyuan Wang; Honglin Zhang; Fengli Xu; Wei Wu; Chen Gao; Yong Li

**Affiliation**: Tsinghua University; Manifold AI

**Abstract**

> World-action models (WAMs) place a generative model of the future inside the policy: before acting, they imagine what will happen and then act under that imagination. This turns the world model from a predictor into a decision maker, and post-training has not yet followed this shift. We argue that to imagine is to decide: the generated future is a policy choice, so imagination should be trained by the task success it leads to. A future should be judged not only by how faithfully it predicts what will be seen, but by the success it enables for the current Actor, and post-training that adapts only the Actor leaves half of the policy untouched. We formalize a WAM as a two-step policy that first chooses a future and then acts under it, and cast post-training as hierarchical credit assignment across the two steps. The resulting procedure, WACA (World-Action Credit Assignment), values candidate futures by executing them from the same history, shifts the World toward futures that the current Actor turns into success while keeping it grounded in what that Actor actually causes, and then aligns the Actor to the futures the improved World produces. On RoboTwin2.0, WACA attains the highest mean success on four nominal tasks (70.0%, against 61.3% for the strongest of PPO, FPO and WAM-RL and 52.5% for Actor-only training), keeps its advantage over Actor-only training when each task is evaluated on 50 scenes, and generalizes to different WAMs and different datasets. Our analysis shows why the World must be trained as a decision maker: futures sampled from the same history are almost indistinguishable in appearance, yet where the outcome is still open their success rates differ by 21 percentage points (standard deviation), a difference that only execution reveals.

**Key findings**

- **Finding**: WACA 在 RoboTwin 2.0 四个名义任务上平均成功 70.0%，高于 PPO、FPO、WAM-RL 中最强的 61.3% 与只训 Actor 的 52.5%；从同一历史采样的未来在外观上几乎无法区分，成功率标准差却相差 21 个百分点。
- **Inference**: 世界动作模型里的「未来」其实是策略选择，只按外观训练世界模块等于扔掉了一半回报信号，必须靠执行介入才能把这份信用分配出来。
- **Recommendation**: 后训练世界动作模型时用「同一历史加共享噪声执行候选未来」为未来估值，再分别更新世界与动作两端，而不是只对动作生成器做强化学习。

**Key figures**

*Framework - The generated future is a policy choice. (a) From one observed history on hanging-mug, the World of a WAM samples four futures; the two shown look nearly identical. Executed to the end by th*

![To Imagine Is to Decide: Post-Training World-Action Models with Hierarchical Credit Assignment - framework](res/2612.03011_framework.png)

*Result - Hierarchical credit assignment in a WAM. (a) The advantage splits into the value of the future to the current Actor, AW , and of the action given that future, AA; each part learns from its o*

![To Imagine Is to Decide: Post-Training World-Action Models with Hierarchical Credit Assignment - result](res/2612.03011_result.png)

**Why this ranks #11**: 把世界动作模型的后训练重述为两级信用分配：RoboTwin 2.0 四个名义任务上平均成功率 70.0%，高于 PPO、FPO、WAM-RL 中最强的 61.3% 与只训 Actor 的 52.5%；论文同时量化了从同一历史采样的未来外观几乎无差别，成功率标准差却相差 21 个百分点，只有执行才能揭示。

---

### 12. RobotZero: Learning Embodiment-Agnostic Action-Contact World Modeling from Human Videos

**arXiv**: [2612.03019](https://arxiv.org/abs/2612.03019) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `world_model` | **Tags**: embodied, embodiment-agnostic, human-video-transfer, contact-prediction, visual-geometry-action, University of Maryland | **Categories**: cs.AI, cs.CV, cs.RO | **Pages**: 15

**Authors**: Jiayi Wu; Hadi Alzayer; Botao He; Zihao He; Cornelia Fermuller; Jia-Bin Huang; Furong Huang; Ruoshi Liu; Yiannis Aloimonos

**Affiliation**: University of Maryland, College Park

**Abstract**

> Robot world models often rely on embodiment-specific action interfaces and robot interaction data, so they transfer poorly across embodiments. Human egocentric videos often capture more diverse, flexible, and natural interactions than robot manipulation videos collected in controlled environments, and may therefore provide a particularly effective source of experience for world modeling. The key challenge is to bridge embodiments through a shared representation. A human is one embodiment among many. If observations, actions, and contact share one representation across bodies, human interactions alone could post-train a pretrained video model that transfers directly to diverse robot embodiments. We introduce RobotZero, a world model built on a pretrained video diffusion backbone. After post-training only on human egocentric interactions, RobotZero predicts action consequences and contact for grippers and dexterous hands, including humanoid platforms, without robot-specific parameter updates. Its embodiment-agnostic, dense action--contact representation has two parts. Visual Geometry Action (VGA) describes body motion through dense surface normals in the observing camera's frame, while Visual Contact Field (VCF) represents contact in the same camera frame without fixed finger or joint indexing. Given historical RGB, VGA, and the camera trajectory, RobotZero jointly predicts future RGB and contact. It reads VCF directly from video-token features, without additional contact tokens or historical contact input. Across five robot embodiments, RobotZero ranks first on 18 of 20 dataset--metric pairs for video fidelity and action following against recent world models. It also outperforms the respective state-of-the-art contact prediction methods on human and robot videos. VLM-based ranking of predicted candidate rollouts can further improve the success rate of offline rollout selection.

**Key findings**

- **Finding**: RobotZero 仅用人类第一人称视频后训练，就在 xArm6、Panda、xArm6+Allegro、G1、Vega-1 五种本体上取得 20 个数据集与指标组合中的 18 个第一，跨本体无需任何机器人特定参数更新，例外只有真实场景 FVD 与 Xp-Teleop 的 IoU 动作跟随。
- **Inference**: 跨本体之所以成立，是因为动作与接触都被写成本体无关的稠密表示（相机系下的表面法向 VGA 与无手指索引的接触场 VCF），人机视频因此落进同一个条件预测问题。
- **Recommendation**: 想复用人类视频训练机器人世界模型时，应先把动作表示成相机坐标系下的稠密表面法向、接触表示成无固定手指或关节索引的接触场，否则跨本体迁移会卡在接口定义上。

**Key figures**

*Framework - Human-only adaptation, direct robot inference. Left: conditioned on human motion encoded as Visual Geometry Action (VGA), the model adapts under supervision from aligned human video and cont*

![RobotZero: Learning Embodiment-Agnostic Action-Contact World Modeling from Human Videos - framework](res/2612.03019_framework.png)

*Result - RobotZero overview. (a) Human-only adaptation uses historical RGB together with historical and future VGA and camera poses. Solid/dashed strokes denote history/future. Future RGB and contact*

![RobotZero: Learning Embodiment-Agnostic Action-Contact World Modeling from Human Videos - result](res/2612.03019_result.png)

**Why this ranks #12**: 只用人类第一人称视频后训练预训练视频扩散骨干，即可在五种机器人本体上预测动作后果与接触而不做任何机器人特定参数更新：xArm6、Panda、xArm6+Allegro、G1、Vega-1 上取得 20 个数据集与指标组合中的 18 个第一，视频保真度与动作跟随均优于近期世界模型。

---

## 具身智能与机器人学习 · `embodied_ai` (8 papers)

8 篇先修评测再谈提升。Elo_Unified_Scale 把 44 个策略、212 个测试用例、395,092 次试验映射到同一条 Elo 尺度，预测隐藏 benchmark 平均分的误差为 6.8 分而按任务平均是 11.9 分，最好策略约为 RT-1 的 18 倍、能力每 8.5 个月翻一番，而 benchmark 难度每年涨约 8.5 倍；Controlled_VLA_Diagnostics 证明同一模型换初始状态与执行视界就能差出 67.3 个百分点。数据与合成：SimScale 靠代理闭环把一次人类示范扩成 300 多小时数据、零样本真机成功率超 96%，RoMA 把环境池从 100 扩到 5000 后 LIBERO-Pro 成功率从 11.07% 升到 56.07%。

### 13. How Much Has Embodied AI Progressed? A Meta-Analysis on Robot Manipulation Benchmarks vs. VLA, WAM, and LLM Agents

**arXiv**: [2611.37509](https://arxiv.org/abs/2611.37509) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, elo-scale, benchmark-meta-analysis, policy-capability, benchmark-saturation, Advanced Robotics Centre | **Categories**: cs.RO | **Pages**: 29

**Authors**: Gang Yang; Nigel Jian Wei Goh; Shuo Sun; Christina Dao Wen Lee; Xinru Wang; Alok Prakash; Chee Leong Teo; Marcelo H. Ang; Thomas W. Malone

**Affiliation**: Advanced Robotics Centre, National University of Singapore; Mens, Manus and Machina (M3S), Singapore-MIT Alliance for Research and Technology (SMART); MIT Center for Collective Intelligence, Massachusetts Institute of Technology; Sloan School of Management, Massachusetts Institute of Technology

**Abstract**

> Robot manipulation policies, from vision-language-action models (VLAs) and world-action models (WAMs) to, most recently, large language model (LLM) agents, now improve within months. However, each benchmark separates them only over a narrow range: older benchmarks saturate, while on newer ones most policies score in the single digits, so policies evaluated on different benchmarks cannot be compared and the pace of progress cannot be measured. We place policy capabilities and task difficulties from different benchmarks on one Elo scale, linking the benchmarks through the policies they share, as test linking does for exams in educational measurement; on this scale, a policy's odds of success on a task are the ratio of its capability to the task's difficulty. Applied to 44 policies released between December 2022 and October 2026 on LIBERO, SimplerEnv, RoboTwin 2.0 and RoboDojo (212 test cases, 395,092 trials), the scale predicts a policy's results on a benchmark hidden from the fit with an error of 6.8 points in mean score, against 11.9 for the per-task average. On this unified scale, today's best policy is about 18 times as capable as RT-1. On average, policy capability doubled every 8.5 months, and since June 2026 the best policy has improved about ten times as fast as before. Meanwhile, the difficulty of new benchmarks grew about 8.5-fold a year (95% CI: 2-36): the median task of today's hardest benchmark, RoboDojo, is about 1,200 times as difficult as LIBERO's. Benchmarks that were hard at release saturated 7 to 21 months later, and every benchmark except RoboDojo is already saturated. If the pace since June 2026 holds, the best policy will saturate RoboDojo around September 2027, and the tasks that remain hard, open-ended tasks in randomized scenes, are where the next benchmark should build.

**Key findings**

- **Finding**: 44 个策略在 212 个测试用例、395,092 次试验上被统一到一条 Elo 尺度后，对隐藏 benchmark 的平均分预测误差为 6.8 分，而按任务平均是 11.9 分；当前最好策略约为 RT-1 的 18 倍。
- **Inference**: 策略能力大约每 8.5 个月翻一番，而新 benchmark 难度每年涨约 8.5 倍（95% CI 2-36），难度的涨速快过能力的涨速，因此除 RoboDojo 外的 benchmark 都在 7-21 个月内饱和。
- **Recommendation**: 跨 benchmark 比较机器人策略必须换算到统一能力尺度，否则不同榜单上的数字不可比；按 2026 年 6 月以来的速度，最佳策略预计在 2027 年 9 月左右刷穿 RoboDojo。

**Key figures**

*Framework - Policy capability and benchmark difficulty on a common Elo scale, 2022–2026. Robot policies have improved about ten*

![How Much Has Embodied AI Progressed? A Meta-Analysis on Robot Manipulation Benchmarks vs. VLA, WAM, and LLM Agents - framework](res/2611.37509_framework.png)

*Result - Predicted against observed scores on benchmarks*

![How Much Has Embodied AI Progressed? A Meta-Analysis on Robot Manipulation Benchmarks vs. VLA, WAM, and LLM Agents - result](res/2611.37509_result.png)

**Why this ranks #13**: 把 LIBERO、SimplerEnv、RoboTwin 2.0、RoboDojo 的 44 个策略、212 个测试用例、395,092 次试验映射到同一条 Elo 尺度，预测隐藏 benchmark 平均分的误差为 6.8 分而按任务平均为 11.9 分；最好策略约为 RT-1 的 18 倍，能力每 8.5 个月翻一番，benchmark 难度每年涨约 8.5 倍（95% CI 2-36）。

---

### 14. Success Rates Are Not Model Properties: Controlled Diagnostics for VLA Evaluation

**arXiv**: [2611.38676](https://arxiv.org/abs/2611.38676) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, evaluation-diagnostics, initial-state-shift, instruction-sensitivity, action-horizon, National Institute of Advanced Industrial | **Categories**: cs.AI, cs.CV, cs.LG, cs.RO, cs.SE | **Pages**: 36

**Authors**: Kohsuke Ide; Hiroki Nishizawa; Ryousuke Yamada; Yue Qiu; Yoshihiro Fukuhara; Hirokatsu Kataoka; Yutaka Satoh

**Affiliation**: National Institute of Advanced Industrial Science and Technology (AIST); University of Tsukuba; Waseda University; Fundamental AI Lab, University of Technology Nuremberg; CADDi

**Abstract**

> Success rates on standard manipulation benchmarks are the primary evidence for comparing vision-language-action (VLA) models. But a success rate is not a model property: it is measured under conditions fixed by the benchmark or by the configuration distributed with the model. We show that three of these conditions, changed with the model fixed, move success by amounts that are large for some models and small for others. The three are (1) which initial states are tested, (2) what instruction the model receives, and (3) how many predicted actions it executes between observations (the execution horizon). (1) For initial states, X-VLA and $π_{0.5}$ both succeed on about 98% of LIBERO-Object's standard initial states at the same execution horizon, but on 22.1% and 89.5% of placements outside these states on which a separate VLA model succeeds at a high rate. After task-specific fine-tuning of $π_{0.5}$, success on the same placements falls by more than the standard score changes, for every recipe we tested. (2) For the instruction, removing the parameters that LIBERO-Plus appends to most instructions raises the success of the two SmolVLA models by up to 51.7 percentage points and changes that of the other eight models by at most 8.2 points. For these two models, the delivered text, not just the scene, drives success. (3) For execution, a horizon of ten instead of each model's default raises the standard score of five of the six models on LIBERO, while in SimplerEnv each tested configuration performs worst at its shortest horizon. Because models respond differently, these conditions move the margins between models and sometimes reverse which model scores higher, so a comparison made under one setting does not necessarily hold under another. We give an evaluation procedure that reports each model's response to these conditions and states when a comparison holds.

**Key findings**

- **Finding**: 同一执行视界下 X-VLA 与 π0.5 在 LIBERO-Object 标准初始状态上都约有 98% 成功率，但换到参考模型同样能高成功率完成的平移摆放上只剩 22.1% 和 89.5%，两模型相差 67.3 个百分点。
- **Inference**: 同一「标准分数」的两个模型在其他摆放下的真实能力可以差出数十点，说明成功率先是评测条件的函数，跨条件比较甚至会反转模型排名。
- **Recommendation**: 汇报 VLA 成绩时必须同时给出初始状态覆盖、指令文本与执行视界三项诊断，并注意 LIBERO-Object 10 个任务中有 6 个的目标物在 50 个标准初始状态里从未移动。

**Key figures**

*Framework - Three evaluation choices, and what a controlled change of each reveals. Schematic: (a) compares a model before and after fine-tuning; (b) and (c) change one condition of a fixed model.*

![Success Rates Are Not Model Properties: Controlled Diagnostics for VLA Evaluation - framework](res/2611.38676_framework.png)

*Result - At default settings, every model scores lower on reference-selected conditions. Each point is one LIBERO-Object task and black points are suite means, at each model’s default horizon.*

![Success Rates Are Not Model Properties: Controlled Diagnostics for VLA Evaluation - result](res/2611.38676_result.png)

**Why this ranks #14**: 证明成功率不是模型属性：固定模型只改评测条件即可大幅移动结论——X-VLA 与 π0.5 在 LIBERO-Object 标准初始状态上都约 98%，但换到参考模型也能高成功率的平移摆放只剩 22.1% 与 89.5%，相差 67.3 个百分点；去掉 LIBERO-Plus 追加的参数还能让两个 SmolVLA 涨最多 51.7 个百分点。

---

### 15. SimScale: Agentic Simulation Data Scaling for Sim-to-Real Policy Learning

**arXiv**: [2611.41502](https://arxiv.org/abs/2611.41502) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, agentic-asset-generation, procedural-generator, data-scaling, zero-shot-transfer, UT Austin | **Categories**: cs.RO | **Pages**: 33

**Authors**: Tianyuan Dai; Kevin Lin; Yunfan Jiang; Minghuan Liu; Junhong Xu; Justin Tran; Benjamin Nguyen; Yingrui Huang; Linxi "Jim" Fan; Ajay Mandlekar; Yuke Zhu

**Affiliation**: UT Austin; NVIDIA

**Abstract**

> Simulation offers a scalable source of robot training data, but constructing diverse, physically plausible assets and generating demonstrations across their different geometries remain two major bottlenecks. We introduce SimScale, an agentic synthetic data generation framework for policy generalization across diverse object geometries. Given a short description of an object category, SimScale searches diverse internet images and distills their shared structures and geometric variations into a category-level procedural generator. The generator is iteratively revised until it passes independent reviews for category coverage and geometric validity, yielding diverse, physically plausible, and simulation-ready assets. Given one human demonstration in simulation, SimScale adapts it across the diverse geometric variations, scaling it into thousands of trajectories across geometries and poses. RGB visuomotor policies trained on this data transfer zero-shot to diverse real-world objects. Across more than 5,000 real-robot trials spanning three bimanual manipulation tasks and two policy architectures, SimScale outperforms policies trained on real-world demonstrations and on simulation data from existing asset libraries, real-to-sim methods, and agentic asset generation methods, by approximately 30% on average over the strongest baseline. Scaling SimScale data steadily improves real-world policy performance to more than 96% in all three tasks without any real-world data, from 10 to 160 assets and from 1,000 to 16,000 trajectories per task, totaling over 300 hours of data automatically generated from one human demonstration per task. Additional results are at simscale-agentic.github.io.

**Key findings**

- **Finding**: SimScale 从一次人类示范扩出每任务 10-160 个资产、1000-16000 条轨迹、超过 300 小时数据，训出的 RGB 视觉运动策略在三个双臂任务零样本真机成功率均超 96%，在超过 5000 次真机试验中比最强基线平均高约 30%。
- **Inference**: sim-to-real 的瓶颈主要在资产覆盖度与几何有效性，因此把「生成器作者、覆盖评论代理、几何校验代理」做成闭环，比一次性生成一个漂亮原型更能挡住物理上不合理的资产。
- **Recommendation**: 做几何泛化时优先搭「类别级程序化生成器加独立校验代理」的闭环，再配合位姿增广把源示范铺开到不同几何，最后才谈真机数据的配比。

**Key figures**

*Framework - SimScale Overview. SimScale scales up simulation data from one human demonstration in simulation by automatically defining diverse, physically plausible assets and generating demonstrations ac*

![SimScale: Agentic Simulation Data Scaling for Sim-to-Real Policy Learning - framework](res/2611.41502_framework.png)

*Result - SimScale Method. SimScale scales one human demonstration into demonstrations on diverse and physically plausible assets with two agentic engines. (a) In AssetEngine, the Generator Author defin*

![SimScale: Agentic Simulation Data Scaling for Sim-to-Real Policy Learning - result](res/2611.41502_result.png)

**Why this ranks #15**: 以「每任务一次人类示范」为起点自动扩出类别级程序化生成器与跨几何演示：资产 10 扩到 160 个、轨迹每任务 1000 扩到 16000 条、累计超过 300 小时；由此训练的 RGB 视觉运动策略在三个双臂任务上零样本真机成功率均超过 96%，超过 5000 次真机试验中最强基线平均约 30%。

---

### 16. RoMA: VLM as Universal Robot Policy via Environment Scaling

**arXiv**: [2611.41797](https://arxiv.org/abs/2611.41797) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, vlm-as-policy, environment-synthesis, zero-shot-transfer, closed-loop-reasoning, S-Lab | **Categories**: cs.CV, cs.RO | **Pages**: 26

**Authors**: Siyuan Hu; Haiwen Diao; Kairui Hu; Weichen Fan; Ziwei Liu

**Affiliation**: S-Lab, Nanyang Technological University

**Abstract**

> Everyday world knowledge, coding, 2D grounding, and mathematics already give vision-language models (VLMs) the capabilities to model 3D physical scenes in code and infer 3D geometry from RGB images. We introduce RoMA, showing that VLMs can turn these native capabilities into both an agentic world model and an end-to-end robot policy. (i) VLM as agentic world model: a VLM coding agent synthesizes 5,000 executable simulation environments, each with an automatically verified success check, enabling RoMA-27B to train with zero external robot data or human demonstrations. (ii) VLM as robot policy: post-training Qwen3.8-27B inside these environments activates closed-loop physical reasoning, combining native 2D grounding, calibrated math over numerical camera and robot inputs, and iterative feedback to plan primitive actions without external perception tools while preserving multimodal and mathematical reasoning on seven benchmarks. (iii) Zero-shot transfer: RoMA-27B transfers directly to unseen simulators, hardware setups, and the real world. Scaling the pool from 100 to 5,000 environments lifts LIBERO-Pro success from 11.07% to 56.07%, with Spatial reaching 70.8% and surpassing policies trained directly with RL on LIBERO. On RoboLab-120, RoMA-27B achieves the highest overall success at 39.3% and a 53.0 Score, outperforming both DROID-trained policies and Isaac Sim RL models. In the real world, it achieves 76.7% success across 30 trials on high-precision tasks including tight-clearance insertion, upright stacking, and multi-stage manipulation. These results show that VLMs can both model physical worlds and act zero-shot via environment scaling, offering a direct path toward universal robot policies.

**Key findings**

- **Finding**: 环境池从 100 个扩到 5000 个后，RoMA-27B 在 LIBERO-Pro 上成功率从 11.07% 升到 56.07%、Spatial 达 70.8%；RoboLab-120 上取得最高整体成功率 39.3% 与 53.0 进度分，真机 30 次试验成功 76.7%（23/30）。
- **Inference**: 同一个程序化成功判据既能筛掉不合格环境、又能过滤用于微调的轨迹、还能充当强化学习的二值奖励，因此环境合成本身就是一种规模化的经验获取方式。
- **Recommendation**: 缺少机器人数据时可以先让 VLM 编码代理批量生成带成功判据的仿真任务并在里面后训练策略，再零样本迁移到未见过的仿真器、硬件配置与真机。

**Key figures**

*Framework - Overview of RoMA. Starting from a general VLM’s native world knowledge, coding, 2D grounding, and mathematics, RoMA pairs a VLM coding agent that synthesizes 5,000 verifiable SAPIEN environme*

![RoMA: VLM as Universal Robot Policy via Environment Scaling - framework](res/2611.41797_framework.png)

*Result - A VLM synthesizes the worlds RoMA-27B trains in, and RoMA-27B then acts zero-shot in worlds it has never seen. (1) A coding agent synthesizes SAPIEN tasks whose check() graders verify worlds,*

![RoMA: VLM as Universal Robot Policy via Environment Scaling - result](res/2611.41797_result.png)

**Why this ranks #16**: 让 VLM 既是智能体世界模型又是机器人策略：编码代理合成 5000 个带自动成功判据的 SAPIEN 环境并解出 6835 条轨迹用于 SFT，环境池从 100 扩到 5000 后 LIBERO-Pro 成功率从 11.07% 升到 56.07%、Spatial 达 70.8%，RoboLab-120 拿到 39.3% 与 53.0 分，真机 30 次试验成功 76.7%。

---

### 17. LongContextVLA: Scaling Robot Memory to Hundreds of Images via Reasoning

**arXiv**: [2612.03534](https://arxiv.org/abs/2612.03534) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, long-context, visual-memory, cached-inference, reasoning-supervision, Stanford University | **Categories**: cs.RO | **Pages**: 24

**Authors**: Ji Woong Kim; Ke Wang; Ajay Sridhar; Aneesh Muppidi; Marcel Torne; Chelsea Finn

**Affiliation**: Stanford University

**Abstract**

> Many robot tasks require long-horizon memory, yet most vision-language-action (VLA) models condition only on current observations or a small set of past frames. We present LongContextVLA, a VLA model that reasons over hundreds of past images while maintaining real-time inference speed. Built on Qwen3.5-4B, LongContextVLA combines dense visual history with reasoning supervision that explicitly teaches the policy to interpret past events before generating actions. To reduce inference latency, we reuse cached visual features and model states, decode reasoning in parallel, and predict action tokens in groups. In real-robot shell-game and drawer put-away tasks, LongContextVLA generalizes to unseen shuffle sequences and drawer configurations, achieving an average success rate of 74.4%, compared with 44.4% for the strongest competing baseline. Ablation experiments show a 23.3-percentage-point improvement over training with subtask supervision alone. Separate latency evaluations measure inference times of 381 ms at 258k visual tokens (3.6k images) and 824 ms at one million tokens (13.9k images) on a single H100 GPU. Finally, we show that the memory context can support visual prompting, allowing the robot to infer sorting rules directly from human demonstration videos. Together, our results show that VLAs can reason over long, dense visual histories while maintaining real-time inference speed. Our project website is here: https://jwbkim.github.io/longcontextvla/

**Key findings**

- **Finding**: LongContextVLA 在真实机器人的套娃找物与抽屉归位任务上平均成功率 74.4%，最强对比基线为 44.4%；单张 H100 上 258k 视觉 token 推理 381 毫秒、100 万 token（13.9k 张图）耗时 824 毫秒。
- **Inference**: 机器人长视觉上下文之所以可行，靠的是缓存历史视觉特征只编码新观测、并把推理与动作并行解码，否则算力开销会直接压垮实时性要求。
- **Recommendation**: 训练长记忆 VLA 时必须显式加入推理监督，仅用子任务监督会损失 23.3 个百分点；同一套记忆上下文还能支持照着人类视频学规则这类视觉提示玩法。

**Key figures**

*Framework - LongContextVLA overview. LongContextVLA is a vision-language-action model that reasons over hundreds of images in real time. The model supports up to one million visual tokens (13.9k images)*

![LongContextVLA: Scaling Robot Memory to Hundreds of Images via Reasoning - framework](res/2612.03534_framework.png)

*Result - Architecture of LongContextVLA. The model receives a history of top-down images from the start of the episode, together with the current wrist images, task instruction, and robot state. Only*

![LongContextVLA: Scaling Robot Memory to Hundreds of Images via Reasoning - result](res/2612.03534_result.png)

**Why this ranks #17**: 基于 Qwen3.5-4B 的长上下文 VLA，在单张 H100 上支持最多 100 万视觉 token（13.9k 张图）、推理 824 毫秒，25.8 万 token（3.6k 张图）为 381 毫秒；三个记忆密集任务平均成功率 74.4%，最强对比基线 44.4%，仅用子任务监督会损失 23.3 个百分点。

---

### 18. MetricBridge: Metric State Readout from a Frozen Embodied Model for Multi-Embodiment Manipulation

**arXiv**: [2612.03290](https://arxiv.org/abs/2612.03290) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, metric-state, frozen-backbone, multi-embodiment, state-readout, Tsinghua University | **Categories**: cs.AI, cs.RO | **Pages**: 16

**Authors**: Xiwen Chen; Zelin Li; Zhiruo Zhou; Yinghao Wang; Xiaojun Zhu; Houde Liu

**Affiliation**: Tsinghua University; Shanghai Jiao Tong University; Wuhan University of Technology; Harbin Institute of Technology

**Abstract**

> Robot manipulation depends on metric state: object and end-effector positions and orientations in physical units. Vision-language-action models encode this information in latent features, making state errors difficult to measure or link to failures. We present MetricBridge, the first metric state interface between a frozen embodied vision-language model and a shared multi-embodiment policy. A lightweight readout head estimates state from the frozen model's features. A dynamics prediction module, learned autonomously from positions, provides controller states unavailable from images. A shared policy converts these states into short action sequences (action chunks) for three robot types. With only 17M trainable parameters (0.4% of the frozen 4B backbone), checkpoints trained with the same setup cover four benchmark suites under official protocols. Replacing state estimates with ground truth one component at a time links the WidowX performance loss to the grasped object's pose. MetricBridge achieves state-of-the-art success on WidowX (77.8%) and Google Robot Variant Aggregation (75.9%) among simulator-trained methods that use no reinforcement learning or test-time search, matching or exceeding several recent systems fine-tuned on real-robot data. Without training on perturbed data, it reaches 55.2% on the LIBERO-Plus robot-initial-state tests, well above the highest official leaderboard score. On a real robot arm, initializing from simulation-trained weights raises success from 57.6% to 78.8% compared with training from scratch across five tasks, bridging the sim-to-real gap and generalizing to a task absent from simulation.

**Key findings**

- **Finding**: MetricBridge 仅训练 1700 万参数（占冻结 4B 主干的 0.4%），在 WidowX 上达 77.8%、Google Robot 变体聚合 75.9%，LIBERO-Plus 机器人初始状态测试在未做扰动训练下为 55.2%，真机五个任务从 57.6% 提升到 78.8%。
- **Inference**: 只有把状态从潜特征里显式读出来并允许逐项替换，才能定位误差来自被抓物体的位姿还是控制器漂移——论文记录到某次失败里控制器目标与末端执行器偏差高达 1.95 m。
- **Recommendation**: 做端到端 VLA 诊断时应先加一个轻量度量状态读出头并把各分量逐一换成真值，这比单纯调离线 loss 更容易把失败归因到具体环节。

**Key figures**

*Framework - MetricBridge overview. (a) A readout head estimates states in physical units from frozen model features. A dynamics prediction module provides controller states unavailable from images, and*

![MetricBridge: Metric State Readout from a Frozen Embodied Model for Multi-Embodiment Manipulation - framework](res/2612.03290_framework.png)

*Result - Distance between the controller target and the tool center point (TCP), measured in world coordinates. (a) Distance over control steps (mean and interquartile range). (b) Top: an earlier pol*

![MetricBridge: Metric State Readout from a Frozen Embodied Model for Multi-Embodiment Manipulation - result](res/2612.03290_result.png)

**Why this ranks #18**: 首个冻结具身大模型与多本体策略之间的度量状态接口：只训练 1700 万参数（占冻结 4B 主干的 0.4%），一套配置覆盖四个 benchmark 套件，WidowX 达 77.8%、Google Robot 变体聚合 75.9%，真机上把成功率从 57.6% 提到 78.8%，未做扰动训练时 LIBERO-Plus 初始状态测试也有 55.2%。

---

### 19. Beyond Text Coordinates: A Dorsal Pathway for Vision-Language-Action Models

**arXiv**: [2612.03325](https://arxiv.org/abs/2612.03325) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, typed-spatial-tokens, flow-matching, grounding, inspectable-interface, SIGS | **Categories**: cs.RO | **Pages**: 19

**Authors**: Xiwen Chen; Zelin Li; Zhiruo Zhou; Chenwei Wang; Huiming Chen; Xiaojun Zhu; Houde Liu

**Affiliation**: SIGS, Tsinghua University; Shanghai Jiao Tong University; Wuhan University of Technology; Spring Fall Technologies; City University of Hong Kong

**Abstract**

> Physical AI needs models that turn language into precise physical action. Yet embodied vision-language models and vision-language-action (VLA) models often express spatial grounding as autoregressive text coordinates, which must be generated number by number and parsed back into pixels, or as opaque action tokens, which hide the spatial rationale from inspection. We present a vision-language-action model built around a dorsal pathway that reads geometry directly from the hidden states of a frozen embodied vision-language backbone, which keeps the ventral role of recognizing and reasoning. Lightweight typed heads emit normalized points, object-functional grounding (OFG) heatmaps, and visual trace grounding (VTG) waypoints, and a flow-matching action expert conditioned on them produces robot actions. The expert receives no text, so language reaches control only as geometry, and every instruction-dependent decision must pass through an inspectable spatial interface. Removing the typed tokens at test time cuts success by 25.0-44.1 points across the three benchmarks, and an expert trained without them falls from 80.8% to 9.0% on LIBERO-Goal. Under official evaluation protocols, our model achieves SOTA performance on SimplerEnv WidowX (78.1%) among the compared systems, without reinforcement learning or test-time search, and reaches 73.9% on Google Robot and 86.3% on LIBERO; the typed readouts are 6.68-6.90$\times$ faster than text-coordinate decoding. On a physical pick-place task, our model surpasses a $π_{0.5}$ policy trained separately with the same method and data, 80.7% vs. 52.7%. These results establish a dorsal pathway of typed spatial tokens as an efficient, inspectable bridge from language reasoning to physical action.

**Key findings**

- **Finding**: 测试时移除类型化空间 token 使三个 benchmark 的成功率下降 25.0-44.1 个百分点；不使用它们训练的动作专家在 LIBERO-Goal 上从 80.8% 掉到 9.0%，而类型化读出比文本坐标解码快 6.68-6.90 倍。
- **Inference**: 把「点、功能区域、视觉轨迹」当作分类型的接口预测而非序列化文本，既减少了逐位生成数字带来的失败面，也让空间依据可以被直接检查。
- **Recommendation**: 需要可审计的 VLA 空间依据时可先做点、热图、航点三类轻量头再接流匹配动作专家；该文在 SimplerEnv WidowX 达 78.1%、Google Robot 73.9%、LIBERO 86.3%，全程不用强化学习与测试时搜索。

**Key figures**

*Framework - Architecture overview. A frozen Embodied-R1 backbone with Pointing, OFG, and VTG heads emits typed spatial tokens; a flow-matching action expert conditioned on these tokens, without any text*

![Beyond Text Coordinates: A Dorsal Pathway for Vision-Language-Action Models - framework](res/2612.03325_framework.png)

*Result - separates two interface failures observed in rep- resentative simulator cases: text generation can fail before producing valid geometry, and a syntactically valid coordi- nate can still be sp*

![Beyond Text Coordinates: A Dorsal Pathway for Vision-Language-Action Models - result](res/2612.03325_result.png)

**Why this ranks #19**: 把空间定位改写成类型化接口预测：冻结具身视觉语言主干上的轻量头输出归一化点、OFG 热图与 VTG 航点，由流匹配动作专家转成动作且不接收文本；去掉这些 token 使三个 benchmark 成功率下降 25.0-44.1 个百分点，而类型化读出比文本坐标解码快 6.68-6.90 倍。

---

### 20. Praxis-1: From Video Pretraining to Robot Control

**arXiv**: [2612.04352](https://arxiv.org/abs/2612.04352) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `embodied_ai` | **Tags**: embodied, world-action-model, mixture-of-experts, video-pretraining, chunk-causal, Runway | **Categories**: cs.RO | **Pages**: 47

**Authors**: Aarush Gupta; Anastasis Germanidis; Andy Chen; Anton Pankratov; Áron Filkey; Baptiste Bellot-Gurlet; Cindy Wang; Cole Garry; Daniel Mendelevitch; Ethan Rosenthal; Georgy Savva; Hui Zhang

**Affiliation**: Runway

**Abstract**

> Praxis-1 is a visuomotor policy built on a 27B-parameter mixture-of-experts video foundation model. A small action expert reads the video backbone while both denoise the next chunk of video and actions, so the actions are conditioned on the future the model imagines. To locate the remaining error, we compare actions read off the true future with actions read off the imagined one on held-out DROID windows. The error is about five times larger with the imagined future, so most of it comes from predicting the future, not from turning it into actions, which points to better video prediction as the source of the next gains. Fine-tunes from later checkpoints of one mid-training run tend to score higher in closed-loop simulation, on a robot seen in mid-training and on one never seen. For the DROID and YAM checkpoints, two joint denoising steps are enough for real-time control on a single GPU. Fine-tuned on DROID, Praxis-1 is the top world action model and the top open-source robot foundation model on NVIDIA's RoboLab-120 leaderboard at the time we published the weights, and it adapts to new robots with a short fine-tune. We release four checkpoints and the code to run, serve, simulate and fine-tune them under the Apache 2.0 license.

**Key findings**

- **Finding**: 在留出的 DROID 窗口上，用想象出来的未来读出的动作误差约为用真实未来读出动作的 5 倍；27B 混合专家主干每 token 只激活 2.8B 参数，两步联合去噪即足以在单 GPU 上实时控制，29 分钟数据就能让模型学会新机器人的任务。
- **Inference**: 视频预训练的世界动作模型若要继续提升，算力应该压在未来预测质量上，而不是继续打磨把未来变成动作的那一步。
- **Recommendation**: 复用这条路线时应优先准备高质量机器人视频并保留少量联合去噪步数以守住实时性；该模型在 RT-1 数据上微调后 SimplerEnv 达 80.0%，而 FLUX 3 Action 为 39.7%。

**Key figures**

*Framework - Praxis-1 predicts the next chunk of video and the next chunk of actions from one shared representation. The backbone is a DDT-*

![Praxis-1: From Video Pretraining to Robot Control - framework](res/2612.04352_framework.png)

*Result - One rule set, four masks, against the base model’s full attention. Each panel is evaluated with the released mask builders on a*

![Praxis-1: From Video Pretraining to Robot Control - result](res/2612.04352_result.png)

**Why this ranks #20**: 以 27B 混合专家视频基础模型（每 token 激活 2.8B 参数）为骨干，动作专家与视频、动作联合去噪；在留出的 DROID 窗口上「想象未来」读出的动作误差约为「真实未来」的 5 倍，说明瓶颈在视频预测端；仅两步联合去噪即可单 GPU 实时控制，29 分钟数据即可适配新机器人。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- world_embodied axis final count: 20
- Wild-cards in this axis: 0
- Figure assets: 2026-12-03/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-03_world_embodied_entry.md`.
