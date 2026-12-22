# Mine Arxiv Daily Digest - 2026-12-22 (AIGC 生成 / 编辑 / 3D 重建 Axis, 25 papers)

**Generated**: 2026-12-22 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-21 (announced 2026-12-22 01:00 UTC)

**Batch window**: 2026-12-12T19:00:00Z .. 2026-12-21T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: aigc_3d (25 papers, base 30, cap 35)

**Directions**: aigc_generation (13), aigc_editing (5), recon_3d (7)

**Selection**: 25 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 图像 / 视频 / 3D / 4D 内容的生成与编辑，以及从观测中恢复几何的 3D 重建

**Wild-card**: 0（本 axis 本批次够格供给充足，未启用补位名额）

---

## AIGC 生成（图像 / 视频 / 3D / 4D） · `aigc_generation` (13 papers)

### 1. BVHMesh: Face-First Mesh Generation on a Bounding Volume Hierarchy

**arXiv**: [2612.33031](https://arxiv.org/abs/2612.33031) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, mesh-generation, flow-matching, bounding-volume-hierarchy, 3d-generation, Peking University | **Categories**: cs.CV, cs.GR | **Pages**: 23

**Authors**: Si-Tong Wei; Ran Dan; Enyu Luo; Yinghao Xu; Baoquan Chen; Peng-Shuai Wang

**Affiliation**: Peking University; Hong Kong University of Science and Technology; Robbyant

**Abstract**

> Artist-style meshes are compact and editable, but generating their continuous geometry and irregular connectivity efficiently remains challenging. Field-based methods extract dense tessellations, whereas autoregressive methods directly generate compact meshes but decode sequentially. Recent flow-based methods generate vertices in parallel and then recover faces from predicted connectivity, where edge errors can propagate into invalid surfaces. We introduce BVHMesh as a face-first flow-based framework that decodes triangles in parallel and stitches them into a mesh. To make triangle prediction tractable, we organize triangles in an octree-aligned bounding volume hierarchy (OctBVH). Its nested boxes provide local coordinate frames for coarse-to-fine geometry prediction, while octree alignment allows sparse convolutions to process the hierarchy. A hierarchical VAE and conditional flow matching generate triangle soups from point clouds or images. EdgeMatch then recovers connectivity through learned half-edge matching with explicit checks against non-manifold edges, duplicate faces, and collapsed triangles. On Toys4K, BVHMesh achieves state-of-the-art VAE reconstruction and artist-mesh generation under both point-cloud and image conditioning. In point-cloud generation, its non-manifold edge ratio is zero versus 11.50% for MeshFlow, while inference takes about 15 seconds per mesh even beyond 10,000 faces. The code and trained models are available at https://github.com/sig-pku/BvhMesh.

**Key findings**

- **Finding**: 在 Toys4K 点云条件生成中，BVHMesh 的非流形边比例为 0，而 MeshFlow 为 11.50%。
- **Inference**: 把三角形组织进八叉树对齐的包围体层级并并行解码，可避免顶点先行流程中边缘误差传播导致的面片失效。
- **Recommendation**: 若需要拓扑干净、可编辑的艺术家风格网格，可优先尝试 BVHMesh 并关注其 EdgeMatch 拼接后处理。

**Key figures**

*Framework - BVHMESH generates artist-style meshes with high geometric fidelity and clean topology.*

![BVHMesh: Face-First Mesh Generation on a Bounding Volume Hierarchy - framework](res/2612.33031_framework.png)

*Result - Overview of BVHMESH VAE. The input mesh is represented by octree-aligned bounding volume hierarchy (OctBVH) and encoded into structured latents; the decoder predicts the octree, bounding box*

![BVHMesh: Face-First Mesh Generation on a Bounding Volume Hierarchy - result](res/2612.33031_result.png)

**Why this ranks #1**: 面优先流匹配网格生成，OctBVH 并行解码三角形；Toys4K 上点云条件生成为 0 非流形边（MeshFlow 为 11.50%），单网格推理约 15 秒。

---

### 2. Martel: A Persistent 3D World Generator

**arXiv**: [2612.35454](https://arxiv.org/abs/2612.35454) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, 3d-world-generation, autoregressive-diffusion, gaussian-splatting, single-image, World Labs | **Categories**: cs.AI, cs.CV | **Pages**: 31

**Authors**: Martel Team; Zixuan Huang; Shreya Sharma; Mandy Xia; Paul Zhang; Jerry Chen; Nikunj Gupta; Eetu Martola; Chongjie Ye; Li Fei-Fei; Justin Johnson

**Affiliation**: World Labs; Mainframe Industries

**Abstract**

> In 3D world generation, a conditioning image can be consistent with many possible 3D worlds. Generating a persistent world requires committing to just one of them, so that unseen views are correctly resolved. We introduce Martel, a generative model that turns a single image into an explicit, persistent 3D world. Starting from Atlas, an autoregressive diffusion model trained to generate posed images, we extend the same generative framework to directly model 3D geometry and appearance. A central challenge in scaling native 3D generation is the scarcity of 3D training data. We address this limitation by bringing both 3D assets and RGB-D captures into a common volumetric representation, granting us access to a larger training set than with explicit 3D assets alone. Martel generates worlds hierarchically by first laying out their large-scale structure and then filling in fine-scale detail. From a single image, we demonstrate the generation of scenes spanning 80 m blocks, represented as 3D Gaussians or meshes with physically based rendering (PBR) materials. We also demonstrate layout block tiling allowing us to extend our generations indefinitely. We further demonstrate how these worlds can be controlled, edited, and extended through top-down maps and 3D outpainting.

**Key findings**

- **Finding**: Martel 从单张图像生成跨度达 80 m 的 3D 场景块，输出为 3D 高斯或带 PBR 材质的网格。
- **Inference**: 先布局大尺度结构再补细节的分层生成，加上布局块平铺，使同一扩散框架能扩展到无界 3D 世界。
- **Recommendation**: 可关注其把 RGB-D 采集与 3D 资产统一到同一体积表示的数据策略，以缓解原生 3D 训练数据稀缺。

**Key figures**

*Framework - Martel turns a single image into an explicit, persistent 3D world. Top: an 80 m world as 3D Gaussians from the inset image, seen from above and from inside. Blue marks the input camera, and*

![Martel: A Persistent 3D World Generator - framework](res/2612.35454_framework.png)

*Result - Overview of Martel. (a) Pretraining (Section 5). Each row is the token sequence of one model, with given tokens before generated ones. Colors mark image, coarse-grid, fine-grid and appearanc*

![Martel: A Persistent 3D World Generator - result](res/2612.35454_result.png)

**Why this ranks #2**: 把自回归扩散框架 Atlas 从带位姿图像扩展到原生 3D 几何与外观，单图生成 80 m 场景块，输出 3D 高斯或带 PBR 材质网格，可平铺扩展。

---

### 3. Ideogram 4.0 Technical Details: Open model at the forefront of design

**arXiv**: [2612.32393](https://arxiv.org/abs/2612.32393) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, text-to-image, diffusion-transformer, open-weight, text-rendering, json-caption, Ideogram AI | **Categories**: cs.AI, cs.CV | **Pages**: 12

**Authors**: Ideogram AI

**Affiliation**: Ideogram AI

**Abstract**

> We present Ideogram 4.0, our first open-weight foundation model: a 9.3B-parameter single-stream Diffusion Transformer (DiT) for text-to-image generation, trained from scratch. Text and image tokens share one self-attention sequence across 34 transformer layers. Two design choices distinguish it from peer open-weight releases. First, the text encoder is a vision-language model, Qwen3-VL-8B-Instruct, and the DiT consumes hidden states from 13 of its intermediate layers concatenated along the feature dimension. Second, the model is trained exclusively on structured JSON captions with per-element descriptions, a style block, and optional bounding boxes and color palettes, and the reference pipeline validates every prompt against the same schema at inference time. We also introduce an asymmetric classifier-free guidance scheme whose unconditional branch drops the text tokens entirely. Ideogram 4.0 reaches 0.69 mIoU on 7Bench layout control, 0.97 English OCR accuracy on X-Omni text rendering, 0.76 on SpatialGenEval and 0.89 on the PRISM-Bench alignment track, and ranks second of nine pipelines (first among open-weight models) in a blind designer-preference study. Weights (fp8 and nf4) and inference code are publicly available.

**Key findings**

- **Finding**: Ideogram 4.0 是 9.3B 参数的单流 DiT，共 34 层自注意力，文本与图像 token 共用一条序列，文本编码器为 Qwen3-VL-8B-Instruct 并取中间 13 层隐状态拼接。
- **Inference**: 仅用带逐元素描述、风格块与可选框/调色板的结构化 JSON 标注训练并在推理端校验同一 schema，是其布局与文本渲染指标领先的关键。
- **Recommendation**: 需要开放权重的设计向文生图时，可复现其 JSON 提示规范并使用公开的 fp8/nf4 权重评估。

**Key figures**

*Framework - Samples from Ideogram 4.0: typography, portrait, macro and illustration. More samples and their prompts are in Section 6.*

![Ideogram 4.0 Technical Details: Open model at the forefront of design - framework](res/2612.32393_framework.png)

*Result - End-to-end inference pipeline. The 9.3B-parameter DiT is the only trained component; the text encoder and the VAE are reused frozen.*

![Ideogram 4.0 Technical Details: Open model at the forefront of design - result](res/2612.32393_result.png)

**Why this ranks #3**: 首个开源权重文生图基础模型：9.3B 单流 DiT、34 层；7Bench 布局控制 mIoU 0.69、X-Omni 英文 OCR 0.97、SpatialGenEval 0.76、PRISM-Bench 对齐 0.89。

---

### 4. ReScene: Editable Cinematic Transfer from a Reference Scene

**arXiv**: [2612.23980](https://arxiv.org/abs/2612.23980) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, video-generation, cinematic-transfer, multi-shot, camera-control, GIST | **Categories**: cs.CV | **Pages**: 15

**Authors**: Seunghyun Shin; Sangeyl Lee; Seungho Park; Wooseok Jeon; Hae-Gon Jeon

**Affiliation**: GIST; Yonsei University

**Abstract**

> Cinematic direction is shaped by how visual elements such as actor blocking, camera movement, and color palettes work together to present a scene. In this paper, we formulate cinematic transfer as reusing directing choices to generate scenes with new actors and backgrounds. To this end, we present ReScene, a framework that jointly generates multiple shots using a factorized directing representation extracted from a reference scene. This representation comprises coarse, oriented 3D head and body volumes for each actor, camera trajectories, and shot-level color palettes. To guide generation, we encode actor geometry and camera trajectories in a single guidance video by rendering the volumes against a world-fixed grid, providing distinct actor and camera motion cues. The palettes are converted into color reference images for each shot. The generator combines these visual conditions with target actor and background references to synthesize a new scene. We apply masked attention based on the projected actor volumes to associate each actor reference with its intended regions across shots. The representation also allows users to edit individual directing factors while keeping the other input conditions fixed. Extensive experiments, including user studies, demonstrate the effectiveness of ReScene in transferring cinematic direction while maintaining intended actor assignments across shots and supporting selective editing of directing factors.

**Key findings**

- **Finding**: ReScene 联合生成多镜头视频（每场景 81 帧、16 fps、832×480），并从参考场景提取演员 3D 头/身体体积、相机轨迹与镜头级配色作为可分解导演表示。
- **Inference**: 把演员几何与相机轨迹渲染进世界固定网格的单一引导视频、再以掩码注意力路由演员参考，可在跨镜头保持演员归属的同时支持单独编辑某一导演因素。
- **Recommendation**: 需要可局部改机位、走位或配色的电影感镜头迁移时，可参考其 world-fixed grid 引导与掩码注意力设计。

**Key figures**

*Framework - Editable cinematic transfer. ReScene transfers cinematic direction to new actors and backgrounds using a factorized representation extracted from a reference scene. The representation suppor*

![ReScene: Editable Cinematic Transfer from a Reference Scene - framework](res/2612.23980_framework.png)

*Result - Overall Pipeline of Rescene. We convert source actor geometry, camera trajectories, and color palettes into visual conditions for joint multi-shot generation. Masked attention routes each ac*

![ReScene: Editable Cinematic Transfer from a Reference Scene - result](res/2612.23980_result.png)

**Why this ranks #4**: 从参考场景提取可分解导演表示（演员头/身体体积、相机轨迹、镜头配色），在 81 帧、16 fps、832×480 设定下联合生成多镜头，并由 60 名参与者用户研究验证。

---

### 5. Caladan: Multimodal 3D World Generation

**arXiv**: [2612.32502](https://arxiv.org/abs/2612.32502) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, 3d-world-generation, gaussian-splatting, lidar-rendering, flow-matching, Princeton University | **Categories**: cs.AI, cs.CV, cs.GR | **Pages**: 13

**Authors**: Amogh Joshi; Julian Ost; Felix Heide

**Affiliation**: Princeton University; Torc Robotics

**Abstract**

> Realistic 3D world simulation is essential for scalable, closed-loop robot learning. We present Caladan, a multimodal 3D world generator which unifies 3D generation and native sensor rendering in unbounded environments. Caladan generates a coarse scene representation composed of geometry and sensor attributes via latent-free flow matching, then lifts this into 3D Gaussians in a single feed-forward pass, trained adversarially in the union of all sensor domains. The resulting representation supports photorealistic camera and LiDAR rendering with view-dependent intensity and ray-drop. Caladan performs controllable generation of unbounded indoor and outdoor environments across multiple data modalities. By jointly generating scene structure and sensor appearance, Caladan addresses fundamental limitations of existing approaches that recover appearance through inverse rendering, generate observations exclusively in sensor space, or decouple 3D geometry generation from sensor rendering. Experiments on real-world indoor and outdoor datasets show that Caladan outperforms conditional scene generators and dedicated LiDAR generators across image and LiDAR metrics, matches multi-camera video models in realism with higher geometric consistency, and generates scenes up to an order of magnitude faster.

**Key findings**

- **Finding**: Caladan 相比条件场景生成器将 FID 在室内降低 57%、室外降低 69%，并声称生成速度快至一个数量级。
- **Inference**: 先以无潜空间流匹配生成几何与传感器属性、再前馈提升为 3D 高斯，可避免逆渲染恢复外观或仅在传感器空间生成观测的局限。
- **Recommendation**: 做机器人闭环仿真数据增强时，可关注其相机与 LiDAR 域联合对抗训练的显式 3D 世界表示。

**Key figures**

*Framework - Caladan generates multimodal 3D worlds for robot sensor simulation. It bridges 3D generation with native sensor rendering to produce causal 3D worlds which can be rendered into RGB and LIDAR*

![Caladan: Multimodal 3D World Generation - framework](res/2612.32502_framework.png)

*Result - Caladan generates multimodal 3D worlds by first sampling a geometric scene representation M from a structure prior p(M | c), and then generating renderable 3D Gaussians G from it with p(G |*

![Caladan: Multimodal 3D World Generation - result](res/2612.32502_result.png)

**Why this ranks #5**: 无潜空间流匹配生成几何与传感器属性，再单次前馈提升为 3D 高斯，支持相机与 LiDAR 原生渲染；相比条件场景生成器 FID 室内降 57%、室外降 69%。

---

### 6. States Before Pixels: Large-scale Text-to-Video Generation in Representation Space

**arXiv**: [2612.35523](https://arxiv.org/abs/2612.35523) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, text-to-video, representation-space, v-jepa, flow-matching, Nanyang Technological University | **Categories**: cs.CV | **Pages**: 29

**Authors**: Tianxing Wu; Yuanzheng Ci; Kaixin Ding; Xin Tao; Pengfei Wan; Ziwei Liu

**Affiliation**: Nanyang Technological University; KlingAI Research; The University of Hong Kong

**Abstract**

> Video representations learned by vision foundation models encode scene semantics and dynamics as spatiotemporal world states beyond pixel appearance. While representation autoencoders have shown promise for image generation, representation-space video generation remains largely underexplored, with the higher dimensionality of video representations posing additional challenges. In this paper, we demonstrate that native video representations can serve as effective modeling targets for large-scale, open-domain text-to-video generation. Our approach, WorldFlow, separates world-state modeling from visual rendering: a text-conditioned flow model first generates latent world states directly in native V-JEPA space, and a second-stage flow model then renders these states into high-quality videos in VAE space. This design retains the learned semantic structure of pretrained video representations as the basis for generation, while allowing fine visual details to be synthesized in a space designed for reconstruction. To enable effective diffusion-transformer denoising in this high-dimensional representation space, we systematically study its geometry and prediction parameterization. We find that by conducting Riemannian flow matching on the native representation manifold with $v$-prediction, high-dimensional video representations can be effectively modeled without introducing additional compression. Extensive experiments demonstrate that WorldFlow achieves high-quality text-to-video generation. Beyond RGB, the same generated world states can be readily rendered into well-aligned multimodal outputs such as depth, optical flow, segmentation, and human pose. These results demonstrate the feasibility of generating unified world states containing appearance, semantics, geometry, and dynamics within a shared representation.

**Key findings**

- **Finding**: WorldFlow 用两阶段流匹配，先在原生 V-JEPA 2.1 表示空间生成世界状态、再在 VAE 空间渲染；一个 5 秒 24fps 480p 片段对应超过 5k 个 1,664 通道的状态 token。
- **Inference**: 在表示流形上做 Riemannian flow matching 并采用 v-prediction，可在不额外压缩的前提下对高维视频表示去噪。
- **Recommendation**: 若希望一次生成同时得到 RGB 与深度、光流、分割、人体姿态等多模态输出，可复用其世界状态作为共享中间表示。

**Key figures**

*Framework - WorldFlow generates world states before pixels. From a text prompt, WorldFlow first generates a latent world state in native V-JEPA 2.1 representation space (left; PCA visualization), then r*

![States Before Pixels: Large-scale Text-to-Video Generation in Representation Space - framework](res/2612.35523_framework.png)

*Result - WorldFlow results. Open-domain text-to-video generation (top), multimodal rendering of a single generated world state (bottom left), and appearance editing (bottom right).*

![States Before Pixels: Large-scale Text-to-Video Generation in Representation Space - result](res/2612.35523_result.png)

**Why this ranks #6**: 两阶段流匹配：先在原生 V-JEPA 2.1 表示空间生成世界状态，再在 VAE 空间渲染；用 Riemannian flow matching 与 v-prediction 免额外压缩建模高维表示。

---

### 7. Pull-Push Vector Quantization: Learning Every Code without Auxiliary Losses

**arXiv**: [2612.21769](https://arxiv.org/abs/2612.21769) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, vector-quantization, tokenizer, autoregressive-generation, image-generation, NAVER Cloud | **Categories**: cs.AI | **Pages**: 18

**Authors**: Joowon Kim; Jung Hyun Lee; Joonsuk Park; Eunho Yang; Jeonghoon Kim

**Affiliation**: NAVER Cloud; KAIST; University of Richmond; AITRICS

**Abstract**

> Autoregressive (AR) image generators represent images as sequences of discrete tokens produced by a vector-quantized (VQ) tokenizer. Its nearest-code assignment passes no gradient to the codebook, so training requires auxiliary codebook and commitment losses that pull codes and encoder features toward each other. However, these losses minimize a distance in the encoder space, not the reconstruction loss. We find that the codebook loss gradient is poorly aligned with its reconstruction gradient, while the commitment loss gradient opposes it for most encoder features. We propose Pull-Push Vector Quantization (PPVQ), which passes the reconstruction gradient to every code through a Gaussian kernel on its distance to the encoder feature. The gradient pulls a code toward the encoder feature when selecting that code would lower the loss and pushes it away otherwise. This pull-push gradient replaces the auxiliary losses, so PPVQ trains the whole tokenizer with the reconstruction loss alone and keeps every code in use. On ImageNet $256\times256$, replacing only the quantizer of FVQ and IBQ with PPVQ lowers rFID at every codebook size we test, and class-conditional AR models trained on PPVQ tokens reach lower gFID. When the tokenizer and the generator are trained jointly with GEAR, PPVQ lowers gFID by 18-30% relative to IBQ. Overall, PPVQ offers a way to train VQ tokenizers in which the reconstruction loss is the only training signal for every code.

**Key findings**

- **Finding**: 在 ImageNet 256×256 上，仅把 FVQ 与 IBQ 的量化器换成 PPVQ，各码本尺寸下 rFID 均下降；与 GEAR 联合训练时相对 IBQ 将 gFID 降低 18-30%。
- **Inference**: 辅助码本损失梯度与重建梯度方向不一致、commitment 损失对多数编码器特征甚至相反，改用重建梯度经高斯核直接推拉每个码字更契合重建目标。
- **Recommendation**: 训练 VQ tokenizer 时可用 PPVQ 替代辅助损失，并检查所有码字是否仍被使用。

**Key figures**

*Framework - Comparison of vector quantization methods. (a) With a fixed grid, the codes are not trained, and the reconstruction loss trains only the encoder and decoder. (b) With a learnable codebook, th*

![Pull-Push Vector Quantization: Learning Every Code without Auxiliary Losses - framework](res/2612.21769_framework.png)

*Result - Cosine similarities between the auxiliary gradients and the reconstruction gradients. Dots show the mean and bars the 10th to 90th percentiles. VQ denotes the LlamaGen tokenizer (VQ-16) [25].*

![Pull-Push Vector Quantization: Learning Every Code without Auxiliary Losses - result](res/2612.21769_result.png)

**Why this ranks #7**: 用高斯核把重建梯度推拉传给每个码字、去除辅助码本与 commitment 损失；ImageNet 256×256 上各码本尺寸 rFID 均降，与 GEAR 联合训练 gFID 相对 IBQ 降 18-30%。

---

### 8. Reshaping RoPE Phase of Sink Frames for Consistent Autoregressive Video Generation

**arXiv**: [2612.21777](https://arxiv.org/abs/2612.21777) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, autoregressive-video, rope, sink-frames, long-video, Beihang University | **Categories**: cs.CV | **Pages**: 17

**Authors**: Shuai Ma; Lei Tu; Nanxing Hu; Hongyu Li; Zhuoliang Kang; Xiaoming Wei; Guoliang Kang

**Affiliation**: Beihang University; Meituan

**Abstract**

> Sink frames are introduced in autoregressive video generation models to mitigate quality degradation and maintain long-horizon consistency. However, it can also induce sink collapse, where the generated content abruptly reverts to the sink frames at certain times. Previous investigation reveals that this phenomenon is caused by multiple attention heads simultaneously assigning excessive attention to sink frames as temporal RoPE phases evolve. They apply heuristic rules to RoPE encoding to disturb head-wise attention alignment or simply fix the relative distance. However, these methods fail to solve sink collapse in a principled way, leading to incomplete collapse mitigation or worse generation quality/consistency. In this paper, we first formulate the sink-collapse mitigation as a minimax optimization problem, i.e., minimizing the maximum head-aggregated query-sink attention across time. We further have two observations which make optimization solving feasible: within each temporal component, without applying RoPE, 1) the angle between Query and Key of sink frame remains largely consistent, whether across attention heads or across time, and 2) the norms of Query vary little across time. Moreover, we find that a small set of high-frequency temporal RoPE components dominates sink collapse and repeating the lowest temporal frequency within the remaining temporal RoPE components helps improve consistency. Thus, we propose "RePhase RoPE", which consists of two operations to RoPE: 1) for high-frequency components, we construct head-wise offsets to reshape RoPE phase of Keys from each head to realize the optimum of the constructed minimax objective; 2) for low-frequency components, we apply frequency repetition. Extensive experiments show that our method eliminates sink collapse while improving generation quality/consistency, outperforming previous state-of-the-art methods.

**Key findings**

- **Finding**: 在 LongLive 上把生成从 75 秒延长到 100 秒时，LoL 的 SC Max 从 29.32 升到 42.09，而 RePhase RoPE 保持在 6.66 和 6.78。
- **Inference**: 少量高频时间 RoPE 分量主导 sink collapse（LongLive 上分量 0–4 占该和的 49.65%），因此按头偏移重塑相位并重复最低频即可抑制塌缩。
- **Recommendation**: 使用 sink frames 的自回归视频模型可把 RePhase RoPE 作为 RoPE 层的替换项，并参考 r=5 高频分量的消融设置。

**Key figures**

*Framework - RePhase RoPE eliminates sink collapse for temporally consistent video generation. Autoregressive video models with sink frames can exhibit sink collapse over long horizons, where the generat*

![Reshaping RoPE Phase of Sink Frames for Consistent Autoregressive Video Generation - framework](res/2612.21777_framework.png)

*Result - Overview of RePhase RoPE. (a) For the high-frequency components that dominate the sink collapse, we construct head-wise temporal offsets for sink Keys to reach theoretical optimum of the min*

![Reshaping RoPE Phase of Sink Frames for Consistent Autoregressive Video Generation - result](res/2612.21777_result.png)

**Why this ranks #8**: 将 sink collapse 缓解形式化为极小极大优化，对高频时间 RoPE 分量做逐头相位偏移、低频分量重复；LongLive 上生成到 100 秒时 SC Max 仅 6.78（LoL 为 42.09）。

---

### 9. SEE-Attn: Simple, Effective, and Efficient Attention for MiniMax-H3 Video Generation

**arXiv**: [2612.22110](https://arxiv.org/abs/2612.22110) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, sparse-attention, linear-attention, video-diffusion, efficient-inference, School of Artificial Intelligence | **Categories**: cs.CV | **Pages**: 34

**Authors**: Yunfeng Wu; Liwei Xu; Jun Sun; Liang Dong; Jinxi Li; Zijun Huang; Junyu Yu; Jing Wang; Lan Wangli; Songhua Liu

**Affiliation**: School of Artificial Intelligence, Shanghai Jiao Tong University; The University of Hong Kong; Nanjing University; Carnegie Mellon University; Huawei Technologies Ltd.

**Abstract**

> Video diffusion models (VDMs) have achieved remarkable progress in generating high-quality videos, but the quadratic cost of attention over long spatiotemporal sequences limits inference efficiency. Sparse attention methods reduce this cost by skipping less important interactions; yet, their efficient implementations often rely on specialized kernels that require adaptation across hardware backends. To address these challenges, we propose in this paper an attention mechanism termed SEE-Attn. At the core of SEE-Attn lies a dedicated linear and sparse attention mechanism that can be implemented using only regular matrix operations and the standard attention interface. Specifically, we introduce a power-enhanced feature mapping for the linear attention branch, which, according to our theoretical analysis, increases the relative contribution of stronger positive feature interactions to query-key similarity. Moreover, we retain sparse within-window interactions to compute exact attention in important local spatiotemporal regions. Since different attention heads exhibit different spatial and temporal sensitivities based on our observation, we assign them to spatial and temporal groups, each with a tailored window partitioning strategy. To mitigate grid artifacts, we further design a block-wise window shift schedule for the temporal heads that diversifies cross-window interactions while keeping the implementation simple without relying on backend-specific kernel optimization. Experiments demonstrate that SEE-Attn outperforms recent state-of-the-art methods in overall generation quality and achieves the lowest single-block latency on various hardware backends including NVIDIA A100 GPUs and Ascend 910B3 NPUs. Codes will be available.

**Key findings**

- **Finding**: 相对 MiniMax-H3，SEE-Attn 在 124 与 345 帧输入上分别取得 GPU 1.7× 与 2.2×、Ascend NPU 1.2× 与 2.3× 的单块加速。
- **Inference**: 用平方 ReLU 强化线性注意力分支的强正交互并保留窗口内精确稀疏注意力，可在不写后端专用 kernel 的情况下兼顾质量与速度。
- **Recommendation**: 需要跨 NVIDIA A100 与 Ascend 910B3 部署视频 DiT 时，可优先评估这种仅用常规矩阵运算的注意力替换方案。

**Key figures**

*Framework - Visually appealing text-to-video results generated by our See-Attn. The examples cover a diverse range of scenes, including close-up portraits, large motions, science-fiction effects, and la*

![SEE-Attn: Simple, Effective, and Efficient Attention for MiniMax-H3 Video Generation - framework](res/2612.22110_framework.png)

*Result - Comparison of attention designs (Left). SEE-Attn aims to balance simplicity, effectiveness, and efficiency (Right).*

![SEE-Attn: Simple, Effective, and Efficient Attention for MiniMax-H3 Video Generation - result](res/2612.22110_result.png)

**Why this ranks #9**: 面向 MiniMax-H3 的线性加稀疏注意力：平方 ReLU 特征映射、按头分时空组与窗口移位；在 124/345 帧上相对 MiniMax-H3 取得 GPU 1.7×/2.2×、NPU 1.2×/2.3× 加速。

---

### 10. SceneRoll: Stable Unbounded 3D Gaussian Scene Generation with Diffusion Forcing

**arXiv**: [2612.29054](https://arxiv.org/abs/2612.29054) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, 3d-gaussian-splatting, diffusion-forcing, scene-generation, unbounded, Technical University of Munich | **Categories**: cs.CV, cs.GR | **Pages**: 22

**Authors**: Leo Keber; Matthias Nießner; Yu Chi

**Affiliation**: Technical University of Munich

**Abstract**

> We propose SceneRoll, a Diffusion Forcing model for unbounded indoor 3D Gaussian scene generation. Existing methods for large-scale 3D scene generation generate scenes by conditioning each new window on previously generated content that remains fixed. Errors in earlier windows therefore cannot be corrected and propagate to later ones. To generate scenes of arbitrary size, we apply Diffusion Forcing to a dense latent canvas of 3D scenes, assigning an individual noise level to every token. This allows overlapping regions to remain partially noisy, such that existing content can still be refined while new windows are generated. To this end, we introduce a wavefront sampler that traverses the scene at a constant cost per window, together with Wavefront Forcing, a training scheme that matches the noise levels seen during training to those of the sampler. As a result, a single model supports unconditional generation, scene completion, and scene extension. Through extensive experiments, we demonstrate that SceneRoll significantly improves visual quality over prior work, with substantially reduced drift over the evaluated distances from the initial window.

**Key findings**

- **Finding**: 在 3D-FRONT 上 SceneRoll 的 KID 为 13.8，最强基线 WorldGrow 为 45.0；场景补全时 KID 比 WorldGrow 低 1.5–1.9×。
- **Inference**: 给每个 token 单独噪声级别、让重叠窗口保持部分含噪以持续修正，可缓解固定前序内容导致的误差累积漂移。
- **Recommendation**: 做无界 3D 场景生成或补全时，可复用其 wavefront sampler 与 Wavefront Forcing 的噪声级匹配训练。

**Key figures**

*Framework - We introduce SceneRoll, a diffusion approach for generating unbounded 3D Gaussian scenes. We train SceneRoll on a dense canvas of structured latents, encoding geometry and appearance jointly*

![SceneRoll: Stable Unbounded 3D Gaussian Scene Generation with Diffusion Forcing - framework](res/2612.29054_framework.png)

*Result - Overview of SceneRoll. (a) The frozen TRELLIS encoder E maps each 4 m tile to a dense canvas of structured latents and occupancy. (b) A Diffusion Forcing transformer fθ denoises a window x0*

![SceneRoll: Stable Unbounded 3D Gaussian Scene Generation with Diffusion Forcing - result](res/2612.29054_result.png)

**Why this ranks #10**: Diffusion Forcing 给稠密潜画布每个 token 单独噪声级，配 wavefront 采样器与 Wavefront Forcing；3D-FRONT 上 KID 13.8，远低于最强基线 WorldGrow 的 45.0。

---

### 11. PITA: Unified Multimodal Flow Modeling in Raw Pixel Space

**arXiv**: [2612.30448](https://arxiv.org/abs/2612.30448) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, pixel-space, flow-matching, unified-multimodal, text-to-image, University of Science and Technology of | **Categories**: cs.CV | **Pages**: 50

**Authors**: Yi Zhang; Run Luo; Xiaohao Liu; Jiaheng Wei; Lu Wang; Xiaobo Xia

**Affiliation**: University of Science and Technology of China; National University of Singapore; Hong Kong University of Science and Technology (Guangzhou)

**Abstract**

> Unified continuous multimodal flows model images and text inside a single flow-matching Transformer, yet existing methods still operate in frozen latent spaces through external visual codecs. This design imposes a single-encoder trade-off between spatial structure and semantics, adds deployment overhead, and relies on lossy fixed-resolution representations. In this work, we propose PITA, a unified continuous multimodal flow operating directly on raw pixels without external visual encoders or decoders at inference. During training, PITA internalizes complementary geometric and semantic priors into a middle Transformer layer through bidirectional dual-teacher alignment, paired with stabilized single-pass pixel-text flow modeling and confidence-gated parallel text decoding. Controlled comparisons show that training-time dual-teacher supervision breaks the single-encoder trade-off of frozen codecs with less than half the deployed parameters, improves steadily with model scale, and also boosts the weaker modality of frozen-codec backbones. Trained from scratch without pretrained language models, PITA matches or surpasses strong generation-only, LLM-initialized, and latent-flow baselines on text-to-image generation at half the sampling evaluations, while leading non-LLM unified models across most visual understanding benchmarks. Combining zero visual-codec overhead with single-pass guided generation and few-step parallel decoding, it runs 1.6$\times$ faster on generation and 6.5$\times$ faster on visual question answering than JUICE-2B on a single GPU with far fewer deployed parameters. Operating directly in pixel space further enables local image editing with bit-exact preservation outside edited patches, order-free coupled spatial planning, and zero-shot resolution and aspect-ratio extrapolation.

**Key findings**

- **Finding**: PITA 在单卡上与 JUICE-2B 相比，生成快 1.6×、视觉问答快 6.5×，部署参数量不到其一半，且在采样评估次数减半时仍匹配或超过文生图基线。
- **Inference**: 训练期用双向双教师对齐把几何与语义先验内化到中间层，可绕开冻结视觉编解码器造成的单编码器权衡。
- **Recommendation**: 若关注局部图像编辑（编辑块外逐位一致）与零样本分辨率外推，可研究其像素空间原生建模。

**Key figures**

*Framework - Overview of PITA. PITA unifies image generation, visual understanding, and multi-round editing, while exhibiting zero-shot extrapolation and learning structured 3D feature representations.*

![PITA: Unified Multimodal Flow Modeling in Raw Pixel Space - framework](res/2612.30448_framework.png)

*Result - Quality and latency trade-off across generation and visual understanding. PITA (red star) achieves the highest GenEval and POPE scores among the plotted models, while delivering 1.6×-8.5× and*

![PITA: Unified Multimodal Flow Modeling in Raw Pixel Space - result](res/2612.30448_result.png)

**Why this ranks #11**: 原始像素空间统一多模态连续流，推理不需外部视觉编解码器；训练期双教师对齐注入几何与语义先验，单卡相对 JUICE-2B 生成快 1.6×、VQA 快 6.5×。

---

### 12. UniCross: Unified Understanding and Generation across Satellite and Street Views

**arXiv**: [2612.33724](https://arxiv.org/abs/2612.33724) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, cross-view, panorama-generation, satellite-street, unified-model, Washington University in St. Louis | **Categories**: cs.CV | **Pages**: 25

**Authors**: Zhexiao Xiong; Helen Lei; Tianyi Gao; Feng Qiao; Nathan Jacobs

**Affiliation**: Washington University in St. Louis

**Abstract**

> A model can relate a satellite image to a street-level panorama of the same place in two ways: it can reason about how the two views correspond, or it can generate one view from the other. Existing methods address the two abilities separately, and the unified multimodal model we build on answers cross-view orientation questions close to chance level. We observe that both abilities rest on one correspondence that the known camera position and heading determine in closed form. Cross-view questions supervise this correspondence at single points, and cross-view generation supervises it in every direction. We therefore present UniCross, a single model trained jointly on a family of cross-view understanding tasks and on cross-view generation. For understanding, UniCross answers cross-view questions on orientation, camera localization, image retrieval, object matching and object attribute recognition. For generation, it completes the full 360-degree panorama from the satellite image, a quarter of the panorama and a text description. On UrBench, at locations excluded from our training questions, UniCross raises the accuracy on the five corresponding tasks from 38.5% for its base model to 64.4%, and on orientation from 25.5% to 90.6%. On CVG-Text, the LPIPS of its generated region is 0.46, below the 0.56 of the best general image generator given the same inputs. Compared with single-task training on the same number of samples, joint training raises orientation accuracy by 7.6 points and brings the generated panoramas closer to the real ones in DINOv2 similarity. Our code will be publicly available.

**Key findings**

- **Finding**: 在排除训练地点的 UrBench 上，UniCross 把五项跨视角任务平均准确率从 38.5% 提到 64.4%，朝向任务从 25.5% 提到 90.6%。
- **Inference**: 跨视角问答只在单点监督对应关系、跨视角生成在每一方向监督它，联合训练因共享同一几何对应而互相增益，朝向较单任务再提升 7.6 点。
- **Recommendation**: 做卫星-街景跨视角任务时，可复用基于相机位置与朝向解析对应关系的监督构造，其生成区域 LPIPS 0.46 也优于最佳通用图像生成器的 0.56。

**Key figures**

*Framework - One model for both views of a place. Top: UniCross completes the full 360◦panorama from a satellite image, the north-facing quarter of the panorama, marked by the dashed boxes, and a text de*

![UniCross: Unified Understanding and Generation across Satellite and Street Views - framework](res/2612.33724_framework.png)

*Result - Overview of UniCross. (a) Registered views give the correspondence between the two views in closed form. Questions supervise it at single points, and generation in every column. (b) An under*

![UniCross: Unified Understanding and Generation across Satellite and Street Views - result](res/2612.33724_result.png)

**Why this ranks #12**: 联合跨视角理解与生成，共享由相机位置与朝向解析确定的对应关系；UrBench 上五项任务准确率 38.5%→64.4%，朝向 25.5%→90.6%。

---

### 13. SPADE: Sparse Attention for Video Diffusion Transformers Without the Knee

**arXiv**: [2612.33740](https://arxiv.org/abs/2612.33740) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, sparse-attention, video-diffusion, training-free, cuda-kernel, Georgia Institute of Technology | **Categories**: cs.AI, cs.CV, cs.LG | **Pages**: 29

**Authors**: Debopam Sanyal; Pranav Maneriker; Divya Kothandaraman; Hongjie Chen; Fan Du; Joshua Kimball; Alexey Tumanov

**Affiliation**: Georgia Institute of Technology; Dolby Laboratories

**Abstract**

> Video diffusion transformers spend a large share of their inference compute on self-attention. Training-free block-sparse attention cuts this cost by computing only a few key blocks for each block of queries (a row). We show that the methods that reach high sparsity share a knee, that is, an abrupt failure mode. The fidelity of generated videos degrades slowly up to about 94% sparsity and then deteriorates sharply. We trace the knee to two causes: rows that are left with almost no exactly computed key blocks, and blocks that are skipped and dropped instead of being approximated. We find that while calibrated and adaptive budgets do not fix this knee, a uniform per-row budget with approximated skipped blocks removes the knee. With this motivation, we introduce SPADE, which approximates each skipped block with a query-anchored summary. The summaries also improve other block selections that give every row a minimum budget. As the sparsity at which a video breaks varies from prompt to prompt, SPADE also optionally certifies each attention call from exact attention on a few sampled queries and raises the budget of calls that fail the check. On VBench prompts and at 12 sparsity levels from 80% to 99%, SPADE lowers LPIPS by up to 71% relative to the baselines and by up to 19% relative to the uniform budget. At 97% sparsity, SPADE breaks no video, while 69-79% of the baseline videos are broken (LPIPS above 0.5). Further, we provide a CUDA kernel that computes a SPADE attention call up to 27x faster than dense attention and up to 2.1x faster than a baseline's reference kernel at equal sparsity.

**Key findings**

- **Finding**: 在 80%–99% 的 12 档稀疏度上，SPADE 最多把 LPIPS 相对基线降低 71%；97% 稀疏度下不产生坏视频，而基线有 69–79% 视频损坏。
- **Inference**: 高稀疏方法存在约 94% 的失效拐点，根源是部分查询行几乎无精确计算块且被跳过块未做近似，而非预算校准不当。
- **Recommendation**: 部署免训练块稀疏注意力时，应保证每行统一最小预算并对跳过块做查询锚定近似，可按需开启采样查询校验。

**Key figures**

*Result - The two causes of the knee and what SPADE changes. Top: each cell is a pair of a query row and a key block. Sol-Attn*

![SPADE: Sparse Attention for Video Diffusion Transformers Without the Knee - result](res/2612.33740_result.png)

**Why this ranks #13**: 免训练块稀疏注意力，定位约 94% 稀疏度处的失效拐点；80%–99% 共 12 档稀疏度上最多降低 LPIPS 71%，97% 稀疏时无坏视频，CUDA kernel 最快 27×。

---

## AIGC 编辑（指令编辑 / 修补 / 个性化） · `aigc_editing` (5 papers)

### 14. Beyond Structural Preservation: Semantic Representation Alignment for Adversarially Robust Diffusion Image Editing

**arXiv**: [2612.24065](https://arxiv.org/abs/2612.24065) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-3D, image-editing, adversarial-robustness, semantic-alignment, diffusion, Aerospace Intelligent Science and | **Categories**: cs.CV | **Pages**: 18

**Authors**: Zhenbang Peng; Jianqi Chen; Jinxi Ye; Zhenwei Shi; Zhengxia Zou

**Affiliation**: Department of Aerospace Intelligent Science and Technology, School of Astronautics, Beihang University; State Key Laboratory of Virtual Reality Technology and Systems, Beihang University

**Abstract**

> Diffusion-based image editors are vulnerable to imperceptible malicious perturbations in the source image, which can trigger an unintended edit or produce semantically implausible content. Existing adversarial-training defenses primarily stabilize the structure of intermediate features or outputs to improve robustness. However, we show that structural preservation alone is insufficient. A model can retain plausible feature structure while misinterpreting object identity, visual attributes, or instruction grounding, a failure we term semantic drift. To address this failure, we propose Semantic Representation Alignment (SRA), a robustness-driven adversarial training method that stabilizes the semantic representations of diffusion models against perturbations. Specifically, we observe that pretrained visual encoders provide a high-quality semantic representation space that faithfully captures semantic drift, enabling direct semantic alignment to reduce this drift. We then project intermediate diffusion features from both the clean- and adversarial-conditioned forward passes into this semantic space and align them with a reference semantic representation. In this way, SRA complements current structure-preserving adversarial training methods by directly addressing the semantic failures that they leave unresolved. Experiments show that SRA at least improves the average CLIP-based editing score by $22.9\%$ and reduces FID and clean-to-perturbed perceptual deviation (LPIPS) by at least $9.1\%$ relative to the current adversarial-training baselines. A separate CLIP-based diagnostic further reports a $43.8\%$ reduction in projected semantic drift within the edit region, directly supporting the intended effect of semantic alignment.

**Key findings**

- **Finding**: 相对当前对抗训练基线，SRA 至少将平均 CLIP 编辑分数提升 22.9%，并将 FID 与干净到扰动图像的 LPIPS 偏差降低至少 9.1%。
- **Inference**: 仅稳定中间特征结构不足以防止语义漂移，把干净与对抗前向的扩散特征投影到预训练视觉编码器空间并做语义对齐才补上缺失一环。
- **Recommendation**: 部署抗扰动扩散编辑器时，可把 SRA 作为结构保持类对抗训练的正交补充，并用编辑区 CLIP 诊断检查语义漂移。

**Key figures**

*Framework - Motivating examples under imperceptible adversarial perturbations. Without defense (left), diffusion editors produce corrupted outputs under malicious perturbations. An adversarially trained*

![Beyond Structural Preservation: Semantic Representation Alignment for Adversarially Robust Diffusion Image Editing - framework](res/2612.24065_framework.png)

**Why this ranks #14**: 发现仅保结构不足以防语义漂移，提出语义表示对齐；平均 CLIP 编辑分数至少 +22.9%，FID 与干净到扰动 LPIPS 至少降 9.1%，编辑区语义漂移降 43.8%。

---

### 15. Perceptually Uniform Sliders for 3D Editing

**arXiv**: [2612.27192](https://arxiv.org/abs/2612.27192) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-3D, 3d-editing, continuous-control, training-free, benchmark, Computer Vision Center | **Categories**: cs.CV, cs.GR | **Pages**: 10

**Authors**: David Serrano-Lozano; Duygu Ceylan; Yannick Hold-Geoffroy; Iliyan Georgiev; Javier Vazquez-Corral; Anna Frühstück

**Affiliation**: Computer Vision Center; Universitat Autònoma de Barcelona; Adobe Research

**Abstract**

> Instruction-based methods let users edit 3D assets from a text prompt but return a single edited asset, leaving users no control over how strongly the instruction is applied. We present perceptually uniform sliders for 3D editing, a training-free method that turns a 3D asset and a text instruction into a continuous sequence of assets, where equal slider steps produce equal perceptual change. Our method has two parts. First, an image-guided editor builds the maximum-strength endpoint. We lift the edited render of the asset to 3D and merge with the input, so that only the regions touched by the edit are regenerated. Second, we recast 3D morphing as a slider rather than interpolation. Each intermediate asset is generated independently and anchored to both endpoints. Reproducing both endpoints exactly preserves object identity and removes jumps between adjacent steps. Because each intermediate asset is generated independently of its neighbors, stops can be placed at perceptually uniform intervals. We further introduce the first benchmark for continuous 3D editing, where our sliders show improved uniformity and monotonicity over existing methods, while achieving the highest edit fidelity among compared 3D editors. Finally, our sliders are composable, meaning several instructions can be combined, and can be easily ported to other 3D generators.

**Key findings**

- **Finding**: 论文提出首个连续 3D 编辑基准，并在 DreamSim 度量下显示其滑块变化接近对角线式感知均匀，而 MorphAny3D 与 SS3D 出现突然跳变。
- **Inference**: 让每个中间资产独立生成并同时锚定两个端点（S(0)=A、S(1)=B），可消除相邻步跳变并保持物体身份。
- **Recommendation**: 需要让用户连续调节文本指令强度的 3D 编辑系统，可采用其免训练端点锚定方案并把多条指令滑块组合使用。

**Key figures**

*Framework - Our 3D slider produces perceptually uniform edit strengths. Each row edits a 3D asset with the instruction above it. From left to right, we show the input asset, five intermediate steps and*

![Perceptually Uniform Sliders for 3D Editing - framework](res/2612.27192_framework.png)

*Result - Perceptual uniformity on 3D sliders. Our 3D slider achieves close to perceptual uniformity according to DreamSim [8] (diagonal line), while MorphAny3D [33] and SemanticSlider3D (SS3D) have s*

![Perceptually Uniform Sliders for 3D Editing - result](res/2612.27192_result.png)

**Why this ranks #15**: 免训练 3D 编辑滑块：图像引导编辑器构造最强端点并提升回 3D，形变重构成锚定两端点的滑块，使等距滑块步长带来近似相等感知变化，并给出首个连续 3D 编辑基准。

---

### 16. Generative Event Retiming: Context-Preserving Event-Time Control in Video

**arXiv**: [2612.32385](https://arxiv.org/abs/2612.32385) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-3D, video-editing, temporal-control, correspondence, retiming, Adobe Research | **Categories**: cs.AI, cs.CV | **Pages**: 17

**Authors**: Xiangbo Gao; Li Li; Yidong Huang; Bo Ni; Samyadeep Basu; Seunghyun Yoon; Tyler Derr; Xiaolei Huang; Yu Wang; Thien Huu Nguyen; Yue Zhao; Zhengzhong Tu

**Affiliation**: Adobe Research; Texas A&M University; University of Southern California; UNC Chapel Hill; Vanderbilt University

**Abstract**

> A generated or captured video can contain the right event at the wrong time: a reaction comes too early, or a punch lands off the beat. Existing editors offer rich semantic and spatial control, but global retiming changes the entire shot and track-based motion editing requires specifying a target trajectory. We formulate generative event retiming: given a source video, a Participant mask, and a target interval, move or locally rescale the selected event along its observed spatial path while keeping unrelated Context on the source timeline and coherently adapting unselected Dependents and event-induced Effects. We introduce EventRetime, a correspondence-conditioned source-video editor. Because natural video collections lack matched timing counterfactuals, our camera-aware data engine constructs 1,051 human-screened training pairs; bidirectional supervision and Dependent-mask dropout teach the model to infer coupled content from Participant-only control. EventRetime injects a compact output-to-source Residual Positional Encoding into a pretrained VACE editor. We also introduce EventRetime-Syn and EventRetime-Real. Relative to the strongest competing baseline, EventRetime reduces Warp MAE from 5.8 to 2.1 frames on the paired track and from 6.2 to 2.4 frames on the real track. Compared with direct composition, annotators prefer EventRetime for locality in 92.5% and overall quality in 88.8% of judgments. These results establish explicit event-time correspondence as an accurate and measurable control primitive for source-video editing. Code and datasets will be released.

**Key findings**

- **Finding**: 相对最强竞争基线，EventRetime 将 Warp MAE 从 5.8 帧降到 2.1 帧（paired 轨道）、从 6.2 帧降到 2.4 帧（real 轨道）。
- **Inference**: 把事件时间对应显式注入预训练 VACE 编辑器（Residual Positional Encoding）并保留背景 Context，可让被选事件沿原空间路径移动而其余内容留在源时间线。
- **Recommendation**: 需要做事件提前或滞后这类局部时间编辑时，可参考其相机感知数据引擎构造反事实时序对并用 Dependent 掩码 dropout 训练。

**Key figures**

*Framework - Task definition and event-relative roles. The reader is the Participant, the book is a coupled Dependent, the moving cast shadow is an Effect, and the remaining library is Context. The edit*

![Generative Event Retiming: Context-Preserving Event-Time Control in Video - framework](res/2612.32385_framework.png)

*Result - System overview. Stage 1 obtains roles, intervals, tracks, and camera poses; Stage 2 constructs counterfactual pairs while restoring camera motion and Context; and Stage 3 trains the editor*

![Generative Event Retiming: Context-Preserving Event-Time Control in Video - result](res/2612.32385_result.png)

**Why this ranks #16**: 提出生成式事件重定时，保留 Context 在源时间线并适配 Dependent 与 Effects；1,051 对人工筛选样本，Warp MAE 5.8→2.1 帧，92.5% 标注者偏好其局部性。

---

### 17. Spatiotemporal Responses Guide Diffusion Transformer Editing

**arXiv**: [2612.33299](https://arxiv.org/abs/2612.33299) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-3D, video-editing, diffusion-transformer, response-modeling, training-free, School of Intelligence Science and | **Categories**: cs.CV | **Pages**: 35

**Authors**: Muyang Zhang; Yifan Zhang; Fanfan Ji; Jian Cheng; Xiaotong Yuan

**Affiliation**: School of Intelligence Science and Technology, Nanjing University; Institute of Automation, Chinese Academy of Sciences

**Abstract**

> Diffusion transformers index their hidden tokens by space and video time, and correspondence methods can locate a subject inside them. Locating a subject, however, does not tell an editor how strongly, in which direction, or with what spatial spread a hidden write will change the generated video. This gap is measurable: a direct-head observer predicts the direction of a write with cosine 0.993 yet misses its magnitude with relative error 0.81, pooled observations cancel signed regional effects, and responses cached at one denoising state fail at another. We introduce ST-Lens, which measures the signed, coordinate-resolved downstream response of candidate writes through the frozen network, and response-coupled residual editing (RCRE), which fits a requested change under a hidden-state budget and verifies each finite write before sampling continues. On 768 held-out image-DiT writes, ST-Lens reduces response-prediction error by 37.15% relative to frozen-path observation. Through complete Wan rollouts, measured responses reduce motion-target error from 0.264 to 0.024 px/s. On the full DAVIS editing benchmark, ST-Lens reaches 81.12% joint position-motion accuracy and leads all six reported metrics. A seven-scene extension reaches 93.36% joint accuracy and 0.7513 foreground SSIM. Ablations show that coordinate preservation, current-state measurement, feature-derived supports, and the measured hidden writes each contribute to these gains.

**Key findings**

- **Finding**: ST-Lens 在 768 个留出 image-DiT 写操作上把响应预测误差相对冻结路径观测降低 37.15%，并在完整 Wan rollout 中把运动目标误差从 0.264 降到 0.024 px/s。
- **Inference**: 直头观测能预测写入方向（余弦 0.993）却错估幅度（相对误差 0.81），因此编辑必须测量当前去噪状态下带符号、带坐标的响应。
- **Recommendation**: 在扩散 Transformer 做定位式视频编辑时，可用 ST-Lens 与 RCRE 先测量再验证有限写入；DAVIS 上联合位置-运动准确率达 81.12%。

**Key figures**

*Result - ST-Lens measures the action of a hidden write. The original overview shows model-specific frozen suffixes and native output grids. Calibration and current-state probes estimate signed respon*

![Spatiotemporal Responses Guide Diffusion Transformer Editing - result](res/2612.33299_result.png)

**Why this ranks #17**: 测量扩散 Transformer 隐状态写入的带符号坐标响应，配合 RCRE 验证每次写入；768 个留出写入上误差降 37.15%，DAVIS 联合位置-运动准确率 81.12%。

---

### 18. Leveraging Diffusion MLLMs for Image Editing via Dynamic Masked Generation

**arXiv**: [2612.34608](https://arxiv.org/abs/2612.34608) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-3D, image-editing, diffusion-mllm, training-free, masked-generation, Hong Kong University of Science and | **Categories**: cs.CV | **Pages**: 38

**Authors**: Zhen Wang; Yilei Jiang; Fengda Zhang; Han-Jia Ye; Jun Xiao; Long Chen

**Affiliation**: The Hong Kong University of Science and Technology; Nanyang Technological University; Nanjing University; State key lab of CAD&CG, Zhejiang University

**Abstract**

> Diffusion Multimodal Large Language Models (dMLLMs) have recently emerged as a powerful paradigm for multimodal generation. Their localized and progressive masked generation property naturally provides a promising foundation for training-free text-based image editing, \ie, explicitly preserving editing-irrelevant regions from the source image, while treating regions to be edited as masked tokens for regeneration guided by the target prompt. Existing dMLLM-based editing method, however, relies on fixed edit masks, static source guidance, and pre-defined generation trajectories, resulting in inflexible edit localization and degraded source consistency. In this paper, we propose DynEdit, a general training-free framework that better exploits the intrinsic generation properties of dMLLMs for flexible and faithful image editing. Specifically, we introduce a parallel dual-branch framework that enables dynamic masked generation with three key designs: 1) Dynamic edit localization to automatically identify editable tokens throughout generation. 2) Adaptive source guidance to adjust source preservation according to specific editing areas and generation steps. 3) Edit-aware token decoding to dynamically refine the decoding schedule for more reliable generation. Extensive experiments on diverse image benchmarks have demonstrated that DynEdit consistently improves editing quality, editing efficiency, and source preservation under both mask-free and external mask-grounded settings, exhibiting strong generalization in various editing scenarios.

**Key findings**

- **Finding**: DynEdit 在 dMLLM（Lumina-DiMOO / MMaDA）上做免训练编辑，采用 64 步生成与并行双分支动态掩码，无需依赖 SAM 等外部掩码。
- **Inference**: 把编辑定位、源图引导强度与解码顺序都随生成步动态调整，比固定掩码加静态源引导更能兼顾局部改对与源图一致。
- **Recommendation**: 已有扩散 MLLM 想加免训练文本编辑能力时可复用 DynEdit，其在 16 步起即可持续优于 GIDE。

**Key figures**

*Framework - Comparison of GIDE and our method. The generation process visualizes steps 0, 16, 32, 48, 64 of a 64-step generation. (a) GIDE uses an extra mask from SAM, while we directly start from fully*

![Leveraging Diffusion MLLMs for Image Editing via Dynamic Masked Generation - framework](res/2612.34608_framework.png)

*Result - Framework Overview. It builds on a parallel dual-branch architecture with three key designs for dynamic masked generation. We take the fully masked initialization as an example here.*

![Leveraging Diffusion MLLMs for Image Editing via Dynamic Masked Generation - result](res/2612.34608_result.png)

**Why this ranks #18**: 面向扩散 MLLM 的免训练编辑框架：并行双分支动态掩码生成，含动态编辑定位、自适应源引导与编辑感知解码；不依赖外部掩码，默认 64 步生成。

---

## 3D 重建（NeRF / 3DGS / 深度 / 占据） · `recon_3d` (7 papers)

### 19. DMap: Efficient Dense Matching and Bundle Adjustment for Accurate 3D Reconstruction

**arXiv**: [2612.35478](https://arxiv.org/abs/2612.35478) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, dense-matching, bundle-adjustment, 3d-reconstruction, feed-forward, ETH Zurich | **Categories**: cs.CV | **Pages**: 31

**Authors**: Xudong Jiang; Philipp Lindenberger; Paul-Edouard Sarlin; Silvano Galliani; Christoph Vogel; Sunghwan Hong; Marc Pollefeys

**Affiliation**: ETH Zurich; Google; Microsoft Spatial AI Lab

**Abstract**

> Deep 3D models provide remarkable global robustness, but direct regression acts as an information bottleneck that discards sub-pixel geometric constraints. Conversely, classical optimization achieves sub-pixel precision but fails to scale to dense correspondences and relies on heuristic, discrete track building. We present DMap, a framework that bridges frozen foundation representations with efficient dense optimization. First, DMap extracts dense multi-view correspondences from the latent features of a frozen multi-view backbone, amortizing per-view representation computation so that per-pair decoding reduces to lightweight coarse feature matching and local convolutional refinement. Second, we resolve the efficiency bottleneck of dense bundle adjustment by exploiting a regular view graph over regular 2D pixel grids rather than irregular point tracks. By anchoring tracks to source rays, dense warps enter the optimization directly without keypoint quantization or track merging, and millions of depth variables are marginalized in parallel within milliseconds. DMap achieves state-of-the-art accuracy across unordered (ETH3D, Texture-Poor) and sequential (TUM RGB-D, ETH3D-SLAM) benchmarks, improving relative-pose AUC@$1^\circ$ to 88.6% on ETH3D. Code will be available at https://github.com/cvg/dmap.

**Key findings**

- **Finding**: DMap 在 ETH3D 上把相对位姿 AUC@1° 提升到 88.6%，覆盖无序（ETH3D、Texture-Poor）与序列（TUM RGB-D、ETH3D-SLAM）两类基准。
- **Inference**: 用规则视图图上的稠密像素网格替代不规则点轨迹、把百万个深度变量并行列边缘化，使稠密 BA 不再是速度瓶颈。
- **Recommendation**: 做高精度多视图重建时可把冻结前馈骨干与轻量稠密 BA 优化结合，其代码将在 https://github.com/cvg/dmap 发布。

**Key figures**

*Framework - Accurate and fast dense bundle adjustment. (Left) Dense points and cameras (red) that DMap reconstructs on the IMC 2023 (Chow et al., 2023) cyprus scene. (Right) Relative-pose AUC at 1◦again*

![DMap: Efficient Dense Matching and Bundle Adjustment for Accurate 3D Reconstruction - framework](res/2612.35478_framework.png)

*Result - Pipeline overview. (A) A frozen feed-forward network predicts the initial cameras and depths. (B) The upper lane runs once per view and is shared by all edges i →j (lower lane). The insets f*

![DMap: Efficient Dense Matching and Bundle Adjustment for Accurate 3D Reconstruction - result](res/2612.35478_result.png)

**Why this ranks #19**: 冻结多视图骨干潜特征提稠密对应，再在规则视图图上做高效稠密 BA；ETH3D 相对位姿 AUC@1° 达 88.6%，毫秒级并行边缘化百万级深度变量。

---

### 20. ZIPP: Fast and Pixel-Precise Refinement of 3D Reconstructions

**arXiv**: [2612.33552](https://arxiv.org/abs/2612.33552) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, bundle-adjustment, correspondence, refinement, feed-forward, University of Tokyo | **Categories**: cs.CV | **Pages**: 17

**Authors**: Tianhan Xu; Tatsuya Harada

**Affiliation**: The University of Tokyo; RIKEN

**Abstract**

> Feed-forward models reconstruct 3D scenes from hundreds of images in a single pass, but the resulting geometry often lacks precision. To improve accuracy, recent methods adopt bundle adjustment from classical structure from motion, jointly refining camera parameters and 3D points. However, establishing the required correspondences typically involves searching over large image regions or performing expensive multi-view reasoning. This step can take longer than the initial reconstruction. Our key observation is that the initial reconstruction, while imperfect, already tells us where to look for correspondences. When projected into other views, the predicted 3D points often fall within a few pixels of their true correspondences. Building on this observation, we introduce ZIPP, which refines 3D reconstructions by reducing correspondence estimation to local alignment. We show that a small CNN applied independently to each image suffices for accurate alignment. ZIPP reuses each image's feature pyramid across all overlapping image pairs to refine the projected locations of sampled points from coarse to fine, yielding precise correspondences for self-calibrating bundle adjustment. On ETH3D, ZIPP raises pose AUC at 1° from 23.3 to 87.1, achieving nearly identical accuracy to dense two-view matching while estimating correspondences over 300x faster at comparable resolutions. The gains span a wide range of scenes and scales, from individual objects captured in a handful of images to large indoor and outdoor environments reconstructed from thousands of views, and refinement consistently takes less time than the initial reconstruction. Trained in just 74 minutes on a single GPU, the same network improves camera accuracy across all eight feed-forward models we evaluate. Without retraining, ZIPP also improves COLMAP reconstructions, even for cameras with a 195° fisheye field of view.

**Key findings**

- **Finding**: 在 ETH3D 上 ZIPP 把位姿 AUC@1° 从 23.3 提升到 87.1，估计对应点的速度比稠密双视图匹配快 300 倍以上，网络单卡训练仅需 74 分钟。
- **Inference**: 初始重建投影误差中位数仅 1.9 像素（90% 在 5.9 像素内），足以把对应估计降级为局部对齐，无需全局搜索或多视图推理。
- **Recommendation**: 若已用前馈模型拿到粗重建，可直接接 ZIPP 做像素级精修，且无需重训即可改善 COLMAP 乃至 195° 鱼眼相机。

**Key figures**

*Framework - ZIPP refines a 1,106-view reconstruction in 12.9 seconds. (a) Courthouse [28] reconstructed from unposed, uncalibrated images, with the dense fusion above and the refined sparse points and c*

![ZIPP: Fast and Pixel-Precise Refinement of 3D Reconstructions - framework](res/2612.33552_framework.png)

*Result - Overview of ZIPP. (1) A small CNN extracts a feature pyramid independently from each image, while the initial reconstruction predicts where each query pixel appears in overlapping views. (2)*

![ZIPP: Fast and Pixel-Precise Refinement of 3D Reconstructions - result](res/2612.33552_result.png)

**Why this ranks #20**: 把对应估计化简为局部对齐：小 CNN 特征金字塔由粗到细细化投影点；ETH3D 位姿 AUC@1° 23.3→87.1，对应估计比稠密双视图匹配快 300 倍以上，单卡训练 74 分钟。

---

### 21. PowerCAR: Power Diagrams for Convex Approximate Reconstruction

**arXiv**: [2612.20341](https://arxiv.org/abs/2612.20341) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, convex-decomposition, power-diagram, shape-reconstruction, feed-forward, Simon Fraser University | **Categories**: cs.CV | **Pages**: 17

**Authors**: Aditya Vora; Maksim Vernikovskiy; Guangda Ji; Andrea Tagliasacchi; Shrisudhan Govindarajan; Hao Zhang

**Affiliation**: Simon Fraser University; University of Toronto

**Abstract**

> We introduce PowerCAR, a learning-based method for convex approximate reconstruction (CAR) that represents 3D shapes as sets of non-overlapping convex pieces. Whereas approximate convex decomposition favors coverage but permits overlap, PowerCAR guarantees non-overlap through the convex cells of a power diagram. We train a feedforward network without ground-truth decompositions, balancing reconstruction accuracy and compactness through two self-supervised losses. A reconstruction loss fits the shape, while a partition loss merges pieces to reduce their number. The number of pieces adapts to each shape rather than being fixed in advance. When coverage takes priority, the same prediction yields PowerACD, covering every input vertex without retraining. Across three benchmarks, PowerCAR achieves lower concavity than optimization-based ACD, learned ACD, and convex reconstruction baselines at fixed granularity, with lower reconstruction error on two. PowerCAR computes convex pieces one to two orders of magnitude faster than optimization-based ACD and learned ACD, while PowerACD is faster than all ACD baselines.

**Key findings**

- **Finding**: PowerCAR 与 PowerACD 在 V-HACD、PartObjaverse-Tiny、Thingi10K 三个基准上，对固定粒度均取得比优化式与学习式 ACD 更低的凹度，且计算速度快 1 到 2 个数量级。
- **Inference**: 用 power diagram 的凸单元天然保证不重叠，再以重建损失拟合形状、分割损失合并部件，无需真值分解即可得到自适应件数的紧凑网格。
- **Recommendation**: 做物理仿真资产生成时，可关注其零件不重叠带来相对 LCD 4.5× 的仿真步加速。

**Key figures**

*Result - Anatomy of PowerCAR/PowerACD – Given an input shape (top left), (a) our network predicts a power diagram whose interior cells are convex by construction and tile the interior of the shape. (*

![PowerCAR: Power Diagrams for Convex Approximate Reconstruction - result](res/2612.20341_result.png)

**Why this ranks #21**: 用 power diagram 凸单元保证分块不重叠，无真值分解下靠重建与分割两项自监督损失自适应件数；三基准凹度更低，计算比优化/学习式 ACD 快 1–2 个数量级。

---

### 22. FlexAvatar++: Reconstructing Animatable Gaussian Head Avatars from a Single Image

**arXiv**: [2612.23969](https://arxiv.org/abs/2612.23969) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, head-avatar, single-image, gaussian-splatting, multi-view-synthesis, Tsinghua University | **Categories**: cs.CV | **Pages**: 21

**Authors**: Cheng Peng; Zhuo Su; Liao Wang; Zhuo Chen; Chao Xu; Yuan Sun; Guanyi Chu; Zhaohu Li; Yufan Wang; Jingjing Zhao; Zheng Lv; Jingxiang Sun

**Affiliation**: Tsinghua University; ByteDance

**Abstract**

> Building practical avatar creation systems from casually captured portraits remains challenging, as they must reconstruct photorealistic and animatable 3D head avatars while jointly satisfying identity fidelity, flexible acquisition, efficient creation without per-subject optimization, and real-time animation under limited input observations. To address these challenges, we present FlexAvatar++, a practical single-image avatar creation framework that reconstructs animatable Gaussian head avatars from a casually captured portrait and supports real-time driving on mobile devices. Our key idea is to convert under-constrained single-image reconstruction into better-conditioned multi-view reconstruction through a reconstruction-oriented multi-view synthesizer (RMS), which generates same-expression views under controlled cameras. A feed-forward reconstruction model aggregates these views into a UV-aligned latent representation and decodes a static Gaussian avatar. A lightweight UV-space dynamic branch then predicts position-map-guided expression residuals and decodes dynamic Gaussians for mobile real-time driving. We further build a large-scale hybrid data engine by combining captured 3D data with generated pseudo-4D data under hybrid supervision, improving identity diversity and robust generalization. Extensive experiments show that FlexAvatar++ achieves a strong balance among reconstruction fidelity, single-image usability, cross-identity generalization, and animation efficiency, outperforming existing methods in visual quality, 3D consistency, and real-time drivability.

**Key findings**

- **Finding**: FlexAvatar++ 在推理时用 13 帧序列（5 个过渡帧加 8 个环绕帧）替代离线数据生成的 97 帧序列，并可在 PICO 4 Ultra 等移动头显上实时驱动。
- **Inference**: 用面向重建的多视角合成器 RMS 把单图转成同表情多视角，使欠约束单图重建变为条件更好的多视角重建，且无需逐人优化。
- **Recommendation**: 做单图可动画头部化身时可借鉴其 UV 空间轻量动态分支与混合数据引擎（FaceCap 加生成伪 4D 数据）。

**Key figures**

*Framework - FlexAvatar++ reconstructs high-fidelity animatable Gaussian head avatars from a single input image without user-provided camera parameters or expression labels. RMS generates same-expression m*

![FlexAvatar++: Reconstructing Animatable Gaussian Head Avatars from a Single Image - framework](res/2612.23969_framework.png)

*Result - Overview of FlexAvatar++. RMS transforms a single portrait into same-expression multi-view observations under controlled cameras. Their known camera parameters are used internally for reconstr*

![FlexAvatar++: Reconstructing Animatable Gaussian Head Avatars from a Single Image - result](res/2612.23969_result.png)

**Why this ranks #22**: 单图可动画高斯头部化身，渲染导向多视角合成器 RMS 生成同表情受控视角；推理仅 13 帧序列，轻量 UV 空间动态分支可在 PICO 4 Ultra 等移动头显实时驱动。

---

### 23. VDGS: Improving Fidelity in Fast 3D Gaussian Splatting Training via Virtual Densification

**arXiv**: [2612.33250](https://arxiv.org/abs/2612.33250) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, 3d-gaussian-splatting, densification, fast-training, iclr-2027, Zhejiang University | **Categories**: cs.CV | **Pages**: 23

**Authors**: Xiaobin Deng; Changyu Diao; Min Li; Duanqing Xu

**Affiliation**: Zhejiang University

**Abstract**

> Fast 3D Gaussian Splatting training must improve fidelity with limited densification. Existing candidate criteria often aggregate gradients or errors at the parent level. Averages over visible views hide how often a Gaussian is seen, and pooling responses over the parent obscures differences between the two sides of a proposed split. We propose VDGS, based on Virtual Densification (VD), to rank candidate splits before creating children. Parent gradient statistics first nominate candidates; the prescribed split geometry then partitions their pixelwise backward signals into two virtual child domains. VDGS combines the activity on both sides with the difference in their net gradient directions. It accumulates these scores across views to decide which parents to split. It reuses the regular backward pass without temporary children or trial training. We compare methods under matched growth budgets on nine Mip-NeRF 360 scenes, averaging runs within each scene. Full VDGS gains 0.45 dB in mean PSNR over direct AbsGS, with higher SSIM and lower LPIPS. Project page: https://xiaobin2001.github.io/VDGS-Web/

**Key findings**

- **Finding**: 在九个 Mip-NeRF 360 场景、匹配生长预算的设定下，完整 VDGS 相对直接 AbsGS 平均 PSNR 提升 0.45 dB，并取得更高 SSIM 与更低 LPIPS。
- **Inference**: 父级梯度平均会混淆分裂两侧差异，用预设分裂几何把逐像素反向信号分成两个虚拟子域并比较其净梯度方向，可更好排序候选分裂。
- **Recommendation**: 快速 3DGS 训练中若密集化预算有限，可用 VDGS 在创建子高斯前排序候选，且无需临时子节点或试训练。

**Key figures**

*Framework - VDGS insight and virtual evaluation. Top: Equal parent demand and the same pre- scribed split can yield different split potential. Bottom: Projected hypothetical child centers define two vir*

![VDGS: Improving Fidelity in Fast 3D Gaussian Splatting Training via Virtual Densification - framework](res/2612.33250_framework.png)

*Result - Complete-system qualitative comparison. Test-set examples from Garden, Room, Train, and Playroom use the same view and crop within each row, enlarged with bicubic interpolation. Red boxes lo*

![VDGS: Improving Fidelity in Fast 3D Gaussian Splatting Training via Virtual Densification - result](res/2612.33250_result.png)

**Why this ranks #23**: 虚拟增密在创建子高斯前排序候选分裂；九个 Mip-NeRF 360 场景、匹配生长预算下，相对直接 AbsGS 平均 PSNR 高 0.45 dB，SSIM 更高、LPIPS 更低。

---

### 24. MPGS-SLAM: Robust Metric Gaussian Splatting SLAM from a Single Plenoptic Camera

**arXiv**: [2612.33696](https://arxiv.org/abs/2612.33696) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, gaussian-splatting, slam, plenoptic-camera, metric-scale, Technical University of Munich | **Categories**: cs.CV, cs.RO | **Pages**: 17

**Authors**: Qing Cheng; Binyu Fang; Clemens Heckmann; Julian J. Zirbel; Aymeric Fleith; Daniel Cremers; Niclas Zeller

**Affiliation**: Technical University of Munich; MCML; Karlsruhe University of Applied Sciences

**Abstract**

> Metric scale is what monocular SLAM lacks, and the usual remedy requires a second device. A focused plenoptic camera delivers images and decoded metric depth maps, yet the systems built on it stop at sparse odometry, and Gaussian splatting SLAM, which delivers dense and renderable maps, has no metric scale from a single camera. We present MPGS-SLAM, the first online metric Gaussian splatting SLAM for a single focused plenoptic camera. The plenoptic depth enters a metric bundle adjustment, a learned dense bundle adjustment with the depth as metric anchors, so poses and map are metric in every stage, and one scale per keyframe stops the depth's errors from bending the trajectory. This holds only if the depth's error is treated by its structure rather than as noise, so we model it hierarchically: a systematic bias calibrated once per camera, a per-frame scale error removed online by metric scale alignment while the prior's absolute scale is kept, and per-pixel noise entered as a weight. Guarded bundle-adjustment steps keep tracking stable on fast and low-texture stretches, where the image offers little to match and the depth few anchors. On LiFMCR, MPGS-SLAM lowers the metric trajectory error against the plenoptic odometry PRISM-VO from 84.86 to 7.06 mm, and from 413.97 to 11.55 mm on hard sequences, and it carries over to the SSPVO dataset. We also introduce LiFLab, to our knowledge the first dataset on which the depth of a plenoptic SLAM map can be evaluated against a reference depth sensor. On its four recordings MPGS-SLAM has the lowest trajectory error and the lowest depth error without scaling.

**Key findings**

- **Finding**: 在 LiFMCR 上 MPGS-SLAM 将相对光场里程计 PRISM-VO 的度量轨迹误差从 84.86 降到 7.06 mm，困难序列从 413.97 降到 11.55 mm。
- **Inference**: 把光场深度误差按结构分层（每相机一次径向偏置校准、每关键帧在线尺度对齐、逐像素噪声加权）而非当噪声处理，才能让位姿与地图在每个阶段保持度量尺度。
- **Recommendation**: 用单台聚焦光场相机做度量 SLAM 时可参考其度量 BA 锚点与 guarded BA 步，在低纹理快速运动段保持跟踪。

**Key figures**

*Result - Overview of MPGS-SLAM. The online metric tracker estimates the keyframe poses Tk and inverse depth maps dk by dense bundle adjustment (BA) using the plenoptic depth prior as metric anchors.*

![MPGS-SLAM: Robust Metric Gaussian Splatting SLAM from a Single Plenoptic Camera - result](res/2612.33696_result.png)

**Why this ranks #24**: 首个单台聚焦光场相机的在线度量高斯泼溅 SLAM；LiFMCR 上轨迹误差由 84.86 降至 7.06 mm，困难序列由 413.97 降至 11.55 mm，并发布 LiFLab 数据集。

---

### 25. Latent Bridge Trajectory Distillation for 3D Super-Resolution

**arXiv**: [2612.34705](https://arxiv.org/abs/2612.34705) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, 3d-super-resolution, 3d-gaussian-splatting, distillation, novel-view-synthesis, Carnegie Mellon University | **Categories**: cs.CV | **Pages**: 37

**Authors**: Zhe Xiao; Jun Xiao; Jiarong Lian; Yushen Zuo; Hao Xie; Kin-Man Lam

**Affiliation**: Carnegie Mellon University; The Hong Kong Polytechnic University; The Chinese University of Hong Kong, Shenzhen

**Abstract**

> Synthesizing high-resolution (HR) novel views from given low-resolution (LR) observations with known camera poses is intrinsically ill-posed. Existing 3D Gaussian Splatting (3DGS) super-resolution (SR) methods typically incorporate pretrained restoration priors into the optimization process. However, conventional diffusion-based restoration methods follow a noise-to-HR trajectory that is poorly aligned with the 3DGS optimization initialized from LR observations, and HR details inferred independently across views can be inconsistent. To address these issues, we propose Latent Bridge Trajectory Distillation (LBTD), which progressively distills restoration knowledge along an LR-anchored restoration trajectory into the 3D representation. Specifically, a multi-view latent bridge transports LR observations directly toward the HR distribution, while a cross-view adapter enables pose-nearest views to exchange complementary information for more consistent detail recovery. Trajectory distillation then maintains a persistent bridge trajectory across successive 3DGS optimization stages, where clean HR images are estimated at intermediate steps and updated 3D renderings are fed back to advance the trajectory. For detail enhancement, we propose detail-aware Gaussian splitting, which allocates finer primitives along directions where SR supervision reveals structures beyond the evidence available in the LR observations. Experiments show that LBTD achieves state-of-the-art performance, outperforming 3DSR by 0.31-0.89 dB in PSNR while using fewer Gaussians. In addition, LBTD recovers richer details with fewer distortions, leading to sharper and more faithful HR renderings.

**Key findings**

- **Finding**: LBTD 在 3DGS 超分上比 3DSR 高出 0.31-0.89 dB PSNR，同时使用更少的高斯原语。
- **Inference**: 常规扩散复原的 noise-to-HR 轨迹与从 LR 初始化的 3DGS 优化不对齐，改为在 LR 锚定的持久轨迹上迭代蒸馏并回灌渲染结果，可提升多视图一致性。
- **Recommendation**: 做低分辨率观测下的高分辨率新视角合成时，可关注其 detail-aware Gaussian splitting 按监督揭示的方向分配更细原语。

**Key figures**

*Framework - Comparison of multi-view consistency between existing methods and our method.*

![Latent Bridge Trajectory Distillation for 3D Super-Resolution - framework](res/2612.34705_framework.png)

*Result - Overall pipeline of LBTD. After LR initialization, LBTD alternates multi-view bridge prediction, 3DGS distillation with detail-aware splitting, and rendering feedback along a persistent LR-t*

![Latent Bridge Trajectory Distillation for 3D Super-Resolution - result](res/2612.34705_result.png)

**Why this ranks #25**: 低分辨率锚定的多视图潜桥复原轨迹蒸馏进 3D 表示，并提出细节感知高斯分裂；相比 3DSR 在更少高斯下 PSNR 高 0.31-0.89 dB。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- aigc_3d axis final count: 25
- Wild-cards in this axis: 0
- Figure assets: 2026-12-22/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-22_aigc_3d_entry.md`.
