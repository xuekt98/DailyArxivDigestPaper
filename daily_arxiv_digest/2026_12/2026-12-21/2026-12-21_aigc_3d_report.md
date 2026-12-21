# Mine Arxiv Daily Digest - 2026-12-21 (AIGC 生成 / 编辑 / 3D 重建 Axis, 20 papers)

**Generated**: 2026-12-21 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-18 (announced 2026-12-21 01:00 UTC)

**Batch window**: 2026-12-12T19:00:00Z .. 2026-12-18T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: aigc_3d (20 papers, base 30, cap 35)

**Directions**: aigc_generation (7), aigc_editing (3), recon_3d (10)

**Selection**: 20 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 图像 / 视频 / 3D / 4D 内容的生成与编辑，以及从观测中恢复几何的 3D 重建

**Wild-card**: 0 篇 —— aigc_generation 122 篇、aigc_editing 35 篇、recon_3d 129 篇够格候选，够格候选合计 286 篇并不短缺，但按两级弹性配额的基准分配本轴只拿到 20 个席位（基准 30）；缺的 10 个名额让给其他轴，没有启用补位名额。

本轴 20 篇 vs 基准 30，缺 10 个名额：aigc_generation 7 篇（基准 18）、aigc_editing 3 篇（基准 5）、recon_3d 10 篇（基准 7，超基准 3）。本轴 rel≥9 共 9 篇（aigc_generation 1、recon_3d 8）全部入选，没有 rel≥9 落选；aigc_editing 没有 rel9 候选。够格候选 286 篇、rel≥8 共 39 篇，缺的 10 个名额按「薄 direction 让出而不是被填充」让给其他轴。

---

## AIGC 生成（图像 / 视频 / 3D / 4D） · `aigc_generation` (7 papers)

7 篇覆盖可控生成、加速与推理监督。VFXGen（唯一 rel9）用 agent 把文本与参考图生成为可编辑的 After Effects 工程，结构化 JSON 接口比 GUI/MCP 交互省约 90% token、工程复杂度降 70–84%，并建立首个程序化 VFX 基准；FLiTo 用 2D 监督做单步 3D 生成，FID 比最强基线低 47%、B200 上 67.5 ms；BanDiT 冻结 DiT 做一次弹性剪枝，适配器仅 0.9% 参数，去掉 40% 计算仍近稠密质量；CubeSA 用 token 级稀疏注意力，MiniMax-H3 上 VBench-32 平均高 3.0 dB；EnactPhys 以状态中介执行物理过程，PhysDelta 四项控制指标领先 15–37.7%；ViSPaC 用彩色标定地标投影编码相机轨迹；Spatial-Pyramid 以 1D 空间金字塔表示做自回归图像生成，ImageNet gFID 1.21。

### 1. Procedural VFX Generation with AI Agents

**arXiv**: [2612.22765](https://arxiv.org/abs/2612.22765) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, procedural-vfx, agentic-generation, after-effects, editable-projects, S-Lab | **Categories**: cs.CV | **Pages**: 20

**Authors**: Yuekun Dai; Weifeng Chen; Yijun Li; Xinyu Gong; Dong Liu; Shangchen Zhou; Chen Change Loy

**Affiliation**: S-Lab, Nanyang Technological University; Adobe

**Abstract**

> Professional visual effects (VFX) are authored as layered, procedural projects whose components, parameters, and timelines remain editable. Existing generative approaches instead synthesize flattened videos, limiting fine-grained control, reuse, and integration into authoring workflows. We introduce VFXGen, an agentic framework that generates editable 2D and 3D VFX directly as executable Adobe After Effects projects. VFXGen exposes projects through a structured JSON representation and decomposes generation into two stages: a Planner converts a text prompt and reference image into a compositional plan, and an Executor realizes the plan as operations and parameters that reconstruct a valid project. With the same base model, this structured-file interface reduces token consumption by about 90% and project complexity by 70 to 84% compared with GUI- or MCP-based interaction. Since high-quality artist-authored After Effects projects are scarce, we further introduce a hybrid training strategy that learns temporal and spatial structure from Unreal Engine assets, VFX composition from online tutorials, and executable operations and parameters from After Effects projects. We also establish, to our knowledge, the first benchmark for procedural VFX generation, comprising 120 film-compositing and 80 game-style cases, each pairing a text prompt with a reference image. After fine-tuning, VFXGen achieves the highest video-quality score among the compared agents and a 47.8% top-1 user preference, matching or surpassing strong general-purpose coding agents while retaining full editability. These results establish structured project generation as a practical alternative to flattened VFX synthesis.

**Key findings**

- **Finding**: VFXGen 用结构化 JSON 接口暴露 After Effects 项目，同一底模下比 GUI 或 MCP 交互减少约 90% token 消耗，并将项目复杂度降低 70–84%。
- **Inference**: 把生成目标从扁平视频改为可执行工程文件，可在保留编辑性的同时压缩 agent 交互成本，适合接入专业 VFX 工作流。
- **Recommendation**: 做可控视频或特效生成的读者可关注其 JSON 工程表示与 120 个电影合成加 80 个游戏风格用例的基准，并把项目复杂度纳入 agent 评测。

**Key figures**

*Framework - VFXGen generates a VFX asset as an editable After Effects project rather than a video. The project is a parametric graph of 3D components such as shapes, sprites, emitters, and textures, com*

![Procedural VFX Generation with AI Agents - framework](res/2612.22765_framework.png)

*Result - Movie VFX above and game VFX below. The effect level is the complete asset, decomposed at the component level into components of textures, shapes, sprites, and emitters at the building block*

![Procedural VFX Generation with AI Agents - result](res/2612.22765_result.png)

**Why this ranks #1**: VFXGen 将文本与参考图生成可执行的 Adobe After Effects 项目（结构化 JSON），由 Planner 与 Executor 两阶段完成；同底模下较 GUI/MCP 交互省约 90% token、项目复杂度降 70–84%，并建立含 120 个电影合成与 80 个游戏风格用例的首个 procedural VFX 基准。

---

### 2. Learning Spatial-Pyramid Visual Representations for Autoregressive Image Generation

**arXiv**: [2612.30465](https://arxiv.org/abs/2612.30465) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, autoregressive-generation, visual-tokenizer, spatial-pyramid, image-generation, University of Electronic Science and | **Categories**: cs.CV | **Pages**: 30

**Authors**: Jinhua Zhang; Leheng Zhang; Wei Long; Zihong Zhang; Xinchun Ji; Xun Jiang; Shuhang Gu

**Affiliation**: University of Electronic Science and Technology of China; Chinese Academy of Sciences; Tongji University

**Abstract**

> Autoregressive image generation relies on two coupled components: visual token representation and token distribution modeling. Many existing tokenizers preserve spatial correspondence through single-scale grids or aggregate global information with flat sequences, leaving the organization of tokens across spatial granularities largely unexplored. Although end-to-end training aligns representation learning with generation objectives, it does not by itself determine how hierarchical visual information should be organized for conditional prediction. We introduce a spatial-pyramid 1D visual representation that organizes global tokens and regional tokens at multiple spatial granularities within a single 1D sequence. The corresponding context model generates global tokens causally and predicts each regional level in parallel, conditioned on all coarser groups, yielding a global-to-local factorization. This factorization retains all latent tokens while reducing sequential decoding depth compared with token-wise prediction. We jointly optimize the tokenizer and context model so that the learned representation adapts to the proposed factorization. With distribution-alignment post-training and classifier-free guidance, our large model achieves a gFID of 1.21 on ImageNet at $256\times256$ resolution using 19 sequential decoding steps.

**Key findings**

- **Finding**: 该表示把 1 组全局 token 与 3 个逐级更细的区域 token 组编入单条 1D 序列，全局因果预测、各区域级在所有更粗组条件下并行预测，大模型在 ImageNet 256×256 上以 19 步取得 gFID 1.21。
- **Inference**: 将层次化空间结构写入 1D 序列并在粗层条件下并行预测细层，可在保留全部 latent token 的同时缩短自回归深度，是 tokenizer 与 context model 联合设计的有效路线。
- **Recommendation**: 做自回归图像生成的读者可对比其 global-to-local 分解与分布对齐后训练加 CFG 的组合，并复现统一 tokenizer-context 端到端训练带来的收益。

**Key figures**

*Framework - Spatial-pyramid 1D visual representation for reconstruction and autoregressive gen- eration. The encoder extracts one global group and three progressively finer regional groups, with Ns toke*

![Learning Spatial-Pyramid Visual Representations for Autoregressive Image Generation - framework](res/2612.30465_framework.png)

*Result - Overall framework for end-to-end autoregressive image generation with spatial- pyramid 1D representations. The encoder produces global tokens and three progressively finer levels of region-s*

![Learning Spatial-Pyramid Visual Representations for Autoregressive Image Generation - result](res/2612.30465_result.png)

**Why this ranks #2**: 提出空间金字塔 1D 视觉表示：1 组全局 token 因果生成、3 级逐级更细的区域 token 条件并行预测，降低序列解码深度；ImageNet 256×256 上大模型仅 19 步顺序解码取得 gFID 1.21。

---

### 3. BanDiT: Pruning Frozen Diffusion Transformers Once for Any Budget

**arXiv**: [2612.25139](https://arxiv.org/abs/2612.25139) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, diffusion-transformer, model-pruning, budget-adaptive, inference-efficiency, University of Amsterdam | **Categories**: cs.CV, cs.LG | **Pages**: 25

**Authors**: Walter Simoncini; Dheeraj Varghese; Pedro M. P. Curvo; Gertjan J. Burghouts; Cees G. M. Snoek

**Affiliation**: University of Amsterdam; TNO, Intelligent Imaging

**Abstract**

> Diffusion Transformers (DiTs) incur high inference costs by evaluating a large network at every sampling step. Pruning reduces this cost, but existing methods either correct the pretrained weights separately for each target sparsity, or train the network itself to support several sparsities. We propose BanDiT (Budget-adaptive nested DiT), which makes a pretrained DiT elastic while keeping its weights frozen. BanDiT ranks the components of the network by their effect on the generated sample, the endpoint of the sampling trajectory, and obtains any sparsity by removing the lowest-ranked units first. Every sparsity is thus served by the same weights, and can change from one sampling step to the next. To recover the quality lost to pruning, we train a small adapter with 0.9% of the parameters, conditioned on the current sparsity. On ImageNet 256x256, a single frozen DiT-XL/2 with 40% of its compute removed reaches near-dense quality and outperforms pruning methods that correct the weights separately for each sparsity.

**Key findings**

- **Finding**: BanDiT 保持 DiT 权重冻结，用 endpoint saliency 给 MLP 神经元与注意力头排序并共用同一权重覆盖所有稀疏度；仅训练 0.9% 参数的 adapter，DiT-XL/2 去掉 40% 计算后在 ImageNet 256×256 接近稠密质量。
- **Inference**: 一次排序即可服务任意预算并允许逐采样步改变稀疏度，避免为每个稀疏度分别校正权重的重复训练成本。
- **Recommendation**: 需要在固定预训练 DiT 上做弹性推理的读者可尝试其 endpoint saliency 排序加稀疏度条件 adapter 方案，并用 FID-50k 在 50 步 DDIM/Euler 下复核质量。

**Key figures**

*Framework - BanDiT makes a frozen DiT elastic. Endpoint saliency (Sections 4.1 and 4.2): we score every MLP neuron and attention head by how much its removal changes the generated sample, i.e., the endpo*

![BanDiT: Pruning Frozen Diffusion Transformers Once for Any Budget - framework](res/2612.25139_framework.png)

*Result - Pruned models degrade gracefully with tuned guidance. FID-50k of DiT-XL/2 at 50 DDIM steps and SiT-XL/2 at 50 Euler steps, with the guidance scale tuned for each sparsity or fixed at the dens*

![BanDiT: Pruning Frozen Diffusion Transformers Once for Any Budget - result](res/2612.25139_result.png)

**Why this ranks #3**: BanDiT 用 endpoint saliency（移除单元对生成样本的影响）为冻结 DiT 的 MLP 神经元与注意力头排序，按任意预算删最低排名单元，仅训练占 0.9% 参数的稀疏度条件 adapter；单个冻结 DiT-XL/2 去掉 40% 计算后接近稠密质量。

---

### 4. CubeSA: Token-Level Sparse Attention for Multimodal Diffusion Transformers

**arXiv**: [2612.25814](https://arxiv.org/abs/2612.25814) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, sparse-attention, diffusion-transformer, token-level-sparsity, inference-efficiency, Independent Researcher | **Categories**: cs.AI | **Pages**: 11

**Authors**: Kerry Yi

**Affiliation**: Independent Researcher

**Abstract**

> Diffusion Transformers (DiTs) with full spatiotemporal attention achieve high-fidelity video and audiovisual generation, yet quadratic cost overlong token sequences dominates inference latency. Because attention weights concentrate on a small fraction of critical tokens, sparse attentionaccelerates generation by skipping negligible query-key pairs. Existing video DiT methods primarily select coarse token blocks; because criticaltokens are scattered across space and time, block selection wastes computation on irrelevant neighbors, misses isolated details, or requires costlyonline permutation. Conversely, selecting individual tokens independently per query yields low arithmetic intensity on GPUs because ungroupedqueries cannot share key-value memory loads, and incurs high per-query scoring cost. We propose CubeSA, a token-level sparse attention frameworkfor pretrained DiTs. CubeSA groups local spatiotemporal queries into cubes sharing a dynamically selected list of individual keys, amortizingkey-value memory traffic and scoring across the cube while evaluating distinct weights per query. Keys are selected online by a low-rank indexercalibrated via layerwise self-distillation without backbone backpropagation. Across joint audiovisual generation, image- and reference-conditionedtasks, and few-step schedules, CubeSA achieves $1.40\text{--}1.63\times$ measured DiT speedups and $+2.7\text{--}5.7$ dB audiovisual PSNR overdynamic BF16 block sparsity, winning 119 of 128 held-out audiovisual clips ($+2.91$ dB, 95% CI $[2.50, 3.31]$).

**Key findings**

- **Finding**: CubeSA 在 MiniMax-H3 上实现 1.40–1.63× 实测 DiT 加速，较动态 BF16 block 稀疏提升 +2.7–5.7 dB 音视频 PSNR，并在 128 条留出音视频片段中赢下 119 条（+2.91 dB，95% CI [2.50, 3.31]）。
- **Inference**: 按查询组共享 KV 加载同时保持每查询独立权重，可在 token 级稀疏下兼顾 GPU 算术强度与质量，避免 block 选择的邻居浪费和漏掉孤立细节。
- **Recommendation**: 部署长序列或多模态 DiT 的读者可关注其共享列表 3D query cube 与自蒸馏低秩 indexer 设计，将其作为训练无关的注意力加速插件评估。

**Key figures**

*Framework - MiniMax-H3 T2VA on VBench-32. (a) At High, CUBESA beats BF16 SpargeAttn on all 32 clips (+3.00 dB, paired 95% CI*

![CubeSA: Token-Level Sparse Attention for Multimodal Diffusion Transformers - framework](res/2612.25814_framework.png)

*Result - Query grouping on H3 at 90% sparsity: (a) CUDA-event layer speedup over FA3 across M; (b) shared-oracle mass recall on 4,096 interior queries (87.5% at M = 64 vs. 76.0% for a 64 × 64 block o*

![CubeSA: Token-Level Sparse Attention for Multimodal Diffusion Transformers - result](res/2612.25814_result.png)

**Why this ranks #4**: CubeSA 把局部时空 query 编成共享动态 key 列表的 cube，在线用低秩 indexer 选 key（layerwise self-distillation 校准、不回传骨干）；在 MiniMax-H3 的音视频与条件生成上取得 1.40–1.63× 实测加速，较动态 BF16 block 稀疏高 +2.7–5.7 dB 音视频 PSNR。

---

### 5. FLiTo: Fast High-Fidelity 3D Generation via Image Supervision

**arXiv**: [2612.29504](https://arxiv.org/abs/2612.29504) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, image-to-3d, few-step-generation, 2d-supervision, distillation, Apple | **Categories**: cs.CV | **Pages**: 26

**Authors**: Dorian Chan; Niki Nezakati; Muhammed Kocabas; Vishwanath Saragadam; Oncel Tuzel; Jen-Hao Rick Chang

**Affiliation**: Apple; University of California, Riverside

**Abstract**

> Recent advances in latent 3D generative modeling have enabled high-quality 3D content generation from images. However, state-of-the-art models typically require many generation steps, resulting in substantial inference cost and limiting their use in interactive applications. While distillation can reduce the number of sampling steps, generation quality degrades significantly in the few-step regime, particularly for single-step generation. In this work, we study how 2D supervision can be effectively incorporated to improve single- and few-step latent 3D generation. We derive a variational objective that naturally unifies conditioning-image reconstruction with distribution matching against a teacher 3D generator. Building on this formulation, we incorporate complementary forms of 2D supervision, including feature-distribution matching, semantic consistency, and human preference. Through extensive ablations, we analyze the contribution of each supervision signal and show that 2D supervision is particularly effective in the challenging single-step regime. Our final single-step generator achieves state-of-the-art speed and generation quality among single-step 3D generators, reducing FID by 47% over the strongest baseline while running in 67.5 ms on an NVIDIA B200 GPU and 2.4 seconds on a MacBook Pro with M5 Max.

**Key findings**

- **Finding**: FLiTo 的单步 3D 生成器相比最强基线将 FID 降低 47%，在 NVIDIA B200 上耗时 67.5 ms、在 MacBook Pro M5 Max 上 2.4 秒，并能生成 70 个 3D latent 于 LiTo 生成 1 个所需的时间内。
- **Inference**: 在单步 regime 下 2D 图像监督（特征分布匹配、语义一致性、人类偏好）可有效缩小单步与迭代式 image-to-3D 的质量差距，框架可视为带 KL 先验的图像空间奖励最大化。
- **Recommendation**: 做实时或交互式 3D 生成的读者可参考其变分目标与消融，优先评估在单步设置中加入 CLIP/SigLIP 等 2D 监督信号的收益。

**Key figures**

*Framework - FLiTo generates 70 3D latents in the time LiTo generates one. Left: Our single-step model achieves 70× speedup while closely matching the quality of the original multi-step LiTo model (Chang*

![FLiTo: Fast High-Fidelity 3D Generation via Image Supervision - framework](res/2612.29504_framework.png)

*Result - Overview of our framework. We propose 2D image supervision for improving the quality of a few-step image-to-3D generator. We increase the likelihood of the input image via a reconstruction lo*

![FLiTo: Fast High-Fidelity 3D Generation via Image Supervision - result](res/2612.29504_result.png)

**Why this ranks #5**: FLiTo 用变分目标统一条件图像重建与对教师 3D 生成器的分布匹配，并引入特征分布匹配、语义一致性与人类偏好等 2D 监督；单步生成器较最强基线 FID 降 47%，B200 上 67.5 ms、MacBook Pro M5 Max 上 2.4 秒，图注称生成 70 个 3D latent 的时间 LiTo 仅能生成 1 个。

---

### 6. EnactPhys: Executing Evolving Physical Processes in Video Diffusion

**arXiv**: [2612.29952](https://arxiv.org/abs/2612.29952) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, video-diffusion, physics-control, object-state, parameter-conditioning, Peking University | **Categories**: cs.AI, cs.CV | **Pages**: 40

**Authors**: Zhaoyi Zhang; Sitong Fang; Jiayi Zhou; Yaodong Yang; Juntao Dai; Jiaming Ji; Boyuan Chen

**Affiliation**: Peking University; Physis Lab

**Abstract**

> Physical control in video generation requires translating user-specified parameters into corresponding motion responses. These responses arise through an evolving physical process in which parameter effects depend on the current state. Existing parameter-conditioning approaches leave this intermediate process largely implicit. Motivated by this task structure, we introduce EnactPhys, a video diffusion architecture for state-mediated physical-process execution. In our rigid-body instantiation, object states evolve through parameter-conditioned updates and inter-object interactions. We also introduce PhysDelta, a benchmark that jointly measures the accuracy and selectivity of physical control in simulation and matched real-world experiments. EnactPhys leads all four PhysDelta control metrics, improving over the strongest baseline for each metric by 15.0%--37.7%, while maintaining competitive video quality and physical plausibility. It achieves the highest Verified Score on Physics-IQ (Solid Mechanics) among the evaluated methods, and ranks first in Invariance Score and second in Dynamical Score on MORPHEUS. State intervention experiments further show that learned state transformations transfer to held-out inputs and steer generated motion toward that induced by the target parameters, while keeping the original physical parameters fixed. Project page: https://enactphys.github.io.

**Key findings**

- **Finding**: EnactPhys 在 PhysDelta 四项控制指标上均领先，较各项最强基线提升 15.0%–37.7%；同时在 Physics-IQ（Solid Mechanics）获最高 Verified Score，在 MORPHEUS 上 Invariance 第一、Dynamical 第二。
- **Inference**: 把参数到运动的映射显式建模为物体状态演化过程（状态干预实验可迁移到 held-out 输入并保持原参数不变），比隐式参数条件更能实现准确且可选择的物理控制。
- **Recommendation**: 研究可控视频生成的读者可复用 PhysDelta 的精度与选择性双指标，并关注其状态分支向非刚性体扩展及仿真-真实配对评估。

**Key figures**

*Framework - EnactPhys generates distinct object motions as physical parameters vary individ- ually or jointly. Upper: Single-parameter sweeps (left) and paired-parameter grids (right) show separate gene*

![EnactPhys: Executing Evolving Physical Processes in Video Diffusion - framework](res/2612.29952_framework.png)

*Result - Overview of the EnactPhys architecture. Eight consecutive Wan blocks are augmented with an object-state branch. Conditioned on physical parameters, object states evolve over time and interac*

![EnactPhys: Executing Evolving Physical Processes in Video Diffusion - result](res/2612.29952_result.png)

**Why this ranks #6**: EnactPhys 在 8 个连续 Wan block 上增加物体状态分支，让状态随物理参数条件演化并处理物体间交互，显式执行物理过程；在自建 PhysDelta 的 4 项控制指标上超最强基线 15.0%–37.7%，并在 Physics-IQ（Solid Mechanics）取得最高 Verified Score。

---

### 7. ViSPaC: Visual Spatial Pose Codec for Camera-Controlled Video Generation

**arXiv**: [2612.30852](https://arxiv.org/abs/2612.30852) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, camera-control, video-generation, pose-codec, spatial-codebook, Amap | **Categories**: cs.CV | **Pages**: 22

**Authors**: Jiawei Zhang; Yu Liu; Luyang Tang; Jiaqi Chen; Yongchang Zhang; Mingchao Sun; Hongyu Pan; Mu Xu

**Affiliation**: Amap, Alibaba Group

**Abstract**

> Camera encodings and scene geometry have enabled substantial progress in camera-controlled video generation. We view camera control as a representation problem of relating geometric motion to visual dynamics, and propose ViSPaC, a Visual Spatial Pose Codec for joint modeling of camera motion and video. ViSPaC represents camera trajectories as evolving projections of colored landmarks in a synthetic 3D reference structure. These projections expose the visual effects of camera motion, while landmark identities and image positions establish correspondences for geometric recovery, without requiring reconstruction of the underlying scene. We identify two coupled constraints on this representation: visual compression limits the number of reliably distinguishable landmark identities, while their spatial distribution determines coverage across camera views. ViSPaC separates color identity from spatial placement and uses a spatial codebook to adapt the reference structure's scale and layout within a limited identity budget. A shared video diffusion transformer models video and visual pose, supporting both camera-controlled generation and video-conditioned pose recovery. Controlled comparisons show that ViSPaC improves camera control and pose recovery over alternative representations, with further gains from its identity budget and spatial adaptation. On DL3DV and Tanks and Temples, ViSPaC outperforms both implicit camera-conditioning and explicit scene-geometry methods, reducing relative translation and rotation errors by an average of 24.7% and 31.7%, respectively, over the previous state of the art.

**Key findings**

- **Finding**: ViSPaC 在 DL3DV 与 Tanks and Temples 上较此前 SOTA 将相对平移与旋转误差平均降低 24.7% 和 31.7%，同一共享模型同时支持相机控制生成与视频条件位姿恢复。
- **Inference**: 用彩色 3D 地标的投影作为位姿视觉表示，可在不重建场景的前提下让相机运动与视觉动力学共享视频扩散骨干，并由地标身份与位置建立几何对应。
- **Recommendation**: 做相机可控视频生成的读者可对比其身份预算加空间码本的设计，重点检查身份数量限制与空间分布对位姿恢复与生成质量的影响。

**Key figures**

*Framework - ViSPaC represents camera motion as evolving projections of colored landmarks in a syn- thetic 3D reference structure. Left: a shared model supports camera-controlled video generation and cam*

![ViSPaC: Visual Spatial Pose Codec for Camera-Controlled Video Generation - framework](res/2612.30852_framework.png)

*Result - Overview of ViSPaC. (a) RGB video and visual pose follow the same camera trajectory; landmark A illustrates persistent identity across views. (b) A shared frozen Wan VAE (Wan et al., 2025) e*

![ViSPaC: Visual Spatial Pose Codec for Camera-Controlled Video Generation - result](res/2612.30852_result.png)

**Why this ranks #7**: ViSPaC 把相机轨迹编码为合成 3D 参考结构中彩色地标的演化投影，用空间码本在有限身份预算内调整参考结构布局，与视频共享冻结 Wan VAE 和同一扩散 Transformer；DL3DV 与 Tanks and Temples 上相对平移与旋转误差平均降 24.7% 和 31.7%。

---

## AIGC 编辑（指令编辑 / 修补 / 个性化） · `aigc_editing` (3 papers)

3 篇分攻检测盲区、缓存加速与参考补全，无 rel9 候选。NoSeam 用同一批源视频与身份同时构造粘贴式与整帧编辑，29 个检测器在 10,051 段真视频上以 1% 假阳评测：最强 4 个粘贴式检测器召回从 67.2% 掉到 21.9%，而在 NoSeam 上训练可把 Effort 对 7 个未见整帧编辑器的召回从 35.8% 提到 67.0%；DARTCache 用单一轨迹代理目标联合规划反演与去噪两阶段的刷新点，免训练加速 2.80×/2.67×，LPIPS 0.107/0.137；WEAVE 用冻结几何模型的位姿与深度把可变数量参考图重投影为 Q-Warp 与 R-Warp，免场景微调在 MegaDepth 与 RealBench 上达 SOTA。

### 8. NoSeam: Exposing a Detection Gap in Whole-Frame Person Editing

**arXiv**: [2612.22751](https://arxiv.org/abs/2612.22751) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-3D, deepfake-detection, person-editing, benchmark, face-forgery, Mohamed bin Zayed University of | **Categories**: cs.CV | **Pages**: 27

**Authors**: Yanan Wang; Tianyi Wang; Shengcai Liao; Guangyi Liu; Khaled Shuaib; Xiaodan Liang

**Affiliation**: Mohamed bin Zayed University of Artificial Intelligence; Institute of Foundation Models (IFM), MBZUAI; United Arab Emirates University; Sun Yat-sen University

**Abstract**

> Face-forgery evaluation covers identity swaps made by one pipeline: a face or head is generated locally and pasted back into the real frame, leaving a compositing seam. Recent editors such as VACE and UniVideo instead regenerate the whole frame, so no seam exists. Whether detectors validated on paste-back forgeries catch these edits is unknown, because no benchmark edits the same sources by both pipelines. NoSeam fills this gap: paste-back and whole-frame editors edit a common pool of source videos and reference identities, so sources, identities, encoding and real controls are shared across pipelines, and 29 detectors are scored against 10,051 real videos at 1% false-positive rate. Detection transfers poorly. The four strongest paste-back detectors fall from 67.2% recall to 21.9% on whole-frame head swaps. The edits that detectors miss are also hard for viewers to tell from real videos, so human review does not fill the gap. Interventions on fixed outputs identify two cues introduced by pasting: compositing boundaries and head blur. Restoring both raises the hardest whole-frame edits to paste-back-level AUC. Training on NoSeam raises Effort's recall on seven whole-frame editors absent from training from 35.8% to 67.0%, whereas GAN paste-back training alone lowers it. Detector coverage must therefore be tested across editing pipelines, not only across methods. NoSeam, released for research use under a data agreement, makes it measurable.

**Key findings**

- **Finding**: 在 NoSeam 上，29 个检测器以 1% 假阳率对 10,051 条真实视频评分时，四个最强 paste-back 检测器在 whole-frame head swap 上的召回率从 67.2% 降至 21.9%。
- **Inference**: whole-frame 编辑器不再留下合成接缝，使在 paste-back 上验证的检测器迁移很差且人眼也难辨，因此检测覆盖度必须按编辑管线评估而非只看方法。
- **Recommendation**: 做深伪检测或人脸编辑的读者可用 NoSeam 复核跨管线表现并纳入 whole-frame 训练样本（原文显示 Effort 对 7 个未见 whole-frame 编辑器的召回从 35.8% 升至 67.0%）。

**Key figures**

*Framework - The same edit by two pipelines, and one detector’s verdict. (a) The same source and reference edited by a paste-back (GHOST-2.0) and a whole-frame (VACE-distill) head swap, with the dashed b*

![NoSeam: Exposing a Detection Gap in Whole-Frame Person Editing - framework](res/2612.22751_framework.png)

*Result - Overview of NoSeam. Main test set (P2): each source is edited toward a different identity by both pipelines; all videos are re-encoded. Aligned set (P1): the source is the real video with an*

![NoSeam: Exposing a Detection Gap in Whole-Frame Person Editing - result](res/2612.22751_result.png)

**Why this ranks #8**: NoSeam 让 paste-back 与 whole-frame 两类编辑器在同一池源视频和参考身份上编辑，29 个检测器在 10,051 条真实视频、1% FPR 下评分；四个最强 paste-back 检测器在 whole-frame 换头上召回从 67.2% 跌至 21.9%，暴露了检测管线的覆盖缺口。

---

### 9. DARTCache: Dual-Stage Temporal Reuse Planning for Efficient Inversion-Based Editing

**arXiv**: [2612.31063](https://arxiv.org/abs/2612.31063) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-3D, image-editing, cache-acceleration, training-free, inversion, School of Software | **Categories**: cs.CV | **Pages**: 36

**Authors**: Yiming Liu; Ben Wan; Jinbao Xue; Hui Chen; Guiguang Ding

**Affiliation**: School of Software, Tsinghua University; JD.com; BNRist, Tsinghua University

**Abstract**

> Inversion-based image editing requires repeated model evaluations during both inversion and denoising, making inference computationally expensive. Training-free caching can reduce this cost, but applying caching policies independently to the two stages leaves a shared-budget planning problem unresolved: where to refresh predictions within each stage and how to allocate computation between stages. We propose \textbf{DARTCache}, a training-free framework that jointly plans these two decisions using a single trajectory-based surrogate objective. We introduce \emph{Temporal Variation Exposure} (TVE), which quantifies cumulative prediction variation between refresh locations. A quadratic TVE objective promotes exposure-balanced refresh placement and guides stage-wise budget allocation. \textbf{DARTCache} estimates temporal variation profiles from full-computation trajectories on a small calibration set and constructs fixed refresh schedules without candidate-level replay or online schedule search. On RF-Inversion and OT-RF, \textbf{DARTCache} achieves end-to-end speedups of 2.80$\times$ and 2.67$\times$, with full-image LPIPS of 0.107 and 0.137 relative to the full-inference outputs, yielding favorable efficiency--fidelity trade-offs against evaluated acceleration baselines. Further experiments on U-Net-based MasaCtrl and EDICT support the applicability of the planning framework beyond FLUX-based editing pipelines. Code is available at https://github.com/yiming-l21/DARTCache

**Key findings**

- **Finding**: DARTCache 在 RF-Inversion 和 OT-RF 上取得 2.80× 和 2.67× 端到端加速，相对全推理输出的全图 LPIPS 为 0.107 和 0.137，并在 MasaCtrl、EDICT 等 U-Net 管线验证可迁移。
- **Inference**: 反演与去噪两阶段的时间变化幅度与剖面显著不同，若独立应用缓存策略会错配刷新点与算力分配，需用统一轨迹代理目标联合规划。
- **Recommendation**: 实现反演式图像编辑加速的读者可参考其 TVE 目标与在小型校准集上离线构建固定刷新调度的做法，避免在线候选级重放搜索。

**Key figures**

*Framework - Qualitative comparison. DARTCache consistently preserves full-inference editing re- sults across diverse scenarios.*

![DARTCache: Dual-Stage Temporal Reuse Planning for Efficient Inversion-Based Editing - framework](res/2612.31063_framework.png)

*Result - Dual-stage temporal prediction variation. Inver- sion and denoising exhibit non-uniform temporal dynamics with substantially different variation magnitudes and proﬁles.*

![DARTCache: Dual-Stage Temporal Reuse Planning for Efficient Inversion-Based Editing - result](res/2612.31063_result.png)

**Why this ranks #9**: DARTCache 把反演式图像编辑的预测缓存视为两阶段规划问题，用 Temporal Variation Exposure（刷新点间累积预测变化）的二次目标联合决定刷新位置与阶段间预算分配；在 RF-Inversion 与 OT-RF 上端到端提速 2.80× 和 2.67×，全图 LPIPS 0.107 与 0.137。

---

### 10. WEAVE: Warp Every Angle via 3D Geometry for Reference-Guided Image Completion

**arXiv**: [2612.31360](https://arxiv.org/abs/2612.31360) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-3D, image-completion, reference-guided, 3d-geometry, feed-forward, University of Illinois Urbana-Champaign | **Categories**: cs.CV, cs.LG | **Pages**: 33

**Authors**: Kiet A. Nguyen; Aneesh Vartakavi; Serdar Cellat; Ismini Lourentzou

**Affiliation**: University of Illinois Urbana-Champaign; Netflix

**Abstract**

> Reference-guided image completion uses auxiliary views of a scene to reconstruct missing image content faithfully. Existing approaches often require per-scene optimization, pairwise alignment, or a fixed number of reference images, limiting their flexibility and practical use. We introduce WEAVE, a feed-forward framework that supports variable numbers of references without per-scene fine-tuning. WEAVE uses camera poses and depths predicted by a strong frozen geometry model to reproject each reference into the target view. These projections form two complementary conditioning inputs: a merged query warp (Q-Warp) providing a target-aligned estimate, and separate reference warps (R-Warps) retaining view-specific details and disagreements that merging would discard. WEAVE combines these inputs with the original references to resolve cross-view discrepancies and synthesize the missing content. Experiments on MegaDepth and RealBench show consistent improvements with both MM-DiT and U-Net backbones. WEAVE achieves state-of-the-art reconstruction performance on both benchmarks, outperforming scene-finetuned methods on RealBench without test-time optimization.

**Key findings**

- **Finding**: WEAVE 在 RealBench 上取得最高 18.35 dB PSNRmask（LPIPS 0.033、DreamSim 0.012），超过需逐场景优化的 GeoComplete 1.03 dB 与 RealFill 3.57 dB，A100 上平均耗时 16.1 s；RealEstate10K 上 PSNR 38.94 dB。
- **Inference**: 同时提供目标对齐的合并 warp 与保留逐视图差异的分离 warp，可让前馈生成模型推理跨视角分歧并合成缺失内容，避免逐场景优化。
- **Recommendation**: 做参考引导图像补全的读者可尝试 Q-Warp 加 R-Warps 双路几何条件，并参考其消融（加入 R-Warps 提升 1.33–1.51 dB PSNRmask）判断各条件路径的价值。

**Key figures**

*Framework - WEAVE enables generalized reference-guided image completion. Top: Unlike prior methods that use a fixed number of references or require costly per-scene optimization, WEAVE han- dles variabl*

![WEAVE: Warp Every Angle via 3D Geometry for Reference-Guided Image Completion - framework](res/2612.31360_framework.png)

*Result - WEAVE overview. WEAVE completes a masked target from variable references by grounding a generative model in 3D geometry. Estimated camera poses and depths are used to reproject each referenc*

![WEAVE: Warp Every Angle via 3D Geometry for Reference-Guided Image Completion - result](res/2612.31360_result.png)

**Why this ranks #10**: WEAVE 用冻结几何模型预测的相机位姿与深度把可变数量参考图重投影到目标视角，形成合并的 Q-Warp 与逐参考的 R-Warps 双路条件，无需逐场景微调；RealBench 上取得最高 18.35 dB PSNRmask，A100 平均 16.1 s，较需逐场景优化的 GeoComplete 高 1.03 dB。

---

## 3D 重建（NeRF / 3DGS / 深度 / 占据） · `recon_3d` (10 papers)

10 篇超过基准 7 个名额，含 8 篇 rel9。WorldMirror 3 按几何涌现层次分配注意力（浅层 register、中层全局、深层跨视图 3D 邻域稀疏），把 patch 间注意力变为视图数线性，SpatialBench 上相对 VGGT 大场景轨迹误差降 41.6%、中场景深度 AbsRel 降 50.4%、位姿 AUC@30° 升 17.9%，600 帧快 4.5× 且单卡可扩到 2,000+ 帧；Coop3rSLAM 用前馈 3D 先验做无基础设施协同 SLAM，ATE RMSE 5.80 cm、全局地图精度 +32.3%；Lifting with Nothing 证明 1,785 参数深度线性模型在 Human3.6M 上无 3D 监督即胜过十亿参数基础模型；Delta3R 以帧级 delta 注意力做流式重建，峰值显存降约 40%，AUC@30、深度精度与点云 F-Score 分别升 2.6/9.7/4.6 点；Flash4DGS 仅激活 6.4% 非 DC 系数行即 PSNR +0.86 dB、模型小 4.8 倍；另有事件加帧高速人体重建 EHR、无位姿 RGB 在线户型重建（3D IoU 85.7%/61.8%）、完整 4D 重建跟踪 C4RT、跨会话重定位 CROSS 2（95–96% 对 76%）与第一视角全身运动 Comet。

### 11. Coop3rSLAM: Infrastructure-less Cooperative SLAM with Feed-forward 3D Reconstruction Priors

**arXiv**: [2612.25705](https://arxiv.org/abs/2612.25705) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, cooperative-slam, decentralized-mapping, 3d-reconstruction-priors, relocalization, University of California | **Categories**: cs.CV, cs.RO | **Pages**: 16

**Authors**: Justin Yue; Anatulya Nandi; Neda Farahmandi; Stanley Lew; Xiang Chen; Jiasi Chen; Srikanth V. Krishnamurthy; Hang Qiu

**Affiliation**: University of California, Riverside; University of Illinois Urbana-Champaign; University of Michigan

**Abstract**

> Cooperative simultaneous localization and mapping (C-SLAM) underpins emerging multi-agent applications such as collaborative AR/VR and multi-agent robotics. While decentralized C-SLAM removes the reliance on central infrastructure, existing systems typically exchange sparse visual features over peer-to-peer links and rely on coupled joint pose graph optimization (PGO), where noisy inter-agent constraints can compound errors and deform locally consistent maps. In this paper, we present Coop3rSLAM, a decentralized, infrastructure-less monocular cooperative SLAM framework powered by dense 3D reconstruction priors from vision foundation models. Rather than coupling peer trajectories all together in a joint PGO, Coop3rSLAM decouples local trajectory optimization from inter-agent alignment: first, incoming peer keyframes are relocalized directly into each receiver's local map, turning the subsequent multi-agent merging and alignment step into a lightweight direct correspondence problem. To remain practical over peer-to-peer links, Coop3rSLAM further combines selective sharing with compression to minimize transmitted feature payloads. Evaluation on a public benchmark demonstrates that Coop3rSLAM achieves the lowest overall error (5.80 cm ATE RMSE), improving global map accuracy by 32.3%-65.7% over decentralized baselines while matching or surpassing centralized systems with 2.7x-43.2x lower data transmission. On real-world benchmarks, Coop3rSLAM further reduces error by 85.9% over a commercial method, while our four-agent prototype incurs minimal overhead of 0.7 GB more GPU memory at 8.6 FPS.

**Key findings**

- **Finding**: Coop3rSLAM 在公开基准上取得最低总体误差 5.80 cm ATE RMSE，较去中心化基线全局地图精度提升 32.3%–65.7%，数据传输量较集中式系统低 2.7x–43.2x；真实基准上误差较商业方法降低 85.9%。
- **Inference**: 把局部轨迹优化与智能体间对齐解耦并直接利用稠密 3D 先验重定位，可避免联合 PGO 中带噪互约束累积误差并扭曲局部一致地图。
- **Recommendation**: 研究多智能体 SLAM 的读者可评估其选择性共享加压缩的传输-精度权衡，并注意四智能体原型需额外 0.7 GB 显存、运行 8.6 FPS 的部署开销。

**Key figures**

*Framework - Coop3rSLAM System Architecture. From Local Map- ping, Orchestration exchanges periodic beacons with peer agents for discovery and coordinates outgoing Shadow Maps and selectively shared Shad*

![Coop3rSLAM: Infrastructure-less Cooperative SLAM with Feed-forward 3D Reconstruction Priors - framework](res/2612.25705_framework.png)

*Result - Shadow Frame Lifecycle*

![Coop3rSLAM: Infrastructure-less Cooperative SLAM with Feed-forward 3D Reconstruction Priors - result](res/2612.25705_result.png)

**Why this ranks #11**: Coop3rSLAM 用视觉基础模型的稠密 3D 重建先验把 peer 关键帧直接重定位进本地地图，将多智能体对齐解耦为轻量直接对应问题，并配合选择性共享与压缩；公开基准取得 5.80 cm ATE RMSE，较去中心化基线精度提升 32.3%–65.7%，传输数据少 2.7x–43.2x。

---

### 12. Lifting with Nothing: Do We Need Complex Architectures for 2D-to-3D Lifting?

**arXiv**: [2612.25790](https://arxiv.org/abs/2612.25790) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, 2d-to-3d-lifting, deep-linear-network, parameter-efficiency, spectral-regularization, Australian Institute of Machine Learning | **Categories**: cs.CV | **Pages**: 16

**Authors**: Irhas Gill; Ravi Garg; Mahalakshmi Sabanayagam; Hemanth Saratchandran; Simon Lucey

**Affiliation**: Australian Institute of Machine Learning; Adelaide University

**Abstract**

> Recovering 3D structure from 2D landmarks without 3D supervision is fundamentally ill-posed. Classical non-rigid reconstruction methods address this ambiguity through explicit structural priors, yet modern neural 2D-to-3D lifting approaches succeed largely without them. This raises a fundamental question: what inductive biases enable neural networks to learn meaningful 3D structure from 2D observations alone? We investigate this question through deep linear networks, showing that depth alone can provide a powerful inductive bias for unsupervised 3D lifting. We relate this behaviour to the spectral properties of both the input 2D landmarks and predicted 3D shapes, connecting the effectiveness of deep linear networks to their implicit low-rank bias. Leveraging these insights, we train a linear model with only 1,785 parameters on Human3.6M and no explicit 3D supervision that outperforms several RGB-based foundation models with billions of parameters, demonstrating exceptional parameter efficiency. We introduce endpoint activated networks, with a retained deep linear core to incorporate limited nonlinearity in improving lifting across more diverse object categories. On PASCAL3D+, these models significantly outperform established nonlinear lifting approaches such as PAUL and even get close to 2DLFM-level performance using a fraction of the parameters. Our findings establish deep linear networks as an effective foundation for parameter-efficient unsupervised 3D lifting, with limited nonlinearity extending their performance when greater expressivity is required.

**Key findings**

- **Finding**: 一个仅 1,785 参数、无显式 3D 监督的线性模型在 Human3.6M 上训练后超过多个十亿参数 RGB 基础模型，图注称其参数比 2DLFM 少 17,392 倍；作者另提出保留深度线性核心的 endpoint activated network 扩展到 PASCAL3D+。
- **Inference**: 深度本身带来的隐式低秩谱偏置即可实现有效 3D 提升，非线性深层架构并非必要条件，浅层线性模型加显式谱正则也能恢复大部分收益并更省算力与显存。
- **Recommendation**: 做无监督 3D 姿态或结构提升的读者可把该极简 1,785 参数线性模型作为强基线复现，并在更广类别上测试 endpoint activation 的有限非线性收益。

**Key figures**

*Framework - A simple linear network recovers 3D human pose with only 1,785 parameters and no 3D supervision. The regularised linear model has 17,392x fewer parameters than 2DLFM, a state-of-the-art unsu*

![Lifting with Nothing: Do We Need Complex Architectures for 2D-to-3D Lifting? - framework](res/2612.25790_framework.png)

*Result - Comparison of shallow and deep linear networks on Hu- man3.6M, including shallow networks trained with different ex- plicit regularisers. The best regularisation strength is selected for eac*

![Lifting with Nothing: Do We Need Complex Architectures for 2D-to-3D Lifting? - result](res/2612.25790_result.png)

**Why this ranks #12**: 论文通过深度线性网络研究无 3D 监督的 2D-to-3D lifting，指出隐式低秩谱偏置是关键：仅 1,785 参数、无任何 3D 监督的线性模型在 Human3.6M 上超过多个十亿参数 RGB 基础模型，图注称参数较 2DLFM 少 17,392 倍。

---

### 13. WorldMirror 3: Scalable Feed-Forward 3D Reconstruction with Geometry-Aware Sparse Attention

**arXiv**: [2612.30758](https://arxiv.org/abs/2612.30758) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, feed-forward-reconstruction, sparse-attention, large-scale-scenes, multi-view, Hong Kong Polytechnic University | **Categories**: cs.CV | **Pages**: 20

**Authors**: Pengfei Wang; Zhenwei Wang; Yijia Guo; Yang Liu; Hao Yu; Junta Wu; Penghao Zhao; Jinhao Zhang; Tengfei Wang; Lei Zhang; Chunchao Guo

**Affiliation**: The Hong Kong Polytechnic University; Tencent Hunyuan; Peking University; NLPR, MAIS, Institute of Automation, Chinese Academy of Sciences; Zhejiang University

**Abstract**

> Feed-forward reconstruction models such as VGGT perform well on small- and medium-scale scenes but degrade in both accuracy and efficiency on large-scale scenes, largely due to the use of global attention, whose cost grows quadratically with the number of views. We present WorldMirror 3, a feed-forward model that remains accurate, generalizable, and efficient from small to large scenes with thousands of views. Our key insight is to allocate attention according to how geometry emerges across network layers. We use lightweight register attention in early layers where exchanging coarse context suffices, retain global attention in intermediate layers to establish cross-view correspondences, and introduce geometry-aware sparse attention in deeper layers: guided by intermediate camera and depth predictions, patch tokens are lifted into a shared 3D space and attend to local 3D neighbors across views, making patch-to-patch attention linear in the number of views. This design substantially cuts memory and compute without losing accuracy, enabling training with higher-resolution images and more views per scene under the same budget. We further leverage unlabeled internet videos via asymmetric-context self-distillation for stronger generalization. WorldMirror 3 achieves state-of-the-art results across static and dynamic scenes, varied resolutions, and zero-shot $360^\circ$ panoramas. On SpatialBench, it reduces large-scale trajectory error by 41.6% and medium-scale depth AbsRel by 50.4% while improving pose $\mathrm{AUC}@30^\circ$ by 17.9% over VGGT, and runs $4.5\times$ faster at 600 frames while scaling to 2,000+ frames on one GPU where VGGT runs out of memory.

**Key findings**

- **Finding**: WorldMirror 3 在 SpatialBench 上较 VGGT 将大场景轨迹误差降低 41.6%、中等规模深度 AbsRel 降低 50.4%、pose AUC@30° 提升 17.9%，600 帧时快 4.5×，并可单 GPU 扩展到 2,000+ 帧（VGGT 在该规模显存不足）。
- **Inference**: 用中间层相机与深度预测把 patch token 提升到共享 3D 空间并只关注局部 3D 邻居，可将深层跨视图注意力从二次降为线性，在预算内支持更高分辨率与更多视图训练。
- **Recommendation**: 做大场景或多视图重建的读者可复用其分层注意力分配与几何感知稀疏注意力，并用非对称上下文自蒸馏从无标注网络视频提升泛化。

**Key figures**

*Framework - Feed-forward 3D reconstruction across dynamic and large-scale scenes. From uncalibrated input views (bottom), WorldMirror 3 estimates cameras and depths in a single pass to reconstruct dense*

![WorldMirror 3: Scalable Feed-Forward 3D Reconstruction with Geometry-Aware Sparse Attention - framework](res/2612.30758_framework.png)

*Result - Overview of WorldMirror 3. Multi-view images and optional camera priors are tokenized and processed by 24 alternating- attention blocks to predict cameras, depths, and 3D point clouds. Each*

![WorldMirror 3: Scalable Feed-Forward 3D Reconstruction with Geometry-Aware Sparse Attention - result](res/2612.30758_result.png)

**Why this ranks #13**: WorldMirror 3 按网络层几何涌现分配注意力（浅层 register attention、中层全局、深层由中间相机/深度预测引导的 3D 邻域稀疏注意力，使 patch 注意力对视角数线性）；SpatialBench 上较 VGGT 轨迹误差降 41.6%、深度 AbsRel 降 50.4%、pose AUC@30° 升 17.9%，600 帧快 4.5× 并可单卡扩展到 2,000+ 帧。

---

### 14. High-Speed Human Reconstruction with Events and Frames

**arXiv**: [2612.20969](https://arxiv.org/abs/2612.20969) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, event-camera, human-reconstruction, mesh-reconstruction, high-frame-rate, Robotics and Perception Group | **Categories**: cs.CV | **Pages**: 13

**Authors**: Samuel Francis Wallace; Roberto Pellerito; Davide Scaramuzza

**Affiliation**: Robotics and Perception Group, University of Zurich

**Abstract**

> Classical 3D reconstruction of faces and bodies is fundamentally limited by standard camera frame rates. During rapid motions, such as a quick head turn, a kick, or a blink, critical information is lost in the blind time between frames, causing severe temporal aliasing. We present Event-based Human Reconstruction (EHR), which reconstructs 3D faces and bodies at high temporal resolution by combining an RGB camera with an event camera. EHR propagates RGB keypoints using an event-based neural point tracker, fits parametric models to the tracks, and refines the meshes via a novel mesh-derived contrast-maximization objective. EHR reduces head mesh error by 14\% compared with event-based frame synthesis and 44\% compared with linear interpolation. On human body reconstruction, it reduces joint error by 15\% compared with reconstruction without events and 20\% compared with the best events-only method achieving a new state of the art. To address the scarcity of event-based evaluation data, we introduce EventHead and eNeRSemble, two novel datasets featuring synchronized event streams and RGB images. Code and dataset are available here https://github.com/uzh-rpg/EHR

**Key findings**

- **Finding**: EHR 将头部网格误差较事件基帧合成降低 14%、较线性插值降低 44%；人体重建关节误差较不用事件方案降低 15%、较最佳 events-only 方法降低 20%，并发布 EventHead 与 eNeRSemble 两个同步事件-RGB 数据集。
- **Inference**: 在帧间盲区用事件流驱动关键点连续跟踪再拟合参数化模型，可突破相机帧率限制并避免逐帧独立重建的轨迹抖动（原文称该基线加速度误差为本方法 3–5 倍）。
- **Recommendation**: 做高速人体或人脸重建的读者可基于其开源数据与代码在亚帧时间分辨率复现，并验证同一管线从面部扩展到全身重建的效果。

**Key figures**

*Result - Raw ETAP samples (amber) trace the landmark’s 2D path between keyframes (k0, k1, k2) with sub-frame jitter; a fit- ted cubic B-spline (blue) recovers a smooth trajectory that can be queried*

![High-Speed Human Reconstruction with Events and Frames - result](res/2612.20969_result.png)

**Why this ranks #14**: EHR 把 RGB 相机与事件相机结合，用事件神经点跟踪器传播 RGB 关键点、拟合参数化人体模型并以网格导出的对比最大化目标精修；头部网格误差较事件帧合成降 14%、较线性插值降 44%，人体关节误差较无事件方案降 15%、较最佳 events-only 方法降 20%。

---

### 15. Seeing Rooms as Lines: Online Floorplan Reconstruction from Unposed RGB Streams

**arXiv**: [2612.26163](https://arxiv.org/abs/2612.26163) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, floorplan-reconstruction, online-reconstruction, unposed-rgb, vector-map, Hanyang University | **Categories**: cs.CV | **Pages**: 16

**Authors**: Seunghan Paek; Sung Rok Kwon; Juyong Jeong; Jong-Il Park

**Affiliation**: Hanyang University

**Abstract**

> Online multi-room layout reconstruction from sequential monocular RGB observations is challenging due to incomplete structural evidence, camera pose errors, and inconsistent depth scales. We propose a floorplan-centric framework that incrementally constructs a global vector floorplan without pre-estimated camera poses. Learned structural lines provide bearing constraints toward architectural landmarks, while depth-derived wall observations constrain wall orientation and position in a shared gravity-aligned 2D representation. These complementary observations are jointly optimized to refine global wall geometry, camera poses, and frame-wise depth scales. For incremental reconstruction, uncertainty-guided optimization selectively updates immature walls and their observing camera poses while keeping mature wall orientations and offsets fixed during regular updates. Wall merges or newly introduced loop constraints trigger broader optimization with adaptive expansion. After processing the complete sequence, a final global optimization refines the floorplan, while both online and final maps are retained. Connected multi-room layouts are recovered from the reconstructed floorplan. Using per-room ground-truth heights for 3D evaluation, our method achieves 3D IoUs of 85.7% and 61.8%, with Chamfer distances of 0.276m and 0.49m, on ASE and ScanNet++, respectively.

**Key findings**

- **Finding**: 该在线平面图重建方法仅用序列单目 RGB、无需预估计相机位姿，在 ASE 与 ScanNet++ 上取得 3D IoU 85.7% 与 61.8%、Chamfer 距离 0.276 m 与 0.49 m。
- **Inference**: 把结构线（方位约束）与深度墙观测放进共享重力对齐 2D 表示联合优化，并以不确定性引导只更新未成熟墙体，可在增量建图中兼顾全局一致性与计算量。
- **Recommendation**: 做室内建图或 AR 的读者可关注其 uncertainty-guided 增量优化与成熟墙体固定策略，并检验其依赖的深度、语义与结构线估计在真实流上的鲁棒性。

**Key figures**

*Framework - Overview of the proposed online multi-room layout reconstruction framework. Given a sequential RGB stream, depth, semantic segmentation, and structural line observations are estimated to con*

![Seeing Rooms as Lines: Online Floorplan Reconstruction from Unposed RGB Streams - framework](res/2612.26163_framework.png)

*Result - Overview of floorplan-level structural integration and uncertainty-guided optimization. Local wall candidates are associated with existing global walls and integrated into the floorplan. Bas*

![Seeing Rooms as Lines: Online Floorplan Reconstruction from Unposed RGB Streams - result](res/2612.26163_result.png)

**Why this ranks #15**: 该工作以平面图为中心，从无预估计位姿的序列 RGB 增量重建全局矢量房间布局：结构线提供朝向约束、深度墙观测约束墙面朝向与位置，联合优化墙几何、相机位姿与逐帧深度尺度；ASE 与 ScanNet++ 上 3D IoU 85.7% 与 61.8%，Chamfer 0.276 m 与 0.49 m。

---

### 16. C4RT: Complete 4D Reconstruction and Tracking, No Surface Left Behind

**arXiv**: [2612.29812](https://arxiv.org/abs/2612.29812) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, 4d-reconstruction, amodal-geometry, point-tracking, monocular-video, Meta Reality Labs | **Categories**: cs.CV | **Pages**: 22

**Authors**: Tuan Duc Ngo; Ahan Shabanov; Adam W. Harley; Jonathon Luiten; Peter Hedman; You Xie; Tuotuo Li; Lei Luo; Chuang Gan; Evangelos Kalogerakis; Bo Zhu; Numair Khan

**Affiliation**: Meta Reality Labs; UMass Amherst; Simon Fraser University; TU Crete

**Abstract**

> Recovering complete, pixel-aligned geometry and motion from images and videos is challenging. Existing methods address only part of this task: depth estimators and point trackers recover only the visible surface, while 3D and 4D generators are not pixel-aligned. We present C4RT, whose Generative encoder samples a camera-space 3D latent set per frame, encoding one plausible complete geometry that stays consistent across frames. Two lightweight query decoders read this shared representation. The Ray decoder predicts as many surface crossings as each pixel's ray has, from the visible surface to those hidden behind it. The Motion decoder tracks any reconstructed point, visible or hidden, between any two frames. C4RT achieves the lowest geometry and motion errors on Objaverse-Anim, ActionBench, and Motion80, and is competitive with dedicated 2D trackers without 2D supervision. This design generalizes to single-image 3D reconstruction, achieving strong results on object and scene reconstruction benchmarks.

**Key findings**

- **Finding**: C4RT 在 Objaverse-Anim、ActionBench、Motion80 上的 Chamfer Distance 4D 分别为 2.25、5.01、6.08，均为最低（同表 L4GM 为 4.99/7.04/7.14，SS4D 为 3.80/5.94/6.52）。
- **Inference**: 用生成式先验补全遮挡表面并存为逐帧一致的 3D latent 集，可同时得到像素对齐的完整 amodal 几何与可见/隐藏表面的 4D 跟踪，且无需 2D 跟踪监督。
- **Recommendation**: 需要遮挡面重建或点级 4D 跟踪的读者可关注其 Ray 与 Motion 双查询解码器，并在单图 3D 重建基准上验证同一编码器的泛化能力。

**Key figures**

*Framework - C4RT recovers complete, amodal, and pixel-aligned geometry and motion from videos and images. Video results show temporally consistent geometry (left) and 3D tracks of visible and hidden sur*

![C4RT: Complete 4D Reconstruction and Tracking, No Surface Left Behind - framework](res/2612.29812_framework.png)

*Result - Pipeline overview. Our method reconstructs the complete amodal 3D geometry and motion of an object from a monocular video. We adopt an encoder–decoder architecture which decouples the one-ti*

![C4RT: Complete 4D Reconstruction and Tracking, No Surface Left Behind - result](res/2612.29812_result.png)

**Why this ranks #16**: C4RT 让生成式编码器逐帧采样相机空间 3D latent 集编码完整几何，Ray 解码器预测每像素光线的多次表面穿越（可见与被遮挡表面），Motion 解码器跟踪任意重建点的帧间运动；Objaverse-Anim、ActionBench、Motion80 上 Chamfer Distance 4D 为 2.25、5.01、6.08，均为最低。

---

### 17. Flash4DGS: Fast and Compact 4D Gaussian Splatting for Dynamic Scene Rendering

**arXiv**: [2612.30011](https://arxiv.org/abs/2612.30011) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, 4d-gaussian-splatting, dynamic-scene, spherical-harmonics, compact-model, University of Bristol | **Categories**: cs.CV, cs.GR | **Pages**: 30

**Authors**: Guoxi Huang; Ge Gao; Zipeng Qi; Haoran Wang; Zeke Xie; Nantheera Anantrasirichai

**Affiliation**: University of Bristol; Aston University; XYZ Embodied AI; The Hong Kong University of Science and Technology (Guangzhou)

**Abstract**

> Capturing view- and time-dependent appearance with explicit Gaussian models can be costly when every primitive receives a full angular-temporal basis. Gaussians contribute unequally to rendered images, and their needs for directional and temporal variation differ. Uniform allocation therefore devotes storage and computation to capacity that may do little for reconstruction. Useful extensions are hard to identify before fitting them, because motion and residual magnitude are indirect cues, and updates to different Gaussians can interact. We introduce Flash4DGS, which activates appearance capacity only after verifying that a concrete joint update improves rendering. Starting from base color, we probe candidate four-dimensional spherical-harmonic (4DSH) bands with zero coefficients, preserving the current rendering. Cross-observation gradient agreement yields bounded coefficient updates, accepted only if they jointly lower the rendering loss on two disjoint sets of sampled observations not used to construct them. We evaluate on Neural 3D Video, MeetRoom, Technicolor light-field, and VRU Basketball. On Neural 3D Video, after the same 7k iterations on the same backbone, our method improves PSNR over Uniform 4DSH by 0.86 dB with 6.4% of non-DC coefficient rows active and 4.8x smaller models, while rendering at 1841 FPS. Code and pretrained weights are available at https://github.com/BinCVER/Flash4DGS.

**Key findings**

- **Finding**: 在 Neural 3D Video 上同骨干、同 7k 迭代下，Flash4DGS 较 Uniform 4DSH 提升 0.86 dB PSNR，仅 6.4% 的非 DC 系数行处于激活状态，模型体积缩小 4.8×，渲染速度达 1841 FPS。
- **Inference**: 各高斯对外观与时间变化的需求差异很大，统一分配完整 4D 球谐基会浪费容量；按需激活并在独立观测上验证可同时提升质量并节省存储与计算。
- **Recommendation**: 做动态场景 4DGS 重建的读者可用其跨观测梯度一致加双观测集验证准则替代统一 4DSH，并在 MeetRoom、Technicolor、VRU Basketball 上检查迁移性。

**Key figures**

*Framework - More appearance capacity is not always better. Uniform 4DSH assigns the full angular– temporal basis to every Gaussian regardless of need (left). Flash4DGS activates bands only after their j*

![Flash4DGS: Fast and Compact 4D Gaussian Splatting for Dynamic Scene Rendering - framework](res/2612.30011_framework.png)

*Result - Appearance needs vary across Gaussians and variation modes. (1) In a uniform 4DSH model, reducing the least-seen 30% of Gaussians to base color barely affects reconstruction quality, whereas*

![Flash4DGS: Fast and Compact 4D Gaussian Splatting for Dynamic Scene Rendering - result](res/2612.30011_result.png)

**Why this ranks #17**: Flash4DGS 从 base color 起仅当对 4D 球谐（4DSH）候选频带的联合更新在两组不相交采样观测上同时降低渲染损失时才激活该容量；Neural 3D Video 上同骨干同 7k 迭代较 Uniform 4DSH PSNR 高 0.86 dB，仅 6.4% 非 DC 系数行激活，模型小 4.8×，渲染 1841 FPS。

---

### 18. Delta3R: Delta Memory for Streaming 3D Reconstruction

**arXiv**: [2612.31363](https://arxiv.org/abs/2612.31363) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, streaming-reconstruction, delta-memory, recurrent-state, 3d-reconstruction, NLPR | **Categories**: cs.CV | **Pages**: 25

**Authors**: Yang Liu; Zhenwei Wang; Yijia Guo; Pengfei Wang; Chenjie Cao; Junta Wu; Penghao Zhao; Jinhao Zhang; Junran Peng; Tengfei Wang; Chunchao Guo; Zhaoxiang Zhang

**Affiliation**: NLPR, MAIS, Institute of Automation, Chinese Academy of Sciences; University of Chinese Academy of Sciences; Peking University; Hong Kong Polytechnic University; Tencent

**Abstract**

> Streaming 3D reconstruction recovers camera poses and scene geometry online from video streams. Its central challenge is to preserve long- and short-range geometric evidence with bounded memory and per-frame computation, while limiting error accumulation over long sequences. To address this challenge, we present Delta3R, a streaming reconstruction model built around Frame-wise Delta Attention (FDA). FDA jointly updates a fixed-size recurrent state using all tokens in an incoming frame, with content-adaptive write strengths. This frame-wise delta rule enables bidirectional intra-frame interaction while preserving cross-frame causality. Equipped with the bespoke chunkwise update implementation, it reduces module-level peak memory by approximately 40% compared with token-wise KDA. Anchored sliding-window attention complements recurrent memory with local correspondence, while intermediate camera supervision and residual relative pose refinement support geometric feature learning and trajectory estimation. On the extended SpatialBench Dense benchmark covering 119 scenes from 16 datasets, Direct Mode already surpasses competing streaming and optimization-based methods in AUC@30, depth accuracy, and point-cloud F-Score, improving these metrics by 2.6, 9.7, and 4.6 percentage points, respectively, over the strongest competing result for each metric. Additional reconstruction results are presented in the supplementary videos.

**Key findings**

- **Finding**: Delta3R 的 chunkwise FDA 实现把模块级峰值显存较 token-wise KDA 降低约 40%；在覆盖 16 个数据集 119 个场景的扩展 SpatialBench Dense 上，Direct 模式在 AUC@30、深度精度与点云 F-Score 上分别领先各自最强竞争结果 2.6、9.7、4.6 个百分点。
- **Inference**: 把语言模型中的 delta-rule 记忆改为按帧整体写入，可在有界内存与每帧固定计算下保留长程与短程几何证据，并支持帧内双向交互而不破坏跨帧因果。
- **Recommendation**: 做流式或在线 3D 重建的读者可对比其 FDA 记忆与 anchored sliding-window 注意力的分工，并在增量的空间基准上复核其长序列误差累积表现。

**Key figures**

*Framework - Reconstruction performance of Delta3R. (a) Quantitative comparison of Delta3R in Direct mode with streaming baselines across pose, depth, and point-cloud metrics. (b–f) Point-cloud reconstru*

![Delta3R: Delta Memory for Streaming 3D Reconstruction - framework](res/2612.31363_framework.png)

*Result - Overview of Delta3R. Given an image stream, a ViT encoder embeds each frame, and a hybrid backbone processes the resulting tokens (Top). Anchored Sliding-window Attention (Bottom Left) atten*

![Delta3R: Delta Memory for Streaming 3D Reconstruction - result](res/2612.31363_result.png)

**Why this ranks #18**: Delta3R 提出 Frame-wise Delta Attention（FDA），用整帧全部 token 以内容自适应写强度更新固定大小循环状态，保持双向帧内交互与跨帧因果，chunkwise 实现把模块级峰值显存较 token-wise KDA 降约 40%；覆盖 16 数据集 119 场景的扩展 SpatialBench 上 Direct 模式三项指标分别超最强对比 2.6、9.7、4.6 个百分点。

---

### 19. CROSS 2: Multi-Session Mapping with Change-Robust Relocalization

**arXiv**: [2612.23926](https://arxiv.org/abs/2612.23926) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, multi-session-mapping, relocalization, change-robust, geometric-foundation-model, National University of Singapore | **Categories**: cs.RO | **Pages**: 27

**Authors**: Jiaming Wang; Jizhuo Chen; Zhiwei Xue; Volodymyr Shcherbyna; Linh Kästner; Harold Soh

**Affiliation**: National University of Singapore; Singapore Management University

**Abstract**

> Relocalization that is robust to changes in illumination, season and scene layout enables map reuse across sessions and rapid recovery from tracking failures, such as those caused by sensor outages or textureless environments. We present CROSS 2, a multi-session mapping system that builds on CROSS, a topological memory that maintains multiple pose hypotheses in $\mathrm{SE}(3)$ and filters them over time. CROSS 2 estimates relative poses with VGGT-X, a geometric foundation model that we fine-tune for cross-session registration and covisibility prediction, recovers the metric scale of each forward pass from onboard measurements, and verifies each registration statistically before it enters the map. The model proposes registrations where conventional feature matching fails, and temporal verification, which accepts a registration only after it is consistent with the robot's motion and the map, removes most of its confident errors in perceptually aliased environments. On ROVER, across 14 months and at night, CROSS 2 with odometry relocalizes in 95-96% of the trials, compared with 76% with feature matching in the same system, 53% for CROSS and at most 33% for other SLAM systems, and over all real datasets 94-96% of the poses it returns are correct. It also ends every mapping run with one map, whereas nearly half of the ORB-SLAM3 maps become fragmented or fail. In a real robot experiment with a quadruped that mapped 1.5 km of indoor and outdoor routes, it relocalizes in 96-99.5% of 207 trials. Project website https://jiaming.im/CROSS/

**Key findings**

- **Finding**: 在 ROVER 跨 14 个月且夜间的条件下，CROSS 2 配里程计重定位成功率为 95–96%，同系统特征匹配为 76%、CROSS 为 53%、其他 SLAM 最高 33%；1.5 km 室内外路线四足机器人 207 次试验重定位成功率 96–99.5%。
- **Inference**: 用几何基础模型提出候选配准，再用与机器运动及地图一致性的时间验证过滤，可在光照、季节与布局变化及感知混叠下实现鲁棒地图复用并保持单张完整地图。
- **Recommendation**: 部署多会话 SLAM 或长期地图复用的读者可参考其 VGGT-X 配准加统计与时间校验的管线，并把建图碎片化比例纳入评测。

**Key figures**

*Framework - CROSS 2 relocalizes a robot in a stored map at night, across seasons, after indoor change and from the opposite direction, in trials where feature-based systems and VGGT-SLAM 2.0 fail. Each co*

![CROSS 2: Multi-Session Mapping with Change-Robust Relocalization - framework](res/2612.23926_framework.png)

*Result - One VGGT-X pass registers the current view to six retrieved keyframes, onboard sensors recover its metric scale, and the belief maintains competing pose hypotheses until a subsequent pass conf*

![CROSS 2: Multi-Session Mapping with Change-Robust Relocalization - result](res/2612.23926_result.png)

**Why this ranks #19**: CROSS 2 在拓扑记忆 CROSS 上把细调后的几何基础模型 VGGT-X 用于跨会话配准与共视预测、由机载测量恢复米制尺度并统计校验每次配准；ROVER 跨 14 个月夜间数据上配里程计重定位成功率 95–96%（特征匹配 76%、CROSS 53%、其他 SLAM 最高 33%），全部真实数据集 94–96% 返回位姿正确。

---

### 20. Comet: Growing Full-Body Motion from Egocentric Observations

**arXiv**: [2612.25656](https://arxiv.org/abs/2612.25656) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, egocentric-motion, motion-diffusion, human-motion, noise-aware-conditioning, NVIDIA | **Categories**: cs.CV, cs.GR, cs.RO | **Pages**: 21

**Authors**: Chaitanya Patel; Mathis Petrovich; Davis Rempe; Yufei Ye; Kevin Xie; Ehsan Adeli; Umar Iqbal; Jiefeng Li

**Affiliation**: NVIDIA; Stanford University

**Abstract**

> Recovering full-body motion from head-mounted sensors is severely underconstrained: the camera trajectory is available, but the wearer's hands and body are observed only intermittently. Image-based detections introduce additional uncertainty, as errors like jitter can propagate into the reconstructed motion. We present Comet, a motion diffusion model that formulates egocentric full-body reconstruction as generative motion inpainting. Our camera-rooted motion representation includes joint ray-depth features, allowing heterogeneous observations to directly overwrite subsets of the motion features during generation. The camera trajectory specifies root motion, 3D wrist observations provide both ray and depth, and 2D body keypoints constrain joint rays while leaving depth unknown. Comet learns to complete the remaining motion through masked conditioning, accommodating varying combinations of sparse and intermittent observations. To handle unreliable detections, we introduce noise-aware conditioning that pairs each observation with a diffusion noise level reflecting its expected error. This allows Comet to follow clean observations closely while refining noisy ones through the learned motion prior. Comet outperforms prior methods in motion accuracy and quality, both on motion-capture benchmarks with simulated clean observations and on real-world benchmarks with noisy detections. We demonstrate its use in augmenting egocentric videos with full-body motion annotations for both human and humanoid robot skeletons.

**Key findings**

- **Finding**: 在与先前自中心方法相同的训练数据下，Comet 将 MPJPE 在 Bones Seed 上降低 18%、AMASS 上降低 45%，并大致减半 foot skate；加入 2D 人体关键点使体表重投影误差降低 50%–80%（真实视频 25%–42%）。
- **Inference**: 用带噪声级的掩码条件让去噪器直接跟随干净观测、同时借学习到的运动先验精修噪声观测，可在稀疏间歇观测下兼顾观测保真与运动合理性（对干净观测达亚厘米级跟随）。
- **Recommendation**: 做自中心或 VR 全身动捕及人形机器人动捕数据生成的读者可参考其 ray-depth 表示与 noise-aware 条件，并在 Ego-Exo4D、OmniEgoDB 等带噪真实数据上验证。

**Key figures**

*Framework - Comet is a motion diffusion model that reconstructs the full-body motion of the wearer from egocentric observations. Beyond the camera trajectory and 3D hand poses, it exploits the body join*

![Comet: Growing Full-Body Motion from Egocentric Observations - framework](res/2612.25656_framework.png)

*Result - Comet overview. Comet casts egocentric full-body reconstruction as generative motion inpainting. From each frame i of the egocentric video, off-the-shelf estimators provide the camera pose,*

![Comet: Growing Full-Body Motion from Egocentric Observations - result](res/2612.25656_result.png)

**Why this ranks #20**: Comet 把自中心视角下全身动作恢复建模为生成式运动补全：相机根坐标下的 ray-depth 关节特征让 2D/3D 观测直接覆写部分运动特征，并为每个观测配独立扩散噪声级以应对检测抖动；同训练数据下较先前自中心方法在 Bones Seed 与 AMASS 上 MPJPE 降低 18% 与 45%，并大致减半脚滑。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- aigc_3d axis final count: 20
- Wild-cards in this axis: 0
- Figure assets: 2026-12-21/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-21_aigc_3d_entry.md`.
