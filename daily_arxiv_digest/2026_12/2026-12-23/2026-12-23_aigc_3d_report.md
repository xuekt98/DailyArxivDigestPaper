# Mine Arxiv Daily Digest - 2026-12-23 (AIGC 生成 / 编辑 / 3D 重建 Axis, 17 papers)

**Generated**: 2026-12-23 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-22 (announced 2026-12-23 01:00 UTC)

**Batch window**: 2026-12-12T19:00:00Z .. 2026-12-22T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: aigc_3d (17 papers, base 30, cap 35)

**Directions**: aigc_generation (7), aigc_editing (1), recon_3d (9)

**Selection**: 17 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 图像 / 视频 / 3D / 4D 内容的生成与编辑，以及从观测中恢复几何的 3D 重建

**Wild-card**: 0 篇 —— aigc_generation 188 篇、aigc_editing 59 篇、recon_3d 169 篇够格候选，合计 416 篇并不短缺，但按两级弹性配额的基准分配本轴只拿到 17 个席位（基准 30）；缺的 13 个名额让给其他轴，没有启用补位名额。

本轴 17 篇 vs 基准 30，缺 13 个名额：aigc_generation 7 篇（基准 18，缺 11）、aigc_editing 1 篇（基准 5，缺 4）、recon_3d 9 篇（基准 7，超 2）。本轴 rel≥9 仅 1 篇（recon_3d）已入选，没有 rel≥9 落选；够格候选 416 篇、rel≥8 共 20 篇，缺的 13 个名额按「薄 direction 让出而不是被填充」的口径让给其他轴吸收，本轴不强行凑数。

---

## AIGC 生成（图像 / 视频 / 3D / 4D） · `aigc_generation` (7 papers)

7 篇全部 rel8，无一 rel9；该方向 rel≥8 供给仅 9 篇，入选 7 篇。Swivel 从真实视频自动提取 6-DoF 部件运动做旋转感知的动作控制；DriveReGen 在重建空间生成驾驶场景高斯，Waymo 上 FVD 降 58.0%；BeST 用循环状态记忆加 DMD 蒸馏做长时流式与交互生成；NanoRelive 以高斯场景代理加紧凑场景 token 做实时重放，43 FPS、吞吐 20.9×、显存降 43%；Pixel Perceiver 把潜空间视频 DiT 转成像素空间生成器，VBench 84.78；CineDirector 以导演式审片把事件完成度 0.703 提到 0.938；Augur 先规划运动再合成像素，方向感知准确率高 18–54%。

### 1. Swivel: Learning Rotation-Aware Video Motion Control from Real-World Videos

**arXiv**: [2612.36404](https://arxiv.org/abs/2612.36404) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, video-motion-control, 6dof-control, diffusion-transformer, rotation-awareness, Netflix | **Categories**: cs.CV, cs.LG | **Pages**: 22

**Authors**: Ziyu Chen; Yuancheng Xu; Haoyue Xiao; Ryan Burgert; Lvmin Zhang; Yash Kant; Chih-Hao Lin; Wei-Lin Hsiao; Yanyu Li; Paul Debevec; Jiajun Wu; Ning Yu

**Affiliation**: Netflix; Stanford University; UIUC

**Abstract**

> Motion control for video generation prescribes the translation and the rotation of the content of a clip. Training a model to follow an explicit rotation requires per-frame six-degree-of-freedom supervision that real footage does not provide. Prior work therefore relies on simulation or robotics data, but this introduces a domain shift for general motion editing. We present Swivel, a framework that learns 6-DoF video motion control from real-world video alone. It builds on an observation about 3D foundation models: from their outputs alone, the rigid parts of a clip can be proposed automatically and the 6-DoF motion of each part can be measured without any human marking, which turns ordinary footage into a large corpus of clips paired with 6-DoF trajectories. We then train a video diffusion model on this corpus for sparse but precise 6-DoF control, with rotating cubes in screen space as the condition signal, and the model supports both image-to-video generation and inpainting-based video editing. Results show that Swivel follows the 6-DoF motion signals more closely than prior motion controls and generates higher-quality videos at 720p than the baselines, and human evaluation shows a large preference for Swivel over the baselines. Code and video results are available on our project page: https://eyeline-labs.github.io/Swivel.

**Key findings**

- **Finding**: 图像到视频任务上 Swivel 旋转误差 13.2°、位置误差 14.6 像素、In-32 为 0.91、FVD 263.9，对照 Wan-Move 为 16.7°、13.7、0.96、349.6。
- **Inference**: 用 3D 基础模型自动标注真实影片的 6-DoF 轨迹，可以绕开仿真或机器人数据的域差，因此真实视频本身就足以支撑精确旋转控制。
- **Recommendation**: 需要指定主体旋转时，用少量 6-DoF 立方体条件代替稠密控制视频；其数据管线同时覆盖图像到视频与 inpainting 式编辑，可直接复用来标注自有素材。

**Key figures**

*Framework - 6-DoF Motion-Controlled Video Generation and Editing. Swivel specifies where a subject moves and how it rotates with a handful of 6-DoF cubes. The same control supports rotation-aware 3D mot*

![Swivel: Learning Rotation-Aware Video Motion Control from Real-World Videos - framework](res/2612.36404_framework.png)

*Result - Swivel Data Curation. Every clip is first reconstructed into scene geometry and camera motion. The motion of the clip is then recovered as a template mesh sequence for people and as dense 3D*

![Swivel: Learning Rotation-Aware Video Motion Control from Real-World Videos - result](res/2612.36404_result.png)

**Why this ranks #1**: 首次只用真实视频学显式 6-DoF 旋转运动控制：借 3D 基础模型自动提出刚体 anchor 并测量每段 6-DoF 轨迹，在 81 帧片段上以屏幕空间彩色立方体作条件微调视频扩散模型；旋转误差 13.2°（优于 Wan-Move 的 16.7°），图像到视频 FVD 263.9。

---

### 2. DriveReGen: Generating Driving Scenes as Gaussians in Reconstruction Space

**arXiv**: [2612.36641](https://arxiv.org/abs/2612.36641) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, driving-scene-generation, 3d-gaussian-splatting, layout-control, reconstruction-space, School of Artificial Intelligence and | **Categories**: cs.CV | **Pages**: 27

**Authors**: Yiyuan Liang; Changxin Gao; Nong Sang; Yang Xiao; Honglin Li; Tao Chen; Zhennan Wu

**Affiliation**: School of Artificial Intelligence and Automation, Huazhong University of Science and Technology; National Key Laboratory of Multispectral Information Intelligent Processing Technology, Huazhong University of Science and Technology; Dongfeng Motor Corporation Research & Development Institute

**Abstract**

> Collecting real driving data is costly. Video models offer an alternative by generating driving scenes from text and layouts, yet they control these layouts only in 2D space and cannot ensure consistent geometry across frames and views. Recent methods generate Gaussian scenes from generated videos or video latents, but the reconstructed geometry may not fully match the generated appearance. General-scene methods instead generate in feed-forward reconstruction state space to jointly model geometry and appearance. However, metric driving layouts require scene-specific scale and decoder FOVs. We introduce DriveReGen, which generates driving scenes in reconstruction space with scene-specific scale and decoder fields of view for metric layout conditioning. Our two-stage layout control first aligns content with projected HD maps and actor tracks, then uses decoded calibration to encode metric layouts as reconstruction rays and depths. To directly constrain decoded outputs, Hierarchical Decoding Supervision (HDS) backpropagates feature, geometry, and image errors through frozen decoding. Given text, calibrated cameras, and layouts, DriveReGen generates 3D Gaussians without target images or LiDAR. On Waymo, DriveReGen reduces FVD by 58.0% and improves lane F1 by 3.77 percentage points over InfiniCube. With physical-camera export, its road/actor LiDAR AbsRel is 17.0% lower than InfiniCube.

**Key findings**

- **Finding**: Waymo 上 FVD 较 InfiniCube 降低 58.0%、lane F1 提升 3.77 个百分点；404 段 clip 上生成尺度把 LiDAR AbsRel 从 0.1705 降到 0.0810。
- **Inference**: 米制布局控制的关键不是更强生成器，而是场景专属标定（尺度与解码器 FOV）；联合生成标定比固定常数更可靠且不增加推理成本。
- **Recommendation**: 使用此类重建状态空间生成模型时，先检查 metres-per-unit 与 decoder FOV 是否随场景估计；Hierarchical Decoding Supervision 可作训练期监督，且推理不需要目标图像或 LiDAR。

**Key figures**

*Framework - Given the input conditions, DriveReGen generates dynamic driving scenes as Gaussians within the reconstruction space of a feed-forward model. We show RGB renderings, depth, and dynamic masks*

![DriveReGen: Generating Driving Scenes as Gaussians in Reconstruction Space - framework](res/2612.36641_framework.png)

*Result - Scene calibration and metric RGB–3D consistency. (a, b) Metres per DGGT unit vary across training scenes, and decoder FOVs differ from physical-camera FOVs. (c, d) Generated scales and FOVs*

![DriveReGen: Generating Driving Scenes as Gaussians in Reconstruction Space - result](res/2612.36641_result.png)

**Why this ranks #2**: 把驾驶场景生成放进前馈重建模型 DGGT 的状态空间，并联合生成场景专属尺度与解码器 FOV，使米制 HD 地图与轨迹布局能编码为重建射线和深度；Waymo 上 FVD 较 InfiniCube 降 58.0%，lane F1 提升 3.77 个百分点。

---

### 3. Beyond-the-Window: Learning State Memory for Long-Horizo Streaming and Interactive Video Generation

**arXiv**: [2612.25314](https://arxiv.org/abs/2612.25314) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, streaming-video-generation, recurrent-state-memory, distribution-matching-distillation, long-horizon, Hong Kong University of Science and | **Categories**: cs.AI, cs.CV | **Pages**: 18

**Authors**: Hongze Chen; Lunjie Zhu; Xingtong Ge; Runze Zhang; Weikai Chen; Keyang Luo; Yingda Yin; Xin Wang; Jun Zhang

**Affiliation**: The Hong Kong University of Science and Technology; LIGHTSPEED

**Abstract**

> Long-horizon video generation requires remembering more than the recent past. Autoregressive (AR) generators typically rely on bounded KV caches that discard older information, limiting visual consistency as generation continues. We present BeST (Beyond-the-Window State Memory), which complements local attention with a compact recurrent memory that preserves historical context beyond the attention window. BeST continuously updates this memory through joint associative learning with learnable proximity regularization, balancing new evidence against stored information without explicit decay. To effectively exploit the memory over extended generation, we first adapt it to a pretrained generator, then jointly optimize the generator and memory using distribution matching distillation (DMD). Our proposed mixed long-horizon training combines real-video-prefix continuations with self-generated streaming rollouts to mitigate distribution drift. Experiments on short-video, long-video, and interactive generation demonstrate improved visual quality and consistency while maintaining bounded memory cost. Project page: https://stopaimme.github.io/Beyond-the-Window/

**Key findings**

- **Finding**: 单提示 30 s VBench-Long 总分 84.47，高于 Echo-Infinity 的 83.93 与 LongLive 的 83.33；5 s 总分 85.50、吞吐 17.63 FPS。
- **Inference**: 消融中去掉记忆适配仅 81.99、去掉混合长程 DMD 为 82.85，说明记忆必须先用对齐适配再长程蒸馏，才能被生成器真正利用。
- **Recommendation**: 想在有限 KV 预算下延长自回归视频时，可把循环记忆当外挂状态：先在短窗口做适配，再用真实视频前缀与自生成 rollout 的混合 DMD，抑制分布漂移。

**Key figures**

*Framework - We present BeST, which complements a bounded local KV cache with a recurrent state memory for long-horizon streaming video generation. It maintains consistent appearance and motion over long*

![Beyond-the-Window: Learning State Memory for Long-Horizo Streaming and Interactive Video Generation - framework](res/2612.25314_framework.png)

*Result - Overview. (a) A causal video DiT generates chunks sequentially. Its attention layers combine a bounded local KV cache, consisting of the initial sink and a recent window, with a recurrent st*

![Beyond-the-Window: Learning State Memory for Long-Horizo Streaming and Interactive Video Generation - result](res/2612.25314_result.png)

**Why this ranks #3**: 面向块因果自回归视频生成，用可联合联想更新的紧凑循环状态记忆补足有界 KV 窗口，并以分布匹配蒸馏联合优化生成器与记忆；VBench-Long 30 s 总分 84.47，5 s 总分 85.50、吞吐 17.63 FPS。

---

### 4. NanoRelive: Interactive Video Replay in Real Time

**arXiv**: [2612.27224](https://arxiv.org/abs/2612.27224) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, interactive-video-replay, gaussian-proxy, real-time-rendering, scene-tokens, Zhejiang Univ. | **Categories**: cs.CV | **Pages**: 26

**Authors**: Yue Chen; Xingyu Chen; Kaicheng Yu; Gerard Pons-Moll; Yuliang Xiu

**Affiliation**: Zhejiang Univ.; Westlake Univ.; Univ. of Tübingen, Tübingen AI Center; MPI; WMC

**Abstract**

> Interacting with a captured video requires faithful visual feedback as users change the camera, revisit moments, and edit objects. We present NanoRelive, a framework for real-time video replay across diverse real-world scenes. Our key insight is to store the world in an editable scene proxy and compact scene tokens, making high-fidelity replay a lightweight refinement task after each interaction. A shared scene builder predicts geometry, constructs a Gaussian proxy analytically, and aggregates source observations into compact scene tokens. These tokens provide global context in fewer tokens, while the rendered proxy guides one-step synthesis. Joint image and geometry supervision adapts the shared representation for generation while preserving geometric capabilities. Editing the Gaussian proxy provides object control through the same refinement interface. Across static and dynamic tasks, NanoRelive synthesizes novel views at 43 FPS, with 20.9x the rendering throughput and 43% less peak GPU memory than InSpatio 1.5.

**Key findings**

- **Finding**: NanoRelive 以 43 FPS 合成新视角，DISTS 0.139，峰值 GPU 显存 15.6 GiB；相对 InSpatio 1.5 吞吐提升 20.9 倍、感知距离低 24%、峰值显存少 43%。
- **Inference**: 把世界状态（高斯代理）与视觉合成解耦是同时获得相机、时间、物体控制与实时性的关键，因为一次交互只触发轻量细化。
- **Recommendation**: 做可交互视频重放时先存可编辑代理与少量全局 token，而不是逐帧特征；要改物体时直接编辑高斯代理并走同一细化接口，无需重训生成器。

**Key figures**

*Framework - Step into a captured video. NanoRelive turns real videos into playable worlds where users can move the camera, control time, and manipulate objects with high-fidelity, real-time visual feedb*

![NanoRelive: Interactive Video Replay in Real Time - framework](res/2612.27224_framework.png)

*Result - NanoRelive framework. A shared scene builder converts the input video into an editable proxy and compact scene tokens. Users control the camera, time, and objects through the proxy. The refi*

![NanoRelive: Interactive Video Replay in Real Time - result](res/2612.27224_result.png)

**Why this ranks #4**: 把一段真实视频存成可编辑高斯场景代理加紧凑 scene tokens，交互后的高保真重放只做一步轻量细化；静态与动态任务上以 43 FPS 合成新视角，DISTS 0.139、峰值显存 15.6 GiB，相对 InSpatio 1.5 吞吐 20.9 倍、显存省 43%。

---

### 5. Pixel Perceiver: Turning Latent Video Diffusion Transformers into Pixel-Space Generators

**arXiv**: [2612.32684](https://arxiv.org/abs/2612.32684) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, pixel-space-diffusion, video-dit, tokenization, autoencoder-free, Adobe Research | **Categories**: cs.CV | **Pages**: 25

**Authors**: Quan Dao; Mamshad Nayeem Rizve; Prem Seetharaman; Naji Khosravan

**Affiliation**: Adobe Research; Rutgers University

**Abstract**

> Video diffusion models generate in the latent space from a separately trained autoencoder. Therefore, their outputs can never be sharper than what autoencoder reconstructs. Although generating raw pixels removes this ceiling, pixel-space models learn semantics slowly and training pixel video from scratch is extremely expensive. We instead turn a pretrained latent video model into a pixel-space model, keeping its semantic and temporal knowledge while dropping the autoencoder. Our Pixel Perceiver replaces the autoencoder and patch embedding of any latent video diffusion transformer, compressing video patches across time into one order-invariant content token for persistent appearance and a few time-anchored motion tokens for temporal changes at each spatial position. It preserves the backbone's native token layout with a token count independent of video length. Fine-tuned from MiniMax-H3, our model achieves a competitive VBench score of 84.78, outperforming the encoder-free PixelUMM while matching the visual quality of its latent counterpart and improving prompt alignment. Project page: \href{https://quandao10.github.io/pixel-perceiver/}{quandao10.github.io/pixel-perceiver}

**Key findings**

- **Finding**: PPV-H3（35B）VBench 总分 84.78，高于无编码器的 PixelUMM 83.24、Wan2.2-T2V 84.23 及其潜空间对照 MiniMax-H3 84.45。
- **Inference**: 直接预测像素能突破自编码器重建上限，表 3 中 1–3 px 细线保留率 100% 对 VAE 的 77.4%，说明细粒度文字与符号受益最大。
- **Recommendation**: 把已有潜空间视频模型迁到像素空间时不要从零训练：保留 DiT 主干，用约 1.44B 参数的可学习 perceiver 替换 VAE，并沿用原 token 布局即可略超潜空间对照。

**Key figures**

*Framework - Pixel Perceiver Video. (a) A latent video DiT uses a pretrained 3D VAE to compress video before denoising in latent space. (b) Our Pixel Perceiver replaces the VAE and patch embedding, enabl*

![Pixel Perceiver: Turning Latent Video Diffusion Transformers into Pixel-Space Generators - framework](res/2612.32684_framework.png)

*Result - Qualitative comparison with MiniMax-H3. PPV-H3 (top) and its latent counterpart (bottom). Each example shows the first and last frames of a 5-second video, alongside a 3× crop or measured su*

![Pixel Perceiver: Turning Latent Video Diffusion Transformers into Pixel-Space Generators - result](res/2612.32684_result.png)

**Why this ranks #5**: 用 Pixel Perceiver 替换潜空间视频 DiT 的 VAE 与 patch embedding，把每个空间位置跨时间压成一个顺序无关内容 token 加少量时间锚定运动 token，token 数与视频长度无关；从 MiniMax-H3 微调后在 VBench 取得 84.78 总分。

---

### 6. CineDirector: Grounding Narrative Progression in Observation for Multi-Shot Video Generation

**arXiv**: [2612.33548](https://arxiv.org/abs/2612.33548) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, multi-shot-video-generation, agentic-framework, narrative-memory, benchmark, Shanghai Jiao Tong University | **Categories**: cs.AI, cs.CV | **Pages**: 28

**Authors**: Anqi Li; Junhao Du; Xinyuan Chen; Guo Lu

**Affiliation**: Shanghai Jiao Tong University; Shanghai Artificial Intelligence Laboratory

**Abstract**

> Multi-shot video generation increasingly aims to tell a story across shots like a film scene. Recent generators keep characters and environments recognizable across cuts, but a consistent narrative also requires events to occur in order and their resulting states to persist across shots. Existing systems follow the plan, so a partially rendered action counts as completed and a state a later shot breaks goes unnoticed. We present CineDirector, an agentic framework that, like a director reviewing each take, grounds narrative progression in observation: an event is completed only when the footage shows it. Only what a reviewer verifies in each clip enters a Narrative Memory, from which the rest of the scene is planned and its references drawn. Because a clip may show only part of an event, events, shots, and generation units are planned as separate layers, so a later unit finishes it. We build CineBench from film scenes cut mid-action, with shot-specified and narrative-driven tasks scored on event fidelity and state consistency. CineDirector surpasses the strongest baselines on both, raising state transition accuracy from 0.517 to 0.658 with a given shot list and event completion from 0.703 to 0.938 with self-designed shots, without sacrificing visual quality. Our results show the footage, not the plan, should drive the story.

**Key findings**

- **Finding**: 给定镜头列表任务上状态转移准确率从 0.517 提升到 0.658，叙事驱动任务上事件完成率从 0.703 提升到 0.938，且视觉质量与一致性不降。
- **Inference**: 现有系统按计划算完成，会漏掉未真正拍出的动作和被后续镜头破坏的状态，因此叙事进展必须由对生成片段的审片结果来判定。
- **Recommendation**: 实现多镜头叙事生成时引入评审器与可写记忆，并让未完成事件保持 pending、失败单元单独重生成，避免用删事件的方式逃避失败。

**Key figures**

*Framework - The farewell scene generated by four systems. The timeline on top lists the four story events the scene must contain, and each column shows the frames of every system at one event. ViMax nev*

![CineDirector: Grounding Narrative Progression in Observation for Multi-Shot Video Generation - framework](res/2612.33548_framework.png)

*Result - Overview of CineDirector. A planner, a video generator and a reviewer produce a scene unit by unit. Only accepted units are written to memory, and a rejected unit returns to planning without*

![CineDirector: Grounding Narrative Progression in Observation for Multi-Shot Video Generation - result](res/2612.33548_result.png)

**Why this ranks #6**: 把多镜头视频生成改成规划—生成—审片的 agentic 闭环：只有审片在片段里确认的事件与状态才写入 Narrative Memory，事件/镜头/生成单元分三层规划；CineBench 上状态转移准确率从 0.517 升到 0.658，事件完成率从 0.703 升到 0.938。

---

### 7. Motion Planning Before Pixel Synthesis in Image-to-Video Generation

**arXiv**: [2612.34189](https://arxiv.org/abs/2612.34189) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, physics-aware-video-generation, motion-planning, collision-reasoning, dataset, DeepDelta Lab | **Categories**: cs.CV | **Pages**: 18

**Authors**: Qingran Cai; Huaiyu Wu; Shaobo Cui

**Affiliation**: DeepDelta Lab, School of Artificial Intelligence, Shanghai Jiao Tong University

**Abstract**

> Video diffusion models can render strikingly realistic collisions yet send objects flying, make them vanish, or stop a collision chain early. Existing methods guide denoising with physical supervision or supply external motion controls. We identify motion-state leakage as a shortcut in standard diffusion training, which couples motion reasoning with pixel synthesis. At most noise levels, noisy target frames reveal which objects move, allowing the denoiser to recover part of the collision outcome without inferring it from the initial scene. Motivated by this finding, we present Augur, an image-to-video model that plans motion before it paints the pixels. Given the first frame and prompt, a physicist pass groups pixels into objects and predicts their motion, and a painter pass of the same model renders the video along that plan. To supply object-level physics supervision at scale and evaluate collisions beyond visual fidelity, we introduce ChainReaction-52K, with 52K videos of 13.7K simulated scenes spanning 420 mechanisms. Within the same mechanism, a small change in release height can determine whether a ball reaches the next object. Per-object 3D trajectories supervise the plan and let us score which objects move and in what direction. On held-out scenes, Augur achieves 18% to 54% higher direction-aware balanced accuracy than four physics-aware methods and standard fine-tuning. It scores 83.2% on Cosmos3-Edge and 84.7% on Wan2.2-TI2V-5B while maintaining comparable visual quality.

**Key findings**

- **Finding**: Augur 在留出场景上方向感知平衡准确率比四种物理感知方法与标准微调高 18% 到 54%，Cosmos3-Edge 得 83.2%、Wan2.2-TI2V-5B 得 84.7%。
- **Inference**: 标准扩散训练中带噪目标帧本身泄露了哪些物体在动，把运动推理与像素合成耦合在一起，是碰撞链预测失败的根本原因。
- **Recommendation**: 训练物理敏感的图像到视频模型时，把运动预测拆成独立计划任务并用逐物体 3D 轨迹监督；评估时用 ChainReaction-52K 的方向感知指标而不是只看视觉保真。

**Key figures**

*Framework - Physical failures and approaches to motion prediction. (a) Given the first frame, the base video model lets a ball fly off, makes objects vanish or brings in a hand to move them. (b) Blue ma*

![Motion Planning Before Pixel Synthesis in Image-to-Video Generation - framework](res/2612.34189_framework.png)

*Result - How a ChainReaction-52K video is made. (1) One of the 420 scene programs samples its parameters, here the release height h of ball A, the gap g between blocks B and C and the table’s rolling*

![Motion Planning Before Pixel Synthesis in Image-to-Video Generation - result](res/2612.34189_result.png)

**Why this ranks #7**: 指出扩散训练中的 motion-state leakage 捷径，让同一视频模型先用物理规划 pass 推断物体级运动计划、再由绘画 pass 依计划渲染；配套 ChainReaction-52K（52K 视频、13.7K 场景、420 种机构）上方向感知平衡准确率比四种物理感知方法高 18%–54%，Cosmos3-Edge 得 83.2%。

---

## AIGC 编辑（指令编辑 / 修补 / 个性化） · `aigc_editing` (1 papers)

1 篇（基准 5，缺 4 个名额；该方向 rel≥8 仅 1 篇、无 rel9 候选）。PointEdit 以稀疏控制点作编辑界面，每个点作为独立 token 经扩散 transformer 的旋转位置编码定位到自身坐标，支持插入、移除与搬移等通用编辑，并释出两个基准；但整体供给过薄，按「薄 direction 让出而不是被填充」只留这 1 篇。

### 8. PointEdit: Precise and Intuitive Image Editing with Sparse Control Points

**arXiv**: [2612.35856](https://arxiv.org/abs/2612.35856) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-3D, point-based-editing, sparse-control, diffusion-transformer, synthetic-training-data, University of California | **Categories**: cs.CV | **Pages**: 57

**Authors**: Yuhan Wang; Zhiqin Chen; Zhen Chen; Siddhartha Chaudhuri; Mike Roberts; Matthew Fisher; Yiran Xu; Yuqian Zhou; Zhe Lin; Yuyin Zhou; Soo Ye Kim

**Affiliation**: University of California, Santa Cruz; Adobe Research

**Abstract**

> Modern generative image editors typically edit an input image based on a text instruction, sometimes with additional controls such as masks. However, precise object manipulation remains challenging as such inputs lack sufficient spatial information on how the edit should be performed. Sparse points offer an intuitive way for users to specify an edit yet carry precise spatial information, making them a natural interface for general-purpose editing. Nevertheless, due to the lack of training data with explicit point correspondences, existing drag-based editing methods learn from point tracks in videos or from renderings of moving object parts and thus cannot handle common edits such as object insertion. In this paper, we present PointEdit, an image editing model controlled by sparse points, where each point is a token placed at its own coordinates by the rotary position embedding of a diffusion transformer. To address the data gap, we train PointEdit on synthetic renderings, where exact correspondences are known for surface points visible in both views. Leveraging a pretrained editor's strong generative prior, we show that synthetic data alone suffice to learn precise point-based editing capabilities. PointEdit supports a wide range of edits, including object movement, rotation, scaling, articulation, removal, and insertion. To enable a systematic evaluation, we introduce two benchmarks, PointEdit-Render and PointEdit-Real. Our experiments show that edit precision improves substantially from the FLUX.2 backbone, while outperforming general-purpose commercial baselines.

**Key findings**

- **Finding**: VLM 判分的编辑精度把 FLUX.2 [klein] 4B 从最高 2.67 提升到 8.10、FLUX.3 [klein] 从 7.87 提升到 8.64，并在 18 个公开编辑基准的多数上优于相关方法。
- **Inference**: 缺少显式点对应的数据缺口可由合成渲染填补，因为预训练编辑器已有强生成先验，合成数据足以学出精确的点控制能力。
- **Recommendation**: 需要精确摆位或旋转物体时用点对接口而非纯文本或掩码；评测应同时覆盖 PointEdit-Render 与手工标注的 PointEdit-Real 两类基准。

**Key figures**

*Framework - Results of PointEdit. PointEdit is able to perform various image editing tasks based on source and target input points. Such sparse control points offer an intuitive way to precisely control*

![PointEdit: Precise and Intuitive Image Editing with Sparse Control Points - framework](res/2612.35856_framework.png)

*Result - PointEdit framework. Top: three point pairs specify the source (dot) and target (ring) keypoints from a reference image R to a scene image I, and PointEdit inserts the cat so that each source*

![PointEdit: Precise and Intuitive Image Editing with Sparse Control Points - result](res/2612.35856_result.png)

**Why this ranks #8**: 把稀疏控制点当作放在各自坐标位置的 token（借扩散 Transformer 的旋转位置编码），在 FLUX.2 [klein] 4B 上加小掩码分支训练，仅靠渲染合成数据的精确对应即可支持移动、旋转、缩放、关节、删除与插入；VLM 判分编辑精度从 2.67 升到 8.10。

---

## 3D 重建（NeRF / 3DGS / 深度 / 占据） · `recon_3d` (9 papers)

9 篇超基准 7 个名额，含 1 篇 rel9。InstantGS 重设计密度控制与 GPU 执行，单卡 RTX 5090 训练 0.31–0.60 秒、比原版快 960–2900 倍；Neuro4D 首次单阶段前馈融合事件体素与 RGB 做 4D 重建，快速运动下阈值精度升 10.11%；AutoCOLMAP 用 LLM agent 调 COLMAP 约 100 个参数，注册 >91% 帧；MoMo 以 8.1 与 6.0 个运动基匹配 SoM 的 10 个基；RayLift 打破 lift-splat 的 rank-1 约束，Occ3D-nuScenes 达 45.4 RayIoU；OrDepth 用 existence head 显式建模层数，透明表面后层深度升 8.1 点、层数预测命中 91.6%；PriorGuard-GS 稀疏视图 PSNR 最高提 5.38 dB；VGGT-Confluence 用 frame sink 做跨窗口通信，ScanNet-50 ATE 0.131 m；CARE3R 内窥镜前馈重建接触 AUC 0.949。

### 9. InstantGS: Redesigning 3D Gaussian Splatting for Subsecond Training

**arXiv**: [2612.29510](https://arxiv.org/abs/2612.29510) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, gaussian-splatting, fast-training, density-control, gpu-systems, Seoul National University | **Categories**: cs.CV, cs.GR | **Pages**: 14

**Authors**: Jongyoon Kim; Jungdam Won

**Affiliation**: Seoul National University

**Abstract**

> 3D Gaussian Splatting (3DGS) renders photorealistic scenes in real time, yet per-scene training remains a bottleneck for interactive reconstruction. We present InstantGS, a system that enables subsecond training without pretrained reconstruction models through a coordinated redesign of 3DGS optimization and GPU execution. We introduce evidence-guided density control, which selectively creates and prunes Gaussians using statistics accumulated during training, reducing the number of Gaussians rendered and updated without additional rendering. Complementary systems optimizations reduce synchronization, memory traffic, and redundant computation throughout the training pipeline, while efficient multi-view rasterization enables larger batches and fewer optimization iterations. On a single RTX 5090 GPU, our method achieves average training times of 0.31-0.60 seconds across three standard benchmarks, providing a 960-2900$\times$ speedup over the original 3DGS and 49-66$\times$ over LiteGS at comparable rendering quality. InstantGS also accelerates online reconstruction of static scenes and enables real-time streaming 4D reconstruction of dynamic scenes.

**Key findings**

- **Finding**: 单张 RTX 5090 上三基准平均训练 0.31–0.60 秒：Mip-NeRF360 0.60 秒/PSNR 27.32，Tanks&Temples 0.53 秒/23.58，Deep Blending 0.31 秒/30.22。
- **Inference**: 亚秒训练不只靠更快的单点光栅化，逐项消融中仅加多视角光栅化与 loss 一步就把三基准从 7.65/21.2/6.10 秒降到 1.78/3.53/1.13 秒，说明同步与冗余计算才是主要瓶颈。
- **Recommendation**: 目标是交互式在线重建时，优先采用其密度控制与批量多视角光栅化设置而非前馈重建模型；论文还报告可衔接静态在线重建与实时流式 4D 重建。

**Key figures**

*Framework - InstantGS trains the scene in under a second. All methods are trained on the Deep Blending playroom scene for the same duration: 0.28 seconds, the time InstantGS takes to finish. Total train*

![InstantGS: Redesigning 3D Gaussian Splatting for Subsecond Training - framework](res/2612.29510_framework.png)

*Result - Timeline of one training iteration. SAD-GS and InstantGS process the same two-view batch of the bonsai scene. SAD-GS repeats the forward and backward passes for each view, whereas InstantGS*

![InstantGS: Redesigning 3D Gaussian Splatting for Subsecond Training - result](res/2612.29510_result.png)

**Why this ranks #9**: 用训练统计驱动的 evidence-guided density control 加整套 GPU 执行优化（减同步、减内存流量、多视角光栅化），在无预训练模型下把单场景训练压到亚秒：单张 RTX 5090 上三个标准基准平均 0.31–0.60 秒，比原始 3DGS 快 960–2900 倍、比 LiteGS 快 49–66 倍。

---

### 10. Neuro4D: Neuromorphic Event-Guided Feed-Forward Dense 4D Reconstruction from RGB Videos

**arXiv**: [2612.36604](https://arxiv.org/abs/2612.36604) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, 4d-reconstruction, event-camera, feed-forward, neuromorphic, Singapore-MIT Alliance for Research & | **Categories**: cs.CV | **Pages**: 11

**Authors**: Dulanga Weerakoon; Kaichen Zhou; Darshana Rathnayake; Hemanth Sabbella; Do Van Minh; Alok Prakash; Fangneng Zhan; Mengyu Wang; Paul Pu Liang; Sanjay E. Sarma; Archan Misra

**Affiliation**: Singapore-MIT Alliance for Research & Technology Centre; Massachusetts Institute of Technology; Singapore Management University; The Hong Kong University of Science and Technology; Harvard University

**Abstract**

> Reconstructing dynamic 3D scenes over time (4D reconstruction) from a single moving camera is important for robotics and AR/VR. However, existing RGB-only feed-forward methods are vulnerable to motion blur and temporal aliasing under rapid camera or object motion. Event cameras asynchronously capture per-pixel brightness changes at microsecond resolution, providing complementary temporal information between RGB frames. We introduce Neuro4D, the first single-stage feed-forward 4D reconstruction pipeline that fuses events and RGB images. Neuro4D pairs event voxels at fine-grained reconstruction time steps with the most recently captured RGB frame and fuses their features through a learned RGB-staleness conditioning. Using five benchmark datasets, we evaluate Neuro4D under three challenging conditions for RGB-based 4D reconstruction: fast object motion, low illumination, and temporal aliasing. Neuro4D improves threshold accuracy over the state-of-the-art by 10.11% on fastmotion sequences, 23.27% under temporal aliasing with eightfold RGB subsampling, and 1.53-4.66% across low-light sequences.

**Key findings**

- **Finding**: 在 EVIMO 快速运动子集上 δ<1.25 阈值精度从 PAGE-4D 的 0.653 升到 0.719（相对 +10.11%）；时间混叠加八倍 RGB 下采样时提升 23.27%，低光为 1.53–4.66%。
- **Inference**: RGB 方法在运动模糊与时序混叠上的失败源于模态单一，事件相机微秒级异步测量补上了帧间缺失的时间信息，因此收益集中在高速与低光场景。
- **Recommendation**: 想在快速运动或低光下单目做 4D 重建，可只训练事件分支与融合适配器而冻结 RGB 编码器；五个合成事件数据集可用 v2e 从已有 RGB 视频自动生成。

**Key figures**

*Framework - Dense 4D reconstruction from sparse RGB and events. Neuro4D combines temporally sparse RGB observations (top) with event measurements, represented as voxel grids (mid- dle), to reconstruct s*

![Neuro4D: Neuromorphic Event-Guided Feed-Forward Dense 4D Reconstruction from RGB Videos - framework](res/2612.36604_framework.png)

*Result - Overview of Neuro4D. (a) A frozen PAGE-4D RGB encoder processes the latest available image, while a recurrent event encoder provides features at every reconstruction time step. Event feature*

![Neuro4D: Neuromorphic Event-Guided Feed-Forward Dense 4D Reconstruction from RGB Videos - result](res/2612.36604_result.png)

**Why this ranks #10**: 首个单阶段前馈的事件加 RGB 4D 重建管线：五箱事件体素与最近 RGB 帧配对，经学到的 RGB-staleness 条件融合进冻结 PAGE-4D 编码器的十一个残差适配器；快速运动下阈值精度 0.653 升到 0.719（相对 +10.11%），八倍 RGB 下采样时提升 23.27%。

---

### 11. AutoCOLMAP: An Agentic Harness for Tuning SfM in 3D Gaussian Splatting

**arXiv**: [2612.25372](https://arxiv.org/abs/2612.25372) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, structure-from-motion, agentic-optimization, camera-pose, 3d-gaussian-splatting, Purdue University | **Categories**: cs.CV | **Pages**: 18

**Authors**: Hairong Yin; Srujan Deolasee; Jonathan Huang; Raymond A. Yeh

**Affiliation**: Purdue University; General Robotics

**Abstract**

> 3D Gaussian Splatting (3DGS) relies on Structure from Motion (SfM), typically COLMAP, to estimate camera poses. COLMAP has $\approx$100 parameters for feature extraction, matching, and incremental mapping. 3DGS pipelines rarely tune these parameters, and instead rely on default configurations or poses from the dataset/device when available. In this work, we introduce AutoCOLMAP, an agentic harness that automatically tunes COLMAP for each capture. The harness first diagnoses the capture by measuring image statistics and inspecting the capture's metadata. This diagnosis is then used to set an initial configuration and a search space. An LLM agent then explores this space, scoring each candidate configuration by training a short 3DGS run and evaluating it on held-out views. Empirically, on handheld mobile captures, e.g., ARKitScenes, ScanNet++, and MuSHRoom, AutoCOLMAP registers over 91% of frames and yields the best rendering quality among all COLMAP baselines across five 3DGS-based backbones.

**Key findings**

- **Finding**: 在 ARKitScenes、ScanNet++、MuSHRoom 手持采集上 AutoCOLMAP 配准超过 91% 帧，相对设备位姿提升 0.6–3.5 dB；ScanNet++ 上为 3.2–3.5 dB，而仅换骨干最多只有 0.84 dB。
- **Inference**: 与其反复更换 3DGS 骨干，不如先把相机位姿调对；默认 COLMAP 与朴素贝叶斯搜索会因不收敛而只配准少量帧。
- **Recommendation**: 面对非标准手持采集先跑其诊断式调参，把搜索限制在十余个特征/匹配/建图参数，并以短训练加留出视角打分作为代理目标。

**Key figures**

*Result - Overview of AutoCOLMAP. (a) Stage 1: Capture diagnosis and initialization. AutoCOLMAP diagnoses the input images I based on image statistics, capture metadata, and SfM statistics from short*

![AutoCOLMAP: An Agentic Harness for Tuning SfM in 3D Gaussian Splatting - result](res/2612.25372_result.png)

**Why this ranks #11**: 针对 COLMAP 约 100 个参数，把逐次采集的 SfM 调参做成先诊断后搜索：由图像统计与元数据定出初始配置和至多 14 个参数的搜索空间，再由 LLM agent 用短 3DGS 训练在留出视角上打分；手持采集上配准超过 91% 帧，PSNR 比设备位姿高 0.6–3.5 dB。

---

### 12. MoMo: Incremental Motion Modeling for Efficient Monocular 4D Gaussian Reconstruction

**arXiv**: [2612.25425](https://arxiv.org/abs/2612.25425) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, 4d-gaussian-reconstruction, motion-bases, monocular-video, overfitting-analysis, University of Toronto | **Categories**: cs.CV | **Pages**: 14

**Authors**: Yunze Wei; Lily Goli; Alec Jacobson

**Affiliation**: University of Toronto

**Abstract**

> 4D reconstruction from a single casual video is highly underconstrained. One of the competitive directions for solving monocular dynamic reconstruction remains the low-rank motion model, popularized by Shape of Motion (SoM). In SoM, the movement of every Gaussian is modelled as a blend of a small set of shared rigid motion bases, which regularizes the reconstruction and keeps it compact. We analyze the behaviour of the motion bases over two monocular reconstruction benchmarks and find that SoM's basis optimization leads to overfitting the training views after a mere three to five bases, and that additional bases do not accurately reflect the rigid body motion in the scenes. To solve these problems, we propose MoMo, a progressive bases optimization scheme that starts with only one prominent motion per scene and adds a basis only where the remaining track residual is high, optimizing the number of bases for each scene individually. MoMo matches SoM's novel-view quality on the DyCheck and NVIDIA datasets with fewer bases, 8.1 and 6.0 on average instead of 10, and fewer motion parameters, and it assigns its bases to the moving parts of the scene.

**Key findings**

- **Finding**: MoMo 在 DyCheck 上平均选 8.1 个基（范围 5 到 10）、NVIDIA 上 6.0 个（范围 4 到 8），而 SoM 默认固定 10 个，新视角合成分数持平且运动参数更少。
- **Inference**: SoM 的运动基正则只在极少数基时有效，多余基不对应真实刚体运动，反而在远离训练相机位置的新视角上产生严重视觉畸变。
- **Recommendation**: 做单目 4DGS 时不要固定运动基数量，应按残差阈值逐基增广（τ=0.05 时给出 6.0 与 8.1 的结果），并检查每个基是否落在真正运动的部件上。

**Key figures**

*Framework - Our method, MoMo, grows motion bases of a scene one by one, only where the remaining track residual is high, to produce an efficient and regularized motion representation for 4DGS reconstruc*

![MoMo: Incremental Motion Modeling for Efficient Monocular 4D Gaussian Reconstruction - framework](res/2612.25425_framework.png)

*Result - A synthetic pinwheel whose motion is composed of a main rotation and a flapping of the blades along the axial direction. Our blending weights show that the weights for rotation cluster near*

![MoMo: Incremental Motion Modeling for Efficient Monocular 4D Gaussian Reconstruction - result](res/2612.25425_result.png)

**Why this ranks #12**: 分析 Shape of Motion 的低秩运动基发现仅 3 到 5 个基就开始过拟合训练视角，于是改为渐进增量建基：从 1 个主运动开始，只在轨迹残差高处加基；DyCheck 与 NVIDIA 上平均只需 8.1 与 6.0 个基（SoM 固定 10 个）即持平新视角质量。

---

### 13. RayLift: Beyond Rank-One Lifting for 3D Occupancy Prediction

**arXiv**: [2612.26376](https://arxiv.org/abs/2612.26376) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, 3d-occupancy-prediction, feature-lifting, optimal-transport, autonomous-driving, Seoul National University | **Categories**: cs.CV, cs.LG, cs.RO | **Pages**: 25

**Authors**: Hongjung Lee; Jaewon Lee; Jihong Park; Jeongwoo Oh; Songhwai Oh

**Affiliation**: Seoul National University; Hanyang University; Sequor Robotics

**Abstract**

> Camera-based 3D semantic occupancy prediction requires inferring geometry and semantics behind visible surfaces, where foreground and occluded objects may belong to different classes along the same camera ray. Standard Lift-Splat-Shoot lifts 2D image features into 3D by assigning scalar-weighted copies along each ray, yielding a per-ray representation of rank at most one. Our analysis shows that, if scalar weighting alone provides insufficient feature separation across depths, the model requires additional variation from surrounding rays to confidently distinguish different semantic classes. We introduce RayLift, which relaxes the rank-one restriction by learning multiple feature heads per ray and using geometry-conditioned optimal transport routing to form depth-dependent feature mixtures before voxel aggregation. Near-to-far spatial propagation and visibility-conditioned temporal fusion additionally support occupancy inference in occluded regions. Experiments on Occ3D-nuScenes, SurroundOcc, and Occ3D-Waymo demonstrate consistent improvements. Notably, RayLift achieves 45.4 RayIoU on Occ3D-nuScenes and 36.6 mIoU on Occ3D-Waymo, exceeding ALOcc by 1.7 and 6.5 points, respectively.

**Key findings**

- **Finding**: RayLift 在 Occ3D-nuScenes 达 45.4 RayIoU（ALOcc 43.7，+1.7），在 Occ3D-Waymo 达 36.6 mIoU（超 ALOcc 6.5 点），三个基准一致提升。
- **Inference**: 标量射线权重无法在深度上分离前景与被遮挡物体，必须借助周围射线的特征变化和多特征头混合才能满足分类间隔条件。
- **Recommendation**: 复用时保持 R50 704×256 设置即可对比；关键组件为几何条件 OT 路由、近到远空间传播与可见性条件时序融合，建议分别消融。

**Key figures**

*Framework - Beyond rank-one lifting under partial occlusion. Standard Lift-Splat-Shoot (LSS) assigns scaled copies of one image feature along each ray, producing a per-ray feature matrix of rank at most*

![RayLift: Beyond Rank-One Lifting for 3D Occupancy Prediction - framework](res/2612.26376_framework.png)

*Result - Overview of RayLift. (a) Geometry-conditioned optimal-transport routing combines multiple feature heads into depth-dependent feature mixtures before splatting. (b) Causal ray-radial convolut*

![RayLift: Beyond Rank-One Lifting for 3D Occupancy Prediction - result](res/2612.26376_result.png)

**Why this ranks #13**: 指出 Lift-Splat-Shoot 的标量加权抬升只给出每条射线秩至多为 1 的表示，难以区分同一射线上前后景语义；改为每条射线学多个特征头并用几何条件最优传输路由形成深度相关混合；Occ3D-nuScenes 45.4 RayIoU、Occ3D-Waymo 36.6 mIoU，分超 ALOcc 1.7 与 6.5 点。

---

### 14. Seeing Through in Order: Multi-Layer Depth Estimation with Explicit Layer Existence and Raw-Depth Supervision

**arXiv**: [2612.32322](https://arxiv.org/abs/2612.32322) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, multi-layer-depth, transparent-surface, existence-head, raw-depth-supervision, Hohai University | **Categories**: cs.CV | **Pages**: 10

**Authors**: Zihao Wang; Chuanyi Zhang; Wenxin Fang; Junming Zhang

**Affiliation**: Hohai University

**Abstract**

> Multi-layer depth estimation predicts the depth of every layer along a camera ray, such as a glass surface and the scene behind it. Existing single-image methods for transparent surfaces predict a fixed number of depth maps, so the number of layers is not modeled. They are also trained on synthetic data alone, so the layers behind a transparent surface receive no supervision from real images. To address these limitations, we propose Ordered Depth (OrDepth), a formulation with explicit layer existence that assigns the k-th output to the k-th nearest layer. OrDepth sorts the predicted depths, matches them to the ground-truth layers by rank, and adds an existence head that predicts whether each layer exists. Because every output is either a specific layer or absent, the number of layers is given by the existence head and no longer by a fixed number of depth maps. Since the second output is the second layer, OrDepth adds raw-depth supervision on real images, where an RGB-D sensor measures the surface behind a transparent object without extra annotation. To the best of our knowledge, OrDepth is the first multi-layer depth estimation method that uses raw sensor depth to supervise the layer behind a transparent surface. OrDepth achieves higher overall accuracy than published methods on the LayeredDepth test set. Specifically, the gains reach 8.1 points on the layers behind a transparent surface. Furthermore, OrDepth predicts the correct number of layers at 91.6% of synthetic validation pixels, compared with 2.4% for a method that predicts a fixed number of depth maps. Ablation studies show that raw-depth supervision reduces the second-layer error on unseen real objects by 20%.

**Key findings**

- **Finding**: OrDepth 在合成验证像素上预测正确层数的比例达 91.6%，固定层数方法 SeeGroup 仅 2.4%；假元组判别正确率 91.1%，而 SeeGroup 为零。
- **Inference**: 用真实 RGB-D 传感器的原始深度去监督排序后的第二层，可让透明物体背面获得真实监督，在未见真实物体上把第二层误差降低 20%。
- **Recommendation**: 做透明或反射表面的多层深度时显式建模层存在性，且该 existence head 仅 1×1；辅助头可按层号挂载，便于复用已有单目深度编码器。

**Key figures**

*Framework - How many layers does a camera ray meet? Two LayeredDepth validation images with SeeGroup [33] and our final model. Middle: number of predicted layers per pixel, in color over the gray image.*

![Seeing Through in Order: Multi-Layer Depth Estimation with Explicit Layer Existence and Raw-Depth Supervision - framework](res/2612.32322_framework.png)

*Result - Overview of OrDepth. (a) Depth model. The released encoder and the first step are frozen, and steps 2 to 4 share one trained decoder. The outputs are sorted by depth, kept where the existenc*

![Seeing Through in Order: Multi-Layer Depth Estimation with Explicit Layer Existence and Raw-Depth Supervision - result](res/2612.32322_result.png)

**Why this ranks #14**: 把多层深度改为定序形式：第 k 个输出对应第 k 近的层，只加一个 1×1 existence head 预测该层是否存在，层数不再由固定输出数决定；LayeredDepth 测试集整体 79.2 优于 SeeGroup 73.9，透明面后层提升 8.1 点，层数正确率 91.6%。

---

### 15. PriorGuard-GS: Continuous Prior Guidance for Sparse-View Reconstruction

**arXiv**: [2612.34582](https://arxiv.org/abs/2612.34582) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, sparse-view-reconstruction, feed-forward-prior, gaussian-splatting, post-optimization, Shanghai Jiao Tong University | **Categories**: cs.CV | **Pages**: 18

**Authors**: Bate Li; Houqiang Zhong; Tianchi Zhu; Zhengxue Cheng; Li Song; Wenjun Zhang

**Affiliation**: Shanghai Jiao Tong University

**Abstract**

> Feed-forward Gaussian models reconstruct a 3D scene from a few photographs in one pass, but post-optimizing with sparse inputs leads to overfitting, because the learned prior is used only once at initialization. We present PriorGuard-GS (PGGS), a plug-and-play post-processing module that keeps the pretrained prior in the loop throughout optimization and adapts it to a new scene without retraining. Prior-Guided Geometry Adaptation updates the scene features with a shared geometry-focused low-rank transformation, and re-decodes them with the frozen pretrained decoder, so the prior shapes the geometry throughout optimization and the refined geometry remains an output of the pretrained decoder. Prior-Conditioned Compensation attaches separate rendering Gaussians to the decoded prior primitives, corrects their local geometry, decouples appearance from the prior, and adapts the scene capacity, so scene-specific detail is no longer bound to the pretrained feature layout. PGGS delivers large gains across different feed-forward models, improving PSNR over feed-forward prediction by up to 5.38 dB. On a new split with widely separated inputs, it improves over direct optimization by up to 1.29 dB, for every model and input view count, and exceeds the best of 6 optimization-based sparse-view 3DGS methods by up to 2.84 dB. It also attains the best SSIM and LPIPS on LLFF. In our experiments, PGGS plugs into 6 feed-forward models of different architectures and input types without retraining, including 2 for unposed inputs.

**Key findings**

- **Finding**: PGGS 相对前馈预测提升 PSNR 1.18–5.38 dB、相对直接优化提升 0.20–1.29 dB；最强集成比 6 种优化式稀疏视角 3DGS 的最好者高 1.06–2.84 dB。
- **Inference**: 先验只做一次初始化就丢弃会放任过拟合，而让冻结解码器在优化全程持续约束几何，可在不重训的情况下泛化到新场景。
- **Recommendation**: 已有前馈高斯模型可直接把 PGGS 当后处理挂件（论文在 6 个不同架构模型上验证，含 2 个无位姿输入）；输入视角稀疏时应把直接优化作为必比基线。

**Key figures**

*Framework - Continuous prior guidance improves novel views. (a) DepthSplat prediction and PGGS on stump from 6 inputs. (b) MSE on 6 input and 5 novel views; thin dashed lines mark initialization, number*

![PriorGuard-GS: Continuous Prior Guidance for Sparse-View Reconstruction - framework](res/2612.34582_framework.png)

*Result - Input-view separation. Top: 4-input stump and 3-input LLFF fern. Bottom: pairwise optical-axis angles and depth-normalized camera distances; dots/bars show scenes/means. Subject depth is the*

![PriorGuard-GS: Continuous Prior Guidance for Sparse-View Reconstruction - result](res/2612.34582_result.png)

**Why this ranks #15**: 指出前馈高斯模型只在初始化用一次先验、稀疏输入后优化会过拟合，于是把冻结先验留在优化环内：共享低秩几何变换更新场景特征并重新解码，再挂独立渲染高斯做补偿；32 场景新划分上 PSNR 比前馈预测最高 +5.38 dB，比最优稀疏视角 3DGS 方法最高 +2.84 dB。

---

### 16. VGGT-Confluence: Frame Sinks as Bridges for Consistent Long-Sequence 3D Reconstruction

**arXiv**: [2612.36944](https://arxiv.org/abs/2612.36944) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, long-sequence-reconstruction, frame-sinks, training-free, cross-window-attention, Zhejiang University | **Categories**: cs.CV | **Pages**: 17

**Authors**: Heyue Qian; Jinhao You; Zhenze Wang; Zhuohang Lyu; Junwei Li

**Affiliation**: Zhejiang University; University of Pennsylvania; Beihang University

**Abstract**

> Feed-forward 3D reconstruction models such as Visual Geometry Grounded Transformer (VGGT) jointly estimate camera poses and scene geometry from multiple images. However, scaling these models to long sequences is hindered by costly dense cross-frame attention, long-range geometric inconsistencies, and scale drift. Our analysis of VGGT reveals frame sinks: reference-frame Camera and Register tokens receive particularly high cross-frame attention per token, with substantial variation across attention heads. Motivated by these observations, we introduce VGGT-Confluence, a training-free framework that uses these reference tokens to guide selective cross-window communication. For each window at each global attention layer, our method selects complementary support windows and adaptively controls each head's access to remote reference and Patch tokens. We further construct a hierarchy of reference reconstructions from sparsely sampled frames to constrain relative window scales over progressively longer temporal spans. Across indoor and driving benchmarks, VGGT-Confluence achieves state-of-the-art results on key long-sequence tracking and reconstruction metrics, including an average ATE RMSE of 15.891 m on KITTI Odometry and an ATE of 0.131 m with a Chamfer distance of 0.373 m on 1,000-frame ScanNet-50. On the first 1,000 frames of three KITTI sequences, it reduces runtime by 21.6% relative to VGGT-Long and peak GPU memory by 66.2% relative to VGGT*. Code will be made publicly available.

**Key findings**

- **Finding**: KITTI Odometry 上 Ours-W24 平均 ATE 15.891 m，相对 VGGT-Long 降 42.9%，三种窗口配置在 11 条序列中的 10 条取得最低 ATE；Virtual KITTI 平均 ATE 1.276 m。
- **Inference**: 稠密跨帧注意力既昂贵又带来长程几何不一致，只要用参考 token 承载窗口间对应，就能在压缩通信量的同时保持一致性。
- **Recommendation**: 把前馈 3D 重建模型拉长到上千帧时，先检查是否存在帧级注意力汇，再用跨窗口选择性通信加层级尺度协调；配置先从窗口 24 试起，峰值显存降 66.2%。

**Key figures**

*Framework - Qualitative and quantitative comparison on long-context reconstruction. The left and center panels show representative reconstructions across scenes and sequences. The right panel compares t*

![VGGT-Confluence: Frame Sinks as Bridges for Consistent Long-Sequence 3D Reconstruction - framework](res/2612.36944_framework.png)

*Result - Overview of VGGT-Confluence. (a) A long sequence is organized into overlapping windows and processed by frozen VGGT with selective communication across windows. The resulting predictions are*

![VGGT-Confluence: Frame Sinks as Bridges for Consistent Long-Sequence 3D Reconstruction - result](res/2612.36944_result.png)

**Why this ranks #16**: 分析 VGGT 发现参考帧的 Camera 与 Register token 构成跨帧注意力汇且逐头差异大，于是以免训练方式用它们做窗口间选择性通信、自适应控制各头访问远程 token，再用稀疏参考重建层级约束窗口尺度；KITTI Odometry 平均 ATE 15.891 m。

---

### 17. CARE3R: Contact-Aware Feed-Forward 3D Reconstruction for Surgical Endoscopy

**arXiv**: [2612.37408](https://arxiv.org/abs/2612.37408) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, surgical-endoscopy, contact-aware-supervision, feed-forward-reconstruction, multimodal-dataset, Chinese University of Hong Kong | **Categories**: cs.AI, cs.CV | **Pages**: 28

**Authors**: Beilei Cui; Yiming Huang; Zhiwei Fang; Zhiqing Tang; Mingwu Su; Huxin Gao; Guankun Wang; Changjing Liu; Liangjing Shao; Long Bai; Hongliang Ren

**Affiliation**: The Chinese University of Hong Kong; Shenzhen Loop Area Institute

**Abstract**

> Three-dimensional reconstruction from endoscopic video supports surgical planning, intraoperative navigation, augmented visualization, and robotic assistance. Yet a reconstruction can be accurate pixel by pixel and still place the instrument tip at the wrong distance from the tissue. Three variants trained with different forms of instrument supervision have nearly identical depth, pose, and reconstruction scores, including similar tissue depth errors on the stereo validation clips. Yet their contact AUCs range from 0.86 to 0.95. Fine-tuning the prediction heads of Depth Anything 3 reduces its C3VD depth error sevenfold, with contact AUC increasing by only 2.6 percentage points, from 79.7% to 82.3%. To study this discrepancy, we first introduce ESD-CONTACT, a multimodal dataset of ex-vivo endoscopic submucosal dissection (ESD) with synchronized endoscopic and side views, verified contact and hover labels, and resistance recordings for a subset of clips. The benchmark evaluates contact discrimination from geometry reconstructed using monocular RGB. We then propose Contact-Aware Supervision (CAS), which uses a stereo depth profile to supervise blade shape and a triangle construction based on the side view to supervise perpendicular tip clearance. Trained with CAS on public and in-house data, CARE3R predicts metric-scale depth, pointmaps, camera poses, and instrument segmentation in one feed-forward pass. On the ESD-CONTACT validation clips, CARE3R achieves a mean contact AUC of 0.949, compared with 0.875 for the strongest of eight baselines, while remaining competitive on conventional depth, pose, reconstruction, and segmentation benchmarks. The project page is available at https://beileicui.github.io/CARE3R/.

**Key findings**

- **Finding**: 2,115 帧共同立体上 CARE3R 接触 AUC 0.949，无 C/H 变体 0.923，最强基线 Pi3 0.875、VGGT-Ω 0.831；三种监督变体几何误差几乎一致而 AUC 跨 0.86 到 0.95。
- **Inference**: 常规深度、位姿与重建指标测不出悬停刀尖被重建到贴近组织这类错误，必须靠专门的接触监督与基准才能暴露。
- **Recommendation**: 做内镜或手术 3D 重建时不要只报 AbsRel 与重建精度，先在 ESD-CONTACT 上报 contact AUC；微调 Depth Anything 3 可把 C3VD 深度误差降七倍但 AUC 仅 79.7% 到 82.3%，说明几何指标不够。

**Key figures**

*Framework - CARE3R overview. Top. The schematic reconstructions illustrate how a small error in tip depth can make a hovering knife appear to touch the tissue. The synchronized side view reveals the gap*

![CARE3R: Contact-Aware Feed-Forward 3D Reconstruction for Surgical Endoscopy - framework](res/2612.37408_framework.png)

*Result - ESD-Contact dataset and benchmark. (a) Multimodal acquisition combines synchro- nized stereo and side-view imaging with resistance sensing on instrumented clips. (b) The process- ing pipelin*

![CARE3R: Contact-Aware Feed-Forward 3D Reconstruction for Surgical Endoscopy - result](res/2612.37408_result.png)

**Why this ranks #17**: 指出内镜重建中几何指标几乎相同、接触判别却相差很多（三种变体 AUC 0.86–0.95），提出 ESD-CONTACT 基准与 Contact-Aware Supervision：用立体深度剖面监督刀片形状、用侧视三角构造监督垂直间隙；验证片段平均接触 AUC 0.949，最强 8 个基线为 0.875。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- aigc_3d axis final count: 17
- Wild-cards in this axis: 0
- Figure assets: 2026-12-23/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-23_aigc_3d_entry.md`.
