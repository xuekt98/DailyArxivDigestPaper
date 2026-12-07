# Mine Arxiv Daily Digest - 2026-12-07 (AIGC 视觉生成与编辑 Axis, 20 papers)

**Generated**: 2026-12-07 23:00 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-12-04 (announced 2026-12-07 01:00 UTC)

**Batch window**: 2026-12-03T19:00:00Z .. 2026-12-04T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: aigc_visual (20 papers, base 15, cap 20)

**Directions**: aigc_generation (13), aigc_editing (4), aigc_rl (3)

**Selection**: 20 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 图像 / 视频 / 3D / 4D 内容的生成与编辑，以及面向视觉生成的 RL / 偏好优化与奖励模型

**Wild-card**: 0 篇 —— aigc_generation 197 篇、aigc_editing 72 篇、aigc_rl 26 篇够格候选都远超本轴 20 个席位，本轴已撞到 axis 上限 20，没有启用任何补位名额，也没有靠邻接方向凑数。

本轴 20 篇撞到 axis 上限 20，结构是 aigc_generation 13 篇（基准 8）、aigc_editing 4 篇（基准 4）、aigc_rl 3 篇（基准 3）。aigc_generation 超基准 5 个名额，正好等于本轴 axis_surplus = 5。本轮最值得记的是 aigc_editing 结束连续三轮的 0 篇：它的 rel≥9 供给恢复到 3 篇，另有 1 篇 rel8 补上最后一格。

---

## AIGC 生成（图像 / 视频 / 3D / 4D） · `aigc_generation` (13 papers)

13 篇的主线是「把生成的成本与质量拆开算」。低成本多步：STORK 证明 strided ELBO 可按步分离并给出复用 FP 调度的一阶误差律，六个文生图骨干上 8-bit 激活多步在全部 12 个权重-宽度组合上胜过少步 FP16。质量与监督：fwDiT 用跨步特征前传，约 2 个 epoch 把无引导 SiT-XL/2 的 ImageNet256 FID 从 8.67 降到 1.74；REPR 让 VAE 同时重建图像与预训练视觉表征，gFID 2.76。蒸馏与加速：DDMD-V 首次把均匀离散扩散视频蒸馏成一步生成器，VBench 82.25、NFE 从 100 到 1；CoLE 端到端加速 5.91 倍而 VBench 掉点小于 0.2。自检：生成 agent 自测物理，600 个刚体任务通过率 86.3% 而文本生成视频只有 1.6%；Unified Continuous Diffusion 同时生成文本与图像，DPG-Bench 74.0 对自回归 65.2、长描述 4-gram 重复率 0.4% 对 47.0%。

### 1. STORK: STeps Or Reduced-precision Kernels?

**arXiv**: [2612.02199](https://arxiv.org/abs/2612.02199) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, diffusion-sampler, quantization, schedule-design, elbo-bound, Cockrell School of Engineering | **Categories**: cs.CV, cs.LG, stat.ML | **Pages**: 42

**Authors**: Arnab Sanyal; Sandeep P. Chinchali

**Affiliation**: Cockrell School of Engineering, The University of Texas at Austin

**Abstract**

> A deployed diffusion model is rarely the model that was trained: quantization, pruning or distillation make it an approximate denoiser, yet it still samples on the schedule tuned for the full-precision (FP) model. We ask whether such a denoiser needs its own schedule, and whether a fixed compute budget is better spent on more reduced-precision steps or on fewer FP steps. We show that the exact strided evidence lower bound (ELBO) of a diffusion sampler is separable across steps, derive the exact change a perturbation of the denoiser causes, and prove that, to leading order in the number of steps, reusing the FP schedule multiplies the schedule-dependent part of the bound by $1+\mathrm{CV}^2(\sqrt{\tilde r})$, where CV is the coefficient of variation and $\tilde r$ is the slope-corrected ratio of the perturbed to the FP error along the noise axis. The same law holds for masked diffusion language models. The effect on the bound is second order, and in pre-registered experiments on LLaDA-8B, PixArt-$α$ and SDXL, own schedules, ELBO-optimal schedules, a trajectory-matching dynamic program and a joint step-and-precision program give no gain over a fixed hand-designed schedule. At an equal modelled B200 cost on six text-to-image backbones, more steps with 8-bit activations beat fewer FP16 steps in all 12 backbone-weight-width cases, decisively on both KID and PickScore, whereas 4-bit MXFP4 activations lose on PixArt-$α$ and SDXL. The 8-bit advantage holds for three 8-bit quantizers, a smaller budget, a second solver and FID at 5,000 prompts, and narrows as the budget grows, so we state it for the few-step regime. Sampling-free predictors built from forward-error tables do not anticipate these outcomes, and stock PyTorch kernels do not yet realize the modelled cost advantage in wall-clock time.

**Key findings**

- **Finding**: 动态规划在三种扰动下仍返回全精度路径，对应的 CV²(√r̃) 只有 4×10⁻⁵、3×10⁻⁴ 与 7×10⁻³，说明 schedule 对近似去噪器的敏感度是二阶的。
- **Inference**: 量化、剪枝或蒸馏后的模型基本不需要重新搜索采样计划，把精力放在预算分配（多步低精度 vs 少步全精度）上收益更大。
- **Recommendation**: 同算力下优先把预算摊到更多 8-bit 激活步数；MXFP4 只在主干量化损伤很小的 UNet 上才可能划算，PixArt-α 与 SDXL 上直接亏损。

**Key figures**

*Framework - One budget, three ways to spend it. At a budget of B = 40 units, a PixArt-α model with 4-bit weights (W4) can run 6 FP16 steps, 10 steps with 8-bit activations, or 13 steps with MXFP4 activa*

![STORK: STeps Or Reduced-precision Kernels? - framework](res/2612.02199_framework.png)

*Result - Bits or steps on six backbones (Chen et al., 2024b; Podell et al., 2024; Rombach et al., 2022) at B = 40. Each cell is option minus FP16 at equal cost. Colour encodes the winner (crimson: th*

![STORK: STeps Or Reduced-precision Kernels? - result](res/2612.02199_result.png)

**Why this ranks #1**: 论文回答“量化后的扩散模型要不要重调采样时间表”：复用全精度 schedule 对 ELBO 的影响只是 1+CV²(√r̃) 量级的二阶小项（实测三档 CV²(√r̃) 为 4×10⁻⁵、3×10⁻⁴ 与 7×10⁻³），而在等算力预算 B=40 下，8-bit 激活多步采样在 12 组主干-权重宽度组合上全部胜过少步 FP16。

---

### 2. Skip Now, Correct Later: Hindsight Integration for Step-Skipping Diffusion Caching

**arXiv**: [2612.02624](https://arxiv.org/abs/2612.02624) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, step-skipping, cache-correction, diffusion-acceleration, lpips-fidelity, NVIDIA | **Categories**: cs.CV | **Pages**: 31

**Authors**: Yazan Masoud; Anand Jayarajan; Gennady Pekhimenko

**Affiliation**: NVIDIA

**Abstract**

> Diffusion models underpin state-of-the-art image and video generation, but their iterative sampling remains expensive. Many caching methods offset the cost of repeated network evaluations by reusing or skipping network outputs, at the price of error that accumulates and samples that drift from their uncached counterparts. We show that the network outputs already computed during sampling can also correct much of this drift, by re-integrating the skipped steps once the next output arrives. We call this hindsight integration (HINT), a training-free correction that plugs into any step-skipping caching method and adds at most 1.4% to generation time. Building on HINT, we introduce HintCache, a caching method that uses the correction to skip more network evaluations, with one tunable hyperparameter and no per-model calibration. On eight image and video models under Euler and multistep solvers, HINT improves each of seven existing caching methods on LPIPS, PSNR and SSIM, reducing LPIPS distance to uncached outputs by up to 77%. HintCache outperforms all seven, with a median 1.5 to 7.2x lower LPIPS at the same speed-up, and runs up to 7x faster than uncached sampling.

**Key findings**

- **Finding**: 最大的改进出现在 EasyCache 跑 HunyuanVideo 1.0、加速比 2.3 倍时，LPIPS 误差下降 77%，而整条校正回路的额外时间开销不超过 1.4%。
- **Inference**: 缓存造成的漂移主要来自跳步期间缺少校正，用已有的网络输出回放被跳过的步就能在不加网络调用的前提下抹平大部分误差。
- **Recommendation**: 先把后见校正接到你现有的缓存方法上测一遍，它几乎零成本；若仍不达标再换 HintCache 这类更强的缓存策略。

**Key figures**

*Framework - Step-skipping caching methods break the picture: artifacts appear, objects go missing or change, hands and faces distort. Adding HINT repairs each, and HintCache stays faithful at a higher s*

![Skip Now, Correct Later: Hindsight Integration for Step-Skipping Diffusion Caching - framework](res/2612.02624_framework.png)

*Result - A caching method reuses one network output (ma) and drifts from the uncached run. With the next output (mb), HINT rewinds to step a and replays with both, ending closer with no extra network*

![Skip Now, Correct Later: Hindsight Integration for Step-Skipping Diffusion Caching - result](res/2612.02624_result.png)

**Why this ranks #2**: 免训练的后见校正（hindsight integration）用已经算出的网络输出回补被跳过的步，额外耗时最多 1.4%、峰值显存只多 0.82 GiB；在 8 个图像与视频模型上它让 7 种既有缓存方法的 LPIPS 误差最多下降 77%，HintCache 在同等加速比下中位 LPIPS 比这 7 种方法低 1.5–7.2 倍。

---

### 3. fwDiT: Boosting Diffusion Transformers with Cross-Step Feature Forwarding

**arXiv**: [2612.02632](https://arxiv.org/abs/2612.02632) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, diffusion-transformer, feature-forwarding, lora-adapter, classifier-free-guidance, fid, Technion | **Categories**: cs.CV, cs.LG | **Pages**: 33

**Authors**: Daniel Gilo; Noam Rotstein; Or Litany

**Affiliation**: Technion; NVIDIA

**Abstract**

> Diffusion transformers (DiTs) dominate visual generation, yet they still rely on guidance to produce high-quality samples, which comes with its own drawbacks. We identify an overlooked bottleneck in the sampling process: each step computes rich internal features, yet consecutive steps communicate only through the much lower-dimensional sample space. We propose fwDiT, which forwards late-layer features from one sampling step to the next: a trainable projector maps them to forwarded features that are added to the model's input, and a LoRA adapter on the frozen pre-trained model learns to use them. Remarkably, about two epochs of fine-tuning suffice to reduce the unguided ImageNet 256x256 FID of SiT-XL/2 from 8.67 to 1.74 and that of REPA from 6.00 to 1.36, outperforming the pre-trained models with classifier-free guidance (CFG) at a matched sampling budget. Even shorter fine-tuning is effective: a single epoch allows SiT-L/2 to outperform the larger and longer-trained SiT-XL/2, and about half an hour on a single GPU more than halves the unguided FID of SiT-XL/2. Interestingly, we find that the forwarded features alone, without the adapter trained to process them, dramatically improve the pre-trained model. We further propose two inference-time knobs specific to our framework: adapter scaling, which controls the adapter's influence, and feature-space CFG (F-CFG), which amplifies the condition-specific component of the forwarded features. We study their behavior and use them to further improve results, e.g., to 1.30 FID on REPA. Beyond its strong performance and cheap adaptation, fwDiT opens the door to studying information pathways in feature space to further improve DiTs. Project page: https://danielgilo.github.io/fwdit/

**Key findings**

- **Finding**: 只训 50 次迭代（约 4 分钟、单张 RTX PRO 6000），SiT-XL/2 的 FID 就从 8.67 降到 7.20，配合 adapter scaling 可到 5.82。
- **Inference**: 特征空间的信息通路被丢弃才是 DiT 质量上限被 guidance 掩盖的原因，微调一小段就能把这份信息重新接回去。
- **Recommendation**: 给 DiT 加微调预算时优先做跨步特征转发而不是调 CFG 权重，前者不需要额外的前向计算。

**Key figures**

*Framework - Left: Samples of SiT-XL/2 [42] after 1400 epochs of training (top) and of our model after two more epochs of fine-tuning (bottom), from the same initial noise, both without guidance. Right:*

![fwDiT: Boosting Diffusion Transformers with Cross-Step Feature Forwarding - framework](res/2612.02632_framework.png)

*Result - Cross-step feature forwarding (schematic). Top: in standard sampling, consecutive steps communicate only through the low-dimensional sample xt; the semantically rich late-layer features are*

![fwDiT: Boosting Diffusion Transformers with Cross-Step Feature Forwarding - result](res/2612.02632_result.png)

**Why this ranks #3**: 论文指出 DiT 采样时相邻步只通过低维样本空间通信，后层特征被浪费；跨步转发这些特征加一个 LoRA 适配器后，约两个 epoch 的微调就把 SiT-XL/2 在 ImageNet 256×256 上的无引导 FID 从 8.67 压到 1.74、REPA 从 6.00 压到 1.36，超过同采样预算下带 CFG 的预训练模型。

---

### 4. LoopT$^3$: Looped Test-Time Training as a Neural Optimizer for Feed-forward 3DGS Reconstruction

**arXiv**: [2612.03196](https://arxiv.org/abs/2612.03196) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, 3d-gaussian-splatting, test-time-training, feed-forward-reconstruction, diffusion-prior, University of Michigan | **Categories**: cs.AI, cs.CV | **Pages**: 18

**Authors**: Xujie Song; Haowei Sun; Jun Gao; Xintao Yan; Jiawei Wang; Henry X. Liu

**Affiliation**: University of Michigan; The University of Hong Kong

**Abstract**

> Feed-forward 3D Gaussian Splatting (3DGS) methods reconstruct scenes within seconds, but they predict the Gaussians in a single pass without feedback. As a result, they fall behind optimization-based methods in reconstruction quality with long input sequences. To this end, we propose LoopT$^3$, a linear-time feed-forward 3DGS method that uses a looped test-time training (TTT) network as a neural optimizer to refine the Gaussians iteratively. In each loop, it feeds the residuals between its renderings and the input views back into the same network to correct the Gaussians. To improve the quality at extrapolated views, LoopT$^3$ uses a unified optimization framework that treats views imagined by a video diffusion model as additional constraints and cross-checks them against the captured views. On DL3DV-140 and Tanks&Temples with 16 to 64 input views, LoopT$^3$ achieves the highest PSNR among all compared methods and outperforms the previous state-of-the-art linear-time method by up to 1.25 dB. To the best of our knowledge, it is the first linear-time feed-forward 3DGS method that surpasses optimization-based methods in PSNR with 64 input views, while running over 30$\times$ faster. Adding the imagined views further improves PSNR at extrapolated views by up to 0.8 dB, and the final renderings even surpass the images produced by the diffusion model alone.

**Key findings**

- **Finding**: 64 视角时一次循环精修把 PSNR 从 26.79 抬到 27.20 dB，越过最强优化式方法 Scaffold-GS 的 27.07 dB；把扩散模型想象出的视角写回后再提升最高 0.8 dB。
- **Inference**: 前馈 3DGS 的短板是单次预测没有反馈回路，把渲染残差回灌同一个网络就能在不引入逐场景优化的前提下逼近最优解。
- **Recommendation**: 评估前馈重建基线时同时报告 64 视角 PSNR 与推理时间，这类循环方法的收益主要出现在长序列输入上。

**Key figures**

*Framework - Left: LoopT3 maps the input images to Gaussians and refines them by running its TTT network in a loop for K steps. The renderings sharpen from K = 0 to K = 2. Right: PSNR versus reconstructi*

![LoopT$^3$: Looped Test-Time Training as a Neural Optimizer for Feed-forward 3DGS Reconstruction - framework](res/2612.03196_framework.png)

*Result - Single-pass prediction versus looped refinement. (a) A feed-forward 3DGS model predicts the solution in a single pass and leaves a large error to the optimum. (b) LoopT3 iteratively refines*

![LoopT$^3$: Looped Test-Time Training as a Neural Optimizer for Feed-forward 3DGS Reconstruction - result](res/2612.03196_result.png)

**Why this ranks #4**: 把测试时训练网络当成神经优化器循环精修高斯，在 DL3DV-140 与 Tanks&Temples 的 16–64 输入视角下 PSNR 全面最优，比前代线性时间方法 tttLRM 高 0.93–1.25 dB，并且是首个在 64 视角下 PSNR 超过基于优化的方法却快 30 倍以上的线性时间前馈 3DGS。

---

### 5. Simulate, Render, Measure: A Video Generation Agent That Measures Its Own Physics

**arXiv**: [2612.03471](https://arxiv.org/abs/2612.03471) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, video-generation-agent, physics-consistency, reward-verification, rigid-body, Nanyang Technological University | **Categories**: cs.AI | **Pages**: 56

**Authors**: Xin Li; Yuchen Xie; Hao Jiang; Wei Chow; Jia-Wang Bian; Chau Yuen

**Affiliation**: Nanyang Technological University; National University of Singapore

**Abstract**

> Video generators can render a convincing bouncing ball, but its motion rarely follows the prompt. Recent agents simulate the motion first and have a generator render it, but none checks the delivered video against its simulation, and the generator can drift from it. We introduce PhysVideo, an agent that also measures acceleration, period and rebound ratio in each generated video and reconciles them with its own simulation. Where the two disagree, it repairs a wrong program by simulating again, at no generator cost, and a drifted render with one more generator call. Every delivered video comes with a physics bill that lists the requested, simulated and measured values. To test it, we build PhysSpec, 600 rigid-body tasks with simulated reference outcomes. On a sealed split of 300 tasks, PhysVideo passes 86.3% (55.7% under a verified check), while text-to-video generation reaches 1.6% when a vision-language model picks the best of eight samples. The verified check requires a correct program and a video whose tracked motion follows the simulation recorded in its bill. With each of five planners, PhysVideo passes 11.6 to 17.9 points more single-event tasks under an independent measurer than an agent that checks only the simulation. It uses 1.3 to 2.7 generator calls instead of eight. Verifiable outcomes also pick better renders than learned judges and train a better open planner than a judge's filter.

**Key findings**

- **Finding**: 换成五种规划器，PhysVideo 比只检查仿真的智能体多通过 11.6–17.9 分的单事件任务，生成器调用只用 1.3–2.7 次而不是 8 次。
- **Inference**: 生成器会偏离仿真，但把仿真量做成可测量的物理账单再对账，就能把可验证结果变成比学习式评委更好的筛选信号。
- **Recommendation**: 做物理一致性评测时优先用轨迹拟合出的加速度与周期做判定，不要依赖视觉语言模型去判断运动是否合理。

**Key figures**

*Framework - Two prompts written for display, outside PhysSpec; both rows share the time stamps. Top: the text-to-video clip the judge picks of 8 — the ball stands on a pole, and a single ball drifts by*

![Simulate, Render, Measure: A Video Generation Agent That Measures Its Own Physics - framework](res/2612.03471_framework.png)

*Result - The PhysVideo loop. Simulation gives the right answer, and the agent checks the video against it. In the example, a prompt written for display, the agent with the Qwen3.5-397B planner passe*

![Simulate, Render, Measure: A Video Generation Agent That Measures Its Own Physics - result](res/2612.03471_result.png)

**Why this ranks #5**: 智能体在渲染之后从生成视频里反测加速度、周期与反弹比，并与自己的仿真对账：在 300 题密封划分上通过率 86.3%（严格校验口径 55.7%），而纯文本生成视频即使让视觉语言模型从 8 个样本里挑最好也只有 1.6%。

---

### 6. DefO-Flow: Monocular 4D Garment Reconstruction with Shape and Deformation Flows

**arXiv**: [2612.03960](https://arxiv.org/abs/2612.03960) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, 4d-reconstruction, flow-matching, garment-mesh, monocular-video, synthetic-dataset, EPFL | **Categories**: cs.CV | **Pages**: 31

**Authors**: Yingxuan You; Lilian Welschinger; Ren Li; Federico Stella; Oliver Heinimann; Pascal Fua

**Affiliation**: EPFL; Southern University of Science and Technology

**Abstract**

> Monocular 4D garment reconstruction aims to recover the 3D shape and motion of garments from a single video. Existing methods rely on garment templates or panel parameterizations that limit the range of supported designs. They also enforce temporal consistency either by tying garment motion to the body or through costly per-video optimization. We present DefO-Flow, a flow-matching framework that decouples garment shape from deformation. A shape flow first reconstructs the garment in a canonical A-pose, combining a pretrained 3D shape prior with normal maps fused across frames. A deformation flow then predicts per-frame vertex displacements by completing partial estimates from pixel-to-surface correspondences and depth, using image, geometric, and temporal guidance. Both flows operate on DefO-Voxel, a template-free mesh representation with fixed connectivity that preserves vertex correspondence across frames. To train our model, we introduce DefO-Garment, a synthetic dataset of 4,522 outfit sequences and 9.6M frames with paired canonical and posed meshes. Experiments show that DefO-Flow achieves state-of-the-art accuracy on synthetic data and generalizes to real videos at a fraction of the runtime of competing methods.

**Key findings**

- **Finding**: 消融显示直接逐帧生成的 Chamfer 距离为 22.97 mm，去掉部分位移或表面关联仍分别为 14.44 与 14.33 mm，完整模型在不用推理引导时是 10.39 mm、IoU 0.855。
- **Inference**: 共享标准网格加逐帧位移把形状与运动彻底解耦，比把服装运动绑在人体上或逐视频优化更容易泛化到真实视频。
- **Recommendation**: 做单目服装重建评测时同时看 Chamfer 距离与法线一致性，并用多帧融合出的标准法线图补齐被遮挡区域。

**Key figures**

*Framework - Monocular 4D garment reconstruction. Given a monocular video, our method recovers a canonical garment mesh and its time- varying deformation, preserving mesh connectivity and vertex correspo*

![DefO-Flow: Monocular 4D Garment Reconstruction with Shape and Deformation Flows - framework](res/2612.03960_framework.png)

*Result - Shape and motion flows. (a) Canonical Mesh Reconstruction: Multi-frame fusion predicts front and back canonical normal maps Ncan*

![DefO-Flow: Monocular 4D Garment Reconstruction with Shape and Deformation Flows - result](res/2612.03960_result.png)

**Why this ranks #6**: 用形状流与形变流两条 flow matching 分别还原 A-pose 标准形状与逐帧位移，在自建的 DefO-Garment（4,522 条序列、9.6M 帧、8,154 个服装-动作对）上以 35 秒每帧取得最低 Chamfer 距离，比次快基线 NGD 的 67 秒每帧快 47.8%。

---

### 7. SimSure: Towards Behavior Guarantees for Interactive 3D Assets

**arXiv**: [2612.04156](https://arxiv.org/abs/2612.04156) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, 3d-asset-verification, physics-simulation, collider-authoring, robot-task-generation, Technical University of Munich | **Categories**: cs.CV, cs.GR, cs.LG, cs.RO | **Pages**: 23

**Authors**: Snehal Jauhri; Katharina Schmid; Matthias Nießner; Angela Dai

**Affiliation**: Technical University of Munich

**Abstract**

> Large 3D datasets have transformed 3D vision and graphics, making it possible to train models that produce assets with high visual fidelity. However, visually convincing assets can fail under simulated interaction: a cabinet may tip over when its door is pulled, or its door may swing open by itself. We present SimSure, a method that tests how 3D assets behave in simulation and automatically refines those that fail. At its core is a behavior specification that defines the properties and interactions an asset must support, such as a stable rest pose and joints that stay shut at rest but open under a plausible force. Each failed test triggers a targeted refinement of the asset's joints, colliders, rest pose, or mass. Across eight public 3D datasets totaling 145K assets, only 36% pass simulation verification. Sim-Sure raises this to 80%, with large gains even on datasets released as simulation-ready, and yields SimSure-100K, a dataset of 100K verified assets, each with joints, masses, materials, colliders, and an interaction profile. We show its value in two applications. An image-to-3D model trained on SimSure-100K generates articulated assets with joints, colliders, and per-part masses and materials. It roughly doubles the joint accuracy of the best prior method, and many more of its assets pass our tests with the colliders it predicts. Moreover, for robot task generation, selecting assets by their interaction profiles greatly improves the success rate of trained policies.

**Key findings**

- **Finding**: 在 200 个人工标注资产上，SimSure 判定的精确率 88%、召回 96%，而 PhysX-Bench 等现有基准的精确率只有 48%–51%。
- **Inference**: 视觉逼真与物理可用是两件事，主流数据集缺失碰撞体与质量标注才是通过率低的主因，而不是模型本身不行。
- **Recommendation**: 把资产接进物理仿真前先跑行为校验并自动修碰撞体，未验证的资产直接用会让训练策略的成功率统计失真。

**Key figures**

*Framework - SimSure converts merely visually plausible 3D assets into assets that are also physically functional in simulation. It tests each asset against a behavior specification and provides refineme*

![SimSure: Towards Behavior Guarantees for Interactive 3D Assets - framework](res/2612.04156_framework.png)

*Result - The SimSure-100K dataset: 104,904 simulation-verified 3D assets, tested in MuJoCo and Newton simulators, each released with colliders, masses, and an interaction profile. Rows show public 3D*

![SimSure: Towards Behavior Guarantees for Interactive 3D Assets - result](res/2612.04156_result.png)

**Why this ranks #7**: 在八个公开 3D 数据集共 145K 个资产中只有 36% 能通过仿真行为校验，SimSure 用失败测试驱动碰撞体、静止姿态、质量与关节的定向修补，把通过率提到 80%（可动资产从 7.5% 提到 74%），并产出 104,904 个带碰撞体、质量与交互档案的验证资产。

---

### 8. Rover: Interaction-Preserving Video Reshooting

**arXiv**: [2612.04354](https://arxiv.org/abs/2612.04354) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, video-reshooting, novel-view-video, interaction-dynamics, i2v-generated-data, NVIDIA | **Categories**: cs.CV | **Pages**: 39

**Authors**: Chaoyue Song; Tianshi Cao; Kangxue Yin; Shengyu Huang; Tianchang Shen; Zan Gojcic; Fayao Liu; Guosheng Lin; Jiawei Ren

**Affiliation**: NVIDIA; Nanyang Technological University; A*STAR

**Abstract**

> Extending video reshooting from general scenes to object interactions requires preserving contact, motion, and object state across viewpoints. However, existing synchronized multi-view datasets offer limited coverage of interaction dynamics under diverse camera trajectories. We present Rover for interaction-preserving video reshooting. Our approach distills interaction and dynamics priors from a pretrained video generator through ObjAlive, a collection of 13.5K filtered videos produced via image-to-video generation. The collection covers contact-rich manipulation, fluid motion, deformation, topology changes, articulation, and appearance changes. We combine it with synchronized multi-view and real single-view videos to fine-tune a video diffusion model conditioned on source videos and target-view warps. Blinded four-way human evaluation favors Rover, which receives 71.6% and 63.6% of interaction-fidelity votes on held-out human-object interaction and robotic manipulation videos, respectively. Among the compared methods, Rover also achieves the best source-output consistency (MEt3R) in both domains and the best hand-pose consistency (PA-MPJPE) on human-object videos. These results indicate generalization to robotic manipulation without robot-specific fine-tuning. A controlled, step-matched ablation demonstrates the benefit of ObjAlive for preserving contact and non-rigid dynamics.

**Key findings**

- **Finding**: 步数对齐的受控消融显示，用 ObjAlive 训练的模型在 69.0% 的交互保真判断中占优，说明增益来自生成数据本身而不是额外训练量。
- **Inference**: 预训练视频生成器里已经隐含交互与动力学先验，把它蒸馏成单视角生成片段就能补齐真实多视角数据缺失的覆盖。
- **Recommendation**: 做视角重拍时把接触关系与物体状态作为主要评测维度，而不是只看视角一致性的几何指标。

**Key figures**

*Framework - Interaction-preserving video reshooting with Rover. Given an input video and a target camera trajectory, Rover synthesizes novel views while preserving human–object and robot–object interact*

![Rover: Interaction-Preserving Video Reshooting - framework](res/2612.04354_framework.png)

*Result - Rover fills missing regions and restores finger– handle contact.*

![Rover: Interaction-Preserving Video Reshooting - result](res/2612.04354_result.png)

**Why this ranks #8**: 用 ObjAlive 这 13.5K 条经筛选的图生视频蒸馏交互与动力学先验，Rover 在四路盲评中于人与物交互视频拿到 71.6% 的交互保真票、于机器人操作视频拿到 63.6%，且不需要任何机器人专项微调就能迁移。

---

### 9. CoLE: Coordinated Learning and Evolution of Acceleration Policies for Video Diffusion

**arXiv**: [2612.05037](https://arxiv.org/abs/2612.05037) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, video-diffusion, acceleration-policy, llm-agent, resolution-sparsity, cache-reuse, University of Electronic Science and | **Categories**: cs.AI, cs.CV | **Pages**: 21

**Authors**: Houze Zhu; Yuan Zhang; Tao Huang

**Affiliation**: University of Electronic Science and Technology of China; School of Computer Science, Peking University; Shanghai Jiao Tong University

**Abstract**

> Iterative denoising over long spatiotemporal sequences makes video diffusion inference prohibitively slow. While coordinating resolution scheduling, sparse attention, and prediction reuse promises substantial speedups, existing methods rely on isolated heuristics, static recipes, or deployment-level stacks, failing to address decisions that are both sample-dependent and sequentially coupled. We introduce CoLE (Coordinated Learning and Evolution), a two-stage framework that pairs sample-adaptive policy learning with trajectory-level program evolution. First, we design a shared, state-conditioned base controller trained on matched counterfactual trajectories to capture sample and phase preferences. Because combinatorial rollout costs force supervision to isolate mechanisms against fixed plans and miss joint cross-mechanism trade-offs, CoLE freezes this learned base and uses an offline LLM agent to evolve a coordinating conditional rule program. From execution feedback, the agent proposes joint edits, evaluates candidates with downstream decisions recomputed on complete trajectories, and adapts search guidance, while deployment incurs zero LLM overhead. On Wan2.1-T2V-1.3B, CoLE achieves 5.91$\times$ and 6.59$\times$ end-to-end speedups over Native Wan on VBench and EvalCrafter with under a 0.2-point VBench drop and a 1-point EvalCrafter gain, cutting latency by nearly 30% beyond our fully learned variant and transferring to CogVideoX-2B and Wan2.2-TI2V-5B. Project page: https://atsusawa.github.io/CoLE.

**Key findings**

- **Finding**: 完全学得的 CoLE-L 端到端 43.292 秒、82.274 分；再让离线 LLM 演化条件规则程序后降到 30.604 秒、82.254 分，延迟再降 29.31%。
- **Inference**: 三个加速维度互相耦合，单轴方法在表 1 里只能拿到 1.5–1.9 倍，联合决策必须以整条去噪轨迹为反馈。
- **Recommendation**: 复现时先固定分辨率-稀疏性基座、只让离线搜索调程序规则，可以避开组合空间里昂贵的滚动评估。

**Key figures**

*Framework - The overview of CoLE. (a) Learning supplies state- conditioned actions; offline program evolution refines their joint execution with prediction reuse using measured quality, latency, and tra*

![CoLE: Coordinated Learning and Evolution of Acceleration Policies for Video Diffusion - framework](res/2612.05037_framework.png)

*Result - CoLE framework. Learning: matched text–noise trajectories supply conditional action targets. The three readouts depict CoLE-L; CoLE retains the frozen resolution–sparsity base and selects ca*

![CoLE: Coordinated Learning and Evolution of Acceleration Policies for Video Diffusion - result](res/2612.05037_result.png)

**Why this ranks #9**: 在 Wan2.1-T2V-1.3B 上同时调度分辨率、稀疏注意力与预测复用，端到端加速 5.91 倍（VBench）与 6.59 倍（EvalCrafter），VBench 总分只从 82.439 降到 82.254，而离线演化用掉的 LLM 在部署期完全不出现。

---

### 10. REPR: Representation Reconstruction for End-to-End Tuning with Latent Diffusion Models

**arXiv**: [2612.05496](https://arxiv.org/abs/2612.05496) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, latent-diffusion, end-to-end-tuning, semantic-supervision, vae-reconstruction, gfid, PCA Lab | **Categories**: cs.CV | **Pages**: 19

**Authors**: Haowen Cui; Ge Wu; Shuo Chen; Jiajun Zhu; Chuanye Wang; Bo Dai; Xiang Li; Jun Li; Jian Yang

**Affiliation**: PCA Lab, Nanjing University of Science and Technology; VCIP, Nankai University; School of Intelligence Science and Technology, Nanjing University; Afrai; Beihang University

**Abstract**

> Representation alignment has emerged as an effective approach for end-to-end training of latent diffusion models. However, semantic supervision from pretrained visual representations in existing end-to-end methods is confined to specific components of latent diffusion models. In this paper, we introduce REPresentation Reconstruction (REPR), a new framework for end-to-end training that extends pretrained semantic supervision throughout the entire latent diffusion pipeline. REPR augments input images with learnable tokens and jointly encodes them using an VAE. The VAE is trained to reconstruct not only the image but also its pretrained visual representations, encouraging the latent space to retain semantic information alongside visual details. During denoising, REPR further aligns features of the clean latent estimated from the predicted velocity with the pretrained visual representations. These objectives together promote semantic consistency across autoencoding and denoising. On ImageNet at 256$\times$256 resolution, REPR achieves a gFID of 2.76 without classifier-free guidance after only 80 end-to-end training epochs. Moreover, REPR demonstrates remarkable convergence acceleration, achieving 80$\times$ and 35$\times$ faster training than SiT and REPA, respectively.

**Key findings**

- **Finding**: 同样训 80 epoch，REPR 把 REPA-E 的 gFID 从 4.07 降到 2.76；REPR 训 40 epoch 的 3.54 已经超过 REPA 训 800 epoch 的 5.90。
- **Inference**: 语义监督只挂在潜扩散的局部组件上会造成监督浪费，把表征重建推到整条管线才能真正加速收敛。
- **Recommendation**: 复现端到端潜扩散时优先补齐 VAE 侧的表征重建损失，否则端到端训练的算力预算会被浪费掉。

**Key figures**

*Framework - Overview of REPR for end-to-end training of VAE and diffusion model. (a) Traditional latent diffusion models only update the diffusion model with a frozen VAE. (b) REPA-E unlocks end-to-end*

![REPR: Representation Reconstruction for End-to-End Tuning with Latent Diffusion Models - framework](res/2612.05496_framework.png)

*Result - Architecture of REPR. The VAE jointly encodes the concatenation between the input image and learnable tokens into a latent, from which its decoder reconstructs both the image and pretrained*

![REPR: Representation Reconstruction for End-to-End Tuning with Latent Diffusion Models - result](res/2612.05496_result.png)

**Why this ranks #10**: 把预训练视觉表征的重建监督铺满整条潜扩散管线：VAE 侧同时重建图像与表征，去噪侧再对齐由预测速度估出的干净潜变量，ImageNet 256×256 端到端训练 80 epoch 就拿到无 CFG 的 gFID 2.76，比 SiT 与 REPA 的收敛分别快 80 倍与 35 倍。

---

### 11. DDMD-V: Distilling Uniform Discrete Diffusion Models into a One-Step Video Generator

**arXiv**: [2612.06298](https://arxiv.org/abs/2612.06298) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, discrete-diffusion, one-step-distillation, adversarial-regularization, fsq-tokenizer, video-generation, National University of Singapore | **Categories**: cs.CV, cs.LG | **Pages**: 20

**Authors**: Jinbin Bai; Yuanzhi Zhu; Zheng Lu; Aosong Feng; Zijian Zhou; Jason Li; Ming-Hsuan Yang

**Affiliation**: National University of Singapore; École Polytechnique; University of California, Merced

**Abstract**

> Discrete diffusion has emerged as a competitive paradigm for visual generation, yet high-quality generation still relies on repeated refinement steps, limiting its use in low-latency interactive video generation. Compressing this process into a single forward pass is particularly challenging for video, where tens of thousands of categorical variables must jointly establish coherent spatial structure and temporal dynamics without subsequent correction. In this work, we present DDMD-V, to our knowledge the first one-step distillation framework for uniform discrete diffusion video generation. DDMD-V extends on-policy distribution matching to the uniform discrete diffusion setting, using student-induced intermediate states along the teacher's metric-dependent corruption path. To complement token-level distribution matching, we further introduce spatiotemporal adversarial regularization in the FSQ embedding space, providing a learned signal over multi-token spatial and temporal configurations. Distilled from URSA-1.7B, our student Mei generates a 49-frame $320\times512$ video comprising 33,280 discrete tokens in a single network forward pass. It achieves a VBench Total of 82.25 compared with 81.75 for the 50-step teacher, while reducing the number of function evaluations (NFEs) from 100 to one when counting the teacher's conditional and unconditional guidance branches. With BF16 inference, Mei reaches a generation throughput of more than 50 video frames per second on a single H200 GPU. These results demonstrate that a strong discrete video diffusion model can be distilled into a one-step generator with comparable performance, providing a promising path toward low-latency generative video models.

**Key findings**

- **Finding**: 把教师的采样器直接截断到 1 步只有 58.56 分、4 步 61.52 分，而蒸馏后的学生一次前向就到 82.25 分。
- **Inference**: 视频一步生成的难点不在步数而在多 token 的时空组合，只有逐 token 的分布匹配不够，必须在 FSQ 空间补一条对抗信号。
- **Recommendation**: 评估一步视频生成时不要拿截断教师当基线，那反映的是能力上限而不是蒸馏方法的上限。

**Key figures**

*Framework - Comparisons with the teacher. Left: VBench score versus number of function evaluations (NFEs). Our Discrete Distribution Matching Distillation for Video (DDMD-V) achieves 82.25 VBench (Huang*

![DDMD-V: Distilling Uniform Discrete Diffusion Models into a One-Step Video Generator - framework](res/2612.06298_framework.png)

*Result - Overview of DDMD-V. The one-step student maps a uniform categorical source ξ ∼Unif([K])N to logits zθ. The two training branches share the one-step student but use in- dependent minibatches.*

![DDMD-V: Distilling Uniform Discrete Diffusion Models into a One-Step Video Generator - result](res/2612.06298_result.png)

**Why this ranks #11**: 首个面向均匀离散扩散视频的一步蒸馏框架，把 URSA-1.7B 蒸馏成单次前向的学生模型 Mei：49 帧 320×512、33,280 个离散 token 一次生成，VBench 总分 82.25，反而略高于 50 步教师的 81.75。

---

### 12. Unified Continuous Diffusion for Multimodal Modeling

**arXiv**: [2612.06732](https://arxiv.org/abs/2612.06732) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, unified-multimodal, continuous-diffusion, text-generation, multimodal-pretraining, KAIST | **Categories**: cs.AI, cs.LG | **Pages**: 29

**Authors**: Jiho Park; Sanghyun Lee; Junwan Kim; Seonghu Jeon; Seungyeon Back; Jungbin Cho; Deva Ramanan; Seungryong Kim

**Affiliation**: KAIST; New York University; Hanyang University; University of Pennsylvania; Carnegie Mellon University

**Abstract**

> Recent unified multimodal models (UMMs) unify the modalities but not how they are generated: they model language with autoregressive next-token prediction and vision with continuous diffusion, two distinct objectives that can compete during joint training. Advances in continuous diffusion language models have recently made it practical to generate text much like images, by denoising continuous text latents in parallel. We study \textbf{Unified Continuous Diffusion}, a UMM that generates both text and images with continuous diffusion, examining whether it eases this competition and how its language modeling behaves on multimodal tasks. Comparing it with autoregressive and discrete diffusion language modeling under controlled pretraining from scratch, we find that (i) unifying the generative modeling eases joint optimization, aligning language and vision gradients, and the model also achieves better visual generation than both baselines (74.0 vs.\ 65.2 on DPG-Bench for autoregressive); (ii) continuous diffusion and autoregressive language modeling excel at different tasks: Unified Continuous Diffusion leads on VQA, especially on Vision-Centric benchmarks (+13.2 points), while autoregressive modeling leads on language generation, short captioning, and OCR; and (iii) Unified Continuous Diffusion fills longer captions with visual detail, whereas autoregressive captions plateau and become repetitive (CAPTURE +1.9 vs.\ $-$0.2 from 128 to 256 tokens; 4-gram repetition 0.4\% vs.\ 47.0\% at 256 tokens). We further analyze inference-time control and the choice of language latent space.

**Key findings**

- **Finding**: 去噪步数从 64 增到 128 时连续扩散语言模型的困惑度从 23.54 降到 15.7，逼近自回归的 14.68；VQA 均分 24.60 对自回归 21.92。
- **Inference**: 两种模态共用一套连续扩散目标后不再用不同预测目标互相抢梯度，视觉理解一侧的收益尤其明显。
- **Recommendation**: 做统一多模态模型时，如果没法为文本单独留自回归分支，就先把去噪步数调够，否则会低估连续扩散的语言能力。

**Key figures**

*Framework - Unified Continuous Diffusion denoises both text and image latents with continuous diffusion, whereas Hybrid, a widely used design [14, 26, 65, 101, 114], generates text autoregressively inst*

![Unified Continuous Diffusion for Multimodal Modeling - framework](res/2612.06732_framework.png)

*Result - Unified Continuous Diffusion for three multimodal tasks. A shared multimodal transformer iteratively denoises noisy target latents given clean condition latents, using modality-specific enco*

![Unified Continuous Diffusion for Multimodal Modeling - result](res/2612.06732_result.png)

**Why this ranks #12**: 文本与图像都用连续扩散生成的多模态模型：同样 1.3B 骨干、30B token 从零训练后，视觉生成 DPG-Bench 达 74.0（自回归基线 65.2），在偏视觉的 VQA 基准上领先自回归 13.2 分。

---

### 13. Code-As-Policy Towards Agentic Generative Intelligence

**arXiv**: [2612.06940](https://arxiv.org/abs/2612.06940) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_generation` | **Tags**: AIGC-visual, code-as-policy, ml-llm-planning, structural-control, visual-generation, training-free, Google | **Categories**: cs.CL, cs.CV | **Pages**: 44

**Authors**: Chengzu Li; Shasha Li; Seokhwan Kim; Hejie Cui; Ziyu Guo; Ivan Vulić; Igor Shelvinskyi; Anna Korhonen; Sercan O Arik

**Affiliation**: Google; University of Cambridge; The Chinese University of Hong Kong

**Abstract**

> Visual generative models produce realistic images but often struggle with precise spatial and quantitative reasoning. Executable code offers complementary structural control but remains less suited to rendering photorealistic details. We investigate the potential and limitations of the code-as-policy paradigm for visual generation, instantiating a training-free framework (CAP) that uses coding MLLMs to compile state and its transitions into executable code and renders visual drafts to guide visual generators. Across four generation and editing benchmarks, CAP improves macro-average strict accuracy by 7.1 percentage points over text planning with a single visual-generator call, while matching iterative pixel reflection with fewer generation calls. We further systematically examine the bottlenecks of current models across the pipeline: coding MLLMs struggle with visual-to-code spatial grounding, visual critics misjudge abstract drafts, and iterative refiners fail to predict the effects of code modifications, often stalling in ineffective loops. These findings reveal a gap between the precision of executable representations and current models' ability to exploit them. Finally, to overcome this bottleneck, we extend CAP to a training framework for video generation, enabling caption-free training through programmatic trajectories distilled from raw robotic videos.

**Key findings**

- **Finding**: 在需要精确空间反演的 3D 重建子集上，未路由的 2D 草图反而落后于文本规划（67.8% 对 73.3%），换成 3D 视角画布后 RISEBench 空间分从 80.60% 升到 87.75%。
- **Inference**: 代码草图在强结构约束任务上有优势，但平面画布表达不了视角变化，选错表征会让草图变成负资产。
- **Recommendation**: 接入代码路线时先在沙箱里校验缩放、穿模与悬空，把渲染失败的草图挡在生成器之外。

**Key figures**

*Framework - Overview of Code-as-Policy (CAP) for visual generation and editing. A coding MLLM compiles instructions into executable code to render structural drafts that guide a visual generator. For e*

![Code-As-Policy Towards Agentic Generative Intelligence - framework](res/2612.06940_framework.png)

*Result - The Code-as-Policy (CAP) pipeline. CAP decouples reasoning from pixel synthesis via three stages: adaptive routing across representations, program synthesis with code-space verification, an*

![Code-As-Policy Towards Agentic Generative Intelligence - result](res/2612.06940_result.png)

**Why this ranks #13**: 让编程视觉语言模型把指令编译成可执行代码、渲染出结构草图再交给视觉生成器：四个生成与编辑基准上单次生成器调用的宏平均严格准确率比文本规划高 7.1 个百分点，同时用更少的生成调用就追平了迭代式像素反思。

---

## AIGC 编辑（指令编辑 / 修补 / 个性化） · `aigc_editing` (4 papers)

4 篇打满基准（3 篇 rel≥9 + 1 篇 rel8）。ScaleSR 把尺度错配解在网络内部——自注意力限制在训练尺度的滑窗、交叠视图预测匹配约束共享区域，只在 512×512 补丁微调就能整图恢复 4K、比 one-step VOSR 快 3.8 倍，单卡一次前向可做 10240×10240。抠图：STM 用指令引导编辑模型生成两张换底色视图做合成三角测量，四个合成场景把 alpha MAE 从 0.2023 降到 0.0022，比 trimap 闭式抠图低 25 倍。加速：REVE 用预测速度与重建参考图速度的一致性区分编辑区与非编辑区，在三个编辑模型上取得 2.54 到 2.73 倍加速。第 4 篇是本方向唯一的 rel8：用自动 lip reader 的似然作损失微调 LatentSync 1.6，60 句未见句子的 WER 从 75% 与 78% 降到 22% 与 32%，并给出 73 美元的 GPU 成本核算。

### 14. ScaleSR: Tiling-Free 4K Super-Resolution via Scale-Aligned One-Step Pixel Diffusion

**arXiv**: [2612.01466](https://arxiv.org/abs/2612.01466) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-visual, super-resolution, pixel-diffusion, sliding-window-attention, tiling-free, one-step, Sun Yat-sen University | **Categories**: cs.CV | **Pages**: 21

**Authors**: Jiangang Wang; Wenqi Ren; Yuning Cui; Shangquan Sun; Xiaochun Cao

**Affiliation**: Sun Yat-sen University; Technical University of Munich; Nanyang Technological University

**Abstract**

> Pretrained diffusion priors drive most recent progress in real-world image super-resolution (Real-ISR). However, pretrained backbones operate at a limited native resolution, and direct 4K training suffers from prohibitive computational cost and data scarcity. Consequently, Real-ISR models are fine-tuned only on small patches, leaving a train-test scale mismatch when restoring a whole 4K image. Most existing methods work around this mismatch with tiled inference, which processes each tile at the training scale. The price is that the model runs separately on every tile without cross-region interaction and repeats computation in overlapping areas. In this paper, we propose ScaleSR, a one-step pixel diffusion transformer that resolves this scale mismatch inside the network to restore whole 4K images without tiling. Specifically, Scale Localized Restoration confines self-attention to sliding windows at the training scale and derives the resolution-dependent noise-scale condition from the window rather than the full image. To further improve restoration quality on whole 4K images, Inter View Prediction Matching trains on pairs of overlapping views and encourages their predictions to agree in the shared region. At the output stage, Variable Euler Step replaces the full Euler step of one-step x-prediction with an adaptive step size across frequency bands and spatial positions. Extensive experiments show that ScaleSR, fine-tuned only on 512x512 patches, achieves leading perceptual quality from 512x512 to 4K and restores a 4096x4096 image 3.8x faster than one-step VOSR. Beyond 4K, a single GPU suffices to restore a whole 10240x10240 image in one forward pass. The project page is available at https://w-jg.github.io/ScaleSR/.

**Key findings**

- **Finding**: 整图一次前向比同模型的重叠混合分块快 5.3 倍且 FLOPs 少 3.5 倍，单张 A100 还能在 21.2 秒内完成 10240×10240 的整图恢复。
- **Inference**: 分块推理的接缝与重复计算都源于块内独立处理，把注意力约束和条件都对齐到训练尺度就能彻底免掉分块。
- **Recommendation**: 只训 512 补丁时必须同时启用窗口注意力和窗口级噪声条件，单独用任一个在 4K 上 PSNR 会掉 3.5–4.4 dB。

**Key figures**

*Framework - ScaleSR restores whole 4K images without tiling, faster than all baselines and with leading perceptual quality. (a) Tiled OSEDiff leaves seams at its latent tile borders, marked by red ticks*

![ScaleSR: Tiling-Free 4K Super-Resolution via Scale-Aligned One-Step Pixel Diffusion - framework](res/2612.01466_framework.png)

*Result - Overview of ScaleSR. (a) A pixel diffusion transformer with LoRA restores the whole input y in a single forward pass. Its full attention, O(N 2), is replaced by sliding-window attention, O(N*

![ScaleSR: Tiling-Free 4K Super-Resolution via Scale-Aligned One-Step Pixel Diffusion - result](res/2612.01466_result.png)

**Why this ranks #14**: 只在 512×512 补丁上微调，靠滑窗注意力加上窗口匹配的噪声尺度条件在网络内部解决训练与推理的尺度错配，整幅 4096×4096 图像一次前向恢复，比一步式 VOSR 快 3.8 倍，且在 12 项指标中的 11 项上得分更高。

---

### 15. Synthetic Triangulation Matting for Translucent Color-Key Assets

**arXiv**: [2612.02063](https://arxiv.org/abs/2612.02063) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-visual, alpha-matting, color-key, instruction-editing, triangulation, translucent-assets, Miyang Technology (Shanghai) Co. | **Categories**: cs.CV | **Pages**: 12

**Authors**: Muting Wang; Yicheng Xu; Jiayin Chen

**Affiliation**: Miyang Technology (Shanghai) Co., Ltd.; Key Laboratory of System Software (Chinese Academy of Sciences); Institute of Software, Chinese Academy of Sciences; University of Chinese Academy of Sciences; Shanghai Jiao Tong University

**Abstract**

> Translucent structures such as veils, glassware, and thin fabrics cannot be uniquely separated from a single uniform screen because three RGB channels must specify both foreground color and alpha. Classical triangulation resolves this ambiguity by photographing the subject against two known backgrounds, yet pre-generated illustration assets exist on one screen and cannot be reshot. We propose Synthetic Triangulation Matting (STM), a multi-observation method that prompts an instruction-guided image editing model for two recolored-screen views rather than an alpha channel. STM measures the realized screen colors, filters geometric drift via similarity registration, gates local edits by orthogonal residuals, and solves a weighted joint objective anchored on the original screen image. On four synthetic scenes with ground-truth alpha, joint STM lowers alpha MAE from 0.2023 to 0.0022 relative to a single-key baseline and achieves 25 times lower alpha MAE than trimap-assisted closed-form matting. Under identical gates, the weighted three-view joint objective suppresses opaque ghosts by more than an order of magnitude relative to pairwise consensus estimation, and doubling the weight on the original image reduces alpha MAE by a further 9-18% under perturbed edits. On a real veil and umbrella, joint STM keeps the layer translucent (0.258-0.298 transmission), whereas single-image baselines solve it as a nearly opaque green sheet (0.015-0.084 transmission and at least 2.7 times higher green excess per asset). An audit of real edits shows that the editor preserves opaque edges (F1 0.939-0.981) yet can repaint up to 36.5% of opaque pixels, so structure checks and ghost-sensitive gating are both required.

**Key findings**

- **Finding**: 真实薄纱与雨伞上联合 STM 保持 0.258–0.298 的透射率，单图基线则解成几乎不透明的绿板（0.015–0.084），每个资产的绿边过剩至少高 2.7 倍。
- **Inference**: 半透明层在单色幕下存在本质歧义，但只要多观察一个已知背景就能恢复唯一解，编辑模型正好能提供这第二次观察。
- **Recommendation**: 从编辑模型取第二视图时必须实测幕布颜色并用正交残差做门控，否则幕布颜色会被带进前景。

**Key figures**

*Result - Overview of the STM pipeline. Starting from a single green-screen image I0 and two edited views I1, I2, STM measures realized screen colors from borders, aligns each view by similarity regis*

![Synthetic Triangulation Matting for Translucent Color-Key Assets - result](res/2612.02063_result.png)

**Why this ranks #15**: 半透明前景在单一绿幕下本就不可辨识，论文让指令编辑模型把同一张图重绘成两块改色背景的视图再做三角测量：四个带真值的合成场景上 alpha 平均绝对误差从单键基线的 0.2023 降到 0.0022，比 trimap 辅助的闭式抠图还低 25 倍。

---

### 16. REVE: Region-Aware Velocity Extrapolation for Accelerated Image Editing

**arXiv**: [2612.07412](https://arxiv.org/abs/2612.07412) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-visual, image-editing, training-free, flow-matching, region-partition, latency, School of Computer Science | **Categories**: cs.CV | **Pages**: 22

**Authors**: Jingxuan He; Siyu Xu; Yunke Wang; Chang Xu

**Affiliation**: School of Computer Science, The University of Sydney

**Abstract**

> Instruction-based image editing models produce high-quality edits but often incur substantial inference latency due to repeated evaluations of diffusion transformers. Existing training-free acceleration methods reduce this inference cost by reusing cached velocities or rescaling their magnitudes at skipped timesteps, but these approximations often compromise fine detail. We observe that velocity extrapolation improves fine detail in edit regions but introduces artifacts in non-edit regions, while velocity reuse helps preserve non-edit content. Building on this insight, we propose REgion-aware Velocity Extrapolation (REVE), a training-free framework that approximates velocities at skipped timesteps in a region-aware and temporally adaptive manner. REVE distinguishes edit from non-edit regions by measuring agreement between predicted velocities and reference velocities that reconstruct the reference image. At skipped timesteps, REVE reuses velocities in non-edit regions and extrapolates velocities in edit regions, with a time-dependent weight that progressively strengthens extrapolation as denoising advances from structure formation to detail refinement. Experiments with Step1X-Edit, Boogu-Image-0.1-Edit, and LongCat-Image-Edit on GEdit-Bench and GIE-Bench show that REVE achieves $2.54$--$2.73\times$ speedups, matching or exceeding those of the compared training-free acceleration methods. Among these methods, REVE achieves the best semantic consistency, perceptual quality, and detail fidelity, together with the highest pixel-level and perceptual similarity to the unaccelerated results.

**Key findings**

- **Finding**: Step1X-Edit 加 GEdit-Bench 上，REVE 把细节保真从 0.068 降到 0.046、LPIPS 从 0.060 降到 0.049、PSNR 从 30.84 升到 31.79，加速比同时从 2.45 倍提到 2.68 倍。
- **Inference**: 跳步期间编辑区与非编辑区的速度演化方向相反，用同一种近似必然一边丢细节一边在场景里造出伪影。
- **Recommendation**: 给编辑模型做训练无关加速时，先做区域划分再分别选复用或外推，收益比统一外推稳定得多。

**Key figures**

*Framework - Effect of velocity variation on accelerated image editing. Top: An example of a local edit. Ignoring velocity variation preserves the non-edit region but smooths the croissant texture, where*

![REVE: Region-Aware Velocity Extrapolation for Accelerated Image Editing - framework](res/2612.07412_framework.png)

*Result - Overview of our framework. Top left: Illustration of a full-image model evaluation. Top right: Region partitioning thresholds the agreement scores between predicted and reference velocities*

![REVE: Region-Aware Velocity Extrapolation for Accelerated Image Editing - result](res/2612.07412_result.png)

**Why this ranks #16**: 用预测速度与重构参考图速度的吻合度把 token 分成编辑区与非编辑区：前者外推、后者复用，在 Step1X-Edit、Boogu-Image-0.1-Edit 与 LongCat-Image-Edit 上取得 2.54–2.73 倍加速，同时语义一致性、感知质量与细节保真都是最好。

---

### 17. Lip Readers Are Good Teachers but Blind Critics: Lip-Reading-Supervised Latent Diffusion for a Photoreal Digital Human

**arXiv**: [2612.05183](https://arxiv.org/abs/2612.05183) | **Score**: 8.3 (relevance 8 x 0.7 + quality 9 x 0.3) | **Direction**: `aigc_editing` | **Tags**: AIGC-visual, lip-sync, latent-diffusion, lip-reading-loss, digital-human, av-hubert, Aifnet | **Categories**: cs.CV, cs.GR, cs.LG | **Pages**: 24

**Authors**: Kaloyan Chernev

**Affiliation**: Aifnet

**Abstract**

> We make the mouth of a photoreal game-engine character (a MetaHuman) readable by fine-tuning a latent-diffusion lip-sync model, LatentSync 1.6, with the loss of an automatic lip reader. The lip reader scores a one-step estimate of the clean frames. Alongside it are a regulariser towards the stock model, a temporal term and a mouth reconstruction term. Two readers score the muted video: the optimisation reader (auto_avsr) and a judge from another model family (AV-HuBERT). Comparisons are paired per clip in reader likelihood, on test sets that are each read once and then retired. On 60 Harvard sentences, written by others and unseen during development, the plain render has 75%/78% word error (auto_avsr/AV-HuBERT), stock LatentSync 54%/67%, and the final system 22%/32%. A control trained identically but without the lip-reading term reads 68%/77%, against 21%/31% with it. The gain comes from the lip reader, not from adapting to the character. The readers are good teachers but blind critics. A person watching the outputs reported flicker, a twitch, a lack of expression and a smudged mouth interior. At the size first noticed, calibrated versions of these defects move the readers by at most 0.03 nats, against a fine-tuning gain of over 1 nat, and blurring the plain render's mouth makes it more readable. We trace the twitch to LatentSync's per-frame face alignment and fix it with temporal smoothing. Seams, stutter and the mouth interior are fixed with temporal co-denoising, native-rate rendering and a reconstruction term on renders lit to show the teeth, with no net loss of readability. The study covers one character, one voice and one non-blind viewer, with no human study. We document the full protocol and recipe, which used 73 US dollars of rented GPU time.

**Key findings**

- **Finding**: 把观感缺陷校准成读者分数后，唇读器最多只移动 0.03 nat，而微调本身带来超过 1 nat 的增益；整套配方只花了 73.34 美元租用 GPU。
- **Inference**: 唇读器是只好老师却是坏评委——它能约束嘴型，却判断不了闪烁、口内涂抹这类渲染缺陷。
- **Recommendation**: 训唇同步模型时把读者当奖励函数而不是验收标准，视觉伪影要靠时序平滑与渲染侧单独修。

**Key figures**

*Framework - One validation frame (line h9) at four stages, with mouth close-ups below. (a) Unreal render under the reader-preferred lighting (Section 8): a key light 60◦above the face and no fill. (b) A*

![Lip Readers Are Good Teachers but Blind Critics: Lip-Reading-Supervised Latent Diffusion for a Photoreal Digital Human - framework](res/2612.05183_framework.png)

*Result - Pipeline. Engine stages (blue) render the character speaking; neural stages (orange) redraw the lower face from the audio, using the render itself as reference.*

![Lip Readers Are Good Teachers but Blind Critics: Lip-Reading-Supervised Latent Diffusion for a Photoreal Digital Human - result](res/2612.05183_result.png)

**Why this ranks #17**: 用自动唇读器给 LatentSync 1.6 加监督：60 句由他人撰写、开发期未见的 Harvard 句子上，词错误率从原始渲染的 75%/78% 降到 22%/32%（auto_avsr/AV-HuBERT），而去掉唇读项的对照组只能到 68%/77%。

---

## 面向视觉生成的 RL 与奖励模型 · `aigc_rl` (3 papers)

3 篇都在改「奖励从哪来」。4DAnything 把预训练单图 3D 生成模型改造成前馈 4D 重建，并用自己的采样做 online DPO 降低伪真值误差。TextFulfill 把字符级准确率、逐文本项完整匹配与图像级文本合规组合成后训练奖励去训信息图生成模型 SenseNova-U1.5，图像级合规率中文从 31.25% 升到 37.50%、英文从 22.50% 升到 35.00%，并配了 200 对中英场景的 InfoGraphBench。TIDE 让美学与真实感两个教师在不同去噪时间窗分别做 RL，再用时间步调度的 on-policy 蒸馏融进单个 FLUX 文本生图模型，并证明这个迭代过程本身在改进合成奖励。

### 18. 4DAnything: Generalizable Feed-Forward 4D Reconstruction In-The-Wild

**arXiv**: [2612.02443](https://arxiv.org/abs/2612.02443) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_rl` | **Tags**: AIGC-visual, 4d-reconstruction, direct-preference-optimization, feed-forward, gaussian-splatting, pseudo-ground-truth, Carnegie Mellon University | **Categories**: cs.CV | **Pages**: 20

**Authors**: Nathalie Claire Chang; Yehonathan Litman; Xiaoxuan Ma; Nicolás Ugrinovic; Fernando De la Torre; Kris Kitani; Shubham Tulsiani

**Affiliation**: Carnegie Mellon University

**Abstract**

> We present 4DAnything, a feed-forward generative model that reconstructs complete 4D object geometry, appearance, deformation, and camera-space transformation from casually captured monocular videos. While optimization-based methods can reconstruct dynamic objects from real-world videos, they require costly per-sequence optimization; conversely, feed-forward alternatives enable efficient inference, but learn only from synthetic 4D assets and do not recover the object's camera-space motion, limiting their robustness on real videos. To bridge this gap, 4DAnything adapts a pretrained single-image 3D generative model to video by introducing cross-frame information sharing during generation and decoding to reason about the complete object and its motion, and extends data-driven training to real-world videos reconstructed offline by test-time optimization. First, we preserve the pretrained 3D prior knowledge and reuse the model's self-attention to attend across frames, so that per-frame shape, appearance, and camera-space transformation stay coherent over time and regions visible in one frame inform those occluded in others. Second, the pretrained decoder is adapted to aggregate per-frame latents into a single set of canonical Gaussians and deformations, producing one consistent object with geometry and appearance correspondence across the video. Finally, to learn from diverse real-world data, we run test-time optimization offline to obtain large scale 4D pseudo-ground truth from videos in-the-wild, and use online direct preference optimization to score 4DAnything's own samples, reducing errors inherited from the pseudo-ground truth. Our method demonstrates state-of-the-art reconstruction performance on diverse sequences with complex motion, occlusions, and scene clutter, outperforming prior work on both synthetic and in-the-wild benchmarks. We will publicly release our code, model and data.

**Key findings**

- **Finding**: 消融显示去掉野外数据后 FVD 升到 362.8，而去掉 DPO 的版本偏好胜率只有 55.2%，低于去掉野外数据时的 62.8%。
- **Inference**: 前馈 4D 模型的瓶颈是伪真值带来的系统性误差，单纯扩数据消不掉，只有让模型自己的样本参与排序才能压下去。
- **Recommendation**: 评估前馈 4D 重建时把优化式教师的结果当作上界参考而不是可达目标，并单独报告跟踪类指标如 APD。

**Key figures**

*Framework - Feed-Forward Complete 4D Reconstruction on In-the-Wild Videos. Given a casually captured monocular video of a scene with dynamic objects, 4DAnything reconstructs complete 4DGS assets, includ*

![4DAnything: Generalizable Feed-Forward 4D Reconstruction In-The-Wild - framework](res/2612.02443_framework.png)

*Result - Overview of 4DAnything. (Top) Given a video I with object masks M and pointmaps P, our generative model pθ predicts a 4D object in a single forward pass. Each Ti places the deformed G⋆into t*

![4DAnything: Generalizable Feed-Forward 4D Reconstruction In-The-Wild - result](res/2612.02443_result.png)

**Why this ranks #18**: 前馈 4D 生成模型用跨帧注意力复用单图 3D 先验，并在线用直接偏好优化给自己的样本打分以压掉伪真值的偏差，在合成与野外基准上重建与跟踪指标超过既有工作，比生成其训练数据的优化式方法快约 10 倍。

---

### 19. Beyond Character Accuracy: Rewarding Complete Text in Infographic Image Generation

**arXiv**: [2612.05535](https://arxiv.org/abs/2612.05535) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_rl` | **Tags**: AIGC-visual, reward-model, text-rendering, infographic, post-training, compliance-rate, Ant Group | **Categories**: cs.AI | **Pages**: 20

**Authors**: Zhaoran Zhao; Bing Ma; Yingjie Yin; Shihao Wang; Chenguang Ma

**Affiliation**: Ant Group

**Abstract**

> Reliable infographic generation requires each requested text item to be rendered exactly as specified, with the correct number of occurrences and no extra text. Yet high character-level scores can conceal failures to meet these requirements in individual images. We propose TextFulfill, a post-training reward that combines character-level accuracy, exact text-item completion with equal weight per item, and image-level text compliance. It prioritizes fully compliant outputs while providing graded feedback for partial progress. We also introduce InfoGraphBench, which comprises 200 paired Chinese-English functional-page scenarios. Its evaluation protocol measures character-level matching (NCM-F1), exact text-item completion (NSEM), and image-level text compliance (NIEC) separately. We combine TextFulfill with style and palette rewards to post-train SenseNova-U1.5, yielding InfoNet, which raises the image-level text compliance rate on InfoGraphBench from 31.25% to 37.50% for Chinese prompts and from 22.50% to 35.00% for English prompts. InfoNet also achieves leading or competitive results on every reported metric across seven public text-rendering benchmarks, supporting the approach's effectiveness in diverse text-rendering settings, including dense layouts and bilingual long text. Controlled reward comparisons and ablations demonstrate the benefit of explicitly rewarding image-level text compliance, and experiments on additional generation backbones support the transferability of TextFulfill.

**Key findings**

- **Finding**: InfoNet 的字符级 NCM-F1 相对基线只动了不到 0.04 分，图像级合规率却相对提升 20.0%（中文）与 55.6%（英文），字符分数确实掩盖了整项缺失。
- **Inference**: 把奖励从字符匹配改成“每条目标等权 + 整项完成”，能直接对准用户真正在意的文本是否被完整交付。
- **Recommendation**: 评测文本渲染时同时报字符级 F1、文本项完成率与图像级合规率，只看字符级分数会得到过于乐观的结论。

**Key figures**

*Framework - Text errors despite high character coverage. Each pair shares a prompt and seed. (a) SN-U1.5 repeats“me”and matches only two of the three displayed targets (NSEM 6.67). (b) A mal- formed phr*

![Beyond Character Accuracy: Rewarding Complete Text in Infographic Image Generation - framework](res/2612.05535_framework.png)

*Result - TextFulfill and the full training reward. OCR extracts text and bounding boxes from each generated image; exclusive matching to the requested targets provides a shared correspondence for the*

![Beyond Character Accuracy: Rewarding Complete Text in Infographic Image Generation - result](res/2612.05535_result.png)

**Why this ranks #19**: 把字符级准确、文本项整项完成与图像级文本合规按每项等权组合成 TextFulfill 奖励去后训练 SenseNova-U1.5：InfoGraphBench 的 200 个中英功能页场景上，中文图像级合规率从 31.25% 提到 37.50%，英文从 22.50% 提到 35.00%。

---

### 20. TIDE: Time-Decoupled Iterative On-Policy Distillation for Aesthetics and Realism in Text-to-Image Generation

**arXiv**: [2612.06998](https://arxiv.org/abs/2612.06998) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `aigc_rl` | **Tags**: AIGC-visual, reinforcement-learning, on-policy-distillation, aesthetic-reward, realism-reward, flow-matching, Institute of Automation | **Categories**: cs.CV | **Pages**: 11

**Authors**: Yushuai Song; Weining Wang; Weize Quan; Pengbin Yu; Zhentao Chen; Chengyan Deng; Jing Liu; Lixin Yan; Lunxi Yuan; Dong-ming Yan

**Affiliation**: Institute of Automation, Chinese Academy of Sciences; School of Artificial Intelligence, University of Chinese Academy of Sciences; OPPO AI Center, OPPO Inc.; University of Electronic Science and Technology of China

**Abstract**

> Text-to-image models should generate images that are both aesthetically pleasing and realistic. However, optimizing either attribute alone can compromise the other, while jointly optimizing both through reinforcement learning (RL) can introduce gradient conflicts and reward imbalance. Training separate attribute-specific teachers decouples reward optimization, but integrating their capabilities into a single model remains challenging. Task-based teacher routing does not explicitly enforce both attributes on the same prompts, while fixed-weight distillation often leads to a compromise between them. In this work, we propose TIDE, a framework for jointly improving aesthetics and realism in text-to-image flow models. Motivated by the observation that the two attributes benefit from RL at different denoising stages, TIDE trains aesthetic and realism teachers over staggered timestep windows and integrates them through timestep-scheduled on-policy distillation, emphasizing aesthetic supervision early in denoising and realism supervision later. To improve capability integration beyond a single distillation round, TIDE alternates between teacher RL and student distillation, initializing both the teachers and the student of each round from the previously distilled student. Under idealized assumptions, we prove that this iterative procedure improves the combined reward. Experiments on FLUX.1-dev and FLUX.2-klein demonstrate that TIDE jointly enhances aesthetic quality and realism, outperforming existing baselines. The code and model weights will be released upon paper acceptance.

**Key findings**

- **Finding**: 蒸馏轮数从 1 加到 2，真实感分 OmniAID-DINO 从 0.801 升到 0.896、FakeVLM 从 0.454 升到 0.552，而把真实感教师窗口放到 30–100% 会在第 200 步触发 reward hacking 被迫停训。
- **Inference**: 两个属性受益的去噪阶段本来就不同，固定权重的合并必然退回妥协，按时间步分阶段监督才能让两者同时上涨。
- **Recommendation**: 做多属性 RL 时先分窗口训练属性教师再合并，比在同一个策略上同时优化两个相反的奖励更稳。

**Key figures**

*Framework - Images generated by FLUX.1-dev fine-tuned with TIDE. Our method improves both aesthetics and realism over the base model, enhancing visual appeal and naturalness while reducing AI artifacts.*

![TIDE: Time-Decoupled Iterative On-Policy Distillation for Aesthetics and Realism in Text-to-Image Generation - framework](res/2612.06998_framework.png)

*Result - Joint improvement of aesthetics and realism. Ex- amples from FLUX.1-dev, attribute-specific teachers, and TIDE. Icons provide a qualitative illustration of aesthetics (A) and real- ism (R).*

![TIDE: Time-Decoupled Iterative On-Policy Distillation for Aesthetics and Realism in Text-to-Image Generation - result](res/2612.06998_result.png)

**Why this ranks #20**: 观察到美学与真实感两个属性分别受益于不同去噪阶段后，论文在美学 0–50%、真实感 30–80% 的错位时间窗上训练两个教师，再用按时间步调度的大规模 on-policy 蒸馏把两种能力并回同一个文本生图流模型，在 FLUX.1-dev 与 FLUX.2-klein 上同时提升两个属性。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- aigc_visual axis final count: 20
- Wild-cards in this axis: 0
- Figure assets: 2026-12-07/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-07_aigc_visual_entry.md`.
