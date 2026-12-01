# Mine Arxiv Daily Digest - 2026-12-01 (AIGC 视觉生成与编辑 Axis, 15 papers)

**Generated**: 2026-12-01 23:00 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-11-28,2026-11-29,2026-11-30 (announced 2026-12-01 01:00 UTC)

**Batch window**: 2026-11-27T19:00:00Z .. 2026-11-30T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: aigc_visual (15 papers, base 15, cap 20)

**Directions**: aigc_generation (12), aigc_editing (1), aigc_rl (2)

**Selection**: 15 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 图像 / 视频 / 3D / 4D 内容的生成与编辑，以及面向视觉生成的 RL / 偏好优化与奖励模型

**Wild-card**: 0 篇 —— aigc_generation 172 篇、aigc_editing 53 篇、aigc_rl 14 篇够格候选都远超本轴 15 个席位，名额全部由同轴内更靠前的论文占满，未启用任何补位名额。

本轴 15 篇正好打满基准 15，结构是 aigc_generation 12 篇（基准 8）、aigc_editing 1 篇（基准 4）、aigc_rl 2 篇（基准 3）。此时 dir_over = 4、dir_under = 4、axis_surplus = 0，四个超基准名额正好由 aigc_editing 与 aigc_rl 让出才放得过。本轴主线是「更省、更会表示」：Repr-MoE 破 Sparsity Ceiling、KLI-Quant 做 W4A4、PrefixOPD 砍掉八成编辑前向。

---

## AIGC 生成（图像 / 视频 / 3D / 4D） · `aigc_generation` (12 papers)

12 篇的主线是「让生成模型更省、更会表示」。省：Repr-MoE 用冻结视觉编码器对齐去噪器中间特征破除 Sparsity Ceiling，专家从 256 增到 1024 使 ImageNet 无引导 FID 最多降 23%、80 epoch 达 SOTA 1.32，而 11.2B 参数只激活 10%；KLI-Quant 在 MiniMax-H3 上做成 W4A4，取得 3.12 倍 GEMM 与 1.93 倍端到端加速；PrefixOPD 跳过 81.8% 编辑前向、训练时间减 44.5%。会表示：Detour 高噪声沿冻结 DINOv2 走、低噪声切回像素，把 FID-10k 从 92.8 压到 38.8，3.3B 模型在 1024 分辨率拿到 GenEval 0.88。可控两篇也硬：GraphSteer 用场景图逐边打分把 T2V-CompBench 空间分从 0.545 提到 0.631，Memento 把过程状态渲染进画面让 horizon 4 成功率从 0.16 升到 0.66。

### 1. Scaling Mixture-of-Experts Image Generators with Better Representations

**arXiv**: [2611.41781](https://arxiv.org/abs/2611.41781) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, mixture-of-experts, representation-alignment, text-to-image, scaling, sparsity, NVIDIA | **Categories**: cs.AI, cs.CV, cs.LG | **Pages**: 35

**Authors**: Junchen Liu; Wei Xiong; Ruofan Liang; Xuanchi Ren; Zian Wang; Yifan Lu; Sanja Fidler; Jialiang Wang; Shalini De Mello; Haithem Turki

**Affiliation**: NVIDIA; University of Toronto

**Abstract**

> Sparse mixture-of-experts (MoE) architectures let language models grow to trillions of parameters while activating only 3-10% of them per token. Visual generators have not followed: most state-of-the-art models remain dense, and when experts are added while each token activates the same number of them, the gains eventually plateau. We call this the Sparsity Ceiling. The experts remain utilized, so routing collapse does not explain this plateau; instead, we argue that it stems from the semantically weak representations learned from reconstruction or denoising alone, which leave the experts little to specialize on. We introduce Repr-MoE, which grounds the generator in pretrained visual knowledge, either by aligning the denoiser's intermediate features with a frozen vision encoder or by generating in a semantic latent space, while retaining standard top-K routing. With stronger representations, Repr-MoE breaks the Sparsity Ceiling: on ImageNet 256x256, increasing the expert count from 256 to 1024 reduces unguided FID by up to 23%. Paired with multi-head latent experts and the MuonH optimizer, Repr-MoEs match the guided FID of dense models with about half the per-image FLOPs, reach the final FIDs of PixelDiT and RAE in 4.1x fewer epochs, and achieve state-of-the-art FIDs of 1.32 without guidance and 0.98 with guidance after 80 epochs. In text-to-image generation, a pixel-space Repr-MoE that activates only 10% of its 11.2B parameters outperforms strong pixel-space baselines on GenEval, DPG and Qwen-Image-Bench (QBench) at both 512 and 1024 resolution, and is comparable on GenEval and QBench to latent-space models that activate 2-18x as many parameters.

**Key findings**

- **Finding**: ImageNet 256×256 上把专家数从 256 扩到 1024，无引导 FID 最多下降 23%，80 epoch 后达到无引导 1.32、有引导 0.98；而在像素与 latent 两种空间里，未做表征对齐时 FID 变化不到 1%。
- **Inference**: 稀疏模型的瓶颈不在路由塌缩——几乎所有层的有效专家数都接近 N（≥98.6%）——而在重建/去噪学到的语义弱表示让专家无事可专，模型在激活 13–31% 参数时就进入平台期，而语言 MoE 在 3–10% 激活率下仍在提升。
- **Recommendation**: 若要在自己的生成器上用 MoE 扩容，先加 REPA 式表征对齐再堆专家；据论文数据，1024 专家时激活率可降到 4–7%，且在 512 与 1024 分辨率上都能超过 latent 空间基线。

**Key figures**

*Framework - Visual results of Repr-MoE on text-to-image generation. All images are generated in pixel space by a sparse MoE that activates 1.1B of its 11.2B parameters. Additional examples are provided*

![Scaling Mixture-of-Experts Image Generators with Better Representations - framework](res/2611.41781_framework.png)

*Result - A semantically strong representation breaks the Sparsity Ceiling. MiniT2I at four scales, S to XL, 0.17B to 1.1B activated parameters, trained without REPA (weak representation) and with REP*

![Scaling Mixture-of-Experts Image Generators with Better Representations - result](res/2611.41781_result.png)

**Why this ranks #1**: 稀疏 MoE 图像生成器此前在专家数从 256 扩到 1024 时 FID 几乎不动，本文用冻结视觉编码器对齐中间特征打破该平台期：ImageNet 256×256 上无引导 FID 最多降 23%，80 epoch 达到无引导 1.32、有引导 0.98，11.2B 参数只激活 10% 仍在 GenEval 与 QBench 上超过同规模像素基线。

---

### 2. Scene-Graph Steering for Video Diffusion Models

**arXiv**: [2611.37241](https://arxiv.org/abs/2611.37241) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, video-diffusion, scene-graph, spatial-relations, training-free, guidance, Computer Science | **Categories**: cs.AI, cs.CV, cs.LG | **Pages**: 20

**Authors**: Leonardo Stoppani; Donald Shenaj; Davide Bacciu

**Affiliation**: Department of Computer Science, University of Pisa

**Abstract**

> Text-to-video diffusion models can generate remarkable videos, but still struggle when prompts involve multiple relations between objects, often missing or misplacing some of them. Existing approaches tackle this problem using box-based guidance to enforce the desired relations. However, this requires defining the scene layout in advance, manually or using an LLM, for every prompt. This makes the process impractical when scaling to more complex scenes, as it relies on a fixed layout that does not account for what the generator actually produces. We address these limitations by introducing GraphSteer, a plug-and-play method that uses scene graphs to guide generation towards satisfying multiple relations, without requiring any predefined layout. GraphSteer represents the prompt as a scene graph, whose nodes are objects and whose edges describe their spatial relations. We design a Graph Scorer Module that scores every edge directly from cross-attention, so all relations are optimized through a single joint loss. We also observe that existing text-to-video benchmarks are not designed to evaluate multiple relations jointly, making it difficult to identify individual relation failures or assess whether all relations hold in the same video. To address this, we introduce multi-relation prompts and a global preference score based on pairwise VLM judgments. On CogVideoX-5b, GraphSteer improves the T2V-CompBench spatial score from 0.545 to 0.631 and multi-relation per-edge accuracy from 0.225 to 0.392. Finally, we show that GraphSteer transfers zero-shot to different video generation architectures, including Wan2.2-A14B and HunyuanVideo, without retraining.

**Key findings**

- **Finding**: 在 CogVideoX-5b 上 GraphSteer 把 T2V-CompBench 空间分从 0.545 提到 0.631，多关系逐边准确率从 0.225 提到 0.392；零样本迁移到 HunyuanVideo 后空间分从 0.610 提到 0.715，全部只在去噪前 8 步施加梯度。
- **Inference**: 关系控制不必依赖外部规划器给出的固定布局，只要把每个实体的注意力图归一化后当成无序集合来打分，就不会出现「靠擦掉物体来满足关系」的退化解，且零样本可迁移说明它抓的是 DiT 注意力里的通用结构而非某骨干的特例。
- **Recommendation**: 做多对象空间关系编辑时可直接照此实现边打分与注意力正则项——论文实测去掉该项（λ=0）后空间分从 0.631 掉到 0.590、逐边准确率从 0.392 掉到 0.366。

**Key figures**

*Framework - We introduce GraphSteer, which steers frozen video backbones towards all the relations in the prompt, without layouts or retraining. Top (CogVideoX-5B): the base places the dog left of the b*

![Scene-Graph Steering for Video Diffusion Models - framework](res/2611.37241_framework.png)

*Result - Overview of the GraphSteer pipeline. (1) An LLM parses the prompt into a scene graph with per-axis edge targets. (2) The Graph Scorer Module scores every edge on each named axis from the ent*

![Scene-Graph Steering for Video Diffusion Models - result](res/2611.37241_result.png)

**Why this ranks #2**: 多关系可控视频生成长期依赖 LLM 预先给框，本文用 Graph Scorer Module 直接从交叉注意力给每条边打分，把多条空间关系压进一次联合损失且只需引导去噪前 8 步：CogVideoX-5b 上 T2V-CompBench 空间分从 0.545 提到 0.631、逐边准确率从 0.225 提到 0.392，并零样本迁移到 Wan2.2-A14B 与 HunyuanVideo。

---

### 3. Semantic Detour Flow: Pixel Diffusion that Decides Semantics First

**arXiv**: [2611.38522](https://arxiv.org/abs/2611.38522) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, pixel-space, flow-matching, semantic-features, text-to-image, dino-v2, Rutgers University | **Categories**: cs.CV | **Pages**: 36

**Authors**: Quan Dao; Tuan Pham; Anh Nguyen; Duc Vu; Quyen Tran; Stephan Mandt; Dimitris Metaxas

**Affiliation**: Rutgers University; University of California, Irvine; Johns Hopkins University

**Abstract**

> Diffusion models trained in semantic latent spaces converge much faster than pixel-space models, but rely on decoders that limit fine details. We attribute this gap to the denoising target at high noise: the posterior mean of pixels is blurry, whereas that of self-supervised features forms a semantic prototype that preserves content. Motivated by this observation, we propose Detour, a pixel-space flow that follows frozen DINOv2 features at high noise before transitioning to pixels at low noise. A single network trained with a unified velocity loss learns semantics near noise and fine details near data, while sampling follows a pixel-space ODE without an encoder or decoder. On ImageNet, with the same network and 20 training epochs, Detour reduces FID-10k from 92.8 to 38.8 compared to standard pixel flow, achieving FID-50k scores of 1.43 at 256x256 and 1.59 at 512x512 with longer training. The path requires no class labels and extends naturally to text-to-image generation: with matched networks, Detour achieves comparable text alignment with 1.5x fewer training iterations. A 3.3B model achieves GenEval / DPG-Bench scores of 0.88 / 87.4 at 1024x1024 and 0.90 / 87.8 at 512x512, outperforming the compared pixel-space models at both resolutions while preserving fine textures and rendered text that semantic latent decoders may lose. Code are available at https://github.com/quandao10/detour-flow.

**Key findings**

- **Finding**: 同样的 296M 网络训练 20 epoch，Detour 把 ImageNet FID-10k 从像素流的 92.8 降到 38.8，而在 DINOv2-B 特征空间训练的 JiT 为 12.8；长训 200 epoch 后 FID-50k 达 256 分辨率 1.43、512 分辨率 1.59，且全程没有自编码器。
- **Inference**: 差距根源在高噪阶段的去噪目标——像素后验均值是模糊的，而自监督特征后验均值是保留内容的语义原型，所以语义 latent 扩散收敛快；把路径在高噪段弯向冻结特征即可同时保住像素细节与收敛速度。
- **Recommendation**: 在像素空间做生成时可直接照搬高噪走特征、低噪走像素的单速度损失配方：论文实测文本对齐以 1.5 倍更少的训练迭代追平像素流，增益集中在计数、位置与属性绑定三类提示。

**Key figures**

*Framework - Detour samples in pixel space: 512×512 (large) and 256×256 (small).*

![Semantic Detour Flow: Pixel Diffusion that Decides Semantics First - framework](res/2611.38522_framework.png)

*Result - Detour. Left: signal mt and state zt on a real image (code shown by PCA colours). Right: network predicts image & code.*

![Semantic Detour Flow: Pixel Diffusion that Decides Semantics First - result](res/2611.38522_result.png)

**Why this ranks #3**: 本文指出语义 latent 扩散收敛快是因为高噪阶段后验均值是语义原型而非模糊像素，据此让像素流在高噪段沿冻结 DINOv2 特征走、低噪段再落回像素：同网络 20 epoch 把 ImageNet FID-10k 从 92.8 降到 38.8，长训后 FID-50k 达 1.43（256）与 1.59（512），3.3B 模型在 1024 分辨率拿到 GenEval 0.88、DPG 87.4。

---

### 4. Rethinking On-Policy Distillation in Diffusion Models: Phenomenology and Insights

**arXiv**: [2611.39838](https://arxiv.org/abs/2611.39838) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, on-policy-distillation, diffusion, multi-teacher, editing, efficiency, National University of Singapore | **Categories**: cs.AI, cs.CL, cs.CV | **Pages**: 28

**Authors**: Wei Chow; XiuYu Zhang; Yuxiang Wei; Bo Chen; Yingshuo Wang; Xian Sun; Yifei Dong; Xuan Zhang; Meng Chu; Pengyu Li; Xin Li; Dongyue Lu

**Affiliation**: National University of Singapore; The Hong Kong Polytechnic University; University of California, Berkeley; Duke University; University of Washington

**Abstract**

> On-policy distillation combines diffusion specialists into one student by supervising the student's own denoising trajectories. Yet its transfer mechanisms remain unclear. We study on-policy distillation across text-to-image generation, image editing, and multi-image composition through controlled comparisons and trajectory interventions. Transfer is selective, and neither teacher scores nor teacher resemblance consistently tracks student task gains. Sparse methods lead at equal training time whereas dense methods lead at equal condition exposure, with query count per trajectory explaining 83.0% of the equal-data lead. Early high-noise steps capture 80.2% of the final edit direction in image editing, whereas 5.75x wider late solver steps favor low-noise supervision in generation. Narrow single-route reinforcement learning without cross-route regularization increases teacher target scores by up to 28.2% yet reduces student held-out editing by up to 42.5%, whereas joint reinforcement learning preserves a broader task profile with online rewards. Grounded in these mechanisms, we propose PrefixOPD, an efficient on-policy distillation method that aligns supervision with task-specific trajectory dynamics. PrefixOPD pairs low-noise generation queries with step-1 prefix editing rollouts and initialization-referenced target extrapolation, skipping 81.8% of editing forwards while preserving the full-rollout stop-gradient update. Over full-rollout distillation, PrefixOPD reduces active training time by 44.5% while improving text-to-image generation by 3.7%, overall eight-route editing by 9.3%, and the three-route editing diagnostic suite by 15.5%, and outperforms equal-compute baselines by up to 17.4% across backbones and mixtures, surpassing equal-data extrapolation at nearly half the cost.

**Key findings**

- **Finding**: PrefixOPD 相对完整 rollout 蒸馏把主动训练时间减少 44.5%，同时文生图提升 3.7%、八路编辑整体提升 9.3%、三路编辑诊断套件提升 15.5%，等算力下比已有基线最高领先 17.4%（编辑）与 8.4%（生成）。
- **Inference**: 蒸馏的结论依赖预算口径——同等训练时间内稀疏查询领先、同等条件曝光下稠密查询领先，而窄的单路线强化学习能把被优化路线的教师目标分抬高 28.2%，却让学生留出编辑能力掉 42.5%，说明教师分数与教师相似度都不是可靠的迁移代理。
- **Recommendation**: 复用该方法前先按路线对齐监督时机：编辑侧用 step-1 前缀 rollout 配初始化参考外推，生成侧保留低噪查询，论文统计这能让等数据量领先中的 83.0% 归于可解释的查询计数差异。

**Key figures**

*Framework - Overview of diffusion on-policy distillation. (a) Changing the budget reverses method rankings. (b) Wider late solver steps amplify low-noise updates. (c) Narrow single-route reinforcement te*

![Rethinking On-Policy Distillation in Diffusion Models: Phenomenology and Insights - framework](res/2611.39838_framework.png)

*Result - Overview of multi-teacher distillation and PrefixOPD. (a) Teachers are filtered by target gain and route preservation, (b) routed teachers supervise student states, and (c) PrefixOPD combines*

![Rethinking On-Policy Distillation in Diffusion Models: Phenomenology and Insights - result](res/2611.39838_result.png)

**Why this ranks #4**: 本文先做机制诊断再提方法：每条轨迹的查询数解释了等数据量领先的 83.0%，编辑侧早期高噪步已锁定 80.2% 的最终编辑方向，据此提出的 PrefixOPD 跳过 81.8% 编辑前向、主动训练时间减少 44.5%，同时文生图提升 3.7%、八路编辑提升 9.3%、三路编辑诊断提升 15.5%，等算力下最高领先基线 17.4%。

---

### 5. Memento: Long-Horizon Reasoning in Video Generation by Writing States into Pixels

**arXiv**: [2611.40215](https://arxiv.org/abs/2611.40215) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, video-diffusion, long-horizon-reasoning, state-memory, chain-of-passes, lora-finetune, Rice University | **Categories**: cs.CV | **Pages**: 13

**Authors**: Minghao Tian; Yifei Wang; Feng Wang; Chen Wei; Alan Yuille

**Affiliation**: Rice University; Johns Hopkins University

**Abstract**

> Video generation models can solve reasoning problems in pixels, but their success collapses as the reasoning horizon - the number of dependent steps a problem takes - grows. A single generation denoises all frames jointly, so no intermediate result is fixed before the steps that depend on it are computed. We propose Memento. Its visible cache renders the hidden state of the process - a running sum, the pose of an object, the velocity of a ball - into the frame. Its chain of passes generates the video in short passes, each conditioned only on the last frame of the previous pass and the unchanged instruction, so every pass starts from a frame that shows everything computed so far and takes only the next step. Memento requires no architectural change, only image-to-video fine-tuning on videos rendered with a task-specific cache; at inference the model receives just the first frame and the instruction, and writes and reads the cache itself. On six procedurally generated tasks in arithmetic, spatial and physical reasoning, with the horizon controlled, Memento raises average success at horizon 4 from 0.16 for standard single-pass generation to 0.66 on Wan2.2-TI2V-5B, and retains 0.54 at horizon 8, where the single pass falls to 0.07; the gains at horizon 4 carry over to LongCat-Video. Gains are largest where a plain frame hides the whole state and smallest on the physical tasks, where it hides only the velocity. With the training instances and the number of frames held fixed, the cache without the chain and the chain without the cache both fall short of Memento on every task and on both base models tested.

**Key findings**

- **Finding**: 在六个程序生成的算术、空间与物理推理任务上，Memento 把 horizon 4 的平均成功率从单次生成的 0.16 提到 0.66（Wan2.2-TI2V-5B）、从 0.21 提到 0.70（LongCat-Video）；horizon 8 时保留 0.54，而单次生成已跌到 0.07。
- **Inference**: 单次生成把所有帧联合去噪，依赖它的后续步骤开始计算时中间结果尚未被固定，长程推理必然崩塌；把状态写进像素相当于给视频模型补上外部的思维链状态，缓存与多趟缺一不可。
- **Recommendation**: 复现时要保住两个部件：论文的 2×2 对照显示只用缓存不做多趟在 horizon 4 只有 0.18，只用多趟不用缓存在链式加法任务上直接为 0；收益最大的是算术任务（0.07 提到 0.93）。

**Key figures**

*Framework - Single pass versus Memento on a waypoint maze (N=4): the ball must visit waypoints 1–4 in order. Top: a single pass generates all 193 frames jointly; the ball reaches waypoints 1–3, then loo*

![Memento: Long-Horizon Reasoning in Video Generation by Writing States into Pixels - framework](res/2611.40215_framework.png)

*Result - The visible cache across the six tasks. For each task at N=4, the boundary frame after the third pass, without and with the visible cache. The cache, in teal, adds the state the next step de*

![Memento: Long-Horizon Reasoning in Video Generation by Writing States into Pixels - result](res/2611.40215_result.png)

**Why this ranks #5**: 单次联合去噪让视频模型在长程推理上崩溃：horizon 4 平均成功率仅 0.16、horizon 8 跌到 0.07。本文把过程状态写进画面并改为短程多趟生成，horizon 4 提到 0.66（Wan2.2-TI2V-5B）与 0.70（LongCat-Video），horizon 8 仍保留 0.54，且只需 LoRA 微调、无需改架构。

---

### 6. KLI-Quant: Task-Sensitive W4A4 Quantization for Diffusion Models via Decoupled Activation and Weight Error Control

**arXiv**: [2611.40827](https://arxiv.org/abs/2611.40827) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, w4a4-quantization, diffusion, video-generation, low-rank-bypass, fused-kernel, University of Hong Kong | **Categories**: cs.CV | **Pages**: 28

**Authors**: Mo Song; Sen Dong; Ruiliang Zhou; Zhijie Yang; Yan Wang; Yuanzhe Li; Qinqin Chen; Jingyu Xin; Kang He; Chengru Song; Hayden Kwok-Hay So

**Affiliation**: The University of Hong Kong; KlingAI Research; Peking University; Shanghai Jiao Tong University; Dalian University of Technology

**Abstract**

> Diffusion models have become the leading approach to high-fidelity image and video generation, but their large memory footprint and long sampling latency make deployment costly. Quantizing both weights and activations to 4 bits (W4A4) substantially reduces both, but makes generation quality hard to preserve. At this aggressive precision, keeping a small high-precision low-rank branch to absorb outliers, as in SVDQ, has proven effective. Such methods, however, still fall short for two reasons: their calibration objective, the layer output error, fails to reflect the error in the network output of the denoising step (the step output error), and their bypass allocation primarily targets weight reconstruction rather than transmitted activation error. We propose KLI-Quant, a W4A4 post-training quantization framework for diffusion models that addresses both limitations. First, KLI-Quant weights the calibration objective by downstream sensitivity, estimated from a frozen full-precision model, so that the objective tracks the step output error rather than the layer output error. Second, it retains this low-rank bypass but regroups the deployed layer error into an activation term that depends on the bypass but not on residual quantization codes, and a weight term measured under quantized inputs. This grouping defines complementary targets for two-stage calibration, first allocating the bypass against activation error and then calibrating the residual weights under quantized inputs. We further provide efficient W4A4 kernels for the resulting two-branch layer. On MiniMax-H3, KLI-Quant achieves state-of-the-art video generation quality among the evaluated W4A4 methods, while achieving a $3.12\times$ average GEMM speedup and a $1.93\times$ end-to-end speedup over BF16.

**Key findings**

- **Finding**: 在 MiniMax-H3 上 KLI-Quant 的融合 kernel 相对 BF16 取得 3.12× 平均 GEMM 加速与 1.93× 端到端加速；在 HunyuanVideo 与 Wan2.2 上 LPIPS 比最强对比基线再降 4.7–10.8%，且六个 Qwen-Image 数据集/检查点组合下 PSNR 与 LPIPS 均为量化方法中最好。
- **Inference**: 4 bit 精度下层输出误差与去噪步输出误差并不等价，论文实测同一层最有害与最无害方向的误差可差 4.4 倍（中位数 1.75 倍），所以按层输出误差做校准会系统性浪费旁路容量。
- **Recommendation**: 做 W4A4 部署可按其两阶段校准复现：先用激活项决定旁路秩，再在量化输入下校准残差权重，并注意交叉项在 MiniMax-H3 Fast 的 312 个线性层中有 309 个为负、仅占目标函数的 0.78%。

**Key figures**

*Framework - Four-step video generation on MiniMax-H3 Fast. KLI-Quant better preserves BF16 composition and details.*

![KLI-Quant: Task-Sensitive W4A4 Quantization for Diffusion Models via Decoupled Activation and Weight Error Control - framework](res/2611.40827_framework.png)

*Result - Two observations on MiniMax-H3 Fast.*

![KLI-Quant: Task-Sensitive W4A4 Quantization for Diffusion Models via Decoupled Activation and Weight Error Control - result](res/2611.40827_result.png)

**Why this ranks #6**: W4A4 部署扩散模型的瓶颈是质量守不住，本文指出层输出误差并不等于去噪步输出误差，并把旁路分配改为按激活误差而非权重重建来做：MiniMax-H3 上取得 3.12 倍 GEMM 与 1.93 倍端到端加速，HunyuanVideo 与 Wan2.2 上 LPIPS 比最强基线再降 4.7–10.8%，四步输出 MSE 相对权重 SVD 分配低 20.39%。

---

### 7. Semantic Delta Tokens for Autoregressive Video Generation

**arXiv**: [2611.40891](https://arxiv.org/abs/2611.40891) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, autoregressive-video, motion-decoupling, tokenizer, physics, diffusion-renderer, Nanyang Technological University | **Categories**: cs.CV | **Pages**: 24

**Authors**: Liyu Jia; Mingyuan Zhang; Wang Lin; Weijia Wu; Xiaoyu He; Hanwang Zhang

**Affiliation**: Nanyang Technological University; Zhejiang University; National University of Singapore

**Abstract**

> Autoregressive (AR) generation is essential for long videos, as each segment builds on the last. AR diffusion models entangle motion with appearance and model physics poorly. Agents separate them only via slow tool calls. Prior decoupled designs train tokenizers for reconstruction and confine causality to short clips. We decouple motion from appearance with semantic delta tokens: an AR model predicts motion as tokens, which a diffusion model renders. Our tokens have three properties. (1) Semantic: predicting semantic feature evolution, not reconstructing appearance, makes them easier to learn. (2) Chunk-level: chunks are encoded independently, enabling chunk-wise causal generation of long videos. (3) Delta: encoding only inter-frame change, 32 tokens per chunk suffice, nearly 50x fewer than a 480p frame's roughly 1,500 SigLIP tokens. Built on these tokens, we present DeTAR, which pairs the renderer with a vision-language model reasoning natively from the first frame, optionally with video or text. Extensive experiments show that DeTAR captures physical dynamics, generates well beyond five-second training clips, transfers motion zero-shot, and enables fine-grained temporal control.

**Key findings**

- **Finding**: 语义 delta token 每个 chunk 仅 32 个，比 480p 帧的 1,404–1,680 个 SigLIP patch token 少约 50 倍；DeTAR 在 VBench-Long 上 33 帧总分 0.620、121 帧 0.480，而 Cosmos-1-AR-5B 为 0.423，轨迹蒸馏还额外带来 0.075 与 0.114 的提升。
- **Inference**: 只编码帧间变化而非重建外观，使得 token 分布更易学、chunk 之间可独立编码，长视频的因果生成与零样本运动迁移才成为可能，物理一致性也随之提升（Physics-IQ 的 IQ 分数 48.1，比 PhiZero 高 6.9 分）。
- **Recommendation**: 需要长视频与运动迁移时可直接采用其两段式流程：先用 Qwen3-VL-8B 在 570 万段无标注片段上预训练 AR 侧 token，再在 200 万段五秒带字幕片段上微调并独立训练 Wan2.2-TI2V-5B 的 LoRA 渲染器。

**Key figures**

*Framework - Semantic delta tokens decouple AR reasoning from dif- fusion rendering, enabling long video generation, zero-shot mo- tion transfer, and temporal control.*

![Semantic Delta Tokens for Autoregressive Video Generation - framework](res/2611.40891_framework.png)

*Result - Overview of our approach. (a) The tokenizer encodes how ft+1 evolves from ft into 32 semantic delta tokens, supervised by predicting distributions over the frozen X-Omni codebook, and its de*

![Semantic Delta Tokens for Autoregressive Video Generation - result](res/2611.40891_result.png)

**Why this ranks #7**: 本文把自回归推理与扩散渲染彻底解耦：每 chunk 只要 32 个语义 delta token，比 480p 帧的 1,404–1,680 个 SigLIP token 少约 50 倍，因此能逐 chunk 因果生成远超 5 秒训练片段的长视频；VBench-Long 上 33 帧总分 0.620、121 帧 0.480，均高于 Cosmos-1-AR-5B 的 0.423，Physics-IQ 的 IQ 分数达 48.1。

---

### 8. Training-free steering of video diffusion models for functional object interaction

**arXiv**: [2611.41195](https://arxiv.org/abs/2611.41195) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, video-diffusion, motion-heads, training-free, object-flow, robotics, Fondazione Bruno Kessler | **Categories**: cs.CV | **Pages**: 22

**Authors**: Jaime Corsetti; Francesco Giuliari; Davide Boscaini; Fabio Poiesi

**Affiliation**: Fondazione Bruno Kessler; University of Trento

**Abstract**

> Video diffusion models (VDMs) can turn an image and a task description into a video whose 3D object flow can be converted into robot actions for functional interaction. Yet when a spatial reference identifies the target among distractors, e.g. "open the middle drawer of the cabinet", they often move the wrong object or several at once. We observe that a small set of attention heads, which we call motion heads, reveals early in the denoising process whether and in which direction the target will move. We build on this in Steer2Flow, a training-free method that steers a VDM by first segmenting candidate instances and selecting the target with Set-of-Mark prompting. It then probes the motion heads after 15% of denoising and restarts from new noise if the target shows no coherent motion. Lastly, a latent lock freezes the scene to the starting image and lets only the target move along the probed direction. On FunFlow, a benchmark we built with 178 spatial interactions in 63 indoor SceneFun3D scenes and ground-truth 3D object flows, Steer2Flow raises the whole-image object flow F1 score of HunyuanVideo over Dream2Flow from 13.4 to 27.3, above the 21.7 of the proprietary Omni-Flash, and comes within 2.6 points of it within the target mask.

**Key findings**

- **Finding**: 在 FunFlow（63 个 SceneFun3D 场景、178 个带空间指代的交互）上，Steer2Flow 把 HunyuanVideo 的整图 3D 物体流 F1 从 Dream2Flow 的 13.4 提到 27.3，高于专有 Omni-Flash 的 21.7，背景保持静止的比例从 25.4% 提到 52.2%（Omni-Flash 为 32.9%）。
- **Inference**: 视频扩散模型在成片之前就已暴露运动意图——运动头对会移动目标的精确率为 61%（基线 52%）、召回 79%、方向中位误差 9.6°，因此可以用极廉价的早停探测代替训练。
- **Recommendation**: 把视频扩散接到机器人功能操作时，可按该文在 15% 去噪处探测运动头做门控并用潜空间锁只放开目标，平均额外代价 1.46 次生成；同目标掩码下 F1 从 34.2 提到 42.3。

**Key figures**

*Framework - When a spatial reference identifies the target object among similar distractors (left), a pre-trained video diffusion model (VDM) often moves a different object (e.g. a drawer), so the 3D ob*

![Training-free steering of video diffusion models for functional object interaction - framework](res/2611.41195_framework.png)

*Result - Steer2Flow’s framework. It allows a DiT-based video diffusion model to better follow prompts with fine-grained spatial references, without finetuning. Its key idea is to read the target moti*

![Training-free steering of video diffusion models for functional object interaction - result](res/2611.41195_result.png)

**Why this ranks #8**: 带空间指代的指令常让视频扩散模型动错物体，本文发现去噪前 15% 的少数注意力头就能读出目标是否移动及方向，据此做免训练引导：在自建 FunFlow（63 个 SceneFun3D 场景、178 个交互）上把 HunyuanVideo 整图 3D 物体流 F1 从 13.4 提到 27.3，超过专有 Omni-Flash 的 21.7，背景静止率从 25.4% 提到 52.2%。

---

### 9. Mixture of Looped Modalities

**arXiv**: [2611.41582](https://arxiv.org/abs/2611.41582) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, mixture-of-transformers, looped-transformer, multimodal, text-to-image, depth-allocation, VISLab | **Categories**: cs.LG | **Pages**: 40

**Authors**: Pedro M. P. Curvo; Mohammad Mahdi Derakhshani; Gertjan J. Burghouts; Jan-Willem van de Meent; Cees G. M. Snoek

**Affiliation**: VISLab; AMLab; TNO, Intelligent Imaging; University of Amsterdam

**Abstract**

> Multimodal transformers usually pass every token through the same blocks the same number of times. Mixture-of-Transformers relaxes this by giving each modality its own weights, yet all modalities still share one depth. Looped transformers make that depth adjustable at inference by reusing their blocks, but a looped multimodal core still advances every modality together. Combining the two, we introduce Mixture of Looped Modalities (MoLo), a generative transformer that unties depth across modalities by reusing each modality's core weights on its own depth grid, while joint attention lets an advancing modality read the others' latest state. Because training samples the grids independently and supervises every pass of the generated modality toward its own target, one checkpoint runs any number of loops per modality without retraining. We train one model with 188M trainable parameters for text-to-image and image-to-text generation with continuous flows and ask where depth helps. In both directions, the generated modality improves with more loops, whereas the conditioning modality needs at most one. On five prompt-following benchmarks, MoLo, which also performs image-to-text generation, has a higher average than 13 of 15 published text-to-image generators, including all four above 6B parameters, while using under 3% of their parameters.

**Key findings**

- **Finding**: MoLo 只有一个 188M 可训练参数的检查点（另加 341M 冻结编码器），在五个提示跟随基准上平均 66.1 分，高于 15 个已发表文生图模型中的 13 个，包含全部四个超过 6B 参数的模型，而参数量不到它们的 3%。
- **Inference**: 解耦深度后收益呈现结构性差异——图像循环从 1 增到 4 时 FID 从 31.55 降到 14.34、CMMD 从 1.760 降到 0.891 且到 16 圈仍在下降，而条件模态一圈就饱和，说明深度预算该优先给生成侧而不是平均分配。
- **Recommendation**: 评估额外循环的收益时应用 CMMD 而非 FID：论文实测 16 圈时 CMMD 从 0.774 降到 0.751，而 FID 只变动 0.15，说明 FID 已无法区分这段提升区间。

**Key figures**

*Framework - MoLo unties depth across modalities. (a) A dense transformer shares weights and depth. (b) MoT gives each modality its own weights, (c) looping its core makes depth adjustable but ties it ac*

![Mixture of Looped Modalities - framework](res/2611.41582_framework.png)

*Result - Each modality loops on its own depth grid, shown here for text-to-image generation. (a) Each integration step evaluates the network in (b). (b) Image and text loop through one core R with th*

![Mixture of Looped Modalities - result](res/2611.41582_result.png)

**Why this ranks #9**: MoT 让各模态参数解耦但共用同一深度，本文进一步让各模态在自己的深度网格上循环、推理时再决定分配：188M 可训练参数的单模型在五个提示跟随基准上平均 66.1 分，高于 15 个已发表文生图模型中的 13 个，含全部四个超过 6B 参数的模型，而参数量不到它们的 3%。

---

### 10. Less Noise, More Motion: Revisiting Human Motion Diffusion

**arXiv**: [2611.38246](https://arxiv.org/abs/2611.38246) | **Score**: 8.3 (relevance 8 x 0.7 + quality 9 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, human-motion, flow-matching, prediction-target, jerk, humanml3d, University of British Columbia | **Categories**: cs.CV | **Pages**: 23

**Authors**: Setareh Cohan; Michiel van de Panne

**Affiliation**: University of British Columbia

**Abstract**

> Diffusion and flow matching human motion models require three coupled design choices: the motion representation (raw joint positions, engineered redundant features, or autoencoder latents), the prediction target (velocity, noise, or clean motion), and the loss space. Current works inherit their prediction targets and loss objectives from image generation or set them for convenience and rely on redundant or latent representations, which can help hide unwanted generative noise at the cost of error-prone processing, lossy reconstruction, and challenges in applying spatial control. Raw joint positions are a simpler representation, but we observe that standard velocity and noise prediction models operating on them produce motion jitter and bone-length fluctuations that metrics such as FID fail to capture. We conduct a systematic study on this design space and train a flow-matching Transformer with all nine prediction-loss combinations on the HumanML3D and KIT-ML datasets. We find that clean motion prediction is key to producing high-quality predictions for diffusion models trained on raw joint position data. This matches the FID of velocity prediction with half the Jerk (a proxy for jitter), converges in half the training iterations, and performs well even at 5M parameters. When combined with a logit-normal timestep sampler and simple Euler solver, it lowers HumanML3D FID by 40% over prior raw-motion diffusion methods at three to four times fewer network evaluations. This advantage vanishes when applied to autoencoder latent motion features, which supports our hypothesis that the relative advantage of clean motion prediction stems from the intrinsic low-dimensional nature of plausible human motion data. https://setarehc.github.io/LessNoiseMoreMotion/

**Key findings**

- **Finding**: HumanML3D 上九种预测目标×损失组合中，x-prediction 配 x-loss 最优，FID 0.087、Jerk 62.4 m/s³，基线 v-prediction 为 FID 0.134、Jerk 103.4；x-v 只用 42% 的 191.5K 训练预算就追平 v-v 的最终 FID 且 Jerk 只有一半。
- **Inference**: 当模型直接在原始关节位置上生成时，噪声或速度参数化会把底层生成噪声重新暴露为高频抖动与骨长漂移，而 FID 这类指标完全捕捉不到，因此只看 FID 会把有抖动的配方判成更好。
- **Recommendation**: 复现人体运动扩散可换成干净运动预测加 logit-normal 采样与 50 步 Euler：论文实测采样代价为 50 NFE、357 ms/样本，对比基线自适应求解器 Dopri5 的 149±26 NFE、1072±184 ms。

**Key figures**

*Framework - A simple recipe for diffusion on raw joint positions. Left: The design choices we study. Orange marks the standard flow matching baseline (v-prediction, v-loss) and blue marks ours (x-predic*

![Less Noise, More Motion: Revisiting Human Motion Diffusion - framework](res/2611.38246_framework.png)

*Result - All nine prediction×loss combinations on Hu- manML3D, with FID on the horizontal axis and Jerk on the ver- tical axis (both on logarithmic scale); lower left is better. ϵ- prediction models*

![Less Noise, More Motion: Revisiting Human Motion Diffusion - result](res/2611.38246_result.png)

**Why this ranks #10**: 本文在 HumanML3D 与 KIT-ML 上把九种「预测目标×损失」组合全部训完，发现原始关节位置上干净运动预测（x-prediction）最优：FID 0.087、Jerk 62.4 m/s³，优于基线 v-prediction 的 0.134 与 103.4；配 logit-normal 采样与简单 Euler 后相对既有原始动作扩散方法 FID 低 40%，网络评估次数少三到四倍。

---

### 11. Geometric Decomposition of Generative Feature Shift with an Application to Classifier-Free Guidance Scheduling

**arXiv**: [2611.36791](https://arxiv.org/abs/2611.36791) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, bures-wasserstein, feature-shift, guidance-schedule, diagnostics, sdxl, Electrical and Computer Engineering | **Categories**: cs.CV, cs.LG | **Pages**: 28

**Authors**: Jihyoung Yi; Zhou Wang

**Affiliation**: Department of Electrical and Computer Engineering, University of Waterloo

**Abstract**

> Generative interventions reshape feature distributions in ways that distance alone does not capture: two image collections can lie equally far from a reference yet redistribute feature variation differently. We decompose the squared Bures-Wasserstein (BW) distance between feature second-moment operators into spectral and organizational energies. These measure displacement within and across reference eigenspaces, respectively, and sum exactly to the squared distance. For trace-one operators, we derive a lower bound on spectral energy determined by distance alone. In controlled Gaussian mixtures at comparable BW distances, coverage imbalance produces predominantly spectral displacement, while mode merging and spurious-mode addition produce predominantly organizational displacement at the tested bandwidth. On CIFAR-10, we predict whether incoming images belong to a class already present in the reference collection or to a previously absent class. At fixed replacement fractions, adding spectral allocation features to a DINOv2 baseline with BW distance, Vendi diversity, Gaussian MMD$^2$, and replacement-weighted CMMD reduces held-out Brier error by 16.6%, with only a small predictive gain at matched BW distance. Spectral share also falls as the reference contains more distinct images per class, under both fixed replacement and matched BW distance. In SDXL, tracking spectral energy above the lower bound identifies an early response to classifier-free guidance and suggests a schedule to test. With only five guided updates in each schedule, applying guidance at the start rather than the end of the middle-noise interval increases final requested-category detection from 43.9% to 68.2%. Code is available at https://github.com/jihyoungyi/bw-geometry.

**Key findings**

- **Finding**: 在 BW 距离几乎相同（0.076、0.080、0.074）的三次受控高斯混合干预中，谱能量占比分别为 99.10%、6.79% 与 3.74%——覆盖失衡几乎全是谱位移，模式合并与虚假模式新增几乎全是组织位移。
- **Inference**: 同样大小的特征位移可以来自完全不同的机制，所以任何单一距离类指标都无法区分「生成变窄」与「生成变乱」，必须靠能量的正交分解来定位问题来源。
- **Recommendation**: 调 CFG 时刻可盯住超出距离下界的谱能量：论文用等预算调度测试发现，把中噪区间的 5 次引导放在区间前段而非后段，最终目标类别检出率从 43.9% 提高到 68.2%（+24.3 个百分点）。

**Key figures**

*Framework - Feature shift at guidance onset in SDXL. (a) The three branches share the same latent through t = 10. The red dashed line marks the first guided update. (b) Filled blue markers show spectral*

![Geometric Decomposition of Generative Feature Shift with an Application to Classifier-Free Guidance Scheduling - framework](res/2611.36791_framework.png)

*Result - How reference diversity affects the measured shift. (a) Example reference images from five classes (Ref.) and two sets of ten incoming images: cats, a class al- ready present in the referenc*

![Geometric Decomposition of Generative Feature Shift with an Application to Classifier-Free Guidance Scheduling - result](res/2611.36791_result.png)

**Why this ranks #11**: 本文把特征二阶矩的 Bures-Wasserstein 距离平方精确分解为谱能量与组织能量，二者之和恰为距离，据此既能诊断生成器到底变窄还是变乱（CIFAR-10 上留出 Brier 误差降低 16.6%），又能指导 CFG 时刻：在中噪区间只做 5 次引导，把引导放在区间前段使目标类别检出率从 43.9% 升到 68.2%。

---

### 12. Give Me a Brake! Bridging Implicit and Explicit Energy Landscapes with Conformal Equilibrium Matching

**arXiv**: [2611.36846](https://arxiv.org/abs/2611.36846) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, equilibrium-matching, energy-based, implicit-field, conformal-metric, image-generation, Graduate School of Information Science | **Categories**: cs.CV, cs.LG | **Pages**: 20

**Authors**: Lorenzo S. Querol; Hideaki Hayashi; Hajime Nagahara

**Affiliation**: Graduate School of Information Science and Technology, The University of Osaka; D3 Center, The University of Osaka

**Abstract**

> Equilibrium matching (EqM) is a generative modeling framework that learns a single time-invariant field that vanishes at the data. It admits two parameterizations: implicit EqM, which directly predicts the field, and EqM with an explicit energy (EqM-E), which parameterizes the field as an energy's gradient. EqM-E provides the scalar energy $E$ that makes energy-based models useful, but performs worse than implicit EqM. We show that this gap stems from the symmetry of the fields representable by EqM-E, which prevents it from fully expressing the field required by the EqM objective. Based on this insight, we propose conformal EqM (CEqM), which factorizes the field as $m\nabla E$. The positive gain $m$ is predicted by adding a scalar-output head to the EqM-E network, without changing the training objective or sampler. It can be interpreted as the reciprocal of the conformal metric on the energy's Riemannian gradient, acting as a brake on gradient descent during sampling, thereby restoring the vanishing field and step-size robustness of implicit EqM. At EqM-B/4, CEqM improves FID from 60.2 (EqM-E) and 59.0 (implicit EqM) to 46.1. It stays within 1.5 FID of implicit EqM at EqM-B/2 and on CIFAR-10, and within 2.7 on CIFAR-100, while keeping the benefits of an explicit energy, such as out-of-distribution detection and energy composition.

**Key findings**

- **Finding**: 在 EqM-B/4 上 CEqM 的 FID 为 46.07，优于 EqM-E 的 60.18 与隐式 EqM 的 59.00，EqM-B/2 上为 34.69（隐式 33.22、EqM-E 44.93）；噪声比例趋近 1e-3 时隐式 EqM 与 CEqM 的场范数收缩到 0.22 与 0.18，而 EqM-E 停在 1.44 不再收缩。
- **Inference**: 差距来自梯度场的对称性约束——任何能量梯度场都无法产生旋转，因而无法表达 EqM 目标所需的完整场；乘上一个正的增益 m 后，场的消失性质与步长鲁棒性才被恢复。
- **Recommendation**: 若要同时拿到显式能量的分布外检测与能量组合能力，可按 m∇E 分解加一个标量增益头：论文实测采样时增益从约 1.5 降到 0.015 起刹车作用，CIFAR-100 上 FID 从 11.43 降到 7.37。

**Key figures**

*Result - Learned Vector Fields on 2D Examples. We compare the learned vector fields and sample trajectories along different EqM variants. Arrows show the field F, while color shows its curl, which is z*

![Give Me a Brake! Bridging Implicit and Explicit Energy Landscapes with Conformal Equilibrium Matching - result](res/2611.36846_result.png)

**Why this ranks #12**: 显式能量的平衡匹配（EqM-E）比隐式 EqM 差，根源是梯度场没有旋转分量、无法表达 EqM 目标所需的场；本文把场分解为 m∇E 并用标量增益头预测 m，不改训练目标与采样器，EqM-B/4 上 FID 从 EqM-E 的 60.18 与隐式 EqM 的 59.00 降到 46.07，CIFAR-10 上从 8.20 降到 5.32。

---

## AIGC 编辑（指令编辑 / 修补 / 个性化） · `aigc_editing` (1 papers)

1 篇是这一轴本批唯一的入口，主题是无反演编辑的保真度。FCEdit 指出既有修补都用常数或时间调度标量修正端点漂移，等于把所有频率成分当成同样可信；它改用闭式 Wiener 增益在时间与频率两个维度上校准修正量，由潜空间的谱先验与学到的流的不确定性模型共同决定每个频率该信多少，再用能量引导的软分解在不给外部掩码、不多跑网络的前提下分配编辑与修正信号。PIE-Bench 上背景 LPIPS 比最强基线低 12%，人评中最受偏好。

### 13. FCEdit: Frequency-Calibrated Endpoint Correction for Source-Consistent Inversion-Free Flow Editing

**arXiv**: [2611.37258](https://arxiv.org/abs/2611.37258) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-visual, flow-editing, inversion-free, wiener-filter, frequency, source-consistency, Sookmyung Women's University | **Categories**: cs.CV | **Pages**: 10

**Authors**: Soyun Lee; Chaewon Park; Sehwa Lee; Tae-Kyun Kim; Kibeom Hong

**Affiliation**: Sookmyung Women's University; KAIST

**Abstract**

> Inversion-free text-guided image editing with pretrained rectified-flow models modifies real images without costly inversion or image-specific optimization. However, errors accumulated along the sampling trajectory cause preserved content to drift from the original image. Existing remedies mitigate this drift with a constant or time-scheduled scalar correction, treating every frequency component as equally reliable, which locks editing into a rigid trade-off between source fidelity and editability. We propose FCEdit, an inversion-free editing framework that calibrates this endpoint correction across time and frequency. A closed-form Wiener gain, built from a spectral prior on the latent and an uncertainty model of the learned flow, determines how far each frequency component of the correction should be trusted. This gain recovers prior scalar schedules as frequency-flat special cases. An energy-guided soft decomposition further allocates editing and correction signals without external masks or extra network evaluations. On PIE-Bench, FCEdit substantially improves source consistency while maintaining competitive editability, reducing background LPIPS by 12% relative to the strongest baseline. It is also the most preferred method in a human study.

**Key findings**

- **Finding**: 在 PIE-Bench 上 FCEdit 相对 FIA-Edit 把背景 LPIPS 再降 12%，相对同轨迹的 FlowEdit 把结构距离从 23.45 降到 10.14，而编辑区 CLIP 只让出 0.43 分（23.26 对 23.69）；人评中语义一致、源保持与总体偏好的选择率分别为 37.8%、36.8% 与 38.3%，均列第一。
- **Inference**: 逐频率的增益让高频细节被信任、低频结构被保守，因此不必再用一个全局标量去同时权衡保真与可编辑；论文消融也显示仅加时间校准时结构距离只从 22.71 降到 10.88，再加频率维才到 10.14。
- **Recommendation**: 做无反演编辑可复用其增益构造与能量引导软分解：论文设置 ηsrc=3.5、ηtar=15.5、β=2、ϕ=(1,1,0.2)、α=0.008，并说明无需外部掩码或额外网络评估。

**Key figures**

*Framework - Frequency-wise endpoint correction for source- consistent image editing. In inversion-free editing process, FlowEdit [25] enable semantic changes but can drift far from the source along the*

![FCEdit: Frequency-Calibrated Endpoint Correction for Source-Consistent Inversion-Free Flow Editing - framework](res/2611.37258_framework.png)

*Result - Overview of FCEdit. (a) At each active sampling step t, FCEdit constructs source and target states and obtains their velocities under shared random noise. The velocity difference defines the*

![FCEdit: Frequency-Calibrated Endpoint Correction for Source-Consistent Inversion-Free Flow Editing - result](res/2611.37258_result.png)

**Why this ranks #13**: 无反演流式编辑用常数或时间调度标量做源保持校正，等于假设所有频率同样可信，把源保真与可编辑性锁死在固定权衡上；本文用闭式 Wiener 增益按时间与频率校准该校正，PIE-Bench 上相对最强源保持基线 FIA-Edit 把背景 LPIPS 再降 12%，相对 FlowEdit 把结构距离从 23.45 降到 10.14，人评三项均排第一。

---

## 面向视觉生成的 RL 与奖励模型 · `aigc_rl` (2 papers)

2 篇都在修「奖励怎么给」这个环节。一篇做评委本身：Swap-Pair 发现 listwise 评审有候选集敏感性——往候选里塞一张输给另外两张的图，在五个开源评委上会让赢家比对照情形多换 22 到 31 个百分点，于是改成只问两两且双向问，候选集敏感性几乎消失，作 GRPO 奖励时 HPSv2.1 胜率比 listwise 奖励高 11.4 个点。另一篇做梯度路径：VaRL 用 on-policy 端点蒸馏学出当前策略剩余去噪轨迹的可微近似，把奖励梯度缩短成单步局部更新，FLUX.1-dev 上 HPSv2.1 0.4229、GenEval 78.58。

### 14. One Worse Image Flips the Winner: Candidate-Set Sensitivity of Multimodal Judges and Swap-Pair Rewards for Image Generation

**arXiv**: [2611.38264](https://arxiv.org/abs/2611.38264) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `aigc_rl` | **Tags**: AIGC-visual, multimodal-judge, candidate-set-sensitivity, grpo, best-of-n, reward-design, University of Southern California | **Categories**: cs.CV | **Pages**: 47

**Authors**: Yu Chang; Anzhe Cheng; Puquan Pan; Heng Ping; Peiyu Zhang; Shahin Nazarian; Paul Bogdan

**Affiliation**: University of Southern California

**Abstract**

> Multimodal large language models judge text-to-image generation, both to pick the best of several samples and to reward the generative model during fine-tuning. Pointwise judging rates each image alone, too coarsely to separate close candidates, whereas listwise judging shows all candidates in one message so that the judge can compare them. We find that adding an image that loses to two candidates, A and B, in two-image comparisons can switch the listwise pick from A to B, an effect we call candidate-set sensitivity. On each of five open-weight judges, such images change the winner in 22-31 percentage points more candidate sets than near-identical copies of one worse image, a control for chance. The flaw also appears among the rollouts of one GRPO group, where exchanging a rollout that loses every comparison changes the listwise pick among the others. To pick better samples and train better generative models with the same judge, we propose Swap-Pair, which keeps the direct comparison of listwise judging but never shows the judge a third image. It asks about each pair in both orders, drops a candidate whenever some rival beats it and also beats every candidate it beats, and ranks the rest by wins. Adding such a candidate thus provably leaves the winner unchanged, and candidate-set sensitivity all but disappears on every judge. In best-of-N selection, the Swap-Pair pick scores higher on HPSv2.1 and under human ratings than the pick of any other way of asking the judge. As the GRPO reward, Swap-Pair trains a better generative model than the pointwise, listwise and one-order pairwise rewards of the same judge, with an HPSv2.1 win rate over the base model 11.4 points above that of the listwise reward. People prefer its images, and the lead is larger after longer training and holds at the batch size of a published configuration, on FLUX.1-dev and on benchmarks that no reward optimises.

**Key findings**

- **Finding**: 在五个开源多模态裁判上，加入五十张弱图会让 listwise 获胜者比加入五十张近似重复图的对照多翻转 22–31 个百分点的候选集，q8 上超额 E1 为 +31.1（95% bootstrap 区间 +26.0 到 +36.7）；在 GRPO 组内换一条 rollout 也会多改变 17.6 个百分点的组。
- **Inference**: listwise 奖励会被与胜者无关的弱样本劫持，这意味着用多模态裁判做 best-of-N 或 GRPO 奖励时，梯度方向部分来自候选集组成而非图像质量本身，换一批采样就可能改变结论。
- **Recommendation**: 改用 Swap-Pair：每对正反各问一次并先做覆盖剪枝，论文证明加入被覆盖候选不会改变胜者；实测 best-of-8 恢复可达 HPSv2.1 增益的 64.2%，作 GRPO 奖励时胜率比 listwise 高 11.4、比 pointwise 高 10.2 个百分点。

**Key figures**

*Framework - One worse image flips the winner. In this selected HPDv2 example, people rank A first. Qwen3-VL-32B, shown A, B, C in one message (List), picks A; once D is added, an image made for another*

![One Worse Image Flips the Winner: Candidate-Set Sensitivity of Multimodal Judges and Swap-Pair Rewards for Image Generation - framework](res/2611.38264_framework.png)

*Result - A covered image that beats the winner. Four SD3.5- Medium samples of one prompt, judged pairwise by q8. Left: two- order margins (blue: row wins). Right: A, B, C form a cycle; D beats A but*

![One Worse Image Flips the Winner: Candidate-Set Sensitivity of Multimodal Judges and Swap-Pair Rewards for Image Generation - result](res/2611.38264_result.png)

**Why this ranks #14**: 本文给出多模态裁判的首个候选集敏感性测量：加入一张在两两比较中都输给 A、B 的弱图，就能让 listwise 获胜者从 A 变成 B，五个开源裁判上比近似重复图对照多翻转 22–31 个百分点的候选集；据此提出的 Swap-Pair 在 best-of-8 中拿到可达 HPSv2.1 增益的 64.2%（listwise 47.5%、pointwise 43.1%），作 GRPO 奖励时胜率比 listwise 高 11.4 个百分点。

---

### 15. VaRL: Value-assisted Reinforcement Learning for Diffusion Post-Training

**arXiv**: [2611.40610](https://arxiv.org/abs/2611.40610) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_rl` | **Tags**: AIGC-visual, post-training, endpoint-distillation, reward-model, diffusion-rl, few-step, HKU | **Categories**: cs.CV, cs.LG | **Pages**: 27

**Authors**: Hanzhong Guo; Jie Wu; Shen Nie; Zilyu Ye; Jiahang Cao; Zhe Zhang; Qinghao Ye; Jie Liu; Yu Gao; Xionghui Wang; Jean Ponce; Yizhou Yu

**Affiliation**: HKU; Seed; RUC; SUST; CUHK

**Abstract**

> Group-wise post-training is widely used to align diffusion models, yet treating rewards purely as scalar weights without differentiating through the sampler makes optimization indirect and sample-inefficient. Direct reward-gradient methods such as ReFL, DRaFT-LV, DRTune, and LeapAlign improve efficiency by backpropagating differentiable rewards, but rely on truncated or partially detached surrogate paths that deviate from multi-step inference; consequently, increasing reward along the surrogate path does not guarantee higher quality on full inference rollouts. We propose Value-assisted Reinforcement Learning (VaRL), an on-policy endpoint-distillation framework that learns a differentiable approximation to the current policy's remaining denoising trajectory. In each round, a frozen snapshot of the current policy generates complete trajectories, from which a student velocity model learns scheduler-consistent endpoint predictions at intermediate states. The policy is then updated through a single local denoising step composed with the student endpoint map and a differentiable reward model, keeping the backward path short while anchoring supervision to recent full rollouts. Under local endpoint-accuracy and smoothness conditions, we bound the discrepancy between the student-induced adjoint and the full-rollout reward gradient. On FLUX.1-dev, VaRL achieves 0.4229 on HPSv2.1 and 78.58 on GenEval while maintaining stable reward growth over more than 10,000 updates. On Wanx-T2V-14B, our 20-step model achieves aesthetic and motion GSB gains of 44.33\% and 33.33\% over the pretrained model and consistently outperforms a ReFL-style baseline. Finally, simply averaging the trained teacher and student weights yields competitive 4-step and 8-step generators without extra distillation.

**Key findings**

- **Finding**: 在 FLUX.1-dev 上 VaRL 把 HPSv2.1 提到 0.4229、GenEval 提到 78.58，并在超过 10,000 次更新中保持奖励稳定增长；在 Wanx-T2V-14B 上 20 步模型的审美与运动 GSB 相对预训练模型提升 44.33% 与 33.33%，且持续优于 ReFL 风格基线。
- **Inference**: 用学生端点预测代替显式标量 critic 更贴合扩散采样：诊断实验中 PPO 式标量值头停在约 0.4 的解释方差，而端点代理从初始化的 0.5 起步并随蒸馏继续提升；理论上学生诱导的伴随量可在 O(ε0+√εloc) 内逼近完整 rollout 的奖励梯度。
- **Recommendation**: 希望一张卡同时拿到少步模型时，可在后训练结束后把教师与学生权重做 50/50 平均，论文实测无需额外蒸馏即可得到有竞争力的 4 步与 8 步生成器。

**Key figures**

*Framework - Images and videos generated by VaRL. VaRL is designed to improve the full-step base generator while yielding strong few-step models through direct teacher–student weight averaging. The top tw*

![VaRL: Value-assisted Reinforcement Learning for Diffusion Post-Training - framework](res/2611.40610_framework.png)

*Result - Training pipeline of VaRL. a, A stop-gradient teacher rollout generates a complete ODE trajectory and caches intermediate states along with the terminal latent x0 in a buffer holding the late*

![VaRL: Value-assisted Reinforcement Learning for Diffusion Post-Training - result](res/2611.40610_result.png)

**Why this ranks #15**: 直接反传可微奖励的 ReFL 类方法依赖截断或部分断开的替代路径，替代路径上奖励上升并不保证完整 rollout 质量上升；本文用学生端点预测逼近当前策略剩余去噪轨迹并把奖励梯度接回一次局部更新，FLUX.1-dev 上 HPSv2.1 达 0.4229、GenEval 达 78.58 且超过 10,000 次更新奖励稳定，Wanx-T2V-14B 上 GSB 提升 44.33% 与 33.33%。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- aigc_visual axis final count: 15
- Wild-cards in this axis: 0
- Figure assets: 2026-12-01/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-01_aigc_visual_entry.md`.
