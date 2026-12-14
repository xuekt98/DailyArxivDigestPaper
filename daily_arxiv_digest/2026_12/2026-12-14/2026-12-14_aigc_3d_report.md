# Mine Arxiv Daily Digest - 2026-12-14 (AIGC 生成 / 编辑 / 3D 重建 Axis, 32 papers)

**Generated**: 2026-12-14 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-11 (announced 2026-12-14 01:00 UTC)

**Batch window**: 2026-12-07T19:00:00Z .. 2026-12-11T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: aigc_3d (32 papers, base 30, cap 35)

**Directions**: aigc_generation (18), aigc_editing (5), recon_3d (9)

**Selection**: 32 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 图像 / 视频 / 3D / 4D 内容的生成与编辑，以及从观测中恢复几何的 3D 重建

**Wild-card**: 0 篇 —— aigc_generation 113 篇、aigc_editing 52 篇、recon_3d 122 篇够格候选都远超本轴 32 个席位，本轴没有启用任何补位名额，也没有靠邻接方向凑数。

本轴 32 篇超基准 30 两篇，未撞到上限 35：aigc_generation 18 篇（基准 18）、aigc_editing 5 篇（基准 5）、recon_3d 9 篇（基准 7，超 2）。recon_3d 的 rel≥9 供给 9 篇本身就超基准 2 篇、全部入选，多出的名额由本轴自身的富余量吸收；aigc_generation 的 rel≥9 供给只有 3 篇，靠 37 篇 rel8 候选补满基准，aigc_editing 同样在基准处用 rel8 补足，同轴内没有别的 direction 能再让出更多名额，也没有 rel≥9 落选。

---

## AIGC 生成（图像 / 视频 / 3D / 4D） · `aigc_generation` (18 papers)

18 篇的主线是「生成要实时、产物要可复用」。实时化：Plan2Stream 把长视频生成压到 640×352 端到端 58 FPS、960×544 下 24 FPS 并联合蒸馏到 4 步采样；DECODE 在 240 秒设定下把 VBench-Long 提到 83.68、图像漂移从 0.77 降到 0.58；说话头像蒸馏成 660 万参数的步模型、单卡约 13 倍实时。产物复用：PartKey 用仅占主干 0.004% 参数的探针零标注解出部件级网格，Mosaic4D 把 CD-3D 从 0.048 降到 0.037，Planopolis 把城市高度 MAE 从 18.75 米降到 1.29 米。加速与自产几何：RRSD 让自回归图像生成加速 6.06–6.25 倍，VideoSRC 让模型自产深度、旋转误差再降 11%。

### 1. Plan2Stream: Real-Time Long Audio-Video Generation with Continuous Planning

**arXiv**: [2612.12018](https://arxiv.org/abs/2612.12018) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, streaming-video-generation, audio-video-joint-generation, diffusion-distillation, real-time-inference, four-step-sampling, Adobe Research | **Categories**: cs.CV | **Pages**: 22

**Authors**: Lin Zhao; Xinru Jiang; Zhengang Li; Hyeonho Jeong; Hongwu Peng; Haoran You; Ohiremen Dibua; Yan Kang; Xue Lin; Yifan Gong

**Affiliation**: Adobe Research; Northeastern University

**Abstract**

> Streaming generation faces a trade-off: larger temporal chunks can improve temporal coherence, while smaller chunks reduce output latency. Plan-then-synthesis designs offer a way to ease this tension by using compact long-range plans to guide synthesis in shorter chunks. However, real-time long streaming poses two challenges: waiting for the full plan delays output, while using all accumulated plans increases cost and extends the plan context beyond the lengths seen during training. To address these challenges, we present Plan2Stream, a two-stage system that continuously plans ahead of synthesis, so synthesis begins once the first plan chunk is ready and each short synthesis chunk receives future guidance throughout denoising. Our Training-Aligned Rolling Guidance and Plan-Aligned RoPE keep the plan context bounded and temporally aligned with synthesis while preserving the short-clip training layout. To enable high-quality output in real time, we jointly distill both stages for four-step generation using an on-policy hybrid formulation that unifies distinct audio and video objectives through their respective conditional moments. We extend training to long self-generated rollouts and use a distributed runtime to overlap planning, synthesis, and decoding for continuous output. Plan2Stream supports eight text-, image-, and audio-conditioned tasks with a single model, and generates hour-scale streams with an end-to-end throughput of 58 FPS at $640 \times 352$ and 24 FPS at $960 \times 544$.

**Key findings**

- **Finding**: 该系统支持 8 种文本、图像与音频条件任务，640×352 下端到端吞吐 58 FPS，960×544 下 24 FPS，可生成小时级连续流。
- **Inference**: 规划与合成分离后，用训练对齐的滚动引导与计划对齐 RoPE 把计划上下文限制在训练见过的长度内，长时漂移便不再来自上下文越界。
- **Recommendation**: 需要实时音视频流式生成时可直接借鉴其规划/合成解耦与分布式运行时，把流式生成推进到小时级连续输出。

**Key figures**

*Framework - Plan2Stream generates continuous streams across eight tasks. The second and bottom rows show hour-long T2AV and TA2AV outputs. Other clips span 5–60 s. Waveforms show generated or input audio*

![Plan2Stream: Real-Time Long Audio-Video Generation with Continuous Planning - framework](res/2612.12018_framework.png)

*Result - Concurrent planning and synthesis in Plan2Stream. The two stages share model parameters and retain separate sink tokens and recent histories. Each plan chunk covers a longer interval of media*

![Plan2Stream: Real-Time Long Audio-Video Generation with Continuous Planning - result](res/2612.12018_result.png)

**Why this ranks #1**: 两阶段持续规划架构把长视频生成压到实时刻度：640×352 下端到端 58 FPS、960×544 下 24 FPS，单模型支持 8 种文本/图像/音频条件任务，并用 on-policy 混合蒸馏把两个阶段联合压到 4 步采样。

---

### 2. PartKey: Unlocking Part-Level 3D Generation in Structured-Latent Models via Attention Probing

**arXiv**: [2612.13905](https://arxiv.org/abs/2612.13905) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, part-level-3d-generation, attention-probing, annotation-free, structured-latent, in-place-completion, Trinity College Dublin | **Categories**: cs.CV | **Pages**: 35

**Authors**: Hubert Kompanowski; Binh-Son Hua; Raghudeep Gadde; Varun Jampani

**Affiliation**: Trinity College Dublin; Arcade AI

**Abstract**

> Structured-latent 3D generators synthesize detailed objects from a single image, yet produce a single monolithic mesh without part structure. Existing part-level methods rely on 3D part annotations, which are scarce, costly to scale, and lock models into fixed conventions for segmentation and connectivity. Rather than training on 3D part datasets, we ask: do pretrained object-level generators already understand parts? We find that they do: without part supervision, cross-attention naturally separates both visible and occluded regions of each part, routing visible cells to their image region and occluded cells to their part's contour. Building on this insight, we introduce PartKey, unlocking annotation-free 3D part generation from a frozen backbone in two stages: lightweight part probes (0.004% of backbone parameters, trained solely on procedural primitives) distill internal features into full-resolution 3D segments, and in-place part completion reuses the frozen generator to reconstruct missing interiors within the surrounding object's spatial context. Keeping the backbone unmodified allows 2D masks and image editing to control part granularity, setting a new state-of-the-art on part-level 3D benchmarks while preserving open-world generalization.

**Key findings**

- **Finding**: 轻量部件探针仅占主干参数的 0.004%，且只用程序化图元训练，即可在完全不使用 3D 部件标注的前提下解出全分辨率部件分段。
- **Inference**: 生成器内部本已区分观察面与需生成面，部件边界解析退化为与类别无关的局部任务，因此不需要引入 3D 部件数据集。
- **Recommendation**: 做可交互 3D 资产时应先探测现成生成器的内部注意力，而不是急于标注部件数据。

**Key figures**

*Framework - Annotation-free, controllable part-level 3D generation. PartKey decomposes an object into complete, pre-assembled 3D parts using a frozen image-to-3D generator, with zero 3D part annotations*

![PartKey: Unlocking Part-Level 3D Generation in Structured-Latent Models via Attention Probing - framework](res/2612.13905_framework.png)

*Result - Overview of PartKey. Left: Frozen 2D priors extract image features and 2D part masks. Top: A standard pass of the frozen image-to-3D generator synthesizes the whole object. Middle: During ge*

![PartKey: Unlocking Part-Level 3D Generation in Structured-Latent Models via Attention Probing - result](res/2612.13905_result.png)

**Why this ranks #2**: 它证明冻结的结构化潜变量 3D 生成器的交叉注意力本身已分离部件的可见区与遮挡区，用仅占主干 0.004% 参数、只在程序化图元上训练的部件探针即可从零标注的冻结骨干解出部件级网格。

---

### 3. BRAVER: Animating RGB References into Reusable RGBA Videos

**arXiv**: [2612.16112](https://arxiv.org/abs/2612.16112) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, rgba-video-generation, alpha-matting, foreground-extraction, transparency-preservation, region-aware-supervision, Zhejiang University | **Categories**: cs.AI, cs.CV | **Pages**: 19

**Authors**: Mingwei Li; Shuning Chang; Yi Yang

**Affiliation**: Zhejiang University; ByteDance Inc.

**Abstract**

> Creating reusable RGBA animations from RGB references requires preserving the intended foreground and its transparency while separating it from the surrounding background. We introduce BRAVER, to our knowledge the first unified framework for text-conditioned RGBA generation, RGB-image-guided animation, and foreground extraction from RGB videos without input mattes. We propose region-aware alpha supervision that combines opaque-core gradient regularization with Fine-grained Alpha Detail Enhancement (FADE) to suppress opacity artifacts while preserving fine boundaries and graded translucency. A pretrained video prior is adapted to this RGBA representation through shared adaptation and task modulation. Background-diverse reference training pairs composited RGB inputs with their original RGBA targets, encouraging foreground preservation across varying backgrounds without a separate output-matting stage. We curate AlphaElements, with approximately 240K videos for reconstruction training and a 60K-pair video-text subset for conditional generation. Our VAE improves reconstruction PSNR over Wan-Alpha, and BRAVER leads the evaluated baselines on most text- and image-conditioned metrics. A direct alpha evaluation on 300 text prompts finds edge defects in 2.3% of its outputs, versus 20.3% for RGB generation followed by matting, and on 500 video cases it reduces alpha MAD by 66.9% and background leakage by 65.5% over the best baseline.

**Key findings**

- **Finding**: 在 300 条文本提示的直接 alpha 评测中，BRAVER 输出的边缘缺陷率为 2.3%，而先 RGB 生成再抠图的方法为 20.3%；在 500 个视频样例上 alpha MAD 相对最优基线降低 66.9%、背景泄漏降低 65.5%，并自建约 240K 视频与 60K 对视频文本子集。
- **Inference**: 把 alpha 作为生成通道直接建模而不是事后抠图，才能保住半透明翅膀这类细粒度渐变边界，也让背景变化下的前景保持更稳。
- **Recommendation**: 需要可复用 RGBA 动画资产时，优先采用端到端生成 alpha 的方案，并按区域感知 alpha 监督抑制不透明伪影。

**Key figures**

*Framework - Text- and RGB-guided RGBA video generation. Left: a text-generated voxel campfire compared with Wan-Alpha. Right: the intended asset includes the dragonfly, reeds, and fine stems; the RGB-ge*

![BRAVER: Animating RGB References into Reusable RGBA Videos - framework](res/2612.16112_framework.png)

*Result - RGBA VAE training. Our RGBA VAE separately encodes RGB and alpha with a shared frozen encoder. A trainable latent-fusion block combines their features into a compact RGBA latent, from which*

![BRAVER: Animating RGB References into Reusable RGBA Videos - result](res/2612.16112_result.png)

**Why this ranks #3**: 首个统一处理文本条件 RGBA 生成、RGB 图像引导动画与无输入 matte 的前景抽取的框架，在 300 条文本提示上边缘缺陷率仅 2.3%（RGB 生成后抠图为 20.3%），500 个视频样例上 alpha MAD 相对最优基线降低 66.9%。

---

### 4. Reference Forcing: Multi-Round Interactive Streaming Video Generation with Visual References

**arXiv**: [2612.15059](https://arxiv.org/abs/2612.15059) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, streaming-video, visual-reference, interactive-generation, training-free, conditioning-cache, Tsinghua University | **Categories**: cs.CV | **Pages**: 10

**Authors**: Minghao Yang; Zechen Bai; Hao Jiang; Guorui Song; Kangjie Chen; Dake Zhong; Luyuan Zhang; Feice Huang; Zihan Gao; Guoxin Zhang; Alex Jinpeng Wang; Haoqian Wang

**Affiliation**: Tsinghua University; KlingAI Research; National University of Singapore; Central South University

**Abstract**

> Visual references provide a natural medium for interactive video generation: a user specifies an object's identity through a reference image, and its subsequent behavior through text. However, integrating these inputs into streaming generation raises two challenges. First, recent history carries the old object's appearance and motion, which can conflict with the new reference and requested motion. Second, across repeated interactions, newly introduced objects must remain faithful to their references while unchanged objects retain identities established earlier. We present Reference Forcing, a framework for reference guided streaming video generation that combines two complementary components without any training. Our first component, reference recache with local refine, incorporates a reference guided image edit into the conditioning cache and attenuates subsequent reads from changed regions of local history, reducing reliance on potentially conflicting visual context. The second, reference sink as memory, retains edited chunks as reference sinks, with per-object versions and spatial read weights. It updates the validity of stored object states after each interaction, suppressing superseded regions while preserving evidence for unchanged objects. To better evaluate reference guided interactive streaming video generation, we also introduce ReferenceStreaming320, a benchmark of 320 scripts and 960 non-reused reference assets spanning four interaction tasks, with object-specific reference lifetimes for evaluating repeated updates and preservation of unchanged objects. Experiments demonstrate that Reference Forcing outperforms competing methods in reference fidelity, interaction success, and overall video quality. These gains include stronger motion adherence and better preservation of unchanged objects across repeated interactions.

**Key findings**

- **Finding**: ReferenceStreaming320 含 320 条脚本与 960 个不复用的参考资产，覆盖四类交互任务，并按物体设定参考生命周期以检验重复更新与未变物体的保持。
- **Inference**: 历史条件里旧物体的外观与运动会与新参考冲突，因此必须同时改写条件缓存，并把编辑过的块保留为带版本与空间读权重的参考汇。
- **Recommendation**: 需要训练自由的多轮视觉参考交互时，优先改造条件缓存与参考汇，而不是重新训练生成器。

**Key figures**

*Framework - Multi-round reference interaction in streaming video. Unlike streaming video generation with text-only interaction, Reference Forcing also uses visual references to guide object appearance c*

![Reference Forcing: Multi-Round Interactive Streaming Video Generation with Visual References - framework](res/2612.15059_framework.png)

*Result - Reference Forcing better preserves reference appearance and follows motion instructions after interactive edits.*

![Reference Forcing: Multi-Round Interactive Streaming Video Generation with Visual References - result](res/2612.15059_result.png)

**Why this ranks #4**: 免训练的参考引导流式视频生成框架，配套发布 320 条脚本、960 个不复用参考资产的 ReferenceStreaming320 基准，覆盖物体插入与替换、场景与服装更新、外观与运动更新四类交互任务。

---

### 5. EgoStage: Scene-Grounded Egocentric Video and 3D Hand Motion Generation

**arXiv**: [2612.15791](https://arxiv.org/abs/2612.15791) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, egocentric-video, hand-trajectory, scene-grounding, diffusion-model, hd-epic-annotation, University of Illinois Urbana-Champaign | **Categories**: cs.CV | **Pages**: 26

**Authors**: Bikram Boote; Ozgur Kara; Junho Kim; James M Rehg

**Affiliation**: University of Illinois Urbana-Champaign

**Abstract**

> Everyday procedural activities require humans to move between multiple fixtures while manipulating objects, posing two challenges for egocentric video generation: maintaining spatial consistency under camera motion and modeling interactions that alter the environment. Existing scene-grounded HOI simulators rely on prescribed hand trajectories and rendered scene observations, while joint hand--video generators lack explicit grounding in the surrounding 3D environment. To bridge this gap, we introduce EgoStage, a unified diffusion framework that jointly generates egocentric video and 3D bimanual hand trajectories within real-world environments. Rather than prescribing future RGB scene appearance, EgoStage leverages view-aligned depth and semantic cues from reconstructed 3D environments to maintain spatial grounding while allowing interaction-induced visual changes. A temporal hand decoder predicts 3D trajectories directly from intermediate video diffusion features, eliminating the need for prescribed future hand motion. To support this formulation, we introduce an automated annotation pipeline that augments HD-EPIC with metric 3D hand trajectories, tracked object masks, and interaction labels, yielding EgoStage-Bench. Experiments on two unseen environments demonstrate strong video generation quality, alongside improved 3D hand trajectory accuracy and generalization to unseen datasets.

**Key findings**

- **Finding**: 在 HD-EPIC 派生的 9025 个片段（七个厨房）上训练后，模型在两个未见厨房的 500 个测试片段上达到 20.58 PSNR、0.726 SSIM 与 0.295 LPIPS。
- **Inference**: 场景对齐的深度与语义线索加上从中间扩散特征直接解码的手部轨迹，可在不规定未来 RGB 的前提下同时保住空间一致性与交互引起的画面变化。
- **Recommendation**: 做第一人称程序性活动生成时，可复用其自动标注流水线补齐度量级 3D 手部轨迹与接触标签。

**Key figures**

*Result - Overview of dense interaction dataset construction. (A) 3D bimanual hand reconstruction with metric alignment. (B) Object tracking, interaction labeling, and synchronized annotation metadata*

![EgoStage: Scene-Grounded Egocentric Video and 3D Hand Motion Generation - result](res/2612.15791_result.png)

**Why this ranks #5**: 首个统一生成第一人称视频与 3D 双手轨迹的场景落地框架，在两个完全陌生厨房的 500 个测试片段上达到 20.58 PSNR、0.726 SSIM 与 0.295 LPIPS，并把手腕误差从 149.1 毫米降到 102.2 毫米。

---

### 6. StruC: Structured SVG Generation via Contour Latent Flow

**arXiv**: [2612.15910](https://arxiv.org/abs/2612.15910) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, svg-generation, structured-representation, latent-flow, vector-graphics, layered-contour, Simon Fraser University | **Categories**: cs.CV, cs.GR | **Pages**: 22

**Authors**: Mingrui Zhao; Pengkai Zhu; Sunil Hadap; Seungbae Bang

**Affiliation**: Simon Fraser University; Amazon

**Abstract**

> Recovering editable vector graphics from a raster image requires inferring the shapes, paint assignments, and drawing order underlying its flattened appearance. We present StruC, an image-conditioned SVG generation method that couples the learning of these properties within a spatially structured contour representation. An SVG is represented by coarse contour occupancy across ordered layers, together with local contour fragments carrying geometry and appearance attributes. We represent contour geometry through spatially sampled on-contour points, decoupling geometric learning from authored curve parameterizations. Structured latent flow models generate contour support and its associated local content, which is decoded and assembled into editable SVGs supporting open strokes, closed shapes, and compound fills. Experiments on the SVG-Stack dataset show that StruC outperforms the evaluated baselines in structural recovery and editability, while maintaining strong raster fidelity and efficient inference. Project Page: https://mingrui-zhao.github.io/StruC/

**Key findings**

- **Finding**: 在 SVG-Stack 上 StruC 的结构与可编辑性指标全面领先：面积 MAE 0.0524、VeC 0.7183、遮挡顺序 0.7435、描边 IoU 0.2675，而 VTracer 栅格保真度更好但缺这些结构指标。
- **Inference**: 把几何与外观解耦到空间采样的轮廓点、并与有序图层的粗占据分离，模型就不必去拟合作者手写的曲线参数化。
- **Recommendation**: 需要从位图反推可编辑矢量图时，优先使用按图层结构而非命令序列建模的方案。

**Key figures**

*Framework - StruC generates structured SVG from raster images, by predicting coarse contour support across ordered layers (left), generating local contour geometry and appearance within this structure (*

![StruC: Structured SVG Generation via Contour Latent Flow - framework](res/2612.15910_framework.png)

*Result - Overview of StruC. Conditioned on the input image, the support flow predicts layer organization and coarse contour locations, and the feature flow generates local latent on this structure. D*

![StruC: Structured SVG Generation via Contour Latent Flow - result](res/2612.15910_result.png)

**Why this ranks #6**: 把 SVG 表示为有序图层上的粗轮廓占据加局部轮廓片段，在 SVG-Stack 上以 0.0524 的面积 MAE 与 0.7435 的遮挡顺序正确率领先基线，模型仅 0.17B 参数、单图推理峰值显存 1.87 GB。

---

### 7. CultureSim: Diverse Cultural Visual Generation via Perspective Simulation

**arXiv**: [2612.16032](https://arxiv.org/abs/2612.16032) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, cultural-generation, multi-agent, persona-dataset, scene-graph-prompt, diversity, Inner Mongolia University | **Categories**: cs.CV | **Pages**: 26

**Authors**: Tianci Wu; Xiaolin Chen; Jinxin Guo; Han Liu; Yinwei Wei; Huaiwen Zhang; Mong-Li Lee; Wynne Hsu

**Affiliation**: Inner Mongolia University; National University of Singapore; City University of Hong Kong; Shandong University

**Abstract**

> Cultural visual generation aims to generate images and videos that faithfully depict social activities in a target culture. Existing methods mainly focus on cultural faithfulness and tend to generate only the most typical form of an activity. However, the same activity often takes different forms across regions and social groups. To generate such diverse forms, we propose CultureSim, a multi-agent cultural simulation framework for diverse and faithful cultural visual generation. To support the simulation, we construct the Diverse Cultural Persona Dataset with 1,211 personas from 16 countries, where each persona is tied to a specific region and one category of cultural activities. Agents conditioned on these personas first describe the activity independently and then review the descriptions of one another, which yields a global description pool. CultureSim then identifies distinct scenes representing different forms of the activity and selects scene-specific descriptions through an optimization strategy. Finally, the selected descriptions are organized into scene graphs that capture element relationships and spatial arrangements, which are transformed into prompts for image and video generation. Extensive experiments demonstrate that CultureSim outperforms existing methods in both cultural faithfulness and generation diversity.

**Key findings**

- **Finding**: Diverse Cultural Persona Dataset 含来自 16 个国家的 1211 个人设，每个人设绑定特定区域与一类文化活动。
- **Inference**: 同一活动的地域与群体差异无法靠单一提示词覆盖，必须让不同文化背景的智能体先各自描述再互评，才能把非典型形态带进生成。
- **Recommendation**: 面向跨文化内容生成时，先构建带区域与活动类别标签的人设池，再做多视角描述与场景图转换。

**Key figures**

*Framework - Comparison between existing methods and CultureSim. (a) Existing methods merge retrieved cultural information into one prompt and produce homogeneous content. (b) CultureSim col- lects descr*

![CultureSim: Diverse Cultural Visual Generation via Perspective Simulation - framework](res/2612.16032_framework.png)

**Why this ranks #7**: 多智能体文化模拟框架，配套构建覆盖 16 个国家、1211 个文化人设的数据集，通过多视角描述互评形成全局描述池，再选场景图转成图像与视频提示词，同时提升文化忠实度与生成多样性。

---

### 8. Don't Waste Tokens: Relaxed Resampling Speculative Decoding (RRSD) for Autoregressive Image Generation

**arXiv**: [2612.16102](https://arxiv.org/abs/2612.16102) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, speculative-decoding, autoregressive-image, visual-token-similarity, inference-acceleration, ms-coco, Indiana University | **Categories**: cs.AI, cs.CV | **Pages**: 37

**Authors**: Juhyung Ha; Yu Wang; Frangil M Ramirez; David J Crandall

**Affiliation**: Indiana University

**Abstract**

> Speculative decoding accelerates autoregressive image generation by verifying several proposed tokens in a single forward pass. At the first rejection, standard speculative decoding commits a replacement and ends the pass because predictions for later positions were computed using the rejected token. We introduce Relaxed Resampling Speculative Decoding (RRSD), which uses visual token similarity to decide when verification can continue. RRSD draws replacement candidates from the target distribution and commits the first one sufficiently similar to the rejected token in the visual codebook. It then verifies later proposals using the predictions from the same pass, relaxing exact sampling from the target distribution. We evaluate RRSD with both self-speculative and draft-based decoding. On MS-COCO, self-speculative RRSD achieves speedups of 6.06$\times$ on LlamaGen-XL and 6.25$\times$ on Lumina-mGPT over standard autoregressive decoding. On LlamaGen-XL, all four image quality scores improve even though the target model assigns lower likelihood to the generated tokens. On Lumina-mGPT, prompt alignment and aesthetic quality remain comparable to autoregressive decoding, while preference scores decline.

**Key findings**

- **Finding**: MS-COCO 上自推测式 RRSD 在 LlamaGen-XL 与 Lumina-mGPT 上分别取得 6.06 倍与 6.25 倍加速，PartiPrompts 上平均解码步数减少 10.93 倍、墙钟加速 6.73 倍。
- **Inference**: 一旦发生拒绝，后续位置的预测都基于被拒 token，因此标准推测解码必须结束该轮；用视觉码本相似度放宽采样后即可继续验证后续提案。
- **Recommendation**: 想在自回归图像生成上换速度时 RRSD 是低改动方案，但需接受目标分布被放宽、Lumina-mGPT 上偏好分数下降这一代价。

**Key figures**

*Framework - Standard AR decoding and RRSD on Lumina-mGPT. Images are generated with standard AR decoding (top) and RRSD (bottom). On PartiPrompts, RRSD uses 10.93× fewer decoding steps on average and ac*

![Don't Waste Tokens: Relaxed Resampling Speculative Decoding (RRSD) for Autoregressive Image Generation - framework](res/2612.16102_framework.png)

*Result - Committing tokens beyond the first rejection. Both methods verify the same draft in a single target-model forward pass. (a) Standard speculative decoding replaces c with c′ and stops, commit*

![Don't Waste Tokens: Relaxed Resampling Speculative Decoding (RRSD) for Autoregressive Image Generation - result](res/2612.16102_result.png)

**Why this ranks #8**: 在 MS-COCO 上自推测式 RRSD 让 LlamaGen-XL 加速 6.06 倍、Lumina-mGPT 加速 6.25 倍；PartiPrompts 上平均解码步数减少 10.93 倍、墙钟加速 6.73 倍，代价是目标模型对生成 token 的似然变低。

---

### 9. WorldWithin: Native 3D Scene Generation in World Space with Video Diffusion Priors

**arXiv**: [2612.16406](https://arxiv.org/abs/2612.16406) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, world-space-generation, 3d-gaussian-splatting, video-diffusion-prior, scene-distillation, few-step-sampling, Shanghai Jiao Tong University | **Categories**: cs.CV | **Pages**: 9

**Authors**: Zeyi Zheng; Xinyang Li; Peng Wang; Yan-Pei Cao; Ran Yi

**Affiliation**: Shanghai Jiao Tong University; Xiamen University; VAST

**Abstract**

> Conventional camera-conditioned video diffusion models generate view-space video latents rather than a persistent world-space scene, requiring post-hoc lifting or reconstruction to obtain an explicit 3D asset. We present WorldWithin, a native 3D scene generator in world space with video diffusion priors. It maintains learnable scene registers alongside video tokens under shared text, image, and camera conditions. Registers interact with one another and integrate multiview video states, while directed self-attention preserves the original video path. An anchor-local decoder maps the resulting scene states to a unified 3D Gaussian scene. Joint learning of video and scene states first uses structured initialization to establish register-to-scene correspondence, then refines geometry and appearance through novel-view differentiable rendering with depth regularization. Scene distillation with video diffusion scoring then reduces the joint video and scene generator to four sampling steps. The video diffusion scorer supplies distribution-matching signals to both direct video latents and latents rendered from the generated 3DGS. WorldWithin achieves strong 3D and photometric consistency for both T2V and I2V, including on single-image-conditioned WorldScore-Static, while producing a scene that can be repeatedly rendered along new camera trajectories.

**Key findings**

- **Finding**: 联合视频与场景生成器经场景蒸馏后可压缩到 4 步采样，同时直接输出可沿新相机轨迹反复渲染的 3D 高斯场景。
- **Inference**: 让场景寄存器与视频 token 在同一扩散过程中互相交互并用锚点局部解码器映射到 3DGS，可以免掉生成后再提升或重建这一步。
- **Recommendation**: 需要既出视频又出可复用 3D 资产的场景生成时，可参考其共享寄存器与定向自注意力结构。

**Key figures**

*Framework - contrasts conventional pipelines with World- Within. Some methods generate multiview images for sub- sequent reconstruction (Gao et al. 2024; Go et al. 2026),*

![WorldWithin: Native 3D Scene Generation in World Space with Video Diffusion Priors - framework](res/2612.16406_framework.png)

*Result - Method overview. Joint learning uses Phase I structured initialization and Phase II rendering refinement. Four-step scene distillation scores direct video and rendered scene latents, while L*

![WorldWithin: Native 3D Scene Generation in World Space with Video Diffusion Priors - result](res/2612.16406_result.png)

**Why this ranks #9**: 在共享文本、图像与相机条件下并行维护可学习场景寄存器与视频 token，场景蒸馏后联合视频与场景生成器只需 4 步采样，即可产出可沿新相机轨迹反复渲染的 3D 高斯场景。

---

### 10. Planopolis: From a Single Layout to a Realistic 3D Urban World

**arXiv**: [2612.16851](https://arxiv.org/abs/2612.16851) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, urban-scene-generation, layout-conditioned, semantic-mesh, video-diffusion, height-aware, KAIST AI | **Categories**: cs.CV | **Pages**: 28

**Authors**: Sangoh Kim; Jinhyeok Choi; Soojong Jeon; Youngjin Shin; Yoonchan Kim; Namwoo Kim; Donghyun Yoon; Yoonjin Yoon; Seungryong Kim

**Affiliation**: KAIST AI; Yonsei University; KAIST Urban Institute

**Abstract**

> Generating realistic 3D urban scenes from top-down layouts remains challenging, as existing approaches struggle to produce detailed geometry while faithfully preserving the input layout. Moreover, realistic appearance generation benefits from semantic guidance that is not readily available for newly generated geometry. We introduce Planopolis, a framework that generates detailed semantic urban meshes directly from semantic and height maps. Building upon a pretrained 3D generative model, we propose Cascaded Semantic Conditioning, which progressively integrates semantic conditioning and decoding across generation stages. Height-aware semantic distribution lifting guides sparse structure generation, while predicted voxel semantics guide shape generation and subsequent face semantic decoding. The resulting semantic meshes provide spatially aligned depth and semantic conditions for video diffusion, enabling realistic appearance generation along camera trajectories with flexible text-driven control. Extensive experiments across diverse urban layouts demonstrate that Planopolis achieves state-of-the-art layout adherence and structural coherence while producing realistic and semantically faithful urban appearances.

**Key findings**

- **Finding**: 在 13 个域内城市场景上 Planopolis 的空间对齐胜率 100%、语义正确性 100%、结构连贯性 97.4%，高度 MAE 为 1.29 米而 MajutsuCity 为 18.75 米；在 20 个域外场景上高度 MAE 为 0.46 米、MajutsuCity 为 12.08 米。
- **Inference**: 视频扩散的外观生成需要与新生成几何空间对齐的语义与深度条件，因此语义必须随几何一起被生成而不是事后贴附。
- **Recommendation**: 城市外观生成应先生成语义网格，再以其深度与语义作为视频扩散条件，才能同时保证布局贴合与语义忠实。

**Key figures**

*Framework - Planopolis generates semantic urban meshes from given layouts. These semantics remain attached to the generated geometry, enabling geometry-consistent semantic guidance for photorealistic ur*

![Planopolis: From a Single Layout to a Realistic 3D Urban World - framework](res/2612.16851_framework.png)

*Result - Overview of Planopolis. From a semantic layout and a height map, stage 1 generates the sparse structure of a chunk together with per-voxel class probabilities, and stage 2 generates the deta*

![Planopolis: From a Single Layout to a Realistic 3D Urban World - result](res/2612.16851_result.png)

**Why this ranks #10**: 从语义图与高度图直接生成带语义的城市场景网格，在 33 个 130×130 米城市场景的评测中相对 MajutsuCity 取得 100% 的空间对齐胜率，高度 MAE 从 18.75 米降到 1.29 米，域外场景更降到 0.46 米。

---

### 11. Self-Rendered Conditioning: Video Diffusion Models Predict the Depth to Control Their Own Camera

**arXiv**: [2612.16863](https://arxiv.org/abs/2612.16863) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, camera-control, depth-prediction, video-diffusion, self-conditioning, inpainting-input, Samsung R&D Institute UK | **Categories**: cs.CV | **Pages**: 19

**Authors**: Ahmed Bourouis; Savas Ozkan; Sinan Mutlu; Yi-Zhe Song; Mete Ozay

**Affiliation**: Samsung R&D Institute UK; SketchX, CVSSP, University of Surrey

**Abstract**

> Camera-controlled image-to-video generation must follow a target camera trajectory while the objects in the scene keep moving. The most accurate methods render the first frame along the trajectory with depth from an external estimator. This depth is not in the units of the trajectory, so its scale has to be estimated for every clip, and it renders moving objects as if they were static. We show that the estimator is not needed: the adapters that steer the camera of a video diffusion transformer (DiT) already encode the geometry of the scene, so the DiT can predict the depth that controls its own camera. In Video Self-Rendered Conditioning (VideoSRC), a lightweight head reads depth through these adapters, the first frame is rendered along the trajectory with this depth, and the rendered frames return to the same DiT through its inpainting input. Camera control and depth share one representation. Compared to a depth head on the frozen DiT, reading depth through the adapters reduces the rotation error by 11% before they receive any depth supervision, and supervising depth through them reduces the depth error by 41%. The known cameras of the training videos fix the unit of depth, so no scale is estimated at inference, and both the camera's distance and the generated frames are closer to the real clip than with an external estimator. Moving objects are masked out of the rendered frames during training and inference, so that the DiT generates their motion. On four benchmarks, VideoSRC reduces the rotation error compared to SCoPE-14B by more than 65%, attains the best visual quality and a higher consistency with the target cameras than every baseline, and holds a static camera while the objects keep moving.

**Key findings**

- **Finding**: 通过相机适配器读深度比在冻结 DiT 上挂深度头的旋转误差低 11%，且在其上做深度监督可把深度误差降低 41%。
- **Inference**: 引导相机的适配器已经编码了场景几何，外部深度估计器是在重复生成器内部已有的信息，且其尺度与相机轨迹单位并不一致。
- **Recommendation**: 做相机可控的图生视频时优先让模型自产深度，并用训练视频的已知相机固定深度单位，推理期不再估计尺度。

**Key figures**

*Framework - Camera control from one image on dynamic scenes. VideoSRC receives the input image (left) and the requested camera, and predicts the depth that controls the camera (below the image). The inp*

![Self-Rendered Conditioning: Video Diffusion Models Predict the Depth to Control Their Own Camera - framework](res/2612.16863_framework.png)

*Result - Method overview. One pass of the frozen video DiT with its camera adapters gives the first-frame tokens h0, from which the Camera-Aware Depth Head (CDH) predicts the depth D0. The first fram*

![Self-Rendered Conditioning: Video Diffusion Models Predict the Depth to Control Their Own Camera - result](res/2612.16863_result.png)

**Why this ranks #11**: 让视频 DiT 通过引导相机的适配器自己预测深度，无需外部深度估计器；相对冻结骨干上的深度头旋转误差降低 11%，经深度监督后深度误差再降 41%，相对 SCoPE-14B 的旋转误差降低超过 65%。

---

### 12. CoAct: Contact-Grounded Human-Scene Interaction Synthesis with Agent Guidance

**arXiv**: [2612.17010](https://arxiv.org/abs/2612.17010) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, human-scene-interaction, contact-plan, agent-guidance, motion-refinement, video-model-prior, Technical University of Munich | **Categories**: cs.CV | **Pages**: 20

**Authors**: Xinyi Zhang; Lei Li; Angela Dai

**Affiliation**: Technical University of Munich; University of Virginia

**Abstract**

> Human-scene interaction synthesis involves both higher-level semantic action planning while also coordinating finer-grained body motion within the 3D scene. We present CoAct, an agent-guided approach that couples high-level interaction planning with geometric motion refinement through explicit, revisable 3D contact plans. An agent uses action semantics and scene context to propose initial 3D contact plans, which translate interaction strategy into spatio-temporal constraints between relevant body parts and target scene locations. To realize these plans with more realistic motion, we use a video model prior to provide natural motion from which we can revise the contact plan. The revised contact plan then guides the optimization of the human motion, improving geometric consistency with the 3D scene while preserving the generated movements. Experiments across diverse real-world 3D scenes demonstrate that our approach significantly outperforms existing baselines in semantic alignment and motion naturalness, supporting complex, multi-stage interactions beyond predefined action categories. In our user study, CoAct receives over 94% of pairwise preferences across text following, physical plausibility, and overall motion quality.

**Key findings**

- **Finding**: 在覆盖文本跟随、物理合理性与整体动作质量的成对比较中，CoAct 获得的偏好率超过 94%。
- **Inference**: 智能体负责语义层的接触规划、视频模型先验负责自然度，二者通过可修订的接触计划衔接，因此全程不需要任何 4D 交互数据。
- **Recommendation**: 合成人景交互数据时，可按「接触计划—自然运动—几何优化」三段式组织而不必专门采集 4D 动捕数据。

**Key figures**

*Framework - CoAct synthesizes 4D human-scene interactions in an input 3D scene (real scan from ScanNet++[53] shown above) and a text prompt describing the desired interaction. We introduce explicit, rev*

![CoAct: Contact-Grounded Human-Scene Interaction Synthesis with Agent Guidance - framework](res/2612.17010_framework.png)

**Why this ranks #12**: 用智能体提出可修订的 3D 接触计划、再借视频模型先验生成的自然运动来修正计划并优化人体动作，在 ScanNet++ 真实场景上显著优于既有 HSI 方法，用户研究中成对偏好率超过 94%。

---

### 13. SoPhy: Physically Plausible Video Generation via Self-Distillation

**arXiv**: [2612.17344](https://arxiv.org/abs/2612.17344) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, physical-plausibility, keyframe-interpolation, feature-alignment, ema-teacher, video-diffusion, Mohamed bin Zayed University of | **Categories**: cs.CV, cs.LG | **Pages**: 25

**Authors**: Md Haider Zama; David Romero; Salman Khan; Ivan Laptev; Fabio Pizzati

**Affiliation**: Mohamed bin Zayed University of Artificial Intelligence (MBZUAI)

**Abstract**

> Video diffusion models can synthesize visually realistic scenes but often struggle to generate physically plausible motion and interactions. Recent approaches address this limitation by transferring knowledge from separately pretrained video understanding models. We investigate whether useful physical guidance can instead be obtained from the generative model itself. Our approach builds on a simple observation: conditioning a video model on sparse keyframes improves the physical plausibility of the videos generated through interpolation. Motivated by this property, we introduce SoPhy, a method for improving physical plausibility with self-distillation. We first adapt a pretrained video diffusion model to keyframe interpolation and use it as a teacher for a student without the additional keyframe information. By aligning pairwise relations between their intermediate features, we transfer the physical plausibility benefits of interpolation to video generation. We update the teacher through an exponential moving average of the student to benefit from improved physical plausibility. Our experiments demonstrate improved physical plausibility over representation alignment baselines using large pretrained models.

**Key findings**

- **Finding**: SoPhy 在 PhyCo 上取得 37.84 的总分，远超预训练基线 Cosmos-2B 的 15.43；在分布外 Physics-IQ 上取得 36.77，基线为 21.97。
- **Inference**: 插值任务中已知中间帧迫使模型遵守物理因果，而这一能力可以从生成模型自身的中间特征里提取并迁移给生成任务。
- **Recommendation**: 想提升视频生成的物理合理性时，可先试自蒸馏插值教师这类不依赖外部理解模型的方案。

**Key figures**

*Framework - Interpolation as teacher. Video models exhibit limited physical plausibility during generation (top). We observe that the same model produces more physically plausible videos when con- ditio*

![SoPhy: Physically Plausible Video Generation via Self-Distillation - framework](res/2612.17344_framework.png)

*Result - SoPhy overview (T2V). We train in two stages. First, we train our model for interpolation, using original videos where noise is injected in parts of the frames. Secondly, we do not propagate*

![SoPhy: Physically Plausible Video Generation via Self-Distillation - result](res/2612.17344_result.png)

**Why this ranks #13**: 把「以稀疏关键帧做插值」这一观察转化为自蒸馏方法，训练学生直接生成物理更合理的视频；在 PhyCo 上总分 37.84（预训练基线 Cosmos-2B 为 15.43），在分布外的 Physics-IQ 上为 36.77（基线 21.97）。

---

### 14. DECODE: Decoupling Unpredictable Content from Drift in Self-Distillation for Long Autoregressive Video Generation

**arXiv**: [2612.18615](https://arxiv.org/abs/2612.18615) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, self-distillation, drift-mitigation, autoregressive-video, target-projection, vbench-long, Philo AI | **Categories**: cs.AI, cs.CV | **Pages**: 28

**Authors**: Xiaoxi Liang; Yishan Huang; Jiasheng Zhang; Renlong Chen

**Affiliation**: Philo AI; University of Hong Kong

**Abstract**

> Autoregressive (AR) video generation, with its streaming and interactive nature, has become a key building block for world models, game engines, and virtual companions, but suffers from severe drift as errors accumulate over long rollouts. Recently, methods based on on-policy self-distillation (OPSD) have been introduced to address this problem, as they provide denser supervision over longer windows than Forcing-based methods. However, existing OPSD-based methods either suffer from severe degradation or achieve only limited gains. In this work, we first find that the drift co-occurs with natural motion, and the resulting unpredictable content degrades the output under the regression loss of OPSD. To this end, we propose DECODE, a novel self-distillation framework that decouples the unpredictable content from the drift on both the data and the training sides. On the data side, we propose Drift Grafting, which adds the difference between the student's online rollout and the real video onto the clean history, preserving the real content while carrying the student's own drift. To further avoid the unpredictable high-frequency details superimposed by grafting, on the training side, we propose Target Projection Supervision, which makes the teacher supervise the student only in the low-frequency band. Besides, we introduce a Content-root Anchor to keep the opening clean. We conduct extensive experiments and demonstrate that DECODE surpasses current state-of-the-art self-distillation methods on VBench-Long and additional drift-sensitive metrics.

**Key findings**

- **Finding**: 240 秒设定下 Self Forcing 加 DECODE 后 VBench-Long 总分 83.68（OPSD-V 为 82.62）、图像漂移 0.58（OPSD-V 为 0.77）、色差 4.96（OPSD-V 为 8.96）。
- **Inference**: 漂移与自然运动共生，其带来的不可预测高频细节无法被回归损失重建，因此必须把教师目标限制在低频带、再让预测补上高频。
- **Recommendation**: 做长时自回归视频时，可照搬其漂移嫁接与目标投影监督，并额外用内容根锚点守住开场质量。

**Key figures**

*Framework - A 4-min autoregressive rollout of the base model Self Forcing [15], the OPSD-V [28] and the DECODE. DECODE further reduces the drift in the subject (yellow boxes), the background and the ima*

![DECODE: Decoupling Unpredictable Content from Drift in Self-Distillation for Long Autoregressive Video Generation - framework](res/2612.18615_framework.png)

**Why this ranks #14**: 在 240 秒设定下把 OPSD 回归损失中的不可预测内容与漂移解耦：Self Forcing 上 VBench-Long 总分从 82.62 提到 83.68、图像漂移从 0.77 降到 0.58，LongLive 上从 83.54 提到 84.07。

---

### 15. From Diffusion to Real Time: A Character-Agnostic Recipe for Distilling Audio-Driven Talking-Head Video into Small Autoregressive Avatars

**arXiv**: [2612.18661](https://arxiv.org/abs/2612.18661) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, talking-head, autoregressive-avatar, speech-driven, real-time-rendering, diffusion-distillation, University of Belgrade | **Categories**: cs.CV, cs.GR, cs.LG | **Pages**: 18

**Authors**: Andrija Petrović; Miloš Milićević; Emilija Stevanović; Vasilije Todorović; Andreja Andrejić

**Affiliation**: University of Belgrade, Faculty of Organizational Sciences; University of Belgrade, Faculty of Mathematics; Factory Group

**Abstract**

> Audio-driven video diffusion models such as InfiniteTalk produce convincing talking-head video, but they need several GPU-seconds for every second of output and cannot drive an interactive avatar. We present a recipe that distils a few hours of a teacher's renders of one character into a 6.6M-parameter autoregressive step model that generates the full 416x720 frame from speech alone, at about 13x real time on a single GPU and with dozens of concurrent real-time streams per GPU after TensorRT compilation. The recipe is identical for every character and needs no landmarks, no 3D model and no per-character tuning: an autoencoder at 5 latents per second whose encoder sees a five-frame window, head stabilisation, an L1 step model trained free-running, a mouth expert trained with lip-sync and perceptual losses that never re-enters the history, and a reference decoder trained adversarially against discriminators on frozen DINOv3 features. We evaluate on six characters (two studio presenters, two photorealistic synthetic people, a stylised CGI character and an anime character) and compare with open-source lip-sync and talking-head methods. On the four characters trained with the full recipe, lip-sync confidence exceeds the teacher's on every character, and the reference decoder raises facial detail from 0.60 to 0.87 of the teacher's while halving FID. The face-detector-based methods we compare with cannot process the anime character without manual help, whereas the recipe applies unchanged. We also trace uneven motion of the student to dropping teacher frames and encoding keyframes only, and show that a five-frame encoder window at the native 25 fps makes the mouth motion as even as the teacher's. Code and an end-to-end training pipeline accompany the paper.

**Key findings**

- **Finding**: 6.6M 参数的步模型在单 GPU 上以约 13 倍实时生成完整 416×720 帧，TensorRT 编译后单卡可承载数十路并发实时流。
- **Inference**: 教师渲染里已包含唇形与头动的全部监督，只要把头位从预测目标里剔除、并用五帧窗口编码器保留帧间运动，学生就能用极小模型复现教师表现。
- **Recommendation**: 部署交互式说话头像时优先蒸馏小自回归步模型，并按论文配方用 DINOv3 特征判别器替代几乎学不会区分的 PatchGAN。

**Key figures**

*Framework - The four new characters. Top: teacher (InfiniteTalk) frame; bottom: our real-time student at the same moment of a held-out clip, generated from the audio alone (the student’s head follows th*

![From Diffusion to Real Time: A Character-Agnostic Recipe for Distilling Audio-Driven Talking-Head Video into Small Autoregressive Avatars - framework](res/2612.18661_framework.png)

*Result - summarises the recipe. Every stage is trained per character, except the autoencoder, the audio features and the lip-sync expert, which are shared by all characters of a data set.*

![From Diffusion to Real Time: A Character-Agnostic Recipe for Distilling Audio-Driven Talking-Head Video into Small Autoregressive Avatars - result](res/2612.18661_result.png)

**Why this ranks #15**: 把数小时教师渲染蒸馏为 660 万参数的语音驱动自回归步模型，单卡约 13 倍实时生成完整 416×720 帧；四个用完整配方训练的角色上唇同步置信度超过教师，参考解码器把面部细节从教师的 0.60 提到 0.87 并把 FID 减半。

---

### 16. Mosaic4D: Ray-Anchored 4D Mesh Generation

**arXiv**: [2612.18685](https://arxiv.org/abs/2612.18685) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, 4d-mesh-generation, ray-anchoring, box-token, video-to-3d, actionbench, Technical University of Munich | **Categories**: cs.CV | **Pages**: 23

**Authors**: Robin Borth; Matthias Nießner

**Affiliation**: Technical University of Munich

**Abstract**

> Generating high-quality 4D meshes from video, a key step toward building dynamic virtual worlds, requires a precise correspondence between each frame's image evidence and the generated geometry. Existing 4D generators generate the whole sequence in one canonical box, which costs resolution and quality under large translations and deformations. We introduce Mosaic4D, which generates every frame in its own tight box anchored on the frame's camera rays and solves for the placement of all boxes jointly, so the geometry always projects exactly onto its pixels while the frames exchange information implicitly in latent space. By design, this per-frame conditioning avoids inconsistent feature aggregation, remains valid under deformation, and enables single-image, multi-view and dynamic generation in one unified architecture. We further propose a novel box token from which the model resolves each frame's relative scale, which moves the box along its rays and recovers the object's relative depth; at test time, a ray-anchored box optimization places a tight box around the object. Mosaic4D generates high-quality 4D meshes and sets the state of the art on ActionBench and on our new, more challenging Mosaic4DBench with large deformations. Anchored in the input camera, Mosaic4D also generates 4D scenes by decomposing a single video into its static part and moving objects.

**Key findings**

- **Finding**: 在 ActionBench 上 Mosaic4D 的 CD-3D 为 0.037、CD-4D 为 0.055、F1 为 0.698，优于 Pixal3D 的 0.048/0.160/0.606 与 ActionMesh 的 0.055/0.086/0.552。
- **Inference**: 逐帧条件化避免了跨帧特征聚合的不一致，且在大平移与大形变下仍然成立，代价是需要用盒标记解析每帧的相对尺度与深度。
- **Recommendation**: 从视频生成 4D 网格时优先采用逐帧射线锚定的紧致盒，而不是在单一规范盒内生成整段序列。

**Key figures**

*Framework - Ray-anchored 4D generation from a single video. From a video of a dynamic scene, Mosaic4D generates 4D meshes that stay aligned with the input frames (top). Its tight, ray-anchored boxes yie*

![Mosaic4D: Ray-Anchored 4D Mesh Generation - framework](res/2612.18685_framework.png)

*Result - Method overview. Top: 4D scene generation. Moving objects are segmented and their occluded parts completed, a 3D scene generator reconstructs the static background, Mosaic4D generates the ob*

![Mosaic4D: Ray-Anchored 4D Mesh Generation - result](res/2612.18685_result.png)

**Why this ranks #16**: 为每一帧生成锚定在该帧相机光线上的紧致盒子并联合求解所有盒子的位置，在 ActionBench 上把 CD-3D 从最优基线的 0.048 降到 0.037、CD-4D 从 0.076 降到 0.055，F1 从 0.606 提升到 0.698。

---

### 17. Faithful Observation-Grounded 3D Mesh Generation via Latent Forcing

**arXiv**: [2612.18731](https://arxiv.org/abs/2612.18731) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, mesh-generation, observation-faithfulness, latent-forcing, multi-view, pose-estimation, KAIST | **Categories**: cs.CV | **Pages**: 15

**Authors**: Jonghoon Lee; Seong Hyeon Park; Byungwoo Jeon; Doosan Baek; Jinil Kim; Jinwoo Shin

**Affiliation**: KAIST; Ajou University; Physics Sim Lab

**Abstract**

> Recent 3D mesh generators produce visually compelling assets, yet faithfully reconstructing specific objects from real-world observations remains challenging. A practical mesh generation framework must jointly preserve observed 3D geometry and pixel-aligned appearance from one or more views while plausibly completing unseen regions. However, these observations often serve only as coarse conditioning signals, allowing generated geometry and appearance to deviate from the input. Moreover, existing 3D mesh benchmarks provide limited coverage of realistic scenes and challenging observation conditions needed to assess reconstruction faithfulness in real-world scenarios. To address these gaps, we introduce FORGE3D (Faithful Observation-Grounded 3D Mesh Generation), an observation-faithful mesh generation pipeline, and FORGE3DBench, a benchmark for evaluating observation faithfulness under realistic multi-view conditions. FORGE3D directly encodes geometric and visual observations into the generative latent space through geometry and appearance latent forcing, initializing generation from observed evidence. Applied to a pretrained generator, latent forcing already improves geometric fidelity without additional training, and finetuning with correspondence-aware multi-view attention further improves appearance. FORGE3DBench features more than 300 unique assets across 20 simulated backgrounds with 24 camera viewpoints, encompassing varied object placements, lighting conditions, and occlusions. Across three benchmarks, FORGE3D achieves state-of-the-art multi-view reconstruction performance in both geometry and appearance and improves downstream 6D pose estimation.

**Key findings**

- **Finding**: FORGE3DBench 覆盖 300 余个资产、20 个模拟背景与 24 个相机视角，涵盖不同摆放、光照与遮挡；FORGE3D 在其上取得几何与外观的多视角重建最优。
- **Inference**: 若观测只作为粗条件信号，生成几何与外观就会偏离输入，因此必须让生成从被观测证据初始化，而不是从噪声出发。
- **Recommendation**: 评估生成式重建时应专门评测观测忠实度，并检查下游 6D 位姿估计是否同步受益。

**Key figures**

*Framework - Overview of FORGE3D. Conventional 3D generators initialize their generative flows from pure Gaussian noise (left). FORGE3D instead encodes observed 3D points and image features with the gene*

![Faithful Observation-Grounded 3D Mesh Generation via Latent Forcing - framework](res/2612.18731_framework.png)

*Result - FORGE3D Pipeline. (a) We back-project per-view depth into 3D, fuse the visible points in a shared canonical space, and use correspondences between voxels and image patches to aggregate multi*

![Faithful Observation-Grounded 3D Mesh Generation via Latent Forcing - result](res/2612.18731_result.png)

**Why this ranks #17**: 用几何与外观的潜变量强制把观测直接编码进生成潜空间，使生成从观测证据出发；配套 FORGE3DBench 含 300 余个资产、20 个模拟背景与 24 个相机视角，并在三个基准上取得多视角重建的几何与外观双最优。

---

### 18. There and Back Again: Higher-Order Bidirectional Consistency for Few-Step Flow Matching

**arXiv**: [2612.18933](https://arxiv.org/abs/2612.18933) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, few-step-generation, flow-matching, inversion, image-editing, teacher-forcing, University of Texas at Austin | **Categories**: cs.CV | **Pages**: 24

**Authors**: Krishna Srikar Durbha; Shashank Gupta; Alan C. Bovik

**Affiliation**: The University of Texas at Austin; University of Colorado Boulder

**Abstract**

> Principled few-step generation frameworks such as MeanFlow learn the average velocity over a time interval, and Bidirectional Flow Matching (BiFM) extends them to inversion by tying the forward and backward average velocities over the same interval. However, we observe that BiFM, like MeanFlow, is trained only at states constructed from ground-truth data (i.e., teacher forcing), whereas inversion queries the model at states reached by its own steps. We derive zeroth- and higher-order constraints to train the model at these reconstructed states, along with their first-order forms. Through 2D toy experiments, we show that self-forcing degrades generation, whereas anchoring the reconstructed state to ground-truth data improves reconstruction while preserving generation. Hence, we propose JBiFM, which extends BiFM with a single teacher-forced higher-order term that aligns the instantaneous velocity at the reconstructed state with that at the true state. On ImageNet $256{\times}256$, JBiFM improves reconstruction at every model scale and generation at larger scales, achieving a 0.169 (16.9-point) higher SSIM than BiFM at 4 steps on SiT-XL/2. When distilling SD3-Medium, JBiFM reduces FID by 7.52 and 4.48 at 1 and 2 steps, respectively, compared to the next-best student, while best preserving the background in real-image editing.

**Key findings**

- **Finding**: ImageNet 256×256 上 SiT-XL/2 四步生成的 SSIM 比 BiFM 高 0.169（16.9 点），蒸馏 SD3-Medium 时 1 步与 2 步的 FID 分别降低 7.52 与 4.48。
- **Inference**: BiFM 与 MeanFlow 一样只在真值构造的状态上训练，而反演查询的是模型自身走出的状态，这一分布错配正是重建掉点的来源。
- **Recommendation**: 做少步生成或免训练反演编辑时，可在流匹配训练里加入重建状态处的高阶速度一致性项。

**Key figures**

*Framework - Samples from few-step editing of PIE-Bench images with SD3 students trained by MeanFlow, BiFM, and JBiFM with guidance value of 4 and 8 inference steps, next to SD3-Medium with guidance value*

![There and Back Again: Higher-Order Bidirectional Consistency for Few-Step Flow Matching - framework](res/2612.18933_framework.png)

*Result - Generation and inversion on unconditional and class-conditional toy targets. Grey points show the data, generation is shown in blue, and reconstruction after inversion in orange. Black points*

![There and Back Again: Higher-Order Bidirectional Consistency for Few-Step Flow Matching - result](res/2612.18933_result.png)

**Why this ranks #18**: 给双向流匹配补上一个 teacher-forced 的高阶项，让重建状态处的瞬时速度与真值状态对齐；在 ImageNet 256×256 上 SiT-XL/2 四步生成的 SSIM 比 BiFM 高 0.169（16.9 点），蒸馏 SD3-Medium 时 1 步与 2 步的 FID 分别下降 7.52 与 4.48。

---

## AIGC 编辑（指令编辑 / 修补 / 个性化） · `aigc_editing` (5 papers)

5 篇都在解「编辑多轮之后不漂移」与「把几何对齐做进编辑」。多轮：Drift Rehearsal 让编辑器在自己的编辑历史上继续训练，MTER-Bench 的 100 条 12 轮编辑链上取得 55% 的 12 轮累积成功率，比 Qwen-Image-Edit 高 43 个百分点。多视角视频试衣 TesserOn 把 ViViD 子集 FVD 从 74.6 降到 47.0、LPIPS 从 0.063 降到 0.038。免训练插入弱势交通参与者后，四个开源驾驶模型只有 35%–71% 的情况感知到儿童，而 2D 检测器达到 84%。一步反演把跨域合成提速至少 8.4 倍到 0.98 秒；旋转式残差转向的同一套配置可从 4B 直接迁到 9B 模型。

### 19. Out of Nowhere: Geometry-Grounded, Training-Free Insertion of Vulnerable Road Users for Stress-Testing Driving Models

**arXiv**: [2612.14180](https://arxiv.org/abs/2612.14180) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-3D, corner-case-generation, training-free, driving-safety, video-editing, stress-testing, Innovation Center California (ICC) | **Categories**: cs.AI, cs.CV, cs.RO | **Pages**: 36

**Authors**: Nima Sedaghat

**Affiliation**: Innovation Center California (ICC), Volkswagen Group of America

**Abstract**

> The events that decide the safety of a driving model (a child darting out from behind a parked car) are almost absent from recorded fleet data and dangerous to stage. We present a pipeline that inserts such events into real monocular driving video and uses them to stress-test open driving models. Current video editors are not made for this: text-driven editors cannot be told where the child should go, and most insertion models that follow a box or a trajectory must be trained for the task and can still leave the box empty. Our pipeline needs no training. A scenario is written like a test protocol and a planner turns it into a path in the scene and a box in every frame, so each inserted child comes with planned ground truth: 2D boxes and 3D ground-plane positions, occlusion masks, the reveal frame and the time to collision. The renderer is a training-free wrapper around a pretrained video diffusion model: it changes only the sampling loop, not the model. An SDEdit-style masked-blend pass turns a person-shaped hint in the box into a child that fits the scene, and keeps the source unchanged outside the edited region; without the hint, the same pass leaves the box empty. Pinning the real car's latent makes the child emerge from behind the car, not painted over it. We build OoN-Bench, a corner-case benchmark inspired by Euro NCAP child tests, in which every threat clip has a matched clip without the child, so that, together with perception controls, scenario failures can be told apart from synthesis artifacts. We test four open driving models, with a 2D detector as a perception reference, and measure whether they perceive the child and whether their plans change because of it. On windows with the child verified visible, 1 s after it appears, the models perceive it in only 35-71% of cases, against 84% for the detector; the plans cross the child's path as often with the child as without it.

**Key findings**

- **Finding**: 在儿童出现 1 秒后且确认可见的窗口上，四个开源驾驶模型仅在 35%–71% 的情况下感知到儿童，而作为参照的 2D 检测器达到 84%。
- **Inference**: 多数模型即使看见儿童，其规划路径穿越儿童位置的比例与无儿童时相当，说明感知缺口并没有转化为行为改变。
- **Recommendation**: 评估驾驶模型安全性时应使用成对的有/无威胁片段，以区分场景导致的失败与合成瑕疵。

**Key figures**

*Framework - A child appears out of nowhere. The same four full frames of one clip, so every row is the identical video at the identical instants. Top: clean source—the parking-lot scene contains no pede*

![Out of Nowhere: Geometry-Grounded, Training-Free Insertion of Vulnerable Road Users for Stress-Testing Driving Models - framework](res/2612.14180_framework.png)

*Result - The method on one real example (each crop shows the child’s region). A grey-chessboard pictogram is pasted into the planned box and the video is noised to strength s. After every denoising s*

![Out of Nowhere: Geometry-Grounded, Training-Free Insertion of Vulnerable Road Users for Stress-Testing Driving Models - result](res/2612.14180_result.png)

**Why this ranks #19**: 免训练地把「儿童从停放车辆后冲出」这类事件插入真实单目驾驶视频，并配套每个威胁片段配一个无儿童对照片段的 OoN-Bench；在儿童可见 1 秒后，四个开源驾驶模型只有 35%–71% 的情况能感知到，而 2D 检测器达到 84%。

---

### 20. TesserOn: Synchronized Multi-View Video Virtual Try-On from a Single Video

**arXiv**: [2612.16588](https://arxiv.org/abs/2612.16588) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-3D, virtual-try-on, multi-view, video-editing, flow-matching, body-representation, South China University of Technology | **Categories**: cs.CV | **Pages**: 20

**Authors**: Xiangyu Sai; Loc-Phat Truong; Hugo Bertiche; Alberto Garcia-Garcia; Thabo Beeler; Sergio Orts-Escolano; Yong Xu; Sergio Escalera; Meysam Madadi

**Affiliation**: South China University of Technology; Universitat de Barcelona; Google; Computer Vision Center; Guangdong Provincial Key Laboratory of Multimodal Big Data Intelligent Analysis

**Abstract**

> Judging a garment means seeing it on a moving person from every side. Current virtual try-on (VTON) delivers only part of this: video VTON is tied to the camera that filmed the person, multi-view VTON is frozen in time, and chaining the two lets the errors of the first stage spread to every generated view. We present TesserOn, which generates synchronized multi-view try-on videos from a monocular video, a garment image, and view-specific body conditions with one unified network. TesserOn tiles the views of a time instant on a canvas and stacks canvases along time, so that editing the garment in the observed view and synthesizing the unobserved views become a single inpainting problem, solved by a pretrained image DiT without new view or temporal layers. NCS-PosMap, a new dense body representation, combines invariant anatomical colours with view-dependent normal shading to condition generation and guide correspondence routing in Structured Cross-View Attention (SCVA), without requiring camera parameters as network inputs. A role-conditioned training scheme with noise-perturbed context enables the network to autoregressively extend its outputs across time and viewpoints spanning $360^\circ$. Area-weighted flow matching up-weights supervision on the regions to be generated. As a video VTON model on our ViViD test subset, TesserOn lowers FVD from 74.6 to 47.0 and LPIPS from 0.063 to 0.038 against the best competing result for each metric; on MV-Fashion, the complete TesserOn reduces paired novel-view FVD from 456.0 to 29.7 and LPIPS from 0.112 to 0.055 against a retrained Eevee + MV-Adapter cascade, evaluated across nine generated viewpoints. Code is available at: https://github.com/locphattruong/TesserOn

**Key findings**

- **Finding**: 作为视频虚拟试衣模型，TesserOn 在 ViViD 测试子集上把 FVD 从 74.6 降到 47.0、LPIPS 从 0.063 降到 0.038；在 MV-Fashion 上成对新视角 FVD 从 456.0 降到 29.7、LPIPS 从 0.112 降到 0.055。
- **Inference**: 把各视角平铺到画布再沿时间堆叠后，观察视角的服装编辑与未观察视角的合成统一为一次图像补全，因而无需新增视角或时间层。
- **Recommendation**: 做多视角视频试衣时可用视角平铺加身体位置图的方式复用预训练图像 DiT，避免两阶段级联带来的误差扩散。

**Key figures**

*Framework - Synchronized multi-view video virtual try-on with TesserOn. Given a target garment, a monocular source video, and view-specific NCS-PosMaps, TesserOn jointly generates synchro- nized try-on*

![TesserOn: Synchronized Multi-View Video Virtual Try-On from a Single Video - framework](res/2612.16588_framework.png)

*Result - Overview of TesserOn. (1) Inputs: Garment tokens (Cctx, G), a garment-masked source video, and per-view NCS-PosMaps. (2) Unified view–time canvas: Four views per frame are tiled into [body m*

![TesserOn: Synchronized Multi-View Video Virtual Try-On from a Single Video - result](res/2612.16588_result.png)

**Why this ranks #20**: 把多视角与视频统一成一个图像 DiT 的补全问题：ViViD 测试子集上 FVD 从 74.6 降到 47.0、LPIPS 从 0.063 降到 0.038；MV-Fashion 上成对新视角 FVD 从 456.0 降到 29.7、LPIPS 从 0.112 降到 0.055，覆盖 9 个生成视角。

---

### 21. Drift Rehearsal: Learning Error Compensation for Multi-Turn Image Editing

**arXiv**: [2612.17123](https://arxiv.org/abs/2612.17123) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-3D, multi-turn-editing, error-compensation, self-distillation, instruction-following, mter-bench, Tencent | **Categories**: cs.CV | **Pages**: 45

**Authors**: Jiwei Zhu; Jinyang Li; Bing Su; Fengyuan Piao; Baoyan Zhuang; Pengda Qin; Yue Ma; Wei Xu

**Affiliation**: Tencent; Tsinghua University

**Abstract**

> In multi-turn image editing, repeatedly modifying generated outputs can degrade image appearance and erase earlier edits. Paired training starts each edit from a reference image, giving the editor little exposure to the deviations it encounters in its own outputs. We introduce Drift Rehearsal to train the editor on both perturbed reference inputs and its own editing histories. Error-Recycling Compensatory Editing (ERCE) perturbs the reference input with recycled prediction residuals and retains the original edit target to supervise both the requested change and compensation for the perturbation. The same perturbed image conditions the edit and, for some samples, supplies the noised latent state, exposing input deviations during denoising. In a second stage, we continue ERCE and add Student-Rollout DMD, distilling the distribution of fully sampled student outputs at each turn under guidance from a teacher conditioned on the source image and accumulated instructions. We introduce MTER-Bench, which tracks the requirements that remain in effect across 1,200 instructions in 100 twelve-turn editing chains. Drift Rehearsal achieves 55% twelve-turn cumulative success on MTER-Bench, improving on Qwen-Image-Edit by 43 percentage points, with additional gains on MSE-Benchmark and LME-Bench.

**Key findings**

- **Finding**: MTER-Bench 覆盖 100 条 12 轮编辑链共 1200 条仍在生效的指令要求，Drift Rehearsal 取得 55% 的 12 轮累积成功率，比 Qwen-Image-Edit 高 43 个百分点。
- **Inference**: 成对训练每次都从参考图出发，模型因此很少见到自身输出里的偏差，所以误差补偿必须显式把自身编辑历史引入训练。
- **Recommendation**: 做多轮图像编辑时应同时训练「扰动参考输入」与「学生自身编辑历史」两条支路，并在第二阶段加上学生滚动蒸馏。

**Key figures**

*Framework - Appearance retention and multi-turn reliability. (a) Fifteen-turn editing. (b) Five successive edits: zoom out, warm evening lighting, extend right, add a boy, and sunset clouds. Boxes highl*

![Drift Rehearsal: Learning Error Compensation for Multi-Turn Image Editing - framework](res/2612.17123_framework.png)

*Result - Constructing a compensatory edit. (a) Reaching the edit target from the perturbed input requires both the requested edit and compensation for the input deviation. (b) ERCE noises either the*

![Drift Rehearsal: Learning Error Compensation for Multi-Turn Image Editing - result](res/2612.17123_result.png)

**Why this ranks #21**: 用回收的预测残差扰动参考输入并让编辑器在自己的编辑历史上继续训练，在 MTER-Bench 的 1200 条指令、100 条 12 轮编辑链上取得 55% 的 12 轮累积成功率，比 Qwen-Image-Edit 高 43 个百分点。

---

### 22. Fast Cross-Domain Image Composition via One-Step Inversion

**arXiv**: [2612.17929](https://arxiv.org/abs/2612.17929) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-3D, image-composition, one-step-inversion, few-step-generator, dino-foreground, style-harmonization, Electrical and Electronic Engineering | **Categories**: cs.CV | **Pages**: 16

**Authors**: Sunghyun Kim; Sangbeom Han; Minsik Lee

**Affiliation**: Department of Electrical and Electronic Engineering, Hanyang University; School of Electrical Engineering, Hanyang University ERICA

**Abstract**

> Cross-domain image composition inserts an object into a background image of a different visual domain to form a composite image, requiring the object to adapt to the style of the background while preserving its identity and the original background content. In this area, diffusion-based methods have been proposed to leverage the remarkable generative capabilities of diffusion models. However, these approaches incur high inference costs due to iterative inversion or multi-step generation. To address these issues, we propose fASt cross-domAin comPosition via one-step inversion (ASAP), a framework in which a one-step inversion model maps the composite image to a task-specific initial latent, enabling a frozen few-step generator to produce a harmonized result. The inversion network takes a foreground mask as an additional input and incorporates DINOv2 foreground features through a spatially masked cross-attention branch. To train this model, we construct synthetic pairs using differently stylized variants of the same scene as references. We supervise the network with reconstruction and foreground feature losses, along with Gaussian moment regularization. At inference, we apply blended sampling and training-free attention injection of background into the generator to effectively handle substantial domain discrepancies. Experiments demonstrate the effectiveness and efficiency of ASAP, achieving state-of-the-art or competitive performance with at least an 8.4$\times$ speedup over existing image composition methods and an inference time of 0.98s.

**Key findings**

- **Finding**: 相对已有图像合成方法至少取得 8.4 倍加速，单次推理耗时 0.98 秒，效果达到最优或有竞争力。
- **Inference**: 迭代反演与多步生成是跨域合成的主要开销，而从合成图到初始潜变量这一步其实可以单独学习成一个网络。
- **Recommendation**: 有明确前景掩码的跨域合成任务可先学一步反演网络再交给少步生成器，省下迭代反演的推理成本。

**Key figures**

*Framework - Overview of ASAP. Left: One-step inversion model predicts a task-specific initial latent from a composite image, which is then processed by a frozen few-step generator with background-preser*

![Fast Cross-Domain Image Composition via One-Step Inversion - framework](res/2612.17929_framework.png)

*Result - Overview of the proposed training framework.*

![Fast Cross-Domain Image Composition via One-Step Inversion - result](res/2612.17929_result.png)

**Why this ranks #22**: 用一步反演网络把合成图映射为任务相关的初始潜变量，配合冻结的少步生成器完成跨域合成，相比既有图像合成方法至少提速 8.4 倍，单次推理 0.98 秒。

---

### 23. Don't Disconnect, Just Redirect: Rotation-Based Residual Steering for Multi-Instance Image Editing

**arXiv**: [2612.18495](https://arxiv.org/abs/2612.18495) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-3D, multi-instance-editing, training-free, residual-steering, attention-preservation, instance-disentanglement, National Taiwan University | **Categories**: cs.CV | **Pages**: 21

**Authors**: Jing-Cheng Yang; Ling Lo; Jian-Yu Jiang-Lin; Wen-Huang Cheng

**Affiliation**: National Taiwan University; National Tsing Hua University

**Abstract**

> Multi-instance image editing requires a model to execute several local instructions simultaneously while preventing interference between edits and maintaining visual coherence. Existing methods commonly separate edits through independent denoising branches or attention restrictions, but often produce visually incoherent results with visible seams or artifacts. To address this tension, we propose RoSIE, Rotation-based Steering for Instance Editing, a training-free framework that steers residual updates after each transformer block, preserving cross-instance interactions during attention computation. RoSIE derives complementary steering signals from reference-image, instruction, and neighboring-instance tokens within the same forward pass to control source appearance, guide target semantics, and discourage instance fusion. It combines these objectives into a single rotation of each token's residual-update deviation, adjusting its direction while preserving its magnitude. Experiments on multi-instance editing benchmarks demonstrate improved instance disentanglement and edit fidelity with limited perceptual quality degradation, yielding a more favorable trade-off than existing approaches. Further analyses show that rotation-based steering offers a better edit-fidelity--quality trade-off than additive steering under matched average strength. The same steering configuration also transfers from FLUX.2 Klein 4B to the deeper 9B model without retuning.

**Key findings**

- **Finding**: 同一套 steering 配置可从 FLUX.2 Klein 4B 直接迁移到 9B 模型而无需重调，并在多实例编辑基准上取得更好的编辑保真度与画质权衡。
- **Inference**: 独立去噪分支或注意力限制会切断实例之间的视觉交互，而对残差更新方向做旋转能在保留注意力的同时改变语义落点。
- **Recommendation**: 多实例编辑优先考虑在 block 级残差上做方向调制，而不是拆分去噪分支。

**Key figures**

*Framework - Multi-instance editing. Each instance (coloured masks; targets listed below each row) is edited to its own target. RoSIE edits every instance accurately while keeping the scene coherent. The*

![Don't Disconnect, Just Redirect: Rotation-Based Residual Steering for Multi-Instance Image Editing - framework](res/2612.18495_framework.png)

*Result - Overview. After every block, RoSIE turns the token-specific part of each latent token’s update on its sphere: inside instances away from what its reference token writes, toward its instructi*

![Don't Disconnect, Just Redirect: Rotation-Based Residual Steering for Multi-Instance Image Editing - result](res/2612.18495_result.png)

**Why this ranks #23**: 免训练地在每个 transformer block 之后旋转残差更新方向而不切断跨实例注意力交互，在多实例编辑基准上取得更好的实例解耦与编辑保真度权衡，且同一套配置可从 FLUX.2 Klein 4B 无需重调直接迁移到更深的 9B 模型。

---

## 3D 重建（NeRF / 3DGS / 深度 / 占据） · `recon_3d` (9 papers)

9 篇全是 rel≥9，主线是「重建要从单帧走向持续、可遮挡、可度量的 4D」。在线与遮挡：SAM 3D-Video 零微调做时序一致在线重建，AGT 从被遮挡的行车视频前馈重建 4D 高斯、PSNR 比既有方法高 3 dB。度量：MAGE 从 230 万视频片段里整理 10 万帧度量深度，绝对相对误差降低 24.2%；GHOST 不用硬件同步就把时间偏移恢复到小于一帧，PA-MPJPE 从 35.0 降到 25.4 毫米。免监督位姿：只用图像边缘优化就把 VGGT-Ω 在 ETH3D 的 AUC@1 从 23.1 提到 86.4。接触与世界：Aion 超帧外推 3D 轨迹比最强基线好约 30%，Dwell3R 的接触 F1 是最强视频基线的 1.8 与 1.9 倍。

### 24. SAM 3D-Video: Temporally Coherent Online Object Reconstruction

**arXiv**: [2612.12129](https://arxiv.org/abs/2612.12129) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, online-reconstruction, temporal-consistency, visibility-forcing, warm-start, zero-shot, University of Freiburg | **Categories**: cs.CV | **Pages**: 28

**Authors**: Artur Jesslen; Berke Ceylan; León Begiristain; Adam Kortylewski

**Affiliation**: University of Freiburg

**Abstract**

> Run frame by frame on a video, a single-image 3D generator such as SAM3D returns a complete object, with shape, texture and pose, in every frame, but nothing ties these objects together over time. To restore consistency, prior works add external estimators, such as monocular depth or feed-forward multi-view reconstruction models (e.g. VGGT). We hypothesize that this machinery re-estimates externally what the generator already represents internally, since completing an object from a single view plausibly requires telling apart the surfaces it observed from those it has to generate. We confirm this by showing that this knowledge is linearly decodable from SAM3D's internal representation with no extra pose input, test-time fitting or forward pass, and that it predicts visibility better than the geometric pipeline that supervised it. The architecture tells us what to make consistent: because pose tokens attend to shape tokens but not the reverse, stabilizing the shape is what stabilizes the pose. Building on both observations, we introduce SAM3D-V, which turns SAM3D into an online video model, reconstructing each frame from past frames only, following a simple principle: what the video has seen should be preserved, and only what remains unseen should be freely generated. SAM3D-V starts each frame from the previous frame's latent (warm start) and accumulates decoded visibility over time; through partial forcing, it holds the shape tokens this evidence marks as observed and lets all others be generated freely. SAM3D-V requires no fine-tuning and no inputs beyond those of SAM3D. On objects with ground-truth geometry and on in-the-wild videos spanning fifty categories, it returns objects with shape and texture consistent across frames and a stable canonical orientation, improving accuracy over existing approaches while providing an explicit per-voxel record of what the video has observed.

**Key findings**

- **Finding**: 论文证明可见性可从 SAM 3D 的内部表示线性解码，无需额外位姿输入、测试时拟合或额外前向，且比监督它的几何流水线预测可见性更准。
- **Inference**: 由于姿态 token 会注意形状 token 而反向不会，稳定形状即可稳定姿态，因此部分强制只需锁住被判为已观测的形状 token。
- **Recommendation**: 需要零微调的时序一致 3D 视频重建时，可优先复用生成器自带的可见性解码，而不是外接深度或多视角模型。

**Key figures**

*Framework - The camera goes around a teddy bear that hides a red gift box behind its back. Below each input frame, the object each method reconstructs, seen from behind. SAM 3D reconstructs the box only*

![SAM 3D-Video: Temporally Coherent Online Object Reconstruction - framework](res/2612.12129_framework.png)

*Result - SAM 3D-V pipeline, shown on a subset of frames (k1 < ki < kj < kN) for illustration. (A) At each frame the frozen SAM 3D reconstructs the object from its image, mask and pointmap. Partial fo*

![SAM 3D-Video: Temporally Coherent Online Object Reconstruction - result](res/2612.12129_result.png)

**Why this ranks #24**: 把单图 3D 生成器 SAM 3D 改造成只依赖历史帧的在线视频模型，无需微调也无需额外输入；可见性可从其内部表示线性解码且比当初监督它的几何流水线预测得更准，并在覆盖 50 个类别的野外视频上稳定形状与朝向。

---

### 25. AGT: Amodal 4D Reconstruction from Obstructed Driving Videos

**arXiv**: [2612.12136](https://arxiv.org/abs/2612.12136) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, amodal-reconstruction, 4d-gaussian, driving-scene, feed-forward, generative-completion, University of Michigan | **Categories**: cs.CV | **Pages**: 26

**Authors**: Bodong Bi; Nuo Chen; Hongyu Xu; Xiaoqiang Kong; Baoru Huang; Anh Nguyen; Yang Zhou; Zhiwen Fan

**Affiliation**: University of Michigan, Ann Arbor; Texas A&M University; General Motors; University of Liverpool

**Abstract**

> With the recent advancement of 4D Gaussian Splatting (4DGS) reconstruction, autonomous driving policies are increasingly trained and evaluated in reconstructed simulation worlds. However, these reconstructions rely on clean, curated data from dedicated autonomous driving datasets, which limits their scale. In-the-wild driving videos are abundant on the web, but they carry no annotations and are obstructed by occluders, reflections and watermarks. To bridge this gap, we present Amodal Gaussian Transformer (AGT), a feed-forward model for amodal 4D reconstruction. It reconstructs the full 4D scene from obstructed driving videos, including the parts that camera-attached occluders hide. As the camera moves, other frames observe part of each occluded region, and no input frame observes the rest. AGT therefore reconstructs the observed part from the input frames in a single forward pass and fills only the unobserved part with generative completion. To train and evaluate the model, we build AmodalDrive, a dataset synthesized from dashcam videos and curated driving datasets. Trained only on the Waymo part of AmodalDrive, AGT outperforms prior feed-forward and per-scene optimization methods by 3 dB in PSNR on its test split. It also transfers to other datasets without fine-tuning and to real in-the-wild driving videos. In closed-loop simulation, scenes reconstructed by AGT are more consistent with a clean reference world than those of the baseline method.

**Key findings**

- **Finding**: 只在 AmodalDrive 的 Waymo 部分训练，AGT 在其测试划分上的 PSNR 仍比既有前馈方法与逐场景优化方法高 3 dB。
- **Inference**: 相机移动时其他帧会看到部分被遮挡区域，因此只要把已观测部分由输入帧一次前向重建、剩余部分交给生成式补全，就能产出可用于闭环仿真的完整 4D 场景。
- **Recommendation**: 需要从网络行车视频得到仿真可用 4D 场景时，可采用「一次前向重建加生成式补全」的分工，并做跨数据集免微调验证。

**Key figures**

*Framework - AGT turns in-the-wild driving videos, which are obstructed by occluders, reflections and watermarks, into complete 4D Gaussian scenes, together with camera poses, depth, dynamic maps and moti*

![AGT: Amodal 4D Reconstruction from Obstructed Driving Videos - framework](res/2612.12136_framework.png)

*Result - AmodalDrive curation pipeline. We collect a large number of dashcam videos from the internet, separate their occluder layers, refine the layer opacity, and composite them onto clean driving v*

![AGT: Amodal 4D Reconstruction from Obstructed Driving Videos - result](res/2612.12136_result.png)

**Why this ranks #25**: 前馈式遮挡感知的 4D 高斯重建模型，从被遮挡的行车视频里一次前向重建已观测部分、仅对未观测部分做生成式补全；只在 AmodalDrive 的 Waymo 部分训练，测试集 PSNR 仍比既有前馈与逐场景优化方法高 3 dB。

---

### 26. SimNet++: From Real Captures to Physically Interactive Worlds

**arXiv**: [2612.13621](https://arxiv.org/abs/2612.13621) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, physical-reconstruction, scene-program, part-based, articulation, llm-agent, Technical University of Munich | **Categories**: cs.CV, cs.GR, cs.LG, cs.RO | **Pages**: 19

**Authors**: Quan Meng; Snehal Jauhri; Angela Dai

**Affiliation**: Technical University of Munich

**Abstract**

> Real scenes capture how people use space through small objects, movable parts, and cluttered arrangements shaped by their interactions. Reconstructing these scenes requires recovering the detailed geometry as well as physical structure reflecting these complex arrangements in these real observations. We introduce SimNet++, a dataset reconstructed from all 1006 ScanNet++ scenes as physically interactive twins, with instance, part, articulation, material, and physical property annotations. From a multi-view image capture of a scene, we reconstruct it as an editable, part-based scene program. The scene programs are constructed by multimodal LLM agents orchestrated to create reusable part-based object programs specifying objects, parts, joints, and physical properties. To achieve accurate alignment to the real observations, we introduce a part-aware geometric alignment to fit rigid alignment, joint states, and local nonrigid corrections. To produce physically interactive reconstructions, we use observation-grounded physical refinement, combining visual, geometric, and physical checks to guide reconstruction at both object and scene levels, addressing penetration, instability, and articulation motion.

**Key findings**

- **Finding**: 数据集覆盖 ScanNet++ 全部 1006 个场景，每个场景带实例、部件、关节、材质与密度、摩擦、抓手等物理属性标注。
- **Inference**: 只重建几何不足以支撑物理仿真，必须把可动部件与关节状态写成可编辑的场景程序，再由观察引导的物理精修消除穿透与失稳。
- **Recommendation**: 需要物理可交互场景时可复用其「部件级物体程序加观察引导物理精修」的两段式管线。

**Key figures**

*Framework - SimNet++: physically interactive reconstructions of all 1006 ScanNet++ [45] scenes. We construct part-based scene programs reflecting real scene captures’ object arrangements, articulation s*

![SimNet++: From Real Captures to Physically Interactive Worlds - framework](res/2612.13621_framework.png)

**Why this ranks #26**: 把全部 1006 个 ScanNet++ 场景重建为物理可交互的孪生场景，标注实例、部件、关节、材质以及密度、摩擦、抓手等物理属性，并用多模态 LLM 智能体编排可复用的部件级物体程序。

---

### 27. Aion: Unified 4D Reconstruction, Tracking, and Forecasting in Continuous Time

**arXiv**: [2612.15409](https://arxiv.org/abs/2612.15409) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, continuous-time, 4d-representation, tracking, forecasting, geometry-foundation-model, Wayve | **Categories**: cs.CV | **Pages**: 19

**Authors**: Samuel Li; Jiezhi Yang; Pujith Kachana; Zhengqing Wang; Saurabh Nair; Prajwal Chidananda; Yasutaka Furukawa; Matthew Brown

**Affiliation**: Wayve; Simon Fraser University

**Abstract**

> The world evolves continuously, yet geometry foundation models reconstruct it only at the instants their input frames were captured, leaving the motion between and beyond them unmodeled. We present Aion, which encodes timestamped RGB frames into a global, continuous-time 4D scene representation. Queried at, between, or beyond the input frames, it locates any observed point at any time by modeling camera and object motion. Trained only on public data, it achieves state-of-the-art 3D tracking, video depth, and camera pose at the input frames, up to scale and in meters. Queried between frames, it learns directly from asynchronous sensor measurements such as LiDAR, and tracks sparsely encoded videos of thousands of frames more accurately and faster than dedicated long-video trackers. Queried beyond the last frame, it forecasts metric 3D tracks, outperforming the strongest baselines by about 30%.

**Key findings**

- **Finding**: 在最后一帧之后查询时，Aion 外推度量级 3D 轨迹比最强基线高约 30%，并且仅用公开数据训练。
- **Inference**: 把时间当作连续变量建模，模型就能在帧间直接吸收异步传感器（如 LiDAR）监督，并把长视频跟踪交给同一个表示。
- **Recommendation**: 需要跨帧与超帧的 4D 几何时，优先采用连续时间场景表示，而不是逐帧重建加后处理跟踪。

**Key figures**

*Framework - Aion reconstructs, tracks, and forecasts a dynamic scene in continuous time. Encoded from a timestamped video, one global 4D representation is queried at the input frames, between them, and*

![Aion: Unified 4D Reconstruction, Tracking, and Forecasting in Continuous Time - framework](res/2612.15409_framework.png)

*Result - 3D tracking and forecasting in the wild. Aion tracks points up to the last observed frame (blue) and forecasts them (orange), shown on a future frame withheld from the model; the 3D column s*

![Aion: Unified 4D Reconstruction, Tracking, and Forecasting in Continuous Time - result](res/2612.15409_result.png)

**Why this ranks #27**: 把带时间戳的 RGB 帧编码成全局的连续时间 4D 场景表示，可在输入帧之间与之后任意时刻查询；在最后一帧之后外推度量级 3D 轨迹时比最强基线好约 30%，且只用公开数据训练。

---

### 28. Dwell3R: Streaming 4D Human-Scene Reconstruction with Persistent Spatiotemporal Memory

**arXiv**: [2612.17158](https://arxiv.org/abs/2612.17158) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, streaming-reconstruction, human-scene-interaction, contact-estimation, spatiotemporal-memory, monocular-video, University of Tübingen | **Categories**: cs.CV | **Pages**: 20

**Authors**: Pradyumna YM; Yuxuan Xue; Xianghui Xie; István Sárándi; Gerard Pons-Moll

**Affiliation**: University of Tübingen; Tübingen AI Center; Max Planck Institute for Informatics, Saarland Informatics Campus; Impossible Inc.

**Abstract**

> Humans constantly interact with the scene, and their bodies occlude the surfaces they touch. Reconstructing human-scene interaction from monocular video therefore requires scene geometry that is often invisible in the current frame, such as the chair under a seated human. Current video methods carry temporal context in latent states but do not reason explicitly about the geometry between body and scene, so their bodies float above or penetrate the surfaces. Frame-based methods resolve each body against explicit scene geometry, but ignore what earlier frames have shown about both the scene and the human, so they must guess occluded surfaces and produce temporally inconsistent motion. We present Dwell3R, a streaming method that reconstructs humans, scene, camera and contact from a monocular RGB stream with two complementary memories. A scene memory accumulates scene observations over the stream and returns, for any 3D query, the closest scene surface point and its normal, including on surfaces the human currently occludes. A human memory for each tracked human carries pose and contact evidence across frames. At every frame, Dwell3R queries the scene memory at body points to extract exactly what matters for interaction, namely contact and distance to the surface, and combines this with the human memory to correct the pose. We also introduce HSI-Hard, a benchmark of videos with exact geometry and contact annotations, controlled occlusion, truncation, and camera motion. Dwell3R achieves contact F1 scores of 0.417 on HSI-Hard and 0.605 on RICH, 1.8x and 1.9x those of the strongest video baseline, respectively, with better pose and smoother motion. A single RGB stream through Dwell3R gives better pseudo-labels for the EmbodMocap videos than the dataset's own two-camera RGB-D optimisation.

**Key findings**

- **Finding**: Dwell3R 在 HSI-Hard 与 RICH 上的接触 F1 分别为 0.417 与 0.605，是最强视频基线的 1.8 倍与 1.9 倍，且姿态更准、动作更平滑。
- **Inference**: 人体遮挡了它接触的表面，因此交互重建需要同时记住场景与人两侧的证据，帧级方法必然要靠猜被遮挡表面。
- **Recommendation**: 做接触感知的人景重建时可按「场景记忆加人体记忆」两套记忆组织，并在每帧只查询身体点处的接触与距离。

**Key figures**

*Framework - Given video streams from (a) video generation, or (b) in-the-wild video, Dwell3R reconstructs the humans, the scene with all observed geometry, and their interactions. Numbers link input fra*

![Dwell3R: Streaming 4D Human-Scene Reconstruction with Persistent Spatiotemporal Memory - framework](res/2612.17158_framework.png)

*Result - Overview of Dwell3R. Left: frozen foundation models initialise the body and the current frame’s points; the seat under the human is not visible in this frame. Middle: NSPNet, the scene memor*

![Dwell3R: Streaming 4D Human-Scene Reconstruction with Persistent Spatiotemporal Memory - result](res/2612.17158_result.png)

**Why this ranks #28**: 用场景记忆与人体记忆两套持久记忆从单目 RGB 流同时重建人、场景、相机与接触，在 HSI-Hard 上接触 F1 为 0.417、RICH 上为 0.605，分别是最强视频基线的 1.8 倍与 1.9 倍。

---

### 29. MAGE: Metric Agentic Geometry Estimation using Accidental Rulers

**arXiv**: [2612.17342](https://arxiv.org/abs/2612.17342) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, metric-depth, agentic-pipeline, in-the-wild-data, scale-recovery, internet-scale-reference, Google DeepMind | **Categories**: cs.CV | **Pages**: 29

**Authors**: Guangzhao He; Linyi Jin; Pratul P. Srinivasan; Hadar Averbuch-Elor; Wei-Chiu Ma; George Kopanas; Noah Snavely; Aleksander Holynski; Jonathan T. Barron; Philipp Henzler; Dor Verbin

**Affiliation**: Google DeepMind; Cornell University

**Abstract**

> Modern geometry estimation models can reliably recover relative scene geometry from an image or video, but often struggle to accurately estimate its metric scale. Learning to estimate scale accurately requires large amounts of real-world data, which are difficult to collect outside of controlled indoor environments or driving vehicles. As a result, current metric depth estimators rely heavily on synthetic datasets or narrow sensor domains, causing severe generalization errors when applied to arbitrary and unconstrained real-world inputs. In this work, we unlock vast quantities of in-the-wild supervision by leveraging accidental rulers - objects present in images and videos, whose physical dimensions are known or can be found on the Internet. To utilize these cues, we introduce an agentic pipeline that automatically identifies these rulers, retrieves their physical size distributions, and uses them as scale references to convert relative geometry into accurate metric depth. Using this pipeline, we curate a diverse metric depth dataset of 100K frames derived from 2.3 million video clips, and use it to train a monocular metric depth model. Our model outperforms existing state-of-the-art baselines, reducing average absolute relative error by 24.2% on standard metric depth benchmarks across a varied collection of indoor and outdoor datasets, demonstrating that our agentic data curation pipeline offers a highly effective approach to obtaining scalable 3D vision training data grounded in real-world metric scale.

**Key findings**

- **Finding**: 该流水线从 230 万个视频片段中整理出 10 万帧度量深度数据，训练出的单目模型在标准度量深度基准上把平均绝对相对误差降低 24.2%。
- **Inference**: 真实世界视频里充满尺寸标准化或可查证的物体，它们天然提供了度量尺度，从而绕开室内与车载等狭窄传感器域的局限。
- **Recommendation**: 需要大尺度真实度量深度数据时可尝试用自动识别已知尺寸物体的方式获取尺度参考，而不必依赖合成数据。

**Key figures**

*Framework - Accidental rulers. Real-world captured images often contain objects whose size follows a specific distribution which can be retrieved from the Internet. We use such objects and their distrib*

![MAGE: Metric Agentic Geometry Estimation using Accidental Rulers - framework](res/2612.17342_framework.png)

*Result - Overview of the agentic metric scale estimation pipeline. Given an input image or video, we first estimate relative depth and camera intrinsics. A VLM agent then identifies candidate acciden*

![MAGE: Metric Agentic Geometry Estimation using Accidental Rulers - result](res/2612.17342_result.png)

**Why this ranks #29**: 用「偶然的尺子」——画面里尺寸已知或可从网上查到的物体——把相对几何转成度量深度，自动流水线从 230 万个视频片段里整理出 10 万帧度量深度数据训练单目模型，标准度量深度基准上的平均绝对相对误差降低 24.2%。

---

### 30. GHOST: Geometric Human Out-of-sync Spatio-Temporal Reconstruction

**arXiv**: [2612.17681](https://arxiv.org/abs/2612.17681) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, unsynchronized-video, human-reconstruction, geodesic-distance, metric-world, training-free, ETH Zurich | **Categories**: cs.CV | **Pages**: 18

**Authors**: Tommaso Nanni; Sunghwan Hong; Marc Pollefeys

**Affiliation**: ETH Zurich

**Abstract**

> Virtually every multi-view human reconstruction method assumes its input videos are already synchronized --- true in a genlocked studio, but not in the casual multi-view setting. We introduce GHOST, a method for multi-view human reconstruction from unsynchronized videos. GHOST estimates every body independently per view, so the input frames need not correspond to the same instant, and the temporal offsets can be recovered afterwards from the estimated poses themselves, through a geodesic distance between per-person body poses across views, with a mean error below one frame and without any hardware assumption. Only then does fusion happen, through a geodesic median, with scene geometry estimated separately and used to place the result in a shared, metric world. Every component is either a frozen off-the-shelf model or a deterministic geometric step, so GHOST generalizes across datasets without task-specific training or per-scene optimization of cameras and bodies. Aggregating in this way across views matches or exceeds heavier alternatives, including optimization-based methods, reducing PA-MPJPE on RICH from 35.0 to 25.4 mm compared to DuoMo and outperforming CHROMM on RICH world placement metrics. On Ego-Exo4D and EgoHumans, GHOST exceeds HSfM's fully optimized output on every metric and improves over CHROMM on pose accuracy, at closely comparable single-frame world placement.

**Key findings**

- **Finding**: 跨视角人体位姿的测地距离估计出的时间偏移平均误差小于一帧，且无需任何硬件同步假设；RICH 上 PA-MPJPE 从 DuoMo 的 35.0 毫米降到 25.4 毫米。
- **Inference**: 各视角独立估计人体后再从姿态本身反推时间偏移，可以在完全不依赖硬件同步的前提下恢复时序对应。
- **Recommendation**: 采集到的多视角视频若未同步，可先独立估计各视角人体并用测地距离对齐，再做融合与度量世界放置。

**Key figures**

*Framework - GHOST. Given a set of multi-view, unsynchronized, uncalibrated videos, GHOST synchronizes them and reconstructs the scene and the humans. We visually compare GHOST’s reconstruction with and*

![GHOST: Geometric Human Out-of-sync Spatio-Temporal Reconstruction - framework](res/2612.17681_framework.png)

*Result - Overview of GHOST. Per-view body parameters are extracted by frozen off-the-shelf models and feed the temporal synchro- nization stage and the aggregation step, while camera pose and metric*

![GHOST: Geometric Human Out-of-sync Spatio-Temporal Reconstruction - result](res/2612.17681_result.png)

**Why this ranks #30**: 面向未同步多视角视频的人体重建方法，靠跨视角人体位姿的测地距离把时间偏移恢复到平均误差小于一帧，再用测地中位数融合；RICH 上 PA-MPJPE 从 DuoMo 的 35.0 毫米降到 25.4 毫米。

---

### 31. Edge-based Pose Optimization for 3D Foundation Models Revisited

**arXiv**: [2612.18375](https://arxiv.org/abs/2612.18375) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, pose-optimization, edge-alignment, 3d-foundation-model, sub-pixel-residual, visual-relocalization, Graz University of Technology | **Categories**: cs.CV | **Pages**: 24

**Authors**: Mattia D'Urso; Leonardo Monchieri; Francesco Di Sario; Linfei Pan; Daniel Barath; Marc Pollefeys; Friedrich Fraundorfer

**Affiliation**: Graz University of Technology; ETH Zürich; University of Turin; Microsoft

**Abstract**

> Multi-view 3D foundation models (3DFMs) reconstruct scenes in seconds, but their camera poses are less accurate than those of classical Structure-from-Motion (SfM), which relies on feature matching and bundle adjustment. We show that edge alignment, with no keypoint matching or tracks, closes the gap once its ambiguity, discretization, and conditioning are addressed. Our method jointly optimizes the cameras and depth of a frozen 3DFM by aligning image edges with sub-pixel residuals on a coarse-to-fine schedule. It serves offline and online reconstruction and visual relocalization. On ETH3D, it lifts the AUC@1 of VGGT-$Ω$ from 23.1 to 86.4 (87.4 with the featuremetric stage) and matches or exceeds COLMAP+LoMa on every offline pose benchmark at up to 16$\times$ lower runtime. Applied unchanged to six 3DFMs, it brings all of them above 80 AUC@1 averaged over ETH3D and DTU. Online, it has the lowest trajectory error on six of eight datasets, and in relocalization it matches or exceeds the state of the art. Code is available at https://github.com/mattiadurso/EPO.

**Key findings**

- **Finding**: 在 ETH3D 上该方法把 VGGT-Ω 的 AUC@1 从 23.1 提升到 86.4，加特征度量阶段为 87.4，并把六个 3D 基础模型在 ETH3D 与 DTU 上的平均 AUC@1 全部抬到 80 以上。
- **Inference**: 边缘对齐的三个主要障碍——歧义、离散化与条件数——被逐一处理后，无需关键点匹配与轨迹也能达到 SfM 级的位姿精度。
- **Recommendation**: 需要快速改善前馈 3D 重建的相机精度时可先试边缘对齐的粗到细优化，而不必立刻引入特征匹配与 bundle adjustment。

**Key figures**

*Framework - One back-end for three tasks. Our method refines the cameras and depth predicted by a 3DFM by aligning edge maps. The same solver serves three settings, shown here on one scene from TerraSky*

![Edge-based Pose Optimization for 3D Foundation Models Revisited - framework](res/2612.18375_framework.png)

*Result - Qualitative example on ETH3D. Left, two images of the same scene. Middle, the edge map of each image reprojected onto the other (A→B and B→A), with the initial VGGT-Ωposes (top) and after ou*

![Edge-based Pose Optimization for 3D Foundation Models Revisited - result](res/2612.18375_result.png)

**Why this ranks #31**: 只用图像边缘（无关键点匹配、无轨迹）联合优化冻结 3D 基础模型的相机与深度，把 VGGT-Ω 在 ETH3D 上的 AUC@1 从 23.1 提到 86.4（加特征度量阶段为 87.4），并以最高 16 倍更低的运行时间追平或超过 COLMAP+LoMa。

---

### 32. MirR3R: Enabling Mirror Reflection Understanding in Feed-Forward 3D Reconstruction

**arXiv**: [2612.16139](https://arxiv.org/abs/2612.16139) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, mirror-reflection, plug-and-play-finetuning, two-pass-inference, depth-ambiguity, synthetic-benchmark, Stony Brook University | **Categories**: cs.CV | **Pages**: 24

**Authors**: Sk. Sabit Bin Mosaddek; Jai Nilesh Vasi; Akshat Dave

**Affiliation**: Stony Brook University

**Abstract**

> A pixel on a mirror is not one 3D point but three: the mirror surface, the virtual object behind it, and the real object it reflects. Yet feed-forward 3D models output only one point per pixel, so they read the mirror as a portal or as a poster. We introduce MirR3R, a plug-and-play method that makes any feed-forward 3D model mirror-aware through fine-tuning with two-pass inference. The first pass reads the mirror as a portal and predicts the transmitted points behind it. With the mirror masked, the second pass reads it as a poster and predicts the mirror points. Reflecting the transmitted points across the mirror plane gives the reflected points. We build MirRooms-Syn, which procedurally places mirrors in indoor scenes for training, and MirRooms-Real, which scans each real room twice, with the mirror exposed and covered, for evaluation. Across single-view, pair-view, and multi-view models, MirR3R reduces the combined relative depth error by 60-92% on synthetic and real data, while mostly preserving performance on scenes without mirrors. Project page: https://sa011.github.io/MirR3R/

**Key findings**

- **Finding**: MirR3R 在单视图、成对视图与多视图模型上把合成与真实数据的相对深度误差降低 60%–92%，同时基本保持无镜场景的原有性能。
- **Inference**: 镜面像素对应镜面、镜后虚像与被反射实体三个 3D 点，而前馈模型每像素只输出一个点，因此必须用两遍不同读法把三者解耦。
- **Recommendation**: 遇到室内镜面场景的前馈 3D 重建失效时，可先做「门洞加海报」两遍推理的微调方案，再考虑更换模型。

**Key figures**

*Framework - Mirror-aware feed-forward 3D. (a) Existing feed-forward 3D models are ambiguous when the multi-view input contains a mirror: they treat it either as a portal (MASt3R [33]), placing reflected*

![MirR3R: Enabling Mirror Reflection Understanding in Feed-Forward 3D Reconstruction - framework](res/2612.16139_framework.png)

*Result - Mapping each image to three possible pointmaps and relation between them. (a) An image with a mirror that shows the reflection of a chair. (b) Each non-mirror pixel maps only to a real point*

![MirR3R: Enabling Mirror Reflection Understanding in Feed-Forward 3D Reconstruction - result](res/2612.16139_result.png)

**Why this ranks #32**: 通过两遍推理让任意前馈 3D 模型读懂镜子：第一遍把镜子当门洞预测透射点，第二遍遮住镜子把它当海报预测镜面点，再沿镜面对称得到反射点，在合成与真实数据上把相对深度误差降低 60%–92%。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- aigc_3d axis final count: 32
- Wild-cards in this axis: 0
- Figure assets: 2026-12-14/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-14_aigc_3d_entry.md`.
