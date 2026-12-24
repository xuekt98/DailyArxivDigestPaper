# Mine Arxiv Daily Digest - 2026-12-24 (AIGC 生成 / 编辑 / 3D 重建 Axis, 25 papers)

**Generated**: 2026-12-24 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-23 (announced 2026-12-23 01:00 UTC)

**Batch window**: 2026-12-18T19:00:00Z .. 2026-12-23T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: aigc_3d (25 papers, base 30, cap 35)

**Directions**: aigc_generation (7), aigc_editing (3), recon_3d (15)

**Selection**: 25 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 图像 / 视频 / 3D / 4D 内容的生成与编辑，以及从观测中恢复几何的 3D 重建

**Wild-card**: 0 篇 —— aigc_generation 94 篇、aigc_editing 28 篇、recon_3d 93 篇够格候选，合计 215 篇并不短缺，但按两级弹性配额的基准分配本轴只拿到 25 个席位（基准 30）；缺的 5 个名额让给其他轴，没有启用补位名额。

本轴 25 篇 vs 基准 30，缺 5 个名额：aigc_generation 7 篇（基准 18，缺 11）、aigc_editing 3 篇（基准 5，缺 2）、recon_3d 15 篇（基准 7，超 8）。本轴 rel≥9 共 4 篇（aigc_generation 1、recon_3d 3）全部入选，没有 rel≥9 落选；够格候选 215 篇、rel≥8 共 27 篇，缺的 5 个名额按「薄 direction 让出而不是被填充」的口径让给其他轴吸收，本轴不强行凑数。

---

## AIGC 生成（图像 / 视频 / 3D / 4D） · `aigc_generation` (7 papers)

7 篇（基准 18，缺 11 个名额），含 1 篇 rel9，rel≥8 供给仅 7 篇全部入选。PhyMem 用检索真实视频的 V-JEPA2 记忆 token 引导冻结视频扩散，只训 33.9M 参数接口，PhyGenBench 终分 +12.9%、VideoPhy2 物理常识通过率 +10.0 点；DJT 让去噪与解码共享主干，ImageNet gFID 0.97 且参数少 30%；Retire3D 对高分辨率阶段做空间选择性评估，几何保真 0.927 对 0.634、TRELLIS.2 上快 1.528×；PRICE 以传播风险做免训练缓存，FLUX.1-dev 5.24×、Qwen-Image 6.87×、Wan2.1 3.49×；DragAV 给视频与音频各配对齐的运动信号并建 DragAV-500K；View4D 生成可动相机的同步多视角视频；CineRef 借人脸身份监督做参考对齐。

### 1. PhyMem: Retrieved Predictive Memories for Physically Plausible Video Generation

**arXiv**: [2612.38532](https://arxiv.org/abs/2612.38532) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, video-generation, physical-plausibility, retrieval-augmented, memory-tokens, v-jepa2, Case Western Reserve University | **Categories**: cs.CV | **Pages**: 28

**Authors**: Tianyi Li; Zhengyu Fang; Xiaoge Zhang; Kaiyu Tang; Huiyuan Chen; Yuzhong Chen; Zhimeng Jiang; Yuanxi Li; Jing Li

**Affiliation**: Case Western Reserve University; Independent Researcher; Texas A&M University

**Abstract**

> Text-to-video diffusion models can produce visually convincing scenes in which objects move or interact implausibly. A prompt may specify that two objects collide without describing how they move after impact. We introduce PhyMem, a plug-in interface that guides a frozen video diffusion Transformer with predictive representations of retrieved real videos. PhyMem matches prompts to video captions and compresses features from a frozen V-JEPA2 encoder into memory tokens. The interface refines each clip's tokens separately and supplies them as additional keys and values in self-attention. On Wan2.1, we train only the 33.9M parameters of the interface using approximately 0.8K training videos. Under matched inference settings, PhyMem improves the PhyGenBench Final score by 12.9% relative to native Wan2.1. On a balanced 120-prompt subset of VideoPhy2, the physical commonsense pass rate rises from 51.7% to 61.7% (+10.0 percentage points), with little change in semantic adherence. In PhyGenBench ablations, V-JEPA2 memory outperforms Wan VAE memory on the category macro score. Prompt-matched references outperform shuffled ones, and the score peaks at three references. In a human study, videos generated with references matching the target dynamics receive higher physical plausibility ratings than those generated with mismatched or repeated-frame references. Code and project materials are available at https://shphoebus.github.io/PhyMem/.

**Key findings**

- **Finding**: 在 Wan2.1 上仅训练 33.9M 参数的插件接口、用约 0.8K 训练视频，PhyGenBench Final 分数相对原生 Wan2.1 提升 12.9%；120 条提示的 VideoPhy2 子集物理常识通过率从 51.7% 升到 61.7%，语义遵循变化很小。
- **Inference**: 检索匹配的真实视频并以预测式表征（V-JEPA2 优于 Wan VAE）作记忆键值，比在像素或文本层面建模物理动态更轻量，说明物理先验可按提示即时从外部记忆注入而无需重训生成器。
- **Recommendation**: 若已在用 Wan 等开放权重视频 DiT，可优先尝试冻结主干加轻量记忆适配层，并保持提示匹配参考数量在三条约最优，同时检查语义遵循是否被牺牲。

**Key figures**

*Framework - Qualitative comparisons on physics-aware prompts. Each example shows five sampled frames from native Wan2.1 (top) and Wan2.1 + PHYMEM (bottom). PHYMEM produces more physically plausible beha*

![PhyMem: Retrieved Predictive Memories for Physically Plausible Video Generation - framework](res/2612.38532_framework.png)

*Result - Overview of PHYMEM. For each text prompt, PHYMEM retrieves top-K reference videos from a captioned video bank, encodes them with the frozen V-JEPA2 encoder to obtain world-model token grids,*

![PhyMem: Retrieved Predictive Memories for Physically Plausible Video Generation - result](res/2612.38532_result.png)

**Why this ranks #1**: 面向文生视频的物理合理性：用冻结 V-JEPA2 编码检索到的真实视频并压成 memory tokens，作为额外 K/V 注入冻结视频 DiT 的自注意力；只训练 33.9M 接口参数、用约 0.8K 训练视频，PhyGenBench Final 相对原生 Wan2.1 提升 12.9%，VideoPhy2 物理常识通过率 51.7%→61.7%。

---

### 2. Unifying Latent Denoiser with Decoder Makes Robust Image Generation

**arXiv**: [2612.36551](https://arxiv.org/abs/2612.36551) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, latent-diffusion, joint-training, decoder, representation-alignment, imagenet, University of Chinese Academy of Sciences | **Categories**: cs.CV, cs.LG | **Pages**: 23

**Authors**: Lu Wang; Tianren Ma; Mu Zhang; Qixiang Ye

**Affiliation**: University of Chinese Academy of Sciences

**Abstract**

> Despite the substantial progress of latent diffusion models, the gap between generated latents and those encoded from real data remains, posing a fundamental tension between reconstruction fidelity and generative modeling. In this study, we explore a simple-yet-effective approach that jointly learns denoising and image reconstruction from encoded image latents, termed the Denoise-decode Joint Transformer (DJT). During training, the denoising and reconstruction objectives shape the shared backbone together, while each task-specific head specializes in its corresponding task. At inference time, the model acts like a recursive transformer: it first operates as a denoiser to iteratively produce a final latent sample and then as a decoder to map the latent into an image. Experiments on ImageNet show that DJT-XL achieves gFID=0.97, with 30% less parameters than the counterpart pipeline. Representation analysis further shows that the joint training strategy strengthens the alignment between denoising and decoding representations and improves their functional compatibility. The code and models are publicly available at https://djt-gen.github.io/.

**Key findings**

- **Finding**: 在 ImageNet 上 DJT-XL 取得 gFID=0.97，参数量比对应管线少 30%；无偏 CKA 分析显示独立训练的去噪器与解码器中间层表征高度相似。
- **Inference**: 去噪与解码共享中间结构，说明把两者放在同一骨干上联合学习不必牺牲一方，反而能通过共享表征提升对 latent 扰动时的解码鲁棒性。
- **Recommendation**: 搭建 latent diffusion 管线时可先做去噪器与解码器的层间表征相似度诊断；若相似度高，可尝试共享骨干加两个浅任务头联合训练以同时省参数并提升鲁棒性。

**Key figures**

*Framework - Train-test mismatch in decoding, and robustness comparison to latent perturbation. (a) Illustration of the mismatch between encoded and generated latents. Our decoder (DJT) has broader decod*

![Unifying Latent Denoiser with Decoder Makes Robust Image Generation - framework](res/2612.36551_framework.png)

*Result - Unbiased CKA between the independently trained RAE denoiser and decoder.*

![Unifying Latent Denoiser with Decoder Makes Robust Image Generation - result](res/2612.36551_result.png)

**Why this ranks #2**: 指出潜空间扩散中「生成 latent 与真实编码 latent 的失配」是重建-生成张力的根源，提出共享主干加双任务头的 Denoise-decode Joint Transformer；ImageNet 上 DJT-XL 达 gFID=0.97 且参数量更少 30%，并用无偏 CKA 分析佐证去噪与解码表征本就高度对齐。

---

### 3. Retire3D -- Where Resolution Lives: Local Scale Completion for Coarse-to-Fine 3D Generation

**arXiv**: [2612.32727](https://arxiv.org/abs/2612.32727) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, 3d-generation, training-free, spatial-acceleration, coarse-to-fine, latent-retention, Duke University | **Categories**: cs.CV, cs.LG | **Pages**: 30

**Authors**: Yueyang Zhong; Changchun Zhou; Zhenhua Xu; Endong Dai; Chongxiang Zhao; Jonathan Ku; Jinghong Luo; Vito Wang; Yibo Huang; Hai Helen Li; Yiran Chen

**Affiliation**: Duke University

**Abstract**

> Coarse-to-fine 3D generators commonly advance predicted surface regions through a shared finest generation stage. This uniform allocation conflicts with a basic property of 3D geometry: geometric complexity is highly non-uniform in space. Broad, smooth surfaces can often be determined at a coarse scale, whereas thin structures, sharp boundaries, holes, and junctions demand finer precision. We formulate Local Scale Completion: much of the fine stage is spatially redundant, and fine-scale computation needs to complete only where resolution is still missing. Exploiting this redundancy is difficult because the fine stage generates all regions jointly; regions evaluated less often must keep evolving and providing context, or the joint geometry breaks. We introduce Retire3D, a training-free framework for spatially selective evaluation within the high-resolution stage that retains every latent coordinate. Only a fixed subset of tokens receives fresh evaluations on ordinary steps, while all fine-scale states continue to evolve and supply attention context: history-based propagation provides unevaluated velocities, and residual checks schedule full reevaluations. The partition is initialized from coarse-stage signals, and the framework is robust to how it is chosen. On Direct3D-S2, Retire3D reaches a native-geometry fidelity of .927 versus .634 for backbone-adapted Fast3Dcache, and at matched speed it is the only spatial acceleration method that keeps the native shape. Its gains compose with temporal caching and CFG distillation; combined with TaylorSeer, it reaches a 1.528x end-to-end speedup on TRELLIS.2.

**Key findings**

- **Finding**: 在 Direct3D-S2 上 Retire3D 的原生几何保真度为 0.927，Fast3Dcache 为 0.634；与 TaylorSeer 组合在 TRELLIS.2 上取得 1.528x 端到端加速，且在同速下是唯一保持原生形状的空间加速方法。
- **Inference**: 高分辨率 3D 生成阶段的细尺度计算可大部分省去，关键是保留未评估区域的 latent 演化以维持联合几何的上下文一致性，否则整体形状会崩。
- **Recommendation**: 若使用 TRELLIS.2 或 Direct3D-S2 类粗到细 3D 生成器，可把 Retire3D 当作训练无关的空间加速层，并优先与 TaylorSeer 等时间缓存方法组合以获叠加收益。

**Key figures**

*Framework - Fine-scale geometric benefit is spatially non-uniform. Left: coarse-complete (blue), fine-benefit (green), and topology-sensitive (red) regions. Right: oracle-ordered coarse substitution prese*

![Retire3D -- Where Resolution Lives: Local Scale Completion for Coarse-to-Fine 3D Generation - framework](res/2612.32727_framework.png)

*Result - Native pipelines and stage costs. Solid arrows pass spatial states; dashed arrows supply image conditioning. Resolutions denote coordinate/output grids. Bottom: mean times and shares over thre*

![Retire3D -- Where Resolution Lives: Local Scale Completion for Coarse-to-Fine 3D Generation - result](res/2612.32727_result.png)

**Why this ranks #3**: 提出 Local Scale Completion：高分辨率阶段的空间计算大多冗余，只有固定子集 token 做新评估，其余保留全部 latent 坐标靠历史传播速度演化并持续提供注意力上下文；Direct3D-S2 原生几何保真 0.927 对比 Fast3Dcache 0.634，叠加 TaylorSeer 在 TRELLIS.2 上端到端加速 1.528x。

---

### 4. PRICE: Propagation-Risk-Informed Dynamic Diffusion Caching under Exact Compute Budgets

**arXiv**: [2612.33015](https://arxiv.org/abs/2612.33015) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, diffusion-caching, training-free, compute-budget, sampling-acceleration, error-propagation, AGI Lab | **Categories**: cs.CV | **Pages**: 31

**Authors**: Zekai Yu; Tong Zhao; Chi Zhang

**Affiliation**: AGI Lab, Westlake University; Fudan University; Zhejiang University

**Abstract**

> Diffusion caching accelerates sampling by reusing features across denoising steps. Given a target compute budget, a caching policy must decide which steps should use full computation and which can reuse the cache. Existing adaptive caching methods often make this decision based on local signals, such as the difference between adjacent steps. However, the goal of caching is to preserve the final output of full computation, and a small local error does not always lead to a small final error. Our single-step caching experiments show that similar local errors can have very different final effects depending on where they occur in the denoising process. Motivated by this observation, we propose PRICE (Propagation-Risk-Informed Caching under Exact Budgets), a training-free method that estimates this final effect from the local discrepancy, solver step size, and downstream propagation. At each step, it compares the estimated risk with offline reference risks for the remaining steps and adjusts the threshold to the remaining reuse quota. On FLUX.1-dev, Qwen-Image, and Wan2.1, PRICE achieves 5.24x, 6.87x, and 3.49x acceleration, respectively, while better preserving full computation outputs than representative caching baselines and maintaining competitive perceptual quality.

**Key findings**

- **Finding**: PRICE 在 FLUX.1-dev、Qwen-Image、Wan2.1 上分别取得 5.24x、6.87x、3.49x 加速；在 6.87x Qwen-Image 加速档，重建保真度比最强基线高 0.42 dB PSNR。
- **Inference**: 缓存的正确判据不是相邻步的局部差异，而是误差在剩余去噪轨迹中的传播放大；按此风险分配「全算/复用」配额、并与离线参考风险比较来调阈值，才能保住全计算输出。
- **Recommendation**: 上 diffusion caching 时可把启发式局部阈值替换为传播风险分数，并把目标加速比作为显式预算，先小样本核对与全计算输出偏差再扩大使用。

**Key figures**

*Framework - Qwen-Image samples generated by PRICE with 3.78× acceleration under a fixed full-computation budget across diverse prompts.*

![PRICE: Propagation-Risk-Informed Dynamic Diffusion Caching under Exact Compute Budgets - framework](res/2612.33015_framework.png)

*Result - Local and final errors when caching at only one position i in a 50-step FLUX.1-dev trajectory. Each panel uses a different prompt; all other steps use full computation. Positions with small lo*

![PRICE: Propagation-Risk-Informed Dynamic Diffusion Caching under Exact Compute Budgets - result](res/2612.33015_result.png)

**Why this ranks #4**: 单步缓存实验显示相似的局部误差在去噪不同位置对最终输出的影响迥异，PRICE 用局部差异、求解器步长与下游传播估计「最终风险」并据此在精确预算下调整阈值；FLUX.1-dev/Qwen-Image/Wan2.1 分别 5.24x/6.87x/3.49x 加速，6.87x Qwen-Image 档比最强基线 PSNR 高 0.42 dB。

---

### 5. DragAV: Motion-Controllable Joint Audio-Video Generation

**arXiv**: [2612.34078](https://arxiv.org/abs/2612.34078) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, audio-video-generation, motion-control, trajectory-conditioning, dataset, benchmark, Shanghai Jiao Tong University | **Categories**: cs.CV, cs.SD | **Pages**: 28

**Authors**: Guangzhao Li; Jiaming Wang; Huayu Zheng; Qingyan Wei; Xiufeng Song; Yunan Ding; Chaoyang Zhang; Xiaohong Liu

**Affiliation**: Shanghai Jiao Tong University; Shanghai Innovation Institute; Hong Kong Polytechnic University; Xi’an Jiaotong University

**Abstract**

> We present DragAV, a motion-control framework for joint audio-video generation. Existing motion conditions are aligned only with the video tokens, so in a joint model the audio is constrained only indirectly and its sound timing is often inconsistent with the specified motion. DragAV instead provides each modality with motion signals aligned with its own tokens. For the video, motion memory tokens compress the trajectory condition into a small set of tokens, and a trajectory-anchored correspondence loss aligns internal attention with the trajectories. For the audio, kinematics tokens encode the trajectories at the audio frame rate and are visible only to the audio. Since no public data pairs trajectories with motion-induced audio, we construct DragAV-500K, an open dataset of 500K clips with captions and dense point trajectories, built by screening real videos for motion-produced sounds and generating more clips from real frames. We also introduce DragAV-Bench, a benchmark of 1,000 clips across 200 categories of sounding objects, which measures whether the video follows the trajectories and, without reference audio, whether the sounds follow the motion. Extensive experiments show that DragAV generates video and audio consistent with the specified motion and outperforms existing methods.

**Key findings**

- **Finding**: DragAV 构建的 DragAV-500K 含 500K 条带描述与稠密点轨迹的片段，DragAV-Bench 含 1,000 条片段、覆盖 200 类发声物体，可在无参考音频时评估声音是否跟随运动。
- **Inference**: 联合音视频模型中若运动条件只对齐视频 token，声音时序只能被间接约束，必须为音频另建与其帧率对齐、且不对视频可见的运动信号。
- **Recommendation**: 做运动可控的音视频生成时，可在视频侧用少量记忆 token 压缩轨迹、音频侧用帧率对齐的运动编码，并用 DragAV-500K 训练、DragAV-Bench 评测。

**Key figures**

*Framework - Drag-controlled audio-video generation. Given a first frame, a text prompt, and a set of drags (arrows on the first frame; rings mark points held in place), DragAV generates a high-quality v*

![DragAV: Motion-Controllable Joint Audio-Video Generation - framework](res/2612.34078_framework.png)

*Result - Overview of DragAV. Given a text prompt, a first frame, and point trajectories, we encode the trajectories into motion memory tokens and kinematics tokens, where the latter are visible only*

![DragAV: Motion-Controllable Joint Audio-Video Generation - result](res/2612.34078_result.png)

**Why this ranks #5**: 为视频与音频分别提供与其 token 对齐的运动条件：视频侧用 motion memory tokens 压缩轨迹并加轨迹锚定对应损失，音频侧用仅在音频侧可见的 kinematics tokens 按音频帧率编码轨迹；构建 500K 片段的 DragAV-500K 数据集与含 1,000 片段、200 类发声物体的 DragAV-Bench。

---

### 6. View4D: Synchronized Multi-View Video Generation in the Open World

**arXiv**: [2612.35197](https://arxiv.org/abs/2612.35197) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, multi-view-video, camera-motion, relative-positional-encoding, geometry-injection, world-model, Zhejiang University | **Categories**: cs.CV | **Pages**: 25

**Authors**: Yunzhi Yan; Zhen Xu; Haotong Lin; Yifu Zhang; Sida Peng; Yi Jiang; Xiaowei Zhou

**Affiliation**: Zhejiang University; ByteDance Seed

**Abstract**

> We present View4D, a generative method that synthesizes synchronized multi-view videos with moving cameras from a single input video. Video generation models have recently evolved toward the new paradigm of world models, yet they typically generate scenes along a single camera trajectory. While recent methods explore multi-view video generation in the open world, they remain limited to static cameras. To achieve multi-view videos with camera movement, we propose a multi-view attention module that incorporates camera poses as relative positional encodings to ensure cross-view consistency. We further design an optional geometry-injection module to seamlessly leverage the 3D structures extracted from the input video. Finally, a hybrid training strategy is introduced to effectively integrate synthetic multi-view videos with real-world images and videos. Extensive experiments demonstrate that View4D significantly outperforms existing state-of-the-art methods, achieving superior geometric consistency and visual fidelity on complex in-the-wild videos. Overall, our work marks a crucial step in advancing generative world models -- transitioning from single-camera trajectories to synchronized 4D observation under continuous camera motion.

**Key findings**

- **Finding**: 在跨视角指标上 View4D 的 PSNR-m 为 17.67、SSIM-m 为 0.440、MET3R 为 0.092，跨时间 FVD 为 215.27；人工研究中超过 71.0% 与 72.0% 的受试者分别把它评为视频质量与跨视角一致性最佳。
- **Inference**: 把相机位姿做成相对位置编码并联合建模多视角输出，使模型在推理时能泛化到不同相机配置，同时保持跨视角几何一致，是从单轨迹迈向同步 4D 观测的关键接口。
- **Recommendation**: 若要由单目视频外推可控相机轨迹下的同步多视角视频，可复用 View4D 的多视角注意力模块并保留可选几何注入分支；注意注入几何会略增 FVD 但提升多视角一致性。

**Key figures**

*Framework - View4D enables spatially and temporally consistent multi-view video generation with camera motion from real (left) or generated (right) monocular videos.*

![View4D: Synchronized Multi-View Video Generation in the Open World - framework](res/2612.35197_framework.png)

*Result - Illustration of video generation paradigms across stages defined in Section 1. While previous methods belong to S1-S3, View4D takes a step into S4, enabling synchronized multi-view video gene*

![View4D: Synchronized Multi-View Video Generation in the Open World - result](res/2612.35197_result.png)

**Why this ranks #6**: 把相机位姿作为相对位置编码引入多视角注意力，从单个输入视频生成带运动相机的同步多视角视频，并可选用几何注入模块利用输入视频的 3D 结构；PSNR-m 17.67、SSIM-m 0.440、MET3R 0.092，人工评测中超过 71.0% 与 72.0% 的受试者分别认为其视频质量与跨视角一致性最佳。

---

### 7. CineRef: Cinematic Reference-Guided Video Generation

**arXiv**: [2612.39190](https://arxiv.org/abs/2612.39190) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, reference-guided-generation, identity-preservation, audio-video-generation, cinematic, benchmark, Tencent | **Categories**: cs.CV | **Pages**: 18

**Authors**: Qihang Zhou; Chuming Lin; Bin-Bin Gao; Feifan Xu; Xu Chen; Junwei Zhu; Chengjie Wang

**Affiliation**: Tencent

**Abstract**

> Cinematic reference-guided video generation synthesizes videos conditioned on reference images and audio under complex cinematic scenarios. A key challenge lies in establishing strong and persistent connections between references and generated content, particularly under large camera motions and frequent shot transitions. However, existing open-source methods primarily treat references as passive conditioning signals, making reference following unreliable. Explicitly supervising reference-to-generation correspondence for arbitrary objects remains difficult due to the lack of reliable and standardized identity measures. Our key insight is that human identity, characterized by highly discriminative facial features and supported by well-established recognition models, provides a reliable and measurable supervision signal for learning such correspondence. Building on this insight, we propose \textbf{CineRef}, a unified framework that leverages human identity supervision to establish and maintain strong reference-to-generation connections throughout the generated video. This supervision enables robust reference following for human subjects. More importantly, the learned reference-to-generation correspondence can generalize beyond human identities to non-human objects. Extensive experiments demonstrate that CineRef achieves superior identity preservation under diverse camera motions and frequent shot transitions, while also generalizing to non-human objects.

**Key findings**

- **Finding**: CineSet-single 上 CineRef 的 FaceSim-Cur 0.8359、FaceSim-Arc 0.8112，DreamID-Omni 为 0.5122/0.4851；多主体 CineSet-multi 上为 0.7301/0.7067 对 0.4246/0.4052。
- **Inference**: 直接用身份距离优化会诱发把脸放大以便匹配的尺度偏差，加入面部感知内容锚与非自然尺度轨迹一致性约束，才能同时保住身份和自然构图。
- **Recommendation**: 做参考图驱动的电影化视频生成时，可把身份识别模型当作对应关系的监督信号而非直接最小化其距离，并在大相机运动与频繁切换场景用 CineSet 类基准验证身份保持。

**Key figures**

*Framework - Generalizable reference-following capabilities of CineRef. Compared with DreamID-Omni, CineRef better preserves human identities, non-human references, and their spatial relationships across*

![CineRef: Cinematic Reference-Guided Video Generation - framework](res/2612.39190_framework.png)

*Result - Overview of CineRef. CineRef learns generalizable reference-to-generation correspondence using exclusively human-centric training data. Dual-Anchor Reference Alignment explicitly establishes*

![CineRef: Cinematic Reference-Guided Video Generation - result](res/2612.39190_result.png)

**Why this ranks #7**: 用人类身份识别监督为「参考图-生成内容」建立可度量的对应关系，提出 Dual-Anchor Reference Alignment（身份锚加面部感知内容锚）与 Reference Trajectory Consistency，并构建 CineSet 基准；CineSet-single 上 FaceSim-Cur 0.8359、FaceSim-Arc 0.8112，对比 DreamID-Omni 的 0.5122/0.4851，且对应能力可泛化到非人物体。

---

## AIGC 编辑（指令编辑 / 修补 / 个性化） · `aigc_editing` (3 papers)

3 篇（基准 5，缺 2 个名额），无 rel9，rel≥8 仅 3 篇全部入选。ReFOCUS 针对多视角物体插入在大视角变化下漏掉物体的失败，用前景-背景平衡学习与几何对齐重构，SE3D-Wide 90° 视角物体存在率 66.7%→100%、Mask IoU 0.389；VE-Coder 把通用 coding agent 放进视频编辑，配持久编辑状态与互补输出评估，CoVEBench/IVEBench 上平均编辑分提 11–16 点；Video Editing is a Coding Problem 把编辑变成可执行 3D scene program，用编码 agent 内外双环迭代，四个公开视频编辑基准均第一。

### 8. ReFOCUS: Object-Centric Learning and Reframing for Multi-View Object Insertion

**arXiv**: [2612.33982](https://arxiv.org/abs/2612.33982) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-3D, multi-view-editing, object-insertion, reference-guided, lora, object-centric, Seoul National University | **Categories**: cs.CV | **Pages**: 57

**Authors**: Chae Yeon Lim; Sanghyun Jo; Seong Je Oh; Donghwan Lee; Kyungsu Kim

**Affiliation**: Seoul National University; OGQ

**Abstract**

> Reference-guided multi-view object insertion requires preserving object appearance and spatial placement across camera viewpoints. Existing methods can omit inserted objects under large viewpoint changes despite plausible background reconstruction. Through attention analysis, we associate this failure with reduced attention to the edited reference and increased attention to object-free source views. We propose ReFOCUS, which combines foreground--background balanced learning with geometry-aligned object reframing. Balanced learning strengthens foreground supervision, while reframing jointly regenerates object-centered views around a shared 3D location to improve object detail and placement. The method requires neither ground-truth target masks at inference nor per-scene 3D optimization. We also construct uCO3D-SE3D++, comprising 10,582 multi-view insertion samples. Experiments on rendered and real-capture benchmarks show improvements in object persistence and placement. On the 45 SE3D-Wide views at angles of at least 90°, ReFOCUS raises VLM-assessed object presence from 66.7% for Omni-3DEdit to 100%, while achieving a Mask IoU of 0.389 versus 0.129 for the best baseline. For downstream 3D reconstruction on a 42-scene subset, our method achieves an F-score of 0.629, compared with 0.416 for the best baseline.

**Key findings**

- **Finding**: SE3D-Wide 上视角夹角至少 90° 的 45 个视角中，ReFOCUS 的 VLM 判定物体存在率为 100%（Omni-3DEdit 66.7%），Mask IoU 0.389 对比最佳基线 0.129；下游 3D 重建 F-score 0.629 对比 0.416。
- **Inference**: 插入物体在大视角下被丢失，本质是训练时前景监督不足与推理时小物体空间表征弱，物体中心重构图能同时缓解两者，且无需推理期真值 mask 或逐场景 3D 优化。
- **Recommendation**: 做多视角场景编辑时可引入前景-背景平衡的 LoRA 微调与围绕共享 3D 位置的物体中心重构图，并用 uCO3D-SE3D++ 这类多视角插入样本验证物体持久性与放置精度。

**Key figures**

*Framework - Reference attention and object persistence. [CVPR’26] Omni-3DEdit (Baseline) [6] omits objects at large viewpoint changes, whereas ReFOCUS preserves them. Bars show attention distribution ac*

![ReFOCUS: Object-Centric Learning and Reframing for Multi-View Object Insertion - framework](res/2612.33982_framework.png)

*Result - Overview of ReFOCUS. Stage 1 uses foreground–background balanced LoRA fine-tuning. Stage 2 jointly refines object-centered views using geometry-aligned reframing, without per-scene 3D optimi*

![ReFOCUS: Object-Centric Learning and Reframing for Multi-View Object Insertion - result](res/2612.33982_result.png)

**Why this ranks #8**: 参考引导的多视角物体插入任务：由注意力分析归因物体在大视角变化下消失，提出前景-背景平衡学习与几何对齐的物体中心重构图联合重建；SE3D-Wide 中夹角至少 90° 的 45 个视角上 VLM 判定物体存在率从 Omni-3DEdit 的 66.7% 提升到 100%，Mask IoU 0.389 对比最佳基线 0.129。

---

### 9. VE-Coder: Harnessing Coding Agents for Video Editing

**arXiv**: [2612.36125](https://arxiv.org/abs/2612.36125) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-3D, video-editing, coding-agent, agentic-workflow, instruction-following, benchmark, Peking University | **Categories**: cs.AI | **Pages**: 10

**Authors**: Zhaoxi Zhang; Jiangtao Wu; Wenhan Yu; Hao Liang; Zishan Shu; Weikang Li; Yunfang Wu

**Affiliation**: Peking University; Beihang University

**Abstract**

> Instruction-driven video editing requires models to make requested changes while preserving relevant source content and temporal consistency. We introduce VE-Coder, a video-editing harness that places a general-purpose coding agent at the center of an adaptive workflow combining video-generation models with task-specific programs. VE-Coder integrates three capabilities: grounded edit execution, which uses source-video observations to guide generation and code; persistent editing state, which tracks asset histories, generation jobs, and searchable task context; and complementary output assessment, which combines visual inspection with checks of delivery requirements and content preservation, including segments shifted along the timeline. The agent can interleave these capabilities to select and revise editing strategies without following a fixed tool sequence. Experiments on CoVEBench and IVEBench, using two Seedance backends and two coding agents, show that VE-Coder improves average editing scores over direct model invocation. With Codex, it raises the average scores by 11~16 points across the two benchmarks and backends. Component ablations favor the full configuration, while behavioral analyses show how the agent combines prompt refinement, generation, code-based editing, compositing, and review. VE-Coder demonstrates that coding agent can play a central role in video editing, inspiring more agentic methods in this field.

**Key findings**

- **Finding**: 在 CoVEBench 与 IVEBench 两个基准、Seedance 2.0 Fast 与 Seedance 2.5 两个后端上，VE-Coder 搭配 Codex 把平均编辑分相对直接调用模型提升 11~16 点。
- **Inference**: 编码 agent 能按需混排 prompt 改写、生成、代码编辑、合成与复查而不依赖固定工具序列，说明程序化编辑加生成模型的混合策略优于单次模型调用。
- **Recommendation**: 搭建指令视频编辑管线时，可保留持久编辑状态与对时间轴平移片段的内容保持检查，并让 agent 自主选择纯代码编辑或回退到生成模型。

**Key figures**

*Framework - VE-Coder brings coding agents to instruction-driven video editing. (a) Editing strategies include code-only editing,*

![VE-Coder: Harnessing Coding Agents for Video Editing - framework](res/2612.36125_framework.png)

*Result - Architecture and editing workflow of VE-Coder. A coding agent iteratively edits videos using native code and MCP tools for*

![VE-Coder: Harnessing Coding Agents for Video Editing - result](res/2612.36125_result.png)

**Why this ranks #9**: 把通用 coding agent 放在指令驱动视频编辑工作流中心，整合源视频观察引导的执行、持久编辑状态（资产历史/生成任务/可检索上下文）与互补输出评估（视觉检查加交付要求与内容保持核查）；在 CoVEBench 与 IVEBench、两个 Seedance 后端与两个 coding agent 上，使用 Codex 时平均编辑分提升 11~16 点。

---

### 10. Video Editing is a Coding Problem: Editing Videos via 3D Scene Programs

**arXiv**: [2612.39604](https://arxiv.org/abs/2612.39604) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-3D, video-editing, 3d-scene-program, coding-agent, physics-simulation, training-free, Nanjing University | **Categories**: cs.CV | **Pages**: 17

**Authors**: Zhengxuan Wei; Hanzhuo Huang; Xinghui Li; Xu Guo; Xunzhi Xiang; Zixuan Duan; Yucheng Wang; Qi Fan

**Affiliation**: Nanjing University; ShanghaiTech University; Tsinghua University; The Hong Kong University of Science and Technology

**Abstract**

> Instruction-guided video editing requires modifying target content while preserving unrelated structure and motion across time. Existing methods edit directly in pixel or latent space, packing 3D geometry, physical dynamics, and multi-step planning implicitly into neural weights. As a result, they struggle under viewpoint changes, physics-grounded edits, and multi-instruction edits, and leave errors hard to inspect or fix. In contrast, our core idea is to shift video editing from pixels to executable 3D scene code. Because code is structured, exact to compute, and the native language of modern LLM coding agents, this interface unlocks long-horizon planning, geometric computation, and physics simulation with no video-editing training. We build a two-loop editing workflow driven by general coding agents. A reconstruction agent first lifts a source video into a reusable 3D scene program. In the inner loop, an editing agent rapidly tests and refines the 3D scene code and edits the first frame as needed, without costly video generation. In the outer loop, the agent evaluates the generated video against the editing instruction and uses visual feedback to guide further revisions in the inner loop. Ours ranks first among general-purpose video editors on all four public benchmarks, which test instruction following, compositional editing, reasoning, and physical consistency.

**Key findings**

- **Finding**: 该框架在四个公开视频编辑基准（分别测试指令遵循、组合编辑、推理与物理一致性）上，在通用视频编辑器类别中均排名第一，且不需要任何视频编辑训练。
- **Inference**: 用代码作为几何计算与物理仿真的精确接口，使视角变化与多指令编辑中的误差可检查、可修复，弥补隐式神经权重难以长程规划与定位错误的问题。
- **Recommendation**: 面对视角变化、物理约束或多步指令的视频编辑需求，可以 3D 场景程序为中间表示并用双环编码 agent 迭代，同时把首帧编辑作为显式可控变量。

**Key figures**

*Framework - Overview of our code-centric video editing framework. A reconstruction agent lifts the source video into a reusable 3D scene program and first frame. In the inner loop, a coding agent repairs*

![Video Editing is a Coding Problem: Editing Videos via 3D Scene Programs - framework](res/2612.39604_framework.png)

**Why this ranks #10**: 把视频编辑从像素/潜空间搬到可执行的 3D 场景程序：重建 agent 先把源视频提升为可复用的 3D scene program，内环由编码 agent 快速试错修订场景代码与首帧、外环依据生成视频的视觉反馈回灌修订；无需视频编辑训练，在覆盖指令遵循、组合编辑、推理与物理一致性的四个公开基准上排名第一。

---

## 3D 重建（NeRF / 3DGS / 深度 / 占据） · `recon_3d` (15 papers)

15 篇超基准 7（超 8 个名额），含 3 篇 rel9。Memor 以 6B 参数把 pose/几何预训练成一个空间记忆，2,048 视角不做 BA 即追平 SfM（ATE 0.030 对 VGGT-Ω 0.055）；On-Demand FF 4DGS 按需时空查询解码高斯轨迹，8 个动态 NVS 基准平均 PSNR 从 18.7–24.5 提到 30.5；Shape from Radar 用旋转毫米波孔径的可微点泼溅反演几何，Chamfer 29.0/24.7 cm 对 131.2/132.9 cm；Relay3R 只让锚帧过骨干，4 个骨干加速 2.96–5.0×、显存降 31–46%；GeoPrune 剪 VGGT 整头，保留 50% 头时位姿超 SOTA 5.93 点；AnyCo 免规范化补全形状，Chamfer 降 58%；Glassmaker 重建透明物体，PSNR +2.26 dB；RISE 从单图重建可交互场景。

### 11. Memor: Scaling Flexible Memory Decoding for Spatial Intelligence

**arXiv**: [2612.38632](https://arxiv.org/abs/2612.38632) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, spatial-intelligence, latent-scene-memory, feed-forward-reconstruction, pose-pretraining, scaling, Meta | **Categories**: cs.AI, cs.CV, cs.LG, cs.RO | **Pages**: 21

**Authors**: Nikhil Keetha; Yuchen Zhang; Johannes Schönberger; Duncan Zauss; Manuel Lopez-Antequera; Mehar Khurana; Darshil Jariwala; Minsik Jeon; Saksham Sharma; Jay Karhade; Omar Alama; Lorenzo Bertoni

**Affiliation**: Meta; Carnegie Mellon University

**Abstract**

> Models for spatial intelligence are largely built per task, yet they share one computation: they encode images into a latent scene memory and read it out. Since many of these tasks depend on camera motion and metric 3D structure, we ask: can pose and geometry pretraining alone produce one memory that serves them all? We answer with Memor, in which any task can read the same memory with its own queries, ranging from 3D points and camera rays to language and noisy tokens for generation. The same weights build the memory offline over all views or online as views arrive. Memor keeps improving with model and data scale: at 6B parameters it is the most accurate feed-forward reconstruction model offline and online and, without bundle adjustment, matches or outperforms SfM on up to 2,048 views. We freeze the backbone and train only the task decoders, using a small fraction of the pretraining GPU-hours. They rival or outperform specialized methods in 4D tracking, 3D language grounding, robot navigation, and static plus dynamic novel view synthesis. All four tasks improve as the backbone sees more images during pretraining. We will release the model, benchmarks, and training recipe.

**Key findings**

- **Finding**: 6B 参数的 Memor 是离线与在线设置下最准确的前馈重建模型，在最多 2,048 个视角下无需 bundle adjustment 即匹配或超越 SfM；冻结主干只训四个任务的解码器，所用 GPU 时长不超过预训练的约 5%。
- **Inference**: 位姿与几何预训练足以产生可被多任务 query 复用的场景记忆，且该记忆随模型与数据规模持续提升，说明空间智能任务可共享同一记忆底座。
- **Recommendation**: 若同时做重建、4D 跟踪与具身导航等多种空间任务，可优先采用共享记忆主干加轻量任务解码器的范式，并以「每 GPU 小时图像数」评估底座效率而非只看最终精度。

**Key figures**

*Result - In Memor, all tasks share one memory and differ only in how they query it. The memory backbone consolidates the im- ages into memory tokens. For each task, a four-layer cross-attention decod*

![Memor: Scaling Flexible Memory Decoding for Spatial Intelligence - result](res/2612.38632_result.png)

**Why this ranks #11**: 只用位姿与几何预训练得到一个统一 latent scene memory（6B 参数），任何任务用自己的 query 读取——3D 点、相机射线、语言或带噪 token；在高达 2,048 个视角下无需 bundle adjustment 即匹配或超越 SfM，冻结主干只训解码器（不超过预训练 GPU 时长的约 5%）便在 4D 跟踪、3D 语言 grounding、机器人导航与新视角合成上追平或超越专用方法。

---

### 12. On-Demand Feed-Forward 4D Gaussian Splatting

**arXiv**: [2612.32778](https://arxiv.org/abs/2612.32778) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, 4d-gaussian-splatting, feed-forward, dynamic-nvs, spatiotemporal-query, trajectory-decoding, Yale University | **Categories**: cs.CV | **Pages**: 55

**Authors**: Ruxiao Duan; Daniel Wang; Patrick Rim; Qian Zhang; Zhengyang Shen; Eric Turner; Federico Tombari; Alex Wong; Dongxu Zhao

**Affiliation**: Yale University; Google

**Abstract**

> Feed-forward 4D Gaussian splatting models have been introduced to directly predict 4D Gaussian primitives from a video for dynamic novel view synthesis. However, current methods predominantly produce per-pixel, transient Gaussians with linear motion, without establishing persistent, nonlinear trajectories across the video. Even among persistent designs, pixel-aligned approaches introduce severe redundancy across spacetime, while token-aligned methods lack per-scene adaptivity. To address all these limitations, we propose feed-forward 4D Gaussian splatting from on-demand spatiotemporal queries, decoding Gaussian trajectories from a video by querying Gaussians adaptively across spacetime according to the scene complexity. Across eight standardized benchmarks, while prior models achieve an average PSNR of 18.7-24.5, our method improves it to 30.5.

**Key findings**

- **Finding**: 在八个标准动态新视角合成基准上，先前方法平均 PSNR 为 18.7–24.5，该方法平均 PSNR 提升到 30.5，并配套 8 个数据集、16 个基线的评测协议。
- **Inference**: 由场景复杂度自适应地在时空上布置查询、解码持久非线性轨迹，比逐像素瞬态高斯更少冗余，也避免了 token 对齐方法缺乏逐场景自适应的问题。
- **Recommendation**: 做视频驱动的动态新视角合成时，可优先用按需查询的高斯轨迹解码替代逐像素前馈预测，并在 8 基准协议上对比确认跨数据集收益。

**Key figures**

*Framework - Average rendering PSNR on 8 dynamic NVS datasets.*

![On-Demand Feed-Forward 4D Gaussian Splatting - framework](res/2612.32778_framework.png)

*Result - On-demand feed-forward 4D Gaussian splatting. Given a video, the encoder extracts a global scene representation, to which each query cross-attends to decode its Gaussian trajectory. Queries*

![On-Demand Feed-Forward 4D Gaussian Splatting - result](res/2612.32778_result.png)

**Why this ranks #12**: 针对前馈 4DGS 的逐像素瞬态高斯与线性运动缺陷，改为按需时空查询：编码器提取全局场景表征，查询自适应地在时空上交叉注意解码持久非线性高斯轨迹；八个标准动态 NVS 基准上平均 PSNR 从先前 18.7–24.5 提升到 30.5，并建立 8 数据集、16 基线的最大前馈动态 NVS 基准。

---

### 13. Shape from Radar: Panoramic Point Splatting for 3D Geometry and Novel Views from Rotating mmWave Radar Apertures

**arXiv**: [2612.37699](https://arxiv.org/abs/2612.37699) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, mmwave-radar, differentiable-rendering, point-splatting, novel-view-synthesis, geometry-reconstruction, Cornell Tech | **Categories**: cs.CV, cs.GR, cs.RO, eess.SP | **Pages**: 47

**Authors**: Adnan Armouti; Rajalakshmi Nandakumar

**Affiliation**: Cornell Tech

**Abstract**

> Millimeter-wave radar sees through adverse weather that breaks cameras and LiDAR, but forward-facing deployments view a scene from few angles, record sparse specular returns and cannot resolve geometry. Rotating radar apertures instead record hundreds of 360-degree views. Existing differentiable radar renderers synthesize novel views and geometry but render only real-valued power and ignore the rotating aperture's phase coherence and image formation. Signal processing methods recover geometry but cannot synthesize novel views. We present Panoramic Point Splatting (PPS), a differentiable renderer co-designed for the rotating aperture. We render the complex returns of oriented points through the radar's own image formation and fit their positions, normals and materials to every rotation. As the render follows the radar's acquisition, fitting moves points toward the scatterers that produce the returns, and the radar reconstruction and geometry improve together. To fit hundreds of rotations, PPS splats each point only into the azimuth beams and range bins where focusing makes it compact. On 428 held-out views, PPS reaches a range-azimuth correlation of 0.579, against at most 0.458 for differentiable renderers. On 42 sequences from two radars, its Chamfer distance is 29.0/24.7 cm, against 131.2/132.9 cm for prior renderers and 40.5/37.6 cm for back-projection. Project page: https://shape-from-radar.github.io

**Key findings**

- **Finding**: 在 428 个留出视角上 PPS 的距离-方位相关性达 0.579，可微渲染器不超过 0.458；两雷达 42 段序列上 Chamfer 距离为 29.0/24.7 cm，此前渲染器为 131.2/132.9 cm，反投影为 40.5/37.6 cm。
- **Inference**: 按雷达真实成像过程渲染复数回波并只在聚焦后紧凑的方位波束与距离 bin 内泼溅，使一次拟合同时恢复几何与合成新雷达视角，兼得信号处理与渲染器之长。
- **Recommendation**: 研究恶劣天气或弱光下的 3D 重建时，可关注旋转孔径雷达与可微成像模型联合拟合的路线，并用距离-方位相关性加 Chamfer 距离双指标分别验证视图合成与几何质量。

**Key figures**

*Framework - From a rotating mmWave radar alone, one fit of PPS recovers the 3D geometry of a whole scene (1) and synthesizes novel radar views (2). PPS fits oriented points to the real radar images of a*

![Shape from Radar: Panoramic Point Splatting for 3D Geometry and Novel Views from Rotating mmWave Radar Apertures - framework](res/2612.37699_framework.png)

*Result - PPS overview. Oriented points initialized from radar detections are splatted with their amplitude, round-trip phase, range splat and azimuth footprint into the rendered volume Πq. Deconvolut*

![Shape from Radar: Panoramic Point Splatting for 3D Geometry and Novel Views from Rotating mmWave Radar Apertures - result](res/2612.37699_result.png)

**Why this ranks #13**: 针对旋转 mmWave 雷达孔径的 360° 采集，提出与之协同设计的可微渲染器 Panoramic Point Splatting：用雷达自身成像模型渲染有向点的复数回波并拟合位置/法线/材质；428 个留出视角上距离-方位相关性 0.579（可微渲染器至多 0.458），两雷达 42 段序列 Chamfer 29.0/24.7 cm，对比先前渲染器 131.2/132.9 cm 与反投影 40.5/37.6 cm。

---

### 14. RISE: Reconstructing Interactive 3D Scene from a Single Image

**arXiv**: [2612.38588](https://arxiv.org/abs/2612.38588) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, single-image, interactive-scene, articulation-estimation, 3d-reconstruction, siggraph-asia, Sun Yat-sen University | **Categories**: cs.AI, cs.CV | **Pages**: 20

**Authors**: Xiaocong Zeng; Zehuan Huang; Yiran Qin; Yihang Jiao; Yuzhi Zhang; Guangcong Wang; Dongyang Kuang; Ruimao Zhang

**Affiliation**: Sun Yat-sen University; VAST; The Chinese University of Hong Kong, Shenzhen; Great Bay University

**Abstract**

> Interactive 3D scenes serve as the foundational infrastructure for embodied AI, digital twins, and immersive metaverses. Existing methods still fail to directly reconstruct interactive scenes with part-level articulated structures for fine-grained physical interactions. The primary challenges lie in integrating fine-grained, interactable object modeling with holistic scene layouts, and in recovering detailed interactive properties from limited supervision. To bridge this gap, we introduce the task of Single-Image 3D Interactive Scene Reconstruction. By unifying fine-grained object articulation with holistic scene synthesis, this task enables the efficient derivation of simulation-ready environments from real-world observations, representing a pivotal step toward the scalable creation of interactive digital worlds. To solve the task, we propose RISE, a unified framework that extends the coarse-to-fine 3D reconstruction pipeline into an interactive paradigm. The coarse stage reconstructs rough object geometry and scene layout, while the fine stage refines object geometry and appearance. To infer interactive properties, we introduce a Generative Articulation Estimation (GAE) module between the coarse and fine stages. By extracting articulation parameters directly from compact coarse-stage representations, GAE efficiently recovers interactive properties while decoupling joint reasoning from entangled geometry. Furthermore, by reformulating articulation estimation as a 4D generative task, GAE leverages 3D priors to ensure geometric- and motion-aware predictions. To evaluate reconstructed interactive scenes, we further introduce three sets of metrics that assess scene reconstruction and interactive property recovery. Experiments on both holistic interactive scene and single articulated object reconstruction demonstrate that our method generates high-quality interactable assets.

**Key findings**

- **Finding**: 在交互场景评测中，RISE 的可交互物体可用率达 80%（宽松）与 70%（中等）标准，PAct+FoundationPose 仅 45.45% 且严格标准为 0，DRAWER 为 0%；单关节物体上 O-PSNR 17.42、O-CLIP 0.885 为对比中最佳。
- **Inference**: 把关节参数从纠缠几何中解耦、并以 4D 生成先验预测，可在单图输入与有限监督下同时获得整体场景布局与部件级可交互性。
- **Recommendation**: 若需从单张图像构建可仿真交互场景，可复用 RISE 的粗到细加 GAE 结构，并用其提出的可用率与状态一致指标评估，而不只看静态重建 IoU。

**Key figures**

*Framework - RISE brings interactive 3D scenes to life from a single image, faithfully reconstructing scene-level geometry and appearance while recovering part-level geometry and articulation for fine-grai*

![RISE: Reconstructing Interactive 3D Scene from a Single Image - framework](res/2612.38588_framework.png)

*Result - Naive adaptations of existing methods for interactive scene recon- struction often suffer from inaccurate pose estimation, struggle with unre- alistic generated meshes, and incur high computat*

![RISE: Reconstructing Interactive 3D Scene from a Single Image - result](res/2612.38588_result.png)

**Why this ranks #14**: 提出「单图 3D 交互场景重建」新任务，把粗到细重建管线扩展为交互范式：粗阶段恢复物体几何与场景布局，GAE 模块由粗阶段紧凑表征生成关节参数并把关节估计重构为 4D 生成任务，细阶段再细化几何与外观；场景中可交互物体可用率在宽松/中等标准下达 80%/70%（PAct+FoundationPose 仅 45.45%）。

---

### 15. 4DSplatTracker: Self-Supervised Image-Conditioned 4D Gaussian Splatting for Behavioral Tracking of Freely Moving Animals

**arXiv**: [2612.31825](https://arxiv.org/abs/2612.31825) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, 4d-gaussian-splatting, self-supervised, dense-tracking, deformable, animal-behavior, University of Michigan | **Categories**: cs.CV, eess.IV | **Pages**: 13

**Authors**: Kyung Chul Lee; Yuchen Wang; Vu Trung Nghia Nguyen; Roarke Horstmeyer; Kevin C. Zhou

**Affiliation**: University of Michigan; Duke University

**Abstract**

> Detailed behavioral quantification of freely moving animals in experimental settings requires both full 3D shape reconstruction and motion tracking over long multi-view recordings. Feed-forward 3D Gaussian splatting (GS) methods do not explicitly enforce temporal correspondence, and deformation-based 4D GS suffer from drift across long recordings and high motion. We propose 4DSplatTracker, a self-supervised feed-forward deformation-based approach that maps multi-view videos to 4D GS representations whose Gaussians remain semantically persistent across time. To achieve this, a canonical cloud of 3D Gaussians is deformed via control nodes, whose motion vectors are predicted by an MLP conditioned only on multi-view image evidence. The canonical cloud and MLP are optimized jointly via a rendering-based loss. Every Gaussian across time stays anchored to the canonical GS representation, thereby enabling generalizable dense tracking across long, potentially interrupted periods and large, rapid motions without drift. We evaluate 4DSplatTracker on eight multi-view videos spanning five animal species (zebrafish, fruit fly, zebra finch, mouse, rat). 4DSplatTracker achieves state-of-the-art image quality on held-out camera views and video frames at high speed, and recovers dense tracking without supervision or a separate step. We also release our 52-view fluorescence videos with pose tracking data as a new benchmark for 4D reconstruction and tracking of freely moving model organisms.

**Key findings**

- **Finding**: 在 8 段多视角视频、5 个物种、3 套采集装置上评测，Zebrafish-notochord 上 PSNR 32.62 dB、高运动段中位跟踪误差 90；去掉控制节点后 PSNR 降至 30.03 dB、误差升至 560；同时发布 5 段 52 视角荧光录像基准。
- **Inference**: 让每个高斯在时间中始终锚定 canonical 表征，可在长时程、大快速运动下避免形变式 4D GS 的漂移，并把稠密跟踪变成重建的副产品而非独立后处理。
- **Recommendation**: 做自由运动动物或类似长时程动态重建时，可优先使用锚定式前馈形变 4D GS 并以渲染损失自监督训练，评测时同时报告高运动段的 PSNR 与中位 3D 跟踪误差。

**Key figures**

*Framework - Joint 3D reconstruction and persistent dense tracking of a freely moving animal with 4DSplatTracker*

![4DSplatTracker: Self-Supervised Image-Conditioned 4D Gaussian Splatting for Behavioral Tracking of Freely Moving Animals - framework](res/2612.31825_framework.png)

*Result - Overview of 4DSplatTracker. (a) V calibrated cameras record synchronized video of a freely moving animal. (b) Canonical cloud of Gaussians shared for all frames is initialized with t0 with K*

![4DSplatTracker: Self-Supervised Image-Conditioned 4D Gaussian Splatting for Behavioral Tracking of Freely Moving Animals - result](res/2612.31825_result.png)

**Why this ranks #15**: 自监督前馈形变式 4D GS：canonical 3D Gaussian 点云由控制节点形变、节点运动向量由仅以多视角图像为条件的 MLP 预测，所有时刻高斯锚定到同一 canonical 表征从而免监督稠密跟踪；在覆盖斑马鱼、果蝇、斑胸草雀、小鼠、大鼠 5 个物种的 8 段视频上评测，并发布 52 视角荧光视频基准。

---

### 16. R2-PolGS: High-Fidelity Polarimetric Splatting via Roughness-Guided Illumination and Residual-Progressive Densification

**arXiv**: [2612.31838](https://arxiv.org/abs/2612.31838) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, polarimetric, gaussian-splatting, reflective-surface, illumination-model, densification, Shenzhen University | **Categories**: cs.CV | **Pages**: 11

**Authors**: Ruihao Chen; Jiahao Luo; Zhou Liu; Xiaoli Liu; Zhangji Lu

**Affiliation**: Shenzhen University; Guangdong Laboratory of Artificial Intelligence and Digital Economy (SZ)

**Abstract**

> 3D Gaussian Splatting (3DGS) has emerged as a powerful paradigm for novel view synthesis. However, recovering accurate shape on reflective surfaces remains challenging due to intricate light-surface interactions and the lack of geometric constraints. While polarimetric imaging provides physical cues for surface normal estimation, existing polarimetric 3DGS methods still face limitations. Their specular illumination model relies on idealized assumptions that ignore surface roughness, and their densification strategy fails to capture high-frequency details effectively. To overcome these limitations, we propose R2-PolGS, a polarimetric Gaussian splatting framework for high-fidelity reflective surface reconstruction. Specifically, we develop a Roughness-Guided Level-of-Detail Illumination (R-LOD) model that leverages mipmap environment maps to dynamically sample different LOD based on learned per-surfel roughness, thereby achieving appearance factorization. Furthermore, we introduce a polarized RPM Surfel densification strategy that incorporates Residual-driven densification, Progressive gradient thresholding, and Multi-level polarimetric guidance, enabling adaptive recovery of micro-geometry details. Extensive experiments on synthetic and real-world datasets demonstrate that our method achieves state-of-the-art rendering quality and notably narrows the geometric gap to implicit polarization reconstruction methods on reflective surfaces, in about 10 minutes of training.

**Key findings**

- **Finding**: 合成数据集均值上 R2-PolGS 取得 SSIM 0.904、LPIPS 0.056，优于 PANDORA 的 0.829 与 0.073 及 NeRSP 的 0.869 与 0.058，均值 PSNR 27.98 与最优基线 28.03 基本持平；真实数据集均值 SSIM 0.936、LPIPS 0.041，训练约 10 分钟。
- **Inference**: 忽略表面粗糙度的镜面光照假设与无法恢复高频的致密化是偏振 3DGS 的两大短板，分别用粗糙度引导 LOD 与残差渐进致密化即可在保持 3DGS 效率的同时缩小几何差距。
- **Recommendation**: 重建镜面反射物体时，可把 R-LOD 与偏振 RPM-Surfel 致密化分别作为独立改进项消融验证（论文中两者各有增益），并用 SSIM/LPIPS 与几何误差联合评估。

**Key figures**

*Framework - Overview of R2-PolGS. (a) R2-PolGS optimizes Gaussian surfels with a polarized RPM-Surfel densification strategy, rendering Stokes images ˆs by decomposing radiance into diffuse color C and*

![R2-PolGS: High-Fidelity Polarimetric Splatting via Roughness-Guided Illumination and Residual-Progressive Densification - framework](res/2612.31838_framework.png)

*Result - Rendering quality comparisons of our method with state-of-the-art methods on SMVP3D (Han et al. 2024), RMVP3D (Han et al. 2024), and PANDORA (Dave, Zhao, and Veeraraghavan 2022). Our approac*

![R2-PolGS: High-Fidelity Polarimetric Splatting via Roughness-Guided Illumination and Residual-Progressive Densification - result](res/2612.31838_result.png)

**Why this ranks #16**: 偏振 3DGS 反射表面重建：R-LOD 光照模型用 mipmap 环境图按学习到的逐 surfel 粗糙度动态采样不同 LOD 实现外观分解，偏振 RPM-Surfel 致密化结合残差驱动分裂、渐进梯度阈值与多级偏振引导；约 10 分钟训练，合成集均值 SSIM 0.904、LPIPS 0.056（PANDORA 为 0.829/0.073）。

---

### 17. Relay3R: Rethinking Frame Participation in Feed-Forward 3D Reconstruction

**arXiv**: [2612.32227](https://arxiv.org/abs/2612.32227) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, feed-forward-reconstruction, training-free, frame-pruning, pnp, efficiency, State Key Laboratory of Human-Machine | **Categories**: cs.CV | **Pages**: 28

**Authors**: Lanbo Xu; Liang Guo; Caigui Jiang; Cheng Wang

**Affiliation**: State Key Laboratory of Human-Machine Hybrid Augmented Intelligence, Institute of Artificial Intelligence and Robotics, Xi’an Jiaotong University; University of East Anglia

**Abstract**

> Feed-forward 3D reconstruction models pass every video frame through an expensive backbone. Is this necessary? On NeuralRGBD, passing 101 of 200 frames through the backbone and recovering the rest geometrically is 3.00x faster and uses 33.1% less GPU memory, with a slight increase in Chamfer error. On 7Scenes, with points constructed identically, 69 backbone frames plus geometric recovery give a 4.25% lower mean Chamfer error than all 200 frames. We therefore propose Relay3R, a training-free accelerator that separates the frames a frozen backbone processes from the frames that contribute observations. The backbone reconstructs a few motion-balanced anchor frames; every other frame is matched to its two neighbouring anchors by optical flow, giving its camera by dual-anchor PnP and its dense geometry by reliability-aware fusion. Relay3R needs only the camera and geometry outputs of VGGT, π^3 and MapAnything, and supports LoGeR through an adapter. At 200 frames, Relay3R makes four backbones 2.96-5.0x faster with 31-46% less peak GPU memory, at the cost of a higher rotation error on some backbones. The gains grow with sequence length, reaching 5.9x and 53% for VGGT at 1,000 frames. It also combines with token-level accelerators, making them a further 2.75-3.26x faster.

**Key findings**

- **Finding**: 在 200 帧输入下 Relay3R 让四个前馈重建骨干加速 2.96–5.0x 并降低 31–46% 峰值显存；1,000 帧时 VGGT 加速达 5.9x、显存降 53%，与 token 级加速器组合还能再快 2.75–3.26x。
- **Inference**: 前馈重建的昂贵开销花在让每一帧都过骨干，而相邻帧高度重复；把帧分为锚帧与非锚帧分别走骨干或 PnP 加融合，可在几乎不损失乃至降低 Chamfer 误差的前提下线性减少骨干调用。
- **Recommendation**: 在长视频或多视角重建管线中，可先评估帧间相似度与冗余度，再以运动均衡的少量锚帧过一次冻结骨干并用双锚 PnP 补齐其余帧，同时注意部分骨干旋转误差会略升。

**Key figures**

*Framework - Relay3R across reconstruction systems. Point clouds of Courthouse (1,106 frames) from Tanks and Temples [19], reconstructed by four models without (left) and with (right) Relay3R; input view*

![Relay3R: Rethinking Frame Participation in Feed-Forward 3D Reconstruction - framework](res/2612.32227_framework.png)

*Result - Visual repetition and backbone participation. (a,b) Frame similarity (SSIM on 160 × 120 grayscale frames) pooled over NeuralRGBD [1], 7Scenes [33], TUM [34] and ScanNet [8], with at most 200*

![Relay3R: Rethinking Frame Participation in Feed-Forward 3D Reconstruction - result](res/2612.32227_result.png)

**Why this ranks #17**: 区分「骨干处理的帧」与「贡献观测的帧」：冻结前馈重建骨干只过少数运动均衡的锚帧，其余帧用光流匹配相邻双锚、以双锚 PnP 求相机、以可靠性感知融合求稠密几何；200 帧时让 VGGT/π³/MapAnything/LoGeR 四个骨干加速 2.96–5.0x、峰值显存降 31–46%，1,000 帧 VGGT 达 5.9x 加速与 53% 显存下降。

---

### 18. GeoPrune: Task-Aware Training-Free Structured Head Pruning for Visual Geometry Transformers

**arXiv**: [2612.33895](https://arxiv.org/abs/2612.33895) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, vggt, structured-pruning, training-free, attention-heads, geometry-transformer, Hong Kong University of Science and | **Categories**: cs.CV | **Pages**: 7

**Authors**: Yipu Zhang; Jintao Cheng; Xiaohan Jiang; Lin Jiang; Chaojian Li; Jiang Xu; Wei Zhang

**Affiliation**: The Hong Kong University of Science and Technology; Northeast University; The Hong Kong University of Science and Technology (Guangzhou)

**Abstract**

> Feed-forward 3D reconstruction models such as the Visual Geometry Grounded Transformer (VGGT) use a single network to predict camera pose, depth, and point maps. However, their deployment has been constrained by the billion-scale parameter and quadratic complexity. Existing VGGT acceleration methods mainly reduce tokens or sparsify attention entries, while the redundancy and task-dependent roles of complete attention heads remain underexplored. We instead ask whether a frozen visual geometry transformer contains smaller, structurally executable subnetworks specialized for different geometric task sets. To investigate this question, we present GeoPrune, which instruments both frame and global attention with complete-head gates and treats the pretrained model as a frozen parent network of candidate geometric subnetworks. Using dense-model predictions as label-free task teachers, GeoPrune estimates task-aware gate Gauss-Newton matrices and applies shrinkage to preserve useful cross-head interactions while suppressing estimation noise. Given a target head retention ratio, GeoPrune directly selects a fixed-budget subnet through a normalized multi-task objective, producing subnetworks of different sizes without fine-tuning. With 50% of heads retained, GeoPrune outperforms state-of-the-art methods at the corresponding retention setting by 5.93 percentage points on camera pose estimation and improves the point map estimation results by 43.5%. Code will be available after acceptance.

**Key findings**

- **Finding**: 在保留 50% 注意力 head 的设置下，GeoPrune 的相机位姿估计比对应保留率的最优方法高 5.93 个百分点，point map 估计指标改善 43.5%，且全程无需微调。
- **Inference**: 视觉几何 Transformer 的冗余以完整注意力头为单位且按任务差异化分布，结构性头剪枝比减 token 或稀疏化注意力项更能保住几何精度。
- **Recommendation**: 部署 VGGT 类前馈重建模型到受限算力时，可按目标任务的目标保留率直接剪完整 head，并用无标签稠密预测作教师选择子网，避免重训。

**Key figures**

*Result - Overview of GeoPrune. Stage 1 selects heads in four steps. Dense-model predictions on unlabeled views define a label-free task fidelity (Step ①), a quadratic model captures individual and join*

![GeoPrune: Task-Aware Training-Free Structured Head Pruning for Visual Geometry Transformers - result](res/2612.33895_result.png)

**Why this ranks #18**: 把冻结 VGGT 视为含候选几何子网络的父网络，对 frame/global attention 的完整 head 加门控，用稠密模型预测作无标签教师估计任务感知 Gauss-Newton 门矩阵并收缩去噪，在给定 head 保留率下直接选固定预算子网而无需微调；保留 50% heads 时相机位姿估计比对应设置 SOTA 高 5.93 个百分点，point map 估计改善 43.5%。

---

### 19. Canonicalization-Free 3D Shape Completion with Generative Priors

**arXiv**: [2612.34247](https://arxiv.org/abs/2612.34247) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, shape-completion, generative-prior, trellis2, canonicalization-free, point-cloud, Technical University of Munich | **Categories**: cs.CV | **Pages**: 15

**Authors**: Zhaiyu Chen; Dekai Zhu; Dominik Narnhofer; Konrad Schindler; Xiao Xiang Zhu

**Affiliation**: Technical University of Munich; ETH Zurich; Munich Center for Machine Learning

**Abstract**

> Pretrained 3D generative models offer powerful shape priors, but their canonical frames depend on complete geometry that is unavailable from partial observations. We introduce AnyCo, which repurposes these priors for shape completion by anchoring their spatial representation to the observation rather than assuming canonical placement. Since missing geometry may extend beyond the observed extent, we adopt a foveated parameterization that accommodates unbounded space within the prior's finite grid. We condition the Trellis.2 sparse structure flow on partial geometry, then refine its predictions to reinforce observation fidelity. Evaluations without privileged canonicalization on synthetic point clouds, real scans, and VGGT-estimated geometry demonstrate effective recovery of missing geometry, with and without image guidance. With image guidance on Toys4K, AnyCo reduces Chamfer distance by 58% relative to the strongest generative baseline. Our work extends pretrained generative priors to more realistic observation settings. Project page: https://anyco-completion.github.io.

**Key findings**

- **Finding**: 在不做特权规范化的评测设置下，Toys4K 上带图像引导的 AnyCo 相比最强生成基线把 Chamfer 距离降低 58%，并在合成点云、真实扫描与 VGGT 估计几何上均能恢复缺失几何。
- **Inference**: 直接套用生成先验失败源于其假设由完整几何决定的规范帧；改用观测锚定的 foveated 网格坐标并做观测保真精修，才能把生成先验用到真实部分观测场景。
- **Recommendation**: 做真实扫描或重建结果补全时，应避免假设物体处于规范姿态，优先采用观测锚定的 foveated 参数化，并在有图像可用时启用图像引导。

**Key figures**

*Framework - Overcoming canonicalization bias in generative shape completion. Pretrained generative priors assume canonical object placement, which requires knowledge of the object’s full shape and exten*

![Canonicalization-Free 3D Shape Completion with Generative Priors - framework](res/2612.34247_framework.png)

*Result - Architecture of ANYCO. Input points are mapped to the foveated grid through Φ and encoded into a sparse structure latent. This latent is concatenated with the noisy latent to condition a LoR*

![Canonicalization-Free 3D Shape Completion with Generative Priors - result](res/2612.34247_result.png)

**Why this ranks #19**: 指出预训练 3D 生成先验的规范坐标系依赖完整几何、对部分观测不可用，AnyCo 把 Trellis.2 稀疏结构流条件化到部分观测、并把空间表征锚定到观测本身，用 foveated 参数化在有限网格内表达无界空间；在无特权规范化设置下评测，Toys4K 图像引导时 Chamfer 距离相对最强生成基线降低 58%。

---

### 20. PixWorld4D: Unified Video Generation and 4D Reconstruction through Gaussian Transport

**arXiv**: [2612.34562](https://arxiv.org/abs/2612.34562) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, 4d-reconstruction, video-generation, gaussian-transport, dynamic-nvs, unified-model, Shanghai Jiao Tong University | **Categories**: cs.CV | **Pages**: 19

**Authors**: Minchao Jiang; Yuechuan Pu; Hao Li; Shuangkang Fang; Teng Chen; Cheng Chi; Qizeng Jia; Bing Wang; Guang Chen; Hangjun Ye; Xiaoxuan Ma; Wentao Zhu

**Affiliation**: Shanghai Jiao Tong University; Eastern Institute of Technology, Ningbo; Xiaomi EV; Ningbo Institute of Digital Twin; Carnegie Mellon University

**Abstract**

> Video generation and 4D Gaussian reconstruction provide complementary capabilities for modeling dynamic worlds: the former offers strong temporal priors but lacks explicit geometry and cross-view consistency, while the latter recovers a structured, renderable scene but struggles to infer continuous motion at unobserved times from sparse observations. We present PixWorld4D, a unified framework that combines video generation and 4D reconstruction. Given sparse observations from a monocular video, a shared video backbone jointly predicts RGB frames and optical flow, while a Gaussian head predicts depth and per-pixel 3D Gaussians. To establish consistent correspondences between generated pixels and a time-varying 3D scene representation, we propose Gaussian transport, which combines pixel correspondences from the generated flow with reconstructed depth to propagate Gaussians from observed times to target times. This transport converts generated pixel motion into explicit scene dynamics. The generated RGB frames and optical flow thus provide continuous dynamic observations for the Gaussian scene, while renderings of the transported Gaussians constrain video denoising with geometric structure and appearance details. This bidirectional interaction allows PixWorld4D to recover a dynamic 4D scene from sparse observations and render it at unobserved times and from novel viewpoints. Experiments on novel-view synthesis, tracking, and video generation demonstrate the mutual benefits of coupling generation and reconstruction.

**Key findings**

- **Finding**: 动态新视角合成的平均指标上 PixWorld4D 达 mPSNR 12.10、mSSIM 0.4905；消融显示加入重建反馈后 DyCheck PSNR 从 24.19 升到 24.86、TUM-Dynamics 从 20.16 升到 21.06、NVIDIA 从 18.69 升到 18.99。
- **Inference**: 生成的光流把像素运动显式化，与深度结合即可传播高斯，使生成与 4D 重建互为约束：渲染几何反哺去噪、生成帧补充未观测时刻的动态观测。
- **Recommendation**: 只有稀疏单目视频时，可尝试在共享视频骨干上联合加高斯头与高斯传输，并用渲染-去噪双向约束同时评估新视角合成、点跟踪与视频生成质量。

**Key figures**

*Framework - PixWorld4D unifies video generation and 4D reconstruction through Gaussian transport. Given sparse monocular obser- vations, PixWorld4D reconstructs dynamic scenes and generates frames at un*

![PixWorld4D: Unified Video Generation and 4D Reconstruction through Gaussian Transport - framework](res/2612.34562_framework.png)

*Result - Overview of PixWorld4D. The shared DiT backbone feeds RGB, flow, and Gaussian heads that predict clean RGB frames, optical flow, depth, and 3D Gaussians. Gaussian transport uses optical flow*

![PixWorld4D: Unified Video Generation and 4D Reconstruction through Gaussian Transport - result](res/2612.34562_result.png)

**Why this ranks #20**: 共享视频 DiT 主干同时预测 RGB/光流与深度/逐像素 3D 高斯，提出 Gaussian transport 把生成光流给出的像素对应与重建深度结合，将高斯从观测时刻传播到目标时刻，使稀疏单目观测也能渲染未见时刻与新视角；动态 NVS 平均 mPSNR 12.10、mSSIM 0.4905（4DGT 11.73/0.3895、NeoVerse 11.82/0.3684）。

---

### 21. Physics-based Reconstruction of Hand-Object Interaction

**arXiv**: [2612.35608](https://arxiv.org/abs/2612.35608) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, hand-object-interaction, physics-based, contact-forces, deformable, rgb-d, University of Illinois Urbana-Champaign | **Categories**: cs.CV | **Pages**: 10

**Authors**: Jiaheng Han; Wei-Cheng Huang; Shaoxiong Yao; Kris Hauser

**Affiliation**: University of Illinois Urbana-Champaign

**Abstract**

> High-fidelity reconstruction of hand-object interactions (HOI) from video is useful in many applications including robot policy learning, task understanding, and dataset annotation. Existing vision-based reconstruction methods generate non-physical artifacts including interpenetration, contact sliding, and phantom forces. This paper presents PB-HOI, a physics-based optimization approach to regularize vision-based HOI reconstruction, which jointly estimates 3D hand pose, object geometry, and contact forces. The key insight is that appearance, geometry, and forces constrain one another: geometry determines where contact can occur, while physics constrains the forces that explain observed motion and deformation. The proposed method jointly optimizes for rendering loss, penetration, deformation energy, force balance, and force validity terms. Experimental results show that our approach reconstructs HOI more accurately than state-of-the-art vision-based methods in tracking rigid and deformable objects from RGB-D videos. PB-HOI also reduces artifacts found in "ground truth" annotations in the widely used DexYCB HOI dataset.

**Key findings**

- **Finding**: HO3D-v3 上 PB-HOI 的绝对 MPJPE 为 6.17 mm、手-物最大穿透 1.73 mm（所有基线均大于 8 mm）、CDh 从初始化 2.07 cm 降至 0.98 cm，绝对 MPJPE 较 HaMeR 初始化降低 12.51 mm。
- **Inference**: 外观、几何与力互相约束——几何决定接触可发生的位置，物理约束解释观测运动与形变的力——把穿透与力平衡写进优化能消除纯视觉方法难以避免的非物理伪影。
- **Recommendation**: 为机器人策略学习或数据集标注重建手物交互时，可在视觉估计之上加穿透、形变能与力平衡等物理正则并支持形变物体建模，同时检查 DexYCB 等现有标注中的伪影。

**Key figures**

*Framework - PB-HOI estimates hand pose, object shape, deformation and dense contact force from 4D hand-object interaction (HOI) video. Here the dense forces are aggregated for each part of the hand for*

![Physics-based Reconstruction of Hand-Object Interaction - framework](res/2612.35608_framework.png)

*Result - Overview of PB-HOI. Starting from visual hand and object estimates, we jointly refine geometry, motion, and contact forces using rendering and physics constraints. For deformable objects, an*

![Physics-based Reconstruction of Hand-Object Interaction - result](res/2612.35608_result.png)

**Why this ranks #21**: 用物理优化联合估计 3D 手部姿态、物体几何与接触力，统一优化渲染损失、穿透、形变能、力平衡与力有效性，正则掉视觉重建中的互穿、接触滑移与虚拟力等非物理伪影；HO3D-v3 上绝对 MPJPE 6.17 mm、手-物最大穿透 1.73 mm（基线均超过 8 mm）、CDh 0.98 cm，较 HaMeR 初始化 MPJPE 降 12.51 mm。

---

### 22. 4DCVS: Feed-Forward 4D Reconstruction of High-Speed Scenes via Complementary Vision Sensors

**arXiv**: [2612.38305](https://arxiv.org/abs/2612.38305) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, high-speed-4d, complementary-vision-sensor, feed-forward, deblurring, dynamic-gaussians, Tsinghua University | **Categories**: cs.CV | **Pages**: 20

**Authors**: Xuezhen Wang; Yapeng Meng; Li Ma; Yuguo Chen; Xiangru Chen; Yihan Lin; Zheyu Yang; Pedro V. Sander; Rong Zhao

**Affiliation**: Tsinghua University; HKUST; Xiamen University; Primevision

**Abstract**

> High-speed 4D reconstruction demands high temporal resolution, yet standard cameras suffer from exposure motion blur and large inter-frame displacements, requiring both deblurring and temporal interpolation. While high-speed cameras alleviate these issues, their bandwidth and power consumption limit practical use. The Complementary Vision Sensor (CVS) addresses this by pairing a standard RGB stream with hardware-synchronized spatial difference ($SD$) and temporal difference ($TD$) signals. We present a feed-forward framework that jointly reconstructs camera poses, depth, scene motion, and dynamic 3D Gaussians from consecutive blurry RGB frames and CVS differential measurements. Our feature encoder first deblurs RGB endpoints using exposure-time $TD$ and $SD$ signals to obtain deblurred representations, and then queries them with inter-frame $SD$ streams to interpolate dense temporal tokens. To improve generalization on real captures, beyond 3D-annotated datasets, we leverage unlabeled videos regularized by pseudo-labels from foundation models and differentiable rendering. Evaluations on synthetic benchmarks and real CVS captures achieve state-of-the-art performance, outperforming both RGB reconstruction baselines and CVS-guided multi-stage pipelines across all tasks.

**Key findings**

- **Finding**: 在 Re10K 新视角合成上 4DCVS 取得 PSNR 25.77、SSIM 0.84、LPIPS 0.10，优于最强的 IGFNet+VGGT-Ω+MoVieS 组合（25.32/0.83/0.18）；Stereo4D 上为 24.74/0.80/0.11 对比最强基线 24.30/0.78/0.12。
- **Inference**: 用高帧率差分信号在低帧率模糊 RGB 锚点之间解析结构与运动，可同时解决高速场景的去模糊与时序插值，避免高带宽高速相机。
- **Recommendation**: 若需高速 4D 重建且可接入 CVS 类传感器，可把 SD/TD 差分作为前馈骨干的额外条件，并利用未标注视频与可微渲染做正则以提升真实采集泛化。

**Key figures**

*Framework - Given two consecutive blurry RGB frames and synchronized CVS differential measurements from real-world captures, we reconstruct dynamic 3D Gaussians, jointly recovering camera poses, depth,*

![4DCVS: Feed-Forward 4D Reconstruction of High-Speed Scenes via Complementary Vision Sensors - framework](res/2612.38305_framework.png)

*Result - Pipeline Overview. Given consecutive blurry RGB frames and synchronized CVS differential measurements, our SD–T D– guided feature encoder deblurs endpoint representations and interpolates te*

![4DCVS: Feed-Forward 4D Reconstruction of High-Speed Scenes via Complementary Vision Sensors - result](res/2612.38305_result.png)

**Why this ranks #22**: 利用互补视觉传感器（标准 RGB 流与硬件同步的空间差分 SD、时间差分 TD 信号）前馈联合重建相机位姿、深度、场景运动与动态 3D 高斯：编码器先用曝光期 TD/SD 对模糊 RGB 端点去模糊、再用帧间 SD 流查询插值稠密时间 token；Re10K 新视角合成 PSNR 25.77/SSIM 0.84/LPIPS 0.10，优于最强基线 25.32/0.83/0.18。

---

### 23. ZPressor++: Adaptive Bottleneck-Aware Compression for Scalable Feed-Forward NVS

**arXiv**: [2612.38455](https://arxiv.org/abs/2612.38455) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, novel-view-synthesis, view-compression, pose-free, 3d-gaussian-splatting, anchor-selection, Zhejiang University | **Categories**: cs.CV | **Pages**: 14

**Authors**: Weijie Wang; Donny Y. Chen; Zeyu Zhang; Duochao Shi; Akide Liu; Biao Wu; Jianfei Cai; Bohan Zhuang

**Affiliation**: Zhejiang University; Monash University; University of California, Berkeley; University of Technology Sydney

**Abstract**

> Feed-forward novel view synthesis (NVS) generally follows two paradigms: explicit 3D Gaussian Splatting (3DGS) and latent NVS transformers. Although effective under sparse inputs, both degrade sharply as view density grows. Pixel-aligned 3DGS predicts redundant per-pixel primitives that amplify minor cross-view depth errors into double surfaces, floaters, and out-of-memory failures, whereas dense self-attention in latent NVS suffers quadratic slowdown and attention dilution. Existing compression strategies either rely on fixed anchor budgets and clean camera poses or rebuild target-aware merge trees for each query camera, limiting adaptability to varying scene coverage and pose noise while preventing reusable global 3DGS construction. To address these limitations, we present ZPressor++, a pose-free and query-agnostic view compression framework applicable to both explicit 3DGS and latent NVS. Operating solely on encoded visual features, ZPressor++ constructs a multi-scale spherical RBF similarity matrix and determines the required anchor count from its exponential spectral entropy. Using the same kernel, it selects anchors via deterministic maximum coverage and links each anchor to a bounded overlapping neighborhood of visually similar support views. Cross-view features are then fused with log-affinity attention bias through compression-ratio-conditioned AdaLN-Zero blocks and a zero-initialized residual gate. Across six explicit 3DGS and latent NVS backbones on DL3DV-10K, RealEstate10K, and zero-shot ACID up to 120 input views, a single checkpoint per backbone eliminates memory exhaustion and adapts anchor capacity automatically without retuning. It also substantially accelerates dense latent NVS rendering while consistently improving reconstruction fidelity. Video results, code, and pretrained checkpoints are available at https://lhmd.top/zpressorpp/.

**Key findings**

- **Finding**: 在 DL3DV-10K、RealEstate10K 与零样本 ACID 上跨 6 个显式 3DGS 与潜变量 NVS 骨干、最多 120 输入视角评测，每个骨干只需一个 checkpoint 即可自适应锚点容量并消除显存耗尽；36 视角 DepthSplat 上可在四个到十个锚点间平滑缩放，在六锚点处同时优于 ZPressor、TACC 与 ToMe。
- **Inference**: 视图压缩的锚点数应由场景覆盖度而非固定预算决定，且无需干净位姿或逐查询重建合并树，才能支撑可复用的全局 3DGS 构建与稠密视角扩展。
- **Recommendation**: 使用前馈 NVS 处理稠密视角输入时，可用 ZPressor++ 替换固定锚点或逐查询合并策略，并先验证其在目标骨干上对显存与渲染速度的联合收益。

**Key figures**

*Framework - Overview of ZPressor++ across explicit 3DGS and latent NVS. Top compares 36-view outdoor DL3DV-10K [1] rendering on DepthSplat [2] against uncompressed inference, ZPressor [3], and ground trut*

![ZPressor++: Adaptive Bottleneck-Aware Compression for Scalable Feed-Forward NVS - framework](res/2612.38455_framework.png)

*Result - Architecture of ZPressor++. Top row shows the plug-and-play interface between the backbone encoder and decoder, compressing V spatial view grids X into A∗global anchors Z for either an explici*

![ZPressor++: Adaptive Bottleneck-Aware Compression for Scalable Feed-Forward NVS - result](res/2612.38455_result.png)

**Why this ranks #23**: 面向前馈 NVS 的视图压缩：仅凭编码视觉特征构造多尺度球面 RBF 相似矩阵，用指数谱熵自适应决定锚点数量（同一 checkpoint 可在四个到十个锚点间平滑伸缩），以确定性最大覆盖选锚并以 log-affinity 注意力偏置融合；在六个骨干、最多 120 输入视角的三数据集上免调参消除显存耗尽并持续提升重建保真度。

---

### 24. SNAP4D: Dual Surface and Appearance Representation for Online 4D Non-rigid Reconstruction from an RGB-D Camera

**arXiv**: [2612.38768](https://arxiv.org/abs/2612.38768) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, online-4d-reconstruction, rgb-d, non-rigid, gaussian-splatting, benchmark, Max Planck Institute for Informatics | **Categories**: cs.CV | **Pages**: 14

**Authors**: Hamza Pehlivan; Lin Geng Foo; Vladislav Golyanik; Marc Habermann; Christian Theobalt

**Affiliation**: Max Planck Institute for Informatics, Saarland Informatics Campus

**Abstract**

> Online 4D reconstruction of dynamic scenes from a handheld RGB-D camera has seen significant progress. However, recovering dense geometry and high-quality appearance at the same time remains challenging. Fusion-based methods recover non-rigid surfaces but offer limited appearance modeling, while Gaussian-based methods achieve high-quality appearance but favor render-related objectives, losing geometric detail. We therefore present SNAP4D, an online 4D reconstruction method built around a Gaussian family representation that combines persistent, trackable surface-anchored Gaussians with flexible, expressive appearance-residual Gaussians attached to the surface. We further introduce an online surface-and-appearance update that estimates motion, fuses geometry, and refines appearance in successive stages while keeping the fused surface geometry fixed during appearance refinement. Finally, we introduce SNAP4D-Bench, a real-world benchmark captured in a multi-view studio that provides reference camera trajectory, reference geometry, and novel views, addressing the shortcomings of existing benchmarks. We show that our method achieves state-of-the-art geometric accuracy and competitive novel-view rendering quality on both existing benchmarks and ours. Project Page: https://vcai.mpi-inf.mpg.de/projects/SNAP4D/

**Key findings**

- **Finding**: 在对比基准上 SNAP4D 的 Depth L1 为 30.32 mm、mPSNR 20.73、mSSIM 0.688、mLPIPS 0.290，优于 SurfelWarp（41.54 mm/19.22/0.417）、4DTAM（54.48 mm）与 Flow4DGS-SLAM（89.83 mm）；移除外观残差高斯会让训练视角 LPIPS 从 0.121 恶化到 0.296。
- **Inference**: 把几何（表面锚定高斯）与外观（残差高斯）解耦、并在外观精修阶段冻结几何，可避免纯高斯方法偏向渲染目标而丢失几何细节的问题。
- **Recommendation**: 做手持 RGB-D 在线动态重建时，可采用表面锚定加外观残差的高斯族表示并配合分阶段更新，同时用团队发布的 SNAP4D-Bench 参考几何与新视角做评测。

**Key figures**

*Framework - Left: Given an RGB-D stream, SNAP4D tracks the deforming surface and reconstructs its geometry and appearance online. Colored lines connect corresponding surface primitives across time; each*

![SNAP4D: Dual Surface and Appearance Representation for Online 4D Non-rigid Reconstruction from an RGB-D Camera - framework](res/2612.38768_framework.png)

*Result - Method Overview. We estimate surface motion using sparse correspondences initialized with SuperPoint [8] and tracked by CoTracker3 [19], together with dense RAFT optical flow [50], projectiv*

![SNAP4D: Dual Surface and Appearance Representation for Online 4D Non-rigid Reconstruction from an RGB-D Camera - result](res/2612.38768_result.png)

**Why this ranks #24**: 在线 RGB-D 4D 非刚性重建：用「持久可跟踪的表面锚定高斯加附着表面的外观残差高斯」的高斯族同时兼顾融合式方法的几何与高斯方法的外观，并分阶段更新运动、几何、外观（外观精修时固定已融合表面几何）；深度 L1 30.32 mm、mPSNR 20.73、mLPIPS 0.290（SurfelWarp 41.54 mm/19.22/0.417），并发布多视角影棚采集的 SNAP4D-Bench。

---

### 25. Glassmaker: Reconstructing Complex Transparent Objects From Images

**arXiv**: [2612.39476](https://arxiv.org/abs/2612.39476) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, transparent-objects, refraction, vlm-agent, mesh-reconstruction, coarse-to-fine, Australian National University | **Categories**: cs.CV, cs.GR, cs.RO | **Pages**: 20

**Authors**: Yue Yin; Dylan Campbell

**Affiliation**: Australian National University

**Abstract**

> Reconstructing transparent objects from posed images is challenging because refraction violates straight-line multi-view consistency. Even everyday objects, like a glass of white wine, can be complex, due to strong refraction, multiple transparent materials, and tinting. Here, internal interfaces are difficult to infer from appearance alone, and refracted rays are highly sensitive to small changes in geometry, making local optimization highly dependent on initialization and prone to converge to poor local minima. To address these challenges, we introduce Glassmaker, an agentic reconstruction method that fits transparent objects using a coarse-to-fine approach. First, silhouette-based reconstruction initializes the outer surface without relying on photometric consistency, and a vision-language model agent initializes the internal structures and materials, as well as proposing a low-dimensional set of geometry and material parameters. Second, we globally optimize these parameters to obtain a coarse object fit without getting trapped in local minima. Last, we locally optimize the mesh vertices with a photometric loss to refine the details. The method produces an editable 3D asset with explicit geometry and materials. The agent's interior initialization and object-specific parametrization enable reconstruction of complex transparent objects for which existing local optimization methods fail. On a large dataset, Glassmaker improves PSNR by 2.26 dB and reduces chamfer distance by a factor of 5.7 compared with the strongest competitor.

**Key findings**

- **Finding**: 在大型透明物体数据集上，Glassmaker 相较最强竞争者把 PSNR 提升 2.26 dB，Chamfer 距离缩小到原来的 1/5.7，且输出是带显式几何与材质的可编辑 3D 资产。
- **Inference**: 折射光线对几何微变高度敏感、局部优化成败取决于初始化；先用 VLM 推断内部界面与材质并做低维全局拟合，可避开多数局部优化方法失败的复杂透明物体。
- **Recommendation**: 重建玻璃、液体等强折射多材质物体时，可先用轮廓初始化外表面加 VLM 提出内部结构与材质参数，再全局拟合后局部光度精修，而不是直接端到端局部优化。

**Key figures**

*Result - Overview of the Glassmaker pipeline. Given multi-view posed images, Glassmaker performs a three-stage reconstruction. In stage A, masks and a background mesh are estimated from posed images,*

![Glassmaker: Reconstructing Complex Transparent Objects From Images - result](res/2612.39476_result.png)

**Why this ranks #25**: 透明物体因折射破坏多视角直线一致性，Glassmaker 采用 agentic 粗到细拟合：轮廓重建初始化外表面（不依赖光度一致性），视觉语言模型 agent 初始化内部结构与材质并提出低维几何/材质参数，再全局优化避开局部极小，最后以光度损失精修网格顶点；大型数据集上 PSNR 比最强竞争者高 2.26 dB，Chamfer 距离降至 1/5.7。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- aigc_3d axis final count: 25
- Wild-cards in this axis: 0
- Figure assets: 2026-12-24/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-24_aigc_3d_entry.md`.
