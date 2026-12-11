# Mine Arxiv Daily Digest - 2026-12-11 (AIGC 视觉生成与编辑 Axis, 15 papers)

**Generated**: 2026-12-11 23:00 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-12-10 (announced 2026-12-11 01:00 UTC)

**Batch window**: 2026-12-06T19:00:00Z .. 2026-12-10T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: aigc_visual (15 papers, base 15, cap 20)

**Directions**: aigc_generation (6), aigc_editing (3), aigc_rl (6)

**Selection**: 15 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 图像 / 视频 / 3D / 4D 内容的生成与编辑，以及面向视觉生成的 RL / 偏好优化与奖励模型

**Wild-card**: 0 篇 —— aigc_generation 177 篇、aigc_editing 90 篇、aigc_rl 24 篇够格候选都远超本轴 15 个席位，本轴没有启用任何补位名额，也没有靠邻接方向凑数。

本轴 15 篇，正好打满 base 15：aigc_generation 6 篇（基准 8）、aigc_editing 3 篇（基准 4）、aigc_rl 6 篇（基准 3）。**aigc_generation 是本轮最反常的一格**：rel≥9 供给只有 4 篇、拿到 4 篇，另补 2 篇 rel8，仍缺基准 2 个名额；aigc_rl 反过来超基准 3 个（rel≥9 供给 6 篇全部入选），超出的名额由同轴内 aigc_editing 与 aigc_generation 让出。

---

## AIGC 生成（图像 / 视频 / 3D / 4D） · `aigc_generation` (6 papers)

6 篇的主线是「训练无关的长视频与相机构图」。Rig Attention 把相机标定做成生成输入（邻相机 token 重分配 RoPE），免训练在 nuScenes 上取得最低跨视角误差 MEt3R 0.306；RePhase Forcing 按帧级注意力响应挑 RoPE 频带做选择性 temporal rephasing，Self Forcing 上取得训练无关方法最高的 VBench-Long；Frame Attention 用逐头离线标定模板重建非路由块使条件 KL 降 66.3%，33B 的 MiniMax-H3 上以约 10% 精确注意力取得稀疏方法中最高 VBench、比 FlashAttention 快 5.3 倍。渲染即数据：RobotDLSS 是受 DLSS 启发的一步扩散渲染器，单 H100 达 14.5 FPS。表示与场：CovAlign 把潜变量协方差当零参数优先级准则，FID-50k 从 42.53 降到 20.22；AVF 用仿射结构参数化流匹配速度场，798 组配置下 field MSE 降 21.8% 到 33.6%。

### 1. RobotDLSS: Sim-to-Real Rendering from Reference Images

**arXiv**: [2612.14021](https://arxiv.org/abs/2612.14021) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, sim-to-real, one-step-diffusion, reference-grounded, robot-data, Allen Institute for AI | **Categories**: cs.AI, cs.CV, cs.RO | **Pages**: 24

**Authors**: Xinyu Zhang; Tobias Jülg; Naman Shah; Max Argus; Jason Lee; Winson Han; Sumeet Batra; Rohun Tripathi; Jiafei Duan; Dieter Fox

**Affiliation**: Allen Institute for AI; University of Technology Nuremberg; Stanford University; National University of Singapore

**Abstract**

> Simulation is fundamental to scaling robot learning, yet images rendered in simulation differ significantly from real images. This visual sim-to-real gap limits the use of simulated data. No standardized sim-to-real rendering technique yet exists for robotics. Existing methods generalize poorly beyond specific scenarios, have weak geometric consistency, and lack flexibility across robotics applications. We present RobotDLSS, a one-step diffusion renderer inspired by DLSS for video games. Given simulated images and a few reference real images of target scenes and objects, RobotDLSS synthesizes photorealistic, pixel-aligned video frames grounded in the references. RobotDLSS outperforms existing image-editing, video-generation, and neural-rendering methods on image quality for static and moving cameras over diverse robots, while running at 14.5 FPS on a single H100. We demonstrate two robotics applications: (i) RobotDLSS generates realistic training data. We train diffusion policy, $π_{0.5}$ and MolmoBot entirely on simulated data. They generalize to real-robot manipulation tasks and improve significantly over ray-tracing with texture-swap augmentation. (ii) RobotDLSS enables accurate evaluation of real robot policies in simulation, outperforming hand-tuned visual matching in SIMPLER. Code and models: https://allenai.github.io/RobotDLSS

**Key findings**

- **Finding**: 单张 H100 上 448×256 渲染达 14.5 FPS；静态相机 PSNR 22.03 dB 对最佳基线 19.93 dB，留出仿真上达 28.25 dB。
- **Inference**: 无扩散的参考图骨干负责几何一致性、预训练扩散头负责真实感，两者分工后 sim-to-real 渲染才可能做到实时可用。
- **Recommendation**: 要做机器人策略的 sim-to-real 迁移，可先拍少量真机照片作参考，再用该渲染器批量生成训练数据。

**Key figures**

*Framework - RobotDLSS renders simulation as realistic scenes based on a few reference images. The top row shows simulator frames of four robots and scenes, each with two reference images (small cards).*

![RobotDLSS: Sim-to-Real Rendering from Reference Images - framework](res/2612.14021_framework.png)

*Result - RobotDLSS framework. Input frames from any number of cameras and reference images are encoded into tokens; G-buffers, instance masks and camera parameters are optional inputs (dotted boxes).*

![RobotDLSS: Sim-to-Real Rendering from Reference Images - result](res/2612.14021_result.png)

**Why this ranks #1**: 把 sim-to-real 重述为「参考图条件下的渲染」，从而无需像素对齐的真实配对数据即可训练；单张 H100 上以 14.5 FPS 完成 448×256 逐帧渲染，静态相机下 PSNR 达 22.03 dB，而最佳基线只有 19.93 dB。

---

### 2. Rig Attention: Training-Free Multi-Camera Video Generation

**arXiv**: [2612.14551](https://arxiv.org/abs/2612.14551) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, multi-camera, training-free, rope-reassignment, cross-view-consistency, Hebrew University of Jerusalem | **Categories**: cs.CV | **Pages**: 22

**Authors**: Or Greenberg; Michael Green; Eran Kishon; Dan Levi; Dani Lischinski

**Affiliation**: Hebrew University of Jerusalem; GM AI Research

**Abstract**

> Text-to-video diffusion models have no notion of a multi-camera rig: separate runs from one prompt yield unrelated scenes. Training-free methods trade cross-view consistency for per-view quality: panorama methods join the views at low per-view quality under one global condition, while overlap-editing methods align only the pixels that cameras share. Shared attention across cameras, the standard training-free alternative, fails on RoPE-based video transformers: every camera uses the same positions, so a neighbour lands on top of the attending camera's frame and the views copy one another. We introduce Rig Attention (RigAttn), a training-free mechanism that makes the camera calibration an input to generation. Each camera runs its own copy of the frozen model, and its self-attention also reads the tokens of neighbouring cameras, with their RoPE positions reassigned to where their rays fall in its own frame and continued past its borders. Each view thus remains a full-resolution video with its own prompt or condition, yet the views form one scene, even when the cameras share no pixels. On such a rig, RigAttn is the only method that joins the views while staying close to the backbone's per-view quality, and it ranks first overall, both on the metrics and in a user study. On nuScenes, it has the lowest cross-view error (MEt3R 0.306) of the tested automotive generators, all trained on that dataset, with competitive fidelity. Finally, we demonstrate that the mechanism also transfers to text-to-image and text-to-audio models. Code, videos and demos are on the project page.

**Key findings**

- **Finding**: nuScenes 上 RigAttn 的 MEt3R 为 0.306，同数据训练的专用生成器为 0.398–0.488；同一骨干去掉 rig attention 时反而是最高的 0.552。
- **Inference**: 跨视角一致性来自邻机 token 的位置重排而非任何训练，说明 RoPE 位置本身足以承载相机几何先验。
- **Recommendation**: 做多相机驾驶或多视角一致性评测时，可把标定参数直接接入冻结视频模型的注意力，而不必重训或换更大的模型。

**Key figures**

*Framework - Rig Attention turns a frozen video transformer into a synchronized multi-camera generator without training: each camera’s self- attention also reads its neighbours’ keys and values, placed w*

![Rig Attention: Training-Free Multi-Camera Video Generation - framework](res/2612.14551_framework.png)

*Result - Rig Attention within a single self-attention layer. Each camera operates an independent copy of the frozen model. The reader’s queries Qr attend to the reader’s own keys and values Kr, Vr an*

![Rig Attention: Training-Free Multi-Camera Video Generation - result](res/2612.14551_result.png)

**Why this ranks #2**: 把相机标定直接变成生成的输入条件：每个相机跑一份冻结模型副本，其自注意力额外读取邻居相机的 token，并把邻居的 RoPE 位置重排到其射线在本格内的落点；在 6 个互不重叠的 60° 相机 rig 上，跨视角误差 MEt3R 降到 0.306，优于所有在 nuScenes 上训练的专用生成器（0.398–0.488）。

---

### 3. RePhase Forcing: Training-Free Long Video Generation via Temporal RoPE Rephasing

**arXiv**: [2612.15158](https://arxiv.org/abs/2612.15158) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, long-video-generation, training-free, rope-rephasing, kv-cache, Zhejiang University | **Categories**: cs.CV | **Pages**: 19

**Authors**: Taiquan Chen; Chunshi Wang; Yawei Luo

**Affiliation**: Zhejiang University

**Abstract**

> Autoregressive video diffusion enables continuous generation with a fixed-size key-value (KV) cache, yet long rollouts still suffer from identity drift and quality degradation. Recent sink-based approaches retain opening frames as persistent anchors and remap their temporal positions within a sliding window. However, retaining these frames does not ensure that they are used. At the far end of the window they are attended far less than the frames near the current chunk, and moving them closer affects each temporal Rotary Position Embedding (RoPE) band differently. We introduce RePhase Forcing, a training-free framework for selective temporal rephasing. For a given cache layout, it automatically selects bands for rephasing from frame-wise attention responses, within a range set by the temporal scale of the cache. During denoising, it shifts the encoded sink positions closer to current queries only within these selected bands, strengthening long-range anchoring while preserving relative inter-frame spacing. Requiring no parameter updates or additional KV-cache budget, RePhase Forcing improves subject consistency across minute-long and multi-minute generation while maintaining competitive motion dynamics, and achieves the highest VBench-Long Total score among training-free methods on Self Forcing. Applied without modification to Causal Forcing and LongLive, it brings consistent gains on both. Project page: https://ubinaroy.tech/RePhase-Forcing/

**Key findings**

- **Finding**: 60 秒设定下 VBench-Long Total 为 79.84（Deep Forcing 78.34）、Collapse 0.199 对 0.292、审美漂移 0.021 对 0.043；240 秒设定 Total 79.71 对 78.16。
- **Inference**: τ 取 0.2 时三个骨干都只选中 {3, 4} 两个频带，说明长视频的锚定失效主要发生在少数时间频率上，可被低成本修补。
- **Recommendation**: 复现分钟级自回归视频时，优先在推理期改写时间位置编码，而不是重新训练或加大 KV cache 预算。

**Key figures**

*Framework - Multi-minute video generation with RePhase Forcing. Top: a 240 s video generated by RePhase Forcing on Self Forcing. Middle: from the same first frame, the chair stays intact under RePhase F*

![RePhase Forcing: Training-Free Long Video Generation via Temporal RoPE Rephasing - framework](res/2612.15158_framework.png)

*Result - Where the opening frames sit for the current chunk. Self Forcing evicts the opening frames once the window rolls. Deep Forcing keeps them as a sink and realigns their temporal po- sitions, b*

![RePhase Forcing: Training-Free Long Video Generation via Temporal RoPE Rephasing - result](res/2612.15158_result.png)

**Why this ranks #3**: 指出「保留开头帧」并不等于「用上开头帧」：sink 在窗口远端被关注得少，移动它又会扰动各时间 RoPE 频带。方法按帧注意力响应自动挑选要重相位的频带，只在这些频带内把 sink 位置拉近当前查询。在 Self Forcing 上 128 个 MovieGen prompt、60 秒设定下 VBench-Long Total 达 79.84，高于最强基线 Deep Forcing 的 78.34。

---

### 4. Frame Attention: Frame-Aware Sparse Attention for Efficient Video Diffusion

**arXiv**: [2612.16349](https://arxiv.org/abs/2612.16349) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, sparse-attention, video-diffusion, template-reconstruction, inference-speedup, Massachusetts Institute of Technology | **Categories**: cs.CV | **Pages**: 17

**Authors**: Jusen Du; Yuyang Zhao; Yu Cheng; Song Han; Han Cai

**Affiliation**: Massachusetts Institute of Technology; NVIDIA; Nanyang Technological University

**Abstract**

> Sparse attention accelerates video diffusion transformers by computing softmax attention on a small subset of key blocks, but the attention on the remaining blocks is either discarded or approximated from the current queries and keys. We view attention as a mixture of regional outputs, which separates how much attention each region receives from how this attention is distributed within the region. In video models, this distribution is highly regular. Once normalized within each key frame, the spatial attention of each head follows a head-specific pattern that recurs across frames and inputs, and a per-head template calibrated offline reduces the conditional KL divergence by 66.3% relative to a uniform pattern. Building on this structure, we propose Frame Attention, which computes exact attention on routed blocks and reconstructs the remaining blocks at low cost from the calibrated templates, weighted by attention masses estimated from pooled queries and keys. We evaluate Frame Attention on Wan2.1-1.3B and LTX-Video and further scale it to the 33B-parameter MiniMax-H3. With about 10% exact attention, it generates the videos closest to those of dense attention and achieves the highest overall VBench scores among the sparse methods, while running 5.3$\times$ faster than FlashAttention and 1.7$\times$ faster end to end. Code is available at https://github.com/JusenD/FrameAttention

**Key findings**

- **Finding**: 归一化到每个关键帧后，per-head 空间模板把条件 KL 散度相对均匀模式降低 66.3%；约 10% 精确注意力预算下，32K token 时比 FlashAttention-2 快 5.3 倍，128K token 时快 9.8 倍。
- **Inference**: 视频模型里每个 head 的空间注意力跨帧、跨输入高度规律化，因此被稀疏化丢掉的那部分注意力可以被模板廉价重建。
- **Recommendation**: 压缩视频 DiT 时不要只做块级剪枝，先离线标定 per-head 模板再按注意力质量路由，通常比现有稀疏注意力更贴近稠密输出。

**Key figures**

*Framework - Overview of Frame Attention. Coarse routing selects regions for exact attention, while shared spatial templates support approxi- mate aggregation over the remaining regions. The two normaliz*

![Frame Attention: Frame-Aware Sparse Attention for Efficient Video Diffusion - framework](res/2612.16349_framework.png)

*Result - How each method treats the unselected regions, illus- trated on a synthetic attention matrix. Red regions are computed exactly, and green regions are reconstructed from templates.*

![Frame Attention: Frame-Aware Sparse Attention for Efficient Video Diffusion - result](res/2612.16349_result.png)

**Why this ranks #4**: 把注意力拆成「每个区域拿到多少权重」与「区域内怎么分布」两层，离线标定每个 head 的空间模板后，只对约 10% 的块做精确注意力、其余按注意力质量加权重建。在 Wan2.1-1.3B 上端到端生成 81 帧 480p 视频仅需 56.7 秒，比稠密注意力快 1.74 倍、比 FlashAttention-2 快 5.3 倍。

---

### 5. Decoupling Preconditioning from Prioritization: Covariance-Aligned Flow Matching for Representation Autoencoders

**arXiv**: [2612.14441](https://arxiv.org/abs/2612.14441) | **Score**: 8.3 (relevance 8 x 0.7 + quality 9 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, representation-autoencoder, flow-matching, latent-whitening, imagenet, Tohoku University | **Categories**: cs.CV, cs.LG | **Pages**: 15

**Authors**: Yifei Zhu; Mingyi Shi; Yangyang Cai; Miao Cheng; Taku Komura; Yoshifumi Kitamura

**Affiliation**: Tohoku University; University of Hong Kong; Motus AI, Tencent IEG

**Abstract**

> Representation autoencoders (RAEs) expose diffusion models to semantically rich but strongly anisotropic latents. We show that the linear shaping transforms applied to such latents act twice: they set the coordinate preconditioning the network trains under, and they set the metric that prioritizes its prediction errors. Every constant positive-definite metric preserves the population-optimal velocity field; finite models learn its metric-weighted projection, at rates set by learnability times metric weight. This yields a feature-priority criterion: weight the directions that are learnable, still wrong, and valuable after decoding. A coordinate-metric factorial on a DINOv2 RAE pipeline confirms the account--restoring only the metric inside ZCA coordinates recovers 93% of the whitening FID gap--and decoder-band probes locate decoded value almost entirely in the covariance head. These measurements motivate the latent covariance as a zero-parameter instance of the criterion--covariance-aligned flow matching (CovAlign)--which on ImageNet 256x256 with DiT-B reduces FID-50k from 42.53 to 20.22 without guidance and from 17.15 to 9.73 under per-model guidance tuning, and reaches the equal-MSE 400k quality within the first quarter of the budget.

**Key findings**

- **Finding**: DINOv2 RAE 管线中只在 ZCA 坐标内恢复度量就找回 93% 的白化 FID 差距；解码后头部 25% 波段 rFID 为 7.7、解码 top-1 为 82.1%，尾部 25% 波段 rFID 186.9、top-1 仅 0.8%。
- **Inference**: 解码价值几乎全部集中在协方差头部，把训练预算从尾部搬到头部比继续做整体白化更划算。
- **Recommendation**: 用预训练自编码器潜空间训扩散或流模型时，先做协方差对齐并检查头部波段占比，再决定是否要做全量白化。

**Key figures**

*Framework - Latent shaping couples preconditioning and prioritization. (a) A shaping transform W simultaneously sets the network’s coordinate interface and, through ∥We∥2 = e⊤(W ⊤W)e, a residual metric*

![Decoupling Preconditioning from Prioritization: Covariance-Aligned Flow Matching for Representation Autoencoders - framework](res/2612.14441_framework.png)

*Result - Quality groups by loss metric, with a substan- tial coordinate interaction. FID-10k without guidance for the complete coordinate×metric factorial under the matched 30k budget (left) and the*

![Decoupling Preconditioning from Prioritization: Covariance-Aligned Flow Matching for Representation Autoencoders - result](res/2612.14441_result.png)

**Why this ranks #5**: 指出潜空间的线性整形变换同时决定「坐标预条件」和「误差加权度量」两件事，有限模型学到的是度量加权投影，因此应按可学性加权方向。据此用潜空间协方差作零参数准则做流匹配：在 ImageNet 256×256 上用 DiT-B 把 FID-50k 从 42.53 降到 20.22（无引导）、从 17.15 降到 9.73（最优引导），且 100k 步检查点已超过等 MSE 训练 400k 步的终点。

---

### 6. Algebraic Velocity Fields: Structured Neural Parameterizations for Flow Matching

**arXiv**: [2612.17207](https://arxiv.org/abs/2612.17207) | **Score**: 8.3 (relevance 8 x 0.7 + quality 9 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, flow-matching, structured-prediction, lean-formalization, speech-denoising, Indian Institute of Technology Kanpur | **Categories**: cs.AI, cs.LG | **Pages**: 112

**Authors**: Adhiraj Banerjee

**Affiliation**: Indian Institute of Technology Kanpur

**Abstract**

> We introduce \emph{Algebraic Velocity Fields} (AVF), structured neural predictors that replace direct velocity prediction with explicit additive and multiplicative interactions in flow matching. We develop learned and gated affine residuals (LearnedAffine, GatedAffine), observation- and state-mediated affine predictors (ObsAffine, StateAffine, DualAffine), and an endpoint-safe path-derived predictor (PathAffine). AVF retains the probability path and aggregate regression objective while exposing velocity allocation and numerical integration. We derive sharp conditional-risk and transport bounds, learning-geometry identities and allocation-dependent solver guarantees. The mathematical results underlying all eight principal claims are machine-checked in Lean~4, with 323 audited theorem declarations and no nonstandard axioms. Analytical screening and 798 trained configurations, with three seeds per recipe, establish their utility in generative transport, nine controlled corruption mechanisms, natural-image restoration and speech denoising. LearnedAffine reduces field MSE by 21.8--33.6\% across four generative laws and improves image PSNR in all 54 matched four-NFE comparisons. DualAffine improves conditional field accuracy in 25/27 comparisons. In a Gaussian witness, geometry-aligned AVF achieves lower field MSE than both unrestricted and contrast-certified direct predictors. In speech denoising, DualAffine and O-terminal improve SI-SDR, PESQ, STOI, DNSMOS OVRL and WER over the matched direct predictor in all six dataset--seed comparisons at four Euler NFE. PathAffine improves exponential integration in controlled restoration. These results motivate structured velocity prediction as a design principle for flow matching.

**Key findings**

- **Finding**: LearnedAffine 在四种生成律上把场 MSE 降低 21.8–33.6%，并在全部 54 组四 NFE 对比中提升图像 PSNR；DualAffine 在 27 组对比中的 25 组上条件场精度更优。
- **Inference**: 速度场的可分配性本身就是可被形式化验证的设计变量，说明流匹配的预测器结构仍有大量改进空间没有被用上。
- **Recommendation**: 试加性或门控仿射残差时，可直接复用论文的 Lean 验证与 798 配置基线，判定收益究竟来自结构还是调参。

**Key figures**

*Framework - Pointwise bounded-branch excess risk (velocity normalized by fit-split RMS). Left: joint branch norm B = 1. Right: B/*

![Algebraic Velocity Fields: Structured Neural Parameterizations for Flow Matching - framework](res/2612.17207_framework.png)

*Result - Held-out normalized population-field MSE for all 19 formulations with condition-only polynomial heads (left) and fixed random SiLU features (right). Values below 10−5 are visually floored. T*

![Algebraic Velocity Fields: Structured Neural Parameterizations for Flow Matching - result](res/2612.17207_result.png)

**Why this ranks #6**: 把流匹配里的直接速度回归换成显式加性与乘性交互的结构化预测器，并给出条件风险与传输界；支撑全部八条主结论的数学结果在 Lean 4 中机器验证，含 323 条定理声明且无非标准公理。798 个训练配置（每配方三个随机种子）下 LearnedAffine 在四种生成律上把场 MSE 降低 21.8–33.6%，并在全部 54 组四 NFE 对比中提升图像 PSNR。

---

## AIGC 编辑（指令编辑 / 修补 / 个性化） · `aigc_editing` (3 papers)

3 篇都在解「编辑到第 N 轮还不崩」。ForceEdit 用 Debiased Self-Forcing 在 1.5 GPU 小时内训出 rank-16 LoRA，Progressive Anchor Blending 用常量内存锚点，把多轮编辑扩到 1,000 轮，并零样本迁移到 Wan2.2-5B 与 LTX-2.5 22B 的 3D 视频编辑。Code as Pixels 在中间步解码一步干净潜变量交给 coding agent 在像素空间改写再重编码去噪，文本生成在七个基准中六个开源 SOTA，三轮内让冻结模型实现无漂移多轮编辑。文字幻觉：HalluciText 系统研究扩散修复中的文字幻觉，提出 OCR 置信度加权的 CW-CFG 与 VLM 引导的 V-TTG 两项免训练干预，文本识别 F1 最高提升 4.42 点。

### 7. HalluciText: Mitigating Text Hallucinations in Diffusion-Based Image Restoration

**arXiv**: [2612.12446](https://arxiv.org/abs/2612.12446) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-visual, text-restoration, ocr-confidence, training-free, classifier-free-guidance, AIC-Toronto | **Categories**: cs.AI, cs.CV | **Pages**: 30

**Authors**: Zhiming Hu; Angela Ye; Ran Zhang; Tristan Ty Aumentado-Armstrong; Samrudhdhi B. Rangrej; Faraz Ali; Dong Huo; Konstantinos Derpanis; Alex Levinshtein; Iqbal Mohomed

**Affiliation**: AIC-Toronto, Samsung Electronics; University of Toronto; Vector Institute; York University

**Abstract**

> Diffusion-based image restoration models produce visually compelling results but systematically hallucinate text, generating characters that appear sharp and legible yet are factually incorrect. As text fidelity emerges as a key requirement for real-world image restoration, this failure mode poses a fundamental barrier to wide deployments of diffusion-based models: a model that replaces degraded-but-faithful text with sharp-but-wrong text misleads users and erodes trust. Recent text-aware models mitigate this by feeding text extracted from intermediate outputs or low-resolution (LR) images into the prompt, but they provide no mechanism to detect or correct the hallucinations that still commonly arise. In this work, we present a systematic study on how to improve text restoration during denoising, demonstrating that standard global conditioning alone is inadequate and that optical character recognition (OCR) confidence scores reliably predict word-level correctness. Grounded in these findings, we propose HalluciText, a training-free framework consisting of two complementary interventions: (i) Confidence-Weighted Classifier-Free Guidance (CW-CFG), which concentrates guidance energy on text regions weighted by OCR confidence to improve text recall; and (ii) VLM-Guided Test-Time Guidance (V-TTG), which leverages a vision-language model (VLM) to identify hallucinated regions and corrects them towards a faithful reference, improving text precision. Both operate solely on the noise prediction or latent representation, making them agnostic to the diffusion backbone and text spotting model. We demonstrate the effectiveness of HalluciText on state-of-the-art (SOTA) text-aware models, achieving up to 4.42 points of improvement in end-to-end text recognition F1 on several datasets without degrading image quality.

**Key findings**

- **Finding**: Real-Text 上 UniT 的 OCR-F1 从 53.74 升到 57.11，TeReDiff 从 48.30 升到 52.72（+4.42）；SA-Text-Test 上 TeReDiff 从 26.58 升到 30.22，精度涨幅达 +13.18 与 +17.07。
- **Inference**: 收益主要来自精度而非召回，说明该方法的价值在于把被 VLM 判为幻觉的文字替换成忠实内容，而不是生成更多字形。
- **Recommendation**: 复原含文字的历史图像时，先用 OCR 置信度圈定可信区域，再用 VLM 只改写被标记为幻觉的区域，可避免全局条件下的文字乱造。

**Key figures**

*Framework - Comparing our HalluciText and UniT [1]. Our method faithfully restores all forms of text hallucination, accurately recovering partially (“Mascarello”) or entirely (“IVECO”) corrupted text wh*

![HalluciText: Mitigating Text Hallucinations in Diffusion-Based Image Restoration - framework](res/2612.12446_framework.png)

*Result - Motivation for CW-CFG. (a) Though stronger VLMs with UniT consistently improve results, even using ground-truth (GT) text remains suboptimal. (b) Low global guidance under-recovers text, but*

![HalluciText: Mitigating Text Hallucinations in Diffusion-Based Image Restoration - result](res/2612.12446_result.png)

**Why this ranks #7**: 系统研究扩散式图像复原里的文字幻觉：OCR 置信度可可靠预测词级正确性，全局条件不足。据此提出免训练的两件套——按 OCR 置信度加权引导的 CW-CFG，以及由 VLM 定位幻觉区域并纠正的 V-TTG。在 Real-Text 上把 UniT 的 OCR-F1 从 53.74 提到 57.11，把 TeReDiff 从 48.30 提到 52.72（+4.42）。

---

### 8. ForceEdit: Scaling Multi-Turn Image Editing to 1,000 Turns

**arXiv**: [2612.16323](https://arxiv.org/abs/2612.16323) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-visual, multi-turn-editing, few-step-editor, lora, constant-memory, University at Albany | **Categories**: cs.CV, cs.GR, cs.LG, cs.MM | **Pages**: 45

**Authors**: Chia-Ming Lee; Ming-Ching Chang; Xin Li; Yu-Lun Liu; Chih-Chung Hsu

**Affiliation**: University at Albany, SUNY; National Yang Ming Chiao Tung University

**Abstract**

> Few-step rectified-flow editors face a sharp stability-plasticity dilemma in multi-turn editing: chaining edits under pixel-space re-encoding compounds reconstruction and guidance drift until scenes collapse, whereas pinning every turn to the source preserves backgrounds only by reverting deletions and stalling global edits. We separate these failures into operator-level error accumulation and a state-level transport conflict, and introduce ForceEdit to address each independently. At the operator level, Debiased Self-Forcing (DSF) subtracts uniform teacher bias over unedited tokens on pixel-space self-rollouts, training a mergeable rank-16 LoRA in <1.5 GPU-hours without paired targets. At the state level, Progressive Anchor Blending (PAB) replaces growing caches with one constant-memory anchor that steers unedited flow trajectories, commits verified local edits via a guarded mask, and resets on global shifts. Across 11 open-weight editors (four families), ForceEdit outperforms filtering, rollout-tuned, KV-cached, and sparse-token baselines at flat cost, scaling preserve-heavy and consecutive active editing to 1,000 turns, composing orthogonally with sparse acceleration, and transferring zero-shot to 3D video editing (Wan2.2-5B, LTX-2.5 22B) through 100 active turns.

**Key findings**

- **Finding**: rank-16 LoRA 在不到 1.5 GPU 小时内训完且无需成对目标；跨 11 个开源编辑器（4 个架构家族）与 3D 视频零样本迁移（Wan2.2-5B、LTX-2.5 22B，共 100 轮主动编辑）均有效。
- **Inference**: 先前工作的 KV 缓存方案在 8–16 轮就会饱和，而单锚点加双参考迟滞把成本压成 O(1)，长程稳定性因此不再依赖显存增长。
- **Recommendation**: 要在少步编辑器上做长链编辑，优先改成单锚点常量内存方案，LoRA 微调只用来压制算子级漂移。

**Key figures**

*Framework - Scaling multi-turn image editing across long horizons. (a) Standard sequential editing compounds re-encoding and color bias*

![ForceEdit: Scaling Multi-Turn Image Editing to 1,000 Turns - framework](res/2612.16323_framework.png)

*Result - Overview of ForceEdit. Blue marks parameter-free operations and anchor zones; red and amber mark student and critic*

![ForceEdit: Scaling Multi-Turn Image Editing to 1,000 Turns - result](res/2612.16323_result.png)

**Why this ranks #8**: 把多轮编辑的崩坏拆成算子级误差累积与状态级运输冲突两部分分别处理：DSF 在像素空间自滚动上减去教师偏置，训出可合并的 rank-16 LoRA（不到 1.5 GPU 小时、无需成对目标）；PAB 用单张常量内存锚点替代不断增长的 KV 缓存。在 11 个开源编辑器、4 个架构家族上把保真编辑与连续主动编辑都推到 1,000 轮。

---

### 9. Code as Pixels: Language Model Programs for Better Image Diffusion

**arXiv**: [2612.17346](https://arxiv.org/abs/2612.17346) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-visual, training-free, program-synthesis, layout-control, test-time-scaling, USC Physical Superintelligence Lab | **Categories**: cs.CV | **Pages**: 25

**Authors**: Hongyang Du; Yunfei Xie; Cheng Wan; Xiaoyan Cong; Shihang Gui; Shitian Zhao; Vitor Guizilini; Chen Wei; Junjie Ye; Yue Wang

**Affiliation**: USC Physical Superintelligence Lab; Brown University; Rice University; Cornell University; Toyota Research Institute

**Abstract**

> Traditional computer graphics separates building a scene's layout and geometry from rendering it into pixels. By contrast, diffusion and flow-matching models dominate image generation and editing, yet struggle with text, layout, and structure. Natural language prompts cannot specify exact glyphs, counts, or spatial coordinates. Prior work steers generation in latent space via inversion, velocity editing, or attention manipulation, yet entangled latent representations remain hard to control. We argue that precise control belongs instead in explicit pixel space, and introduce Code as Pixels, a training-free framework that guides image diffusion with language model programs. At an intermediate step, we decode the one-step clean latent estimate for a coding agent to inspect and edit pixels, then re-encode and denoise only the modified region. In single-round text-to-image generation, Code as Pixels sets open-source state of the art on six of seven benchmarks, surpassing Qwen-Image and Nano-Banana-Pro overall. Within three refinement rounds, it enables frozen text-to-image models to perform single-turn and drift-free multi-turn editing without fine-tuning, surpassing Nano-Banana-2 and GPT-Image-2. Scaling test-time compute further lifts frozen MiniMax-H3-Image past proprietary Nano-Banana-3. Code as Pixels thus pairs deterministic code for precise control with diffusion for realistic generation and editing.

**Key findings**

- **Finding**: 单轮文本生成把 Qwen-Image 的七基准均值从 69.9 抬到 79.9，高于 Nano-Banana-Pro 的 76.4、接近 GPT-Image-2 的 81.3；RISEBench++ 上开源模型普遍低于 14%，本方法单轮 42.0%、扩展后 42.5%。
- **Inference**: 多步因果、物理与算术推理在潜空间里难以被指令条件捕捉，交给 Python 计算后精度明显提升，说明瓶颈在状态推理而非渲染。
- **Recommendation**: 需要精确字形、计数或坐标的编辑任务，可先用代码算好结构再局部重绘，不必换更大或更强的扩散模型。

**Key figures**

*Framework - Code as Pixels pairs pixel-space Python edits with frozen diffusion denoising. Left and middle, a vision-language agent*

![Code as Pixels: Language Model Programs for Better Image Diffusion - framework](res/2612.17346_framework.png)

*Result - Language-model interfaces for image synthesis. (a)*

![Code as Pixels: Language Model Programs for Better Image Diffusion - result](res/2612.17346_result.png)

**Why this ranks #9**: 把精确控制搬回像素空间：中间步解码出干净潜变量估计交给编码智能体用 Python 直接改像素，再重编码并只对被改区域去噪。免训练即可把 Qwen-Image 的七基准均值从 69.9 提到 79.9（超过 Nano-Banana-Pro 的 76.4）；在 20 模型 GEditBench v2 竞技场上把冻结的 MiniMax-H3-Image 推到 1109.6 Elo，测试时扩展再加 24.5 Elo 达 1134.1。

---

## 面向视觉生成的 RL 与奖励模型 · `aigc_rl` (6 papers)

6 篇都在改「奖励怎么算才不作弊」。Imago 用紧凑 MLLM 的零样本概率加权评分 ProbScore 取代偏好奖励（实测偏好奖励会 reward hacking），RL 后 T2I-CompBench 77.07 升到 82.11，而 HPSv3 反而降到 75.60。评测器本身：VideoPRM 用顺序置换与单分编辑实验证明串行 rubric 打分存在顺序依赖（86.2% 视频顺序漂移），改并行分支后吞吐 1.711 提到 2.915 videos/s。多 agent 与端侧：HoloCode 用多 agent 生成 image-to-3D 场景并以 GRPO 奖励优化代码生成 agent；DreamLite2 的 0.39B 混合 DiT 统一端上生成与指令编辑，iPhone 17 Pro 上 4 步出 1024×1024 不到 3 秒。免标注奖励：Hybrid3D-RL 用隐式潜奖励模型 I-LRM 与 HRPO 混合偏好优化做 VoxSet 3D 后训练；MIDS 用检索增强噪声提议与细节敏感奖励做扩散 test-time scaling，GenEval 相对 vanilla 提升 17.2% 与 22.0%。

### 10. HoloCode: A Code-Centric Multi-Agent Framework for Image-to-3D Scene Generation

**arXiv**: [2612.11499](https://arxiv.org/abs/2612.11499) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_rl` | **Tags**: AIGC-visual, multi-agent, blender-python, grpo, image-to-3d, National University of Singapore | **Categories**: cs.CV | **Pages**: 30

**Authors**: Hanlin Chen; Chung-Ching Lin; Yuyang Zhao; Dongyue Lu; Zhengyuan Yang; Xiaofei Wang; Kevin Lin; Zhendong Wang; Yu Yang; Lijuan Wang

**Affiliation**: National University of Singapore; Microsoft

**Abstract**

> Image-to-3D scene generation must recover both object geometry and plausible spatial relations. A common diffusion-based pipeline, exemplified by SAM 3D, generates each object separately and assembles the results. This preserves local details, but the lack of strong scene-level constraints often causes floating objects, interpenetrations, missing contacts, or implausible relative scales. Inspired by human designers who plan a layout before placing assets, we introduce HoloCode, a code-centric multi-agent framework. Given a single image and 2D localization cues, a vision-language model (VLM)-based Arranger Agent predicts executable Blender Python layout code with object identities and 3D transforms. A Modeler Agent binds each object to geometry through asset retrieval or image-to-3D object generation, and a Refiner Agent renders the scene and edits the code from visual feedback. The code representation exposes object names, positions, rotations, and scales, making generated scenes editable and interpretable. We train the code-generating agents using Blender Python datasets built from SAGE and 3D-FRONT, then further optimize them with GRPO rewards for executability and spatial alignment. Experiments in in-domain and cross-domain settings show that HoloCode improves scene-level plausibility while preserving object fidelity. Project page is available at https://holocode3d.github.io/ .

**Key findings**

- **Finding**: SAGE 上 0.490 mIoU、53.86% Acc@0.50，3D-FRONT 上 0.733 mIoU、84.03% Acc@0.50；相比 VIGA 的 0.318/0.524/0.251 mIoU 全面提升，评测覆盖 4,000 张 SAGE、1,000 张 3D-FRONT 与 500 张域外样本。
- **Inference**: 逐物体优化的 3D 生成缺乏场景级约束，代码表示显式暴露物体名、位姿与尺度，使漂浮、穿模和比例失真能被奖励函数直接惩罚。
- **Recommendation**: 做图像到 3D 场景时，先让模型输出可执行的布局代码再逐个生成几何，比一次性优化所有物体更容易得到合理空间关系。

**Key figures**

*Framework - HoloCode generates 3D scenes from an image by predicting executable, object-centric Blender Python code. Each create command imports a mesh asset and sets its 3D transforms; colored markers*

![HoloCode: A Code-Centric Multi-Agent Framework for Image-to-3D Scene Generation - framework](res/2612.11499_framework.png)

*Result - Object-wise SAM 3D optimization can yield floating objects and interpenetrations after assembly. HoloCode reasons over all objects in a shared layout, reducing such spatial conflicts. reward*

![HoloCode: A Code-Centric Multi-Agent Framework for Image-to-3D Scene Generation - result](res/2612.11499_result.png)

**Why this ranks #10**: 先像人类设计师那样用代码规划布局再摆资产：VLM 的 Arranger Agent 输出可执行 Blender Python 布局代码，Modeler Agent 绑定几何、Refiner Agent 依视觉反馈改码，并用 GRPO 奖励优化可执行性与空间对齐。3D 布局上 SAGE 取得 0.490 mIoU、3D-FRONT 取得 0.733 mIoU（Acc@0.50 达 84.03%），优于逐物体生成基线。

---

### 11. DreamLite2: Efficient On-Device Image Generation and Editing with Hybrid Diffusion Transformer

**arXiv**: [2612.12225](https://arxiv.org/abs/2612.12225) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_rl` | **Tags**: AIGC-visual, on-device, hybrid-attention, reward-feedback-learning, step-distillation, ByteDance | **Categories**: cs.CV | **Pages**: 24

**Authors**: Haoxiang Rao; Kailai Feng; Yuxiang Wei; Bo Chen; Yang Pan; Wei Zhou; Chun Liu; Xiaoming Li; Fang Zhao; Caifeng Shan; Jagmohan Chauhan; Yuan Gao

**Affiliation**: ByteDance; Nanjing University; University College London

**Abstract**

> Despite recent progress in on-device image generation, supporting diverse generation and editing tasks while maintaining high visual quality remains challenging. We introduce DreamLite2, a compact Diffusion Transformer (DiT) that unifies text-to-image generation with instruction-guided single- and multi-image editing on mobile devices. DreamLite2 features a 0.39B-parameter hybrid DiT backbone that combines linear and full attention to balance computational efficiency and visual modeling capacity. A lightweight module further downsamples VAE latents to reduce per-step computation, yielding an overall spatial downsampling factor of $32\times$ relative to the input image. For training, we first adopt progressive omni pretraining followed by supervised fine-tuning to establish complementary generation and editing capabilities. Task-specific post-training then refines a generation expert through on-policy distillation (OPD) from a strong server-side teacher and an editing expert through reinforcement learning. Their complementary capabilities are consolidated into a unified compact model through task-routed multi-teacher OPD. Finally, a two-stage step-distillation pipeline enables four-step, $1024 \times 1024$ image generation and editing in under 3 seconds on an iPhone 17 Pro. Experiments show that DreamLite2 outperforms existing on-device models, delivering high-quality, versatile image generation and editing under mobile resource constraints.

**Key findings**

- **Finding**: 0.39B 参数、整体 32× 空间下采样，4 步 1024×1024 生成与编辑在 iPhone 17 Pro 上耗时不到 3 秒；编辑专家用 ReFL 奖励反馈学习，奖励阈值 b=2.5 以抑制 reward hacking。
- **Inference**: 把编辑能力交给奖励反馈、把生成能力交给服务器端教师的 OPD 再合并成单模型，比单纯扩参数更能压住手机端延迟。
- **Recommendation**: 做端侧图像编辑时，可复用「奖励反馈专家 + 任务路由 OPD + 两级步数蒸馏」这条配方，而不是直接蒸馏一个端到端多任务模型。

**Key figures**

*Framework - Image generation and editing with DreamLite2, our 0.39B-parameter unified Diffusion Transformer. The left panel demonstrates interactive, instruction-guided multi-image editing at 1024px dire*

![DreamLite2: Efficient On-Device Image Generation and Editing with Hybrid Diffusion Transformer - framework](res/2612.12225_framework.png)

*Result - Overview of DreamLite2. (a) Example inputs for text-to-image generation, single-image editing, and multi-image editing. (b) DiT block with source-aware 3D-RoPE that encodes image-source ident*

![DreamLite2: Efficient On-Device Image Generation and Editing with Hybrid Diffusion Transformer - result](res/2612.12225_result.png)

**Why this ranks #11**: 在手机上同时做生成与编辑：0.39B 混合 DiT（线性加全注意力）叠一个轻量模块下采样 VAE 潜变量，整体相对输入下采样 32×；编辑分支用冻结 EditReward 做奖励反馈学习（阈值 2.5），再经任务路由多教师 OPD 合并成单模型，最后两级步数蒸馏让 4 步 1024×1024 的生成与编辑在 iPhone 17 Pro 上不到 3 秒完成。

---

### 12. Hybrid3D-RL: Hybrid-Space Reinforcement Learning for High-Fidelity 3D Generation

**arXiv**: [2612.12430](https://arxiv.org/abs/2612.12430) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_rl` | **Tags**: AIGC-visual, 3d-generation, latent-reward-model, preference-optimization, voxset, Peking University | **Categories**: cs.CV | **Pages**: 17

**Authors**: Jiaye Fu; Youtian Lin; Shuang Wu; Jiachen Qian; Siwei Ma; Feihu Zhang; Jiaqi Zhang; Yao Yao

**Affiliation**: Peking University; Envision AI; Nanjing University; The University of Hong Kong

**Abstract**

> Reinforcement-learning post-training has become a standard approach for improving image and video generation, yet its extension to high-fidelity 3D generation remains challenging. Reward signals computed only from rendered images cannot fully characterize geometric quality, while direct supervision with explicit 3D metrics is ill-posed for single-image generation because unobserved regions have no uniquely determined geometry. We introduce Hybrid3D-RL, a hybrid-space post-training framework for VoxSet-based 3D generation. Its first component, the Implicit Latent Reward Model (I-LRM), reuses the geometric prior of a pre-trained generator to assess mesh quality directly from latent representations. We train this model without human annotation using preference pairs constructed through multi-granularity VAE re-encoding. Its second component, HRPO (Hybrid-space Ranking Preference Optimization), separates online rollout from reward evaluation in a modular training pipeline. HRPO combines an explicit appearance reward measured from a camera-corrected rendering with the implicit latent reward, and optimizes stochastic flow trajectories using relative advantages and reference-policy regularization. Experiments demonstrate reliable latent quality discrimination and consistent improvements in image-to-3D generation across quantitative and qualitative evaluations.

**Key findings**

- **Finding**: I-LRM 在 1,000 对留出偏好对上的整体成对排序准确率 88.12%（低噪声段 96.80%、高噪声段 73.40%），去掉 ℓ2 奖励正则后降到 81.18%；90 张测试图上 Uni3D 0.3657→0.3730、OpenShape 0.2275→0.2348、ULIP-2 0.2865→0.2920。
- **Inference**: 渲染图奖励与潜空间几何奖励互补——只用显式奖励时 ULIP-2 停在 0.2865 不升反降，只有两者合并才三项同时走高。
- **Recommendation**: 图像到 3D 的后训练可直接照搬「潜空间隐式奖励 + 显式渲染奖励」的组合，并按噪声段分别监控奖励模型的判别可靠性。

**Key figures**

*Framework - We introduce Hybrid3D-RL, a hybrid-space reinforcement-learning framework for higher-quality 3D generation.*

![Hybrid3D-RL: Hybrid-Space Reinforcement Learning for High-Fidelity 3D Generation - framework](res/2612.12430_framework.png)

*Result - Mesh quality comparison data. (a) Automated construction pipeline. (b) Representative preference pairs.*

![Hybrid3D-RL: Hybrid-Space Reinforcement Learning for High-Fidelity 3D Generation - result](res/2612.12430_result.png)

**Why this ranks #12**: 针对 3D 生成只有渲染图奖励、无法刻画几何质量这一点，把显式图像空间奖励与隐式潜空间奖励合起来做后训练：I-LRM 复用预训练生成器的几何先验、直接从潜表示判网格质量，在 1,000 对留出偏好对上成对排序准确率 88.12%；HRPO 用混合奖励优化流轨迹后，Uni3D、OpenShape、ULIP-2 三项对齐指标全面超过 TRELLIS.2 等基线。

---

### 13. Revisiting the Necessity of Serial Rubric Evaluation for Generative Video Reward Models

**arXiv**: [2612.12565](https://arxiv.org/abs/2612.12565) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_rl` | **Tags**: AIGC-visual, video-reward-model, rubric-parallelism, grpo, serving-throughput, Sun Yat-sen University | **Categories**: cs.CV | **Pages**: 15

**Authors**: Yuan-Ming Li; Xinyu Li; Yu-Ming Tang; Zehan Wang; Bowen Ping; Wei-Jin Huang; Kun-Yu Lin; Wei-Shi Zheng

**Affiliation**: Sun Yat-sen University; DeepCybo; Zhejiang University; Xi'an Jiaotong University; Nanyang Technological University

**Abstract**

> Rather than proposing a new method, this paper revisits a basic design choice in generative video reward modeling: must multiple {evaluation rubrics} be reasoned about and scored serially within a single autoregressive chain? In human evaluation, annotators draw on shared visual evidence in the video while scoring each rubric independently, rather than conditioning one rubric's score on another's. Using a controlled testbed, we probe serial dependence via order permutations, single-score edits in the model's own rollouts, and matched structured-CoT fixed- versus all-order training. We find that reordering rubrics alters predictions; editing an earlier score shifts later judgments under free decoding; and even training across all rubric orders fails to remove. These findings motivate sharing perceptual evidence and parameters while isolating generated reasoning histories. We operationalize this principle through Parallel Rubric Reasoning as VideoPRR, which gives each rubric an isolated branch atop one shared model, trained via rubric-isolated SFT and joint group-relative policy optimization, and served with shared visual encoding and prefix KV reuse. Extensive experiments show that VideoPRR outperforms its serial baseline, surpasses all open-weight video reward models on in-domain and out-of-domain benchmarks, and delivers higher serving throughput. Code and model will be available at https://github.com/Lyman-Smoker/VideoPRR.

**Key findings**

- **Finding**: 500 个 VideoScore-Bench-v2 测试视频上六个 rubric 顺序的 OrderRange 在视觉/对齐/物理三项为 0.44/0.69/0.74，86.2% 的视频至少一项漂移；答案级 V→P 干预 Δ 为 +2.13，视觉答案置 1 时物理正确率从 42.4 掉到 20.2。
- **Inference**: 即使把训练改成覆盖全部六种顺序（R-MIX），跨顺序漂移反而从 0.607 恶化到 1.039，说明串行 CoT 的耦合不是训练数据顺序造成的。
- **Recommendation**: 自建多维度视频奖励模型时，应共享视觉编码与参数、但给每个 rubric 独立的推理分支，不要让所有评分共用一条自回归链。

**Key figures**

*Framework - Serial versus Parallel Rubric Reasoning. Left: Serial evaluation lets later rubrics read earlier generated rationales and scores, so an early error can carry over to a later rubric. Right: V*

![Revisiting the Necessity of Serial Rubric Evaluation for Generative Video Reward Models - framework](res/2612.12565_framework.png)

*Result - Diagnostic probes for serial rubric reasoning (Sec. 3.2). (a) Order Permutation holds the video, prompt, and rubric definitions fixed while permuting the requested order (e.g., VAP →AVP) to*

![Revisiting the Necessity of Serial Rubric Evaluation for Generative Video Reward Models - result](res/2612.12565_result.png)

**Why this ranks #13**: 用受控实验证明生成式视频奖励模型不必串行地推演多个 rubric：只改 rubric 顺序就会改分（500 个测试视频中 86.2% 至少一个 rubric 漂移），改掉前一个分数会带偏后一个（答案级 V→P 干预 Δ=+2.13，把视觉答案置 1 会让物理正确率从 42.4 掉到 20.2）。VideoPRR 用共享视觉编码加隔离推理分支实现，吞吐从 1.711 提到 2.915 videos/s。

---

### 14. Diffusion Test-Time Scaling via Memory-Induced Sampling and Detail-Sensitive Reward

**arXiv**: [2612.14244](https://arxiv.org/abs/2612.14244) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_rl` | **Tags**: AIGC-visual, test-time-scaling, reward-guided-search, noise-memory, detail-sensitive-reward, South China University of Technology | **Categories**: cs.CV | **Pages**: 9

**Authors**: Yining Huang; Jinglin Liang; Chao Yin; Shuangping Huang

**Affiliation**: South China University of Technology; Zhuzhou CRRC Times Electric Co., Ltd.; Pazhou Laboratory

**Abstract**

> Recently, test-time scaling (TTS) has emerged as a promising paradigm for enhancing pretrained diffusion models at inference time. However, diffusion TTS methods face two key limitations. First, existing methods often rely on standard Gaussian sampling, which uses the same prompt-agnostic proposal for all inputs. Since high-reward noises are sparse and prompt-dependent, such a proposal inefficiently covers promising regions under a limited inference budget. Second, the reward feedback used by existing methods is often dominated by global visual factors, reducing its sensitivity to fine-grained image details. To address these limitations, we propose Memory-Induced Scaling with Detail-Sensitive Feedback (MIDS), a diffusion TTS framework with two core innovations: Retrieval-Augmented Noise Proposal (RANP) and Detail-Sensitive Reward Evaluation (DSRE). RANP builds a prompt-conditioned Gaussian mixture model (GMM) from retrieved historical noises to improve the efficiency of high-reward noise search, while DSRE emphasizes detail-sensitive regions for more reliable candidate evaluation. Experiments on GenEval and T2I-CompBench with FLUX-1.dev and Stable Diffusion v3 show that MIDS consistently outperforms strong diffusion TTS baselines under matched inference budgets, improving GenEval over vanilla sampling by 17.2%/22.0% and over the strongest TTS baseline by 6.0%/5.5% on FLUX/SDv3 respectively.

**Key findings**

- **Finding**: 相同推理预算下 GenEval 分数在 FLUX 上从 0.7206 提到 0.7638、SDv3 上从 0.7126 提到 0.7519，相对最强基线 Feynman-Kac 提升 6.0% 与 5.5%；噪声记忆离线取自 4,200 条 T2I-CompBench 训练 prompt，默认以 ImageReward 作候选打分器。
- **Inference**: 高奖励噪声能在语义相近的 prompt 改写间迁移，说明噪声本身携带可复用的构图与细节信息，比盲目扩大采样数更省预算。
- **Recommendation**: 做扩散测试时扩展时，先离线建高奖励噪声记忆并按 prompt 检索构造提案分布，再把奖励权重挪到细节敏感区域。

**Key figures**

*Framework - Limited reward sensitivity to prompt-relevant details. The right images contain better foreground details but obtain lower IR scores, suggesting that background or style factors can dominate*

![Diffusion Test-Time Scaling via Memory-Induced Sampling and Detail-Sensitive Reward - framework](res/2612.14244_framework.png)

*Result - Preliminary study on transferable high-reward noises. Conditional GMM sampling constructed from retrieved high- reward noises consistently outperforms random Gaussian sam- pling on the exact*

![Diffusion Test-Time Scaling via Memory-Induced Sampling and Detail-Sensitive Reward - result](res/2612.14244_result.png)

**Why this ranks #14**: 指出扩散测试时扩展的两处浪费：标准高斯提案对所有 prompt 都一样，而奖励又常被全局观感主导、对细节不敏感。MIDS 用 4,200 条 T2I-CompBench 训练 prompt 离线建噪声记忆，检索高奖励噪声构成 prompt 条件高斯混合提案，再以细节敏感奖励打分。GenEval 上 FLUX 从 0.7206 提到 0.7638、SDv3 从 0.7126 提到 0.7519，并能用约 25% 推理预算追平 Feynman-Kac。

---

### 15. Unlocking Compositional Visual Generation via Reinforcement Learning

**arXiv**: [2612.16496](https://arxiv.org/abs/2612.16496) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_rl` | **Tags**: AIGC-visual, online-rl, compositional-generation, mllm-reward, prompt-corpus, Georgia Tech | **Categories**: cs.AI, cs.CV, cs.LG | **Pages**: 59

**Authors**: Jialuo Li; Chieh-Yun Chen; Jiannan Huang; Min Shi; Fengzhe Zhou; Humphrey Shi

**Affiliation**: Georgia Tech

**Abstract**

> We introduce Imago, an online reinforcement learning (RL) post-training recipe for compositional text-to-image (T2I) generation. While online RL can unlock latent compositional capability in pretrained T2I models, prior work centers on policy objectives and leaves evaluation, rewards, prompt corpora, and rollout sampling insufficiently explored. We first audit existing benchmarks and aesthetic metrics to build a length-stratified evaluation suite with an independent visual-appeal metric. Under this controlled protocol, preference-trained rewards may induce reward hacking; what works instead is zero-shot probability-weighted scoring (ProbScore) from a compact multimodal LLM (MLLM), which outperforms preference-trained and prompt-likelihood rewards without requiring larger backbones. Treating the prompt corpus as the RL environment, we construct scene-graph-controlled corpora and show that a two-stage short-to-long curriculum outperforms single-stage training and naive mixing. To improve rollout efficiency and diversity, we combine prefix-sharing tree sampling with training-free feature modulation and velocity norm regularization, cutting compute and gradient variance while raising accuracy. Collectively, applying this recipe yields Imago-2B, -4B, -6B, and -8B without sacrificing visual appeal, establishing open-source state-of-the-art results at 6B and 8B while closely approaching Nano-Banana~2. We release our code, prompt corpora, evaluation infrastructure, and model weights as an open recipe for T2I RL post-training.

**Key findings**

- **Finding**: 用 ProbScore 奖励微调 FLUX.2-Klein-Base-4B 后 T2I-CompBench 由 77.07 升至 82.11、SpatialGenEval 由 71.63 升至 77.68、Arena-T2I-Hard 由 88.80 升至 91.62；而 HPSv3 奖励把 T2I-CompBench 压到 75.60，低于未做 RL 的基线。
- **Inference**: 奖励与评测基准的相关性会直接传导成训练结果，偏好训练过的奖励在 26 个 T2I 模型上跟不住组合性基准，因而在 RL 中被 hack。
- **Recommendation**: 选 RL 奖励前先在多模型上测它与目标基准的相关性，并优先考虑零样本概率加权打分这类无需偏好数据的奖励。

**Key figures**

*Framework - Compositional score versus release date across open-source and proprietary T2I models. Circle area reflects parameter count, stars mark proprietary models, and blue arrows show Imago RL gain*

![Unlocking Compositional Visual Generation via Reinforcement Learning - framework](res/2612.16496_framework.png)

*Result - Anatomy of online RL for T2I generation. An online RL loop comprises four core components: the training corpus (Sec. 5), rollout sampling (Sec. 6), the reward signal (Sec. 4), and the RL obj*

![Unlocking Compositional Visual Generation via Reinforcement Learning - result](res/2612.16496_result.png)

**Why this ranks #15**: 把 T2I 的在线 RL 后训练补成完整配方：评测套件、奖励、语料、采样四件事一起做。关键结论是零样本概率加权打分 ProbScore 优于偏好训练奖励——在 FLUX.2-Klein-Base-4B 上用 DiffusionNFT 微调 500 步后，T2I-CompBench 从 77.07 升到 82.11、T2I-CoReBench 从 77.21 升到 85.42，而 HPSv3 反而把 T2I-CompBench 压到 75.60 出现 reward hacking。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- aigc_visual axis final count: 15
- Wild-cards in this axis: 0
- Figure assets: 2026-12-11/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-11_aigc_visual_entry.md`.
