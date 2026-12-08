# Mine Arxiv Daily Digest - 2026-12-08 (AIGC 视觉生成与编辑 Axis, 16 papers)

**Generated**: 2026-12-08 23:00 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-12-05,2026-12-06,2026-12-07 (announced 2026-12-08 01:00 UTC)

**Batch window**: 2026-12-04T19:00:00Z .. 2026-12-07T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: aigc_visual (16 papers, base 15, cap 20)

**Directions**: aigc_generation (8), aigc_editing (5), aigc_rl (3)

**Selection**: 16 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 图像 / 视频 / 3D / 4D 内容的生成与编辑，以及面向视觉生成的 RL / 偏好优化与奖励模型

**Wild-card**: 0 篇 —— aigc_generation 256 篇、aigc_editing 100 篇、aigc_rl 30 篇够格候选都远超本轴 16 个名额，本轴没有启用任何补位名额，也没有靠邻接方向凑数。

本轴 16 篇，超 base 15 一篇：aigc_generation 8 篇（基准 8）、aigc_editing 5 篇（基准 4）、aigc_rl 3 篇（基准 3）。aigc_editing 的超基准名额来自同轴内让位（它有 6 篇 rel≥9 供给、拿到 5 篇），未跨轴转移。aigc_editing 是连续三轮 0 篇之后第二个有货的轮次——再次印证这一格是供给的周期性波动，不是结构性缺口。

---

## AIGC 生成（图像 / 视频 / 3D / 4D） · `aigc_generation` (8 papers)

8 篇的主线是「算力花在哪」。D²-CFG 证明 CFG 只沿条件 score 与干净图像估计两方向改变密度，正交投影解耦后 SDXL 与 SD3.5 高引导尺度过饱和下降、FID 改善且不需额外前向。OmniDiMM 为 NeRF 权重、UDF、3DGS 提离散 tokenizer，在 1T token、100 万物体、10 亿参数规模统一 1D/2D/3D。少步加速：CoordAE 把图像表示成连续采样坐标，ImageNet 256² 下 130M 模型 gFID 1.67；SADrift 修复少步采样的协方差丢失，10 NFE 的 FID 从 8.35 降到 3.82。规划蒸馏：MoPlan 先生成位移计划再微调视频生成器，半程下落 1.60 秒降到 0.28 秒；HOPD 跨空间长轨迹蒸馏，预训练加 9 GPU 小时把 GenEval 提到 66.55%，标准预训练约 37.73%。

### 1. A Geometric Analysis of Density and Amplitude Coupling in Classifier-Free Guidance

**arXiv**: [2612.05170](https://arxiv.org/abs/2612.05170) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, classifier-free-guidance, density-decoupling, oversaturation, guidance-scale, flow-matching, Rice University | **Categories**: cs.CV | **Pages**: 56

**Authors**: Nicolas Zilberstetin; Kuldeep Purohit; Mojtaba Sahraee-Ardakan; Yuyang Hu; Hossein Talebi; Peyman Milanfar; Mauricio Delbracio

**Affiliation**: Rice University; Google

**Abstract**

> Classifier-Free Guidance (CFG) is an essential tool for conditional generation with diffusion and flow-matching models, but at the high guidance scales where prompt alignment is strongest, it has two side effects. First, it changes the density of the samples, i.e., their likelihood under the model, and with it their level of detail, so that density controls can no longer set the detail independently of guidance. Second, it oversaturates the image. We show that guidance directly changes the density only through its component along the conditional score and, as previously observed, oversaturates the image through its component along the clean-image estimate, which increases the amplitude of that estimate. Existing methods correct at most one of these components, and since the two directions are not orthogonal, correcting one after the other partly undoes the first. We therefore project the update orthogonally to both at once, which yields Density-Decoupled CFG ($\text{D}^2$-CFG), in which the guidance scale controls prompt alignment without directly changing the density, and a separate quantile parameter controls the sample density. We prove that the decoupling is exact for Gaussian data and verify it with exact likelihoods in linear diffusion models of ImageNet. At high guidance scales on SDXL and SD3.5, $\text{D}^2$-CFG reduces oversaturation while matching or slightly improving prompt alignment, and improves FID at the highest scales, with no additional network evaluations. On SD3.5, the projection must be paired with a spherical retraction that controls norm growth; the retraction accounts for most of the improvement, and the projection adds a smaller gain on top.

**Key findings**

- **Finding**: 在 SDXL 的 MS-COCO 5k 上固定 q=0.30，w=20 时标准 CFG 的 FID 为 25.29、饱和度 32.44%，D2-CFG（γ2=0.4）FID 24.79、ImageReward 0.8994；w=7.5 时 D2-CFG（γ2=1.0）饱和度 18.62%，低于标准 CFG 的 22.49%。
- **Inference**: 只有沿条件 score 的分量直接推高 log 密度，而它与造成过饱和的干净估计分量并不垂直，顺序修正会互相抵消，所以必须一次投影掉两者才能真正解耦。
- **Recommendation**: 做高 guidance 采样时把 CFG 直接换成 D2-CFG，把细节档位交给分位数 q，并在流匹配骨干上补一个球面回缩来控制范数增长。

**Key figures**

*Framework - Geometry of the guidance update. The CFG update w∆ϵ has a component orthogonal to the plane V2 = span{ϵc, ˆxc*

![A Geometric Analysis of Density and Amplitude Coupling in Classifier-Free Guidance - framework](res/2612.05170_framework.png)

*Result - Exact likelihoods in the linear diffusion model (D = 12,288; w = ˜w −1). (a) ∆z(w, q) (Section 4.1): median over four classes and q ∈{0.05, 0.95}, band = min–max; gray line: one standard uni*

![A Geometric Analysis of Density and Amplitude Coupling in Classifier-Free Guidance - result](res/2612.05170_result.png)

**Why this ranks #1**: CFG 的密度漂移与过饱和分别来自沿条件 score 和沿干净图估计的两个分量，本文一次性正交投影同时去掉两者、把密度交给分位数 q 单独控制；在 D=12,288 的 ImageNet 线性扩散模型上用精确似然验证解耦，在 SDXL 的 MS-COCO 5k 上 w=20 时 FID 由 25.29 降到 24.79、饱和度由 32.44% 降到 31.40%，且不增加网络调用。

---

### 2. OmniDiMM: Bridging 1D, 2D, and 3D with Any-to-Any Multimodal Modeling

**arXiv**: [2612.09231](https://arxiv.org/abs/2612.09231) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, any-to-any, 3d-tokenization, multimodal-masking, novel-view-synthesis, vq-vae, Swiss Federal Institute of Technology | **Categories**: cs.CV, cs.LG | **Pages**: 40

**Authors**: Jason Toskov; Oriol Barbany; Rishubh Singh; Jinya Sakurai; Efe Tarhan; Oğuzhan Fatih Kar; Roman Bachmann; Amir Zadeh; Jesse Allardice; Chuan Li; Carme Torras; Afshin Dehghan

**Affiliation**: Swiss Federal Institute of Technology Lausanne (EPFL); IRI, CSIC–UPC; Apple; Lambda AI

**Abstract**

> The physical world is spatially three-dimensional, yet existing large-scale multimodal models are often built mostly around 1D, 2D and 2.5D modalities. To move toward a more complete and actionable understanding of physical reality, methods that natively model and generate across 1D, 2D, and 3D modalities are desirable. We present OmniDiMM, an any-to-any foundation model trained on diverse 3D including meshes, Gaussian splats, voxels, and NeRFs; 2D such as images; and 1D modalities like text. We develop tokenizers for diverse 3D modalities, such as triplanes of NeRF weights, UDFs, and 3DGS, that convert them into discrete tokens, which enables multimodal masked modeling for joint training. Out of the box, OmniDiMM can directly perform standard tasks such as novel-view image synthesis and 3D generation from images, where it matches or outperforms existing specialized methods. As an any-to-any model, it can also convert between different 3D representations, such as NeRF weights and UDFs, and generate various 3D modalities from 2D inputs, including DINOv2 features and surface normals. Joint training across 3D modalities also leads to improved transfer performance on downstream tasks such as grasping, classification, and object pose prediction. We scale to 1T tokens across 1M objects and a 1B-parameter model. Pretrained models, training code, and the multimodal dataset are available on the project page at https://omnidimm.epfl.ch/

**Key findings**

- **Finding**: OmniDiMM 是 1B 参数模型，在 Objaverse-XL 的 1M 物体子集上训练了 1T token，训练时强掩码、只保留约 2% 的 token 作为编码器输入，每步从 512 个条件 token 预测 512 个目标 token。
- **Inference**: 跨 1D/2D/3D 的统一离散 token 空间让一个模型直接做 NeRF 权重转 UDF、图像生成法线这类原本需要专用模型的任务，3D 生成因此退化成多模态填空。
- **Recommendation**: 需要新视角合成或从图像出 3D 时可先拿它的预训练权重跑零样本基线，再和专用 3D 生成模型对比，避免先自建模态 tokenizer。

**Key figures**

*Framework - We introduce OmniDiMM, an any-to-any model that jointly processes a diverse set of 1D, 2D and 3D modalities. OmniDiMM can predict any modality conditioned on any one (or multiple) other moda*

![OmniDiMM: Bridging 1D, 2D, and 3D with Any-to-Any Multimodal Modeling - framework](res/2612.09231_framework.png)

*Result - Text, images, depth maps, and surface normals are views of a shared 3D physical reality. Most ex- isting FMs have been trained on data representing these (comparatively lossy) 1D and 2/2.5D*

![OmniDiMM: Bridging 1D, 2D, and 3D with Any-to-Any Multimodal Modeling - result](res/2612.09231_result.png)

**Why this ranks #2**: 自建 7 种 3D 模态 tokenizer 把 NeRF 权重、UDF、3DGS、体素等压成离散 token，把 1D 文本、2D 图像与 3D 表示统一进一个掩码建模目标；在 Objaverse-XL 的 1M 物体子集上以 1T token 训练 1B 参数模型，每步由 512 个条件 token 预测 512 个目标 token，可直接做新视角合成与从图像生成 3D。

---

### 3. Self-Cleaning Diffusion Models

**arXiv**: [2612.09537](https://arxiv.org/abs/2612.09537) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, heterogeneous-data, transport-map, ood-data, noise-injection, diffusion-training, MIT | **Categories**: cs.AI, cs.CV, cs.LG | **Pages**: 39

**Authors**: Adrian Rodriguez-Munoz; Adam Klivans; Antonio Torralba; Constantinos Daskalakis; Giannis Daras

**Affiliation**: MIT, Department of Electrical Engineering and Computer Science; UT Austin, Department of Computer Science

**Abstract**

> We present Self-Cleaning Diffusion, a principled and effective framework for training diffusion models from heterogeneous data. In many domains, high-quality data is scarce or expensive to collect, while low-quality and out-of-distribution (OOD) data is abundant. Leveraging these ubiquitous samples is critical for scaling generative models. Still, principled techniques remain elusive, leaving practitioners to rely on simple heuristics such as high-quality finetuning or explicit quality conditioning. Self-Cleaning Diffusion bridges this gap by decoupling data correction from prior learning. We first train a transport map between the abundant OOD and the limited in-distribution samples. We then train an unconditional generative prior on a mixture of the few in-distribution samples and noisy versions of the transported points. Crucially, this noise injection prevents learning errors in the transport map from propagating to the generative prior. Theoretically, we demonstrate that transporting OOD samples towards the empirical proxy reduces the distance to the underlying distribution under mild assumptions. Empirically, we achieve state-of-the-art results across a diverse range of settings, from mitigating synthetic corruptions to increasing diversity and transcending dataset quality.

**Key findings**

- **Finding**: 90% 雾化 ImageNet 设定下只用传输映射时 FID 为 11.12、DINOv2 FD 为 371.91；再加噪后（σmin=0.397）FID 降到 10.19、DINOv2 FD 降到 288.15，结果与全干净训练只差 0.06 个 FID 点。
- **Inference**: 传输映射会把 OOD 样本搬到位但同时引入偏差，加噪等于把这段偏差平均掉，所以传输与加噪两步缺一不可；这也解释了纯噪声类方法在低频雾化污染上会退化成过滤。
- **Recommendation**: 面对脏数据先学传输映射再按噪声水平混合训练，别直接用高质量微调或质量条件这类启发式替代，后者没有偏差-方差上的保证。

**Key figures**

*Framework - Visual illustration of our algorithm. In stage 1, we fit a transport map T between a large set of OOD samples (blue points) and a small set of in-distribution samples (green points). The tra*

![Self-Cleaning Diffusion Models - framework](res/2612.09537_framework.png)

*Result - Geometric picture of geodesic paths between the empirical ˆp0, the OOD q0 and the target density p0.*

![Self-Cleaning Diffusion Models - result](res/2612.09537_result.png)

**Why this ranks #3**: 把数据纠错与先验学习解耦：先用传输映射把大量 OOD 样本搬到干净分布附近，再把搬过的点加噪后与少量干净样本混合训练无条件扩散，噪声阻断传输误差回传；在 90% 雾化 ImageNet 上 FID 由仅用搬运的 11.12 降到 10.19，与全干净训练只差 0.06 个 FID 点。

---

### 4. CoordAE: Representing Images as Coordinates for $E^4$fficient Reconstruction and Generation

**arXiv**: [2612.10521](https://arxiv.org/abs/2612.10521) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, coordinate-representation, autoencoder, feature-grid, few-step-sampling, flow-matching, Shenzhen University | **Categories**: cs.AI, cs.CV | **Pages**: 24

**Authors**: Weichen Yang; Sifan Zhou; Yiwei Gao; Linrui Xu; Ping Nie; Xin Meng; Ming Li; Richard Yu

**Affiliation**: Shenzhen University; Guangdong Laboratory of Artificial Intelligence and Digital Economy (SZ); Southeast University; The Chinese University of Hong Kong Shenzhen; Central South University

**Abstract**

> Diffusion transformers have advanced image generation through scalable architectures, improved learning objectives, and representation alignment. However, preserving more image detail in higher-dimensional latents can make their distributions harder to learn, while compensating with larger generators and longer training increases computational cost. This trade-off motivates image representations that support expressive decoding with compact generative variables. We introduce CoordAE, an image autoencoder that represents images as continuous sampling coordinates in shared learned feature grids. A flow-based Diffusion Transformer generates the coordinates, after which local bilinear interpolation constructs features for image decoding. This design places grid-based feature construction outside the iterative generative process and allows decoding features to expand without increasing the coordinate dimension. Multiple grid reads provide feature capacity at a fixed coordinate budget, while Gaussian coordinate perturbation trains reconstruction around encoded sampling locations. We examine the resulting quality--resource trade-offs through an $E^4$ perspective covering representation size, generator parameter count, training budget, and sampling cost. Reconstruction and generation ablations support the proposed design, complemented by visualizations of sample evolution during training. On ImageNet at $256^2$ resolution, CoordAE achieves a gFID of 1.67 with a 130M generative model and gFID of 1.45 with only 10 steps of sampling.

**Key findings**

- **Finding**: 130M 参数生成器在 ImageNet 256×256 上 gFID 为 1.67，已接近该验证集自身的 1.68；只用 10 步采样可达 1.45，而模型操作在 16×16 网格、每格四对坐标上。
- **Inference**: 把网格特征构造挪到迭代生成之外后，坐标维度不必随解码特征变宽而增加，因此 130M 的 DiT-Base 规模也能压住分布级质量。
- **Recommendation**: 自建图像自编码器时优先试坐标加共享网格的表征，把特征容量与坐标预算解耦，再按采样步数与生成器参数量一起算账。

**Key figures**

*Framework - CoordAE based image generation exhibits both training and generation efficiency. Top left: Fast training convergency; Bottom left: Fewer sampling steps for generation; Right: Visual quality*

![CoordAE: Representing Images as Coordinates for $E^4$fficient Reconstruction and Generation - framework](res/2612.10521_framework.png)

*Result - Overview of CoordAE. (a) The encoder predicts 2D coordinates for the input image. During training, we copy these coordinates and add Gaussian noise to sample multiple shared feature grids. B*

![CoordAE: Representing Images as Coordinates for $E^4$fficient Reconstruction and Generation - result](res/2612.10521_result.png)

**Why this ranks #4**: 图像不压成 latent 向量而是压成共享特征网格上的连续采样坐标，由流匹配 DiT 只生成坐标、再用双线性插值构造解码特征；ImageNet 256×256 上 130M 生成器 gFID 1.67，接近验证集自身的 1.68，只用 10 步采样就到 1.45。

---

### 5. Decide Motion Before Pixels: Planning Object Motion for Image-to-Video Generation

**arXiv**: [2612.10531](https://arxiv.org/abs/2612.10531) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, image-to-video, motion-planning, physics-consistency, counterfactual-prompts, video-generation, Nanjing University | **Categories**: cs.CV | **Pages**: 26

**Authors**: Ruoliu Yang; Baiang Li; Xin Lin; Wei Xiong; Felix Heide

**Affiliation**: Nanjing University; Princeton University; UC San Diego; NVIDIA

**Abstract**

> Image-to-video (I2V) generation predicts how a scene evolves from an image and a text prompt. Current I2V models often generate incorrect motion despite realistic frames. On PisaBench, objects generated by Wan2.2-I2V-A14B take a median of 1.60,s to fall half of the real drop, against 0.23,s in the real videos. Five open-source models show three further failures: Inertia, ignoring opposite prompts; Confabulation, inventing hands or objects; and Entanglement, coupling camera and object motion. We attribute all four to one missing decision: no component explicitly decides which object moves and where it goes. MoPlan makes this decision before generating pixels. Stage 1 predicts a motion plan: the displacement of every first-frame object over four seconds in first-frame coordinates without camera motion. It learns from measured real motion, simulated motion and counterfactual pairs in which only the text decides which object moves. Stage 2 fine-tunes a video generator to follow measured plans, and Stage 3 adapts it to predicted plans with a trajectory reward. Under the same generation protocol, MoPlan cuts the half-fall time of Wan2.2-I2V-A14B from 1.60,s to 0.28,s and raises its Physics-IQ Verified score from 31.8 to 41.4, the highest among the methods we compare. It also improves \wanA on RigidBench and leads Morpheus in physical invariance (0.781).

**Key findings**

- **Finding**: 真实视频里物体落下一半落差的中位时间只有 0.23 s，Wan2.2-I2V-A14B 要 1.60 s；MoPlan 压到 0.28 s，Physics-IQ Verified 由 31.8 升到 41.4，Morpheus 物理不变性 0.781。
- **Inference**: 惯性、幻觉出人手或物体、相机与物体运动耦合这三类失败都源于没有显式决定运动归属，先做运动规划再渲染像素能同时消掉它们。
- **Recommendation**: 做 I2V 时先接一个运动规划模块给出逐物体位移，再用轨迹奖励微调生成器，不要指望纯像素端到端自己学出物理一致性。

**Key figures**

*Framework - Three motion failures. With matched inputs and seeds, Wan2.2-I2V-A14B shows (a) Inertia, (b) Confabulation and (c) Entan- glement. MoPlan (Ours) follows opposite prompts, does not invent peo*

![Decide Motion Before Pixels: Planning Object Motion for Image-to-Video Generation - framework](res/2612.10531_framework.png)

*Result - Text-controlled motion plans. Top: one held-out syn- thetic scene with three prompts and ground-truth motions. Bot- tom: predicted plans for one real scene under two prompts. Gray: other mov*

![Decide Motion Before Pixels: Planning Object Motion for Image-to-Video Generation - result](res/2612.10531_result.png)

**Why this ranks #5**: 把「哪个物体往哪动」的决策从像素生成里抽出来，先在首帧坐标系预测未来 4 秒的逐物体位移，再让视频生成器按测得/预测的计划渲染；PisaBench 上 Wan2.2-I2V-A14B 落下一半真实落差的中位时间从 1.60 s 缩到 0.28 s，Physics-IQ Verified 从 31.8 升到 41.4。

---

### 6. Hands-on Policy Distillation for Diffusion

**arXiv**: [2612.10977](https://arxiv.org/abs/2612.10977) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, policy-distillation, long-trajectory, jump-backpropagation, geneval, teacher-student, ByteDance | **Categories**: cs.CV, cs.LG | **Pages**: 38

**Authors**: Kuanning Wang; Tianyi Xu; Chuyu Shen; Shengqian Li; Yanwei Fu; Qi Dong; Xu Cai

**Affiliation**: ByteDance; Fudan University

**Abstract**

> We study cross-space long-trajectory distillation, a setting that has received limited research attention despite its substantial potential to advance diffusion models across both pretraining and post-training. In this setting, diffusion students inherit generative skills from pretrained teachers while preserving their original sampling schedules. Nonetheless, backpropagating supervision from generated samples through long denoising trajectories remains challenging, as increasing computation alone does not ensure steady convergence, a limitation also well known in Reinforcement Learning (RL) when optimizing rewards on final outputs. We present Hands-on Policy Distillation (HOPD), which achieves stable learning even with a small backward budget by matching distributions in teacher space. At its core is Additive Jump Backpropagation (AJB), a novel method that approximates trajectory outputs with bounded error using sparsely selected rollout steps and propagates supervision through independent local gradients. Moreover, AJB extends to and improves conventional step distillation and RL. Experiments demonstrate effective knowledge transfer even between vastly different models, e.g., from 22B LTX-2.5 to a 1.3B Wan2.1 student. Notably, incorporating HOPD during pretraining boosts the GenEval score to 66.55% in just 9 additional GPU-hours, while standard pretraining from the same checkpoint hovers around 37.73% despite about ten times as much compute. Our project page is available at https://sressers.github.io/HOPD

**Key findings**

- **Finding**: 同一 checkpoint 上续训，HOPD 用 9.85 GPU 小时（含预热）把 GenEval 从 29.69% 提到 66.55%，普通流匹配续训用 93.22 GPU 小时只到 37.73%；100 次 HOPD 更新后分数在 64.06%–66.64% 之间波动。
- **Inference**: 长轨迹蒸馏的瓶颈是把终点误差送回 N 步 rollout 的梯度，AJB 用稀疏选点加局部梯度把反向预算压到常数级，所以算力省约一个数量级仍能稳定收敛。
- **Recommendation**: 跨尺寸甚至跨架构做蒸馏时优先用 AJB 这类选点加局部梯度的方法，并按记录的训练成本而不是按步数来对比各方案。

**Key figures**

*Framework - HOPD for pre- and post-training. Each side-by-side comparison shows student outputs before (left) and after (right) HOPD. Left: Video frames from Wan2.1-1.3B before and after distillation fr*

![Hands-on Policy Distillation for Diffusion - framework](res/2612.10977_framework.png)

*Result - Overview of HOPD. AJB reconstructs the endpoint ey0 from K detached states selected from an N-step student rollout. The fixed differentiable bridge B maps both endpoints into teacher space.*

![Hands-on Policy Distillation for Diffusion - result](res/2612.10977_result.png)

**Why this ranks #6**: 跨空间长轨迹蒸馏：AJB 从 N 步学生 rollout 里稀疏挑 K 个离散步近似终点、只回传独立局部梯度，让 22B 的 LTX-2.5 能教 1.3B 的 Wan2.1；预训练阶段只加 9.85 GPU 小时就把 GenEval 从 29.69% 抬到 66.55%，而普通流匹配续训花 93.22 GPU 小时才到 37.73%。

---

### 7. Inference-Time Self-Aligned Drift for Few-Step Flow Matching

**arXiv**: [2612.11580](https://arxiv.org/abs/2612.11580) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, few-step-sampling, flow-matching, stochastic-refinement, ou-transition, inference-time, South China University of Technology | **Categories**: cs.CV, cs.LG, stat.ML | **Pages**: 23

**Authors**: Shigui Li; Jian Xu; Wei Chen; Junmei Yang; Fei Wang; Daiguo Zhou; Delu Zeng

**Affiliation**: South China University of Technology; MiLM Plus, Xiaomi Inc.; AIP, RIKEN

**Abstract**

> Flow Matching (FM) provides an efficient formulation for continuous-time generative modeling through deterministic transport. However, coarse ordinary differential equation (ODE) inference can suppress variation in the generated distribution when sampling is reduced to only a few steps. Stochastic differential equation (SDE) sampling offers a source of random fluctuations, but simply adding isotropic noise to a coarse update cannot generally restore the lost covariance. To improve few-step generation, we propose Self-Aligned Drift (SADrift), an inference-time framework that combines a velocity-history drift correction with local stochastic refinement. Specifically, SADrift forms the drift from the difference between the current velocity and a moving average of past predictions, and integrates it with Gaussian fluctuations through an exact local Ornstein--Uhlenbeck transition whose noise scale is calibrated from the model's response to previous sampling perturbations. For linear FM, we quantify the covariance omitted by a population Euler step and relate it to velocity changes along the flow. By accounting for stochastic history and calibration bias, we derive conditions for reducing the leading local covariance error. The refinement requires no retraining, external guidance models, or additional neural function evaluations (NFE). On ImageNet-256 with pretrained SiT-XL/2, SADrift reduces Euler FID from 8.35 to 3.82 at 10 NFE and achieves FID 2.00 with Heun2 at 20 steps. It also improves VBench temporal consistency scores on few-step video generation with a distilled Wan2.1 pipeline.

**Key findings**

- **Finding**: ImageNet-256 上 SiT-XL/2 用 Euler 采样，5 NFE 时 FID 由 52.64 降到 19.06（降 63.8%），10 NFE 时由 8.35 降到 3.82（降 54.3%）；Heun2 在 20 步达到 FID 2.00，超过同骨干 250 步的 2.06。
- **Inference**: 少步时画质塌陷主要来自条件均值集中导致的协方差丢失，而速度历史外推与按响应的噪声标定恰好补回这部分协方差，且不需要额外的模型求值。
- **Recommendation**: 用现成的流匹配模型做少步采样时可直接叠这套推理期修正，先在 5–10 NFE 区间验证收益，再决定要不要重训蒸馏。

**Key figures**

*Result - VBench evaluation scores for the Wan2.1 baseline and SADrift at 4 NFE.*

![Inference-Time Self-Aligned Drift for Few-Step Flow Matching - result](res/2612.11580_result.png)

**Why this ranks #7**: 少步流匹配采样会把分布方差压没，本文用当前速度与历史均值之差构造漂移修正，再按模型对采样扰动的响应标定噪声尺度，用局部 Ornstein-Uhlenbeck 转移注入随机性；ImageNet-256 上 SiT-XL/2 的 Euler FID 在 10 NFE 从 8.35 降到 3.82，无需重训也不增加 NFE。

---

### 8. How Should We Scale Visual Generation at Test Time? Depth, Breadth, and Hybrid Strategies

**arXiv**: [2612.11710](https://arxiv.org/abs/2612.11710) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, test-time-scaling, compositional-generation, adaptive-routing, prompt-adherence, cost-allocation, Carnegie Mellon University | **Categories**: cs.AI, cs.CV, cs.LG, cs.RO | **Pages**: 40

**Authors**: Shantanu Jaiswal; Mihir Prabhudesai; Nikash Bhardwaj; Zheyang Qin; Amir Zadeh; Chuan Li; Katerina Fragkiadaki; Deepak Pathak

**Affiliation**: Carnegie Mellon University; Lambda

**Abstract**

> Test-time scaling is increasingly used to improve visual generation, yet it remains unclear how best to select and combine scaling strategies given their tradeoffs in accuracy, latency, throughput, compute cost, and visual quality. We study this question by systematically evaluating test-time strategies including sampler-depth scaling, breadth-oriented parallel sampling, step-by-step construction, iterative refinement, and hybrid breadth-depth policies for compositional text-to-image generation. Our results show that the preferred strategy depends on prompt complexity and cost assumptions: parallel sampling remains competitive for simpler prompts and high-throughput settings, while iterative refinement becomes increasingly useful as prompts require more object, spatial, numeric, and relational bindings. Surprisingly, step-by-step generation does not consistently inherit the benefits of step-by-step reasoning in language models, since early visual decisions about field of view, layout, scale, and resolution can constrain later edits. Across fixed budgets, our proposed hybrid policies often provide the strongest accuracy-cost tradeoff through combinations of exploration, construction, and refinement. With only an 8-step Qwen-Image-2.1-Turbo and Inkling 2 Mini, our best hybrid policy beats GPT-Image-2.6 (flare) in prompt adherence on GenEval2 and T2I-CoReBench, and matches Nano Banana 2 and Pro on the latter, at lower cost per prompt. Finally, we show that refinement-based scaling is bottlenecked by verifier and editor reliability, and that adaptive routing can recover much of the benefit of fixed hybrid policies at lower average cost in a proof-of-concept study on Qwen-Image. Together, our findings provide practical guidance for scaling test-time compute in visual generative models.

**Key findings**

- **Finding**: 混合策略在 GenEval2 上得 82.5，对 GPT-Image-2.6 的 80.2；在 T2I-CoReBench 上 87.9 对 82.3，与 Nano Banana 2/Pro 的 88.2 基本持平；自适应路由再把生成器算力降低 18.4%，全解率与固定混合策略相差不到 1 个百分点。
- **Inference**: 逐步生成不像语言模型的逐步推理那样稳定增益，因为早期定下的视角、布局与分辨率会限制后续修改，深度扩展的收益因此受制于验证器与编辑器的可靠性。
- **Recommendation**: 先按 prompt 复杂度选广度或精修，再用路由器按预算自适应分配，把预算更多留给需要多重物体与关系绑定的 prompt。

**Key figures**

*Framework - Different test-time scaling strategies for visual generation under a given compute budget. Compute can be allocated to more denoising steps, parallel seed generation with verifier selection,*

![How Should We Scale Visual Generation at Test Time? Depth, Breadth, and Hybrid Strategies - framework](res/2612.11710_framework.png)

**Why this ranks #8**: 把测试期算力当成预算分配问题，系统对比深度、并行广度、逐步构造、迭代精修与混合策略；8 步 Qwen-Image-2.1-Turbo 加 3.4B 激活的 Inkling 2 Mini 组成的混合策略在 GenEval2 上得 82.5、超过 GPT-Image-2.6 的 80.2，每 prompt 成本还低 35%–71%。

---

## AIGC 编辑（指令编辑 / 修补 / 个性化） · `aigc_editing` (5 papers)

5 篇覆盖重光照、局部编辑、翻译、3D 修复与时序编辑。重光照：GLOSS-Relight 用首帧几何加文本光照参数编码源相对光照，单次 DiT 前向预测重光照 latent，300 对基准 PSNR 提升 5.96 dB、LPIPS 降 47.1%。免训练局部编辑：EditableWorlds 让编辑区外像素全部保留，而全量重生成中位会改动这些像素的 96.7%，局部更新因此少重算 81% 到 99% 的窗口。翻译：CycleDrift 把两个单步生成器在 cycle consistency 与非对抗分布匹配下耦合，六项翻译任务与 SOTA 相当而快 296 倍。三维修复：GeoFix 在多视图几何模型的潜空间用扩散修稀疏视角 3DGS 渲染，DL3DV 留出集 PSNR 20.44 dB，此前最好 18.13。时序编辑：ProxyEditor 让 coding agent 写 3D 代码代理做规划、只渲染 edit-local 结构 delta，OmniEdit-Bench 整体提升 27.2%。

### 9. GLOSS-Relight: Geometry-Anchored Lighting Conditioning for One-Step Video Relighting with Source-Guided Temporal Stabilization

**arXiv**: [2612.03474](https://arxiv.org/abs/2612.03474) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-visual, video-relighting, lighting-control, one-step-generation, temporal-consistency, geometry-anchored, Transsion | **Categories**: cs.CV | **Pages**: 14

**Authors**: Runqi Meng; Zonghao Lin; Anqi Tang; Ziyang Zong; An Yan; Yingfang Zhu; Fengjie Zhu; Leilei Cao

**Affiliation**: Transsion; University of Electronic Science and Technology of China; Sun Yat-sen University

**Abstract**

> Video relighting modifies scene illumination while preserving the content and motion of the source video. Text provides an intuitive way to specify lighting direction and atmosphere, yet achieving spatially accurate illumination changes and temporal consistency under scene motion remains challenging. We present GLOSS-Relight, a text-guided framework that integrates geometry-anchored lighting conditioning, one-step generation, and source-guided temporal stabilization. Specifically, we propose a Geometry-Anchored Relative Lighting Buffer (GeAR-Buffer) that combines first-frame geometry with text-specified lighting parameters to encode source-relative illumination changes and directional surface responses. Conditioned on the GeAR-Buffer, our one-step relighting model then predicts the relit latent directly from the source latent in a single diffusion transformer evaluation. Finally, source-guided temporal stabilization exploits optical flow from the source video to align neighboring relit frames, suppress residual flicker, and selectively restore high-resolution details. We evaluate GLOSS-Relight on two benchmarks. On the 300-case paired benchmark, GLOSS-Relight improves PSNR by 5.96 dB and reduces LPIPS by 47.1% relative to the strongest evaluated baseline on both metrics, using lighting recipes fitted to the first reference frame. On 120 unpaired DAVIS cases, qualitative results demonstrate control over lighting direction and atmosphere using only the source video and a text prompt. For 81-frame clips, GLOSS-Relight achieves a 2.85x speedup in model inference over the fastest evaluated baseline.

**Key findings**

- **Finding**: 300 组配对基准上相对最强基线 LiveLight，PSNR 高 5.96 dB、LPIPS 低 47.1%、Dense L2 Error 低 29.7%；单次 DiT 求值的延迟是每段 23.14±0.16 s，而最快的 UniLumos-1.3B 要 66.01±0.19 s。
- **Inference**: 几何锚定的相对光照条件把光照该怎么改从生成模型的黑箱里拿出来交给显式缓冲，源引导的时序稳定又能顺手补回细节，因此一步生成也能保住时间一致性。
- **Recommendation**: 做视频重光照时优先用文本加几何条件一步生成，再用源视频光流做时序对齐，而不是去微调多步扩散的重光照模型。

**Key figures**

*Framework - Overview and evaluation of GLOSS-Relight. (a) The proposed framework and representative text-guided relighting results. (b) GLOSS-Relight receives the highest mean rating for overall visual*

![GLOSS-Relight: Geometry-Anchored Lighting Conditioning for One-Step Video Relighting with Source-Guided Temporal Stabilization - framework](res/2612.03474_framework.png)

*Result - Dataset construction and statistics. (a) Content diversity across human, animal, and landscape scenes. (b) Examples of multiple directional and atmospheric lighting conditions applied to the*

![GLOSS-Relight: Geometry-Anchored Lighting Conditioning for One-Step Video Relighting with Source-Guided Temporal Stabilization - result](res/2612.03474_result.png)

**Why this ranks #9**: 文本指定光照后先在首帧几何上合成相对光照缓冲，编码源相对照明变化与方向性表面响应，再让单个 diffusion transformer 一步预测重光照 latent，最后用源视频光流对齐相邻帧；300 组配对基准上 PSNR 比最强基线高 5.96 dB、LPIPS 低 47.1%，81 帧片段的模型推理快 2.85 倍。

---

### 10. EditableWorlds: Editing Infinite Diffusion Worlds Without Retraining

**arXiv**: [2612.05581](https://arxiv.org/abs/2612.05581) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-visual, world-editing, training-free, local-editing, edit-history, cache-reuse, University of Illinois Urbana-Champaign | **Categories**: cs.AI, cs.CV, cs.GR | **Pages**: 20

**Authors**: Vardhan Dongre; Chirag Jitendra Chandnani; Songwen Chen; Ryan A. Rossi; John Reid; Dilek Hakkani-Tür

**Affiliation**: University of Illinois Urbana-Champaign; Zillow

**Abstract**

> Diffusion models can generate large and diverse worlds, but making persistent edits to specific regions remains difficult. We introduce EditableWorlds, a training-free framework for making local, persistent edits to diffusion-generated worlds using natural language. EditableWorlds represents a world with a seed and an ordered edit history. It updates the desired region while reusing unaffected content and recomputing only the parts needed for the edit. In terrain experiments, EditableWorlds meets the fidelity criterion against full regeneration on the four scored edit families and roughly halves the median boundary score of feathered pasting. In terrain comparisons, EditableWorlds preserves every pixel outside the edit footprint, while full regeneration changes a median of 96.7\% of those pixels by at least one metre. Replay matches from-scratch output in all 100 tested edit histories. Local updates regenerate about 81\% to 99\% fewer windows than full regeneration across the tested edit sizes. We also study the trade-off between following an edit closely and preserving the character of the generated terrain. We extend the approach to a Stable Diffusion canvas and use edited Minecraft worlds to study embodied-agent learning. EditableWorlds offers a practical way to create and modify persistent worlds without retraining the underlying model.

**Key findings**

- **Finding**: 小/中/大三种编辑下局部更新分别只重算 283、1042、8966 个窗口，对应完整重生成的 19618、33314、47010 个，减少 98.6%、96.9%、80.9%；人评中复合方案真实度胜率 73%、接缝报告率 17%。
- **Inference**: 世界被建模成种子与编辑历史的函数后，下游依赖可以被追踪并让受影响的缓存失效，所以局部编辑的代价从整景重生成降到只重算受影响的窗口。
- **Recommendation**: 需要反复微调同一个生成世界时走带编辑历史的局部更新流程，而不是每次从头重生成，能同时省算力和保住场景的一致性。

**Key figures**

*Framework - Edit locality and replay for selected world generators and 3D scene editors. The horizontal axis measures changes outside the edit region, and the vertical axis measures variation on replay.*

![EditableWorlds: Editing Infinite Diffusion Worlds Without Retraining - framework](res/2612.05581_framework.png)

*Result - EditableWorlds turns a seeded world into a function of the seed and an edit log. A typed edit is composited into the coarse terrain, tiles that depend on it are regenerated, and leaving the*

![EditableWorlds: Editing Infinite Diffusion Worlds Without Retraining - result](res/2612.05581_result.png)

**Why this ranks #10**: 把生成的世界表示成「种子加有序编辑历史」的函数，自然语言改一处时只重算受影响的窗口、其余复用缓存，无需重训底层模型；地形实验里完整重生成会改动编辑区外 96.7% 的像素（按至少 1 米变化计），而局部更新保留区外像素并少重算 81%–99% 的窗口。

---

### 11. CycleDrift: One-Step Unpaired Image Translation with Drifting Models

**arXiv**: [2612.07383](https://arxiv.org/abs/2612.07383) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-visual, unpaired-translation, one-step-generation, cycle-consistency, drifting-models, real-time, Computer Vision Center | **Categories**: cs.CV | **Pages**: 22

**Authors**: Diego Hernández Antón; Serkan Sulun; Yuanzhi Zhu; Muhammad Atif Butt; Joost van de Weijer

**Affiliation**: Computer Vision Center; Universitat Autònoma de Barcelona; École Polytechnique

**Abstract**

> Cycle consistency unlocked unpaired image translation; however, diffusion models cannot leverage it directly due to the prohibitive cost of backpropagating through iterative denoising steps. In contrast, recent drifting models generate images in a single function evaluation without adversarial losses, making end-to-end cycle constraints computationally practical. We therefore introduce CycleDrift, combining diffusion-grade visual quality with efficient one-step generation for unpaired translation. We realize CycleDrift by coupling two single-step generators under cycle consistency and a non-adversarial distribution-matching objective. As this results in deterministic mappings, we further propose CycleDrift-Z to enable multimodality by conditioning on discrete latent codes, interpolable for intermediate styles. Lightweight encoders recover these latents during training, eliminating the discriminators and regularization terms continuous approaches use for latent codes. Across six translation tasks on AFHQ and CelebA-HQ, CycleDrift matches the realism of the state-of-the-art diffusion translator in both metrics and user preference while running $296\times$ faster. Furthermore, CycleDrift-Z achieves diverse, code-consistent translations without sacrificing quality or speed. The code is available at https://github.com/Diiego-HA/CycleDrift.

**Key findings**

- **Finding**: CycleDrift 每张图 30.4 ms，比 CycleDiff 快 296 倍、比 CycleGAN-Turbo 快 2.7 倍；在 CelebA-HQ 上 FID 还比 CycleDiff 低 28% 与 24%，CycleDrift-Z 只额外增加 2% 延迟与 0.17 GB 显存。
- **Inference**: 单步生成让循环一致性的端到端反传变得可行，而非对抗式的分布匹配又避免了判别器带来的训练不稳，于是扩散级的视觉质量与一步推理可以兼得。
- **Recommendation**: 需要实时或高吞吐的图像域迁移时优先试 drifting 单步模型，再配离散潜码拿到多样且风格一致的输出。

**Key figures**

*Framework - Drifting enables efficient, adversarial-free image translation. Mean CMMD over six translation tasks on AFHQ and CelebA-HQ (faint markers denote individual tasks) versus generation latency.*

![CycleDrift: One-Step Unpaired Image Translation with Drifting Models - framework](res/2612.07383_framework.png)

*Result - Cycle consistency: adversarial vs. drifting. Adver- sarial models use the CycleGAN architecture [78]; drifting ones, ours. GAN and Drifting are trained without cycle consistency (Lcyc), Cycl*

![CycleDrift: One-Step Unpaired Image Translation with Drifting Models - result](res/2612.07383_result.png)

**Why this ranks #11**: 把两个单步 drifting 生成器在循环一致性约束下耦合，绕开对迭代去噪反传的高昂代价，得到一步输出、非对抗式的配对图像翻译；AFHQ 与 CelebA-HQ 的六个翻译任务上真实度与 SOTA 扩散翻译器 CycleDiff 相当，速度快 296 倍（每张 30.4 ms）。

---

### 12. GeoFix: Repairing Sparse-View 3DGS Renders with Multi-View Geometric Diffusion

**arXiv**: [2612.08438](https://arxiv.org/abs/2612.08438) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-visual, 3dgs-repair, geometric-diffusion, sparse-view, novel-view-synthesis, multi-view-consistency, University of Maryland | **Categories**: cs.CV, cs.GR | **Pages**: 26

**Authors**: Tanushree Banerjee; Inbum Park; Pranav Asthana; Abhinav Shrivastava; Matthias Zwicker

**Affiliation**: University of Maryland, College Park; Vamana AI

**Abstract**

> Sparse-view 3D Gaussian splatting (3DGS) renders often suffer from floaters, blur, and missing geometry. Diffusion models adapted to refine 3DGS renders can mitigate such artifacts. However, refiners built on single-view or video diffusion models lack explicit geometric supervision and can hallucinate content inconsistent with the training views. We introduce GeoFix, which instead refines renders in the latent space of a geometric foundation model trained on multi-view 3D reconstruction tasks. This provides a geometry-aware representation for relating the degraded render to the training views. GeoFix also warps all training views into the target camera and uses the resulting pixel-aligned image, together with the nearest training views, to guide refinement. Our approach achieves state-of-the-art performance across a range of metrics and datasets, with the highest PSNR on the held-out DL3DV test set (20.44 vs. 18.13 dB for the best prior method) and on six unseen datasets, with the largest gains on nuScenes (19.89 vs. 17.54 dB) and RealEstate10K (23.36 vs. 21.17 dB).

**Key findings**

- **Finding**: DL3DV 测试集上 PSNR 20.44 dB，最佳先前方法 18.13 dB，输入渲染只有 16.53 dB；未见数据集里 nuScenes 为 19.89 对 17.54 dB、RealEstate10K 为 23.36 对 21.17 dB。
- **Inference**: 单视图或视频扩散缺少显式几何监督，容易幻觉出与训练视角不一致的内容，而几何基础模型的隐空间天然带多视图几何约束，warp 引导进一步保证像素对齐。
- **Recommendation**: 修稀疏视角 3DGS 渲染时优先选带几何基础模型隐空间的方案，并把 warp 后的训练视角作为额外条件，论文里 PSNR 可从 20.12 提到 20.34 dB。

**Key figures**

*Framework - GeoFix repairs artifacts in sparse-view 3DGS renders using diffusion in a geometric foundation model latent space. On severely degraded 3DGS renders (first column), prior work (second column*

![GeoFix: Repairing Sparse-View 3DGS Renders with Multi-View Geometric Diffusion - framework](res/2612.08438_framework.png)

**Why this ranks #12**: 不在单视图或视频扩散里修 3DGS 渲染，而是在多视图重建训练出的几何基础模型隐空间里做扩散精修，并把所有训练视角 warp 到目标相机做像素对齐引导；留出的 DL3DV 测试集上 PSNR 达 20.44 dB，而最好的先前方法是 18.13 dB。

---

### 13. ProxyEditor: Learning Task-Agnostic Video Editing via Edit-Local Executable 3D Proxies

**arXiv**: [2612.10888](https://arxiv.org/abs/2612.10888) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-visual, video-editing, 3d-proxy, planning-rendering-decoupling, coding-agent, zero-shot-transfer, Peking University | **Categories**: cs.AI, cs.CV | **Pages**: 14

**Authors**: Yuanhong Zheng

**Affiliation**: Peking University

**Abstract**

> While modern video editors reliably handle conventional spatial and appearance edits, even frontier closed-source systems struggle on harder tasks requiring temporal choreography, causal reasoning, or reference-guided structural transfer. End-to-end text-to-pixel editors entangle spatio-temporal planning with pixel synthesis, impeding multi-step motion and 3D physical changes from text alone. We present ProxyEditor, which decouples planning from rendering via executable 3D visual proxies: a multimodal coding agent plans timing, motion trajectories, physical contacts, and target geometry in explicit 3D code, rendering a proxy video conditioning a pretrained video generator for photorealistic, source-consistent synthesis. Rather than reconstructing full 3D scenes, which is redundant and cost-prohibitive for source-grounded editing, we leverage the source video's invariant appearance to model only the edit-local structural delta. We therefore design a structured Edit-Local Proxy Compiler via a plan-compile-verify-patch pipeline cutting proxy cost over 20x below full-scene reconstruction, paired with a video generator adapted for structural rendering. Trained solely on temporal corpus ProxyTemp-5K, ProxyEditor improves open-weight INT8 MiniMax-H3 on OmniEdit-Bench by 27.2% overall, 93.2% on temporal, and zero-shot by 45.8% on reasoning and 25.1% on reference, surpassing commercial editors including MiniMax-H3 (Proprietary), Wan 3.0, and Seedance 2.5. Rather than scaling multi-domain corpora per task, our results point to a modular paradigm where low-cost 3D programs handle open-world planning and a video generator learns general structural rendering once.

**Key findings**

- **Finding**: 代理编译把平均请求数从 58.0 降到 4.98、token 从 2.68M 降到 68.5k，每段成本 5.65 美元降到 0.280 美元（20.2 倍）；58.7% 的任务首次编译即通过验证，四轮修复内整体通过率 92.9%。
- **Inference**: 把规划从像素权重里拆到可执行的 3D 程序后，规划能力可以靠替换编码 agent 迁移，而渲染器只需学一种通用的结构渲染，不必堆百万级配对语料。
- **Recommendation**: 遇到需要时序编排、因果推理或参考迁移的视频编辑任务，先用 3D 代理做规划再微调轻量渲染适配器，比继续扩配对数据更划算。

**Key figures**

*Framework - Decoupling planning from rendering unlocks zero-shot video editing at low proxy cost. (a) On unseen causal reasoning and*

![ProxyEditor: Learning Task-Agnostic Video Editing via Edit-Local Executable 3D Proxies - framework](res/2612.10888_framework.png)

*Result - ProxyEditor factorizes video editing into edit-local 3D proxy compilation and structural flow rendering. Stage 1: Given*

![ProxyEditor: Learning Task-Agnostic Video Editing via Edit-Local Executable 3D Proxies - result](res/2612.10888_result.png)

**Why this ranks #13**: 用多模态 coding agent 在显式 3D 代码里规划时间、运动轨迹与物理接触，再渲染成代理视频喂给视频生成器；只在 ProxyTemp-5K（5352 条单轨时序编辑）上训练，就在 OmniEdit-Bench 上把开源 INT8 MiniMax-H3 提升 27.2%，代理编译成本从每段 5.65 美元降到 0.280 美元。

---

## 面向视觉生成的 RL 与奖励模型 · `aigc_rl` (3 papers)

3 篇都在改「奖励怎么构造」。TwinWM 把 33B 视频-音频生成器改造成机器人世界模型，并用 TwinPO（接触加权 Flow-DPO 更新 rank-128 LoRA）做物理接地，留出放置召回从 48.1% 提到 64.8%、真图召回从 10% 提到 50%、暗光 Franka 闭环成功率从 7.1% 提到 21.4%，策略排序相关系数从 0.616 升到 0.895。SAIL-RL 让 agent 在训练回路中用 rollout 反馈共演化 Prompt Skills 与 Rubric Skills，同一 RL 算法下 FLUX.2 的 CVTG 词准确率 59.53 对固定监督的 41.73、GenEval2 GM 39.92 对 36.10。Code-Any-Shape 用 GeoFunc 统一几何语言加 61.7 万 image-3D-code 三元组与 1.98 万类，SFT 加分层执行奖励强化学习训练，几何精度超过前沿闭源模型、比 agent 式方法便宜约 200 倍。

### 14. A Twin Knows What Pixels Don't: Video Generators as Physically Grounded Robot World Models

**arXiv**: [2612.08422](https://arxiv.org/abs/2612.08422) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `aigc_rl` | **Tags**: AIGC-visual, flow-dpo, video-world-model, digital-twin, contact-reward, policy-ranking, University of Chinese Academy of Sciences | **Categories**: cs.RO | **Pages**: 24

**Authors**: Chen Chen; Chaonan Ji; Hanzhuo Huang; Xiaoqiang Liu; Guoxin Zhang; Pengfei Wan

**Affiliation**: University of Chinese Academy of Sciences; ShanghaiTech University; KlingAI Research

**Abstract**

> Action-conditioned video world models learn robot dynamics through pixel reconstruction. In manipulation, however, physical contact occupies only a tiny fraction of the image: shifting a gripper by a few millimeters can turn a grasp into a miss, yet recorded demonstrations observe only a single executed outcome. We present TwinWM, which pairs a pretrained video generator with a calibrated digital twin during training while running purely from camera images and joint actions at test time. We adapt a 33B video-audio generator into a camera-aware multi-view robot world model by injecting joint actions through its stereo audio pathway. Executing identical actions in the twin, including counterfactual edits never run on the real robot, supplies both balanced trajectories under scarce real data and ground-truth contact states for Twin Preference Optimization (TwinPO). TwinPO recovers 3D gripper and object motion from predicted views and updates a rank-128 LoRA adapter via contact-weighted Flow-DPO. On our AgileX Piper workcell, TwinWM outperforms TwinWM (SFT) by raising held-out placement recall from 48.1% to 64.8% and lifting real-image recall fivefold (10.0% to 50.0%), while cutting grasp-offset lift-curve error by 73%, halving closed-loop rendering bias, and raising five-policy ranking against the twin from $ρ=0.616$ to 0.895. Across four external real-robot benchmarks from Interactive World Simulator, TwinWM consistently improves counterfactual accuracy over rigid, deformable, granular, and planar pushing tasks. Finally, on a dark Franka FR3 rig with only 33 real demonstrations, two-stage twin grounding raises dark real-robot agreement from 55.0% to 85.0%, eliminates real-init closed-loop false placements (56.5% to 0.0%), triples realized policy success in the twin (7.1% to 21.4%), and unlocks statistically significant nine-policy ranking ($ρ=0.77$, 95% CI $[0.12, 0.89]$).

**Key findings**

- **Finding**: Piper 上放置召回 48.1%→64.8%、真实图像召回 10.0%→50.0%、抓取偏移抬升曲线误差下降 73%、五策略排序 ρ 从 0.616 升到 0.895；暗光 Franka FR3 仅 33 条真实演示时一致率 55.0%→85.0%，闭环误放置 56.5%→0.0%。
- **Inference**: 物理接触只占画面很小一块（抓取物与物体约占 39 帧 latent 的 13%），纯像素重建会严重低估接触错误，数字孪生既能补平衡轨迹又能给接触真值，正好补上这一路监督。
- **Recommendation**: 做机器人视频世界模型时用标定孪生造配对轨迹与接触真值，再以接触加权的 DPO 对齐，而不是只加大生成步数或像素重建损失。

**Key figures**

*Framework - TwinWM grounds video world models in contact physics via a calibrated digital twin. (a) Twin supervision. A calibrated twin executes identical joint actions from the same initial state, supp*

![A Twin Knows What Pixels Don't: Video Generators as Physically Grounded Robot World Models - framework](res/2612.08422_framework.png)

*Result - Visual reconstruction keeps improving after physical accuracy plateaus. Across four IWS tasks [51], extended SFT raises PSNR by 0.9–2.2 dB (top) while mug agreement and final- mask F-score s*

![A Twin Knows What Pixels Don't: Video Generators as Physically Grounded Robot World Models - result](res/2612.08422_result.png)

**Why this ranks #14**: 把 33B 视频生成器改造成相机感知的多视角机器人世界模型，训练时用标定数字孪生执行同样的关节动作并提供接触真值，再用接触加权的 Flow-DPO 做偏好优化；AgileX Piper 上留出放置召回从 48.1% 提到 64.8%，真实图像召回从 10.0% 提到 50.0%。

---

### 15. SAIL-RL: Supervising Diffusion Reinforcement Learning with Agents in the Loop

**arXiv**: [2612.11205](https://arxiv.org/abs/2612.11205) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_rl` | **Tags**: AIGC-visual, diffusion-rl, agent-in-the-loop, prompt-skills, rubric-skills, geneval, NVIDIA | **Categories**: cs.CV | **Pages**: 31

**Authors**: Junyi Wu; Yuchao Gu; Junyu Chen; Wenhang Ge; Song Han; Han Cai

**Affiliation**: NVIDIA

**Abstract**

> Diffusion reinforcement learning (RL) improves image generation during post-training by using reward feedback to correct generation errors and enhance visual quality. Prior work has largely focused on reward models and optimization algorithms, while often relying on fixed, handcrafted training prompts and scoring criteria. Static supervision falls behind when training tasks no longer expose the model's errors or rubrics fail to distinguish them. To bridge this gap, we introduce SAIL-RL, a training-time harness for diffusion RL that uses rollout feedback to adapt training prompts and rubrics to the model's evolving weaknesses. To achieve this, SAIL-RL co-evolves Prompt Skills and Rubric Skills, reusable strategies for task construction and evaluation. The agent reviews groups of generated images alongside their question-level scores to decide which requirements future prompts should emphasize and which errors their rubrics should penalize. Experiments on FLUX.2 and Z-Image show that SAIL-RL consistently outperforms RL with fixed, handcrafted prompts and rubrics throughout training. With the same RL optimization algorithm, SAIL-RL achieves higher final scores on FLUX.2 than fixed supervision on both CVTG word accuracy (59.53 vs. 41.73) and GenEval2 GM (39.92 vs. 36.10), highlighting the potential of incorporating agents into the RL post-training loop.

**Key findings**

- **Finding**: FLUX.2 上 SAIL-RL 的 CVTG 词准确率 59.53，固定监督只有 41.73；GenEval2 GM 为 39.92 对 36.10，GenEval 89.77→89.87；Z-Image 上 GenEval2 AM 提升 3.38 点、GM 提升 1.58 点，八项指标平均在四种对比下提升 1.59–4.36 点。
- **Inference**: 固定提示与固定评分标准会随模型能力提升而失效，评分细则跟不上模型错误分布才是 RL 后训练收益停滞的主因，所以提示与评分必须一起演化。
- **Recommendation**: 做扩散 RL 后训练时把提示构造与评分细则都做成可演化组件，让 agent 定期根据成组 rollout 与分项得分复盘，而不是写死一次。

**Key figures**

*Framework - SAIL-RL consistently outperforms AlphaGRPO throughout RL post-training on FLUX.2.*

![SAIL-RL: Supervising Diffusion Reinforcement Learning with Agents in the Loop - framework](res/2612.11205_framework.png)

*Result - A targeted rubric distinguishes correct text from a visually similar error. Scores are normalized Yes probabilities.*

![SAIL-RL: Supervising Diffusion Reinforcement Learning with Agents in the Loop - result](res/2612.11205_result.png)

**Why this ranks #15**: 扩散 RL 若用人工固定的训练提示与评分标准，模型变强后这些信号就不再暴露错误；SAIL-RL 让 agent 读成组生成图与分项得分，共同演化 Prompt Skills 与 Rubric Skills；FLUX.2 上 CVTG 词准确率 59.53 对固定监督的 41.73，GenEval2 GM 39.92 对 36.10。

---

### 16. Code Any Shape: Feedforward 3D Program Generation from a Single Image

**arXiv**: [2612.11712](https://arxiv.org/abs/2612.11712) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_rl` | **Tags**: AIGC-visual, 3d-program-generation, geometry-language, execution-rewards, single-pass, vision-language-model, Johns Hopkins University | **Categories**: cs.CV | **Pages**: 26

**Authors**: Zehan Zheng; Wei Cao; Chenlong Wang; Xingrui Wang; Esther Xu Fei; Jianwen Xie; Yaoyao Liu; Jieneng Chen; Alan Yuille

**Affiliation**: Johns Hopkins University; University of Illinois Urbana-Champaign; Lambda; Stanford University

**Abstract**

> Most 3D shapes are represented as meshes or other dense formats, which are unstructured and difficult to edit. Code offers a compelling alternative: programs express shapes as structured, editable compositions of parametric operations and can be generated autoregressively by leveraging the priors of large language models. However, existing image-to-program methods are either restricted to mechanical CAD models or rely on iterative render-and-compare agents that incur high inference costs. To bridge this gap, we present Code-Any-Shape, a vision-language model that generates image-aligned 3D programs in a single forward pass. Specifically, we introduce GeoFunc, a unified general-purpose geometry language, and construct CAS-600K, a large-scale corpus of 617K image-3D-code triplets spanning 19.8K categories across five domains, alongside the CAS-Bench evaluation benchmark. Trained on this data via supervised fine-tuning and reinforcement learning with hierarchical execution-grounded rewards, Code-Any-Shape demonstrates strong visual-geometric alignment. Extensive experiments show that it surpasses frontier proprietary models in geometric accuracy, matches agent-based methods at roughly 200x lower cost, and achieves state-of-the-art performance on CAS-Bench and three external benchmarks.

**Key findings**

- **Finding**: 单次前向在 Chamfer 距离 0.02 内恢复 80.7% 的形状，最强闭源模型 GPT-6 Astra 为 47.5%（差 33.2 点，95% CI [30.9, 35.4]）但其程序执行率高达 98.9%；最佳 3D 生成器 TRELLIS.2 为 48.6%，强化学习把成功率从 75.1% 提到 80.7%、执行率从 96.8% 提到 99.7%。
- **Inference**: 闭源模型能写出语法正确但几何错的程序，差距在几何精度而不在代码合法性，所以执行校验加几何奖励的强化学习才是关键，单纯扩数据收效有限。
- **Recommendation**: 需要从单图拿到可编辑 3D 程序时优先用程序表示而非网格表示，并把执行校验与几何奖励一起用在训练里，成本比编码 agent 低两个数量级。

**Key figures**

*Framework - One language, any shape. Left: shapes from CAS-600K across five domains (mechanical parts, architecture & furniture, household & personal items, equipment & vehicles, and organic & natural f*

![Code Any Shape: Feedforward 3D Program Generation from a Single Image - framework](res/2612.11712_framework.png)

*Result - GeoFunc at a glance. Top: the vocabulary of 86 words in 11 families, with frequent words over shapes they build. Bot- tom: The same objects written in other languages, relative to Ge- oFunc:*

![Code Any Shape: Feedforward 3D Program Generation from a Single Image - result](res/2612.11712_result.png)

**Why this ranks #16**: 用 GeoFunc 这种统一几何语言把 3D 形状写成可执行程序，再让视觉语言模型单次前向从单张图直接生成程序；CAS-600K 含 617K 个经执行校验的图-程序三元组、覆盖 19.8K 类别，CAS-Bench 上单图 Chamfer 距离 0.02 内成功率 80.7%，比最强闭源模型的 47.5% 高 33.2 个百分点。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- aigc_visual axis final count: 16
- Wild-cards in this axis: 0
- Figure assets: 2026-12-08/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-08_aigc_visual_entry.md`.
