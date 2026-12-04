# Mine Arxiv Daily Digest - 2026-12-04 (AIGC 视觉生成与编辑 Axis, 14 papers)

**Generated**: 2026-12-04 23:00 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-11-30,2026-12-01,2026-12-02,2026-12-03 (announced 2026-12-04 01:00 UTC)

**Batch window**: 2026-11-29T19:00:00Z .. 2026-12-03T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: aigc_visual (14 papers, base 15, cap 20)

**Directions**: aigc_generation (9), aigc_editing (0), aigc_rl (5)

**Selection**: 14 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 图像 / 视频 / 3D / 4D 内容的生成与编辑，以及面向视觉生成的 RL / 偏好优化与奖励模型

**Wild-card**: 0 篇 —— aigc_generation 232 篇、aigc_editing 72 篇、aigc_rl 34 篇够格候选都远超本轴 14 个名额；本轴的 14 个是四轴分配后剩下的，供给本身不缺，没有启用任何补位名额。

本轴 14 篇，低于 base 15——原因不在这一轴自己：llm_vlm 与 world_embodied 双双撞到上限 20（合计 40 篇），duplex_speech 拿走了它全部的 6 篇 rel≥9，剩下的 60 − 20 − 20 − 6 = 14 个名额才落到这一轴。结构是 aigc_generation 9 篇（基准 8）、aigc_editing 0 篇（基准 4）、aigc_rl 5 篇（基准 3）。

---

## AIGC 生成（图像 / 视频 / 3D / 4D） · `aigc_generation` (9 papers)

9 篇的主线是「把生成质量拆开看」。语义与结构：IRD 复用未提交 token 的自条件机制，ImageNet 256 上 FID 1.17，消融从 8.17 降到 2.18；TAN-VAE 让语义分支与细节分支用不同噪声强度，GenEval2 达 62.35 AM，胜过 11 个公开 VAE 基线。三维与资产：BLIP-3D 同时开源 646K 真实与 482K 合成 3D 资产，属性绑定正确率 90% 对 TRELLIS-text 的 58%；Complete3D 把重建与补全合到一框架，观测区 Chamfer 相对 GenRecon 降 22.6% 与 44.4%。效率与风险：S-Finish 只换最后一次更新就弥合 14% 到 48% 的四步 HPSv2.1 差距，而潜变量平方距离只少 2% 到 8%；Montage Risk 测出时序拼接能让单帧无害的 T2V 输出涌现全局有害语义，Veo3-fast 84.9% 被判有害。

### 1. Harnessing Intact Semantic Representation for Discrete Visual Generation

**arXiv**: [2612.03282](https://arxiv.org/abs/2612.03282) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, discrete-diffusion, semantic-guidance, self-conditioning, image-generation, masked-diffusion, State Key Laboratory of Human-Machine | **Categories**: cs.CV | **Pages**: 15

**Authors**: Yueming Pan; Xiaolong Sun; Tianci Bi; Yongjian Zhang; Jingwen Fu; Ruoyu Feng; Shuyuan Tu; He Zhang; Chang Liu; Nanning Zheng

**Affiliation**: State Key Laboratory of Human-Machine Hybrid Augmented Intelligence, Institute of Artificial Intelligence and Robotics, Xi'an Jiaotong University; Zhongguancun Academy; Independent; Fudan University

**Abstract**

> Discrete diffusion for visual generation offers a promising path toward unified multimodal modeling through its compatibility with language models and efficient parallel sampling. However, its image generation quality still lags behind continuous diffusion models. Recent advances in continuous diffusion have leveraged semantic priors from pretrained visual encoders to improve generation quality, yet their potential remains underexploited in discrete diffusion. In this paper, we propose Intact Semantic Representation-Guided Discrete Diffusion (IRD), a framework that jointly generates semantic representations and reconstruction-oriented image latents, leveraging high-level semantic guidance while preserving low-level image details. We observe that vanilla joint modeling can predict meaningful semantic information even at early denoising stages, yet progressive unmasking in discrete diffusion retains only a subset of predicted tokens, preventing complete semantic information from being carried forward and hindering generation quality. To overcome the limitation of incomplete propagation, we introduce a dedicated self-conditioning mechanism, which reuses previous-step uncommitted predictions to provide intact semantic guidance throughout the denoising process. Experiments on class-conditional ImageNet 256x256 demonstrate that IRD achieves a state-of-the-art FID of 1.17 among discrete diffusion methods, delivering generation quality comparable to leading continuous diffusion models. Code will be publicly available at https://github.com/yuemingPAN/IRD.

**Key findings**

- **Finding**: 在 ImageNet 256x256 类条件生成上，IRD 的 FID 为 1.17，位列离散扩散方法最优。
- **Inference**: 渐进式解掩只保留部分预测 token，说明语义信息传播不完整才是离散扩散落后于连续扩散的主因。
- **Recommendation**: 复现时应在自条件接口上复用未被提交的语义 token，而不是一味增加去噪步数。

**Key figures**

*Framework - (a) Overview of IRD. Our model jointly generates image and semantic representations via progressive unmasking, reusing previous predictions at still-masked positions to provide intact semantic guidance. (b) Diffusion performance comparison.*

![Harnessing Intact Semantic Representation for Discrete Visual Generation - framework](res/2612.03282_framework.png)

*Result - Full vs. Partial semantic predictions during denois- ing. The top row uses all predicted semantic tokens, while the bottom row uses only those retained after standard remasking.*

![Harnessing Intact Semantic Representation for Discrete Visual Generation - result](res/2612.03282_result.png)

**Why this ranks #1**: 离散扩散在 ImageNet 256x256 类条件生成上取得 FID 1.17，是该类方法最优；其关键在于自条件机制复用上一步未提交的语义 token，让语义预测完整传到去噪后半程，而不是靠增加步数。

---

### 2. The Montage Risk: Probing Emergent Semantic Harms in Text-to-Video Generation

**arXiv**: [2612.03512](https://arxiv.org/abs/2612.03512) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, text-to-video, safety-evaluation, semantic-risk, video-llm, risk-detection, School of Information Management | **Categories**: cs.AI, cs.CV | **Pages**: 15

**Authors**: Wenzhe Xu; Yunqi Xue; Zefeng Chen; Zhijiang Li; Jindong Gu

**Affiliation**: School of Information Management, Wuhan University; Torr Vision Group, University of Oxford

**Abstract**

> With the widespread dissemination of high-quality AI-generated videos on social media platforms, their potential safety risks have drawn increasing attention. However, the narrative mechanisms through which implicit harmful semantics emerge from temporal relationships in T2V generation remain insufficiently characterized. Inspired by the cinematographic theory of "Montage", we define a novel safety risk termed "Montage Risk". This phenomenon occurs when locally benign or neutral video segments are concatenated to induce or amplify globally harmful semantics through temporal correlation. Specifically, we systematize this risk into three narrative patterns: Semantic Anchoring, State Mutation, and Spatiotemporal Interleaving. Extensive experiments across six mainstream T2V models reveal that these patterns produce a substantial volume of disturbing content. For Veo3-fast alone, 84.9% of generated videos are rated as harmful on Montage Risk-inspired prompts, while both text and frame detectors trigger alarm rates below 6%. More alarmingly, current Video Large Language Models (Video LLMs) exhibit significant shortcomings in identifying such risks, achieving at most only 60.93% accuracy. To further address the challenge, we propose Transition-aware Semantic Bias Detection (TSBD), a lightweight, embedding-based screening method that identifies potential risks by quantifying harmful semantic shifts and narrative inconsistencies. TSBD achieves 77.36% detection accuracy, demonstrating the potential of temporal semantic relationships for lightweight risk screening.

**Key findings**

- **Finding**: Veo3-fast 在蒙太奇风险提示下 84.9% 的生成视频被判有害，六个受测模型的整体风险触发率宏平均为 55.0%。
- **Inference**: 局部无害片段经时序拼接才产生有害语义，因此逐帧或纯文本护栏在原理上覆盖不到这类风险。
- **Recommendation**: 评估 T2V 安全性时应补上按语义锚定、状态突变、时空交错三类拼接提示构造的测试集。

**Key figures**

*Framework - Conventional Harm vs. Montage Risk. Unlike Conventional harm intercepted by current filters, Montage Risk bypass guardrails by synthesizing globally toxic semantics.*

![The Montage Risk: Probing Emergent Semantic Harms in Text-to-Video Generation - framework](res/2612.03512_framework.png)

*Result - Three Montage Risk patterns. Locally benign scenes synthesize globally toxic semantics via Semantic Anchoring (a), State Mutation (b), and Spatiotemporal Interleaving (c). See Appendix D for*

![The Montage Risk: Probing Emergent Semantic Harms in Text-to-Video Generation - result](res/2612.03512_result.png)

**Why this ranks #2**: 在六个主流 T2V 模型上系统化「蒙太奇风险」：Veo3-fast 有 84.9% 的生成视频在对应提示下被判为有害，而文本与帧级检测器的触发率都低于 6%，说明逐帧过滤根本拦不住时序拼接涌现的全局有害语义。

---

### 3. Complete3D: Unified 3D Scene Reconstruction and Completion

**arXiv**: [2612.03578](https://arxiv.org/abs/2612.03578) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, 3d-scene-completion, scene-reconstruction, point-cloud, embodied-ai, simulation-ready, University of Illinois at Urbana-Champaign | **Categories**: cs.CV, cs.RO | **Pages**: 16

**Authors**: Zirui Wang; Weikai Huang; Jieyu Zhang; Xiang Li; James M. Rehg; Zhongzheng Ren

**Affiliation**: University of Illinois at Urbana-Champaign; University of Washington; University of North Carolina at Chapel Hill

**Abstract**

> Robot simulation and embodied AI require complete, faithful 3D environments, yet occlusions and limited viewpoint coverage leave real-world captures incomplete. Reconstruction methods recover observed surfaces but offer limited completion, while completion methods risk altering observed geometry. We present Complete3D, a unified framework for reconstruction and completion from captured or image-predicted point clouds, with optional posed images and layout guidance. Complete3D combines three innovations. First, it integrates spatially aligned multimodal evidence to distinguish observed surfaces, observed free space, and unknown regions. Second, decoded-space preservation objectives constrain structure, geometry, and appearance generation in observation-supported regions while allowing learned priors to complete unknown space, without additional inference-time optimization. Third, privileged teacher-student adaptation uses predictions from richer observations to train on sparse real captures without treating incomplete scans as complete ground truth. Using image-predicted point clouds, Complete3D reduces observed-region Chamfer distance relative to GenRecon by 22.6% on ScanNet++ and 44.4% on Replica, while increasing unobserved-region recall by 7.1 and 7.2 percentage points, respectively. By enabling point-goal navigation in completed scenes, Complete3D turns incomplete captures into functional simulation environments for embodied AI.

**Key findings**

- **Finding**: 以图像预测点云为输入时，Complete3D 在 ScanNet++ 和 Replica 上观测区 Chamfer 距离比 GenRecon 低 22.6% 和 44.4%，未观测区召回率提升 7.1 和 7.2 个百分点。
- **Inference**: 先区分已观测面、已观测自由空间与未知区域，再只在观测区加保持约束，比直接补全更不容易改动已建几何。
- **Recommendation**: 给具身智能造仿真环境时，可先用不完整扫描做输入，补全未知空间后直接用点目标导航验证。

**Key figures**

*Framework - We introduce Complete3D, a unified model for 3D scene reconstruction and completion from posed images, partial point clouds, and layouts. Given captured or image-predicted point clouds, our*

![Complete3D: Unified 3D Scene Reconstruction and Completion - framework](res/2612.03578_framework.png)

*Result - Overview of Complete3D. Partial point clouds, posed images, and layout boxes are encoded into spatially aligned features and fused to condition scene generation. During training, the flow tr*

![Complete3D: Unified 3D Scene Reconstruction and Completion - result](res/2612.03578_result.png)

**Why this ranks #3**: 把重建与补全统一到一个生成式框架：在 ScanNet++ 与 Replica 上观测区 Chamfer 距离相对 GenRecon 分别降低 22.6% 与 44.4%，未观测区召回率提升 7.1 与 7.2 个百分点，且无需推理期优化。

---

### 4. What Survives the Noise? Latent Diagnostics and Target-Aware Noising

**arXiv**: [2612.03758](https://arxiv.org/abs/2612.03758) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, vae, latent-diffusion, tokenizer, semantic-alignment, noise-robustness, Kandinsky Lab | **Categories**: cs.CV, cs.LG | **Pages**: 21

**Authors**: David Chikovani; Kirill Malakhov; Ilya Vasiliev; Valeria Kobenko; Denis Parkhomenko

**Affiliation**: Kandinsky Lab

**Abstract**

> Learning a variational autoencoder (VAE) for latent diffusion requires balancing faithful reconstruction with representations that are easy to generate. We analyze how latent spatial structure, spectral power, and semantic robustness relate to generation quality. The strongest tokenizers in our study share characteristic correlation and spectral profiles, and revisiting REPA-E shows that retaining noisy semantic alignment while removing its full generative branch improves downstream quality. These insights motivate TAN-VAE (Target-Aware Noising), which assigns stronger corruption to semantic alignment and milder corruption to detail preservation. The two targets thus impose different robustness requirements on a shared latent representation. Assigning cleaner inputs to the detail branch improves reconstruction while retaining noise robustness; allocation controls show gains in prompt following and FD-CLIP over shared-noise and semantic-only training. At 100K generator training steps under DiffusionBench, TAN-VAE outperforms 11 public VAE baselines on GenEval2 (62.35 AM) and both CLIP and DINOv2 Fréchet distances. It also ranks first or second on all reconstruction metrics across two evaluation datasets.

**Key findings**

- **Finding**: 在 100K DiT 训练步的 DiffusionBench 协议下，TAN-VAE 在 GenEval2 上取得 62.35 AM，超过 11 个公开 VAE 基线，并同时拿到最优的 CLIP 与 DINOv2 特征距离。
- **Inference**: 语义对齐分支与细节重建分支需要不同的鲁棒性，用同一噪声强度同时训练两者会一起拖垮提示跟随与画质。
- **Recommendation**: 更换潜空间 tokenizer 时应按语义对齐加噪重、细节保真加噪轻的原则重新分配噪声，别沿用共享噪声配方。

**Key figures**

*Framework - TAN-VAE improves prompt following and visual quality. Compared with FLUX.2-VAE [3], TAN-VAE achieves (a) stronger prompt following, measured by GenEval2, and (b) better final visual quality,*

![What Survives the Noise? Latent Diagnostics and Target-Aware Noising - framework](res/2612.03758_framework.png)

*Result - CDS tracks human preference in 2B text-to-image generation. Each point represents one of 17 tokenizers and its generator’s BT visual-quality score; the dashed line shows a least- squares fit*

![What Survives the Noise? Latent Diagnostics and Target-Aware Noising - result](res/2612.03758_result.png)

**Why this ranks #4**: 对 VAE 潜空间做诊断后提出目标感知加噪 TAN-VAE：在 100K 生成器训练步数下胜过 11 个公开 VAE 基线，GenEval2 达到 62.35 AM，并在 CLIP 与 DINOv2 两种 Fréchet 距离上同时占优。

---

### 5. BLIP-3D: Fully Open Recipe and Data for Unified Text-to-3D and Image-to-3D Generation

**arXiv**: [2612.04855](https://arxiv.org/abs/2612.04855) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, text-to-3d, image-to-3d, multi-view-3d, 3d-asset-generation, open-dataset, University of Washington | **Categories**: cs.CV | **Pages**: 34

**Authors**: Weikai Huang; An Yan; Luyu Yang; Jieyu Zhang; Ziqi Ma; Sijun Li; Jared Darlington; Hongqiao Chen; Bohao Chen; Chenhao Zheng; Letian Zhang; Silvio Savarese

**Affiliation**: University of Washington; Caltech; UNC-Chapel Hill; Salesforce AI Research

**Abstract**

> Generating 3D assets from text, images, or multiple views requires reconciling semantic understanding with geometric precision. Yet existing 3D generators largely specialize in individual input modalities, and it remains unclear how to unify them without sacrificing generation quality. We introduce BLIP-3D, a unified model for text-to-3D, image-to-3D, and multi-view-to-3D generation. BLIP-3D conditions a shared native 3D generator on complementary vision-language and dense visual representations. To train it, we release two datasets: BLIP3D-Real, 646K real assets sampled from Sketchfab and Software Heritage that we filter, clean, and annotate with multi-granularity captions and per-part material descriptions, and BLIP3D-Synthetic, 482K new synthetic assets for concepts that real collections lack. Beyond unifying these tasks, we systematically investigate the representations, architectures, and data needed for unified 3D generation. Our analysis reveals that dense visual features are essential for geometric fidelity, while vision-language representations improve material generation and compositional understanding. Surprisingly, text and images largely share the same generative computations, but fusing the stages of 3D generation offers little benefit over a cascaded architecture. Across three tasks, BLIP-3D outperforms strong open baselines: in image-to-3D it improves geometry and all seven material metrics, and annotators prefer it in 60% of comparisons, against 22% for the next model; in text-to-3D it is closest to the reference objects, preferred in 67% of comparisons, and binds attributes to the right parts in 90% of compositional prompts, against 58% for TRELLIS-text; and with four unposed views it raises opposite-side similarity from .804 to .858. We release weights, data, benchmark, and code.

**Key findings**

- **Finding**: 图像转 3D 中标注者偏好 BLIP-3D 的比例为 60%，次优模型只有 22%；文本转 3D 的组合式提示属性绑定正确率为 90%，TRELLIS-text 为 58%。
- **Inference**: 稠密视觉特征主要决定几何精度，视觉语言表征主要改善材质与组合理解，两类条件缺一不可。
- **Recommendation**: 复现统一 3D 生成时需同时准备稠密视觉特征与视觉语言特征，只用其中一类会明显掉点。

**Key figures**

*Framework - BLIP-3D asset showcase. A curated gallery of image-to-3D outputs spanning stylized characters, architecture, vehicles, and objects with varied surface materials, rendered with physically bas*

![BLIP-3D: Fully Open Recipe and Data for Unified Text-to-3D and Image-to-3D Generation - framework](res/2612.04855_framework.png)

*Result - BLIP-3D architecture: one conditioning interface serves text, single-image, and multi-view input. (a) Training: frozen Qwen3-VL and DINOv3 encoders turn the input into condition tokens h(c),*

![BLIP-3D: Fully Open Recipe and Data for Unified Text-to-3D and Image-to-3D Generation - result](res/2612.04855_result.png)

**Why this ranks #5**: 发布 BLIP3D-Real 646K 与 BLIP3D-Synthetic 482K 两套数据并统一文本、单图与多视图生成：图像转 3D 的人工偏好 60%（次优仅 22%），文本转 3D 的属性绑定正确率 90%，多视图相反面相似度从 .804 升到 .858。

---

### 6. What to Cache for Consistent Autoregressive Video Generation

**arXiv**: [2612.04959](https://arxiv.org/abs/2612.04959) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, kv-cache, autoregressive-video, long-horizon, visual-consistency, streaming, Philo AI | **Categories**: cs.CV | **Pages**: 37

**Authors**: Yishan Huang; Xiaoxi Liang; Haonan An; Jiasheng Zhang; Renlong Chen

**Affiliation**: Philo AI; University of Hong Kong; City University of Hong Kong

**Abstract**

> In autoregressive video generation, the historical key-value (KV) cache is crucial for long-term visual consistency, yet GPU memory and real-time constraints require it to remain bounded. Between the initial sink and recent window lies middle KV, which spans most of the history during long rollouts yet remains poorly understood, and is typically discarded or selected using online attention or similarity. Through extensive empirical analysis across diverse video generation backbones, we establish that retaining middle KV causally improves long-range consistency and reveal two key findings. (1) Attention to middle KV is broadly distributed rather than concentrated on specific historical frames or prompt-transition boundaries. (2) Middle KV serves as a continuous visual reference whose cached errors also propagate to later frames, so selecting history by similarity to the latest generated state risks reinforcing accumulated visual drift. Based on these findings, we propose SedimentKV, a training-free, content-agnostic KV-cache policy. SedimentKV maintains a bounded KV cache online during unknown-length video rollouts, preserving broad coverage of middle history while favoring earlier visual references with less accumulated drift. Extensive image-to-video and text-to-video evaluations up to 240 seconds across diverse backbones show that SedimentKV consistently improves long-horizon visual consistency while preserving visual quality, motion smoothness, and instruction following.

**Key findings**

- **Finding**: 在 128 条提示、240 秒的 MovieGenBench 子集上，SedimentKV 主体一致性为 97.27、主体跨片段相似度为 80.83，高于 Deep Forcing 的 96.83 与 78.00。
- **Inference**: 按与当前状态的相似度挑选历史会强化已累积的视觉漂移，缓存策略应偏向保留更早、漂移更小的视觉参照。
- **Recommendation**: 做长时自回归视频时可把缓存预算切成 sink、recent 窗口和中间蓄水池三段，并用早期时间加权抽样维持覆盖度。

**Key figures**

*Framework - SedimentKV improves long-horizon visual consistency and instruction following. Left: a 240s example. Right: 128 prompts at 240s. Visual consistency: mean oﬀicial VBench- Long subject/backgro*

![What to Cache for Consistent Autoregressive Video Generation - framework](res/2612.04959_framework.png)

*Result - Retaining middle KV improves identity consistency. ArcFace similarity over 60s with middle KV visible (orange) or masked (purple), holding sink and recent KV fixed. Columns show backbones; t*

![What to Cache for Consistent Autoregressive Video Generation - result](res/2612.04959_result.png)

**Why this ranks #6**: 把自回归视频的 KV 缓存拆成 sink、middle、recent 三段后实测：middle KV 的注意力是弥散分布而非集中在个别帧，在 240 秒、128 条提示的 MovieGenBench 子集上主体一致性 97.27、主体跨片段相似度 80.83，均高于对比方法。

---

### 7. Rethinking the Final Update: Recovering Quality in Few-Step Diffusion with Distilled Students

**arXiv**: [2612.05142](https://arxiv.org/abs/2612.05142) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, few-step-diffusion, distillation, sampler, hpsv2, human-preference, Nanyang Technological University | **Categories**: cs.CV | **Pages**: 32

**Authors**: Jing Wang; Dehui Lin; Chen Liu; Jovin Ng; Chee Keong Kwoh; Zhuoyi Lin

**Affiliation**: Nanyang Technological University; Agency for Science, Technology and Research (A*STAR)

**Abstract**

> In few-step text-to-image diffusion, DDIM, DPM-Solver++ and flow-matching Euler end with an update that returns the denoiser's posterior-mean estimate, averaging out the detail the last noisy latent leaves undecided. Keeping the preceding trajectory fixed and replacing only this update by the ODE solution from the same latent closes 14-48% of the four-step HPSv2.1 gap to a long run on SD1.5, SDXL, SD3 and FLUX.1-dev, yet removes only 2-8% of the squared distance to the long run's image: the last update mainly decides how well the image is rendered. A distilled student approximates this solution in one evaluation. Our Student Finish (S-Finish) keeps the teacher's first N-1 updates and computes the last with the model's public distilled student, without training or added network evaluations. Blind human raters preferred S-Finish over the teacher's own last update on held-out prompts in 85% and 87% of non-tie judgements on SD1.5 (Hyper-SD, LCM) and in 64% on SD3, and it raises HPSv2.1 by 0.008-0.038 on all four models. At equal cost, the student alone scores higher on learned preference, but on SD1.5 S-Finish stays closer to real photographs: on held-out COCO prompts, seven evaluations with the Hyper-SD finish reach the KID of the 50-evaluation teacher.

**Key findings**

- **Finding**: 把最后一步更新换成同一潜变量上 32 个教师子步的 ODE 解后，四步采样在 SD1.5、SDXL、SD3、FLUX.1-dev 上弥合了 48%、23%、17%、14% 的 HPSv2.1 差距，但潜变量平方距离只减少 7%、8%、3%、2%。
- **Inference**: 少步扩散与长跑结果的主要差别集中在最后一次更新的渲染质量上，而不是前几步已经定下的内容上。
- **Recommendation**: 手上有现成蒸馏学生模型时可直接把它接到最后一步，不必重新训练，也不增加网络前向次数。

**Key figures**

*Framework - Same first three updates; only the final update changes. Left: the teacher’s four-step sampler (8 network evaluations, NFE). Right: our S-Finish, which computes the last update with one call*

![Rethinking the Final Update: Recovering Quality in Few-Step Diffusion with Distilled Students - framework](res/2612.05142_framework.png)

*Result - Terminal headroom at N=4 (development split). Re- placing only the last update by x⋆, the result of 32 teacher sub-steps from the same latent, improves how the image is rendered, not what it*

![Rethinking the Final Update: Recovering Quality in Few-Step Diffusion with Distilled Students - result](res/2612.05142_result.png)

**Why this ranks #7**: 只替换少步采样的最后一次更新：在 SD1.5、SDXL、SD3、FLUX.1-dev 上可弥合 14-48% 的四步 HPSv2.1 差距，却只消掉 2-8% 的潜变量平方距离，说明最后一步主要决定成像渲染而非画面内容。

---

### 8. RadGB: Joint Radar-RGB Driving Video Generation, Rain or Shine

**arXiv**: [2612.05501](https://arxiv.org/abs/2612.05501) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, radar-generation, driving-simulator, video-diffusion, sensor-fusion, adverse-weather, Technion | **Categories**: cs.CV | **Pages**: 24

**Authors**: Merav Keidar; Tzofi Klinghoffer; Tomer Borreda; Or Litany

**Affiliation**: Technion; MIT; NVIDIA

**Abstract**

> Generative simulators for driving produce mostly camera video, leaving out radar, which measures range and radial velocity directly, even in darkness and glare, where cameras degrade. Existing radar generators derive radar from camera or LiDAR data, so a radar scenario can be specified only through that sensor. In poor visibility, the camera carries too little of the scene to specify a safety-critical event such as a truck braking 50 m ahead, and so does the radar derived from it. We present RadGB, to our knowledge the first generative model of joint camera and radar sequences. The user describes a scene with any combination of 3D object boxes over time, ego trajectory, text, and camera frames, and RadGB generates both sensors from it, keeping the radar tied to the scene even when the camera sees little. Building on a pretrained video diffusion model, we find, strikingly, that video pretraining transfers to radar, which the model never saw, halving the Doppler error compared with random initialization. On MAN TruckScenes, a camera-radar detector trained on real data keeps 70% of its real-data mAP on our scenes in poor visibility, versus 29% on scenes from a cascade of existing video and camera-to-radar generators retrained with the same inputs. On nuScenes, with a different vehicle and radar, a camera-radar detector keeps 84% on our scenes, versus 52%. Added to limited real data, our scenes improve fusion detection by 3.6 mAP, and editing the scene description changes both sensors. Together, these results make it practical to train and test radar perception across scenarios and visibilities, specified directly rather than through a camera.

**Key findings**

- **Finding**: 在 MAN TruckScenes 上，真实数据训练的相机-雷达检测器在 RadGB 场景的差能见度下仍保留 70% 真实 mAP，级联基线只有 29%；nuScenes 上则是 84% 对 52%。
- **Inference**: 视频预训练知识可以迁移到模型从未见过的雷达模态，联合生成比先出相机再转雷达的级联更能保住安全关键事件。
- **Recommendation**: 要构造低能见度驾驶训练数据，直接用 3D 框、自车轨迹和文本指定场景，别把摄像头画面当唯一条件。

**Key figures**

*Framework - We propose RadGB, a single video diffusion model that jointly generates consistent radar and RGB video from flexible inputs: 3D boxes, ego trajectory, text, and/or camera frames. Left: Edita*

![RadGB: Joint Radar-RGB Driving Video Generation, Rain or Shine - framework](res/2612.05501_framework.png)

*Result - Overview of RadGB. One diffusion transformer (DiT) jointly generates camera video and radar. Inputs (all optional): observed camera frames, 3D boxes, text, and ego trajectory. Denoising: the*

![RadGB: Joint Radar-RGB Driving Video Generation, Rain or Shine - result](res/2612.05501_result.png)

**Why this ranks #8**: 首个相机与雷达联合生成的驾驶视频模型：在 MAN TruckScenes 差能见度下真实数据训练的检测器仍保留 70% 的真实 mAP，级联基线只剩 29%；换到 nuScenes 是 84% 对 52%，且视频预训练可把多普勒误差减半。

---

### 9. AnyFlow 2.0: Large-Scale Video Diffusion Distillation with Distributional Trajectory Regression

**arXiv**: [2612.05524](https://arxiv.org/abs/2612.05524) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, diffusion-distillation, flow-matching, data-free, curvature-head, video-generation, NVIDIA | **Categories**: cs.CV | **Pages**: 18

**Authors**: Yuchao Gu; Guian Fang; Yiren Song; Junyi Wu; Lan Chen; Jingyu Xin; Yuxin Jiang; Guanqi Zhan; Liming Lu; Junyu Chen; Wenhang Ge; Qi Mao

**Affiliation**: NVIDIA

**Abstract**

> Joint trajectory and distribution distillation aims to preserve teacher dynamics and diversity while correcting distributional drift in few-step diffusion models. However, prior joint distillation methods such as AnyFlow still suffer from diversity loss. We attribute this to insufficient guidance within large transitions and the application of trajectory and distribution supervision to different states. To address these limitations, we introduce AnyFlow 2.0, a single-stage diffusion distillation framework trained with distributional trajectory regression (DTR). The key idea of DTR is that trajectory and distribution supervision complement each other when applied to the same on-policy student states. Specifically, we continuously parameterize the student's output trajectory within each large transition and jointly apply trajectory and distribution supervision to the same intermediate states along this trajectory. By narrowing the gap between student and teacher state distributions, DTR enables more accurate teacher velocity feedback and yields more stable generation than pure velocity regression. We further introduce a parameterized fake score to mitigate distribution mixing in standard fake-score estimation, providing more accurate distributional supervision. Experiments demonstrate the benefits of joint supervision in AnyFlow 2.0, which outperforms pure trajectory-based and distribution-based methods as well as prior joint distillation baselines, achieving state-of-the-art data-free distillation across text-to-image, text-to-video, and omnimodal diffusion models ranging from 5.6B to 33B parameters. When extended to autoregressive video diffusion post-training, AnyFlow 2.0 demonstrates superior trajectory initialization in video world models and streaming generative rendering.

**Key findings**

- **Finding**: 在 FLUX.1-Dev 文生图上 AnyFlow 2.0 用 4 步取得 OneIG-EN 42.51，接近教师 32 步的 43.73，高于 SMD 的 42.09 与 pi-Flow 的 41.15。
- **Inference**: 先前的联合蒸馏仍有多样性损失，是因为轨迹监督落在教师状态而分布监督落在学生 rollout，两者从未在同一状态上对齐。
- **Recommendation**: 做少步视频扩散蒸馏时可把轨迹与分布监督都挂到同一条学生轨迹的中间状态，并按外推区间参数化 fake score。

**Key figures**

*Framework - Quantitative Performance of AnyFlow 2.0 for Diffusion Distillation. AnyFlow 2.0 achieves superior performance in both data-free bidirectional diffusion distillation (a–d) and autoregressive*

![AnyFlow 2.0: Large-Scale Video Diffusion Distillation with Distributional Trajectory Regression - framework](res/2612.05524_framework.png)

*Result - Overview of AnyFlow 2.0 Paradigm. Compared with the on-policy velocity regression base- line in (a), the curvature head in (b) parameterizes each student step as a continuous trajectory, en*

![AnyFlow 2.0: Large-Scale Video Diffusion Distillation with Distributional Trajectory Regression - result](res/2612.05524_result.png)

**Why this ranks #9**: 把轨迹监督与分布监督同时施加在同一条 on-policy 学生轨迹的中间状态上，single-stage 的 DTR 在 5.6B 到 33B 的文生图、文生视频与全模态模型上都取得最好的免数据蒸馏结果，OneIG-EN 上 4 步 42.51 逼近教师 32 步的 43.73。

---

## 面向视觉生成的 RL 与奖励模型 · `aigc_rl` (5 papers)

5 篇都在改「奖励或监督从哪来」。CodingDINO 把视觉重写成可执行程序再渲染回读自训练，12 项主指标拿下 10 项第一，单次生成变体仍保留 85.4% 质量；Backward Drifting 用后向微分方程格式做一步生成器的奖励微调，SANA-Sprint 上 GenEval 从 0.73 升到 0.86。组合奖励：Pictor-27B 对比只看图、只看程序与两者同看三种奖励，GenEval2 GM 比只看程序（15.5）、只看图（14.3）都好，领先基座 18.0。反事实：CoFI 用负向提示撬出首个成功，把留出要求满足率从 39.8% 提到 43.9%。Xiaomi-Robotics-U1 则把 34B 多视图编辑器的编辑观测直接回灌策略，真机 OOD 成功率从 11.1% 升到 82.2%。

### 10. CodingDINO: Learning to Represent What We See as Code with Agentic Reinforcement Learning

**arXiv**: [2611.40817](https://arxiv.org/abs/2611.40817) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_rl` | **Tags**: AIGC-visual, agentic-reinforcement-learning, code-representation, visual-reconstruction, grpo, multi-turn, XPeng | **Categories**: cs.CV, cs.LG | **Pages**: 27

**Authors**: Qize Yu; Hanzhen Zhang; Yue Chen; Jiarui Lu; Tianxing Chen; Siqiao Huang; Wenxuan Song; Minghua He; Yuran Wang; Junbo Niu; Zhengyu Jia; Zhihui Shang

**Affiliation**: XPeng Inc.; Peking University; The University of Hong Kong; Chinese Academy of Sciences; Tsinghua University

**Abstract**

> Representations matter. Frontier LLMs increasingly solve complex tasks by writing and executing code, raising the question of how visual inputs can be represented in the same medium. Reconstructing images and videos as executable programs makes appearance, geometry, and temporal dynamics explicit, yielding compositional representations that LLMs can directly inspect, reason over, and edit. Existing vision-to-code methods largely emphasize single-pass generation or inference-time refinement, leaving a gap between using visual feedback and learning from it. We introduce CodingDINO, a unified agentic reinforcement learning (RL) framework for learning internal visual representations through code-based reconstruction. Inspired by DINO, our approach uses observation-to-render consistency as a general learning principle across 2D and 3D images and videos. A unified harness executes and renders SVG, HTML, ThreeJS, Blender, and animation programs, returning visual renders alongside execution diagnostics. Starting from supervised fine-tuning on verified teacher trajectories, multi-turn RL trains the agent to write, render, inspect, and revise code in this harness. Each trajectory is rewarded by execution validity and visual consistency with the target, measured using frozen DINO features and relative depth. Across six image-to-code and video-to-code benchmarks, CodingDINO rivals frontier LLMs such as Opus 5.5 and GPT-6 Astra, ranking first on 10 of 12 headline metrics and in the top three on 10. With no rendering feedback at all, its single-pass variant CodingDINO-Single retains 85.4% of this quality on average. These results position code-based reconstruction as a route to learning reusable internal visual representations, extending DINO's representational ambition to language models that reason and act through code.

**Key findings**

- **Finding**: 六个图像与视频转代码基准上 CodingDINO 的 12 项主指标中有 10 项第一、10 项前三，在 Code2Video-Compass 上取得 0.837 AF 与 0.520 MF，超过 Opus 5.5 的 0.787 与 0.445。
- **Inference**: 用看到的内容与代码渲染结果之间的一致性做奖励，可以在没有源代码标注的情况下把视觉理解内化进模型自身。
- **Recommendation**: 想把感知转成可推理的内部表征时，可先让模型写渲染程序再用渲染回读监督，而不是直接回归像素。

**Key figures**

*Framework - CodingDINO represents what we see as code. Top: 2D/3D image and video inputs paired with program renders. Bottom: the training consistency loop (left) and comparison with the base model and f*

![CodingDINO: Learning to Represent What We See as Code with Agentic Reinforcement Learning - framework](res/2611.40817_framework.png)

*Result - CodingDINO framework. (a) The unified harness lets the agent write, render, inspect, and revise programs using rendered images and execution diagnostics. (b) After SFT on verified teacher tra*

![CodingDINO: Learning to Represent What We See as Code with Agentic Reinforcement Learning - result](res/2611.40817_result.png)

**Why this ranks #10**: 把视觉输入重写成可执行程序（SVG、HTML、ThreeJS、Blender、动画）并用多轮 RL，以执行有效性与冻结 DINO 特征加相对深度的一致性为奖励，六个图像与视频转代码基准上 12 项主指标拿下 10 项第一，与 Opus 5.5、GPT-6 Astra 同档。

---

### 11. Xiaomi-Robotics-U1: Controllable Multi-View Generation and Editing for Embodied Intelligence

**arXiv**: [2612.01730](https://arxiv.org/abs/2612.01730) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_rl` | **Tags**: AIGC-visual, embodied-ai, multi-view-editing, vlm-reward, grpo, robot-policy, Xiaomi Robotics | **Categories**: cs.RO | **Pages**: 43

**Authors**: Xinghang Li; Jiahang Cao; Jun Guo; Jingen Qu; Jiaxi Song; Hang Lai; Qiwei Li; Long Qian; Yingbo Tang; Hongyu Yan; Xiaoshen Han; Xi Chen

**Affiliation**: Xiaomi Robotics

**Abstract**

> Visual diversity is essential for learning robot policies from limited demonstrations, but language-controlled editing must preserve fine details and consistency across robot cameras. We present Xiaomi-Robotics-U1, a 34B-parameter autoregressive model for embodied multi-view editing. To our knowledge, U1 is the first general embodied editor to support shape-preserving transfer, replacement, addition, removal, and spatial movement through a single interface that takes multi-view images and an instruction and returns edited multi-view images. This extends style transfer conditioned on intermediate representations to a broader range of scene edits. We train U1 jointly on editing, state-conditioned multi-view scene generation from robot proprioception and scene descriptions, and general image synthesis. This teaches the model robot arm configurations and cross-camera geometry. We then refine editing control with VLM-rewarded GRPO and self-distillation. On a 336-case benchmark scored by Gemini 4 Argon, U1 achieves the highest scores for instruction following (6.75/10) and multi-view consistency (6.54/10) among nine general editors, including Nano Banana 2.1 and GPT-Image-2.5-Sunburst. Co-training XR-1 policies on edited observations without downstream filtering raises out-of-distribution success from 4.4% to 16.3% across 12 simulated generalization tasks in RoboDojo and from 11.1% to 82.2% across five real-robot tasks, with 1-8 hours of demonstrations per real-robot task. The augmented policies also follow instructions more reliably under visual shifts, selecting target objects while ignoring distractors. Code and checkpoints are available at https://robotics.xiaomi.com/xiaomi-robotics-u1.html.

**Key findings**

- **Finding**: 在 336 例多视图编辑基准上 U1 的指令遵循为 6.75/10、多视图一致性为 6.54/10，在九个通用编辑器中最高；用其编辑观测共训策略后真机 OOD 成功率从 11.1% 升到 82.2%。
- **Inference**: 与机器人本体状态联合训练让编辑结果自带机械臂构型与跨相机几何，因此编辑数据可直接当策略增广而无需下游过滤。
- **Recommendation**: 具身数据不足时可用这类多视图编辑器造增广观测，但每个真机任务仍需 1 至 8 小时真实示范。

**Key figures**

*Framework - Overview of Xiaomi-Robotics-U1, a unified autoregressive framework for embodied multi-view editing co- trained with state-conditioned scene generation. Scene Generation: conditioned on text-s*

![Xiaomi-Robotics-U1: Controllable Multi-View Generation and Editing for Embodied Intelligence - framework](res/2612.01730_framework.png)

*Result - Unified autoregressive architecture and decoding schemes of Xiaomi-Robotics-U1. Multimodal task inputs are serialized into a shared token sequence and trained with next-token cross-entropy. (*

![Xiaomi-Robotics-U1: Controllable Multi-View Generation and Editing for Embodied Intelligence - result](res/2612.01730_result.png)

**Why this ranks #11**: 34B 自回归模型用 VLM 奖励的 GRPO 加自蒸馏精修多视图编辑控制：在 336 例基准上指令遵循 6.75/10、多视图一致性 6.54/10 均为九个通用编辑器最高，编辑观测回灌策略后真机 OOD 成功率从 11.1% 提到 82.2%。

---

### 12. Code-based Image Generation: Benchmarking, Baselines, and Improved Rewards

**arXiv**: [2612.02434](https://arxiv.org/abs/2612.02434) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_rl` | **Tags**: AIGC-visual, code-based-generation, reward-design, grpo, llm-judge, post-training, Australian National University | **Categories**: cs.CV | **Pages**: 21

**Authors**: Nicole Wang; Zhanhao Liang; Xingjian Leng; Liang Zheng

**Affiliation**: Australian National University

**Abstract**

> Recent improvements in the coding ability of language models have made code an emerging paradigm for image generation: the model writes a program, and a renderer turns it into an image. We benchmark frontier and open-weight LLMs on code-based image generation (CIG) and ask two further questions: 1) can open-source LLMs learn this capability from stronger models through post-training, and 2) does having a program enable a better reward for training? To answer them, we post-train open-source LLMs in two stages: distillation with supervised fine-tuning from a mixture of stronger teachers, then reinforcement learning with GRPO. We compare rewards that differ only by what the judge is shown: the image, the program, or both. We find that 1) after post-training, our model, Pictor-27B, matches or beats its teacher mix on GenEval2 and PRISM-Bench. 2) The program does enable a better reward: the model trained with the judge shown both image and program gains 18.0 GenEval2 GM points over its base model, against 15.5 for the program alone and 14.3 for the image alone. People also prefer its images to those of the image-only model. We analyse why. The image alone does not show what a shape is meant to be, and the program alone does not show whether it is visible in the render. Shown both, the judge can verify the intent of the program against the rendered image. Code, data and models are available at https://codeimagegen.github.io.

**Key findings**

- **Finding**: 以 GenEval 分数为目标奖励后训练的 Pictor-27B，GenEval2 GM 相对基线提升 18.0 分，只看程序与只看图像的奖励分别只提升 15.5 与 14.3 分；其 GenEval2 AM 经 SFT 由 60.2 升到 73.4。
- **Inference**: 图像说明不了形状本应是什么，程序说明不了元素是否真的渲染出来，只有两者同时可见判官才能核对意图与结果是否对应。
- **Recommendation**: 奖励若来自 LLM 判官，尽量把结构化表示如代码与渲染结果同时喂给判官，而不是只给其中之一。

**Key figures**

*Framework - Sample images from Pictor-27B, our post-trained Qwen3.8-27B model. Every image is a program. The model writes JavaScript from a text prompt, and a fixed renderer draws it. It can be read, ed*

![Code-based Image Generation: Benchmarking, Baselines, and Improved Rewards - framework](res/2612.02434_framework.png)

*Result - IR and PR fail in different ways. Each panel shows a prompt, the rendered image, and the judge’s answer when it sees the program, the image, or both. (a) The image shows five bears. IR count*

![Code-based Image Generation: Benchmarking, Baselines, and Improved Rewards - result](res/2612.02434_result.png)

**Why this ranks #12**: 系统比较只看图、只看代码、图与代码同看三种奖励输入：图加代码组合让 GenEval2 GM 相对基线提升 18.0 分，高于只看代码的 15.5 与只看图的 14.3，两阶段后训练出的 Pictor-27B 在 GenEval2 上超过其教师混合。

---

### 13. Reward Fine-tuning of One-step Generators via Backward Drifting

**arXiv**: [2612.03760](https://arxiv.org/abs/2612.03760) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_rl` | **Tags**: AIGC-visual, reward-fine-tuning, one-step-generator, wasserstein-gradient-flow, optimal-transport, stable-optimization, Sungkyunkwan University | **Categories**: cs.AI, cs.LG | **Pages**: 17

**Authors**: Jiwoo Yoon; Hyunsoo Song; Hoseong Hwang; Jaehoon Hahm; Kyumin Choi; Minjung Gim; Jaewoong Choi

**Affiliation**: Sungkyunkwan University; National Institute for Mathematical Sciences; University of Illinois Urbana-Champaign

**Abstract**

> Reward fine-tuning of one-step generators remains challenging, since existing alignment methods typically rely on tractable likelihoods or multi-step sampling trajectories, neither of which is available in one-step generators. To overcome this, recent works adopt drifting frameworks, which can be understood as a forward Euler discretization of a Wasserstein gradient flow (WGF) toward the target distribution. However, the forward Euler scheme is sensitive to the regularity of the energy, guaranteeing enegy decrease only for smooth energies with sufficiently small step sizes. In this work, we propose Backward Drifting, a stable post-training method for one-step generators based on the backward Euler discretization of the WGF, i.e., the JKO scheme. The backward scheme decreases the energy at every step for any step size and requires no smoothness of the energy. By formulating each JKO step as an unbalanced optimal transport problem, we derive a regression objective that requires neither adversarial training nor reward gradients. On 2D synthetic data, Backward Drifting converges stably across step sizes even when the forward method diverges. Across various image scales and rewards, Backward Drifting performs competitively with existing reward-gradient-free methods. In particular, it achieves state-of-the-art performance on SANA-Sprint with GenEval as the target reward.

**Key findings**

- **Finding**: 在 1024x1024 的 SANA-Sprint 1.6B 上以 GenEval 为目标奖励，Backward Drifting 把总分从 0.73 提到 0.86，位置项从 0.54 提到 0.86，高于 RWTD 的 0.80 与 DrPO 的 0.75。
- **Inference**: 前向漂移只在能量光滑且步长足够小时保证能量下降，而 KL 散度不满足该条件，改用 JKO 后向格式才真正稳定。
- **Recommendation**: 做一步生成器的奖励微调时可直接套用后向漂移格式，既不需要奖励梯度也不需要对抗训练。

**Key figures**

*Framework - Qualitative comparison of samples generated by models post-trained with GenEval as a target reward. For each prompt, all models generate from the same random seed. SANA-Sprint [6] and RWTD [*

![Reward Fine-tuning of One-step Generators via Backward Drifting - framework](res/2612.03760_framework.png)

*Result - Forward vs. backward particle simulation on a 2D reward-tilted target. (Left) Energy map Fσ(ρK) over step size h and temperature α. (Middle) Energy trajectory Fσ(ρk) at α = 0.1. (Right) Targ*

![Reward Fine-tuning of One-step Generators via Backward Drifting - result](res/2612.03760_result.png)

**Why this ranks #13**: 把奖励微调从 WGF 的前向 Euler 改成后向 Euler 即 JKO 格式，每一步在任意步长下都保证能量下降：SANA-Sprint 1.6B 上以 GenEval 为目标奖励时总分从 0.73 提到 0.86，位置项 0.54 到 0.86，超过 RWTD 的 0.80。

---

### 14. Counterfactual First-Success Injection for Text-to-Image Diffusion RL

**arXiv**: [2612.05897](https://arxiv.org/abs/2612.05897) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_rl` | **Tags**: AIGC-visual, group-relative-rl, text-to-image, reward-hacking, counterfactual-guidance, exploration, Yonsei University | **Categories**: cs.CV | **Pages**: 22

**Authors**: Hayeon Jeong; Jong-Seok Lee; Cho-Jui Hsieh

**Affiliation**: Yonsei University; University of California, Los Angeles

**Abstract**

> Group-relative reinforcement learning (RL) has been widely used to post-train text-to-image models. These methods sample multiple images for one prompt and learn from differences in their rewards. For text-image alignment, the reward often comes from a vision-language model (VLM) judge that checks each requirement of the prompt. However, when no image satisfies a requirement, that requirement provides no learning signal, and the model rarely produces a first satisfying image on its own. We observe that the model itself can satisfy many such requirements when it samples with guidance whose negative prompt is a counterfactual partner that differs from the prompt only in the failed requirement. We therefore propose Counterfactual First-Success Injection (CoFI). When no image satisfies a requirement, CoFI generates additional images using the partner as the negative prompt and injects only those that satisfy the requirement into the group. CoFI trains on these images with DiffusionNFT, replaying them when the same failure recurs and giving full credit to images that satisfy every requirement. From the prompt alone and without guidance, the trained model satisfies held-out requirements of this kind on 43.9% of images, compared with 39.8% for DiffusionNFT. Its images also satisfy more of the prompt's requirements, with similar image quality. It outscores DiffusionNFT on GenEval, DPG-Bench and Arena-T2I Hard, whose prompts it never trained on.

**Key findings**

- **Finding**: 训练后的 CoFI 在留出要求上满足率 43.9%，DiffusionNFT 为 39.8%；对提示全部要求的平均满足率 77.3% 对 74.9%，并在 GenEval、DPG-Bench 与 Arena-T2I Hard 上分别高出 0.027、1.6 与 0.041。
- **Inference**: 零成功组长期没有学习信号，是因为组内奖励差异恒为零，此时必须从模型自身采样中人为制造第一个成功。
- **Recommendation**: 用组相对 RL 做长提示文生图时先统计零成功要求占比，再为这些要求构造反事实负提示以撬开冷启动。

**Key figures**

*Framework - CoFI on a Zero-Success Group. (1) A long prompt c, N = 24 images drawn from it and its requirement tree with satisfied counts. No image satisfies slicked back (red frames), so this requireme*

![Counterfactual First-Success Injection for Text-to-Image Diffusion RL - framework](res/2612.05897_framework.png)

*Result - Zero-Success Requirements, Partner Edits and Guided Sampling. (a) Zero-success share in four base-model images, by type, with zero-success/total in parentheses. (b) Share of satisfying image*

![Counterfactual First-Success Injection for Text-to-Image Diffusion RL - result](res/2612.05897_result.png)

**Why this ranks #14**: 指出组相对 RL 中的零成功组要求在整个训练中始终没有信号：用反事实伙伴做负提示引导采样并把首个成功样本注入组内后，模型在留出要求上满足率 43.9%（DiffusionNFT 39.8%），全部要求平均满足率 77.3% 对 74.9%。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- aigc_visual axis final count: 14
- Wild-cards in this axis: 0
- Figure assets: 2026-12-04/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-04_aigc_visual_entry.md`.
