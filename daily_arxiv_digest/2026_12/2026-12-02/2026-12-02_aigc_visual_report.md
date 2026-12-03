# Mine Arxiv Daily Digest - 2026-12-02 (AIGC 视觉生成与编辑 Axis, 20 papers)

**Generated**: 2026-12-03 10:30 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-11-28,2026-11-29,2026-11-30,2026-12-01 (announced 2026-12-02 01:00 UTC)

**Batch window**: 2026-11-27T19:00:00Z .. 2026-12-01T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: aigc_visual (20 papers, base 15, cap 20)

**Directions**: aigc_generation (13), aigc_editing (4), aigc_rl (3)

**Selection**: 20 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 图像 / 视频 / 3D / 4D 内容的生成与编辑，以及面向视觉生成的 RL / 偏好优化与奖励模型

**Wild-card**: 0 篇 —— aigc_generation 174 篇、aigc_editing 62 篇、aigc_rl 20 篇够格候选都远超本轴 20 个席位，本轴已撞到 axis 上限 20，名额全部由同轴内更靠前的论文占满，没有启用任何补位名额。

本轴 20 篇撞到 axis 上限 20，结构是 aigc_generation 13 篇（基准 8）、aigc_editing 4 篇（基准 4）、aigc_rl 3 篇（基准 3）。此时 dir_over = 9、dir_under = 4、axis_surplus = 5，超基准名额正好落在 max(dir_under, axis_surplus) = 5 的上限之内。本轴主线是「结构写进表示」与「免训练省算力」：GOCS 把峰值显存从 O(|G|M+C) 降到 O(M+C)，NVA 让 8192² 生成快 8.4 倍。

---

## AIGC 生成（图像 / 视频 / 3D / 4D） · `aigc_generation` (13 papers)

13 篇的两条主线是「把结构写进表示」与「免训练地省算力」。Scribe3D 把 VR 草图的 3D 笔画坐标写成文本交给 LLM 产 Blender 程序，400 张手绘草图 F-score 71.3 超过训练版 SOTA 的 69.8；RealMobility 用视频生成器演示部件运动、3D 生成器补几何纹理，免训练造出 11.7 万个铰接资产。省算力：GOCS 证明顺序逐块回传与全窗口同时回传的生成器梯度完全相同，峰值显存从 O(|G|M+C) 降到 O(M+C)，Wan2.1-T2V-14B 单卡不到 60GB 就能做 480p 在策略训练；NVA 在 8192² 下比稠密注意力快最多 8.4 倍；StairDrop 用 64.9 TFLOPs 训练算力拿到 FID 1.47，比 DiT 的 427.7 少 84.8%。另外 RAD 把对齐表征回灌去噪器，100K 步即追平 SiT 7M 步的 FID；RSD 用检索到的语义潜变量锚定初始种子，九种设置里八种 FID 最多降 57%。

### 1. Scribe3D: Turning VR Sketch Coordinates into Registered and Editable 3D Part Programs without Training or 2D Detours

**arXiv**: [2611.39576](https://arxiv.org/abs/2611.39576) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, vr-sketch-to-3d, blender-program, training-free, part-level-editing, North Carolina State University | **Categories**: cs.CV, cs.GR, cs.HC | **Pages**: 37

**Authors**: Yichen Yu; Qiao Jin

**Affiliation**: North Carolina State University

**Abstract**

> A VR sketch is drawn in 3D and placed where its object should be, yet training-free routes from a VR sketch to a 3D model pass through 2D, rendering the sketch to images and lifting the result back, and lose both depth and placement. We show that a minimal representation suffices instead: written down as coordinates in a normalized metric frame, the strokes let a general-purpose large language model (LLM) write a Blender program that builds the object as named parts in that same frame. The result is registered to the sketch, can be checked against it without ground truth, and can be edited one part at a time. On all 400 hand-drawn sketches of the VRSketch2Shape benchmark, our pipeline, Scribe3D, matches the trained state of the art without training (F-score 71.3 vs. 69.8, p = 0.005; no significant difference in the official Chamfer distance or in aligned F-score; worse in aligned Chamfer distance and normal consistency), and asking the LLM to follow the strokes strictly, a variant we tested after the fact, gives 74.1 vs. 69.5 on the 320 sketches not used to develop it. The representation, more than our prompt or pipeline, carries this: an LL3M-style multi-agent pipeline given the same coordinates reaches a comparable level and two other frontier LLMs reach the trained model's level, whereas line drawings of the strokes instead of the coordinates cost 7.8 points and a 2D detour through an image generator and an image-to-3D model reaches only 43.3. Because output and sketch share a frame, the strokes lie a median 0.54% of the sketch size from the surface without registration, and a 45-degree rotation costs 4.9 points against 25.2 for the trained model. Because the program has named parts, all 499 untouched parts were rebuilt bit-identically across 59 single-part text edits, whereas re-sketching with the trained model ignores the edit or moves the rest of the shape.

**Key findings**

- **Finding**: 在 400 张手绘 VR 草图上 F-score 71.3，训练版 SOTA VRSketch2Shape 为 69.8（p = 0.005）。
- **Inference**: 起决定作用的是表示形式而非提示词与管线——同样的坐标交给多智能体管线或另两家前沿 LLM 都能达到同级，但换成线稿图像要损失 7.8 分，走 2D 图像生成再抬升只能拿到 43.3。
- **Recommendation**: 想做 3D 草图驱动，先把笔画写成归一化米制坐标再喂给模型，不要渲染成图再抬升。

**Key figures**

*Framework - Scribe3D. A hand-drawn VR sketch (left) is written down as text: its 3D stroke coordinates in a canonical frame. A general- purpose LLM writes a Blender program that builds the object from n*

![Scribe3D: Turning VR Sketch Coordinates into Registered and Editable 3D Part Programs without Training or 2D Detours - framework](res/2611.39576_framework.png)

*Result - Typical results. For each category, the sketch at the median F-score difference between Scribe3D and the trained model (∆F, left), so the examples are not selected for appearance. Our progra*

![Scribe3D: Turning VR Sketch Coordinates into Registered and Editable 3D Part Programs without Training or 2D Detours - result](res/2611.39576_result.png)

**Why this ranks #1**: 把 VR 草图的 3D 笔画坐标直接写成文本交给通用 LLM 产出 Blender 程序，全程不训练；在 VRSketch2Shape 的 400 张手绘草图上 F-score 71.3，反超训练版 SOTA 的 69.8（p=0.005），改用线稿图像则掉 7.8 分。

---

### 2. RealMobility-117K: A Realistic Articulated Object Dataset via Aligning Video Motion with 3D Generation

**arXiv**: [2611.41540](https://arxiv.org/abs/2611.41540) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, articulated-object, video-to-3d, training-free, dataset-scale, Shenzhen Loop Area Institute | **Categories**: cs.CV | **Pages**: 28

**Authors**: Puxin Yan; Hui-Ze Tan; Yuanzheng Zhao; Liu Liu; Hongyi Chen; Badi Li; Ruicheng Zhang; Sicheng Yu; Zhizhong Su; Wei Sui; Yi Ma; Yuan Liu

**Affiliation**: Shenzhen Loop Area Institute; The University of Hong Kong; D-Robotics; Horizon Robotics; TranscEngram

**Abstract**

> Articulated objects are important for games, virtual reality, and robotic interaction, which require assets with both correct motion structures and realistic appearance. Existing methods struggle to achieve both at scale: manual modeling is costly, learning-based generation is limited by scarce training data, and agent-based procedural modeling lacks realistic textures and details. Our key insight is that video generators can show how parts move, while 3D generators can produce detailed geometry and textures. We thus propose RealMobility, a training-free framework that aligns video motion with 3D generation: a pixel-aligned 3D generator reconstructs keyframes of a generated motion video as sparse voxels, where changes across states reveal movable parts and joints, and then decodes detailed textured meshes. With RealMobility, we build RealMobility-117K, 117,130 articulated assets from 89 everyday categories, the largest human-verified articulated object dataset to date, with structural, semantic, and physical property annotations. Experiments show that RealMobility outperforms single-image articulated generation methods on ACD-135 across all metrics and receives 76.9% and 79.7% of the votes for input fidelity and texture quality in a user study. Particulate trained on about 10K of our assets reaches a rest-state gIoU of 0.452 on ACD-135, higher than 0.295 and 0.171 when trained on PartNet-Mobility and Articraft-10K.

**Key findings**

- **Finding**: 数据集含 117,130 个铰接资产、89 个日常类别与 216,508 个关节（125,007 个移动副占 57.7%，72,290 个转动副占 33.4%）。
- **Inference**: 视频生成器天然包含部件如何运动的物理常识，而 3D 生成器能给出细致几何与真实纹理，两者互补才能同时拿到可靠关节结构与高保真外观。
- **Recommendation**: 要训带正确运动结构的家具资产，优先用这 117,130 条而不是 PartNet-Mobility 或 Articraft-10K。

**Key figures**

*Framework - RealMobility-117K. Top: articulated assets from RealMobility-117K. Bottom: visual comparison with PartNet-Mobility and Articraft-10K on the same categories.*

![RealMobility-117K: A Realistic Articulated Object Dataset via Aligning Video Motion with 3D Generation - framework](res/2611.41540_framework.png)

*Result - Overview of RealMobility. A VLM recognizes the joints and prompts a video generator. CUPID reconstructs the keyframes as sparse voxels with UV maps, which are (1) aligned via UV maps, (2) se*

![RealMobility-117K: A Realistic Articulated Object Dataset via Aligning Video Motion with 3D Generation - result](res/2611.41540_result.png)

**Why this ranks #2**: 用视频生成器演示部件怎么动、用 3D 生成器补几何与纹理，免训练造出 117,130 个铰接资产；同样约 1 万条训练数据下静置态 gIoU 0.452，是 Articraft-10K 的 0.171 的 2.6 倍、PartNet-Mobility 的 0.295 的 1.5 倍。

---

### 3. GOCS: Gradient Backpropagation of One Chunk is All You Need for Streaming Video Generation

**arXiv**: [2612.01998](https://arxiv.org/abs/2612.01998) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, streaming-video, on-policy-training, memory-efficient, few-step-distillation, Ant Group | **Categories**: cs.CV | **Pages**: 13

**Authors**: Xingyu Zhang; Yingjie Yin; Shihao Wang; Chenguang Ma

**Affiliation**: Ant Group

**Abstract**

> Autoregressive streaming video generation enables low-latency, long-horizon synthesis, but scaling on-policy training to foundation models is constrained by activation memory. Conventional multi-chunk backward retains a separate computation graph for every supervised chunk, so peak memory grows with the rollout length. We introduce GOCS (Gradient backpropagation of One Chunk for Streaming), a memory-efficient framework that separates full-window trajectory construction from gradient computation. GOCS first records a no-grad rollout, constructs a single full-window distribution-matching target, and then replays the trajectory in temporal order while immediately backpropagating each supervised chunk. Under stop-gradient inter-chunk transitions, exact cache replay, and fixed parameters during gradient accumulation, we prove that sequential chunk backward yields the same generator gradient as simultaneous full-window backward. This reduces peak generator memory from O(|G|M+C) to O(M+C) while leaving the training target unchanged. The resulting memory profile enables 480p on-policy training of Wan2.1-T2V-14B with less than 60GB of memory per GPU. To our knowledge, GOCS provides the first demonstration of 480p on-policy streaming refinement for a 14B video foundation model within this memory envelope, turning a previously memory-prohibitive procedure into a practical training recipe without modifying the inference stack. Experiments show that GOCS achieves state-of-the-art streaming performance at both 1.3B and 14B scales under four-step, multi-resolution generation. These results establish that full-window distribution matching does not require simultaneous retention of all supervised-chunk computation graphs.

**Key findings**

- **Finding**: 在停止梯度跨块转移、精确缓存重放与梯度累积期间参数固定三个条件下，顺序逐块反向传播与全窗口同时反向得到的生成器梯度完全相同。
- **Inference**: 显存瓶颈来自每个受监督块各留一份计算图，而不是来自在策略目标本身，因此把轨迹构造与梯度计算解耦即可解掉内存约束。
- **Recommendation**: 要在 14B 视频基座上做流式在策略精修，用 GOCS 的单块回放配方即可，不必改动推理栈。

**Key figures**

*Framework - Overview of GOCS. Phase 1 records a no-grad rollout and the state needed for exact cache reconstruction; Phase 2 constructs one full-window DMD target; and Phase 3 replays the trajectory whi*

![GOCS: Gradient Backpropagation of One Chunk is All You Need for Streaming Video Generation - framework](res/2612.01998_framework.png)

*Result - Qualitative comparisons on a motion-intensive prompt. Each row shows sampled frames from a generated video, comparing Self-Forcing (1.3B), Causal Forcing (1.3B), AnyFlow (14B), and GOCS (14B*

![GOCS: Gradient Backpropagation of One Chunk is All You Need for Streaming Video Generation - result](res/2612.01998_result.png)

**Why this ranks #3**: 把全窗口轨迹构造与梯度计算拆开，逐块回传得到与全窗口同时回传完全相同的生成器梯度；峰值显存由 O(|G|M+C) 降到 O(M+C)，让 Wan2.1-T2V-14B 能在单卡不到 60GB 内做 480p 在策略训练。

---

### 4. Representation-Augmented Diffusions

**arXiv**: [2611.38485](https://arxiv.org/abs/2611.38485) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, representation-alignment, variational-bound, few-step-sampling, image-generation, University of California | **Categories**: cs.AI, cs.CV, cs.LG, stat.ML | **Pages**: 43

**Authors**: Farrin Marouf Sofian; Kushagra Pandey; Stephan Mandt

**Affiliation**: University of California, Irvine

**Abstract**

> Diffusion models achieve state-of-the-art sample quality but lack an inherent mechanism to learn explicit semantic representations of the data. We propose Representation-Augmented Diffusions (RAD), a new class of diffusion models that augments the denoising process with semantic representations as latent variables. We derive a variational lower bound for this model that recovers existing representation alignment methods as special cases and motivates a practical training objective. Our framework reveals a simple design choice that existing representation alignment methods leave unused: feeding the aligned representation back into the denoiser. This idea leads to order-of-magnitude reductions in the training iterations and sampling steps needed to reach a given sample quality, along with improved data efficiency, over standard diffusion. For instance, on class-conditional ImageNet 256x256 without classifier-free guidance, RAD matches the FID of SiT (trained for 7M iterations) with 70x fewer training iterations while preserving discriminative properties, demonstrating that strong representations can be learned without compromising sample quality. Across model scales, RAD outperforms or performs comparably to state-of-the-art representation alignment methods. RAD is also particularly effective with few sampling steps, and transfers to text-conditioned image generation. Overall, RAD is a strong alternative for efficient diffusion model training. Our code and models are available at https://github.com/mandt-lab/RAD

**Key findings**

- **Finding**: RAD-XL/2 训练 100K 步即达到低于 SiT-XL/2 训练 7M 步的 FID，训练迭代少 70 倍；相对训练 4M 步的 REPA-XL/2 少 27 倍。
- **Inference**: 现有表征对齐方法只把对齐后的表征当作额外监督项，回灌去噪器才真正让语义进入生成过程本身，这是收敛加速的来源。
- **Recommendation**: 训练预算受限时，优先试把对齐表征回灌去噪器，而不是继续加大对齐损失的权重。

**Key figures**

*Framework - Representation-Augmented Diffusions (RAD) generate high-quality samples while converging faster during training. (a) ImageNet samples. (b) Training convergence on ImageNet: RAD matches the F*

![Representation-Augmented Diffusions - framework](res/2611.38485_framework.png)

*Result - RAD inserts a latent representation into every denoising step. Graphical models of the generative process of (a) Standard Diffusion and (b) RAD.*

![Representation-Augmented Diffusions - result](res/2611.38485_result.png)

**Why this ranks #4**: 把语义表征当作隐变量塞进去噪过程，并让对齐后的表征回灌去噪器；ImageNet 256×256 无 CFG 下用比 SiT 少 70 倍的训练迭代追平其 FID，采样步数还能再省约 10 倍。

---

### 5. A Test-Time Solver for Uncertainty-Aware 4D Novel View Synthesis

**arXiv**: [2611.39124](https://arxiv.org/abs/2611.39124) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, 4d-novel-view-synthesis, closed-form-solver, uncertainty-map, attention, University of Edinburgh | **Categories**: cs.CV, cs.GR, cs.LG | **Pages**: 25

**Authors**: Miaowei Wang; Zhi Cao; Jingwei Xu; Oisin Mac Aodha; Amir Vaxman

**Affiliation**: University of Edinburgh; Stanford University; NovaCore

**Abstract**

> 4D novel view synthesis (NVS) methods require many input frames to faithfully reconstruct long, complex, and dynamic scenes. However, current Transformer-based methods are bottlenecked by the quadratic scaling of softmax attention. Test-time training (TTT) attempts to address this limitation by compressing tokens into fast weights at linear cost, but introduces a dependency on token order that can affect performance, as well as the need for gradient-based optimization at inference time. We propose a novel Test-time solver (TTS) layer that solves the same fitting via a closed-form expression, resulting in an order-invariant approach that trains nearly $2\times$ faster than comparable TTT models. Our TTS solution also naturally allows us to represent uncertainty in the model's predictions, a desirable capability given that NVS is highly under-constrained as parts of a scene may not be visible in the input images. By combining an epistemic term from our solver's posterior with a learned aleatoric term, we can generate an uncertainty map in a feed-forward manner. Our approach sets a new state of the art on multiple 4D NVS benchmarks across different scene types, image resolutions, and numbers of input views. In addition, our uncertainty maps correlate with parts of the image where the model's predictions are inaccurate, providing an important step toward reliable 4D NVS.

**Key findings**

- **Finding**: 对比表里 TTS+RoPE 的 PSNR 为 24.11/28.39/31.97/34.30 dB、SSIM 0.953、LPIPS 0.027，每步 11.62 秒、49.97 GiB，而 FSM-style 为 22.34 秒与 66.81 GiB。
- **Inference**: 闭式解顺带消除了顺序依赖——依赖块顺序的基线在输入被打乱时会掉 2.7 dB PSNR，而 TTS 不受影响。
- **Recommendation**: 要前馈式 4D 新视角合成又要不确定度图，直接用 TTS 层，不要再做逐场景梯度优化。

**Key figures**

*Framework - Our feed-forward 4D novel view synthesis model, built on our test-time solver layer, renders a dynamic scene from 16 posed input images along a novel space-time camera orbit, at 512 × 512 on*

![A Test-Time Solver for Uncertainty-Aware 4D Novel View Synthesis - framework](res/2611.39124_framework.png)

*Result - Model overview. From posed input images captured at different times, our NVS model renders target views at new camera poses and times, each with an uncertainty map. Views exchange informatio*

![A Test-Time Solver for Uncertainty-Aware 4D Novel View Synthesis - result](res/2611.39124_result.png)

**Why this ranks #5**: 把测试时训练的快权重拟合换成闭式解，得到与 token 顺序无关的替代，训练比同类 TTT 模型快近 2 倍；4D 新视角合成上 PSNR 达 34.30 dB、SSIM 0.953、LPIPS 0.027，单张 H20 上 512×512 渲染跑到 22 FPS。

---

### 6. FastLayered: Training-Free Acceleration for Image-to-Layer Generation via Composite-Guided Velocity Calibration

**arXiv**: [2611.39707](https://arxiv.org/abs/2611.39707) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, training-free-acceleration, image-to-layer, flow-matching, velocity-calibration, Nanjing University of Science and | **Categories**: cs.CV | **Pages**: 10

**Authors**: Changwang Mei; Peisong Wang; Meng Li; Zekun Li; Zehua Wang; Zhihui Wei; Jian Cheng

**Affiliation**: Nanjing University of Science and Technology; C2DL, Institute of Automation, Chinese Academy of Sciences; Beijing Academy of Artificial Intelligence

**Abstract**

> Recent advances in image-to-layer (I2L) generation enable editable image decomposition by jointly denoising multiple RGBA layers. However, the inference cost increases significantly with the number of output layers. Existing training-free velocity forecasting methods use historical velocities to accelerate Flow Matching inference. Surprisingly, when applied directly to I2L, they perform worse than simple velocity reuse. We further find that consecutive velocity increments in I2L are predominantly negatively correlated in direction. This makes velocity prediction difficult when simply extending historical trends. To address this challenge, we propose \textbf{FastLayered}, a training-free acceleration method based on Composite-Guided Velocity Calibration (CGVC). Specifically, we use the input-image latent as an approximate endpoint reference to predict the composite velocity. For each output layer, we combine velocities from the two most recent full model evaluations to predict its velocity direction. We then use the relative magnitude change of the composite velocity to predict its velocity magnitude. Experiments on Crello and Figma show that FastLayered achieves a \textbf{5.44$\times$} inference speedup on Qwen-Image-Layered while maintaining competitive generation quality. Under identical sampling schedules, FastLayered outperforms the compared velocity forecasting methods in both layer decomposition accuracy and global reconstruction fidelity. It reduces LPIPS by \textbf{up to 14.68\%} and improves PSNR by \textbf{up to 1.95 dB}.

**Key findings**

- **Finding**: 在 Crello 与 Figma 上 FastLayered 让 Qwen-Image-Layered 推理加速 5.44 倍，LPIPS 最多降低 14.68%、PSNR 最多提升 1.95 dB，单张 A800 上测得。
- **Inference**: 图像分层里连续的速度增量在方向上以负相关为主，单纯外推历史趋势必然失效，必须引入输入图像潜变量作为复合速度的近似端点参考。
- **Recommendation**: 做多层 RGBA 生成时别直接套用历史速度外推类缓存，改用复合引导的速度标定。

**Key figures**

*Framework - Qualitative comparison between FastLayered and vanilla inference with 50 sampling steps on the Crello and Figma datasets using Qwen-Image-Layered. FastLayered maintains comparable layer deco*

![FastLayered: Training-Free Acceleration for Image-to-Layer Generation via Composite-Guided Velocity Calibration - framework](res/2611.39707_framework.png)

*Result - Inference cost and velocity prediction in multi-layer generation. (a) The inference latency and computational cost of Qwen- Image-Layered increase with the number of output layers. The resul*

![FastLayered: Training-Free Acceleration for Image-to-Layer Generation via Composite-Guided Velocity Calibration - result](res/2611.39707_result.png)

**Why this ranks #6**: 免训练地给图像分层生成加速：靠复合引导的速度标定把 Qwen-Image-Layered 的推理提速 5.44 倍，同时 LPIPS 最多降 14.68%、PSNR 最多升 1.95 dB，分层准确度与全局重建都优于已有速度预测方法。

---

### 7. SCENARIO: Physically Controllable Video Generation with Physical Scene Guidance

**arXiv**: [2611.39719](https://arxiv.org/abs/2611.39719) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, physical-control, video-generation, one-factor-sweep, rigid-body, Institute of Trustworthy Embodied AI | **Categories**: cs.CV | **Pages**: 32

**Authors**: Conghan Yue; Yuanjie Chen; Songlin Fan; Yue Han; WeiYao Zhang; Chenchi Luo; Zhineng Chen

**Affiliation**: Institute of Trustworthy Embodied AI, Fudan University; China Mobile Shanghai ICT Co., Ltd.

**Abstract**

> Physically controllable video generation requires precise control over the motion and physical interactions of objects. Most existing methods are conditioned on motion and geometry and constrain only where objects move. Even though other methods add physical parameters for more precise control, these parameters alone cannot determine the actual interaction, because the interaction also depends on the scene relations between an object and its surroundings. To fill this gap, we propose SCENARIO, a video generation framework guided by structured physical scenes of 3D geometry, physical parameters, and object motion trajectories. Using these trajectories as spatiotemporal anchors, it extracts local scene relations, jointly encodes them with the physical parameters, and injects the features into a pretrained video diffusion backbone. To learn precise physical control, we build a data pipeline that strictly aligns visual assets with collision geometry and renders over 100K videos of rigid-body interactions in one-factor sweeps. To measure this control, we establish SCENARIO-Bench and the One-Factor Physics Sweep protocol, which compare generated and ground-truth responses to one-parameter changes. SCENARIO outperforms prior methods on multiple benchmarks in video quality and object-region fidelity and matches the ground-truth responses most closely, demonstrating the importance of physical scene guidance for physically controllable video generation.

**Key findings**

- **Finding**: 相对每项指标上最强的基线，SCENARIO 把 FVD 压到约四分之一，物体区域 PSNR 提升 3.8 dB；训练集含 101,452 段视频、7,804 个场景组。
- **Inference**: 只给运动或物理参数无法决定真实交互结果，因为交互还取决于物体与周围场景的关系，轨迹必须作为时空锚点被利用起来。
- **Recommendation**: 要生成参数可控的刚体碰撞视频，用单因素扫描数据训练，并按 One-Factor Physics Sweep 协议评估。

**Key figures**

*Framework - Precise physical control with SCENARIO. From a fixed first frame, the generated motion follows every value of restitution, friction, or mass from top to bottom. First frames are real in the l*

![SCENARIO: Physically Controllable Video Generation with Physical Scene Guidance - framework](res/2611.39719_framework.png)

*Result - Overview of SCENARIO. (a) A rigid-body simulator turns scene parameters into 3D surface trajectories and object states. The trajectories anchor local relation attention, which encodes local s*

![SCENARIO: Physically Controllable Video Generation with Physical Scene Guidance - result](res/2611.39719_result.png)

**Why this ranks #7**: 把 3D 几何、物理参数与物体轨迹编成结构化物理场景注入冻结的视频扩散骨干；相对各指标最强基线 FVD 降到约四分之一、物体区域 PSNR 高 3.8 dB，训练数据来自 101,452 段单因素扫描的刚体视频。

---

### 8. Retrieval-Seeded Diffusion for Semantic Flow Models

**arXiv**: [2611.39943](https://arxiv.org/abs/2611.39943) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, retrieval-augmented, semantic-latent, training-free, few-step-sampling, Tel Aviv University | **Categories**: cs.CV | **Pages**: 26

**Authors**: Omer Seri; Shimon Malnick; Shai Avidan

**Affiliation**: Tel Aviv University

**Abstract**

> Diffusion models are trained to map a source distribution (usually, a Gaussian) to a target distribution (say, of natural images). The Gaussian distribution is chosen because it is easy to sample from, and the diffusion process is often guided by a text prompt in order to achieve a specific outcome. A recent line of text-to-image models operates in semantic latent spaces rather than a pixel compression one, so that nearby latents share content rather than appearance, and it is these semantic models that we focus on. Often, the images we want belong to the domain of a specific dataset, such as photographs, anime or paintings, yet sampling still starts from the same Gaussian, which takes neither the prompt nor the dataset into account. We propose a method that generates images more similar to the dataset's domain, in fewer steps, by enhancing the Gaussian using the dataset, and call this approach Retrieval-Seeded Diffusion, or RSD. Specifically, we store a semantic latents dataset of captioned images. Given a new text prompt, we find its nearest neighbours in the text embedding space, use them to retrieve their semantic latent image representation counterparts, and use the mean of the semantic latent image vectors to guide the initial seed for the diffusion model. Relying on a dataset requires no training and a new dataset can always be introduced or updated. Experiments on three frozen semantic backbones, Scale-RAE, SVG-T2I and SeFi-Image, and three retrieved datasets, show that RSD lowers FID to the target dataset in eight of nine settings, by up to 57%, at 6.25x fewer sampling steps, with comparable prompt alignment.

**Key findings**

- **Finding**: 在 Scale-RAE、SVG-T2I、SeFi-Image 三个冻结骨干与三个数据集的九种组合中，八种设置的 FID 被降低，最高降幅 57%，采样步数少 6.25 倍，提示词对齐保持相当。
- **Inference**: 起始噪声既不看提示词也不看目标域，是少步采样质量上不去的根源，把起点换成同域语义锚点就能省掉大半步数。
- **Recommendation**: 面向单一风格域的少步文生图，先检索该域的语义潜变量做种子锚定，再决定要不要加步数。

**Key figures**

*Framework - RSD shifts the seed ϵ toward an anchor. The anchor µ is a weighted mean of the semantic latents of images retrieved for the prompt. RSD moves ϵ a short step t0 towards it and lets the frozen*

![Retrieval-Seeded Diffusion for Semantic Flow Models - framework](res/2611.39943_framework.png)

*Result - A better start beats more steps. FID-5k of Scale-RAE on COCO by number of sampling steps. In a few steps, RSD beats the baseline and RMG [15] at any step count. Above: one WikiArt prompt, fr*

![Retrieval-Seeded Diffusion for Semantic Flow Models - result](res/2611.39943_result.png)

**Why this ranks #8**: 把语义流模型的初始高斯种子换成检索到的同域语义潜变量均值，九种设置里八种把 FID 最多降低 57%，采样步数还少 6.25 倍——8 步的 RSD 往往优于 50 步的高斯采样。

---

### 9. Will It Render? Learned Attention Steering for Object Presence in Text-to-Video

**arXiv**: [2611.40949](https://arxiv.org/abs/2611.40949) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, attention-steering, object-presence, inference-time, text-to-video, Bar-Ilan University | **Categories**: cs.CV, cs.LG | **Pages**: 25

**Authors**: Ben Fishman; Dvir Samuel; Gal Chechik; Idan Schwartz

**Affiliation**: Bar-Ilan University; NVIDIA

**Abstract**

> Text-to-video diffusion models generate increasingly realistic videos, yet often fail to render all objects requested by the prompt, particularly as the number of objects grows. Improving such fine-grained adherence through training requires substantial video supervision, motivating inference-time methods that steer intermediate diffusion latents. Existing approaches typically define hand-crafted objectives over cross-attention maps, relying on indirect attention statistics rather than whether the model ultimately renders a requested object. We propose AttnSteer, a learned attention-steering model that predicts object rendering directly from intermediate cross-attention. AttnSteer is trained entirely on the generator's own trajectories using automatically obtained detector labels and contains only 37k parameters. At inference time, its predictions define differentiable objectives for steering object presence; the same framework also extends to frame-level temporal control. AttnSteer improves all-object accuracy over the strongest baseline from $51.1\%$ to $75.5\%$ on LTX-2, from $40.4\%$ to $59.9\%$ on Wan2.1, and from $56.1\%$ to $65.9\%$ on CogVideoX, and raises temporal specificity from $35.7\%$ to $52.6\%$, at comparable video quality. Project page: https://benf22.github.io/will-it-render/

**Key findings**

- **Finding**: AttnSteer 仅 3.7 万参数，把全物体准确率在 LTX-2 上从 51.1% 提到 75.5%、Wan2.1 从 40.4% 提到 59.9%、CogVideoX 从 56.1% 提到 65.9%，时间特异性从 35.7% 提到 52.6%，视频质量基本不变。
- **Inference**: 手写的交叉注意力统计目标与「物体最终是否真的出现」并不对齐，用检测器标签训练出的预测器才是更对齐的引导信号。
- **Recommendation**: 提示词里对象一多就渲染不全时，优先换学习式注意力引导，而不是去调注意力图的权重。

**Key figures**

*Framework - Steering object presence in text-to-video generation. Mid-clip snapshots from LTX-2 and Wan 2.1 for prompts containing k requested objects; both rows share the prompt and the seed. The un-st*

![Will It Render? Learned Attention Steering for Object Presence in Text-to-Video - framework](res/2611.40949_framework.png)

*Result - Training AttnSteer with self-generated supervision. During sampling, object-specific cross-attention features are ex- tracted from the frozen generator and paired with detector-derived label*

![Will It Render? Learned Attention Steering for Object Presence in Text-to-Video - result](res/2611.40949_result.png)

**Why this ranks #9**: 只用生成器自身轨迹加自动检测器标签训练出 3.7 万参数的小模型，直接从中间交叉注意力预测物体是否真被渲染出来；全物体准确率在 LTX-2 上从 51.1% 提到 75.5%，Wan2.1 从 40.4% 到 59.9%，CogVideoX 从 56.1% 到 65.9%。

---

### 10. Native View Attention: Training-Free Ultra-High-Resolution Image Generation in Linear Time

**arXiv**: [2611.41443](https://arxiv.org/abs/2611.41443) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, training-free, ultra-high-resolution, linear-attention, attention-operator, MoE Key Lab of Artificial Intelligence | **Categories**: cs.CV | **Pages**: 11

**Authors**: Xuanming Shang; Weijia Zhang; Yuehao Liu; Xiangxuan Ren; Chao Ma

**Affiliation**: MoE Key Lab of Artificial Intelligence, Institute of AI, Shanghai Jiao Tong University

**Abstract**

> Diffusion transformers sampled beyond their training resolution lose global structure and produce artifacts, and their attention cost grows quadratically with the number of tokens. We trace both problems to one cause. Attention counts every token once, and in training each token stands for a fixed area of the image. At a higher resolution, the same area is split into many near-identical tokens, so dense attention counts it many times. Comparing attention at both resolutions, we find that the prompt, whose tokens do not multiply, loses most of its attention. Adapting position encodings or sharpening attention does not restore it. Window attention avoids the cost but counts nothing outside its window, so content repeats. We propose Native View Attention (NVA), a training-free attention operator that counts every image area once, as in training. Where detail is not needed, the tokens of an area are pooled into one. Near each token and in the few most relevant distant regions, they are kept and share the count of their area. Pooling also fixes the number of tokens each token attends to, which makes the cost linear. On FLUX.1-dev and Qwen-Image, NVA surpasses prior training-free methods in global fidelity, prompt alignment and human preference, and is the fastest, up to $8.4\times$ faster than dense attention at $8192^2$. Project page: https://nvattention.github.io/.

**Key findings**

- **Finding**: FLUX.1-dev 上图像查询分给文本的注意力份额在原生分辨率约为 16%，换到高分辨率后，除 I-Max 外的稠密注意力算子都会让它掉到 2–4%，NVA 修复了这一衰减。
- **Inference**: 高分辨率下同一块面积被切成大量近似 token，稠密注意力把它重复计数，提示词 token 不增殖于是最吃亏。
- **Recommendation**: 要免训练出 8192² 大图，用原生视图注意力替换窗口或稠密注意力，改位置编码或锐化注意力都救不回来。

**Key figures**

*Framework - What an image query (red star) attends to, and the 40962*

![Native View Attention: Training-Free Ultra-High-Resolution Image Generation in Linear Time - framework](res/2611.41443_framework.png)

*Result - Change of attention of an image query at 40962 on FLUX.1-dev, relative to native 10242 attention (origin), under the attention operator of each compared training-free method. The x- axis giv*

![Native View Attention: Training-Free Ultra-High-Resolution Image Generation in Linear Time - result](res/2611.41443_result.png)

**Why this ranks #10**: 把超分辨率失真与二次方注意力开销归因到同一件事——同一块图像面积被重复计了数：FLUX.1-dev 上文本注意力份额从原生的约 16% 掉到 2–4%；原生视图注意力让每个面积只算一次，8192² 下比稠密注意力快最多 8.4 倍。

---

### 11. StairDrop: Hierarchical Token Dropping for Diffusion Transformers

**arXiv**: [2611.41748](https://arxiv.org/abs/2611.41748) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, token-dropping, training-efficiency, diffusion-transformer, imagenet, Duke University | **Categories**: cs.CV | **Pages**: 22

**Authors**: Bingshuo Qian; Zeyu Michael Li; Jiayin Liu; Xiang Cheng

**Affiliation**: Duke University

**Abstract**

> Diffusion transformers generate high-quality images, but training them is expensive, since every block processes every image token. Token dropping reduces this cost by letting only part of the tokens through the middle of the network during training, and existing methods do so in a single step: tokens are dropped at one depth and restored at another. Inspired by how a U-Net contracts and then expands its resolution, we propose StairDrop, which reduces the number of participating tokens step by step as the network goes deeper, keeps a small set of them through a sparse core, and then restores them step by step on the way out, so that participation along depth forms a staircase. Controlled studies on SiT-B/2 show that the intermediate level improves generation, and from them we propose guidelines for dividing depth among the stages, which we follow on SiT-XL/2. On ImageNet 256x256, StairDrop matches the FID of 1.96 reported for the one-level method SPRINT with classifier-free guidance, using half of its training compute, and with interval guidance it reaches FID 1.47, lower than every token-dropping method we compare with.

**Key findings**

- **Finding**: StairDrop 在 ImageNet 256×256 上用 64.9 TFLOPs 训练量达到 FID 1.47（区间引导），训练算力比 DiT 与 SiT 的 427.7 TFLOPs 少 84.8%。
- **Inference**: 引入网络中间层的额外降采样层级把单层 token dropping 的 FID-10K 从 37.85 降到 29.45，说明只丢一次还不够。
- **Recommendation**: 压缩 DiT 训练成本时按阶梯式分配深度，不要把所有 token 压缩集中在一段深度上。

**Key figures**

*Framework - Training compute and sample qual- ity. Selected systems from Table 4, each at its re- ported guided sampling setting. Labels give train- ing TFLOPs (×106) and FID-50K on ImageNet 256×256. Th*

![StairDrop: Hierarchical Token Dropping for Diffusion Transformers - framework](res/2611.41748_framework.png)

*Result - StairDrop during training. The 256-token model drawn with 16 positions. The first selection keeps two positions of every 2×2 group and the second keeps one of those two, so the five stages s*

![StairDrop: Hierarchical Token Dropping for Diffusion Transformers - result](res/2611.41748_result.png)

**Why this ranks #11**: 让参与计算的 token 数沿网络深度阶梯式下降再回升；ImageNet 256×256 上以 64.9 TFLOPs 训练算力（比 DiT 与 SiT 的 427.7 少 84.8%）拿到 FID 1.47，优于同算力下 SPRINT 的 1.96。

---

### 12. One Change at a Time: Compositional Text-to-Image Generation via Counterfactual Interventions

**arXiv**: [2612.01172](https://arxiv.org/abs/2612.01172) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, compositional-generation, counterfactual-data, text-to-image, attribute-binding, Sun Yat-sen University | **Categories**: cs.CV | **Pages**: 18

**Authors**: Mingkun Chang; Zhuofu Li; Chengzhuo Tong; Bohan Zeng; Yancheng Li; Jichang Li; Guanbin Li

**Affiliation**: Sun Yat-sen University; Peking University; Xidian University; Shenzhen Loop Area Institute

**Abstract**

> Modern flow matching models achieve remarkable visual fidelity in text-to-image (T2I) generation, yet compositional generation remains a persistent challenge. Comparative supervision has recently emerged as a promising direction, contrasting images across alternative captions or visual variants to enforce faithful factor binding. However, existing comparative supervision often remains confounded, as paired variants typically entangle target factors with unintended semantic or visual shifts. To bridge the gap, we propose OCAT, framing compositional learning as single-factor counterfactual interventions under invariant scene contexts. To curate such controlled interventions at scale, we build a 3D simulation pipeline with agent-guided repair, producing OCAT-Instruct-24K with isolated factor variations across canonical composition types. To exploit such variations, we design a counterfactual assignment objective for flow matching that discriminates target factors while maintaining flow regression and generation fidelity. Results on GenEval and T2I-CompBench++ across SD3.5 Medium and FLUX.1-Dev demonstrate consistent compositional gains, notably in spatial relations and attribute binding. Collectively, our findings highlight the value of scene context invariance, demonstrating the promise of controlled counterfactual supervision for T2I generation.

**Key findings**

- **Finding**: OCAT-Instruct-24K 的 2.4 万组候选里 22.3k（92.9%）通过初筛，智能体修复又救回 1.4k 组（82.4%），总体接受率 98.8%。
- **Inference**: 对比式监督之所以被混杂，是因为配对样本同时改了目标因子和场景；保持场景上下文不变才能把因子差异单独分离出来。
- **Recommendation**: 要提升文生图的组合能力，优先构造单因子变化且上下文固定的成对数据，再设计对应的反事实目标。

**Key figures**

*Framework - OCAT enables faithful compositional text-to-image generation. Base models (SD3.5-M and FLUX.1-Dev) struggle to satisfy fine-grained prompt constraints, exhibiting spatial misalignments, attr*

![One Change at a Time: Compositional Text-to-Image Generation via Counterfactual Interventions - framework](res/2612.01172_framework.png)

*Result - Comparison of supervision paradigms. (a) Naturally collected data confounds compositional changes with uncontrolled scene variations (∆u̸ = 0). (b) Counterfactual groups isolate target inter*

![One Change at a Time: Compositional Text-to-Image Generation via Counterfactual Interventions - result](res/2612.01172_result.png)

**Why this ranks #12**: 用 3D 仿真管线构造只变一个因子、场景上下文不变的 2.4 万组反事实数据；SD3.5-M 的 GenEval 总分从 0.68 提到 0.89、位置关系 0.87，FLUX.1-Dev 总分升到 0.87、T2I-CompBench++ 均分从 0.4853 升到 0.5728。

---

### 13. Mixture-of-Hierarchical Experts: Optimized Mamba Architecture for Vision Diffusion

**arXiv**: [2612.01271](https://arxiv.org/abs/2612.01271) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, mamba, mixture-of-experts, vision-diffusion, routing, School of Computer Science and Engineering | **Categories**: cs.AI, cs.CV | **Pages**: 22

**Authors**: Yejun Jung; Dongyun Kim; Jinsun Park

**Affiliation**: School of Computer Science and Engineering, Pusan National University; Department of Information Convergence Engineering, Pusan National University; Digital-X AIoT Research Center, Pusan National University

**Abstract**

> Existing Mamba-based diffusion backbones primarily rely on sequential propagation, providing limited mechanisms for explicitly modeling spatial and multi-scale representations. We address this limitation by proposing Mixture-of-Hierarchical Experts (MoH), a Mamba-based diffusion backbone that introduces hierarchical Mamba scanning across multiple spatial resolutions. This hierarchy allows Mamba to capture complementary representations ranging from coarse global structure to fine-grained spatial details. However, the representations and computations required for denoising vary substantially across timesteps, making a fixed hierarchical computation suboptimal. Rather than using a fixed hierarchy, MoH organizes choices in representation scale, feature transformation, and Mamba propagation depth into a structured expert space. These choices are dynamically coordinated according to the denoising state, allowing both spatial representation and sequential processing to evolve throughout denoising. At comparable model scales, MoH substantially improves generation quality in both unconditional and text-conditional settings, reducing FID from 14.27 to 7.99 on CelebA-HQ $256\times256$ and from 41.80 to 20.00 on MS-COCO, while also reducing GFLOPs and inference latency. Code will be available at https://github.com/yejun2/Mixture-of-Hierarchical-Experts.

**Key findings**

- **Finding**: MoH-B 用 129M 参数、80.88G FLOPs 取得 CelebA-HQ 256×256 的 FID 7.99，而 ZigMa 为 133M 参数、97.52G FLOPs、FID 14.27；吞吐提升 29.5%、推理延迟下降 22.8%。
- **Inference**: 去噪的不同阶段需要的空间尺度与传播深度不同，固定层级必然在部分时刻浪费算力、在另一些时刻表达不足。
- **Recommendation**: 换视觉扩散骨干时把层级配置当成可路由的专家空间，而不是固定的三层扫描。

**Key figures**

*Framework - Samples generated by MoH-B on CelebA-HQ at 256 × 256 resolution.*

![Mixture-of-Hierarchical Experts: Optimized Mamba Architecture for Vision Diffusion - framework](res/2612.01271_framework.png)

*Result - Overview of Mixture-of-Hierarchical Experts (MoH). MoH treats a hierarchical backbone as a structured expert space and dynamically constructs a timestep-dependent computation path via routin*

![Mixture-of-Hierarchical Experts: Optimized Mamba Architecture for Vision Diffusion - result](res/2612.01271_result.png)

**Why this ranks #13**: 把层级 Mamba 扫描当成结构化专家空间，按去噪时刻动态路由表征尺度、特征变换与传播深度；CelebA-HQ 256×256 的 FID 从 14.27 降到 7.99，MS-COCO 从 41.80 降到 20.00，同时 GFLOPs 与推理延迟都下降。

---

## AIGC 编辑（指令编辑 / 修补 / 个性化） · `aigc_editing` (4 papers)

4 篇分别在讲「先理解再生成」「补出因果后果」「解析融合」和「评测基准」。ThinkerBell 用 190 万条轨迹理解问答训练视觉-语言-轨迹推理器 VLT，再把隐状态耦合给生成器，在 4 类各 100 对真实视频的基准上 20 项指标拿下 18 项最优，PSNR 比最强对手高 1.21 到 4.40 dB。GRAVITY 把删物体当成改变世界状态：在 Isaac Sim 里做有无该物体的反事实仿真，造出 49.6 小时音频-视频对，人工评测 93.3% 整体偏好它。DORS 用两个高斯似然解析融合加共享的 370 万参数精修器，BSD100 去模糊只要 0.157GB 显存，PSNR 达 30.47 dB。VEDIT-Bench 则把 coding agent 的程序化视频编辑形式化，678 个任务里 L3 档派生类判据平均掉约 20 分。

### 14. ThinkerBell: Understanding Before Generation for Track-Conditioned Video Motion Editing

**arXiv**: [2611.40295](https://arxiv.org/abs/2611.40295) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-visual, track-conditioned, video-motion-editing, vision-language-reasoner, learned-coupling, Yonsei University | **Categories**: cs.AI, cs.CV | **Pages**: 30

**Authors**: Minjung Shin; Sooyeon Go; Dongseok Shim; Takashi Shibuya; Shusuke Takahashi; Wei-Yao Wang; Youngjung Uh; Yuki Mitsufuji

**Affiliation**: Yonsei University; Sony Group Corporation

**Abstract**

> Video motion editing aims to change object or camera motion in a source video while preserving its content. Sparse point trajectories are a convenient way to specify the target motion, yet existing methods treat them only as geometric constraints and leave the generator to infer what motion they imply, which fails under complex edits. We propose to understand the sparse tracks before generation. ThinkerBell couples a vision-language-track reasoner (VLT) to a video generator. We propose VLT, trained on 1.9M track-understanding questions: which scene objects the tracks follow, how the objects and the camera move, and whether the source-target track pairs agree with the given editing instruction. To deliver this understanding to a generator, we design a dedicated learnable coupling that transfers the hidden states of VLT to the generator across their different depths, widths, and token representations. We further introduce a benchmark of real source-target video pairs that separates motion types into object, camera, and joint object-camera motion editing across diverse scenes. ThinkerBell sets a new state of the art in target-video fidelity in every category and in trajectory controllability in all categories that involve camera motion. Analyses show that stronger track understanding yields better generation, and that the gains hold across generators with different trajectory-conditioning mechanisms.

**Key findings**

- **Finding**: VLT 用 190 万条轨迹理解问题训练，覆盖场景定位、运动解读与编辑校验三类能力；配套基准含 4 类各 100 对真实源-目标视频，每对保留 64 条轨迹。
- **Inference**: 换成原始 VLM 耦合只能把条件点误差降 10% 与 5%，换成 VLT 则降到 28% 与 20%，提升来自轨迹理解本身而不是耦合结构。
- **Recommendation**: 做轨迹条件视频编辑时，先加一个专门的轨迹理解模块，再谈生成器架构改造。

**Key figures**

*Framework - Track-conditioned video motion editing with ThinkerBell. The first two rows show the source video with source tracks and the target tracks that condition generation (captions and instruction*

![ThinkerBell: Understanding Before Generation for Track-Conditioned Video Motion Editing - framework](res/2611.40295_framework.png)

*Result - ThinkerBell understands the editing intent before generating the video (a; Sec. 3.1). VLT is trained to understand tracks in context (b; Sec. 3.2), then frozen and coupled to the generator v*

![ThinkerBell: Understanding Before Generation for Track-Conditioned Video Motion Editing - result](res/2611.40295_result.png)

**Why this ranks #14**: 先用视觉-语言-轨迹推理器读懂稀疏轨迹再生成：VLT 在 190 万条轨迹理解问答上训练并与生成器耦合，在自建的 4 类各 100 对真实视频基准上 20 项指标拿下 18 项最优，PSNR 比最强对手高 1.21–4.40 dB。

---

### 15. GRAVITY: Physically Grounded Audio-Visual Object Removal

**arXiv**: [2612.00215](https://arxiv.org/abs/2612.00215) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-visual, object-removal, audio-visual, physics-grounded, counterfactual-simulation, University of Texas at Dallas | **Categories**: cs.CV, cs.SD | **Pages**: 23

**Authors**: Zijun Cui; Weiguo Pian; Kai Wang; Saksham Singh Kushwaha; Sayan Nag; Qi Chen; Kuldeep Kulkarni; Yapeng Tian

**Affiliation**: University of Texas at Dallas; ELLIS Institute Finland; Aalto University; University of Toronto; Adobe Research

**Abstract**

> Removing an object from interactions changes the state of the world, and a different state leads to a different future: other objects could take new paths, contact new objects of different materials, and make new sounds. Recent video object removal methods begin to delete an object together with some of its effects: if a hand were deleted, the balloon it held would float up. However, these models fail when the removal leads to new contacts with different objects, and they do not generate the sounds of these new contacts. We introduce physically grounded audio-visual object removal, a new task that requires the edited audio and video to follow the causal consequences described in the removal instruction consistently with mechanics and acoustics. To observe how the same scene evolves from different world states, we simulate each scene with and without the target object in Isaac Sim and solve for the sound with modal synthesis and a GPU-accelerated wave solver. From these simulations, we build IsaacWave, the first dataset of its kind, with 49.6 hours of audio and video counterfactual pairs. We then train GRAVITY by fine-tuning a pretrained joint audio-video diffusion model (LTX-2.5) on IsaacWave and using two control branches to condition the model on a visual mask and an audio mask. On simulated scenes, given the same instructions, GRAVITY generates the new contacts and their sounds more faithfully than video removal, audio-visual editing, and cascaded methods, including those fine-tuned on IsaacWave. Trained only in simulation, GRAVITY generalizes what it learns to recordings of the real world. Removing an object is one of many ways to change the state of the world. We will release IsaacWave and we hope it will serve as a testbed for research on audio-visual world models.

**Key findings**

- **Finding**: IsaacWave 含 11,391 个仿真场景、49.6 小时音频与视频反事实对；GRAVITY 在 22B 参数、48 层的 LTX-2.5 上微调后 PSNR 达 28.00、LPIPS 0.089、LSD 0.74、CPRS 0.716。
- **Inference**: 删掉物体后的新接触与新声音由几何与材质共同决定，单纯删像素或删掉原声音都会在物理上自相矛盾。
- **Recommendation**: 做音视频物体删除时，先构造有/无目标物体的反事实仿真数据，让模型学因果后果而不是外观填补。

**Key figures**

*Framework - Removing an object leads to new trajectories, contacts and sounds. GRAVITY generalizes to real-world recordings after training only on IsaacWave simulations. Both models receive the same edi*

![GRAVITY: Physically Grounded Audio-Visual Object Removal - framework](res/2612.00215_framework.png)

*Result - Samples from the IsaacWave dataset. For each scene type, we show two pairs.*

![GRAVITY: Physically Grounded Audio-Visual Object Removal - result](res/2612.00215_result.png)

**Why this ranks #15**: 把删掉一个物体当成改变世界状态的任务：在 Isaac Sim 里对同一场景做有/无该物体的反事实仿真，配模态合成与 GPU 波动求解器生成撞击声，得到 49.6 小时音频-视频反事实对；人工评测 93.3% 的整体对比偏好 GRAVITY。

---

### 16. DORS: A Compact Dual-Observation Reverse Solver for Linear Inverse Problems

**arXiv**: [2611.38353](https://arxiv.org/abs/2611.38353) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-visual, inverse-problems, diffusion-solver, compact-model, measurement-aware, Duke University | **Categories**: cs.CV | **Pages**: 11

**Authors**: Fengyang Xiao; Jingjia Feng; Xinge Guo; Zheng Chen; Baoxi Feng; Guanyi Qin; Chunming He; Sina Farsiu

**Affiliation**: Duke University; Shanghai Jiao Tong University; National University of Singapore

**Abstract**

> Conditional diffusion methods for linear inverse problems learn a reverse estimator predicting the clean image from a diffusion latent and a physical measurement. We present DORS, a compact dual-observation deterministic solver for linear inverse problems whose learned refiner can be reused across measurement operators. Derived from a residual diffusion path, DORS alternates analytic dual-observation fusion with a shared 3.7M-parameter refiner trained from scratch through the complete reconstruction chain. The forward process specifies the latent's observation model, so at every step the clean image is observed twice, through the current latent and original measurement, and both likelihoods are Gaussian with known parameters. The refiner receives only the fused estimate and a scalar proximal coefficient, while the measurement model enters through initialization and fusion. We show the latent quadratic is centered at a schedule-weighted average of earlier reconstructions, the trajectory center, whose influence the measurement operator attenuates in well-observed directions. With matched backbone and training budgets, DORS improves over latent-conditioned refinement on motion deblurring and single-coil MRI. Task-specific models outperform the compared methods on deblurring, inpainting, super-resolution, and MRI, with the fewest parameters and lowest measured peak memory in the deblurring comparison. With refiner weights fixed, a deblurring model transfers to super-resolution and a single-coil MRI model to multi-coil reconstruction, the latter with one calibrated fusion scalar. Code will be released.

**Key findings**

- **Finding**: BSD100 256×256 去模糊的推理开销对比中，DORS 只需 3.7M 参数、0.408 T MACs、0.157 GB 显存、0.075 秒，而 RAM 为 35.6M 参数、0.358 GB，DPIR 需 32.6M 参数。
- **Inference**: 前向过程把潜变量的观测模型写死后，干净图像在每一步被观测两次且两个似然都是已知参数的高斯，所以融合能解析求解而不必靠网络学。
- **Recommendation**: 需要一个模型横跨去模糊、修补、超分与 MRI 时，把权重绑在精修器上，让测量算子只进初始化与融合环节。

**Key figures**

*Framework - DORS. Training and inference run the same deterministic T-step chain from xT = Gy. Each reconstruction ˆxt initializes the next step and updates its propagated state through Eq. (14). For t*

![DORS: A Compact Dual-Observation Reverse Solver for Linear Inverse Problems - framework](res/2611.38353_framework.png)

*Result - Mechanism Analysis (a) Analytic measurement updates with shared refinement. (b) Additional state and timestep inputs to the refiner. (c) DORS uses the trajectory center in analytic fusion. I*

![DORS: A Compact Dual-Observation Reverse Solver for Linear Inverse Problems - result](res/2611.38353_result.png)

**Why this ranks #16**: 把每步的观测分成当前潜变量与原始测量两个已知参数的高斯似然做解析融合，再接一个共享的 370 万参数精修器：BSD100 去模糊只要 3.7M 参数、0.157GB 显存，比 35.6M 参数的 RAM 还省，PSNR 达 30.47 dB（×4）与 28.70 dB（×8）。

---

### 17. VEDIT-Bench: A Unified Benchmark for Evaluating Coding Agents on Programmatic Video Editing from Undescribed Instructions

**arXiv**: [2611.38660](https://arxiv.org/abs/2611.38660) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-visual, coding-agent, benchmark, programmatic-video, dependency-inference, Peking University | **Categories**: cs.AI | **Pages**: 42

**Authors**: Haoyu Yao; Chenguo Lin; Yike Xiang; Ruize Du; Fengyuan Ran; Qingmiao Hu; Xuesong Duan; Yadong Mu

**Affiliation**: Peking University; Wuhan University; Nanyang Technological University; Paris-Saclay University

**Abstract**

> Programmatic dynamic visual artifacts, such as animations, simulations, and interactive visualizations, are specified by executable programs, which makes them parametric, controllable, and reproducible. In practice, coding agents are often tasked with editing these artifacts given only a rendered video and an underspecified natural language instruction that states the primary modification while leaving its structural, quantitative, and temporal consequences implicit. We formulate this task as video-conditioned programmatic editing from undescribed instructions: without access to the original source code, an agent must reconstruct the underlying scene, execute the explicit edit, propagate its implicit consequences over time, and preserve all unaffected content and dynamics. To evaluate this capability, we introduce VEDIT-Bench, which comprises 678 editing tasks across 226 source scenes spanning seven domains and three program families. These tasks are organized into three escalating difficulty tiers, namely L1 for local edits, L2 for linked updates, and L3 for rule or structural changes, and are paired with time-anchored Direct, Derived, and Invariant metrics. Evaluating eight frontier coding agents reveals that while local edits barely differentiate models, performance degrades sharply on L3 tasks, accompanied by a substantial rank reshuffle and a pronounced drop in dependent updates. These results indicate that current coding agents can execute the stated change and preserve the rest of the video, but struggle to infer the latent intent of an instruction and carry its consequences into the program. The project page is https://haoyuyao.github.io/VEDIT-Bench.

**Key findings**

- **Finding**: 678 个任务分布在 226 个源场景、7 个领域与 3 类程序族上，平均每任务判据数从 L1 的 2.59 升到 L3 的 5.60；8 个前沿 coding agent 全部在 L3 上明显掉分，L1 排名第二的系统跌到第七。
- **Inference**: L1 的局部编辑几乎不区分模型能力，L3 才真正暴露「能否把指令的隐含后果推导进程序」这一差距。
- **Recommendation**: 评估 coding agent 的视频编辑能力时别只看局部修改是否生效，要看派生量与不变量是否同步更新。

**Key figures**

*Framework - Overview of VEDIT-Bench. Given only a source video and an undescribed instruction with hidden intent, agents reconstruct and edit the video via code. Top: Changing Na to Na+ requires updatin*

![VEDIT-Bench: A Unified Benchmark for Evaluating Coding Agents on Programmatic Video Editing from Undescribed Instructions - framework](res/2611.38660_framework.png)

*Result - Dataset examples and statistics. Top: two source scenes from each of the seven domains, with the program family of the domain. Bottom: source videos per domain and program family, evaluation*

![VEDIT-Bench: A Unified Benchmark for Evaluating Coding Agents on Programmatic Video Editing from Undescribed Instructions - result](res/2611.38660_result.png)

**Why this ranks #17**: 把「只给渲染视频和一句没说清的指令、让 coding agent 反推并改写程序」形式化成任务：678 个编辑任务、226 个源场景、7 个领域、L1/L2/L3 三档难度；L2 到 L3 的 Derived 分平均掉约 20 分，而 Direct 只掉 4.5 分。

---

## 面向视觉生成的 RL 与奖励模型 · `aigc_rl` (3 papers)

3 篇都在修「奖励怎么给、怎么用」。Late Activation 先用噪声水平归因定位多样性崩塌的位置：SD3.5-Medium 上 DiffusionNFT 调完后留出集的 CLIP 多样性只剩基座的 38%，且 97% 的损失发生在 t 大于 0.85 的高噪步；据此把适配器交接点卡在 τ=0.96，不重训即保住 96% 奖励增益、多样性回升 25%、漂移降 23%。GenLPO 用模型自己的生成结果自动定位待改进区域并构造局部偏好对，MagicDrive-V2 上 FVD 降 17.5%、FID 降 30.5%，下游 BEVFusion mAP 从 17.65 升到 18.39。RISE-DMD 面对只有标量分数的黑盒奖励，学出奖励改进的边缘速度场再更新几步学生，SD3.5 Medium 上 OCR 奖励从 0.425 提到 0.925。

### 18. Late Activation: A Better Reward-Diversity Trade-off for RL-Tuned Flow Models

**arXiv**: [2612.02142](https://arxiv.org/abs/2612.02142) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `aigc_rl` | **Tags**: AIGC-visual, diversity-collapse, flow-models, rl-tuning, sampling-schedule, UIUC | **Categories**: cs.CV, cs.LG | **Pages**: 26

**Authors**: Runguo Li; Zijia Wang; Minglei Wang; Aizierjiang Aiersilan; Liang He; Xi Xiao; Zixia Wang; Dezhen Lu; Qingpo Wu

**Affiliation**: UIUC; University of Oxford; University of Science and Technology of China; George Washington University; Tongji University

**Abstract**

> Online reinforcement learning (RL) has become a standard way to align text-to-image flow models with human preferences, but it erodes a property users value as much as quality: variety. After RL tuning, the images for one prompt converge on one composition; on SD3.5-Medium tuned with DiffusionNFT, held-out CLIP diversity falls to 38% of the base model's. Rather than retrain with a new objective, as most existing remedies do, we ask where along the sampling path diversity is lost and whether the reward needs that loss. Switching the adapter off by noise level reveals a sharp asymmetry: the collapse happens in the first few high-noise steps, where the adapter steers every seed toward the same layout, while the reward added there is largely redundant, since later steps recover it from the base model's own composition. Training needs these steps; sampling does not. We therefore propose late activation: the base model composes the image and hands over to the adapter below a noise level τ, with no retraining and no extra network evaluations. It keeps 96% of NFT's reward gain with 25% higher CLIP diversity and 23% less drift, beats early stopping and velocity or LoRA-weight scaling at matched reward, matches annealed guidance at half its sampling time, and holds across three rewards and four RL methods. Paired with a stronger training tilt, it improves on default NFT in reward and diversity at once, over ten training seeds per arm. Our noise-level attribution also offers a simple diagnostic of where RL tuning gains reward and loses diversity.

**Key findings**

- **Finding**: 在 SD3.5-Medium 上用 DiffusionNFT 调优后，留出提示集的 CLIP 多样性只剩基座模型的 38%，仅在 t 大于 0.85 段起作用就能复现 97% 的潜变量多样性损失。
- **Inference**: 高噪步是适配器把每个种子推向同一构图的阶段，但那里加的奖励是冗余的——只在 t 小于 0.85 段起作用仍能拿到 79% 的增益。
- **Recommendation**: 别为多样性重新训练，把适配器的启用阈值按噪声水平卡在 0.93 到 0.96 就能零成本找回多样性。

**Key figures**

*Result - Endpoint predictions ˆx0 = xt −t v(xt, t) along the 40-step path from the same noise, for one seed of each prompt in Figure 1 (paper-scale NFT, 500 rollouts). The frame shows which model mad*

![Late Activation: A Better Reward-Diversity Trade-off for RL-Tuned Flow Models - result](res/2612.02142_result.png)

**Why this ranks #18**: 先定位多样性在哪里丢的：SD3.5-M 上 DiffusionNFT 调完后留出集的 CLIP 多样性只剩基座的 38%，且 97% 的损失发生在 t 大于 0.85 的高噪步；只要在噪声水平 τ=0.96 以下才交给适配器，不重训就能保住 96% 的奖励增益并让 CLIP 多样性回升 25%。

---

### 19. GenLPO: Generation-Informed Local Preference Optimization for Driving World Models

**arXiv**: [2611.38965](https://arxiv.org/abs/2611.38965) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_rl` | **Tags**: AIGC-visual, driving-world-model, localized-preference, object-level, nuscenes, School of Vehicle and Mobility | **Categories**: cs.CV | **Pages**: 18

**Authors**: Xunheng Kuang; Zongshun Tian; Mengfan Yuan; Congqi Cao; Yating Yu; Changfeng Liu; Lei He

**Affiliation**: School of Vehicle and Mobility, Tsinghua University; State Key Laboratory of Intelligent Green Vehicle and Mobility, Tsinghua University; School of Computer Science, Northwestern Polytechnical University; State Key Laboratory of Intelligent Vehicle Safety Technology, Changan Automobile; School of Mathematics and Statistics, Beijing Institute of Technology

**Abstract**

> Driving world models enable controllable synthesis of evolving traffic scenes for autonomous driving. While preference optimization offers a promising way to refine these models, video-level comparisons do not explicitly distinguish regions needing refinement, and random local selection ignores discrepancies in generated content. In generated driving scenes, object mismatches involving dynamic traffic participants and cross-frame geometric inconsistencies in static surroundings provide complementary cues for targeted region selection. Therefore, we propose GenLPO, a localized preference optimization framework that uses the model's own generations to guide both region selection and preference construction. Specifically, we introduce Object Mismatch Localization (OML) to identify missing or displaced traffic participants through object-level spatial correspondence, and Geometric Inconsistency Localization (GIL) to localize static-scene discrepancies through cross-frame geometric analysis. Generation-Informed Preference Construction (GIPC) constructs verified local preference pairs by replacing selected real-video regions with model-generated content while preserving surrounding context. These preferences drive region-aware direct preference optimization within an iterative generation-feedback loop. Experiments on nuScenes demonstrate consistent improvements across multiple metrics on MagicDrive-V2 and UniMLVG, including FVD reductions of 17.5% and 18.8%, respectively. Qualitative results further reveal clearer scene structures, more complete traffic content, and improved object-level visual fidelity.

**Key findings**

- **Finding**: GenLPO 在 MagicDrive-V2 上把 FVD 从 94.84 降到 78.24（-17.5%）、FID 从 20.91 降到 14.54（-30.5%），在 UniMLVG 上把 FVD 从 36.10 降到 29.33（-18.8%）、FID 从 5.80 降到 5.23。
- **Inference**: 视频级的整体偏好对无法区分哪些区域需要改进，随机局部选择又忽略生成内容本身的差异，所以要靠对象错配与几何不一致来定位。
- **Recommendation**: 做驾驶世界模型的偏好优化时，用生成-反馈循环自动构造局部偏好对，而不是人工圈选区域。

**Key figures**

*Framework - Comparison of preference construction strategies. (a) Video-level preferences provide overall quality signals without explicitly distinguishing regions needing refinement, while random local*

![GenLPO: Generation-Informed Local Preference Optimization for Driving World Models - framework](res/2611.38965_framework.png)

*Result - Overview of GenLPO. (a) Generation-Informed Region Localization. OML identifies missing or displaced traffic participants, while GIL locates cross-frame geometric inconsistencies. (b) Genera*

![GenLPO: Generation-Informed Local Preference Optimization for Driving World Models - result](res/2611.38965_result.png)

**Why this ranks #19**: 用模型自己的生成结果同时定位待改进区域并构造偏好对：MagicDrive-V2 上 FVD 从 94.84 降到 78.24（-17.5%）、FID 从 20.91 降到 14.54（-30.5%），下游 BEVFusion mAP 还从 17.65 升到 18.39。

---

### 20. RISE-DMD: Reward-Improved Self-Evolving Distribution Matching Distillation for Black-Box Reward Optimization

**arXiv**: [2612.01483](https://arxiv.org/abs/2612.01483) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_rl` | **Tags**: AIGC-visual, distribution-matching-distillation, black-box-reward, few-step-generator, self-evolving, Zhejiang University | **Categories**: cs.LG | **Pages**: 25

**Authors**: Yixiang Zhou; An Zhao; Xuanyi Liu; Zejian Li; Yuxiang Xu; Qi Zhu; Sida Peng; Lanyun Zhu; Tianrun Chen; Deyi Ji

**Affiliation**: Zhejiang University; Peking University; University of the Chinese Academy of Sciences; University of Science and Technology of China; Tongji University

**Abstract**

> Distribution Matching Distillation (DMD) can distill a multi-step diffusion model into a deterministic few-step generator, but introducing black-box rewards into DMD poses a key challenge: black-box rewards provide only scalar evaluations of final samples and do not directly specify the target distribution or marginal velocity field required by DMD. We propose RISE-DMD (Reward-Improved Self-Evolving Distribution Matching Distillation) and introduce Reward Score to learn a reward-improved marginal velocity field. Reward Score is trained on on-policy samples generated by the current student and their reward feedback, after which DMD uses the learned field to update the few-step student. The updated student then generates data for the next training round, allowing the target distribution to evolve together with the student distribution. Theoretically, we characterize the population-optimal Reward Score field and the corresponding reward-tilted target distributions at each diffusion time, and provide a regularized reward-optimization interpretation under a fixed-reference constraint. In the main SD3.5 Medium experiment, RISE-DMD achieves the highest mean on five of the six preference and quality metrics, including all three metrics not used for training. Results on Sana 1.6B, DrawBench, and OCR further demonstrate the method's applicability across model backbones and prompt distributions, as well as its ability to optimize non-differentiable task rewards using only scalar feedback.Code and training configurations are available at https://github.com/LiHuaMao0810/RISE-DMD-open.

**Key findings**

- **Finding**: SD3.5 Medium 上 PickScore 从 21.624 升到 22.244、HPSv2.1 从 0.314 升到 0.331、Aesthetic 从 6.331 升到 6.576、ImageReward 从 1.216 升到 1.269、UnifiedReward 从 0.688 升到 0.699，OCR 分数从 0.425 提到 0.925。
- **Inference**: 奖励引导与蒸馏目标可以在同一个迭代里互为因果——学生产出 on-policy 样本，奖励分数据此更新速度场，学生再被这个速度场推着更新。
- **Recommendation**: 想把多步扩散蒸馏成几步学生又只拿得到标量奖励时，优先引入一个学速度场的奖励分数模型，而不是硬改蒸馏损失。

**Key figures**

*Framework - Matched-distribution special case. The student distribution has already matched the fixed teacher/reference distribution, pϕ = pref. Consequently, the Fake Score and reference fields coin- c*

![RISE-DMD: Reward-Improved Self-Evolving Distribution Matching Distillation for Black-Box Reward Optimization - framework](res/2612.01483_framework.png)

*Result - One RISE-DMD training round. (1) The four-step student generates and scores an on- policy buffer, whose rewards weight the positive and negative branches. (2a) Fake Score fits the current st*

![RISE-DMD: Reward-Improved Self-Evolving Distribution Matching Distillation for Black-Box Reward Optimization - result](res/2612.01483_result.png)

**Why this ranks #20**: 黑盒奖励只给最终样本的标量分数，而 DMD 缺的是目标分布与边缘速度场；RISE-DMD 用奖励分数模型在当前学生的 on-policy 样本上学出奖励改进的边缘速度场再更新学生，在 SD3.5 Medium 上六项偏好与质量指标里五项均值最高，OCR 奖励从 0.425 提到 0.925。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- aigc_visual axis final count: 20
- Wild-cards in this axis: 0
- Figure assets: 2026-12-02/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-02_aigc_visual_entry.md`.
