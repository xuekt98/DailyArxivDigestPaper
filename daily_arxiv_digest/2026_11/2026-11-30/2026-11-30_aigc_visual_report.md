# Mine Arxiv Daily Digest - 2026-11-30 (AIGC 视觉生成与编辑 Axis, 18 papers)

**Generated**: 2026-12-01 18:41 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-11-26,2026-11-27 (announced 2026-11-30 01:00 UTC)

**Batch window**: 2026-11-25T19:00:00Z .. 2026-11-27T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: aigc_visual (18 papers, base 15, cap 20)

**Directions**: aigc_generation (10), aigc_editing (5), aigc_rl (3)

**Selection**: 18 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 图像 / 视频 / 3D / 4D 内容的生成与编辑，以及面向视觉生成的 RL / 偏好优化与奖励模型

**Wild-card**: 0 篇 —— aigc_generation 150 篇、aigc_editing 64 篇、aigc_rl 14 篇够格候选都远超本轴 18 个席位，名额全部由同轴内更靠前的论文占满，未启用任何补位名额。

本轴 18 篇超基准 3 个名额，压力集中在 aigc_generation（10 篇，基准 8）与 aigc_editing（5 篇，基准 4），aigc_rl 正好停在基准 3；此时 dir_over = 3、dir_under = 0、axis_surplus = 3，三者相等才放行。本轴的主线是「两头推」——一头是可交互与可控（VivaWorld、MeshAxiom），一头是省算力（SANA-Video 2.5 的 4 步蒸馏、L2P-DMD 的一步蒸馏、DiT2MoE 的稀疏 FFN）。

---

## AIGC 生成（图像 / 视频 / 3D / 4D） · `aigc_generation` (10 papers)

10 篇把生成往两头推。一头是可交互与可控：VivaWorld 用重建点云加生成纹理网格的混合 3D 表征配 Plucker 射线相机嵌入，既能生成长时程视频又当可交互世界模型；MeshAxiom 从单图加目标面数直接产出低多边形网格，在 60 万 UE 资产上训练后 Chamfer、Hausdorff 与 ULIP 三项都优于 TRELLIS，4K 面在 H200 上中位 6.7 秒；GenAV-1.5M 放出 154 万条真实场景音视频片段，把视频生音频的 FAD 从 13.85 压到 7.88。另一头是省算力：SANA-Video 2.5 用 16B 混合线性注意力生成 768p 带声视频，4 步蒸馏学生 2.9 秒出 5 秒片段，HPSv3 高于 50 步教师；L2P-DMD 用潜教师加在线潜 critic 监督像素学生，一步 FID 改善 24%；DiT2MoE 只激活 37.5% 的 FFN 权重就保住稠密模型 94.9% 以上的分数。

### 1. SANA-Video 2.5: Scaling Hybrid Linear Attention for Efficient Audio-Video Generation

**arXiv**: [2611.37711](https://arxiv.org/abs/2611.37711) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, audio-video-generation, linear-attention, few-step-distillation, single-gpu-inference, NVIDIA | **Categories**: cs.CV, cs.SD | **Pages**: 31

**Authors**: Junsong Chen; Shuchen Xue; Yitong Li; Jincheng Yu; Haopeng Li; Haozhe Liu; Jingyu Xin; Daquan Zhou; Ping Luo; Song Han; Enze Xie

**Affiliation**: NVIDIA

**Abstract**

> We introduce SANA-Video 2.5, a 16B model that generates 5-15 s 768p videos with synchronised sound in seconds on a single GPU. Linear attention keeps a fixed-size state at any length, suiting long-horizon generation. SANA-Video 2.5 scales the hybrid linear-attention backbone of SANA-Video 2.0 to 16B parameters and 15 s clips with sound. Core designs include: (1) Parallel audio stream: a 2B audio stream exchanges information with every layer of a 14B hybrid video model through time-aligned cross-attention. (2) Staged pre-training: audio is bootstrapped beside the frozen, LoRA-adapted video weights, then all 16B parameters train jointly. (3) Cross-latent few-step distillation: 4- and 8-step students learn from the stronger 33B MiniMax-H3 in its own latent space, and a Gauss-Newton pullback through a learned adapter raises the realised cosine of the teacher's update from 0.33 to 0.88. On one GB200, the 4-step student generates a 5 s 768p clip with audio in 2.9 s, about 45x faster than the 50-step teacher and 6-7x faster than few-step H3 models, yet scores higher than both on HPSv3. The 8-step student generates a 15 s clip in 14.7 s, faster than 8-step LTX-2.5 distilled (20.8 s), and in 9.0 s with Sol-Engine, MXFP8 and a tiny VAE decoder. Fine-tuned with read-only reference banks, the model further generates video and sound from multiple reference images, clips and sounds, following H3, with each asset bound to a subject in the prompt.

**Key findings**

- **Finding**: 模型由 14B 混合视频流与 2B 音频流组成，音频流通过时间对齐的交叉注意力与视频主干每一层交换信息。
- **Inference**: 线性注意力在任意长度都保持固定大小状态，是长时序音视频能在单卡秒级出片的前提。
- **Recommendation**: 要带同步声音的秒级长视频可直接用 4/8 步学生，不必承担 50 步教师的两分钟级延迟。

**Key figures**

*Framework - SANA-Video 2.5 generates video with synchronised sound from text in seconds on one GPU, and from reference images after fine-tuning. Top: 5 to 15 s clips from one 8-step 16B student. Middle*

![SANA-Video 2.5: Scaling Hybrid Linear Attention for Efficient Audio-Video Generation - framework](res/2611.37711_framework.png)

*Result - A parallel audio stream exchanges information with every layer of the hybrid video backbone. The video layers, kernels and 3D RoPE are unchanged. Cross-modal RoPE uses time in seconds, so a*

![SANA-Video 2.5: Scaling Hybrid Linear Attention for Efficient Audio-Video Generation - result](res/2611.37711_result.png)

**Why this ranks #1**: 16B 混合线性注意力音视频模型：4 步学生在单张 GB200 上 2.9 秒生成 5 秒 768p 带声音频，比 50 步教师快约 45 倍，HPSv3 还反超教师与少步 H3。

---

### 2. CoSMo: A Compact Spectral Space of Body Motion in Video

**arXiv**: [2611.33296](https://arxiv.org/abs/2611.33296) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, motion-code, dct-basis, motion-transfer, video-generation, Simon Fraser University | **Categories**: cs.CV | **Pages**: 10

**Authors**: Maham Tanveer; Hao Zhang

**Affiliation**: Simon Fraser University

**Abstract**

> We introduce CoSMo, a compact spectral space of body motion in video, in which each motion is a single code that can be compared and edited without training, transferred to a new subject, interpolated, composed, scaled in intensity and detail, or sampled anew. Our encoder expresses how a clip's DINOv2 features change over time in a fixed temporal basis, the discrete cosine transform (DCT), and compresses this change into 384 numbers. Because each frequency band is the same cosine pattern in every code, codes are aligned in time, ordered from coarse to fine, and can be blended or added without matching frames. What stays constant over a clip cancels, and keeping fewer frequencies leaves less of the performer and scene. The encoder is trained on real videos and on synthetic motions of several characters, and lightweight adapters let a frozen image-to-video model render any code with any subject. On unseen videos, our code ranks the same motion on other bodies higher than DisMo, a per-frame representation, while its nearest neighbors show the same performer about 40% less often with a seven times more compact code. In generation, without per-motion training, CoSMo transfers motion more faithfully than FlexiAct and a text-prompt baseline, at least as faithfully as DisMo on automatic metrics and clearly better between humanoid bodies, and its blends keep much more of both source motions than DisMo's. Users rank CoSMo first nearly twice as often as DisMo for motion transfer (59% vs. 30%), place it top-two 94% of the time, and prefer it in 76% of the interpolation comparisons.

**Key findings**

- **Finding**: 编码器把片段内 DINOv2 特征的时间变化在固定离散余弦变换基上表达并压成 384 个数，与片段长度无关。
- **Inference**: 各频带共享同一余弦图案，代码天然时间对齐且由粗到细排序，因此无需逐帧配对即可混合与插值。
- **Recommendation**: 做人体动作迁移优先选固定长度的谱域代码，其最近邻里同演员出现率低 40%（22–25% 对 37–42%，随机为 17%）。

**Key figures**

*Framework - Our spectral space of body motion in video, with one compact code per motion, enables several applications. Transfer: the code of the input video makes a still image perform the same motion,*

![CoSMo: A Compact Spectral Space of Body Motion in Video - framework](res/2611.33296_framework.png)

*Result - Properties of the spectral code. (a) Share of DINOv2 feature change kept by the first k DCT bands or k fitted principal components (150 clips). (b) Numbers per clip against clip length. (c)*

![CoSMo: A Compact Spectral Space of Body Motion in Video - result](res/2611.33296_result.png)

**Why this ranks #2**: 用固定 DCT 时域基把 DINOv2 特征变化压成 384 个数，代码体积是逐帧表示的约 1/7，用户研究中运动迁移首选率 59%，远高于 DisMo 的 30%。

---

### 3. VersionGS: Compact and Motion-Robust Dynamic Gaussian Splatting via Versioned Gaussians

**arXiv**: [2611.33374](https://arxiv.org/abs/2611.33374) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, dynamic-gaussian-splatting, motion-robust, storage-compression, 4d-reconstruction, Purdue University | **Categories**: cs.CV | **Pages**: 16

**Authors**: Shihang Wei; Yichi Zhang; Fengqing Zhu

**Affiliation**: Purdue University

**Abstract**

> Recent dynamic Gaussian splatting methods encode temporal change, either as smooth functions of time or as constrained updates between frames. We observe that their reconstruction quality degrades significantly under fast motion. In challenging dance sequences, their PSNR drops by 1.1-4.0 dB on high-motion frames compared to low-motion frames. To overcome this limitation, we propose VersionGS, a method that directly encodes per-frame Gaussian states and uses motion estimation only to guide reconstruction. Within each group of frames, unchanged Gaussians keep their current versions in a shared dictionary, while modified Gaussians are appended as new versions. To maximize version reuse, we introduce selective sequential construction, which refines the Gaussians selected by optical flow, photograph differences or rendering errors and leaves the others unchanged. The dictionary is then pruned, fine-tuned with simulated quantization and encoded as images. Adjusting the pruning ratio trades off storage and quality without rebuilding the dictionary. On the fast dance sequences of DanceNet3D, VersionGS improves foreground PSNR by 2.7 dB over the best baseline, and its PSNR decreases by less than 0.3 dB on the highest-motion frames. On N3DV and Technicolor, it requires 6.0x and 5.7x less storage than TAD-GS, the strongest baseline overall, while achieving even higher PSNR. Finally, playback is fast and requires no motion model or neural network, only a 3DGS rasterizer.

**Key findings**

- **Finding**: 现有动态高斯方法在快速运动帧上 PSNR 比低运动帧低 1.1–4.0 dB，VersionGS 在 DanceNet3D 快速舞蹈上前景 PSNR 达 25.90 dB。
- **Inference**: 退化根源是把时间变化建模成时间的平滑函数而非直接存每帧状态，所以运动越快误差越大。
- **Recommendation**: 选动态高斯方案应同时看高运动帧的 PSNR 落差（本文小于 0.3 dB）与存储（比 TAD-GS 省 6.0 倍与 5.7 倍），别只看整体均值。

**Why this ranks #3**: 直接存每帧高斯状态、把运动估计只当引导，DanceNet3D 快速舞蹈前景 PSNR 25.90 dB，比最强基线高 2.7 dB，N3DV/Technicolor 存储还分别少 6.0 倍与 5.7 倍。

---

### 4. VivaWorld: Long-Horizon Video World Model With Compositional 3D Priors

**arXiv**: [2611.33591](https://arxiv.org/abs/2611.33591) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, long-video-generation, camera-control, 3d-priors, plucker-rays, NVIDIA | **Categories**: cs.CV | **Pages**: 26

**Authors**: Ying Jiang; Donglai Xiang; Anita Hu; Masha Shugrina

**Affiliation**: NVIDIA

**Abstract**

> Long-horizon video generation is key to interactive world modeling, physical intelligence, and spatial reasoning, yet maintaining geometric consistency and accurate camera control remains challenging without 3D grounding. We introduce \textbf{VivaWorld}, a framework for generating geometry- and view-consistent long videos from an image. We first construct a compositional hybrid 3D representation that combines reconstructed point clouds, which preserve observed scene geometry and appearance, with generated textured meshes, which provide complete object geometry across $360^\circ$ novel views. We also introduce a connected-region filter removing inconsistent floating components for robust cross-view reconstruction and propose a hybrid camera embedding that combines global and object-anchored Plücker rays to capture both scene-level camera motion and camera-object relationships, and inject it together with the visual guidance into a video generation model via a control adapter. Extensive experiments show VivaWorld achieves state-of-the-art visual quality and camera control, while supporting controllable novel-view synthesis, long-horizon scene exploration, and physical AI. Project page is available at: https://research.nvidia.com/labs/sil/projects/vivaworld/

**Key findings**

- **Finding**: 在 1000 帧长视频评测上 VivaWorld 的 PSNR 13.92、SSIM 0.376、LPIPS 0.529、相机控制分 79.51，六个基线中最高只有 65.09。
- **Inference**: 几何一致性来自重建点云与生成网格的组合先验，而不是依赖视频扩散自身去维持长时几何。
- **Recommendation**: 需要长时相机可控视频时，3D 引导加控制适配器的组合比纯视频基线更可靠，长视频旋转误差 6.908 对次优 9.022。

**Key figures**

*Framework - VivaWorld is a novel framework that generates long, geometrically consistent, camera- controlled videos from a single image, enabling further compositional scene reconstruction with disentan*

![VivaWorld: Long-Horizon Video World Model With Compositional 3D Priors - framework](res/2611.33591_framework.png)

*Result - Pipeline Overview. Given an image, VivaWorld renders extracted point clouds and posed meshes along the camera trajectory as visual guidance, and encodes camera motion with global and object-*

![VivaWorld: Long-Horizon Video World Model With Compositional 3D Priors - result](res/2611.33591_result.png)

**Why this ranks #4**: 点云加生成纹理网格的混合 3D 表示，配全局与物体锚定 Plücker 射线，长视频相机控制分 79.51，远超次优 Lyra2 的 65.09，长视频 PSNR 也以 13.92 领先。

---

### 5. L2P-DMD: Latent-Space Supervision for Distilling Few-Step Pixel Diffusion

**arXiv**: [2611.35112](https://arxiv.org/abs/2611.35112) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, few-step-distillation, pixel-space, latent-supervision, image-generation, Adobe | **Categories**: cs.CV | **Pages**: 32

**Authors**: Zongze Wu; Nicholas Kolkin; Xianbang Wang; Ruiming Cao; Eli Shechtman

**Affiliation**: Adobe; MIT

**Abstract**

> Few-step diffusion models enable efficient image generation, but their quality depends on distribution matching. On ImageNet-256, we find that pixel-space DMD supervision for few-step pixel generators converges more slowly and yields a higher best FID than latent-space supervision. We therefore introduce Latent-to-Pixel Distribution Matching Distillation (L2P-DMD), which uses a latent teacher and online latent critic to supervise a pixel student through a frozen encoder. L2P-DMD improves one-step FID by 24% and converges about 2x faster than pixel matching. At 1024 x 1024, FLUX.2 9B supervision improves a four-step AsymFLUX pixel student over pixel matching on HPSv3 and DPG-Bench. Finally, L2P-DMD transfers FLUX.3 supervision across VAEs and architectures to a 0.39B four-step DreamLite pixel U-Net, reaching 14.77 HPSv3 and 85.07 DPG-Bench, with absolute gains of 4.51 and 0.47 over the official four-step latent DreamLite Mobile.

**Key findings**

- **Finding**: ImageNet-256 上潜匹配把 Pixel SiT 一步 FID 从 9.43 降到 7.15、AsymJiT-H 从 4.70 降到 3.95，收敛约快 2 倍。
- **Inference**: 像素空间的分布匹配梯度噪声大，把潜空间监督经冻结编码器回传，可在保持像素空间生成的同时拿到更稳的更新方向。
- **Recommendation**: 做少步像素模型优先试跨 VAE、跨架构的潜空间教师蒸馏，0.39B DreamLite 迁移后 HPSv3 比官方四步潜空间版高 4.51。

**Key figures**

*Framework - Four-step high-resolution pixel-space generation with L2P-DMD Training. 4-step 1024×1024 samples from the Asym- FLUX.2 Klein 9B pixel-space student. Zoom into smaller tiles to see details.*

![L2P-DMD: Latent-Space Supervision for Distilling Few-Step Pixel Diffusion - framework](res/2611.35112_framework.png)

*Result - Pixel matching and latent matching. Left: pixel matching noises the pixel-space student’s output and compares a frozen pixel teacher with an online pixel critic. Right: latent matching keeps*

![L2P-DMD: Latent-Space Supervision for Distilling Few-Step Pixel Diffusion - result](res/2611.35112_result.png)

**Why this ranks #5**: 潜空间教师加在线潜空间评论家经冻结编码器回传给像素学生，ImageNet-256 一步 FID 从 9.43 降到 7.15，收敛快约 2 倍，跨架构迁移到 0.39B DreamLite 后 HPSv3 达 14.77。

---

### 6. MeshAxiom: An Agent-Native 3D Foundation Stack for Programmable Worlds

**arXiv**: [2611.36484](https://arxiv.org/abs/2611.36484) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, low-poly-mesh, face-budget, agent-native, 3d-generation, Alaya Lab | **Categories**: cs.CV | **Pages**: 13

**Authors**: Yonghao Yu; Ruihan Yu; Sho Kuno; Muyao Niu; Yu-Ju Tsai; Zheng-Hui Huang; Fengbo Lan; Guixu Lin; Runyi Li; Chuanhao Li; Ming-Hsuan Yang; Kaipeng Zhang

**Affiliation**: Alaya Lab

**Abstract**

> Agents that build 3D worlds need assets they can inspect, edit and reuse through code, yet dense generators such as TRELLIS.2 and Pixal3D produce hundreds of thousands to millions of triangles from one image. We present MeshAxiom, an agent-native 3D foundation stack for building programmable worlds from explicit low-polygon meshes. Its geometry backend, MeshAxiom-Base, generates vertices and triangles from a single image and a target face count. We train it on 600,000 real-world Unreal Engine (UE) assets, each with fewer than 20,000 faces. On a development set of 500 objects, MeshAxiom-Base at 2K, 4K and 8K requested faces obtains lower Chamfer, Hausdorff and edge distances and higher ULIP similarity than TRELLIS, TRELLIS.2 and Pixal3D after their official simplification to 8K faces. Requests of 2K, 4K and 8K faces yield 1,978, 4,188 and 8,837 faces on average. At a budget of 4K faces, generation takes a median of 6.7 s on one NVIDIA H200 GPU. In our export, rigging and assembly tests, the agent used 2% to 32% fewer language model tokens and took 7% to 76% less time with low-polygon inputs than with dense inputs. The agent checks geometry, makes bounded repairs to mesh files and calls external tools to refine materials. It records accepted assets for reuse in assembly and scene programs. In a pilot of skill-level recursive self-improvement (RSI) with fixed model weights, a workflow learned from episode traces used fewer tokens and took less time per successful asset than the original workflow under the same quality checks. We use the stack to build 123 assets, 19 assemblies and 12 animated scenes. The asset library, inference code and model weights are publicly available.

**Key findings**

- **Finding**: 在与训练集不相交的 500 个开发物体上，MeshAxiom-Base 在 2K、4K、8K 面预算下的平均 Chamfer、Hausdorff 与边距均低于 TRELLIS、TRELLIS.2、Pixal3D 简化到 8K 面后的结果。
- **Inference**: 让模型直接按目标面数出低模，比先生成稠密网格再简化更省面数，也更省下游代理反复读写网格的 token。
- **Recommendation**: 给代理搭可编程世界时优先用显式低模接口，4K 预算单张 H200 中位 6.7 秒，导出与装配阶段 token 省 2%–32%、时间省 7%–76%。

**Key figures**

*Framework - MeshAxiom assets and animated worlds. The upper panel shows all 123 library assets in one scene with blue shading and visible triangle edges. Below are five of the twelve animated scenes. Eac*

![MeshAxiom: An Agent-Native 3D Foundation Stack for Programmable Worlds - framework](res/2611.36484_framework.png)

*Result - Asset workflow and skill-level recursive self-improvement (RSI). (A) The agent calls MeshAxiom-Base to generate a 3,115-triangle Dyson panel and Pixal3D to produce its initial texture. Once t*

![MeshAxiom: An Agent-Native 3D Foundation Stack for Programmable Worlds - result](res/2611.36484_result.png)

**Why this ranks #6**: 从单张图按面数预算直接生成显式低模，2K/4K/8K 请求平均落 1978/4188/8837 面，4K 预算在单张 H200 上中位耗时 6.7 秒，代理导出与装配少用 2%–32% 的 token。

---

### 7. GenAV-1.5M: Scaling In-the-Wild Audio-Visual Data for Generation

**arXiv**: [2611.36699](https://arxiv.org/abs/2611.36699) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, audio-visual-dataset, data-curation, video-to-audio, joint-captioning, University of Texas at Dallas | **Categories**: cs.CV, cs.SD | **Pages**: 18

**Authors**: Saksham Singh Kushwaha; Preet Mukeshkumar Sojitra; Ahnaf Adib; Weiguo Pian; Harsh Singh; Zijun Cui; Jia Li; Sarthak Kumar Maharana; Lujing Xie; Shijian Deng; Kai Wang; Latifur Khan

**Affiliation**: The University of Texas at Dallas; ELLIS Institute Finland; Aalto University; Stony Brook University; University of Toronto

**Abstract**

> Recent advances in audio-visual generation have demonstrated impressive capabilities, yet large-scale, high-quality training data with reliable audio-visual correspondence remains scarce and largely inaccessible. We introduce GenAV-1.5M, an in-the-wild dataset of 1.54 million audio-visual clips spanning 182 sound-source categories, with rich joint captions. Curating such data at scale is challenging, as audible events may lack visible sources, while speech and music can obscure meaningful audio-visual correspondence. To address these challenges, we develop a scalable, cost-effective pipeline combining zero-shot unimodal filtering, selective audio suppression, and joint audio-visual correspondence verification using open-source models. We evaluate GenAV-1.5M across video-to-audio, audio-to-video, and joint audio-visual generation. Models trained on our dataset achieve substantial improvements in generation quality, reducing Fr'echet Audio Distance from 13.85 to 7.88 for video-to-audio generation and Fr'echet Video Distance from 251.08 to 50.11 and 114.10 to 70.52 for audio-to-video and joint generation, respectively, relative to established baselines on GenAV-Test. Additional evaluations demonstrate strong performance on external benchmarks, while scaling studies and human assessments further validate the dataset's usefulness. We will release GenAV-1.5M and our curation pipeline to advance research in audio-visual generation.

**Key findings**

- **Finding**: GenAV-1.5M 含 154 万条音视频片段、182 个声源类别；用其训练后 V2A 的 FAD 从 13.85 降到 7.88，A2V 的 FVD 从 251.08 降到 50.11，联合生成从 114.10 降到 70.52。
- **Inference**: 野外数据的瓶颈不在规模而在对应关系，语音与音乐会掩盖可见声源，必须先抑制再校验。
- **Recommendation**: 复现音视生成基线时尽量用同一套清洗管线，GenAV-Test 上 FVD 的量级差异（251.08 对 50.11）基本由数据决定。

**Key figures**

*Framework - Overview of our GenAV-1.5M. We release a high- quality, in-the-wild dataset of 1.54M audio-visual clips with rich and descriptive captions, supporting video-to-audio (V2A), audio- to-video (*

![GenAV-1.5M: Scaling In-the-Wild Audio-Visual Data for Generation - framework](res/2611.36699_framework.png)

*Result - Data curation pipeline of GenAV-1.5M. (A) Overview of data collection, three-stage audio-visual verification with selective speech/music suppression, clip consolidation, and captioning. (B)*

![GenAV-1.5M: Scaling In-the-Wild Audio-Visual Data for Generation - result](res/2611.36699_result.png)

**Why this ranks #7**: 154 万条野外音视频片段、182 个声源类别，零样本单模过滤加选择性语音音乐抑制与音视对应校验的三段流水线，让 V2A 的 FAD 从 13.85 降到 7.88。

---

### 8. DiT2MoE: Learnable Non-Exclusive MoEfication for Diffusion Transformers

**arXiv**: [2611.38039](https://arxiv.org/abs/2611.38039) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, moe-fication, prompt-only-distillation, sparse-ffn, inference-efficiency, Tsinghua University | **Categories**: cs.AI, cs.CV | **Pages**: 13

**Authors**: Weiyu Huang; Ziteng Wang; Jun Zhu; Jianfei Chen

**Affiliation**: Tsinghua University

**Abstract**

> Diffusion transformers achieve impressive generation quality, but their high inference costs limit efficient deployment. MoEfication offers a promising approach to reducing per-step computation by converting pretrained dense FFNs into sparse mixture-of-experts (MoE) layers. However, existing MoEfication methods often impose restrictive expert assignments and rely on reconstruction-oriented distillation, limiting architectural flexibility and slowing generation-quality recovery. To address these limitations, we propose DiT2MoE, a two-stage prompt-only distillation framework for MoEfication of diffusion transformers. Stage 1 jointly learns non-exclusive expert assignments and content-based routing, while introducing lightweight timestep modulation to adjust the contributions of selected experts. This process uses velocity reconstruction with frozen FFN weights to provide a faithful sparse initialization. Building on this initialization, Stage 2 accelerates generation-quality recovery through distribution matching and perceptual supervision on student-generated trajectories. On Qwen-Image-2512 with a 4-step Lightning sampler, DiT2MoE retains 94.9\%--99.8\% of the dense model's scores across GenEval, DPG-Bench, CLIP, and ImageReward, while activating only 37.5\% of the converted FFN weights per token with approximately 400 A800 GPU-hours of training. We further demonstrate end-to-end inference speedups in realistic deployment settings with an optimized expert kernel.

**Key findings**

- **Finding**: 在 Qwen-Image-2512 上 DiT2MoE 每 token 只激活 37.5% 的转换后 FFN 权重，GenEval、DPG-Bench、CLIP 与 ImageReward 仍保留稠密模型的 94.9%–99.8%。
- **Inference**: 非独占的神经元分配让同一批 FFN 权重可被多个专家共享，稀疏化不必靠硬性一对一分配牺牲质量。
- **Recommendation**: 做扩散模型稀疏化可用约 400 A800 卡时的提示词级两阶段蒸馏，不必重建训练数据或改动原架构。

**Key figures**

*Framework - Neuron contribution patterns in the image FFN of Qwen- Image-2512 (block 29). Left (cross-token): Contributions of 16 neurons sampled from the top quartile by average contribution and 32 ran*

![DiT2MoE: Learnable Non-Exclusive MoEfication for Diffusion Transformers - framework](res/2611.38039_framework.png)

*Result - Overview of DiT2MoE. Stage 1 efficiently initializes the sparse model through joint expert assignment and routing optimization with frozen FFN weights. Stage 2 fixes the learned sparse struc*

![DiT2MoE: Learnable Non-Exclusive MoEfication for Diffusion Transformers - result](res/2611.38039_result.png)

**Why this ranks #8**: 两阶段纯提示蒸馏把稠密 FFN 转成可学习的非独占 MoE，Qwen-Image-2512 上每 token 只激活 37.5% 的 FFN 权重，仍保住稠密模型 94.9%–99.8% 的分数，训练约 400 A800 卡时。

---

### 9. ArtTet: Watertight Part Meshes of Articulated Objects from Rigid-Body Rules and Partitioned Marching Tetrahedra

**arXiv**: [2611.33382](https://arxiv.org/abs/2611.33382) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, articulated-reconstruction, watertight-mesh, part-segmentation, joint-estimation, University of California San Diego | **Categories**: cs.CV | **Pages**: 20

**Authors**: Sylvia Yuan; Dan Wang; Ravi Ramamoorthi; Xinrui Cui

**Affiliation**: University of California San Diego; University of Arizona; University of North Texas

**Abstract**

> We present ArtTet, a method that reconstructs an articulated object from multi-view observations of two articulation states and outputs one watertight mesh per rigid part together with the joints that move them. Mesh splatting gives explicit triangles, but it treats the object as one scene. It extracts a single global surface and cannot keep the triangles of different parts apart; the mesh it exports is layered, self-intersecting, and full of holes. ArtTet follows a divide-and-conquer strategy instead. We first divide the object into rigid parts with dynamic- and geometric-constrained articulation and ownership inference. A multibody registration of the two states recovers the parts and their screw joints. Rigid-body rules on attachment, contact, and swept motion then correct joint types and part labels without any part annotation. We then divide space into part cells with an articulated tetrahedral partition, and conquer each cell with its own differentiable signed distance field on a shared tetrahedral grid. In these partitioned marching tetrahedra the fields are mutually exclusive by construction, so the extracted part meshes are closed and never overlap. All part meshes are optimized jointly from the images of both states through the recovered joints. On Articulate-100, ArtTet gives the most accurate axis directions, part motions, and part geometry over all objects among methods that use no part masks, and its part meshes have virtually no open boundary edges. We also show reconstructions of real captures from the SplArt dataset.

**Key findings**

- **Finding**: Articulate-100 全部 100 个物体上 ArtTet 的轴角误差 7.78 度、部件运动 2.26 度每米、移动件 Chamfer 65.14 mm，分别比最佳基线好 3.24、5.41 与 43.78 mm。
- **Inference**: 用互斥的有符号距离场分块求解，部件网格天然封闭不重叠，免去 TSDF 融合与重网格化。
- **Recommendation**: 重建带关节的刚体资产时优先保证网格水密与部件不重叠，开放边界边会让下游装配与绑定直接失败。

**Key figures**

*Framework - ArtTet reconstructs an articulated object as one watertight mesh per rigid part, with the joints that move them. (a) Base- line meshing of the same triangle reconstruction. Mesh splatting, i*

![ArtTet: Watertight Part Meshes of Articulated Objects from Rigid-Body Rules and Partitioned Marching Tetrahedra - framework](res/2611.33382_framework.png)

**Why this ranks #9**: 带关节的四面体划分让每个部件网格天然封闭且互不重叠，Articulate-100 上轴向误差 7.78 度、部件运动 2.26 度每米、移动件 Chamfer 65.14 mm，均为不用部件掩码方法中的最优。

---

### 10. DeltaRAE: Derivative Tokenization for Long Video Generation

**arXiv**: [2611.33886](https://arxiv.org/abs/2611.33886) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, video-tokenizer, causal-rae, derivative-tokenization, long-video, Google | **Categories**: cs.CV | **Pages**: 25

**Authors**: Mingzhuo Yu; Shengcao Cao; Chengzhi Mao; Yong Cheng; Di Jiang; Lijun Yu

**Affiliation**: Google; Google DeepMind; Rutgers University

**Abstract**

> Latent video generators are trained on clips of a few seconds, and much of this limit lies in their tokenizers, which spend as many tokens on a static frame as on a moving one and need future frames that do not exist during generation. We introduce DeltaRAE, a causal representation autoencoder for video. Its derivative tokenization encodes periodic anchor frames in full and all remaining frames with a few tokens each, and its causal encoder and decoder read a frozen pretrained image encoder. On UCF-101 and Kinetics-600, a standard diffusion transformer trained on DeltaRAE latents is competitive with state-of-the-art video tokenizers. DeltaRAE halves the tokenizer GFLOPs on 16-frame clips relative to keeping the same number of patch tokens for every frame, and it represents a minute of video with 18.8x fewer tokens. The tokenizer trains end to end on one-minute videos, and in video prediction a generator on its latents produces a full minute of video. The same generator collapses within 15 seconds in most videos when the tokenizer has the same token budget but no pretrained encoder.

**Key findings**

- **Finding**: 一分钟视频在 DeltaRAE 下用 19584 个 token，稠密逐帧基线要 368640 个（18.8 倍），16 帧对比中 tokenizer GFLOPs 从 5999 降到 3015，DiT GFLOPs 从 5859 降到 730。
- **Inference**: 静止帧占用与运动帧相同的 token 是长视频的浪费来源，差分编码把预算集中到真正变化的帧上。
- **Recommendation**: 训练分钟级视频生成器优先换因果差分 tokenizer；同样 19584 token 预算但去掉预训练图像编码器时，455 条 rollout 只有 2 条保持连贯。

**Key figures**

*Framework - Overview of DeltaRAE, a causal representation autoencoder for video. (a) A diffusion transformer trained on its latents reaches the lowest gFVD among the listed tokenizers on UCF-101 and Kin*

![DeltaRAE: Derivative Tokenization for Long Video Generation - framework](res/2611.33886_framework.png)

*Result - Architecture of DeltaRAE. (a) Causal representation autoencoder. A causal encoder updates learnable registers from frozen semantic features augmented by a pixel-residual stem. The updated re*

![DeltaRAE: Derivative Tokenization for Long Video Generation - result](res/2611.33886_result.png)

**Why this ranks #10**: 周期锚帧给全量 token、其余帧只给少量差分 token，一分钟视频只要 19584 个 token，是稠密逐帧 368640 个的 1/18.8，16 帧片段的 tokenizer GFLOPs 从 5999 降到 3015。

---

## AIGC 编辑（指令编辑 / 修补 / 个性化） · `aigc_editing` (5 papers)

5 篇都在回答「编辑到底改对了没有、有没有伤到不该伤的」。PreciseRef 用 Asymmetric Twin-Attention 加双尺度参考门控做参考超分，自建 VeriRef 上字符准确率 85.6%、代码精确解码 76.3%，而既有方法只有 17.4% 与 0%；UltraEdit 干脆做成免训练免反演的编辑器，靠注意力选区内外空间自适应耦合加源锚定 SDE 参考路径，在 SPRITE 的 491 项结构编辑上成功率 78.0%（FlowEdit 50.1%）、FiVE-Bench 视频编辑 53.05%，同一套更新规则还能编辑音频语音与 3D。另外三篇处理多轮与多目标：LayoutRecall 用 Box-Surface Latent Memory 把外观锁在 3D 框的局部坐标系里，再交给 FLUX.2 做多轮布局编辑；StyleID++ 把位置从风格检索里解耦，取得所比方法中最好的 ArtFID。

### 11. Recovering What Matters, Transferring Only What Is Reliable: Toward Precise Reference-Based Super-Resolution

**arXiv**: [2611.33455](https://arxiv.org/abs/2611.33455) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-visual, reference-based-sr, attention-gating, content-fidelity, text-code-recovery, Shanghai Jiao Tong University | **Categories**: cs.CV | **Pages**: 15

**Authors**: Sihan Ji; Wenxin Chen; Yue Shi; Jiezhang Cao

**Affiliation**: Shanghai Jiao Tong University; University of Michigan; Shanghai Artificial Intelligence Laboratory

**Abstract**

> Reference-based super-resolution (RefSR) aims to recover missing details from high-quality references. However, existing methods face two fundamental challenges. First, perceptual plausibility does not guarantee content fidelity. Existing methods often produce visually convincing details without faithfully recovering reference-specific information, such as text, codes, and identity cues. Second, faithful reference reading does not guarantee reliable information transfer. Increasing reference utilization also exposes the restoration process to misleading content, as global semantic relevance does not necessarily imply local correspondence consistency. To address these challenges, we propose PreciseRef, a reference-aware generative framework for faithful and reliable RefSR. At its core, Asymmetric Twin-Attention (ATA) allows target and reference images to participate in a unified attention space while the reference keeps its own shape. By letting their image tokens interact directly through joint attention, ATA facilitates fine-grained reference information retrieval without explicit image alignment. To ensure reliable information transfer, we introduce Dual-Scale Reference Gating (DRG), which combines Semantic Relevance Gating (SRG) to filter globally irrelevant reference context and Bidirectional Consistency Gating (BCG) to suppress unreliable local correspondences. Furthermore, we establish VeriRef, a benchmark evaluating exact reference-dependent content recovery and robustness to mismatched references. Extensive experiments show that our method achieves 85.6% character accuracy and 76.3% exact code decoding, compared with 17.4% and 0% for existing methods, while effectively suppressing erroneous reference transfer. It also achieves state-of-the-art perceptual quality on CUFED5 and WR-SR.

**Key findings**

- **Finding**: VeriRef 基准上 PreciseRef 的字符准确率 85.6%、条码精确解码 76.3%，现有最好方法分别只有 17.4% 与 0%。
- **Inference**: 感知质量高的参考超分会补出看起来合理却不是参考内容的细节，保真度必须靠注意力是否落在正确参考区域来验证。
- **Recommendation**: 选参考超分模型要看注意力命中数（本文 48/48，Ada-RefSR 仅 5/48），别只看 LPIPS 与 FID。

**Key figures**

*Framework - Our method reads fine details from matching references and resists mismatched ones. Top left: restoration quality on CUFED5 and WR-SR and content recovery on VeriRef; farther from the center*

![Recovering What Matters, Transferring Only What Is Reliable: Toward Precise Reference-Based Super-Resolution - framework](res/2611.33455_framework.png)

*Result - Lines link LQ queries to their peak attention on the reference (green: correct, red: wrong). Ours: 48/48; Ada-RefSR: 5/48.*

![Recovering What Matters, Transferring Only What Is Reliable: Toward Precise Reference-Based Super-Resolution - result](res/2611.33455_result.png)

**Why this ranks #11**: 非对称双注意力让目标与参考进入同一注意力空间，再由双尺度参考门控滤掉不可靠对应，VeriRef 上字符准确率 85.6%、条码精确解码 76.3%，现有方法只有 17.4% 与 0%。

---

### 12. UltraEdit: Text-Guided Editing with Adaptive Coupling

**arXiv**: [2611.35262](https://arxiv.org/abs/2611.35262) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-visual, text-guided-editing, training-free, inversion-free, flow-editing, Northeastern University | **Categories**: cs.CV, cs.LG | **Pages**: 43

**Authors**: Xinru Jiang; Armand Comas; Lei Lu; Yizhou Zhao; Xi Xiao; Chenrui Ma; Xiaomeng Yang; Xiao Wang; Octavia Camps; Lin Zhao

**Affiliation**: Northeastern University; Google; Amazon; Carnegie Mellon University; University of Alabama at Birmingham

**Abstract**

> Making substantial structural changes while preserving subject identity and surrounding content remains challenging in text-guided editing. We analyze this trade-off through two aspects of flow-based editing: the editing start time, and the source reference path with its associated target update. Through theoretical analysis and controlled experiments, we examine how these choices affect structural editing and source preservation, and how their effects differ across regions. These findings motivate UltraEdit, a training-free, inversion-free editor combining spatially adaptive coupling with source anchoring. Inside an attention-selected region, we initialize the source and target inputs as pure noise and use an SDE reference path with a matching posterior update. Outside, we start later and use fresh reference noise with Euler updates. On SPRITE, our benchmark of 491 mostly structural edits, UltraEdit achieves 78.0% edit success, compared with 50.1% for FlowEdit. It also achieves 53.05% video editing accuracy on FiVE-Bench, exceeding the results reported by the benchmark for other editors. Beyond images and video, we present that the same update rule enables audio, speech, and 3D editing without retraining.

**Key findings**

- **Finding**: 在自建的 491 条结构性编辑基准 SPRITE 上 UltraEdit 成功率为 78.0%，比 FlowEdit 的 50.1% 高 27.9 个百分点。
- **Inference**: 结构大改与源内容保持是同一权衡的两端，区域内外采用不同起噪时刻与更新规则可以分别优化两端。
- **Recommendation**: 要改结构又要保住原图可直接用这套免训练更新，FiVE-Bench 上视频编辑准确率 53.05%，同一规则还能做音频与 3D 编辑。

**Key figures**

*Framework - The same update supports diverse edits across multiple modalities. Without training, UltraEdit edits images and videos to change shape, pose, motion, object count, color, and material. It al*

![UltraEdit: Text-Guided Editing with Adaptive Coupling - framework](res/2611.35262_framework.png)

*Result - Source–target coupling across editing methods. (a) Inversion obtains a source ODE path before target sampling; ˜𝑋 regenerates from 𝑁inv with the source prompt. (b) FlowEdit constructs fresh*

![UltraEdit: Text-Guided Editing with Adaptive Coupling - result](res/2611.35262_result.png)

**Why this ranks #12**: 免训练、免反演的流式编辑：编辑区内外用不同起噪时刻与参考路径耦合，SPRITE 上 491 条结构性编辑成功率达 78.0%，FlowEdit 只有 50.1%。

---

### 13. StyleID++: Position-Decoupled and Structure-Coherent Style Retrieval across Diffusion Architectures

**arXiv**: [2611.33323](https://arxiv.org/abs/2611.33323) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-visual, training-free-style, position-leakage, attention-injection, diffusion-architectures, University of Tsukuba | **Categories**: cs.CV | **Pages**: 18

**Authors**: Chun Xie; Itaru Kitahara

**Affiliation**: University of Tsukuba

**Abstract**

> Attention injection offers a remarkably simple route to training-free style transfer: content queries retrieve style keys and values inside a pretrained diffusion model. We show that this operation also creates an overlooked failure mode. Position signals that are useful within one image become a spurious shared coordinate system across two spatially unrelated images, causing content tokens to favor style tokens at similar coordinates. This cross-image positional leakage appears in both convolutional U-Nets and diffusion transformers (DiTs), despite their different position mechanisms. Removing the positional shortcut exposes a second problem: unconstrained global retrieval lets related content tokens select incompatible style regions, producing fragmented appearance. We present StyleID++, a training-free framework that addresses the two problems jointly. Position-Decoupled Retrieval reduces coordinate-dependent matching through circular padding in U-Nets and injection-only RoPE removal in DiTs, while preserving native position modeling elsewhere. Affinity-Coherent Refinement then regularizes style assignments with the content self-attention graph, encouraging structurally related tokens to retrieve compatible style evidence. We quantify the leakage with a coordinate--centroid correlation and a permutation test on the style reference. The permutation error can be driven to zero in both backbones, which identifies the position mechanism as the carrier of the leakage, and StyleID++ obtains the best ArtFID of all methods we compare.

**Key findings**

- **Finding**: SDXL 基线的坐标-质心相关为 0.7987、置换等变误差 0.5059，FLUX 基线为 0.7727 与 0.5665，而位置解耦后两类骨干的置换等变误差都能压到 0 附近。
- **Inference**: 跨图注意力注入把图像内有用的位置先验当成两张无关图之间的共享坐标系，于是内容 token 偏好同坐标的风格 token。
- **Recommendation**: 做免训练风格迁移先做参考图上下半交换测试（本文置换误差可压到 0），再选带位置解耦与亲和一致性正则的方案。

**Key figures**

*Framework - Cross-image positional leakage under a top/bottom swap. For a fixed content image, exchanging the two halves of the style reference moves the colored texture from top to bottom. FLUX KV appl*

![StyleID++: Position-Decoupled and Structure-Coherent Style Retrieval across Diffusion Architectures - framework](res/2611.33323_framework.png)

*Result - Overview of our StyleID++ framework. Top: The standard Style Injection via Attention pipeline used in StyleID, where latent features from inversion of the content and style images are inject*

![StyleID++: Position-Decoupled and Structure-Coherent Style Retrieval across Diffusion Architectures - result](res/2611.33323_result.png)

**Why this ranks #13**: 定位并量化了跨图位置泄漏：SDXL 基线坐标-质心相关 0.7987、置换误差 0.5059，去掉位置捷径并加亲和一致性正则后 ArtFID 降到 20.894，为对比方法最优。

---

### 14. LayoutRecall: Preserving Appearance in Multi-Round 3D Layout-Controlled Image Editing

**arXiv**: [2611.33885](https://arxiv.org/abs/2611.33885) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-visual, multi-round-editing, 3d-box-memory, layout-control, appearance-recall, University of California San Diego | **Categories**: cs.CV | **Pages**: 17

**Authors**: Yankuan Chi; Xin Lin; Baihan Yang; Yuheng Liu; Jason Li; Truong Nguyen

**Affiliation**: University of California San Diego; University of California Irvine; Nanyang Technological University

**Abstract**

> 3D layout-controlled image editing gives users explicit control over object placement and camera viewpoint. In a sequence of edits, however, the latest image can lose the appearance of an object when it is occluded or leaves view. The target layout specifies where the object should reappear, while its appearance must be recovered from earlier observations. We introduce LayoutRecall, a multi-round editor that stores and reuses appearance in the local coordinate systems of 3D boxes. Box-Surface Latent Memory retains image latents on box faces and retrieves them along rays in the target view. Geometry-Aligned Memory Conditioning supplies the retrieved tokens to a FLUX.2 editor using target-view positions, shared box-local embeddings, and object-wise attention. A correspondence loss encourages the editor to attend to matching observations during denoising. We also introduce LayoutLoop, a multi-round 3D layout-controlled image editing benchmark with calibrated layouts and designed revisits. We conduct extensive experiments on LayoutLoop and real-scene data to verify the ability of our method. The project page is at https://ykchizs.github.io/layoutrecall.github.io/.

**Key findings**

- **Finding**: 在 LayoutLoop 多轮评测上 LayoutRecall 的相机回访 PSNR 为 23.75、物体自身相似度 0.733，而 FreqEdit 为 15.14 与 0.596、MT-OPSD 为 12.98 与 0.414。
- **Inference**: 物体被遮挡或离开视野后外观只能从早期观测里找回来，所以记忆必须按物体自身坐标系而不是屏幕坐标存储。
- **Recommendation**: 做多轮 3D 布局编辑务必检查回访一致性，消融中去掉记忆模块后回访 PSNR 从 23.75 掉到 15.71、自身相似度从 0.733 掉到 0.601。

**Key figures**

*Framework - Multi-round 3D layout-controlled image editing with LayoutRecall. The user specifies the layout of the objects with 3D boxes (top) and edits the image (bottom) by adding, moving, or deleting*

![LayoutRecall: Preserving Appearance in Multi-Round 3D Layout-Controlled Image Editing - framework](res/2611.33885_framework.png)

*Result - Overview of LayoutRecall. In each editing round t, our model generates the target image It that follows the target layout Bt. The current image It−1 and its layout Bt−1 serve as local contex*

![LayoutRecall: Preserving Appearance in Multi-Round 3D Layout-Controlled Image Editing - result](res/2611.33885_result.png)

**Why this ranks #14**: 把图像 latent 存进 3D 盒表面并按物体局部坐标检索，多轮编辑里相机回访时 PSNR 23.75、物体自身相似度 0.733，次优的 FreqEdit 只有 15.14 与 0.596。

---

### 15. SIA: Selective Image Analogy

**arXiv**: [2611.33894](https://arxiv.org/abs/2611.33894) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-visual, selective-analogy, token-gated-lora, concept-suppression, example-based-editing, Simon Fraser University | **Categories**: cs.CV, cs.GR | **Pages**: 28

**Authors**: Amirhossein Alimohammadi; Kian Izadpanah; Bardiya Kariminia; Yiorgos Chrysanthou; Ali Mahdavi-Amiri

**Affiliation**: Simon Fraser University; University of Cyprus; CYENS Centre of Excellence; Shahid Beheshti University

**Abstract**

> Image analogy transfers a demonstrated transformation from a before/after pair (A, A') to a new query image B. Existing methods assume all changes in (A, A') should be fully transferred, limiting flexibility when users want only a subset of the demonstrated edits. We introduce Selective Image Analogy (SIA), a new setting where a single demonstration pair encodes multiple edits, and the user selects at inference time which edits to apply to B. To support this, we curate a multi-edit analogy dataset with full-edit and partial-edit targets. We then train a model that first learns to transfer the complete demonstrated transformation, and then gains selective control through a mask-aligned suppression mechanism: a token-gated LoRA that restricts adapter updates to suppressed edit tokens during denoising, paired with a concept suppression vector that weakens the selected tokens in the text embeddings before denoising. Together, these components allow SIA to suppress unwanted edits that remain visible in A', while preserving the user-selected ones, all without requiring a new demonstration pair for each edit combination. We perform extensive quantitative and qualitative evaluations along with user studies to demonstrate the efficacy of our approach.

**Key findings**

- **Finding**: 在 Qwen3-VL-32B 评审下 SIA 的保留编辑准确率为 8.01、CLIP 方向分 0.543，四个类比基线中最好也只有 7.24 与 0.464。
- **Inference**: 抑制不想迁移的编辑要同时在去噪时的适配器更新与去噪前的文本嵌入两处下手，只做一处会留下可见残留。
- **Recommendation**: 做示例驱动编辑用掩码对齐的 token 门控 LoRA 加概念抑制向量组合，消融中两项同开平均分 8.54，只开一项降到 7.63 或 8.51。

**Key figures**

*Framework - Teaser of SIA. A single reference pair (𝐴,𝐴′) may contain multiple edits at once. In this example, the changes include adding a logo, changing the expression, and replacing the background. Giv*

![SIA: Selective Image Analogy - framework](res/2611.33894_framework.png)

*Result - Overview of our selective image analogy pipeline. Given a demonstration pair (𝐴,𝐴′) containing multiple edits and a query image 𝐵, the model transfers only the user-selected edits to produce 𝐵*

![SIA: Selective Image Analogy - result](res/2611.33894_result.png)

**Why this ranks #15**: 同一对示例含多个编辑时按需选择迁移：自建多编辑类比数据集含 1606 个训练样本、238 种编辑设置与 239 个测试用例，保留编辑准确率 8.01，基线最好只有 7.24。

---

## 面向视觉生成的 RL 与奖励模型 · `aigc_rl` (3 papers)

3 篇的共同点是奖励不再只是「美不美」，而是「物不物理」。CoDanceRL 用 Coupled Policy Optimization 联训 VLM reasoner 与 flow 视频生成器，配 Physics-Aware Feedback 与 Hierarchical Reward Normalization，Physics-IQ Verified 得分 48.3、RBench 67.9；RefMix 处理奖励微调的老毛病——多样性被磨平，它在高噪声步用参考模型注入替代端点，视觉多样性最高提升 44%；WorldInteract 则用物理控制器按质量与恢复系数算速度增量，再引入 Material-Aware RL 以可验证的物理奖励精修材料行为，在 Physics-IQ 上大幅超过既有方法。

### 16. Aligning Physical Reasoning and Video Generation via Coupled Reinforcement Learning

**arXiv**: [2611.36916](https://arxiv.org/abs/2611.36916) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `aigc_rl` | **Tags**: AIGC-visual, reinforcement-learning, physical-consistency, coupled-optimization, grpo, Shanghai Jiao Tong University | **Categories**: cs.CV | **Pages**: 24

**Authors**: Yanzhe Hu; Xiang Li; Yuzheng Zhang; Qiuyue Li; Zhijie Deng

**Affiliation**: Shanghai Jiao Tong University; Huazhong University of Science and Technology; East China Normal University; The Hong Kong Polytechnic University

**Abstract**

> Image-to-video models can produce visually realistic videos, which, yet, often violate the physical constraints of motion and interactions. This is harmful for the downstream embodied prediction and planning. Recent remedies focus on reasoning-based prompt refinement or post-training of the video generator, which are, arguably, sub-optimal. This paper proposes to jointly optimizing the reasoning and generation parts of the image-to-video models to exhaustively infer physical dynamics and realize them in the generated videos. The resultant CoDance framework accomplish the joint optimization in a unified reinforcement learning procedure, dubbed CoDanceRL. Concretely, CoDanceRL couples the updates of a vision-language reasoner and a flow-based video generator through shared physical feedback, combining Coupled Policy Optimization, Physics-Aware Feedback, and Hierarchical Reward Normalization. As a result, CoDance achieves an IQ-Score of 48.3 on Physics-IQ Verified. On RBench, it achieves an average embodied video generation score of 67.9. For closed-loop action planning with the video model frozen, CoDance achieves an average success rate of 41.5% across two WorldArena tasks. CoDance outperforms all compared models across these evaluations, demonstrating improved physical consistency and the utility for downstream action planning.

**Key findings**

- **Finding**: CoDance 在 Physics-IQ Verified 上 IQ-Score 48.3（基座 Cosmos3-Nano 34.8），RBench 平均 67.9（Seedance 2.0 为 66.3），WorldArena 两任务闭环规划成功率 41.5%（基座 14.0%）。
- **Inference**: 只做推理式提示改写或只后训生成器都会漏掉另一半，推理与生成共享同一份物理反馈才能让描述与画面同时自洽。
- **Recommendation**: 评估物理一致性视频模型要同时看闭环规划成功率，41.5% 对 14.0% 的差距比 IQ 分更能说明下游可用性。

**Key figures**

*Framework - CoDance generations and benchmark results. Top: selected frames from CoDance videos of manipulation, locomotion, and domino interactions. Bottom: IQ-Score on Physics-IQ Verified [1], average*

![Aligning Physical Reasoning and Video Generation via Coupled Reinforcement Learning - framework](res/2611.36916_framework.png)

*Result - Generator-only training versus CoDance. In this example, generator-only training with a frozen reasoner leaves the objects nearly stationary on a rotating platform (left), whereas CoDance jo*

![Aligning Physical Reasoning and Video Generation via Coupled Reinforcement Learning - result](res/2611.36916_result.png)

**Why this ranks #16**: 用共享物理反馈把视觉语言推理器与流式视频生成器一起做耦合强化学习：Physics-IQ Verified 得分 48.3（基座 Cosmos3-Nano 34.8），冻结视频模型后闭环规划成功率 41.5%（基座 14.0%）。

---

### 17. RefMix: Expanding Endpoint Proposals for Diversity-Preserving Reward Fine-Tuning

**arXiv**: [2611.33957](https://arxiv.org/abs/2611.33957) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_rl` | **Tags**: AIGC-visual, reward-fine-tuning, diversity-preservation, online-forward-matching, endpoint-proposal, KAIST | **Categories**: cs.AI, cs.CV, cs.LG | **Pages**: 22

**Authors**: Jaemin Kim; Christian Simon; Dongseok Shim; Wei-Yao Wang; Qiyu Wu; Masato Ishii; Shusuke Takahashi; Jong Chul Ye; Yuki Mitsufuji

**Affiliation**: KAIST; Sony Group Corporation

**Abstract**

> Online forward matching aligns flow-based generative models by repeatedly generating, rewarding, and fitting model-produced endpoints. However, this behavior creates an on-policy feedback loop: as high-reward modes become increasingly favored, alternative modes become less likely to appear in subsequent training pools, progressively reducing visual diversity. We introduce RefMix, a reference-assisted endpoint proposal strategy that addresses this limitation by injecting alternative candidates into the training pool while retaining the original task reward and forward matching objective. In particular, RefMix uses a reference model during early high-noise steps to expose alternative visual modes, followed by the current reward-tuned model for endpoint completion. Across state-of-the-art online forward matching methods, RefMix consistently improves visual diversity while preserving task reward performance. Controlled inference experiments further demonstrate that training-time endpoint exposure is critical to improve reward--diversity trade-offs, beyond the impact of reference-assisted inference. By rethinking how training endpoints are proposed, RefMix achieves up to 44% higher diversity over forward matching baselines at comparable reward levels.

**Key findings**

- **Finding**: 在同等奖励水平下 RefMix 相对 NFT 基线把样本多样性最多提高约 44.2%；GenEval 上 RAM 的多样性涨 71%，奖励同时从 0.822 升到 0.837。
- **Inference**: 端点池只来自当前模型，高奖励模式会自我强化并挤掉其他模式，问题出在提案分布而不是奖励或目标函数。
- **Recommendation**: 做奖励微调要把多样性当独立指标监控，PickScore 任务上 RefMix 的奖励与原方法只差约 0.3%，不会因此牺牲质量。

**Key figures**

*Framework - Reward fine-tuning with RAM, without and with RefMix. Each column shares one initial noise across the reference model (update 0) and updates 10 and 30. Baseline samples converge to similar l*

![RefMix: Expanding Endpoint Proposals for Diversity-Preserving Reward Fine-Tuning - framework](res/2611.33957_framework.png)

*Result - On-policy contraction in 2D toy flow with nine data modes, of which the two end modes (orange) have high reward. Top: sampling trajectories of the pretrained model, NFT, and RefMix; green se*

![RefMix: Expanding Endpoint Proposals for Diversity-Preserving Reward Fine-Tuning - result](res/2611.33957_result.png)

**Why this ranks #17**: 在线前向匹配会把高奖励模式越收越窄，RefMix 在早期高噪声步用参考模型注入替代端点：同等奖励下多样性比 NFT 基线最高高 44.2%，GenEval 上 RAM 多样性涨 71% 而奖励从 0.822 升到 0.837。

---

### 18. WorldInteract: Controllable Streaming Video Generation for Multi-Material Interactions

**arXiv**: [2611.34730](https://arxiv.org/abs/2611.34730) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_rl` | **Tags**: AIGC-visual, material-aware-rl, streaming-generation, verifiable-reward, multi-material, University of British Columbia | **Categories**: cs.CV | **Pages**: 19

**Authors**: Ahmed Hatem; Caoliwen Wang; Robert Hoang; Siyuan Chen; Spencer Szabados; Zike Wu; Xiyang Tan; Shenyifan Lu; Rafael Bischof; Bernd Bickel; Renjie Liao; Peter Yichen Chen

**Affiliation**: University of British Columbia; Georgia Institute of Technology; ETH Zurich

**Abstract**

> Video world models aim to create interactive physical worlds that capture how diverse materials move and interact. Yet material-dependent dynamics remain underexplored in controllable video generation, limiting reliable control in scenes with different materials. We present WorldInteract, a streaming video generation framework that decomposes cross-material interaction into material-dependent behavior generation and contact response computation. External pushes and contact impulses are expressed through a shared velocity-increment interface, allowing material behaviors learned from interaction-free videos to be reused in interacting scenes. A physics controller predicts contacts and computes velocity increments from estimated masses and restitution coefficients, while a causal generator executes these increments using learned material behaviors. This separation enables cross-material interaction without supervised contact videos spanning diverse material pairings and contact configurations. We train the generator on 30k simulated interaction-free videos spanning 22 material classes and introduce Material-Aware RL, using verifiable physical rewards to refine material behavior and control execution. WorldInteract substantially outperforms state-of-the-art methods on Physics-IQ and delivers more reliable push control on real-world images.

**Key findings**

- **Finding**: Physics-IQ 验证协议下 WorldInteract 得 63.0，次优 Goal Force 48.0、Force Prompting 34.7；真实图像上推力成功率 90%、方向误差 5.2 度。
- **Inference**: 材料行为可以只从无接触视频里学，接触响应交给物理控制器算速度增量，于是跨材料组合不需要成对的接触视频标注。
- **Recommendation**: 先在 3 万条无交互模拟视频（22 类材料）上训练，再用可验证物理奖励微调，比直接堆接触数据省标注。

**Key figures**

*Framework - WorldInteract enables interactions among multiple objects with diverse materials during streaming video generation. All four interactions take place within a single video generation process.*

![WorldInteract: Controllable Streaming Video Generation for Multi-Material Interactions - framework](res/2611.34730_framework.png)

*Result - WorldInteract pipeline. (a) Training. Stage 1 learns material behavior from interaction-free videos with full attention (Sec. 3.1). Stage 2 adapts the generator to causal generation with sce*

![WorldInteract: Controllable Streaming Video Generation for Multi-Material Interactions - result](res/2611.34730_result.png)

**Why this ranks #18**: 把材料行为与接触响应拆开、用可验证物理奖励做 Material-Aware RL：Physics-IQ 验证协议 63.0（次优 Goal Force 48.0），真实图像推力成功率 90%、方向误差 5.2 度。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- aigc_visual axis final count: 18
- Wild-cards in this axis: 0
- Figure assets: 2026-11-30/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-11-30_aigc_visual_entry.md`.
