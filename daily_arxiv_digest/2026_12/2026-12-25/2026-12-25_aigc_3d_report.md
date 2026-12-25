# Mine Arxiv Daily Digest - 2026-12-25 (AIGC 生成 / 编辑 / 3D 重建 Axis, 21 papers)

**Generated**: 2026-12-25 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-24 (announced 2026-12-24 01:00 UTC)

**Batch window**: 2026-12-19T19:00:00Z .. 2026-12-24T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: aigc_3d (21 papers, base 30, cap 35)

**Directions**: aigc_generation (8), aigc_editing (4), recon_3d (9)

**Selection**: 21 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 图像 / 视频 / 3D / 4D 内容的生成与编辑，以及从观测中恢复几何的 3D 重建

**Wild-card**: 0 篇 —— aigc_generation 90 篇、aigc_editing 27 篇、recon_3d 94 篇够格候选，合计 211 篇并不短缺，但 rel≥8 只有 24 篇、本轴按弹性配额拿到 21 个席位；缺的 9 个名额让给其他轴，没有启用补位名额。

本轴 21 篇 vs 基准 30，缺 9 个名额：aigc_generation 8 篇（基准 18，缺 10）、aigc_editing 4 篇（基准 5，缺 1）、recon_3d 9 篇（基准 7，超 2）。本轴 rel≥9 共 0 篇；够格候选 211 篇（90+27+94）、rel≥8 共 24 篇，入选 21 篇。缺的 9 个名额按「薄 direction 让出而不是被填充」让给其他轴，本轴不凑数。

---

## AIGC 生成（图像 / 视频 / 3D / 4D） · `aigc_generation` (8 papers)

8 篇（基准 18，缺 10 个名额），无 rel9，rel≥8 供给恰好 8 篇全部入选。AXEL 用 WHT 轴向与 Centered Linear 双分支，相对 50 步端到端去噪 92×，单块 H800 5 秒内出 Wan2.1-14B-480p；WorldGPT 放出 24K 数据集，手部 PCK +21.27、文字精确匹配 +10.35 点，跨段 RGB MAE 降 64.9% 与 62.0%；DRAFT 以 956M 单骨干，DRAFT-R 达 DPG-Bench 84.57、GenEval 69.02，端到端延迟降 32%；Imprint Learning 取得最低 FID 与最高多样性，4 步采样延迟降 5.2×；GenDynA 借视频扩散先验生成 4D 表面动力学；CHIME 的动态位置变换在 EgoVid/EgoDex 最优；Parts to Sim 与 GEMS 分别做几何约束的 HOI 视频生成。

### 1. From Parts to Sim: Bottom-Up Autoregressive Generation of Sim-Ready 3D Assets

**arXiv**: [2612.39800](https://arxiv.org/abs/2612.39800) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, 3d-generation, articulated-assets, autoregressive-model, simulation-ready, robot-learning, Fudan University | **Categories**: cs.CV, cs.GR, cs.RO | **Pages**: 51

**Authors**: Xinyu Lian; Jian Mao; Wanshui Gan; Jinghao Yan; Kaixu Chen; Manwen Liao; Weipeng Zhong; Qiao Yu; Yunsong Zhou; Jiafei Cao; Chunhua Shen; Guang Chen

**Affiliation**: Fudan University; Shanghai Artificial Intelligence Laboratory; Tongji University; University of Science and Technology of China; The University of Hong Kong

**Abstract**

> Recent advances in 3D generation have enabled high-quality object synthesis, yet most generated assets remain static, limiting their use in physical simulation and embodied learning. A simulation-ready articulated asset must specify not only its geometry and appearance, but also how its components are organized, how they move, and which physical properties govern their interactions. Existing approaches often recover articulation after geometry generation or represent geometric parts and kinematic links at the same granularity, making it difficult to preserve fine details while maintaining a compact physical structure. We present a bottom-up autoregressive framework that models fine-grained geometric components and rigid kinematic links as distinct but connected levels, enabling the unified generation of geometry, articulation, and simulation-relevant physical attributes, including joint dynamics. To address the scarcity of fully annotated articulated data, we develop a scalable data pipeline and co-train the model using large-scale part-aware geometry and simulation-ready assets. Experiments demonstrate state-of-the-art performance in geometric fidelity, articulation accuracy, and simulation executability. Furthermore, manipulation policies trained on trajectories collected from our generated assets transfer successfully to real-world objects, demonstrating their value for sim-to-real robot learning.

**Key findings**

- **Finding**: 在 PartNet-Mobility 测试集图像条件下，该方法取得 PSNR 12.17、CD 0.02、F-score 0.52，优于 Articraft 的 8.565/0.08/0.33；运动学准确率 0.92、关节轴误差 3.4 对 15.22，文本条件下 CLIP-T 22.8 对 20.8。
- **Inference**: 把细粒度几何部件与刚性运动链分属两级并统一进自回归序列，可同时保住几何细节与紧凑骨架，避免先生成几何再恢复铰链结构造成的细节损失。
- **Recommendation**: 需要物理仿真环境或 sim-to-real 策略训练数据时，可采用 Parts-to-Sim 式关节资产生成，并用其运动学/PhysX 面板指标核对资产可执行性（文中生成资产上训练的策略可迁移到真实物体）。

**Key figures**

*Framework - Our model generates simulation-ready articulated assets with fine-grained geometric com- ponents, rigid kinematic links, and the physical attributes required for simulation. The generated as*

![From Parts to Sim: Bottom-Up Autoregressive Generation of Sim-Ready 3D Assets - framework](res/2612.39800_framework.png)

*Result - Overview of our Mobility-PhyX data pipeline. Mobility-PhyX consists of two major components: dual-level data augmentation strategy and a VLM-Assisted Coarse-to-Fine Physical Attribute Ground*

![From Parts to Sim: Bottom-Up Autoregressive Generation of Sim-Ready 3D Assets - result](res/2612.39800_result.png)

**Why this ranks #1**: AIGC 3D 生成：自底向上自回归地把细粒度几何部件与刚性运动链作为两级相连层次统一序列建模，生成几何、铰链关节与含关节动力学的物理属性，产出可直接进物理仿真的关节资产；PartNet-Mobility 图像条件下 PSNR 12.17 优于 Articraft 的 8.565，CD 0.02、F-score 0.52，运动学准确率 0.92、关节轴误差 3.4 对 15.22。

---

### 2. Imprint Learning for Few-Step Generative Modeling

**arXiv**: [2612.35006](https://arxiv.org/abs/2612.35006) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, few-step-generation, diffusion-distillation, diversity-preservation, post-training, flow-matching, MIT CSAIL | **Categories**: cs.CV, cs.LG | **Pages**: 21

**Authors**: Ray Zhang; Weirui Ye

**Affiliation**: MIT CSAIL

**Abstract**

> Interactive image creation demands fast generative models that produce diverse images faithful to user prompts. Compressing a multi-step teacher generator into a few-step student accelerates sampling, but often sacrifices output diversity or realism. We show that a student's diversity and compositional accuracy track those of its teacher-generated targets, enabling effective per-prompt target selection, which unlocks much larger gains when the matching loss preserves those targets. We therefore introduce Imprint Learning, a post-training framework that pairs target selection with an attraction field designed to preserve the selected targets' properties when matching completed student samples in the teacher's feature space. This method separates layout learning from refinement of the student's own generations, requiring no reference images or external rewards. At 512x512 resolution, our 4-step SD3.5-Medium student achieves the lowest FID and highest diversity among the evaluated few-step baselines, including those trained with real images or rewards. Imprint Learning matches or exceeds its teacher targets in FID, diversity, and GenEval at 5.2x lower inference latency. Our method provides a scalable objective for training fast generators of diverse, high-quality images.

**Key findings**

- **Finding**: 在 512×512 分辨率下，Imprint Learning 把 SD3.5-Medium 蒸馏为 4-step 学生，其在 FID、多样性和 GenEval 上匹配或超过 teacher 目标，推理延迟降低 5.2×，且不依赖参考图像或外部奖励。
- **Inference**: 学生输出的多样性与组合正确性会跟随其 teacher 生成目标，因此按 prompt 筛选高质量目标、并用保持目标属性的匹配损失去对齐完整学生样本，可缓解少步蒸馏常见的多样性塌缩。
- **Recommendation**: 训练少步图像生成器时，可复用「目标选择 + 吸引场匹配」的 critic-free 配方替代真实图或奖励模型监督，并先验证目标选择带来的增益是否依赖匹配损失形式。

**Key figures**

*Framework - Samples from students (4 NFE) post-trained with Imprint Learning. Large tiles are Qwen-Image at 1024 × 1024 resolution, and small tiles are SD3.5-Medium at 512 × 512.*

![Imprint Learning for Few-Step Generative Modeling - framework](res/2612.35006_framework.png)

*Result - Overview of Imprint Learning (512 × 512 SD3.5-Medium). (a) COCO realism versus diversity for the students of Tab. 1; ours alone forms the students’ Pareto frontier (dashed). (b) From one DMD*

![Imprint Learning for Few-Step Generative Modeling - result](res/2612.35006_result.png)

**Why this ranks #2**: 少步生成蒸馏后训练框架：先按 prompt 对 teacher 生成目标做选择，再用 attract field 在 teacher 特征空间匹配完整学生样本并保持目标属性，无需参考图或外部奖励；512×512 下 4-step SD3.5-Medium 学生取得最低 FID 与最高多样性，FID、多样性、GenEval 匹配或超过 teacher 目标且推理延迟低 5.2x。

---

### 3. GenDynA: Generating 4D Surface Dynamics for Static Avatars from Video Diffusion Priors

**arXiv**: [2612.35497](https://arxiv.org/abs/2612.35497) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, 4d-generation, avatar, video-diffusion-prior, cloth-dynamics, animation, Max Planck Institute for Informatics | **Categories**: cs.CV | **Pages**: 17

**Authors**: Heming Zhu; Jianchun Chen; Daoye Wang; Xu Chen; Alexandros Lattas; Paulo Gotardo; Thabo Beeler; Christian Theobalt; Marc Habermann

**Affiliation**: Max Planck Institute for Informatics, Saarland Informatics Campus; Google, Switzerland; Google, UK; Saarbrücken Research Center for Visual Computing, Interaction and Artificial Intelligence

**Abstract**

> Creating photorealistic animatable avatars with natural clothing dynamics typically requires calibrated multi-view studio capture of the subject performing diverse motions, which severely limits their large-scale deployment.Recent generalizable avatar creation and monocular avatar capture methods reduce this cost, yet recovering detailed motion-dependent clothing deformations remains challenging, especially for loose garments and large movements. We present GenDynA, which learns a dynamic and animatable avatar from a static textured template reconstructed from rest-pose images, without additional subject-specific performance capture. Our key idea is to gather spatially and temporally consistent 4D performances of the target character across diverse motions, entirely from video-generation models. Given a template character in a rest pose, we combine a motion-driven video diffusion model with a view-interpolation video diffusion model to synthesize identity-preserving videos of diverse motions across many viewpoints with synchronized poses. Since the generated videos are not perfectly 3D-consistent, we register the template mesh to the generated performances using correspondence-guided coarse alignment and normal-based surface refinement to recover a spatially and temporally consistent surface. The tracked 4D human sequences then serve as supervision for our neural animatable avatar, which learns highly detailed motion-dependent geometry. Finally, we use a neural deferred renderer to synthesize photorealistic images of the tracked avatar. Experiments show that our method captures highly dynamic clothing, including challenging outfits such as dresses, and outperforms existing single-shot avatar creation baselines.

**Key findings**

- **Finding**: 对比表中 GenDynA 取得最高 PSNR 26.55、最低 LPIPS 0.0502 与 FVD 18.1，而 ExAvatar 为 26.50、0.0705、71.5，LHM++ 为 24.19、0.0626、81.2。
- **Inference**: 用视频扩散模型充当受试者专用的动态捕捉代理，先合成多视角同步表演再配准回模板网格，可在没有标定多视角棚拍的情况下获得足以训练动态化身的 4D 监督。
- **Recommendation**: 需要裙装等大幅衣物运动的单样本化身时，可走「静态纹理模板 + 运动驱动/视角插值双扩散代理采集 + 4D 配准」路线，并重点检查跨视角一致性与 FVD。

**Key figures**

*Framework - Overview of GenDynA. Starting from a static textured input asset, we first utilize video diffusion models as a surrogate performance capture to generate spatially and temporally consistent t*

![GenDynA: Generating 4D Surface Dynamics for Static Avatars from Video Diffusion Priors - framework](res/2612.35497_framework.png)

*Result - Pipeline Overview. Given a static textured asset ¯V and a motion library S (Sec. 3.1), we first animate the asset from a few sparse reference views Ic with MiniMax H3 and propagate their exp*

![GenDynA: Generating 4D Surface Dynamics for Static Avatars from Video Diffusion Priors - result](res/2612.35497_result.png)

**Why this ranks #3**: 4D 表面动态生成：从静止姿态图像重建的静态纹理模板出发，用运动驱动视频扩散与视角插值视频扩散合成多运动、多视角且姿态同步的 4D 表演，再经对应引导粗配准与法线表面细化得到时空一致 4D 序列监督神经化身；PSNR 26.55、LPIPS 0.0502、FVD 18.1，优于 ExAvatar 的 26.50/0.0705/71.5。

---

### 4. CHIME: Camera-Controllable Egocentric Interaction Generation via Dynamic Positional Warping

**arXiv**: [2612.36132](https://arxiv.org/abs/2612.36132) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, egocentric-video, camera-control, hand-interaction, positional-warping, video-generation, Institute of Computing Technology | **Categories**: cs.CV | **Pages**: 13

**Authors**: Zhufeng Xu; Henglei Lv; Bailin Deng; Yikang Ding; Xiaoqiang Liu; Guoxin Zhang; Hongbo Fu; Lin Gao

**Affiliation**: Institute of Computing Technology, Chinese Academy of Sciences; University of Chinese Academy of Sciences; Cardiff University; Kling AI; The Hong Kong University of Science and Technology

**Abstract**

> When an egocentric camera moves as a hand manipulates an object, both motions change where the object appears in the frame. CHIME generates egocentric video from an initial image, 3D hand trajectories, and a target camera path. It expresses hand motion in a common reference frame and predicts how points visible in the initial image move during the interaction. CHIME projects those points into the target view and updates the positional encodings of the reference tokens. This lets the video generator use the initial appearance at locations that account for both scene motion and camera motion. We train the scene predictor and video generator jointly with reconstruction, temporal correspondence, and geometric losses. On EgoVid and EgoDex, CHIME achieves the best paired reconstruction scores, the lowest aligned joint error, and the lowest camera errors among the evaluated methods. In cross-scene transfer, CHIME achieves the lowest hand and rotation errors and ranks second on perceptual video quality. In free-camera generation, it follows new camera paths while retaining high agreement with the requested hand motion.

**Key findings**

- **Finding**: 在 EgoVid 的 88 段自重建中 CHIME 取得 PSNR 18.11、LPIPS 0.252、FID 40.62、相机旋转误差 4.86，均优于 JointControl 的 15.12、0.380、51.62、11.42；在 EgoDex 上 PSNR 25.74、LPIPS 0.123。
- **Inference**: 把手的运动放进公共参考系、预测初始可见点随交互的位移并映射到目标相机视角去更新参考 token 位置编码，使生成器能同时处理场景运动与相机运动而无需重算外观。
- **Recommendation**: 做第一人称操作视频生成或跨场景动作迁移时，可参考其相机补偿式动态位置编码，并按其 EgoVid/EgoDex 的对齐关节误差 JPE、VPE 与相机误差指标评估。

**Key figures**

*Framework - Egocentric interactions across diverse scenes. Each row transfers the same hand motion and camera trajectory to three target scenes. Large images show target scenes, and the adjacent frames*

![CHIME: Camera-Controllable Egocentric Interaction Generation via Dynamic Positional Warping - framework](res/2612.36132_framework.png)

*Result - Overview of CHIME. Initial-scene features and camera-compensated hand trajectories condition a scene-motion Transformer. Predicted 3D displacements refine the reference-token positions throu*

![CHIME: Camera-Controllable Egocentric Interaction Generation via Dynamic Positional Warping - result](res/2612.36132_result.png)

**Why this ranks #4**: 相机可控的第一人称交互视频生成：输入初始图像、3D 手部轨迹与目标相机路径，把手的运动表达在公共参考系中、预测初始可见点的位移并投影到目标视角，据此动态更新参考 token 的位置编码；EgoVid 88 段自重建 PSNR 18.11 高于 JointControl 的 15.12，LPIPS 0.252 对 0.380、相机旋转误差 4.86 对 11.42。

---

### 5. AXEL: Axial Attention with Centered Linear Compensation for Efficient Video Diffusion

**arXiv**: [2612.41284](https://arxiv.org/abs/2612.41284) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, video-diffusion, sparse-attention, axial-attention, distillation, inference-acceleration, Peking University | **Categories**: cs.CV | **Pages**: 26

**Authors**: Junbo Niu; Zhongyue Shi; Pengyiang Liu; Yifei Xia; Jiepeng Zhou; Bohan Zeng; Jinhao Zhang; Penghao Zhao; Yuanbo Peng; Key Zhang; Wentao Zhang

**Affiliation**: Peking University; Hunyuan Team, Tencent; The Hong Kong University of Science and Technology

**Abstract**

> Sparse attention reduces diffusion latency in long-sequence generation, but existing methods often cannot achieve very high sparsity at practical video sequence lengths, while their computational cost still scales quadratically. Some approaches further reduce computation by restricting attention to local windows, but the resulting artificial boundaries introduce visible grid-like artifacts and substantially degrade generation quality under resolution extrapolation. In this paper, we present AXEL, a lightweight dual-branch attention mechanism that achieves near-linear computational cost while preserving the generation quality and resolution extrapolation capability of full softmax attention. Its WHT branch factorizes three-dimensional self-attention into sequential one-dimensional softmax attention along the width, height, and temporal axes for video-wide information propagation, while a parallel Centered Linear branch provides direct low-rank global interactions to compensate for the expressiveness constraints of axial factorization. Additionally, to overcome the quality limitations of few-step models obtained by directly applying DMD after SFT, we introduce Short-Rollout Distillation (SRD), which aligns student and teacher denoising predictions at states visited during short student rollouts. This low-cost intermediate stage provides a stronger initialization for DMD and improves final generation quality. Finally, AXEL achieves up to a $92\times$ end-to-end denoising speedup over the 50-step dense-attention baseline while preserving generation quality and resolution extrapolation capability, and can denoise a Wan 2.1-14B-480p video in under 5 s on a single H800 GPU.

**Key findings**

- **Finding**: AXEL 相对 50 步稠密注意力基线取得最高 92× 端到端去噪加速，并能在单张 H800 上 5 秒内完成 Wan 2.1-14B-480p 视频去噪，同时保留生成质量与分辨率外推能力。
- **Inference**: 轴向一维注意力负责视频级信息传播、并行低秩分支补偿提取能力，两者结合可在近线性成本下避免局部窗口方法引入的网格状伪影；SRD 在短学生 rollout 访问的状态上对齐师生预测，为 DMD 提供更强初始化。
- **Recommendation**: 加速长序列视频扩散时可评估 WHT 轴向注意力 + Centered Linear 的替换方案，在分辨率外推设置下检查是否出现网格伪影；少步蒸馏可在 SFT 与 DMD 之间加入 short-rollout 对齐阶段。

**Key figures**

*Framework - Stability under resolution extrapolation and three-step inference latency. (a) Each row shows three uniformly sampled frames from a Wan 2.1-1.3B video generated with SLA, SQuad, or AXEL at*

![AXEL: Axial Attention with Centered Linear Compensation for Efficient Video Diffusion - framework](res/2612.41284_framework.png)

*Result - Overview of AXEL. The WHT branch sequentially propagates information along the width, height, and temporal axes, while the parallel Centered Linear branch provides direct global compensatio*

![AXEL: Axial Attention with Centered Linear Compensation for Efficient Video Diffusion - result](res/2612.41284_result.png)

**Why this ranks #5**: 面向视频扩散的高效注意力：WHT 分支把三维自注意力分解为宽、高、时间三轴的一维 softmax 以传播全局信息，并行的 Centered Linear 分支提供低秩全局交互补偿表达力；引入 Short-Rollout Distillation 作为 SFT 与 DMD 间的过渡阶段。相对 50 步稠密基线最高 92x 端到端去噪加速，单张 H800 上 Wan 2.1-14B-480p 去噪少于 5 秒。

---

### 6. WorldGPT: Geometry-Grounded Video Synthesis with Revisit Consistency and Input Fidelity

**arXiv**: [2612.41293](https://arxiv.org/abs/2612.41293) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, video-generation, geometry-grounded, appearance-memory, scene-revisit, controllable-generation, Hefei University of Technology | **Categories**: cs.CV | **Pages**: 13

**Authors**: Man Jiang; Zhenshan Tan; Jialin Guan; Deyi Ji; Qi Zhu; Tianrun Chen; Lanyun Zhu; Xingyu Zhu; Xianyi Chen; Qi Cui; Cheng Chen; Yi Tan

**Affiliation**: Hefei University of Technology; Nanjing University of Information Science and Technology; Nanyang Technological University; Moxin Technology; National University of Singapore

**Abstract**

> Executable 3D worlds provide a controllable interface for video synthesis, with scene programs specifying geometry, motion, and camera trajectories. Translating these specifications into realistic videos requires preserving fine input structures and maintaining previously generated appearance across scene revisits. We present WorldGPT, a geometry-grounded video synthesis framework, together with a dataset suite for learning and evaluating both capabilities. The suite contains over 24K examples spanning text preservation, hand preservation, and appearance consistency. It combines rendered scenes with real hand videos, providing paired guidance and target videos, region annotations, aligned text-editing pairs, and paired trajectories through static and dynamic worlds. WorldGPT strengthens text and hand preservation through region-aware flow-matching supervision, emphasizing small but structurally important regions. For revisit consistency, geometry-addressed appearance memory uses known geometry and persistent surface correspondences to align historical appearance with target views. Validity filtering ensures reliable appearance reuse, without requiring geometry re-estimation from generated images. WorldGPT also supports local text and object editing through scene controls and appearance memory. Compared with the original Wan control model, WorldGPT improves hand keypoint PCK and text exact-match accuracy by 21.27 and 10.35 percentage points, respectively, and reduces cross-segment RGB mean absolute error by 64.9\% on static scenes and 62.0\% on dynamic scenes.

**Key findings**

- **Finding**: 在超过 24K 样本的数据套件上，WorldGPT 相比原始 Wan control 模型将手部关键点 PCK 提升 21.27 个百分点、文字 exact-match 准确率提升 10.35 个百分点，并把跨段 RGB 平均绝对误差降低 64.9%（静态场景）与 62.0%（动态场景）。
- **Inference**: 直接利用已知几何、相机参数与持久表面身份建立跨视角对应，可在不重估几何的前提下把历史外观对齐到目标视角，而区域感知监督能保护小尺度但结构关键的区域。
- **Recommendation**: 做可控 3D 视频合成、局部文字/物体编辑或场景重访一致性时，可采用「可执行世界 + 几何寻址外观记忆」设计，并用其数据套件中的文字保留、手部保留与跨段一致性任务做系统评测。

**Key figures**

*Framework - Our results demonstrate precise structure preservation, precise local editing, and consistent appearance across cross-segment and within-segment revisits. Arrows labeled with t0, t1, . . . i*

![WorldGPT: Geometry-Grounded Video Synthesis with Revisit Consistency and Input Fidelity - framework](res/2612.41293_framework.png)

*Result - Overview of WorldGPT. (a) An executable world provides white-model guidance and rendered training targets. (b) Historical appearance is aligned to target views, with invalid correspondences*

![WorldGPT: Geometry-Grounded Video Synthesis with Revisit Consistency and Input Fidelity - result](res/2612.41293_result.png)

**Why this ranks #6**: 几何锚定的视频合成：由可执行 3D 世界（场景程序给出几何、运动、相机轨迹）生成视频，用区域感知 flow-matching 监督强化文字与手部等小而结构重要区域，用几何寻址外观记忆与有效性过滤在场景重访时复用历史外观；配套 24K+ 样本数据套件，相对 Wan control 模型手部关键点 PCK 升 21.27 点、文字 exact-match 升 10.35 点，跨段 RGB MAE 静/动态分别降 64.9%/62.0%。

---

### 7. GEMS: Geometry-Enhanced Modeling and Sampling for HOI Video Generation

**arXiv**: [2612.32805](https://arxiv.org/abs/2612.32805) | **Score**: 7.4 (relevance 8 x 0.7 + quality 6 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, video-generation, hand-object-interaction, geometry-guidance, flow-matching, physical-plausibility, ACTION Lab | **Categories**: cs.AI, cs.CV | **Pages**: 21

**Authors**: Zhongyi Cai; Zhanbo Huang; Yu Kong

**Affiliation**: ACTION Lab, Michigan State University

**Abstract**

> Generating physically plausible hand-object interaction (HOI) videos is important for embodied applications, yet remains challenging when hands and objects undergo sustained contact, motion, and occlusion. Such interactions call for a holistic understanding of the physical world, with persistent entities whose shape, articulation, and motion remain coherent through contact and occlusion. However, the RGB latent-space prediction objectives used in existing methods do not explicitly enforce the physical validity of entity shapes and their changes over time. We bridge this gap with Geometry-Enhanced Modeling and Sampling (GEMS), a method that incorporates explicit geometric constraints into video denoising. Specifically, we learn an instance-conditioned mapping from video latents to paired masks and structured 3D meshes, enabling explicit geometric assessment during denoising. The mapping provides geometric supervision during model training and guides early trajectory selection during generation. This promotes coherent 3D structure in RGB generation and enables geometric assessment of intermediate predictions before RGB decoding. Extensive experiments on four datasets, covering both seen and unseen domains, validate that GEMS improves physical plausibility in geometry and motion. A separately trained variant demonstrates our approach's extensibility to allocentric full-body human-object interactions.

**Key findings**

- **Finding**: 在 TACO 上 GEM 相对 RGB-only 微调将 H-DEF 降低 11.5%；叠加几何引导轨迹选择后，GEMS 在 H2O 上将 O-DEF 相对 GEM 降低 26.1%；OakInk2 上几何映射的手部 mask IoU 0.793、物体 Chamfer 距离 4.46 mm。
- **Inference**: 纯 RGB latent 预测不显式约束实体形状随时间变化；引入实例条件的 latent→mask/mesh 几何映射后，可在解码前对中间预测做几何一致性评估，从而把采样轨迹拉向物理合理区域。
- **Recommendation**: 做 HOI 视频生成或具身仿真数据合成时，可引入其 latent→mask/mesh 几何读出来做训练监督与早期采样筛选，并注意文中报告跨数据集联合训练会明显退化，宜按数据集分别训练。

**Key figures**

*Framework - Illustration of GEMS. Our method generates hand-object interaction videos while using its learned mapping model to read out synchronized 3D geometry from the RGB latents. These readouts enab*

![GEMS: Geometry-Enhanced Modeling and Sampling for HOI Video Generation - framework](res/2612.32805_framework.png)

*Result - Comparison of vanilla and geometry-enhanced flow matching. For illustration, we show how a single frame of the generated video evolves during denoising. Vanilla flow matching (blue) lacks ex*

![GEMS: Geometry-Enhanced Modeling and Sampling for HOI Video Generation - result](res/2612.32805_result.png)

**Why this ranks #7**: 物理合理的手-物交互（HOI）视频生成：把显式几何约束引入去噪，学习实例条件映射由视频 latent 读出成对 mask 与结构化 3D mesh，训练时提供几何监督、生成时在早期做轨迹选择；跨四个数据集验证，TACO 上 H-DEF 相对 RGB-only 微调降 11.5%，叠加几何引导轨迹选择后 H2O 上 O-DEF 相对 GEM 降 26.1%。

---

### 8. DRAFT: Detail Representations as Flow-generated continuous Text-latents for Image Generation

**arXiv**: [2612.40975](https://arxiv.org/abs/2612.40975) | **Score**: 7.4 (relevance 8 x 0.7 + quality 6 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, image-generation, text-latent, prompt-expansion, flow-matching, pixel-space-generation, Tsinghua University | **Categories**: cs.CV | **Pages**: 36

**Authors**: Bingyin Mei; Alexander Ye; Aziel Huang; Kaiqi Liu; Haoqin Hong; Yuzhuo Chen; Weibang Wang; Yifan Dai; Jun Huang; Jie Huang; Chen Gong; Peiling Liu

**Affiliation**: Tsinghua University; Peking University; University of Science and Technology of China; City University of Hong Kong; Shanghai Jiao Tong University

**Abstract**

> Prompt expansion for text-to-image generation typically decodes text first and re-encodes it for the image generator. We present DRAFT (Detail Representations As Flow-generated continuous Text-latents), which generates a detailed description $D$ directly in the continuous space of a frozen text encoder and feeds it alongside the prompt $P$ into a pixel-space image flow within one shared model, reading $D$ out as text only when needed. A single backbone with 956M trainable parameters performs continuous description generation, parallel text read-out, and pixel-space image synthesis without an external generative language model or a VAE. We train DRAFT for 400k steps on over 23M curated prompt-detail-image triples; to improve image synthesis with few-step sampled descriptions, we branch DRAFT-R for the final 50k steps by conditioning part of its image training on descriptions sampled online by the model. With 100 text steps, DRAFT scores 81.87 on DPG-Bench and 64.46 on GenEval; with eight text steps, DRAFT-R reaches 84.57 and 69.02 and cuts end-to-end latency by 32% on a single A800. At the default sampling budgets, the continuous description and its re-encoded text read-out produce closely matched prompt-following scores, allowing users to inspect and edit the description in text to steer visual details before synthesis. For DRAFT-R, more text steps can improve word retention without improving GenEval. The code and annotations for all eight source datasets are publicly available via https://github.com/wolfvoid/DRAFT.

**Key findings**

- **Finding**: DRAFT 以 956M 可训练参数、23M 条 prompt-detail-image 三元组训练 400k 步；100 文本步时 DPG-Bench 81.87、GenEval 64.46，DRAFT-R 以 8 文本步达到 84.57 与 69.02，单张 A800 上端到端延迟降低 32%。
- **Inference**: 把细节描述放在冻结文本编码器的连续 latent 空间生成并与 prompt 一起进入共享图像流，可避免「先解码成文本再重编码」的损失，同时保留把 latent 读出为文本供用户检查与编辑的接口。
- **Recommendation**: 做 prompt 扩展或细粒度文本到图时，可评估连续描述 latent + 共享骨干方案；若需少文本步采样，可参考 DRAFT-R 在最后 50k 步用模型在线采样的描述参与部分图像训练。

**Key figures**

*Framework - Samples from DRAFT and DRAFT-R at 512×512. Every image is generated from the prompt alone by the full continuous pipeline, in which the text flow samples a continuous description D that cond*

![DRAFT: Detail Representations as Flow-generated continuous Text-latents for Image Generation - framework](res/2612.40975_framework.png)

*Result - DRAFT overview. Left: shared backbone and three prediction heads. Centre: a joint block connecting text and image tokens. Top right: five training routes (Appendix A.1 Table 7). The numbers*

![DRAFT: Detail Representations as Flow-generated continuous Text-latents for Image Generation - result](res/2612.40975_result.png)

**Why this ranks #8**: 在冻结文本编码器的连续空间直接生成细节描述 latent，再与 prompt 一起送入同一共享骨干的像素空间图像流，无需外部生成式语言模型或 VAE；单一 956M 可训练参数骨干在 23M 三元组上训练 400k 步，100 文本步 DPG-Bench 81.87、GenEval 64.46，DRAFT-R 用 8 文本步达 84.57/69.02 并在单张 A800 上降端到端延迟 32%。

---

## AIGC 编辑（指令编辑 / 修补 / 个性化） · `aigc_editing` (4 papers)

4 篇（基准 5，缺 1 个名额），无 rel9，rel≥8 供给 4 篇全部入选。Dual-PAG 把两种引导并行，五个方法平均 FiVE-Acc 提 13.66 点，VORA 从 11.72 升到 14.84；DriftRect 针对视频编辑漂移，PIE-Bench 的 LPIPS-I 与背景 LPIPS 分别降 2.46% 与 3.02%，同时快 1.741×；DaCapo 支持分钟级角色替换并在 768p 下实时；S2S3D 用去色高斯场景与视频生成先验做 3D 场景编辑。

### 9. Scene-to-Scene Translation in 3D with Video Generative Priors

**arXiv**: [2612.36757](https://arxiv.org/abs/2612.36757) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-3D, 3d-editing, scene-translation, video-diffusion-prior, gaussian-splatting, multi-view-consistency, UC Irvine | **Categories**: cs.CV | **Pages**: 13

**Authors**: Yuheng Liu; Xinke Li; Lingxiao Li; Ning Yu; Xiaohui Xie; Paul Debevec; Roshni Cooper; Yiwei Zhao

**Affiliation**: UC Irvine; City University of Hong Kong; Netflix

**Abstract**

> Scene-to-scene translation seeks to alter a 3D scene's appearance consistently across viewpoints, yet collecting paired multi-view editing data at scale remains a bottleneck. We present S2S3D, a unified framework that pairs an image editor for editing sparse anchor views with a shared video generative prior for multi-view propagation. Our key insight is that fitting edited anchors to a decolorized Gaussian scene casts multi-view propagation as geometry-conditioned video completion, enabling us to fine-tune the video prior only on unedited videos. Throughout generation, the Gaussian scene serves as an evolving spatial memory: with geometry fixed, it accumulates generated appearance across clips and renders updated views to condition subsequent clips. Finally, joint geometry and appearance fitting consolidates the generated video into a renderable scene. Without task-specific retraining, S2S3D matches specialized methods across artistic stylization, interior redesign, environmental changes, and lighting modification. Project Page: https://yuheng.ink/project-page/scene-to-scene/.

**Key findings**

- **Finding**: 在艺术风格化、室内重设计、环境变化、光照修改四项任务中，同一个视频先验的 S2S3D 在多数指标上匹配或超过任务专用基线；消融显示同时启用微调与 3D-in-the-loop 时 PSNR 为 21.32 dB，而两者都关闭时仅 12.35 dB。
- **Inference**: 把编辑锚点拟合到去色高斯场景、将多视角传播表述为几何条件视频补全，使视频先验只需在未编辑视频上微调即可泛化到新任务，同时 3DGS 场景作为累积生成外观的空间记忆。
- **Recommendation**: 做 3D 场景外观编辑时，可先在稀疏锚点图上用现成图像编辑器再以几何条件视频补全传播，并联合拟合几何与外观回渲为可渲染场景；数据侧只需准备未编辑视频。

**Key figures**

*Framework - Scene-to-Scene Translation in 3D. S2S3D translates a single 3D Gaussian scene into four versions with artistic stylization, sunset lighting, autumn, and winter. The four results are shown fr*

![Scene-to-Scene Translation in 3D with Video Generative Priors - framework](res/2612.36757_framework.png)

*Result - Quantitative Comparison Across Four Tasks. The red outline shows S2S3D, which outperforms specialized baselines on most reported metrics using the same video model across tasks.*

![Scene-to-Scene Translation in 3D with Video Generative Priors - result](res/2612.36757_result.png)

**Why this ranks #9**: 3D 场景到场景翻译：图像编辑器只编辑稀疏锚点视角，共享视频生成先验负责多视角传播，把编辑锚点拟合到去色 3DGS 场景后传播变为几何条件视频补全，仅需未编辑视频微调；同一视频模型在艺术风格化、室内重设计、环境变化、光照修改四任务上多数指标匹配或超过专用基线，消融中联合微调与 3D-in-the-loop 时 PSNR 21.32 dB（无两项时 12.35 dB）。

---

### 10. DriftRect: Selective Trajectory Rectification for Faithful Flow-Based Image Editing

**arXiv**: [2612.37181](https://arxiv.org/abs/2612.37181) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-3D, image-editing, flow-editing, trajectory-rectification, source-preservation, weight-reuse, Nanjing University of Science and | **Categories**: cs.CV | **Pages**: 10

**Authors**: Xiaotian Zheng; Zhenbo Yu; Jimin Dai; Lei Luo

**Affiliation**: Nanjing University of Science and Technology

**Abstract**

> Text-guided image editing aims to follow target instructions while preserving unrelated source content. Inversion-free methods enable direct editing but may introduce unwanted changes, whereas inversion-based methods can better preserve source structure at the cost of editing flexibility. We propose DriftRect, a selective trajectory rectification framework that combines the strengths of both approaches. DriftRect retains the native source-target velocity difference as its editing drive and uses source inversion to provide auxiliary references. By comparing source and target-conditioned responses, we identify where changes should be encouraged and where the source should be protected. Exterior velocity damping and bounded source-reference corrections reduce unwanted drift, while channel-time release and changed-token compensation support the intended edits. We also introduce Block-wise Weight Reuse (BWR) to reduce repeated model-weight transfers during editing. Experiments on Controlled28 and PIE-Bench show improved source preservation. On PIE-Bench, DriftRect reduces LPIPS-I and background LPIPS by 2.46% and 3.02% compared with FlowEdit. Under 4-GiB weight streaming, BWR speeds up cached execution of the same controller by $1.741\times$ while preserving the tested BF16 outputs.

**Key findings**

- **Finding**: 在 PIE-Bench 上 DriftRect 相比 FlowEdit 降低 LPIPS-I 2.46%、背景 LPIPS 3.02%，在 Controlled28 与 PIE-Bench 上均改善源内容保持；在 4-GiB 权重流式设置下，块级权重复用 BWR 使同一控制器缓存执行加速 1.741× 且保持测试的 BF16 输出一致。
- **Inference**: 保留原生编辑速度差作驱动、同时用源条件响应引导有界修正与选择性抑制，可兼得免反演方法的直接性与反演方法的结构保持能力。
- **Recommendation**: 使用 FlowEdit 类免反演编辑流程时，可用源/目标响应对照来限制无关区域漂移；显存受限需流式加载权重时，可评估 BWR 以降低重复权重传输开销。

**Key figures**

*Framework - Motivation of DRIFTRECT. Both methods achieve the requested color edit, but native FlowEdit introduces collateral changes to the jug handle and background. DRIFTRECT selec- tively suppresses*

![DriftRect: Selective Trajectory Rectification for Faithful Flow-Based Image Editing - framework](res/2612.37181_framework.png)

*Result - Overall framework of DRIFTRECT. Native FlowEdit supplies the editing drive. Prompt-response support guides the four corrections; source inversion supplies an endpoint for channel–time releas*

![DriftRect: Selective Trajectory Rectification for Faithful Flow-Based Image Editing - result](res/2612.37181_result.png)

**Why this ranks #10**: 面向忠实流式图像编辑的选择性轨迹校正：保留原生源-目标速度差作编辑驱动，用源反演提供辅助参考，通过比较源/目标条件响应识别该鼓励改动与该保护的区域，并用外部速度阻尼、有界参考修正与通道-时间释放控制漂移；PIE-Bench 上相对 FlowEdit 降低 LPIPS-I 2.46%、背景 LPIPS 3.02%，4-GiB 权重流式下 BWR 使缓存执行加速 1.741x 且保持 BF16 输出。

---

### 11. DaCapo: Unified Real-Time Character Replacement for Minute-Scale Videos

**arXiv**: [2612.41409](https://arxiv.org/abs/2612.41409) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-3D, video-editing, character-replacement, streaming-generation, sparse-anchoring, real-time, Nanjing University | **Categories**: cs.CV | **Pages**: 25

**Authors**: Shengrong Gu; Peiyan Guan; Yequan Bie; Duo Li; Quande Liu; Xi Chen; Zili Yi

**Affiliation**: Nanjing University; Online Video BU, Tencent; The Hong Kong University of Science and Technology

**Abstract**

> Video character replacement swaps people in a source video for reference identities while preserving motion, lighting, bystanders, and lip sync. Existing methods typically operate on short clips of 5-10 s and struggle to scale due to costly bidirectional attention, scarce paired long-video training data, and exposure bias in autoregressive generation. To address these challenges, we present DaCapo, an end-to-end, mask-free, and pose-free framework built around sparse anchoring and streaming synthesis, achieving minute-scale replacement from short-clip training. Within a single DiT adapted by one unified IC-LoRA, reference-guided anchoring establishes target identity anchors on keyframes, while source-guided temporal synthesis propagates the edit across successive video chunks conditioned on the anchor, the unmasked source stream, and its own history. Task-specific 3D RoPE layouts support this decoupled design, allowing target identity editing and background preservation to be coordinated without masks or pose skeletons. To bridge short-clip training and long-horizon inference, we combine reverse-paired real supervision, history corruption, and periodic anchor refresh to improve supervision quality and alleviate exposure bias. Finally, we pair four-step DMD with stage-aligned history conditioning and wavefront scheduling to emit one chunk per concurrent forward round after pipeline fill, reaching real-time 768p generation.

**Key findings**

- **Finding**: DaCapo 基于 22B LTX-2.5 DiT 与统一 IC-LoRA，仅用不超过 5 秒的短片段训练即可外推到分钟级替换；配合 4 步 DMD 与 wavefront 调度，在 8×H100 上达到 27.3 FPS 的实时 768p 流式生成。
- **Inference**: 把长时编辑解耦为关键帧稀疏身份锚定与后续 chunk 的时间传播，并在各 chunk 保留未遮挡源流与自身历史作条件，可在无 mask/pose 情况下协调目标身份编辑与背景/口型保持并缓解暴露偏差。
- **Recommendation**: 做长视频角色替换或实时流式编辑时，可参考「稀疏锚定 + 流式 chunk + 历史污染/周期锚刷新」的训练与推理配方，并以 768p 27.3 FPS 作为实时性目标基准。

**Key figures**

*Framework - DaCapo enables long-form video character replacement across diverse tasks.*

![DaCapo: Unified Real-Time Character Replacement for Minute-Scale Videos - framework](res/2612.41409_framework.png)

*Result - Training and distillation pipeline of DaCapo. (a) Joint training of reference-guided anchoring (image mode) and source-guided temporal synthesis (video mode) on a shared DiT and unified IC-L*

![DaCapo: Unified Real-Time Character Replacement for Minute-Scale Videos - result](res/2612.41409_result.png)

**Why this ranks #11**: 分钟级视频角色替换框架：在 22B LTX-2.5 流匹配 DiT 上用统一 IC-LoRA 联合训练参考引导锚定与源引导时间合成，配合任务特定 3D RoPE、稀疏锚定与流式 chunk 传播，无需 mask 与姿态骨架；结合反向配对监督、历史污染、周期锚刷新与 4 步 DMD + wavefront 调度，在 8×H100 上以 27.3 FPS 实现实时 768p 生成，短片段训练可外推到分钟级。

---

### 12. Dual-PAG: Bidirectional Perturbed-Attention Guidance for Residue-Free Video Editing

**arXiv**: [2612.36471](https://arxiv.org/abs/2612.36471) | **Score**: 7.4 (relevance 8 x 0.7 + quality 6 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-3D, video-editing, attention-guidance, object-replacement, residue-suppression, vlm-metric, Electronic Engineering | **Categories**: cs.CV | **Pages**: 20

**Authors**: Jeongseon Oh; Suwoong Yeom; ChangHee Yang; Suk-Ju Kang

**Affiliation**: Department of Electronic Engineering, Sogang University

**Abstract**

> Text-driven video editing aims to modify semantic content while preserving the motion and temporal coherence of a source video. However, inversion-free velocity-based editing methods often leave source residue during substantial object-level transformations. To address this issue, we propose Dual-PAG, a bidirectional Perturbed Attention Guidance framework that suppresses source-side structural traces while reinforcing target-specific geometry through spatially localized corrections. Experiments across five inversion-free editing methods demonstrate consistent improvements in object replacement accuracy, with an average FiVE-Acc gain of 13.66 pp. To assess source residue, we introduce Video Object Replacement Assessment (VORA), a VLM-based metric for evaluating object replacement quality. With Dual-PAG, the average VORA residue-free score improves from 11.72 to 14.84, with gains on all five methods, supporting reduced source residue alongside improved replacement accuracy.

**Key findings**

- **Finding**: 在五种免反演视频编辑方法上，Dual-PAG 平均提升 FiVE-Acc 13.66 个百分点；新提出的 VLM 指标 VORA 无残留分均值从 11.72 提升到 14.84，且五种方法均有增益。
- **Inference**: 免反演速度差编辑在物体级大幅替换时易保留源结构痕迹，加入源侧抑制与目标侧增强的双向 PAG、并用交叉注意力/速度差掩码把作用域限制在编辑区域，可在不重训模型下减少残留。
- **Recommendation**: 做文本驱动视频物体替换时，可将 Dual-PAG 作为训练无关的即插即用增强叠到现有免反演编辑流程上，并用 VORA 类 VLM 指标评估源残留与背景保持。

**Key figures**

*Framework - Overview of Dual-PAG. Unlike conventional inversion-free editing based on source-to-target velocity differences, Dual-PAG introduces two complementary corrections: Source-PAG suppresses resi*

![Dual-PAG: Bidirectional Perturbed-Attention Guidance for Residue-Free Video Editing - framework](res/2612.36471_framework.png)

*Result - Pipeline of Dual-PAG. (a) PAG perturbs selected self-attention layers in the DiT-based editing pipeline. (b) Cross-attention- and velocity-discrepancy-based masks spatially constrain the PAG*

![Dual-PAG: Bidirectional Perturbed-Attention Guidance for Residue-Free Video Editing - result](res/2612.36471_result.png)

**Why this ranks #12**: 面向文本驱动视频编辑的双向扰动注意力引导：Source-PAG 抑制源侧结构残留、Target-PAG 强化目标几何，并用交叉注意力与速度差异掩码做空间局部约束；在五种免反演编辑方法上平均 FiVE-Acc 提升 13.66 个百分点，并提出 VLM 指标 VORA，无残留分均值从 11.72 升到 14.84，五种方法全部提升。

---

## 3D 重建（NeRF / 3DGS / 深度 / 占据） · `recon_3d` (9 papers)

9 篇超基准 7（超 2 个名额），无 rel9，rel≥8 供给 12 篇中入选 9 篇。Uspace 以 4B 参数在 VSI-Bench 达 74.2、Stream3D-Bench 96.1%，约 33 ms/帧；EViL 超过 3DGS-MCMC 与 NeAT 逾 1 dB，训练时间仅其 1/4；LiZARD 把地图缩小 4.4–13.7×、训练快 11.8–47.0×；Seeing Behind the Frames 把未见表面 F1 从 0.17–0.23 提到 0.56；ReFT 的 IoU 达 99.44%；EvUBody 放出 627 条序列，Prog4DGS 是 AAAI 2027 工作；另有 CodecSplat 与 Robust3R 分别面向压缩表示与鲁棒重建，两条线都强调在有限算力下保住几何精度。

### 13. EvUBody: Resolving Kinematic Ambiguity in Event-Assisted Joint Upper-Body and Hand Reconstruction

**arXiv**: [2612.33069](https://arxiv.org/abs/2612.33069) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, event-camera, human-reconstruction, upper-body-hand, dataset-benchmark, rgb-event-fusion, Hong Kong University of Science and | **Categories**: cs.CV | **Pages**: 35

**Authors**: Xiaopeng Lin; Aobotao Dai; Ruoqi Yang; Shijie Lian; Bin Yu; Zhaolong Shen; Weiming Zhang; Zhirui Zhang; Kai Chen; Zeke Xie; Bojun Cheng

**Affiliation**: The Hong Kong University of Science and Technology (Guangzhou); DeepCybo; Zhongguancun Academy; Zhongguancun Institute of Artificial Intelligence; Beihang University

**Abstract**

> Extracting precise human manipulation trajectories from video is critical for scaling embodied robot learning. While sparse RGB frames frequently miss high-frequency kinematics and suffer from motion blur, event streams have emerged as a powerful modality to capture asynchronous dynamic changes. However, existing event-based paradigms are overwhelmingly restricted to isolated hand motion, failing to account for the macro upper-body movements that induce complex, ambiguous event patterns across the hand during real-world manipulation. A joint upper-body and hand representation is therefore important for capturing coordinated manipulation motion, yet it has been severely bottlenecked by a fundamental data collection conflict: obtaining precise, continuous 3D joint annotations typically requires invasive wearable sensors or dense optical markers, which destroy the natural visual appearance of the human and suffer from severe occlusion during hand-object interaction. Furthermore, merging separated body and hand tracking systems introduces persistent spatial discontinuities at the wrist. To solve this, we introduce EvUBody, the first comprehensive dataset and benchmark that successfully balances natural RGB-Event visual observation with high-fidelity, spatially aligned 3D kinematic references for the coupled arm-and-hand system. Comprising both simulated and real-world subsets, EvUBody enables our proposed causal reconstruction framework, which fuses sparse RGB spatial anchors with continuous event streams via joint spatio-temporal modeling. Experiments demonstrate the effectiveness of our framework for joint upper-body and hand reconstruction. Under the sparse-RGB protocol, incorporating events reduces overall reconstruction error relative to an RGB-only baseline on both the simulated and real-world subsets. Project details and videos are demonstrated in https://xplin13.github.io/EvUBody/.

**Key findings**

- **Finding**: 在 EvUBody-OakInk2 上完整模型达到 20.97 mm MPJPE 与 13.57 mm PA-MPJPE，比 RGB-only 基线（23.40 mm、14.53 mm）低 10.38% 与 6.61%；EvUBody-Interact 上 MPJPE 从 41.79 降至 38.68 mm、PA-MPJPE 从 25.54 降至 22.72 mm。
- **Inference**: 稀疏 RGB 帧提供空间锚点、事件流提供高时频连续观测，两者经联合时空建模可缓解运动模糊与上肢-手部耦合带来的运动学歧义，并避免分离追踪在手腕处产生空间不连续。
- **Recommendation**: 做具身操作轨迹提取或手-上肢重建时，可采用 EvUBody 数据与稀疏 RGB+event 协议，用其因果框架验证事件分支增益，并留意其手腕对齐与自然外观设计。

**Key figures**

*Framework - Overview of EvUBody, a dataset and benchmark for joint upper-body and two-hand re- construction from sparse RGB and event streams. EvUBody combines 627 EvUBody-OakInk2 sequences augmented wi*

![EvUBody: Resolving Kinematic Ambiguity in Event-Assisted Joint Upper-Body and Hand Reconstruction - framework](res/2612.33069_framework.png)

*Result - Overview of causal RGB–event reconstruction. The latest available RGB observation an- chors hand regions, which are held until the next RGB update and shared by RGB and event feature samplin*

![EvUBody: Resolving Kinematic Ambiguity in Event-Assisted Joint Upper-Body and Hand Reconstruction - result](res/2612.33069_result.png)

**Why this ranks #13**: 面向具身操作轨迹提取的上肢-双手联合重建数据集与基准，首次在自然 RGB-Event 观测与高保真空间对齐 3D 运动学参考间取得平衡（含 627 条 EvUBody-OakInk2 序列及仿真/真实子集），配套因果重建框架以稀疏 RGB 空间锚点融合连续事件流；OakInk2 上 MPJPE 20.97 mm、PA-MPJPE 13.57 mm，较 RGB-only 基线（23.40/14.53 mm）降 10.38% 与 6.61%。

---

### 14. ReFT: Recursive Reconstruction of Parametric Feature Trees from B-Rep Models

**arXiv**: [2612.33158](https://arxiv.org/abs/2612.33158) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, cad-reconstruction, b-rep, parametric-feature-tree, recursive-decomposition, reverse-engineering, College of Computer Science and | **Categories**: cs.CV | **Pages**: 19

**Authors**: Jiahao Li; Qingwang Zhang; Yusheng Luo; Haoyu Li; Keyan Zeng; Ding Wang; Zhang Xiayang; Kun Zhao; Xiangdong Zhou

**Affiliation**: College of Computer Science and Artificial Intelligence, Fudan University; Midea Group

**Abstract**

> Recovering construction history from Boundary Representation (B-Rep) models is essential for downstream tasks such as parametric editing and simulation. Existing approaches typically recover either Constructive Solid Geometry (CSG) decompositions over simple primitives, which provide Boolean structure but are not readily editable as parametric features, or sequence representations, which often require extensive supervision, lack interpretability, and express feature relations only in a linear form. We propose ReFT, a recursive framework that reconstructs executable parametric feature trees from B-Rep models. ReFT represents construction history as a recursively defined feature tree, where each node explains the current portion of the shape and propagates the remaining residual geometry to child subproblems whose additive or subtractive roles are determined by the tree topology. At each node, a B-Rep feature proposal network first groups boundary faces into candidate operations. For each proposed group, ReFT recovers an executable sketch-based operation by treating extrusion and revolution uniformly as planar profiles swept over a motion family; the sweep frame is inferred from analytic surface types in the face group, and the profile is reconstructed from trimmed boundary evidence by projecting out the sweep direction. Experiments show that ReFT achieves an IoU of 99.44% on a challenging benchmark and generalizes well across multiple additional datasets, significantly surpassing existing state-of-the-art learning-based and geometry-based methods. Beyond geometric fidelity, ReFT recovers plausible feature decompositions with explicit Boolean relationships, producing interpretable and executable CAD programs that support feature-level editing.

**Key findings**

- **Finding**: ReFT 在主要基准上取得 99.44% IoU，在 DeepCAD 与 Fusion360 上分别达 99.78% 与 99.08%，而同为 B-Rep 方法的 ZoneGraph 为 90.02%、Brep2Seq 仅 26.75%。
- **Inference**: 把构造历史显式表示为递归特征树并沿树拓扑归纳加/减 Boolean 关系，比线性序列表示更可解释、可执行，且无需直接特征树监督即可反映底层建模意图。
- **Recommendation**: 做 CAD 逆向工程、参数化编辑或仿真前处理时，可参考其递归残差分解与统一 sweep 恢复，并在深层结构上关注 IoU 随递归深度的变化（浅层 88.01% 到全模型 99.44%）。

**Key figures**

*Framework - Overview of ReFT. ProposalNet groups B-Rep faces into feature proposals, from which valid extrude or revolve operations are recovered. Residual decomposition produces additive (R+) and subtr*

![ReFT: Recursive Reconstruction of Parametric Feature Trees from B-Rep Models - framework](res/2612.33158_framework.png)

*Result - Reconstruction fidelity vs. model complexity mea- sured by B-Rep face count.*

![ReFT: Recursive Reconstruction of Parametric Feature Trees from B-Rep Models - result](res/2612.33158_result.png)

**Why this ranks #14**: 从 B-Rep 模型递归重建可执行参数化特征树：每节点先由 B-Rep 特征提案网络把边界面分组为候选操作，再把拉伸与旋转统一为平面轮廓沿运动族的扫掠（扫掠框架由解析曲面类型推断、轮廓由边界证据投影重建），并按树拓扑把残余几何传给加/减子节点；主基准 IoU 99.44%，远超 ZoneGraph 90.02%、Brep2Seq 26.75%，通用性在 DeepCAD 与 Fusion360 达 99.78% 与 99.08%。

---

### 15. Progressive 4D Gaussian Splatting for Dynamic Scene Rendering

**arXiv**: [2612.33815](https://arxiv.org/abs/2612.33815) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, 4d-gaussian-splatting, progressive-compression, rate-scalable, dynamic-scene, distillation, College of Applied Technology | **Categories**: cs.CV | **Pages**: 9

**Authors**: Jiacong Chen; Xipeng Fan; Qingyu Mao; Shuai Liu; Xiandong Meng; Fanyang Meng; Youneng Bao; Yongsheng Liang

**Affiliation**: College of Applied Technology, Shenzhen University; College of Electronics and Information Engineering, Shenzhen University; Guangdong Engineering Technology Research Center of Edge Intelligence, Shenzhen Technology University; Pengcheng Laboratory

**Abstract**

> 4D Gaussian Splatting (4DGS) has achieved high photorealistic representation and impressive rendering speed for dynamic scene reconstruction. However, existing 4DGS-based methods are designed for fixed-rate representations, which prevents transmission for on-demand applications unless multiple rate-specific models are generated. In this paper, we propose Prog4DGS, a post-hoc framework that converts pretrained 4DGS representations into a single progressive representation, enabling flexible rate-quality control across multiple operating points. Prog4DGS achieves this by decomposing Gaussians into a compact base layer and successive enhancement layers, enabling progressive transmission of the representation. To construct effective progressive layers, we first introduce spatio-temporal importance-guided layering, which jointly considers spatial and temporal Gaussian contributions to organize primitives into ordered layers. Based on these ordered layers, we propose a stochastic level distillation strategy to refine the reconstructed quality of early levels by aligning them with the complete Gaussian model. Additionally, to facilitate progressive transmission, the refined layers are further compacted by progressive Gaussian layer compression while preserving reconstruction quality across progressive levels. Extensive experiments on multiple datasets and 4DGS baselines demonstrate that Prog4DGS delivers high-fidelity rendering across progressive levels, while substantially reducing storage cost compared with existing 4DGS-based methods.

**Key findings**

- **Finding**: 随机层级蒸馏把 Prog4DGS 第 0 层重建质量从 22.57 dB 提升到 30.41 dB；基础层大小设为 0.1N，细化后的层级经熵编码压缩，在多个数据集与 4DGS 基线上保持渐进渲染质量并显著降低存储。
- **Inference**: 现有 4DGS 表示是固定码率的，无法按需传输；把高斯分解为基础层和增强层并按时空贡献排序，可让单一模型在多个码率-质量工作点间灵活切换，而不必为每个码率单独生成模型。
- **Recommendation**: 需要动态场景按需传输或码率自适应时，可采用 Prog4DGS 的时空重要性分层加随机层级蒸馏，评估时同时报告各层级 PSNR 与存储大小（MB）。

**Key figures**

*Framework - Comparison of existing single-rate 4DGS meth- ods and Prog4DGS. Existing methods require separate mod- els for different quality targets, whereas Prog4DGS enables scalable quality control an*

![Progressive 4D Gaussian Splatting for Dynamic Scene Rendering - framework](res/2612.33815_framework.png)

*Result - Overview of the proposed Prog4DGS pipeline. Given a pretrained dynamic Gaussian model, Prog4DGS first estimates spatio-temporal Gaussian importance and constructs a progressive hierarchy wit*

![Progressive 4D Gaussian Splatting for Dynamic Scene Rendering - result](res/2612.33815_result.png)

**Why this ranks #15**: 把预训练 4DGS 转成单一渐进表示的后处理框架：高斯分解为紧凑基础层（基础层大小 0.1N）与连续增强层，按联合时空重要性的分层 + 随机层级蒸馏 + 渐进层级压缩细化，实现单模型多码率-质量可选；随机层级蒸馏将第 0 层 PSNR 从 22.57 dB 提到 30.41 dB，多数据集与 4DGS 基线显示各渐进层级高保真且显著降低存储。

---

### 16. CodecSplat: Exploiting Video-Coding References for Online Dynamic Gaussian Splatting

**arXiv**: [2612.35100](https://arxiv.org/abs/2612.35100) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, dynamic-gaussian-splatting, online-reconstruction, video-codec, per-frame-update, novel-view-synthesis, Lingnan University | **Categories**: cs.CG, cs.CV | **Pages**: 10

**Authors**: Hao Feng; Jingyu Hu; Ka-Hei Hui; Kun Zhou; Ruihui Li; Zhengzhe Liu

**Affiliation**: Lingnan University; The Chinese University of Hong Kong; Autodesk; Shenzhen University; Hunan University

**Abstract**

> Online dynamic scene reconstruction updates a 3D Gaussian scene frame by frame from multi-view videos under a tight per-frame time budget. At each frame, it must decide which Gaussians to update, how existing Gaussians move, and how new Gaussians are initialized. We observe that video codecs already answer these questions in 2D: when compressing a frame, a codec records which blocks cannot be predicted from earlier frames, where each block moved from, and which earlier content it refers to. Since multi-view videos are usually transmitted in compressed form, this information is available at decoding time with almost no extra computation. We present CodecSplat, which turns these codec records into 3D Gaussian updates through three contributions: (1) codec-evidence-driven update allocation, which uses prediction errors and coding modes to select Gaussians in regions that earlier frames cannot explain; (2) multi-view verified motion initialization, which combines per-view codec motion vectors into reliable 3D Gaussian displacements and rejects geometrically inconsistent views; and (3) codec reference-aware densification, which follows codec references to earlier Gaussians and initializes new Gaussians from their moved positions. Experiments on N3DV and Meet Room show that CodecSplat achieves state-of-the-art rendering quality with faster per-frame updates, without relying on optical-flow networks.

**Key findings**

- **Finding**: 在 N3DV 上 CodecSplat 达到 PSNR 33.31、SSIM 0.954、LPIPS 0.115，较 MoRGS-l（32.53、0.950、0.118）提升 0.78 dB，并把每帧训练时间从 8.5s 降到 3.9s（降低 54.1%）；Meet Room 上训练时间降低 64.5%。
- **Inference**: 视频编解码器已记录哪些块无法从前帧预测、块从哪移动、参考哪些先前内容，把这些 2D 码流记录直接转成 3D 高斯更新决策，可省去光流网络推理并在紧预算下提升在线重建质量。
- **Recommendation**: 做多视角压缩视频的在线动态重建时，可利用解码端 codec metadata 替代额外光流网络做运动初始化，同时保留跨视角几何一致性校验以剔除压缩导向而非物理准确的运动矢量。

**Key figures**

*Framework - Overview of CodecSplat. CodecSplat turns 2D coding cues into three decisions for updating Gt. (1) Which Gaussians to update? Prediction errors and coding-mode cues guide multi-view voting to*

![CodecSplat: Exploiting Video-Coding References for Online Dynamic Gaussian Splatting - framework](res/2612.35100_framework.png)

**Why this ranks #16**: 在线动态 3DGS：复用多视角压缩视频解码时现成的 codec 记录（预测误差与编码模式、运动矢量、参考内容）驱动三项决策——码流证据驱动更新分配、多视角验证的运动初始化、参考感知增密，无需光流网络；N3DV 上 PSNR 33.31 比 MoRGS-l 的 32.53 高 0.78 dB，单帧训练时间从 8.5s 降至 3.9s（降 54.1%），Meet Room 上降 64.5%。

---

### 17. Robust3R: Degradation-Robust Feed-Forward 3D Reconstruction

**arXiv**: [2612.37177](https://arxiv.org/abs/2612.37177) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, 3d-reconstruction, degradation-robust, feed-forward-model, video-restoration, distillation, Hong Kong Polytechnic University | **Categories**: cs.CV | **Pages**: 24

**Authors**: Kai Guan; Shuangkang Fang; Pengfei Wang; Wentao Zhu; Lei Zhang

**Affiliation**: The Hong Kong Polytechnic University; Eastern Institute of Technology, Ningbo

**Abstract**

> Feed-forward 3D reconstruction models can efficiently recover camera motion and dense scene geometry, but their predictions deteriorate substantially when videos undergo unknown compound degradations. Fine-tuning on degraded data can impair performance on clean inputs, whereas restoration-based pre-processing often introduces artifacts into multi-view geometric reasoning. We present Robust3R, a framework that integrates pretrained geometric foundation models with video restoration priors to achieve resilient reconstruction while preserving clean-scene performance. Robust3R operates through three progressive stages: (1) Cross-Quality Camera Distillation transfers camera representations and relative motion from a frozen clean teacher, restoring the cross-view consistency disrupted by degradations; (2) Restoration-Guided Depth Distillation further injects multi-level spatiotemporal restoration features into geometric decoding, complementing these global relations with fine-grained surface geometry; and (3) Geometry-Guided Appearance Restoration uses the recovered geometry and its confidence to refine restoration latents, providing geometry-consistent appearance for colored 3D reconstruction. Robust3R requires neither ground-truth camera poses nor depth annotations during training. At inference, it jointly recovers camera motion, dense scene geometry, and a restored video sequence from a degraded video in a single forward pass. Experiments across synthetic and real-world degradations demonstrate Robust3R's robust reconstruction performance under varying degradation severities. The code and model are available at https://polyu-vclab.github.io/Robust3R/.

**Key findings**

- **Finding**: 在 ScanNet 域上 Robust3R 相对最强微调基线把 ATE 从 0.0693 降到 0.0573（提升 17.3%）、AbsRel 从 0.0698 降到 0.0580（16.9%）；TUM-dynamics 上 AbsRel 从 0.1617 降到 0.1206、δ1.25 从 0.7963 升到 0.8427。
- **Inference**: 在训练中不依赖真值位姿/深度、用冻结干净教师做相机蒸馏并把视频恢复特征注入几何解码，能在保留干净输入精度的同时恢复退化视频的跨视角一致性，避免独立恢复预处理引入几何伪影。
- **Recommendation**: 在未知复合退化视频上部署前馈重建模型时，可采用冻结恢复先验 + 几何反馈的双向耦合设计，而非把恢复当作独立预处理；并检查其保留干净场景性能的特性。

**Key figures**

*Framework - Robust3R: Joint restoration and reconstruction from degraded videos. Given degraded input frames, Robust3R exchanges features between restoration and geometry to recover geometry-consistent*

![Robust3R: Degradation-Robust Feed-Forward 3D Reconstruction - framework](res/2612.37177_framework.png)

*Result - Training and inference pipelines of Robust3R. CQCD distills clean-teacher camera cues into encoder LoRA modules; RGDD injects multi-level VSR features through HA and DAs for dense depth refi*

![Robust3R: Degradation-Robust Feed-Forward 3D Reconstruction - result](res/2612.37177_result.png)

**Why this ranks #17**: 面向退化视频的鲁棒前馈 3D 重建：三阶段依次为跨质量相机蒸馏（干净教师迁移相机表示与相对运动）、恢复引导深度蒸馏（注入多级时空恢复特征到几何解码）、几何引导外观恢复（用恢复几何与置信度精修恢复 latent），训练不需真值位姿或深度监督；ScanNet 上相对最强微调基线 ATE 0.0693→0.0573（17.3%）、AbsRel 0.0698→0.0580（16.9%）。

---

### 18. EViL: Tomographic Error-Volume-in-the-Loop Densification for 3DGS

**arXiv**: [2612.39566](https://arxiv.org/abs/2612.39566) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, 3d-gaussian-splatting, densification, error-volume, computed-tomography, radiance-field, TU Braunschweig | **Categories**: cs.CV, cs.GR | **Pages**: 19

**Authors**: Florian Hahlbohm; Linus Franke; Lukas Radl; Darius Rückert; Tim Weyrich; Martin Eisemann; Marcus Magnor

**Affiliation**: TU Braunschweig; University of Würzburg; Graz University of Technology; Voxray; FAU Erlangen-Nürnberg

**Abstract**

> Densification decides where the primitives of a radiance field are spent, yet 3D Gaussian Splatting (3DGS) still places them by heuristics on existing primitives. Error maps show where a reconstruction is wrong, but not at what depth along the pixel rays. Computed tomography (CT) resolves the same ambiguity for X-ray projections by reconstructing a volume from many views. We introduce EViL, a densification method that follows this idea by maintaining a tomographically reconstructed 3D error volume in the loop. The error volume is fitted to the per-pixel training loss of every iteration. Gaussians are then densified according to the error the volume projects onto them and their positional gradients. At equal primitive budgets, EViL improves over 3DGS-MCMC and per-pixel error-aware densification. This in-the-loop reconstruction is enabled by Lagrangian-CT, a new cone-beam CT framework with exact ray integration of ellipsoidal primitives, a sorting-free tile-based differentiable renderer, and a physically-plausible detector model for real scanners. Lagrangian-CT improves on the state of the art on synthetic sparse-view scans in about two minutes per volume. On real scans, it outperforms NeAT by more than 1 dB with sparse views at a quarter of its training time and matches it with limited angles.

**Key findings**

- **Finding**: 在相等基元预算下 EViL 优于 3DGS-MCMC 与 per-pixel error-aware densification；其配套 Lagrangian-CT 在真实扫描稀疏视角下比 NeAT 高 1 dB 以上、训练时间约为其四分之一，合成稀疏视角扫描约两分钟重建一个体。
- **Inference**: 2D 误差图只显示哪些像素错、不显示沿射线的深度位置；用多视角损失反演 3D 误差体积可把基元分配到误差真正所在的 3D 位置，比先验启发式更高效。
- **Recommendation**: 做 3DGS 增密或稀疏视角重建时，可引入在环误差体积引导（每步仅加一次渲染与反向），并参考其 Lagrangian-CT 的精确椭球射线积分与无排序 tile 可微渲染实现。

**Key figures**

*Framework - EViL keeps an error volume in the loop of a 3D Gaussian Splatting [28] optimization. Left: the error map of each rendered view, i.e., its per-pixel training loss, serves as a projection of a*

![EViL: Tomographic Error-Volume-in-the-Loop Densification for 3DGS - framework](res/2612.39566_framework.png)

*Result - Lagrangian-CT primitives of equal covariance and total mass. Top: density falloffs 𝑓(Eq. (4), left) and their exact line integrals 𝐿over the closest distance 𝑟between ray and center (Eq. (5)*

![EViL: Tomographic Error-Volume-in-the-Loop Densification for 3DGS - result](res/2612.39566_result.png)

**Why this ranks #18**: 把 3DGS 增密从在已有基元上的启发式分裂，改为在优化环内维护一个断层重建的 3D 误差体积：把每次迭代的逐像素训练损失当作 X 射线投影拟合误差体积，再按其投影到高斯的误差与位置梯度增密（代价仅一次额外渲染与反向）；等基元预算下优于 3DGS-MCMC 与逐像素误差感知增密，配套 Lagrangian-CT 在真实稀疏扫描上比 NeAT 高 1 dB 以上、训练时间约四分之一。

---

### 19. Seeing Behind the Frames: Amortized Scene Completion from Sparse Posed Views with Depth-Distilled, Geometry-Prior Attention

**arXiv**: [2612.39658](https://arxiv.org/abs/2612.39658) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, scene-completion, sparse-views, depth-distillation, geometry-prior-attention, amortized-inference, New York University | **Categories**: cs.AI, cs.CV, cs.IT, cs.LG | **Pages**: 20

**Authors**: Sanjeev Manivannan; Vinay Chennamolla; Sharanya Gupta Shathavelli; Ashish Reddy Tummuri

**Affiliation**: New York University

**Abstract**

> A few photos of a room show only part of it, yet people readily guess what lies behind the sofa. Recent 3D foundation models rebuild the visible part of a scene well, but their training never asks about the rest. We study amortized completion: from k posed RGB frames, answer whether any 3D point is surface, including points no frame saw. We start with a small encoder that combines views using only their camera poses. Trained to predict unseen views, it locates objects better than raw features with poses when views are few, but its errors stay large, because a pose does not say how far away things are. This motivates our main model, which distils depth from a frozen LiDAR autoencoder, turns each patch into an uncertain 3D point, and lets patches of different views attend to each other when they may be the same place. We train it with questions that can be inferred from the given frames, and a teacher that sees the answers. On held-out ARKitScenes rooms, this training pipeline lifts the VGGT, CUT3R and Point3R architectures from 0.17-0.23 to 0.56 F1 on unseen surface, in every room. Inside the pipeline, our attention recovers more hidden surface than the VGGT and CUT3R mixers, at a cost linear in k.

**Key findings**

- **Finding**: 在留出 ARKitScenes 房间上，该训练管线把 VGGT、CUT3R、Point3R 三种架构的未见表面 F1 从 0.17–0.23 一致提升到 0.56，且注意力代价对视角数 k 线性；仅用位姿融合的小编码器在视角少时即可比原始特征+位姿更好定位物体。
- **Inference**: 相机位姿只说明方向不说明距离，故把冻结 LiDAR 自编码器的深度蒸馏为每 patch 的不确定 3D 点、再按可能同一位置做跨视角注意，是实现帧外表面补全的关键。
- **Recommendation**: 做稀疏视角场景补全或帧外表面预测时，可采用其「深度蒸馏 + 几何先验注意力」的摊销式设置，并在不同视角数 k 下检查 F1 扩展性与跨房间一致性。

**Key figures**

*Framework - One held-out test room seen from above, as frames are added (k = 2, 5, 20; floor and ceiling removed; each square is a 10 cm column). Left: what the k cameras saw. The VGGT architecture trai*

![Seeing Behind the Frames: Amortized Scene Completion from Sparse Posed Views with Depth-Distilled, Geometry-Prior Attention - framework](res/2612.39658_framework.png)

*Result - Combining views through pose, by predicting unseen views. (a) An ARKitScenes validation room from above, drawn to scale from its 3D boxes and camera trajectory. The three given views (blue)*

![Seeing Behind the Frames: Amortized Scene Completion from Sparse Posed Views with Depth-Distilled, Geometry-Prior Attention - result](res/2612.39658_result.png)

**Why this ranks #19**: 摊销式场景补全：从 k 张带位姿 RGB 帧判断任意 3D 点（含任何帧都未看到的点）是否为表面；基于仅用相机位姿融合的小编码器推断「位姿不说深度」，主模型从冻结 LiDAR 自编码器蒸馏深度、把每 patch 变成不确定 3D 点并让跨视角可能同地的 patch 互相注意；在留出 ARKitScenes 房间把 VGGT、CUT3R、Point3R 从 0.17-0.23 提升到 0.56 F1，注意力代价对 k 线性。

---

### 20. LiZARD: Probabilistic Implicit LiDAR Mapping with Non-Carving Distance Priors

**arXiv**: [2612.39901](https://arxiv.org/abs/2612.39901) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, lidar-mapping, implicit-neural-field, unsigned-distance-field, probabilistic-hazard, loop-closure, [unverified] | **Categories**: cs.CV, cs.RO | **Pages**: 18

**Authors**: Matthew McDermott

**Affiliation**: [unverified]

**Abstract**

> Robust 3D mapping across structured and unstructured environments remains a critical bottleneck for autonomous systems, as existing LiDAR representations struggle to balance sharp surfaces, porous foliage, compact memory, and loop-closable scaling. We present LiZARD (Implicit LiDAR Mapping with Probabilistic Hazard Fields), pairing a coarse, non-carving unsigned distance field (UDF) with a continuous local hazard field via a multi-resolution hash grid and frozen zero-shot decoder. The UDF eliminates empty-space search and free-space hash collisions without carving thin structures, while the hazard field captures sub-voxel solid surfaces, porous multi-return foliage, and ray drop. Anchoring each submap to a mutable keyframe pose via 3D Voronoi routing prevents capacity saturation and catastrophic forgetting while enabling zero-retrain $\mathrm{SE}(3)$ loop closure. With one unified configuration, LiZARD achieves state-of-the-art LiDAR-only reconstruction across five real-world environments and matches or outperforms multi-modal LiDAR+RGB baselines at $4.4$--$13.7\times$ smaller maps and $11.8$--$47.0\times$ faster training. Code: https://github.com/mcdermatt/LiZARD

**Key findings**

- **Finding**: 单一统一配置下 LiZARD 在五个真实环境上 LiDAR-only 重建达到 SOTA，并在与多模态 LiDAR+RGB 基线比较时以 4.4–13.7× 更小的地图与 11.8–47.0× 更快的训练匹配或超越它们。
- **Inference**: 非 carving UDF 负责粗几何与免空空间搜索、hazard 场负责亚体素实体表面与可穿透多回波，两者互补可同时应对锐利表面、多孔植被、紧凑内存与可回环缩放这几项以往互相冲突的需求。
- **Recommendation**: 做户外/非结构化环境 LiDAR 建图时，可参考非 carving UDF + hazard 场的解耦表示，并用 3D Voronoi 路由支持大幅位姿更新与回环而无需重训。

**Key figures**

*Framework - Cross-regime LiDAR mapping accuracy: LiZARD-HD vs. PIN-SLAM (0.15 m) [19]. Across both (a) unstructured, porous coniferous forest and (b) structured historic stone architecture, LiZARD’s hyb*

![LiZARD: Probabilistic Implicit LiDAR Mapping with Non-Carving Distance Priors - framework](res/2612.39901_framework.png)

*Result - Probabilistic LiDAR return formulation along a ray of distance s. Top: A LiDAR ray passes through a semi-transparent glass pane, volumetric foliage, and an opaque wall. Middle: The underlyin*

![LiZARD: Probabilistic Implicit LiDAR Mapping with Non-Carving Distance Priors - result](res/2612.39901_result.png)

**Why this ranks #20**: 把粗略非 carving 无符号距离场（UDF）与连续局部 hazard 场（多分辨率 hash 网格 + 冻结零样本解码器）配对：UDF 免空空间搜索且不 carve 薄结构，hazard 场刻画亚体素实体表面、多孔多回波植被与射线丢失，并以 3D Voronoi 路由把每个 submap 锚到可变关键帧位姿实现零重训 SE(3) 回环；5 个真实环境 LiDAR-only 达 SOTA，相对 LiDAR+RGB 基线地图小 4.4-13.7x、训练快 11.8-47.0x。

---

### 21. One Native MLLM to Unify Streaming Spatial Reasoning and Reconstruction

**arXiv**: [2612.41456](https://arxiv.org/abs/2612.41456) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, mllm, streaming-reconstruction, depth-estimation, camera-pose, spatial-reasoning, Huazhong University of Science and | **Categories**: cs.CV | **Pages**: 21

**Authors**: Yiran Guan; Cheng Wang; Yuhan Liu; Pei Fu; Zhenbo Luo; Jian Luan; Dingkang Liang; Xiang Bai

**Affiliation**: Huazhong University of Science and Technology; SeerRay-Lab, Xiaomi

**Abstract**

> Answering spatial questions about a video stream requires understanding its geometry, and recovering depth and camera pose makes this understanding explicit. Yet 3D reconstruction models only recover geometry without reasoning, whereas multimodal large language models (MLLMs) output no or only partial geometry, or rely on a separate 3D module. We present Uspace, a native MLLM that unifies streaming spatial reasoning and 3D reconstruction. In a single causal pass over the incoming video, prediction heads decode per-frame dense depth and camera pose directly from the MLLM's hidden states, while the model draws on the same states to answer questions and decide when to respond as frames arrive. Uspace thus requires no external geometry module, as the MLLM itself serves as the online 3D reconstructor. Since online geometry relies on correspondence across frames while standard ViTs process frames independently, we introduce StreamLink, which adds early temporal modeling to the vision encoder and links each frame to past frames before its tokens enter the LLM. We train Uspace on a mixture of geometric and spatial instruction data, and find that geometric supervision in turn improves spatial reasoning. Uspace-4B matches the streaming reconstruction model CUT3R in Co3Dv2 pose and surpasses it in KITTI video depth, while the same weights reach 74.2 on VSI-Bench, the best among the compared spatial MLLMs. It further attains an answer-timing accuracy of 96.1% on Stream3D-Bench and processes each streamed frame in about 33 ms on a single GPU. These results suggest that 3D reconstruction and spatial reasoning, long handled by separate models, can be served by one simple MLLM.

**Key findings**

- **Finding**: Uspace-4B 在 Co3Dv2 相机位姿上与流式重建模型 CUT3R 持平，并在 KITTI 视频深度上超过它；同一权重在 VSI-Bench 得 74.2，Stream3D-Bench 应答时机准确率 96.1%，单 GPU 上每帧流式处理约 33 ms。
- **Inference**: 让 MLLM 自身通过预测头输出几何、并在视觉编码器里用 StreamLink 把当前帧与锚帧/近帧/相机 token 关联，可让在线几何监督反哺空间推理，而不必依赖独立 3D 模块。
- **Recommendation**: 做流式视频空间问答或在线重建时，可评估「原生 MLLM + 几何预测头 + 早期时序 link」的统一方案，并用其 Stream3D-Bench 应答时机指标检验何时应答。

**Key figures**

*Framework - Uspace predicts the depth and camera pose of each incoming frame and answers spatial questions once it has seen enough (left), and the per-frame geometry accumulates into a 3D reconstruction*

![One Native MLLM to Unify Streaming Spatial Reasoning and Reconstruction - framework](res/2612.41456_framework.png)

*Result - Architecture overview of Uspace. Inside the vision encoder, StreamLink links the patches of each frame to the anchor frame, recent frames, and the camera tokens. The LLM reads frames, <camer*

![One Native MLLM to Unify Streaming Spatial Reasoning and Reconstruction - result](res/2612.41456_result.png)

**Why this ranks #21**: 原生 MLLM 统一流式空间推理与 3D 重建：单次因果前向中由预测头直接从隐藏状态解码每帧稠密深度与相机位姿，同时用同一隐藏状态回答空间问题并决定何时应答，无需外部几何模块；StreamLink 在视觉编码器内加入早期时序建模把每帧与锚帧/近帧/相机 token 关联。Uspace-4B 在 Co3Dv2 位姿追平 CUT3R、KITTI 视频深度超越，VSI-Bench 74.2，Stream3D-Bench 应答时机准确率 96.1%，单 GPU 约 33 ms/帧。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- aigc_3d axis final count: 21
- Wild-cards in this axis: 0
- Figure assets: 2026-12-25/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-25_aigc_3d_entry.md`.
