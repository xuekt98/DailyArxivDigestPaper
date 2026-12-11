# Mine Arxiv Daily Digest - 2026-12-11 (LLM / VLM 与其强化学习 Axis, 20 papers)

**Generated**: 2026-12-11 23:00 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-12-10 (announced 2026-12-11 01:00 UTC)

**Batch window**: 2026-12-06T19:00:00Z .. 2026-12-10T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: llm_vlm (20 papers, base 18, cap 20)

**Directions**: llm_core (10), vlm_core (5), llm_vlm_rl (5)

**Selection**: 20 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 大语言模型与视觉语言模型的设计、推理、agent、效率与上下文工作，以及面向 LLM / VLM 的 RL 与偏好优化、奖励模型

**Wild-card**: 0 篇 —— llm_core 608 篇、vlm_core 267 篇、llm_vlm_rl 85 篇够格候选远超本轴 20 个席位，其中 llm_vlm_rl 有 11 篇 rel≥9 而只拿到 5 篇；本轴已撞到 axis 上限 20，没有启用任何补位名额。

本轴 20 篇超 base 18 两篇，并**撞到 axis 上限 20**：llm_core 10 篇（基准 8）、vlm_core 5 篇（基准 5）、llm_vlm_rl 5 篇（基准 5）。llm_core 超基准的 2 个名额来自同轴内让位；llm_vlm_rl 有 11 篇 rel≥9 供给只拿到 5 篇，落选 6 篇；vlm_core 的 6 篇 rel≥9 供给也只拿到 5 篇。

---

## LLM 核心（架构 / 推理 / agent / 效率 / 上下文） · `llm_core` (10 papers)

10 篇里 6 篇在治 KV cache。最狠的是 AuthorityKV：免训练规则修复 KV 压缩引发的权限反转，三个压缩器在 7,200 次决策中反转 2,055 次，规则消除 91%。压缩：MEMENTO 免训练让模型重读记忆度量 KV 可访问性，用 12% KV cache 接近全量精度；Healing 把每 16 层压成单个潜向量，LongBench 上 27 倍压缩保 97.7% 分数；CalKV 用小网络修正被丢弃 token 的均值 key/value，25% 缓存时损失降 0.26 nats。加速：LoopMax 为 looped Transformer 做投机解码，平均加速 9.9 倍、接受长度超 16 token；VistaSpec 治理长程多模态 agent 的投机解码退化，加速最高 5.79 倍；FlashMEM 协同设计 agent 记忆与 LLM 服务，推理成本降低 83.2% 到 93.4%。两篇反直觉：块扩散语言模型有 block boundary curse，跨块反向召回从 68–82% 掉到 0.8%；FM-Pochi-32B 用多智能体 on-policy 蒸馏训出完全开放的 IMO 银牌模型。

### 1. AuthorityKV: Preventing Authority Reversals in KV-Cache Compression

**arXiv**: [2612.14376](https://arxiv.org/abs/2612.14376) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, kv-cache-compression, instruction-hierarchy, prompt-injection, system-prompt, Carnegie Mellon University | **Categories**: cs.CL | **Pages**: 33

**Authors**: Xingjian Zhang

**Affiliation**: Carnegie Mellon University

**Abstract**

> KV-cache compression keeps the prompt tokens a scorer finds most recent or most salient and evicts the rest. But a prompt is not a flat list of tokens: system and developer instructions must override conflicting text from users, tools, and retrieved documents. We show that compression can silently break this order. In a compression-induced authority reversal, a model that follows the governing instruction with its full cache follows the conflicting, lower-authority instruction once the cache is compressed. Across three instruction-tuned models, three widely used compressors reverse 2,055 of 7,200 decisions that the uncompressed models get right. AuthorityKV is a training-free rule that plugs into any score-based compressor at an unchanged budget: protected spans are kept first, demoted spans are evicted first, and the original scorer ranks everything in between. With only the chat roles and source provenance an orchestrator already holds, it removes 91% of the reversals; with a sentence-level injection detector and no annotation, 97%; with annotated span boundaries, all of them. The same rule raises system-prompt compliance on System-IFEval and stops injected instructions on LongBench while keeping the answer in the cache. Results hold on a 14B model and under two tie-breaking rules.

**Key findings**

- **Finding**: 在 IH-CacheBench 的 400 组冲突与 100 组无冲突对照上，三个指令微调模型被三种常用压缩器在 20%–40% 预算下反转了 7,200 次判定中的 2,055 次。
- **Inference**: 显著性打分只衡量 token 看起来是否有用，完全不追问该 token 的来源是否有权下达指令，于是系统指令被驱逐、工具输出里的注入句被保留。
- **Recommendation**: 任何基于打分的 KV 压缩器都应先按 system ≻ developer ≻ user ≻ tool 分档排序，再在档内沿用原打分器排序，预算不变但能消掉绝大多数权威反转。

**Key figures**

*Framework - One prompt, one budget, three caches. (a) A prompt combines sources with different authority; AuthorityKV sorts their tokens into protected, eligible, and demoted tiers. (b) With the full ca*

![AuthorityKV: Preventing Authority Reversals in KV-Cache Compression - framework](res/2612.14376_framework.png)

*Result - From diagnosis to standard tasks. (a) Authority reversals on IH-CacheBench per compressor and budget, summed over three models (1,200 conflicts per row, R↑). (b) System-IFEval prompts satisf*

![AuthorityKV: Preventing Authority Reversals in KV-Cache Compression - result](res/2612.14376_result.png)

**Why this ranks #1**: 把 prompt 里不同来源的权威层级显式分档，再在档内用原打分器排序：3 个指令模型 × 3 个压缩器共 7,200 次判定中有 2,055 次被压缩反转，AuthorityKV 在同一预算下消掉 91%，配句级注入检测器可达 97%，有标注 span 边界时全部消除，故归入 KV 缓存压缩方向。

---

### 2. FM-Pochi-32B: Beyond Open Weights With A Fully Open IMO-Medalist LLM to Study Emergent Math Reasoning

**arXiv**: [2612.17241](https://arxiv.org/abs/2612.17241) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, fully-open-model, math-reasoning, on-policy-distillation, proof-search, imo, Fields Model Initiative | **Categories**: cs.AI | **Pages**: 120

**Authors**: Yi-Chia Chen; Kha Vu Chan; Manh Nguyen; Geremie Yeo; Jacob Morrison; Anna Genevaux; Philip Vonderlind; Sam Bealing; Adam Vawda; Michal Stefanik; Pontus Stenetorp; Simon Frieder

**Affiliation**: Fields Model Initiative; Solvea AI; Allen Institute for AI; NII; UCL

**Abstract**

> We present FM-Pochi-32B, a fully open 32B-parameter model built on Olmo-3.1-32B-Think and, to our knowledge, the first fully open language model (releasing not only weights but also training data, code, and intermediate checkpoints) to achieve the equivalent of an IMO medal under expert human assessment. Our model exists first and foremost as a research artifact: It enables the community, for the first time in detail, to assess how mathematical competence emerges in a language model. The competition results serve primarily to show that it clears a meaningful bar of mathematical performance: In a complete six-problem evaluation the system scored 21 / 42 points on the IMO26 problems, receiving full credit on Problems 1, 4, and 5, exceeding the Bronze threshold of 16 / 42. Higher-budget reruns reproduced full-credit solutions on Problems 1, 4, and 5 The same human expert verified our 28 / 42 result on IMO 2025, equivalent to a Silver medal. Our approach combines supervised fine-tuning, multi-agent on-policy full-vocabulary distillation, and a proof-search procedure that generates, verifies, refines, and selects candidate solutions. We completed training and publicly released the evaluated weights before the IMO 2026 examination began, establishing a verifiable cutoff that rules out training on the subsequently released competition problems and solutions. We release model weights, intermediate checkpoints, training data and code, selected proofs, complete reasoning traces, grading records, and a containerized inference harness. By fixing the weights before IMO26, opening every stage of the pipeline, and having an expert human grader verify our results, we set a standard for transparent and reproducible development and evaluation of AI mathematical reasoning.

**Key findings**

- **Finding**: 六题完整评测得 21/42 分，第 1、4、5 题满分，超过铜牌门槛 16/42；同一位专家验证的 IMO 2025 成绩为 28/42，相当于银牌。
- **Inference**: 一个头条分数无法说明数学能力来自哪里，只有把权重、中间 checkpoint、完整推理轨迹与人工评分一并公开，「能力如何涌现」才成为可检验的研究问题。
- **Recommendation**: 研究数学推理时优先选这类全程开放的模型与推理轨迹，把评测 harness 与模型权重分开放置，而不是只看一个分数。

**Key figures**

*Framework - Role-aware training from the fully open Olmo-3.1-32B-Think base. DeepSeek-V4-Flash supplies offline and on-policy distillation supervision. SFT, offline distillation, and OPD train all four*

![FM-Pochi-32B: Beyond Open Weights With A Fully Open IMO-Medalist LLM to Study Emergent Math Reasoning - framework](res/2612.17241_framework.png)

*Result - uses (𝑁,𝑉, 𝐾, 𝑅) for proof-writing calls per round (initial proofs or refinements), verifier calls per candidate, maximum refinement pool size, and maximum number of rounds, including initial*

![FM-Pochi-32B: Beyond Open Weights With A Fully Open IMO-Medalist LLM to Study Emergent Math Reasoning - result](res/2612.17241_result.png)

**Why this ranks #2**: 基于 Olmo-3.1-32B-Think 的全开放 32B 模型：IMO 2026 六题得 21/42（铜牌线 16/42），IMO 2025 得 28/42 相当于银牌；同时公开权重、训练数据、中间 checkpoint、推理轨迹与人工评分记录，评估严谨度拿到 17/20，是当日最扎实的数学推理样本。

---

### 3. A Memory You Can't Recall Is No Memory at All: MEMENTO for Query-Agnostic KV Cache Compression in Multi-Turn Inference

**arXiv**: [2612.10360](https://arxiv.org/abs/2612.10360) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, kv-cache-compression, multi-turn-inference, accessibility, agent-memory, University of Michigan - Ann Arbor | **Categories**: cs.LG | **Pages**: 30

**Authors**: Liangzhao Chen; Hoang Anh Duy Le; Jianwen Xie; Zhuang Wang; Anshumali Shrivastava; Zhaozhuo Xu

**Affiliation**: University of Michigan - Ann Arbor; Rice University; Lambda; Workato

**Abstract**

> In multi-turn agentic inference the information a turn needs can lie anywhere in a context that grows without bound across user requests and tool interactions, yet a limited budget forces the KV cache (the model's memory) to keep only the entries that look most important now, evicting the rest before it is known if a later turn will need them. We argue that such a memory is useful only when it is both available and accessible to attention: the entries worth retaining are not those that look important now but those future queries will attend to. Yet existing eviction policies score tokens by static heuristics or current-query attention, so a token that spikes once can outlive one that later queries attend to repeatedly, only to remain inaccessible itself. We propose MEMENTO, a training-free KV cache eviction method that measures accessibility directly by letting the model reread its memory context. Since decoding is memory-bound, MEMENTO batches rereading into the decoding forward pass at a cost of only $1+ε$ forward passes per step. Our geometric analysis shows that the tokens MEMENTO retains are accessible to more future queries than those selected by current-query attention, so that at the same budget it incurs a lower expected attention-output error. Across BrowseComp-Plus, $τ^2$-bench, and SWE-bench Verified with two 30B-scale reasoning models, MEMENTO outperforms eviction baselines and, with Muse-Glimmer-30B, nearly matches full-cache accuracy on BrowseComp-Plus and SWE-bench Verified with as little as 12% of the full-attention KV cache.

**Key findings**

- **Finding**: MEMENTO 把重读批进解码前向，每步代价仅 1+ε 次前向；在 BrowseComp-Plus、τ²-bench 与 SWE-bench Verified 上，用 Muse-Glimmer-30B 以低至 12% 的全注意力 KV 缓存接近全缓存精度。
- **Inference**: 值得保留的不是「现在看起来重要」的 token，而是未来查询会持续注意到的 token，可访问性是 token 与未来查询之间的关系，而非 token 自身的属性。
- **Recommendation**: 做多轮 agent 的缓存裁剪时，把淘汰标准从当前查询注意力换成对模型自身记忆的重读分数，成本几乎不变而可达性大幅提高。

**Key figures**

*Framework - Overview of MEMENTO. Top: one agentic turn. (a) Each prompt chunk pk is reread as p′*

![A Memory You Can't Recall Is No Memory at All: MEMENTO for Query-Agnostic KV Cache Compression in Multi-Turn Inference - framework](res/2612.10360_framework.png)

*Result - Budget, window and block size. Muse-Glimmer-30B on BrowseComp-Plus, one knob varied at a time around the default (bold tick), for MEMENTO and for the no-refresh rule; dashed lines: each rule*

![A Memory You Can't Recall Is No Memory at All: MEMENTO for Query-Agnostic KV Cache Compression in Multi-Turn Inference - result](res/2612.10360_result.png)

**Why this ranks #3**: 多轮 agent 场景下 KV 缓存预算有限，MEMENTO 改用「让模型重读自己的记忆」来度量可访问性而非当前显著性，每步只增加 1+ε 次前向；在 BrowseComp-Plus、τ²-bench 与 SWE-bench Verified 上以低至 12% 的全注意力 KV 缓存接近全缓存精度。

---

### 4. LoopMax: Aggressive Speculative Decoding for Looped Transformers

**arXiv**: [2612.11533](https://arxiv.org/abs/2612.11533) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, speculative-decoding, looped-transformer, acceptance-length, inference-efficiency, National University of Singapore | **Categories**: cs.AI | **Pages**: 12

**Authors**: Haiquan Lu; Zigeng Chen; Xinchao Wang

**Affiliation**: National University of Singapore

**Abstract**

> Looped Transformers achieve strong performance with compact parameter sizes by repeatedly applying a shared stack of Transformer blocks across recurrent depths. However, this recurrence incurs higher decoding latency than standard Transformer models of comparable parameter size. Speculative decoding can mitigate this bottleneck by using a fast draft model whose outputs are verified in parallel by the target LLM, but mismatches between draft predictions and the full-depth target can shorten the accepted prefix and limit speedups. In this paper, we introduce LoopMax, a new speculative decoding framework designed specifically for looped Transformers. Our core idea is to reuse the target model's pretrained weights and final-loop prefix KV cache to draft multiple tokens in parallel at shallow depth. We also introduce speculative verification across recurrent depths in looped transformers, which allows the drafter to propose several blocks for a single full-depth verification pass and substantially increases the mean acceptance length. Across three looped transformers and seven benchmarks, LoopMax accelerates auto-regressive decoding by 9.9x on average, achieving 1.9x the speedup of DFlash and 2.8x that of LoopSpec. Its mean acceptance length exceeds 16 tokens, 2.8x and 3.5x those of DFlash and LoopSpec, respectively.

**Key findings**

- **Finding**: 在三个 looped Transformer 与七个基准上，LoopMax 把自回归解码平均加速 9.9 倍，达到 DFlash 的 1.9 倍与 LoopSpec 的 2.8 倍，平均接受长度超过 16 token。
- **Inference**: 共享骨干加末圈前缀 KV 让浅层草稿模型既便宜又贴近目标，从而把一次全深验证摊到多块草稿上，这是加速幅度远超同类方法的根本原因。
- **Recommendation**: 若在使用循环式 Transformer 做长序列生成，先评估「浅层起草 + 跨圈验证」的组合，再考虑更换模型架构或加长上下文。

**Key figures**

*Framework - LoopMax verifies several draft blocks with one full-depth pass. (a) Tokens committed per full-depth target pass. τ is the*

![LoopMax: Aggressive Speculative Decoding for Looped Transformers - framework](res/2612.11533_framework.png)

*Result - Overview of LoopMax. (a) Target: R loops of the shared backbone Fθ over the prefix, caching keys and values per loop. (b) Drafter: one loop of the same frozen Fθ, with only attention trained*

![LoopMax: Aggressive Speculative Decoding for Looped Transformers - result](res/2612.11533_result.png)

**Why this ranks #4**: looped Transformer 每个 token 要穿过多圈共享权重，解码延迟高；LoopMax 复用目标模型权重与末圈前缀 KV 在浅层并行起草，并跨循环深度做投机验证，三个 looped 模型、七个基准上平均加速 9.9 倍，平均接受长度超过 16 token。

---

### 5. What Learned KV-Cache Compensation Actually Repairs

**arXiv**: [2612.11620](https://arxiv.org/abs/2612.11620) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, kv-cache-compression, calibration, long-context, qwen3, Independent Researcher | **Categories**: cs.CL, cs.LG | **Pages**: 27

**Authors**: Satyam Rai

**Affiliation**: Independent Researcher

**Abstract**

> Methods that compress the key-value (KV) cache of a pretrained Transformer keep some past tokens and discard the rest, and many add a compact compensation for the discarded tokens, such as their mean key and value. Training-free compensations help little, and the learned ones we designed help only if all compressed layers are calibrated together against the full model's predictions; fitted layer by layer, they give no gain. We ask what such a calibration repairs. Our compensation, CalKV, corrects the discarded tokens' mean key and value with two small networks. Given another document's statistics instead of its own, it keeps 82-92% of its gain, and an adapter of the same size that sees no statistics matches it on both models we tested. What joint calibration repairs is therefore mostly a systematic shift that does not depend on the discarded content, which explains why a recurrent state that stores 65 times more does no better; the document's own statistics add a small, significant part, larger on Qwen3-8B than on Qwen3-0.6B and no larger on Qwen3-14B. The repair is cheap and applies broadly. On Qwen3-8B, without re-tuning, CalKV lowers the loss on tokens that depend on long context by 0.26 nats for RazorAttention at 25% of the cache, a gain that replicates on a fresh held-out set registered in advance and reaches 0.32 nats at 32K tokens, adds 1.2-1.8 points on RULER for RazorAttention and CAKE, improves KVzip, the strongest selector we tested, and carries over to Llama-3.1-8B and Llama-3.2-1B.

**Key findings**

- **Finding**: 联合标定带来的增益中 82%–92% 在换用别的文档统计后依然保留，同规模的、完全不看统计的 LoRA 适配器在两个被测模型上与之持平。
- **Inference**: 学到的补偿修的主要是与内容无关的系统性偏移而非被丢弃 token 的语义，这也解释了存 65 倍更多状态的循环状态并不做得更好。
- **Recommendation**: 实现 KV 压缩补偿时按整模型预测联合标定所有压缩层，逐层拟合不会带来任何整体收益，同时可省掉一个把状态放大数十倍的设计。

**Key figures**

*Framework - One attention head with CALKV. Attention over the kept tokens (blue) is exact; the discarded tokens (gray) are represented by*

![What Learned KV-Cache Compensation Actually Repairs - framework](res/2612.11620_framework.png)

*Result - Share of CALKV’s key-token NLL gain over RazorAt-*

![What Learned KV-Cache Compensation Actually Repairs - result](res/2612.11620_result.png)

**Why this ranks #5**: 这篇追问「学到的 KV 补偿到底修好了什么」：联合标定带来的增益有 82%–92% 与被丢弃内容无关，说明修复的主要是与内容无关的系统性偏移；Qwen3-8B 上 CalKV 在 25% 缓存处把依赖长上下文的 token 损失降 0.26 nat、32K token 处降 0.32 nat。

---

### 6. FlashMEM: Bridging Agent Memory and Efficient LLM Inference

**arXiv**: [2612.11982](https://arxiv.org/abs/2612.11982) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, agent-memory, kv-cache-reuse, serving-engine, cost-efficiency, KVCache.AI | **Categories**: cs.CL | **Pages**: 29

**Authors**: Huanming Shen; Mengyao Xu; Jiahao Wang; Yifan Zhang; Hongtao Chen; Chen Lin; Peilin LI; Ziwei Yuan; Yongwei Wu; Mingxing Zhang

**Affiliation**: KVCache.AI; MADSys

**Abstract**

> LLM agents increasingly face long-horizon tasks requiring sustained reasoning over extended interaction histories. What agents need to remember depends on what they will be asked, yet memory must be constructed well in advance. To accommodate diverse future queries, existing systems tend to preserve increasingly rich memories, driving up both construction and inference costs. However, preserving access to historical information does not require retaining all of it in constructed memory. Building on this insight, we introduce FlashMem, a framework that co-designs agent memory and LLM serving. Its memory organization provides readily usable context while guiding on-demand access to original evidence. At the serving level, we observe that memory workloads repeatedly process the same text segments under varying prompt compositions, exposing substantial opportunities for computation reuse beyond shared prefixes. The serving engine exploits this property through efficient KV reuse, accelerating both the proposed and existing memory pipelines. Across LoCoMo, LME-S, and HaluMem, FlashMem achieves performance improvements of 10.9%, 33.1%, and 62.3%, respectively, while reducing inference costs by 93.4%, 91.1%, and 83.2%. Compared with state-of-the-art PIC methods, FlashMem reduces time to first token (TTFT) by 30.2%, while requiring 84.6% less persistent KV storage than RAG with PIC. Our full code and results will be released at https://github.com/kvcache-ai/FlashMEM.

**Key findings**

- **Finding**: 在 LoCoMo、LME-S 与 HaluMem 上，FlashMem 的性能分别提升 10.9%、33.1%、62.3%，推理成本分别下降 93.4%、91.1%、83.2%，并把首 token 延迟降低 30.2%。
- **Inference**: 记忆不必包含未来可能用到的每个细节，只需让这些细节可被访问；而同一文本段在不同提示组合下被反复处理，才是真正可复用的计算来源。
- **Recommendation**: 评估 agent 记忆方案时把构建与推理两侧成本一起看，并把持久化 KV 存储量与首 token 延迟一并纳入对比，而不是只比问答准确率。

**Key figures**

*Framework - Agent quality–cost Pareto frontier on LoCoMo. Results use Qwen3-8B. Inference cost includes retrieval and answering; bubble area and parenthetical labels show construction cost. All costs co*

![FlashMEM: Bridging Agent Memory and Efficient LLM Inference - framework](res/2612.11982_framework.png)

*Result - Summary-based QA trails matched raw context across model scales. LoCoMo QA with Qwen3 models and matched source sessions. (a) Absolute accuracy; colored curves use different construction mod*

![FlashMEM: Bridging Agent Memory and Efficient LLM Inference - result](res/2612.11982_result.png)

**Why this ranks #6**: FlashMem 把 agent 记忆与服务端一起设计：记忆只保存摘要并按需回溯原始证据，服务端利用同一文本段在多轮里被反复处理来复用 KV 缓存，在 LoCoMo、LME-S、HaluMem 上分别提升 10.9%、33.1%、62.3%，同时把推理成本降 93.4%、91.1%、83.2%。

---

### 7. The Block Boundary Curse: How Block Diffusion Language Models Bring Back the Reversal Curse

**arXiv**: [2612.13531](https://arxiv.org/abs/2612.13531) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, block-diffusion, reversal-curse, fine-tuning, data-augmentation, Hong Kong University of Science and | **Categories**: cs.AI, cs.CL, cs.LG | **Pages**: 20

**Authors**: Zhicheng Zheng; Cheng Zhang; Shengping Yu; Tianxiang Zhao

**Affiliation**: The Hong Kong University of Science and Technology (Guangzhou); Imperial College London

**Abstract**

> Block diffusion language models enable KV caching and variable-length generation by replacing full-sequence bidirectional attention with fixed-size blocks that are bidirectional internally but autoregressive across them. We show that this cross-block autoregression brings the reversal curse back when a fact spans two blocks, which we call the block boundary curse. After fine-tuning three block diffusion models, reverse accuracy on the same facts drops from 68-82% within a block to at most 0.8% across blocks. Under block-causal training, no loss predicts an earlier block from later text. Reordering fixes add this loss, but models complete partly masked targets from visible fragments. By contrast, mask-based fixes let earlier blocks attend forward, but in two-stream training with clean and noisy copies, later clean blocks already read the entity and echo it back. We propose FoldBlock, a fine-tuning method that mixes unchanged documents with single-stream reverse views. Each reverse view has no clean copy and folds a subsampled, shuffled set of later sentences before a heavily masked target block. Inference adds no parameters and keeps the native block-causal mask, decoder, and prefix KV cache. On six benchmarks, FoldBlock raises overall reverse recall from 0.8-5.3% to 55.7-63.1%, beating all native-mask baselines while keeping forward recall.

**Key findings**

- **Finding**: 微调三个块扩散模型后，同一事实的反向准确率从块内的 68–82% 降到跨块时最多 0.8%，而正向准确率仍保持 63–90%。
- **Inference**: 跨块自回归没有任何损失去预测更早的块；重排式修补会靠可见碎片补全目标，掩码式修补在双流训练下则让后面的干净块把实体读回来。
- **Recommendation**: 评估块扩散语言模型时必须把事实刻意切到块边界两侧来测，否则标准单句反向基准会完全看不出这个缺陷。

**Key figures**

*Framework - The reversal curse returns at the block boundary. (a) A fact from Berglund et al. (2024), placed inside one block (top) or*

![The Block Boundary Curse: How Block Diffusion Language Models Bring Back the Reversal Curse - framework](res/2612.13531_framework.png)

*Result - The missing reverse loss is the cause. (Left) Within*

![The Block Boundary Curse: How Block Diffusion Language Models Bring Back the Reversal Curse - result](res/2612.13531_result.png)

**Why this ranks #7**: 块扩散模型的跨块自回归让「反转诅咒」重现：事实跨块时反向召回率从块内的 68–82% 掉到不超过 0.8%；FoldBlock 只改训练视图、不加推理开销，六个基准上把整体反向召回从 0.8–5.3% 提到 55.7–63.1%，且保持正向召回。

---

### 8. VistaSpec: Preventing Speculative Decoding Degradation in Long-Horizon Multimodal Agents

**arXiv**: [2612.14598](https://arxiv.org/abs/2612.14598) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, speculative-decoding, multimodal-agent, context-compaction, feature-alignment, Institute of Information Engineering | **Categories**: cs.AI, cs.CV | **Pages**: 29

**Authors**: Hengjie Zhu; Bo Wang; Dayan Wu; Xinze Liu; Peng Xu; Peng Fu; Zheng Lin; Weiping Wang

**Affiliation**: Institute of Information Engineering, Chinese Academy of Sciences; School of Cyber Security, University of Chinese Academy of Sciences; Institute of Hydrobiology, Chinese Academy of Sciences; College of Biological Sciences and Technology, Yili Normal University

**Abstract**

> Recent works accelerate vision-language generation via speculative decoding with lightweight feature-level drafters. However, we find that directly applying existing drafters to long-horizon multimodal agents suffers from steady speedup erosion as interaction turns accumulate. We further analyze the causes of this degradation through controlled experiments, tracing it to unpruned drafter caches with rotary position gaps and past-image shifts in target hidden features. Based on these findings, we introduce VistaSpec, a lossless, retraining-free framework that manages agent history along two dimensions: drafter context and feature alignment. For drafter context, we propose Turn-Aware Context Compaction, which physically prunes distant turns from the draft cache into contiguous gap-free positions to bound latency and restore local attention. For feature alignment, we propose Visually Gated Feature Rectification, which gates a low-rank multi-depth residual on hidden-history target attention mass to realign shifted target features without environment labels. Experiments across three target architectures, seven drafters, and four long-horizon benchmarks show that VistaSpec eliminates trajectory erosion with exact greedy outputs, achieving up to 5.79x decode speedup over autoregressive decoding and 2.29x --2.86x over native drafters. Code is available at https://github.com/Senmo996/VistaSpec-official-code.

**Key findings**

- **Finding**: 在 Qwen2.5-VL-7B 上，原生 MSD 在四个基准中的三个上于后期轮次跌破 1 倍加速，HiViS 下降 47% 只剩 1.14 倍，64 轮时上下文达 41,279 token。
- **Inference**: 退化来自两条历史通道——未裁剪的草稿缓存留下 rotary 位置空洞、历史图像把目标隐状态推离单轮分布，从而在很窄的 logit 差距上翻盘。
- **Recommendation**: 在多模态 agent 上用投机解码时，按轮次裁剪草稿缓存并对特征偏移做校正，否则加速收益会随交互轮数持续流失。

**Key figures**

*Framework - Problem overview and VistaSpec solution. (a) Standard multi-turn speculative decoding carries an unpruned draft cache with rotary gaps while reading past-image-shifted target features. (b) A*

![VistaSpec: Preventing Speculative Decoding Degradation in Long-Horizon Multimodal Agents - framework](res/2612.14598_framework.png)

*Result - Core acceptance and latency bottlenecks. (a) Accepted length declines even on non-repetitive OSWorld GUI reasoning and Sokoban. (b) Unpruned drafter forward time per cycle grows linearly wit*

![VistaSpec: Preventing Speculative Decoding Degradation in Long-Horizon Multimodal Agents - result](res/2612.14598_result.png)

**Why this ranks #8**: 长程多模态 agent 的投机解码会随轮次退化：64 轮时上下文已达 41,279 token，原生 MSD 在四个任务中三个跌破 1 倍；VistaSpec 用轮次感知上下文压缩与视觉门控特征校正，把轨迹层加速稳定在 2 倍以上、最高 5.79 倍，且 greedy 输出逐字一致。

---

### 9. When Do Two Hops Suffice?Learning Reusable Composition in Looped Transformers

**arXiv**: [2612.15632](https://arxiv.org/abs/2612.15632) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, looped-transformer, compositional-generalization, self-supervised, depth-extrapolation, University of Tokyo | **Categories**: cs.AI, cs.LG | **Pages**: 37

**Authors**: Ru Wang; Gouki Minegishi; Yivan Zhang; Qi Cao; Yutaka Matsuo

**Affiliation**: The University of Tokyo

**Abstract**

> Systematic reasoning requires chaining learned atomic operations far beyond the depths seen in training. Weight-shared looped Transformers offer a natural substrate by applying one shared block per step, yet under shallow ($\le 2$-hop) supervision they collapse immediately past the training horizon. Through causal interventions, we trace this collapse to a representation-interface failure rather than missing atomic competence: semantic decodability does not guarantee continuous composability. Even when single-step states decode to the right tokens, hidden representations drift across loops, corrupting not only newly written outputs but, crucially, unexecuted operations that must wait through preceding loops before their inputs arrive. Without routing gates, test-time discretization, or deeper labels, we train a standard full-causal looped Transformer from $\le 2$-hop answers by pairing shallow execution alignment with Waiting-State Consistency (Wait-CS), a label-free self-supervised objective on clean or noise-perturbed synthetic states that preserves and locally contracts waiting operations around an unconstrained execution frontier. Trained on $\le 2$-hop answers alone, the model extrapolates 1,024$\times$ beyond its training depth (99.92% accuracy at 2,048 hops, where chain-of-thought, deeper supervision, reinforcement learning, and prior recurrent objectives hit sharp depth walls) and transfers the same shallow recipe to non-bijective navigation and dynamic in-context lookup. Read-tolerance probes further reveal that generalizing and failing loops share essentially the same single-step read tolerance: deep composition turns on once waiting drift and write error fall below this threshold ($ρ< 1$) and saturates inside a locally contractive basin. Two hops thus suffice once a looped network learns to keep both waiting operations and written outputs readable across loops.

**Key findings**

- **Finding**: 仅用 ≤2-hop 答案训练时，循环深度从 d=2 的 96.9% 掉到 d=512 的 12.5%；加入 Wait-CS 后 d=512 仍为 100%，在 2,048 hop 上准确率 99.92%。
- **Inference**: 单步语义可解码并不保证跨圈连续可组合——真正被破坏的是那些必须等前几圈把输入送到才能执行的等待操作。
- **Recommendation**: 用浅监督训练循环式模型时，务必为等待状态补一个一致性自监督目标，否则模型一越过训练深度就崩。

**Key figures**

*Result - Known skills, new compositions. Atomic relations define a fixed world (A); tests re- combine them and increase the number of successive applications (B). A shared Transformer can reuse the s*

![When Do Two Hops Suffice?Learning Reusable Composition in Looped Transformers - result](res/2612.15632_result.png)

**Why this ranks #9**: 只用 ≤2-hop 答案训练的全因果 looped Transformer 会在训练深度之外立刻崩塌，原因被定位为表示接口失效而非缺少原子能力；配上无标签的 Wait-CS 自监督目标后，模型外推到训练深度的 1,024 倍即 2,048 hop 时准确率仍达 99.92%。

---

### 10. Healing Unlocks Deep Cross-Layer KV Cache Compression

**arXiv**: [2612.15818](https://arxiv.org/abs/2612.15818) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, kv-cache-compression, cross-layer-sharing, healing, long-context, Multiverse Computing | **Categories**: cs.CL, cs.LG | **Pages**: 22

**Authors**: Denys Ruban; Sukhbinder Singh; Román Orús

**Affiliation**: Multiverse Computing

**Abstract**

> Key-value (KV) caching allows an autoregressive language model to generate tokens without recomputing its context, but the cache grows linearly with sequence length, so that GPU memory becomes the bottleneck. Existing compression methods rely on token eviction, quantization, system-level paging, or low-rank and cross-layer sharing, but those that share a compact representation across layers have so far been reported only up to 20x compression (without token eviction). Here we overcome this limit by storing a single compact latent vector per token for each block of 16 consecutive layers. Lightweight linear encoders and decoders map each block's keys and values into this shared latent space and reconstruct individual layers on the fly, so that the full cache is never materialized during inference. These maps are trained offline, once per model, by healing, that is, by distilling the output logits and hidden states obtained with the exact cache while the model weights are kept frozen. On LongBench, three models retain 97.7% of their average score at 27x compression and 96.9% at 47x. Llama-3.1-8B and Mistral-7B keep at least as much of their score at 47x as the strongest prior method reports at 20x, and Qwen2.5-7B does so at 27x with a longer healing recipe. With a cheap per-context correction, a long-context model answers retrieval queries over one and two million tokens with no measurable loss. However, generation is 1.6 to 2.3 times slower, and multi-document search loses 3 to 14 points of accuracy at 30x compression and above.

**Key findings**

- **Finding**: 三个模型在 LongBench 上于 27 倍压缩保留 97.7% 的平均分、47 倍保留 96.9%；Llama-3.1-8B 与 Mistral-7B 在 47 倍的成绩不低于先前最强方法在 20 倍的报数。
- **Inference**: 跨层共享此前卡在 20 倍，是因为线性映射只做闭式拟合、没有针对模型行为训练；用 healing 蒸馏 logits 与隐状态后误差不再沿 softmax 放大。
- **Recommendation**: 需要百万级上下文的部署可以试 27–47 倍跨层压缩，但要先掂量生成延迟增加 1.6–2.3 倍、30 倍以上多文档检索掉 3–14 分的代价。

**Key figures**

*Framework - Share of the LongBench score kept by PiedPiperKV (our*

![Healing Unlocks Deep Cross-Layer KV Cache Compression - framework](res/2612.15818_framework.png)

*Result - The keys of a block of n layers are written by a linear*

![Healing Unlocks Deep Cross-Layer KV Cache Compression - result](res/2612.15818_result.png)

**Why this ranks #10**: 把每 16 个连续层的 key/value 压成一个共享潜向量、用线性编解码器按需重建各层，并以 healing 蒸馏 logits 与隐状态训练映射：LongBench 上 27 倍压缩保留 97.7% 平均分、47 倍保留 96.9%，把跨层共享从先前方法的 20 倍推到 47 倍。

---

## VLM 核心（多模态架构 / 理解 / 视频 / GUI agent） · `vlm_core` (5 papers)

5 篇在质疑「到底要不要看图」。最强的一篇审计 14 个基准 5,152 个 GUI 任务，发现除 MemU-Bench 外视觉项都可以用文本重开；自建的不可恢复视觉项套件上截图远超 OCR 与无关屏幕，12 个商品屏上 caption 落后约 20 点。隐私：联邦 GUI agent 审计用两个 VLM 主干、83 名真实用户日志，54/54 次中被打字的秘密在本人模型里排第一，去掉 typed text 后 17 个秘密全部从 top-5 消失。视频与文档：MIRAGE 合成流式数据并把 VLM 改为逐帧 cross-attention 以免图像 token 进 KV cache，在 0.8B 到 9B backbone 上刷新流式 SOTA；WordPin 把 VLM-OCR 的词位置恢复建模为 text-as-query grounding，五个文档域词准确率 98.2% 且比直接问 VLM 快 320 倍。视觉 token：AI-Math-AI 用因子化搜索空间自动发现 token 选择器，比最强变异基线高 9.1 点。

### 11. Screenshot or Text Memory for GUI Agents? Public Benchmarks Almost Never Test When Pixels Matter

**arXiv**: [2612.16433](https://arxiv.org/abs/2612.16433) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, gui-agent, pixel-memory, benchmark-audit, screenshot-vs-text, Johns Hopkins University | **Categories**: cs.AI, cs.CL, cs.CV | **Pages**: 40

**Authors**: Jiaxuan Luo; Xiangxi Shi; Yingxin Jia; Wenqi Zheng; Yuanyuan Tan; Fiona Gu

**Affiliation**: Johns Hopkins University; Oregon State University; University of Wisconsin–Madison; Syracuse University; Georgia Institute of Technology

**Abstract**

> Public graphical user interface (GUI) agent benchmarks almost never test pixel memory, remembering how a visual item looked once off screen, so scores cannot tell when costly screenshots beat text. A task tests pixel memory only when a visual item cannot be reopened and no text recorded at the time suffices. Auditing 5,152 tasks across 14 benchmarks, we find that every visual item outside MemU-Bench can be reopened; even within MemU-Bench, none of its five unrecoverable visual tasks keeps a pixel advantage over frontier task-blind captions. Still, a published screenshot memory (DualMem) beats captions on AndroTMem. We show this gain reflects trajectory context rather than item pixels, with annotated earlier screens adding nothing over nearby steps. By contrast, on our paired suite of unrecoverable visual items, drawn or photographed, screenshots far outscore optical character recognition (OCR) and unrelated screens, and DualMem's retrieved screenshots overtake captions on visual items. Task-blind captions fail on subtle differences unless frontier models list measurable attributes, and once the source screen shows 12 products, even detailed frontier captions costing more tokens than the screenshot trail it by about 20 points for frontier and open readers alike. The lead over OCR holds for live agents in an Android emulator. Testing pixel memory requires unrecoverable visual items on realistically dense screens, revealed as relevant only off screen, with OCR, attribute-listing caption, and neighbour controls.

**Key findings**

- **Finding**: 5,152 个任务中，除 MemU-Bench 外每个视觉条目都能被重新打开；MemU-Bench 的 5 个不可复现视觉任务里也没有一个能让前沿模型的任务盲描述保住像素优势。
- **Inference**: 公开基准无法回答「截图何时值得」，是因为它们几乎不测「视觉条目离开屏幕后才被需要」这种延迟揭示情形，截图多花的 token 换来的是轨迹上下文。
- **Recommendation**: 评估 GUI 记忆方案时必须构造不可复现的视觉条目，并配上 OCR、属性列举描述与邻屏对照，否则截图与文本的差距无法被公平测出。

**Key figures**

*Framework - Single-reference replay: three 8B–9B open models act*

![Screenshot or Text Memory for GUI Agents? Public Benchmarks Almost Never Test When Pixels Matter - framework](res/2612.16433_framework.png)

*Result - Two carried items. (a) At AndroTMem step 17, GUI-Owl-1.5 types the anime title framed at step 9 from either memory and*

![Screenshot or Text Memory for GUI Agents? Public Benchmarks Almost Never Test When Pixels Matter - result](res/2612.16433_result.png)

**Why this ranks #11**: 审计 14 个公开 GUI 基准共 5,152 个任务后发现，除 MemU-Bench 的 5 个不可复现视觉任务外所有视觉条目都能重新打开；已发表的截图记忆方案的优势其实来自轨迹上下文而非像素，而在真正不可复现的视觉条目上截图比 OCR 高出约 20 分。

---

### 12. MIRAGE: Unlocking Proactive Video Understanding from Image Streams

**arXiv**: [2612.11602](https://arxiv.org/abs/2612.11602) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, streaming-video, proactive-speaking, cross-attention, synthetic-data, Kyutai Labs | **Categories**: cs.AI, cs.CV | **Pages**: 38

**Authors**: Moritz Böhle; Hedi Ben Younes; Hala Chafik; Amélie Royer

**Affiliation**: Kyutai Labs

**Abstract**

> A streaming video assistant must decide when to speak proactively, and remember what it has seen in the past in a memory-efficient manner. Learning when to speak or remain silent requires dense and fine-grained temporal annotation. To this end, we propose two complementary synthetic data generation pipelines which enable proactive behaviour when used as pre-finetuning: MIRAPIX turns existing image-text datasets into synthetic image streams whose answers and reply times are exact by construction, without the need for reannotation; MIRAVID uses VLMs to generate multi-turn dialogues for the full length of real videos with a modular ``narrate-then-discuss'' approach. To handle long contexts while keeping memory costs low, we convert existing VLMs to ingest the visual stream via cross-attention such that videos are attended one frame at a time; image tokens are thus never stored in the KV cache. We show that the model still carries past visual information through structural text tokens that tag every frame, such as the timestamps. Finally, we propose a standardized evaluation protocol for streaming models, unifying recent benchmarks while being more consistent with real deployment conditions. Our model family, MIRAGE, sets a new state of the art among streaming models on proactive and temporal grounding benchmarks, and is highly competitive on video understanding, across backbones from 0.8B to 9B parameters, while memory stays low over long streams.

**Key findings**

- **Finding**: MIRAVID 覆盖 176k 个视频（2.7k 小时）；MIRAGE 与所有基线在同一协议下评测（1 FPS、不限帧数），在主动响应与时序定位基准上取得新的最好成绩，骨干从 0.8B 到 9B。
- **Inference**: 既然图像 token 从不进 KV 缓存、记忆只随文本序列增长，长流式视频的持续运行瓶颈就从显存转回文本上下文的长度。
- **Recommendation**: 需要小时级流式视频助手的场景，可直接采用 cross-attention 加结构化文本标记（时间戳、静默与说话 token）的路线来控制显存占用。

**Key figures**

*Framework - Proactive, video understanding, and temporal grounding performance of MIRAGE models and baselines. Hollow circles show MIRAGE after training on MIRAPIX and MIRAVID (Phase 1), filled circles*

![MIRAGE: Unlocking Proactive Video Understanding from Image Streams - framework](res/2612.11602_framework.png)

**Why this ranks #12**: MIRAGE 用 MIRAPIX（把图文数据变成合成图像流）与 MIRAVID（用 VLM 为真实视频生成多轮对话）两条预微调流水线教模型主动发话，并以 cross-attention 逐帧读取、图像 token 从不进 KV 缓存，记忆成本只随文本序列增长，覆盖 0.8B 到 9B 骨干。

---

### 13. Mathematics as a Search Space: Discovering Algorithms for Visual Token Reduction

**arXiv**: [2612.13312](https://arxiv.org/abs/2612.13312) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, visual-token-reduction, llm-search, algorithm-discovery, information-geometry, School of Computer Science and Engineering | **Categories**: cs.AI | **Pages**: 15

**Authors**: Jun Ling; Xuzheng Yang; Meiling Tao; Peng Wang; Yang Yang; Heng Tao Shen

**Affiliation**: School of Computer Science and Engineering, University of Electronic Science and Technology of China; School of Computer Science and Technology, Tongji University

**Abstract**

> When a vision-language model receives only a small fraction of an image's visual tokens, its performance depends on what information the selected subset preserves. Mutation-based LLM search improves existing selectors through evaluation feedback, but what the subset should preserve and which mathematical operations might serve that objective often remain implicit. To make these choices explicit, we propose AI-Math-AI, whose factorized search space pairs a mathematical formulation specifying what to preserve with a mathematical tool for deriving a selection rule. In each search attempt, an LLM derives and implements a selector using mathematical knowledge retrieved for the selected tool. Given the same number of search attempts, AI-Math-AI exceeded the strongest mutation-based baseline by 9.1 percentage points in accuracy. Its high-performing selectors spanned five mechanisms, whereas the baseline's used only one. We further evaluated three vision-only selectors from the broader search based on weighted reconstruction error reduction, log-determinant gain, and variance-scaled distance to the nearest selected token. At a 5% visual-token budget, these selectors surpassed the strongest token-selection baseline by up to 11.1 percentage points in mean retention of full-token performance across seven Qwen2.5-VL-7B benchmarks shared by all methods. Each selector outperformed that baseline on all 14 benchmarks in the full evaluation, with mean retention gains of 9.2-10.1 percentage points. Without retuning, all three also achieved higher mean retention on InternVL3.5-4B and SAIL-VL-2B at every tested token budget. Code and search records are available at https://github.com/newLLing/AI-Math-AI.

**Key findings**

- **Finding**: 同样 150 次搜索尝试下，AI-Math-AI 的最好候选准确率 49.3%，最强变异基线 ShinkaEvolve 风格搜索为 40.2%；六个达到 40% 的候选覆盖五种选择机制，而基线的两个候选都只用覆盖增益。
- **Inference**: 把「目标是什么」与「用什么数学操作推导规则」显式拆成两个可选维度，才能系统地覆盖多样性目标各自对应的选择机制。
- **Recommendation**: 减少视觉 token 时不要只手调选择器，把保留目标写成数学形式、再检索对应数学工具，能自动发现比人工设计的更强的规则。

**Key figures**

*Framework - Two ways to organize the search for visual-token selectors. (a) Mutation-based LLM search modifies or recombines existing selectors using evaluation feedback. (b) AI–Math–AI explicitly selects*

![Mathematics as a Search Space: Discovering Algorithms for Visual Token Reduction - framework](res/2612.13312_framework.png)

*Result - AI–Math–AI discovers algorithms through formulation and tool search. (a) Select a formulation–tool pair (F, T) from the factorized search space. (b) Expand the description of T into queries an*

![Mathematics as a Search Space: Discovering Algorithms for Visual Token Reduction - result](res/2612.13312_result.png)

**Why this ranks #13**: 把「保留什么视觉信息」与「用哪种数学工具推导选择规则」拆成因子化搜索空间，LLM 在 150 次尝试中最好候选达 49.3%，比最强变异基线的 40.2% 高 9.1 个百分点；其三个视觉选择器在 5% token 预算下 14 个基准的平均保留率比 MMTok 高 9.2–10.1 个百分点。

---

### 14. What You Type Is What Leaks: Privacy in Federated Training of GUI Agents

**arXiv**: [2612.15112](https://arxiv.org/abs/2612.15112) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, federated-learning, gui-agent, memorization, privacy-leak, Computer Science | **Categories**: cs.AI, cs.CR | **Pages**: 63

**Authors**: Qijia Chen; Tianjian Hao; Yuanbing Ouyang; Pritom Kumar Das; Pan Hui; Giulio Jacucci

**Affiliation**: Department of Computer Science, University of Helsinki; University of Toronto; School of Cyber Engineering, Xidian University; The Hong Kong University of Science and Technology; The Hong Kong University of Science and Technology (Guangzhou)

**Abstract**

> Federated learning is proposed for training GUI agents because users' screens and keystrokes stay on their devices; we ask what the shared model and the server can still read. Across a three-platform federated split with 9 to 99 clients, two vision-language backbones and the logs of 83 real users, we find that GUI agents memorise what users type, not what they see. A typed secret ranks first among 101 candidates in its owner's model in 54 of 54 cases, while the same secret copied from the task, shown on the screen or left in the action history is indistinguishable from one never trained on. One property of gradient training explains this: the push a token receives vanishes as the model comes to predict it, so only output the agent cannot predict from its input is memorised. Federated averaging dilutes this memory for users of the global model, but not for the server, which sees each client's update and, from single-row gradients or a replay of the round, can read inputs as well. Because the tokens at risk are those a public model finds unlikely, a client can find them before training. On the three-platform split, leaving them out of the loss removed all 17 secrets planted ten times from the global model's top five (11-13 undefended) at no step-success cost beyond retraining noise, whereas dropping all typed text costs 15 points on typing steps and record-level DP-SGD at $\varepsilon = 8$ costs 13 points on one client.

**Key findings**

- **Finding**: 敲入的秘密在其拥有者模型中 54/54 次都排在 101 个候选之首，其中 41 次被逐字写出；同样的秘密若出现在任务描述、屏幕或动作历史里则与从未训练过无异。
- **Inference**: 梯度训练中一个 token 获得的推动量随其可预测性升高而消失，所以只有「出现在输出里且模型从输入预测不出」的内容才会被记忆。
- **Recommendation**: 联邦训练 GUI agent 前先用公共模型找出低概率的输入 token 并把它们排除在损失之外；三平台划分上这清空了全局模型前五名里全部 17 个植入 10 次的秘密，而完全丢弃键入文本会让打字步骤掉 15 分。

**Key figures**

*Framework - Overview, under action-only supervision. (a) Gain of each secret placed in one part of a row, in the owner’s model after 10 exposures (three secret sets, Table 2). One dot per secret, Qwen3-*

![What You Type Is What Leaks: Privacy in Federated Training of GUI Agents - framework](res/2612.15112_framework.png)

*Result - Memory follows what the model could not predict (planted secrets, local run with 10 exposures, one seed per backbone, circles Qwen3-VL and triangles Molmo2). (a) Secrets with no tokens in th*

![What You Type Is What Leaks: Privacy in Federated Training of GUI Agents - result](res/2612.15112_result.png)

**Why this ranks #14**: 在 9 到 99 个客户端、83 名真实用户日志构成的三平台联邦划分上发现：GUI agent 记住的是用户敲下的内容而非看到的画面，敲入的秘密在拥有者模型中 54/54 次都排 101 个候选之首，揭示了联邦训练 GUI agent 的隐私泄漏面。

---

### 15. WordPin: Putting Words Back on the Page for VLM-Based Document OCR

**arXiv**: [2612.16237](https://arxiv.org/abs/2612.16237) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, ocr, word-grounding, document-ai, reading-order, CCK Solution | **Categories**: cs.CV | **Pages**: 17

**Authors**: Jaeyeon Kang; Kibeom Hong

**Affiliation**: CCK Solution Inc.; Sookmyung Women’s University; ICT Convergence Research Institute

**Abstract**

> VLM-based OCR systems transcribe documents into clean, layout-aware text, but the resulting transcript is unanchored, as word locations are discarded during generation. Many uses of a transcript, including verification, redaction, and evidence highlighting, require the position of every word on the page. We formulate the recovery of these positions as text-as-query grounding, in which each transcript word serves as a query that localizes its own box. The central difficulty of this formulation is repetition, as a document repeats many words and identical words share both their text and their glyphs, so their scores are nearly tied. We present WordPin, a single VLM-agnostic model that grounds a whole page in one forward pass and breaks these ties by exploiting each word's surrounding context at three widening scopes. Local context lets each query absorb its transcript neighbors, a page-adjacency walk (PAW) propagates placements between neighboring words along a learned reading-order map, and a training-free adjacency-guided assignment (AGA) settles each remaining duplicate by preferring one-to-one assignments in which consecutive words land on adjacent boxes. Across five document domains, WordPin attains 98.2% word accuracy, remains within half a point of that on repeated words, and grounds a page 320x faster than prompting the VLM directly.

**Key findings**

- **Finding**: 五域基准上 143,816 个被评测词，WordPin 的平均词准确率 98.2%、重复词准确率 97.9，整页定位比直接向 VLM 要坐标快约 320 倍。
- **Inference**: 重复词在文本与字形上完全相同、得分几乎并列，所以定位必须整页联立决策，局部上下文、阅读顺序传播与一对一邻接指派三层缺一不可。
- **Recommendation**: 需要校验、打码或高亮 OCR 结果时，用 WordPin 这类外挂定位器把词坐标补回页面，而不要改写 OCR 主干去生成坐标。

**Key figures**

*Framework - From words back to pixels. VLM-OCR produces an accurate transcript but discards word coordinates. Without modifying the VLM, WordPin uses each transcript word as a query to recover its locat*

![WordPin: Putting Words Back on the Page for VLM-Based Document OCR - framework](res/2612.16237_framework.png)

*Result - WordPin overview. With the VLM-OCR untouched, the text path turns every word of the VLM-OCR transcript into a query, the visual path turns the page into candidate boxes carrying visual keys,*

![WordPin: Putting Words Back on the Page for VLM-Based Document OCR - result](res/2612.16237_result.png)

**Why this ranks #15**: 把 VLM-OCR 丢掉的词坐标复原化为「以文本为查询」的定位任务，用局部上下文、page-adjacency walk 与免训练的一对一邻接指派化解重复词歧义，五个文档域上词准确率 98.2%、重复词准确率 97.9，比直接向 VLM 要坐标快 320 倍。

---

## LLM / VLM 的 RL 与偏好优化 · `llm_vlm_rl` (5 papers)

5 篇在修 RL 的具体机制。最基础的一篇给出 implied-objective calculus，证明 DAPO 的 dynamic refill 只改全局缩放，并用 stopped-sum 估计器精确诱导 logit(p)-p，Qwen2.5-Math-1.5B 上 pass@1 超过 GRPO。多 agent 信用分配：counterfactual message rewards 被证明一整族诱导相同的期望策略梯度，CoMO 复用 GRPO rollout 估计梯度，27B 模型在 4 agent 群体后训练即泛化到 4M token 与 512 agent 群体。验证器：PROVE 用语义支持度、组不确定性与视觉干预构造无标注统一验证器，11 个 benchmark 上比最强 TTS 基线高 4.08 与 6.69 分。自博弈与蒸馏：LoopBit 把稠密权重蒸馏成共享三值核心加逐轮 16-bit 低秩修正，用 LoopCD rollout 做 loop-only RL，AIME 提升 6.5 点而体积不变；PLAR 把特权求解器计划蒸馏进视觉 agent 的潜在推理，每步仅 10 个 latent 达 60% 成功率，再用 RL 在自身对局上精修，记忆谜题由 34% 升到 72%。

### 16. How to Train Your Swarm: Counterfactual Credit for Scalable Communication

**arXiv**: [2612.10834](https://arxiv.org/abs/2612.10834) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, counterfactual-credit, message-reward, multi-agent-swarm, grpo-rollout, zero-shot-transfer, California Institute of Technology | **Categories**: cs.AI, cs.LG, cs.MA | **Pages**: 21

**Authors**: Xuefei Julie Wang; Yisong Yue

**Affiliation**: California Institute of Technology

**Abstract**

> Agent swarms have demonstrated the ability to scale intelligence through parallel computation. In many systems, collaboration emerges from prompting or orchestrator training, and agents are rarely trained to communicate. We ask how much more effective swarms become when agents are post-trained to do so. To this end, we formulate counterfactual message rewards (CMRs) that credit agents for helping others achieve higher task rewards. By exploiting the conditional independence of messages within each communication round, we show that a broad family of CMRs induces the same expected message policy gradient. This insight leads to Counterfactual Message Optimization (CoMO), which estimates this gradient using the rollouts already sampled by standard approaches such as GRPO. We find that communication skills learned in small decentralized swarms transfer far beyond the training setting. A 27B model post-trained in swarms of just 4 agents generalizes zero-shot to inputs of up to 4 million tokens and to 512-agent swarms; on an unseen 4M-token reasoning task, it outperforms the strongest baseline by 13 points. The same model also improves orchestrated swarms zero-shot, yielding 4x the gains of orchestrator post-training on a distributed aggregation task. Our findings suggest that communication is a general capability that standard post-training leaves underdeveloped, and that post-training it directly benefits swarms well beyond the setting in which it was learned.

**Key findings**

- **Finding**: 论文证明一族反事实消息奖励（CMR）在通信轮内消息条件独立时诱导相同的期望消息策略梯度，CoMO 借此直接复用 GRPO 已有的 rollout 估计梯度，不为每条消息重跑反事实 rollout。
- **Inference**: 梯度等价意味着「帮助他人解题」这类跨智能体信用分配可以被塞进现成的 GRPO 训练流，而不是另起一套多智能体 RL 配方。
- **Recommendation**: 训练智能体群时先给消息本身定信用并复用已有 rollout，再考虑扩大编排器规模或增加通信轮数。

**Key figures**

*Framework - Overview of CoMO training and deployment. (a) Conceptual comparison of training setups. Single-agent RL trains agents*

![How to Train Your Swarm: Counterfactual Credit for Scalable Communication - framework](res/2612.10834_framework.png)

*Result - Different CMRs induce the same expected message*

![How to Train Your Swarm: Counterfactual Credit for Scalable Communication - result](res/2612.10834_result.png)

**Why this ranks #16**: 27B 模型在仅 4 个智能体、1 轮通信、150 步 LoRA 后训练下学到的沟通策略，可零样本外推到 512 智能体与 400 万 token 输入，在留出的 BABI-Long 任务上比最强基线高 13 分；反事实消息奖励用 GRPO 已采样的 rollout 估计梯度，CMR 项不额外消耗采样。

---

### 17. Which Way Does the Bias Go? The Implied Objectives of Reward-Dependent Sampling in RLVR

**arXiv**: [2612.14065](https://arxiv.org/abs/2612.14065) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, rlvr, rollout-allocation, prompt-weighting, implicit-objective, math-reasoning, Applied Mathematics and Statistics | **Categories**: cs.LG, stat.ML | **Pages**: 26

**Authors**: Xiangyu Zhang

**Affiliation**: Department of Applied Mathematics and Statistics, Johns Hopkins University

**Abstract**

> Reward-dependent sampling is widely used in reinforcement learning with verifiable rewards to avoid uninformative rollout groups, yet its implied objective often remains unclear. In this paper, we introduce an implied-objective calculus that maps sampling procedures and gradient estimators to their implied prompt-level objectives. Under binary rewards and group-mean centering, we prove that dynamic refill, as used in DAPO, preserves the relative prompt weights of the underlying estimator up to a global scaling factor. Although refill retains prompts of intermediate difficulty more frequently, this shift is exactly offset by the conditional gradients of the retained groups. We further show that a broad class of fixed-size estimators can realize only polynomial prompt weights, ruling out exact realization of logarithmic and log-odds objectives. To overcome this limitation, we propose stopped-sum, an adaptive estimator that samples until both reward outcomes appear and sums the gradient contributions of all sampled rollouts using a predictable baseline. Without a rollout cap, stopped-sum exactly induces the objective logit(p)-p. A finite cap smoothly limits the emphasis on prompts with extreme success probabilities, providing interpretable control over the implied objective through the rollout budget. Experiments with Qwen2.5-Math-1.5B on GSM8K and MATH levels 3--5 validate the predicted sampling and gradient allocation. Under a hard rollout cap, stopped-sum improves benchmark pass@1 over GRPO under both training distributions, maintains pass@32 on three of five benchmarks, and significantly improves it on one. A fixed-size control on MATH500 attributes most of the pass@1 gain to the predictable baseline, with the remaining gain associated with adaptive stopping.

**Key findings**

- **Finding**: stopped-sum 在没有 rollout 上限时精确诱导 logit(p)-p 目标；训练早期各难度区间平均每 prompt 的 rollout 数与预测的 E[N] 平均偏差 2.3%，训练后期它把 2.7% 的 rollout 分给从无解的 prompt，GRPO 只有 1.0%，DAPO 仅 0.3-0.5%。
- **Inference**: 把 prompt 权重编码进期望采样次数，能让自适应采样精确落在理论目标上，而固定大小估计器受限于多项式权重的可实现范围，log-odds 类目标无法精确实现。
- **Recommendation**: 复现 RLVR 配方时把「怎么采样」和「采样结果怎么聚合进更新」分开审计，先用采样前固定的 baseline 保留全部 rollout，再考虑自适应停止。

**Key figures**

*Framework - b shows the resulting allocation of computa- tion. Stopped-sum assigns 2.7% of late-training rollouts to prompts that are never solved, compared with 1.0% under GRPO. DAPO instead selects away*

![Which Way Does the Bias Go? The Implied Objectives of Reward-Dependent Sampling in RLVR - framework](res/2612.14065_framework.png)

**Why this ranks #17**: 论文证明在二值奖励与组均值中心化下，DAPO 的动态 refill 只按全局因子改变 prompt 权重，而固定大小估计器只能实现次数不超过 n-1 的多项式权重；stopped-sum 采样到两种奖励都出现为止，恰好诱导 logit(p)-p 目标，在 30k rollout 上限下 MATH500 的 pass@1 为 0.463，而 GRPO 为 0.382。

---

### 18. Consensus Is Not Evidence: Rethinking Self-Reward for Test-Time VLM Improvement

**arXiv**: [2612.14308](https://arxiv.org/abs/2612.14308) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, self-reward, test-time-verification, visual-grounding, label-free-reward, vlm-reward-model, Lingnan University | **Categories**: cs.CV | **Pages**: 13

**Authors**: Mingsi Liu; Haipeng Li; Jingyu Hu; Jiahao Ge; Linlong Fan; Zhengzhe Liu

**Affiliation**: Lingnan University; The Hong Kong University of Science and Technology; Department of Computer Science and Engineering, The Chinese University of Hong Kong; vivo Mobile Communication Co. Ltd

**Abstract**

> Label-free, model-intrinsic test-time methods often improve vision-language models (VLMs) by sampling multiple responses and treating their agreement as evidence of correctness, either for response selection or model adaptation. Repeated sampling can reduce stochastic variation, but the reliability of the resulting consensus still depends on how agreement is measured, how certain the response distribution is, and whether repeated answers are grounded in the current visual input rather than a shared response bias. We therefore ask: when is such consensus actually reliable? Across constrained and open-vocabulary visual question answering benchmarks, we identify three recurring failures. Exact matching splits semantically equivalent responses and underestimates support for the same answer. Consensus becomes less reliable when sampled responses are divided among more competing answers. Moreover, highly consistent predictions can remain unchanged after image intervention, showing that repeated agreement does not necessarily reflect evidence from the image. Test-time self-improvement thus requires that semantic agreement, group uncertainty, and visual dependence be expressed as label-free candidate-level signals, rather than group-level statistics. We introduce PROVE, a unified verifier that measures semantic support, adjusts reward sharpness according to group uncertainty, and estimates image dependence through visual intervention. PROVE requires neither external supervision nor an auxiliary model. The same score supports both test-time scaling (TTS) and test-time reinforcement learning (TTRL). Across eleven benchmarks, PROVE outperforms the strongest TTS baseline by 4.08/6.69 points and the strongest TTRL baseline by 2.56/12.55 points on constrained/open-vocabulary tasks, showing that reliable consensus must be semantic, uncertainty-aware, and visually grounded.

**Key findings**

- **Finding**: PROVE 不需要外部监督也不需要辅助模型，在 11 个基准（8 个受限答案 + 3 个开放词表）上比最强 TTS 基线高 4.08 与 6.69 个百分点，比最强 TTRL 基线高 2.56 与 12.55 个百分点，效果还能从 InternVL3-2B 迁移到 Qwen2.5-VL-7B。
- **Inference**: 测试期自改进的瓶颈不在采样次数，而在奖励信号是否语义等价、是否按群体不确定性校准、是否真的依赖当前图像。
- **Recommendation**: 用视觉干预检验自奖励是否真正锚定输入，并把语义支持度而不是精确匹配频次当作验证分数的基础。

**Key figures**

*Framework - Three ways output consensus fails as a test-time signal. (a) Exact matching underestimates correct seman- tic support (reward mass%) across three open-vocabulary benchmarks; F is the mean nu*

![Consensus Is Not Evidence: Rethinking Self-Reward for Test-Time VLM Improvement - framework](res/2612.14308_framework.png)

*Result - Overview of PROVE. Sampled responses receive an entropy-conditioned semantic-density score and a visual- dependence score; their sum defines a candidate-level verifier reusable for test-time*

![Consensus Is Not Evidence: Rethinking Self-Reward for Test-Time VLM Improvement - result](res/2612.14308_result.png)

**Why this ranks #18**: 论文系统指出输出共识作为 VLM 测试期自监督的三类失效：精确匹配比语义分组少给 23.46%-57.26% 的支持度，六个受限答案基准上多数投票准确率从低熵组的 52.44% 掉到高熵组的 37.20%，换图后 45.48%-61.86% 的问题多数答案不变；PROVE 在 11 个基准上同时支持测试期扩展与测试期强化学习。

---

### 19. LoopBit: Low-Bit Looped LLMs Whose Loops Learn to Refine

**arXiv**: [2612.15928](https://arxiv.org/abs/2612.15928) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, ternary-quantization, looped-transformer, low-rank-correction, loop-only-rl, loopcd, Weekends Lab | **Categories**: cs.AI, cs.CL, cs.LG | **Pages**: 16

**Authors**: Guanxiong Luo; Qianjun Zheng; Tianchi Yu; Junqing Ma

**Affiliation**: Weekends Lab; TUM; UniPD; UTokyo

**Abstract**

> Below two bits per weight, distilled language models keep most of their knowledge but lose long-chain reasoning: a $1.30$ GB ternary Qwen3.5-4B retains $86\%$ of the bf16 core score but only $29\%$ of its AIME score. Looping layers adds computation without adding bits, yet strong looped models are pretrained as loops from scratch. We present LoopBit, which converts a dense checkpoint into a low-bit looped model by distillation, with no looped pretraining. Every pass reuses one shared ternary core, and each refinement pass adds its own 16-bit low-rank correction, initialized from the quantization error the previous pass leaves, so the loop learns to refine rather than repeat. Because all pass-specific parameters are 16-bit, reinforcement learning can then train the loop alone, leaving the ternary core, the one-pass model and the file size unchanged; we train it on rollouts decoded with LoopCD, which extrapolates the change a loop makes to the hidden state at no extra compute. On Qwen3.5-4B, the $1.42$ GB LoopBit model ($5.9\times$ smaller than bf16) beats a $1.30$ GB unlooped ternary model trained on the same data by $1.9$ points on the thinking-mode core average and $3.8$ on AIME. Loop-only RL with LoopCD decoding then raises every benchmark average (core $+2.1$, AIME 2025/26 $+6.5$, agentic & reasoning $+7.0$, non-thinking core $+3.1$) with no significant loss on any benchmark, and widens the looped model's lead over its own single pass, which RL leaves unchanged, from $3.4$ to $4.8$ core and from $7.1$ to $11.5$ AIME points.

**Key findings**

- **Finding**: 1.42 GB 的 LoopBit（比 8.41 GB 的 bf16 小 5.9 倍）在思考模式核心均分上比同数据训练的 1.30 GB 非环三值模型高 1.9 分、AIME 高 3.8 分；只训练 16-bit 环参数后 R=1 的单次前向模型与文件大小都保持不变。
- **Inference**: 把所有轮次特有参数留在 16-bit，就能只对「迭代行为」做强化学习，既冻结共享三值核，也不付模型体积代价。
- **Recommendation**: 需要在端侧跑长链推理时，可先把稠密模型量化成三值核再叠加可训练的低比特环，而不是从零预训练环化模型。

**Key figures**

*Framework - Overview of LOOPBIT. (a) Quantize: the unlooped ternary model (1.30 GB) runs every layer once, and low-bit errors*

![LoopBit: Low-Bit Looped LLMs Whose Loops Learn to Refine - framework](res/2612.15928_framework.png)

*Result - Architecture of LOOPBIT on Qwen3.5-4B. (a) The frozen embedding, L0–L7, L28–L31 and tied LM head run once, while each 4-layer period of L8–L27 executes passes r = 0, . . . , R−1 with pass-r*

![LoopBit: Low-Bit Looped LLMs Whose Loops Learn to Refine - result](res/2612.15928_result.png)

**Why this ranks #19**: 1.30 GB 的三值 Qwen3.5-4B 只保留 bf16 核心分的 86%（77.9 对 90.5），AIME 只剩 29%（22.7 对 77.1）；LoopBit 用共享三值核加每轮 16-bit 低秩修正压到 1.42 GB（比 bf16 小 5.9 倍），再只训练环参数做 RL，让 AIME 2025/26 平均分再涨 6.5 分。

---

### 20. Look Ahead, Speak Once: Latent Reasoning Distilled from Privileged Solver Plans for Long-Horizon Visual Puzzles

**arXiv**: [2612.15943](https://arxiv.org/abs/2612.15943) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, latent-reasoning, privileged-distillation, visual-agent, multi-step-lookahead, grpo-self-play, University of British Columbia | **Categories**: cs.CL, cs.CV | **Pages**: 28

**Authors**: Amirhossein Abaskohi; Yuhang He; Neel Joshi; Peter West; Giuseppe Carenini; Vibhav Vineet

**Affiliation**: The University of British Columbia; Microsoft Research

**Abstract**

> Vision-language agents solve long-horizon visual puzzles better when they reason before acting, but explicit reasoning incurs thousands of tokens per move, and fine-tuning agents to write out their reasoning generalizes poorly. Latent reasoning is far cheaper, yet it is unclear what latent steps should contain, and agents often ignore them. In puzzles and games, however, the correct reasoning is available during training: the game engine knows the true state, and an exact solver knows the optimal plan. We introduce PLAR, which distills this privileged reasoner into the latent reasoning of a visual agent. Each group of latents is trained to decode the board after one more planned move, forming a multi-step lookahead. A latent bottleneck, an attention mask that lets the action attend only to the latents, forces the agent to act through it. For puzzles that show the full board only on the first screen, such as a maze whose map is visible at the start but afterwards only around the agent, a few latents are carried across moves as a memory, and reinforcement learning refines the agent on its own play. On harder puzzles unseen in training, PLAR with Qwen3-VL-4B reaches 60% success with only 10 latents per move, versus 49% for action-only fine-tuning and 32% for a text world model writing 486 tokens per move, and outperforms latent reasoning without step targets (e.g., Coconut) and latents that predict future screen features, across five models from three families. With the same number of latents, the gain comes from looking ahead: latents that only encode the current board help little, and success grows with more lookahead steps at test time. On memory puzzles, the memory raises success from 34% to 72% over the same training without it, and reinforcement learning lifts the harder puzzles from 60% to 67%.

**Key findings**

- **Finding**: 在更难谜题上，Qwen3-VL-4B 配 10 个潜变量取得 60% 成功率，动作微调为 49%，每步写 486 token 的文本世界模型为 32%；只编码当前棋盘的潜变量几乎没有收益，测试时前瞻步数越多成功率越高，记忆谜题上带跨步记忆把成功率从 34% 提到 72%。
- **Inference**: 潜变量的收益来自「前瞻棋盘」这个监督目标而非潜变量数量本身，瓶颈式注意力掩码是让智能体无法绕开潜变量的关键。
- **Recommendation**: 在存在特权求解器的环境里，优先用多步前瞻棋盘做潜变量蒸馏，再叠加跨步记忆与自博弈强化学习。

**Key figures**

*Framework - Thinking helps visual agents, but costs thou- sands of tokens per move. (a) Success of untrained Qwen3- VL [3], Kimi-VL [44] and Kimi K3 [45] as the thinking bud- get grows (mean over Sokoba*

![Look Ahead, Speak Once: Latent Reasoning Distilled from Privileged Solver Plans for Long-Horizon Visual Puzzles - framework](res/2612.15943_framework.png)

*Result - Overview of PLAR. (a) The student reasons in latent groups computed from the screenshot and text; its action sees only the latents. The teacher, used only in training, solves the true state*

![Look Ahead, Speak Once: Latent Reasoning Distilled from Privileged Solver Plans for Long-Horizon Visual Puzzles - result](res/2612.15943_result.png)

**Why this ranks #20**: PLAR 用精确求解器的最优计划蒸馏潜变量，每组潜变量解码「再走一步后的棋盘」，形成多步前瞻；在训练中未见的更难谜题上，Qwen3-VL-4B 每步只用 10 个潜变量就达到 60% 成功率，高于只做动作微调的 49% 与每步写 486 token 的文本世界模型的 32%。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- llm_vlm axis final count: 20
- Wild-cards in this axis: 0
- Figure assets: 2026-12-11/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-11_llm_vlm_entry.md`.
