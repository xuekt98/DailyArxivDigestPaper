# Mine Arxiv Daily Digest - 2026-12-16 (AIGC 生成 / 编辑 / 3D 重建 Axis, 30 papers)

**Generated**: 2026-12-16 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-15 (announced 2026-12-16 01:00 UTC)

**Batch window**: 2026-12-09T19:00:00Z .. 2026-12-15T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: aigc_3d (30 papers, base 30, cap 35)

**Directions**: aigc_generation (1), aigc_editing (5), recon_3d (24)

**Selection**: 30 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 图像 / 视频 / 3D / 4D 内容的生成与编辑，以及从观测中恢复几何的 3D 重建

**Wild-card**: 0 篇 —— aigc_generation 92 篇、aigc_editing 37 篇、recon_3d 124 篇够格候选都远超本轴的入选数，名额全部由同轴内更靠前的论文占满，没有启用任何补位名额。

本轴 30 篇正好打满基准 30，但内部分配极端：recon_3d 24 篇（基准 7，超基准 17）、aigc_editing 5 篇（基准 5，正好打满）、aigc_generation 仅 1 篇（基准 18）——aigc_generation 本轮 rel≥8 供给只有 1 篇，缺的 17 个名额由同轴的 recon_3d 吸收；recon_3d 的 4 篇 rel≥9 全部入选，其余 20 个名额由 rel8 候选按分数补齐。

---

## AIGC 生成（图像 / 视频 / 3D / 4D） · `aigc_generation` (1 papers)

本轮只有 1 篇（rel≥8 供给仅 1 篇）。UniDriveDreamer2 用几何引导双流扩散联合生成多视角 RGB 视频与 LiDAR 序列，nuScenes 上 FID/FVD/JSD/MMD 分别降 6.41%/9.88%/28.21%/33.33%，并提升下游 mAP 与 NDS。按「薄 direction 让出而不是被填充」的口径只留 1 篇，缺的 17 个名额由同轴的 recon_3d 吸收；该方向当天够格候选有 92 篇，但 relevance 达到 8 的只有这一篇，其余多为 5–7 分，按分数排不进榜。

### 1. UniDriveDreamer2: Geometry-Guided Dual-Stream Diffusion for Joint Driving Video and LiDAR Generation

**arXiv**: [2612.20349](https://arxiv.org/abs/2612.20349) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-3D, driving-scene-generation, lidar-generation, dual-stream-diffusion, geometric-consistency, GigaAI | **Categories**: cs.CV | **Pages**: 30

**Authors**: Ziang Cui; ZhangZichuan; Jiagang Zhu; Li Ang; Tingdong Yu; Guosheng Zhao; Chaojun Ni; Xiaofeng Wang; Jiming Mao; Guan Huang; Weilong Hu; Fei Xiansong

**Affiliation**: GigaAI; Peking University; Tsinghua University; Chery International

**Abstract**

> Recent advances in multimodal driving generation enable controllable synthesis of RGB videos and LiDAR sequences. However, maintaining cross-modal geometric agreement while preserving fine LiDAR structure remains challenging. In this paper, we propose UniDriveDreamer2, a geometry-guided dual-stream diffusion framework that jointly generates multi-view RGB videos and LiDAR sequences from a first-frame RGB-LiDAR reference, layout conditions, and ego motion. The framework comprises separate RGB and LiDAR diffusion transformers linked by bidirectional bridges. The RGB branch combines history conditioning with cross-view attention for temporal and surround-view consistency. The LiDAR branch couples metric BEV voxels with a ray-aware temporal VAE and surface-ray decoding to recover sub-voxel geometry and scan structure, while semantic and height-aware layouts provide precise object control. Calibrated projection, depth-guided feature selection, and shared geometric supervision align the two streams during denoising. Furthermore, we conduct extensive experiments on nuScenes and Waymo. Specifically, on nuScenes, UniDriveDreamer2 reduces FID, FVD, JSD, and MMD by 6.41%, 9.88%, 28.21%, and 33.33%, respectively, relative to UniDriveDreamer, while maintaining strong RGB-LiDAR consistency. Our jointly generated data further improve downstream mAP and NDS by 0.31 and 0.16 percentage points, respectively.

**Key findings**

- **Finding**: 在 nuScenes 上相对 UniDriveDreamer 降低 FID 6.41%、FVD 9.88%、JSD 28.21%、MMD 33.33%，联合生成数据使下游 mAP 与 NDS 分别提升 0.31 和 0.16 个百分点。
- **Inference**: 跨模态双向桥与共享几何监督让 RGB 与 LiDAR 分支在去噪中保持几何一致，生成数据可直接反哺检测任务。
- **Recommendation**: 做自动驾驶多模态数据增广时，可优先复现其双向桥与共享几何监督设计，并用 nuScenes/Waymo 的 JSD、MMD 评估跨模态一致性。

**Key figures**

*Framework - Task and dual-stream design. (a) RGB and LiDAR reference frames and layout conditions form the inputs. (b) Dual-stream diffusion transformers (DiTs) exchange features through three bidirecti*

![UniDriveDreamer2: Geometry-Guided Dual-Stream Diffusion for Joint Driving Video and LiDAR Generation - framework](res/2612.20349_framework.png)

*Result - Overview of the dual-stream RGB–LiDAR generation framework. (a) Conditioned on one observed sensor pair, layouts, calibration, ego poses, and text, two DiTs jointly generate six-view RGB vid*

![UniDriveDreamer2: Geometry-Guided Dual-Stream Diffusion for Joint Driving Video and LiDAR Generation - result](res/2612.20349_result.png)

**Why this ranks #1**: 几何引导的双流扩散框架，用两条 DiT 经双向桥联合生成多视角行车视频与 LiDAR 序列；nuScenes 上相对 UniDriveDreamer 将 FID/FVD/JSD/MMD 分别降低 6.41%、9.88%、28.21%、33.33%，并提升下游 mAP 0.31 与 NDS 0.16 个百分点。

---

## AIGC 编辑（指令编辑 / 修补 / 个性化） · `aigc_editing` (5 papers)

5 篇都落在「不重训就能改」的编辑接口上。SliderField 在采样中拟合高斯随机场预测被跳过格子的速度，模型调用少 4–5 倍时仍比最佳步缓存快 3.5–27 倍；FaithfulEdit 把编辑写成指令条件 Schrödinger 桥，少步 PIE-Bench 达 SOTA；Agentic Video Motion Editing 用 coding agent 改写点轨迹驱动视频到视频；EraseAnything 统一擦除视频物体与叠加物并给 1,200 对基准；UE-Edit 用虚幻引擎造 41 万组编辑三元组，比 VACE-1.3B 快 44.8 倍。

### 2. SliderField: Fast Dense Sliders via Gaussian Random Fields

**arXiv**: [2612.22682](https://arxiv.org/abs/2612.22682) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-3D, training-free, gaussian-random-field, slider-editing, step-caching, video-editing, MIT | **Categories**: cs.CV, cs.LG | **Pages**: 42

**Authors**: Yu Duan; Silong Yong; Soo Ye Kim; Yilin Wang; Zhixin Shu; Tianyu Wang; Mang Tik Chiu; Xu Ma; Ayush Shrivastava; Ding Liu; Lingzhi Zhang; Yuqian Zhou

**Affiliation**: MIT; CMU; Adobe

**Abstract**

> Dense sliders give a user fine-grained continuous control of the strength of an edit, such as the age of a face or the speed of a motion in a video. Existing slider methods, however, render every strength as a separate generation, which makes a slider many times more expensive than a single edit. We observe that this computation is highly redundant: the frames of a slider differ only in the strength, and the velocity predicted by the network varies smoothly along the strength as well as along the denoising steps. Slider acceleration thus becomes a problem on a strength-by-step grid, in which one has to decide which cells to compute with the network and how to predict the rest. We present SliderField, a training-free method that answers both questions with a Gaussian random field fitted during sampling: the field predicts the velocities of the skipped cells from the computed ones, and its uncertainty determines where the network is run next. We evaluate SliderField on image and video models, on sliders with one and two attributes, and on samplers with 4 to 50 steps. At about four to five times fewer model calls, its result stays 3.5 to 27 times closer to the fully computed slider than that of the best step-caching method at the same cost, and, compared with simple frame interpolation between keyframes, it reduces the double exposures that appear when a slider changes geometry or content. In a human study, participants preferred SliderField over the accelerated baselines overall.

**Key findings**

- **Finding**: 在 4 到 50 步采样器、单属性与双属性滑杆上，约少 4 至 5 倍模型调用的设定下，SliderField 结果距完整计算滑杆比同等成本最优步缓存方法近 3.5 到 27 倍。
- **Inference**: 网络预测的速度在强度与去噪步两个方向上都平滑，因此可用一个高斯随机场同时完成跳过格点预测与下一步计算位置选择。
- **Recommendation**: 部署连续强度滑杆交互时可直接以 SliderField 作为免训练加速层，并用不确定性驱动采样配合关键帧插值对比检查几何变化处的重影。

**Key figures**

*Framework - A slider at 4× fewer model calls (GRAG 24-step, illustrative stock photo; photo credits: App. B.8). A: full slider; B: SliderField (Ours); C: FreqCa (best cache); D: keyframes + latent blend*

![SliderField: Fast Dense Sliders via Gaussian Random Fields - framework](res/2612.22682_framework.png)

*Result - Slider velocities change smoothly along the strength. A: velocities of one Depth of field slider (a block of 6 steps × 11 strengths) on their top two principal components. B: change between*

![SliderField: Fast Dense Sliders via Gaussian Random Fields - result](res/2612.22682_result.png)

**Why this ranks #2**: 把滑杆加速建模为强度×去噪步的二维网格，训练无关地在线拟合高斯随机场预测被跳过格点的速度并用其不确定性决定下一步算哪里；模型调用减少约四到五倍时，结果距完整滑杆仍比同成本最优步缓存方法近 3.5 到 27 倍。

---

### 3. Agentic Video Motion Editing with Point Tracks

**arXiv**: [2612.17336](https://arxiv.org/abs/2612.17336) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-3D, agentic-framework, point-tracks, video-motion-editing, track-conditioned-video2video, Computer Science | **Categories**: cs.AI, cs.CV | **Pages**: 26

**Authors**: Cheng-De Fan; Mian-Heng Shan; Ming-Lun Lee; Kun-Ru Wu; Yu-Chee Tseng; Yao-Chih Lee; Jia-Bin Huang; Yu-Lun Liu

**Affiliation**: Department of Computer Science, National Yang Ming Chiao Tung University; University of Waterloo; Adobe Research; University of Maryland, College Park

**Abstract**

> Many video edits change what happens rather than how things look: a pass should reach another player, or a ball should knock down all ten pins. Such motion edits must change the actions and the events they cause while keeping the rest of the video intact. Yet existing instruction-based editors and video generation models struggle with these tasks. We present an agentic framework for text-driven video motion editing. First, a coding agent measures the motion of the source video as point tracks with vision tools and writes code that turns these source tracks into target tracks for the prompt. We then use a track-conditioned video-to-video model to generate the edited video. The target tracks specify where each tracked point moves, so the model follows the edit instead of inferring it from text. The unchanged tracks preserve the rest of the scene. Finally, a fresh session of the agent reviews the result and, if the user approves, revises the tracks. Experiments on edits to actions, interactions, and physical events show that our method improves edit accuracy and preservation compared with open video editors and commercial video generation models. Project page: https://agentic-video-motion-editing.github.io/

**Key findings**

- **Finding**: 用户研究每个基线 800 票，方法相对 Aurora 的胜率 97.6%，相对 MiniMax-H3 为 56.6%，并在动作、交互与物理事件编辑上优于开源编辑器和商业视频生成模型。
- **Inference**: 将文本编辑意图显式转成目标点轨迹后再条件生成，模型只需跟随轨迹而非凭文本推断运动，从而更好保留未改动的场景。
- **Recommendation**: 做动作级视频编辑时可复用其轨迹条件视频到视频模型与审阅-修订回路，并重点检查未跟踪区域的场景保持情况。

**Key figures**

*Framework - Text-driven video motion editing. From a source video (Source) and a text prompt (Edit), our method changes the actions, interactions and physical events. It keeps the scene and the camera m*

![Agentic Video Motion Editing with Point Tracks - framework](res/2612.17336_framework.png)

*Result - Limitations of existing methods. The rack should break only after the cue ball hits it. Each column shows the same moment in all rows. Aurora [157] recolors the balls, but the rack never bre*

![Agentic Video Motion Editing with Point Tracks - result](res/2612.17336_result.png)

**Why this ranks #3**: 用编码智能体以视觉工具测量源视频点轨迹并写代码改写为目标轨迹，再由轨迹条件视频到视频模型生成编辑结果；人类评测中对 Aurora 的偏好率为 97.6%、对 MiniMax-H3 为 56.6%（每个基线 800 票）。

---

### 4. FaithfulEdit: Faithful, Fast, and Training-free Source-to-Target Image Editing via Schrödinger Bridge Transition

**arXiv**: [2612.20373](https://arxiv.org/abs/2612.20373) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-3D, training-free, schrodinger-bridge, few-step-editing, source-preservation, Tsinghua University | **Categories**: cs.CV | **Pages**: 66

**Authors**: Shaoliang Xu; Zehua Chen; Andong Wang; Jianfei Chen; Jun S. Liu; Jun Zhu

**Affiliation**: Tsinghua University; Renmin University of China

**Abstract**

> Faithful image editing requires precise modification of instruction-relevant content while preserving instruction-irrelevant source information, including global image characteristics. Balancing these competing objectives remains challenging for fast training-free methods, often resulting in suboptimal editing performance. We present FaithEdit, which boosts editing performance by inherently strengthening the alignment between the generative process and image editing task, at both the framework and dynamics levels. At the generative framework level, FaithEdit models editing as an instruction-conditioned Schrödinger bridge from the source image to the target, with the source defining the boundary prior and the instruction guiding the transition. At the generative dynamics level, our designed Ornstein--Uhlenbeck reference dynamics jointly steers instruction-relevant content toward the target and regularizes instruction-irrelevant content to remain consistent with the source. To further improve sample-level fidelity, FaithEdit introduces a guided, shallow diffusion reverse process that refines the first-stage bridge result with a high-quality edit mask derived from its accumulated edit field at no additional computational cost. Unlike recent refinement strategies that treat the result independently of the source image, this mask anchors unedited regions to the source trajectory while allowing edited regions to gain detail and plausibility. Experiments on PIE-Bench show state-of-the-art performance in few-step editing, with substantial gains over ChordEdit in the fast setting. Our advantage can be extended to multi-step editing across pretrained models against strong baselines like FlowEdit and FlowAlign.

**Key findings**

- **Finding**: 在 PIE-Bench 的 SD-Turbo 骨干上，FaithEdit 采样步数指标 19.95、PSNR 24.45，相比 ChordEdit 的 28.80 与 22.63 更优，运行时间同为 0.34 秒且无需训练。
- **Inference**: 把源图作为桥的边界先验、让参考动力学分别牵引指令相关与无关内容，可在极少采样步下同时兼顾编辑忠实度与源图保持。
- **Recommendation**: 采用少步免训练编辑时，可借鉴其从累积编辑场导出掩码的两阶段精修，并在 PIE-Bench 上按步数与 PSNR 联合评估。

**Key figures**

*Result - Overview of FaithEdit. Our pipeline has two stages: transportation and refinement. The inquiry time s = 1 −t reconstructs structures first and details next. The prior acts from s = sstart to*

![FaithfulEdit: Faithful, Fast, and Training-free Source-to-Target Image Editing via Schrödinger Bridge Transition - result](res/2612.20373_result.png)

**Why this ranks #4**: 把编辑建模为指令条件下的薛定谔桥并用 Ornstein-Uhlenbeck 参考动力学约束无关内容，再以由编辑场导出的掩码做浅层扩散精修；PIE-Bench 的 SD-Turbo 设置下采样步数指标 19.95（ChordEdit 28.80）、PSNR 24.45（22.63），运行时间 0.34 秒。

---

### 5. EraseAnything: A Unified Video Eraser for Objects and Overlays

**arXiv**: [2612.20776](https://arxiv.org/abs/2612.20776) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-3D, video-erasure, object-removal, overlay-removal, paired-data, Harbin Institute of Technology | **Categories**: cs.CV | **Pages**: 19

**Authors**: Deshui Miao; Yun Pei; Xingsen Huang; Haijun Zhang; Xin Li; Ming-Hsuan Yang

**Affiliation**: Harbin Institute of Technology, Shenzhen; Sun Yat-sen University, Shenzhen Campus; Hainan University; Pengcheng Laboratory; University of California, Merced

**Abstract**

> Removing a selected object can also require removing its shadow or reflection outside the mask, whereas an instruction to erase an overlay may leave its location entirely unspecified. We present EraseAnything, which conditions full-frame reconstruction on spatial or semantic selection and learns complete edits from incomplete cues using paired clean videos. Source--clean differences strengthen supervision for associated changes beyond the selected object, while a training-only occupancy head teaches generator features to localize targets without spatial input. Separate source, selection, and reconstruction token streams interact through asymmetric attention, allowing reconstruction to read scene evidence while keeping conditioning features independent of the noisy state. Both tasks share one set of weights trained through the four Euler updates used at inference. Because these updates remain connected, the final reconstruction loss reaches earlier predictions through later states, while intermediate clean estimates and latent-frame differences supervise appearance and motion. We further construct EraseKeep-Bench, comprising 1,200 paired variants of 200 backgrounds across six tasks and nine languages, with exact overlay supports and identity controls to measure erasure and preservation separately. EraseAnything achieves the highest PSNR on ROSE and VOR-Eval and leads mixed-overlay erasure and preservation on EraseKeep-Bench.

**Key findings**

- **Finding**: 在 EraseKeep-Bench 200 个混合叠加案例上取得 29.92 dB 编辑 PSNR，较框引导 ProPainter 高 3.74 dB；在 ROSE 与 VOR-Eval 上 PSNR 分别超过 EffectErase 2.15 dB 与 1.89 dB。
- **Inference**: 用干净配对视频的源-洁差异监督关联区域（阴影、倒影等），并用仅训练时的占据头教特征定位，可让统一权重同时处理物体擦除与叠加层擦除。
- **Recommendation**: 做视频擦除评测时可直接采用其 EraseKeep-Bench（1,200 个配对变体、200 个背景、六类任务、九种语言）以分别衡量擦除与保持能力。

**Key figures**

*Framework - Inputs (left) and outputs (right) for object and overlay removal. Green marks the SAM 3 [2] object mask, and the inset enlarges the logo. Faces are blurred in the figure. The subtitle clip c*

![EraseAnything: A Unified Video Eraser for Objects and Overlays - framework](res/2612.20776_framework.png)

*Result - Overview of EraseAnything. Condition encoding (top) supplies spatial and semantic features to a shared DiT (middle) for four-step reconstruction with asymmetric attention. Reconstruction and*

![EraseAnything: A Unified Video Eraser for Objects and Overlays - result](res/2612.20776_result.png)

**Why this ranks #5**: 以空间或语义选择为条件做全帧视频重建，用非对称注意力隔离源、选择与重建三种 token；在 EraseKeep-Bench 200 个混合叠加案例上达到 29.92 dB 编辑 PSNR、高于框引导 ProPainter 3.74 dB，ROSE 与 VOR-Eval 的 PSNR 分别超出 EffectErase 2.15 dB 与 1.89 dB。

---

### 6. UE-Edit: Engine-Rendered High-Consistency Pairs for Instruction-Based Video Editing

**arXiv**: [2612.21694](https://arxiv.org/abs/2612.21694) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-3D, instruction-based-editing, synthetic-data, unreal-engine, paired-video-data, School of Information and Communication | **Categories**: cs.CV | **Pages**: 18

**Authors**: Yangyi Cao; Yuanhang Li; Lan Chen; Yiren Song; Qi Mao

**Affiliation**: School of Information and Communication Engineering, Communication University of China; Show Lab, National University of Singapore

**Abstract**

> Training-based instruction-guided video editing relies on paired supervision to learn the desired transformations while preserving unrelated content. However, existing data construction pipelines based on generative models may introduce unintended changes and limit the range of supported editing operations. To address these limitations, we introduce UE-Edit, a controllable data construction pipeline based on Unreal Engine. By explicitly modifying only the attributes targeted by each instruction while keeping other configurations unchanged, UE-Edit produces editing pairs with accurate visual correspondence and consistent non-target content. Its automated pipeline further enables scalable construction of UE-Edit-410K, comprising 410,445 triplets of source, instructions, and target videos across 41 UE scenes and 42 fine-grained editing types. Compared with VACE-1.3B, a representative generative model to construct paired data, UE-Edit achieves a 44.8* speedup while consuming less peak GPU memory. To bridge the appearance gap between rendered scenes and real-world videos, we propose Scene-Editing Decoupled Adaptation, which separates scene appearance modeling from shared editing capability learning. Extensive experiments demonstrate the effectiveness of our dataset and method in diverse editing tasks and their generalization to real-world videos.

**Key findings**

- **Finding**: UE-Edit-410K 包含 410,445 个源视频、指令与目标视频三元组，覆盖 41 个 UE 场景与 42 种细粒度编辑类型，构造速度比 VACE-1.3B 快 44.8 倍且峰值 GPU 显存更少。
- **Inference**: 渲染引擎的显式属性控制可消除生成式配对数据带来的非目标改动，让指令视频编辑模型学到更准确的内容保持。
- **Recommendation**: 训练指令视频编辑模型时可引入此类引擎渲染配对数据，并用 SEDA 分离场景外观适配与共享编辑能力以缓解渲染到真实视频的域差。

**Key figures**

*Framework - Our UE-based dataset vs. generative-model-based dataset. (a) Generative-model-based construction applies generative video editing models to produce edited counterparts, whereas UE-based cons*

![UE-Edit: Engine-Rendered High-Consistency Pairs for Instruction-Based Video Editing - framework](res/2612.21694_framework.png)

*Result - Statistics of UE-Edit-410K. (a) word cloud of editing terms. (b) instruction-length distribution. (c) hierarchical taxon- omy covering 28 editing groups and 42 fine-grained types. and (d) sa*

![UE-Edit: Engine-Rendered High-Consistency Pairs for Instruction-Based Video Editing - result](res/2612.21694_result.png)

**Why this ranks #6**: 基于 Unreal Engine 只改动指令目标属性来构造高一致性配对数据，自动管线产出 UE-Edit-410K（410,445 个三元组、41 个场景、42 种细粒度编辑类型），相比生成式构造基线 VACE-1.3B 提速 44.8 倍且峰值显存更低；并提出解耦场景外观与编辑能力适配的 SEDA。

---

## 3D 重建（NeRF / 3DGS / 深度 / 占据） · `recon_3d` (24 papers)

24 篇里折射/半透明、流式与表面细节最密。VITRO 用高斯光线追踪穿过封闭折射容器，渲染 394 FPS、Chamfer 1.96 mm 对 3.86 mm；CountRnG 给前馈统一 3D 模型提出等效样本律，位姿精度 +9%、深度误差 −28%/−25%；Fast4DGS 用结构化二阶优化把 4DGS 提速 5 倍；MapSplat 用邻视角可微喷溅预测被遮挡表面，新区域深度提升 24%。表面侧 PNFSurf、VoxWeave 水密网格、ScatterFoam 次表面散射；动态侧 StepGauss 与 JODY 动态 PSNR 超 4 dB。

### 7. VITRO: Extracting Objects Sealed in Refractive Containers with Gaussian Ray Tracing

**arXiv**: [2612.17345](https://arxiv.org/abs/2612.17345) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, refractive-container, gaussian-ray-tracing, object-extraction, visual-hull, Computer Science | **Categories**: cs.CV | **Pages**: 50

**Authors**: Li-Zhong Szu-Tu; Ting-Lin Wu; Chia-Jui Chang; He Syu; Yi-Ruei Liu; Wei-Lun Chao; Yu-Lun Liu

**Affiliation**: Department of Computer Science, National Yang Ming Chiao Tung University; Boston University

**Abstract**

> Museum specimens sealed in jars of preserving fluid or embedded in resin can only be photographed through their containers, where straight-ray methods bake the refraction into the object. Implicit methods trace refracted rays through a closed container but render at less than one frame per second, while fast Gaussian methods handle only one open water surface or thin glass that does not bend light. We present VITRO, a Gaussian ray tracing method that refracts each ray through a closed container and confines a medium to its interior. With the container, medium, and object kept separate, the object renders alone at 394 FPS, over 4,000x faster than implicit methods. In real captures, however, occluders and reflections leave some directions poorly observed, wrapping the extracted object in a semi-transparent haze that the medium hides until the container is removed. We suppress this haze by adapting two priors to refracted rays: a Refracted Visual Hull (RVH) that marks empty space during training, and a Referenced Iterative Dataset Update (Ref-IDU) that repairs object-only renders with a diffusion model guided by the distorted photographs. On seven objects captured in water-filled containers with pseudo ground truth, VITRO halves the Chamfer distance of the best implicit, Gaussian, or coding-agent baseline (1.96 vs. 3.86 mm). On real specimens, including three jars we imaged, adding RVH and Ref-IDU reduces haze magnitude by about two-thirds, particularly in novel views. Project page: https://sytwu.github.io/VITRO/

**Key findings**

- **Finding**: 在七个水填充容器内对象的伪真值评测中，VITRO 的 Chamfer 距离为 1.96 毫米，最优隐式、高斯或编码智能体基线为 3.86 毫米；分离渲染达 394 FPS。
- **Inference**: 折射视觉壳（RVH）在训练时标记空域、参考迭代数据更新（Ref-IDU）借扩散模型修复仅目标渲染，可抑制由遮挡与反射造成的半透明雾。
- **Recommendation**: 拍摄博物馆标本等折射容器内物体时，可结合其射线折射渲染与两种折射射线先验，并保留分离的目标/介质表示以支持移除容器后观察。

**Key figures**

*Result - Reconstructing an object that cannot be taken out of its jar is challenging. (a) Haze in the liquid fits the photographs and hides until the jar is removed. (b) One novel view with and witho*

![VITRO: Extracting Objects Sealed in Refractive Containers with Gaussian Ray Tracing - result](res/2612.17345_result.png)

**Why this ranks #7**: 针对折射容器内目标的 3D 高斯射线追踪方法，让光线穿过封闭容器并把介质限制在其内部，容器/介质/目标分离后目标单独渲染达 394 FPS、比隐式方法快 4,000 倍以上；7 个水罐捕获对象上 Chamfer 距离减半（1.96 对 3.86 毫米），RVH 与 Ref-IDU 使雾状伪影降低约三分之二。

---

### 8. CountRnG: Make Every Training Sample Count in Unified 3D Reconstruction

**arXiv**: [2612.24299](https://arxiv.org/abs/2612.24299) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, feed-forward-reconstruction, equivalent-sample-law, scaling-law, sparse-view, MVP Lab & Imperial College London | **Categories**: cs.CV | **Pages**: 24

**Authors**: Zhelun Shen; Junpeng Jing; Shangchen Zhou; Jiankang Deng

**Affiliation**: MVP Lab & Imperial College London

**Abstract**

> Unified feed-forward 3D models recover complete 3D objects from sparse images by jointly predicting geometry and appearance, yet training them is expensive and 3D data are limited. To use data and compute efficiently, we present CountRnG to make every training sample count in two ways. First, rather than learning appearance from scratch with a dense head, we predict novel views in a pretrained image latent space to incorporate 2D priors. This design lets the network focus on cross-view mapping so each sample contributes more. Second, existing 3D scaling work counts only total training samples at a fixed batch size, whereas we find that not all processed samples contribute equally during training. Based on this finding, we propose the Equivalent-Sample Law to convert batch size and steps into equivalent samples, showing that this single count governs pose, depth, and rendering accuracy. The law predicts final accuracy within 2.6% error up to 3x the fitted budget and transfers to a new resolution or dataset from one short run. Experimentally, CountRnG outperforms leading unified and specialized methods, improving pose accuracy over the second best method by 9%, lowering source- and novel-view depth error by 28% and 25%, reducing LPIPS by 24%, and decreasing 3D reconstruction error by 15%. Project page: https://countrng.github.io/

**Key findings**

- **Finding**: 等效样本定律在最高 3 倍拟合预算内预测最终精度误差在 2.6% 以内，并可由一次短跑迁移到新分辨率或新数据集；方法使位姿精度较第二优方法提升 9%，源视角与新视角深度误差降 28% 与 25%。
- **Inference**: 并非所有被处理的样本贡献相同，用等效样本数而非总样本数才能统一解释位姿、深度与渲染精度随训练规模的变化。
- **Recommendation**: 规划统一前馈 3D 重建模型的训练预算时，可用等效样本定律做短程拟合来预测目标配置精度，避免盲目扩大批量与步数。

**Key figures**

*Framework - Feed-forward 3D reconstruction from unposed images. Given any number of unposed input views, our model renders appearance and depth at arbitrary camera poses and fuses them into a 3D reconst*

![CountRnG: Make Every Training Sample Count in Unified 3D Reconstruction - framework](res/2612.24299_framework.png)

**Why this ranks #8**: 在预训练图像潜空间预测新视角以注入 2D 先验，并提出等效样本定律把批大小与步数折算为等效样本数，可在最高 3 倍拟合预算内以 2.6% 误差预测最终精度；相对第二名方法位姿精度提升 9%、源视角与新视角深度误差降低 28% 与 25%、LPIPS 降 24%、3D 重建误差降 15%。

---

### 9. Fast4DGS: Optimizing 4D Gaussian Splatting in Minutes

**arXiv**: [2612.21437](https://arxiv.org/abs/2612.21437) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, 4d-gaussian-splatting, second-order-optimization, dynamic-scene, density-control, National Engineering Research Center for | **Categories**: cs.CV | **Pages**: 12

**Authors**: Yunqi Gao; Zhanfeng Liao; Jiajun Zhang; Guoqing Zheng; Wei Min; Leyuan Liu; Yebin Liu

**Affiliation**: National Engineering Research Center for Educational Big Data, Central China Normal University; Department of Automation, Tsinghua University; Changchun Institute of Optics, Fine Mechanics and Physics, Chinese Academy of Sciences; Shadow AI

**Abstract**

> 4D Gaussian Splatting (4DGS) enables high-quality dynamic novel-view synthesis with real-time rendering, yet reconstruction remains slow due to large-scale spatiotemporal optimization. Existing 4DGS methods largely rely on iteration-intensive first-order optimizers such as Adam. Although recent work has explored second-order optimization to accelerate static 3DGS, extending them to 4DGS is non-trivial: global solvers are prohibitively expensive, whereas attribute-wise local solvers ignore structured couplings induced by motion and temporal visibility. To this end, we present Fast4DGS, a structure-aware second-order optimization framework for efficient 4DGS reconstruction. Our observation is that the local Hessian of each dynamic Gaussian exhibits a clear block structure, with dominant second-order interactions concentrated within a few parameter groups and weaker interactions across groups. We therefore partition each Gaussian parameters into compact blocks and solve the resulting local Newton systems in parallel across Gaussians, preserving dominant couplings without forming the global Hessian. To stabilize stochastic local updates across views and time, we introduce spatiotemporal selected-tile supervision, which traces the Gaussians contributing to high-error tiles and leverages their projections in neighboring observations to provide complementary constraints. Finally, we reuse these error-weighted contribution statistics for contribution-aware density control, focusing densification on persistently under-reconstructed regions and pruning ineffective Gaussians. Experiments on multiple benchmarks demonstrate that Fast4DGS achieves a 5x optimization speedup over prior arts while maintaining competitive rendering quality.

**Key findings**

- **Finding**: 观察到每个动态高斯的局部 Hessian 具有明显块结构，主要二阶交互集中在少数参数组内，据此分块并行求解局部牛顿系统无需构造全局 Hessian。
- **Inference**: 用高误差瓦片追踪贡献高斯并在邻近观测中补充约束，既稳定随机局部更新，又可复用统计量指导致密化与剪枝。
- **Recommendation**: 加速 4D 高斯泼溅重建时可优先采用分块二阶求解替代 Adam，并关注其对稀疏视角动态场景的稳定性。

**Key figures**

*Framework - Optimization efficiency on the Corgi scene from SelfCap. Fast4DGS reaches competitive rendering quality in only 8 minutes, using 3.3× fewer iterations and outperform- ing the fastest prior m*

![Fast4DGS: Optimizing 4D Gaussian Splatting in Minutes - framework](res/2612.21437_framework.png)

*Result - Hessian visualization of 4DGS. We visualize the normalized Hessian magnitudes computed from one training image. (a) The global Hessian exhibits sparse cross-Gaussian couplings. (b) Zooming i*

![Fast4DGS: Optimizing 4D Gaussian Splatting in Minutes - result](res/2612.21437_result.png)

**Why this ranks #9**: 结构感知的二阶优化框架：把每个动态高斯参数划分为紧凑块并跨高斯并行求解局部牛顿系统，配合时空选定瓦片监督与贡献感知密度控制；在多个基准上相对先前工作取得 5 倍优化加速并保持有竞争力的渲染质量。

---

### 10. MapSplat: Feed-Forward Geometry Beyond Visible Surfaces

**arXiv**: [2612.25145](https://arxiv.org/abs/2612.25145) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, feed-forward-geometry, occluded-geometry, gaussian-splatting, differentiable-rendering, Carnegie Mellon University | **Categories**: cs.CV | **Pages**: 17

**Authors**: Mehar Khurana; Nikhil Keetha; Khiem Vuong; Marcel Schreiber; Tarasha Khurana; Deva Ramanan

**Affiliation**: Carnegie Mellon University; Robert Bosch GmbH, Corporate Research

**Abstract**

> Multi-view feed-forward networks have revolutionized the field of geometric reconstruction, typically by predicting depth (or point) maps and cameras for each of N input views. These methods are inherently 2.5D in that they are trained to predict only visible surfaces in each input view, with no signal to infer occluded geometry. We introduce MapSplat, an approach for extending feed-forward geometry engines to predict partially-occluded surfaces, or "2.6D" reconstructions. Our key insight is that instead of supervising individual 3D point predictions, we can instead predict 3D (Gaussian) primitives that can be differentiably rendered into depth maps and supervised with depth map losses beyond the visible extent. Because our 3D primitives are no longer individually supervised via a 1:1 mapping, they can potentially learn to model occluded geometry. To encourage this behavior, we train our models with rendering losses across N input views and K additional nearby views. From this perspective, differentiable rendering can be seen as a mechanism for "cheaply" scaling multi-view geometry predictions from N views into as if it were N+K inputs. In practice, we train MapSplat by adding a lightweight Gaussian prediction head to an existing N-view geometry predictor (MapAnything) and efficiently applying N+K depth rendering losses via splatting. While only requiring a small-scale training on ScanNet++V2, MapSplat achieves a 24% improvement in novel-region depth estimation over existing geometry estimators when evaluated on ScanNet++V2, ETH3D, and TartanAirV2.

**Key findings**

- **Finding**: 通过 N 个输入视角与 K 个邻近视角的深度渲染损失训练 3D 高斯基元，MapSplat 在 ScanNet++V2、ETH3D 与 TartanAirV2 上的新区域深度估计较现有几何估计器提升 24%。
- **Inference**: 不再逐点 1:1 监督后，高斯基元可通过可微渲染从邻近视角获得遮挡区域的监督信号，相当于以低成本把 N 视角预测扩展到近 N+K 视角。
- **Recommendation**: 若需补全遮挡面几何，可在现有前馈几何骨干上加高斯渲染头与少量邻近视角渲染损失，而非采集更多输入视角。

**Key figures**

*Result - While MapSplat extends an existing feed-forward geometry predictor [21] for 3D Gaussian prediction in a lightweight and standard way (a), its key insight for en- abling beyond visible surfac*

![MapSplat: Feed-Forward Geometry Beyond Visible Surfaces - result](res/2612.25145_result.png)

**Why this ranks #10**: 在前馈多视角几何预测器上增加轻量高斯头，用 N+K 邻近视角的可微深度渲染监督替代逐点 1:1 监督，从而预测被遮挡表面的 2.6D 几何；仅在 ScanNet++V2 小规模训练，就在 ScanNet++V2、ETH3D 与 TartanAirV2 上把新区域深度估计提升 24%。

---

### 11. FORM-HOI: A Large-Scale 4D Dataset and Markerless Pipeline for Human-Object Interactions

**arXiv**: [2612.15683](https://arxiv.org/abs/2612.15683) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, 4d-dataset, human-object-interaction, markerless-mocap, humanoid-retargeting, [unverified] | **Categories**: cs.AI, cs.CV, cs.GR, cs.RO | **Pages**: 13

**Authors**: Daniel Zou; Shalin Jain; Xianghui Xie; Ziqiang Huang; Hang Qiu; Umar Iqbal; Jiefeng Li; Jingrui Yu; Chirag Majithia; Aleksandr Efitorov; Xinghao Zhu; Huihua Zhao

**Affiliation**: [unverified]

**Abstract**

> Learning to reconstruct, forecast, and imitate human-object interactions (HOI) requires 4D data that records how both the person and the object move. Existing 4D HOI datasets, however, remain small, because they rely on markers, wearable sensors, or manual annotation. We introduce FORM-HOI, a large-scale 4D HOI dataset captured without markers or wearable sensors, with 43.6 hours of multiview stereo video of 50 subjects interacting with 96 everyday objects. An automatic pipeline annotates the recordings by fusing per-view predictions of vision foundation models into whole-body motion and metric 6-DoF object trajectories. Automated checks and a lightweight human review then flag failure segments without changing any pose. Against marker-based motion capture, the annotations reach centimeter-level accuracy. We further retarget the interactions onto a humanoid robot and learn loco-manipulation policies in physics simulation, yielding successful policy trajectories for every object. Training with FORM-HOI improves the cross-domain generalization of 4D HOI reconstruction and motion forecasting methods. It also makes humanoid policy learning substantially more reliable. Project page: https://nvidia-isaac.github.io/FORM-HOI/

**Key findings**

- **Finding**: FORM-HOI 含 43.6 小时多视角立体视频，覆盖 50 名受试者与 96 个日常物体，自动标注相对基于标记点的动捕达到厘米级精度，自动化检查加轻量人工复核仅标记失败段而不改姿态。
- **Inference**: 大规模且准确的 4D 标注可同时改善 4D 人-物交互重建与运动预测的跨域泛化，并使物理仿真中的人形机器人策略学习更可靠。
- **Recommendation**: 做人-物交互重建或人形机器人模仿学习时可采用 FORM-HOI 数据与管线，并用跨域泛化与仿真策略成功率双重验证其增益。

**Key figures**

*Framework - Top: human-object interactions reconstructed by our markerless annotation pipeline, each from a different episode. The capture setup uses four synchronized stereo cameras, where the highligh*

![FORM-HOI: A Large-Scale 4D Dataset and Markerless Pipeline for Human-Object Interactions - framework](res/2612.15683_framework.png)

*Result - Per-clip annotation pipeline. Given four synchronized stereo videos, a metric object mesh, and a text prompt naming the object, we annotate the person and the object separately. Detectron2 [*

![FORM-HOI: A Large-Scale 4D Dataset and Markerless Pipeline for Human-Object Interactions - result](res/2612.15683_result.png)

**Why this ranks #11**: 无需标记点与可穿戴传感器的大规模 4D 人-物交互数据集与自动标注管线，含 43.6 小时多视角立体视频、50 名受试者与 96 个日常物体；融合视觉基础模型逐视角预测为全身运动与米制 6-DoF 物体轨迹，相对基于标记点的动捕达到厘米级精度，并重定向到人形机器人学习运动操作策略。

---

### 12. Volume Pose Transformer: Ambiguity-Aware Volumetric Correspondence for 6D Pose Estimation

**arXiv**: [2612.16380](https://arxiv.org/abs/2612.16380) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, 6d-pose-estimation, dense-correspondence, volumetric-representation, bop-benchmark, University of Hong Kong | **Categories**: cs.CV | **Pages**: 19

**Authors**: Yufan Zhou; Yushi Lan; Yongwei Chen; Xudong Xu; Minghan Zhu; Xingang Pan

**Affiliation**: University of Hong Kong; University of Oxford; S-Lab, Nanyang Technological University; Shanghai Artificial Intelligence Laboratory; University of Michigan

**Abstract**

> Dense correspondence is a natural interface for 6D pose estimation from a known object model, yet most pipelines match pixels between the image and rendered templates, which splits the object's 3D structure across views. We present Volume Pose Transformer (VPT), which instead defines correspondences on a 3D object volume: for every voxel, including empty and hidden ones, it regresses the pixel where that voxel projects, and a geometric solver recovers the pose. VPT builds this volume from the latents of a 3D generative model, which encode geometry and appearance together, and fuses them with image features. When the image does not fully determine the pose, as with symmetric or heavily occluded objects, the correspondences become ambiguous, and a single regressed field collapses to an average of the valid solutions. VPT therefore predicts several fields, each responsible for solutions near its own reference viewpoint, and selects among them using the visible mask. On seven BOP datasets, VPT reaches a mean AR of 64.6, compared with 58.4 for Co-op, and on Toys4K under 50% occlusion it more than doubles the ADD-0.1d accuracy of the best RGB baseline (61 vs. 25). Project page: https://wiserzhou.github.io/vpt-project-page/

**Key findings**

- **Finding**: 在七个 BOP 数据集上平均 AR 为 64.6，高于 Co-op 的 58.4；在 Toys4K 50% 遮挡设定下 ADD-0.1d 准确率为 61，而最佳 RGB 基线仅 25。
- **Inference**: 将对应关系定义在物体 3D 体积而非渲染模板像素上，能保留完整 3D 结构；多场预测配合可见掩码选择可避免单一场在歧义下坍缩到解的平均。
- **Recommendation**: 做基于模型的重度遮挡或对称物体 6D 位姿估计时，可尝试以体素级对应场替代像素-模板匹配。

**Key figures**

*Framework - Full-cube UV correspondence. Each voxel X = (x, y, z) in the normalized 3D volume stores its camera-induced*

![Volume Pose Transformer: Ambiguity-Aware Volumetric Correspondence for 6D Pose Estimation - framework](res/2612.16380_framework.png)

*Result - Overview. (A) Mask cues from the segmented crop. (B) Voxel representation of the object model. (C) N volumetric blocks fuse the voxels with DINOv2 tokens E and mask cues wvis, Eocc (dashed:*

![Volume Pose Transformer: Ambiguity-Aware Volumetric Correspondence for 6D Pose Estimation - result](res/2612.16380_result.png)

**Why this ranks #12**: 在 3D 物体体积上定义稠密对应（对每个体素包括空体素与隐藏体素回归其投影像素）来做 6D 位姿估计，体积由 3D 生成模型潜变量构建，并用多个参考视角场缓解对称与遮挡歧义；七个 BOP 数据集平均 AR 达 64.6，Co-op 为 58.4，Toys4K 在 50% 遮挡下 ADD-0.1d 准确率 61 对最优 RGB 基线 25。

---

### 13. VIREO: Visual-Inertial-based Reconstruction with Euclidean-Distance Optimization

**arXiv**: [2612.19402](https://arxiv.org/abs/2612.19402) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, visual-inertial, online-reconstruction, euclidean-distance-field, humanoid-robot, University of Delaware | **Categories**: cs.CV | **Pages**: 18

**Authors**: Yuze Du; Chuchu Chen; Zijun Sha; Guoquan Huang

**Affiliation**: University of Delaware; The George Washington University; Frontier Research Center, Toyota Motor Corporation

**Abstract**

> While recent feed-forward 3D reconstruction models offer a powerful vision-based solution by regressing dense pointmaps from images, their inherent scale ambiguity, cross-frame inconsistency, and unconstrained computational cost hinder long-horizon and/or real-time deployment. This paper presents an online visual-inertial-based reconstruction framework with Euclidean-distance pose optimization that integrates three modules: (i) Visual-Inertial Motion Tracking as frontend (ii) Per-keyframe dense pointmap prediction, with customized keyframe selection, a feed-forward 3D reconstruction network to predict dense pointmap and sparse-to-dense depth alignment to recover metric-scale pointmap, and (iii) Euclidean Distance Field (EDF)-based pose optimization to efficiently refine the current keyframe pose, without analytical (re-)evaluation of distance residuals in optimization iterations. The refined keyframe pose and its uncertainty serve as a global pose measurement fed back to the frontend to reduce long-term drift. Extensive evaluations on the public benchmarking datasets demonstrate the proposed VIREO achieves superior localization accuracy and dense reconstruction fidelity over the state-of-the-art (SOTA) methods. Moreover, we successfully deploy it on a humanoid robot, processing a 5900-frame sequence entirely on a Jetson Orin NX (16,GB) and achieving real-time navigation with approximately 10 FPS dense reconstruction on selected keyframes.

**Key findings**

- **Finding**: 在 Jetson Orin NX（16 GB）上完整处理 5900 帧序列，对选定关键帧的稠密重建约 10 FPS，并在定位精度与稠密重建保真度上优于现有方法。
- **Inference**: 用欧氏距离场表示位姿优化目标，可在迭代中免去距离残差的解析重评估，并把精化位姿与不确定性作为全局位姿观测回馈前端以减少长期漂移。
- **Recommendation**: 在算力受限的在线机器人重建中，可选用其稀疏到稠密深度对齐的点图恢复米制尺度，并以 EDF 位姿优化替代重复距离残差评估。

**Key figures**

*Framework - The proposed VIREO system architecture.*

![VIREO: Visual-Inertial-based Reconstruction with Euclidean-Distance Optimization - framework](res/2612.19402_framework.png)

*Result - EDF-based geometric alignment. A discrete EDF voxel grid is constructed around the reference line (bottom) in the global frame. The current line (green) is projected to discretized EDF. Spatia*

![VIREO: Visual-Inertial-based Reconstruction with Euclidean-Distance Optimization - result](res/2612.19402_result.png)

**Why this ranks #13**: 在线视觉惯性重建框架，结合视觉惯性运动跟踪前端、逐关键帧稠密点图预测与欧氏距离场（EDF）位姿优化，并把精化位姿及其不确定性回传前端抑制长时漂移；已部署到人形机器人，在 Jetson Orin NX（16 GB）上全程处理 5900 帧序列并以约 10 FPS 对关键帧做稠密重建。

---

### 14. PivotSplat: Geometrically Accurate Feed-Forward Gaussian Splatting from Dense Views

**arXiv**: [2612.23577](https://arxiv.org/abs/2612.23577) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, feed-forward, 3d-gaussian-splatting, dense-view, token-merging, East China University of Science and | **Categories**: cs.CV | **Pages**: 12

**Authors**: Yibin Zhao; Yihan Pan; Wenli Yang; Jun Nan; Jianjun Yi; Fei Ren

**Affiliation**: East China University of Science and Technology; Shanghai Open University; Shanghai Aerospace Equipments Manufacturer Co., Ltd.

**Abstract**

> 3D Gaussian Splatting (3DGS) has shown potential for 3D reconstruction and novel view synthesis. Feed-forward 3DGS methods avoid costly per-scene optimization. However, obtaining accurate 3DGS in a single forward pass remains challenging when facing dense unposed images. In this paper, we present \textbf{PivotSplat}, a geometrically accurate feed-forward 3DGS method designed for dense-view images. PivotSplat uses a frozen visual foundation model (VFM) as the backbone to predict per-view camera parameters, depth maps, and patch tokens, which are then unprojected into 3D tokens. A training-free, similarity-based 3D token merging strategy then aggregates redundant tokens across dense views, so that the number of Gaussian primitives scales adaptively with scene content. Merged tokens are decoded by a geometry-appearance decoupled Gaussian decoder, which injects geometry tokens into appearance decoding. With shared weights and layer-index embeddings, the decoder further supports flexible adjustment of the number of attention layers at inference time. During training, stochastic solid volume rendering enables accurate depth rendering and thus provides stronger geometric supervision. PivotSplat introduces only 112.6M trainable parameters on top of the frozen VFM and requires 60 GPU-hours for additional training. Extensive experiments on Replica, TUM, and DL3DV show that PivotSplat significantly outperforms state-of-the-art methods in RGB-D view synthesis across various numbers of inputs, while effectively controlling the number of Gaussian primitives and GPU memory consumption.

**Key findings**

- **Finding**: 在冻结视觉基础模型上仅引入 112.6M 可训练参数、60 GPU 小时额外训练，通过三维 token 相似度合并让高斯基元数自适应，在 Replica、TUM、DL3DV 的 RGB-D 新视角合成上优于现有方法。
- **Inference**: 几何-外观解耦的高斯解码器配合共享权重与层索引嵌入，可在推理时灵活调整注意力层数，从而在精度、基元数与显存间连续权衡。
- **Recommendation**: 密集视角前馈 3DGS 场景可优先采用其免训练 token 合并与非透明体渲染深度监督，以控制基元数量与显存开销。

**Key figures**

*Framework - PivotSplat, a feed-forward 3DGS method for dense-view inputs. Given an arbitrary number of uncalibrated images, it directly predicts a geometrically accurate 3DGS scene. With a frozen VFM back*

![PivotSplat: Geometrically Accurate Feed-Forward Gaussian Splatting from Dense Views - framework](res/2612.23577_framework.png)

*Result - Overview of PivotSplat. Predictions of a frozen VFM from dense uncalibrated images are used to unproject patch tokens into 3D. Redundant tokens are merged into selected pivot tokens, and the r*

![PivotSplat: Geometrically Accurate Feed-Forward Gaussian Splatting from Dense Views - result](res/2612.23577_result.png)

**Why this ranks #14**: 面向密集无位姿图像的前馈几何精确 3DGS 方法，以冻结视觉基础模型预测相机、深度与 patch token，并用免训练的相似度 token 合并让高斯基元数随场景内容自适应；仅在冻结骨干上新增 112.6M 可训练参数、60 GPU 小时训练，在 Replica、TUM 与 DL3DV 上显著优于现有方法。

---

### 15. ScatterFoam: Relightable 3D Shape Reconstruction of Translucent Objects with Subsurface Scattering on Voronoi Tessellations

**arXiv**: [2612.24039](https://arxiv.org/abs/2612.24039) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, subsurface-scattering, signed-distance-field, relightable, voronoi-tessellation, Kyushu University | **Categories**: cs.CV | **Pages**: 17

**Authors**: Yu Fan; Briac Toussaint; Jean-Sébastien Franco; Christian Theobalt; Edmond Boyer; Diego Thomas

**Affiliation**: Kyushu University; Max Planck Institute for Informatics; INRIA Grenoble Rhone-Alpes-LJK

**Abstract**

> We present ScatterFoam, a physically-based approach for reconstructing and relighting translucent objects from multi-view images under known point lights. Translucent appearance depends on light scattering inside the material, so an opaque reconstruction mistakes the scattered light for shape, while neural rendering methods learn the appearance without modeling light transport or recovering accurate geometry. ScatterFoam represents the object as a signed distance field on an adaptive centroidal Voronoi tessellation, whose cells both define the geometry and discretize light diffusion inside the object. While the surface forms, the scattered light is a diffusion of the irradiance along the surface cells, and the image loss is back-propagated through this diffusion to the SDF; on the recovered shape, the same cells become the finite-volume mesh of the volumetric diffusion equation, through which a physical material is fitted without any network. Geometry, material and illumination are explicitly separated, so the object is relit under unseen point lights and environment maps without retraining. Experiments show that ScatterFoam recovers surfaces several times more accurate than those fused from relightable Gaussian splatting and generalizes better to new lighting.

**Key findings**

- **Finding**: 在 SSS-GS 合成物体上 Chamfer 距离均值 0.192%，优于 NeuS2 的 0.360%，且每物体预计算后在 256×256 分辨率达到 45 FPS 渲染。
- **Inference**: 把图像损失经表面单元间的辐照度扩散反传到 SDF，可避免把次表面散射误认为几何，并在恢复的形状上直接拟合物理材质而无需隐式网络。
- **Recommendation**: 重建与重光照半透明物体时应显式建模次表面散射输运，并利用同一剖分网格同时承担几何与体积扩散离散化。

**Key figures**

*Framework - ScatterFoam reconstructs the 3D shape of translucent objects from multi-view photographs under known point lights. It models subsurface scattering inside the object using a Voronoi tessellat*

![ScatterFoam: Relightable 3D Shape Reconstruction of Translucent Objects with Subsurface Scattering on Voronoi Tessellations - framework](res/2612.24039_framework.png)

**Why this ranks #15**: 在半透明物体重建中把物体表示为自适应质心 Voronoi 剖分上的有符号距离场，同一组单元既是几何定义也是体内光扩散的离散体积网格，从而显式分离几何、材质与光照；合成物体上 Chamfer 距离均值 0.192% 优于 NeuS2 的 0.360%，每物体预计算后 256×256 渲染达 45 FPS，可在未见光照与环境贴图下免重训练重光照。

---

### 16. RayCal: Calibrating Generic Ray Models for Any Camera from Video in the Wild

**arXiv**: [2612.16551](https://arxiv.org/abs/2612.16551) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, camera-calibration, ray-map, video-in-the-wild, progressive-retracking, Carnegie Mellon University | **Categories**: cs.CV, cs.RO | **Pages**: 41

**Authors**: Mukai Yu; Xiang Fei; Anton Wietzke; Wenshan Wang; László A. Jeni; Sebastian Scherer

**Affiliation**: Carnegie Mellon University, Robotics Institute; Starlife Technologies, Inc.

**Abstract**

> We present RayCal, a target-free calibration framework that recovers any central camera's ray map from tens of video frames without restricting the camera motion. Instead of a parametric lens model, the ray map is a continuous pixel-to-ray mapping that accommodates arbitrary smooth, invertible distortion. RayCal jointly optimizes the ray map, camera poses, and 3D landmarks from pretrained dense correspondences. Such matchers degrade under strong distortion, yet removing the distortion requires the calibration itself. Our key insight is that tracking and calibration can improve each other from an imperfect start: Progressive Retracking resamples the video through the current ray map into less distorted pinhole views, where the matcher tracks more accurately, and the new tracks in turn refine the ray map. Within the optimization, Iterative Track Admission likewise re-tests previously rejected tracks as the geometry improves. We also provide support maps that show where the calibration is well constrained and where more observations would help. Across various cameras, including pinhole, fisheye, panoramic, and catadioptric cameras under highly complex distortion, RayCal reaches mean angular errors as low as $0.02^\circ$ and reduces error by up to an order of magnitude over state-of-the-art baselines.

**Key findings**

- **Finding**: 在针孔、鱼眼、全景与折反射等多种相机及复杂畸变下，RayCal 可达低至 0.02 度的平均角度误差，较最先进基线误差最多降低一个数量级。
- **Inference**: 稠密匹配器在强畸变下会退化但去畸变又依赖标定本身，因此用当前射线图重采样视频可让跟踪与标定从不完美初值互相改进。
- **Recommendation**: 对未知畸变的野外视频做标定时，应优先使用射线图而非参数化镜头模型，并利用其支持图判断哪些区域约束充分、何时需补充观测。

**Key figures**

*Framework - RayCal. A target-free framework that calibrates a generic ray model for any camera from arbitrary video, with no distortion assumptions or camera motion restrictions. RayCal recovers a conti*

![RayCal: Calibrating Generic Ray Models for Any Camera from Video in the Wild - framework](res/2612.16551_framework.png)

*Result - RayCal. A pretrained correspondence frontend tracks the input video, and bundle adjustment jointly recovers the ray map, camera poses, and 3D landmarks. In the inner loop, Iterative Track Ad*

![RayCal: Calibrating Generic Ray Models for Any Camera from Video in the Wild - result](res/2612.16551_result.png)

**Why this ranks #16**: 无标定物标定框架，从数十帧视频恢复任意中心相机的连续像素到射线映射并适配任意平滑可逆畸变，不限制相机运动；以渐进式重跟踪把视频用当前射线图重采样成畸变较小的针孔视角再反哺匹配与标定，涵盖针孔、鱼眼、全景与折反射相机，平均角度误差低至 0.02 度、较现有基线最多降低一个数量级。

---

### 17. ObsOcc: Observation-Structured Gaussian Occupancy for Embodied Scenes

**arXiv**: [2612.18211](https://arxiv.org/abs/2612.18211) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, semantic-occupancy, streaming-mapping, gaussian-splatting, dirichlet-update, School of Automation Science and | **Categories**: cs.AI, cs.CV, cs.RO | **Pages**: 14

**Authors**: Yanheng Wen; Jing Yang; Yuehai Chen; Yuewen Liu; Badong Chen; Shaoyi Du

**Affiliation**: School of Automation Science and Engineering, Xi’an Jiaotong University; School of Management, Xi’an Jiaotong University; State Key Laboratory of Human-Machine Hybrid Augmented Intelligence, Xi’an Jiaotong University

**Abstract**

> Semantic occupancy prediction enables embodied agents to build 3D scene representations by integrating single-frame predictions into a streaming map. Existing ray-based Gaussian methods use rays for candidate sampling before independent regression, overlooking the relationships among candidates originating from the same pixel. For streaming mapping, dense Gaussian memory represents unknown space at high cost, while sparse variants leave primitive-free regions ambiguous between empty and unknown. We present ObsOcc, which preserves the projective structure of observations from decoding to mapping. Its Ray Decoder treats geometry-anchored ray candidates as structured Gaussian queries, allowing ray-wise interaction and query-specific multi-scale feature retrieval through self-attention and deformable cross-attention. For streaming mapping, ObsOcc voxelizes and discards frame Gaussians, then accumulates categorical predictions within an endpoint-and-path update range using a training-free Dirichlet update. A fixed voxel grid provides exact cross-frame correspondence without learned temporal refinement, and the update range separates supported empty voxels from unknown regions. ObsOcc achieves state-of-the-art performance, reaching 66.96 IoU and 61.74 mIoU on Occ-ScanNet, and 63.31 IoU and 57.12 mIoU on EmbodiedOcc-ScanNet.

**Key findings**

- **Finding**: ObsOcc 在 Occ-ScanNet 上达到 66.96 IoU 与 61.74 mIoU，在 EmbodiedOcc-ScanNet 上达到 63.31 IoU 与 57.12 mIoU，取得当前最优性能。
- **Inference**: 将同像素射线的候选高斯作为结构化查询做射线内交互与多尺度特征检索，并借固定体素网格与端点路径更新范围区分空与未知，可兼顾精度与稀疏内存。
- **Recommendation**: 构建流式语义占据地图时可尝试免训练的 Dirichlet 体素更新替代学习型时序精化，以改善跨帧对应与内存开销。

**Key figures**

*Framework - Motivation. (a) GPOcc (Zhou, Luo, and Chen 2026) independently regresses ray candidates and retains sparse Gaussian memory. These separate choices overlook ray or- ganization and conflate su*

![ObsOcc: Observation-Structured Gaussian Occupancy for Embodied Scenes - framework](res/2612.18211_framework.png)

*Result - Overview of ObsOcc. The Ray Lifter constructs geometry-anchored depth candidates and represents them as Gaussian queries for the Ray Decoder. The transient semantic Gaussians are voxelized a*

![ObsOcc: Observation-Structured Gaussian Occupancy for Embodied Scenes - result](res/2612.18211_result.png)

**Why this ranks #17**: 面向具身场景的语义占据预测方法，从解码到建图保留观测的投影结构：射线解码器把几何锚定候选作为结构化高斯查询，流式建图把帧高斯体素化后以免训练 Dirichlet 更新累积类别预测；在 Occ-ScanNet 上达 66.96 IoU、61.74 mIoU，在 EmbodiedOcc-ScanNet 上为 63.31 IoU、57.12 mIoU。

---

### 18. Coloring Plato's Cave: Generative Single-View 3D Reconstruction from RGB and Two-Bounce LiDAR

**arXiv**: [2612.20292](https://arxiv.org/abs/2612.20292) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, single-view-reconstruction, two-bounce-lidar, gaussian-ray-tracing, video-diffusion, Duke University | **Categories**: cs.CV | **Pages**: 18

**Authors**: Eli Underwood; Tzofi Klinghoffer; Leslie M. Collins; Ramesh Raskar

**Affiliation**: Duke University; Massachusetts Institute of Technology

**Abstract**

> Occlusions make single-view 3D reconstruction fundamentally ambiguous: RGB-based generative models can synthesize plausible unseen content, but their novel views may lack photometric consistency and physical grounding. In contrast, LiDAR can exploit indirect light to constrain occluded geometry, yet reconstruction becomes underconstrained with sparse, noisy, or low-resolution measurements. We introduce Plato Gaussian Ray Tracing (PlatoGRT), which combines a single RGB image with co-located two-bounce LiDAR measurements to leverage their complementary strengths. We first reconstruct coarse geometry from two-bounce LiDAR measurements using 3D Gaussian ray tracing, then use this geometry to guide a video diffusion model for novel-view synthesis. LiDAR-derived geometry guides generation to be physically accurate, while visual priors synthesize plausible content where geometry is noisy or missing. A 3D cache improves photometric consistency across generated views, allowing these views to be used to refine geometry and texture the scene. The refined geometry, in turn, guides subsequent rounds of generation, progressively improving scene structure and appearance. Across synthetic and real-world scenes, PlatoGRT achieves up to 7.6 dB higher PSNR than RGB baselines and up to 47% lower depth L1 error than LiDAR baselines.

**Key findings**

- **Finding**: PlatoGRT 在合成与真实场景上相较 RGB 基线取得最高 7.6 dB 的 PSNR 提升，相较 LiDAR 基线将深度 L1 误差最多降低 47%。
- **Inference**: 两跳 LiDAR 能约束遮挡区域几何但稀疏含噪，视频扩散先验可补全几何缺失处的纹理，二者通过 3D 缓存形成几何-生成互相精化的闭环。
- **Recommendation**: 单视图遮挡重建可考虑引入含间接光测量的 LiDAR 作为几何锚点，并保留跨生成视角的 3D 缓存以维持光度一致性。

**Key figures**

*Framework - We introduce PlatoGRT. (a) A laser illuminates visible scene points, producing indirect reflections and shadows that reveal occluded geometry. (b) A co-located LiDAR sensor and RGB camera ca*

![Coloring Plato's Cave: Generative Single-View 3D Reconstruction from RGB and Two-Bounce LiDAR - framework](res/2612.20292_framework.png)

*Result - Two-bounce LiDAR. A pulsed laser at xl illuminates scene points lk, each acting as a virtual source. A SPAD at xs records photons scattered from lk via scene points xp. The result- ing two-b*

![Coloring Plato's Cave: Generative Single-View 3D Reconstruction from RGB and Two-Bounce LiDAR - result](res/2612.20292_result.png)

**Why this ranks #18**: 把单张 RGB 与其同位置两跳（two-bounce）LiDAR 测量结合：先用 3D 高斯射线追踪由两跳 LiDAR 重建粗几何，再以其引导视频扩散模型合成新视角并用 3D 缓存保证光度一致、迭代精化几何；在合成与真实场景上较 RGB 基线 PSNR 最高高 7.6 dB，较 LiDAR 基线深度 L1 误差最高降 47%。

---

### 19. VoxWeave: Watertight Mesh Reconstruction via Differentiable Parametric Surfaces

**arXiv**: [2612.20533](https://arxiv.org/abs/2612.20533) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, watertight-mesh, parametric-surfaces, differentiable-rendering, multi-view-reconstruction, Beijing Institute of Technology | **Categories**: cs.CV, cs.GR | **Pages**: 20

**Authors**: Dongdong Bai; Tiantian Liu; Junyu Liu; Jupeng Luo; Chang Liu; Tianyu Huang

**Affiliation**: Beijing Institute of Technology; Independent Researcher

**Abstract**

> Reconstructing watertight meshes from multi-view images is essential for downstream tasks such as physical simulation, 3D printing, and industrial design. Despite substantial recent advances in 3D reconstruction, the reliable recovery of watertight meshes remains challenging. Most existing methods optimize learnable scene representations by minimizing differentiable losses. However, watertightness is inherently a discrete topological property that cannot be rigorously enforced by gradient-based data-driven optimization alone. To address this limitation, we present VoxWeave, a novel approach for modeling and reconstructing watertight meshes from multi-view images. VoxWeave uses a hybrid scene representation that combines the grid-aligned connectivity of occupied voxels with the local geometric expressiveness of Bézier patches. It outputs high-quality watertight meshes through a two-stage training pipeline, in which a rule-based conversion module bridges the two stages. We demonstrate that our method produces watertight meshes for all test objects, whereas no baseline method achieves. Our method also trains substantially faster and achieves reconstruction quality competitive with or superior to that of the baselines. The resulting meshes can be used directly in downstream simulation and fabrication workflows.

**Key findings**

- **Finding**: VoxWeave 为所有测试物体产出水密网格，而对比基线方法无一实现；每个占据体素实例化一个 Bézier 曲面片，经两阶段训练与规则化转换模块得到可直接用于仿真与制造的网格。
- **Inference**: 水密性是离散拓扑属性，仅靠梯度优化难以严格保证，因此先用规则建立水密连接再做数据驱动几何精化更可靠。
- **Recommendation**: 多视角重建若面向物理仿真或 3D 打印等下游任务，可采用其拓扑先显式构造、几何后优化的两阶段方案并校验水密性指标。

**Key figures**

*Framework - Our method, VoxWeave, combines grid-aligned occupied voxels with differentiable Bézier patches for watertight mesh reconstruction from multi-view images. Our key idea is to decouple topology c*

![VoxWeave: Watertight Mesh Reconstruction via Differentiable Parametric Surfaces - framework](res/2612.20533_framework.png)

*Result - Existing mesh reconstruction methods that rely on purely data-driven optimization cannot simultaneously achieve watertightness, geometric fidelity, triangle uniformity, and efficient training.*

![VoxWeave: Watertight Mesh Reconstruction via Differentiable Parametric Surfaces - result](res/2612.20533_result.png)

**Why this ranks #19**: 用占据体素的网格对齐连通性与 Bézier 曲面片局部几何表达力结合的混合表示，两阶段训练之间由规则化的表示转换模块衔接，把离散的水密拓扑在数据驱动优化前先显式建立；方法对所有测试物体都产出水密网格，而基线无一能做到，同时训练明显更快、重建质量与基线相当或更优。

---

### 20. Birdseye: Full 3D Rally Reconstruction from Monocular Badminton Video

**arXiv**: [2612.20641](https://arxiv.org/abs/2612.20641) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, badminton, monocular-3d-reconstruction, trajectory-estimation, distillation, Harvard University | **Categories**: cs.CV | **Pages**: 12

**Authors**: Ciro Zhang

**Affiliation**: Harvard University

**Abstract**

> A single broadcast camera can leave the depth of players and the shuttle ambiguous. Birdseye reconstructs badminton rallies in court coordinates from 2D detections in one calibrated view. It estimates player joints, racket head positions, the shuttle trajectory, and hit events. An offline teacher fits geometric and motion constraints to four synchronized views, generating training targets for 1,308 rallies without manual 3D annotation. A 6.6M-parameter student learns from these targets and uses one view at inference. On held-out CCTV matches, Birdseye achieves a point-to-ray error of 8.4\,cm across twelve body joints and 23.2\,cm for the shuttle in a second camera. The strongest corresponding baselines reach 16.1\,cm for players and 232\,cm for the shuttle. On DroneData, fine-tuning with 2D detections from two views on five separate matches reduces shuttle error from 90.9\,cm to 36.4\,cm. Birdseye features achieve 81.5\% stroke classification accuracy on BFMD, compared with 76.8\% for RGB video input under the same classifier. On 2,330 FBBench questions, zero-shot Gemini 3.8 Flash reaches 77.1\% accuracy with Birdseye coordinates supplied as text, compared with 68.7\% for video and 62.8\% for 2D detections. Code is available at https://github.com/CiroZhang/Birdseye-v2.

**Key findings**

- **Finding**: 在留出 CCTV 比赛上，Birdseye 的 12 关节平均到射线误差为 8.4 厘米、另一相机下的羽毛球误差 23.2 厘米，而最强对应基线分别为 16.1 厘米与 232 厘米。
- **Inference**: 以四同步视角离线拟合几何与运动约束生成目标，再蒸馏给仅用单视角推理的 6.6M 参数学生，可免去手工 3D 标注并弥合单目深度歧义。
- **Recommendation**: 做单目体育三维重建时可用多视角离线教师自动产标签，并评估重建坐标对下游问答与击球分类（BFMD 上 81.5% 准确率）的增益。

**Key figures**

*Framework - Birdseye reconstructs a rally in 3D (left) from 2D de- tections (bottom right) in a single broadcast view (top right).*

![Birdseye: Full 3D Rally Reconstruction from Monocular Badminton Video - framework](res/2612.20641_framework.png)

*Result - Overview of the training and inference pipeline. The multi-view teacher generates 3D supervision from synchronized venue footage. The student uses broadcast-view detections during both train*

![Birdseye: Full 3D Rally Reconstruction from Monocular Badminton Video - result](res/2612.20641_result.png)

**Why this ranks #20**: 仅凭单路标定转播画面把羽毛球回合重建到球场坐标系，估计球员关节、拍头、球轨迹与击球事件；四视角离线教师自动生成 1,308 个回合目标训练 6.6M 参数学生，留出 CCTV 比赛上 12 个身体关节点到射线误差 8.4 厘米、另一机位球误差 23.2 厘米（最强基线分别为 16.1 与 232 厘米）。

---

### 21. StereoHOI: Metric 3D Hand-Object Interaction Recovery from Egocentric Stereo Videos

**arXiv**: [2612.21135](https://arxiv.org/abs/2612.21135) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, hand-object-interaction, stereo-vision, metric-3d, egocentric, ShanghaiTech University | **Categories**: cs.CV | **Pages**: 23

**Authors**: Qiwei Wang; Xiangting Meng; Xingxing Zuo; Yujiao Shi

**Affiliation**: ShanghaiTech University; Mohamed bin Zayed University of Artificial Intelligence (MBZUAI)

**Abstract**

> Reconstructing 3D hand-object interaction (HOI) in physical metric space is important for skill learning in embodied AI and robotic manipulation. Existing HOI recovery approaches mostly rely on RGB observations from monocular images or video streams, where the lack of binocular metric scale makes physical hand-object alignment challenging, often necessitating expensive test-time optimization. While stereo cameras provide binocular disparity cues to resolve metric scale, most existing stereo networks focus primarily on dense surface depth estimation, which cannot directly predict hand keypoints or infer their corresponding metric depths. In this work, we explore stereo vision for recovering 3D hand-object interaction and present StereoHOI. Rather than recovering metric hand scale through additional fitting to stereo depth estimates, StereoHOI directly recovers metric hands by fusing monocular hand priors extracted from a frozen hand foundation model within an alternating cross-view attention framework. By encoding the monocular hand priors and camera parameters into conditioned special tokens, StereoHOI implicitly captures binocular disparity cues to predict metric wrist translations and pose residuals. Building on these hands, a template-free video pipeline combines binocular SLAM, stereo-scaled object reconstruction, and parallel spatiotemporal hand and 6D object optimization. This enables placing hands and metric object meshes into a shared metric coordinate frame, simplifying hand-object alignment and supporting video-based interaction recovery. Code will be released; project page: https://eacsai.github.io/StereoHOI-page/.

**Key findings**

- **Finding**: StereoHOI 在 HOT3D 与 SHOW3D 上分别将 3D 手部误差降低 43.2% 与 48.6%，接触召回提升至 89.6% 与 90.0%，每段运行 14.6 分钟，而先前 HOI 方法需 103.3 至 1,210 分钟。
- **Inference**: 把单目手部先验与相机参数编码成条件 token 由交替跨视角注意力隐式利用视差，可直接回归米制手部而不必对立体深度估计再做拟合。
- **Recommendation**: 做第一人称手-物交互重建时可引入第一人称立体相机，并采用模板无关的视频级联合优化将手与米制物体网格对齐到同一坐标系。

**Key figures**

*Framework - 3D Hand-Object Interaction Estimation from Stereo Egocentric Videos. Given an input HOT3D [2] video sequence (left), our method tracks and recovers 3D hand meshes and object meshes, enabling*

![StereoHOI: Metric 3D Hand-Object Interaction Recovery from Egocentric Stereo Videos - framework](res/2612.21135_framework.png)

*Result - Overview of StereoHOI. Given a stereo image pair, visual patch tokens and initial hand parameters from a frozen monocular HaMeR [41] backbone are concatenated with camera parameters into pai*

![StereoHOI: Metric 3D Hand-Object Interaction Recovery from Egocentric Stereo Videos - result](res/2612.21135_result.png)

**Why this ranks #21**: 融合冻结手部基础模型单项先验与双目信息的交替跨视角注意力框架，直接用条件特殊 token 编码先验与相机参数来预测米制手腕平移与姿态残差，再以无模板视频管线联合优化手与 6D 物体；在 HOT3D 与 SHOW3D 上较最强基线将 3D 手部误差降低 43.2% 与 48.6%，接触召回提升至 89.6% 与 90.0%，速度 7.1 至 82.9 倍（每段 14.6 分钟对 103.3 至 1,210 分钟）。

---

### 22. SensitiveSplat: Feed-Forward Controllable 3D Gaussian Splatting via Rendering Sensitivity and Self Distillation

**arXiv**: [2612.21270](https://arxiv.org/abs/2612.21270) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, feed-forward, 3d-gaussian-splatting, pruning, self-distillation, Vision and AI Lab | **Categories**: cs.CV | **Pages**: 24

**Authors**: Badrinath Singhal; Srihari K G; Ankit Dhiman; Venkatesh Babu Radhakrishnan

**Affiliation**: Vision and AI Lab, Indian Institute of Science

**Abstract**

> Feed-forward 3D Gaussian reconstruction has shown remarkable success by enabling rapid scene reconstruction through the direct prediction of fixed number of Gaussian primitives. Yet the resulting representations scale with the number of input views rather than the underlying scene complexity, producing redundant Gaussians in dense-view settings and unnecessarily increasing memory, storage, and rendering costs. Existing approaches mitigate this through post hoc pruning, but require costly per-scene optimization or rely on heuristic importance measures that fail to capture each Gaussian's true contribution to rendering. We introduce SensitiveSplat, a controllable feed-forward 3D Gaussian framework that enables continuous adjustment of the primitive budget without per-scene optimization. Our key contribution is a Rendering Sensitivity Score (RSS), a rendering-aware importance measure that identifies low-contributing Gaussians for principled pruning, while a self-distillation strategy preserves geometric and visual fidelity in the compact representation. Across multiple datasets and pruning levels, SensitiveSplat achieves state-of-the-art reconstruction quality, outperforming prior methods by up to 3 dB PSNR while delivering a 2.4 times rendering speedup. Moreover, RSS serves as a general-purpose ranking signal that improves existing feed-forward backbones without retraining.

**Key findings**

- **Finding**: SensitiveSplat 在多数据集与多种剪枝水平上较先前方法最高提升 3 dB PSNR，并实现 2.4 倍渲染加速，且 RSS 可直接用于现有前馈骨干的基元排序而无需重训练。
- **Inference**: 前馈高斯表示规模随输入视角数而非场景复杂度增长，基于渲染敏感度的剪枝比启发式重要性度量更能反映基元真实贡献。
- **Recommendation**: 密集视角前馈 3D 高斯重建后若显存或存储受限，可用 RSS 作为排序信号按预算剪枝并辅以自蒸馏保持保真度。

**Key figures**

*Framework - Sensitivity-aware budget control. (A) Existing methods rely on dense allocation of 3D Gaussians. (B) Our contribution, the Rendering Sensitivity Score (RSS), computes the sensitivity of each*

![SensitiveSplat: Feed-Forward Controllable 3D Gaussian Splatting via Rendering Sensitivity and Self Distillation - framework](res/2612.21270_framework.png)

*Result - RSS-based pruning: Our sensitivity metric is val- idated by pruning two distinct sets of Gaussians. Pruning the bottom 75% (low-sensitive) Gaussians (top) results in small degradation. In co*

![SensitiveSplat: Feed-Forward Controllable 3D Gaussian Splatting via Rendering Sensitivity and Self Distillation - result](res/2612.21270_result.png)

**Why this ranks #22**: 提出渲染敏感度分数（RSS）度量每个前馈高斯基元对渲染的贡献，据此剪枝并配合自蒸馏在紧凑表示中保持几何与视觉保真，无需逐场景优化即可连续调节基元预算；多数据集与多剪枝水平上相对先前方法最高提升 3 dB PSNR 并带来 2.4 倍渲染加速，RSS 还可作为通用排序信号免重训练改进现有前馈骨干。

---

### 23. RCGOcc: Scale-Adaptive Gaussian Splatting for Radar-Camera 3D Occupancy Prediction

**arXiv**: [2612.21626](https://arxiv.org/abs/2612.21626) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, radar-camera-fusion, 3d-occupancy, gaussian-splatting, temporal-fusion, Seoul National University | **Categories**: cs.CV | **Pages**: 15

**Authors**: Geunju Baek; Geonho Bang; Dongyoung Lee; Eunho Lee; Wonjun Jeong; Jun Won Choi

**Affiliation**: Seoul National University

**Abstract**

> Reliable 3D semantic occupancy prediction is essential for autonomous driving. Despite recent advances in camera-based methods, depth ambiguity and adverse imaging conditions remain challenging, motivating radar-camera fusion to exploit radar's direct range measurements and environmental robustness. However, existing radar-camera occupancy methods primarily focus on multimodal fusion, leaving spatial representations and temporal fusion insufficiently tailored to occupancy prediction. Consequently, representational capacity is allocated according to occupied volume rather than the geometric detail required by scene elements, while temporal fusion either fails to align moving objects or retains only part of the scene. We propose RCGOcc, a Gaussian-based radar-camera framework with Scale-aware Gaussian Splitting (SGS), Multi-Scale Splatting (MSS), and Group-wise Temporal Merging (GTM). SGS and MSS construct a scale-adaptive representation: SGS allocates different numbers of primitives according to object scale, while MSS iteratively applies SGS at progressively finer voxel resolutions and fuses the resulting features across voxel scales. GTM aligns past Gaussians using ego motion and predicted velocities, then merges redundant Gaussians within each scale group into a compact set. RCGOcc achieves state-of-the-art performance on OmniHD-Scenes, outperforming the previous best radar-camera method by +4.4 SC IoU and +4.0 mIoU, and further demonstrates its applicability to conventional radar on Occ3D-nuScenes.

**Key findings**

- **Finding**: RCGOcc 在 OmniHD-Scenes 上相较先前最佳雷达-相机方法取得 4.4 SC IoU 与 4.0 mIoU 的提升，并在 Occ3D-nuScenes 上展示了常规雷达场景的适用性。
- **Inference**: 现有雷达-相机占据方法按占据体积而非场景几何细节分配表征容量，且时序融合未对齐运动物体，因此需从尺度自适应表示与组级时序合并两方面改造。
- **Recommendation**: 做雷达-相机 3D 占据预测时可采用尺度感知高斯分裂与多尺度泼溅构建表征，并用自车运动加预测速度对齐历史高斯。

**Key figures**

*Framework - Overall architecture of RCGOcc. The framework refines 3D Gaussians through an L-layer decoder. SGS groups occupied voxels by object scale and splits selected foreground Gaussians, MSS iterat*

![RCGOcc: Scale-Adaptive Gaussian Splatting for Radar-Camera 3D Occupancy Prediction - framework](res/2612.21626_framework.png)

**Why this ranks #23**: 基于高斯的雷达-相机 3D 语义占据框架，包含按目标尺度分配基元数的尺度感知高斯分裂（SGS）、逐级更细体素分辨率上迭代融合的多尺度泼溅（MSS）以及用自车运动与预测速度对齐再组内合并的组级时序融合（GTM）；在 OmniHD-Scenes 上较此前最佳雷达-相机方法提升 4.4 SC IoU 与 4.0 mIoU，并在 Occ3D-nuScenes 上验证对常规雷达的适用性。

---

### 24. RefSift-GS: Reference Sifting in 3D Gaussian Splatting for Novel View Synthesis Under Challenging Illumination

**arXiv**: [2612.21736](https://arxiv.org/abs/2612.21736) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, novel-view-synthesis, 3d-gaussian-splatting, low-light, reference-sifting, University of Chinese Academy of Sciences | **Categories**: cs.CV | **Pages**: 16

**Authors**: Qinghua Zhang; Bing Li; Tong Jin; Haiguang Wang; Jingzheng Li; Sean Du; Wuqi Wang; Yunpeng Liu

**Affiliation**: University of Chinese Academy of Sciences; Shenyang Institute of Automation, Chinese Academy of Sciences; Nanyang Technological University; Zhongguancun Laboratory; School of Information Engineering, Chang'an University

**Abstract**

> Novel view synthesis under challenging illumination faces conflicting supervision: challenging-light observations provide incomplete or inconsistent appearance cues, whereas separately captured, pose-aligned, normally exposed references offer complementary appearance information but may contain mismatched content. Dense reference supervision can therefore imprint reference-only content, such as occluders, transient objects, or local scene changes, into the shared Gaussian representation. We formulate this problem through a latent clean-reference risk that accounts for the unknown spatial validity of reference supervision and propose RefSift-GS, which sifts reference supervision in both image and Gaussian spaces. RefSift-GS consists of two components: (1) RefGuard combines a quantile-adaptive RGB residual, semantic consistency from frozen DINOv2 features, and reference-level calibration to estimate pixel reliability; and (2) PG-Trust uses high- and low-reliability pixels identified by RefGuard as supervision seeds for per-Gaussian trust values, which are rendered into a cross-view trust field to consolidate evidence and conservatively attenuate supervision only where RefGuard remains uncertain. We use the resulting reliability to weight the pixelwise reconstruction term and construct a stop-gradient replacement target without modifying the base renderer. Experiments on LOM, Mip-NeRF360-varying, and our real-world handheld dataset RealRef-15 show that RefSift-GS outperforms input-matched dense-reference baselines under controlled and physical contamination while remaining comparable to dense supervision on clean references.

**Key findings**

- **Finding**: RefSift-GS 在 LOM 上使用相同参考时，弱光设定相对稠密监督取得 3.52 与 3.98 dB 的 PSNR 增益，过曝设定取得 3.48 dB 增益，且仅对高不确定处衰减监督。
- **Inference**: 稠密参考监督会把遮挡物、瞬态物体或局部场景变化等仅存在于参考的内容印入共享高斯表示，因此需在像素与高斯两个空间同时筛选参考监督。
- **Recommendation**: 使用独立拍摄的曝光对齐参考做低照度新视角合成时，可引入基于 DINOv2 语义一致性的可靠性估计与逐高斯信任场，避免参考污染。

**Key figures**

*Framework - The dilemma of pose-aligned reference supervision. Challenging-light observations provide incomplete appearance cues, whereas dense supervision from content-inconsistent references injects m*

![RefSift-GS: Reference Sifting in 3D Gaussian Splatting for Novel View Synthesis Under Challenging Illumination - framework](res/2612.21736_framework.png)

*Result - RefGuard estimates pixel reliability from RGB residuals, frozen DINO features and reference-level calibration. Confident pixels supervise per-Gaussian trust qk with geometry and opacity deta*

![RefSift-GS: Reference Sifting in 3D Gaussian Splatting for Novel View Synthesis Under Challenging Illumination - result](res/2612.21736_result.png)

**Why this ranks #24**: 针对挑战光照下新视角合成的冲突监督问题，用 RefGuard（分位数自适应 RGB 残差、冻结 DINOv2 语义一致性与参考级校准）估计像素可靠性，再以 PG-Trust 得到逐高斯信任值并渲染成跨视角信任场保守衰减监督；在相同参考下 LOM 上弱光提升 3.52 与 3.98 dB、过曝提升 3.48 dB，并在 LOM、Mip-NeRF360-varying 与自建 RealRef-15 上优于输入匹配的稠密参考基线。

---

### 25. ADEPT: Robust Generative Depth Estimation from Any Depth Prompt

**arXiv**: [2612.21774](https://arxiv.org/abs/2612.21774) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, depth-estimation, diffusion-model, depth-prompt, zero-shot, Singapore University of Technology and | **Categories**: cs.CV | **Pages**: 11

**Authors**: Kun Wang; Na Zhao

**Affiliation**: Singapore University of Technology and Design

**Abstract**

> We present Any-prompt DEPth generaTor, a pixel-space diffusion model that generates sharp metric depth from any depth prompt. Real-world applications demand robust, high-fidelity, and low-latency depth estimation from sensor-derived prompts, which vary widely in density and layout and often contain errors. Existing methods struggle to meet these demands. They either entangle the prompt with image features, leaving erroneous readings without an independent check, or enforce it as a hard constraint that propagates them into the output. Generative approaches recover finer detail, yet remain bounded by latent compression and often require iterative inference. We meet all three demands with a single conditional generator. Its conditioning path encodes the raw readings in each patch with a point-set tokenizer and verifies the resulting tokens against an image branch that never sees the prompt. With the prompt reduced to verified evidence, we generate depth rather than complete it, using a pretrained pixel-space image generator that queries an evidence memory of prompt and image features. A lightweight pixel-level refiner then restores detail lost to patchification. Single-step inference without prompt pre-filling keeps latency low. Trained solely on synthetic data, ADEPT achieves state-of-the-art zero-shot accuracy on six real-sensor benchmarks, with markedly sharper boundaries and lower latency than existing methods.

**Key findings**

- **Finding**: ADEPT 仅在合成数据上训练，却在六个真实传感器基准上取得零样本最优精度，边界更锐利且推理延迟低于现有方法，并采用单步推理、无需提示预填充。
- **Inference**: 将提示用点集分词器编码后交给不看提示的图像分支验证，可避免传感器提示中的错误读数被硬约束传播到输出；在像素空间生成则避免潜空间压缩造成的细节损失。
- **Recommendation**: 面对密度、布局多变且含错误的真实深度传感器提示时，可采用证据记忆加像素级精修器的生成式框架，并以单步推理满足低延迟需求。

**Key figures**

*Framework - ADEPT is a generative depth estimation model that produces accurate, high-fidelity metric depth from any depth prompt captured by real sensors. A single zero-shot model achieves higher accur*

![ADEPT: Robust Generative Depth Estimation from Any Depth Prompt - framework](res/2612.21774_framework.png)

*Result - Overall framework of ADEPT. A point-set tokenizer encodes raw readings into prompt tokens, which are refined against features from a prompt-free image branch. The generation branch reads bot*

![ADEPT: Robust Generative Depth Estimation from Any Depth Prompt - result](res/2612.21774_result.png)

**Why this ranks #25**: 像素空间扩散模型，可从任意深度提示生成锐利的米制深度：条件路径以点集分词器编码各 patch 原始读数，并与从不看提示的图像分支交叉验证，再借预训练像素空间图像生成器以证据记忆生成深度而非补全，单步推理且无需提示预填充；仅在合成数据训练，却在六个真实传感器基准上取得零样本最优精度且边界更锐利、延迟更低。

---

### 26. VGGM-Nexus: Unified Visual Geometry-Grounded Model

**arXiv**: [2612.22103](https://arxiv.org/abs/2612.22103) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, visual-geometry, point-tracking, feed-forward, sparse-to-dense, Visual Geometry Group | **Categories**: cs.CV, cs.RO | **Pages**: 15

**Authors**: Chen Zhao; Edgar Sucar; Zihang Lai; Eldar Insafutdinov; Yushi Lan; Andrea Vedaldi

**Affiliation**: Visual Geometry Group, University of Oxford; FAR, Amazon

**Abstract**

> Visual geometry-grounded transformers provide a powerful foundation for spatial perception by reconstructing 3D scenes in a feed-forward manner. However, most existing approaches target static scenes and cannot be applied to dynamic reconstruction. Recent extensions include dynamic scenes but remain computationally inefficient for point tracking or dense high-resolution reconstruction. To address these gaps, we introduce VGGM-Nexus, an efficient and unified visual geometry-grounded model. VGGM-Nexus builds upon a new query-based paradigm that predicts a patch of 3D points from a root query at a specified target time. To achieve this, we introduce a sparse-to-dense prediction head that enables efficient prediction through two mechanisms: point-to-patch expansion, which progressively upsamples sparse queries into a dense point field; and target attention, which retrieves time-specific evidence from the selected observation. Using only public datasets, VGGM-Nexus achieves leading accuracy and computational efficiency while remaining competitive with task-specific methods, as demonstrated by extensive experiments on 3D point tracking, camera pose estimation, multi-view reconstruction, and depth estimation.

**Key findings**

- **Finding**: VGGM-Nexus 在相机位姿估计的三个数据集上 AUC@3 均为最高，多视角 3D 重建六项指标中五项排名第一，稀疏查询约 0.5 秒且单次查询可扩展为 225 个点。
- **Inference**: 基于根查询的点到面扩展与目标时间注意力，可在动态场景中兼顾稀疏点跟踪的灵活性与稠密高分辨率重建的效率，避免逐点解码开销。
- **Recommendation**: 需同时支持动态点跟踪与稠密重建时，可优先采用该查询式统一架构，并利用其稀疏到稠密预测头按需扩展查询以平衡精度与算力。

**Key figures**

*Framework - Efficient and unified visual geometry-grounded re- construction. Through a new point-to-patch querying paradigm, VGGM-Nexus efficiently supports multiple tasks within a single model, includi*

![VGGM-Nexus: Unified Visual Geometry-Grounded Model - framework](res/2612.22103_framework.png)

*Result - Overview of VGGM-Nexus. An encoder produces multi-view pyramid features and camera tokens. Given a source point and a target time, an SDP head progressively expands a source-initialized root*

![VGGM-Nexus: Unified Visual Geometry-Grounded Model - result](res/2612.22103_result.png)

**Why this ranks #26**: 统一视觉几何基座模型，采用基于查询的新范式：给定根查询与目标时间预测一片 3D 点，以点到面扩展（一次查询扩展为 225 个点）和针对目标时间的注意力实现稀疏到稠密高效预测，稀疏查询约 0.5 秒；仅用公开数据集训练，在 3D 点跟踪、相机位姿、多视角重建与深度估计上取得领先精度与效率，位姿的三数据集 AUC@3 最高、多视角重建六项指标中五项第一。

---

### 27. CamTrace: Emergent Correspondence in Image-to-3D Generators Reveals the Camera Pose

**arXiv**: [2612.22282](https://arxiv.org/abs/2612.22282) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, camera-pose, image-to-3d, training-free, cross-attention, Technical University of Munich | **Categories**: cs.CV, cs.GR, cs.LG | **Pages**: 24

**Authors**: Oscar Breiner; Angela Dai; Ronald Clark

**Affiliation**: Technical University of Munich; University of Oxford

**Abstract**

> Voxel-based image-to-3D generators such as TRELLIS produce complete objects in their own coordinate frames, leaving their placement in the input scene unresolved. We show that their cross-attention already encodes the camera pose needed for placement. This pose emerges from attention heads that learn to link generated 3D voxels to their projections in the input image, without explicit correspondence supervision. We introduce CamTrace, a training-free readout that recovers the camera from these emergent 2D-3D correspondences during generation. First, we rank attention heads by how consistently their links agree with a single camera projection. This search is performed once per generator, requires no pose labels, and about 20 images suffice. Second, during generation, we pool correspondences from top-ranking cross-attention heads across flow steps and recover the camera with a PnP-RANSAC-based estimator. This readout works across all five tested voxel-based generators. On the real-world benchmarks SA-3DAO and Aria Digital Twin, CamTrace beats all four external pose estimators on every metric with every tested generator. It reduces rotation error by 11-35% relative to the strongest of them. CamTrace also improves on the trained pose output of SAM 3D, our most interesting comparison. CamTrace requires no rendering and takes 0.5-0.6 s per object on a single CPU thread, making it appropriate for large-scale or on-device applications.

**Key findings**

- **Finding**: 在 SA-3DAO 与 Aria Digital Twin 上，CamTrace 搭配所有五个被测体素式生成器均胜过四个外部位姿估计器，旋转误差相对最强者降低 11% 至 35%，单 CPU 线程每物体耗时 0.5 至 0.6 秒。
- **Inference**: 交叉注意力头会自发学会把生成 3D 体素链接到其输入图像投影像素，因此无需显式对应监督即可从注意力中读出 2D-3D 对应并恢复相机。
- **Recommendation**: 部署图像到 3D 生成器时可用 CamTrace 作为免渲染、免训练的相机定位读出，并仅用约 20 张图像完成注意力头排序。

**Key figures**

*Framework - Cross-attention of image-to-3D generators encodes the camera pose. Without training, CamTrace recovers this pose relative to each generated object and places the object in its photo. On ADT,*

![CamTrace: Emergent Correspondence in Image-to-3D Generators Reveals the Camera Pose - framework](res/2612.22282_framework.png)

*Result - CamTrace turns attention peaks into 2D–3D correspondences and fits the camera to them. A voxel and an image patch form a match only if each is the attention peak of the other. These mutual m*

![CamTrace: Emergent Correspondence in Image-to-3D Generators Reveals the Camera Pose - result](res/2612.22282_result.png)

**Why this ranks #27**: 发现体素式图像到 3D 生成器的交叉注意力已编码将生成物体放回输入场景所需的相机位姿，提出免训练读出方法 CamTrace：每个生成器仅需约 20 张图像排序注意力头，生成时跨流步汇聚对应并用 PnP-RANSAC 恢复相机；在 SA-3DAO 与 Aria Digital Twin 上每个指标都胜过四个外部位姿估计器，旋转误差相对最强基线降低 11% 至 35%，单 CPU 线程每物体 0.5 至 0.6 秒。

---

### 28. StepGauss: Reconstructing Evolving 3D Scenes from Egocentric Videos

**arXiv**: [2612.24275](https://arxiv.org/abs/2612.24275) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, egocentric-video, dynamic-scene, foreground-background-decomposition, 3d-gaussian-splatting, Southern University of Science and | **Categories**: cs.CV | **Pages**: 18

**Authors**: Zitong Huang; Ziwei Chen; Jinbao Wang; Feng Zheng

**Affiliation**: Southern University of Science and Technology; Harbin Institute of Technology; Shenzhen University

**Abstract**

> Reconstructing evolving 3D scenes from egocentric videos remains challenging, as frequent human-object interactions under rapid camera motion not only introduce transient dynamics, but also continuously alter the surrounding environment. Foreground-background decomposition methods tackle unannotated monocular videos by decoupling transient motion into a deformable foreground and assigning persistent geometry to a 3D background, enabling both distractor-free scene reconstruction and coherent dynamic modeling. However, existing decomposition methods assume a single time-invariant background shared across the entire video, overlooking how the 3D scene evolves as objects are rearranged. Because a time-invariant background cannot reconcile conflicting states of an evolving scene across different timestamps, geometry from distinct moments simultaneously lingers in the background, compromising accurate scene reconstruction and foreground-background motion separation. To this end, we propose StepGauss, which reconstructs evolving 3D scenes within a unified foreground-background decomposition framework by modeling a temporally fine-grained 3D background. Building on the observation that human interactions transition an evolving environment between discrete static states, StepGauss pairs a camera-frame deformable foreground with a temporally fine-grained background that captures each static state. Each background Gaussian retains time-independent geometry and color to maintain multi-view consistency, modulating only its opacity across globally shared adaptive step boundaries. Extensive experiments on egocentric videos from HOI4D and EPIC-KITCHENS demonstrate that StepGauss outperforms state-of-the-art methods in held-out scene reconstruction, temporally fine-grained background fidelity, and foreground-background decomposition.

**Key findings**

- **Finding**: StepGauss 在 HOI4D 与 EPIC-KITCHENS 自我中心视频的留出场景重建、时序细粒度背景保真度与前景-背景分解三类评测上均优于现有最优方法。
- **Inference**: 既往分解方法假设整段视频共享单一时间不变背景，无法调和环境被重新摆放后的冲突状态，因此需按离散静态状态对背景高斯做阶梯式不透明度调制。
- **Recommendation**: 重建含人-物交互的自我中心视频场景时，应显式建模随时间演化的背景状态而非固定背景，并检查不同时刻几何是否混叠。

**Key figures**

*Framework - StepGauss decomposes a monocular egocentric video into a camera-frame deformable foreground and temporally fine- grained backgrounds. Given casual egocentric frames (a) in which a hand moves*

![StepGauss: Reconstructing Evolving 3D Scenes from Egocentric Videos - framework](res/2612.24275_framework.png)

*Result - StepGauss learns where and when the background changes. InterFormer masks supervise per-Gaussian hand (red) and object (green) probabilities in both layers. Only object probability gi scales*

![StepGauss: Reconstructing Evolving 3D Scenes from Egocentric Videos - result](res/2612.24275_result.png)

**Why this ranks #28**: 针对自我中心视频中环境随交互演化的特点，提出时序细粒度 3D 背景建模：每个背景高斯保持与时间无关的几何与颜色以维持多视角一致，仅在全视频共享的自适应阶梯边界上调制不透明度，从而在统一前景-背景分解框架内捕捉离散静态状态；在 HOI4D 与 EPIC-KITCHENS 的留出场景重建、背景保真与前景-背景分解上优于现有方法。

---

### 29. PNFSurf: Gaussian Surface Reconstruction Guided by Projective Normal Fields

**arXiv**: [2612.24706](https://arxiv.org/abs/2612.24706) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, surface-reconstruction, normal-field, 3d-gaussian-splatting, multi-view, South China University of Technology | **Categories**: cs.CV, cs.GR | **Pages**: 36

**Authors**: Jianan Zou; Haihong Xiao; Jiayi Kong; Junhui Hou; Wenping Wang; Ying He

**Affiliation**: South China University of Technology; Hefei University of Technology; Nanyang Technological University; City University of Hong Kong; Texas A&M University

**Abstract**

> Recovering coherent surfaces from 3D Gaussian representations remains challenging when weak texture, occlusion, and uneven camera coverage leave local geometry ambiguous. We introduce PNFSurf, a projective normal field framework for multi-view surface reconstruction. A visibility- and appearance-guided graph aggregates normal-axis evidence across compatible Gaussians, while Gaussian-aware anchors combine covariance-derived axes with neighborhood geometry. A rendering term aligns alpha-composited field tensors with normal projectors derived from the current rendered depth, incorporating image-space geometric consistency into field inference. With geometry and rendering evidence fixed and positive anchoring weights, the field objective is strongly convex and admits a unique global minimizer. We alternate field inference with Gaussian optimization, using the inferred field to guide orientations and positions while enforcing depth-normal and cross-view consistency. Experiments span object benchmarks (DTU and NeRF-Synthetic), indoor benchmarks (Replica, ScanNet++, and MuSHRoom), and mixed indoor/outdoor benchmarks (Tanks and Temples and Mip-NeRF 360). Integrations with PGSR and AmbiSuR improve surface reconstruction quality over their respective backbones, while rendering evaluations show competitive performance. These results demonstrate the benefits of normal-field guidance across different Gaussian reconstruction pipelines. Our project page is available at https://elezou.github.io/PNFSurf/.

**Key findings**

- **Finding**: PNFSurf 与 PGSR 及 AmbiSuR 两个基线集成后均在其基础上提升表面重建质量，实验覆盖 DTU、NeRF-Synthetic、Replica、ScanNet++、MuSHRoom、Tanks and Temples 与 Mip-NeRF 360 等物体、室内与混合基准。
- **Inference**: 在弱纹理、遮挡与相机覆盖不均导致局部几何歧义时，利用跨视图相容高斯的法向轴证据可提供比逐高斯独立优化更连贯的朝向约束。
- **Recommendation**: 若现有 3D 高斯表面重建管线在弱纹理处质量不稳，可叠加其投影法向场推断与深度-法向及跨视角一致性约束。

**Key figures**

*Framework - Reconstruction of the bicycle scene from Mip-NeRF 360 using PNFSurf-P. Columns show the reference image, normal map and mesh visualizations, and the rendered image.*

![PNFSurf: Gaussian Surface Reconstruction Guided by Projective Normal Fields - framework](res/2612.24706_framework.png)

*Result - Overview of PNFSurf. An initial Gaussian reconstruction provides the graph, anchors, and rendered-depth normal targets. With this evidence fixed, projected FISTA infers a soft normal-axis fi*

![PNFSurf: Gaussian Surface Reconstruction Guided by Projective Normal Fields - result](res/2612.24706_result.png)

**Why this ranks #29**: 提出投影法向场框架：可见性与外观引导图在相容高斯间聚合法向轴证据，高斯感知锚点结合协方差轴与邻域几何，渲染项将 alpha 合成场张量与当前渲染深度导出的法向投影子对齐；在几何与渲染证据固定且锚点权重为正时场目标强凸并有唯一全局极小点，交替进行场推断与高斯优化，与 PGSR 和 AmbiSuR 集成均可提升表面重建质量。

---

### 30. JODY: Joint Dynamic Actor Graph and Scene Reconstruction

**arXiv**: [2612.24861](https://arxiv.org/abs/2612.24861) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `recon_3d` | **Tags**: AIGC-3D, dynamic-scene, actor-graph, 3d-gaussian-splatting, point-tracking, Torc Robotics | **Categories**: cs.CV | **Pages**: 9

**Authors**: Filippo Ghilotti; Lili Gao; Julian Ost; Mario Bijelic; Felix Heide

**Affiliation**: Torc Robotics; Zuse Institute Berlin; Princeton University

**Abstract**

> Dynamic scene reconstruction requires the reconstruction and tracking of dynamic objects. The first must aggregate observations of each actor over time while tracking determines which observations are fused, where the actor is placed and when it should be visible. This factorization is fragile: fragmented identities, missing actor states, and biased poses split observations of the same actor across multiple assets, blur dynamic objects, and let image reconstruction optimize an incorrect actor graph. Since reconstruction can be used to correct the tracks that determine the scene factorization, the two problems should be solved jointly. We therefore introduce Joint Dynamic Actor Graph and Scene Reconstruction (JODY), a method that jointly reconstructs dynamic Gaussian scenes and optimizes their actor graphs. JODY treats input $3$D tracks as hypotheses of latent physical actors rather than fixed supervision. It consolidates compatible track fragments into persistent actor roots and uses renders to verify associations, optimize temporally coupled trajectories, and recover missing lifecycle states. Across noisy human tracks, controlled corruptions, and automatically generated pseudo-tracks, JODY improves dynamic PSNR by over 4dB, recovers 42.6% of missing observations, reduces translation and yaw errors by 47.6% and 68.0%, and improves identity consistency by 51.3 IDF1 points. JODY thus enables scalable dynamic reconstruction without assuming reliable actor graphs.

**Key findings**

- **Finding**: JODY 在噪声人体轨迹、受控损坏与伪轨迹设定下使动态 PSNR 提升超过 4 dB，恢复 42.6% 的缺失观测，平移与偏航误差降低 47.6% 与 68.0%，身份一致性提高 51.3 IDF1 点。
- **Inference**: 重建结果可用于修正决定场景分解的轨迹，因此将动态重建与主体图优化联合求解，能避免碎片化身份与偏置位姿导致的动态物体模糊。
- **Recommendation**: 做动态场景高斯重建时不应假设输入轨迹可靠，可将其作为假设并用渲染结果验证、融合与补全主体轨迹。

**Key figures**

*Framework - Imperfect annotations can propagate through com- mon object-centric reconstruction methods, such as OmniRe, leading to missing or distorted actors. JODY reconstructs them more faithfully by*

![JODY: Joint Dynamic Actor Graph and Scene Reconstruction - framework](res/2612.24861_framework.png)

*Result - Overview of JODY. Persistent visual observations are used to consolidate fragmented tracklets into actor roots before Gaussian initialization. During reconstruction, actor-only renders are m*

![JODY: Joint Dynamic Actor Graph and Scene Reconstruction - result](res/2612.24861_result.png)

**Why this ranks #30**: 把输入的 3D 轨迹视为潜在物理动作主体的假设而非固定监督，联合重建动态高斯场景并优化主体图，合并相容轨迹片段为持久主体根并用渲染验证关联、优化时序耦合轨迹、恢复缺失生命周期状态；在噪声人体轨迹、受控损坏与自动生成伪轨迹下动态 PSNR 提升超过 4 dB，恢复 42.6% 缺失观测，平移与偏航误差降 47.6% 与 68.0%，身份一致性提升 51.3 IDF1 点。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- aigc_3d axis final count: 30
- Wild-cards in this axis: 0
- Figure assets: 2026-12-16/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-16_aigc_3d_entry.md`.
