# Mine Arxiv Daily Digest - 2026-12-17 (AIGC 生成 / 编辑 / 3D 重建 Axis, 19 papers)

**Generated**: 2026-12-17 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-16 (announced 2026-12-17 01:00 UTC)

**Batch window**: 2026-12-10T19:00:00Z .. 2026-12-16T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: aigc_3d (19 papers, base 30, cap 35)

**Directions**: aigc_generation (8), aigc_editing (1), recon_3d (10)

**Selection**: 19 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 图像 / 视频 / 3D / 4D 内容的生成与编辑，以及从观测中恢复几何的 3D 重建

**Wild-card**: 0 篇 —— aigc_generation 112 篇、aigc_editing 30 篇、recon_3d 113 篇够格候选，本轴只拿到 19 个席位（基准 30）；按「让出而不是被填充」的口径缺的 11 个名额让给其他轴，没有启用补位名额。

本轴 19 篇 vs 基准 30，缺 11 个名额：aigc_generation 8 篇（基准 18）、aigc_editing 1 篇（基准 5，rel≥8 仅 4 篇）、recon_3d 10 篇（基准 7，超 3）。recon_3d 与 aigc_generation 各自的 1 篇 rel≥9 全部入选；本轴 rel≥8 供给偏薄，按「薄 direction 让出而不是被填充」的口径，缺的 11 个名额让给 rl 与 world_embodied，本轴没有 rel≥9 落选。

---

## AIGC 生成（图像 / 视频 / 3D / 4D） · `aigc_generation` (8 papers)

8 篇覆盖判别器病理、相机控制与全景/多镜头生成。R3GAN2 发现判别器激活幅值爆炸并重构组件，ImageNet-256 达 FID 1.52、支持 1 NFE 生成；JAG 用双分支因果视频扩散加 Self Geometry Forcing 几何蒸馏做动态相机长视频；InHeRE 在视频扩散 transformer 的注意力头注入逐 token 射线编码做相机可控；Panova 1.0 从 12,201,444 候选筛出约 100 万全景图像训练基础模型，Panobench 领先并支持 8 步采样；PixVerse-Omni 原生生成 90 秒 2K 视频并登顶文生视频榜。

### 1. Magnitude-preserving Discriminators Enable Efficient GANs

**arXiv**: [2612.25388](https://arxiv.org/abs/2612.25388) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, gan, discriminator-design, imagenet-256, fid-efficiency, Brown University | **Categories**: cs.CV, cs.LG | **Pages**: 56

**Authors**: Nick Yiwen Huang; Jackson Woodleigh; Aaron Gokaslan; Xinjie Yi; James Tompkin

**Affiliation**: Brown University; Modal; Independent

**Abstract**

> GANs are appealing because they generate sharp images with a single forward execution. Recent works have stabilized GAN training, but FID may still plateau on diverse datasets like ImageNet-256 even as training remains stable. We identify severe growth of discriminator activation magnitudes as a hidden pathology accompanying this plateau. Our analysis shows that adversarial training permits the discriminator to increase empirical real-fake separation by amplifying already-discriminative responses, without necessarily improving the underlying representation. Motivated by this observation, we redesign R3GAN's network components to preserve activation magnitudes statistically. Across a roadmap of configurations, we perform diagnostic ablations showing that the gains depend primarily on the discriminator redesign. We train all generators and discriminators from scratch, without pretrained discriminator features. The resulting R3GAN2 models reach FIDs of 2.12 with 17M parameters, 1.60 with 61M, and 1.52 with 131M on class-conditional ImageNet-256. At 1 NFE, this is substantially more efficient than competing diffusion and autoregressive methods, and than prior GAN baselines too (e.g., 10x fewer parameters than StyleGAN-XL for similar FID). We also train directly in pixel space, achieving FIDs of 1.65 on CIFAR-10 and 2.19 on FFHQ 256x256, where our generator achieves comparable FID to StyleGAN-XL with fewer than half as many parameters. In sum, identifying and removing this discriminator magnitude pathology yields a new SOTA in FID/parameter efficiency for GANs. Code: https://github.com/brownvc/R3GAN2

**Key findings**

- **Finding**: 在 ImageNet 上训练时判别器激活幅值持续增长且集中在后层；重新设计保持幅值的网络组件后，R3GAN2 在 17M/61M/131M 参数下达到 FID 2.12/1.60/1.52（1 NFE），像素空间 CIFAR-10 为 1.65、FFHQ 256x256 为 2.19。
- **Inference**: 判别器幅值膨胀是 FID 平台期的隐藏病理，架构级统计意义上的幅值保持比显式归一化更少限制表达能力，使 GAN 在 FID/参数效率上仍能领先扩散与自回归方法。
- **Recommendation**: 训练大规模 GAN 时应监控判别器各层激活幅值随训练的变化；若要低算力高保真生成，可优先复现其保持幅值的判别器组件并对照 R3GAN 基线做消融。

**Key figures**

*Framework - Magnitude-preserving layers create efficientGANswithlowFIDwithoutguidance.*

![Magnitude-preserving Discriminators Enable Efficient GANs - framework](res/2612.25388_framework.png)

**Why this ranks #1**: aigc_generation 最高分 8.7：从头训练的 R3GAN2 在类别条件 ImageNet-256 上以 17M 参数达到 FID 2.12、131M 达到 1.52，1 NFE 生成，与同 FID 的 StyleGAN-XL 相比参数约少 10 倍；关键是把判别器激活幅值增长识别为训练病理并重设计保持幅值的网络组件（NeurIPS 2026）。

---

### 2. Spatially-Grounded Long Video Generation with Self Geometry Forcing

**arXiv**: [2612.21014](https://arxiv.org/abs/2612.21014) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, long-video-generation, camera-control, causal-diffusion, geometry-consistency, Peking University | **Categories**: cs.CV | **Pages**: 22

**Authors**: Chenguo Lin; Panwang Pan; Bowen Xue; Ruijie Lu; Yuchen Lin; Chenxin Li; Brandon Y. Feng; Yadong Mu

**Affiliation**: Peking University; Xiamen University; Stanford University; CUHK; MIT

**Abstract**

> Recent video generative models can produce photorealistic short clips, but struggle with long-horizon generation under dynamic camera control, often suffering from viewpoint drift, geometric inconsistency, and error accumulation. We propose Joint Appearance-Geometry Diffusion Transformer (JAG), a spatially-grounded causal video diffusion model that explicitly integrates 3D perception for long and consistent video generation. It adopts a novel dual-branch causal architecture that jointly models visual appearance and scene geometry. Building upon this formulation, we introduce Self Geometry Forcing, a geometry-aware distillation scheme that conditions current generation on self-predicted geometric structures as persistent long-term memory and imposes self-verified geometric rewards on intermediate rollouts, effectively mitigating error accumulation over long horizons. Extensive experiments show that JAG can generate long videos with superior coherent appearance and geometry at constant per-frame computation, improving long-horizon controllability, geometric consistency, and visual fidelity over previous state-of-the-art methods.

**Key findings**

- **Finding**: JAG 以 Wan2.1-T2V-1.3B 为基座做 chunk-wise 因果建模（每个 chunk 3 个 latent 帧，KV cache 持 12 个 latent 帧），并在训练长度及 201 帧、405 帧三个时程上评测 VBench 视觉保真度与相机可控性。
- **Inference**: 长视频的误差累积主要表现为视角漂移与几何不一致，显式几何分支配合自验证奖励的几何后训练，可在每帧计算不随时程增长的前提下抑制漂移。
- **Recommendation**: 做流式长视频相机控制时，可复现其双分支因果设计与几何奖励后训练，并把评测拉到 405 帧级长时程，而不是只报训练长度内的指标。

**Key figures**

*Framework - Overview. JAG is a spatially-grounded causal video diffusion model. Under interactive camera control, it streams long videos with coherent appearance and geometry in real time.*

![Spatially-Grounded Long Video Generation with Self Geometry Forcing - framework](res/2612.21014_framework.png)

*Result - JAG Framework includes two components: (1) Spatially-grounded Causal Generation (Section 3.2) that jointly models visual appearance and scene geometry within a unified causal diffusion proce*

![Spatially-Grounded Long Video Generation with Self Geometry Forcing - result](res/2612.21014_result.png)

**Why this ranks #2**: 分数 8.0（NeurIPS 2026）：JAG 用双分支因果扩散 Transformer 同时建模外观与几何，提出 Self Geometry Forcing 以自预测几何结构作长期记忆并施加自验证几何奖励；基于 Wan2.1-T2V-1.3B 微调，每 chunk 含 3 个 latent 帧、KV cache 保留 12 个 latent 帧，在 201/405 帧长时程上评测并保持每帧计算恒定。

---

### 3. Cameras Inside My Heads: In-Head Ray Encoding for Video Diffusion Transformers

**arXiv**: [2612.26568](https://arxiv.org/abs/2612.26568) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, camera-control, video-diffusion-transformer, attention-encoding, zero-init, Meta Reality Labs | **Categories**: cs.CV | **Pages**: 21

**Authors**: Samuel Rota Bulò; Lorenzo Bertoni; Denis Rozumny; Duncan Zauss; Peter Kontschieder

**Affiliation**: Meta Reality Labs

**Abstract**

> Camera control is commonly added to a pretrained video diffusion transformer by fine-tuning it to follow a prescribed camera trajectory. Existing fine-tuning methods add relative camera encodings through a separate attention branch, which must learn its own attention from scratch, or absolute rays to the pretrained queries and keys, which ties attention to an arbitrary world frame. Pretrained heads, however, already attend along cross-frame correspondences, so we let them carry the camera. InHeRE (In-Head Ray Encoding) gives a few of these heads extra value channels expressed in per-token ray cameras, so that their attention delivers the relative camera transform of every match. The camera never enters the attention logits, the model is unchanged at initialization, and its output is invariant to the world frame. Across experiments on text-to-video, image-to-video and multi-image-to-video generation with three video backbones, InHeRE consistently follows the requested camera trajectories more closely than state-of-the-art camera encodings and adapts faster, without degrading video quality.

**Key findings**

- **Finding**: InHeRE 在相机参数为 141.7M / 70.8M 量级的两组骨干配置下，位置 AUC 比 UCPE 的独立注意力分支高 17–19%，在 text-to-video、image-to-video、multi-image-to-video 三类任务与三个骨干上均更贴合请求轨迹且适配更快，同时不降低视频质量。
- **Inference**: 预训练注意力头本已沿跨帧对应关系在注意，让这些对应顺带携带相对相机变换，比新增注意力分支从零学习、或注入绑死世界坐标系的绝对 ray 更数据高效。
- **Recommendation**: 给视频 DiT 加相机控制时应优先改造现有头部的 value 通道（且零初始化），并以位置/姿态 AUC 在多个骨干与多种条件任务上验证，而非只报单一骨干的相机误差。

**Key figures**

*Result - Where the camera enters a self-attention layer. One head per row, coloured as in Fig. 1 (query camera , key cam- era , new parts blue, 0: zero-initialized). Absolute: + adds world-frame rays*

![Cameras Inside My Heads: In-Head Ray Encoding for Video Diffusion Transformers - result](res/2612.26568_result.png)

**Why this ranks #3**: 分数 8.0：InHeRE 不在注意力里新加分支，而是给预训练视频 DiT 的少数头附加 per-token 光线相机的额外 value 通道，使已有跨帧对应直接给出相对相机变换；零初始化保持初始模型不变、输出对世界坐标系不变，位置 AUC 比 UCPE 高 17–19%，并在 3 个视频骨干的 T2V/I2V/多图到视频任务上验证。

---

### 4. Panova 1.0: A Foundation Model for Panoramic Image Generation

**arXiv**: [2612.26631](https://arxiv.org/abs/2612.26631) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, panoramic-image-generation, equirectangular-projection, data-curation, benchmark, Ke Holdings | **Categories**: cs.CV | **Pages**: 50

**Authors**: Xinliang Wang; Yifeng Shi; Mingwei Xing; Weiwei Tan; Zhenjia Li; Jinrang Jia

**Affiliation**: Ke Holdings Inc.

**Abstract**

> A full-sphere panorama captures the complete 360° horizontal and 180° vertical field of view from a single viewpoint and is typically stored as an equirectangular projection (ERP). ERP images must keep the left and right boundaries periodic, absorb latitude-dependent scale distortion, and stay coherent across viewing directions. We present Panova 1.0, a foundation model for panoramic image generation, together with a framework for scalable data curation, ERP-aware post-training, and multidimensional evaluation. From 12,201,444 multi-source candidates, an ERP-aware pipeline selects approximately one million captioned training panoramas. Building on FLUX.2-klein-base-9B, we combine circular positional encoding, circular latent encoding and decoding, and projection-aware flow matching into a strong baseline, then add Sphere-aware Detail LoRA and Step- and Region-aware On-Policy Distillation (SR-OPD) so that pretrained visual detail can be transferred while better preserving spherical consistency. Panobench scores eight objectives: global image-text alignment, fine-grained question answering, target-style adherence, visual quality, aesthetics, seam continuity, cross-seed diversity, and agreement with a real-world panorama distribution, and it checks those metrics with controlled diagnostics. On this benchmark Panova 1.0 leads the compared panoramic generators in text alignment, fine-grained instruction following, visual quality, aesthetic performance, and style control, while remaining competitive in seam continuity. The Panova framework further supports 8-step sampling for faster generation, panorama inpainting and outpainting, and high-resolution detail enhancement. The project page is available at https://fyting.github.io/Panova-1.0.

**Key findings**

- **Finding**: Panova 的数据管线从 12,201,444 个多源候选筛出约 100 万条带标注训练全景，并在 FLUX.2-klein-base-9B 上结合循环位置编码、循环 latent 编解码与投影感知 flow matching；Panobench 以 8 项指标评测，含接缝连续性与与真实全景分布的一致性，并检查控制诊断。
- **Inference**: ERP 的左右周期性、纬度畸变与跨视角一致性需要在位置编码、latent 编解码、flow matching 与后训练全链路做投影感知设计，单靠数据规模不够。
- **Recommendation**: 做全景/等距柱状生成可先复用其数据筛选口径与 8 步采样配置，验收时同时报告接缝连续性与真实全景分布一致性，避免只看全局对齐而忽视球面一致性。

**Key figures**

*Framework - Panova 1.0 is a foundation model for 360◦panoramic image generation. Its data pipeline curates one million high-quality, captioned ERP panoramas from 12.2 million candidates. Built on FLUX.2-*

![Panova 1.0: A Foundation Model for Panoramic Image Generation - framework](res/2612.26631_framework.png)

*Result - Overview of the Panova 1.0 data curation pipeline.*

![Panova 1.0: A Foundation Model for Panoramic Image Generation - result](res/2612.26631_result.png)

**Why this ranks #4**: 分数 8.0：Panova 1.0 面向 360°×180° ERP 全景生成，从 12,201,444 个多源候选中筛出约 100 万条带标注训练全景，在 FLUX.2-klein-base-9B 上加循环位置编码、循环 latent 编解码与投影感知 flow matching，配 8 项指标的 Panobench 与 8 步采样，在文本对齐、细粒度指令跟随、视觉质量与美学上领先对比全景生成器。

---

### 5. Not All Prompt Tokens Should Paint: Tracing and Routing Auxiliary Tokens in Text-to-Image Diffusion

**arXiv**: [2612.22461](https://arxiv.org/abs/2612.22461) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, text-to-image, prompt-following, conditioning-pathway, benchmark, Sun Yat-sen University | **Categories**: cs.CV | **Pages**: 21

**Authors**: Ziyi Dong; Guojun Ma; Shu-Tao Xia; Pengxu Wei; Liang Lin

**Affiliation**: Sun Yat-sen University; ByteDance; Shenzhen International Graduate School, Tsinghua University; Peng Cheng Laboratory

**Abstract**

> Text-to-image prompts contain scene descriptions and auxiliary instructions, including style terms and artist names, specifying scene appearance. Models can confuse these roles: an artist name intended to control style may introduce an unrequested person. We study how auxiliary text changes scene content and whether its influence can be controlled while preserving appearance. We introduce AuxBench, a GenEval extension measuring unrequested content (leakage) and reduced adherence to the scene (neglect) across six models. Artist suffixes increase the unrequested-person rate by 6-52 percentage points, with leakage for single names and real prompts (2-10 points). Interventions show that the leakage channel follows the text encoder (in SDXL, SD3.5 and FLUX, mainly the end-of-text summary or pooled vector rather than the artist tokens) and also carries the desired style, but leakage is established earlier than style in five of six models. We therefore restrict auxiliary access to content formation by replacing summary conditioning, delaying auxiliary text, and passing it through learned register tokens. On DreamShaper, temporal and register routing remove 84% and 94% of artist-induced leakage while retaining 34% and 25% of the measured style. Matched adapter controls isolate the benefit of restricting the conditioning path, and training-free temporal routing reduces leakage across six models. These findings connect auxiliary-induced prompt-following failures to conditioning pathways and show that routing improves the trade-off between leakage and style.

**Key findings**

- **Finding**: 在 DreamShaper 上，时序路由与寄存器路由分别去除 84% 与 94% 的艺术家名引发泄漏，同时保留 34% 与 25% 的测得风格；在 6 个模型中的 5 个里，泄漏在风格形成之前就已确立。
- **Inference**: 辅助提示词的泄漏通道是文本编码器的总结/池化向量而非艺术家 token 本身，因此限制该条件路径可在保留风格的同时抑制未请求内容，且泄漏与风格在时间上可分离。
- **Recommendation**: 训练或微调 T2I 模型时可用其训练自由的时序路由作为干预手段，并以 AuxBench 式的泄漏率与风格保留率双指标验收提示词鲁棒性，而不是只看风格得分。

**Key figures**

*Framework - Artist names introduce unrequested content. Left: same-seed GenEval generations with a 20-token artist suffix (red). SDXL and Z-Image-Turbo introduce unrequested people. Temporal routing use*

![Not All Prompt Tokens Should Paint: Tracing and Routing Auxiliary Tokens in Text-to-Image Diffusion - framework](res/2612.22461_framework.png)

*Result - Auxiliary conditioning pathways and routing strategies. (a) Image tokens attend to text keys, including auxiliary tokens and causal-encoder summary tokens; a pooled vector modulates every im*

![Not All Prompt Tokens Should Paint: Tracing and Routing Auxiliary Tokens in Text-to-Image Diffusion - result](res/2612.22461_result.png)

**Why this ranks #5**: 分数 7.7：论文把 T2I 提示词中的风格词/艺术家名等辅助 token 单列，构建覆盖 6 个模型的 AuxBench 量化「泄漏」与「忽视」；实测艺术家后缀使未请求人物出现率提高 6–52 个百分点，并通过干预定位泄漏主要经文本编码器的 end-of-text summary/pooled 向量传播，在 DreamShaper 上用时序与寄存器路由分别去除 84%、94% 泄漏。

---

### 6. CineDive: Learning Cinematic Language from References for Multi-Shot Video Creation

**arXiv**: [2612.23824](https://arxiv.org/abs/2612.23824) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, multi-shot-video, in-context-learning, mixture-of-transformers, cinematic-language, Tsinghua University | **Categories**: cs.CV | **Pages**: 15

**Authors**: Chubin Chen; Yang Jin; Kaixing Yang; Weilun Feng; Kun Xu; Dan Xu

**Affiliation**: Tsinghua University; Peking University; Renmin University of China; Institute of Computing Technology, Chinese Academy of Sciences; The Hong Kong University of Science and Technology

**Abstract**

> Cinematic multi-shot video generation requires both holistic control over cinematic language and versatile support for diverse creation modes. Existing methods largely rely on textual prompts or condition-specific modules, making it difficult to convey complex directorial intent and flexibly accommodate partially observed footage. To address these limitations, we introduce CineDive, a unified framework for reference-guided multi-shot video creation. CineDive leverages in-context learning through a Mixture-of-Transformers (MoT) architecture, where reference and target video streams interact via contextual attention to infer the reference's cinematography and narrative pacing for the target screenplay. To further support flexible creation, we propose frame-wise flow timestep conditioning, which independently manages per-frame noise levels according to assigned flow timesteps, seamlessly integrating target observations at arbitrary temporal positions. Extensive experiments demonstrate that CineDive outperforms existing methods in cinematography adherence, narrative pacing alignment and visual quality, providing a unified solution for versatile multi-shot creation modes. The project page is available at https://trubeen.github.io/CineDive-site/.

**Key findings**

- **Finding**: 在 100 个参考案例（每条 2–5 个镜头）的评测中，CineDive 取得 Cine. Adherence 0.844、Edit. Align. 0.908、Observed-ctx 0.573 与 Aes. Score 5.28，优于 HoloCine（0.795 / 0.865 / 不支持观测条件 / 4.99）与 MultiShotMaster（0.768 / 0.875 / 0.391 / 5.01）。
- **Inference**: 多镜头创作的摄影语言与叙事节奏可从参考视频以上下文方式迁移，不必依赖文本描述，而逐帧 flow 时间步可让一个模型统一覆盖从零生成、续写到关键帧补全等模式。
- **Recommendation**: 需要按参考视频风格做多镜头创作时，可采用 MoT 双流参考交互加 frame-wise timestep 的统一接口，并在自建 2–5 镜头、含多类观测的评测集上核对电影感与视觉一致性指标。

**Key figures**

*Framework - Following reference cinematic language for multi-shot video creation. Given a reference video specifying cinematic language and a target screenplay describing the desired narrative, CINEDIVE*

![CineDive: Learning Cinematic Language from References for Multi-Shot Video Creation - framework](res/2612.23824_framework.png)

*Result - Overview of CINEDIVE. The target sequence is processed by the full target DiT with N blocks, while the reference video is processed by a reference DiT initialized from M selected blocks of t*

![CineDive: Learning Cinematic Language from References for Multi-Shot Video Creation - result](res/2612.23824_result.png)

**Why this ranks #6**: 分数 7.7：CineDive 用 Mixture-of-Transformers 让参考流与目标流经 contextual attention 交互，从参考视频学到摄影语言与叙事节奏，并提出 frame-wise flow timestep 条件支持任意时间位置的观测；基于约 50K 条参考-目标对、每条 2–5 镜头的构建数据训练，在 100 例、2–5 镜头评测集上 Cine. Adherence 0.844、Aes Score 5.28 均领先对比方法。

---

### 7. Fast-SAM3Dv2: 3Dfy Anything in Images Faster with High-Fidelity Reconstruction

**arXiv**: [2612.25956](https://arxiv.org/abs/2612.25956) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, image-to-3d, training-free-acceleration, cache-extrapolation, sparse-attention, State Key Laboratory of AI Safety | **Categories**: cs.CV | **Pages**: 17

**Authors**: Mingqiang Wu; Chuanguang Yang; Weilun Feng; Zhiliang Chen; Yuqi Li; Guoxin Fan; Jitao Lu; Zhulin An; Libo Huang; Boyu Diao; Fei Wang; Yingli Tian

**Affiliation**: State Key Laboratory of AI Safety, Institute of Computing Technology, Chinese Academy of Sciences; University of Chinese Academy of Sciences; China University of Mining and Technology (Beijing); Xiamen Institute of Data Intelligence; School of Computer Science and Control Engineering, Shenzhen University of Advanced Technology

**Abstract**

> Modern image-to-3D generation models enable scalable open-world 3D asset creation from complex visual inputs, but their deployment remains challenging due to the high computational costs of iterative generation and high-dimensional 3D refinement. Existing acceleration methods exploit feature redundancy while overlooking structural evolution, extrapolation uncertainty, and spatially non-uniform computation requirements, which can compromise reconstruction quality. To address these limitations, we propose Fast-SAM3Dv2, a training-free acceleration framework for fast and high-fidelity end-to-end image-to-3D generation. Fast-SAM3Dv2 coordinates computation scheduling, cache prediction, and attention allocation through three complementary mechanisms: (1) Temporal-Structural Sensitivity-Aware Cache (TS-Cache), which jointly considers temporal dynamics, feature variations, and occupancy-based structural feedback to determine when to perform full computation or reuse cached states. (2) Evolution-Risk-Aware Damped Extrapolation (ERDE), which estimates evolution risk from trajectory variation, curvature, and prediction horizon to assess extrapolation reliability and adaptively damp predicted increments, mitigating prediction drift and error accumulation. (3) Spectral-Rank Block-Sparse Attention (SRB-Attn), which uses spectral priors extracted from coarse 3D structures to rank spatial blocks and guide probabilistic global attention routing while preserving local interactions. Extensive experiments on SAM3D demonstrate that Fast-SAM3Dv2 achieves up to 3.08x inference speedup while maintaining high-fidelity reconstruction and accurate spatial layouts. Further experiments on models sharing the same architectural paradigm demonstrate consistent gains in efficiency and reconstruction quality, supporting broader applicability. We will release the code at https://github.com/wlfeng0509/Fast-SAM3D.

**Key findings**

- **Finding**: Fast-SAM3Dv2 在 SAM3D 上实现最高 3.08× 推理加速，同时保持高保真重建与准确空间布局，并在共享同一架构范式的其他模型上观察到一致的效率与质量收益。
- **Inference**: 端到端 3D 生成的加速风险具有结构敏感性，需要由 occupancy/结构相似度等反馈决定何时全量计算、何时复用缓存，并配合基于谱先验的块稀疏注意力，而非仅利用特征冗余。
- **Recommendation**: 部署三阶段 image-to-3D 管线时可直接接入其 training-free 加速，并把 TS-Cache 的结构反馈阈值与 ERDE 的阻尼外推作为消融基线，检验加速是否牺牲空间布局。

**Key figures**

*Framework - Overview of Fast-SAM3Dv2. (a) The Fast-SAM3Dv2 pipeline connects coarse structure generation, sparse latent refinement, and final 3D asset decoding. (b) Temporal-Structural Sensitivity-Aware C*

![Fast-SAM3Dv2: 3Dfy Anything in Images Faster with High-Fidelity Reconstruction - framework](res/2612.25956_framework.png)

*Result - Changes in coarse structural occupancy across generation steps. Higher IoU indicates greater structural similarity and smaller changes between consecutive full-computation anchors.*

![Fast-SAM3Dv2: 3Dfy Anything in Images Faster with High-Fidelity Reconstruction - result](res/2612.25956_result.png)

**Why this ranks #7**: 分数 7.7：Fast-SAM3Dv2 是面向端到端图像到 3D 生成的训练自由加速框架，用 Temporal-Structural Sensitivity-Aware Cache、Evolution-Risk-Aware Damped Extrapolation 与 Spectral-Rank Block-Sparse Attention 三项机制协同调度计算、缓存预测与注意力分配；在 SAM3D 上取得最高 3.08× 推理加速并保持重建质量与空间布局。

---

### 8. Beyond Trial and Error: A Paradigm Shift toward Reliable Omni-Modal Video Generation

**arXiv**: [2612.25958](https://arxiv.org/abs/2612.25958) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, omni-modal-video, long-video-generation, moe, sparse-attention, serving-efficiency, [unverified] | **Categories**: cs.CV | **Pages**: 29

**Authors**: Lionel Deng; Muyuan Lin; Jason Chen; Muyao Chen; Xiran Chen; Yinuo Chen; Jingyi Chi; Xinyue Deng; Yuanshu Hu; Henry Huang; Yuchen Jia; Zeyu Jiang

**Affiliation**: [unverified]

**Abstract**

> We introduce PixVerse-Omni, to the best of our knowledge, the world's first video model to natively generate 90-second videos at 2K resolution. A single backbone supports generation and editing from text, images, and multimodal references without task- or modality-based routing to separate specialist models. PixVerse Omni-One, our multimodal architecture, runs on the OmniCore computational engine. For spatiotemporal contexts exceeding one million tokens, Flow-Adaptive Sparse Attention controls which tokens exchange information, while Pix-MoE selects experts for each visual token. A dual-branch design preserves local detail and global coherence at up to 99% video attention sparsity. Progressive multimodal training improves compositional control, perceptual fidelity, and preference alignment. A co-designed inference stack integrates hardware-native sparse kernels, statistically calibrated NVFP4 expert execution, and overlapped sequence parallelism, reducing serving compute cost by approximately 60% relative to the full-precision baseline while maintaining audiovisual quality. PixVerse-Omni supports up to 40 shots with sub-second temporal control and accepts up to 30 images, 5 video clips, and 5 audio clips as references. These controls combine detailed instruction following, character and product consistency, text rendering, and joint audiovisual generation with multilingual speech for cinematic and commercial creation. On the December 15, 2026 Artificial Analysis leaderboards, PixVerse-Omni, listed as PixVerse V7, ranks first in both text-to-video tracks and in the top two across all four video tracks. We introduce V-Pitfalls to evaluate physical plausibility and causal event progression. PixVerse-Omni ranks first on all six V-Pitfalls dimensions under the three-judge aggregate and achieves the highest overall score in the reported RBench comparison.

**Key findings**

- **Finding**: PixVerse-Omni 支持最多 40 个镜头与亚秒级时间控制，可接受最多 30 张图像、5 段视频与 5 段音频作为参考；在 2026-12-15 的 Artificial Analysis 榜单上（以 PixVerse V7 列名）在两条文生视频赛道均排第一、四条视频赛道均进前二。
- **Inference**: 90 秒 2K、超百万 token 的 omni-modal 视频生成必须把稀疏注意力、MoE 专家路由与推理栈（稀疏 kernel、NVFP4 专家执行、重叠序列并行）协同设计，单点优化无法支撑该时程与分辨率的服务成本。
- **Recommendation**: 评估此类视频基础模型时除生成质量外，还应看其物理合理性与因果事件顺序评测（V-Pitfalls）及 RBench 综合得分，并留意榜单列名可能与模型名不同、参考素材有数量上限。

**Key figures**

*Framework - PixVerse-Omni generation and benchmark results. Panel (a) presents selected generation examples. PixVerse-Omni ranks first in both text-to-video tracks and in the top two in both image-to-vid*

![Beyond Trial and Error: A Paradigm Shift toward Reliable Omni-Modal Video Generation - framework](res/2612.25958_framework.png)

*Result - PixVerse Omni-One architecture. The Text Encoder, Video Encoder, and audio tokenizer (AudioVAE) map the inputs to a shared token sequence. Colors distinguish modalities. Within the shared bac*

![Beyond Trial and Error: A Paradigm Shift toward Reliable Omni-Modal Video Generation - result](res/2612.25958_result.png)

**Why this ranks #8**: 分数 7.7：PixVerse-Omni 宣称是首个原生生成 90 秒 2K 视频的视频模型，单一骨干支持文本、图像与多模态参考的生成与编辑；Flow-Adaptive Sparse Attention 在超百万 token 上下文下实现最高 99% 视频注意力稀疏，Pix-MoE 按视觉 token 选专家，NVFP4 与序列并行把服务算力成本相对全精度基线降约 60%。

---

## AIGC 编辑（指令编辑 / 修补 / 个性化） · `aigc_editing` (1 papers)

只有 1 篇（rel≥8 供给本来就薄）：SurfShot 把源—目标对应做进表面锚定位置编码与表面锚定噪声，直接注入视频重拍网络，仅增加 3.8% 参数就提升相机控制与源内容保持；当天该方向够格候选 30 篇，但 relevance 达到 8 的只有 4 篇，按分数进榜的只有这 1 篇。

### 9. Surface-Anchored Correspondence Injection for Video Reshooting

**arXiv**: [2612.18434](https://arxiv.org/abs/2612.18434) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-3D, video-reshooting, camera-control, surface-anchored, positional-encoding, Monash University | **Categories**: cs.CV | **Pages**: 24

**Authors**: Boying Li; Cheng Zhang; Meng Wei; Jianfei Cai

**Affiliation**: Monash University

**Abstract**

> Video reshooting aims to change the camera trajectory of an existing video while preserving the recorded event. High-quality results depend on stable correspondence between source and target views in space, time, and appearance. Existing methods either leave this correspondence implicit or inject it indirectly through warped source renderings. We instead propose a new paradigm, in which a framework anchors source-target correspondence to observed surfaces and injects it directly into the network. First, a proposed unified camera-geometry positional encoding places local ray frames at observed surfaces, establishing token-level correspondence within attention, and reduces to its camera-only form where no surface is observed, maintaining reliable camera control under large camera motion. Second, we introduce surface-anchored noise, which transports information from the source video into the target views and, with the rendered source appearance, turns the starting state into a dense, cross-view carrier of spatial, temporal, and appearance correspondence. Injecting correspondence through both positional encoding and noise aligns the model's internal interactions with its generative starting state, enabling high-fidelity reshooting that is spatially aligned, temporally faithful, and appearance-consistent. Extensive experiments demonstrate that our method improves camera control and source-content preservation over state-of-the-art reshooting methods while maintaining strong temporal consistency across diverse and challenging camera trajectories, with only 3.8% additional parameters.

**Key findings**

- **Finding**: 在多种大角度相机轨迹实验中，SurfShot 用统一相机-几何位置编码与 surface-anchored noise 直接注入源-目标对应，仅增加 3.8% 参数即改善相机控制与源内容保持，并维持强时间一致性。
- **Inference**: 高保真视频重拍依赖源-目标在空间、时间、外观上的稳定对应；把它显式注入注意力位置编码与扩散起点，比留作隐式或经 warped 源渲染间接引导更有效。
- **Recommendation**: 做不改变事件过程、只改相机轨迹的重拍时，可优先采用「表面锚定位置编码 + 锚定噪声」范式，并同时汇报相机控制与内容保持两类指标及参数增量。

**Key figures**

*Framework - Overview of our method. (a) An estimate of the observed scene from the source video is projected into the target views. (b) This shared geometry drives the unified camera–geometry positional*

![Surface-Anchored Correspondence Injection for Video Reshooting - framework](res/2612.18434_framework.png)

*Result - Unified camera–geometry positional encoding. The lo- cal ray frame of each token is moved along its viewing ray from the camera center to its observed surface point. The relative trans- form*

![Surface-Anchored Correspondence Injection for Video Reshooting - result](res/2612.18434_result.png)

**Why this ranks #9**: 分数 8.0，aigc_editing 本日唯一入选：SurfShot 把源-目标对应锚定在观测表面并直接注入网络，统一相机-几何位置编码把局部 ray frame 移到观测表面点以建立 token 级注意力对应（无表面观测时退化为纯相机形式），再用 surface-anchored noise 把源视频的空间/时间/外观对应送入目标视图起始状态，仅增加 3.8% 参数。

---

## 3D 重建（NeRF / 3DGS / 深度 / 占据） · `recon_3d` (10 papers)

10 篇里 CAD 逆向、3DGS 与点云配准各占一块。Beyond the Final Surface 把 CAD 逆向工程形式化为从点云恢复 construction element，Fusion 360 上 solid IoU 69.05% 升到 71.82%、碎块 16.35 降到 2.67；SSUP3R 把自标定多视角解算器蒸馏进两视图重建，点图与对应质量反超教师，仅两个未标定视角即预测位姿与稠密深度；CC-GS 把 3DGS 训练峰值显存压到 2GB 以下；DAMN-GS 用可形变 Quad 父节点解耦外观与运动，形变查询少 13.5 倍；MVSPro 在概率体上做扩散。

### 10. Beyond the Final Surface: Recovering Construction Elements from Point Clouds

**arXiv**: [2612.19221](https://arxiv.org/abs/2612.19221) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, cad-reconstruction, point-cloud, boolean-operations, structured-supervision, State Key Laboratory of Human-Machine | **Categories**: cs.AI, cs.CV, cs.GR | **Pages**: 19

**Authors**: Xiangtai Yang; Hao Deng; Shaoyi Du

**Affiliation**: State Key Laboratory of Human-Machine Hybrid Augmented Intelligence, Institute of Artificial Intelligence and Robotics, Xi’an Jiaotong University

**Abstract**

> Parametric CAD models describe objects through geometric operations that can be executed and modified, so recovering them from point clouds sampled on the final surface requires more than reconstructing the observed surface alone. Boolean operations may disconnect evidence of one operation and bring surfaces from different operations into contact, so connected surface regions do not reliably indicate the construction elements underlying the model. We formulate CAD reverse engineering as construction element recovery: each element couples the membership of sampled boundary points with executable parameters comprising a local frame, cross-sectional profile, forward and backward extents, Boolean operation, and execution order. To recover these elements, we predict attractive and repulsive affinities over a candidate graph to associate distributed boundary points with element supports. We train the affinity model with a structured objective that emphasizes the affinity errors most likely to corrupt an entire support. An element encoder and parameter decoders then recover each element's parameters from its support before CAD reconstruction. On Fusion 360 Gallery, structured supervision reduces fragmentation count from 16.35 to 2.67 and improves solid IoU from 69.05% to 71.82%, with a modest increase in merge impurity. On DeepCAD, our method achieves 83.2% solid IoU. These results support construction elements as effective recovery units for executable CAD reconstruction.

**Key findings**

- **Finding**: 在 Fusion 360 Gallery 上，结构化监督把碎片数从 16.35 降至 2.67，并把实体 IoU 从 69.05% 提升到 71.82%（合并杂质略有上升）；在 DeepCAD 上实体 IoU 达到 83.2%。
- **Inference**: 布尔操作会让同一操作的证据断开、并使不同操作的表面相接，最终表面的连通区域无法可靠指示构造元素，因此需要以可吸引/排斥的亲和关系关联分散的边界点。
- **Recommendation**: 做点云驱动的可编辑/参数化 CAD 重建时，应以构造元素而非连通表面为恢复单元，并同时报告碎片数与实体 IoU，以免单看 IoU 掩盖分裂问题。

**Key figures**

*Framework - Construction elements are not determined by final- surface connectivity. In this illustrative example, E1–E3 de- note complete Add/Cut construction elements, while G1–G3 denote the surface g*

![Beyond the Final Surface: Recovering Construction Elements from Point Clouds - framework](res/2612.19221_framework.png)

*Result - Overview of construction element recovery. (a) Point-voxel encoding extracts 3D features and cues. (b) Stage 1 bridges Boolean cuts via signed affinities and Mutex Watershed (MWS). (c) Stage*

![Beyond the Final Surface: Recovering Construction Elements from Point Clouds - result](res/2612.19221_result.png)

**Why this ranks #10**: recon_3d 最高分 8.7（AAAI 2027）：论文把 CAD 逆向工程重新表述为构造元素恢复，每个元素耦合边界点成员关系与可执行参数（局部坐标系、截面轮廓、前后延伸范围、布尔操作与执行顺序）；用候选图上的吸引/排斥亲和与强调易致整块支撑损坏的结构化目标训练，Fusion 360 Gallery 碎片数从 16.35 降到 2.67、实体 IoU 从 69.05% 升到 71.82%，DeepCAD 达 83.2%。

---

### 11. SSUP3R: Geometric 3D Vision That Surpasses Its Supervision

**arXiv**: [2612.27153](https://arxiv.org/abs/2612.27153) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, two-view-reconstruction, self-supervised, pose-estimation, depth-estimation, Google DeepMind | **Categories**: cs.CV | **Pages**: 20

**Authors**: Junyu Xie; Tengda Han; Viorica Pătrăucean; Maks Ovsjanikov

**Affiliation**: Google DeepMind

**Abstract**

> We present a novel method for 3D reconstruction, which lifts image features into dense 3D pointmaps and two-view correspondences without relying on 3D ground truth, known camera intrinsics, or pre-trained 3D networks. To achieve this, we distill a self-calibrating multi-view solver operating on self-supervised 2D vision features into a two-view 3D reconstruction network. We further feed the trained network's correspondences back into the solver to close the loop. Crucially, we show that the resulting model far exceeds its own training signal, enabling dense depth reconstruction, two-view pose estimation and pairwise image correspondences with quality surpassing its initial multi-view teacher. Separately, we also show that in a wide range of indoor and outdoor benchmarks, classical 3D solvers already match or exceed published appearance-based self-supervised networks when many views are available, highlighting a blind spot in previous evaluations. Finally, we demonstrate that our approach yields stronger reconstruction and cross-domain transfer than rendering or photometric methods, and that our method outperforms both state-of-the-art self-supervised models and classical solvers by a wide margin, predicting accurate poses and dense depth from just two uncalibrated views while scaling with unlabeled video and encoder size.

**Key findings**

- **Finding**: 16 视图 BA 教师仅三角化 26% 像素、其余 74% 需插值，而 SSUP3R 在该 74% 未三角化像素上把误差降低 2.5 倍；ScanNet 上两视图 AUC@20° 由 45.5 提升到 50.9，NYUv2 深度 AbsRel 由 0.121 降到 0.099。
- **Inference**: 用稠密几何监督替代渲染/光度这类间接外观代理，使两视图前馈网络能大幅超过经典求解器；「模型超过其监督信号」说明求解器-网络闭环可持续自我提升并无标注扩展。
- **Recommendation**: 做无 3D 真值的两视图重建/深度估计时，应联合输出稠密深度与对应关系并闭环回灌求解器；评测须纳入多视图经典求解器作为强基线，同时在未跟踪像素上单独报告误差。

**Key figures**

*Framework - Given two unposed, uncalibrated views, SSUP3R, trained without 3D ground truth or known camera intrinsics, predicts cross-view correspondences, dense depth, and a 3D pointmap with both camer*

![SSUP3R: Geometric 3D Vision That Surpasses Its Supervision - framework](res/2612.27153_framework.png)

*Result - Comparison of three paradigms for 3D reconstruction without 3D ground truth. Left: Appearance-based self-supervised learning minimizes 2D pixel losses via novel view synthesis, entangling 3D*

![SSUP3R: Geometric 3D Vision That Surpasses Its Supervision - result](res/2612.27153_result.png)

**Why this ranks #11**: 分数 8.0：SSUP3R 不依赖 3D 真值、相机内参或预训练 3D 网络，把自校准多视图求解器蒸馏进两视图 3D 重建网络并回灌匹配闭环；仅两张未标定视图即可预测稠密点图、深度与相对姿态，质量超过其 16 视图 BA 教师，NYUv2 深度 AbsRel 从 0.121 降至 0.099（降 18.2%），两视图 AUC@20° 从 45.5 升到 50.9。

---

### 12. Training-Free Open-Vocabulary Dense Mapping with Exchanged Semantic-Geometric Proposal-Verification

**arXiv**: [2612.17922](https://arxiv.org/abs/2612.17922) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, open-vocabulary-mapping, slam, training-free, semantic-geometric-exchange, Oxford Robotics Institute | **Categories**: cs.CV, cs.RO | **Pages**: 8

**Authors**: Siqi Tan; Jan Quenzel; Benjamin Aaron Snowdon; Yuhao Zhang; Dongjiao He; Daniele De Martini; Maurice Fallon

**Affiliation**: Oxford Robotics Institute, University of Oxford

**Abstract**

> Large-scale dense metric 3D semantic mapping requires accurate geometry and generalizable semantics, which are difficult to achieve simultaneously with a single model or objective. Existing approaches either tightly couple semantics and geometry, compromising geometric accuracy and long-sequence scalability, or keep them separate, limiting information exchange. In this work, we propose SAGE-Map, a training-free, decoupled system for open-vocabulary mapping with controlled Semantic And Geometric Exchanges. In our system, SLAM provides metric poses and multi-view depth recovers dense geometry, with vision-language features fused into a semantic voxel map. To exchange information between decoupled stages, we introduce a proposal-verification mechanism: pose and depth priors generate correspondences filtered by semantic similarity for depth-scale correction, while semantic similarity ranking proposes revisits for geometric verification in loop closure. These exchanges recover depth accuracy under pose drift on TartanAir and halve the trajectory error on EuRoC-MH. For evaluation, we factor completion-aware IoU into labeling, coverage, and placement. On indoor and outdoor benchmarks, our system matches or surpasses recent methods in 3D semantic map quality. We further share our parkland dataset with accurate trajectories, semantic labels, and point clouds, and deploy it on an embedded device. Homepage: https://ori-drs.github.io/SAGE-Map

**Key findings**

- **Finding**: SAGE-Map 用语义相似度过滤对应关系做深度尺度校正、用语义排序提出回访做几何验证闭环，在 EuRoC-MH 上把轨迹误差减半、在 TartanAir 上恢复位姿漂移下的深度精度，并公开带准确轨迹、语义标签与点云的 parkland 数据集且可部署到嵌入式设备。
- **Inference**: 语义与几何解耦可保持几何精度与长序列可扩展性，而受控的提案-验证交换能在不重新训练的前提下补齐两路信息，是有别于紧耦合或完全分离的第三条路。
- **Recommendation**: 做大场景开放词表语义建图时，可把其提案-验证交换挂到现成 SLAM+深度+视觉-语言特征管线上，并用 completion-aware IoU 按标注、覆盖、放置三项分别定位误差来源。

**Key figures**

*Framework - SAGE-Map Creates Open-Vocabulary Dense Semantic Map for Large-Scale Structured and Unstructured Environments. The main panels show the fused RGB and semantic maps. The thumbnails show an input*

![Training-Free Open-Vocabulary Dense Mapping with Exchanged Semantic-Geometric Proposal-Verification - framework](res/2612.17922_framework.png)

*Result - System Overview. Panel letters match sections in Sec. III. Sparse SLAM (A), dense depth (B), and a generalizable backbone for open-vocabulary encoding (C) produce a queryable voxel map (D), wh*

![Training-Free Open-Vocabulary Dense Mapping with Exchanged Semantic-Geometric Proposal-Verification - result](res/2612.17922_result.png)

**Why this ranks #12**: 分数 7.7：SAGE-Map 是训练自由、几何与语义解耦的开放词表稠密语义建图系统：SLAM 提供度量位姿、多视图深度恢复稠密几何、视觉-语言特征融合成语义体素图，并以提案-验证机制双向交换信息；在 TartanAir 上从位姿漂移中恢复深度精度，EuRoC-MH 轨迹误差减半，并提出 completion-aware IoU 拆解评测。

---

### 13. OrthoCities: A Cross-City Aerial Benchmark and Height-Consistent Point Diffusion for Metric Roof Reconstruction

**arXiv**: [2612.21146](https://arxiv.org/abs/2612.21146) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, aerial-benchmark, point-cloud-diffusion, roof-reconstruction, cross-city-generalization, York University | **Categories**: cs.CV | **Pages**: 31

**Authors**: Youssef Korny; Han-Gyeol Kim; Changhyun Lee; Gunho Sohn

**Affiliation**: York University; TelePIX

**Abstract**

> Monocular reconstruction of metric LoD2 roofs is vital for urban digital twins, yet it lacks multi-city benchmarks and faces a vertical scale gap between building elevation (meters) and roof relief (decimeters). We introduce OrthoCities, a cross-city benchmark that pairs centimeter nadir orthophotos with registered metric LoD2 roof surfaces for 487,332 buildings in 12 cities across 5 countries, standardized from heterogeneous municipal sources into a common metric frame. It defines region-disjoint splits, an unseen-city protocol, and decoupled metrics for height, surface shape, facet orientation and realism, and evaluates four adapted depth regressors and a point diffusion baseline. We further propose OrthoDiT, a height-consistent point diffusion model: a height-supervised upsampler places the roof at its metric elevation, while a point denoiser generates the relief above an eave datum and learns the upsampler's heights through a height-consistency loss. OrthoDiT reaches a height error comparable to depth foundation models (0.66 m), the best F1@25 cm (0.705) and orientation error (3.3°), and an order-of-magnitude lower KID, preserving the sharp facets that regressors smooth away. Controlled experiments suggest that geographic diversity improves generalization to unseen cities more than additional samples at a fixed budget, and a small experiment that OrthoDiT, being generative, can be extended to tasks such as roof completion or potentially denoising. Data, benchmark, and code will be released.

**Key findings**

- **Finding**: OrthoCities 覆盖 12 个城市、5 个国家（四大洲）共 487,332 栋建筑；OrthoDiT 达到与深度基础模型可比的高度误差 0.66 m、最佳 F1@25 cm 0.705 与朝向误差 3.3°，KID 比回归式方法低一个数量级，并保留了回归器会抹平的尖锐折面。
- **Inference**: 把米级全局高程与分米级局部屋面起伏解耦（上采样器锚定高程、点扩散生成细节）可同时拿到度量精度与几何锐度；且地理多样性比固定预算下加样本更利于零样本跨城泛化。
- **Recommendation**: 做城市级 LoD2 屋面重建时，可改用其区域不重叠与未见城市协议评估泛化，并利用生成式模型的灵活性扩展到屋面补全或去噪等任务。

**Key figures**

*Framework - From one aerial image and building masks, OrthoDiT generates every roof of a Wellington neighborhood as a metric point cloud. Top: crops with their masks. Right: the image and OrthoDiT’s poi*

![OrthoCities: A Cross-City Aerial Benchmark and Height-Consistent Point Diffusion for Metric Roof Reconstruction - framework](res/2612.21146_framework.png)

*Result - OrthoCities at a glance. Left: a Calgary crop with its SAM2 mask, the LoD2 footprint before (dashed) and after (solid) registration, and the sampled roof points. Right: one building per city*

![OrthoCities: A Cross-City Aerial Benchmark and Height-Consistent Point Diffusion for Metric Roof Reconstruction - result](res/2612.21146_result.png)

**Why this ranks #13**: 分数 7.7：OrthoCities 提供厘米级正射影像与配准的度量 LoD2 屋面真值，覆盖 5 个国家 12 个城市 487,332 栋建筑，并定义区域不重叠划分与未见城市协议；OrthoDiT 用高度监督上采样器把屋面放到度量高程、点扩散生成檐口基准以上的屋面起伏，高度误差 0.66 m、F1@25 cm 0.705、朝向误差 3.3°，KID 低一个数量级。

---

### 14. CC-GS: Low-Memory 3D Gaussian Splatting Training via CPU-GPU Block-Wise Context Compositing

**arXiv**: [2612.21286](https://arxiv.org/abs/2612.21286) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, 3dgs, memory-efficient-training, cpu-gpu-pipeline, block-wise-compositing, University of Texas at Arlington | **Categories**: cs.CV | **Pages**: 24

**Authors**: Jian Xu; Siyi Wu; Yi Li; Bingzhe Li; Sian Jin; Wei Niu; Sheng Di; Yuede Ji; Miao Yin

**Affiliation**: The University of Texas at Arlington; The University of Texas at Dallas; Temple University; University of Georgia; Argonne National Laboratory

**Abstract**

> Training a single 3D Gaussian Splatting (3DGS) scene routinely requires tens of gigabytes of GPU memory, exceeding the budgets of many laptops and edge devices. Existing low-memory approaches mainly rely on block-wise training or frustum-culling-based host offloading. Because 3DGS renders each image through depth-ordered alpha compositing over all visible Gaussians, training spatial blocks independently sacrifices full-image loss supervision. Host offloading preserves this supervision by jointly rendering the visible Gaussians, but GPU memory usage still scales with the size of the visible set and can exceed the available memory for dense scenes or wide-coverage views. We propose CC-GS, a low-memory block-wise 3DGS training framework based on CPU-GPU block-wise context compositing, featuring three key designs. First, CC-GS partitions Gaussians into capacity-bounded blocks and represents non-optimized visible blocks with cached per-pixel color and residual transmittance. Depth is used only for ordering. This enables full-image loss supervision while processing one block at a time. Second, CC-GS processes each training view in two passes. A lightweight pass caches the compositing context, and a differentiable pass updates individual blocks. Third, CC-GS overlaps block gathering, host-device transfers, rendering, backpropagation, gradient offloading, and CPU-side updates through an asynchronous CPU-GPU pipeline. Experiments on standard 3DGS benchmarks show that CC-GS keeps the measured peak GPU memory below 2 GB for all evaluated scenes while matching the rendering quality of standard 3DGS. Compared with standard 3DGS, CC-GS incurs at most a $1.54\times$ dataset-level training slowdown.

**Key findings**

- **Finding**: 在标准 3DGS 基准上，CC-GS 把全部评测场景的实测峰值 GPU 显存压在 2 GB 以下，同时匹配标准 3DGS 的渲染质量，相较标准 3DGS 的数据集级训练减速至多 1.54 倍。
- **Inference**: 图像块级 alpha 合成规则可组合，使 GPU 显存只随块容量而非视图可见集规模增长，在保住全图像损失监督的同时突破了 frustum-culling 卸载方案的显存瓶颈。
- **Recommendation**: 在显存受限的笔记本或边缘设备上训练 3DGS 时，可采用其块级上下文合成加双通道（轻量缓存/可微更新）与异步 CPU-GPU 流水，并接受至多约 1.54 倍的训练时间代价。

**Key figures**

*Framework - CC-GS shrinks the GPU training unit from the full view-visible set to a capacity-bounded block. Unlike frustum-culling-based offloading, whose memory scales with view coverage, CC-GS optimiz*

![CC-GS: Low-Memory 3D Gaussian Splatting Training via CPU-GPU Block-Wise Context Compositing - framework](res/2612.21286_framework.png)

**Why this ranks #14**: 分数 7.7（NeurIPS 2026）：CC-GS 利用 alpha 混合可组合性把高斯切成容量受限块，非优化块以缓存的逐像素颜色与残余透射率表示、深度仅用于排序，因此逐块处理仍保留全图像损失监督；所有评测场景实测峰值 GPU 显存低于 2 GB，质量与标准 3DGS 相当，数据集级训练最多慢 1.54 倍。

---

### 15. PoseSpecGS: Pose-Aligned Multimodal Gaussian Splatting with Spectrum-Response Rendering

**arXiv**: [2612.22300](https://arxiv.org/abs/2612.22300) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, multimodal-novel-view-synthesis, cross-modal-alignment, gaussian-splatting, zero-shot-transfer, State Key Laboratory of CAD&CG | **Categories**: cs.CV | **Pages**: 12

**Authors**: Tao Cheng; Xingxuan Li; Yuanhang Lei; Weiran Shi; Minghao Feng; Zesong Yang; Hujun Bao; Zhaopeng Cui

**Affiliation**: State Key Laboratory of CAD&CG, Zhejiang University

**Abstract**

> Multimodal novel-view synthesis aims to reconstruct a unified scene representation from images acquired by sensors with distinct image-formation characteristics. However, modality-dependent appearance and inaccurate camera poses hinder learning a compact, reusable representation. We present PoseSpecGS, a pose-aligned Gaussian splatting method with spectrum-response rendering for multimodal novel-view synthesis. Inspired by sensor spectral responses, we first introduce Spectrum-Response Rendering, which synthesizes modality-specific images from alpha-composited shared Gaussian spectral features using compact modality-channel response operators. To address pose inaccuracies, we further introduce Cross-Modal Alignment, which registers auxiliary-modality cameras to an RGB structure-from-motion backbone and jointly refines their poses and scene parameters using RGB-guided reprojection consistency, without known rig extrinsics or synchronized frame correspondences. The representation supports static and time-conditioned multimodal reconstruction. Moreover, shared response operators pretrained across scenes enable zero-shot one-to-multimodal transfer under RGB-only supervision. Experiments demonstrate state-of-the-art reconstruction quality on the evaluated benchmarks, with reduced model storage and fewer training iterations.

**Key findings**

- **Finding**: PoseSpecGS 在评测场景上用 74.4–77.7% 更少的模型存储、更少的训练迭代达到 SOTA 重建质量，多光谱 PSNR 差距仅 0.28 dB，且共享响应算子（MS 响应算子仅 0.29k 可训练参数）可在仅有 RGB 监督时做零样本单模态到多模态迁移。
- **Inference**: 把模态差异建模为共享光谱特征上的低维响应算子，可在静态与时变设定下统一 RGB、近红外、多光谱与单色观测，并绕开对 rig 外参和同步帧对应的依赖。
- **Recommendation**: 做多模态新视角合成时可优先采用响应算子共享表示加 RGB 引导重投影的相机对齐，并从存储、训练迭代数与重建质量三轴对比单模态基线。

**Key figures**

*Framework - PoseSpecGS synthesizes multimodal novel views from RGB, near-infrared, multispectral, and monochrome observations without known rig extrinsics or synchronization. Cross-Modal Alignment regis*

![PoseSpecGS: Pose-Aligned Multimodal Gaussian Splatting with Spectrum-Response Rendering - framework](res/2612.22300_framework.png)

*Result - Overview of PoseSpecGS. Cross-Modal Alignment registers auxiliary observations to an RGB SfM backbone and refines their poses with RGB-guided reprojection, while Spectrum-Response Rendering*

![PoseSpecGS: Pose-Aligned Multimodal Gaussian Splatting with Spectrum-Response Rendering - result](res/2612.22300_result.png)

**Why this ranks #15**: 分数 7.7：PoseSpecGS 用紧凑的模态-通道响应算子从 alpha 合成后的共享高斯光谱特征生成各模态图像，并引入跨模态对齐把辅助模态相机注册到 RGB SfM 骨干、在无已知 rig 外参与同步帧的条件下联合精化位姿；模型存储比对比方法少 74.4–77.7%，训练迭代更少，多光谱 PSNR 差距仅 0.28 dB。

---

### 16. DAMN-GS: Decoupled Appearance and Motion for Non-rigid Gaussian Splatting

**arXiv**: [2612.22321](https://arxiv.org/abs/2612.22321) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, dynamic-gaussian-splatting, non-rigid-deformation, editable-scene, b-spline-distillation, University of Genoa | **Categories**: cs.CV, cs.GR | **Pages**: 31

**Authors**: Mahtab Dahaghin; David Svitov; Alessio Del Bue; Vittorio Murino; Bodo Rosenhahn

**Affiliation**: University of Genoa; Istituto Italiano di Tecnologia; Leibniz Universität Hannover

**Abstract**

> Dynamic Gaussian splatting captures fine appearance detail with dense Gaussians, but querying a deformation field for each Gaussian per frame makes motion computation scale with appearance density. Organizing motion around scene structure allows many detail primitives to share a compact deformation model. We introduce DAMN-GS, a dynamic scene representation built from Quads, each comprising a deformable rectangular parent and nested Gaussians. We first reconstruct coarse geometry with the parents, then initialize Gaussians in their local frames. Each parent receives one deformation-field query per frame for rigid motion, while four learned corner controls define a spatially varying local warp that the Gaussians follow analytically. The same warp mechanism makes a trained scene editable without retraining. When a part is re-posed, the surrounding Quads follow, and each Quad absorbs residual non-rigid motion by warping its corners, allowing surfaces to stretch and bend, with fewer artifacts on average than prior editable methods. DAMN-GS outperforms state-of-the-art methods in average PSNR on D-NeRF with 13.5x fewer deformation queries than Grid4D, and at a matched number of Gaussians renders faster on every scene and is more accurate on average. For compact deployment, fitted cubic B-splines can replace the deformation field after training. The fitted global trajectories occupy 2.5x less storage than the deformation field they replace, with an average PSNR decrease of 0.36 dB on D-NeRF. Project page: https://mahtaabdn.github.io/damn-gs-page/.

**Key findings**

- **Finding**: DAMN-GS 在 D-NeRF 上以比 Grid4D 少 13.5 倍的形变查询取得更高平均 PSNR，在相同高斯数量下每个场景渲染更快且平均更准；训练后用三次 B 样条拟合可替换形变场，全局轨迹存储减少 2.5 倍、平均 PSNR 仅降 0.36 dB。
- **Inference**: 把运动围绕场景结构（父节点）组织、让细节高斯解析地跟随局部 warp，可让大量细节基元共享同一紧致形变模型，同时借角点弯曲吸收残余非刚性而支持重摆姿编辑。
- **Recommendation**: 做可编辑动态 3DGS 时可用「结构父节点 + 细节子高斯」分层并训练后拟合 B 样条压缩部署，以形变查询次数、每场景渲染速度与编辑稳定性作为评估口径。

**Key figures**

*Framework - Structure carries motion, detail just rides along. We introduce Quads, hierarchical scene primitives comprising a deformable rectangular parent and nested Gaussians. (a) Each parent receives*

![DAMN-GS: Decoupled Appearance and Motion for Non-rigid Gaussian Splatting - framework](res/2612.22321_framework.png)

*Result - DAMN-GS pipeline. We reconstruct coarse geometry with rectangular parents, then nested Gaussians are initialized on local grids to form Quads. Each Quad receives one deformation-field query*

![DAMN-GS: Decoupled Appearance and Motion for Non-rigid Gaussian Splatting - result](res/2612.22321_result.png)

**Why this ranks #16**: 分数 7.7：DAMN-GS 以 Quad（可变形矩形父节点 + 嵌套高斯）组织动态场景，每个父节点每帧只查询一次形变场做刚性运动、4 个学习到的角点控制定义空间变化局部形变，形变查询比 Grid4D 少 13.5 倍，在 D-NeRF 上平均 PSNR 优于 SOTA；同一形变机制还让训练好的场景无需重训即可重摆姿。

---

### 17. GAMES: Hierarchical Graph-Guided Agentic Modeling for Editable Scenes from Multi-View RGB Images

**arXiv**: [2612.23639](https://arxiv.org/abs/2612.23639) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, editable-scene, scene-graph, agentic-refinement, image-to-3d, Ningbo Institute of Materials Technology | **Categories**: cs.CV | **Pages**: 23

**Authors**: Li Lv; Shijie Wang; Bofeng Wu; Yu Chen; Haoxuan Zhao; Jianfei Ge; Jiangjian Xiao

**Affiliation**: Ningbo Institute of Materials Technology and Engineering, Chinese Academy of Sciences; Ningbo University

**Abstract**

> Reconstructing interactive, editable scenes from multi-view RGB images requires accurate object geometry, appearance, and spatial relationships, together with individually manipulable objects. Existing methods often struggle to faithfully recover object shapes and layouts. We present GAMES, an agentic framework that turns spatial dependencies into an explicit reconstruction schedule. Specifically, GAMES combines predicted geometry with multi-view instance evidence to construct a hierarchical scene graph encoding support and attachment relations. We combine procedural modeling with image-to-3D generation to initialize the scene, accommodating both interactive structures and complex geometry. Guided by the hierarchy, the agent refines object geometry and layout against the original observations in parent-to-child order, with subsequent corrections informed by the updated scene context. Geometric corrections take the form of part-parameter edits for procedural assets and control-lattice deformations for generated meshes. The framework further recovers missed objects as independent assets, corrects contact gaps and interpenetration, and alternates material and lighting refinement. The resulting scenes closely match the observed geometry, layout, and appearance. On ScanNet++ and Replica, GAMES achieves lower Chamfer distance and higher F@5cm than all evaluated baselines, and leads on PSNR, SSIM, and LPIPS on held-out views.

**Key findings**

- **Finding**: 在 ScanNet++ 与 Replica 上，GAMES 把 Chamfer 距离分别降低 0.93 cm 与 2.18 cm，并把 F@5cm 提升 9.90 与 18.31 个百分点；在 ScanNet++ 上 PSNR 比最佳基线高 3.16 dB，其中几何修正单独带来 9.49 cm 的 CD 下降与 26.69 个百分点的 F@5cm 提升。
- **Inference**: 把可编辑场景重建拆成由层级场景图驱动的父到子顺序修正，并区分程序化资产（部件参数编辑）与生成网格（控制格变形）的修正方式，能同时改善物体形状、接触关系与布局一致性。
- **Recommendation**: 做多视图可编辑场景重建时，可先引入层级场景图确定重建顺序，再复用其两类几何修正与遗漏物体恢复，并以 CD/F@5cm 加留出视角 PSNR/SSIM/LPIPS 共同汇报。

**Key figures**

*Framework - GAMES reconstructs interactive, editable scenes from posed multi-view images. Hybrid modeling combines articulated structures with detailed surface geometry in one scene. Inset A compares an*

![GAMES: Hierarchical Graph-Guided Agentic Modeling for Editable Scenes from Multi-View RGB Images - framework](res/2612.23639_framework.png)

*Result - Overview of GAMES. (a) Scene parsing estimates geometry and associates multi-view observations to construct a hierarchical scene graph. (b) Hybrid scene initialization generates object refer*

![GAMES: Hierarchical Graph-Guided Agentic Modeling for Editable Scenes from Multi-View RGB Images - result](res/2612.23639_result.png)

**Why this ranks #17**: 分数 7.7：GAMES 用预测几何加多视图实例证据构建含支撑/附着关系的层级场景图，把空间依赖变成显式重建顺序，再由 agent 自父到子迭代修正几何与布局（程序化资产改部件参数、生成网格做控制格变形）；在 ScanNet++ 与 Replica 上 Chamfer 距离低于所有评测基线、F@5cm 更高，留出视角的 PSNR/SSIM/LPIPS 也领先。

---

### 18. MVSPro: Multi-View Stereo with Probability Volume Diffusion

**arXiv**: [2612.25898](https://arxiv.org/abs/2612.25898) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, multi-view-stereo, probability-volume-diffusion, cost-volume-regularization, efficient-mvs, University of Science and Technology | **Categories**: cs.CV | **Pages**: 9

**Authors**: Rui Yang; Jianfei Jiang; Qiankun Liu; Huimin Ma

**Affiliation**: University of Science and Technology Beijing

**Abstract**

> Existing learning-based Multi-View Stereo (MVS) methods typically rely on cost volume regularization to suppress matching noise. However, conventional CNN-based regularization is constrained by local receptive field, whereas Transformer-based regularization introduces substantial computational overhead. To address these limitations, we propose MVSPro, an MVS framework with Probability Volume Diffusion (PVD) that performs condition-guided reverse diffusion directly on the compact probability volume. The merits of our method lie in three aspects: (1) The probability volume is much more compact than the cost volume, which naturally introduces less computational cost; (2) A Depth Attention Module (DAM) and a Spatial Attention Module (SAM) decouple context modeling along the depth and spatial dimensions, respectively; and (3) PVD serves as a lightweight plug-in for existing coarse-to-fine MVS methods and consistently improves their performance. Extensive experiments on the DTU dataset and the Tanks-and-Temples benchmark show that MVSPro outperforms existing state-of-the-art methods without monocular vision foundation models while maintaining a superior balance between performance and efficiency.

**Key findings**

- **Finding**: 在 DTU 5 视图 832×1152 评测下，MVSPro 整体误差 0.278、精度 0.313、完整度 0.243、GPU 显存 2.7 GB、耗时 0.10 s，整体误差优于仅用 3D CNN U-Net 的基线（0.294）；高分辨率训练的 MVSPro* 整体误差 0.270。
- **Inference**: 概率体比代价体紧凑得多，在其上做扩散正则化能以低显存开销缓解 CNN 局部感受野与 Transformer 开销的矛盾，且 PVD 可作即插即用模块持续提升现有粗到细 MVS 方法。
- **Recommendation**: 在现有粗到细 MVS 管线里可先加装 PVD（配合 DAM/SAM 解耦注意力）做低成本升级，并以 DTU 误差、GPU 显存与耗时三元组对比，同时声明是否使用单目基础模型预训练。

**Key figures**

*Framework - Comparison with SOTA coarse-to-fine MVS meth- ods in terms of efficiency and performance. (a) Running time and GPU memory consumption at a resolution of 832×1152 with 5-view images on DTU. (*

![MVSPro: Multi-View Stereo with Probability Volume Diffusion - framework](res/2612.25898_framework.png)

*Result - Visualization comparison of 3D CNN U-Net with- out and with our proposed PVD. The middle column visu- alizes, at each pixel, the probability value in the probability volume corresponding to*

![MVSPro: Multi-View Stereo with Probability Volume Diffusion - result](res/2612.25898_result.png)

**Why this ranks #18**: 分数 7.7（AAAI 2027）：MVSPro 直接在更紧凑的概率体上做条件引导的反向扩散（PVD），并用深度注意力 DAM 与空间注意力 SAM 分别解耦深度与空间维度的上下文建模；DTU 上 5 视图 832×1152 评测时仅 2.7 GB GPU 显存、0.10 s，整体误差 0.278（高分辨率版 0.270），在不使用单目视觉基础模型的对比中兼顾性能与效率。

---

### 19. Cross-Modal Prior-Guided Training with Visual Foundation Models for Unsupervised LiDAR Point Cloud Registration

**arXiv**: [2612.26093](https://arxiv.org/abs/2612.26093) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, lidar-registration, unsupervised, visual-foundation-model, teacher-student, Fujian Key Laboratory of Urban | **Categories**: cs.CV | **Pages**: 23

**Authors**: Kezheng Xiong; Shiyun Xu; Sheng Ao; Mingming Wang; Siqi Shen; Chenglu Wen; Cheng Wang

**Affiliation**: Fujian Key Laboratory of Urban Intelligent Sensing and Computing, Xiamen University; Key Laboratory of Multimedia Trusted Perception and Efficient Computing, Ministry of Education of China, Xiamen University; School of Vehicle and Mobility, Tsinghua University; Guangzhou Automobile Group Co., Ltd.

**Abstract**

> Visual Foundation Models (VFMs) have demonstrated strong capabilities in visual-geometric tasks such as image matching and 3D reconstruction. Recent work has revealed the potential of VFMs in label-free indoor RGB-D registration, where the visual modality is intrinsic to the task. A natural question follows: can this success extend to more challenging outdoor scenarios characterized by sparse, irregular LiDAR data with only partial visual coverage? We answer this with PROMOTER, a novel teacher-student framework for unsupervised LiDAR registration that bridges visual priors and sparse LiDAR geometry. To leverage pre-trained geometric priors for 3D registration, we must disentangle them from confounding signals introduced by modality and task gaps under partial visual coverage. To this end, we introduce a lightweight Adaptive Prior Integrator that extracts and integrates these priors into an enhanced teacher, together with a Perceptual-Geometric Labeler that produces high-quality pseudo-labels. For student training, we propose Matchability-Anchored Training to improve robustness under noisy supervision. Experiments on KITTI and nuScenes demonstrate state-of-the-art performance and improved scalability across registration models and VFMs,while incurring no additional parameters at inference.

**Key findings**

- **Finding**: PROMOTER 在 KITTI 与 nuScenes 上取得无监督 LiDAR 配准 SOTA，在 KITTI 训练、nuScenes 测试的跨数据集设置下远距离 RR@[40, 50) 提升 4.3%，且可扩展到不同配准学生模型与 VFM 组合，推理阶段不增加任何参数。
- **Inference**: 把 VFM 先验迁移到稀疏室外 LiDAR 时，必须先用 3D 几何筛选并剥离模态/任务差距带来的混淆信号，否则 32 线 LiDAR 在 nuScenes 中覆盖不超过 1% 图像像素的有限重叠会把噪声放大成错误监督。
- **Recommendation**: 做无监督 LiDAR 配准可复用其「先验整合教师 + 感知-几何伪标签 + 可匹配性锚定」三步配方，并按近/远距离区间与不同 VFM 先验分别报告扩展性。

**Key figures**

*Result - The Overall Pipeline of PROMOTER. Our (1) AdaPI first extracts reliable priors from VFMs using 3D geometry and then adaptively integrates them into the teacher. The (2) PGL then provides rob*

![Cross-Modal Prior-Guided Training with Visual Foundation Models for Unsupervised LiDAR Point Cloud Registration - result](res/2612.26093_result.png)

**Why this ranks #19**: 分数 7.7（NeurIPS 2026）：PROMOTER 是面向无监督 LiDAR 配准的教师-学生框架，用轻量 Adaptive Prior Integrator 把 VFM 几何先验融入教师、用 Perceptual-Geometric Labeler 产出伪标签，并提出 Matchability-Anchored Training 抗噪；在 KITTI 与 nuScenes 上取得 SOTA，跨数据集远距离场景 RR@[40, 50) 提升 4.3%，且推理时无额外参数。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- aigc_3d axis final count: 19
- Wild-cards in this axis: 0
- Figure assets: 2026-12-17/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-17_aigc_3d_entry.md`.
