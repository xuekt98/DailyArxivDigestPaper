# Mine Arxiv Daily Digest - 2026-12-03 (AIGC 视觉生成与编辑 Axis, 15 papers)

**Generated**: 2026-12-03 23:00 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-11-27,2026-11-28,2026-11-29,2026-11-30,2026-12-01,2026-12-02 (announced 2026-12-03 01:00 UTC)

**Batch window**: 2026-11-26T19:00:00Z .. 2026-12-02T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: aigc_visual (15 papers, base 15, cap 20)

**Directions**: aigc_generation (12), aigc_editing (0), aigc_rl (3)

**Selection**: 15 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 图像 / 视频 / 3D / 4D 内容的生成与编辑，以及面向视觉生成的 RL / 偏好优化与奖励模型

**Wild-card**: 0 篇 —— aigc_generation 261 篇、aigc_editing 90 篇、aigc_rl 29 篇够格候选都远超本轴 15 个席位，本轴已打满基准 15，没有启用任何补位名额，也没有靠邻接方向凑数。

本轴 15 篇正好打满基准 15，结构是 aigc_generation 12 篇（基准 8）、aigc_editing 0 篇（基准 4）、aigc_rl 3 篇（基准 3）。aigc_generation 超基准 4 个名额，正好等于同轴 aigc_editing 让出的 4 个，满足 dir_over ≤ max(dir_under, axis_surplus)。本轴主线是「先量清楚再优化」：Anchored_Evaluation 重排了 7 个模型的排名，Adaptive_Latent_Clock 把碰撞失败率从 28.1% 压到 4.8%。

---

## AIGC 生成（图像 / 视频 / 3D / 4D） · `aigc_generation` (12 papers)

12 篇分成三条线。评测先行：Anchored_Evaluation 用锚定到留出目标的探针重排了 7 个主体驱动视频模型的排名，常规分与复制增益相关系数 0.91；PhysQ2Q_Bench 把物理一致性拆成 L0 到 L4 五级，深度比误差由 12.5% 校正到 4.6%。时序与物理：Adaptive_Latent_Clock 定位到单个 latent 覆盖 167 到 500 毫秒掩盖了碰撞，把碰撞失败率从 28.1% 压到 4.8%。效率：CHARM 改用 Hilbert 序后吞吐最高提升 19.75 倍，SparkStreamer 让 33B 模型在四张 RTX 5090 上 20 秒 rollout 只要 96.62 秒，EnLA 把 DiT-XL/2 的 FID 做到 18.40。

### 1. Beyond Copy-Paste: How Well Do Subject-Driven Video Models Understand Their Subjects?

**arXiv**: [2611.38456](https://arxiv.org/abs/2611.38456) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, subject-driven, video-evaluation, generalization, benchmark, University of North Carolina at Chapel | **Categories**: cs.AI, cs.CV | **Pages**: 30

**Authors**: Zun Wang; Kenan Deng; Daniel Blackburn; Linlin Lu; Junbang Liang; Yu Lou; Mohit Bansal; Shan Yang

**Affiliation**: University of North Carolina at Chapel Hill; Amazon

**Abstract**

> Subject-driven video generation aims to produce videos that incorporate user-provided reference subjects. Current evaluation uses free generation followed by reference-similarity scoring, which rewards a shortcut: models can score highly by reproducing visible cues from the references while avoiding transformations that would test whether the subject is truly preserved beyond the conditioning input. We design anchored evaluation: controlled settings in which generation is anchored to held-out targets of the same subject. Each probe withholds target content from the model's conditioning, so success requires using the references to infer unseen content, rather than copy-pasting what was given. We instantiate two probes. (1) Viewpoint control specifies target geometry via depth-based warping, leaving occluded regions that the model must complete using subject appearance from the references. (2) Degradation-recovery corrupts held-out videos showing the subject in real-world contexts that differ from the references, then recovers them conditioned on those references; recovery requires cross-context generalization of identity and inference of state dynamics. Both probes need only lightweight changes to the inference loop of flow-matching models, require no retraining, and generalize across architectures. Across seven strong models, rankings shift sharply: VACE-14B ranks first conventionally, but Phantom-14B, ranked last, leads under anchored evaluation. Moreover, conventional scores strongly correlate with the gain from providing ground-truth references (Pearson r = 0.91), suggesting they largely measure copying ability. Human comparisons further show that anchored scores align much better with human judgments than conventional scores. Analysis reveals distinct failure modes: copy-paste models drift at unseen viewpoints, and no model adaptively balances copying and generalization.

**Key findings**

- **Finding**: 传统评测下 VACE-14B 以 0.739 居首、Phantom-14B 以 0.633 垫底，anchored 评测下 Phantom-14B 反居首；常规分数与提供真值参考的增益 Pearson r=0.91、Spearman ρ=0.96。
- **Inference**: 现有主体驱动视频分数主要度量外观复制能力，而不是能否把主体泛化到未见视角与新场景。
- **Recommendation**: 评估主体驱动视频模型时把视角控制与退化恢复两个 anchored probe 纳入必测项，不要只看 CLIP/DINO 参考相似度。

**Key figures**

*Result - Example evaluation samples. Left: Viewpoint control: subject images from held-out reference views and ground-truth video frames showing the target viewpoint trajectory. Right: Degradation–re*

![Beyond Copy-Paste: How Well Do Subject-Driven Video Models Understand Their Subjects? - result](res/2611.38456_result.png)

**Why this ranks #1**: 本轮 aigc_generation 最高分论文：指出自由生成加参考相似度的传统主体驱动视频评测奖励复制粘贴，anchored 评测下 7 个模型排名大改（VACE-14B 常规第一 0.739、Phantom-14B 常规末位 0.633 却居首），且常规分与提供真值参考的增益相关系数达 0.91。

---

### 2. CrossSwitch: Can Video Generators Combine Evidence Split Across Videos?

**arXiv**: [2611.39078](https://arxiv.org/abs/2611.39078) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, cross-video-reasoning, video-generation, shortcut-diagnosis, training-data, New York University | **Categories**: cs.AI, cs.CV | **Pages**: 33

**Authors**: Sara Ghazanfari; Farshad Khorrami; Prashanth Krishnamurthy; Siddharth Garg

**Affiliation**: New York University

**Abstract**

> CrossSwitch tests cross-video reasoning in generation: producing a view whose attributes require evidence split across two input videos. Existing generation benchmarks do not directly test this dependence. In our controlled task, one video reveals two cubes' colored patches, another identifies the acting cube, and the output must show the actor's correct patch. Paired interventions test correspondence through shared positions (layout) or simultaneous observations (synchrony). A two-video adaptation of AnyView learns synchrony late under ordinary training. A diagnostic probe shows that diffusion and flow-matching models copy an incorrect answer planted in the noisy input despite conflicting videos. The task then lets us test answer removal through noisy-input swap, midpoint erasure and recoloring. Combined with Min-SNR, noisy-input swap reaches 80.3% paired accuracy after 10,000 updates on fresh scenes at 256 pixels, versus 58.9% for a learning-rate-tuned baseline. Gains hold at a shared learning rate, where midpoint and recoloring perform similarly with Min-SNR. Longer training narrows the swap's advantage. Two blind raters support the combination, but human checks reveal method-dependent scorer errors. Noisy-input swap also improves a real-video test requiring both inputs. CrossSwitch thus enables measurement and diagnosis of cross-video reasoning in generation; answer removal and loss reweighting speed learning by the automatic score, while copying's causal role remains unresolved.

**Key findings**

- **Finding**: 加 Min-SNR 与 noisy-input swap 后，在 256 像素新场景上 10,000 次更新达到 80.3% 成对准确率，学习率调优基线为 58.9%，swap 的 switch 准确率高出基线 9.9 个百分点。
- **Inference**: 普通训练与流匹配模型会沿噪声输入的捷径复制答案，跨视频对应关系学到得很晚（5,000 次更新时同步率仅 17.8%，延长到 17,000 次才到 60.9%）。
- **Recommendation**: 训练多输入视频生成模型时主动构造 noisy-input swap 这类去答案样本，并检查模型究竟读取两路视频证据还是只读噪声输入。

**Key figures**

*Framework - Cross-video evidence integration and a noisy-input shortcut. Top: Video 1 reveals the cubes’ yellow and cyan patches; Video 2 identifies the actor. The target must show yellow in A and cyan*

![CrossSwitch: Can Video Generators Combine Evidence Split Across Videos? - framework](res/2611.39078_framework.png)

*Result - Scenes and interventions. (a) Synchrony, viewed from above: both inputs show the cubes rounding the wall at the same moments; parking position is independent of departure order. (b) Layout p*

![CrossSwitch: Can Video Generators Combine Evidence Split Across Videos? - result](res/2611.39078_result.png)

**Why this ranks #2**: 方法论最独特的一篇：构造跨视频证据组合任务，并诊断出扩散与流匹配模型会照抄噪声输入里预埋的错误答案；配合 noisy-input swap 后 10,000 次更新达到 80.3% 成对准确率，对比调过学习率的基线只有 58.9%。

---

### 3. The Latent Clock: Predicting and Repairing Collision Failure in Video Generation

**arXiv**: [2611.39271](https://arxiv.org/abs/2611.39271) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, video-tokenizer, collision-failure, physical-consistency, temporal-compression, Xi'an Jiaotong-Liverpool University | **Categories**: cs.CV | **Pages**: 30

**Authors**: Taoran Fu; Ziqian Wang; Haoyang Wu; Huanyao Zhang; Ji Jiang; Jiepeng Zhou; Long Bai; Qinghua Zhao

**Affiliation**: Xi'an Jiaotong-Liverpool University; Beijing Institute of Technology; Huazhong University of Science and Technology; Peking University; The Hong Kong University of Science and Technology (Guangzhou)

**Abstract**

> Latent video generation models apply temporal compression, which encodes each group of consecutive frames into a single latent representation. Wan2.2-TI2V-5B and LTX-Video, two such models, fail to generate an accurate collision in all 224 test cases of a falling ball. To study collision failure, we build LatentClock-Bench, about 120,000 simulated videos of a ball hitting the ground, a wall, or another ball, each with a known collision time, ball speed, and ball size. For our models trained on LatentClock-Bench, collision failure rises with the distance that the ball moves within one group relative to the ball size, a distance that grows with the ball speed and the number of frames per group. Collision failure also varies with where the collision falls within a group and repeats one group later. When existing models encode and decode these videos, up to 58.3% of collisions fail, and 64% of all failed collisions have a wrong speed after the collision. Based on these findings, we propose Adaptive Latent Clock (ALC), which keeps the number of frames per group fixed, concentrates frames around each collision time to shorten this distance, and supervises the speed after the collision in encoder and decoder training. Experiments show that collision failure falls from 28.1% to 4.8% on LatentClock-Bench and from 121 to 30 of 152 videos regenerated by LTX-Video.

**Key findings**

- **Finding**: 现有模型编码解码后最多 58.3% 的碰撞失败，其中 64% 的失败碰撞在碰撞后速度错误；ALC 使 LatentClock-Bench 碰撞失败率由 28.1% 降到 4.8%，LTX-Video 重生成的 152 个视频中失败数由 121 降到 30。
- **Inference**: 碰撞只持续几帧而单个 latent 覆盖 167 到 500 毫秒，帧组内位移距离随球速与每组帧数增长，正是时序压缩掩盖物理事件的根因。
- **Recommendation**: 做视频 tokenizer 与解码器训练时，按事件时刻重新分配帧（例如碰撞附近缩短帧组）并对碰撞后速度加监督，而不是只按固定帧率压缩。

**Key figures**

*Framework - Collision failure in generated videos. Frames form groups, and a generated collision can fail in four ways.*

![The Latent Clock: Predicting and Repairing Collision Failure in Video Generation - framework](res/2611.39271_framework.png)

*Result - Overview of ALC. Frame Timing shortens the groups of frames around each collision, and the generator reads the resulting frame times. Rebound Supervision supervises the speed of the ball aro*

![The Latent Clock: Predicting and Repairing Collision Failure in Video Generation - result](res/2611.39271_result.png)

**Why this ranks #3**: 视频生成时序压缩失效的定量诊断：Wan2.2-TI2V-5B 与 LTX-Video 在 224 个落球用例上全部生不出正确碰撞，作者用约 12 万条 MuJoCo 仿真视频定位到单帧组内位移与球尺寸之比，ALC 把碰撞失败率从 28.1% 压到 4.8%。

---

### 4. EnLA: Enriching Linear Attention for Diffusion Transformers

**arXiv**: [2611.40678](https://arxiv.org/abs/2611.40678) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, linear-attention, diffusion-transformer, efficient-attention, image-generation, BII | **Categories**: cs.CV, cs.LG | **Pages**: 32

**Authors**: Soumya Banerjee; Vinay Kumar Verma; Xiang Cheng; Ricardo Henao; Lawrence Carin

**Affiliation**: BII, A*STAR; Department of Electrical and Computer Engineering, Duke University

**Abstract**

> Diffusion transformers generate high-quality images, but the quadratic cost of softmax attention makes long token sequences expensive. Linear attention removes this cost by summing the key-value outer products of all tokens into one shared state per head, which every query then reads; this uniform aggregation, however, degrades generation quality. We propose EnLA, which enriches the keys and values before they are aggregated. A lightweight spatial mixer network (SMN), built from pointwise and depthwise convolutions, mixes features across attention heads and across neighboring spatial positions, and outputs signed residual corrections to the kernel-transformed keys and to the values. Queries and the key-based normalization are left unchanged, so the operator remains linear in the number of tokens. On ImageNet-1K class-conditional generation, EnLA improves FID over vanilla linear attention, LiT, and softmax attention at every DiT scale from S/2 to XL/2 (e.g., 18.40 vs. 22.03 and 19.68 for linear and softmax attention on DiT-XL/2 without guidance). EnLA also improves FID when finetuning a pretrained SANA text-to-image model on three datasets, and improves ImageNet-1K classification accuracy on DeiT backbones. An analysis of the trained model shows that the key corrections account for most of the change in the attention readout.

**Key findings**

- **Finding**: DiT-S/2 上 FID 由线性注意力的 84.65 与 softmax 的 68.55 降到 61.15，DiT-XL/2 无引导由 22.03 与 19.68 降到 18.40；DeiT-Tiny 与 DeiT-Small 分类 top-1 相对 softmax 提升 2.2 个点。
- **Inference**: 线性注意力把所有 token 的键值外积等权求和造成信号互相干扰，在键值聚合前注入带符号残差修正即可恢复局部与全局混合能力，而算子对 token 数仍然线性。
- **Recommendation**: 需要长序列扩散生成时，可把 softmax 注意力换成带空间混合残差的线性注意力，实测不必牺牲生成质量就能省掉二次复杂度代价。

**Key figures**

*Framework - Effective token-mixing operators on DiT-XL/2 [41] at 256×256 (N=256), block 15, t=500. Left top: row-normalized absolute magnitudes, averaged over the 16 heads, shared color scale. Left bott*

![EnLA: Enriching Linear Attention for Diffusion Transformers - framework](res/2611.40678_framework.png)

*Result - Vanilla linear attention (left) and EnLA (right). In EnLA, a spatial mixer network (SMN) mixes spatial neighborhoods and features across attention heads to produce signed residual updates to*

![EnLA: Enriching Linear Attention for Diffusion Transformers - result](res/2611.40678_result.png)

**Why this ranks #4**: 线性注意力在 DiT 上质量掉得厉害（DiT-S/2 的 FID 从 softmax 的 68.55 升到 84.65），EnLA 在聚合前用空间混合网络给键值打带符号残差修正，DiT-XL/2 无引导 FID 做到 18.40，优于线性注意力的 22.03 与 softmax 的 19.68，且算子对 token 数仍保持线性。

---

### 5. PhysQ2QBench: Trustworthy Evaluation of Physical Consistency in Video Generation from Qualitative to Quantitative

**arXiv**: [2611.40807](https://arxiv.org/abs/2611.40807) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, physical-consistency, video-benchmark, quantitative-eval, world-model, Hong Kong University of Science and | **Categories**: cs.CV | **Pages**: 22

**Authors**: Yakun Cui; Bocheng Zeng; Wangchenhui Wu; Hang Du; Baijia Yu; Tiantian Geng; Chenye Wang; Yuyao Zhang; Sirui Han

**Affiliation**: The Hong Kong University of Science and Technology; Shenlan Lab; Beijing University of Posts and Telecommunications; Zhongguancun Laboratory; University of Electronic Science and Technology of China

**Abstract**

> Video generators serve as world models and supply training data for embodied agents. A falling ball can look convincing even when it accelerates at the wrong rate. When qualitative and quantitative tests use different scenes, it is hard to separate errors in the physics from differences in scene difficulty. PhysQ2QBench tests physical consistency at five levels on the same controlled scenes, from qualitative behavior to numerical agreement. Its 594 inputs support 1,231 evaluation samples across 23 tasks in six physics families, including optics, electromagnetism and thermal physics, with a separate acoustic extension. We validate evaluators on matched examples, checking qualitative judgments against public annotations or simulator states and depth estimates against independent 3D trajectories. We derive dimensionless targets from physical laws without filmed references. Ratios cancel a common image scale, but motion in depth can change that scale across frames. Our depth correction reduces depth-ratio error from 12.5% to 4.6% on motion-capture data. In generated videos, correction changes quantitative scores more on tracks with larger depth excursions. The two proprietary models lead the six open-weight models on all three qualitative levels (mean L0 scores of 3.41 versus 2.53 out of 5). Between-instance scores fall below within-instance scores in 42 of 48 model--family comparisons. For MiniMax-H3 and Seedance 2.5, mean agreement rises from the early to the middle window for each of four laws. Six of the eight curves then decline, including all four for uniform motion and constant acceleration. Objects in the same scene respond more similarly than the law predicts in 77.2% of MiniMax-H3 videos and 73.7% of Seedance 2.5 videos. MiniMax-H3 retains less of the predicted contrast (median 0.168 versus 0.330).

**Key findings**

- **Finding**: 深度校正把动捕数据上的深度比误差从 12.5% 降到 4.6%；两个闭源模型在三个定性层级上均分 3.41（满分 5），6 个开源权重模型只有 2.53。
- **Inference**: 跨实例定量分数在 48 组模型与物理族比较中有 42 组低于实例内分数，说明生成器连同一场景内不同物体之间的物理关系都难以保持。
- **Recommendation**: 评估视频生成的物理能力时按 L0 到 L4 分层，并在同一批受控场景上同时做定性与定量测试，避免把场景难度差异误判为物理错误。

**Key figures**

*Framework - PhysQ2QBench tests whether the expected event occurs (L0), whether responses to interventions (L1) and relations between instances (L2) follow qualitative predictions, and whether measuremen*

![PhysQ2QBench: Trustworthy Evaluation of Physical Consistency in Video Generation from Qualitative to Quantitative - framework](res/2611.40807_framework.png)

*Result - Free fall illustrates the five criteria in Appendix Table 5. L1 shows the initial frames of two matched trials. All other panels use clip T01 reference P4. Time is measured from release. The*

![PhysQ2QBench: Trustworthy Evaluation of Physical Consistency in Video Generation from Qualitative to Quantitative - result](res/2611.40807_result.png)

**Why this ranks #5**: 视频生成物理一致性的分层评测基准：594 个输入支撑 1,231 个评测样本，覆盖 23 个任务与 6 个物理族，L0 到 L4 五级从定性走到定量；深度比误差经校正从 12.5% 降到 4.6%，两个闭源模型 L0 均分 3.41，明显高于 6 个开源权重模型的 2.53。

---

### 6. LiveSeed: Attention Entropy Knows Which Seeds to Keep

**arXiv**: [2612.00114](https://arxiv.org/abs/2612.00114) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, attention-entropy, seed-selection, inference-efficiency, text-to-image, SketchX | **Categories**: cs.CV | **Pages**: 29

**Authors**: Alex J. McDermott; Silpa Vadakkeeveetil Sreelatha; Anjan Dutta; Yi-Zhe Song

**Affiliation**: SketchX; People-Centred AI, University of Surrey

**Abstract**

> Picking the best of several seeds is the simplest way to spend more compute on a text-to-image diffusion model, but also wasteful: every candidate is completed, then judged by an evaluator. Early-pruning methods still need a judge: a reward model on decoded previews, a trained probe, or subject tokens extracted by a language model. We show that the generator already carries its own quality signal. The entropy of its self-attention (U-Nets, Hunyuan-DiT) or joint attention (MMDiTs), read during the first denoising steps, predicts how people will rate the finished image. On 800 expert-rated images, it correlates with image quality at Spearman 0.40 and 0.38 (SDXL, SD3.5-Medium), above seven tested post-hoc evaluators (<= 0.23), without decoding, auxiliary networks, or prompt annotation. LiveSeed turns this reading into a live selector: the N seeds of a prompt run as one batch, are scored at one or two early exits, and only the survivors are completed. Two findings shape the design: seed ranking requires within-prompt calibration rather than cross-prompt rating prediction, and the signal reflects emerging layout coherence rather than object presence. Under ABSS's protocol, with competing methods rerun on identical seeds across six backbones, LiveSeed-Max outperforms ABSS in 42 of 54 held-out comparisons and is never significantly worse. Selecting one of ten seeds costs 1.4-2.2x the time of one image, versus 10-14x for completing and scoring all ten. A crowd study of 28,800 ratings and 3,003 expert-ranked prompts further supports improved human preference.

**Key findings**

- **Finding**: 在 800 张专家评分图上注意力熵与画质 Spearman 相关 0.40（SDXL）与 0.38（SD3.5-Medium），高于 7 个事后评测器的 0.23 以内；读到第 12 步可升到 0.46 与 0.41。
- **Inference**: 早期去噪步骤里的注意力熵已经编码了正在成型的版面连贯性，生成器自身就带着质量信号，不必再解码出图或外挂评判网络。
- **Recommendation**: 做推理时扩展时用早期注意力熵做批内种子筛选与早停，把十选一的总开销从 10 到 14 倍单图时间压到 1.4 到 2.2 倍。

**Key figures**

*Framework - LiveSeed overview. Candidate seeds are denoised jointly and ranked using early attention entropy. Weaker seeds are pruned at early exits, while only the survivors are completed and decoded,*

![LiveSeed: Attention Entropy Knows Which Seeds to Keep - framework](res/2612.00114_framework.png)

**Why this ranks #6**: 把多种子择优的成本降下来：直接读生成器自身自注意力与联合注意力的熵，在 800 张专家评分图上与画质相关系数达 0.40（SDXL）和 0.38（SD3.5-Medium），高于 7 个事后评测器的 0.23 以内水平；十个种子里选一个只需 1.4 到 2.2 倍单图时间而非 10 到 14 倍。

---

### 7. Video-PiD: One-Step High Resolution Streaming Pixel Diffusion Renderer for Video World Models

**arXiv**: [2612.01206](https://arxiv.org/abs/2612.01206) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, pixel-space-rendering, video-world-model, one-step-diffusion, streaming, University of Science and Technology of | **Categories**: cs.CV | **Pages**: 10

**Authors**: Xijun Wang; Yizhen Zhang; Zanwei Zhou; Yuchi Xu; Liangyu Yuan; Yicheng Ji; Wenbo Su; Xin Li; Zhibo Chen; Bo Zheng

**Affiliation**: University of Science and Technology of China; Alibaba Group; Shanghai Jiao Tong University; Zhejiang University

**Abstract**

> Interactive video world models require high-fidelity, temporally coherent visual feedback under tight latency constraints, yet low-resolution latents and accelerated sampling degrade visual quality. Standard backends decode latents with a native VAE before applying separate video refinement, incurring sequential overhead. We present Video-PiD, a streaming pixel-space diffusion renderer that directly maps generative latents to high-resolution, temporally coherent video in one forward pass per chunk, unifying decoding, upsampling, and detail synthesis. A visual transformer organizes spatiotemporal context while a parallel causal pixel branch synthesizes fine detail, using block-causal attention and bounded state for continuous output. Lightweight conditioning interfaces allow this shared renderer to support diverse upstream generators with different latent representations. To build this rendering prior from scratch without pretrained video backbones, we use a perturbation-conditioned progressive curriculum across spatial, temporal, and multi-resolution stages. We then adapt this prior to generated output distributions using generated inputs paired with enhanced pseudo-HQ targets, mitigating synthesis blur, visual hallucinations, and autoregressive flicker. Finally, spatial and temporal adversarial post-training enables one-step rendering with fine visual detail and temporal coherence. At 2560 x 1440 on GenRender-300, Video-PiD improves all four perceptual quality metrics across five video generators while achieving a 2.06-2.09x speedup and reducing peak GPU memory by 8.1-11.2% over native VAE decoding followed by FlashVSR Plus Turbo.

**Key findings**

- **Finding**: 在 2560×1440 的 GenRender-300 上，Video-PiD 相对原生 VAE 解码接 FlashVSR Plus Turbo 提速 2.06 到 2.09 倍、峰值 GPU 显存降低 8.1% 到 11.2%，并在五个生成器上取得 1.9 到 3.4 分 MUSIQ 增益。
- **Inference**: 顺序执行 VAE 解码与视频超分会把两段开销叠加，单次前向的像素空间扩散渲染可以同时承担解码、放大与细节合成。
- **Recommendation**: 要把世界模型输出推到 2K 交互渲染时，可用可接不同上游潜空间的流式像素扩散渲染器替换 VAE 解码加独立超分的两段式后端。

**Key figures**

*Framework - High-resolution video rendering from generative latents. (a) Sampled frames illustrate natural outdoor and interactive-world scenes. (b) Video-PiD integrates latent decoding, upsampling, and*

![Video-PiD: One-Step High Resolution Streaming Pixel Diffusion Renderer for Video World Models - framework](res/2612.01206_framework.png)

*Result - Video-PiD velocity prediction network. A latent-specific causal interface produces conditioning features for a shared Visual DiT and causal convolutional U-Net. The two branches fuse spatiot*

![Video-PiD: One-Step High Resolution Streaming Pixel Diffusion Renderer for Video World Models - result](res/2612.01206_result.png)

**Why this ranks #7**: 视频世界模型的高分辨率渲染后端：把解码、上采样与细节合成统一成每个 chunk 一次前向的像素空间扩散渲染，2560×1440 下四项感知指标全面提升，五个生成器上 MUSIQ 提升 1.9 到 3.4 分，相对原生 VAE 加 FlashVSR Plus Turbo 提速 2.06 到 2.09 倍、峰值显存降 8.1% 到 11.2%。

---

### 8. Vistral: Streaming Egocentric Video Generation Grounded in Exocentric 3D

**arXiv**: [2612.03175](https://arxiv.org/abs/2612.03175) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, egocentric-video, 3d-grounding, autoregressive-generation, scene-consistency, Eindhoven University of Technology | **Categories**: cs.AI, cs.CV | **Pages**: 11

**Authors**: Yunyi Chen; Yang Gao; Wuyang Li; Yu-Cheng Chou; Xingrui Wang; Jiahao Wang; Jinghao Zheng; Shengze Jiang; Alexandre Alahi

**Affiliation**: Eindhoven University of Technology; EPFL; Johns Hopkins University

**Abstract**

> Video generation models often synthesize visually plausible yet scene-inconsistent content, hallucinating unobserved regions from learned priors. Over long autoregressive roll-outs, these hallucinations compound and cause the generated video to drift away from the actual environment. A simultaneous third-person exocentric video provides an independent observation of the physical scene that can ground first-person egocentric generation in reality. However, bridging the extreme viewpoint gap between third- and first-person cameras while maintaining this grounding over long horizons remains challenging. We present Vistral, a reality-grounded streaming exo-to-ego video generator. Given an initial egocentric frame and a target camera trajectory, Vistral lifts the exocentric video into a cached 3D point cloud once and renders it into each target egocentric view chunk by chunk. These rendered observations are injected into the history pathway of a frozen autoregressive video diffusion model at the temporal positions of the frames being denoised. Because every chunk is re-rendered directly from the observed 3D scene rather than prior generated frames, the grounding signal does not depend on the generated history, reducing long-horizon drift. On Ego-Exo4D, Vistral achieves the best image fidelity (PSNR, SSIM, LPIPS and CLIP-I) on both seen and unseen clips. Over 30-second roll-outs, it reduces FID by 32.4% (from 102.3 to 69.2) relative to autoregressive EgoX and depth error by 31% relative to the strongest baseline, and, compared with the same Helios backbone without exocentric input, it reduces FID by 21% and 3D point-tracking error by 53%. With the exocentric geometry cached, it generates a 30-second clip in 1.7 minutes on a single H100 GPU.

**Key findings**

- **Finding**: Ego-Exo4D 上 30 秒 rollout 的 FID 由 102.3 降到 69.2（降 32.4%），深度误差相对最强基线降 31%；与同样 Helios 骨干但不含第三人称输入相比，FID 低 21%、3D 点跟踪误差低 53%。
- **Inference**: 每个 chunk 都从观测到的 3D 场景重渲染再锚定，grounding 不依赖已生成的历史，因此幻觉不会在长时序自回归里累积漂移。
- **Recommendation**: 做长时序第一视角生成时用一次构建、逐帧对齐的第三人称 3D 缓存替代把生成过的帧当记忆的做法，可显著降低场景漂移。

**Key figures**

*Framework - Vistral keeps content outside the first egocentric frame consistent with the real scene. Left: the static exocentric view. Right: 30-second egocentric roll-outs from the first egocentric fra*

![Vistral: Streaming Egocentric Video Generation Grounded in Exocentric 3D - framework](res/2612.03175_framework.png)

*Result - Overview of Vistral. (a) A 30-second video is generated chunk by chunk; each chunk continues from the egocentric history (yellow) and is re-anchored from a 3D cache built once per video (pur*

![Vistral: Streaming Egocentric Video Generation Grounded in Exocentric 3D - result](res/2612.03175_result.png)

**Why this ranks #8**: 把同时拍摄的第三人称视频一次性抬成缓存点云，再逐 chunk 重渲染注入冻结的 Helios 自回归扩散历史，30 秒 rollout 的 FID 相对自回归 EgoX 从 102.3 降到 69.2（降 32.4%），深度误差降 31%，同骨干接入第三人称几何还可把 3D 点跟踪误差压低 53%。

---

### 9. CHARM: Compressible Hilbert Order Autoregressive Model for Image Generation

**arXiv**: [2612.03308](https://arxiv.org/abs/2612.03308) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, autoregressive-image-generation, hilbert-order, kv-cache-compression, throughput, Peking University | **Categories**: cs.CV | **Pages**: 20

**Authors**: Enhan Zhao; Jingxing Gao; Sen Ye; Yuanrui Zhang; Wei Wu; Di He

**Affiliation**: Peking University; Ant International, Ant Group

**Abstract**

> In this paper, we present CHARM, a Compressible Hilbert Order AutoRegressive Model that jointly considers spatial locality and inference efficiency in generation-order design. CHARM adopts the Hilbert order, a recursively constructed traversal that keeps contiguous intervals in the generation sequence spatially concentrated. By introducing the notion of $β$-Hölder locality, we prove that the Hilbert order achieves the optimal exponent $β=1/2$, which in turn guarantees high local-context coverage. In contrast, raster and diagonal zigzag orders admit only the trivial exponent $β=0$, leaving their worst-case local-context coverage without any non-trivial guarantee. We further show that the Hilbert order naturally induces meaningful spatial blocks for compression. To show this, we introduce a power-of-four partition for any sequence whose intervals always correspond to square regions at multiple scales under Hilbert order. Using learned summary tokens to represent each such region with a single KV cache entry, CHARM reduces the attention computation to $\mathcal{O}(n^2\log n)$ and KV cache space to $\mathcal{O}(\log n)$. On class-conditional ImageNet generation, our recursively compressed 1.5B model achieves 1.64 FID at 256 resolution and 1.87 FID at 512 resolution. Across model scales and resolutions, CHARM improves throughput by up to $19.75\times$ over matched uncompressed baselines, achieving a favorable balance between generation quality and efficiency. Additional experiments show that the same design extends to continuous-latent autoregression.

**Key findings**

- **Finding**: 1.5B 未压缩模型在 ImageNet 256 与 512 上 FID 为 1.56 与 1.78，递归压缩后为 1.64 与 1.87，吞吐提升 5.37 到 19.75 倍；注意力计算由 O(n4) 降到 O(n2 log n)，KV 缓存降到 O(log n)。
- **Inference**: Hilbert 序的 β=1/2 局部性指数保证相邻区间在空间上连续，等宽区间因此天然对应多尺度方形区域，可用一个摘要 token 表示整个区域。
- **Recommendation**: 做并行自回归图像生成时优先选 Hilbert 序这类空间连续的遍历顺序，并配合区域级摘要 token 压缩 KV 缓存，而不是沿用 raster 顺序。

**Key figures**

*Framework - Generation quality versus through- put for L- and H-scale discrete-token models on ImageNet-256. Lower FID is placed farther to the right, throughput is shown on a logarithmic scale, and cir*

![CHARM: Compressible Hilbert Order Autoregressive Model for Image Generation - framework](res/2612.03308_framework.png)

**Why this ranks #9**: 从生成顺序入手做效率：证明 Hilbert 序的 β-Hölder 局部性指数最优为 1/2，而 raster 与对角 zigzag 只有平凡的 0；据此用学习到的摘要 token 把方形区域压成单个 KV 条目，1.5B 模型在 ImageNet 256 与 512 上 FID 为 1.64 与 1.87，吞吐最高提升 19.75 倍。

---

### 10. GeoDYN: 4D Geometry-Grounded Video Diffusion for Dynamic View Synthesis

**arXiv**: [2612.03356](https://arxiv.org/abs/2612.03356) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, 4d-gaussian, feature-transport, dynamic-view-synthesis, geometry-prior, KAIST | **Categories**: cs.CV | **Pages**: 36

**Authors**: Minjun Kang; Inkyu Shin; Myungchul Kim; Seungho Han; In So Kweon; Kuk-Jin Yoon

**Affiliation**: KAIST; Luma AI; Hanyang University

**Abstract**

> Dynamic novel view synthesis requires both geometric consistency with the observed video and the ability to synthesize unobserved regions. Existing geometry-conditioned generative methods render a reconstructed 4D prior into the target view and encode the resulting incomplete view as a condition, so its holes and rendering artifacts spread into the latent features of the video diffusion backbone. We therefore argue that how the prior is delivered can matter as much as backbone scale, and introduce GeoDYN, which uses a 4D Gaussian prior to transport source-video features, rather than rendered appearance, to target cameras and scene times at multiple DiT blocks of the backbone. Each GeoDYN block refines the transported features and fuses them adaptively, reducing geometry guidance in weak-prior regions, where the geometry prior covers little of the target view. With the same 1.3B backbone, geometry prior, and training datasets, GeoDYN reduces LPIPS by 34% and FID by 48% relative to a pixel-rendering baseline on the Cam$\times$Time benchmark, with a weak-prior PSNR gain more than twice the strong-prior gain (2.7 versus 1.2 dB). With a 14B backbone and 3.4$\times$ less training data than a 14B pixel-rendering baseline, GeoDYN achieves the lowest FID on two monocular benchmarks and outperforms that baseline in fidelity across spatial and temporal control.

**Key findings**

- **Finding**: 同为 1.3B 骨干、同一几何先验与训练集时，GeoDYN 在 Cam×Time 上把 LPIPS 降低 34%、FID 降低 48%；弱先验区 PSNR 增益 2.7 dB，明显高于强先验区的 1.2 dB。
- **Inference**: 把几何先验渲染成像素再当条件，会让空洞与渲染伪影扩散进视频扩散骨干的潜特征；改为经 4D 高斯搬运特征并在弱先验区自适应减弱引导即可避免。
- **Recommendation**: 做几何条件化的视频生成时优先传递特征而非渲染像素，并在几何先验覆盖不足的区域按融合强度自适应降低几何权重。

**Key figures**

*Framework - Pixel rendering versus feature transport. Top: Previous methods [41, 50, 67] condition video diffusion on rendered appearance from the geometry prior. GeoDYN instead transports source-video*

![GeoDYN: 4D Geometry-Grounded Video Diffusion for Dynamic View Synthesis - framework](res/2612.03356_framework.png)

*Result - Robustness in weak-prior regions. We evaluate on Cam×Time [27]. Weak-prior regions are target pixels where the accumulated alpha of the WorldMirror [44] prior is below η = 0.1, and the rest*

![GeoDYN: 4D Geometry-Grounded Video Diffusion for Dynamic View Synthesis - result](res/2612.03356_result.png)

**Why this ranks #10**: 论证几何先验的投递方式和骨干规模同样重要：GeoDYN 用 4D 高斯传输源视频特征而非渲染外观，1.3B 骨干在 Cam×Time 上相对像素渲染基线 LPIPS 降 34%、FID 降 48%，弱先验区 PSNR 增益 2.7 dB 是强先验区 1.2 dB 的两倍多；14B 版本还少用 3.4 倍训练数据。

---

### 11. SparkStreamer: A unified acceleration framework for streaming audio-visual generation

**arXiv**: [2612.04263](https://arxiv.org/abs/2612.04263) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, streaming-generation, quantization, sparse-attention, consumer-gpu, Peking University | **Categories**: cs.CV | **Pages**: 20

**Authors**: Yuxi Liu; Zhengyang Huang; Haiming Sun; Shikun Ruan; Tengxu Sun; Tianle Liu; Baole Ai; Ang Wang; Haoyu Li; Jiamang Wang; Lin Qu; Yixiang Cai

**Affiliation**: Peking University, Melon Group; Alibaba Group

**Abstract**

> MiniMax-H3, a 33B diffusion model, generates video with stereo sound at a quality smaller models cannot match, but it renders whole clips offline, and its weights do not fit on a consumer card. SparkStreamer is a unified acceleration framework for streaming audio-visual generation: it turns the frozen H3 into a model that generates video and stereo sound chunk by chunk (0.7 s of 24 fps video per 5-latent chunk, 4 denoising steps), from text, a first frame and a camera trajectory, for 20 s video generation. Sparse attention and MXFP8 quantization enter the pipeline as training stages, each placed where streaming makes it learnable, so the released model is the accelerated model. A 20 s rollout generates 22.0x faster than native H3 on four H200 GPUs (33.0 s DiT, 14.6 fps); on four consumer RTX 5090 GPUs without NVLink, a 20 s rollout of the Stage-5 model finishes end to end in 96.62 s (23.3x faster than 50-step native H3 at 2,250 s) with constant per-chunk latency, and a single RTX 5090 runs this full 33B audio-visual model, finishing a 6.6 s request in 126.7 s within 29.1 GiB.

**Key findings**

- **Finding**: 20 秒 rollout 在四张 H200 上比原生 H3 快 22.0 倍（DiT 33.0 秒、14.6 fps）；四张无 NVLink 的 RTX 5090 上 Stage-5 模型端到端 96.62 秒，比 50 步原生 H3 的 2250 秒快 23.3 倍。
- **Inference**: 稀疏注意力与 MXFP8 量化作为训练阶段被放到流式才学得动的位置，释放的权重显存让 BF16 占用 66 GB 的 33B 权重能落到单张 32 GB 卡上跑完 6.6 秒请求。
- **Recommendation**: 要让大模型视频生成实时跑在消费级卡上，把量化与稀疏化做成训练阶段而非事后压缩，并按流式窗口构造数据（本文 56k 片段中 15,908 条通过严格几何筛选）。

**Key figures**

*Framework - SparkStreamer, a unified acceleration framework for streaming audio-visual generation. Two 20 s rollouts (481 frames) streamed chunk by chunk with stereo sound, shown at 0, 4, 8, 12, 16 and 2*

![SparkStreamer: A unified acceleration framework for streaming audio-visual generation - framework](res/2612.04263_framework.png)

*Result - The training pipeline. Seven stages run in order, each initializing the next, and fall into three groups—streaming, making each chunk cheap, and rollout training—matching Sections 3.1–3.5; qu*

![SparkStreamer: A unified acceleration framework for streaming audio-visual generation - result](res/2612.04263_result.png)

**Why this ranks #11**: 把 33B 的 MiniMax-H3 塞进消费级卡并流式出带立体声的视频：七阶段训练把稀疏注意力与 MXFP8 量化按流式才学得动的位置插入，四张 RTX 5090 上 20 秒 rollout 端到端 96.62 秒（比 50 步原生 H3 的 2250 秒快 23.3 倍），单卡 6.6 秒请求在 29.1 GiB 内 126.7 秒完成。

---

### 12. Native Autoregressive Few-step Video Diffusion Model

**arXiv**: [2612.04334](https://arxiv.org/abs/2612.04334) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, autoregressive-video, few-step-distillation, kv-cache, video-generation, HKU MMlab | **Categories**: cs.CV | **Pages**: 24

**Authors**: Haoyu Wu; Weiyang Jin; Sijin Chen; Jun-hao Zhuang; Yaowei Li; Zihan Su; Songchun Zhang; Yuming Li; Zeyue Xue; Xihui Liu

**Affiliation**: HKU MMlab; Joy Future Academy, JD

**Abstract**

> We study whether we can train a native autoregressive video generation model without bidirectional pretraining. Video is a causal visual representation for temporal evolution, yet the common practice of training autoregressive video generators starts from a bidirectional pretrained model, requiring an additional ODE-init stage to bridge the gap between bidirectional and AR models, yielding suboptimal performance. Our method introduces (1) multi-step autoregressive video pretraining with an independent KV writer and Decoupled Muon optimizer for faster convergence and better performance; and (2) Causal Score Distillation (CSD) that removes the need for a bidirectional score model in few-step distillation. For image-to-video generation on UCF-101, our NAR consistently outperforms the bidirectional model by 21.5% and bidirectional-teacher-forcing training by 24.2% in FVD. Evaluated on VBench text-to-video generation, our NAR outperforms Wan2.1-1.3B and MAGI-1-4.5B, and is comparable to Causal Forcing. To the best of our knowledge, we present the first complete native autoregressive video pipeline from pretraining to few-step distillation, achieving high-quality, few-step video generators.

**Key findings**

- **Finding**: UCF-101 图像到视频上 FVD 相对双向模型低 21.5%、相对双向教师强制训练低 24.2%；VBench 上 2B 多步模型总分 84.70，高于 Wan2.1-1.3B 的 83.37 与 MAGI-1-4.5B 的 78.88。
- **Inference**: 双向预训练与 AR 训练之间存在梯度尺度与冲突问题，独立 KV 写入器加 Decoupled Muon 归一化让多步 AR 从零训练直接收敛，不再需要 ODE 初始化桥接。
- **Recommendation**: 想摆脱双向预训练与 ODE 初始化时，可直接做多步自回归预训练，并把少步蒸馏改为因果 score 蒸馏以摆脱双向教师模型。

**Key figures**

*Framework - Autoregressive video modeling analysis and Native Autoregressive (NAR) text-to-video evaluation. (a) In unseen start-point interpolation, autoregressive modeling preserves scene structure a*

![Native Autoregressive Few-step Video Diffusion Model - framework](res/2612.04334_framework.png)

*Result - Comparison of prior pipelines and our Native Autoregressive (NAR). (a) Prior pipelines [40, 122] adapt a bidirectional model through teacher forcing, ODE initialization, and DMD with a bidi*

![Native Autoregressive Few-step Video Diffusion Model - result](res/2612.04334_result.png)

**Why this ranks #12**: 给出不依赖双向预训练的原生自回归视频流程：多步 AR 预训练用独立 KV 写入器与 Decoupled Muon 解决梯度冲突，再用 Causal Score Distillation 去掉蒸馏对双向 score 模型的依赖，UCF-101 上 FVD 相对双向模型低 21.5%、相对双向教师强制低 24.2%，VBench 上 2B 多步模型总分 84.70。

---

## 面向视觉生成的 RL 与奖励模型 · `aigc_rl` (3 papers)

3 篇都在改「奖励从哪来、怎么用」。Latent_Critic_Latent_Bridge 让冻结 critic 直接读噪声潜变量打分，442,708 条偏好对训 12K 步、8 卡跑 8 小时，噪声 0.8 时 HPSv3 偏好准确率从 73.39% 掉到 51.44% 而它仍保 66.83%，后训练提速 1.36 倍。CohereWorld 用跨动作与闭环三级奖励做长时序一致性后训练，381 帧下动作准确率从 33.84% 升到 47.80%。DiffusionPOND 只靠黑盒奖励做正负分布匹配，少步模型在 NFE=4 时 7 项指标中 6 项领先少步基线。

### 13. Reusable Latent Reward Interfaces for Diffusion Alignment

**arXiv**: [2612.02052](https://arxiv.org/abs/2612.02052) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_rl` | **Tags**: AIGC-visual, latent-reward, reward-model, diffusion-alignment, best-of-n, Beijing University of Posts and | **Categories**: cs.CV, cs.LG | **Pages**: 15

**Authors**: Yuwei Zhang; Chubin Chen; Hao Chen; Zongyan Zhang; Yonggang Qi

**Affiliation**: Beijing University of Posts and Telecommunications; Tsinghua University; Peking University

**Abstract**

> Reward-based alignment has become a key technique for improving diffusion and flow models. Existing reward models, however, operate on decoded images and recent latent reward models remain tightly coupled to specific generators, requiring repeated large-scale preference training for each diffusion architecture. Consequently, latent reward evaluation has yet to become a reusable infrastructure for alignment. In this work, we target a reusable latent reward interface consisting of LATENT CRITIC and LATENT BRIDGE. LATENT CRITIC predicts human preference directly from noisy diffusion latents using features extracted from a frozen diffusion backbone, enabling decoding-free reward evaluation at arbitrary noise levels with a single forward pass. LATENT BRIDGE further aligns heterogeneous latent spaces to a shared canonical representation without additional preference annotations or retraining of the critic. Together, they amortize the cost of latent reward modeling across both architectures and alignment pipelines, replacing repeated large-scale preference training with inexpensive annotation-free latent adaptation. Experiments on multiple diffusion backbones demonstrate that the proposed framework enables a single frozen critic to be reused across heterogeneous generators for both post-training and inference-time alignment, while achieving up to 1.36 times faster post-training and 1.77 times faster inference without sacrificing alignment quality.

**Key findings**

- **Finding**: critic 在 442,708 条 HPDv3 偏好对上训练 12K 步、8 卡跑 8 小时，而 HPSv3 报告需 48 卡数天；噪声 0.8 时 HPSv3 偏好准确率从 73.39% 掉到 51.44%、PickScore 从 66.19% 掉到 49.80%，Latent Critic 仍保持 66.83%。
- **Inference**: 解码后的奖励模型在扩散轨迹的高噪声段会失效，潜空间 critic 读的是生成器内部特征，所以能在任意噪声级给出稳定反馈。
- **Recommendation**: 做扩散对齐时优先用潜空间奖励接口，它免去逐生成器重训偏好模型，还能让筛选在早期去噪步就开始。

**Key figures**

*Framework - Overview of our reusable cross-model latent reward framework. Top: Cross-model latent reward evaluation. A noisy latent produced by an arbitrary generator is mapped into the canonical latent*

![Reusable Latent Reward Interfaces for Diffusion Alignment - framework](res/2612.02052_framework.png)

*Result - Qualitative results. For each prompt (left), we compare Aesthetic-, HPSv3-, and our reward-guided SD3.5M test-time alignment. Ours improves prompt adher- ence and reduces artifacts; adding o*

![Reusable Latent Reward Interfaces for Diffusion Alignment - result](res/2612.02052_result.png)

**Why this ranks #13**: 把潜空间奖励模型做成可复用基础设施：一个冻结 critic 在任意噪声级直接读噪声潜变量打分，配 Latent Bridge 把异构潜空间对齐到共享规范表示，无需再为每个生成器重做大规模偏好训练；后训练提速 1.36 倍，Best-of-N 推理提速 1.44 到 1.77 倍。

---

### 14. CohereWorld: Reinforcing Spatial and Long-Horizon Consistency in Interactive World Models

**arXiv**: [2612.02452](https://arxiv.org/abs/2612.02452) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_rl` | **Tags**: AIGC-visual, rl-post-training, consistency-reward, world-model, long-horizon, Tsinghua University | **Categories**: cs.CV | **Pages**: 25

**Authors**: Junyuan Xiao; Yawen Shao; Siyu Ren; Xin Zhou; Jingqi Tian; Cheng Chen; Kepan Nan; Chen Zhao; Zhennan Chen; Zhehan Kan; Yanlin Liu; FengJiao Chen

**Affiliation**: Tsinghua University; University of Science and Technology of China; Meituan; Huazhong University of Science and Technology; Nanjing University

**Abstract**

> Interactive video world models often struggle to preserve scene identity and geometry across viewpoint changes and extended exploration. We present CohereWorld, a reinforcement learning post-training framework that introduces two complementary rewards for spatial and long-horizon consistency. The Cross-Action Branch Consistency Reward aligns jointly visible scene content across noise-matched action branches from a shared history, while the Long-Horizon Loop Consistency Reward evaluates scene recovery at pose-matched revisits along closed camera trajectories. Both rewards combine semantic and geometric feedback, with cross-action supervision additionally anchoring information preservation to the last history observation. Together with action-following and visual-quality feedback, they form a three-level reward framework. Stagewise reward training progresses from action-and-quality warm-up to cross-action training and then loop training, with no reward evaluation or optimization at inference. We further introduce CohereBench and the accompanying CohereData to support consistency training and evaluate cross-action scene preservation and single- and repeated-loop consistency over short, medium, and long horizons. Experiments demonstrate leading cross-action and loop consistency on CohereBench and improved subject and background consistency on VBench. Systematic ablations validate the benefits of our consistency rewards and stagewise training.

**Key findings**

- **Finding**: 相对 WorldCompass，381 帧下跨周期相位一致性从 0.9027 升到 0.9199、动作准确率从 33.84% 升到 47.80%，几何一致性从 0.7111 升到 0.7299；VBench 主体一致性增益从 125 帧的 0.007 扩到 381 帧的 0.017。
- **Inference**: 一致性需要同时约束同一历史下的不同动作分支与闭环轨迹上的回到原点，两者互不替代，分阶段训练把终点一致性从联合训练的 0.8771 提到 0.9199。
- **Recommendation**: 训练可交互视频世界模型时先用动作与画质奖励预热，再依次加跨动作与闭环奖励，并在 125、253、381 帧三档时长上分别评测一致性。

**Key figures**

*Framework - Overview of CohereWorld. Cross-action branches share a history whose last observation serves as the local anchor, while loop rollouts follow closed camera trajectories. Three-level rewards c*

![CohereWorld: Reinforcing Spatial and Long-Horizon Consistency in Interactive World Models - framework](res/2612.02452_framework.png)

*Result - CohereBench evaluation protocol. Each row pairs a benchmark task with its metrics. The right panel summarizes the rollout lengths and fixed-horizon settings.*

![CohereWorld: Reinforcing Spatial and Long-Horizon Consistency in Interactive World Models - result](res/2612.02452_result.png)

**Why this ranks #14**: 交互式世界模型空间与长时序一致性的 RL 后训练：跨动作分支一致性奖励加上闭环轨迹长时程一致性奖励，配 CohereBench 在 125、253、381 帧三档时长上评测，381 帧时跨周期相位一致性从 0.9027 升到 0.9199、动作准确率从 33.84% 升到 47.80%。

---

### 15. DiffusionPOND: Scalable and Online Reinforcement Learning for Few-step Diffusion Models

**arXiv**: [2612.03900](https://arxiv.org/abs/2612.03900) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_rl` | **Tags**: AIGC-visual, online-rl, few-step-diffusion, distribution-matching, video-rl, Zhejiang University | **Categories**: cs.AI, cs.CV, cs.LG | **Pages**: 49

**Authors**: Zhenglin Cheng; Peng Sun; Jun Xie; Jiacheng Liu; Jiaming Liu; Jiaqi Wang; Tao Lin

**Affiliation**: Zhejiang University; SII; Westlake University; Tencent; MBZUAI

**Abstract**

> Reinforcement learning (RL) directly on few-step generators reduces rollout cost and avoids the reward degradation incurred when multi-step RL is followed by distillation. However, existing few-step RL methods still rely on pretrained teachers, composite training objectives, reward gradients or learned proxies, or explicit policy likelihoods. To eliminate these dependencies, we introduce DiffusionPOND, an online RL framework for few-step generators based solely on distribution matching over rollouts from the evolving policy. Using black-box rewards, DiffusionPOND ranks rollouts into positive and negative distributions and matches a mixture of the online and negative distributions to the positive target, pulling the generator toward high-reward outputs while pushing it away from low-reward ones. In text-to-image RL at four function evaluations (NFE = 4) on SD3.5-M-Turbo, DiffusionPOND leads few-step baselines on six of seven metrics and ranks among the top two methods on five of seven metrics against 40-step RL baselines. In text-to-video RL at NFE = 4 on Wan2.1, DiffusionPOND outperforms both multi-step and few-step baselines at 1.3B with a VBench score of 84.25, and scales to 14B to improve Gemini-judged test-set video quality by 20.1% over the four-step initialization and 10.9% over the 50-step base model. Scaling further to 33B MiniMax-H3 for joint audio-video RL at NFE = 6, DiffusionPOND effectively reinforces the Pika initialization and achieves competitive performance among open-source few-step H3 models. Beyond bidirectional generators, DiffusionPOND also directly reinforces autoregressive video models, providing a simple and scalable RL framework across few-step generative paradigms. Project page: https://zhenglin-cheng.com/diffusion_pond

**Key findings**

- **Finding**: SD3.5-M-Turbo 在 NFE=4 时 DiffusionPOND 在 7 项指标中 6 项领先少步基线、5 项位列多步基线前二，每轮 rollout 候选数比多步 RL 基线均值少 66.4%；Wan2.1-T2V-1.3B 上 VBench 总分 84.25 且只用了 764 GPU 小时。
- **Inference**: 直接对少步生成器做 RL 既省掉多步 RL 后再蒸馏带来的奖励压缩（蒸馏使 PickScore 降 3.6%、ImageReward 降 9.1%，直接强化则分别提升 7.0% 与 156%），也避免了蒸馏所需的教师与梯度。
- **Recommendation**: 做少步生成的强化学习时优先用正负分布匹配这一无教师方案；注意 GenEval 这类离散奖励有 62.7% 的候选对打平，需要连续奖励或打平随机采样来保证信号。

**Key figures**

*Framework - An interesting meme to il- lustrate DiffusionPOND.*

![DiffusionPOND: Scalable and Online Reinforcement Learning for Few-step Diffusion Models - framework](res/2612.03900_framework.png)

*Result - DiffusionPOND: positive–negative distribution matching. Black-box rewards score evolving EMA rollouts into positive and negative distributions, and score critics match the online–negative mi*

![DiffusionPOND: Scalable and Online Reinforcement Learning for Few-step Diffusion Models - result](res/2612.03900_result.png)

**Why this ranks #15**: 少步扩散模型的在线 RL：只用黑盒奖励把 rollout 分成正负分布并做分布匹配，不需要教师模型、组合目标、奖励梯度或显式似然；NFE=4 时在 7 项图像指标中 6 项领先少步基线，Wan2.1 1.3B 上 VBench 总分 84.25，14B 上 Gemini 判分质量较四步初始化提升 20.1%。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- aigc_visual axis final count: 15
- Wild-cards in this axis: 0
- Figure assets: 2026-12-03/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-03_aigc_visual_entry.md`.
