# Mine Arxiv Daily Digest - 2026-12-15 (AIGC 生成 / 编辑 / 3D 重建 Axis, 21 papers)

**Generated**: 2026-12-15 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-14 (announced 2026-12-15 01:00 UTC)

**Batch window**: 2026-12-08T19:00:00Z .. 2026-12-14T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: aigc_3d (21 papers, base 30, cap 35)

**Directions**: aigc_generation (6), aigc_editing (2), recon_3d (13)

**Selection**: 21 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 图像 / 视频 / 3D / 4D 内容的生成与编辑，以及从观测中恢复几何的 3D 重建

**Wild-card**: 0 篇 —— aigc_generation 90 篇、aigc_editing 48 篇、recon_3d 133 篇够格候选都远超本轴 21 个席位，名额全部由同轴内更靠前的论文占满，没有启用任何补位名额。

本轴 21 篇 vs 基准 30，缺 9 个名额让给 world_embodied：aigc_generation 6 篇（基准 18）、aigc_editing 2 篇（基准 5）、recon_3d 13 篇（基准 7，超 6）。recon_3d 的 7 篇 rel≥9 全部入选，多出的 6 个名额由同轴的 rel8 候选补足；缺的 9 个名额按「薄 direction 让出而不是被填充」的口径让出，不凑数。

---

## AIGC 生成（图像 / 视频 / 3D / 4D） · `aigc_generation` (6 papers)

6 篇的共同主线是「给冻结扩散模型加一条可控的接口」。Surround 把稀疏视角渲染成持续点云条件生成 360° 视频，蒸馏后 6.8 FPS、约 27 倍加速，PSNR 比 ArtiFixer-3D 高约 1 dB；Who Says What 用反脚本对比引导在采样阶段把台词分给正确的说话人，LTX 整段遵循率 15.5% 升到 27.1%；Unlocking 3D 只训 2.7% 参数的相机适配器、用 SfM 对应做监督，单次前向出最多 20 个视角。效率一侧：CAMR 去掉辅助扩散模型，4 步蒸馏训练时间比 DMD2降约 80%；CanoST 每个视频只跑一次扩散再连续渲染到任意分辨率，LPIPS 降 11.9%–24.9%；DipMem 用镜头记忆检索把叙事视频拉到小时级。

### 1. Surround: Camera-Controllable 360° Video Generation from Sparse Views via Persistent 3D Conditioning

**arXiv**: [2612.22924](https://arxiv.org/abs/2612.22924) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, 360-video, camera-control, video-diffusion, point-cloud-conditioning, sparse-view, Carnegie Mellon University | **Categories**: cs.CV | **Pages**: 22

**Authors**: Khiem Vuong; Nikhil Keetha; Johannes Schönberger; Lorenzo Bertoni; Christian Richardt; Samuel Rota Bulò; Deva Ramanan; Srinivasa Narasimhan; Peter Kontschieder; Peter Hedman

**Affiliation**: Carnegie Mellon University; Meta Reality Labs

**Abstract**

> Generating camera-controllable 360° video from a few perspective images enables immersive exploration of real-world scenes. Existing novel-view synthesis (NVS) methods often combine 3D reconstruction with video diffusion priors, but generate perspective videos with a narrow field of view. Current 360° generative models either perform only panoramic outpainting or require a panorama as input, so they cannot use multiple unordered perspective images. We propose Surround, which generates camera-controllable 360° video from a variable number of unordered perspective images by fine-tuning a pretrained video diffusion model with minimal changes. Like recent perspective methods, Surround conditions on point-cloud renders instead of Plucker rays for more accurate camera control with less post-training. Perspective renders become empty when the camera leaves the input field of view, but 360° renders tend to keep the reconstructed points in view and thus continue to guide Surround. As the renders are sparse and lack appearance detail, Surround also takes the input images as context. We further distill Surround into a few-step autoregressive generator that streams long 360° video at up to 6.8 frames per second. Surround outperforms perspective NVS methods as well as a perspective version of itself, and produces temporally consistent videos, which we attribute to generating the whole scene at once. It also surpasses existing 360° generative methods in video quality and camera control, and its videos yield better 3D Gaussian Splatting reconstructions than those of perspective methods.

**Key findings**

- **Finding**: SURROUND 在单张 B200 上以 40 步去噪生成 1920×960 视频仅 0.25 FPS，蒸馏为带固定大小缓存的少步自回归生成器后提升到 6.8 FPS，约 27× 加速。
- **Inference**: 360° 全景每帧都覆盖相机周围整个场景，输出本身即可充当记忆，因此后续流式化不必依赖透视流式模型的检索机制。
- **Recommendation**: 需要从几张随手拍视角图做沉浸式浏览或为下游 3DGS 提供多视角素材时，可优先复现其点云渲染条件加流式蒸馏的路线。

**Key figures**

*Framework - SURROUND generates camera-controllable 360° video from unordered perspective images and a text description by fine-tuning a pretrained video diffusion model with minimal changes. Given one o*

![Surround: Camera-Controllable 360° Video Generation from Sparse Views via Persistent 3D Conditioning - framework](res/2612.22924_framework.png)

*Result - Overview of SURROUND. Given unordered perspective images as input, SURROUND generates a 360° video along the camera path. Stage 1: we reconstruct a point cloud from the input views with a fe*

![Surround: Camera-Controllable 360° Video Generation from Sparse Views via Persistent 3D Conditioning - result](res/2612.22924_result.png)

**Why this ranks #1**: 用少量无序透视图像生成相机可控 360° 视频，对预训练视频扩散模型只做最小改动，靠点云渲染做持续 3D 条件；蒸馏成少步自回归生成器后可达 6.8 FPS，较自回归基线约 27× 加速，PSNR 比 ArtiFixer-3D 高约 1 dB、LPIPS 低约 15%。

---

### 2. Who Says What? Controlling Speaker Assignment in Joint Audio-Video Generation

**arXiv**: [2612.14429](https://arxiv.org/abs/2612.14429) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, joint-audio-video, speaker-control, training-free, contrastive-guidance, Indiana University Bloomington | **Categories**: cs.CV | **Pages**: 13

**Authors**: Yu Wang; Juhyung Ha; Frangil M Ramirez; Chaoqi Zhang; Manikya Venkata Gnaneswar Villuri; David J. Crandall

**Affiliation**: Indiana University Bloomington; State University of New York at Stony Brook

**Abstract**

> Joint audio-video generators can produce coherent conversations while assigning lines to the wrong people, even when the script explicitly specifies which person in the input image should speak each line. We address this gap by grounding the same speaker assignments in both visual states and textual contrasts. Visual references derived from the first frame depict the designated characters speaking while the others listen. Contrastive script guidance reinforces these roles by comparing the requested script with a counter-script that reallocates the same lines. Together, these conditions redirect a pretrained generator during sampling, without task-specific training, supplied speech, or a driving video. We apply references locally in space and time, and on LTX use audio-to-text attention to place them within the ongoing generation. We construct a benchmark with paired scripts that keep the input image and spoken words fixed while changing speaker assignments. On LTX, joint conditioning improves whole-script adherence by 75\% and increases the rate of satisfying both assignments by a factor of 3.3 relative to native generation. It also follows scripts for which both individual components misassign the same line, while retaining comparable measured motion and audiovisual synchronization. On the MOVA model, the method improves per-line speaker adherence by 13.2\% relative to native generation, extending speaker control to a second backbone.

**Key findings**

- **Finding**: 在 LTX 上，联合条件使整段脚本遵循率从 15.5% 升至 27.1%，同一图像与台词下同时满足两项指派的比例相对原生生成提升 3.3 倍，且动作与音画同步指标保持可比。
- **Inference**: 预训练联合音视频模型已隐含可辨识的说话人线索，缺的是推理时把该线索绑定到指定角色的控制信号，而非重新训练底模。
- **Recommendation**: 无法重训底模的对话类音视频产品，可把首帧视觉参考加反向脚本对比引导作为即插即用模块接入现有 LTX 或 MOVA 流水线。

**Key figures**

*Framework - Fluent dialogue can violate speaker assignments. The input is a first frame and a text prompt that describes each speaker and assigns every line; the B→A→B→A script has the same words with t*

![Who Says What? Controlling Speaker Assignment in Joint Audio-Video Generation - framework](res/2612.14429_framework.png)

*Result - Training-free speaker control, illustrated for an A, A, B script. Left: three predictions at the same state yk combine visual references with contrastive script guidance. The counter-script*

![Who Says What? Controlling Speaker Assignment in Joint Audio-Video Generation - result](res/2612.14429_result.png)

**Why this ranks #2**: 针对联合音视频生成中台词被分配给错误说话人的问题，用首帧派生的局部视觉参考加与 counter-script 对比的文本对比引导，在采样阶段免训练重定向生成器；LTX 上整段脚本遵循率从 15.5% 提到 27.1%，同时满足两人指派的比例升 3.3 倍，MOVA 上逐行遵循率提升 13.2%。

---

### 3. Text-to-Image Diffusion Distillation with Conditional Attraction and Marginal Repulsion

**arXiv**: [2612.14481](https://arxiv.org/abs/2612.14481) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, distribution-matching-distillation, few-step-generation, text-to-image, training-efficiency, Zhejiang University | **Categories**: cs.CV, cs.LG | **Pages**: 16

**Authors**: Lu Wang; Zhenyu Zhou; Can Wang; Chun Chen; Zeyu Zheng; Defang Chen

**Affiliation**: Zhejiang University; UC Berkeley

**Abstract**

> Few-step text-to-image generation can be achieved by distilling a pretrained diffusion model with Distribution Matching Distillation (DMD), or by training a generator directly on data with drifting models. These methods impose distinct training requirements: DMD incurs substantial overhead from training an auxiliary diffusion model, whereas drifting models require large sets of generated samples for each condition to estimate the drifting field. Both limitations arise from estimating the evolving conditional generator distribution. To address this issue, we propose Conditional Attraction and Marginal Repulsion (CAMR), a framework that preserves conditional attraction while defining repulsion against the marginal reference. CAMR combines a teacher-derived field formed from the conditional-unconditional score difference with a sample-derived field that repels from the evolving generator marginal, approximated using a queue shared across conditions. This formulation removes the need for auxiliary score estimation and large sample sets for each condition. Experiments on three Stable Diffusion 3 backbones demonstrate that CAMR achieves superior generation quality while reducing training time by approximately 80% compared to DMD2. Project page: https://zju-pi.github.io/diff-distiller/camr/.

**Key findings**

- **Finding**: 在 Stable Diffusion 3 Medium 的 4 步生成设置下，CAMR 的 HPSv2.1 平均分为 32.32（DMD2 为 30.58），训练开销为 4.1 A100-80GB GPU 小时，对比 DMD2 的 20.5。
- **Inference**: 省去辅助扩散模型分数估计、改用跨条件共享队列近似边际排斥，可在不牺牲少步生成质量的前提下把蒸馏成本压到约五分之一。
- **Recommendation**: 复现少步 T2I 蒸馏时可直接用 CAMR 替换 DMD2 作基线，并在 1024×1024 多骨干设置下以 HPSv2.1 与 PickScore 为主指标验证。

**Key figures**

*Result - Training pipeline of CAMR. The clean prediction from the generator is renoised to compute the loss induced by the teacher- derived field (LT, top), while its channel statistics and frozen en*

![Text-to-Image Diffusion Distillation with Conditional Attraction and Marginal Repulsion - result](res/2612.14481_result.png)

**Why this ranks #3**: CAMR 把少步蒸馏拆成教师条件-无条件分数差形成的条件吸引场与跨条件共享队列估计的边际排斥场，去掉辅助扩散模型与大样本集；在三个 SD3 骨干上做 4 步 T2I 生成质量更优，训练时间比 DMD2 约降 80%（SD3 Medium 上 4.1 vs 20.5 A100-80GB GPU 小时）。

---

### 4. DipMem: Hour-Scale Narrative Video Generation via Text-Guided Retrieval of Diversity-Preserving Memory

**arXiv**: [2612.14514](https://arxiv.org/abs/2612.14514) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, narrative-video, training-free, kv-cache-memory, autoregressive-video, University of Southern California | **Categories**: cs.CV | **Pages**: 19

**Authors**: Qixin Hu; Youngrae Kim; Hong-En Chen; C. -C. Jay Kuo

**Affiliation**: University of Southern California

**Abstract**

> Autoregressive (AR) video diffusion can generate videos of arbitrary length, but existing training-free methods focus on a single prompt. Multi-shot narratives change prompts and often return to earlier characters and places long after they have left the attention window. The generator therefore needs a memory of earlier shots, yet keeping the full key-value (KV) history is redundant and grows with video length. We propose DipMem, a training-free method that adds such a memory to existing AR video models. DipMem stores each shot as a compact shot memory: a shot sink, which keeps one complete frame as a spatial reference, and a few diverse tokens, which cover how the shot changes. For each new prompt, text-guided retrieval asks a large language model (LLM) which earlier shots are relevant and reads only their shot memories. Because each shot memory has a fixed size, the memory grows only with the number of shots, which supports hour-scale narratives. On ST-Bench, DipMem improves aesthetic quality, prompt adherence, and shot cut accuracy over the native Self Forcing and LongLive 2.0 backbones, and reproduces earlier subjects more consistently when the story returns to them.

**Key findings**

- **Finding**: 在 ST-Bench 的返回镜头评估中，DIPMEM 把 Self Forcing 的主体一致性从 43.25 提到 56.28、LongLive 2.0 从 40.04 提到 42.17，且当前镜头提示对齐同时提升。
- **Inference**: 叙事视频要记住早期角色并不靠保留更多 KV，而靠定长镜头记忆加文本路由只读相关镜头，记忆开销仅随镜头数线性增长。
- **Recommendation**: 已有自回归视频模型要做多镜头长视频时，可先接入 shot sink 加多样性压缩加 LLM 路由的免训练记忆，再评估是否值得微调。

**Key figures**

*Framework - Training-free hour-scale narrative video generation. DIPMEM uses diverse shot memories and text-guided retrieval to follow changing prompts. In this one-hour, 12-shot example, the protagonis*

![DipMem: Hour-Scale Narrative Video Generation via Text-Guided Retrieval of Diversity-Preserving Memory - framework](res/2612.14514_framework.png)

*Result - Within-shot memory strategies. (a) A sliding window keeps only recent KV. (b) A shot sink also keeps the first frame of each shot as a complete spatial reference, but misses later changes. (*

![DipMem: Hour-Scale Narrative Video Generation via Text-Guided Retrieval of Diversity-Preserving Memory - result](res/2612.14514_result.png)

**Why this ranks #4**: 面向小时级多镜头叙事视频生成，把每个镜头压缩成 shot sink 首帧加少量多样 token 的定长记忆（DPC 多样性压缩），并用文本 LLM 路由按新提示检索相关镜头记忆，免训练挂到现有自回归视频扩散模型上；ST-Bench 上 LongLive 2.0 的 Global/Shot/SCA 提升到 22.21/21.31/91.35，Self Forcing 的 SCA 从 41.20 升到 52.16。

---

### 5. Unlocking 3D in Video DiTs: Camera Adapters with SfM Supervision

**arXiv**: [2612.16999](https://arxiv.org/abs/2612.16999) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, camera-control, video-dit, novel-view-synthesis, sfm-supervision, CVSSP | **Categories**: cs.CV | **Pages**: 10

**Authors**: Ahmed Bourouis; Savas Ozkan; Alaa Eddine Mazouz; Andrea Maracani; Van-Tam Nguyen; Mete Ozay

**Affiliation**: CVSSP, University of Surrey; Télécom Paris, Institut Polytechnique de Paris; Samsung Research

**Abstract**

> Video diffusion transformers (DiTs), trained on large-scale video data, have been shown to encode rich 3D spatial priors. We show that this latent understanding can be made explicit for novel view synthesis through two lightweight interventions: (1) parallel camera attention adapters that inject relative camera geometry directly into attention through camera-aware positional encoding. (2) a sparse correspondence loss that uses sparse SIFT correspondences verified by known-camera epipolar geometry to directly supervise adapter query-key projections with an InfoNCE objective. Adding only 2.7% trainable parameters to a frozen 1.3B-parameter video DiT, our method generates a variable number of geometrically consistent novel views (up to 20) at arbitrary camera angles from one or more input images in a single end-to-end pass. On the SeVA benchmark, we outperform all prior methods on two of three evaluation splits, achieving up to 28.1 dB PSNR, while being significantly more parameter-efficient than dedicated NVS models. We further show that generated views are geometrically coherent enough for downstream 3D Gaussian Splatting reconstruction, producing 3D scene representations from a single photograph.

**Key findings**

- **Finding**: 在冻结的 1.3B 参数视频 DiT 上只增加 2.7% 可训练参数，即可单次端到端从一张或多张输入图生成最多 20 个任意角度几何一致视角，在 SeVA 三个划分中的两个上取得最优，最高 28.1 dB PSNR。
- **Inference**: 相机可控新视角合成不必训练专用模型，视频 DiT 注意力层已携带足够 3D 几何，只需相机位置编码与极几何过滤的对应监督把相机信号引出来。
- **Recommendation**: 参数量敏感的场景可只训练并行相机注意力适配器，再把生成视角直接送入 3DGS 验证几何一致性，以较少参数拿到可用的新视角能力。

**Key figures**

*Framework - Overview of CAMADAPTER. (a) Inference: Given one or more input images {Ip} and target camera poses {T, K}N*

![Unlocking 3D in Video DiTs: Camera Adapters with SfM Supervision - framework](res/2612.16999_framework.png)

*Result - Correspondence supervision pipeline. (a) SIFT nearest-neighbor matching between a training frame pair yields many noisy correspondences. (b) Lowe’s ratio test and epipolar filtering using th*

![Unlocking 3D in Video DiTs: Camera Adapters with SfM Supervision - result](res/2612.16999_result.png)

**Why this ranks #5**: 把冻结视频 DiT 中隐含的 3D 先验显式化：并行相机注意力适配器经相机感知位置编码注入相对相机几何，并用经已知相机极几何校验的稀疏 SIFT 对应做 InfoNCE 监督；仅 2.7% 可训练参数挂在 1.3B 冻结骨干上，单次前向可生成最多 20 个任意视角，SeVA 上最高 28.1 dB PSNR。

---

### 6. CanoST: Learning Canonical Generative States for Continuous Space-Time Video Super-Resolution

**arXiv**: [2612.21557](https://arxiv.org/abs/2612.21557) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, space-time-super-resolution, video-diffusion, canonical-state, consistency, KAIST | **Categories**: cs.CV | **Pages**: 21

**Authors**: Geunhyuk Youk; Jeonghyeok Do; Munchurl Kim

**Affiliation**: KAIST

**Abstract**

> Continuous space-time video super-resolution (C-STVSR) reconstructs a low-resolution, low-frame-rate video at any target spatial resolution and frame rate, a pair we refer to as an output request. Existing generative C-STVSR methods repeat generation from the same input video at each target resolution and frame rate, increasing cost and allowing restored details to vary across requests. We propose CanoST, which runs a video diffusion model once per input video to produce a request-independent canonical generative state. The state combines the input frames restored with a fixed spatial upscaling factor and their multiscale VAE decoder features. A continuous renderer reconstructs outputs at arbitrary spatial resolutions and timestamps from this state. We further introduce canonical-state adaptation, which trains the generator through rendered outputs at intermediate timestamps and larger spatial upscaling factors, shaping the state to support these outputs even though it remains defined only at input timestamps. Experiments on five benchmarks demonstrate state-of-the-art perceptual quality, with LPIPS reductions of 11.9%-24.9% relative to the best competing result in each GoPro setting. Compared with the evaluated generative C-STVSR methods, CanoST improves temporal consistency and consistency across output requests while achieving a 1.8-4.5$\times$ speedup over the fastest of these methods.

**Key findings**

- **Finding**: 在五个基准上，CanoST 于 GoPro 的每个分辨率/帧率设置相对各设置最佳对比方法取得 11.9%–24.9% 的 LPIPS 降幅，同时比最快的被评测生成式 C-STVSR 方法快 1.8–4.5 倍。
- **Inference**: 把生成与按请求渲染解耦，既避免同一输入在不同分辨率或帧率下重建细节漂移，也把重复扩散采样成本摊成一次。
- **Recommendation**: 需要交互缩放或变速播放的应用可沿用一次生成规范状态再加连续渲染的范式，并用中间时间戳输出做规范状态自适应训练。

**Key figures**

*Framework - a compares existing generative C-STVSR pipelines with ours. In OSDEnhancer [39], for example, the input is upsampled and interpolated to the target resolution and frame rate before generative re*

![CanoST: Learning Canonical Generative States for Continuous Space-Time Video Super-Resolution - framework](res/2612.21557_framework.png)

*Result - Effect of upsampling order on fidelity and cost. Using the same ×4 generative VSR model [49] on GoPro [28], upsample-then-restore yields higher fidelity but longer runtime than restore-then-*

![CanoST: Learning Canonical Generative States for Continuous Space-Time Video Super-Resolution - result](res/2612.21557_result.png)

**Why this ranks #6**: 连续时空视频超分对每个目标分辨率与帧率重复生成既昂贵又会漂移；CanoST 对每个输入视频只跑一次视频扩散模型，产出与输出请求无关的规范生成状态（固定倍率复原帧加多尺度 VAE 解码特征），再由连续渲染器在任意分辨率与时间戳出图。五个基准上 GoPro 各设置 LPIPS 较各自最优对比降 11.9%–24.9%，速度提升 1.8–4.5×。

---

## AIGC 编辑（指令编辑 / 修补 / 个性化） · `aigc_editing` (2 papers)

2 篇都是「基准 + 方法」的组合。EdiTok 把 3D 场景编辑搬到紧凑 token 空间，用 Diffusion Transformer 变换源场景 token，并发布来自 3,500 余张真实全景的 AlterScenes-10k；编辑区 PSNR 20.63、LPIPS 0.284，优于 EditSplat 的 17.65 与 0.335。MTVEdit-Bench 建了 350 条五轮/十轮链、2,375 条标注编辑，配套的 MTVEdit 用 on-policy 掩码蒸馏与频域监督，终轮画质与音频制作质量均分最高，代价是平均编辑成功率。

### 7. EdiTok: Learning to Edit 3D Scenes in Token Space

**arXiv**: [2612.17889](https://arxiv.org/abs/2612.17889) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-3D, 3d-scene-editing, token-space, diffusion-transformer, multi-turn, University of Tübingen | **Categories**: cs.CV | **Pages**: 11

**Authors**: Maria Parelli; Mohammad Asim; Michael Niemeyer; Michael Oechsle; Federico Tombari; Andreas Geiger; Jan Eric Lenssen

**Affiliation**: University of Tübingen, Tübingen AI Center; Google Zurich; Max Planck Institute for Informatics, Saarland Informatics Campus

**Abstract**

> Despite significant progress in 3D scene synthesis, flexibly updating 3D representations from new or edited observations remains an open challenge. We introduce EdiTok: a novel approach that moves beyond per-instance optimization or 2D frame-level editing by learning to update a compact, token-based scene representation. We train a Diffusion Transformer to learn a generative transformation of the source scene tokens conditioned on a single edited view. We achieve this through a scalable pipeline for constructing 3D source-edit scene pairs from real-world panoramas, resulting in a dataset with 10K paired editing samples. We show that this enables our model to learn diverse scene updates and generalize beyond edit types seen in training. Our method outperforms previous 3D editing approaches in edit fidelity and consistency, while its compact formulation naturally enables efficient updates across many applications, including multi-turn editing, modeling evolving real-world environments, and turning 3D layouts into realistic scenes.

**Key findings**

- **Finding**: 在 AlterScenes-10k 测试集上，EdiTok 的编辑区域 PSNR 为 20.63、LPIPS 为 0.284、多视角一致性 MEt3R 为 0.119，优于基线 EditSplat 的 17.65、0.481 与 Omni-3DEdit 的 MEt3R 0.190。
- **Inference**: 把三维编辑写成对紧凑场景 token 的生成式更新，而非渲染后 2D 修图或逐实例优化，能同时提升编辑保真度与跨视角一致性，并自然支持多轮编辑。
- **Recommendation**: 若已有 token 化 3D 场景生成模型，可复用其解码器与数据管线，用从全景构造的源-编辑场景对微调出编辑版 DiT。

**Key figures**

*Framework - 3D scene editing through latent token updates. EdiTok represents a 3D scene as a compact latent state, encoded from posed views. Given a single edited view of the scene, it updates this stat*

![EdiTok: Learning to Edit 3D Scenes in Token Space - framework](res/2612.17889_framework.png)

*Result - Pipeline overview. Given source scene tokens Zsrc and a single updated view, our Scene Editing DiT generates edited scene tokens Zedit. Source information is incorporated through additive in*

![EdiTok: Learning to Edit 3D Scenes in Token Space - result](res/2612.17889_result.png)

**Why this ranks #7**: 把 3D 场景编辑从逐实例优化或 2D 帧级编辑转为在紧凑 token 化场景表示上学习生成式更新：给定单张编辑视图，用 Diffusion Transformer 变换源场景 token。作者构建 AlterScenes-10k（超 10K 对编辑样本、来自 3.5K 余张真实全景）；AlterScenes-10k 上编辑区域 PSNR 20.63、LPIPS 0.284、MEt3R 0.119，均优于 EditSplat 的 17.65/0.335。

---

### 8. MTVEdit-Bench: Benchmarking Editability and Audio-Visual Quality in Multi-Turn Video Editing

**arXiv**: [2612.20174](https://arxiv.org/abs/2612.20174) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-3D, multi-turn-editing, benchmark, on-policy-distillation, audiovisual-quality, Lovart Research | **Categories**: cs.CV | **Pages**: 20

**Authors**: Lovart Research; :; Haofan Wang; Song Wu; Tianyu Lao; Yichen Gong

**Affiliation**: Lovart Research

**Abstract**

> In multi-turn video editing, each edited clip becomes the input to the next edit. Even when individual edits succeed, brightness loss, visual artifacts, and audio distortion can accumulate until the clip is unsuitable for delivery. We use separate controls to probe how repeated variational autoencoder (VAE) reconstruction, unintended changes introduced by diffusion transformers, and lossy media transcoding contribute to this degradation. Even with direct latent handover, video and audio still drift when the model is instructed to leave the clip unchanged. Single-turn evaluations fail to capture this cumulative drift. We therefore introduce MTVEdit-Bench, which tracks editing success and audio-visual quality across 350 five- and ten-turn chains comprising 2,375 annotated edits, with still-image references on selected turns. To mitigate model-induced drift, we further propose MTVEdit, which trains video editing models on their own multi-turn rollouts. On-Policy Masked Distillation guides changes within the estimated edit region, while frequency-split supervision and an audio loss encourage preservation of the surrounding scene and soundtrack. We evaluate MTVEdit against MiniMax-H3 and H3-Pika on 20 five-second local visual editing chains from MTVEdit-Bench and all 200 chains from its companion set, MTVEdit-Bench-H3. Across both test sets and chain lengths, MTVEdit achieves the highest mean final scores for technical video quality, frame quality, and audio production quality. Compared with H3-Pika, it better preserves all three from the first edit to the last, with a trade-off in average editing success. The quality advantage persists even on chains where both models pass every turn.

**Key findings**

- **Finding**: MTVEdit-Bench 由 350 条五轮与十轮链、2,375 条标注编辑组成；即便采用直接潜空间交接，模型被要求保持不变时视频与音频仍会漂移。
- **Inference**: 单轮评测看不到的累积漂移来自 VAE 反复重建、DiT 意外改动与有损转码三者叠加，必须把编辑成功率与音画质量在多轮链上分开度量。
- **Recommendation**: 做多轮视频编辑时可用该基准自评，并在自训练中加入编辑区域掩码监督、频域分裂监督与音频损失，同时明确接受编辑成功率与保真度的权衡。

**Key figures**

*Framework - Schematic examples of five-turn forward and loop editing chains. Solid arrows pass the source clip into the first turn and each edited output into the next. Colors distinguish local visual, g*

![MTVEdit-Bench: Benchmarking Editability and Audio-Visual Quality in Multi-Turn Video Editing - framework](res/2612.20174_framework.png)

*Result - Distribution of edit chains and edit turns in MTVEdit-Bench. (a) Five- and ten-turn chain counts by chain type, out of 350 chains. (b) Turn counts and shares by edit scope. (c) Frequencies of*

![MTVEdit-Bench: Benchmarking Editability and Audio-Visual Quality in Multi-Turn Video Editing - result](res/2612.20174_result.png)

**Why this ranks #8**: 针对多轮视频编辑中亮度损失、伪影与音频失真逐轮累积，提出含 350 条五轮/十轮链、2,375 条标注编辑的 MTVEdit-Bench，并用 On-Policy Masked Distillation、频域分裂监督与音频损失训练 MTVEdit 在自身多轮 rollout 上编辑。在 20 条五秒局部编辑链与 MTVEdit-Bench-H3 全部 200 条链上终轮技术画质、帧质量与音频制作质量均分最高，代价是平均编辑成功率。

---

## 3D 重建（NeRF / 3DGS / 深度 / 占据） · `recon_3d` (13 papers)

13 篇里前向重建、流式 3DGS 与几何细节修复最密。OmniHMR 不回归体模参数、直接预测网格顶点，幼儿 MPJPE 80.1 mm（基线 101–206 mm）；Same Pose, Different Pieces 让零重合部分点云对齐，中位旋转误差 123.5° 降到 8.2°；π² 改成逐点相机中心回归，KITTI/nuScenes 配准成功率比 ICL 高 2.47 与 6.72 个百分点、约 25 FPS。流式与增密：ReMemSplat 用 token 记忆做流式 3DGS，128 视图 PSNR 26.66（tttLRM 23.45）；Gaussian Navigator 修正增密时中心重合的冗余，RGB MSE 较 3DGS 降 13.63%。规模侧 GenMap 用 14B 视频扩散先验，pointmap 误差比 MapAnything 降超 30%。

### 9. OmniHMR: Non-parametric Human Mesh Recovery across Ages and Anatomies

**arXiv**: [2612.13981](https://arxiv.org/abs/2612.13981) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, human-mesh-recovery, non-parametric, single-image, limb-loss, University of Pennsylvania | **Categories**: cs.CV | **Pages**: 12

**Authors**: Agelos Kratimenos; Georgios Chatzichristodoulou; Yufu Wang; Petros Maragos; Kostas Daniilidis

**Affiliation**: University of Pennsylvania; Robotics Institute, Athena RC; HERON – Hellenic Robotics Center of Excellence, Athena RC; National Technical University of Athens

**Abstract**

> Human mesh recovery has matured, but the range of bodies it can represent has not grown with it: infants and toddlers come out at adult size, and people with limb loss are given limbs they do not have. These failures reflect the limitations of regressing a body model's parameters, which restricts predictions to a predefined family of body shapes typically learned from regular adult scans. We introduce OmniHMR, a single-image human mesh recovery network that predicts mesh vertices directly rather than body model parameters. A shared vertex representation allows annotations from infant, child and adult body models to supervise the same network without restricting its predictions to a single model's shape space. Missing limbs are represented by simply omitting the corresponding vertices. The network first localises vertices and identifies missing limbs in the image, and then combines these predictions with image features to estimate metric 3D geometry. We also construct additional training data to improve coverage of infants, young children and people with limb loss, who are underrepresented in existing datasets. On MINI-RGBD, OmniHMR recovers infants at the correct scale, while the baselines make them 1.8 to 2.7 times too large. For toddlers in CMU Panoptic, it achieves an MPJPE of 80.1 mm, compared with 101-206 mm for the baselines. The method also detects 98% of missing arms and 100% of missing legs on the LimbLoss benchmark. On adults, OmniHMR achieves lower MPJPE than SAM 3D Body on 3DPW and RICH. Recovering everyone begins with a representation that accommodates differences in age and anatomy.

**Key findings**

- **Finding**: 在 CMU Panoptic 的幼儿样本上，OmniHMR 取得 80.1 mm 的 MPJPE，对比基线为 101–206 mm；在 LimbLoss 基准上缺臂检出率 98%、缺腿检出率 100%。
- **Inference**: 把输出从体模参数换成顶点坐标，是跳出单一成年人体型先验限制的关键，使同一模型可同时覆盖婴儿、幼儿与截肢者。
- **Recommendation**: 需要覆盖儿童或残障人体型的姿态与动作应用，应改用非参数顶点回归并补充对应人群训练数据，而非在体模参数空间继续调优。

**Key figures**

*Framework - One model for infants, children, adults and people with limb loss. Top: OmniHMR’s mesh on the photograph. Bottom: the same meshes in 3D, at one metric scale, so one ruler holds for every pan*

![OmniHMR: Non-parametric Human Mesh Recovery across Ages and Anatomies - framework](res/2612.13981_framework.png)

*Result - Overview of OmniHMR. Top: Stage 1 predicts a heatmap per vertex; Stage 2 lifts the 2D vertices, with confidences and features, to a metric mesh that t places in the camera. Bottom left: SMIL*

![OmniHMR: Non-parametric Human Mesh Recovery across Ages and Anatomies - result](res/2612.13981_result.png)

**Why this ranks #9**: 摒弃回归体模参数的做法，直接预测网格顶点，并用共享顶点表示让婴儿、儿童与成人不同体模标注共同监督同一网络；缺失肢体以省略对应顶点表示。MINI-RGBD 上婴儿尺度正确（基线偏大 1.8–2.7 倍），CMU Panoptic 幼儿 MPJPE 80.1 mm（基线 101–206 mm），LimbLoss 上缺臂检出 98%、缺腿 100%。

---

### 10. Same Pose, Different Pieces: Aligning and Canonicalizing Partial Point Clouds Across Object Categories via Semantically Guided SO(3)-Equivariant Pooling

**arXiv**: [2612.14494](https://arxiv.org/abs/2612.14494) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, point-cloud-registration, partial-to-partial, so3-equivariant, cross-category, Amazon Prime Video | **Categories**: cs.CV | **Pages**: 27

**Authors**: Roy Amoyal; Ianir Ideses; Sagie Benaim; Tal Darom

**Affiliation**: Amazon Prime Video; Ben-Gurion University of the Negev; The Hebrew University of Jerusalem

**Abstract**

> Most 3D registration methods assume observations of the same underlying geometry. Aligning different instances, both within and across object categories, is particularly challenging: geometry varies, and partial observations may share little or no visible structure. We tackle cross-instance and cross-category point-cloud alignment over the full SO(3) rotation space, using only geometry coordinates and without requiring overlapping regions or explicit point correspondences. Our key insight is that successful alignment requires understanding both what structures are observed and how they are oriented. We learn to infer semantic features directly from geometry, even for partial observations containing spatially disconnected regions, and combine them with SO(3)-equivariant geometric features through novel semantically guided pooling. The resulting representations enable correspondence-free, feed-forward pairwise alignment via closed-form Procrustes. For single-object canonicalization, we introduce a learnable canonical feature reference, jointly optimized with the equivariant representation, enabling independent alignment to a shared canonical frame through the same mechanism. On ShapeNetCore, our pairwise approach reduces partial-to-partial macro median rotation error from 123.5$^\circ$ to 8.2$^\circ$ and improves Acc@15$^\circ$ from 0.7% to 70.4%. Our canonicalization approach achieves 3.4$^\circ$ median error and 82.9% Acc@15$^\circ$. A single pairwise model trained on mixed-category pairs enables direct alignment across 55 cross-category combinations, achieving 2.4$^\circ$ median error and 90.3% Acc@15$^\circ$ on complete objects, and 9.9$^\circ$ and 66.8% on partial observations, without independent canonicalization. We further demonstrate robustness to near-opposite viewpoints and zero-shot transfer to real scans. Project page: https://royamoyal.github.io/SamePoseDifferentPieces

**Key findings**

- **Finding**: 在 ShapeNetCore 部分到部分对齐设置下，该方法把 macro 中位旋转误差从 123.5° 降到 8.2°，Acc@15° 从 0.7% 提至 70.4%；单一跨类别模型在 55 个类别组合上取得 2.4° 中位误差与 90.3% Acc@15°。
- **Inference**: 跨实例与跨类别点云对齐同时需要看到了哪些结构与朝向如何两类信号，仅靠几何等变特征不够，必须用由几何预测的语义来引导池化。
- **Recommendation**: 做物体规范化或零样本扫描配准时，可用该前馈框架替代基于对应点的 ICP 与特征匹配流程，并直接复用其 learnable canonical reference 做单物体规范化。

**Key figures**

*Framework - Cross-instance and cross-category alignment of full shapes and partial shapes under low- and zero-overlap settings. Aligned objects are colored by the DINO-based features predicted by our me*

![Same Pose, Different Pieces: Aligning and Canonicalizing Partial Point Clouds Across Object Categories via Semantically Guided SO(3)-Equivariant Pooling - framework](res/2612.14494_framework.png)

**Why this ranks #10**: 处理不同实例乃至不同类别、低重合甚至零重合的部分点云在完整 SO(3) 上的对齐：从纯几何推断语义特征，经语义引导池化与 SO(3) 等变几何特征融合，再用闭式 Procrustes 得到对应无关的前馈对齐。ShapeNetCore 上部分到部分中位旋转误差从 123.5° 降到 8.2°，Acc@15° 从 0.7% 提到 70.4%；单一跨类别模型在 55 个类别组合上达 2.4° 与 90.3%。

---

### 11. RigSplat: Joint Scene and Rig Refinement for Multi-Sensor Driving Simulation

**arXiv**: [2612.17894](https://arxiv.org/abs/2612.17894) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, dynamic-gaussian-splatting, driving-simulation, pose-refinement, multi-sensor, General Motors | **Categories**: cs.CV, cs.RO | **Pages**: 26

**Authors**: Tung Phan-Minh; Yunhao Ba; Hongyu Xu; Eric M. Wolff; Benjamin Snyder

**Affiliation**: General Motors

**Abstract**

> High-fidelity sensor simulation for autonomous driving relies on accurate vehicle poses to align asynchronous camera, lidar, and radar observations. Errors in the poses recorded in public driving datasets degrade reconstruction quality. We find that prior pose refinement methods recover only part of the lost quality. Motivated by this finding, we propose RigSplat, a dynamic Gaussian simulator that addresses pose errors at the rig level. RigSplat jointly refines the scene, the rig motion shared by all sensors, and the camera and lidar mountings. Across PandaSet, Argoverse 2, and nuScenes, RigSplat achieves state-of-the-art held-out camera reconstruction with competitive lidar fidelity. Our rig refinement also generalizes beyond RigSplat, improving held-out PSNR on all three datasets when integrated into SplatAD. For downstream perception, pretrained detectors that use lidar score 2.2-9.3 points higher in nuScenes detection score on RigSplat renders than on SplatAD renders, without fine-tuning. To unify camera, lidar, and radar simulation in a single reconstructed scene, we learn a radar model with the camera-lidar reconstruction and rig held fixed. The resulting radar detections achieve F1 comparable to NeuRadar on a challenging subset of nuScenes. To our knowledge, RigSplat is the first Gaussian splatting driving simulator to render camera, lidar, and radar, covering the main sensor modalities. We will release our nuScenes poses and evaluation protocol.

**Key findings**

- **Finding**: 在 nuScenes 上，使用预训练激光雷达检测器评测时，RigSplat 渲染的 lidar 获得的检测分数比 SplatAD 渲染高 2.2–9.3 点，且无需微调；其雷达分支在困难子集上的 F1 与 NeuRadar 相当。
- **Inference**: 位姿误差不能只靠逐帧后处理修正，只有把共享 rig 运动与各传感器外参一起联合细化，才能同时提升重建质量与下游感知可用性。
- **Recommendation**: 基于公开驾驶数据集做 3DGS 场景重建时，应先把 rig 级位姿细化作为前置步骤，并用下游检测器分数而非仅渲染 PSNR 验证重建可用性。

**Key figures**

*Framework - RigSplat jointly refines a dynamic scene, camera/lidar mountings and a shared rig correction for asynchronous sensors.*

![RigSplat: Joint Scene and Rig Refinement for Multi-Sensor Driving Simulation - framework](res/2612.17894_framework.png)

*Result - RigSplat: rig-aware multi-sensor driving simulation. (a)–(c) Camera, lidar and radar rendered by RigSplat from a public driv- ing scene at the time of a held-out camera frame: (b) the lidar*

![RigSplat: Joint Scene and Rig Refinement for Multi-Sensor Driving Simulation - result](res/2612.17894_result.png)

**Why this ranks #11**: 针对公开驾驶数据集位姿误差导致重建质量下降，RigSplat 在 rig 层面联合细化动态场景、所有传感器共享的 rig 轨迹与相机/激光雷达安装外参，实现相机、激光雷达与雷达统一仿真。PandaSet、Argoverse 2、nuScenes 上取得最优留出相机重建，rig 细化模块接入 SplatAD 也能提升三个数据集留出 PSNR；nuScenes 上预训练检测器用其渲染的 lidar 时检测分数比 SplatAD 渲染高 2.2–9.3 点。

---

### 12. RISC-3D: Reconstructing Interactive 3D Scenes from Real-World Captures

**arXiv**: [2612.18343](https://arxiv.org/abs/2612.18343) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, 3dgs-to-simulation, interactive-scene, object-parsing, robot-policy-transfer, Shanghai Jiao Tong University | **Categories**: cs.RO | **Pages**: 12

**Authors**: Fengyi Chen; Zhitao Wang; Ziheng Ji; Feng Qiu; Wenguo Hou; Xiaoran Wang; Ming Yang; Tong Qin

**Affiliation**: Shanghai Jiao Tong University; Xiaomi Robotics; Beijing Key Laboratory of Intelligent Driving Foundation Models and Simulation

**Abstract**

> 3D Gaussian Splatting (3DGS) enables photorealistic reconstruction of real-world spaces, making it a promising environment for training robot policies in their deployment settings. However, a 3DGS scene is a single static field with no separable objects, collision geometry, or articulated joints; it can be rendered, but not simulated. We present RISC-3D, a framework that converts a metric-scale, multi-room 3DGS reconstruction into an interactive simulation scene. Its core principle is that an object's physical role determines how it is reconstructed and placed back into the scene. An agentic parser segments object instances and assigns each a rigid, articulated, or built-in role. Rigid objects are generatively completed and anisotropically rescaled to their measured extents. Articulated objects are rebuilt part by part at their measured size, preserving joint anchors and motion ranges, while built-in cabinetry is reconstructed in place on its host wall. A support-aware contact stage then resolves interpenetration and floating between objects, and the final scenes are exported to MJCF and USD. On 7 captured multi-room scenes, RISC-3D recovers 83% of annotated objects with a mean translation error of 5.29 cm, while 98.1% of reconstructed objects rest stably under gravity in simulation. Similar performance holds on 10 public InteriorGS scenes, with 4.34 cm translation error and 98.3% stability. Manipulation policies fine-tuned in three RISC-3D scenes transfer zero-shot to a real robot with 60% average success.

**Key findings**

- **Finding**: 在 7 个自采集多房间 3DGS 场景上，RISC-3D 恢复 83% 的标注物体、平均平移误差 5.29 cm，且 98.1% 的重建物体在仿真重力下稳定；在 10 个公开 InteriorGS 场景上为 4.34 cm 与 98.3%。
- **Inference**: 3DGS 场景要变成可仿真环境，关键不在扩大重建规模，而在按物体物理角色分流重建方式，并用支撑感知接触装配消除穿模与悬浮。
- **Recommendation**: 想用真实室内扫描直接训练机器人策略的团队，可复现其解析、按角色重建、接触装配、MJCF/USD 导出流水线，并先以重力稳定性评估仿真可用性。

**Key figures**

*Framework - RISC-3D parses a metric multi-room 3DGS capture, routes instances by role (rigid, articulated, built-in), and performs support-aware assembly for MJCF/USD export. In the legend, Rigid groups*

![RISC-3D: Reconstructing Interactive 3D Scenes from Real-World Captures - framework](res/2612.18343_framework.png)

*Result - Qualitative comparison from shared camera viewpoints on two evaluation scenes. RISC-3D retains the principal instances and their relative placement, while baselines omit, replace, or displac*

![RISC-3D: Reconstructing Interactive 3D Scenes from Real-World Captures - result](res/2612.18343_result.png)

**Why this ranks #12**: 把度量尺度多房间 3DGS 重建转成可交互仿真场景：agentic parser 将实例分为刚体、铰接与嵌入式角色分别重建，支撑感知接触装配后导出 MJCF 与 USD。7 个实拍多房间场景上召回 83% 标注物体、平均平移误差 5.29 cm、98.1% 物体在重力下稳定；10 个 InteriorGS 场景为 4.34 cm 与 98.3%；三个场景微调的操作策略零样本迁移真机平均成功率 60%。

---

### 13. GenMap: Scaling Feed-Forward 3D Reconstruction with Video Generative Priors

**arXiv**: [2612.22925](https://arxiv.org/abs/2612.22925) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, feed-forward-reconstruction, video-diffusion-prior, scaling, pointmap, Carnegie Mellon University | **Categories**: cs.CV | **Pages**: 18

**Authors**: Qi Wu; Tarasha Khurana; Deva Ramanan; Khiem Vuong

**Affiliation**: Carnegie Mellon University

**Abstract**

> Most multi-view feed-forward 3D reconstruction models build on image encoders pretrained through self-distillation (e.g., DINO). We show that video diffusion models offer a stronger foundation for scaling 3D reconstruction, delivering greater gains in geometric accuracy as pretrained model capacity increases. Video generation provides scalable self-supervision for learning relationships across observations, but transferring these priors to multi-view geometric prediction requires an effective architecture. We introduce GenMap, a feed-forward model that combines pretrained video diffusion transformers with direct geometric decoding to jointly predict scene geometry, camera poses, intrinsics, and metric scale from sparse, unposed images in a single forward pass. Using the same training data, geometric supervision, and training schedule, video diffusion backbones ranging from 1.3B to 14B parameters exhibit substantially steeper accuracy improvements than DINO-initialized MapAnything models spanning 0.3B to 6.7B. After further training on the same datasets as MapAnything (Apache), our 14B model achieves the best pointmap accuracy in MapAnything's published benchmark, surpassing VGGT-$Ω$, Depth Anything 3, and MapAnything in both two- and four-view reconstruction. It reduces average pointmap error by over 30% relative to MapAnything (Apache) while seeing substantially fewer training images. These results establish video generative pretraining as a practical foundation for scaling feed-forward 3D reconstruction. Project page: https://gen-map.github.io/

**Key findings**

- **Finding**: 在与 MapAnything (Apache) 相同数据集上继续训练后，14B 的 GenMap 在 MapAnything 公开基准上同时超过 VGGT-Ω、Depth Anything 3 与 MapAnything，平均 pointmap 误差相对 MapAnything (Apache) 降低超过 30%。
- **Inference**: 视频扩散预训练比图像自蒸馏编码器更适合承载随容量扩张持续获益的 3D 重建先验，前馈重建的性能上界可随底模规模一起抬高。
- **Recommendation**: 若要提升前馈多视图重建精度且能承受大模型推理成本，可优先尝试冻结视频 VAE 加视频扩散 Transformer 骨干配直接几何解码头。

**Key figures**

*Framework - Feed-forward 3D reconstruction with a video diffusion backbone. (a) From sparse, unposed images, our model predicts depth, cameras and metric scale in one forward pass. (b, c) Under the same*

![GenMap: Scaling Feed-Forward 3D Reconstruction with Video Generative Priors - framework](res/2612.22925_framework.png)

*Result - Overview of GENMAP. We repurpose a pretrained video diffusion transformer as a feed-forward reconstruction model. Sparse, unposed images are encoded independently by a frozen video VAE and p*

![GenMap: Scaling Feed-Forward 3D Reconstruction with Video Generative Priors - result](res/2612.22925_result.png)

**Why this ranks #13**: 比较视频扩散与 DINO 类自蒸馏编码器作为多视图前馈重建骨干的可扩展性：相同数据、监督与训练日程下，1.3B–14B 的视频扩散骨干精度随容量增长更陡，而 0.3B–6.7B 的 DINO 初始化 MapAnything 趋缓；14B 模型在 MapAnything 公开基准的两视图与四视图重建上均达最优，平均 pointmap 误差比 MapAnything (Apache) 降超 30%。

---

### 14. $π^2$: A Simple Framework for 2D-to-3D Registration

**arXiv**: [2612.14862](https://arxiv.org/abs/2612.14862) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, image-to-point-cloud, pose-regression, lidar, real-time, State Key Laboratory of Human-Machine | **Categories**: cs.CV | **Pages**: 12

**Authors**: Hao Deng; Xiangtai Yang; Guangmingzi Yang; Xijing Wang; Yuanxiao Ma; Sisi Li; Zhiqiang Tian; Shaoyi Du

**Affiliation**: State Key Laboratory of Human-Machine Hybrid Augmented Intelligence, Institute of Artificial Intelligence and Robotics, Xi'an Jiaotong University; China Mobile Communications Group Co., Ltd.

**Abstract**

> In this paper, we present \mymodel, a simple, efficient, and accurate image-to-point-cloud (I2P) registration framework. Instead of relying on intermediate targets such as 2D--3D correspondences, matching confidence, visibility masks, overlap regions, or pose-related proxies, we reformulate I2P registration as point-wise camera-centered coordinate regression. Given a target image and an unaligned LiDAR point cloud, \mymodel directly predicts where each sampled 3D point should lie in the target camera frame. The predicted camera-centered point set is then aligned with the original point set through closed-form SVD-based rigid alignment, yielding the final relative pose without iterative pose optimization or a learned pose-regression head. To improve robustness under large viewpoint changes and sparse outdoor observations, we further introduce a lightweight camera-ray-based regularization objective that provides visibility-aware supervision during training, without requiring an additional visibility or overlap detection network. Experiments on KITTI and nuScenes show that \mymodel outperforms the previous SoTA method ICL by 2.47 and 6.72 percentage points in registration success rate, respectively, while running in real time at about 25 FPS, corresponding to an up to 6$\times$ speedup over ICL. Project page: https://github.com/DengH293/P2I

**Key findings**

- **Finding**: 在 KITTI 与 nuScenes 上，π² 的配准成功率分别比此前 SOTA 方法 ICL 高出 2.47 与 6.72 个百分点，同时以约 25 FPS 实时运行，相对 ICL 最高 6 倍加速。
- **Inference**: 放弃 2D-3D 对应等显式中间表示、改为逐点坐标回归加闭式刚性对齐，既提升大视角变化与稀疏观测下的鲁棒性，又省去迭代位姿优化与学习式位姿头。
- **Recommendation**: 自动驾驶多传感器标定可优先复现相机系坐标回归加 SVD 对齐的方案，并用其相机射线正则替代额外的可见性或重叠检测网络。

**Key figures**

*Framework - From correspondence-driven I2P registration to camera-centered geometric re- gression. (a) Representative I2P pipelines learn intermediate cross-modal cues, such as 2D–3D correspondences, an*

![$π^2$: A Simple Framework for 2D-to-3D Registration - framework](res/2612.14862_framework.png)

*Result - Overview of the proposed π2 framework. The image and point-cloud branches produce geometry- aware tokens, which are fused by an alternating-attention Transformer. The fused point tokens regr*

![$π^2$: A Simple Framework for 2D-to-3D Registration - result](res/2612.14862_result.png)

**Why this ranks #14**: 把图像到点云配准从依赖 2D-3D 对应、匹配置信度、可见性掩码等中间量，改写为逐点相机中心坐标回归：直接预测采样 LiDAR 点在目标相机系下的位置，再用闭式 SVD 求相对位姿，并加轻量相机射线正则。KITTI 与 nuScenes 上配准成功率比前 SOTA 的 ICL 分别高 2.47 与 6.72 个百分点，约 25 FPS 实时运行，最高 6× 加速。

---

### 15. Beyond Observed Surfaces: Grounding Complete Object Geometry in 4D Scene Reconstruction

**arXiv**: [2612.22443](https://arxiv.org/abs/2612.22443) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, 4d-reconstruction, object-completion, object-grounding, rgb-video, Nanyang Technological University | **Categories**: cs.CV | **Pages**: 14

**Authors**: Lei Yang; Yingchen Tian; Li Wang; Ziying Song; Shaoqing Xu; Haibao Yu; Jiahuan Zhang; Kaicheng Yu; Chen Lv

**Affiliation**: Nanyang Technological University; Huazhong University of Science and Technology; Beijing Institute of Technology; Xiaomi Corporation; The University of Hong Kong

**Abstract**

> Embodied systems require dynamic scene representations in which objects retain complete geometry, scene-relative size, and temporal state, rather than only the surfaces visible in each frame. Existing 4D reconstruction recovers increasingly coherent geometry and motion, but its completeness remains bounded by input-supported surfaces. We present COG4D, an object-complete 4D reconstruction framework that represents a scene as an observation-supported environment and persistent object entities, each with one prior-completed canonical geometry, one scene-relative scale, and time-varying poses. Given only RGB video and object queries, Object-Aware Scene Decomposition recovers the environment and track-indexed partial observations, Track-Level Object Completion instantiates one canonical geometry per track, and Correspondence-Guided Object Grounding anchors these objects in the scene using frozen, off-the-shelf models. A completed object is scale-ambiguous and canonical, whereas its observations are already registered to the scene; our framework bridges them by lifting render-indexed matches into object-to-scene 3D correspondences, and Track-Level Joint Grounding jointly estimates one shared scale and a temporally regularized pose sequence. Across tabletop, robot manipulation, and outdoor driving (Multi-Object, RH20T, and V2X-Real), our method achieves the highest F-score under both object-aligned and scene-grounded evaluation, improving scene-grounded F-score by up to 22% relative over the strongest baselines. Controlled analysis further shows that object completion more than doubles object-aligned recall (0.3707 to 0.8946) and raises F-score to 0.9174, while Track-Level Joint Grounding raises scene-grounded F-score from 0.6770 to 0.8939.

**Key findings**

- **Finding**: 对照分析显示，物体补全使 object-aligned 召回从 0.3707 提升到 0.8946、F-score 达 0.9174；Track-Level Joint Grounding 把场景锚定 F-score 从 0.6770 提到 0.8939。
- **Inference**: 先补全规范物体、再借观测与场景建立联系，可同时缓解 4D 重建中不可见表面缺失与补全结果尺度不确定两个问题。
- **Recommendation**: 在桌面操作、机器人操作或自动驾驶等需要完整物体几何的 4D 场景任务中，可复用其环境加持久物体实体表示，并保留冻结的现成补全与匹配模型。

**Key figures**

*Framework - Conceptual illustration of object-complete 4D scene reconstruction. Given an RGB video, COG4D represents each tracked object with one complete canonical geometry and one scene-relative scale*

![Beyond Observed Surfaces: Grounding Complete Object Geometry in 4D Scene Reconstruction - framework](res/2612.22443_framework.png)

*Result - COG4D framework. Object-Aware Scene Decomposition reconstructs the observation-supported environment B and lifts tracked masks into partial object observations Qi,t. Track-Level Object Compl*

![Beyond Observed Surfaces: Grounding Complete Object Geometry in 4D Scene Reconstruction - result](res/2612.22443_result.png)

**Why this ranks #15**: 现有 4D 重建的几何完整性受限于输入可见表面；COG4D 只用 RGB 视频与物体查询，将场景表示为观测支撑的环境加持久物体实体（每条轨迹一个先验补全的规范几何、场景相对尺度与随时间变化的位姿），并用 Track-Level Joint Grounding 联合估计共享尺度与时序正则位姿。Multi-Object、RH20T、V2X-Real 上两种评估 F-score 均最高，场景锚定 F-score 相对最强基线最高提升 22%。

---

### 16. Grog3D: 3D Grounded Generation of Complete Scenes from Sparse Views

**arXiv**: [2612.16782](https://arxiv.org/abs/2612.16782) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, sparse-view-reconstruction, 3d-generation, point-cloud-conditioning, voxel-generation, Reality Labs | **Categories**: cs.CV | **Pages**: 18

**Authors**: Chinmay Talegaonkar; Roman Shapovalov; Andrea Vedaldi; Tom Monnier

**Affiliation**: Reality Labs, Meta; UC San Diego

**Abstract**

> Reconstructing a complete 3D scene from images requires recovering what is visible and inferring what is not. Feed-forward reconstructors recover visible parts but leave holes, whereas image-to-3D generators can infer missing geometry but mostly target single objects in single images. We bridge the two with Grog3D, which grounds a 3D generator in the points predicted by a feed-forward reconstructor, turning one or more unposed images into a complete, textured scene mesh. We build on voxel-based generation, introducing a point-to-voxel encoder that aggregates fine geometric details from the points in a voxel, at a cost linear in the number of voxels. We correct the generator's object-centric bias through reconstructor-aligned data preparation while training, eliminating the need for inference-time heuristics, and also improving generalizability. Trained only on synthetic data, Grog3D generalizes to real indoor and outdoor captures, achieving the best F1 on SCRREAM, ScanNet++, and Tanks & Temples in sparse multi-view reconstruction. Project page: https://chinmay0301.github.io/grog3d

**Key findings**

- **Finding**: 在 16 视图稀疏重建设置下，Grog3D 在 SCRREAM、ScanNet++ 与 Tanks & Temples 上分别取得 0.896、0.880 与 0.862 的 Chamfer F1，且 F1 与召回均高于作为输入条件的 VGGT-Ω 点云。
- **Inference**: 前馈重建器给点云、体素生成器补全缺失的组合能在保持几何保真度同时填补不可见区域，在训练数据准备阶段对齐重建器即可去掉对物体中心的偏置。
- **Recommendation**: 稀疏视图做场景级网格重建时，可用该点-体素条件路线替代单物体生成模型的拼接，并注意单视图时 SCRREAM F1 仅 0.697 的局限。

**Key figures**

*Framework - From sparse views to complete 3D scene meshes. Top: Given sparse-view images (here from LLFF [23]) as input, Grog3D first runs a feed-forward 3D reconstructor to compute a point cloud, which*

![Grog3D: 3D Grounded Generation of Complete Scenes from Sparse Views - framework](res/2612.16782_framework.png)

*Result - Overview. Given sparse input images, we run VGGT-Ωto predict a point cloud and per-view cameras (top). A point-to- voxel encoder (right) transforms this point cloud into a voxel feature grid*

![Grog3D: 3D Grounded Generation of Complete Scenes from Sparse Views - result](res/2612.16782_result.png)

**Why this ranks #16**: 把 3D 生成器锚定在前馈重建器预测的点云上，从一张或多张无位姿图像生成完整带纹理场景网格：提出点-体素编码器以对体素数线性的代价聚合体素内细几何，并用与重建器对齐的数据准备纠正生成器的物体中心偏差。仅合成数据训练即可泛化到真实室内外拍摄，SCRREAM、ScanNet++、T&T 稀疏多视图重建 F1 最优（16 视图分别 0.896、0.880、0.862）。

---

### 17. Feed-Forward Long Sequence Streaming 3D Gaussian Splatting with Token Memory Retrieval

**arXiv**: [2612.17335](https://arxiv.org/abs/2612.17335) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, streaming-reconstruction, feed-forward-3dgs, memory-retrieval, long-sequence, KAIST AI | **Categories**: cs.CV | **Pages**: 27

**Authors**: Honggyu An; Mungyeom Kim; Minkyeong Jeon; Jisang Han; Jaewoo Jung; Sunghwan Hong; Takuya Narihira; Kazumi Fukuda; Donghwan Shin; Yuki Mitsufuji; Seungryong Kim

**Affiliation**: KAIST AI; ETH AI Center, ETH Zürich; Sony Group Corporation

**Abstract**

> Streaming feed-forward 3D Gaussian Splatting (3DGS) processes a stream of input images, enabling scalable reconstruction of long sequences and scene updates as new observations arrive. However, existing methods predict pixel-aligned Gaussians and therefore generate redundant Gaussians in overlapping regions, which make the representation heavy and expensive, accumulate misalignment across chunks, and interfere with one another, corrupting the renderings of other chunks. In this paper, we present ReMemSplat (Retrieval from Token Memory for Gaussian Splatting), which extends query-based feed-forward 3DGS with two memories from which each chunk retrieves information of previous chunks, by rendering and by token selection. Since reconstructed regions need not be generated again, ReMemSplat retrieves previous Gaussians from a 3D Gaussian spatial memory by rendering them into the current views, and initializes queries only in newly observed or poorly reconstructed regions. To better recover these regions, the decoder retrieves relevant tokens from a token memory retrieval. A streaming token refiner further retrieves the existing tokens affected by the current chunk and refines them with the new ones, preventing each chunk from degrading the renderings of the others. Across five datasets, ReMemSplat outperforms offline and streaming baselines, scales to sequence lengths at which offline methods run out of memory, and supports continual scene updates.

**Key findings**

- **Finding**: 在 TartanAir 的 128 视图设置下，ReMemSplat 取得 26.66 PSNR 与 0.80M 个高斯，对比流式基线 ReCoSplat 的 20.25 PSNR 与 6.42M 高斯；约 2,803 视图时仍有 24.37 PSNR（2.87M 高斯），而所有离线方法在 H100 上 OOM。
- **Inference**: 流式重建的关键不是再预测一遍全部像素对齐高斯，而是让新块只生成缺失区域并检索精修受影响的旧 token，否则冗余与错位会随序列长度累积。
- **Recommendation**: 长序列或持续更新的 3DGS 应用可优先采用高斯空间记忆渲染加 token 记忆检索加流式 refiner 的结构，并用高斯数量与可处理序列长度共同评估扩展性。

**Key figures**

*Framework - Teaser. (a) ReMemSplat takes a stream of images as input and incrementally reconstructs the scene as 3D Gaussians. (b) The reconstructed 3D Gaussians can be rendered from novel viewpoints, c*

![Feed-Forward Long Sequence Streaming 3D Gaussian Splatting with Token Memory Retrieval - framework](res/2612.17335_framework.png)

*Result - Challenges of feed-forward streaming 3DGS [9, 43]. Naively predicting Gaussians for each chunk independently causes two problems. (1) Redundant Gaussians accumulate in overlapping regions, i*

![Feed-Forward Long Sequence Streaming 3D Gaussian Splatting with Token Memory Retrieval - result](res/2612.17335_result.png)

**Why this ranks #17**: 针对前馈流式 3DGS 在重叠区域产生冗余高斯、跨块错位累积与块间互相干扰，ReMemSplat 用两个记忆解决：从 3D 高斯空间记忆渲染上一块结果并只在新观测或重建差区域初始化查询，解码器再从 token 记忆检索相关 token，流式 token refiner 更新受影响的旧 token。TartanAir 128 视图 PSNR 26.66（tttLRM 23.45）且仅 0.80M 高斯；约 2,803 视图时达 24.37，离线方法全部 OOM。

---

### 18. Enabling VGGT for Pose-Free Sparse-View 3D Gaussian Splatting

**arXiv**: [2612.17828](https://arxiv.org/abs/2612.17828) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, pose-free, sparse-view, 3d-gaussian-splatting, vggt, University of Victoria | **Categories**: cs.CV | **Pages**: 17

**Authors**: Mahmoud Chick Zaouali; Todd Charter; Homayoun Najjaran

**Affiliation**: University of Victoria

**Abstract**

> Pose-free novel view synthesis from sparse views requires both accurate camera estimation and a well-initialized scene representation, yet Structure-from-Motion (SfM) is fragile under limited correspondences. Besides, 3D Gaussian Splatting (3DGS) is highly sensitive to its initialization. Recent feed-forward models such as the Visual Geometry Grounded Transformer (VGGT) jointly predict cameras and dense geometry from unposed images in a single forward pass, making them attractive priors for sparse-view 3DGS initialization. However, directly using VGGT is not straightforward and yields noticeable degraded rendering quality in the sparse-view regime. We present a pipeline that unlocks VGGT for this setting through two complementary contributions. First, we identify a scale-invariance limitation in the 3DGS rasterizer whose fixed near-plane culling is incompatible with VGGT's non-metric predictions, and propose a scale-adaptive near-plane that restores scale-equivariance of near-plane culling. Second, we adopt the Geometry-Grounded Point Transformer (GGPT) with RoMa-v2 matches to address VGGT's residual multi-view inconsistencies, recalibrating it to prioritize rendering quality over point-cloud accuracy. We evaluate on Tanks & Temples (T&T), MVImgNet, and LLFF at 3, 6, and 12 input views, and compare rendering quality and pose accuracy against prior pose-free sparse-view baselines.

**Key findings**

- **Finding**: 在 Tanks & Temples 的 12 视图设置下，该流水线取得 28.87 PSNR 与 0.087 LPIPS，高于 InstantSplat 的 28.03 与 0.111，训练耗时 56 s 与之相当，全流程在单张 RTX 3090 上训练数十秒。
- **Inference**: VGGT 在稀疏视图上的退化有一部分源于实现层面：非度量规范坐标系下的几何被固定近平面裁掉，修正尺度等变后即可释放该先验的潜力。
- **Recommendation**: 用 VGGT 初始化稀疏视图 3DGS 时，先检查近平面与尺度适配问题，再把 GGPT 的 DLT 接受阈值放宽到适合稀疏视图的值并保留 raw-VGGT 回退。

**Key figures**

*Framework - Our pose-free pipeline turns VGGT into a practical sparse-view 3DGS initializer through two complementary contributions: a scale-aware near-plane that restores the 3DGS near-plane culling’s*

![Enabling VGGT for Pose-Free Sparse-View 3D Gaussian Splatting - framework](res/2612.17828_framework.png)

*Result - Overall pipeline. Given N unposed images, VGGT predicts per-view cameras {Ki,Ti}i and depth maps {Di}i, which are unprojected into point maps {Pi}i. GGPT re- fines this initialization using*

![Enabling VGGT for Pose-Free Sparse-View 3D Gaussian Splatting - result](res/2612.17828_result.png)

**Why this ranks #18**: 让 VGGT 真正可用作无位姿稀疏视图 3DGS 初始化：一是修正 3DGS 光栅器固定近平面剔除法与 VGGT 非度量尺度不兼容的问题，提出尺度自适应近平面恢复尺度等变；二是接入 GGPT 与 RoMa-v2 匹配并重校准 DLT 接受阈值、加 raw-VGGT 回退。在 T&T、MVImgNet、LLFF 的 3/6/12 视图设置下匹配或超越 InstantSplat，T&T 12 视图 PSNR 28.87 vs 28.03、LPIPS 0.087 vs 0.111，训练几十秒。

---

### 19. Better Starts, Better Splats: Rethinking Initialization during 3D Gaussian Densification

**arXiv**: [2612.21400](https://arxiv.org/abs/2612.21400) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, 3d-gaussian-splatting, densification, initialization, optimizer-calibration, Shenzhen University | **Categories**: cs.CV | **Pages**: 20

**Authors**: Yusong Qin; Lizheng Zu; Ruo Qi; Yue Cao; Linhui Dai; Yanshan Li

**Affiliation**: Shenzhen University; Harbin Engineering University

**Abstract**

> 3D Gaussian Splatting (3DGS) adds Gaussians to regions that are difficult to reconstruct, yet the added Gaussians may struggle to fit local details. When their centers coincide, the same pixels can dominate the initial position gradients of a new Gaussian and its reference. Even as their centers separate, pixels on the same structure can continue to drive both updates, leaving nearby details with little influence on the new Gaussian. We call this optimization redundancy. To address this issue, we coordinate spatial initialization with subsequent position updates. We propose a Gaussian Navigator that uses the distribution of neighboring centers to estimate a locally less occupied direction and places the reference and new Gaussians apart while preserving their centroid, so that nearby details can influence their position updates. We also propose an Update Calibrator that uses each new or recycled Gaussian's position-update count since its latest initialization for Adam's bias correction. This correction reduces early position updates so each Gaussian responds to image gradients with steps matched to its optimization history. The full method achieves the highest mean PSNR among the evaluated methods on Mip-NeRF 360, Tanks & Temples, and Deep Blending. Across 13 scenes, it reduces RGB MSE on pixels with high ground-truth luminance gradients by an average of 5.65% over 3DGS-MCMC and 13.63% over 3DGS. Code is available at https://github.com/qinqinzi779977/3DGS.

**Key findings**

- **Finding**: 在 13 个场景上，该方法把高真实亮度梯度像素的 RGB MSE 相对 3DGS-MCMC 平均降低 5.65%、相对 3DGS 降低 13.63%，并在 Mip-NeRF 360、Tanks & Temples、Deep Blending 上取得最高平均 PSNR。
- **Inference**: 3DGS 细节恢复的瓶颈不是增密数量不足，而是新高斯初始位置与参考高斯重合造成的梯度分配冗余，同时校准空间初始化与 Adam 更新历史可改善边缘细节。
- **Recommendation**: 现有 3DGS 流水线在纹理或边缘残留模糊时，可先接入这类位置解耦初始化与位置更新计数偏差校正，改动局部且不需要额外监督。

**Key figures**

*Framework - Which details guide the added Gaussian? Selected native pairs in Stump and Room are observed 1,000 training iterations after placement. Squares mark sampled pixels accounting for at least 80*

![Better Starts, Better Splats: Rethinking Initialization during 3D Gaussian Densification - framework](res/2612.21400_framework.png)

*Result - Overview of our method. (a) Initial spatial placement and subsequent position updates within image-supervised training. New Gaussians are supplied through creation or recycling, with existin*

![Better Starts, Better Splats: Rethinking Initialization during 3D Gaussian Densification - result](res/2612.21400_result.png)

**Why this ranks #19**: 指出 3DGS 增密时新高斯与参考高斯中心重合会造成优化冗余——同一批像素同时主导二者位置梯度，附近细节难以影响新高斯。提出 Gaussian Navigator 用邻近中心分布估计局部较空方向、在保持质心前提下分离参考与新高斯，并用 Update Calibrator 按位置更新计数修正 Adam 偏差项。Mip-NeRF 360、T&T、Deep Blending 上平均 PSNR 最高；13 场景高亮度梯度像素 RGB MSE 较 3DGS-MCMC 平均降 5.65%、较 3DGS 降 13.63%。

---

### 20. ARStereo: Rethinking Monocular Geometry Priors for Zero-Shot Non-Lambertian Stereo Matching

**arXiv**: [2612.21621](https://arxiv.org/abs/2612.21621) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, stereo-matching, zero-shot, non-lambertian, monocular-prior, University of Hong Kong | **Categories**: cs.CV | **Pages**: 20

**Authors**: Zhiyue Zhang; Muxin Liu; Xiaoyang Lyu; Xiaojuan Qi

**Affiliation**: The University of Hong Kong

**Abstract**

> Recent stereo foundation models, enabled by large-scale training data and pretrained visual representations, have demonstrated strong zero-shot generalization across diverse scenes. Nevertheless, they remain unreliable on non-Lambertian surfaces, such as reflective and transparent objects, where view-dependent appearance makes binocular correspondence inherently ambiguous. Although targeted training data can improve performance in these challenging regions, excessive specialization may compromise the general matching capability of stereo foundation models. To address this challenge, we propose ARStereo, a framework that combines complementary model-level and data-level designs. At the model level, we introduce a Monocular-to-Stereo Adapter (M2SA), which transforms intermediate representations from a frozen monocular depth foundation model into multi-scale, matching-aware structural features before cost-volume construction. We further incorporate surface-consistency guidance into recurrent refinement, leveraging local geometric discrepancies between monocular and stereo estimates to guide disparity updates. At the data level, we construct the Ambiguous Regions Stereo (ARS) dataset, comprising 25K synthetic stereo pairs with diverse objects, non-Lambertian materials, and illumination conditions. By balancing ARS with general stereo training data, ARStereo improves matching in challenging regions while preserving broad zero-shot generalization. Experiments show that ARStereo achieves state-of-the-art performance on Booster and substantial improvements on reflective and transparent regions, while maintaining leading or competitive zero-shot accuracy on KITTI and Middlebury. Qualitative results further demonstrate robust generalization to in-the-wild non-Lambertian scenes. Code is available at https://github.com/alexxx-yyer/ARStereo.

**Key findings**

- **Finding**: 在 Booster 基准零样本测试中，ARStereo 把 RMSE 从此前最佳的 1.94 降到 1.63、RICE 从 0.40 降到 0.24，同时在 KITTI 2012/2015 与 Middlebury 2021 上保持领先或具竞争力的零样本精度。
- **Inference**: 单目到立体特征适配加上表面一致性引导精化，能抑制匹配背景造成的穿透偏差；仅升级单目骨干或只堆专项数据都会牺牲泛化或无法消除歧义。
- **Recommendation**: 把立体匹配部署到玻璃或镜面场景时，可同时使用单目到立体特征适配器与 25K 规模非朗伯合成数据混训，并以 Booster 反射/透明区域分项指标验证。

**Key figures**

*Framework - Top: Comparisons with SOTA stereo methods on KITTI 2012, KITTI 2015, Middlebury 2021, and Booster. Bottom: Visual comparison with FoundationStereo and PromptStereo on Booster. Our method per*

![ARStereo: Rethinking Monocular Geometry Priors for Zero-Shot Non-Lambertian Stereo Matching - framework](res/2612.21621_framework.png)

**Why this ranks #20**: 面向反射与透明等非朗伯表面的零样本立体匹配：模型层面用冻结单目深度基础模型 DA3-Mono-Large 的中间特征经 M2SA 适配为多尺度匹配感知结构特征，并在循环精化中加表面一致性引导；数据层面构建 25K 合成立体对的 Ambiguous Regions Stereo 数据集。Booster 零样本 RMSE 从 1.94 降到 1.63、RICE 从 0.40 降到 0.24，同时在 KITTI 与 Middlebury 保持领先或竞争力的精度。

---

### 21. ShinySDF: Neural Surface Rendering for Anisotropic Reflectance

**arXiv**: [2612.22592](https://arxiv.org/abs/2612.22592) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, sdf, anisotropic-reflectance, neural-surface-rendering, spherical-gaussian, Eurecat | **Categories**: cs.CV, cs.GR | **Pages**: 25

**Authors**: Albert Barreiro; Roger Marí; Rafael Redondo; Gloria Haro; Carles Bosch

**Affiliation**: Eurecat, Centre Tecnològic de Catalunya; Universitat Pompeu Fabra; University of Vic–Central University of Catalonia (UVic-UCC); Serra Húnter

**Abstract**

> Reconstructing objects with anisotropic reflective materials is challenging because their appearance depends jointly on surface geometry, local tangent-frame orientation, and spatially varying specular properties. Density-based neural rendering can reproduce view-dependent effects, but volumetric geometry often yields fuzzy surfaces and unstable normals, limiting accurate anisotropic reconstruction. We introduce an interpretable anisotropic reflectance representation compatible with both density-based and surface-based neural rendering, instantiated by ShinyNeRF and the proposed ShinySDF. The framework uses an Anisotropic Spherical Gaussian (ASG)-based directional encoding parameterized by tangent orientation, specular concentration, and anisotropy strength. A pretrained ASG2vMF module approximates each ASG lobe as a compact mixture of von Mises-Fisher distributions, enabling efficient directional encoding and direct control of highlight orientation, sharpness, and elongation. ShinySDF couples this shared appearance model to a coarse-to-fine signed distance function (SDF) representation. A coarse SDF provides a smooth geometric anchor, while a residual SDF recovers fine-scale surface detail. Surface normals are derived from the refined SDF and, together with the predicted tangent orientation, define coherent local reflection frames that tie anisotropic appearance to the reconstructed geometry. Experiments on synthetic and real-world anisotropic objects show that ShinySDF achieves the most consistent overall performance across rendering and geometry metrics, including the lowest normal errors on all synthetic benchmarks, while remaining competitive in novel-view synthesis. The recovered material parameters also support coherent post-training editing of anisotropic appearance.

**Key findings**

- **Finding**: 摘要与实验结论报告 ShinySDF 在合成及真实各向异性物体上取得最一致的渲染与几何综合表现，在所有合成基准上法线误差最低，新视角合成保持竞争力。
- **Inference**: 把各向异性外观显式参数化为 ASG（经 vMF 混合加速）并绑定到由 SDF 导出的法线与切线坐标系，比让密度场自行吸收视角相关外观更能得到干净表面与可编辑材质。
- **Recommendation**: 重建拉丝金属、绒面等各向异性材质的小物体时，可改用 SDF 表面表示加 ASG/vMF 方向编码，并利用回升的材质参数做训练后的外观编辑。

**Key figures**

*Framework - Helmet scene from the CHAO dataset. Compared with ShinyNeRF and AniSDF, ShinySDF produces cleaner meshes, sharper sur- face normals, and more accurate RGB renderings.*

![ShinySDF: Neural Surface Rendering for Anisotropic Reflectance - framework](res/2612.22592_framework.png)

*Result - Architecture overview of ShinyNeRF and its surface-based extension, ShinySDF. The beige spatial- representation block shows their alternative geometry formulations: ShinyNeRF predicts the dens*

![ShinySDF: Neural Surface Rendering for Anisotropic Reflectance - result](res/2612.22592_result.png)

**Why this ranks #21**: 针对密度式神经渲染重建各向异性反射材质时表面模糊、法线不稳，提出可解释的各向异性反射表示：由切线方向、镜面集中度与各向异性强度参数化的 ASG 方向编码，并用预训练 ASG2vMF 模块把每个 ASG 波瓣近似为紧凑的 vMF 混合；ShinySDF 将共享外观模型耦合到粗 SDF 加残差 SDF 的由粗到细表示，法线与切线构成一致局部反射坐标系。合成与真实各向异性物体上综合表现最一致，所有合成基准法线误差最低。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- aigc_3d axis final count: 21
- Wild-cards in this axis: 0
- Figure assets: 2026-12-15/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-15_aigc_3d_entry.md`.
