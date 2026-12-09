# Mine Arxiv Daily Digest - 2026-12-09 (AIGC 视觉生成与编辑 Axis, 15 papers)

**Generated**: 2026-12-09 23:00 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-12-08 (announced 2026-12-09 01:00 UTC)

**Batch window**: 2026-12-04T19:00:00Z .. 2026-12-08T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: aigc_visual (15 papers, base 15, cap 20)

**Directions**: aigc_generation (10), aigc_editing (2), aigc_rl (3)

**Selection**: 15 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 图像 / 视频 / 3D / 4D 内容的生成与编辑，以及面向视觉生成的 RL / 偏好优化与奖励模型

**Wild-card**: 0 篇 —— aigc_generation 160 篇、aigc_editing 69 篇、aigc_rl 22 篇够格候选都远超本轴 15 个席位，本轴没有启用任何补位名额，也没有靠邻接方向凑数。

本轴 15 篇，正好打满 base 15：aigc_generation 10 篇（基准 8）、aigc_editing 2 篇（基准 4）、aigc_rl 3 篇（基准 3）。aigc_generation 超基准的 2 个名额来自同轴内 aigc_editing 让位——后者本轮只有 2 篇 rel≥9 供给、拿到 2 篇，比上一轮的 6 篇供给又缩了回去，说明这一格的供给仍在周期波动。

---

## AIGC 生成（图像 / 视频 / 3D / 4D） · `aigc_generation` (10 papers)

10 篇的主线是「把生成模型的算力花在哪」。训练无关加速占了一半：Spectral Tracing 按谱前沿在线决定上采样时机与阶段数，FLUX.2 [klein] 2048² 下快 4.7 倍；C2S Diffusion 依功率谱逐步提分辨率并局部化注意力，图像 12.8 倍、视频 7.6 倍、少步蒸馏 86.6 倍；TASC 把加速目标转成注意力预算，最多省 74.4 倍而偏差仅 1.48%。内核侧，MiniMax-H3 on Ascend 单卡 910B 上 124/345 帧加速 24.7 倍与 66.3 倍；VHA 用跨帧联合记忆更新的一次线性求解替代逐帧写入，75% 预算下 2.14 倍加速、显存降 51.7%。可控生成上，Program2Video 用 DSL 视觉程序控制身份、位置与相机，Physics-IQ Verified 让 Wan 2.2 提升 12 分；LynnReal-Omni 2.0 用 Omni-Director 编排 32B 扩散视频，原生 1080p、H100 延迟 0.479 秒。轨迹一致性：SMF 回归下一 chunk 的 2D 位移，Wan2.1 抛物线精度从 37.99% 升到 48.32%。

### 1. Spectral Tracing for Fast Diffusion

**arXiv**: [2612.12113](https://arxiv.org/abs/2612.12113) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, spectral-tracing, progressive-resolution, training-free-sampling, diffusion-acceleration, nyquist-estimation, Stanford University | **Categories**: cs.CV, cs.GR, cs.LG | **Pages**: 26

**Authors**: Ting-Hsun Chi; Brian Chao; Lior Yariv; Howard Xiao; Gordon Wetzstein

**Affiliation**: Stanford University

**Abstract**

> Progressive-resolution samplers speed up diffusion models by denoising early steps at low resolution. They work because diffusion generates images from coarse to fine in frequency, and high frequencies stay hidden in noise until later denoising steps. However, existing samplers hand-pick a small range of stages, such as 1/4, 1/2, and full resolution, and determine when to upsample the image based on carefully-tuned hyperparameters or statistics derived from a large dataset that are shared across all samples. Here, we introduce Spectral Tracing, a training-free sampler that grows the latent resolution with each sample's spectral frontier, the highest frequency that has emerged from noise. At each step, Spectral Tracing infers the power at the Nyquist frequency of the current latent, the highest frequency that the latent can represent. It infers this power from lower frequencies that are already clean, and grows the latent as soon as this frequency emerges from noise. The number of stages and their sizes are therefore no longer hyperparameters, instead adaptively estimated in an online, per-sample fashion. On FLUX.2 [klein] at $2048^2$, Spectral Tracing samples natural images $4.7\times$ faster than full-resolution sampling with comparable image quality, and outperforms other training-free acceleration approaches in image quality at the same speed.

**Key findings**

- **Finding**: 在 FLUX.2 [klein] 的 2048 平方上采样自然图像比全分辨率快 4.7 倍；视频侧在 Wan2.2-TI2V-5B 上快 1.46 倍、在自回归 Self-Forcing 上快 1.42 倍。
- **Inference**: 升分辨率的时机可以由单个样本已经干净的低频功率在线推断，不必依赖数据集级统计或手调的分辨率档位。
- **Recommendation**: 需要免训练的高分辨率扩散加速时可直接套用该采样器，并优先在高频细节少的提示词上验证真实加速比。

**Key figures**

*Result - Spectrogram analyses of the denoising process. (a) In the spectrogram of a generated sample, each vertical slice is the radial spectrum of F{xt} at denoising time t, and the color of each po*

![Spectral Tracing for Fast Diffusion - result](res/2612.12113_result.png)

**Why this ranks #1**: 训练无关的渐进分辨率采样器，按每个样本自身的频谱前沿在线推断 Nyquist 频率功率，自适应决定何时升分辨率；阶段数与尺寸不再是超参。在 FLUX.2 [klein] 的 2048 平方上比全分辨率采样快 4.7 倍且图像质量相当。

---

### 2. StripeAttn: Continuous Temporal Stripes for Training-Free Sparse Attention in Joint Audio-Video Generation

**arXiv**: [2612.12344](https://arxiv.org/abs/2612.12344) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, sparse-attention, audio-video-generation, training-free, temporal-stripes, paged-flash-attention, Hong Kong University of Science and | **Categories**: cs.AI, cs.CV, cs.MM, cs.SD | **Pages**: 23

**Authors**: Qirui Chen; Lunjie Zhu; Yumeng Zhang; Jun Zhang

**Affiliation**: The Hong Kong University of Science and Technology

**Abstract**

> Joint audio-video diffusion transformers have achieved remarkable generation quality, but they suffer from high computational costs. In particular, attention consumes 66% of the denoising time in MiniMax-H3. Since video tokens form over 98% of the sequence, their computation dominates this cost. Existing sparse attention methods overlook the role of audio in joint generation, while current joint audio-video acceleration techniques require expensive additional training. Through empirical analysis, we reveal a clear spatial pattern: when attending to distant frames, a video token concentrates its attention primarily on its own spatial stripe. Motivated by this insight, we introduce StripeAttn, a training-free sparse attention for joint audio-video generation that keeps text and audio attention exact and sparsifies only the attention among video tokens. Specifically, StripeAttn achieves this through three core designs: (i) continuous temporal stripes combined with a local window to preserve local motion and maintain audio-video consistency across frames; (ii) a multimodal routing module that utilizes text, audio, and video queries to retrieve semantically aligned video blocks to provide additional spatial contexts; and (iii) a zero-copy Paged FlashAttention-3 execution that directly accesses scattered keys, translating theoretical sparsity into actual wall-clock speedup. We evaluate StripeAttn on MiniMax-H3 across every denoising step. StripeAttn outperforms all competing methods with a 1.767x end-to-end speedup. Furthermore, it maintains high generation quality across benchmarks, yielding the lowest KVD and FAD and the best TV-IB, CLIP, and CLAP while preserving its audio-visual synchrony on JavisBench-mini. Crucially, it improves 12 of 16 dimensions on VBench, raising the Total score from 80.74% to 82.21%.

**Key findings**

- **Finding**: 一个 10 秒片段含超过 72K 个视频 token 而音频 token 仅约 800 个，视频 token 占序列 98% 以上，注意力占 MiniMax-H3 去噪时间的 66%。
- **Inference**: 把稀疏化只施加在视频 token 之间，是既压下注意力开销又不牺牲音画一致性的关键取舍。
- **Recommendation**: 做联合音视频加速时可复用「文本与音频精确、只稀疏视频」的设计，并叠加 zero-copy Paged FlashAttention-3 把稀疏度兑现成墙钟收益。

**Key figures**

*Framework - Performance comparison of different acceleration methods on MiniMax-H3. We benchmark the end-to-end gener- ation speedup against video quality (KVD↓) and audio-text con- sistency (CLAP↑). St*

![StripeAttn: Continuous Temporal Stripes for Training-Free Sparse Attention in Joint Audio-Video Generation - framework](res/2612.12344_framework.png)

*Result - Distant attention concentrates on the query’s own stripe. In Dense H3, the share of attention allocated to a distant frame’s own spatial stripe remains significantly above the uniform baseli*

![StripeAttn: Continuous Temporal Stripes for Training-Free Sparse Attention in Joint Audio-Video Generation - result](res/2612.12344_result.png)

**Why this ranks #2**: 免训练稀疏注意力：文本与音频注意力保持精确，只稀疏化视频 token 之间的注意力。视频 token 占序列 98% 以上，注意力占 MiniMax-H3 去噪时间的 66%，端到端提速 1.767 倍，VBench 总分从 80.74% 提升到 82.21%。

---

### 3. TASC: Sparse Attention for Video Diffusion with User-Specified Speedup Targets

**arXiv**: [2612.09221](https://arxiv.org/abs/2612.09221) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, sparse-attention, runtime-calibration, speedup-target, video-diffusion, budget-allocation, University of Southern California | **Categories**: cs.CV, cs.LG | **Pages**: 16

**Authors**: Hossein Entezari Zarch; Lingyi Liu; Binh Tang; Baolin Li; Shaojing Li; Murali Annavaram

**Affiliation**: University of Southern California; Netflix

**Abstract**

> Diffusion Transformers (DiTs) enable high-quality video generation but incur substantial computational costs due to quadratic spatiotemporal attention, particularly at high resolutions and long video durations. Existing sparse attention methods reduce these costs by selectively computing important attention interactions, but their sparsity parameters do not directly translate into predictable runtime speedups, and their budgeting policies may overlook substantial differences in attention characteristics across model components. We present TASC, a speedup-guided adaptive attention budgeting framework that translates user-specified speedup targets into attention computation budgets using a calibrated runtime model and dynamically adjusts sparsity through online calibration. TASC further exploits variations in attention concentration to distribute computation across groups of similar query tokens, allocating larger budgets to those with more concentrated attention distributions. Evaluations across Wan2.1, Wan2.2, and HunyuanVideo on text-to-video and image-to-video generation demonstrate that TASC consistently improves generation fidelity over existing sparse attention methods while requiring fewer exact attention computations, achieving up to 74.4$\times$ attention computation reduction. Across multiple models and resolutions, TASC achieves a mean absolute deviation of only 1.48% from requested speedups and delivers up to 41$\times$ per-iteration speedup over dense attention for 4K video generation. The code will be released upon acceptance.

**Key findings**

- **Finding**: TASC 在 Wan2.1、Wan2.2 与 HunyuanVideo 上把注意力计算量最多压到 74.4 倍，请求加速与实测的平均绝对偏差仅 1.48%，4K 视频相对稠密注意力单迭代最高提速 41 倍。
- **Inference**: 稀疏参数若不经过运行时标定就会与真实耗时脱钩，用标定模型把加速目标翻译成预算是让稀疏度可控的前提。
- **Recommendation**: 部署视频扩散稀疏注意力时先建立本机运行时标定曲线再按目标加速比分配预算，并优先给高集中度的注意力头多分算力。

**Key figures**

*Framework - Impact of the minimum key-cluster ratio r on (a) atten-*

![TASC: Sparse Attention for Video Diffusion with User-Specified Speedup Targets - framework](res/2612.09221_framework.png)

*Result - Distribution of attention concentration across (a) heads*

![TASC: Sparse Attention for Video Diffusion with User-Specified Speedup Targets - result](res/2612.09221_result.png)

**Why this ranks #3**: 把用户指定的加速目标换算成注意力计算预算，用标定过的运行时模型加在线校准动态调整稀疏度，并按注意力集中度在查询组间分配算力。注意力计算最多减少 74.4 倍，请求加速与实测的平均绝对偏差仅 1.48%，4K 视频单迭代最高提速 41 倍。

---

### 4. MiniMax-H3 on Ascend NPUs: Comprehensive Optimization for Efficient Deployment

**arXiv**: [2612.09934](https://arxiv.org/abs/2612.09934) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, npu-deployment, sparse-attention-kernel, coarse-to-fine, distillation, ascend-910b, School of Artificial Intelligence | **Categories**: cs.CV | **Pages**: 31

**Authors**: Yunfeng Wu; Liwei Xu; Zihao He; Songhua Liu

**Affiliation**: School of Artificial Intelligence, Shanghai Jiao Tong University; The University of Hong Kong

**Abstract**

> We propose Ascend-H3, a full-stack acceleration framework for MiniMax-H3 on NPU, involving sparse kernel designs, generation pipelines, parallelism strategies, etc. First, Video Sparse Attention (VSA) accelerates attention on GPU through dynamic block selection, but its GPU-oriented tiling yields scattered KV accesses and fragmented tiles on Ascend NPUs, limiting Cube utilization. To address these drawbacks, we redesign the VSA kernel to process selected KV blocks in groups and pack fragmented blocks into dense tiles suited to the NPU's Cube units. Second, we identify a trade-off in conventional coarse-to-fine generation: mild refinement can preserve the draft's layout while failing to recover fine structures that native high-resolution generation can produce, whereas stronger refinement can disrupt the original composition. We argue that a self-contained coarse layout is necessary for the refinement stage to recover high-resolution detail with only fine-grained corrections. To bring the best of both worlds, we therefore propose (1) cross-resolution distribution-matching distillation to improve coarse layouts under the guidance of a native high-resolution teacher, and (2) a Bezier-inspired refinement mechanism that restores fine details while preserving the draft's composition. Moreover, we improve inference efficiency through device-count-aware communication scheduling, layer pruning, quantization, and AdaLN precomputation. Experiments on a single Ascend 910B NPU show that Ascend-H3 achieves 24.7x and 66.3x speedups over MiniMax-H3 for 124- and 345-frame videos, respectively. Ascend-H3 also runs on a Huawei smartphone NPU and outperforms recent state-of-the-art baselines in generation quality.

**Key findings**

- **Finding**: 单张 Ascend 910B NPU 上，Ascend-H3 相对原版 MiniMax-H3 在 124 帧与 345 帧视频上分别加速 24.7 倍与 66.3 倍。
- **Inference**: GPU 上有效的稀疏注意力分块在 NPU 上会因 KV 访存碎片化而失效，算子与生成算法必须一起重写才能拿到端到端收益。
- **Recommendation**: 在国产 NPU 上部署视频扩散模型时优先重排稀疏注意力的分块与打包，并把多卡通信调度、层剪枝和量化一并纳入端到端设计。

**Key figures**

*Framework - Visually appealing text-to-video results generated by our Ascend-H3. The examples cover a diverse range of scenes, including close-up portraits, large motions, science-fiction effects, and l*

![MiniMax-H3 on Ascend NPUs: Comprehensive Optimization for Efficient Deployment - framework](res/2612.09934_framework.png)

*Result - Motivation for Ascend-H3. Compositional errors in a low-resolution draft can persist after refinement (Left), while refinement may also alter a coherent draft (Right).*

![MiniMax-H3 on Ascend NPUs: Comprehensive Optimization for Efficient Deployment - result](res/2612.09934_result.png)

**Why this ranks #4**: 面向昇腾 NPU 的全栈加速：重写 VSA 稀疏注意力 kernel，把碎片化 KV 块打包成适合 Cube 单元的密集块，再配跨分辨率分布匹配蒸馏与 Bezier 式细化。在单张 Ascend 910B 上，124 帧与 345 帧视频分别取得 24.7 倍与 66.3 倍提速。

---

### 5. Source Motion Forcing for Trajectory-Consistent Causal Video Generation

**arXiv**: [2612.10325](https://arxiv.org/abs/2612.10325) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, causal-video-generation, motion-supervision, kv-cache, trajectory-consistency, training-only-head, Tsinghua University | **Categories**: cs.CV | **Pages**: 16

**Authors**: Kai Wu; Lesi Wei; Xinji Tan; Shuning Jia; Jiabo Zhan; Hao Yu; Chun Yuan

**Affiliation**: Tsinghua University

**Abstract**

> Block-causal autoregressive (AR) video diffusion is widely adopted for streaming generation and world modeling because it pairs parallel teacher-forcing flow matching (FM) during training with key-value (KV) caching at inference. However, FM supervises denoising only at noisy future destinations, propagating gradients to clean historical object tokens solely through cross-chunk attention and leaving the source states that write the KV cache without direct motion supervision. Analyzing cached representations shows that future displacement emerges in intermediate clean-history states upstream of KV routing. We therefore propose Source Motion Forcing (SMF), which attaches a lightweight, training-only head to directly regress next-chunk 2D displacements from intermediate clean-history object tokens, overcoming indirect cross-chunk credit assignment with zero inference overhead. On pretrained Wan2.1, SMF accelerates convergence to match 70-epoch FM by epoch 50, raises five-epoch parabolic test accuracy from 37.99% to 48.32% (reducing latent prediction MSE by 24.8%), and lowers rollout trajectory error in 3D billiards over FM and geometry attention distillation across multi-seed evaluations.

**Key findings**

- **Finding**: SMF 在第 50 个 epoch 即可追平 70 epoch 的 flow matching 训练效果，五 epoch 抛物线测试精度从 37.99% 提高到 48.32%，隐变量预测 MSE 下降 24.8%。
- **Inference**: 轨迹误差主要来自写 KV 缓存的源状态缺少直接运动监督，补上这条梯度通路比单纯增加采样步更有效。
- **Recommendation**: 训练分块因果自回归视频模型时可对中间历史状态加一个训练期位移回归头以加速轨迹收敛，且不增加任何推理开销。

**Key figures**

*Framework - SMF accelerates trajectory learning on Wan2.1. (a) On parabolic validation (N = 256), SMF (λ = 100, L20) beats 70- epoch FM error by epoch 50. (b) On 5-epoch test (N = 256), SMF cuts ADE by*

![Source Motion Forcing for Trajectory-Consistent Causal Video Generation - framework](res/2612.10325_framework.png)

*Result - Two gradient paths to historical object tokens. The dashed red path in (a) carries indirect gradients through cross-chunk attention, scaled by its attention weights. The solid green path in*

![Source Motion Forcing for Trajectory-Consistent Causal Video Generation - result](res/2612.10325_result.png)

**Why this ranks #5**: 在 Wan2.1 上加一个仅训练时使用的轻量头，直接从中间 clean-history 物体 token 回归下一块 2D 位移，补上写 KV 缓存状态的直接运动监督，推理零开销；五 epoch 的抛物线测试精度从 37.99% 提升到 48.32%，隐变量预测 MSE 下降 24.8%。

---

### 6. Coarse-to-Sparse Diffusion for Efficient Image and Video Generation

**arXiv**: [2612.10446](https://arxiv.org/abs/2612.10446) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, attention-sparsity, progressive-resolution, training-free, power-spectrum, diffusion-acceleration, Stanford University | **Categories**: cs.CV | **Pages**: 37

**Authors**: Howard Xiao; Weiwei Wu; Gordon Wetzstein

**Affiliation**: Stanford University

**Abstract**

> Diffusion models have been widely used for visual content generation, but self-attention in diffusion transformers scales quadratically with the number of generated tokens, making it substantially more costly to scale to higher resolutions and longer videos. The power-law spectra of images and videos suggest that diffusion models resolve coarse low-frequency structure early in denoising, with attention increasingly localized as high-frequency details emerge. We propose Coarse-to-Sparse (C2S) Diffusion, a principled framework that accelerates diffusion models by progressively increasing resolution and localizing attention during denoising. To this end, we use the model's power spectrum to determine spatiotemporal coarse and sparse schedules with only two hyperparameters. C2S accelerates pre-trained diffusion models training-free by up to 12.8x on images, 7.6x on videos, and 86.6x with few-step distillation, generating faster than one base-model denoising step while maintaining high generation quality. It also accelerates world-action models while maintaining success rate, improves quality and efficiency with post-training, and supports pre-training with an order of magnitude less compute.

**Key findings**

- **Finding**: C2S 免训练加速图像最高 12.8 倍、视频 7.6 倍，配合少步蒸馏达到 86.6 倍，生成速度快于基座模型的一次完整去噪步。
- **Inference**: 扩散模型的去噪本来就是由粗到细且注意力逐步局部化，用功率谱自动定调度比人工设定分辨率档位更贴合模型自身。
- **Recommendation**: 改造已有扩散推理管线时可按功率谱自动生成分辨率与稀疏度调度，并检查现有注意力 kernel 是否兼容这种非均匀布局。

**Key figures**

*Framework - Coarse-to-Sparse (C2S) Diffusion generations. C2S significantly accelerates base and distilled image and video models training-free and without architectural modification, while maintaining*

![Coarse-to-Sparse Diffusion for Efficient Image and Video Generation - framework](res/2612.10446_framework.png)

*Result - Attention localization in diffusion models. For the marked token sr, we highlight the top 50% of its attention mass, averaged over all heads and blocks, at early, middle, and late de- noisin*

![Coarse-to-Sparse Diffusion for Efficient Image and Video Generation - result](res/2612.10446_result.png)

**Why this ranks #6**: 用模型自身的功率谱决定时空的粗粒与稀疏调度，只需两个超参；免训练加速图像最高 12.8 倍、视频 7.6 倍，配合少步蒸馏可达 86.6 倍，总生成速度快过基座模型单个去噪步。

---

### 7. LynnReal-Omni 2.0: Scaling Agentic Multimodal Video Models with a Director LLM for 1080p Film Production and World Interaction

**arXiv**: [2612.11071](https://arxiv.org/abs/2612.11071) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, agentic-video, multimodal-diffusion, director-llm, streaming-generation, 1080p-refinement, LynnReal AI | **Categories**: cs.CV | **Pages**: 36

**Authors**: Xiaofeng Mao; Peijia Lin; Shaohao Rui; Yibo Zhang; Ruiyu Yan; Weijie Ma

**Affiliation**: LynnReal AI

**Abstract**

> Long-form audiovisual video production requires both narrative planning and fine-grained visual-acoustic synthesis, which neither standalone language models nor diffusion transformers achieve alone. We introduce LynnReal-Omni 2.0, an agentic multimodal video framework for native 1080p film production and world interaction. For planning, Omni-Agent adapts a community post-trained Qwen3.8-27B checkpoint via SFT and RLOO into our 27B Omni-Director, handling visual grounding, storyboarding, white-box 3D authoring, and closed-loop diffusion tool calling. For rendering, our 32B 50-block Omni-Base and 27B 42-block Omni-Flash share one end-to-end multimodal diffusion pipeline across text, image/video/audio references, body and hand pose, white-box 3D proxies, editing, native first-pass restoration, and bidirectional streaming with simulated history-error replay. Paired Reference-DINO bounding-box supervision, inverse-CFG training, and a T2V anchor mixture stabilize scaling and suppress pose and proxy leakage. To reach native HD without multi-step overhead, Omni-Refiner upgrades 756p drafts to 1080p in one forward pass while repairing white-box, pose, hand, and structural defects. A unified TDM and motion-region DMD distillation recipe accelerates both models, with Omni-Flash reaching 0.479 s latency on one H100 using a 3-step LoRA and Light-VAE, while aligning Omni-Director as the DiT's shared text encoder enables single-laptop deployment. Trained on ~190 TB of curated multimodal data and native-1080p repair pairs, Omni-Base ranks first on 432 WorldDraft conditions (66.81 overall, 82.64 realization, 78.44 persistence, 18.77 leakage), improves editing, reference generation, restoration, and visual reasoning, and directs a 12-shot, 120-second film. With bidirectional streaming and a 2B stereoscopic diffusion model, the system also supports interactive binocular 3D viewing on XR/VR displays.

**Key findings**

- **Finding**: Omni-Base 在 432 个 WorldDraft 条件下综合分 66.81 排名第一，其中实现度 82.64、持久性 78.44、泄漏 18.77；Omni-Flash 借助 3 步 LoRA 与 Light-VAE 在单张 H100 上端到端延迟 0.479 秒。
- **Inference**: 把导演 LLM 直接对齐为 DiT 的共享文本编码器，既省掉独立编码器的显存开销，也把规划端与渲染端打通成一条链路。
- **Recommendation**: 搭长视频生产系统可参考「LLM 导演加多模态 DiT 渲染加单步 1080p 修复」的三段分工，并优先评估单向流式推理的漂移问题。

**Key figures**

*Framework - Overview of LynnReal-Omni 2.0. (1) Omni-Agent (Omni-Director, 27B) strengthens visual localization, storyboarding, code-to-video white-box drafting, and diffusion tool calling, while shared t*

![LynnReal-Omni 2.0: Scaling Agentic Multimodal Video Models with a Director LLM for 1080p Film Production and World Interaction - framework](res/2612.11071_framework.png)

*Result - LynnReal-Omni 2.0 multimodal data processing and native-1080p repair pair pipeline. Top: six- stage source-linked audiovisual curation pipeline selecting approximately 190 TB of high-quality*

![LynnReal-Omni 2.0: Scaling Agentic Multimodal Video Models with a Director LLM for 1080p Film Production and World Interaction - result](res/2612.11071_result.png)

**Why this ranks #7**: 27B 的 Omni-Director 负责分镜、白盒三维搭建与扩散工具调用，32B 50 块 Omni-Base 与 27B 42 块 Omni-Flash 负责端到端多模态扩散渲染；训练约 190 TB 数据，Omni-Base 在 432 个 WorldDraft 条件下以 66.81 综合分排名第一。

---

### 8. MetroMesh: City Mesh Generation from Sparse Aerial Views via Geometry-Anchored Masked Voxel Completion

**arXiv**: [2612.13005](https://arxiv.org/abs/2612.13005) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, city-mesh, masked-voxel-token, aerial-imagery, metric-scale, gaussian-splatting, KAIST AI | **Categories**: cs.CV | **Pages**: 46

**Authors**: Minkyung Kwon; Youngjin Shin; Jooho Son; Sangoh Kim; Seungryong Kim; Jin-Hwa Kim

**Affiliation**: KAIST AI; NAVER AI Lab; SNU AIIS

**Abstract**

> Reconstructing city meshes from aerial images typically relies on per-scene optimization, which requires dense observations and is repeated for every new city. 3D generative models learn a prior that completes unobserved regions from a single image, but they generate objects in a normalized space without metric scale. We present MetroMesh, which brings this prior to city mesh generation from sparse aerial views. It generates a city in overlapping chunks, first generating voxel occupancy from the input views, then a textured mesh within occupied voxels, and assembles the chunks into a complete mesh. Its main component, Masked Voxel Completion, trains the generative model to recover masked voxel tokens from the unmasked ones, so it learns to complete unobserved regions behind tall buildings. A geometry-anchored shortcut feeds the noisy latent and the observed geometry of every token to the decoder. Geo-Semantic Conditioning provides each chunk of a fixed metric size with a point cloud and image features aggregated from the input views. We train on real aerial images paired with city meshes, supplemented with synthetic data from public city models. On three cities unseen during training, MetroMesh reduces the Chamfer distance by 26-66% over the best baseline per city in the extremely sparse setting, and its distilled variant runs 1.2-2.0x faster than 2DGS.

**Key findings**

- **Finding**: 仅用每平方公里 1,324 张航拍图（比常用航拍基准少约 14 倍），MetroMesh 在三个训练未覆盖城市上把 Chamfer 距离比最佳基线降低 26% 到 66%；作为对照，2DGS 在同样图量下单卡 H100 约需 1.95 小时每平方公里。
- **Inference**: 先验式生成免去逐场景优化，让城市级网格重建摆脱对稠密观测和重复拟合的依赖。
- **Recommendation**: 做城市级三维重建时可借鉴「掩码体素补全加几何锚定捷径」的思路，并用点云与图像特征固定每个分块的度量尺度。

**Key figures**

*Framework - MetroMesh generates a complete city mesh from sparse aerial views. (Top) From only 1,324 images per km2, about 14× fewer than common aerial benchmarks [37, 70], MetroMesh produces a complete*

![MetroMesh: City Mesh Generation from Sparse Aerial Views via Geometry-Anchored Masked Voxel Completion - framework](res/2612.13005_framework.png)

*Result - Masked Voxel Completion trains the voxel model to recover masked tokens from the unmasked ones. The noisy latent zt and the geometric condition cgeo are concatenated and mapped to the tokens*

![MetroMesh: City Mesh Generation from Sparse Aerial Views via Geometry-Anchored Masked Voxel Completion - result](res/2612.13005_result.png)

**Why this ranks #8**: 把三维生成先验用到城市网格：先由输入视角生成体素占据，再在占据体素内生成带纹理网格并拼接成完整城市。每平方公里仅需 1,324 张航拍图（比常用航拍基准少约 14 倍），在三个未训练城市上 Chamfer 距离比最佳基线降低 26% 到 66%，蒸馏版比 2DGS 快 1.2 到 2.0 倍。

---

### 9. Improving Hybrid Attention for Efficient Autoregressive Video Generation

**arXiv**: [2612.13428](https://arxiv.org/abs/2612.13428) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, hybrid-attention, kv-cache, layer-selection, autoregressive-video, memory-reduction, HKUST | **Categories**: cs.CV | **Pages**: 32

**Authors**: Liuzhou Zhang; Disen Lan; Harold Haodong Chen; Yuanlei Wang; Jingwen Wu; Kexu Cheng; Zhenhao Zhang; Haoqin Hong; Xinye Li; Harry Yang

**Affiliation**: HKUST; FDU; SYSU; NJNU; UCAS

**Abstract**

> Hybrid attention bounds the growing key-value cache in autoregressive video generation, yet adapting pretrained models without training from scratch hinges on two challenges: (\textbf{i}) aligning compact memory updates with chunk-wise generation, and (\textbf{ii}) selecting which layers to replace without compounding errors across depth. We propose \textbf{Video Hybrid Attention (VHA)}, which pairs an overlapping local softmax window with joint multi-frame memory updates. Rather than updating memory frame by frame, VHA constrains a shared-prior state jointly across correlated outgoing frames via a single linear solve, removing sequential write-order dependence while preserving temporal position. To select replacement layers under an exact budget, we introduce \textbf{Discrete Layer Selection (DLS)}, which optimizes discrete layer sets through full-network feature alignment to capture cross-layer interactions rather than scoring layers in isolation. Combined with three-stage distillation, VHA and DLS preserve teacher quality at 50\% replacement on VBench Short and Long, while a nominal 75\% budget achieves a 2.14$\times$ speedup and 51.7\% peak memory reduction at 921 frames alongside a 4.19$\times$ faster layer selection.

**Key findings**

- **Finding**: 在 921 帧、75% 替换预算下，VHA 相对 Causal Forcing 加速 2.14 倍、峰值显存下降 51.7%；DLS 的层选择比孤立的逐层排序基线快 4.19 倍。
- **Inference**: 记忆若逐帧顺序写入会引入顺序依赖，用一次联合线性求解同时约束多帧可消除该依赖且保留时序位置。
- **Recommendation**: 改造自回归视频模型的混合注意力时应以全网络特征对齐而非孤立逐层打分来挑替换层，否则跨层误差会持续累积。

**Key figures**

*Framework - Overview of qualitative results and efficiency of our proposed VHA and DLS. (a) Samples generated by VHA (50% replacement). (b) Our Discrete Layer Selection (DLS) cuts selection time by 4.19*

![Improving Hybrid Attention for Efficient Autoregressive Video Generation - framework](res/2612.13428_framework.png)

*Result - Overview of VHA and DLS. (a) VHA keeps memory read-only during denoising, retains overlap locally, and commits outgoing clean frames via a single joint solve with channel-wise retention. (b)*

![Improving Hybrid Attention for Efficient Autoregressive Video Generation - result](res/2612.13428_result.png)

**Why this ranks #9**: 用重叠局部 softmax 窗口配合多帧联合记忆更新替代逐帧顺序写入，再用在全网络特征对齐下做离散层选择的 DLS 挑选替换层。在 921 帧、75% 替换预算下取得 2.14 倍加速与 51.7% 峰值显存下降，层选择比孤立的逐层排序快 4.19 倍。

---

### 10. Program2Video: Visual Programs as a Unified Vocabulary for Controllable Video Generation

**arXiv**: [2612.13678](https://arxiv.org/abs/2612.13678) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, visual-program, domain-specific-language, spatiotemporal-control, video-diffusion, low-rank-adapter, Adobe Research | **Categories**: cs.AI, cs.CV, cs.GR | **Pages**: 41

**Authors**: Niladri Shekhar Dutt; Hyeonho Jeong; Niloy J. Mitra; Jakub Fiser

**Affiliation**: Adobe Research; University College London

**Abstract**

> Precise spatiotemporal control is essential for creative video generation, yet text and image prompts leave layout, motion, and timing largely underspecified. Denser controls such as point tracks or 3D proxies over time are hard to author and edit predictably when several objects move together. We argue that a control representation should (i) encode multiple factors (such as identity, location, motion, timing, stacking order, and camera movement) in a unified control space that can be used to supervise a video generator, and (ii) be easy for users and LLM agents to author and revise predictably. We introduce Program2Video, which controls video with compact visual programs written in our domain-specific language (DSL), from which a compiler computes the motion. The compiled program is rasterized into a control video that can be previewed and edited before a video model is invoked. Heterogeneous controls compile into one shared vocabulary and can be combined, and users edit the programs directly, either as text or through an interactive control UI. For training, we extract keyframes from augmented professional motion-graphics templates, whose deterministic execution gives the exact geometry and timing of every entity, and fine-tune a pretrained video diffusion transformer with low-rank adapters. Trained solely on motion graphics, the model follows these programs more closely than existing controls, including on realistic videos and editing. On realistic and motion-graphics benchmarks with exact spatiotemporal references, Program2Video achieves better geometric and temporal accuracy than multiple baselines and commonly used input representations, which a user study and a VLM judge additionally confirm. On Physics-IQ Verified, it lifts the base model Wan 2.2 by +12 pts. Code and benchmarks will be released upon acceptance. Project webpage at https://program2video.github.io/

**Key findings**

- **Finding**: 在 Physics-IQ Verified 上 Program2Video 让基座模型 Wan 2.2 提升 12 分；其视觉程序体量比关键帧小 5 到 17 倍、比逐帧状态小 30 到 50 倍。
- **Inference**: 把多样控制统一编译到同一套「持续实体加时间状态」词表后，人和 LLM 代理都能直接改程序而不必手工调点轨或三维代理。
- **Recommendation**: 需要精确时空控制时先把控制意图写成可执行程序再编译成控制视频，而不是直接堆叠点轨或三维代理这类稠密条件。

**Key figures**

*Framework - Program2Video: Programmatically generate and edit real videos. (1) A short program declares entities, a camera orbit, a time warp and a physics event. The compiler resolves them into one wor*

![Program2Video: Visual Programs as a Unified Vocabulary for Controllable Video Generation - framework](res/2612.13678_framework.png)

*Result - Overview of Program2Video. Inference (top): an LLM agent writes a visual program in our DSL from a text prompt, the compiler expands it into keyframes, and the rasterizer draws them as a con*

![Program2Video: Visual Programs as a Unified Vocabulary for Controllable Video Generation - result](res/2612.13678_result.png)

**Why this ranks #10**: 用 DSL 写的紧凑视觉程序统一表达身份、位置、运动、时序、堆叠顺序与相机运动，编译器算出运动、光栅化成可预览可编辑的控制视频，再用低秩适配器微调预训练视频扩散模型；在 Physics-IQ Verified 上让基座 Wan 2.2 提升 12 分。

---

## AIGC 编辑（指令编辑 / 修补 / 个性化） · `aigc_editing` (2 papers)

2 篇都落在「只改该改的地方」。Revelio 用稀疏编辑图预测器只编辑应改动的 latent token，未编辑 token 逐字保留，在图像与视频编辑器上让扩散 Transformer 计算量减少 2.8 到 3.9 倍，且内容保持更好。Loxi-Edit 面向直播换角色：1.3B 四步自回归扩散配 Dual-Stream Asymmetric Attention 与 Stage-Local Forcing，在 4 张 RTX PRO 6000 上跑到 41 FPS、每帧 397 毫秒，盲测首选率 64.4%。这一格本轮只有 2 篇够格候选（rel≥9 供给也是 2 篇），比上一轮的 6 篇供给又缩了回去。

### 11. Fantastic Tokens and Where to Edit Them: Fast, Faithful Editing with Sparse Edit Maps

**arXiv**: [2612.11698](https://arxiv.org/abs/2612.11698) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-visual, sparse-edit-map, local-editing, content-preservation, edit-locality, few-step-editor, University of Illinois Urbana-Champaign | **Categories**: cs.CV | **Pages**: 17

**Authors**: Chih-Hao Lin; Jin Huang; Haoxiang Li; Shenlong Wang

**Affiliation**: University of Illinois Urbana-Champaign; Pixocial; Zeromatter; Inspiren

**Abstract**

> Image and video editors regenerate every token, even for a local edit, so unedited content drifts and every edit pays the cost of a whole new image. We find that a local edit lives in a few latent tokens: pasting only these tokens into the input latent preserves the edit and leaves everything else intact. Inspired by this, we present Revelio, which edits only the tokens that should change. A map predictor, repurposed from the editing diffusion transformer, predicts a sparse edit map in a single forward step, and a sparse editor, fine-tuned from the same model, denoises only the marked tokens and copies the rest from the input. Unedited tokens are thus kept exactly, and compute follows the edit. Experiments on few-step and many-step image editors and a video editor show high-quality edits with 2.8 to 3.9$\times$ less diffusion transformer compute, more than prior region-skipping methods and superior content preservation. The method further enables map-guided editing and drift-free multi-turn editing.

**Key findings**

- **Finding**: 在少步与多步图像编辑器以及一个视频编辑器上，Revelio 把扩散 Transformer 计算减少 2.8 到 3.9 倍，未编辑内容的保持优于既有的区域跳过方法。
- **Inference**: 局部编辑的信息其实集中在少数隐变量 token 上，只重生成这些 token 就能保住其余内容并让开销随编辑面积缩放。
- **Recommendation**: 做局部编辑时先训一个单步的编辑图预测器，再把编辑预算绑定到编辑图面积，而不是每次都整图重新生成。

**Key figures**

*Framework - Given an image/video and editing instruction, Revelio first predicts an edit map indicating “where to edit” (orange region), and precisely edits the specified regions. The smaller the region*

![Fantastic Tokens and Where to Edit Them: Fast, Faithful Editing with Sparse Edit Maps - framework](res/2612.11698_framework.png)

*Result - Locality in latent editing. Instruction: “Add a small red sailboat on the wave”. The base model [25] regenerates every token, so it also changes the unedited regions (the whole image is slig*

![Fantastic Tokens and Where to Edit Them: Fast, Faithful Editing with Sparse Edit Maps - result](res/2612.11698_result.png)

**Why this ranks #11**: 复用电编辑扩散 Transformer，在一次前向里预测稀疏编辑图，再只对被标记的 token 去噪、其余直接从输入复制；图像与视频编辑器上扩散 Transformer 计算减少 2.8 到 3.9 倍，未编辑区域保持逐像素不变。

---

### 12. Loxi-Edit: Real-Time Reference-Guided Character Replacement for Live Video Streams

**arXiv**: [2612.12697](https://arxiv.org/abs/2612.12697) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-visual, live-video-streaming, reference-guided, autoregressive-diffusion, latency-optimization, character-replacement, [unverified] | **Categories**: cs.CV | **Pages**: 36

**Authors**: Dingcheng Zhen; Qian Qiao; Bo Hu; Tan Yu; Xinsheng Wang

**Affiliation**: [unverified]

**Abstract**

> We present Loxi-Edit, a 1.3B four-step autoregressive diffusion model that replaces a performer in live video with the character in a single reference image while preserving the motion and scene. A key challenge is to faithfully follow the motion of each incoming frame while maintaining consistent character appearance across time, achieving real-time throughput under strict latency constraints. With Dual-Stream Asymmetric Attention, each frame query reads only the time-aligned latent from the driving stream. It also attends to the reference image, the first target frame as an attention sink, and a short window of target frames. The four denoising steps run in two pipeline stages on separate GPUs. With Stage-Local Forcing, both steps of each stage reuse the cleanest target history already in its local cache. The first step thus reads history one denoising step cleaner than its query without an extra forward pass or a cross-GPU cache transfer. Within Stage-Local Forcing, we introduce Cross-Timestep Fine-Tuning to learn this cross-timestep dependency before distillation, by jointly training on two copies of the same target sequence noised at the two timesteps of each stage. We synthesize paired training videos by animating two characters in the same scene using a shared source performance. On four RTX PRO 6000 GPUs, Loxi-Edit sustains 41 FPS at 480 x 832, with a mean steady-state latency of 397 ms per frame on a 24 fps input stream. It achieves the highest MLLM-Scores on the short- and long-video benchmarks: 4.397 and 4.372, respectively. In a blind study on 30 selected clips, its first-choice share among the three streaming methods is 64.4%

**Key findings**

- **Finding**: 1.3B 四步模型在四张 RTX PRO 6000 上于 480 乘 832 稳定跑 41 FPS，对 24 fps 输入流的稳态延迟为每帧 397 毫秒；短与长视频基准各 100 例的 MLLM 分为 4.397 与 4.372，分别高出次优方法 0.097 与 0.167。
- **Inference**: 把读取历史约束在本级缓存内的 Stage-Local Forcing 可以避免跨级缓存传输，是把四步去噪塞进实时预算的关键。
- **Recommendation**: 做直播级视频编辑时可让每帧 query 只读时间对齐的驱动 latent、用首帧当注意力 sink，再把去噪步切成跨 GPU 的两级流水线。

**Key figures**

*Framework - Loxi-Edit replaces the performer in a live stream with the character in a single reference image (realistic, anime, and cartoon panda), shown at 1 s, 30 s, and 60 s of one continuous stream.*

![Loxi-Edit: Real-Time Reference-Guided Character Replacement for Live Video Streams - framework](res/2612.12697_framework.png)

*Result - Progressive synthetic data pipeline (symmetric synthesis branch). Left: source and reference screening. Middle: we make two edits of the same frame, one per reference character (rA, rB). One*

![Loxi-Edit: Real-Time Reference-Guided Character Replacement for Live Video Streams - result](res/2612.12697_result.png)

**Why this ranks #12**: 1.3B 的四步自回归扩散模型，双流非对称注意力让每帧 query 只读时间对齐的驱动流 latent，并以首目标帧作注意力 sink；四张 RTX PRO 6000 上 480 乘 832 稳定 41 FPS、24 fps 输入流下稳态延迟 397 毫秒，短视频与长视频基准 MLLM 分分别为 4.397 与 4.372。

---

## 面向视觉生成的 RL 与奖励模型 · `aigc_rl` (3 papers)

3 篇都在改「奖励怎么构造、怎么不作弊」。R-OPSD 指出 DiffusionOPSD 在 SD3.5-M 上有 37% 到 93% 的图只在训练奖励上升、却在留出评估器上下降，即 reward hacking；它用奖励梯度乘基座后验协方差的方向，在 10 组设置中有 8 组减少了被 hack 的图。JELLO 用进化搜索加轻量 adapter 学习 DiT 的循环调度来做奖励对齐，在 Scale-RAE DiT-9.8B 上 DPG-Bench 83.85 对 82.55，同时省 75% 推理算力并零样本迁移到视频生成。RTR 走两阶段后训练，用 Dual-horizon Autoregressive Video Policy Optimization 强化蒸馏自回归视频世界模型 Lucy，轨迹误差相对基线降低 73.6%/67.8%/21.3%，并有实时部署验证。

### 13. R-OPSD: Realizable On-Policy Self-Distillation for Diffusion Models

**arXiv**: [2612.09044](https://arxiv.org/abs/2612.09044) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `aigc_rl` | **Tags**: AIGC-visual, reward-hacking, on-policy-distillation, held-out-evaluator, posterior-covariance, reward-model, Adobe | **Categories**: cs.CV, cs.LG | **Pages**: 35

**Authors**: Cheng Wan; Xiaoyan Cong; Zhiqi Li; Zhexiao Xiong; Yiyang Fan; Ajinkya Kale; Qingyu Zhao; Huijuan Huang

**Affiliation**: Adobe; Cornell; Brown; Georgia Tech; WashU

**Abstract**

> Reward fine-tuning of text-to-image models is judged by the reward it optimizes, yet a rising trained reward cannot tell a better image from one that the reward model overrates. Measured with held-out evaluators and against the base model's image from the same noise, the on-policy self-distillation method DiffusionOPSD, which raises the trained reward fastest, hacks its rewards: on SD3.5-M 37-93% of its final images gain on the trained reward and lose on a held-out evaluator, and a 16-pixel lattice appears. We trace this hacking to the target: DiffusionOPSD takes the best reward step in a Euclidean ball in latent space, which prices all directions alike, including those along which the base model's images do not vary. Pricing a step instead by the divergence from the base model that fitting it requires, we show that the best step is the reward's gradient multiplied by the base model's posterior covariance, the first-order prediction of the reward-tilted model. Realizable on-policy self-distillation (R-OPSD) estimates this direction with paired denoising passes of the frozen base model, without backpropagating through it; R-OPSD+ adds a band limit against the lattice and a diversity term. On two backbones and six rewards, R-OPSD and R-OPSD+ hack fewer images than DiffusionOPSD at the same trained reward in 8 and 7 of 10 settings (on PickScore with SD3.5-M: a third fewer for R-OPSD, half as many for R-OPSD+). R-OPSD keeps DiffusionOPSD's trained reward with 16% more time per update, and both score higher on held-out DeQA in nearly every setting.

**Key findings**

- **Finding**: 在 PickScore 加 SD3.5-M 上，DiffusionOPSD 最终图像里有 51% 与 46% 在训练奖励上升的同时在留出评估器上下降；R-OPSD 为 30%，R-OPSD+ 为 24%，其中 R-OPSD+ 达到接近相同的训练奖励而 hack 图像不到其一半（23.5% 对 50.4%）。
- **Inference**: 在隐空间用欧氏球选步会把基座模型根本不敏感的方向也计入价格，导致奖励被过度拟合到纹理瑕疵上。
- **Recommendation**: 评估奖励微调效果时必须加留出评估器，并把步长定价改成基座模型几何即后验协方差加权，而不是各向同性的欧氏球。

**Key figures**

*Framework - A higher trained reward is not a better image. (a) SD3.5-M trained on PickScore: the held-out prompt “Rainbow coloured penguin” from the same noise at every checkpoint, for DiffusionOPSD (top*

![R-OPSD: Realizable On-Policy Self-Distillation for Diffusion Models - framework](res/2612.09044_framework.png)

*Result - A reward step in the base model’s geometry. M: the images the base model renders (schematic). (a) DiffusionOPSD moves y0 by a reward step d, drawn parallel to the anchor gradient g in this fi*

![R-OPSD: Realizable On-Policy Self-Distillation for Diffusion Models - result](res/2612.09044_result.png)

**Why this ranks #13**: 指出扩散模型奖励微调中训练奖励上涨不等于图变好：改用基座模型后验协方差给奖励梯度定价，得到奖励倾斜模型的一阶预测方向，并用成对去噪前向估计而不反传基座。在 PickScore 加 SD3.5-M 上 R-OPSD 与 R-OPSD+ 被 hack 的图像占 30% 与 24%，而 DiffusionOPSD 为 51% 与 46%。

---

### 14. JELLO: Learning to Loop Diffusion Transformers for Reward Alignment

**arXiv**: [2612.09015](https://arxiv.org/abs/2612.09015) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_rl` | **Tags**: AIGC-visual, looping-schedule, evolutionary-search, adapter-tuning, reward-alignment, test-time-scaling, Vamana AI | **Categories**: cs.AI, cs.CV | **Pages**: 59

**Authors**: Leo Zhu; Abhinav Shrivastava; Anirud Aggarwal

**Affiliation**: Vamana AI

**Abstract**

> Diffusion transformers (DiTs) generate images and videos by spending test-time compute on iterative denoising, yet execute each transformer block only once per denoising step. Recent work loops DiT blocks to increase effective depth without adding parameters, but relies on hand-crafted loop schedules at inference or requires training from scratch with fixed loops. Learning to loop a pretrained DiT poses a joint optimization problem: deciding which blocks to repeat, when, and how often, while adapting weights not trained to loop. We introduce JELLO (Jointly Evolving Loops via Lamarckian Optimization), which couples evolutionary search over loop schedules with lightweight adapter training, with offspring inheriting their parents' adapted weights. We use JELLO to align pretrained DiTs with human preference proxies, improving visual quality and reducing artifacts and compositional errors. Across five latent- and pixel-space backbones, JELLO improves preference scores and prompt following; on Scale-RAE DiT-9.8B, it outscores Loop Guidance on DPG-Bench (83.85 vs. 82.55) with 75% less inference compute. JELLO likewise outscores every test-time scaling (TTS) sampler on DPG-Bench with up to 5x less compute on four of five backbones. Learned schedules also compose with reward fine-tuning and test-time scaling, and transfer zero-shot to video generation on PixelUMM, establishing looping as a learnable axis of computation even in DiTs never trained to loop. Project website: https://jello-diffusion.github.io/

**Key findings**

- **Finding**: 在 Scale-RAE DiT-9.8B 上 JELLO 的 DPG-Bench 得分为 83.85，Loop Guidance 为 82.55，同时推理算力少 75%；在五个骨干中的四个上它超过所有测试时扩展采样器，算力最多省 5 倍。
- **Inference**: 循环调度本身是可搜索的离散结构，即使模型从未按循环方式训练，也能靠适配器把「何时重复哪一层」变成可迁移的偏好对齐维度。
- **Recommendation**: 在预训练 DiT 上做偏好对齐时，可把「重复哪些 block、重复几次」作为可学习变量与适配器联合搜索，而不是沿用固定手写调度。

**Key figures**

*Framework - JELLO learns to loop PixelUMM’s DiT blocks. At each denoising step, JELLO repeats the forward pass of a DiT block ×N times based on a learned schedule. Each of Pix- elUMM’s 36 pretrained DiT*

![JELLO: Learning to Loop Diffusion Transformers for Reward Alignment - framework](res/2612.09015_framework.png)

*Result - JELLO’s learned loop schedules improve generation quality and compute efficiency on PixelUMM. (a), (b) show JELLO’s qualitative improvement over pretrained PixelUMM; (b) displays zero-shot t*

![JELLO: Learning to Loop Diffusion Transformers for Reward Alignment - result](res/2612.09015_result.png)

**Why this ranks #14**: 用拉马克式进化搜索同时演化 DiT block 的循环调度并轻量适配器训练权重，后代继承父代权重；在 Scale-RAE DiT-9.8B 上 DPG-Bench 得分 83.85（Loop Guidance 为 82.55）而推理算力少 75%，在五个骨干中的四个上比测试时扩展采样器最多省 5 倍算力。

---

### 15. Recover, Then Reinforce: Post-Training Distilled World Models for Long-Horizon Interaction

**arXiv**: [2612.09450](https://arxiv.org/abs/2612.09450) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_rl` | **Tags**: AIGC-visual, world-model, distilled-video-model, group-based-rl, long-horizon-credit, task-vector, Decart.ai | **Categories**: cs.CV, cs.LG | **Pages**: 53

**Authors**: Chuyang Ke; Nikhil Vemuri; Kuangxiao Gu; Gabriele Serussi; Kfir Aberman; Noam Malali; Chaim Baskin

**Affiliation**: Decart.ai; Massachusetts Institute of Technology; INSIGHT Lab, Ben-Gurion University of the Negev, Israel; Google DeepMind

**Abstract**

> World models enable interactive generation by evolving virtual environments in response to user actions. While traditionally driven by discrete controls, real-time video-to-video world models support richer interactions by continuously responding to visual inputs. Such interactions can span long horizons, requiring the generated world to remain consistent with the input. However, these behaviors are often sparsely represented in training data and fragile in aggressively distilled autoregressive generators. Mode-seeking distillation can suppress rare interaction trajectories, leaving successful behaviors inaccessible to reinforcement learning; supervised fine-tuning on the few-step model can degrade generation quality. We introduce Recover, Then Reinforce (RTR), a two-stage post-training framework for enhancing long-horizon interactions in distilled autoregressive models. The recovery stage fine-tunes the non-distilled teacher on interaction data and transfers the resulting task vector to the distilled generator, making successful interactions reachable without redistillation. The reinforcement stage optimizes the recovered generator using its own rollouts through Dual-horizon Autoregressive Video Policy Optimization (DAVPO), which estimates each chunk's advantage at two horizons: short-horizon credit captures its immediate consequences, while long-horizon credit captures its impact over the remainder of the episode. We evaluate RTR on Lucy, a real-time video world model, across three interaction scenarios: ball interaction, cat following, and punching bag interaction. RTR reduces trajectory error by 73.6%, 67.8%, and 21.3% over the baseline. Live deployments demonstrate that these improvements persist during real-time interaction.

**Key findings**

- **Finding**: 在 Lucy 实时视频世界模型上，RTR 相对基座模型的轨迹误差在球体交互、跟随猫与打沙袋三种场景分别下降 73.6%、67.8% 与 21.3%。
- **Inference**: 模式寻求式蒸馏会压掉稀有的交互轨迹，先用任务向量恢复可达性再做强化，比直接在蒸馏模型上做监督微调或强化学习都更稳。
- **Recommendation**: 强化蒸馏后的视频世界模型时先做一步「教师微调加任务向量迁移」的恢复阶段，再引入双时间尺度的策略优化。

**Key figures**

*Framework - Learning long-horizon interactions in real-time video world models. (a) The user’s motion in the input video serves as the control signal. (b) After adding a virtual object, the model must i*

![Recover, Then Reinforce: Post-Training Distilled World Models for Long-Horizon Interaction - framework](res/2612.09450_framework.png)

*Result - Explicit and implicit control in interactive world models. Left: a key-controlled model receives a discrete action from a predefined set (here W, A, S, D); pressing W moves the viewpoint for*

![Recover, Then Reinforce: Post-Training Distilled World Models for Long-Horizon Interaction - result](res/2612.09450_result.png)

**Why this ranks #15**: 两阶段后训练：先把非蒸馏教师在交互数据上微调并把任务向量迁移给蒸馏生成器，再用 DAVPO 的双时间尺度优势（短程看紧随后果、长程看整段剩余影响）做强化；在 Lucy 实时视频世界模型的三种交互场景下，轨迹误差分别下降 73.6%、67.8% 与 21.3%。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- aigc_visual axis final count: 15
- Wild-cards in this axis: 0
- Figure assets: 2026-12-09/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-09_aigc_visual_entry.md`.
