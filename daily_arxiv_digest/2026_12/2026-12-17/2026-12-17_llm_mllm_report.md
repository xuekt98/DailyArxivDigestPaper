# Mine Arxiv Daily Digest - 2026-12-17 (LLM 与多模态模型 Axis, 12 papers)

**Generated**: 2026-12-17 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-16 (announced 2026-12-17 01:00 UTC)

**Batch window**: 2026-12-10T19:00:00Z .. 2026-12-16T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: llm_mllm (12 papers, base 22, cap 35)

**Directions**: llm_mllm (12)

**Selection**: 12 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 语言模型与多模态模型的设计、推理、agent、效率、上下文与安全，含视频理解、GUI agent 与文档理解

**Wild-card**: 0 篇 —— llm_mllm 755 篇够格候选但 rel≥8 只有 17 篇，本轴只拿到 12 个席位（基准 22），缺的 10 个名额按配额让给其他轴，没有启用任何补位名额，也没有凑数。

本轴 12 篇 vs 基准 22，缺 10 个名额让给 rl 与 world_embodied：llm_mllm 够格候选 755 篇，但 rel≥8 只有 17 篇、rel≥9 仅 1 篇（已入选），其余 11 个名额由 rel8 候选按分数占满；按两级弹性配额的基准分配，缺的 10 个名额让给其他轴。

---

## LLM 与多模态模型（架构 / 推理 / agent / 效率 / 视频 / GUI） · `llm_mllm` (12 papers)

12 篇里推理加速与压缩各半。推理：FLEx 用独立采样与顺序采样的 token 级 logits 差做免训练对比解码，solve@8 比独立采样高 3.3 个百分点；MDA 只加 0.05% 参数把 Qwen3-VL-2B 的 SFT 推理均值提升 3.9。压缩：TailKeep 只用 Value 谱尾做 query-agnostic 视觉 KV 压缩，75%/85% 驱逐率下精确匹配提升 8.75/12.35 点；CoKV 让数据并行 rank 共享前缀缓存，prefill 吞吐最高 +37%。数据与 agent：OpenOCRv2 生成 60M+ 识别 crop；TraceGym 把 225 个失败蒸馏成训练环境。

### 1. Thanks for Failing: Better Test-Time Search from Wrong Attempts

**arXiv**: [2612.21487](https://arxiv.org/abs/2612.21487) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, test-time-scaling, contrastive-decoding, reasoning, rejection-sampling, Meta Superintelligence Labs | **Categories**: cs.AI, cs.CL, cs.LG | **Pages**: 22

**Authors**: Zirui Wang; Shishir G. Patil; Han Zhang; Wen Ye; Shixing Yu; Yichuan Wang; Qiuyang Mang; Tianyi Jin; Junwei Yu; Jiaxin Ge; Qi Qi; Vishrav Chaudhary

**Affiliation**: Meta Superintelligence Labs; UC Berkeley; UCLA; University of Southern California; Cornell University

**Abstract**

> Test-time scaling (TTS) methods are central to both LLM evaluation and post-training pipelines. They not only improve inference-time accuracy but also support rejection sampling and search- or verifier-guided trajectory generation for reinforcement learning. For rollout generation, TTS methods often comprise two primitives: independent sampling from a shared context, and sequential sampling conditioned on previous attempts. Recent work finds that independent sampling often outperforms sequential sampling, yet we observe that these two primitives have competing strengths. Independent sampling explores more diverse solutions, but cannot leverage prior failures. Sequential revision depends on prior failures, but becomes less diverse and is often trapped by failed reasoning. We systematically study four methods to combine the predictions of independent and sequential sampling strategies. We propose Failure Logit Extrapolation (FLEx), a simple, training-free, contrastive decoding algorithm that extrapolates the difference between token-level logits generated independently and sequentially. Across six math, coding, and instruction-following benchmarks, and eight models ranging from 4B to 235B parameters, FLEx improves solve@8 over independent sampling by 3.3pp and 11.5pp over sequential sampling on average. On the four mathematics benchmarks, it also increases answer diversity, measured by the fraction of unique answers, by 5.9pp; on problems that all three methods fail to solve, this diversity advantage grows to 7.3pp. Its gains consistently increase as more failed attempts are retained in its context and as more sampling budget is provided. Finally, FLEx directly benefits post-training pipelines. When used for rejection sampling, FLEx-collected trajectories result in higher downstream accuracy than independently sampled trajectories. Project page: https://zwcolin.github.io/flex/

**Key findings**

- **Finding**: 在 6 个数学、代码与指令跟随基准和 8 个 4B–235B 模型上，FLEx 的 solve@8 平均比独立采样高 3.3pp，比序贯修订高 11.5pp。
- **Inference**: 独立采样的多样性与序贯修订对失败经验的利用可以通过 logit 外推兼得，避免被先前失败轨迹困住。
- **Recommendation**: 做 TTS 推理或拒绝采样后训练时，可把 FLEx 当作免训练的对比解码基线，并保留更多失败尝试以放大收益。

**Key figures**

*Framework - By default, FLEx decodes a fresh attempt away from the model’s own failures. The same model is run on two contexts: a clean context holding only the problem statement that resembles independe*

![Thanks for Failing: Better Test-Time Search from Wrong Attempts - framework](res/2612.21487_framework.png)

*Result - Cumulative solve rate for test-time scaling among FLEx, independent sampling and sequential revision. Averaged across 6 evaluations in 3 reasoning domains, FLEx beats both baselines at every*

![Thanks for Failing: Better Test-Time Search from Wrong Attempts - result](res/2612.21487_result.png)

**Why this ranks #1**: 提出免训练的对比解码 FLEx：同时比较干净上下文与失败条件上下文的 token logits 并外推；在 6 个数学/代码/指令基准、8 个 4B–235B 模型上，solve@8 平均比独立采样高 3.3pp、比序贯修订高 11.5pp，数学基准答案多样性再涨 5.9pp。

---

### 2. TailKeep: Query-Agnostic Visual KV-Cache Compression via Spectral-Tail Selection

**arXiv**: [2612.18394](https://arxiv.org/abs/2612.18394) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, kv-cache-compression, vision-language-model, training-free, docvqa, Athena Research Center | **Categories**: cs.CV, cs.LG | **Pages**: 9

**Authors**: George Pavlidis; Vasileios Arampatzakis; Vasileios Sevetlidis

**Affiliation**: Athena Research Center

**Abstract**

> Vision-language models encode a document page into thousands of visual tokens, whose keys and values are stored in the KV cache and attended to at every generation step. When several questions are asked about the same page, this cache has to be compressed once, before any question is known. We present TailKeep, a training-free, query-agnostic method that decides which visual tokens to keep from the cached Value vectors alone. TailKeep weights each token by its Value energy across layers and heads, and then greedily keeps the tokens whose last-layer Value descriptors add new directions, through a ridge-regularized log-determinant diversity objective. This objective is a concave function of the spectral energies of the selected descriptors, so it rewards energy added along weakly covered directions, without computing a decomposition. A block-wise Metal kernel performs the selection in 41 to 125 ms per page. On a held-out set of 100 DocVQA pages and 583 questions with Qwen2.5-VL-7B, evaluated under an analysis plan fixed in advance, TailKeep improves exact match over end-of-image attention by 8.75 and 12.35 percentage points at 75\% and 85\% visual-token eviction, that is, keeping 25\% and 15\% of the visual tokens, while the difference at 50\% is not significant. It also outperforms an energy baseline and an image-only SnapKV-style adaptation at all three budgets. Development experiments associate these gains with retaining more of the Value spectrum. Code is available at https://github.com/gpavlid/TailKeep

**Key findings**

- **Finding**: 在 100 页 DocVQA、583 个问题的 held-out 集与 Qwen2.5-VL-7B 上，TailKeep 在 75% 和 85% 视觉 token 驱逐下 exact match 分别比 end-of-image attention 高 8.75 和 12.35 个百分点，50% 档差异不显著。
- **Inference**: 文档页的细粒度证据落在 Value 谱的弱方向上，覆盖谱尾多样性比按注意力或能量排序更适合问题未知时的预压缩。
- **Recommendation**: 同一文档页会被多次提问时，可在 prefill 阶段一次性用 TailKeep 压缩缓存，预算紧张时优先选 75%–85% 驱逐档。

**Key figures**

*Framework - Tokens kept at 85% eviction (a, b) and exact match against eviction ratio (c).*

![TailKeep: Query-Agnostic Visual KV-Cache Compression via Spectral-Tail Selection - framework](res/2612.18394_framework.png)

**Why this ranks #2**: 训练无关、query-agnostic 的视觉 KV 缓存压缩：仅用 Value 跨层能量与 log-det 多样性贪心选 token，Metal 核每页 41–125 ms；在 100 页 DocVQA、583 题、Qwen2.5-VL-7B 上，75% 与 85% 驱逐时 exact match 分别比 end-of-image attention 高 8.75 与 12.35pp。

---

### 3. Modality-Depth Routing for Visual Reasoning in VLM Post-Training

**arXiv**: [2612.26203](https://arxiv.org/abs/2612.26203) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, vision-language-model, post-training, visual-reasoning, modality-routing, Tsinghua University | **Categories**: cs.CL, cs.CV | **Pages**: 16

**Authors**: Yiming Ren; Yiran Xu; Chufan Shi; Yu Qiao; Junjie Wang; Yujiu Yang

**Affiliation**: Tsinghua University; Shanghai Artificial Intelligence Laboratory

**Abstract**

> The prevailing route to stronger visual reasoning in vision-language models (VLMs) builds costly Chain-of-Thought corpora or curated step-by-step rationales, concentrating progress in well-resourced industry labs. We ask whether the reasoning signal already present in generic visual instruction data can instead be unlocked through a structural change to the post-training interface itself. At fixed data and capacity, standard supervised fine-tuning (SFT) on a generic instruction mixture partially improves reasoning but homogenizes the modality-depth pathways through which reasoning and perception inputs flow. We isolate two coupled patterns. First, visual and textual representations couple at the deepest layer: cross-modal Centered Kernel Alignment (CKA) rises by roughly 12% over the frozen baseline. Second, perception and reasoning inputs are routed through similar late-depth profiles, leaving no mechanism for per-input depth allocation. We propose Modality-Depth Attention (MDA), a lightweight side pathway that adds modality-specific query projections and a sigmoid-gated learnable depth residual. Under a matched protocol on Qwen3-VL-2B, MDA improves the reasoning average over SFT by +3.9 and keeps perception almost intact, at 0.05% extra parameters. Multiple mechanistic probes converge on the same routing account. The gains extend to Qwen3-VL-8B and transfer to LLaVA-OneVision-7B, suggesting that modality-depth routing may be a general lever for unlocking reasoning from generic instruction data without compromising perception.

**Key findings**

- **Finding**: 标准 SFT 后跨模态 CKA 相比冻结基线上升约 12%，而加入 Modality-Depth Attention 后在 Qwen3-VL-2B 上推理均值较 SFT 提升 +3.9，额外参数仅 0.05%。
- **Inference**: 通用视觉指令数据中的推理信号是被后训练接口的同质化路由「困住」，而非数据或容量不足。
- **Recommendation**: 做 VLM 视觉推理后训练时，可先在现有 SFT 配方上加轻量门控深度路由，再考虑堆叠昂贵 CoT 数据。

**Key figures**

*Framework - Modality-depth homogenization and our routing repair. (a) Standard SFT shares a residual stream across modalities. (b) MDA groups layers into blocks and adds modality-specific, Sigmoid- gate*

![Modality-Depth Routing for Visual Reasoning in VLM Post-Training - framework](res/2612.26203_framework.png)

*Result - Adaptive depth allocation across reasoning and perception benchmarks. (Left) Per-sample routing swing (B3−B0, pp). Each dot is one sample; black line = mean; green border = MDA. MDA shows la*

![Modality-Depth Routing for Visual Reasoning in VLM Post-Training - result](res/2612.26203_result.png)

**Why this ranks #3**: 在固定数据与容量下定位 SFT 的模态-深度同质化（跨模态 CKA 相对冻结基线上升约 12%），提出仅增 0.05% 参数的侧通路 MDA；在 Qwen3-VL-2B 匹配协议下推理均值比 SFT 高 +3.9 且感知几乎不降，收益可延到 Qwen3-VL-8B 与 LLaVA-OneVision-7B。

---

### 4. DartMoQP: A Unified Framework for Mixed-Precision Quantization and Pruning of Mixture-of-Experts Models

**arXiv**: [2612.18252](https://arxiv.org/abs/2612.18252) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, mixture-of-experts, mixed-precision-quantization, structured-pruning, dynamic-programming, State Key Laboratory of Parallel and | **Categories**: cs.AI, cs.CL, cs.LO | **Pages**: 21

**Authors**: Zhaoning Zhang; Jiahui Wang; Zhongxing Li; Peng Qiao; Libo Zhang

**Affiliation**: State Key Laboratory of Parallel and Distributed Processing, National University of Defense Technology

**Abstract**

> The massive parameter count of Mixture-of-Experts (MoE) models makes compression essential, yet existing methods either treat quantization and pruning as disjoint objectives or unify them through weight-space surrogates that break down under rotation and vector quantization, causing catastrophic accuracy degradation. At ultra-low bit widths, which units to prune and how many bits the remaining units receive are one allocation question, not two. Pruning has no independent identity because its cost is a reconstruction error like any other: the error of replacing a unit's weights with zero. We propose DartMoQP, a unified mixed-precision quantization and structured pruning framework at micro-expert granularity: 0-bit enters the candidate set as a regular bitwidth priced in the same proxy-loss space as quantization, and an exact dynamic program allocates the bit budget across micro-experts. The 0-bit price can be measured directly by zeroing or extrapolated from an approximation of the quantization loss; the framework is robust to this choice. Further designs include quantizer-matched sensitivity metrics; as a side benefit, mixed-precision allocation reduces seed-induced PPL variation under TurboQuant's random rotation. Evaluated on five MoE models across 0.5-3 bpw (raw weight bits), DartMoQP achieves state-of-the-art performance; at 1 bpw, average downstream task scores rise from 0.30+ to 0.50+ on multiple models. Code is available at https://github.com/zzningxp/DartMoQ

**Key findings**

- **Finding**: 在 5 个 MoE 模型、0.5–3 bpw 原始权重位宽范围内，DartMoQP 在 1 bpw 时把多个模型的平均下游任务分从 0.30+ 提升到 0.50+。
- **Inference**: 超低位宽下剪枝与量化是同一个分配问题，在量化器自身的代理损失空间里给 0-bit 定价比权重空间二阶代理更稳健。
- **Recommendation**: 压缩 MoE 到 1 bpw 附近时，可直接采用 micro-expert 粒度的动态规划分配并把 0-bit 纳入候选位宽集合。

**Key figures**

*Framework - Experimental results (C4 perplexity) in the range of 0.5–3.0 bpw (with +metadata) for Qwen3-30B-A3B and DeepSeek-v2-Lite.*

![DartMoQP: A Unified Framework for Mixed-Precision Quantization and Pruning of Mixture-of-Experts Models - framework](res/2612.18252_framework.png)

*Result - Experimental results (C4 perplexity) of DeepSeek-v1-MoE, Moonlight, and OLMoE-7B.*

![DartMoQP: A Unified Framework for Mixed-Precision Quantization and Pruning of Mixture-of-Experts Models - result](res/2612.18252_result.png)

**Why this ranks #4**: 把 0-bit 作为与量化同一 proxy-loss 空间中的普通候选位宽、用精确动态规划在 micro-expert 粒度分配位预算，统一 MoE 混合精度量化与结构化剪枝；5 个 MoE 模型 0.5–3 bpw 上取得 SOTA，1 bpw 时多个模型平均下游任务分从 0.30+ 升到 0.50+，AAAI-27。

---

### 5. Config2Weights: Generating LLM Initializations from Architecture Configurations

**arXiv**: [2612.18451](https://arxiv.org/abs/2612.18451) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, weight-generation, initialization, architecture-conditioning, llm-pretraining, KAIST AI | **Categories**: cs.LG | **Pages**: 31

**Authors**: Bedionita Soro; Aoxuan Silvia Zhang; Bruno Andreis; Boris Knyazev; Song Chong; Sung Ju Hwang

**Affiliation**: KAIST AI; Department of Engineering Science, University of Oxford; Weight Space Labs; Université de Montréal; DeepAuto.ai

**Abstract**

> Training large language models (LLMs) from scratch remains prohibitively expensive, motivating growing interest in weight-space generative modeling as a route to direct parameter synthesis. Existing generative approaches, however, are largely confined to small vision models or model-specific, task-conditioned low-rank adapters, while heuristic model expansion methods rely on rigid, architecture-specific transformations. We propose Config2Weights, a generative initialization framework that learns from a collection of pretrained LLM weights to initialize new architectures conditioned on their architectural configuration, together with a task embedding when task information is available. Config2Weights comprises two complementary variants: a direct configuration-to-weight mapping, and a conditional latent flow that operates in the latent space of a pretrained conditional variational autoencoder over model weights. We evaluate Config2Weights on LoRA adapters and full-model weights in both in-distribution and out-of-distribution settings, including unseen architectures and configurations. On held-out Llama models, adapters generated by Config2Weights improve final HellaSwag accuracy over random initialization by up to 12.35 points. On full models, Config2Weights improves early pre-training over random initialization and remains competitive with existing weight-expansion methods. Against learned weight generators, it reaches 115.8--131.0 GPT-2 test perplexity versus 454.3--552.2 for LoGAH in our settings, generates functional policies for eight unseen robotic-policy architectures without fine-tuning, and exceeds Drag-and-Drop LLMs on held-out ARC-Challenge by more than 9 points with a single shared generator.

**Key findings**

- **Finding**: 在 held-out Llama 模型上，Config2Weights 生成的适配器相比随机初始化把最终 HellaSwag 准确率最多提升 12.35 点；GPT-2 测试困惑度 115.8–131.0，而 LoGAH 为 454.3–552.2。
- **Inference**: 以架构配置为条件的权重生成可零样本初始化未见架构，绕开手工设计的父子扩展映射。
- **Recommendation**: 探索新架构或新规模时，可先用 Config2Weights 生成初始化再进入固定预算预训练，尤其适合 adapter 级热启动。

**Key figures**

*Framework - C2W vs. standard training. Standard training initializes each architecture from scratch, whereas C2W generates architecture-conditioned initializations to improve fixed-budget pretraining ef*

![Config2Weights: Generating LLM Initializations from Architecture Configurations - framework](res/2612.18451_framework.png)

*Result - Overview of the C2W framework. (Top) The preprocessing pipeline extracts weight matrices, layer information, and architecture configuration from pre-trained LLMs sourced via model_urls.yaml,*

![Config2Weights: Generating LLM Initializations from Architecture Configurations - result](res/2612.18451_result.png)

**Why this ranks #5**: 以架构配置（可选任务嵌入）为条件生成 LLM 权重初始化，含直接映射与权重 VAE 潜空间条件流两个变体；held-out Llama 上生成的 LoRA 适配器使最终 HellaSwag 准确率比随机初始化最多高 12.35 点；GPT-2 测试困惑度 115.8–131.0，而 LoGAH 为 454.3–552.2；单个共享生成器在 ARC-Challenge 上超 Drag-and-Drop LLMs 逾 9 点。

---

### 6. From Tokens to Physical Evidence: Query-Aware Visual Compression for Efficient 3D-VLMs

**arXiv**: [2612.18487](https://arxiv.org/abs/2612.18487) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, 3d-vlm, visual-token-compression, training-free, multi-view, Dalian University of Technology | **Categories**: cs.CV | **Pages**: 21

**Authors**: Mu Qiao; Jie Yin; Yunzhi Zhuge; Lu Zhang; Huchuan Lu

**Affiliation**: Dalian University of Technology

**Abstract**

> Multi-view 3D vision-language models (3D-VLMs) typically represent scenes with long visual token sequences, leading to substantial inference overhead. Existing 3D-aware compression methods mainly rely on geometry and visual similarity, but often overlook query relevance across views and conflate semantically similar yet spatially distinct evidence. To address these limitations, we propose \textbf{Q3DPress}, a two stage framework that shifts the compression unit from individual visual tokens to \emph{query-aware physical evidence}. In Stage I, Query-Aware Group Selection (QGS) organizes spatially aligned observations into physical-evidence groups and estimates their query-conditioned necessity using a closed-form group-removal score, while Anchored Group Fusion (AGF) consolidates complementary observations within each selected group into an anchored evidence token. In Stage II, Spatial-Aware Redundancy Pruning (SRP) removes inter-group redundancy by jointly considering semantic similarity, query-aware necessity, and 3D distance, thereby preserving spatially distinct instances. Extensive experiments on two representative 3D-VLMs demonstrate consistent effectiveness under aggressive compression. At 10\% token retention, Q3DPress preserves 95.4\% and 89.5\% of the original performance on Video-3D-LLM and VLM-3R, respectively, outperforming the strongest competing compressors by 5.7 and 2.9 percentage points. The project page and source code can be found at https://qiaomu0516.github.io/Q3DPress/.

**Key findings**

- **Finding**: 在 10% token 保留率下，Q3DPress 在 Video-3D-LLM 与 VLM-3R 上分别保留原性能的 95.4% 与 89.5%，比最强竞争压缩器高 5.7 与 2.9 个百分点。
- **Inference**: 多视图 query 相关性按物理区域组织，按空间组保留并做 3D 距离感知的组间去重优于逐 token 的几何与视觉相似度压缩。
- **Recommendation**: 部署 3D-VLM 时可在 10% 极低保留率下使用这一免训练压缩，并优先保留与提问相关的物理证据组。

**Key figures**

*Framework - Motivation for the proposed Q3DPress framework. (a) Query-agnostic 3D compression methods such as DTC (Huang et al. 2025b) retain the same generic evidence for different queries, whereas Q3D*

![From Tokens to Physical Evidence: Query-Aware Visual Compression for Efficient 3D-VLMs - framework](res/2612.18487_framework.png)

*Result - Overview of our proposed Q3DPress framework. Q3DPress consists of three synergistic components organized into two stages: (a) QGS organizes cross-view observations into 3D groups and selects*

![From Tokens to Physical Evidence: Query-Aware Visual Compression for Efficient 3D-VLMs - result](res/2612.18487_result.png)

**Why this ranks #6**: 把压缩单元从单个视觉 token 改为 query-aware physical evidence，两阶段（QGS 分组选择 + AGF 锚定融合，SRP 空间感知去重）；32 帧输入含 6,272 个视觉 token，10% 保留率下在 Video-3D-LLM 与 VLM-3R 上仍保住 95.4% 与 89.5% 原性能，比最强压缩器高 5.7 与 2.9 个百分点，AAAI-27。

---

### 7. SLA: Sample- and Layer-Adaptive Acceleration for Multimodal In-Context Learning Models

**arXiv**: [2612.18674](https://arxiv.org/abs/2612.18674) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, multimodal-in-context-learning, token-pruning, training-free, adaptive-routing, School of Computer Science | **Categories**: cs.AI, cs.CV | **Pages**: 18

**Authors**: Wenbo Li; Ji Ma; Wei Suo; Peng Wang

**Affiliation**: School of Computer Science, Northwestern Polytechnical University

**Abstract**

> Multimodal in-context learning (M-ICL) enables large vision-language models (LVLMs) to adapt to downstream tasks via a few demonstrations, but its high computational cost limits practical deployment in resource-constrained scenarios. Existing acceleration methods largely focus on pruning redundant visual tokens and typically apply uniform compression policies for all user queries. In this paper, we first conduct extensive empirical analyses and show that M-ICL redundancy is highly query- and model-dependent. At the sample level, many simple queries can be answered in the zero-shot setting, and model uncertainty serves as an effective proxy for sample difficulty. At the model level, the importance of visual tokens varies significantly across layers, with intermediate layers exhibiting higher redundancy. Building on these insights, we propose Sample- and Layer-adaptive Acceleration (SLA), a training-free framework that adaptively determines whether to enable M-ICL for each query and how to prune visual tokens across layers. Specifically, SLA combines sample-level uncertainty-guided routing with layer-level dynamic token pruning, thereby reducing unnecessary computation while preserving multimodal reasoning performance. Extensive experiments on eight benchmarks with four LVLMs show that SLA improves model-level average relative performance by 3.4%. On OpenFlamingo-9B, SLA respectively reduces average Attention-FLOPs and latency by 59.2% and 55.3%.

**Key findings**

- **Finding**: 在 8 个基准、4 个 LVLM 上 SLA 把模型级平均相对性能提升 3.4%，并在 OpenFlamingo-9B 上分别降低平均 Attention-FLOPs 59.2% 与延迟 55.3%。
- **Inference**: M-ICL 冗余在样本层与层间高度不均，按模型不确定性路由样本并按层动态剪 token 能在不损推理能力的前提下省算力。
- **Recommendation**: 资源受限场景部署 M-ICL 时，可先以不确定性判定是否启用上下文示例，再对中间层执行更强的 token 剪枝。

**Key figures**

*Framework - Comparison of different M-ICL acceleration meth- ods. (a) Prior visual token pruning approaches use attention- based ranking or diversity-based clustering to discard redun- dant tokens. (b)*

![SLA: Sample- and Layer-Adaptive Acceleration for Multimodal In-Context Learning Models - framework](res/2612.18674_framework.png)

*Result - Qualitative analysis of easy and hard user queries. For easy queries, M-ICL models can produce correct an- swers with zero-shot inference, while hard queries require in-context examples to y*

![SLA: Sample- and Layer-Adaptive Acceleration for Multimodal In-Context Learning Models - result](res/2612.18674_result.png)

**Why this ranks #7**: 发现 M-ICL 冗余高度依赖 query 与层（32-shot 的 OpenFlamingo-9B 开销约为零样本的 25.1 倍，简单 query 零样本即可、中间层更冗余），据此提出免训练 SLA：样本级不确定性路由 + 层间动态剪枝；8 基准 4 个 LVLM 上平均相对性能 +3.4%，OpenFlamingo-9B 上 Attention-FLOPs 与延迟降 59.2% 与 55.3%，AAAI-27。

---

### 8. OpenOCRv2 Technical Report: Towards the 2.0 Era of Open-Source General OCR Systems

**arXiv**: [2612.19433](https://arxiv.org/abs/2612.19433) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, ocr, data-engine, autoregressive-recognition, open-source, Institute of Trustworthy Embodied AI | **Categories**: cs.CV | **Pages**: 40

**Authors**: Xingsong Ye; Yongkun Du; Yuchen Su; Yanglin Huang; Zhixian Li; Cong Xu; Leyu Zhou; Conghan Yue; Zuxuan Wu; Yu-Gang Jiang; Zhineng Chen

**Affiliation**: Institute of Trustworthy Embodied AI, Fudan University

**Abstract**

> Practical optical character recognition (OCR) should return both the text in an image and its location accurately and efficiently across scenes, documents, and languages. General vision-language models (VLMs) can hallucinate text, struggle with text localization, and are difficult to deploy on edge devices. Dedicated OCR systems such as the first-generation OpenOCR read text more efficiently but remain limited by their model capabilities. General OCR should support multiple recognition paradigms, cover more languages, and maintain high accuracy and fast inference. Achieving these goals requires scalable data construction and efficient task-specific models to advance together. We develop OpenOCRv2, which combines advances in text detection and recognition with a large-scale automated data engine based on heterogeneous model predictions. The data engine aligns the predictions of three heterogeneous annotators at the text-instance level, selects consensus transcriptions while retaining valid text regions, and turns 12M+ diverse images into 60M+ recognition crops and 8M+ detection images. Adding existing open-source data brings the totals to 9M+ detection images and 90M+ recognition crops. OpenOCRv2 pairs a compact 9M-parameter low-rank contour detector with a 37M-parameter autoregressive (AR) recognizer or a 22M-parameter connectionist temporal classification (CTC) recognizer, both based on a strong visual encoder. We compare OpenOCRv2 with eight dedicated OCR systems and seven VLMs on 35 tasks covering end-to-end text spotting, multilingual text reading, short-text and full-page OCR, text grounding, and counting. The AR pipeline ranks among the top three on 29 tasks in the dedicated OCR comparison. With fewer than 50M parameters per pipeline, OpenOCRv2 achieves state-of-the-art general OCR performance while maintaining inference speed comparable to leading systems.

**Key findings**

- **Finding**: OpenOCRv2 用 9M 参数低秩轮廓检测器搭配 37M 自回归或 22M CTC 识别器，每条管线少于 50M 参数，在 35 个任务的专用 OCR 对比中 AR 管线有 29 个任务进入前三。
- **Inference**: 任务专用小模型加异构模型共识标注的大规模数据引擎，能在文本定位、多语言与推理速度上同时兼顾，弥补通用 VLM 易幻觉与难部署的短板。
- **Recommendation**: 端侧或低成本 OCR 场景可直接使用 OpenOCRv2 开源权重与检测/识别解耦管线，精度敏感时优先选 AR 识别器。

**Key figures**

*Framework - OpenOCRv2 at a glance. The data engine on the middle-left and the model family on the middle-right together support the system. The top row shows the regions returned by the AR pipeline on te*

![OpenOCRv2 Technical Report: Towards the 2.0 Era of Open-Source General OCR Systems - framework](res/2612.19433_framework.png)

*Result - Overview of OpenOCRv2. The offline data engine aligns predictions from heterogeneous annotators on unlabeled images to build separate detection and recognition sets. The detection set retains*

![OpenOCRv2 Technical Report: Towards the 2.0 Era of Open-Source General OCR Systems - result](res/2612.19433_result.png)

**Why this ranks #8**: 用对齐三个异构标注器的数据引擎把 12M+ 图像变成 60M+ 识别裁片与 8M+ 检测图（并入开源数据后 90M+ 裁片 / 9M+ 检测图），配 9M 低秩轮廓检测器与 37M AR 或 22M CTC 识别器；在 35 个任务上与 8 个专用 OCR、7 个 VLM 比较，AR 管线 29 个任务进前三，单管线不足 50M 参数。

---

### 9. Vidi3: Toward Fine-grained Perception for Video Understanding and Creation

**arXiv**: [2612.21337](https://arxiv.org/abs/2612.21337) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, video-parsing, spatio-temporal-grounding, video-understanding, agentic-editing, TikTok | **Categories**: cs.CV | **Pages**: 28

**Authors**: Vidi Team; Dawei Du; Duoyun Zhou; Essen Hu; Ethan Yu; Fan Chen; Fangyi Chen; Feng Gao; Guang Chen; Haojun Zhao; Hexin Bai; Jiankang Wang

**Affiliation**: TikTok

**Abstract**

> Recent frontier models can plan, use tools, and execute complex workflows, but their fine-grained spatio-temporal perception of video remains limited. We introduce Vidi3 for video understanding and creation, centered on video parsing (VP): converting raw video into structured audiovisual representations, including identity-consistent tracklets for person and non-person objects, shot boundaries and summaries, and speaker-attributed, time-aligned transcripts produced through diarization and automatic speech recognition. Together, these outputs describe who and what appears, where and when they appear, and who says what, providing reusable perceptual evidence for frontier agents. We introduce VUE-VP to evaluate the accuracy of tracklets, identity consistency, shot structure, and speaker-attributed transcription. Vidi3 outperforms Gemini 4 Argon and GPT-6 Astra across all five visual parsing metrics. For temporal retrieval (TR) and spatio-temporal grounding (STG) proposed in previous Vidi releases, Vidi3 achieves 54.19 IoU AUC on VUE-TR-V2 and 46.23 vIoU on VUE-STG, exceeding both frontier baselines and improving over the published Vidi2.5 results by 4.57 and 7.59 points, respectively. We further adapt Vidi3 to short-drama understanding through supervised fine-tuning and reinforcement learning for reasoning about characters, dialogue, and narrative events. We also integrate its perception capabilities into an agentic video-editing system, where a frontier agent coordinates Vidi3 and editing tools to complete complex user requests. These contributions connect fine-grained audiovisual perception, narrative reasoning, and tool use for video understanding and creation.

**Key findings**

- **Finding**: Vidi3 在自建的 VUE-VP 基准五项视觉解析指标上全部超过 Gemini 4 Argon 与 GPT-6 Astra，并在 VUE-TR-V2 取得 54.19 IoU AUC、VUE-STG 取得 46.23 vIoU。
- **Inference**: 把原始视频解析成结构化视听证据可作为前沿 agent 视频理解与编辑的可复用感知前端。
- **Recommendation**: 构建视频理解或编辑 agent 时可接入 video parsing 前端，并在短剧等叙事任务上结合 SFT 与 RL 微调。

**Key figures**

*Framework - Visual video parsing evaluation results on the proposed VUE-VP benchmark.*

![Vidi3: Toward Fine-grained Perception for Video Understanding and Creation - framework](res/2612.21337_framework.png)

*Result - Video Parsing (VP) produces a structured audiovisual representation. The source video of this figure is generated by video generative model for demonstration. The top strip shows model input*

![Vidi3: Toward Fine-grained Perception for Video Understanding and Creation - result](res/2612.21337_result.png)

**Why this ranks #9**: 以 video parsing 为核心产出结构化视听表示（身份一致 tracklet、镜头边界与摘要、按说话人对齐的转写），并建 VUE-VP 基准；五项视觉解析指标全部超过 Gemini 4 Argon 与 GPT-6 Astra，VUE-TR-V2 达 54.19 IoU AUC、VUE-STG 达 46.23 vIoU，比已发布 Vidi2.5 分别高 4.57 与 7.59 点。

---

### 10. When Seeing Overrides Hearing: Mitigating Visual Dominance and Cross-Modal Hallucination in Audio-Visual LLMs

**arXiv**: [2612.21914](https://arxiv.org/abs/2612.21914) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, audio-visual-llm, hallucination, contrastive-decoding, training-free, Inha University | **Categories**: cs.AI, cs.CV | **Pages**: 16

**Authors**: Jung-Yeon Lee; Jae-Ho Lee; Gyeong-Moon Park

**Affiliation**: Inha University; Korea University

**Abstract**

> Audio-Visual Large Language Models (AV-LLMs) have achieved strong performance across diverse audio-visual understanding tasks, yet remain prone to cross-modal hallucinations, where one modality improperly influences predictions about another and leads to incorrect outputs. Recent methods based on contrastive decoding mitigate such hallucinations by comparing predictions from multiple modality-specific branches. However, our empirical analysis shows that two limitations remain insufficiently addressed: modality attention imbalance and decoding-stage interference from the modality irrelevant to the user instruction. To address these limitations, we propose ABC (Attention Balancing and Cross-Modal Correction), a training-free decoding framework for AV-LLMs. ABC consists of two components. Inter-Modality Attention Balancing (IAB) reduces visual-audio attention imbalance by intervening in visual key representations, while Selective Cross-Modal Correction (SCMC) uses instruction-conditioned modality relevance and branch confidence to restore target-modality evidence and suppress non-target-modality interference during decoding. Extensive experiments on MMA-Bench and AVHBench with VideoLLaMA2-AV and video-SALMONN2+ demonstrate that ABC consistently outperforms state-of-the-art methods. Averaged across the evaluated settings, ABC improves the base models by 10.69 percentage points (pp) on MMA-Bench and by 3.37 pp in QA accuracy and 0.39 in GAVIE-A on AVHBench.

**Key findings**

- **Finding**: 在 MMA-Bench 与 AVHBench 上以 VideoLLaMA2-AV 和 video-SALMONN2+ 评测，ABC 平均比基模型在 MMA-Bench 提升 10.69 个百分点、在 AVHBench 提升 3.37 个百分点 QA 准确率与 0.39 GAVIE-A。
- **Inference**: 跨模态幻觉同时来自模态注意力失衡与解码阶段无关模态干扰，需分别在注意力层干预与按指令条件选择性校正。
- **Recommendation**: 部署音视频大模型时可在解码阶段直接插入 ABC 免训练模块，用于缓解视觉压过听觉的跨模态幻觉。

**Key figures**

*Framework - Examples of uni-modal and cross-modal hallucina- tions in VideoLLaMA2-AV. The base model hallucinates a visual attribute and infers an unsupported sound event from visual cues. The existing*

![When Seeing Overrides Hearing: Mitigating Visual Dominance and Cross-Modal Hallucination in Audio-Visual LLMs - framework](res/2612.21914_framework.png)

*Result - Visual attention imbalance and answer bias in AV- LLMs on misaligned MMA-Bench samples. (a) The model produces more video- than audio-related answers, regardless of the target modality. (b)*

![When Seeing Overrides Hearing: Mitigating Visual Dominance and Cross-Modal Hallucination in Audio-Visual LLMs - result](res/2612.21914_result.png)

**Why this ranks #10**: 免训练解码框架 ABC：IAB 干预视觉 key 校正视觉-音频注意力失衡，SCMC 按指令条件模态相关性与分支置信度恢复目标模态证据、压制无关模态；在 MMA-Bench 与 AVHBench 上以 VideoLLaMA2-AV 与 video-SALMONN2+ 评测，平均比基模型分别高 10.69pp 与 QA +3.37pp、GAVIE-A +0.39，AAAI-27。

---

### 11. CoKV: Accelerating Multi-Agent Serving with KV Page Ownership

**arXiv**: [2612.23532](https://arxiv.org/abs/2612.23532) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, kv-cache, multi-agent-serving, disaggregated-memory, load-balancing, University of Washington | **Categories**: cs.AI, cs.DC | **Pages**: 16

**Authors**: Zezhou Wang; Chenxingyu Zhao; Xiangyu Gao; Arvind Krishnamurthy

**Affiliation**: University of Washington

**Abstract**

> Coding agents are a fast-growing LLM serving workload. Each agent repeatedly invokes model calls over an accumulating context reusing much of the KVCache state. Serving instances typically scale throughput through data-parallel attention. However, each data-parallel rank manages private KVCache, making KVCache access expensive and non-uniform: prefix loading from host memory or storage to GPU memory is limited to a single PCIe link, and cross-rank loading often leads to cache misses and goes through a slower memory tier. With all ranks executing in lockstep, KVCache loading delays stall the whole instance and force the scheduler to trade cache affinity against computation load balance. We present CoKV, cooperative KVCache, in which all data-parallel ranks of a serving instance jointly manage the KVCache. It decouples prefix directory lookup from page storage: every rank maintains the consistent prefix directory, while each KV page is assigned one owner that stores it across memory tiers and loads it to the GPU scale-up domain (e.g., NVLink) for fast redistribution. This pools the PCIe bandwidth of all GPUs, stores each shared prefix once, thus enabling flexible request load balancing without KVCache-affinity constraints. On eight NVIDIA B200 GPUs serving GLM-5.3 with real coding-agent traces, it achieves up to 37\% higher prefill throughput and 5x lower 95th-percentile Time-To-First-Token (TTFT) than SGLang HiCache and emulated LMCache.

**Key findings**

- **Finding**: 在 8 张 NVIDIA B200 上服务 GLM-5.3 并输入真实 coding-agent trace，CoKV 相比 SGLang HiCache 与模拟 LMCache 最高提升 37% prefill 吞吐、95 分位 TTFT 降低 5 倍。
- **Inference**: 数据并行 rank 各自私有 KVCache 会让前缀加载受限于单条 PCIe 并迫使调度在缓存亲和与负载均衡间妥协，共享所有权可同时解耦两者。
- **Recommendation**: 运行多子代理长上下文服务时，可让各 DP rank 共享前缀目录并由单 owner 托管 KV 页，在 NVLink 域内直接重分布。

**Key figures**

*Framework - Input context length and appended prefill length dis- tribution in AgentX and TraceLab. Each bin spans 25K tokens in input context and 500 tokens in appended prefill.*

![CoKV: Accelerating Multi-Agent Serving with KV Page Ownership - framework](res/2612.23532_framework.png)

*Result - Prefix sharing at subagent launch in AgentX. For each subagent launch, we measure the longest prefix sharing among concurrent subagents in the same session.*

![CoKV: Accelerating Multi-Agent Serving with KV Page Ownership - result](res/2612.23532_result.png)

**Why this ranks #11**: 让数据并行各 rank 协同管理 KVCache：每 rank 维护一致前缀目录、每页由唯一 owner 跨存储层托管并经 NVLink 快速重分布，把全部 GPU 的 PCIe 带宽池化；8 张 NVIDIA B200 服务 GLM-5.3 与真实 coding-agent trace 上，prefill 吞吐最高 +37%，95 分位 TTFT 比 SGLang HiCache 与模拟 LMCache 低约 5 倍。

---

### 12. TraceGym: Failure-Driven Environment Synthesis for Training Terminal Agents

**arXiv**: [2612.23755](https://arxiv.org/abs/2612.23755) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, terminal-agents, failure-driven-training, environment-synthesis, llm-agents, Salesforce AI Research | **Categories**: cs.AI, cs.CL, cs.LG | **Pages**: 33

**Authors**: Dingjie Song; Yutong Dai; Kai Mei; Lichao Sun; Zeyuan Chen; Ran Xu

**Affiliation**: Salesforce AI Research; Lehigh University; Rutgers University

**Abstract**

> LLM agents are increasingly used to solve tasks in terminal environments, yet they still make frequent mistakes. These failures are a valuable learning signal, because the same kinds of errors, such as declaring success without checking the output, recur across otherwise unrelated tasks. Prior work uses such failures as feedback at inference time, fine-tunes on corrected trajectories, or synthesizes new tasks around the capability that failed. However, none of them makes the agent revisit the situation in which it erred and learn to act correctly there. We introduce TraceGym, a fully automated pipeline that turns an agent's failures into executable training environments, each placing the agent back in a situation where it made a wrong decision so that it can learn the right one. It has three stages. Failure diagnosis distills the agent's errors into failure contracts, reusable specifications of a wrong decision and its correct alternative. Environment synthesis recreates each contract in tasks drawn from a separate training pool, through a minimal change that leaves the task's objective and verifier intact. Training then uses this existing verifier as the only reward, so no new reward design is needed. From failures of Qwen3.6-27B on Terminal-Bench 2.1 and a task pool disjoint from the benchmark, TraceGym produces 225 training environments. Training the same model on these environments, without teacher demonstrations, raises its Terminal-Bench 2.1 success from 48.8% to 56.2%, above the 50.3% of reinforcement learning on the same pool evaluated under the same protocol. On TerminalWorld-Verified, an out-of-distribution benchmark, success rises from 44.5% to 50.0%, and Qwen3.5-4B, a model whose failures were not used, also improves on both benchmarks.

**Key findings**

- **Finding**: TraceGym 从 Qwen3.6-27B 的 120 条失败尝试提炼 10 类失败码并生成 225 个训练环境，无教师示范下把同模型 Terminal-Bench 2.1 成功率从 48.8% 提到 56.2%，高于同池 RL 的 50.3%。
- **Inference**: 让 agent 回到出错的具体情境并复用任务自带 verifier 作奖励，比只在推理时给反馈或微调修正轨迹更能修正失败决策。
- **Recommendation**: 训练终端或工具类 agent 时可从失败轨迹自动合成环境，并同时监控跨模型与分布外基准的迁移效果。

**Key figures**

*Framework - Overview of TraceGym. On a Terminal-Bench 2.1 task, the agent re-reads the line it wrote, declares it correct, and is rejected because the line is wrong ( 1⃝). Its wrong decision is to take*

![TraceGym: Failure-Driven Environment Synthesis for Training Terminal Agents - framework](res/2612.23755_framework.png)

*Result - The TraceGym pipeline, detailing steps 1⃝– 4⃝of Figure 1. Left: failed trajectories are diagnosed into failure codes, and each Top-10 code is specified as one frozen contract c. Right: an in*

![TraceGym: Failure-Driven Environment Synthesis for Training Terminal Agents - result](res/2612.23755_result.png)

**Why this ranks #12**: 把 agent 失败轨迹蒸馏为 failure contract 并合成保留任务原 verifier 的可执行环境；从 Qwen3.6-27B 在 Terminal-Bench 2.1 的失败中得到 225 个训练环境，无需教师示范把其成功率从 48.8% 提升到 56.2%（高于同池 RL 的 50.3%），OOD 的 TerminalWorld-Verified 从 44.5% 升到 50.0%。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- llm_mllm axis final count: 12
- Wild-cards in this axis: 0
- Figure assets: 2026-12-17/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-17_llm_mllm_entry.md`.
