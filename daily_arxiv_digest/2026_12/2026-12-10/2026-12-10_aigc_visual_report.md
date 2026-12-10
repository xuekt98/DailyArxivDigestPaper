# Mine Arxiv Daily Digest - 2026-12-10 (AIGC 视觉生成与编辑 Axis, 15 papers)

**Generated**: 2026-12-10 23:00 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-12-09 (announced 2026-12-10 01:00 UTC)

**Batch window**: 2026-12-05T19:00:00Z .. 2026-12-09T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: aigc_visual (15 papers, base 15, cap 20)

**Directions**: aigc_generation (10), aigc_editing (2), aigc_rl (3)

**Selection**: 15 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 图像 / 视频 / 3D / 4D 内容的生成与编辑，以及面向视觉生成的 RL / 偏好优化与奖励模型

**Wild-card**: 0 篇 —— aigc_generation 177 篇、aigc_editing 86 篇、aigc_rl 20 篇够格候选都远超本轴 15 个席位，本轴没有启用任何补位名额，也没有靠邻接方向凑数。

本轴 15 篇，正好打满 base 15：aigc_generation 10 篇（基准 8）、aigc_editing 2 篇（基准 4）、aigc_rl 3 篇（基准 3）。aigc_generation 超基准的 2 个名额来自同轴内让位——它有 11 篇 rel≥9 供给、拿到 10 篇，落选的 1 篇是 RoboCodeVerse；aigc_editing 本轮只有 3 篇 rel≥9 供给、拿到 2 篇，比上一轮的 2 篇略有回升。

---

## AIGC 生成（图像 / 视频 / 3D / 4D） · `aigc_generation` (10 papers)

10 篇的主线是「少步、长视频与可控」。少步蒸馏：Noise Forcing 用 Noise-Cycle Correction 修正教师输入、High-Noise Gating 调节 DMD 监督，FID 15.83（较 DMD2 低 17.7%）、VBench 85.25；WaDi 提出 LoRaD 旋转适配器，只训约 10% 参数即在 COCO 取得 SOTA FID，Wan2.1 四步视频 VBench SOTA；StudentProbe 在匹配噪声水平下对齐蒸馏学生与教师，发现教师标定的 feature cache 会误排可跳步位置，取得 2.5 到 3.5 倍加速。长视频：TimeWeave 用滚动时间线条件把蒸馏自 10 秒的少步因果生成器延展到分钟级，Temporal-Following 从 0.564 提到 0.610、时序 mIoU 从 0.200 提到 0.251。可控：CamPrompt 用文本指令改机位重拍，FVD 比最好方法低 6.7%；CADeau 从语言与多视角图生成可执行 CadQuery，Chamfer 中位降 8.8 倍、F-score@0.05 升到 0.8164；OctGrow 稀疏八叉树生长把 FLOPs 降 80.2%；SceneBench 与 SceneAlign 把五维宏平均从 0.616 提到 0.737 且可零改动迁移。

### 1. CamPrompt: Camera-Controlled Video-to-Video Generation from Text Prompt

**arXiv**: [2612.09374](https://arxiv.org/abs/2612.09374) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, cam-prompt, camera-control, video-to-video, wan-2-1, Google | **Categories**: cs.CV | **Pages**: 26

**Authors**: Xinhao Liu; Kan Chen; Yuan Zhong; Pengchong Jin; Yan Xu; Zhuoyuan Chen; Ting Yu

**Affiliation**: Google; SpaceX; Apple; Microsoft

**Abstract**

> Controlling camera motion is essential for video generation, as it offers creators a powerful cinematic tool for shaping visual narratives. However, existing camera-controlled video generation models rely on complex and opaque control formats that are inaccessible to everyday users. In this work, we introduce CamPrompt, a video-to-video generation model that enables natural camera control through a single text prompt. Given a source video, its caption, and a simple text instruction describing the desired camera motion (e.g., "Turn the camera to the right."), CamPrompt re-shoots the video from a novel camera trajectory specified by the instruction. We annotate a high quality multi-camera video dataset with natural language descriptions of camera movement for training, and design a novel dense prompt conditioning strategy and a text-camera alignment module for effective control. Extensive experiments show that CamPrompt attains strong visual quality and accurate camera control, with a 6.7% decrease in FVD compared to the state-of-the-art approach while generalizing robustly across complex instructions. CamPrompt represents a step toward more user-accessible and intuitive controlled video generation.

**Key findings**

- **Finding**: 模型基于预训练文生视频扩散模型 Wan 2.1，训练数据是 ReCamMaster 的 13.6 万条 Unreal Engine 5 多视角视频（每个场景 10 条不同相机轨迹），FVD 较参数化控制的最先进方法下降 6.7%。
- **Inference**: 用文本替代显式轨迹参数没有牺牲画面质量，密集提示条件与文本-相机对齐模块反而让控制信号更充分。
- **Recommendation**: 需要控制镜头语言时直接写「向右转镜头」这类指令，不必再手工构造 6-DoF 外参轨迹。

**Key figures**

*Framework - Overview of CamPrompt. Given a source video, its caption, and a simple user-provided text instruction of camera movement, CamPrompt re-shoots the source video at a new camera trajectory desc*

![CamPrompt: Camera-Controlled Video-to-Video Generation from Text Prompt - framework](res/2612.09374_framework.png)

*Result - CamPrompt Architecture A latent diffusion model is trained to generate target video Vtarget conditioned on source video Vsource, caption Tv, dense target camera prompt Tc*

![CamPrompt: Camera-Controlled Video-to-Video Generation from Text Prompt - result](res/2612.09374_result.png)

**Why this ranks #1**: 用单条自然语言指令驱动相机运动做视频到视频重拍，在 ReCamMaster 的 136K 条多视角视频上标注相机运动文本训练，FVD 相比以复杂相机轨迹参数为条件的 SOTA 下降 6.7%，把不透明的参数控制换成口语化提示。

---

### 2. MoTIF: Motion, Trajectory, and Identity Factorization for Multi-Subject Video Generation

**arXiv**: [2612.10066](https://arxiv.org/abs/2612.10066) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, motif, multi-subject, motion-transfer, identity-control, Arizona State University | **Categories**: cs.CV | **Pages**: 14

**Authors**: Agneet Chatterjee; Chitta Baral; Yezhou Yang; Radomír Měch; Kevin Blackburn-Matzen; Matheus Gadelha; Oindrila Saha

**Affiliation**: Arizona State University; Adobe Research

**Abstract**

> Controllable video generation methods typically specify motion through references aligned to the output video, coupling articulation to the placement, scale and viewpoint of the reference. This complicates reusing a performance for different characters or composing independently sourced motions in one scene. To address this, we present MoTIF, a multi-subject video generation framework that decouples identity, trajectory and motion, allowing each to be specified independently for every subject. Since paired data for such controls does not exist, we develop an automatic data pipeline that extracts factorized controls from in-the-wild videos, together with modeling representations that keep each control disentangled and bound to its subject. Trained on these controls, MoTIF composes motion videos and pose keyframes along a timeline, and generates coherent motion through intervals without motion control. Compared with state-of-the-art omni video models, MoTIF performs consistently across identity, trajectory and motion control in reconstruction, composition and multi-subject generation. In multi-subject temporal composition, it reduces pose error by 17\% and achieves $2.5\times$ the identity accuracy of the best baseline. Additionally, MoTIF transfers motion in spatially unaligned settings and maintains its performance as the number of subjects increases. Overall, MoTIF enables a compositional workflow for reusing motion references across characters and over time, without requiring spatial alignment with the generated video.

**Key findings**

- **Finding**: MoTIF 将每个主体拆成身份、轨迹、动作三类独立控制，自动数据管线从实拍视频抽取 3D 姿态并改写成去相机、去视角的主体中心骨架。
- **Inference**: 多主体时序合成中姿态误差下降 17%、身份准确率达最佳基线 2.5 倍，说明解耦后动作可跨角色复用而不会带偏身份。
- **Recommendation**: 需要把一段表演复用到多个角色或更长时间线上时，按身份、轨迹、动作三要素分别指定素材，避免动作与身份耦合。

**Key figures**

*Framework - MoTIF factorizes identity, trajectory and motion control for multi-subject video generation, enabling 1⃝independent control of multiple characters and 2⃝disentanglement of motion from trajec*

![MoTIF: Motion, Trajectory, and Identity Factorization for Multi-Subject Video Generation - framework](res/2612.10066_framework.png)

*Result - Control extraction. For each subject, we extract motion, trajectory and identity controls from a source video. Motion: we recover 3D poses and re-express them as a camera-free, subject-cente*

![MoTIF: Motion, Trajectory, and Identity Factorization for Multi-Subject Video Generation - result](res/2612.10066_result.png)

**Why this ranks #2**: 把身份、轨迹、动作三要素解耦并绑定到各自主体，多主体时序合成中姿态误差降低 17%，身份准确率达最佳基线的 2.5 倍，且动作参考绕 90 度旋转时朝向误差再低 52.7%。

---

### 3. Global Time, Local Blocks: Generating Minute-Long Videos from Action Schedules

**arXiv**: [2612.10133](https://arxiv.org/abs/2612.10133) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, timeweave, long-video, action-schedule, temporal-alignment, School of Software Engineering | **Categories**: cs.CV | **Pages**: 20

**Authors**: Yang Chen; Chengsong Qu; Runting Li; Xuemei Zhou; Teng Long; Vincent Tao Hu

**Affiliation**: School of Software Engineering, Huazhong University of Science and Technology; Centrum voor Wiskunde en Informatica (CWI); University of Trento

**Abstract**

> Generating long videos from action schedules requires each action to occur within its prescribed interval, preserve intended overlaps with other actions, and remain attached to the correct participant throughout a minute-long rollout. Rolling video generators receive only a single prompt or a sequence of prompt switches, while interval-conditioned models are limited to short bidirectional clips. We introduce TimeWeave, which generates long videos from explicit event timelines with a few-step causal generator distilled on 10-second sequences. Two parameter-free conditioning mechanisms connect this short-sequence training to minute-long inference. Rolling Timeline Conditioning (RTC) supplies each generation block with the actions whose intervals intersect a window around it, keeping their original intervals on a global timeline so that ongoing and concurrent actions are neither clipped nor rescaled. Global Context Anchoring (GCA) keeps scene and identity descriptions untimed and lets them share one softmax with the interval-conditioned actions, so persistent context remains available throughout the rollout. On 128 one-minute event timelines, TimeWeave achieves the best scores on all automatic metrics, improving the Temporal-Following Score from 0.564 to 0.610 and temporal localization mIoU from 0.200 to 0.251 over the strongest baseline, and human raters rank it above Self-Forcing and LongLive in event fulfillment, timing, continuity, and visual quality. Code and video examples are available at https://vibe-hust.github.io/timeweave_page/.

**Key findings**

- **Finding**: 在 128 条一分钟事件时间线上，TimeWeave 的时序跟随分数从最强基线的 0.564 提升到 0.610，时序定位 mIoU 从 0.200 提升到 0.251。
- **Inference**: 两个参数无关的条件机制足以把 10 秒序列上蒸馏的因果生成器外推到分钟级，不必为长序列重训模型。
- **Recommendation**: 需要严格时间表的叙事生成可直接给出区间化事件时间线，并用项目页开源样例核对动作与区间的对齐情况。

**Key figures**

*Framework - TimeWeave preserves short-clip positional geometry on minute-long rollouts by locally filtering global-time actions and keeping persistent context untimed. Pre-softmax positional logits unde*

![Global Time, Local Blocks: Generating Minute-Long Videos from Action Schedules - framework](res/2612.10133_framework.png)

*Result - TimeWeave bridges 10-second causal distillation and minute-long timeline following with two parameter-free conditioning mechanisms. (1) Narrative to timeline: A language-model agent construc*

![Global Time, Local Blocks: Generating Minute-Long Videos from Action Schedules - result](res/2612.10133_result.png)

**Why this ranks #3**: 用滚动时间线条件与全局上下文锚定把 10 秒短序列蒸馏出的因果生成器外推到分钟级推理，在 128 条一分钟事件时间线上把时序跟随分数从 0.564 提到 0.610，时序定位 mIoU 从 0.200 提到 0.251。

---

### 4. StudentProbe: What Survives Distillation in Training-Free Video Diffusion Acceleration

**arXiv**: [2612.10628](https://arxiv.org/abs/2612.10628) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, studentprobe, video-acceleration, distillation, sparsity, University of Illinois at Urbana-Champaign | **Categories**: cs.CV, cs.LG | **Pages**: 26

**Authors**: Runguo Li; Zhixuan Liang; Xuhan Sheng; Hongye Yang; Dezhen Lu; Chuangqi Li; Fei Shen; Chuang Yang; Xiaoshuai Hao; Li Zhang

**Affiliation**: University of Illinois at Urbana-Champaign; Hong Kong Polytechnic University; Institute of Science Tokyo; Georgia Institute of Technology; Eberhard-Karls-Universität Tübingen

**Abstract**

> Video generation is increasingly served by distilled students---few-step and autoregressive models that produce a clip in a handful of network calls---yet the training-free accelerators deployed on them, from feature caches to sparse attention, were designed and calibrated on 30--50-step teachers. Whether these accelerators survive distillation has so far been assumed rather than measured. We introduce StudentProbe, to our knowledge the first protocol that measures each student against its own teacher under controlled conditions: at matched noise level, on the states the student actually visits and on one GPU type, with predictions registered before held-out tests on a new family, scale, prompt set and GPU. Recent work concludes that distillation leaves little redundancy or sparsity to exploit; StudentProbe shows the opposite at the level of the network: students keep their teachers' attention concentration and features. What changes is the sampling grid, whose few wide steps remove step-to-step redundancy and amplify early errors, and the system, where the decoder and the attention kernel now cap the gain. This single picture explains why cache signals calibrated on teachers mis-rank the steps a student can skip, and why block-sparse attention over position blocks, even with oracle selection or compensation, drifts further than running one step fewer at equal latency. StudentProbe replaces teacher-side calibration with a few minutes of measurement on the student that predicts the speedup and the lowest-drift skip positions; guided by it, released components set a reference point of 2.5--3.5$\times$ end to end on four students, at a measured cost in motion (all four) and aesthetics (three) on untouched prompts. We will release StudentProbe and its full registration record.

**Key findings**

- **Finding**: 在 Wan2.1、LTX-Video 与 FLUX.2-klein 三个 DiT 家族的受控对比中，学生保留了教师的注意力集中度与特征冗余，变化的只是采样网格与系统（解码器与注意力核成为增益上限），四个学生上端到端加速 2.5 到 3.5 倍。
- **Inference**: 教师上标定的缓存信号会错排学生可跳过的步位，所以每换一个学生都必须在学生自身状态上重新测量。
- **Recommendation**: 不要照搬在 30 到 50 步教师上标定的缓存或稀疏注意力配置，换到蒸馏学生时先在学生上做一次几分钟的注册测量。

**Key figures**

*Framework - StudentProbe at a glance. (a) Teacher run on a student’s states: block residuals are closer to the teacher’s than to the student’s next call (33 held-out prompts). (b) A Gaussian state error*

![StudentProbe: What Survives Distillation in Training-Free Video Diffusion Acceleration - framework](res/2612.10628_framework.png)

*Result - StudentProbe (schematic): (1) a controlled teacher– student comparison on the same states, (2) a minutes-long probe of a new student, and (3) the baseline they guide. Pairs and sam- pling se*

![StudentProbe: What Survives Distillation in Training-Free Video Diffusion Acceleration - result](res/2612.10628_result.png)

**Why this ranks #4**: 首次把蒸馏学生与其自身教师放在匹配噪声水平、同一 GPU 类型的受控条件下比较，测得学生在网络层面保留了教师的注意力集中度与特征冗余，据此组装的免训练加速组件在四个学生上取得 2.5 到 3.5 倍端到端加速。

---

### 5. CADeau: Multimodal Generation of CAD Models from Text and Images

**arXiv**: [2612.10754](https://arxiv.org/abs/2612.10754) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, cadeau, cad-generation, cadquery, multimodal-3d, Laboratory for Applied Mechanical Design | **Categories**: cs.AI, cs.CV, cs.GR | **Pages**: 49

**Authors**: Husam Jubran; Jürg Alexander Schiffmann

**Affiliation**: Laboratory for Applied Mechanical Design, EPFL

**Abstract**

> Computer-aided design (CAD) models provide editable geometry for inspection, modification, manufacturing and simulation, yet generating them from design intent remains time-consuming. We present CADeau, a multimodal method that generates executable CadQuery programs from natural-language descriptions and multiview RGB images. We extend existing text-and-code resources into a rendered dataset of 136,132 mechanical components with RGB views, depth maps, object masks and rendering metadata. The model requires only text and RGB images at inference, while depth prediction provides auxiliary geometric supervision during training. Across realistic renderings, CAD-style screenshots and photographs of 45 physical objects, CADeau achieves the strongest overall geometric fidelity. On realistic renderings, it reduces median Chamfer distance by $8.8\times$, increases median F-score@0.05 from 0.2026 to 0.8164, and raises median DINO similarity from 0.7763 to 0.9227 relative to the best external result for each metric. In human evaluation against five competing methods, CADeau was selected as the best reconstruction in 53.6% of cases.

**Key findings**

- **Finding**: 渲染数据集含 136,132 个 CAD 实例（122,519 训练、13,613 验证），推理只需文本与 RGB，深度图仅作训练期几何辅助监督；多视角真实渲染上中位 Chamfer 距离降低 8.8 倍、DINO 相似度从 0.7763 升到 0.9227，人工评测中 53.6% 被选为最佳重建。
- **Inference**: 多视角图像比纯文本更能锁定精确几何，说明几何重建的瓶颈在观测条件而非生成规模。
- **Recommendation**: 逆向已有零件时优先给足多视角照片，再用生成的 CadQuery 程序做参数化编辑，而不是只靠文字描述重建。

**Key figures**

*Framework - Examples from the proposed CAD dataset. (a,b) Two CAD instances shown from three rendered viewpoints, together with the corresponding depth maps for each view. (c) Additional randomly select*

![CADeau: Multimodal Generation of CAD Models from Text and Images - framework](res/2612.10754_framework.png)

*Result - Overview of the proposed multimodal CAD-code generation pipeline. The model receives a natural-language description and one or more rendered RGB views of the target object. Each image is enc*

![CADeau: Multimodal Generation of CAD Models from Text and Images - result](res/2612.10754_result.png)

**Why this ranks #5**: 从文本与多视角 RGB 图像生成可执行 CadQuery 程序，把 136,132 个 CAD 实例渲染成带深度与掩码的监督数据，在 45 个实物照片上把中位 Chamfer 距离降低 8.8 倍，F-score@0.05 从 0.2026 提到 0.8164。

---

### 6. Noise Forcing: Noise-Aware Teacher Supervision for Few-Step Visual Generation

**arXiv**: [2612.10879](https://arxiv.org/abs/2612.10879) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, noise-forcing, distribution-matching, few-step, teacher-supervision, Tsinghua University | **Categories**: cs.CV | **Pages**: 22

**Authors**: Yijing Cui; Conglang Zhang; Zihao Yang; Zhanpeng Ouyang; Zhiyu Shen; Kaicheng Zhang; Yanqi Bao; Weiqiang Ren; Qian Zhang; Zhen Dong; Zhengqing Chen; Bin Wang

**Affiliation**: Tsinghua University; Wuhan University; Horizon Robotics; University of Science and Technology of China; Harbin Institute of Technology

**Abstract**

> Distribution Matching Distillation (DMD) enables efficient few-step visual generation by aligning student and target distributions. However, DMD suffers from a distribution mismatch between student-generated noisy states and the teacher's target noisy-state distribution. To address these issues, we first analyze the impact of distribution mismatch on DMD supervision and establish an upper bound on teacher prediction error that increases with the KL divergence between target and student noisy-state distributions. Motivated by this analysis, we propose Noise Forcing, a unified distillation framework that exploits the noise process for both teacher correction and supervision regulation. Specifically, Noise-Cycle Correction (NCC) performs local re-noising followed by teacher-guided recovery to reduce distribution mismatch while returning the teacher input to its original noise level. High-Noise Gating (HNG) selectively activates corrected DMD supervision in high-noise regions using an offline-calibrated threshold, while retaining adversarial supervision throughout the noise range. Extensive experiments on text-to-image and text-to-video generation demonstrate the effectiveness of Noise Forcing, achieving an FID of 15.83 (17.7% lower than DMD2) and a VBench total score of 85.25, with further improvements across different distillation frameworks.

**Key findings**

- **Finding**: 文本到图像上 Noise Forcing 取得 FID 15.83，比 DMD2 低 17.7%；文本到视频上 VBench 总分 85.25，在 Self-Forcing 与 Causal-Forcing 下质量分与语义分都高于 DMD2。
- **Inference**: 少步蒸馏的主要瓶颈不是对抗项本身，而是学生噪声态偏离教师分布造成的教师预测误差，这可以被噪声重加噪校正掉。
- **Recommendation**: 复现少步蒸馏时先测学生与教师的噪声态分布差距，再决定是否启用高噪门控，而不是直接照搬 DMD2 的蒸馏配方。

**Key figures**

*Framework - Qualitative examples generated by Noise Forcing across image and video generation tasks.*

![Noise Forcing: Noise-Aware Teacher Supervision for Few-Step Visual Generation - framework](res/2612.10879_framework.png)

*Result - Training pipeline of Noise Forcing. The few-step student is optimized through distribution matching and adversarial training. (a) Noise-Cycle Correction refines teacher queries through repea*

![Noise Forcing: Noise-Aware Teacher Supervision for Few-Step Visual Generation - result](res/2612.10879_result.png)

**Why this ranks #6**: 指出 DMD 的学生噪声态分布与教师目标分布存在失配，并建立随两者 KL 散度上升的教师预测误差上界，再以噪声循环校正与高噪门控修正监督信号，文本到图像 FID 达 15.83，比 DMD2 低 17.7%。

---

### 7. Atlas: Autoregressive View Synthesis from Reconstruction to Generation

**arXiv**: [2612.12474](https://arxiv.org/abs/2612.12474) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, atlas, novel-view-synthesis, autoregressive, 4d-reconstruction, World Labs | **Categories**: cs.AI, cs.CV | **Pages**: 73

**Authors**: Atlas Team; Keunhong Park; Justin Johnson; Ben Mildenhall; Panini Bhamidipati; Jason Bunk; Minhao Chen; Zeyi Chen; Jen-Hao Cheng; Karan Desai; Mohamed El Banani; Raghav Garg

**Affiliation**: World Labs

**Abstract**

> Reconstructing and generating 3D worlds are critical problems in computer vision and AI that share the requirement of producing consistent views of a world. Yet the community has studied reconstruction and generation as separate tasks. We argue that they lie at opposite ends of a single spectrum with inputs that constrain it to varying degrees. We present Atlas, a framewise autoregressive model, which spans this spectrum and unifies the two tasks. Atlas is a diffusion model that operates on text, images, depth maps, and timestamps, producing one frame at a time conditioned on all prior frames, whether observed or generated. We introduce a novel camera encoding scheme and represent worlds as posed spacetime images. This design allows Atlas to train on large-scale image and video data. On novel view synthesis benchmarks, Atlas beats previous methods in nearly every setting, from dense to sparse inputs. When post-trained on depth data, Atlas outperforms specialist models designed for 3D reconstruction.

**Key findings**

- **Finding**: 默认实验使用蒸馏到 8 步的 14B 模型，Orbia 基准上 Atlas 的相机控制 93.3、内容保持 90.9、总体 85.8，而文本条件模型相机控制最高仅 43.2；后训练深度数据后 Atlas-3D 还超过 VGGT-Ω、π3 与 InfiniSplat v2 等专用模型。
- **Inference**: 输入视角数量只是决定任务偏向重建还是生成的因素，模型自身的多样性先验并不能替代精确的相机条件。
- **Recommendation**: 做新视角合成时给足位姿与时间戳输入，并按论文建议以 LPIPS 为主指标，避免高 PSNR 的模糊结果误导判断。

**Key figures**

*Framework - Atlas treats reconstruction and generation as endpoints of one spectrum. Inputs in blue and outputs in orange.*

![Atlas: Autoregressive View Synthesis from Reconstruction to Generation - framework](res/2612.12474_framework.png)

*Result - Atlas defines tasks through sequence composition. It generates outputs one at a time, each conditioned on blocks before it (Eq. (1)). The two depth rows use Atlas-3D (Sec. 4.3).*

![Atlas: Autoregressive View Synthesis from Reconstruction to Generation - result](res/2612.12474_result.png)

**Why this ranks #7**: 用逐帧自回归扩散模型把重建与生成统一到同一条谱系上，14B 模型蒸馏到 8 步后在 Orbia 基准上相机控制拿到 93.3 分，而纯文本条件模型最高只有 43.2，4D 重建同样超过专用重建模型。

---

### 8. WaDi: Weight Direction-aware Distillation for Few-step Visual Generation

**arXiv**: [2612.12549](https://arxiv.org/abs/2612.12549) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, wadi, low-rank-adapter, weight-direction, few-step, PCA Lab | **Categories**: cs.CV | **Pages**: 27

**Authors**: Lei Wang; Dong Xiang; Senmao Li; Yunlong Xi; Yudong Zhu; Ming-Ming Cheng; Yaxing Wang; Jian Yang

**Affiliation**: PCA Lab, VCIP, College of Computer Science, Nankai University; Mohamed bin Zayed University of Artificial Intelligence (MBZUAI); School of Artificial Intelligence, Jilin University; Baidu Inc.; PCA Lab, School of Intelligence Science and Technology, Nanjing University

**Abstract**

> Despite the impressive performance of diffusion models in image and video generation, their slow inference limits practical deployment. Recent works accelerate inference by distilling multi-step diffusion into one- or few-step generators. To better understand the distillation mechanism, we analyze U-Net/DiT weight changes between one-step image generators and their multi-step teacher counterparts. Our analysis reveals that changes in weight direction far exceed those in weight norm and exhibit a low-rank structure, suggesting that direction is a key factor in distillation. We further observe similar direction-dominated weight changes in few-step video distillation. Motivated by this insight, we propose the Low-rank Rotation of weight Direction (LoRaD), a parameter-efficient adapter tailored to diffusion distillation. LoRaD models these structured directional changes with learnable rotations whose angle matrix is factorized into two low-rank matrices. We further integrate LoRaD into Variational Score Distillation (VSD), resulting in Weight Direction-aware Distillation (WaDi), a parameter-efficient diffusion distillation framework. For one-step image generation, WaDi achieves state-of-the-art (SOTA) FID scores on COCO 2014 and COCO 2017 while training only about 10% of the U-Net/DiT parameters. Furthermore, the distilled model also plugs into downstream pipelines such as ControlNet. For four-step video generation, WaDi achieves SOTA VBench Total Scores in both bidirectional and causal settings on Wan2.1 while training only about 20% of the DiT parameters. WaDi further scales to the 33B MiniMax-H3 audio-video model, achieving the highest Total Score on VideoGen-Eval. Code is available at https://github.com/gudaochangsheng/WaDi.

**Key findings**

- **Finding**: LoRaD 用两个低秩矩阵分解出的可学习旋转矩阵建模权重方向变化，一步图像生成只训练约 10% 的 U-Net/DiT 参数，四步视频在 Wan2.1-1.3B 上只训练约 20% 的 DiT 参数，并在 33B 的 MiniMax-H3 上取得最高 VideoGen-Eval 总分。
- **Inference**: 蒸馏的本质是权重方向的旋转而非范数缩放，所以低秩旋转适配器能用极小的可训练参数量逼近全量微调。
- **Recommendation**: 需要少步生成模型又缺算力时，直接在预训练 DiT 上加 LoRaD 方向旋转适配器，不必重训整套学生网络。

**Key figures**

*Framework - Motivational analysis of our method. (a) Differences in weight norm and direction between the one-step student and the teacher model. See Suppl. D for details and additional examples. (b) SVD*

![WaDi: Weight Direction-aware Distillation for Few-step Visual Generation - framework](res/2612.12549_framework.png)

*Result - One-step images generated by WaDi (SD 2.1).*

![WaDi: Weight Direction-aware Distillation for Few-step Visual Generation - result](res/2612.12549_result.png)

**Why this ranks #8**: 分析发现一步生成器相对多步教师的权重变化集中在方向而非范数且呈低秩结构，据此提出低秩旋转适配器 LoRaD，一步图像生成只训约 10% 的 U-Net/DiT 参数、四步视频约 20%，还能扩展到 33B 的 MiniMax-H3。

---

### 9. OctGrow: Efficient 3D Generation via Sparse Octree Growth

**arXiv**: [2612.12698](https://arxiv.org/abs/2612.12698) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, octgrow, sparse-octree, 3d-generation, flow-matching, Shanghai Jiao Tong University | **Categories**: cs.CV | **Pages**: 20

**Authors**: Liewen Liao; Han Li; Yaoming Wang; Zijun Zhao; Chunyu Feng; Songan Zhang; Ming Yang

**Affiliation**: Shanghai Jiao Tong University; East China Normal University

**Abstract**

> High-resolution 3D generation remains costly because volumetric computation scales cubically with resolution. Existing multiscale 3D methods apply coarse-to-fine computation mainly to geometry, leaving node-latent synthesis until after the final computational domain is constructed. Consequently, the entire node-latent trajectory is computed on the finest domain, while geometry and node-latent generation remain sequential. We introduce OctGrow, a conditional 3D generation paradigm that aligns multiscale geometry refinement and node-latent transport throughout sparse-octree growth, moving early latent computation to coarse domains and allowing the two processes to overlap through pipeline-parallel inference. OctGrow realizes this coupling through two components. To recursively construct the computational domains as parent-conditioned refinements, we propose Conservative Surface Density, a geometry representation that explicitly parameterizes scale-local surface geometry and cross-scale allocation. To transport node latents across the changing computational domains while maintaining cross-scale probability-path continuity, we formulate Sparse Octree Flow with sparsity-aware re-noising for variable-cardinality child groups. Evaluated under text conditioning on Toys4K, OctGrow maintains competitive rendering quality while reducing generator FLOPs by 80.2\% and achieving a $2.27\times$ amortized end-to-end speedup at batch size 4.

**Key findings**

- **Finding**: 在 Toys4K 文本条件下 OctGrowHigh 相对 TRELLIS-LHigh 少用 80.2% 的生成器 FLOPs，单卡批量 4 取得 2.27 倍摊销端到端加速，同时保持有竞争力的渲染质量。
- **Inference**: 节点潜变量全程在细粒度域上计算是级联方法的结构性浪费，把潜变量输运与几何细化绑在同一棵八叉树上即可省去这部分开销。
- **Recommendation**: 部署文本到 3D 资产服务时可借鉴其流水并行与稀疏重加噪设计，优先削减生成器而非解码器的成本。

**Key figures**

*Framework - Quality–efficiency Pareto frontier on Toys4K. Marker area indicates throughput. At batch size 4 on one GPU, OctGrowHigh uses 80.2% fewer generator FLOPs and achieves a 2.27× end-to-end speed*

![OctGrow: Efficient 3D Generation via Sparse Octree Growth - framework](res/2612.12698_framework.png)

*Result - Overview of OctGrow. Teal denotes CSD geometry variables, and amber denotes node latents. (a) OctGrow treats octree levels as progressively revealed computational domains. (b) CSD represents*

![OctGrow: Efficient 3D Generation via Sparse Octree Growth - result](res/2612.12698_result.png)

**Why this ranks #9**: 把多尺度几何细化与节点潜变量输运对齐到稀疏八叉树生长全过程，让早期潜变量计算移到粗尺度域并以流水并行重叠执行，在 Toys4K 上把生成器 FLOPs 减少 80.2%，批量为 4 时端到端加速 2.27 倍。

---

### 10. Evaluating and Optimizing Scene Constraints in Video Generation

**arXiv**: [2612.13012](https://arxiv.org/abs/2612.13012) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, scenebench, constraint-fidelity, prompt-optimization, video-generation, Beijing University of Posts and | **Categories**: cs.AI | **Pages**: 43

**Authors**: Wenhao Che; Bolun Chu; Haolang Lu; Guoshun Nan; Junning Liu; Yuanlong Yu; Jialin Zhuang

**Affiliation**: Beijing University of Posts and Telecommunications; Institute of Computing Technology, Chinese Academy of Sciences; University of Chinese Academy of Sciences

**Abstract**

> Text-to-video models often generate visually convincing videos that nonetheless fail to satisfy the scene conditions implied by the prompt: objects change identity, events occur in the wrong order, or actions produce no coherent outcome. We study this gap as constraint fidelity and introduce SceneBench, a benchmark that converts a generation goal into atomic, evidence-based checks over scene composition, dynamics, and presentation. SceneBench separates the collection of visual evidence from the decision on each constraint, enabling diagnostic rather than purely holistic evaluation. We also present SceneAlign, a training-free and model-agnostic method that represents a goal as a structured scene specification, searches over alternative specifications with proxy guidance, and refines them using feedback from generated videos. The specification optimized on a single source generator is transferred unchanged to four additional generators. Across five generators, SceneAlign raises the five-dimension macro-average from 0.616 to 0.737, with the largest gains on constraints involving state transitions, event order, and causal outcomes. The improvements are uneven: motion quality and some previously satisfied constraints can regress. These results position structured scene specifications as a practical interface between language-level goals and verifiable video behavior.

**Key findings**

- **Finding**: 在 5 个生成器上 SceneAlign 把五维宏平均从 0.616 提升到 0.737，分模型增益为 Seedance 2.0 的 +0.214、Wan2.2 的 +0.200、Seedance 2.0 Fast 的 +0.110、Sora-2 的 +0.052 与 HappyHorse 的 +0.030，最大提升出现在状态转移、事件顺序与因果结果约束上。
- **Inference**: 在单一生成器上优化出的规格可以原样迁移到另外 4 个生成器，说明规格本身而非模型特性才是约束满足的瓶颈。
- **Recommendation**: 评测视频模型时用原子化清单逐条打分而非整体印象，跨生成器比较也更容易定位是哪一类约束在退步。

**Key figures**

*Framework - Overview of SceneBench. Left: the two-level constraint taxonomy with representative dataset instances. Each row is one scoring dimension: the text states the goal and the condition a correct*

![Evaluating and Optimizing Scene Constraints in Video Generation - framework](res/2612.13012_framework.png)

*Result - Per-dimension SceneBench constraint-satisfaction scores of the unmodified prompts on three generators; boxes span the interquartile range, black lines mark medians, whiskers extend to the mo*

![Evaluating and Optimizing Scene Constraints in Video Generation - result](res/2612.13012_result.png)

**Why this ranks #10**: 把生成目标拆成可逐条核验的场景原子约束并用 SceneBench 做诊断式评测，再以 SceneAlign 免训练地搜索结构化场景规格，在 5 个生成器上把五维宏平均从 0.616 提到 0.737，其中 Wan2.2 上提升 0.200。

---

## AIGC 编辑（指令编辑 / 修补 / 个性化） · `aigc_editing` (2 papers)

2 篇都在解「编辑的副作用」。显式效应归属用冻结 DINOv3 多层特征把目标物体的阴影反射等外效应与生成重建分离，RemovalBench 与 RORD-Val 上 PSNR 27.66 与 26.24 dB，且可零重训迁移到 FLUX.1-Fill。ReCAST 面向长程多轮编辑：用 sequential resampling 监督策略配合最长 10 轮的编辑轨迹数据集抑制视觉漂移，EdiVal-Bench Overall 76.8% 超过 Nano Banana 2 的 75.6%；20 轮编辑后指令遵循从 46.8% 升到 79.4%、背景 LPIPS 降 47.3%。

### 11. Erasing the Haunt: Explicit Effect Attribution for Object Removal

**arXiv**: [2612.10996](https://arxiv.org/abs/2612.10996) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-visual, eea, object-removal, effect-attribution, dino-features, Hong Kong University of Science and | **Categories**: cs.CV | **Pages**: 20

**Authors**: Waikit Xiu; Qiang Lu; Junbiao Chen; Ziyu Lin; Zhiwei Chen; Xiying Li; Xinhu Zheng

**Affiliation**: The Hong Kong University of Science and Technology(Guangzhou); The University of Hong Kong; Sun Yat-sen University; Tsinghua University

**Abstract**

> Removing an object requires identifying its full visual footprint. Shadows and reflections can extend beyond its silhouette, while unrelated objects and their effects must remain intact. We introduce Explicit Effect Attribution (EEA), which models the selected instance's external effects separately from generative reconstruction. Given an image and an object mask, EEA uses object-conditioned relations over frozen multi-level DINOv3 features to associate scene evidence with the target. Scene-wide affinity complements these relations with distant appearance cues, while spatial refinement adjusts the predicted extent. Effect annotations and paired radiometric changes supervise the resulting external-effect field independently of image synthesis. The field, object mask, and a spatial margin define the editing region for a frozen generator; source compositing preserves content outside this region. On RemovalBench and RORD-Val, EEA with frozen FLUX.2 [klein] achieves PSNR scores of 27.66 dB and 26.24 dB, respectively. Controlled experiments on OBER-Test further show that accurate effect localization improves reconstruction quality while reducing background modification. To test reuse across generators, we transfer the same attribution checkpoint to frozen FLUX.1-Fill and improve reconstruction without retraining.

**Key findings**

- **Finding**: 冻结 FLUX.2（klein）时 EEA 在 RemovalBench 与 RORD-Val 上分别达到 27.66 dB 与 26.24 dB 的 PSNR，同一套归因检查点零重训迁移到 FLUX.1-Fill 后重建仍有改善（25.36 dB 与 22.83 dB）。
- **Inference**: 把「在哪里改」和「怎么重建」解耦后，归因模块与生成器可以各自替换，因此一套归因权重能跨生成器复用。
- **Recommendation**: 做物体擦除时先标出被删物体的阴影与反射范围再交给编辑模型，只擦轮廓会留下明显的鬼影。

**Key figures**

*Framework - Explicit effect attribution for object removal. The upper panels show selected objects (coral), edit support (light blue), and removal results. The support overlays are AI-assisted illustrat*

![Erasing the Haunt: Explicit Effect Attribution for Object Removal - framework](res/2612.10996_framework.png)

*Result - Explicit Effect Attribution. Frozen DINOv3 image features and the object mask condition three attribution paths. The predicted external-effect field defines an editable support for frozen-ge*

![Erasing the Haunt: Explicit Effect Attribution for Object Removal - result](res/2612.10996_result.png)

**Why this ranks #11**: 把被删物体在轮廓之外的阴影与反射等外部效应单独建模成外效应场，再交给冻结生成器只重绘这一块，在 RemovalBench 与 RORD-Val 上分别取得 27.66 dB 与 26.24 dB 的 PSNR。

---

### 12. ReCAST: Long-Horizon Multi-Turn Image Editing via Sequential Resampling

**arXiv**: [2612.14085](https://arxiv.org/abs/2612.14085) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-visual, recast, multi-turn, sequential-resampling, long-horizon, Adobe | **Categories**: cs.AI, cs.CV | **Pages**: 46

**Authors**: Dahye Kim; Ding Liu; Yilin Wang; Xiaohang Zhan; Eli Shechtman; Zhe Lin; Sohrab Amirghodsi; Deepti Ghadiyaram; Connelly Barnes

**Affiliation**: Adobe; Boston University

**Abstract**

> Multi-turn image editing requires each new edit to follow its instruction while preserving earlier modifications and unrelated image content. However, unintended changes can accumulate as models repeatedly edit their own outputs, leading to progressive visual drift over long editing sequences. We introduce ReCAST, which combines high-fidelity multi-turn editing trajectories with sequential resampling to address this challenge. We construct a dataset of up to 10-turn editing trajectories from real-world images, combining pixel-preserving local edits with quality-verified global transformations across general-purpose and goal-oriented tasks to provide reliable reference supervision. We then propose a supervised training strategy that sequentially resamples reference latents, conditioned on the original image, previously resampled state, and the corresponding editing instruction, exposing the model to accumulated generation imperfections while keeping training states anchored to verified references. On EdiVal-Bench, ReCAST achieves an Overall score of 76.8%, outperforming leading closed-source models, including Nano Banana 2 (75.6%). Over 20 editing turns, ReCAST improves instruction following from 46.8% to 79.4% while reducing background LPIPS by 47.3% compared with pretrained FLUX.3 Klein Base.

**Key findings**

- **Finding**: 在 EdiVal-Bench 上 ReCAST 的 Overall 分数为 76.8%，超过 Nano Banana 2 的 75.6%；对 FLUX.3 Klein Base 整体分从 52.5% 提到 70.6%（提升 18.1 个百分点），第 20 轮指令跟随从 46.8% 提到 79.4%，背景 LPIPS 从 0.423 降到 0.223。
- **Inference**: 训练时按序列重采样参考潜变量能让模型学会在自身误差累积上继续编辑，这是长程编辑不漂移的关键。
- **Recommendation**: 评测长程编辑时把第 20 轮甚至第 100 轮的指令跟随与背景 LPIPS 一起看，只看单轮结果会高估多轮可用性。

**Key figures**

*Framework - Accurate editing and visual consistency over 40 turns. Qualitative comparison of GPT Image 2.5 [41], Nano Banana 2 [20], FLUX.3 Klein Base [7], and ReCAST (Ours) over the same 40-turn editin*

![ReCAST: Long-Horizon Multi-Turn Image Editing via Sequential Resampling - framework](res/2612.14085_framework.png)

*Result - Comparison of training strategies for multi-turn image edit- ing. Standard SFT trains each editing turn independently using clean ref- erence histories, without accounting for accumulated ge*

![ReCAST: Long-Horizon Multi-Turn Image Editing via Sequential Resampling - result](res/2612.14085_result.png)

**Why this ranks #12**: 用最多 10 轮的经校验编辑轨迹做训练并引入序列重采样，让模型见到自身累积的生成缺陷，EdiVal-Bench 上 Overall 达 76.8% 超过闭源模型 Nano Banana 2 的 75.6%，20 轮时指令跟随从 46.8% 升到 79.4%。

---

## 面向视觉生成的 RL 与奖励模型 · `aigc_rl` (3 papers)

3 篇都在改「奖励怎么算与作弊」。Fortuna 在早期去噪步估计干净 latent、用轻量 mapper 把图像 verifier 搬到 latent 空间打分，并以硬负例偏好式训练微调 CLIP verifier，FLUX.1-dev 上比 8.8B VLM verifier 高 6.8%，推理时间省 71%/90%。反事实交通视频编辑把「决定交通如何反应」与「渲染」分离，视觉-语言策略查询场景证据、提出结构化干预并按执行反馈修正，再做多轮 RL（奖励在执行轨迹上度量、训练环路不做视频合成），端到端编辑成功率 2.77 倍于最强开源模型。F²Edit 用稀疏注意力让每个目标帧只看对应源帧与有界目标 KV 窗口，使 MMDiT 编辑可流式化，并用自身采样做偏好优化，两张 A100 达 2.4 FPS、八张 B200 达 24 FPS。

### 13. Efficient Inference-Time Scaling for Text-to-Image Flow Models

**arXiv**: [2612.09505](https://arxiv.org/abs/2612.09505) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_rl` | **Tags**: AIGC-visual, fortuna, best-of-n, latent-verifier, inference-time-scaling, CVIT | **Categories**: cs.CV | **Pages**: 22

**Authors**: Shivank Saxena; Dhruv Srivastava; Aishwarya Agarwal; Vineet Gandhi; Makarand Tapaswi

**Affiliation**: CVIT, IIIT Hyderabad; Adobe Research

**Abstract**

> Inference-time scaling (ITS) improves text-to-image (T2I) diffusion models by generating several candidates from different noise seeds and selecting the one that best matches the prompt. However, ITS is expensive because each candidate must be fully denoised and decoded by the VAE before it can be scored. ITS is also limited by its verifier, common verifiers do not reliably score complex compositional prompts, which are the prompts where ITS is needed most. We propose Fortuna, an efficient ITS framework that addresses both problems. Fortuna estimates the clean latent at an early denoising step and scores candidates directly in the latent space, using a lightweight mapper that adapts an image verifier to latents. Only the selected candidate is fully denoised and decoded. To improve scoring, we fine-tune a CLIP-based verifier with preference-based training on synthetic data with hard negatives. Fortuna has two variants: Fortuna-P scores all candidates in parallel, and Fortuna-S scores them one by one and stops at the first candidate above a score threshold. Experiments on GenEval and DrawBench show that Fortuna improves compositional generation at a fraction of the computational cost. With FLUX.1-dev, our lightweight verifier outperforms an 8.8B vision-language verifier by 6.8%, and Fortuna-P and Fortuna-S reduce inference time by 71% and 90% compared with standard ITS.

**Key findings**

- **Finding**: 轻量验证器以 CLIP-L/14 骨干（430M 参数）加 5.7M LoRA 参数训练，在 GenEval 与 DrawBench 上平均准确率 86.4%，比 8.8B 参数的 HPSv3++ 高 6.8%、比 Qwen3-VL-8B 高 8.5%，Fortuna-P 与 Fortuna-S 相比标准推理时扩展分别减少 71% 与 90% 的推理时间。
- **Inference**: 复杂组合提示正是通用验证器失手的地方，而在潜空间早判分能把评分成本压到解码成本之下。
- **Recommendation**: 组合式提示的质量瓶颈在验证器而非采样步数，优先投入偏好训练得到的轻量验证器，并按算力选并行或串行两种推理策略。

**Key figures**

*Framework - We propose Fortuna, an efficient ITS approach that scores candidates directly in the latent space bypassing the full reverse diffusion process and VAE decoding. Illustrated for FLUX.1-dev wi*

![Efficient Inference-Time Scaling for Text-to-Image Flow Models - framework](res/2612.09505_framework.png)

*Result - Verifier fine-tuning and adaptation. Left: We illustrate the preference training process that minimizes LBT for a triplet (y, x+, x−). Note, x−is a hard negative as it contains the same subj*

![Efficient Inference-Time Scaling for Text-to-Image Flow Models - result](res/2612.09505_result.png)

**Why this ranks #13**: 推理时扩展的瓶颈在于每个候选都要完整去噪加 VAE 解码，而通用验证器又难评复杂组合提示；Fortuna 在潜空间早判分并只精修一个候选，把推理时间压掉 71% 到 90%，同时平均准确率达 86.4%。

---

### 14. Learning to Intervene: Execution-Grounded Policies for Counterfactual Traffic Video Editing

**arXiv**: [2612.10094](https://arxiv.org/abs/2612.10094) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_rl` | **Tags**: AIGC-visual, lite, traffic-editing, multi-turn-rl, trajectory-solver, University of Texas at Austin | **Categories**: cs.CV | **Pages**: 28

**Authors**: Yu Jiang; Xiangyu Li; Yunpeng Bai; Zhaomiao Guo; Qixing Huang

**Affiliation**: The University of Texas at Austin

**Abstract**

> Counterfactual traffic video editing requires more than changing appearances: adding a crossing pedestrian in front of the ego should make it yield and following vehicles brake, while unaffected traffic keeps its recorded motion. Existing editors replay unedited traffic or rely on prompted language agents and motion models trained on logs with limited coverage of such interactions. We introduce \textbf{\method}, which separates deciding how traffic should respond from rendering that response. A vision-language policy queries scene evidence, proposes structured interventions, and repairs them using execution feedback. An explicit trajectory solver propagates induced constraints to affected participants while preserving other recorded trajectories. We train the policy by imitating verified teacher decisions and then applying multi-turn reinforcement learning with rewards measured on executed trajectories, without video synthesis in the training loop. Accepted plans condition a geometry-grounded video diffusion model with instance-indexed multiview appearance references. In our trajectory editing evaluation, the learned policy achieves $\textbf{1.16$\times$}$ the instruction-alignment score and $\textbf{1.27$\times$}$ the human-evaluated success rate of its pretrained base, while using $\textbf{0.83$\times$}$ as many interaction rounds on average. Our system achieves $\textbf{2.77$\times$}$ the end-to-end editing success rate of the strongest evaluated open-source video editing model. These results demonstrate the value of execution-grounded intervention learning for coherent traffic-video editing.

**Key findings**

- **Finding**: 在 nuScenes 的 120 个留出干预任务上，27B 控制器取得基线 1.16 倍的指令对齐分与 1.27 倍的人工评定成功率，平均交互轮数只有基线的 0.83 倍，端到端编辑成功率为最强开源视频编辑模型的 2.77 倍。
- **Inference**: 训练循环里完全没有视频合成、奖励直接来自执行后的轨迹，说明策略学到的是可解析的交通响应规则而非画面捷径。
- **Recommendation**: 涉及物理后果的编辑任务应先在轨迹空间做可执行验证再渲染画面，用执行反馈替代盲目重采样。

**Key figures**

*Framework - Learning which traffic should respond to an edit. The edit adds a moving car (A1) ahead of ego and a crossing pedestrian (A2). Ego should yield, then resume, while unaffected traffic follows*

![Learning to Intervene: Execution-Grounded Policies for Counterfactual Traffic Video Editing - framework](res/2612.10094_framework.png)

*Result - Qualitative comparison of trajectory-conditioned video synthesis. Left: vehicle addition; right: ego-route change. All methods use the same prescribed object and camera trajectories. Unobser*

![Learning to Intervene: Execution-Grounded Policies for Counterfactual Traffic Video Editing - result](res/2612.10094_result.png)

**Why this ranks #14**: 把交通视频反事实编辑拆成「谁来响应」与「怎么渲染」两步，用 27B 控制器在 120 个留出干预任务上做多轮强化学习，指令对齐分达基线的 1.16 倍、人工成功率 1.27 倍，而平均交互轮数只有基线的 0.83 倍。

---

### 15. Sparsity for Streaming: Towards Real-Time Video Editing on Minimax-H3

**arXiv**: [2612.13358](https://arxiv.org/abs/2612.13358) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_rl` | **Tags**: AIGC-visual, f2edit, streaming, sparse-attention, diffusion-dpo, School of Artificial Intelligence | **Categories**: cs.AI, cs.CV | **Pages**: 23

**Authors**: Zhonghao Dai; Yunfeng Wu; Songhua Liu

**Affiliation**: School of Artificial Intelligence, Shanghai Jiao Tong University; Soochow University; The University of Hong Kong

**Abstract**

> Modern video generators built on multimodal diffusion transformers (MMDiTs), such as H3, rely on multimodal attention to flexibly handle text-to-video, image-to-video, and video-to-video generation within a single model. In video editing, however, such full bidirectional attention poses two challenges: target video frames depend on future video frames, preventing streaming, and attention cost grows quadratically with video length, slowing down editing. To address these challenges, we propose F$^2$Edit, a framework toward real-time streaming video editing. Unlike prior methods that typically add source features to target features at corresponding spatial positions, F$^2$Edit at its core leverages a sparse attention mechanism, where each target frame attends only to its corresponding source frame and a bounded window of target key-value tokens. This design achieves the best of three worlds: (1) it removes dependencies on future tokens, enabling streaming without a separate teacher-forcing or self-forcing stage; (2) it makes attention complexity linear in video length, bringing editing toward real time; and (3) attending to the entire corresponding source frame supports a wider range of edits, including changes to spatial layout. Moreover, to further speed up editing, we introduce an edit-region head that identifies the regions to edit after the first denoising step, so that subsequent steps process only the tokens in those regions, and refine the editor by preference optimization on its own samples. Experiments demonstrate that F$^2$Edit achieves editing quality comparable to that of offline editing and, in streaming mode, runs end to end at 2.4 FPS on two A100 GPUs and 24 FPS on eight B200 GPUs.

**Key findings**

- **Finding**: 基于 33B 的 H3 模型，F2Edit 在流式模式端到端达到 2.4 FPS（两块 A100）与 24 FPS（八块 B200），独立结构化编辑的评委分 2.47 与离线编辑的 2.40 相当，结构性编辑数量比 5 个最强流式编辑模型多 30%。
- **Inference**: 目标帧不再依赖未来帧，因此无需 teacher forcing 或 self forcing 阶段，线性注意力复杂度直接把流式编辑推近实时。
- **Recommendation**: 需要实时视频编辑时优先改成稀疏注意力加编辑区域头的结构，并像论文那样用自身样本做 Diffusion-DPO 奖励任意干净结果。

**Key figures**

*Framework - Streaming structural edits with F2Edit at native resolution (STI-204, Sec. 4; final configuration, one seed). The source arrives in chunks of 17 frames, and each edited chunk is returned onc*

![Sparsity for Streaming: Towards Real-Time Video Editing on Minimax-H3 - framework](res/2612.13358_framework.png)

*Result - Position-wise source addition keeps the source lay- out. For tie the two white drawstrings on the pants into a neat bow (struct39, 1.6 s), Kiwi-Edit [39], a Wan-based editor that adds en- co*

![Sparsity for Streaming: Towards Real-Time Video Editing on Minimax-H3 - result](res/2612.13358_result.png)

**Why this ranks #15**: 用稀疏注意力让每个目标帧只读指令、对应源帧与有限窗口的目标键值，把注意力开销降为与视频长度线性，配合首步之后的编辑区域头与 Diffusion-DPO 自偏好微调，两块 A100 上流式编辑跑到 2.4 FPS。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- aigc_visual axis final count: 15
- Wild-cards in this axis: 0
- Figure assets: 2026-12-10/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-10_aigc_visual_entry.md`.
