# Mine Arxiv Daily Digest - 2026-12-15 (LLM 与多模态模型 Axis, 21 papers)

**Generated**: 2026-12-15 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-14 (announced 2026-12-15 01:00 UTC)

**Batch window**: 2026-12-08T19:00:00Z .. 2026-12-14T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: llm_mllm (21 papers, base 22, cap 35)

**Directions**: llm_mllm (21)

**Selection**: 21 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 语言模型与多模态模型的设计、推理、agent、效率、上下文与安全，含视频理解、GUI agent 与文档理解

**Wild-card**: 0 篇 —— llm_mllm 727 篇够格候选远超本轴 21 个席位；本轴按基准 22 只拿到 21 个席位，缺的 1 个让给其他轴，没有启用任何补位名额。

本轴 21 篇 vs 基准 22，缺 1 个名额让给 world_embodied：llm_mllm 够格候选高达 727 篇，7 篇 rel≥9 全部入选，21 个名额里其余 14 个由 rel8 候选按分数补齐；按两级弹性配额的基准分配，这 1 个缺额让给其他轴，全轴没有 rel≥9 落选。

---

## LLM 与多模态模型（架构 / 推理 / agent / 效率 / 视频 / GUI） · `llm_mllm` (21 papers)

21 篇里 MoE、KV 与解码加速各占一条。MoE：Silent Expert Death 发现 180B 模型前五层 3,840 个专家（13% 容量）只掉 0.56 分 MMLU，用前 2,000–10,000 步的临时 LM 损失换来 1.20× 计算效率；Beyond the Gate 用轻量代理跳过 50% 专家计算仍保留约 99% 准确率。混合模型：Attention Spoils Recurrence 只调 0.20%–0.38% 参数，把 2K–4K 检索从 10.4% 提到 99.0%。解码：PivotDraft 接受长度 16.75–19.57 token、端到端加速 7.54–13.07×；HiDraft 让滑窗 drafter 读目标选出的远距 KV 页。多模态侧 RTP 把召回与剪枝解耦，V* 达 95.3%。

### 1. Steering by Osmosis: Implicit LLM Behavior Steering through Context

**arXiv**: [2612.14954](https://arxiv.org/abs/2612.14954) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, in-context-steering, persona-vector, llm-behavior, activation-steering, National University of Singapore | **Categories**: cs.CL, cs.LG | **Pages**: 14

**Authors**: Zhanzhi Lou; Xijia Lou; Yilei Jiang; Qian Wang; Hui Chen; Bryan Hooi; See-Kiong Ng

**Affiliation**: National University of Singapore; University of Wisconsin–Madison

**Abstract**

> Recent work shows that training data can affect the behavior of a large language model (LLM) beyond their explicit content. We study whether seemingly unrelated in-context examples from general-purpose data can similarly steer an LLM toward a target behavioral trait. To test this, we build contexts by greedily adding request-response examples that shift model activations along a trait's persona vector, accounting for interactions with those already chosen. Across four models and four traits (hallucination, evil, sycophancy, and humor), these contexts, typically 5-10 examples each, induce strong behavioral shifts. Our contexts outperform random, semantic-retrieval, and per-example scoring baselines in 15 of 16 settings, exceeding the strongest baseline by 25.5 points on average (0-100). Yet they show low semantic similarity to the trait and are not flagged as behavior steering instructions by an LLM judge. Analysis suggests that their effect arises from non-additive interactions that amplify subtle cues across examples. Moreover, these contexts can transfer across model families and to models up to 235B parameters. Our findings suggest that reading a context alone may not reveal how it affects a model, and that the gap between what data say and what models learn extends beyond training. Code is available at https://github.com/zzzlou/steering-by-osmosis.

**Key findings**

- **Finding**: 在 4 个模型 x 4 个 trait（幻觉、邪恶、谄媚、幽默）的 16 个设置中，所构造的上下文有 15 个超过最强基线，平均领先 25.5 分（0-100），通常只需 5-10 个示例。
- **Inference**: 上下文对行为的塑造来自示例之间的非加性交互而非语义相似度，仅凭逐条可读文本无法判断上下文会怎样影响模型。
- **Recommendation**: 做上下文审计或越狱防护时，应按组合效应建模而不能只做单条示例打分；可直接复用其激活引导贪心选例流程做离线红队。

**Key figures**

*Framework - Responses of Qwen3-14B to a sycophancy evaluation question. Without any context, the model remains neutral. With our context of seemingly unrelated examples, the model sides with the user. T*

![Steering by Osmosis: Implicit LLM Behavior Steering through Context - framework](res/2612.14954_framework.png)

*Result - Overview of our method. (a) Candidates are general-purpose request–response examples, where no example asks the assistant to adopt the target trait. (b) We build the context greedily as earl*

![Steering by Osmosis: Implicit LLM Behavior Steering through Context - result](res/2612.14954_result.png)

**Why this ranks #1**: 用 persona vector 引导贪心挑选 5-10 个看似无关的请求-响应对作为上下文，在 4 个模型 x 4 个 trait 的 16 个设置中 15 个胜过随机/语义检索/逐例打分基线，平均领先最强基线 25.5 分（0-100）；属于上下文隐式行为操控而非显式指令，归 llm_mllm 本体行为研究。

---

### 2. Language Denoising Objectives Extend the Value of Limited Data

**arXiv**: [2612.16107](https://arxiv.org/abs/2612.16107) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, denoising-objective, data-repetition, pretraining-scaling-law, overfitting, Cornell University | **Categories**: cs.CL | **Pages**: 20

**Authors**: Justin Lovelace; Christian Belardi; Srivatsa Kundurthy; Shriya Sudhakar; Kilian Q. Weinberger

**Affiliation**: Cornell University; Stanford University

**Abstract**

> Causal language modeling (CLM) became the dominant pretraining objective when high-quality training data was abundant relative to compute. Now that compute outpaces the supply of unique data, modern training recipes routinely repeat data, and under repetition CLM is prone to overfitting. In this work, we propose to supplement CLM with denoising objectives, such as span masking, which resample corruptions on every pass to resist overfitting. Through a scaling study across model sizes, unique data budgets, and repetition counts, we show that supplementing CLM with denoising objectives reduces overfitting by nearly half at a negligible cost in single-epoch training. Models can therefore train for more epochs on the same data and reach lower loss than with CLM alone. These gains carry over to downstream math reasoning when a small domain corpus is repeated during pretraining or midtraining. Supplementing CLM with denoising is a drop-in change that extends the value of limited data.

**Key findings**

- **Finding**: 补充去噪目标可在单 epoch 训练中只付出很小代价，把重复数据下的过拟合减少近一半，并让模型在相同数据上多训若干 epoch 后达到比纯 CLM 更低的 loss。
- **Inference**: 当算力增长超过高质量唯一数据的供给时，纯 CLM 在重复数据上并非最优目标，因为固定序列每轮完全重复而掩码视图每轮重新采样。
- **Recommendation**: 在数据受限的预训练或中期训练配方中按批次混合一半去噪序列（FIM/SM/MoD），并随数据约束收紧提高去噪比例与训练 epoch 数。

**Key figures**

*Framework - Comparison of training objectives across epochs. Causal Language Modeling (first column) repeats the exact same sequence on every pass. Denoising objectives (columns 2–4) replace random span*

![Language Denoising Objectives Extend the Value of Limited Data - framework](res/2612.16107_framework.png)

*Result - In a single epoch, denoising adds only a small constant overhead. (a) Single-epoch validation loss versus training compute and fitted compute-optimal frontiers. (b) Single-epoch fit quality*

![Language Denoising Objectives Extend the Value of Limited Data - result](res/2612.16107_result.png)

**Why this ranks #2**: 把 FIM、span masking、Mixture-of-Denoisers 等去噪目标以默认 50% 比例与因果语言建模混合，在数据受限的重复训练下把过拟合降低近一半，单 epoch 训练代价很小，属于预训练目标层面的可直接替换改动。

---

### 3. Starved by Attention: Mitigating Silent Expert Death in Sparse MoEs via Transient Language-Modeling Auxiliary Loss

**arXiv**: [2612.17604](https://arxiv.org/abs/2612.17604) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, mixture-of-experts, expert-collapse, auxiliary-loss, pretraining, attention-starvation, [unverified] | **Categories**: cs.LG | **Pages**: 23

**Authors**: Hongye Jin; Linwei Li; Xiaotian Han; Xin Liu; Haoyang Wen; Sha Li; Chia-Yuan Chang; Qingyu Yin; Tuo Zhao; Binxuan Huang

**Affiliation**: [unverified]

**Abstract**

> Sparse mixture-of-experts (MoE) language models can lose functional use of entire lower-layer routed-expert banks during pretraining behind smooth loss curves and balanced steady-state routing---a failure mode we call silent expert death. Observing that these collapsed early layers receive severely weakened learning signals after a brief initial window, we introduce Language Modeling Loss as an Auxiliary Loss (LLAL), which attaches a temporary next-token prediction loss---reusing the primary output head---to the first MoE layer at the start of training and removes it entirely thereafter. Adding less than 0.4% extra training FLOPs at scale and zero permanent parameters or inference cost, LLAL yields a $1.20\times$ improvement in computation efficiency according to our fitted scaling law, consistently improves downstream accuracy up to 180B parameters, and also significantly improves router load balance without targeting routing directly. We trace both silent expert death and LLAL's effectiveness to attention starvation coupled with Pre-Norm gradient dilution---a mechanism confirmed by sublayer gradient dissections and temporary narrow sliding-window attention probes.

**Key findings**

- **Finding**: 在 180B 模型的 5-shot MMLU 上，零掩码前五个 MoE 层的 3840 个路由专家（22.6B 参数，占总容量 13%）只带来 -0.56 个百分点变化，而到达 L1 的梯度动量在最初几千步内骤降约三个数量级。
- **Inference**: 平滑的损失曲线与均衡的路由指标掩盖了浅层专家的功能性失活，根因是长序列下注意力饥饿叠加 Pre-Norm 梯度稀释。
- **Recommendation**: 在稀疏 MoE 预训练早期给第一层 MoE 挂临时的下一 token 预测辅助损失并在 2000-10000 步内线性退火到 0，附加 FLOPs 不足 0.4% 且推理零开销。

**Key figures**

*Framework - Transient Language Modeling Loss as an Auxiliary*

![Starved by Attention: Mitigating Silent Expert Death in Sparse MoEs via Transient Language-Modeling Auxiliary Loss - framework](res/2612.17604_framework.png)

*Result - Silent expert death in early MoE layers and its rescue by LLAL across 60B and 180B models (L0 dense; top-8/768*

![Starved by Attention: Mitigating Silent Expert Death in Sparse MoEs via Transient Language-Modeling Auxiliary Loss - result](res/2612.17604_result.png)

**Why this ranks #3**: 发现在 5B-180B 稀疏 MoE 预训练中早期路由专家因注意力饥饿出现静默专家死亡：180B 下零掩码前五个 MoE 层的 3840 个专家（22.6B 参数、13% 容量）仅掉 0.56 个百分点 MMLU；提出的 LLAL 只在前 2000-10000 步向首层 MoE 挂临时 LM 损失，换来 1.20x 计算效率。

---

### 4. Attention Spoils Recurrence: Reversing Memory Roles in Hybrid Language Models

**arXiv**: [2612.21548](https://arxiv.org/abs/2612.21548) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, hybrid-language-model, linear-recurrence, attention-window, kv-cache, long-context, Xi’an Jiaotong University | **Categories**: cs.LG | **Pages**: 39

**Authors**: Yingming Mao; Siyuan Feng

**Affiliation**: Xi’an Jiaotong University; Shanghai Innovation Institute

**Abstract**

> Hybrid language models interleave linear recurrence with full attention to save memory, yet full attention copies distant facts so effortlessly that recurrent layers stop learning long-range recall--stretching the verbatim KV buffer across the full history with linear cache growth. We ask: can this spoiled recurrent memory actually work, and where is its information-theoretic boundary? Across five frozen Qwen3.5 scales (0.8B--27B), recurrent keys collapse to ~4 effective dimensions out of 128, 767/768 heads on 4B fail a modeled retention screen, and capping attention at $W=256$ drops distant recall to 3.1%--15.6%. Theoretically, we derive exact finite-dimensional interference moments, overwrite failure laws, a non-Gaussian spherical Fano converse bounding any single-read decoder (385 writes vs. 321.6 in simulation), and prove that exact attention copying drives recurrent gradients exponentially to zero. A single-pass fix reverses these memory roles: randomly capping the attention window during training (M1), matching two-pass restricted-attention training in expectation at half the student forward passes. On Qwen3.5-4B and 9B, tuning 0.20%--0.38% recurrent and output-head parameters with frozen attention lifts $W=256$ retrieval on 2K--4K tasks from 10.4% to 99.0% (100% at 4K, beyond eight local attention layers) and doubles a four-sink baseline on a LongBench subset (10.49 to 21.53 F1). Swapping only the 24 recurrent state matrices between paired 600-token prompts flips answers to the donor in 100% of cases on 4B (32/32) and 9B (24/24). Inside this capacity envelope, $W=256$ cuts 64K cache memory 36.5x (2097.5 to 57.5 MiB/seq) for 2.55x H100 decode throughput on the base model; loading 4B from 1 to 16 facts at 4K lowers accuracy from 100% to 66.7%, calibrating the physical wall toward wider pretraining key geometry and on-demand local buffer re-entry.

**Key findings**

- **Finding**: 五个冻结 Qwen3.5 规模（0.8B-27B）上循环键塌缩到 128 维中的约 4 个有效维度，4B 上 767/768 个注意力头未通过保留筛选；把注意力窗口截到 W=256 后远距召回降到 3.1%-15.6%。
- **Inference**: 完整注意力的精确复制把长程召回全部委托给少数 GQA 层，使循环层梯度指数趋零，因此存在由球面 Fano 逆界给出的单次读取容量上限。
- **Recommendation**: 若部署 3:1 混合模型，可在训练中随机截断注意力窗口并只调循环与输出头参数来解锁局部窗口外的召回，W=256 时 64K 缓存可减至 1/36.5。

**Key figures**

*Framework - Reversing memory roles in a 3:1 hybrid language model. (a) In frozen Qwen3.5-4B (8 stages of 3 GDN + 1 GQA layers), exact attention copying starves recurrent gradients (Theorem 3): the 24 GD*

![Attention Spoils Recurrence: Reversing Memory Roles in Hybrid Language Models - framework](res/2612.21548_framework.png)

*Result - Three signs of dormant memory. (a) Keys occupy few effective directions at every scale. (b) A stale value can survive a weak gate or a change of key (curves show the Gaussian stale-logit mod*

![Attention Spoils Recurrence: Reversing Memory Roles in Hybrid Language Models - result](res/2612.21548_result.png)

**Why this ranks #4**: 在五个冻结的 Qwen3.5 规模（0.8B-27B）上诊断混合模型里循环层记忆被完整注意力「饿死」，再用训练期随机截断注意力窗口的单遍方法 M1、冻结注意力只调 0.20%-0.38% 循环与输出头参数，把 W=256 的 2K-4K 检索从 10.4% 提到 99.0%（4K 达 100%）。

---

### 5. Teaching Masked Diffusion Language Models to Say Nothing

**arXiv**: [2612.16095](https://arxiv.org/abs/2612.16095) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, masked-diffusion-lm, structured-output, template-infilling, token-abstention, frame-semantics, University of Texas at Arlington | **Categories**: cs.CL, cs.LG | **Pages**: 19

**Authors**: Jacob Devasier

**Affiliation**: University of Texas at Arlington

**Abstract**

> Masked diffusion language models (MDLMs) must fill every supplied mask position, even when the target text does not require every position to be filled. Without the ability to abstain from filling unnecessary positions, MDLMs fail almost completely at structured template infilling. Recent work addresses variable-length generation via special <expand> and <delete> tokens to resize the sequence, but dynamic resizing requires sequential edits and struggles when many sparse slots must be filled simultaneously. To address this, we keep the template fixed and introduce Token Abstention Training (TAT), which teaches MDLMs to fill unused mask positions with a dedicated null token (<|null|>). TAT achieves 100% schema compliance while filling entire templates in a single diffusion step, approaching a size-equivalent autoregressive model at 3.8x the throughput. Out-of-domain and cross-task transfer experiments demonstrate that TAT generalizes abstention capabilities across tasks and MDLMs. Code and data are available at https://github.com/JDevasier/token-abstention-training

**Key findings**

- **Finding**: 在 FrameNet 1.7 固定宽度 JSON 模板上，未训练的 iLLaDA-8B 填满 97.3% 的缺失角色、清洗后 F1 仅 0.005；加入 TAT 后单步去噪达到 100% 结构合规与 0.756 exact span F1。
- **Inference**: 扩散 LM 在稀疏模板抽取上的失败根源是缺少「不填」这一动作而非定位能力：oracle 给出金标准角色与长度时可达 0.804 exact span F1。
- **Recommendation**: 若用扩散 LM 做稀疏 schema 的模板抽取，可把 null token 固定在各槽位末尾并只在值槽内计损失，一次前向解出整段模板，吞吐约为匹配 Qwen2.5-7B 的 3.8 倍。

**Key figures**

*Framework - Speed-accuracy trade-off on FrameNet 1.7. Using TAT, one-step unmasking with iLLaDA-8B ap- proaches a matched Qwen2.5-7B (scaling in gray) model at 3.8× the throughput and significantly outp*

![Teaching Masked Diffusion Language Models to Say Nothing - framework](res/2612.16095_framework.png)

*Result - Fixed-width JSON-template infilling on a FrameNet 1.7 example. Holding the schema keys fixed, an off-the-shelf MDLM (top) must fill every masked slot position, inducing repetition, fabricate*

![Teaching Masked Diffusion Language Models to Say Nothing - result](res/2612.16095_result.png)

**Why this ranks #5**: 发现屏蔽扩散 LM 必须填满每个 mask 位导致模板填充崩塌（iLLaDA-8B 填满 97.3% 缺失角色、F1 仅 0.005），提出 Token Abstention Training 教模型用专用 <|null|> 弃权并只在值槽内计算去噪损失，单步解码达到 100% 结构合规与 0.756 exact span F1，吞吐约为同规模自回归模型的 3.8x。

---

### 6. PivotDraft: Redrafting Beyond the First Tree in Speculative Decoding

**arXiv**: [2612.18073](https://arxiv.org/abs/2612.18073) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, speculative-decoding, draft-tree, fp8-proxy, kv-cache-sharing, llm-inference, School of Software | **Categories**: cs.CL | **Pages**: 18

**Authors**: Lingxiao Fu; Tianci Meng; Wenji Wang; Haoyu Li; Xiaotong Ji; Rui Zhai; Ke Lu

**Affiliation**: School of Software, Henan University; Henan Provincial Engineering Research Center of Intelligent Data Processing; School of Engineering Science, University of Chinese Academy of Sciences

**Abstract**

> Under a fixed verification budget, tree-based speculative decoding trades branching width against path depth, limiting the target model to one bonus token once verification reaches a leaf. Previewing a draft tree with an intermediate proxy identifies a promising path, yet pruning existing branches cannot add tokens beyond its leaves, while redrafting within the round risks duplicate prefix-cache overhead and cascading rejections from proxy errors. To address these challenges, we introduce PivotDraft, which adds a shared-cache FP8 preview-and-redraft stage before single-pass BF16 verification. Reading the target's confirmed BF16 KV cache directly, the FP8 proxy traces a provisional trunk and predicts an in-tree or off-tree endpoint, from which the parallel block drafter expands a continuation subtree. Across five datasets (HumanEval, MBPP, GSM8K, MATH-500, and Stanford Alpaca) on Qwen3-4B and Qwen3-8B under greedy decoding and temperature-one sampling, PivotDraft raises mean acceptance length to 16.75-19.57 tokens with exact token-level equivalence to the same-width BF16 reference, achieving 7.54-13.07x end-to-end speedup over BF16 autoregressive decoding and outperforming the fastest tuned direct trees by 9.28%-13.87%.

**Key findings**

- **Finding**: 在 HumanEval、MBPP、GSM8K、MATH-500、Alpaca 五个数据集与 Qwen3-4B、Qwen3-8B 的贪心与温度 1 采样下，PivotDraft 平均接受长度达 16.75-19.57 token，端到端相对 BF16 自回归加速 7.54-13.07x。
- **Inference**: 固定验证预算下树宽与路径深度的取舍可通过 FP8 代理先挑出应重起草的路径来缓解，且生成结果与同宽度 BF16 参考逐 token 等价。
- **Recommendation**: 若已有块状 drafter，可复用目标模型已确认的 BF16 KV 做 FP8 预览，以低于更换更强 drafter 的成本获得 9.28%-13.87% 的额外吞吐提升。

**Key figures**

*Framework - End-to-end speedup over single-token BF16 autore-*

![PivotDraft: Redrafting Beyond the First Tree in Speculative Decoding - framework](res/2612.18073_framework.png)

*Result - One round of PivotDraft. The FP8 proxy uses the target’s KV cache to preview Domino’s draft tree and predicts the off-tree*

![PivotDraft: Redrafting Beyond the First Tree in Speculative Decoding - result](res/2612.18073_result.png)

**Why this ranks #6**: 在单次 BF16 验证前加一个共享目标确认 KV 的 FP8 预览-重起草阶段，让候选树越过叶子继续扩展；在五个数据集、Qwen3-4B/8B 上平均接受长度提到 16.75-19.57 token，端到端相对 BF16 自回归加速 7.54-13.07x，比最快调优直接树再高 9.28%-13.87%。

---

### 7. Beyond the Gate: Contribution-Aware Expert Skipping for MoE LLMs

**arXiv**: [2612.18209](https://arxiv.org/abs/2612.18209) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, mixture-of-experts, expert-skipping, training-free, inference-efficiency, triton-kernel, Hikvision Research Institute | **Categories**: cs.AI, cs.LG | **Pages**: 19

**Authors**: Zeliang Zong; Kai Zhang; Xin Fang; Qi Zhao; Yuchao Xu; Lixing Shen; Bo Huang; Wenming Tan; Ye Ren; Wenqi Ren; Jilin Hu

**Affiliation**: Hikvision Research Institute; School of Data Science and Engineering, East China Normal University; College of Computer Science and Technology, Zhejiang University

**Abstract**

> Mixture-of-Experts (MoE) models offer substantial computational efficiency via sparse activation, but suffer from systematic over-activation. Although fixed Top-K routing imposes a uniform compute budget, the predetermined K is often over-provisioned, leaving several selected experts to contribute negligibly to the final output. Existing training-free methods decide which experts to drop predominantly from the router's gating scores. We argue this signal is insufficient on its own: these scores are optimized for load balancing and stability, not to reflect how much each expert actually contributes to the output. A more faithful criterion is the marginal change in the output induced by skipping an expert, yet this quantity appears intractable, as it depends on the very expert output we seek to avoid computing. We propose CASE (Contribution-Aware Skipping of Experts), a plug-and-play method that estimates this marginal effect via a lightweight local approximation around the layer output. The estimator uses only quantities already available in the forward pass together with a lightweight surrogate for the expert evaluation. It yields an accurate per-activated-expert importance ranking while adding about 2\% of Full-$K$ expert-projection FLOPs, and is realized as a fused Triton kernel with negligible overhead. Requiring no training, calibration, or model modification, CASE skips 50\% of exact expert evaluations across 10 math, code, and reasoning benchmarks while retaining 99\% of full-model accuracy on most models, delivering up to 1.5x end-to-end throughput speedup.

**Key findings**

- **Finding**: CASE 在 10 个数学、代码与推理基准上跳过 50% 的精确专家计算，多数模型保留 99% 的全模型准确率，并实现最高 1.5x 端到端吞吐加速，估计全部 K 个专家贡献仅增加约 2% 的专家投影 FLOPs。
- **Inference**: 门控分数为负载均衡与优化稳定而训练并不度量输出贡献，因此按路由排名裁剪会误删高贡献专家，基于输出空间边际误差的排序更忠实。
- **Recommendation**: 部署 MoE 推理时可用 CASE 的闭式贡献分数替代按 gating 跳过，方法免训练、免校准且由一个融合 Triton kernel 实现。

**Key figures**

*Framework - Per-token normalized expert contribution share at layer 20 of Qwen3.5-35B-A3B (128 tokens across 8 batches). An expert’s contribution is the mean squared error its removal induces in the lay*

![Beyond the Gate: Contribution-Aware Expert Skipping for MoE LLMs - framework](res/2612.18209_framework.png)

*Result - Score-based selection (top) can skip strongly con- tributing experts because it uses only router scores. CASE (bottom) retains experts with larger estimated contributions, reducing output MS*

![Beyond the Gate: Contribution-Aware Expert Skipping for MoE LLMs - result](res/2612.18209_result.png)

**Why this ranks #7**: 指出免训练专家跳过只看门控分数并不忠实（Qwen3.5-35B-A3B 第 20 层的高贡献专家分散在 Top-1 到 Top-8 各档），改用层输出附近的轻量线性代理估计单专家移除误差，仅增加约 2% 全 K 专家投影 FLOPs；跳过 50% 精确专家计算仍在 10 个基准保留约 99% 准确率并带来最高 1.5x 端到端加速。

---

### 8. CoPE: Correcting Propagated and Coupled Compression Errors for Post-Training LLM Pruning

**arXiv**: [2612.14972](https://arxiv.org/abs/2612.14972) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, post-training-pruning, sparse-projection, error-compensation, semi-structured-sparsity, llm-compression, School of Computer Science and Engineering | **Categories**: cs.LG | **Pages**: 17

**Authors**: Heming Lu; Chao Zhang; Hang Zou; Li Wang; Samson Lasaulce; Lingyan Zhang; Kehua Guo; Merouane Abdelkader Debbah

**Affiliation**: School of Computer Science and Engineering, Central South University; Research Institute for Digital Future, Khalifa University; School of Mathematics and Statistics, Central South University; CRAN, University of Lorraine, CNRS; School of Artificial Intelligence, Central South University

**Abstract**

> Post-training pruning reduces the inference cost of large language models without retraining. Most existing methods prune each linear layer in isolation,overlooking errors propagated from previously pruned layers and errors introduced when projections involved in the same attention operation are pruned independently.We present CoPE, which formulates post-training pruning as a sequence of dependent sparse projections. Each projection is defined by a corrected target and two curvature matrices constructed from the model pruned so far, allowing propagated and coupled errors to be expressed within the same sparse reconstruction objective. For propagated errors, CoPE estimates the inherited output residual from paired dense and progressively pruned streams and uses it to shift the projection target before mask selection. For coupled errors, CoPE first prunes one projection. It then uses the pruned projection to set the target and curvature for pruning its partner against the dense output of the complete attention operation.Across OPT and LLaMA models, integrating CoPE into Wanda, SparseGPT, and OBR improves performance under both unstructured and semi-structured sparsity, reducing perplexity by up to 46% while retaining practical post-training efficiency. These results extend layer-wise pruning beyond isolated weight reconstruction by correcting errors across sequential pruning steps and interdependent attention operations.

**Key findings**

- **Finding**: CoPE 作为即插即用校正集成进 Wanda、SparseGPT、OBR，在 OPT 与 LLaMA 的 50-70% 非结构稀疏及 2:4/4:8 半结构稀疏设置下最高降低 46% 困惑度，且不增加推理代价。
- **Inference**: 逐层独立重建忽略了前序剪枝改变后续激活所造成的传播误差，以及 Q-K 等组合投影单独匹配不保值组合输出的耦合误差，二者需在同一稀疏重建目标中联合校正。
- **Recommendation**: 在高稀疏档位复用现有 one-shot 剪枝基线时优先启用 CoPE 的传播残差校正（配对 dense 与渐进剪枝双流）以及 Q-K 耦合曲率。

**Why this ranks #8**: 把后训练剪枝形式化为一串带校正目标与两个曲率矩阵的依赖稀疏投影，在同一目标内校正跨层传播误差与同一注意力操作内 Q-K 的耦合误差；插入 Wanda、SparseGPT、OBR 后在 OPT 与 LLaMA 的 50-70% 非结构稀疏及 2:4/4:8 半结构稀疏下最高降低 46% 困惑度，无推理开销。

---

### 9. Latent Geometry Compression for Spatially Intelligent Multimodal LLMs

**arXiv**: [2612.15037](https://arxiv.org/abs/2612.15037) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, spatial-reasoning, multimodal-llm, latent-compression, 3d-foundation-model, geometry-tokens, Samsung AI Cambridge | **Categories**: cs.AI, cs.CL, cs.CV, cs.MM | **Pages**: 16

**Authors**: Davide Caffagni; Adrian Bulat; Alberto Baldrati; Ioannis Maniadis Metaxas; Lorenzo Baraldi; Marcella Cornia; Georgios Tzimiropoulos

**Affiliation**: Samsung AI Cambridge; University of Modena and Reggio Emilia; Queen Mary University of London

**Abstract**

> Spatial intelligence remains a key weakness of Multimodal Large Language Models (MLLMs). Current solutions either couple the MLLM with a heavy 3D foundation model at inference, or supervise its visual tokens with frame-level geometric signals, such as camera poses or latent features. However, spatial questions typically require a holistic understanding of the scene that local supervision does not enforce. We introduce GeoZip, a framework that compresses the latent geometry of a 3D foundation model into a compact set of tokens that summarize the scene. These geometry tokens are read by a lightweight predictor trained to reconstruct cross-view features that a frozen 3D teacher extracts from all frames. Since both the teacher and the predictor are discarded after training, GeoZip needs neither 3D annotations nor a 3D encoder at inference. Applied to different MLLMs, GeoZip yields a family of state-of-the-art spatial understanding models: measured on the challenging VSI-Bench, GeoZip at the 2B parameter scale already outperforms all competing methods at comparable size and backbone, and surpasses or competes against models up to $4\times$ larger requiring heavy 3D encoders at inference time.

**Key findings**

- **Finding**: GeoZip 把跨数千 token 的特征图压缩进约 128 个几何 token 的瓶颈，由冻结 3D 教师从全部帧计算的特征作为整体重建目标，训练后几何教师与预测器均被丢弃。
- **Inference**: 逐帧相机位姿或逐 token 特征对齐这类局部监督无法强制整体场景理解，只有全局重建瓶颈才迫使 MLLM 形成紧凑的场景几何编码。
- **Recommendation**: 想在不增加推理延迟的前提下提升 MLLM 空间能力时，可在用户查询后附加少量几何 token 作为输入参与单次 prefill，仅在训练期挂几何预测器。

**Key figures**

*Framework - Performance on VSI-Bench at different compute budgets. GeoZip delivers state-of-the-art performance without a 3D encoder, while consuming a fraction of the TFLOPs. Notably, GeoZip-2B is comp*

![Latent Geometry Compression for Spatially Intelligent Multimodal LLMs - framework](res/2612.15037_framework.png)

*Result - Overview of GeoZip. A short block of geometry tokens is appended after the user query, so that it can attend to every frame. During training, a geometry predictor reconstructs from their hid*

![Latent Geometry Compression for Spatially Intelligent Multimodal LLMs - result](res/2612.15037_result.png)

**Why this ranks #9**: 把冻结 3D 基础模型的潜几何压缩成一小段几何 token（如 128 个），由轻量预测器重建跨视角稠密特征，训练后教师与预测器全部丢弃，推理既无需 3D 标注也无需 3D 编码器；2B 规模在 VSI-Bench 上超过同尺寸方法并与最高 4 倍更大的重 3D 编码器模型相当或更好。

---

### 10. BCA: Bidirectional Causal Attention

**arXiv**: [2612.22625](https://arxiv.org/abs/2612.22625) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, causal-attention, bidirectional-context, long-context, kv-cache, linear-attention, MRS Research at Meta | **Categories**: cs.AI, cs.CL | **Pages**: 26

**Authors**: Bailin Wang; Chong Wang

**Affiliation**: MRS Research at Meta

**Abstract**

> Causal attention makes generation efficient by computing each key once, from its left context, and reusing it from a frozen KV cache. But causality constrains only the query at each step, not the cache it reads: an earlier key may absorb its right context, the tokens observed after it up to the current query. We call this capability bidirectional decoding. Existing approaches either lack it or realize it only by re-encoding the prefix at every step. We introduce Bidirectional Causal Attention (BCA), which realizes it natively with a self-updating cache. BCA encodes each key's right context with a segmental linear attention, and linearity lets every key draw on the prefix states of a single causal scan. Attention folding rewrites the right-context contribution as a dot product of query and key features, so BCA is standard attention with a few extra dimensions: training is one scan followed by one attention pass, and decoding keeps the cache append-only. With dedicated kernels, BCA trains at step times comparable to standard attention on the same local-global backbone. On a compute-optimal ladder from 3e18 to 1e21 FLOPs, full attention needs 15-26% more compute to match BCA's loss; BCA also improves long-context performance on RULER up to 128K and mitigates the accuracy drop of standard causal attention on value-before-key retrieval.

**Key findings**

- **Finding**: 在 3e18 到 1e21 FLOPs 的算力最优阶梯上，全注意力需要多 15-26% 的计算才能匹配 BCA 的 loss，BCA 同时改善 RULER 最长 128K 的长上下文表现并缓解先值后键检索上的准确率下降。
- **Inference**: 因果性只约束当前步的 query 而不限制它读取的 key，因此可引入自更新缓存提供双向上下文而不必每步重编码前缀。
- **Recommendation**: 在长上下文且信息以值先于键形式出现的检索场景遇到标准因果注意力掉点时，可考虑采用 BCA/SW-BCA，其训练步时在同一 local-global 骨干上与标准注意力可比。

**Key figures**

*Framework - BCA at a glance. (a) In standard causal attention, the key an earlier token presents is its frozen cached key (left context only); in BCA it also incorporates the right context observed so fa*

![BCA: Bidirectional Causal Attention - framework](res/2612.22625_framework.png)

*Result - Left-context links point into a query (to- ken 4 pools {1, 2, 3}); right-context links point into an earlier token. BCA adds the latter, forming the highlighted path 3 →1 →4—one no standard ca*

![BCA: Bidirectional Causal Attention - result](res/2612.22625_result.png)

**Why this ranks #10**: 在保持 append-only KV 缓存的前提下让每个 key 也吸收其右侧上下文，attention folding 后等价于标准注意力只多几维；在算力最优阶梯 3e18 到 1e21 FLOPs 上全注意力需多 15-26% 算力才能追平其 loss，并改善 RULER 最长 128K 与先值后键检索。

---

### 11. SAMTok-v2: A Flexible-Prompt Object Tokenizer with Dense Grounded Data at Scale

**arXiv**: [2612.14240](https://arxiv.org/abs/2612.14240) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, object-tokenizer, grounding, multimodal-llm, segmentation, dense-captioning, ByteDance | **Categories**: cs.CV | **Pages**: 53

**Authors**: Haobo Yuan; Yueyi Sun; Yujing Wang; Ceyuan Yang; Haodong Duan; Xin Zhang; Ming Zeng; Cheng Chen; Guangcan Mai; Lu Qi; Yunhai Tong; Tao Zhang

**Affiliation**: ByteDance; UC Merced; PKU; WHU

**Abstract**

> Pixel-level abilities let a multimodal large language model (MLLM) perceive and refer to image regions. SAMTok shows that two discrete tokens can represent an object, enabling an unchanged MLLM to learn region understanding and mask generation through next-token prediction. However, its tokenizer requires mask inputs, its training data provide limited dense grounded descriptions, and balancing region understanding with mask generation remains challenging. We present SAMTok-v2 with four significant improvements: (1) A flexible-prompt object tokenizer maps point, box, and mask prompts to a shared two-token representation. (2) DenseWorld-v2 annotates 11.2M SA-1B images with object masks and dense captions linked through phrase-to-object associations. We use these interleaved text and object tokens for mid-training with general VQA replay. (3) Post-training constructs experts for segmentation, region captioning, dense grounded captioning, and VQA. Cold-start SFT on expert-generated responses and multi-teacher on-policy distillation (MOPD) integrate their capabilities, with balanced loss contributions across expert routes. (4) Re-Refer repairs referring expressions for segmentation evaluation, giving the Re-RES benchmark, while a DGC benchmark separately measures caption content and phrase-to-mask grounding. SAMTok-v2 4B achieves 79.5 gIoU on GRES, 65.5 grounded recall on DGC, and 68.6 on REGC. Its average across six VQA benchmarks is 79.1, 0.5 points below its backbone. We also provide various model sizes from 0.8B to 27B.

**Key findings**

- **Finding**: SAMTok-v2 4B 在 GRES 达 79.5 gIoU、DGC grounded recall 65.5、REGC 达 68.6，六个 VQA 基准平均 79.1、仅比其骨干低 0.5 分，并提供 0.8B 到 27B 的模型族。
- **Inference**: 用两 token 对象表示配合大规模稠密 grounded 监督与多教师 on-policy 蒸馏，可在不改变 MLLM 主干的前提下同时获得区域理解与掩码生成能力。
- **Recommendation**: 构建区域级多模态模型时可复用 DenseWorld-v2 的短语-对象关联数据做 mid-training，并用多教师 on-policy 蒸馏平衡各任务专家，同时用 Re-RES 与 DGC-Bench 分开评测 grounding 与 caption。

**Key figures**

*Framework - Overview of SAMTok-v2. (a) Compared to SAMTok, SAMTok-v2 supports flexible visual prompts (point, box, and mask) using a unified encoder and discrete tokenizer. (b) SAMTok-v2 scales up in bot*

![SAMTok-v2: A Flexible-Prompt Object Tokenizer with Dense Grounded Data at Scale - framework](res/2612.14240_framework.png)

*Result - Overview of the DenseWorld-v2 data engine. The pipeline progresses from open-vocabulary tagging (RAM++ [29] and Qwen3-VL [4]) and instance segmentation (SAM3 [8]) to region-level object capti*

![SAMTok-v2: A Flexible-Prompt Object Tokenizer with Dense Grounded Data at Scale - result](res/2612.14240_result.png)

**Why this ranks #11**: 把点/框/掩码提示统一映射为共享的两 token 对象表示，并用 DenseWorld-v2 为 11.2M 张 SA-1B 图像标注掩码与密集 caption，再经冷启动 SFT 与多教师 on-policy 蒸馏整合分割、区域描述、密集 grounded 描述与 VQA 专家；4B 模型在 GRES 达 79.5 gIoU、DGC grounded recall 65.5。

---

### 12. HiDraft: Long Context Speculative Decoding with Hierarchical Drafter KV

**arXiv**: [2612.14420](https://arxiv.org/abs/2612.14420) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, speculative-decoding, long-context, sliding-window-attention, kv-cache-offloading, llm-serving, National Yang Ming Chiao Tung University | **Categories**: cs.AI, cs.LG | **Pages**: 11

**Authors**: Po-Shen Chen; Brian J Chan; Chi-Chih Chang; Yahya Emara; Hen-Hsen Huang; Mohamed Abdelfattah; Kai-Chiang Wu

**Affiliation**: National Yang Ming Chiao Tung University; Cornell University; Institute of Information Science, Academia Sinica

**Abstract**

> Speculative decoding drafters have moved to sliding-window attention to bound their KV memory and drafting time at long context, but a window cannot read distant context, and acceptance length falls by up to 43% at 256K tokens. We present HiDraft, a training-free, lossless method that gives a sliding-window drafter distant context at the memory and drafting time of its window. In every verification pass, the target's attention selects the pages of distant context that the drafter reads, and a hierarchical drafter KV keeps unselected pages in host DRAM and fetches selected ones while verification runs. Across eleven drafter-target pairs, HiDraft decodes up to 2.6x faster than the sliding window, and it raises the mean speedup of DFlash2 over the target from 2.82x to 4.04x. It also enhances full-attention drafters at long context, making DSpark decode 45% faster at 256K tokens. In concurrent serving, HiDraft supports 2.2x more requests than GPU-resident selection at a step latency close to the window's. Our code is available at https://github.com/sharar-project/HiDraft.

**Key findings**

- **Finding**: 滑窗 drafter 在 256K token 时接受长度下降最多 43%；HiDraft 在 11 组 drafter-target 对上最高比滑窗快 2.6x，把 DFlash2 相对目标的平均加速从 2.82x 提升到 4.04x，并让 DSpark 在 256K 下快 45%。
- **Inference**: drafter 并不需要更多上下文，只需目标模型注意力已经选中的那部分远距页，因此能在窗口级显存与步时下恢复长上下文接受长度。
- **Recommendation**: 现有滑窗 drafter（DFlash2、DSpark、MTP head）可直接接入 HiDraft 的页选择与主机 DRAM 分层 KV，无需训练；并发服务下比 GPU 常驻选择多支持 2.2x 请求。

**Key figures**

*Framework - What a drafter reads to draft the next tokens (one cell is a*

![HiDraft: Long Context Speculative Decoding with Hierarchical Drafter KV - framework](res/2612.14420_framework.png)

*Result - Full-attention drafter cost on Qwen3.8-27B at eight*

![HiDraft: Long Context Speculative Decoding with Hierarchical Drafter KV - result](res/2612.14420_result.png)

**Why this ranks #12**: 让目标模型每轮验证时用注意力选出 drafter 该读的远距 KV 页，未选页留在主机 DRAM；训练-free 恢复滑窗 drafter 的长上下文接受长度（滑窗在 256K 下接受长度下降最多 43%），在 11 组 drafter-target 对上最高比滑窗快 2.6x，把 DFlash2 的平均加速从 2.82x 提到 4.04x。

---

### 13. REFILL: Post-Answer Cache Completion with Pixel Pre-Pruning for Efficient Multi-Turn Vision-Language Models

**arXiv**: [2612.14464](https://arxiv.org/abs/2612.14464) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, vision-language-model, visual-token-pruning, kv-cache-reuse, multi-turn, training-free, Electronic Engineering | **Categories**: cs.CL, cs.CV, cs.LG | **Pages**: 32

**Authors**: Minyoung Lee; Ki-Seok Chung

**Affiliation**: Department of Electronic Engineering, Hanyang University

**Abstract**

> High-resolution vision-language models process numerous visual tokens, making inference computationally expensive. Visual token pruning reduces this cost, but many methods focus on single-turn inference. In multi-turn interactions, users may ask different questions about the same image. Reusing a cache pruned for the first question may prevent access to information needed later, while recomputing the visual context incurs repeated computation. We propose REFILL, a training-free method that separates first-answer computation from reusable visual key-value (KV) cache preparation. REFILL applies resolution-corrected pixel pruning before visual encoding and selects question-relevant tokens at an intermediate language-model layer for the first answer. Afterward, it completes the retained pool's upper-layer KV cache from stored hidden states, allowing subsequent questions to select different subsets. Across six benchmarks on InternVL3, InternVL3.5, and Qwen2.5-VL, REFILL speeds up the first answer by 1.39-1.43x on InternVL and 1.16-1.17x on Qwen2.5-VL in GPU time, excluding CPU preprocessing, while keeping six-task mean accuracy within 1.2 points of inference without visual-token pruning on first and later turns. In document dialogs with accumulated history, completion significantly improves later-turn accuracy over reusing the visual cache pruned for the first question in five of six model-task pairs, by 3.4-22.1 points. Completion adds computation, but its latency can be hidden when sufficient idle time and spare GPU capacity are available between turns.

**Key findings**

- **Finding**: 在 InternVL3、InternVL3.5、Qwen2.5-VL 与六个基准上，REFILL 的首答 GPU 时间相对不剪枝提速 1.39-1.43x（InternVL）与 1.16-1.17x（Qwen2.5-VL），六任务平均准确率在首轮与后续轮均保持在不剪枝 1.2 分以内。
- **Inference**: 首答只需问题相关子集，而完整保留池的 KV 补全可放到轮次间隙执行，从而避免为同一图像的不同问题重复 prefill。
- **Recommendation**: 多轮同图对话可把视觉 KV 池与首答解耦：保留问题无关的像素级池，后续问题再动态选子集；在文档对话累积历史下，补全比复用首问剪枝缓存高 3.4-22.1 分。

**Key figures**

*Result - Typical architecture of a vision-language model.*

![REFILL: Post-Answer Cache Completion with Pixel Pre-Pruning for Efficient Multi-Turn Vision-Language Models - result](res/2612.14464_result.png)

**Why this ranks #13**: 把首答计算与可复用视觉 KV 缓存的准备拆开：先在视觉编码前做分辨率校正的像素剪枝形成保留池，再在中间层选问题相关 token 生成首答，答后由保存的隐状态补全保留池上层 KV；InternVL 首答提速 1.39-1.43x、Qwen2.5-VL 1.16-1.17x，六基准平均准确率差距在 1.2 分内。

---

### 14. A Spatially Composable Visual Magnitude Direction Enables Causal Control of Quantity Decisions in Vision-Language Models

**arXiv**: [2612.14485](https://arxiv.org/abs/2612.14485) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, vision-language-model, mechanistic-interpretability, steering, numerosity, activation-addition, 1011.ai | **Categories**: cs.CV | **Pages**: 9

**Authors**: Libo Long; Jianhui Pang

**Affiliation**: 1011.ai; College of Engineering and Design, Hunan Normal University; College of Mathematics and Computer, Guangdong Ocean University

**Abstract**

> Vision-language models (VLMs) can answer quantity questions without revealing whether decisions rely on numerosity or correlated visual cues. We identify the Visual Magnitude Fiber (VMF), a one-dimensional direction in early multimodal layers that organizes signed regional numerosity differences. Estimated from 500 synthetic dot arrays, VMF transfers without refitting to rendered and natural images and to new spatial comparisons. Under the strongest count-compactness conflict, VMF follows true count on 98.7 percent of images while direct-answer accuracy falls to 51.3 percent; a reasoning prompt partially recovers count-following to 68.8 percent but remains far below the represented signal. Spatially balanced activation addition controls which region is judged more numerous, reaching 92.3 percent targeted success on natural images; matched random and orthogonal directions remain near chance. Conversely, VMF removal reduces CountBench-Hard accuracy by 16.8 points while largely preserving non-quantity behavior. The effects replicate across models, and VMF removal disproportionately erodes the reasoning-prompt advantage. VMF therefore provides a reusable approximate-numerosity coordinate and a training-free interface for causal control.

**Key findings**

- **Finding**: 在最强的计数-紧凑度冲突下，VMF 在 98.7% 的图像上跟随真实计数而直接回答准确率降至 51.3%，推理提示只把计数跟随部分恢复到 68.8%；空间平衡的激活加法在自然图上达到 92.3% 的目标区域判定成功率。
- **Inference**: VLM 内部存在可线性读取的近似数量坐标，但行为输出可能被紧凑度等连续视觉线索主导，呈现表征与行为的分离。
- **Recommendation**: 调试或评测数量/计数问答时可抽取并干预 VMF 做因果控制，但需注意该效应在 LLaVA-1.5 上接近零，跨架构应用前先验证其可读性。

**Key figures**

*Framework - Learning and reusing VMF. We estimate a single direction from left–right regional contrasts on synthetic dots and freeze it. The same direction transfers zero-shot to rendered and natural im*

![A Spatially Composable Visual Magnitude Direction Enables Causal Control of Quantity Decisions in Vision-Language Models - framework](res/2612.14485_framework.png)

*Result - Quantity differences form a dominant continuous geometry in early multimodal hidden states. (a) Layer-3 regional contrasts are organized primarily along one principal component. (b) The inde*

![A Spatially Composable Visual Magnitude Direction Enables Causal Control of Quantity Decisions in Vision-Language Models - result](res/2612.14485_result.png)

**Why this ranks #14**: 从 500 张合成点阵估计出可零样本迁移到渲染图与自然图的一维视觉量级方向 VMF：最强计数-紧凑度冲突下 VMF 有 98.7% 跟随真实计数而直接回答准确率跌到 51.3%，空间平衡的激活加法可达 92.3% 目标区域判定成功率，移除 VMF 则让 CountBench-Hard 掉 16.8 分。

---

### 15. Adaptive Spatial Reasoning with Evolving Visual Expert Selection

**arXiv**: [2612.15172](https://arxiv.org/abs/2612.15172) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, mixture-of-experts, spatial-reasoning, multimodal-llm, visual-expert-selection, 3d-understanding, University of Edinburgh | **Categories**: cs.CV | **Pages**: 18

**Authors**: Yu Cheng; Zhipeng Du; Hakan Bilen

**Affiliation**: University of Edinburgh

**Abstract**

> Geometric priors from pretrained 3D reconstruction models have become a common way to improve 3D spatial understanding {and reasoning} in multimodal large language models (MLLMs). However, different spatial tasks may benefit from {distinct} visual priors, suggesting the need for adaptive selection and integration of complementary representations rather than relying primarily on geometry alone. To this end, we introduce MoVE-MLLM, a mixture-of-visual-experts framework that adaptively selects and integrates complementary pretrained representations spanning semantic, object-centric, temporal, generative, and geometric priors. A language-guided hierarchical router conditions on the evolving reasoning states to select relevant experts across layers while preserving their spatial structure during fusion. Experiments on 3D scene understanding and spatial reasoning benchmarks reveal distinct preferences for visual experts across tasks and demonstrate the benefits of adaptive expert selection. Notably, our 3B model outperforms larger 7B geometry-enhanced baselines on 3D detection and grounding.

**Key findings**

- **Finding**: MoVE-MLLM 的 3B 模型在 3D 检测与 grounding 上超过更大的 7B 几何增强基线，并在五个基准上用仅多视角 RGB 输入验证了有效性。
- **Inference**: 度量类空间任务依赖几何先验而识别与关系推理更依赖语义与物体中心特征，单一固定几何表示不足，需按层演化的隐状态动态路由互补专家。
- **Recommendation**: 做 3D 空间 MLLM 时可把异构预训练视觉骨干经轻量适配器组成专家池，在选定 LLM 层按当前隐状态稀疏路由并注入视觉 token，融合时保留各专家的空间结构。

**Key figures**

*Framework - Adaptive visual expert selection for spatial reasoning. Given multi-view images and a navigation query, VG-LLM [55], which incorporates geometric features into an MLLM, incorrectly predicts*

![Adaptive Spatial Reasoning with Evolving Visual Expert Selection - framework](res/2612.15172_framework.png)

*Result - Overview of MoVE-MLLM. A heterogeneous visual expert pool extracts complementary visual representations, which are aligned through lightweight adapters. At selected LLM layers, language-guid*

![Adaptive Spatial Reasoning with Evolving Visual Expert Selection - result](res/2612.15172_result.png)

**Why this ranks #15**: 提出以语言引导的分层路由器按演化的推理隐状态在多个 LLM 层动态选择语义、物体中心、时序、生成、几何五类视觉专家并保持空间结构的混合视觉专家 MLLM；3B 模型在 3D 检测与 grounding 上超过更大的 7B 几何增强基线，在五个基准上仅用多视角 RGB 输入验证。

---

### 16. BraidKV: Bandwidth-Demand-Aware KV Cache Placement for Agentic LLM Serving

**arXiv**: [2612.16196](https://arxiv.org/abs/2612.16196) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, kv-cache, agentic-serving, storage-hierarchy, prefill-overlap, cache-placement, Hong Kong University of Science and | **Categories**: cs.DC, cs.LG | **Pages**: 16

**Authors**: Qijing Li; Chiheng Lou; Wencong Lin; Hao Wang; Ying Zhang; Kaiqiang Xu; Kai Chen

**Affiliation**: Hong Kong University of Science and Technology; Peking University; Tencent; Stevens Institute of Technology; Meta

**Abstract**

> Agentic LLM workloads reuse long, growing contexts across many turns. Serving systems therefore cache KV tensors in a storage hierarchy of HBM, DRAM, and SSD, and overlap KV loading with prefill computation layer by layer. To decide which tier holds each KV, existing systems rely on reuse probability, keeping the KV most likely to be reused in the fastest tiers. We observe that under layerwise overlap, this criterion misses what causes GPU stalls: a lower-tier hit stalls the GPU only when loading falls behind computation, so the KV reused soonest may not need to reside in the fastest tier. We present BraidKV, which places KV by how fast each request must load it rather than how soon the KV will be reused. BraidKV splits each request's KV blocks across tiers so that their concurrent loading keeps pace with prefill. It predicts each request's loading-time budget from its tool call, chooses splits with minimal fast-tier occupancy, evicts the blocks that add the least stall under contention, and overlaps eviction with loading so that KV can be stored without replicas. Across two agentic workloads and three models, BraidKV reduces GPU stall time by up to 90.7% and improves mean TTFT by 1.1-5.9$\times$ compared with state-of-the-art systems.

**Key findings**

- **Finding**: 在两种 agentic 工作负载与三个模型上，BraidKV 最多降低 90.7% 的 GPU stall 时间，并把平均 TTFT 相对最先进系统提升 1.1-5.9x；现有系统中未被计算隐藏的加载时间占 prefill 时间的 23-29%。
- **Inference**: 逐层重叠下只有加载落后于计算才会 stall，因此最快被复用的 KV 未必需要驻留最快层，存储层级应按带宽资源而非缓存等级来分配。
- **Recommendation**: 服务长上下文 agent 请求时可依据当前 tool call 预测下轮新增 token 长度，对每条请求做跨层切分形成逐层加载流水线，并让淘汰与加载重叠以避免跨层副本。

**Key figures**

*Framework - BraidKV splits a request’s KV across tiers so that its loading keeps pace with prefill.*

![BraidKV: Bandwidth-Demand-Aware KV Cache Placement for Agentic LLM Serving - framework](res/2612.16196_framework.png)

*Result - Multi-turn pattern of a coding agent. Context accu- mulates across rounds, enabling substantial KV reuse.*

![BraidKV: Bandwidth-Demand-Aware KV Cache Placement for Agentic LLM Serving - result](res/2612.16196_result.png)

**Why this ranks #16**: 指出逐层重叠下按复用概率放置 KV 搞错了 stall 的成因，改为按每条请求所需的加载带宽把它跨 HBM/DRAM/SSD 切分，并可由当前工具调用预测下一轮长度分布得到加载时间预算（覆盖下一轮 95% 概率）；在两种 agentic 工作负载、三个模型上最多降低 90.7% GPU stall 时间，平均 TTFT 提升 1.1-5.9x。

---

### 17. Into the Continuum: Efficient Semi-Continuous Diffusion LLMs

**arXiv**: [2612.16310](https://arxiv.org/abs/2612.16310) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, diffusion-language-model, semi-continuous, autoregressive-conversion, block-diffusion, code-generation, National University of Singapore | **Categories**: cs.CL | **Pages**: 37

**Authors**: Xinyang Zhou; Zigeng Chen; Qi Li; Xinchao Wang

**Affiliation**: National University of Singapore

**Abstract**

> Continuous diffusion language models refine partially resolved token representations across denoising steps, but learning this generation mechanism typically requires substantial training. We present Semi-Continuous Diffusion Language Model (SC-dLLM), the first low-data conversion of pretrained autoregressive (AR) LLMs to blockwise continuous-state generation. Joint endpoint reconstruction and interior denoising adapt the same predictor to MASK inputs, continuous states, and clean-token context. SC-dLLM starts each block from discrete masks, refines unresolved predictions through stochastic continuous states, and commits confident predictions to discrete tokens. This semi-continuous process lets unresolved positions retain and revise partial denoising states while completed tokens provide context for further generation. The 7B conversion uses approximately 1.1B additional training tokens, about $1/41$ of ELF's OpenWebText training budget. Across seven benchmarks spanning code generation, mathematics, instruction following, and knowledge-intensive QA, our 1.5B and 7B models achieve overall scores of 46.8 and 63.89, outperforming their AR initializers, AR fine-tuning controls, Fast-dLLM v2, and Fast-dLLM v2-FT. On HumanEval Plus and MBPP Plus, the 7B model outperforms Fast-dLLM v2 by 1.83 and 8.47 points while achieving 1.27$\times$ and 1.14$\times$ throughput, respectively. Code: https://github.com/xyangzhou/SC-dLLM & Model: https://huggingface.co/xyangzhou/SC-dLLM

**Key findings**

- **Finding**: 7B 转换只用约 1.1B 额外训练 token（约为 ELF 的 OpenWebText 训练预算的 1/41），七个基准上 1.5B 与 7B 总分达 46.8 与 63.89；在 HumanEval Plus 与 MBPP Plus 上比 Fast-dLLM v2 高 1.83 与 8.47 分，吞吐为 1.27x 与 1.14x。
- **Inference**: 从 MASK 而非高斯噪声开始能让自回归权重沿用已具备的掩码 token 预测能力，是有限数据预算下转换可行的关键。
- **Recommendation**: 若要从现成自回归模型获得块状并行解码，可先用连续端点初始化建立同位置掩码预测，再联合训练端点重建与块内连续状态去噪。

**Key figures**

*Framework - Discrete, continuous, and semi-continuous generation. Fast-dLLM v2 refines discrete predictions within each block through prediction and remasking. ELF starts from noise and evolves a full s*

![Into the Continuum: Efficient Semi-Continuous Diffusion LLMs - framework](res/2612.16310_framework.png)

*Result - Training and generation in SC-dLLM. (a) Training uses same-position reconstruction, a shared time within each block, and noisy preceding blocks. (b) Cached discrete context conditions the ac*

![Into the Continuum: Efficient Semi-Continuous Diffusion LLMs - result](res/2612.16310_result.png)

**Why this ranks #17**: 把预训练自回归 LLM 以低数据预算转成块状连续状态生成的半连续扩散 LM：7B 转换仅需约 1.1B 额外训练 token，约为 ELF 的 OpenWebText 预算的 1/41；七个基准上 1.5B 与 7B 总分 46.8 与 63.89，超过 AR 初始化器、AR 微调对照与 Fast-dLLM v2。

---

### 18. Thinking with Spatial Evidence: 3D-Grounded Evidence Learning for Video Spatial Understanding

**arXiv**: [2612.17323](https://arxiv.org/abs/2612.17323) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, video-spatial-reasoning, 3d-grounding, vision-language-model, chain-of-thought, oriented-bounding-box, INSAIT | **Categories**: cs.CV | **Pages**: 12

**Authors**: Deheng Zhang; Letian Shi; Sayan Deb Sarkar; Runyi Yang; Yuqian Fu; Lei Sun; Kanzhi Wu; Luc Van Gool; Ajad Chhatkuli; Danda Pani Paudel

**Affiliation**: INSAIT, Sofia University “St. Kliment Ohridski”; Stanford University; vivo Mobile Communication Co., Ltd; KAUST

**Abstract**

> Video spatial reasoning requires models to integrate visual information across frames to understand spatial relationships. Models trained with final-answer-only supervision can exploit biases in the training distribution without learning to identify the visual evidence that supports their predictions. This motivates explicit supervision of both what spatial evidence a model should extract and how it should reason from that evidence. We present Thinking with Spatial Evidence, a framework for learning task-driven 3D evidence grounding and spatial question answering by reasoning on the same geometric evidence. Our approach decomposes spatial question answering into two stages. First, the vision-language model (VLM) predicts task-driven object instances as frame-wise oriented 3D bounding boxes. Using estimated camera poses, these predictions are aligned and fused into a shared reference coordinate frame. Second, the VLM answers the question based on both the video and the predicted 3D evidence. We supervise evidence grounding and evidence-conditioned spatial reasoning with stage-specific objectives. For evidence grounding, we combine structured-output supervision with a multi-view reprojection objective that enforces geometric consistency across views. For question answering, we distill geometric computation rules into the answering VLM through chain-of-thought (CoT) supervision, and generate response from the video, question, and boxes. Compared with a direct-answer-only baseline, our model improves performance by 13.1 points on ReVSI. By directly supervising the 3D evidence underlying spatial answers, Thinking with Spatial Evidence teaches models not only to predict the correct answer, but also to identify and reason from the spatial evidence. Our code, checkpoints will be publicly available. Project page: https://insait-institute.github.io/EvidenceThinker/

**Key findings**

- **Finding**: 与仅答案监督的直接回答基线相比，Thinking with Spatial Evidence 在 ReVSI 上提升 13.1 分，其证据接地阶段用逐帧有向 3D 框的结构化输出监督加多视角重投影目标保证跨视角几何一致。
- **Inference**: 只监督最终答案会让模型利用训练分布偏置走语言捷径，显式监督「应提取哪些空间证据」与「如何据其推理」才能学到可依赖的视觉证据。
- **Recommendation**: 做视频空间问答时可复用其两阶段方案：先训接地阶段输出跨帧对齐的 3D 框，再用规则生成的计算轨迹做 CoT 监督训练作答阶段。

**Key figures**

*Framework - Video spatial reasoning with 3D evidence. (a) Direct answering methods leave evidence implicit and can exploit biases. (b) Tool-built 3D input methods need hand-designed pipelines. (c) Refer*

![Thinking with Spatial Evidence: 3D-Grounded Evidence Learning for Video Spatial Understanding - framework](res/2612.17323_framework.png)

*Result - Method overview. (a) Grounding uses cross-entropy and reprojection supervision. (b) Answering learns rule-generated calcula- tion traces and answers from ground-truth boxes. (c) Frame-local*

![Thinking with Spatial Evidence: 3D-Grounded Evidence Learning for Video Spatial Understanding - result](res/2612.17323_result.png)

**Why this ranks #18**: 把视频空间问答拆成两步：VLM 先按问题预测逐帧有向 3D 框并借估计相机位姿对齐融合到共享坐标系，再以该 3D 证据作答；分别用结构化输出监督、多视角重投影一致性目标与 CoT 几何规则蒸馏监督两阶段，相比仅答案监督基线在 ReVSI 上提升 13.1 分。

---

### 19. Gordian: Cutting the Knot to Upcycle Transformers into Position-Free Long-Context Hybrids

**arXiv**: [2612.18111](https://arxiv.org/abs/2612.18111) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, hybrid-language-model, nope, rope-removal, upcycling, long-context, Advanced Micro Devices | **Categories**: cs.CL | **Pages**: 28

**Authors**: Vansh Bhatia; Mehdi Rezagholizadeh; Aref Jafari; Vikram Appia; Zhenyu Gu; Emad Barsoum

**Affiliation**: Advanced Micro Devices, Inc.

**Abstract**

> Hybrid language models interleave linear-attention or state-space layers with a few softmax-attention layers. Because the recurrent layers encode token order, hybrids pretrained from scratch can drop positional encodings, but the cheap route to a hybrid, upcycling a pretrained transformer, inherits the teacher's rotary embeddings (RoPE) and their limit at the trained length. Gordian removes RoPE during upcycling, with no pretraining, once two things are right. Timing: removed late in distillation, RoPE costs 7.3 points that the model never recovers; removed on random steps early, it costs little. Memory: past the trained window the hybrid fails not in attention but in the linear layers that now carry position, which keep more history than they saw in training; a training-free memory floor and attention temperature correct this, and CARVE places the attention layers. On eight hybrids from four base models, our NoLo models stay within 3 points of their RoPE twins inside the trained window in 22 of 24 cells and match or beat them at 256k, four times the trained length, while decoding 3x faster than the dense base with 3% of its KV cache. On natively pretrained Qwen3.5, NoPE leads its RoPE twin at 2B and is level at 4B except at 128k; pretrained from scratch, it also beats RoPE. (Code and models will be released soon.)

**Key findings**

- **Finding**: 在蒸馏随机步早期移除 RoPE 只在训练窗内损失 0.6 分（25% 数据）到 2.3 分（全预算），晚期移除则损失 7.3 分且不恢复；加入记忆下限与注意力温度两项训练-free 修正后，NoLo-NoPE 在 24 格中的 22 格距 RoPE 双胞胎 3 分以内，并在 256k 上持平或超过。
- **Inference**: 超过训练窗后混合模型的失败不在注意力层，而在承载位置信息的线性循环层保留了超出训练所见的历史，需对早期线性层施加记忆下限并对注意力做逐 token 温度校正。
- **Recommendation**: 将 RoPE transformer upcycle 成无位置编码混合模型时，应在蒸馏早期随机步移除 RoPE，并在推理超过训练长度时启用记忆下限与注意力温度。

**Key figures**

*Result - RULER of the 64k-trained hybrids (S3; 8B: S3b); shaded: trained window. Past it, NoLo-NoPE uses the floor and temperature, the others YaRN.*

![Gordian: Cutting the Knot to Upcycle Transformers into Position-Free Long-Context Hybrids - result](res/2612.18111_result.png)

**Why this ranks #19**: 指出 upcycling 去 RoPE 的时机与线性层记忆是关键：蒸馏随机步早期移除 RoPE 只损 0.6-2.3 分，晚期移除损 7.3 分且不恢复；配合训练-free 的记忆下限与注意力温度，八个混合模型在 24 格中 22 格处于 RoPE 双胞胎 3 分以内、256k（4 倍训练长度）持平或更好，解码比 dense 基座快 3x、KV 缓存仅 3%。

---

### 20. RTP: Recall Then Prune for the Recall-Interference Paradox in High-Resolution MLLMs

**arXiv**: [2612.21645](https://arxiv.org/abs/2612.21645) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, high-resolution-mllm, region-localization, crop-selection, training-free, visual-grounding, School of Mathematics and Statistics | **Categories**: cs.AI, cs.CV | **Pages**: 22

**Authors**: Enzhao Li; Xing Wang; Yan Kou; Zongben Xu

**Affiliation**: School of Mathematics and Statistics, Xi'an Jiaotong University; School of Computer Science and Technology, Faculty of Electronic and Information Engineering, Xi'an Jiaotong University

**Abstract**

> Fine-grained reasoning in high-resolution images requires multimodal large language models (MLLMs) to locate small, question-relevant regions without overwhelming the final decoder. When a single relevance threshold controls both region discovery and crop selection, recovering more evidence also admits additional visual content. Threshold sweeps and fixed-evidence experiments reveal a recall-interference trade-off: restrictive selection can miss relevant regions, whereas permissive selection can introduce redundant or irrelevant crops that reduce answer accuracy. We call this the recall-interference paradox and propose RTP (Recall Then Prune), a training-free two-stage method for frozen white-box MLLMs. Hidden-State-Assisted Recall (HSAR) combines purified role-conditioned attention with multi-layer hidden-state similarity to recover regions missed by attention alone. Posterior-Sufficient Pruning (PSP) scores each crop in isolation and selects the smallest subset satisfying a joint evidence criterion under a finite-witness model. In our evaluation, RTP improves overall accuracy over HiDe in all nine backbone-benchmark settings on V* and HR-Bench at 4K/8K, and fixed presets transfer to the evaluated multiple-choice subsets of ZoomBench and TreeBench. With Qwen3-VL-8B, RTP reaches 95.3% on V*, 82.8% on HR-Bench-4K, and 81.5% on HR-Bench-8K, improving direct answering by 12.0, 5.6, and 8.9 percentage points, respectively. On V*, PSP removes 45.9%-70.0% of HSAR crops before final decoding. Fixed-evidence interventions further show that pruning recovers accuracy even when the target crops are already available.

**Key findings**

- **Finding**: 在 Qwen3-VL-8B 上 RTP 于 V* 达 95.3%、HR-Bench-4K 达 82.8%、HR-Bench-8K 达 81.5%，分别比直接回答提高 12.0、5.6、8.9 个百分点；在 V* 上 PSP 在最终解码前移除 45.9%-70.0% 的 HSAR 裁剪。
- **Inference**: 候选生成与裁剪选择应由不同机制决定——召回阶段放宽以覆盖小目标，选择阶段按角色联合覆盖选最小基数子集，才能避免冗余裁剪造成的解码干扰。
- **Recommendation**: 面向高分辨率细粒度 MLLM 提问可先分离「多召回」与「严筛选」，剪枝阶段以多角色联合覆盖为判据选最小裁剪集，冻结白盒模型即可应用无需微调。

**Key figures**

*Framework - isolates this trade-off on frozen attention maps. We vary only the component threshold α on HiDe-style pu- rified maps (Liu et al. 2026b) and decode from the Layout- Preserving Decoupling (LP*

![RTP: Recall Then Prune for the Recall-Interference Paradox in High-Resolution MLLMs - framework](res/2612.21645_framework.png)

*Result - Two-stage evidence on InternVL3-8B and V*. (a–c) Hidden-state support restores the missed tissue box. (d–f) Attention misses the faucet; HSAR covers both roles but remains wrong with 10 crop*

![RTP: Recall Then Prune for the Recall-Interference Paradox in High-Resolution MLLMs - result](res/2612.21645_result.png)

**Why this ranks #20**: 提出「召回-干扰悖论」：同一阈值同时控制候选发现与裁剪选择时放宽召回会引入干扰；RTP 用隐状态辅助召回 HSAR 与后验充分剪枝 PSP 两阶段解耦，在 V* 与 HR-Bench 4K/8K 的 9 个骨干-基准设置全部优于 HiDe，Qwen3-VL-8B 在 V* 达 95.3%、HR-Bench-4K 82.8%、8K 81.5%。

---

### 21. Virtualizing Long-Context KV Caches with Multipole Far-Field Approximations: Zero-Sync GPU-LRU Offloading Beyond VRAM Limits

**arXiv**: [2612.21735](https://arxiv.org/abs/2612.21735) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, kv-cache, offloading, long-context, multipole-approximation, gpu-lru, Inria | **Categories**: cs.DC, cs.LG | **Pages**: 12

**Authors**: Berenger Bramas; Clement Flint

**Affiliation**: Inria, CAMUS Team; ICube, ICPS Team; University of Strasbourg

**Abstract**

> Long-context LLM serving hits a VRAM wall: with GQA, 128k Llama-3.1-8B uses 16-25 GB KV state per sequence, exceeding 32 GB GPUs and saturating 96 GB H100s at B=4. Existing CPU-offloaded KV systems stream large token fractions over PCIe or use hard pruning that hurts accuracy. Building on Treecode Attention, MethodOff is a training-free, zero-sync KV virtualization engine using multipole approximations to decouple accuracy from VRAM residency. MethodOff keeps compact BIRCH multipole summaries (Etage B: centroids, radii, rank-4 Stein quadrupole moments) in VRAM and offloads raw CSR-packed (K, V) leaves (Etage C) to pinned host RAM via zero-copy UVA. Since 95-99% of distant leaves evaluate on GPU in p=2 or p=0 tiers without host RAM access, only 1.3-5.0% critical P2P leaves query a GPU LRU cache. We co-design: (1) a race-free two-pass GPU LRU resolver and parallel UVA promoter in Triton (CUDA-Graph safe, zero host sync); (2) zero-OOM layer-wise exact prefill using 1/L KV VRAM; (3) an immutable append-only flusher without CPU fetch-back or LRU invalidation; and (4) multi-request batching (merge_batch) with zero memory overshoot. In CUDA-Graph micro-benchmarks, UVA beats batched H2D DMA by 2.09x-2.44x on RTX 5090 and 3.75x-4.72x on H100 NVL, cutting KV VRAM by 3.5x-11.7x. On a 32 GB RTX 5090, MethodOff decodes 128k Llama-3.1-8B in 22.7 GB VRAM at 45.5 tok/s (22.0 ms/tok, 84.6% LRU hit, 29.3 MB/tok PCIe, Moby Dick PPL 12.463 vs. 12.491 exact). On a 96 GB H100 NVL, it scales to 1,048,568 tokens (130.5 GB raw KV) in 64.7-68.5 GB VRAM, hitting 326.6 tok/s at B=16x64k (3.62x Exact B=4 throughput, +4.7 ms/step, 86.7% hit, 19.8 MB/tok PCIe) and 158.0 tok/s with 24/24 needle recall at B=8x128k.

**Key findings**

- **Finding**: 在 32GB RTX 5090 上该引擎以 22.7GB 显存完成 128k 的 Llama-3.1-8B 解码（全 GPU 需 41.6GB 会 OOM），达 45.5 tok/s、84.6% LRU 命中，Moby Dick PPL 12.463 对精确 12.491；在 96GB H100 NVL 上可扩展到 1,048,568 累计 token。
- **Inference**: 让紧致多极摘要常驻显存、原始 CSR 叶向量经零拷贝 UVA 外放主机内存，可把注意力精度与 KV 的显存驻留解耦，从而绕开 128k 级显存墙。
- **Recommendation**: 单卡或消费级部署需要超长上下文与高并发服务时可考虑此类远场虚拟化方案，但需接受近似评估带来的微小 PPL 差异并走 CUDA-Graph 安全的零同步路径。

**Key figures**

*Framework - Overview of BIRCH-TC-LRU. (a) Multipole summaries (Étage B) and Tier 0 stay GPU-resident so 95–99% of distant leaves are evaluated in p = 2/p = 0 without touching host memory; only the 1.3–5*

![Virtualizing Long-Context KV Caches with Multipole Far-Field Approximations: Zero-Sync GPU-LRU Offloading Beyond VRAM Limits - framework](res/2612.21735_framework.png)

*Result - Isolated CUDA-Graph offload micro-benchmarks (Qwen2.5-7B layer, d = 128). (a) Zero-copy UVA with paral- lel per_head SRAM Exact-LRU outperforms both serial shared Clock-LRU (1.97×) and expli*

![Virtualizing Long-Context KV Caches with Multipole Far-Field Approximations: Zero-Sync GPU-LRU Offloading Beyond VRAM Limits - result](res/2612.21735_result.png)

**Why this ranks #21**: 基于 Treecode Attention 把多极远场近似做成训练-free、零主机同步的 KV 虚拟化引擎：95-99% 的远距叶在 GPU 上以 p=2/p=0 近似评估，仅 1.3-5.0% 关键叶访问 GPU LRU 缓存、原始 KV 零拷贝常驻主机内存；32GB RTX 5090 上 128k Llama-3.1-8B 仅用 22.7GB、45.5 tok/s，PPL 12.463 对精确 12.491。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- llm_mllm axis final count: 21
- Wild-cards in this axis: 0
- Figure assets: 2026-12-15/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-15_llm_mllm_entry.md`.
