# Mine Arxiv Daily Digest - 2026-12-18 (AIGC 生成 / 编辑 / 3D 重建 Axis, 17 papers)

**Generated**: 2026-12-18 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-17 (announced 2026-12-18 01:00 UTC)

**Batch window**: 2026-12-11T19:00:00Z .. 2026-12-17T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: aigc_3d (17 papers, base 30, cap 35)

**Directions**: aigc_generation (8), aigc_editing (2), recon_3d (7)

**Selection**: 17 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 图像 / 视频 / 3D / 4D 内容的生成与编辑，以及从观测中恢复几何的 3D 重建

**Wild-card**: 0 篇 —— aigc_generation 110 篇、aigc_editing 28 篇、recon_3d 114 篇够格候选，本轴只拿到 17 个席位（基准 30）；按「让出而不是被填充」的口径缺的 13 个名额让给其他轴，没有启用补位名额。

本轴 17 篇 vs 基准 30，缺 13 个名额：aigc_generation 8 篇（基准 18）、aigc_editing 2 篇（基准 5，rel≥8 仅 2 篇）、recon_3d 7 篇（基准 7，正好打满）。aigc_generation 的 1 篇与 recon_3d 的 2 篇 rel≥9 全部入选；本轴 rel≥8 供给偏薄，按「薄 direction 让出而不是被填充」的口径，缺的 13 个名额让给 llm_mllm 与 world_embodied，本轴没有 rel≥9 落选。

---

## AIGC 生成（图像 / 视频 / 3D / 4D） · `aigc_generation` (8 papers)

8 篇以扩散/流匹配加速与可控生成为主。Design2Real 用编码 agent 把户型图变成可验证 3D 场景程序并渲染 DUVF 代理视频，相机位姿误差降 42–46%、3D 布局 mIoU 0.400 对 LIFT 0.199；PACE 按 Fourier 相位色散剖面放全计算锚点，视频 PSNR 比 SeaCache 高 6.5–13.6 dB；RACE 用刷新锚定积分校正做免训练缓存加速；ReCast 在流式视频生成中切换主体成功率 87.2%，延迟低 10 倍以上；Causal PDD 单阶段蒸馏兼顾因果 teacher 轨迹与双向 teacher 窗口分布；CrowdDirector 支持 32 人 24.4 FPS 群体动作；OctoPhys 用正交性目标解耦并发物理事件。

### 1. Design2Real: Programmable Indoor Walkthrough Video Generation from Floor Plans

**arXiv**: [2612.24569](https://arxiv.org/abs/2612.24569) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, floor-plan-to-video, indoor-scene-generation, 3d-scene-program, reference-to-video, revisit-memory, Westlake University | **Categories**: cs.CV | **Pages**: 24

**Authors**: Chenxi Song; YuJie Yan; Jiuyun Zhang; Zirui Li; Minghui Hu; Chi Zhang

**Affiliation**: Westlake University; Nanyang Technological University; Spellbrush

**Abstract**

> Video generation models show strong potential for architectural visualization and interior design, motivating floor-plan-conditioned indoor walkthrough generation from 2D layouts, style prompts, and optional furniture references. However, existing layout- and reference-conditioned generators rely on sparse 2D cues that suffer 3D layout drift under large viewpoint changes, incur cross-object interference under multi-reference conditioning, and lose historical object appearances beyond finite context windows. To address these challenges jointly, we present Design2Real, coupling a coding agent with a pretrained reference-to-video model around a verifiable, editable 3D scene program. First, to enforce view-consistent 3D geometry, agent-driven 3D scene programming converts 2D floor plans into deterministically verified 3D box programs rendered into Depth-UV-Front (DUVF) proxy videos (depth, surface semantics, and front-face orientations), enabling accurate camera/layout control and localized edits. Second, to customize furniture appearances without cross-object interference, region-routed reference conditioning adapts the backbone via LoRA, keeping reference image tokens globally readable while routing each object's text line and reference binding to its 2D projected region under regional supervision. Third, to prevent cross-clip appearance drift, a training-free object-centric revisit memory caches generated furniture appearances by persistent 3D IDs and re-injects them as references upon revisit. Across real indoor captures and 36 floor-plan designs, Design2Real cuts camera pose errors by 42% to 46% and doubles 3D layout mIoU (0.400 vs. 0.199) over the state-of-the-art layout-conditioned generator LIFT, raises floor-plan layout mIoU by up to 48%, and substantially improves multi-object reference fidelity and revisit consistency.

**Key findings**

- **Finding**: 在 36 个平面图设计与真实室内拍摄上，Design2Real 相比布局条件生成器 LIFT 将相机位姿误差降低 42%–46%，3D 布局 mIoU 达到 0.400，而 LIFT 为 0.199。
- **Inference**: 先把布局显式化为可校验的 3D 场景程序再生成视频，比依赖稀疏 2D 布局线索更能抑制大视角变化下的 3D 漂移。
- **Recommendation**: 做平面图驱动的室内漫游视频时，用可执行 3D 场景程序加代理几何条件建模，并启用按持久 3D ID 缓存的回访记忆来保持家具外观一致。

**Key figures**

*Result - Overview of Design2Real. (a) A coding agent converts a floor plan and furniture requests into a scene program, with deterministic checks returning feedback. (b) The first frame, DUVF proxy vid*

![Design2Real: Programmable Indoor Walkthrough Video Generation from Floor Plans - result](res/2612.24569_result.png)

**Why this ranks #1**: 用编码智能体把 2D 平面图转成可确定性验证的 3D box 程序并渲染 Depth-UV-Front 代理视频驱动参考到视频模型，在 36 个平面图设计与真实室内拍摄上把相机位姿误差降低 42%–46%、3D 布局 mIoU 翻倍（0.400 vs. 0.199）。

---

### 2. Unsupervised Concept Discovery with Dirichlet Concept Diffusion Models

**arXiv**: [2612.20190](https://arxiv.org/abs/2612.20190) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, unsupervised-concept-discovery, dirichlet-mixture, diffusion-model, concept-prototypes, Cornell University | **Categories**: cs.CV, cs.LG | **Pages**: 36

**Authors**: Yuchong Geng; Ao Tang

**Affiliation**: Cornell University

**Abstract**

> We show that a generative model can discover concepts from data in an unsupervised setting while learning to generate. The Dirichlet Concept Diffusion Model (DCDM) embeds concept discovery into diffusion-based generation. DCDM learns concept centers and infers a Dirichlet distribution over them for each input. The resulting weighted center shapes the forward diffusion mean and reverse denoising process, so components are learned through the same evidence lower bound used to model the data. The method uses no class labels, attribute annotations, captions, pretrained text-to-image priors, or semantic concept supervision. Analysis shows how the formulation preserves concept-level information along diffusion paths and reduces denoising ambiguity, creating pressure for concept centers to capture stable modes. Experiments across diverse image domains show that the learned components form coherent prototypes, support interventions, and reflect recurring visual structure. Code is available at https://github.com/Yuchong-Geng/dcdm.

**Key findings**

- **Finding**: DCDM 不使用类别标签、属性标注、描述文本或预训练文生图先验，在 FashionMNIST、CIFAR-10、Conceptual ImageNet、CelebA、LSUN Bedroom、LSUN Church 六个数据集上完成概念诊断，CAC 指标在每个数据集上均提升且范围为 0.72–1.21。
- **Inference**: 只有让概念中心同时参与前向噪声均值与反向去噪条件，ELBO 目标才会把组件推向稳定的视觉模式而非退化成任意内部标签。
- **Recommendation**: 若需要在无标注数据上做概念可解释性与可控干预，可参考 DCDM 用混合权重塑造扩散路径，而不是只在训练后对生成特征聚类。

**Key figures**

*Framework - Concept discovery through generative learning. DDPM progressively removes sample- dependent structure as samples approach a common zero-centered Gaussian. DCDM instead drifts each sample tow*

![Unsupervised Concept Discovery with Dirichlet Concept Diffusion Models - framework](res/2612.20190_framework.png)

*Result - Matched reverse denoising trajectories for two examples. Each pair compares the baseline and the proposed model over the same reverse-time interval. Consistent with the coarse-to-fine interp*

![Unsupervised Concept Discovery with Dirichlet Concept Diffusion Models - result](res/2612.20190_result.png)

**Why this ranks #2**: 把概念发现嵌入扩散生成：为每个输入推断概念中心上的 Dirichlet 分布并用加权中心塑造前向扩散均值与反向去噪，全程不用类别标签、属性标注、文本描述或文生图先验，在 6 个图像数据集上得到一致的正向概念诊断。

---

### 3. PACE: Phase-Dispersion-Aware Cache Scheduling for Accelerating Diffusion Models

**arXiv**: [2612.29356](https://arxiv.org/abs/2612.29356) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, feature-caching, diffusion-acceleration, fourier-phase, training-free, cache-scheduling, Peking University | **Categories**: cs.CV | **Pages**: 25

**Authors**: Zhongjing Du; Xuehan Hou; Lei Zhu; Xiao Chen; Yuxuan Chen; Zhihao Li; Hongbo Jin; Chang Liu; Jie Chen

**Affiliation**: Peking University; Pengcheng Laboratory; Peking University Shenzhen Graduate School; Tsinghua University

**Abstract**

> Feature caching accelerates Diffusion Transformers (DiTs) by reusing or forecasting internal features across denoising steps, but the placement of the few steps that are still fully computed, the cache schedule, is usually set by fixed intervals or by generic feature distances. Both criteria are blind to what is changing in the image and can skip the brief window in which global structure first forms; the resulting errors are never repaired by later steps. We identify this window spectrally: phase-swap and perturbation analyses show that cache-induced structural corruption is carried by the Fourier phase, not the amplitude, of the model's predicted clean signal. Building on this, we propose PACE, a scheduler that calibrates, once per backbone and without training, a phase-dispersion profile measuring how fast the in-band spectral coefficients bend along the trajectory, and places computation anchors at equal quantiles of its cumulative mass. This equal-mass rule is the minimax- and convex-cost-optimal partition of the calibrated profile, is prompt-invariant after normalization, and plugs into reuse- and prediction-based caches with an anchor lookup and no runtime cost. Under identical numbers of function evaluations, PACE improves fidelity to full sampling on FLUX.1-dev, SiT-XL/2, Wan2.1-1.3B, and HunyuanVideo-13B; on video generation it raises PSNR over the strongest baseline, SeaCache, by 6.5-13.6 dB while matching its latency, and it is the only schedule that recovers the motion dynamics of full sampling.

**Key findings**

- **Finding**: 相位交换与扰动分析表明，缓存诱导的结构损坏主要由模型预测 clean 信号的傅里叶相位而非幅度承载；PACE 在相同函数评估次数下于 FLUX.1-dev、SiT-XL/2、Wan2.1-1.3B、HunyuanVideo-13B 上均更贴近全采样，视频生成 PSNR 比 SeaCache 高 6.5–13.6 dB 且延迟持平。
- **Inference**: 按固定间隔或通用特征距离铺锚点的调度对图像内容变化不敏感，会跳过全局结构首次成形的短暂窗口，导致误差无法被后续步骤修复。
- **Recommendation**: 使用复用或预测式特征缓存时，改为按相位色散累计质量的等分位点安排全计算锚点，并把相位一致性纳入缓存保真度评估。

**Key figures**

*Framework - A motivating failure case. Both schedulers accelerate 50-step FLUX.1-dev with eight full computations (≈4× speedup). (a) Full sampling forms the sign text correctly. (b) SeaCache jumps acros*

![PACE: Phase-Dispersion-Aware Cache Scheduling for Accelerating Diffusion Models - framework](res/2612.29356_framework.png)

*Result - Phase-swap analysis on the motivating scene. Outputs of (a) full sampling and (b) SeaCache are written as F−1[Aeiϕ]. (c) The amplitude of (a) with the phase of (b) leaves the text cor- rupte*

![PACE: Phase-Dispersion-Aware Cache Scheduling for Accelerating Diffusion Models - result](res/2612.29356_result.png)

**Why this ranks #3**: 通过相位交换与扰动分析发现缓存造成的结构损坏主要位于预测 clean 信号的傅里叶相位，据此提出按相位色散曲线等质量分位放置计算锚点的免训练调度器，相同函数评估次数下在视频生成上把 PSNR 相对最强基线 SeaCache 提升 6.5–13.6 dB。

---

### 4. RACE: Refresh-Anchored Cache for Diffusion Acceleration

**arXiv**: [2612.21869](https://arxiv.org/abs/2612.21869) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, cache-refresh, flow-matching, training-free, velocity-extrapolation, integral-correction, JD.com | **Categories**: cs.CV | **Pages**: 27

**Authors**: Yu He; Haoyang Tong; Fang Li; Lichen Ma; Luohang Liu; Jingling Fu; Zhen Chen; Jinbao Xue; Ke Zhang; Junshi Huang

**Affiliation**: JD.com; MAIS & NLPR, CASIA; Xi'an Jiaotong University; ZGCA

**Abstract**

> Flow matching methods have made advanced progress in image and video generation, yet their iterative sampling remains computationally expensive. Cache-based acceleration explores computational redundancy and approximates velocity in certain skipped steps. However, velocity approximation errors accumulate through sampler updates, resulting in the perturbed state for velocity prediction in cache refresh. To improve velocity prediction in cache refresh, the state displacement in the preceding updates should be adjusted. Moreover, we propose that the distribution of state and velocity updates is related along local generation trajectory. This distribution constraint can be easily applied on the estimation of velocity at reuse steps. Building on these insights, we propose RACE(Refresh-Anchored Cache), a training-free framework that combines state-guided velocity extrapolation with refresh-anchored integral correction. RACE uses the evolving state to guide velocity prediction and refresh-endpoint errors to compensate for state deviations accumulated during reuse steps. Each refresh step thus serves as an anchor both for subsequent velocity approximation and preceding state correction. RACE is compatible with existing cache schedulers and requires no additional network computation or hyper-parameters tuning. Extensive experiments on FLUX.1-dev, Wan 2.1, HunyuanVideo, and MiniMax-H3 demonstrate that RACE achieves state-of-the-art latency-fidelity trade-offs. Code is available at https://github.com/ysng123/RACE .

**Key findings**

- **Finding**: 在 FLUX.1-dev 上（50% 算力档，延迟均约 3.6 s、777 TFLOPs），RACE 的 PSNR 为 30.26 dB、LPIPS 0.051、SSIM 0.938，而 SeaCache 为 27.03 dB、0.086、0.906；MiniMax-H3 上 RACE 的 PSNR 为 25.16 对 23.34。
- **Inference**: 缓存复用步的速度近似误差会通过采样器更新累积，若只预测当前速度而不回补已积分偏差，刷新时刻看到的已是被扰动状态。
- **Recommendation**: 可直接在现有缓存调度器（如 SeaCache）上外挂状态引导速度外推与刷新锚定积分校正，无需重训或调超参即可提升保真度。

**Key figures**

*Framework - Comparison of cache utilization mechanisms. Feature reuse approximates outputs from cached residual, while feature prediction extrapolates features from cached observations. RACE uses the cu*

![RACE: Refresh-Anchored Cache for Diffusion Acceleration - framework](res/2612.21869_framework.png)

*Result - Overview of RACE. Left: At refresh step b, the velocity vb is obtained from the full network computation. The discrepancy of vb and the approximated velocity ˆvb is defined as the velocity e*

![RACE: Refresh-Anchored Cache for Diffusion Acceleration - result](res/2612.21869_result.png)

**Why this ranks #4**: 免训练缓存加速框架，把刷新步同时用作后续速度外推的锚点与前段状态累积误差的积分校正点；在 FLUX.1-dev 约 50% 计算预算下以 3.6 s 延迟达到 30.26 dB PSNR，而 SeaCache 为 27.03 dB，MiniMax-H3 上为 25.16 对 23.34。

---

### 5. ReCast: Customizing and Recasting Subjects on the Fly in Streaming Video Generation

**arXiv**: [2612.25882](https://arxiv.org/abs/2612.25882) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, streaming-video, reference-to-video, subject-switching, history-routing, University of Science and Technology of | **Categories**: cs.CV | **Pages**: 21

**Authors**: Wenchuan Wang; Shaojin Wu; Mengqi Huang; Zhongwei Zhang; Xiaoxiao Sheng; Tianyu Huang; Keyu Tu; Zhendong Mao

**Affiliation**: University of Science and Technology of China; Huawei Inc.; Independent Researcher

**Abstract**

> Reference-guided subject switching replaces the subject of a causal streaming video when a new reference image arrives during generation. A successful switch must replace the subject, preserve the scene, and continue the video. However, changing the subject makes the cached history partially incompatible with the new reference, while that same history remains essential for scene and temporal continuity. Retaining or recaching it thus keeps the previous subject, whereas discarding it loses the scene. We show that the outcome depends not on how much history is removed but on which part, and that the generator's reference attention carries cues to subject locations. We therefore present ReCast, which keeps the causal backbone frozen and trains only lightweight components. Few-Step Conditioning Alignment and reference-conditioned Distribution Matching Distillation calibrate a pretrained reference branch to the few-step backbone. Role Memory reads a location map of each subject from the attention scores with a small head, and Memory-Guided History Routing withholds the previous subject's tokens from subsequent chunks after a reference update. We also introduce SwitchBench, a benchmark for subject switching. Among subject-to-video models of its scale, ReCast attains leading subject fidelity at over 10x lower latency. On SwitchBench, it switches the subject in 87.2% and 83.4% of the cases on two backbones, against at most 11.3% for retaining or recaching, with less than one fifth of the context distortion of discarding it.

**Key findings**

- **Finding**: 在 SwitchBench 上 ReCast 于两个骨干分别有 87.2% 和 83.4% 的案例成功切换主体，而保留或重缓存历史的方法最高只有 11.3%，且上下文失真低于丢弃历史的五分之一。
- **Inference**: 参考更新后能否切换主体取决于移除哪部分历史 token 而不是移除多少，参考注意力分数本身携带了主体位置线索。
- **Recommendation**: 为流式参考生视频做主体替换时，保留场景历史但用角色记忆头路由屏蔽旧主体 token，并用少步条件对齐与分布匹配蒸馏把参考分支校准到少步骨干。

**Key figures**

*Framework - Masking different parts of the history at a reference update. All rows share the history up to chunk s−1 and the ref- erence update before chunk s, and differ only in which history tokens ch*

![ReCast: Customizing and Recasting Subjects on the Fly in Streaming Video Generation - framework](res/2612.25882_framework.png)

**Why this ranks #5**: 面向流式视频生成的参考主体切换：冻结因果骨干仅训轻量组件，用注意力读出主体位置并通过记忆引导历史路由屏蔽旧主体 token；在自建 162 案例的 SwitchBench 上两个骨干切换成功率达 87.2% 与 83.4%，保留或重缓存历史的方法至多 11.3%。

---

### 6. Causal Parallel Decoding Distillation for Few-Step Autoregressive Video Generation

**arXiv**: [2612.27215](https://arxiv.org/abs/2612.27215) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, autoregressive-video, distillation, kv-cache-compression, streaming-generation, long-horizon, NVIDIA | **Categories**: cs.CV, cs.LG | **Pages**: 38

**Authors**: Chao Liu; Ying Shen; Shaowei Liu; Julius Berner; Amirmojtaba Sabour; Liyuan Zhu; Alex Trevithick; Rafał Karp; Enting Liu; Shalini De Mello; Ismini Lourentzou; Arash Vahdat

**Affiliation**: NVIDIA; University of Illinois at Urbana-Champaign; University of Toronto; Stanford University

**Abstract**

> Autoregressive, few-step video diffusion models enable low-latency streaming by generating frames chunk by chunk, conditioned on a key-value (KV) cache of previous frames. Such causal generation, however, can suffer from visual drift and large context requirements over long time horizons. While existing methods try to mitigate error accumulation by matching the distribution of a pretrained teacher on self-rollouts, they rely on additional distillation stages and trade sample diversity for quality. To tackle these, we introduce Causal Parallel Decoding Distillation (Causal PDD), a single-stage distillation framework that achieves superior quality and diversity by matching the chunk-wise trajectory of a causal teacher and the window-wise distribution of a bidirectional teacher. To bound the attention cost over long horizons while preserving distant details, we introduce a learnable KV compressor and selector that compress older frames and retrieve relevant history. Across text-to-video, camera-controlled image-to-video with viewpoint revisits, and depth-conditioned video-to-video generation, our method achieves state-of-the-art performance and long-horizon consistency in real time. Project Page: https://research.nvidia.com/labs/genair/causal-pdd

**Key findings**

- **Finding**: Causal PDD 让学生模型每块只用 N/L=4 个 block 步从噪声生成干净块，并通过可学习 KV 压缩与 top-10 检索将 15 s 与 30 s 视频的 KV-cache 内存相比完整缓存降低 58% 与 72%。
- **Inference**: 把因果教师的块级轨迹匹配与双向教师的窗口分布监督合并到单阶段蒸馏中，可在少步自回归生成下同时保住质量、多样性与长程一致性。
- **Recommendation**: 做低延迟流式少步自回归视频生成时，用块级轨迹加窗口分布的联合蒸馏替代多阶段后蒸馏，并用压缩加检索机制控制长时注意力开销。

**Key figures**

*Framework - Long videos generated by few-step causal students. Left: text-to-video-audio (MiniMax-H3 [81]), camera-controlled image-to-video (Wan2.1-I2V-14B [107]) with a revisit (0.5 s vs. 14.8 s), and*

![Causal Parallel Decoding Distillation for Few-Step Autoregressive Video Generation - framework](res/2612.27215_framework.png)

*Result - Causal PDD. (a) The student generates a video chunk by chunk; each chunk runs 𝑁/𝐿= 4 block steps from noise to a clean chunk, which is detached and committed to the KV-cache history of the f*

![Causal Parallel Decoding Distillation for Few-Step Autoregressive Video Generation - result](res/2612.27215_result.png)

**Why this ranks #6**: 单阶段蒸馏框架，同时匹配因果教师的分块轨迹与双向教师的窗口分布，并配可学习 KV 压缩与选择器；每块只需 N/L=4 个 block 步，15 s 与 30 s 视频的 KV-cache 内存相比完整缓存分别降低 58% 与 72%。

---

### 7. CrowdDirector: Controllable Multi-Human Motion Generation via Sparse Social Coordination

**arXiv**: [2612.29413](https://arxiv.org/abs/2612.29413) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, multi-human-motion, diffusion-transformer, social-coordination, relational-control, crowd-scaling, University of Pennsylvania | **Categories**: cs.CV | **Pages**: 18

**Authors**: Yiming Huang; Wojciech Zielonka; Siwei Zhang; Alexander Richard; Michael Zollhöfer; Lingjie Liu

**Affiliation**: University of Pennsylvania; Meta

**Abstract**

> Generating multi-person motion requires modeling both individual behavior and group-level social coordination. Existing methods either compose pairwise interactions, limiting global coordination, or jointly generate full-body motion, increasing complexity with group size. Our key insight is that social coordination can be modeled jointly in a compact, socially expressive motion space without jointly synthesizing every person's full-body motion. We introduce CrowdDirector, a hierarchical generative framework that separates global social coordination from local body motion. In the first stage, SocialDiT, a social diffusion transformer, alternates temporal and social attention to jointly generate compact root, head, and wrist trajectories for all people, capturing spatial relationships and coarse body activities. It supports individual and scene descriptions for semantic guidance, and incorporates relational commands specifying proximity, gaze, and relative orientation into social attention for explicit group control. To bridge global coordination and local motion synthesis, we extract contextual social latents from SocialDiT that complement the explicit trajectories. Together, these trajectories and latents guide BodyDiT, a shared motion prior that generates expressive full-body motion independently for each person. Experiments on Embody3D demonstrate that CrowdDirector achieves state-of-the-art performance in text-to-motion generation, motion forecasting, and relational control, while scaling to larger crowds and achieving 24.4 FPS for 32-person scenes on a single NVIDIA A100.

**Key findings**

- **Finding**: CrowdDirector 在 Embody3D 的文本到动作生成、动作预测与关系控制三项任务上均达到 SOTA，同时可在单张 NVIDIA A100 上以 24.4 FPS 生成 32 人场景。
- **Inference**: 在紧凑的根-头-腕轨迹空间里联合建模社交协调，比成对交互组合或全身体联合生成更能扩展到大规模人群并保持全局一致性。
- **Recommendation**: 多人动作与角色动画场景可采用全局协调加共享单人先验的分层路线，并把邻近、注视、相对朝向等关系命令直接注入社交注意力以做显式群体控制。

**Key figures**

*Framework - CROWDDIRECTOR jointly generates full-body multi-human motion under multi-level control. A scene description sets the group’s activity, while additional per-person captions give isolated cont*

![CrowdDirector: Controllable Multi-Human Motion Generation via Sparse Social Coordination - framework](res/2612.29413_framework.png)

*Result - CROWDDIRECTOR decomposes multi-person motion generation into a global stage for social coordination and a local stage for body motion. SocialDiT (Sec. 3.2) jointly denoises global trajectori*

![CrowdDirector: Controllable Multi-Human Motion Generation via Sparse Social Coordination - result](res/2612.29413_result.png)

**Why this ranks #7**: 将多人动作生成拆为全局社交协调与局部身体生成：SocialDiT 交替时间与社交注意力联合去噪紧凑的根、头、腕轨迹，BodyDiT 共享先验独立生成全身动作；在 Embody3D 上取得 SOTA，且在单张 A100 上以 24.4 FPS 生成 32 人场景。

---

### 8. OctoPhys: Orthogonal Disentanglement of Concurrent Events for Physically Plausible Video Generation

**arXiv**: [2612.29445](https://arxiv.org/abs/2612.29445) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, physics-aware-video, concurrent-events, orthogonal-disentanglement, video-generation-benchmark, Virginia Tech | **Categories**: cs.CV | **Pages**: 16

**Authors**: Tahira Kazimi; Connor Dunlop; Shubhankar Borse; Munawar Hayat; Fatih Porikli; Pinar Yanardag

**Affiliation**: Virginia Tech; Qualcomm AI Research

**Abstract**

> Recent video generation models produce visually compelling videos, yet they often struggle to depict physically plausible dynamics. This challenge becomes more pronounced when multiple physical events unfold simultaneously: models may entangle distinct behaviors, assigning the effects of one event to the objects involved in another. For example, a scene depicting "smoke rising from an incense stick and honey dripping from a spoon" may instead show smoke emerging from the spoon. To address this, we introduce OctoPhys, a novel framework for disentangling concurrent physical events via an orthogonality objective that discourages interference between independent events and an alignment objective that promotes physically plausible dynamics for each event. Our experiments across VideoPhy2, OctoPhysBench, and Physics-IQ, covering both single and multiple physical events, show that OctoPhys substantially improves physical plausibility over the base model and outperforms existing approaches. We also release OctoPhysBench, a benchmark for evaluating the physical plausibility of generated videos depicting multiple concurrent physical events.

**Key findings**

- **Finding**: OctoPhys 在 VideoPhy2 与 OctoPhysBench 上分别以 4.0 与 12.5 分领先最强基线，并在 Physics-IQ 上取得最高 overall 分数；其发布的 OctoPhysBench 包含 300 条多事件评估提示。
- **Inference**: 并发物理事件纠缠源于模型把一事件的效果错误归因到另一事件涉及的物体，需要用正交约束在表示层显式解耦各事件。
- **Recommendation**: 做物理可信视频生成时，同时对独立事件施加正交解耦与单事件动力学对齐，并用多事件基准补足仅看单事件指标的盲区。

**Key figures**

*Framework - Disentangling concurrent physical events with OctoPhys. Each row compares the base model Wan 2.2 (left) with OctoPhys (right) under the same prompt. The base model entangles independent even*

![OctoPhys: Orthogonal Disentanglement of Concurrent Events for Physically Plausible Video Generation - framework](res/2612.29445_framework.png)

*Result - Omission and entanglement of concurrent physical events. The two physical events are generated correctly in isolation, but combining them can lead to event omission or unintended coupling, s*

![OctoPhys: Orthogonal Disentanglement of Concurrent Events for Physically Plausible Video Generation - result](res/2612.29445_result.png)

**Why this ranks #8**: 针对同时发生的多个物理事件相互纠缠的问题，提出正交目标抑制独立事件间干扰、对齐目标促进单事件物理动力学；在 VideoPhy2 与含 300 条多事件提示的 OctoPhysBench 上分别领先最强基线 4.0 与 12.5 分，并在 Physics-IQ 上获最高总分。

---

## AIGC 编辑（指令编辑 / 修补 / 个性化） · `aigc_editing` (2 papers)

2 篇都用可执行程序或推理链约束视频编辑。Agentic Programming of Articulated Motion 把场景与铰接运动表示为可执行 3D 程序，由视觉工具辅助的 LLM 智能体编写并渲染后驱动视频模型，用户研究中提示遵循 81.9%→91.5%、编辑成功 21.0%→78.1%；Chain-of-World 用物理变化思维链引导视频编辑（6.2K CoW-Data 与 140 段 CoW-Bench），编辑成功率 77.1% 对基模 41.4%、最佳开源 47.9%。该方向 rel≥8 供给仅 2 篇，已全部入选。

### 9. Agentic Programming of Articulated Motion for Video Authoring and Editing

**arXiv**: [2612.25288](https://arxiv.org/abs/2612.25288) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-3D, video-editing, articulated-motion, llm-agent, 3d-program, Carnegie Mellon University | **Categories**: cs.CV | **Pages**: 43

**Authors**: Maxwell Jones; Ashley Hu; Ruslan Salakhutdinov; Jun-Yan Zhu; Fabian Caba Heilbron; Josef Sivic; Cusuh Ham; Bryan Russell

**Affiliation**: Carnegie Mellon University; Adobe; Czech Technical University in Prague

**Abstract**

> Recent video generation models can produce compelling motion from images and language, yet following precise sequences of articulated actions within a scene remains challenging. Existing motion controls such as 3D bounding boxes do not specify the relative motion of articulated parts, while direct video editing can alter motion and scene content that should remain unchanged or simply fail to perform the edit. We present a method that represents the scene and motion as an executable 3D program and retains it across edits. Given a scene photograph, an actor image, and a motion description, a vision tool-aided LLM agent constructs the scene and authors the actor's articulated motion. A video model synthesizes the final video from a render of the program and a scene reference. Subsequent instructions revise the same program before rendering the video again, enabling localized changes to the underlying motion. To help the agent write motions with appropriate contact and timing, we retrieve procedural motion code as in-context examples, which the agent adapts to the actor and scene. To evaluate our method, we present ComplexMotionIndoors, a new benchmark for scene-based motion generation and successive editing with diverse articulated subjects. In a user study, our method improves generation prompt following from 81.9% to 91.5% and edit success from 21.0% to 78.1% over direct video generation and editing, while better preserving unaffected video content. Compared with bounding-box control and neural motion authoring, our method achieves substantially higher geometric control adherence and motion naturalness, respectively.

**Key findings**

- **Finding**: 在用户研究中，该方法相比直接视频生成与编辑，将生成提示遵循率从 81.9% 提升到 91.5%，编辑成功率从 21.0% 提升到 78.1%，并更好地保留未受影响的视频内容。
- **Inference**: 把铰接动作写成可重编辑的 3D 程序，比 3D 包围盒控制或端到端视频编辑更能约束部件相对运动并支持局部化修改。
- **Recommendation**: 需要精确铰接动作序列及连续局部编辑时，先让智能体检索程序化动作代码作上下文示例并生成可执行运动程序，再交给视频模型渲染。

**Key figures**

*Framework - Editing a video by editing its motion program. Top: From a scene image, an actor image, and a motion prompt, an LLM agent writes a motion program. The rendered program guides a video model t*

![Agentic Programming of Articulated Motion for Video Authoring and Editing - framework](res/2612.25288_framework.png)

*Result - Method overview. (1) Inputs: input scene, actor image, and motion prompt. (2) Program authoring: an LLM agent writes a motion program encoding the camera, geometry, articulated actor, and pr*

![Agentic Programming of Articulated Motion for Video Authoring and Editing - result](res/2612.25288_result.png)

**Why this ranks #9**: 把场景与铰接运动表示为可执行 3D 程序并在连续编辑间保留，由视觉工具辅助的 LLM 智能体编写与修订运动程序、视频模型据渲染合成；用户研究中生成提示遵循从 81.9% 升至 91.5%，编辑成功率从 21.0% 升至 78.1%。

---

### 10. Chain-of-World: Video Editing Where the World Follows the Laws of Physics

**arXiv**: [2612.26047](https://arxiv.org/abs/2612.26047) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-3D, video-editing, physical-reasoning, chain-of-thought, distillation, SJTU | **Categories**: cs.AI, cs.CV | **Pages**: 10

**Authors**: Zikang Wang; Zhao Wang; Zhengtao Wu; Zihao Pan; Zhengrong Yue; Xiangyu Zeng; Wei Li; Bo Zheng; Yali Wang; Mengting Chen

**Affiliation**: SJTU; Alibaba; SYSU; NJU; MMLab @ SIAT

**Abstract**

> Video editing is an important problem in computer vision. Although great progress has been achieved with diffusion models, existing methods often fail to keep edits consistent with physical laws. To tackle this problem, we propose a novel Chain-of-World (CoW) agentic framework. Specifically, CoW refers to a chain-of-thought about how the world changes according to the user input. It guides an editing model to understand physical movement for world-consistent video editing. Given a source video and a short user query, a vision-language teacher writes a CoW prompt describing the expected physical changes. These prompts supervise the Reasoner. H3 uses the source video and prompt to generate candidate edits. CoW-Data contains 6.2K video-editing training examples, each consisting of a source video, an editing prompt, and a verified target video. Second, we train a Reasoner to predict a CoW from the source video and user query, and an Editor to render the physical changes it describes. We further distill CoW supervision into a standalone Editor that edits directly from the source video and short query. Finally, we find that existing video editing benchmarks lack the evaluation of physical world changes. To fill this gap, we construct a new benchmark, CoW-Bench, which consists of 140 real videos covering seven classes of physical consequences. The full CoW system achieves 77.1% edit success on CoW-Bench, compared with 41.4% for its base model (MiniMax H3) and 47.9% for the best of 13 open-source video editing models. CoW also improves overall scores over MiniMax H3 on EditVerseBench, OpenVE-Bench, and FiVE.

**Key findings**

- **Finding**: CoW-Data 含 6.2K 个带验证目标视频的编辑训练样本，自建 CoW-Bench 含 140 段真实视频、覆盖 7 类物理后果；完整系统在 CoW-Bench 上编辑成功率 77.1%，基础模型 MiniMax H3 为 41.4%，13 个开源编辑模型中最好为 47.9%。
- **Inference**: 让编辑模型先显式推断物体被修改后场景应发生的物理连锁变化，可避免局部编辑结果与世界状态不一致。
- **Recommendation**: 做物理一致的指令式视频编辑时，引入世界变化推理监督并把该监督蒸馏进单个 Editor，同时在评估中补测物理后果类指标而非只看外观相似度。

**Key figures**

*Framework - Editing an object changes the scene around it. The sketches summarize each CoW. Left: both clips show snow scattering at 2.00 s. At 5.00 s (Bernini’s last frame), the cone still rests on the*

![Chain-of-World: Video Editing Where the World Follows the Laws of Physics - framework](res/2612.26047_framework.png)

*Result - Chain-of-World generation and distillation. Given the source video, Gemini expands the user prompt into a CoW for the editing teacher. Gemini and human annotators verify the candidate edit,*

![Chain-of-World: Video Editing Where the World Follows the Laws of Physics - result](res/2612.26047_result.png)

**Why this ranks #10**: 提出 CoW 智能体框架，用视觉语言教师为每次编辑写出描述物理变化的思维链提示来监督 Reasoner 与 Editor，并蒸馏到独立 Editor；构建 6.2K 训练样本与 140 段真实视频的 CoW-Bench，完整系统编辑成功率 77.1%，基础模型仅 41.4%。

---

## 3D 重建（NeRF / 3DGS / 深度 / 占据） · `recon_3d` (7 papers)

7 篇覆盖多视图预训练、第一视角手部重建与街景/动态重建。OpenVGL 用百万级视频片段以稠密对应为唯一目标预训练多视图 transformer，仅 50K 公开 3D 标注序列适配即匹配百万级 3D 标注训练的 SOTA；MetHoR 从第一视角视频重建米制 3D 手部运动，TwinBox 双 crop 与 CaliFlow 补全世界轨迹使 W-MPJPE 从 37.4 降到 15.7 mm；LatentSurflo 用两级耦合流匹配从 1–16 张无位姿图像补全 3D 表面；InfraGen 从稀疏街景重建路侧设施，Chamfer 0.1113→0.0767 m；RigiTree 用移动相机 rig 重建 4D Gaussians；MoM 与 PhysPony 分别做无回环度量街图重建与马的物理修正重建。

### 11. OpenVGL: Multi-view Pre-training Enables Efficient Visual Geometry Learning

**arXiv**: [2612.27228](https://arxiv.org/abs/2612.27228) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, visual-geometry, multi-view-pretraining, dense-correspondence, data-efficient, Cornell University | **Categories**: cs.CV | **Pages**: 21

**Authors**: Zhongxiao Cong; Alan Z. Song; Andrew Owens; Shubham Tulsiani

**Affiliation**: Cornell University; Carnegie Mellon University

**Abstract**

> Feed-forward visual geometry models have steadily improved by training on ever-larger 3D-labeled datasets, with recent systems using millions of annotated sequences. However, such data is costly to obtain, and often proprietary, making these systems difficult to reproduce and study. We hypothesize that generalizable visual geometry prediction need not rely on large-scale 3D supervision, i.e., multi-view representations can be learned from abundant videos without 3D annotations, and then adapted for 3D prediction with a modest amount of labeled data. Specifically, we pre-train a multi-view transformer on millions of clips from existing video datasets using dense correspondence prediction as the sole objective, and find that the learned features match or outperform those from other pre-training objectives across several downstream tasks e.g. scene flow and robot action prediction. We then adapt this backbone using only 50K publicly available 3D-labeled sequences, and the resulting model, OpenVGL, matches or outperforms state-of-the-art models trained on millions of 3D-labeled sequences. OpenVGL thus provides a fully open and efficient recipe for visual geometry learning, which we hope allows the community to better study and improve these models.

**Key findings**

- **Finding**: OpenVGL 在约 4M 无标注视频片段上做稠密对应预训练，随后仅用 50K 公开 3D 标注序列适配，即可匹配或超过用数百万 3D 标注序列训练的 SOTA 模型。
- **Inference**: 可泛化的视觉几何预测不必依赖大规模 3D 监督，多视角表示可以先从海量普通视频的自监督对应学习中习得。
- **Recommendation**: 复现或改进前馈几何模型时，优先用公开视频做稠密对应预训练再加少量 3D 标注对齐，而不是持续扩增私有 3D 标注数据。

**Key figures**

*Framework - Open and data-efficient visual geometry learning through multi-view pre-training. OpenVGL provides a fully reproducible training pipeline using only public data, pre-training on 4M unlabeled*

![OpenVGL: Multi-view Pre-training Enables Efficient Visual Geometry Learning - framework](res/2612.27228_framework.png)

*Result - Method overview. OpenVGL consists of two stages. (a) We pre-train a multi-view transformer fθ, initialized from DINOv2 [42], on unlabeled data. A dense correspondence head takes the patch to*

![OpenVGL: Multi-view Pre-training Enables Efficient Visual Geometry Learning - result](res/2612.27228_result.png)

**Why this ranks #11**: 先用约 4M 无标注视频片段以稠密对应预测为唯一目标预训练多视角 Transformer，再用仅 50K 公开 3D 标注序列适配，结果匹配或超过用数百万 3D 标注序列训练的现有模型，并提供全公开可复现配方。

---

### 12. MetHoR: Metric Hand Motion Reconstruction from Egocentric Videos

**arXiv**: [2612.28413](https://arxiv.org/abs/2612.28413) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, hand-motion, egocentric-video, rectified-flow, metric-reconstruction, Shanghai Jiao Tong University | **Categories**: cs.AI, cs.CV | **Pages**: 31

**Authors**: Yiqing Wang; Congsheng Xu; Dongping Chen; Yi Yang; Ziheng Xi; Xiangcheng Liu; Wei Xiao; Mingzhe Ye; Wenchao Yue; Qi Zhang; Zhisheng Zheng; Haonan Wang

**Affiliation**: Shanghai Jiao Tong University; Sharpa Robotics

**Abstract**

> Egocentric video provides human demonstrations for learning dexterous manipulation at scale. As hands enter or leave the frame, partial visibility can bias 3D hand position estimates. Across seven splits, an average of 27% of annotated hand-frames have at least one joint outside the image, and within HOT3D tracks, median wrist depth error for two leading methods roughly doubles as visibility drops from all joints to fewer than half. We introduce MetHoR to recover metric hand motion through these transitions. To counter the Box Illusion, where changing the crop shifts the estimated wrist depth, TwinBox pairs two crops of a truncated hand with one complete 3D target. To refine poses and fill gaps in world space, we train CaliFlow on trajectories with errors and dropouts that increase with truncation. With ground-truth boxes, MetHoR achieves the lowest wrist translation error on five benchmarks. On ground-truth right-hand tracks in unseen H2O, MetHoR cuts world-space joint error (W-MPJPE) by 58%, from HaWoR's 37.4 to 15.7 mm.

**Key findings**

- **Finding**: 七个切分中平均 27% 的标注手帧至少有一个关节落在图像外；在未见过的 H2O 右手轨迹上，MetHoR 将世界空间关节误差 W-MPJPE 从 HaWoR 的 37.4 mm 降到 15.7 mm，下降 58%。
- **Inference**: 仅改变裁剪框就会移动估计的腕部深度（盒子幻觉），使部分可见性成为单目手部度量重建主要且此前被低估的偏差源。
- **Recommendation**: 处理第一人称手部重建时，用可见像素框与完整手框的成对裁剪统一到同一 3D 目标，并在模拟截断误差与丢点的轨迹上学条件矫正流以补齐世界空间。

**Key figures**

*Framework - MetHoR reconstructs complete 3D hands from partial views. These examples from 13 datasets show left (pink) and right (blue) hands extending beyond synthetic image borders.*

![MetHoR: Metric Hand Motion Reconstruction from Egocentric Videos - framework](res/2612.28413_framework.png)

*Result - The Box Illusion. (a) Only the crop changes. Hatching marks the area outside the image. (b) Both methods use the same visible-part box and viewpoint. Means cover six selected examples before*

![MetHoR: Metric Hand Motion Reconstruction from Egocentric Videos - result](res/2612.28413_result.png)

**Why this ranks #12**: 针对第一人称视频中手部出画截断导致的度量深度偏差：统计 7 个切分中平均 27% 标注手帧至少有一个关节在画面外，提出 TwinBox 配对两种裁剪与完整 3D 目标并对 CaliFlow 做带误差丢点轨迹训练，在未见 H2O 上把 W-MPJPE 从 37.4 mm 降到 15.7 mm（降 58%）。

---

### 13. LatentSurflo: Generative Model of Consistent 3D Surface Flows

**arXiv**: [2612.29386](https://arxiv.org/abs/2612.29386) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, flow-matching, generative-reconstruction, scene-completion, mesh-generation, École Nationale des Ponts et Chaussées | **Categories**: cs.CV | **Pages**: 25

**Authors**: Antoine Guédon; Nicolas Dufour; Thibaut Loiseau; Angjoo Kanazawa

**Affiliation**: École Nationale des Ponts et Chaussées; Kyutai; UC Berkeley

**Abstract**

> We introduce LatentSurflo, a feed-forward model that reconstructs complete and sharp 3D scenes, unseen parts included, from one or more unposed images. LatentSurflo models a distribution over surface distributions via two coupled flow-matching models. First, conditioned on the input images, a latent flow generates a scene latent describing one coherent, plausible 3D scene, resolving geometric uncertainty once at the scene level. Second, conditioned on this latent, a point flow samples any number of 3D points on the encoded surface, avoiding the blur of deterministic decoders and the closing artifacts of implicit level sets. Finally, an image-conditioned generative mesher turns the sampled points into a detailed mesh. Across eight indoor and outdoor benchmarks from 1 to 16 views, LatentSurflo surpasses all global and scene-completion methods in accuracy and surface sharpness while substantially outperforming per-view pointmap models in completeness.

**Key findings**

- **Finding**: LatentSurflo 由两个耦合流匹配模型组成：潜变量流先在场景层面采样一致场景潜码，点流再按需采样任意数量 3D 点，最后由图像条件生成式网格器转成网格；在 8 个室内外基准、1 到 16 个视角上取得最佳 F-score。
- **Inference**: 把场景几何建模为表面分布而非确定性点图回归，可在稀疏输入下同时避免确定性解码器的模糊与隐式水平集的封闭伪影，并自然补全未见区域。
- **Recommendation**: 做少视角无位姿场景重建时，优先采用场景潜码加点流的生成式方案替代确定性解码器，并用多视角条件网格器输出精细网格。

**Key figures**

*Framework - LatentSurflo generates sharp and complete 3D scenes from one or a few unposed images, unseen parts included. All examples in this figure are generated from a single image. From the input ima*

![LatentSurflo: Generative Model of Consistent 3D Surface Flows - framework](res/2612.29386_framework.png)

**Why this ranks #13**: 用两个耦合流匹配模型建模表面分布：先由输入图像条件化的潜变量流生成一个连贯场景潜码，再由点流任意采样 3D 点并经图像条件生成式网格器出网格，在 8 个室内外基准、1 到 16 个视角上取得最佳 F-score 与表面锐度（论文未在正文给出可直接引用的具体指标数值）。

---

### 14. InfraGen: Metric-Anchored and Morphology-Consistent Generative 3D Reconstruction of Roadside Infrastructure from Sparse Street-view Images

**arXiv**: [2612.26194](https://arxiv.org/abs/2612.26194) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, roadside-infrastructure, sparse-view, generative-completion, test-time-optimization, Wuhan University | **Categories**: cs.CV | **Pages**: 18

**Authors**: Chong Liu; Mingyu Xie; Yang Jia; Zhen Dong; Liying Wang

**Affiliation**: Wuhan University; Sichuan Highway Planning, Survey, Design and Research Institute Ltd; Liaoning Technical University

**Abstract**

> Reconstructing roadside infrastructure from street-view imagery supports urban mapping and infrastructure inventory, but sparse viewpoints and occlusion limit the geometric completeness of conventional multi-view reconstruction. Single-view 3D generative models can infer complete shapes from partial observations, yet their outputs remain unscaled and morphologically inconsistent across repeated instances. We propose InfraGen, a test-time optimization framework that combines generative shape completion with geometric constraints to recover metric-anchored and morphology-consistent roadside infrastructure without retraining the generative model or requiring LiDAR as reconstruction input. InfraGen selects a reliable primary view for SAM3D-Objects initialization, aligns the generated object through differentiable multi-view rendering with two complementary objectives, view-space projective alignment and metric-space spatial anchoring, and applies consensus-driven skeleton unification with per-instance multi-view consistency verification to transfer reliable exemplar structures across morphologically similar instances. Experiments on the Shanghai, Wuhan, and Nanjing subsets of WHU-Infra3D (2,846 valid objects across 10 infrastructure categories) show that InfraGen reduces the overall micro-averaged Chamfer Distance from 0.1113 m to 0.0767 m (macro-averaged from 0.1382 m to 0.0729 m) and increases the reconstruction success rate (CD < 0.5 m) from 83.59% to 96.49% (SR@0.1 m from 51.65% to 79.13%) under sparse street-view conditions, while running 20.2\times faster than known-pose COLMAP.

**Key findings**

- **Finding**: 在 WHU-Infra3D 上海、武汉、南京三个子集共 2,846 个物体、10 类基础设施上，InfraGen 将微平均 Chamfer 距离从 0.1113 m 降到 0.0767 m，重建成功率（CD<0.5 m）从 83.59% 升到 96.49%，SR@0.1 m 从 51.65% 升到 79.13%，且比已知位姿 COLMAP 快 20.2 倍。
- **Inference**: 单视图生成模型输出尺度未定且跨实例形态不一致，通过测试时多视图可微渲染对齐加跨实例骨架共识，可在不重训生成器时获得度量锚定且形态一致的补全。
- **Recommendation**: 做稀疏街景路侧设施重建时，先选可靠主视角触发生成式补全，再用投影对齐与度量锚定做测试时优化，并在同类实例间迁移骨架共识。

**Key figures**

*Framework - Concept overview of the proposed InfraGen framework. Start- ing from sparse multi-view street images and their corresponding in- stance masks, an optimally selected primary view provides the i*

![InfraGen: Metric-Anchored and Morphology-Consistent Generative 3D Reconstruction of Roadside Infrastructure from Sparse Street-view Images - framework](res/2612.26194_framework.png)

*Result - Overview of the proposed InfraGen framework. Given sparse multi-view street observations of a target infrastructure object, an optimal primary view is first selected to trigger SAM3D-Objects f*

![InfraGen: Metric-Anchored and Morphology-Consistent Generative 3D Reconstruction of Roadside Infrastructure from Sparse Street-view Images - result](res/2612.26194_result.png)

**Why this ranks #14**: 在稀疏街景与遮挡下用生成式形状补全加几何约束做测试时优化：选可靠主视角初始化 SAM3D-Objects 并以投影对齐与度量锚定及骨架统合；在 WHU-Infra3D 的 2,846 个物体/10 类基础设施上把 Chamfer 距离从 0.1113 m 降到 0.0767 m，成功率 83.59%→96.49%。

---

### 15. RigiTree: Pose-Free 4D Reconstruction of Dynamic Urban Scenes from a Moving Camera Rig

**arXiv**: [2612.27727](https://arxiv.org/abs/2612.27727) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, 4d-reconstruction, camera-rig, gaussian-splatting, pose-free, dynamic-scene, ETH Zurich | **Categories**: cs.CV, cs.GR | **Pages**: 15

**Authors**: Vladislav Lomtev; Denys Nartsev; Marc Pollefeys; Xi Wang

**Affiliation**: ETH Zurich; University of Ulm; Microsoft Research; TUM & MCML

**Abstract**

> Reconstructing dynamic urban scenes from RGB videos requires disentangling camera motion, scene geometry, and object motion. Existing methods often simplify the task by relying on externally provided camera poses, LiDAR measurements, or object annotations. We present RigiTree, a method for reconstructing dynamic urban scenes as explicit 4D Gaussians using only images from a calibrated moving camera rig. Our central insight is that all cameras of a rig share one body trajectory, which constrains the reconstruction. RigiTree combines rig-aware structure-from-motion for pose estimation, cross-camera association that keeps a moving object as one track across camera views, and an ego-motion-compensated scene-flow test that also detects cars moving along the driving direction. To evaluate novel view synthesis away from the training path, we introduce ReplayDrive, a CARLA benchmark. We evaluate our approach using a single 360-degree camera in ReplayDrive and the surround-view camera rig of Argoverse 2. RigiTree reduces pose estimation error by an order of magnitude compared with single-camera estimation. With the same depth input, RigiTree outperforms methods that use ground-truth poses and 3D bounding boxes on ReplayDrive, both on and away from the training path. On real Argoverse 2 data, it also renders held-out frames with higher PSNR than box-based methods. These results show that camera rig geometry provides a powerful constraint for image-only 4D reconstruction of dynamic scenes. Code is available at https://github.com/Irautak/Panoramic_rec4D

**Key findings**

- **Finding**: RigiTree 的 rig 感知位姿估计在 ReplayDrive 与 Argoverse 2 上相对独立单相机将位姿误差分别降低 9× 与 63×；在 Argoverse 2 留出帧上，其有效 PSNR 比最佳基于 3D 框的方法高 1.1 dB。
- **Inference**: 同一 rig 的相机共享一条刚体轨迹，这一几何约束足以在无外部位姿、LiDAR 与目标标注时支撑动态场景的显式 4D 重建。
- **Recommendation**: 拥有已标定多相机或 360 环视 rig 时，应把共享体轨迹显式写入 SfM 与跨相机跟踪，并用自运动补偿的场景流测试检出沿行驶方向运动的车辆。

**Key figures**

*Framework - RigiTree reconstructs dynamic urban scenes in 4D from the images of a moving camera rig alone. (a) From video of a moving rig, here the four cube faces of a 360◦camera, RigiTree recovers one*

![RigiTree: Pose-Free 4D Reconstruction of Dynamic Urban Scenes from a Moving Camera Rig - framework](res/2612.27727_framework.png)

**Why this ranks #15**: 仅用标定移动相机 rig 的图像把动态城市场景重建为显式 4D 高斯，利用 rig 相机共享同一体轨迹约束位姿，结合跨相机目标关联与自运动补偿场景流检测；位姿误差相对独立单相机降低 9×（ReplayDrive）与 63×（Argoverse 2），Argoverse 2 留出帧有效 PSNR 比最佳框方法高 1.1 dB。

---

### 16. MoM: Metric World Mapping on Maps

**arXiv**: [2612.28885](https://arxiv.org/abs/2612.28885) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, metric-mapping, map-prior, multi-view-transformer, pose-graph, visual-localization, University College London | **Categories**: cs.CV, cs.RO | **Pages**: 17

**Authors**: Hengyi Wang; Leonard Bruns; Axel Barroso-Laguna; Alan Savio Paul; Shuai Chen; Tommaso Cavallari; Victor Adrian Prisacariu; Eric Brachmann

**Affiliation**: University College London; Niantic Spatial; University of Oxford

**Abstract**

> Large-scale localization and mapping with monocular SLAM inherently suffers from accumulated drift and scale ambiguity without loop closures, while localization against pre-built 3D maps is prohibitively expensive to scale. In this paper, we introduce MoM, a framework that leverages standard-definition 2D street maps as a universal geometric and metric prior to ground 3D reconstruction. At its core, it is a multi-view transformer that jointly predicts gravity-aligned metric 3D geometry and 3-DoF map localization volumes from images and 2D map tiles. To train our model at scale, we develop a pseudo ground-truth pipeline that fuses neural map matching with SfM poses to correct GPS noise. For large-scale online mapping, we formulate a submap-based pose graph optimization with a max-mixture model to dynamically resolve perceptual ambiguities in map localization. Experiments demonstrate that MoM achieves state-of-the-art large-scale metric tracking and reconstruction, eliminating horizontal drift without loop closures.

**Key findings**

- **Finding**: 在 KITTI 上不启用回环的在线单目模式下，MoM 平均 ATE 为 4.32 m，而 AMB3R-SLAM 为 13.11 m；在 LaMAria 上平均 ATE 为 2.07 m 对 VidMap 的 44.13 m；单张 H100 上以 10–14 FPS、18 GB 显存运行。
- **Inference**: 把重建显式接地到带地理坐标的 2D 街道地图，可在无回环时消除水平漂移，并让 28 段独立建图会话自然对齐成一致度量 3D 城市模型。
- **Recommendation**: 城市级单目建图与定位时，用标准 2D 地图作度量与几何先验，并先用神经地图匹配融合 SfM 位姿校正 GPS 噪声再训练位姿-地图联合模型。

**Key figures**

*Framework - Overview. MoM achieves large-scale, gravity-aligned, metric-scale, and geo-referenced dense 3D mapping and localization by grounding the reconstruction onto 2D standard-definition maps. Here*

![MoM: Metric World Mapping on Maps - framework](res/2612.28885_framework.png)

*Result - Overview of Our Model. Given multi-view images and corresponding 2D map tiles, our feed-forward model unifies 3D reconstruction and map localization. We build upon a frozen multi-view transf*

![MoM: Metric World Mapping on Maps - result](res/2612.28885_result.png)

**Why this ranks #16**: 把标准清晰度 2D 街道地图作为几何与度量先验，用多视角 Transformer 联合预测重力对齐的度量 3D 几何与 3-DoF 地图定位概率体，并配子图位姿图与 max-mixture 优化；KITTI 无回环在线 ATE 4.32 m（AMB3R-SLAM 13.11 m），LaMAria 平均 ATE 2.07 m（VidMap 44.13 m）。

---

### 17. PhysPony: Physics-Aware Global Horse Motion Reconstruction from In-the-Wild Videos

**arXiv**: [2612.29285](https://arxiv.org/abs/2612.29285) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, quadruped-motion, physics-refinement, hsmal, trajectory-estimation, University of Pennsylvania | **Categories**: cs.CV, cs.GR | **Pages**: 11

**Authors**: Yiming Huang; Siyu Li; Qiao Feng; Lingjie Liu

**Affiliation**: University of Pennsylvania

**Abstract**

> Reconstructing quadruped motion from in-the-wild videos is vital for understanding animal behavior and advancing legged robot learning. However, this task remains highly challenging due to the inherent ambiguity of monocular visual cues. Existing methods primarily focus on per-frame pose recovery in camera space while neglecting global trajectory modeling, often resulting in limb ambiguity, inconsistent gait patterns, and physically implausible foot contacts. To this end, we present PhysPony, a framework that unifies global trajectory estimation, local articulation reasoning, and physics-based motion refinement for horses. PhysPony combines feedforward global trajectory estimation and local articulation reconstruction with per-sequence physics-based test-time refinement via an hSMAL template-based simulation agent guided by a mocap-pretrained tracking policy. Together, these components enable globally coherent motion with improved physical consistency and contact stability from in-the-wild videos. Extensive experiments on PASCAL, AnimalMotion, and PFERD datasets demonstrate that PhysPony substantially outperforms prior approaches in both trajectory coherence and physical plausibility. To our knowledge, PhysPony is the first framework to integrate global trajectory reconstruction and physics-based refinement for horse motion reconstruction from in-the-wild videos. The code is released at https://github.com/yh2371/PhysPony.

**Key findings**

- **Finding**: 在 PASCAL 与 AnimalMotion 的定量评测中，PhysPony 完整流程（含物理细化）的足部高度方差为 0.884，相比 Ponymation 的 1.597 降低超过 43%；其无细化版本 KT-PCK@0.1 为 50.8，高于 Ponymation 的 48.0。
- **Inference**: 单目野生动物动作重建的瓶颈在于现有方法只做逐帧相机空间姿态而忽略全局轨迹，导致肢体歧义、步态不一致与不物理的足部接触。
- **Recommendation**: 从野外视频重建四足动物运动时，先做前馈全局轨迹与局部关节恢复，再对每个序列用 hSMAL 模板与预训练追踪策略在仿真中做测试时物理细化。

**Key figures**

*Framework - Given an in-the-wild video, PhysPony first reconstructs the horse’s global trajectory and local body articulation, and then performs physics-based motion refinement through a tracking controll*

![PhysPony: Physics-Aware Global Horse Motion Reconstruction from In-the-Wild Videos - framework](res/2612.29285_framework.png)

*Result - The hSMAL simulation agent. Right: mesh appearance. Left: articu- lated skeleton with joint locations.*

![PhysPony: Physics-Aware Global Horse Motion Reconstruction from In-the-Wild Videos - result](res/2612.29285_result.png)

**Why this ranks #17**: 统一全局轨迹估计、局部关节重建与基于 hSMAL 模拟智能体的逐序列物理测试时细化，用预训练追踪策略修正浮空与穿地；在 PASCAL、AnimalMotion、PFERD 上取得最佳轨迹连贯性，并把足部高度方差相对 Ponymation 降低超过 43%（0.884 vs. 1.597）。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- aigc_3d axis final count: 17
- Wild-cards in this axis: 0
- Figure assets: 2026-12-18/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-18_aigc_3d_entry.md`.
