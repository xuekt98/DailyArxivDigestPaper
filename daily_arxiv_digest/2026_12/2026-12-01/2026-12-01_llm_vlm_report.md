# Mine Arxiv Daily Digest - 2026-12-01 (LLM / VLM 与其强化学习 Axis, 20 papers)

**Generated**: 2026-12-01 23:00 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-11-28,2026-11-29,2026-11-30 (announced 2026-12-01 01:00 UTC)

**Batch window**: 2026-11-27T19:00:00Z .. 2026-11-30T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: llm_vlm (20 papers, base 18, cap 20)

**Directions**: llm_core (8), vlm_core (5), llm_vlm_rl (7)

**Selection**: 20 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 大语言模型与视觉语言模型的设计、推理、agent、效率与上下文工作，以及面向 LLM / VLM 的 RL 与偏好优化、奖励模型

**Wild-card**: 0 篇 —— llm_core 457 篇、vlm_core 232 篇、llm_vlm_rl 102 篇够格候选远超本轴 20 个席位；本轴已撞到 axis 上限 20，连常规名额都排满，没有启用任何补位名额。

本轴 20 篇撞到 axis 上限 20，结构是 llm_core 8（基准 8）、vlm_core 5（基准 5）、llm_vlm_rl 7（基准 5）——多出的 2 个名额全给了 RL，代价是 llm_vlm_rl 有 14 篇 rel≥9 落选。三个 direction 指向同一件事：RL 要跑得起（PocketRL 一张 5090）、跑得稳（RFPO 去重要性比率）、判得准（Ultra-DPO 半监督对齐）。

---

## LLM 核心（架构 / 推理 / agent / 效率 / 上下文） · `llm_core` (8 papers)

8 篇可分四组。位置与稀疏注意力协同设计：RiRoPE 在训练与推理时给每个 query 选中的 token 重排连续位置，64K 下 RULER 由 74.10 提到 80.24、HELMET 由 42.97 提到 47.37，512K 仍保住约九成。量化与缓存两条线：ZenMargin 用 two-limb NVFP4 与在线 margin gate 在纯 4-bit 内做长上下文注意力，RTX 5090 上 867 到 967 TFLOPS、KV 缓存比 BF16 省 44%；PrefixChain 把混合线性注意力的前缀检查点组织成闭环链，检查点缩小 31.3 到 55.7 倍、TTFT 最多降 5.03 倍；TALA 拆出跨层共享的 token 基底 latent，KV 压缩约 12 倍。训练范式：InfiX-V1 用 PACE 渐进扩宽加深，训出 209B 总参 14B 激活的 MoE，每算力智能约 8 倍。实证两篇：GameSWE 用 12 款游戏 mod 造 150 个真实运行时判定任务，最佳 agent 只解决 69.0%；Eureka 在 TACC 上证出 1,896 道 Lean 题，PutnamBench 每题仅 0.17 美元。

### 1. Native Position Reindexing for Sparse Attention

**arXiv**: [2611.37952](https://arxiv.org/abs/2611.37952) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, sparse-attention, rope, position-reindexing, long-context, olmo-3, Tencent HY Team | **Categories**: cs.AI, cs.CL | **Pages**: 36

**Authors**: Lei Zhu; Zexuan Qiu; Zhiwei Li; Zhongwei Wan; Tong Che; Huayang Li; Tian Liang; Hao Gu; Zhijiang Guo; Irwin King; Leo Liang

**Affiliation**: Tencent HY Team; The Chinese University of Hong Kong; Hong Kong University of Science and Technology (Guangzhou); Nvidia Inc.; Hong Kong University of Science and Technology

**Abstract**

> Sparse attention typically inherits positional encodings designed for dense attention, despite changing each query's context. Although sparse attention bounds the number of attended keys, these encodings retain large original-sequence distances poorly covered or unseen during training. We argue that positional distances should instead be co-designed with sparse attention, letting long-range interactions share positional representations with short-range ones. To realize this co-design, we make position reindexing native to sparse-attention training: each query's selected tokens receive consecutive positions in their original order during both training and inference, limiting relative distances to the attention budget rather than the full sequence length. Unlike inference-time reindexing in StreamingLLM, native training lets the model adapt to these query-dependent positions rather than merely tolerate them. Applying this rule to rotary position encoding (RoPE) yields ReIndexing RoPE (RiRoPE). A challenge is that query-dependent rotations hinder reuse of rotated keys, erasing the efficiency gains of sparse attention; we address it with structure-aware rotation reuse and fused kernels that preserve tensor-core matrix multiplication without materializing per-pair rotated keys. With matched OLMo-3-7B continued pretraining, RiRoPE outperforms a sparse-attention baseline using RoPE with YaRN at 64K by 6.14 RULER points ($74.10 \to 80.24$) and 4.40 HELMET points ($42.97 \to 47.37$). At 512K---eight times the training length---it retains about 90\% of its 64K RULER score without further training or positional retuning. Native training also outperforms inference-only switching by 21.24 RULER points at 256K. Our work motivates co-designing positional encodings with sparse attention, reframing sparsity not merely as a computational constraint but as an opportunity for better long-context modeling.

**Key findings**

- **Finding**: 在训练长度 8 倍的 512K 上 RiRoPE 得 72.17 分、仍保住 64K 分数约 90%，而稀疏 RoPE+YaRN 只有 15.21 分；只在推理期切换重编号在 256K 上比原生训练低 21.24 个 RULER 分。
- **Inference**: 位置距离只要被注意力预算 B 而非序列长度限制，稀疏注意力就不必再外推训练中没见过的远距离位置。
- **Recommendation**: 做块稀疏注意力时应把位置重编号写进训练并配套结构化旋转复用内核，不要等到推理期再临时切换位置编码。

**Key figures**

*Framework - Position reindexing for sparse attention and its long-context performance. (a) For one query, the selected keys (colored tokens, including the key corresponding to the query token) receive co*

![Native Position Reindexing for Sparse Attention - framework](res/2611.37952_framework.png)

*Result - Position reindexing: serial versus parallel. (a) A cached key has one id per decoding step, which may change after eviction. (b) The same key can have different query-specific ids simultaneou*

![Native Position Reindexing for Sparse Attention - result](res/2611.37952_result.png)

**Why this ranks #1**: 把位置重编号做成稀疏注意力的训练原生规则，每个 query 的选中 token 按原序获得连续位置，相对距离被注意力预算而非序列长度限制；OLMo-3-7B 匹配续训下 64K 的 RULER 从 74.10 提到 80.24（+6.14 分），HELMET 从 42.97 提到 47.37（+4.40 分）。

---

### 2. ZenMargin: Margin-Refined Two-Limb FP4 Attention for Long-Context Language Models

**arXiv**: [2611.39144](https://arxiv.org/abs/2611.39144) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, nvfp4, kv-cache, margin-gating, blackwell, attention-kernel, University of Arizona | **Categories**: cs.CL, cs.LG | **Pages**: 24

**Authors**: Yingwei Song; Tony Zhu; Kelly Peng; Yuan Gao; Huanrui Yang

**Affiliation**: University of Arizona; Tsinghua University; First Intuition

**Abstract**

> Long-context LLM serving faces a frustrating trade-off on 4-bit tensor cores: uniform 4-bit attention degrades long-range retrieval, while selective FP16 fallback forces systems to keep a full-precision KV cache and leaves decoding unaccelerated. We show that no FP16 backup is needed. Analyzing why 4-bit retrieval fails reveals two root causes: quantization error concentrates along a few dominant key directions, creating strongly correlated score errors, and retrieval heads operate with narrow score margins where modest 4-bit noise flips the winning key. ZenMargin resolves both directly in 4-bit precision. It smooths keys with causal centering and a lightweight Hadamard transform, then splits every KV pair into a primary 4-bit tensor and a residual 4-bit tensor under a shared scale (two-limb NVFP4). During prefill, an online margin gate reads only the primary 4-bit limb for 95-99% of blocks and refines the remaining 1-5% of near-peak blocks natively on FP4 tensor cores; during decoding, ZenMargin-Cache reuses the exact same split layout with zero repacking. Across six open LLMs on a single RTX 5090 (up to 128K context), ZenMargin is simultaneously fast, compact, and faithful. It reaches 867-967 TFLOPS on real activations (4.0-4.4x FlashAttention-2, 1.5-1.6x SageAttention2++, and faster than FlashInfer NVFP4), holds flat throughput across diffuse and code workloads with zero degradation cliff, and speeds up 64K time-to-first-token by up to 1.9x. By cutting KV-cache memory 44% below BF16 while reading mostly the primary 4-bit limb, ZenMargin-Cache lifts 32-layer single-GPU serving throughput 2.1-2.9x over FlashInfer BF16, and outperforms FlashInfer FP8, across both long-input and incremental-flush Long-CoT workloads. Without retraining, it matches BF16 accuracy across full 13-task RULER (up to 67.6K) and LongBench.

**Key findings**

- **Finding**: 长上下文里 95-99% 的 64-key stage 只读主 4-bit 肢，1-5% 的近峰 stage 才拉取残差肢，KV 每 key 288 字节、比 BF16 的 512 字节低 44%。
- **Inference**: 检索头有 75-88% 的 gold 与 distractor 边际低于 1 logit，而单肢 NVFP4 在这些行注入 1.04-1.23 logit 噪声，所以只做条件化不够、必须留精修路径。
- **Recommendation**: 在 Blackwell 上做长上下文服务时应把条件化、边际门与双肢存储一起用，实测 64K 首 token 延迟最多提速 1.9 倍且 RULER 追平 BF16。

**Key figures**

*Framework - Speed and standardized autoregressive quality of ZenMargin (RTX 5090, SM120; higher is better). (a) E2E attention through- put on real activations (Qwen2.5-7B 31K, Nanbeige-3B 31K, Llama-3.1*

![ZenMargin: Margin-Refined Two-Limb FP4 Attention for Long-Context Language Models - framework](res/2611.39144_framework.png)

*Result - Diagnosis and theory on 17K–31K prompts across four LLMs (same ZenMargin-FWHT suite as Tables 7 and 8). (a) Exact raw-error linearization (Proposition 1) matches measured MSE within 2.9–12.9*

![ZenMargin: Margin-Refined Two-Limb FP4 Attention for Long-Context Language Models - result](res/2611.39144_result.png)

**Why this ranks #2**: 论文把 4-bit 注意力在长上下文掉点的原因定位到相关性分数误差集中与检索头边际过窄，并用共享 scale 的双肢 NVFP4 加在线边际门取代 FP16 兜底；单卡 RTX 5090 上跑到 867-967 TFLOPS（4.0-4.4 倍 FlashAttention-2），KV 显存比 BF16 低 44%。

---

### 3. PrefixChain: Compact Prefix Caching for Hybrid LLMs

**arXiv**: [2611.40264](https://arxiv.org/abs/2611.40264) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, prefix-caching, hybrid-attention, linear-attention, checkpoint-compression, serving-system, Chinese University of Hong Kong | **Categories**: cs.DC, cs.LG | **Pages**: 16

**Authors**: Genglin Wang; Wangsong Yin; Liekang Zeng; Yeerzhati Abudunuer; Haoxuan Xu; Zhenyu Yan; Guoliang Xing

**Affiliation**: The Chinese University of Hong Kong; Peking University; The Hong Kong University of Science and Technology

**Abstract**

> Hybrid LLMs combine linear attention with full attention to bound memory growth during long-context inference. Each linear-attention layer summarizes token history in a fixed-size recurrent state instead of a growing KV cache. However, this design creates a severe capacity bottleneck for prefix caching. Because recurrent states are overwritten in place, rolling back to prefixes requires saving bulky state checkpoints repeatedly. We introduce PrefixChain, a compact prefix caching system for hybrid LLMs. Our key insight is that recurrent states evolve across tokens with strong inter-state redundancy, as each linear-attention step decays the prior state before applying an incremental update. Inspired by inter-frame video coding, PrefixChain organizes checkpoints into closed-loop chains of anchor I-states and low-rank residual P-states, allocating per-head ranks via offline readout-error profiling. To serve chains efficiently online, PrefixChain pipelines layer-grouped encoding asynchronously off the forward path, reconstructs multi-step chains in a single fused GPU kernel, and coordinates dependency-aware eviction with the KV cache. Across three hybrid LLMs and four workloads, PrefixChain shrinks checkpoints by $31.3\times$ to $55.7\times$ with negligible quality loss and reduces mean TTFT by up to $5.03\times$ over state-of-the-art serving systems, such as SGLang, vLLM, and Marconi, while incurring low online encoding overhead.

**Key findings**

- **Finding**: 残差编码把读出误差比直接编码低 42-50%，闭合环（用解码态而非原始态作参考）再把第 15 步误差压低 43%，整体检查点压缩 31.3 至 55.7 倍。
- **Inference**: 线性注意力的 decay-then-update 让相邻状态高度冗余，Marconi 在同一 52.7 GiB 预算下仍重算 49.6% 的可复用 token，说明瓶颈在容量而非缓存策略。
- **Recommendation**: 混合注意力服务应把状态检查点压成低秩残差链并按头分配 rank，因为 90 分位头的读出误差是 10 分位的 4.6 倍、最大到 28.3 倍。

**Key figures**

*Framework - KV cache and recurrent state for prefix caching. (a) Token-indexed KV cache allows prefix reuse by slicing. (b) The recurrent state is overwritten in place.*

![PrefixChain: Compact Prefix Caching for Hybrid LLMs - framework](res/2611.40264_framework.png)

*Result - A hybrid LLM architecture, using Qwen3.8-27B as an example: (a) the layer stack and a GDN decoder block; (b) GDN dataflow. Q/K L2 Norm, Q/K head sharing, intermediate reshaping, and the fina*

![PrefixChain: Compact Prefix Caching for Hybrid LLMs - result](res/2611.40264_result.png)

**Why this ranks #3**: 混合 LLM 的循环状态原地覆写，使前缀缓存必须反复保存大检查点（Qwen3.8-27B 单个约 75 MiB，Kimi K3 约 222 MiB）；PrefixChain 借鉴帧间编码把检查点组织成 I/P 闭合低秩残差链，压到原来的 1/31.3 至 1/55.7，平均 TTFT 相对 SGLang、vLLM、Marconi 最多降 5.03 倍。

---

### 4. GameSWE: Evaluating Coding Agents in Live Game Runtimes

**arXiv**: [2611.39516](https://arxiv.org/abs/2611.39516) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, coding-agent, benchmark, game-modding, runtime-verification, software-testing, [unverified] | **Categories**: cs.CL, cs.SE | **Pages**: 50

**Authors**: Hui Shen; Zhihan Liu; Xingzhi Li; Sihan Xu; Yifei Zuo; Wenhao Chai; Jisen Li; Zhuoran Yin; Changyi Yang; Chenyang Zhao; Wenjie Qu; Xianbang Wang

**Affiliation**: [unverified]

**Abstract**

> Coding agents are increasingly evaluated on repository-level tasks, where a change is judged by the repository's own tests. Yet much software runs inside a live host program, where correctness depends on runtime state, lifecycle events, and third-party components loaded alongside it. We introduce GameSWE, a benchmark of 150 repair and construction tasks built from open-source mods for 12 popular games across five programming languages. Each submission is compiled, loaded into the real game or its dedicated server together with the pinned third-party mods it depends on, and judged by fail-to-pass and pass-to-pass tests executed in the live runtime, without mocks or LLM judges. Across seven frontier and open-weight models, the best agent resolves 69.0% of tasks while three models remain at or below 25.0%, and even the best agent's per-game rate ranges from 40.0% to 93.3%. Our analysis shows that 70.0% of unresolved attempts end with the agent submitting its work as complete, and in at least 31.0% the agent reports that its own checks pass, yet the submission fails in the runtime, with failures concentrated at the boundary between code and host: interfaces the ecosystem does not provide, host conventions beyond the code, and logic not connected to the game's lifecycle. GameSWE provides a reproducible testbed for coding agents whose code must work where it runs.

**Key findings**

- **Finding**: 150 个任务含 100 个修复与 50 个构造，覆盖 12 款游戏、5 种语言，最好 agent 解决率 69.0%，三个模型停在 25.0% 以下，最好 agent 的各游戏正确率也在 40.0% 到 93.3% 之间。
- **Inference**: 617 次未解决尝试中有 427 次是被加载进游戏后才在加载期或测试中失败，说明仓库内自测覆盖不到宿主接口与生命周期约定。
- **Recommendation**: 评测或交付运行在别人宿主里的代码时，必须在真实宿主进程里跑测试，并额外核对存档、重载、重启等生命周期路径。

**Key figures**

*Framework - GameSWE. Mod repair and construction tasks in the benchmark.*

![GameSWE: Evaluating Coding Agents in Live Game Runtimes - framework](res/2611.39516_framework.png)

*Result - Overview of GameSWE. Repair tasks provide bug reports and an existing mod; construction tasks provide a feature request and the game interfaces it builds on. The agent inspects and edits the*

![GameSWE: Evaluating Coding Agents in Live Game Runtimes - result](res/2611.39516_result.png)

**Why this ranks #4**: GameSWE 用 12 款游戏开源 mod 构造的 150 个任务在真实宿主运行时里判定，编译后连同固定版本的第三方 mod 一起加载进游戏再跑 F2P/P2P 测试；7 个模型中最好只解出 69.0%，70.0% 的失败提交仍自称已完成，至少 31.0% 自检通过却在运行时挂掉。

---

### 5. Breaking the KV Cache Bottleneck in Looped Transformers with Shared Token Latents

**arXiv**: [2611.39694](https://arxiv.org/abs/2611.39694) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, looped-transformer, kv-compression, latent-attention, shared-memory, scaling-law, Fudan University | **Categories**: cs.CL | **Pages**: 27

**Authors**: Dehong Zheng; Tong Zhu; Yunkai Chai; Xiaoyang Chen; Zefeng He; Zhe Xu; Xuyang Hu; Xinyu Zhang; Zongliang Wu; Zhongzhi Zhang; Yafu Li; Yu Cheng

**Affiliation**: Fudan University; Shanghai AI Laboratory; Shanghai Jiao Tong University; University of Science and Technology of China; The Chinese University of Hong Kong

**Abstract**

> Looped Transformers scale computational depth at a fixed parameter count, yet their key--value (KV) cache grows linearly with recursion depth under standard attention. Because recursions process the same sequence, their KV representations may encode shared and recursion-specific information. By learning memory-sharing policies during pretraining, we find that under simulated storage pressure, early KV representations are broadly reused while intermediate representations remain useful. This motivates separating KV representations into a shared base and compact stage-specific latents. Extending base sharing across physical layers improves model quality while reducing KV storage. We propose Token-Anchored Latent Attention (TALA), which derives a single base latent from each token's initial representation, shares it across all layers and recursions, and complements it with compact stage latents. Each physical layer decodes the base and current stage into keys and values and adds them before attention. Compared with vanilla looped Transformers in equal-token pretraining, TALA achieves approximately $12\times$ KV cache compression and uses 28.4% fewer training FLOPs, while attaining lower validation NLL and higher mean scores on commonsense and RULER-NIAH benchmarks. Our IsoFLOPs scaling experiments demonstrate consistent superiority over all three baselines across budgets, with no predicted crossover in fitted compute-optimal frontiers. Training trajectories show that TALA achieves $1.92\times$ the training compute efficiency of vanilla looped Transformers at a matched training NLL. Its advantages grow under aggressive KV compression and extend to conventional Transformers. Our mechanistic analyses suggest that shared token latents absorb reusable token-specific matching functions, reducing representational redundancy and freeing stage latent capacity for contextual information.

**Key findings**

- **Finding**: 等深度预训练中 TALA 的 KV 压缩 11.93 倍、训练 FLOPs 少 28.4%，NLL 从 2.538 降到 2.511，九项常识基准均分与 RULER-NIAH 均分分别从 73.81% 升到 80.74%。
- **Inference**: 把共享范围从 1 层扩到全栈时验证 NLL 由 2.982 降到 2.941 且持久 KV 再降约 44%，说明 token 身份信息本就不必在每个计算阶段重复编码。
- **Recommendation**: 用循环 Transformer 换深度时应把 KV 预算集中在跨层跨递归共享的基底上，并用 RULER-NIAH 监控召回而不只看语言建模 NLL。

**Key figures**

*Framework - Token-anchored latent attention. A token-derived base is shared across layers and recursions (left). Each layer execution adds its decoded base and stage keys and values before attention (ri*

![Breaking the KV Cache Bottleneck in Looped Transformers with Shared Token Latents - framework](res/2611.39694_framework.png)

*Result - Causal memory access and learned reuse. (a) Recursion r can read KV banks from recursions s ≤r. (b,c) Mean key-mixture weights with λ = 0 and 0.04, respectively. Rows denote readers and colu*

![Breaking the KV Cache Bottleneck in Looped Transformers with Shared Token Latents - result](res/2611.39694_result.png)

**Why this ranks #5**: TALA 把循环 Transformer 的 KV 表示拆成全网共享的 token 基底与逐阶段紧凑隐变量；约 450M 参数、4 次递归、20B token 的等深度训练下 KV 压缩约 12 倍、训练 FLOPs 少 28.4%，NLL 2.65 处的拟合前沿比 vanilla-LT 省 57.2% 训练算力。

---

### 6. InfiX-V1: New Progressive Training Paradigm towards Cost-Efficient Frontier Intelligence

**arXiv**: [2611.41324](https://arxiv.org/abs/2611.41324) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, progressive-training, mixture-of-experts, growth-scaling-law, expert-parallel, pretraining, InfiX AI | **Categories**: cs.CL, cs.LG | **Pages**: 50

**Authors**: Botao Yang; Chenghao Zhang; Congkai Xie; Dongkuan Wu; Donglai Ge; Fangwei Zuo; Gengqi Yang; Hanjie Fu; Hao Ruan; Hao Xue; Jihang Zhang; Jingwei Shi

**Affiliation**: InfiX AI

**Abstract**

> We introduce PACE (Progressive Adaptive Cognitive Expansion), a new cost-effective training paradigm that adapts the learning pace to a model's evolving capacity rather than training with a fixed model architecture and data schedule from the start. PACE mitigates late-stage learning slowdown from fixed model capacity through three co-designed pillars. First, InfiGrow incrementally expands model width and depth during pre-training; under matched compute budgets, our Growth Scaling Law experiments show that it consistently outperforms training with a fixed model scale. Second, InfiCoscale co-scales training data diversity, difficulty, and quality in step with each growth stage, avoiding wasted compute on data mismatched to current model capacity. Third, InfiEPFlow provides system-level expert-parallel load balancing scheme that jointly optimizes computation and communication, improving training efficiency by 8% over force balancing while maintaining strict compute balance. Through four successive growth steps under PACE, we train InfiX-V1, a Mixture-of-Experts (MoE) model with 209B total and 14B activated parameters at remarkably low cost. InfiX-V1-base achieves state-of-the-art performance, surpassing DeepSeek-V4-Flash-Base and MiMo-V2.5-Base; following post-training, InfiX-V1-preview outperforms DeepSeek-V4-Flash (0731), and matches DeepSeek-V4.1-Flash (1017) across several domains. Ultimately, InfiX-V1 delivers roughly 8x higher intelligence per compute than the best competing model, demonstrating that frontier capabilities can be achieved far more efficiently on a paced training path.

**Key findings**

- **Finding**: 深度生长把计算前沿整体下移、同一损失约省 20% 训练算力（拟合系数 2.394 对 2.426），而宽度生长（top-k 从 6 到 8、路由专家 64 到 72）只把平均分提高 0.7 分。
- **Inference**: 在 MoE 上加专家主要扩知识容量、加层主要扩推理深度，两者作用不同，因此生长应当先补宽度再逐步加深且每轮同步换更难的语料。
- **Recommendation**: 预算有限时不要一开始固定最终规模，应采用先训小模型再按曲线生长的分阶段路径，并配套通信感知的专家并行负载均衡以省下约 8% 训练时间。

**Key figures**

*Framework - Top left: benchmark performance of InfiX-V1-base. Bottom left: benchmark perfor- mance of InfiX-V1-preview. Right: benchmark score versus pre-training compute.*

![InfiX-V1: New Progressive Training Paradigm towards Cost-Efficient Frontier Intelligence - framework](res/2611.41324_framework.png)

*Result - Learning like a growing mind. As a person grows from a baby to a graduate researcher, both the capacity to learn and the difficulty of the knowledge rise stage by stage. InfiX-V1 follows th*

![InfiX-V1: New Progressive Training Paradigm towards Cost-Efficient Frontier Intelligence - result](res/2611.41324_result.png)

**Why this ranks #6**: PACE 用 InfiGrow、InfiCoScale、InfiEPFlow 三件套在预训练中边训边扩宽扩深，四次生长训出 209B 总参、14B 激活的 InfiX-V1；同算力下深度生长把平均分提高 4.8 分，每算力智能约为次优对比模型的 8 倍。

---

### 7. Joint KV-Cache and Recurrent-State Quantization in Hybrid Linear-Attention LLMs

**arXiv**: [2611.38968](https://arxiv.org/abs/2611.38968) | **Score**: 8.3 (relevance 8 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, hybrid-attention, state-quantization, error-feedback, kv-cache, gated-deltanet, Horcrux Technologies | **Categories**: cs.CL, cs.LG | **Pages**: 18

**Authors**: Minseok Shin

**Affiliation**: Horcrux Technologies

**Abstract**

> Hybrid language models that interleave linear-attention layers with softmax attention keep two inference memories: a KV cache that grows with the context and a fixed-size recurrent state. Post-training quantization has studied each in isolation, but a serving engine must split one budget between them. We present the first joint study of post-training, calibration-free quantization of both memories in Gated DeltaNet hybrids (Qwen3.5, 0.8B to 9B), with a Mamba-2 hybrid (Falcon-H1) as control. The asymmetry is large: 4-bit KV costs at most 0.03 nats, whereas a 4-bit state costs about one nat; in the Mamba-2 hybrid the same 4-bit state costs nothing, pointing to the delta rule. The two errors are only weakly super-additive, so the memories can be allocated almost independently. A noise-matched control shows that round-to-nearest is idempotent, which keeps state error far below a worst-case bound, while per-layer sensitivity is concentrated in the first layer rather than following the decay half-life. The limiting memory is task dependent: retrieval is bounded by the KV cache and reasoning by the state, where an 8-bit state lowers GSM8K accuracy from 0.600 to 0.345 unless error feedback is used. On Qwen3.5-4B, 4-bit KV with a 6-bit state and error feedback uses 32% of the bf16 cache for 0.04 nats and GSM8K 0.555, and 4-bit KV with an 8-bit state and error feedback is lossless at 40%.

**Key findings**

- **Finding**: Qwen3.5-4B 上 8-bit 状态在语言建模近乎无损，却把 GSM8K 准确率从 0.600 打到 0.345（McNemar p=1.4e-8），而 4-bit KV 几乎无损（0.595）。
- **Inference**: 长思维链每个 token 都要重写状态，量化误差被反复注入并放大成循环重复，所以推理任务受限于状态而不是 KV 缓存。
- **Recommendation**: 混合模型量化必须给状态配误差反馈（6-bit 状态从 0.105 回到 0.560），且在 32K 长上下文应把状态位宽放到最后才砍。

**Key figures**

*Framework - Overview. One Qwen3.5 block (three Gated DeltaNet layers, one gated attention layer), its two inference memories, and the two store-time quantization hooks. Error feedback (dashed) keeps a f*

![Joint KV-Cache and Recurrent-State Quantization in Hybrid Linear-Attention LLMs - framework](res/2611.38968_framework.png)

*Result - KV-cache and recurrent-state size against context length (MB, bf16). T ⋆= 768 for all Qwen3.5 sizes and 1,536 for Falcon- H1-1.5B.*

![Joint KV-Cache and Recurrent-State Quantization in Hybrid Linear-Attention LLMs - result](res/2611.38968_result.png)

**Why this ranks #7**: 论文首次在 Gated DeltaNet 混合模型上联合量化 KV 缓存与循环状态：4-bit KV 最多只损失 0.03 nats，4-bit 状态却要约 1 nat，Qwen3.5-4B 上 KV 取 4-bit、状态取 8-bit 并配误差反馈可只用 40% 显存做到无损，GSM8K 也能从 0.345 修回 0.600。

---

### 8. Eureka: Lean Proofs as a Public Research Service

**arXiv**: [2611.41292](https://arxiv.org/abs/2611.41292) | **Score**: 8.3 (relevance 8 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, theorem-proving, lean, llm-agent, public-service, cost-efficiency, Case Western Reserve University | **Categories**: cs.AI, cs.CL, cs.LG, cs.LO | **Pages**: 18

**Authors**: Debargha Ganguly; Vikash Singh; Wei Zhang; Joe Stubbs; Sreehari Sankar; Mohsen Hariri; Weicong Chen; Yanyan Zhang; Shouren Wang; Wang Yang; Chaoda Song; Alexander Nemecek

**Affiliation**: Case Western Reserve University; Texas Advanced Computing Center, The University of Texas at Austin

**Abstract**

> Eureka is a public service that completes proofs in Lean. It runs an open-weight model, DeepSeek-V4.1-Flash, with no task-specific training, on research computing at the Texas Advanced Computing Center (TACC). A proof is returned after an independent checker confirms that the user's statements are unchanged and replays the proof in Lean's kernel. Across eight benchmarks in competition mathematics, graduate stochastic processes and program verification, Eureka proves 1,896 of 2,012 entries (94.2%; the 12 Putnam 2025 problems also appear in PutnamBench). On PutnamBench it proves 670 of 672 problems for $0.17 per problem, counting failed attempts and pricing tokens at DeepSeek's off-peak list rates. This ties the lowest cost reported at this level of coverage; the other systems that reach it report $3.52 to $74 per problem. Eureka also proves all 12 Putnam 2025 problems, all 77 AlgoVeri tasks (writing each program as well as its proof), 188 of 189 VERINA tasks and 585 of 600 NTP4VC verification conditions, and refutes the remaining VERINA task and nine of the NTP4VC conditions. In the recorded runs, the model does most of its reasoning in the first third of a search and then tests candidate steps in Lean; model generation takes 86% of single-agent run time, and cached context accounts for 97% of tokens and 20% of cost. The harness and Lean tooling are open source, and all recorded runs are released.

**Key findings**

- **Finding**: 首次尝试只解出 83.4%，从已保存工作重启后升到 94.2%；全部条目总花费 307.24 美元，PutnamBench 平均每题 0.168 美元，而同覆盖率的其它系统报 3.52 到 74 美元。
- **Inference**: 一次运行中模型把大部分推理放在前三分之一（数学任务首三分之一占 59% 的推理 token），说明先规划再批量试错比频繁重启更划算。
- **Recommendation**: 用开放权重模型做 Lean 证明时务必配置独立检查器重放内核证明，并优先使用廉价的一次性 tactic 探测（单次调用平均 26 秒）。

**Key figures**

*Framework - Coverage on eight benchmarks and PutnamBench cost. (a) Share of each benchmark with a kernel-checked proof after continued runs (bars) and on the first attempt (black ticks; omitted for the*

![Eureka: Lean Proofs as a Public Research Service - framework](res/2611.41292_framework.png)

*Result - Proof search with LEAN BEAM. Top: independent leads, each with optional helpers, run in separate sandboxes; the first verified proof is published and the other leads are cancelled. Below: fr*

![Eureka: Lean Proofs as a Public Research Service - result](res/2611.41292_result.png)

**Why this ranks #8**: Eureka 用不做任务专门训练的 DeepSeek-V4.1-Flash 在 TACC 上提供公开的 Lean 证明服务，由独立检查器重建原命题并在 Lean 内核里重放验收；8 个基准共 2,012 条里证明 1,896 条（94.2%），PutnamBench 每题 0.17 美元，比其它高覆盖系统便宜 21 到 440 倍。

---

## VLM 核心（多模态架构 / 理解 / 视频 / GUI agent） · `vlm_core` (5 papers)

5 篇覆盖 VLM 的五个不同面。harness 侧：openJiuwen 用状态管理、行动前只读探测、行动后校验三套机制驱动固定模型做长程桌面操作，OSWorld-Verified 达 93.5%、高出最强榜单 3.3 个百分点。接地侧：VistaQA 上 27% 的问题问的是画面里不存在的东西，GROVE 用「先答后框、再让盲看的独立模型复查前提」的零样本链路拿到 54.65 分，最佳已发表系统只有 45.53。度量侧：QMM 让 VLM 读一条从单目 RGB 估出的时间索引记录来量化运动，峰值区间定位准确率从 2% 到 40% 提到 95% 到 98%，且免训练。GUI 泛化：TutorialGUI 把官方教程变成可复用技能，六个应用上平均成功率提升 19.45 个百分点。开放世界推理：Platonic Reasoning 用 109M 的 Platonic JEPA 只在 Wikipedia 文本上对齐 DINOv2。

### 9. Towards Hyper Agents for Long-Horizon Computer Use: Harness Mechanisms in openJiuwen

**arXiv**: [2611.36988](https://arxiv.org/abs/2611.36988) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, computer-use, gui-agent, harness, long-horizon, osworld, Huawei Technologies Co. | **Categories**: cs.AI | **Pages**: 19

**Authors**: Tao Yu; Xinyu Zhang; Kwangyang Chia; Zhiwen Huang; Xiaoneng Xiang; Yangkai Ding; Ruifeng Shi; Zheng Wang; Bingzheng Gan; Lan Hu; Tuo Xu; Hongbo Wang

**Affiliation**: Huawei Technologies Co., Ltd.

**Abstract**

> Computer-use agents operate real desktop applications through the screen, and a single task can take dozens of steps across several applications. Over such long horizons, three challenges recur: state and context drift, as screenshots crowd out the instruction and the progress that matters most never appears on screen; a knowledge gap, as the agent starts from a wrong picture of the installed software, the named resources and whether the task can be done at all; and error accumulation, as GUI outcomes are only partly observable and an uncaught error becomes the starting state of every later step. We propose a set of harness mechanisms that address these challenges around one fixed general model, with no training and no extra model calls in the main loop. State and Context Management keeps task-wide facts in fixed positions, bounds the screenshots in view and tracks for the model the budget, unsaved work and repeated failures it cannot see. Probing Before Acting checks the task against the machine in a read-only pass before the first action and ends a task as infeasible only with evidence. Verifying After Acting makes every desktop action report what it actually did, with an explicit mark and a fresh capture of its window. Implemented on openJiuwen's agent-core and evaluated on OSWorld-Verified, the harness achieves 93.5%, 3.3 percentage points above the strongest leaderboard entry and 10.1 percentage points above Anthropic's own agent for the same model, and removing any one mechanism lowers accuracy or raises cost.

**Key findings**

- **Finding**: 去掉任一机制都会降低准确率或抬高成本；上下文只保留最近 3 张截图，探测阶段最多调用 20 次只读工具，重复失败 3 次给建议、6 次直接拒绝该调用。
- **Inference**: 长程任务的主要失败并非模型不会点击，而是上下文漂移、知识缺口与错误累积三类问题，都可以在不增加模型调用的前提下由 harness 承接。
- **Recommendation**: 做 computer-use agent 时应压缩可见截图数量、把任务简报固定放在每次调用的末尾，并要求每个桌面动作返回显式的成功或失败标记。

**Key figures**

*Framework - Architecture of our agent. Inside the agent loop, rails around the LLM manage knowledge, context, state, feasibility and validation. Every tool call passes the rails before it reaches the to*

![Towards Hyper Agents for Long-Horizon Computer Use: Harness Mechanisms in openJiuwen - framework](res/2611.36988_framework.png)

*Result - Context construction and harness state. The context sent to the model at two consecutive steps of a task, with illustrative values. Task-wide facts sit in the system and first user messages*

![Towards Hyper Agents for Long-Horizon Computer Use: Harness Mechanisms in openJiuwen - result](res/2611.36988_result.png)

**Why this ranks #9**: 论文把长程桌面任务的可靠性放在 harness 而不是模型上：状态与上下文管理、行动前只读探测、行动后带标记验证三道机制，不训练也不在主循环里加模型调用；OSWorld-Verified 上取得 93.5%，比最强榜单条目高 3.3 个百分点，比同模型的 Anthropic 官方 agent 高 10.1 个百分点。

---

### 10. Quantitative Motion Memory: Enabling Vision-Language Models to Measure Motion Across Videos and Time

**arXiv**: [2611.37019](https://arxiv.org/abs/2611.37019) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, video-understanding, motion-estimation, tool-use, training-free, temporal-search, Mathematics | **Categories**: cs.AI, cs.CV | **Pages**: 23

**Authors**: Kyoungjin Jung; Heeyun Park; Jonghyuk Park; Dongwook Shin

**Affiliation**: Department of Mathematics, Ajou University; Independent Researcher; Department of AI, Big Data & Management, Kookmin University

**Abstract**

> Vision-language models (VLMs) describe what people do in a video, but they do not reliably measure how people move. Asked which video shows the fastest hand movement, or when the hands rise highest in a video of several activities, a VLM judging RGB frames estimates the answer visually. We propose Quantitative Motion Memory (QMM), a general training-free design in which a VLM answers from values measured on an explicit, time-indexed record. The record is estimated once per video from ordinary monocular RGB, without motion capture or other sensors. Operators apply measurement definitions shared by all records, so a value has the same meaning in every video and interval. The VLM chooses what to measure and where, and views frames for visual judgments. We instantiate QMM for human motion with estimated joint coordinates. Against the datasets' 3D references and across seven VLMs, QMM raises accuracy from 2-40% to 95-98% in finding the interval where a quantity peaks in untrimmed videos of several activities, and from 7-49% to 85-95% on the quantitative steps of multi-step questions over videos from different datasets. Without QMM, VLMs find at most 82% of these intervals even with 55 times the input of QMM, and with QMM even the smallest evaluated VLMs outperform the strongest one without it on both tasks. On independent human judgments, QMM agrees with 92-94% of VidDiff annotations and with raters on 90-91% of clip pairs from in-the-wild TED talks. Ablations show that the record allows the VLM to locate intervals, the definitions make cross-video comparisons valid, and the operators make both hold across VLMs.

**Key findings**

- **Finding**: 不带 QMM 的 VLM 即使给到 55 倍输入也最多只能找到 82% 的目标区间，而带 QMM 后连最小的 4B 模型都超过最强模型的裸跑结果。
- **Inference**: 组件消融显示只有时间索引记录、跨视频共享定义与统一算子三者齐备才能跨骨干稳定，去掉定义后 64 道跨视频比较准确率从 97% 掉到 72%。
- **Recommendation**: 要让 VLM 做定量视频问答，先把量值定义固化成共享算子而不是让模型自己写代码，再让模型在记录上检索区间并只按需看帧。

**Key figures**

*Framework - Measuring from the record succeeds where judging from frames fails. (a) Among six clips from three datasets, the VLM without QMM (Agent) selects V03 from eight frames per clip, whereas with*

![Quantitative Motion Memory: Enabling Vision-Language Models to Measure Motion Across Videos and Time - framework](res/2611.37019_framework.png)

*Result - Overview of Quantitative Motion Memory. An observer (here a pose estimator) estimates a motion record once per video, which is reused across questions. For each question, the VLM requests me*

![Quantitative Motion Memory: Enabling Vision-Language Models to Measure Motion Across Videos and Time - result](res/2611.37019_result.png)

**Why this ranks #10**: QMM 让 VLM 读一次性估出、带时间索引的运动记录而不是凭帧目测速度与高度；跨 7 个 VLM，峰值区间定位准确率从 2-40% 提到 95-98%，多步问句的定量步从 7-49% 提到 85-95%，且每问平均只看 4 帧以内而对手要 16-75 帧。

---

### 11. Grounding the Ungroundable: Answers, Masks, and Absences in Zero-Shot VQA

**arXiv**: [2611.38665](https://arxiv.org/abs/2611.38665) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, false-premise, visual-grounding, zero-shot, segmentation, vistaqa, Islamic University of Technology | **Categories**: cs.CV | **Pages**: 19

**Authors**: Md Farhan Ishraq; Didhiti Nahid; Md Farhan Ishmam; Syed Rifat Raiyan

**Affiliation**: Islamic University of Technology; University of Utah

**Abstract**

> A hallmark of a deployable vision-language system is that it answers a question about an image, grounds the answer in pixels, and recognizes when the object asked about is absent. The last of these remains fragile in the strongest published systems, which pair one vision-language model with a promptable segmenter and trust that model alone to notice a false premise. We present a zero-shot chain of open-weight models that answers, grounds, and then doubts the premise, and evaluate it on VistaQA, where 27% of questions ask about something absent. Qwen3.6-27B answers and boxes its evidence, SAM3 turns the boxes into masks, a separate Qwen3-VL-8B pass, blind to the answer, checks the premise, and a guarded rule raises under-counted answers. We made all configuration decisions using an external 560-question proxy set and finalized the setup before evaluating VistaQA. With the AWQ build of the benchmark's judge, our entry scores 54.65 GROVE (54.43 with the unquantized model) against 45.53 for the best published system (GPT-5.4-Thinking + SAM3), mostly through false-premise questions (75.2 vs. 47.9). The lesson for deployment is that a grounded answering system gains most of its edge by recognizing when there is nothing to ground.

**Key findings**

- **Finding**: 前提检查这一段在 560 题代理集上贡献 +7.20 分、在 VistaQA 上贡献 +3.49 分，是唯一在两个集合上都成立的增益；它命中 314 道假前提题中的 222 道，但也在 843 道有依据题上误报 110 道（13%）。
- **Inference**: 让同一个模型边答边怀疑前提只能抓到代理集 150 道假前提中的 68 道，改成单独盲查则能抓到 138 道，说明问缺什么比边答边查更容易被触发。
- **Recommendation**: 部署带 grounding 的 VQA 系统时，应把假前提检测拆成独立的一次盲查并单独统计它的误报率，而不是只看总分。

**Key figures**

*Framework - Overview of the proposed zero-shot pipeline: (A) generates answers and evidence boxes, (B) converts boxes into SAM3 masks, (C) independently verifies false premises, and (D) estimates counts*

![Grounding the Ungroundable: Answers, Masks, and Absences in Zero-Shot VQA - framework](res/2611.38665_framework.png)

*Result - The entry on six VistaQA samples. Orange outline: ground-truth masks; blue fill: our masks. T: judge verdict (AWQ); S: mask score; every GROVE value in the figure uses ϵ = 0.1. Blue boxes: o*

![Grounding the Ungroundable: Answers, Masks, and Absences in Zero-Shot VQA - result](res/2611.38665_result.png)

**Why this ranks #11**: 论文把回答出框、转成掩码、盲查前提拆成三段零训练链路，在 VistaQA 上 1,157 题里有 27% 是假前提的情况下拿到 54.65 GROVE，比最强已发表系统 45.53 高 9.1 分，其中假前提题从 47.89 提到 75.24。

---

### 12. TutorialGUI: Towards Generalizable GUI Agents via Tutorial-Driven Skill Learning

**arXiv**: [2611.41263](https://arxiv.org/abs/2611.41263) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, gui-agent, skill-learning, training-free, scientific-software, exploration, Computer Network Information Center | **Categories**: cs.AI, cs.CV | **Pages**: 22

**Authors**: Shuxuan Fu; Qi Yao; Gaorong Liang; Jianqiang Huang; Baisheng Lai

**Affiliation**: Computer Network Information Center, Chinese Academy of Sciences; University of Chinese Academy of Sciences; Alibaba Group

**Abstract**

> GUI agents have made rapid progress in operating general-purpose software, yet they struggle to generalize to unfamiliar specialized applications due to limited application-specific knowledge and operational experience. Collecting data and fine-tuning agents for each application is costly and difficult to scale to long-tail applications. Official tutorials provide a readily available source of domain knowledge and procedural guidance, but they are human-oriented and cover only a subset of application capabilities. To address these limitations, we introduce TutorialGUI, a training-free framework that transforms official tutorials into executable, reusable skills for GUI agents through an iterative Replay-Exploration loop. Starting from tutorial-derived candidate skills, Replay completes and refines their procedures through real GUI execution and verifies whether they achieve the intended effects. Exploration builds on verified anchor skills to discover new candidate skills via three exploration directions: forward, backward, and lateral. The Replay-Exploration loop can run multiple iterations, progressively extending skills beyond the original tutorials. The resulting skills and associated Knowledge Cards can be retrieved and reused by different GUI agents without updating the model parameters. On six ScienceBoard applications, multimodal TutorialGUI improves task success by an average of 19.45 percentage points across three executor models over the same models without tutorial resources (Vanilla). These results support tutorial-driven skill learning as an effective approach to improving GUI agents' generalization to specialized applications without per-application fine-tuning.

**Key findings**

- **Finding**: 逐阶段消融显示候选技能 25.85%、经真实 GUI 验证的 Direct Replay 29.92%、再叠加 Exploration 48.19%，技能库从 467 条长到 957 条（第 7 轮 997 条）后停止增长。
- **Inference**: 教程抽取本身只带来小幅收益，主要收益来自 Replay 验证与 Exploration 扩展，说明缺的是在真实环境跑通的经验和教程没写到的操作。
- **Recommendation**: 面向小众专业软件应先把教程步骤做成带前置条件与后置断言的技能并在真实 GUI 里验收，再沿前向、后向、横向三个方向继续扩技能。

**Key figures**

*Framework - TutorialGUI turns official tutorials into reusable skills through Replay and Exploration, improving GUI agents’ performance on scientific software without parameter updates.*

![TutorialGUI: Towards Generalizable GUI Agents via Tutorial-Driven Skill Learning - framework](res/2611.41263_framework.png)

*Result - Overview of TutorialGUI. Official tutorials provide candidate skills and Knowledge Cards. Replay refines and verifies candidates through GUI execution, while Exploration proposes related can*

![TutorialGUI: Towards Generalizable GUI Agents via Tutorial-Driven Skill Learning - result](res/2611.41263_result.png)

**Why this ranks #12**: TutorialGUI 用 Replay-Exploration 循环把官方教程变成可执行技能与知识卡，在 6 个 ScienceBoard 应用、169 个任务上让 3 个执行模型的任务成功率平均提升 19.45 个百分点，其中 GRASS GIS 从 12.75% 提到 49.02%，全程不更新模型参数。

---

### 13. Platonic Reasoning: Open-World Multimodal Reasoning Without Training on Paired Data

**arXiv**: [2611.41696](https://arxiv.org/abs/2611.41696) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, jepa, unpaired-data, multimodal-alignment, view-search, retrieval-reasoning, Brown University | **Categories**: cs.AI, cs.CL, cs.CV, stat.AP | **Pages**: 61

**Authors**: Randall Balestriero; Yann LeCun

**Affiliation**: Brown University; New York University; Advanced Machine Intelligence

**Abstract**

> Science records the world in many modalities beyond language, from brain activity to physical simulations, and self-supervised encoders learn rich representations of them. Understanding what these encoders learn requires reasoning in language, but multimodal reasoning relies on large amounts of paired data that most modalities will never have. We introduce \emph{Platonic Reasoning}, which lets a language model reason about a modality without training any network on paired data. Platonic Reasoning needs four ingredients: a frozen encoder of the modality, the {\em anchor}, unpaired text about the modality, a generalist language model, and a few pairs. We prove that the anchor bounds how well any text encoder can align with it, and that every anchor admits a \emph{Platonic JEPA} that reaches this bound, trained on text alone with \emph{Platonic views}. \emph{Platonic View Search} (PVS) finds these views automatically: our 109M-parameter Platonic JEPA, trained on Wikipedia alone, aligns with DINOv2 better than language models of up to 284B parameters. One linear map aligns the anchor with the Platonic JEPA and enables retrieval from text. Two recipes turn this alignment into reasoning: a language model fine-tuned on text alone to decode Platonic JEPA embeddings, or in-context learning with no training. With only 10 pairs, Platonic Reasoning answers blind open questions about physical simulations far better than the latest open-weight vision--language models (VLMs), Qwen3.8 and Gemma~4, even when these VLMs are fine-tuned on the same pairs, and the gap grows when the anchor chooses which samples to label. Platonic Reasoning also leads on the dynamics of single runs and captions sleep EEG and simulations better than the best fine-tuned VLM, opening a path to reason in language about the modalities of science that will never be paired with text.

**Key findings**

- **Finding**: 10 对样本下，物理仿真开放题 Platonic Reasoning 得 66.2 分、经同样配对微调的开源 VLM 得 51.3 分；把检索到的 5 条描述换成随机描述后分数掉到 36.4。
- **Inference**: 在 Wikipedia 上训的 109M 文本 JEPA 与 DINOv2 的互近邻达到 0.188，高于所测 30 个语言模型里最好的 Qwen2.5-72B（0.169），说明对齐质量来自视图而非模型规模。
- **Recommendation**: 当某模态几乎没有图文配对数据时，应先用语言模型想象出正样本视图训一个小 JEPA，再用一对线性映射接上冻结 anchor，而不是急着微调 VLM。

**Key figures**

*Framework - Platonic JEPA, the core of Platonic Reasoning: search views, scale the best, align by one map. The views are written from the caption alone, so the imagined view’s unstated details, e.g., co*

![Platonic Reasoning: Open-World Multimodal Reasoning Without Training on Paired Data - framework](res/2611.41696_framework.png)

**Why this ranks #13**: Platonic Reasoning 证明冻结的 anchor 给对齐设上限、且每个 anchor 都存在可搜到的正样本视图；据此用 109M 参数、只在 Wikipedia 上训的 Platonic JEPA 对齐 DINOv2 超过最大 284B 的语言模型，只用 10 对样本就在物理仿真开放题上答出 66.2 分。

---

## LLM / VLM 的 RL 与偏好优化 · `llm_vlm_rl` (7 papers)

7 篇的共同问题是怎么让 RL 跑得起、跑得稳、判得准。跑得起：PocketRL 把每层梯度与优化器状态投影到由输入激活 QR 拟合的小基，再给 16-bit 权重附一个字节的舍入误差，单张 RTX 5090 训 7B 模型显存降 84%、不到 8 小时花 4.71 美元。跑得稳：RFPO 指出实用 LLM RL 从来不是严格 on-policy，rollout 复用与推理引擎漂移会让 GRPO 退化甚至在代码题上崩到 0.24，改成无重要性比率的目标后稳定在 0.67。判得准：Ultra-DPO 从理论上区分 DPO 的离线支持内真实偏好与 RLHF 的 on-policy 伪标签失效模式，提出半监督对齐目标一阶段同时锚定支持内与支持外；Robo3D-VLM 则把 3D 奖励算在 VLM 的强化微调上，真机 Franka 五任务 88.0%。

### 14. PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090

**arXiv**: [2611.37942](https://arxiv.org/abs/2611.37942) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, rlvr, gradient-compression, memory-efficient-training, low-rank-projection, quantized-remainder, DualverseAI | **Categories**: cs.CL, cs.LG | **Pages**: 20

**Authors**: Stephen Chung; Wenyu Du

**Affiliation**: DualverseAI

**Abstract**

> It is now common to post-train large language models with reinforcement learning with verifiable rewards (RLVR), but its heavy memory use, and hence high cost, is an important bottleneck for RLVR research and a major expense in training frontier models. We introduce PocketRL, a low-cost, memory-efficient RLVR code base that trains a 7B model on a single RTX 5090 and a 27B model on only four, without CPU offloading. PocketRL combines two ideas. First, we project each layer's gradient and optimizer state onto a small basis fitted to the layer's input activations by a QR factorisation, which we call ActGRA, and show that such a basis retains far more of the gradient than the random projections used in prior work. Second, we propose training on 16-bit weights with half an extra byte per weight that carries the rounding error, which prevents small updates from being lost. The same 16-bit weights are used for inference, which saves further memory. Together, these methods reduce memory use for training a 7B model by 84%. This enables us to train a competitive 7B model in less than 8 hours on a single RTX 5090 for just $4.71, less than 9% of the cost of training comparable models. PocketRL also reduces the cost of a 27B training step by more than 77% compared with similar code bases. We open-source our PocketRL code base.

**Key findings**

- **Finding**: 在 rank 128 上 ActGRA 保留 45.5% 的梯度平方范数，而 LoGRA 的随机投影只有 7.3%（Proposition 1 预测 r/k = 7.35%），7B 模型 update 500 时 MATH-500 达 79.9±0.6 对 77.6±0.4。
- **Inference**: 梯度集中在激活张量张成的少数方向上，把投影基拟合到激活而非随机采样，才能保住真正的更新量，低秩压缩才不必拿精度换显存。
- **Recommendation**: 做低成本 RLVR 复现时可直接用 ActGRA 替换随机低秩基，并保留每权重 4 bit 的舍入余量；去掉余量后 MATH-500 从 69.05 掉到 60.9，去掉拟合基则从 68.2 掉到 55.4。

**Key figures**

*Framework - Training cost against accuracy of released 7B models. MATH-500 accuracy and estimated cost of the training run for PocketRL-7B and six released models trained from the same base model. The b*

![PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090 - framework](res/2611.37942_framework.png)

*Result - Cost of 100 RL steps in common RLVR code bases. Each bar is the cheaper of a code base’s RTX 5090 and H100 configurations, with GPUs selected according to optimized budget available (GPU cou*

![PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090 - result](res/2611.37942_result.png)

**Why this ranks #14**: 它把 7B 模型的 RLVR 训练常驻显存从 113 GiB 压到 18 GiB（-84%），并让单张 RTX 5090 上的 7B 训练只花 4.71 美元、不到次便宜基线（54 美元）的 9%，正对着 RLVR 复现成本这一瓶颈。

---

### 15. Ratio-Free Policy Optimization: A Bias-Variance View of On-Policy Fine-Tuning

**arXiv**: [2611.38446](https://arxiv.org/abs/2611.38446) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, policy-optimization, importance-ratio, bias-variance, on-policy-fine-tuning, drift, Amazon | **Categories**: cs.LG | **Pages**: 21

**Authors**: Xiaohu Xie; Shahin Boluki; Ketan Ramaneti; Apoorva Kumar; Benjamin Z. Yao

**Affiliation**: Amazon

**Abstract**

> Practical LLM reinforcement learning is never strictly on-policy: each batch of rollouts is reused for many optimizer steps, and rollouts come from a separate inference engine. We show that GRPO degrades under both drifts, and collapses on coding, and explain why. We formalize on-policy fine-tuning (OPFT), updating a model on its own rollouts, as a loop of which GRPO and iterative rejection-sampling SFT are realizations, and propose Ratio-Free Policy Optimization (RFPO), which optimizes the surrogate $J_{\text{RF}}(π_θ) = E_{π_{\text{old}}}[A \log π_θ]$, a reward-weighted maximum-likelihood objective with no importance ratio. Three mechanisms make this surrogate stable: z-score advantages, negative samples, and a per-token trust region; the analysis also explains the collapse of iterative rejection-sampling SFT. A bias-variance analysis, checked by measuring both gradient estimators against a fresh on-policy gradient, shows that the importance-weighted estimator's error grows with drift while the ratio-free one pays a small surrogate bias, so RFPO has the lower MSE once drift is large. On Qwen3-4B trained on POLARIS (math) and DeepCoder (coding), as optimizer steps per batch grow from 1 to 8 to 32, GRPO degrades from 0.879 to 0.861 to 0.824 on MATH-500 and collapses on LiveCodeBench-v6 (0.67 to 0.38 to 0.24), while RFPO stays at 0.873-0.875 and 0.67, matching strict on-policy GRPO. Under rollout-engine drift (8 steps per batch), GRPO collapses (MATH-500 0.861 to 0.718, coding 0.38 to 0.04) while RFPO is nearly unaffected (0.866 / 0.67). Needing no reference model, KL term or importance ratio, RFPO is also 1.4x faster per step than KL-free GRPO at the same mini-batch size on math.

**Key findings**

- **Finding**: 同一 rollout 批次上内层更新越多，重要性加权估计的偏差越大：k≥8 时 GRPO 估计器的平方偏差达噪声底的 15-27 倍，RFPO 停在 0.9-1.7，k=16 与 31 时 MSE 低 2.5 倍。
- **Inference**: 复用 rollout 必然同时带来策略漂移与推理引擎漂移，此时重要性比率的二阶矩会失控，比一个被逐 token 信赖域约束住的代理偏差更危险。
- **Recommendation**: 在复用 rollout 的流水线里把 GRPO 更新换成 z-score 优势、负样本、按 token 绝对概率裁剪这三件套，并优先用训练引擎重算的默认锚点而非 bypass 模式。

**Key figures**

*Framework - Gradient-estimator probe. From a step-25 checkpoint we take one rollout batch, run k inner updates on it, and compare ˆgIS (GRPO) and ˆgRF (RFPO) with a fresh on-policy estimate of ∇J. Left:*

![Ratio-Free Policy Optimization: A Bias-Variance View of On-Policy Fine-Tuning - framework](res/2611.38446_framework.png)

*Result - Within-batch drift at mbs=8 (K = 32). Validation MATH-500 (100) and LCBv6 (greedy) over training. RFPO (green) holds the strict-on-policy target (dashed line, GRPO mbs=256), while GRPO (red)*

![Ratio-Free Policy Optimization: A Bias-Variance View of On-Policy Fine-Tuning - result](res/2611.38446_result.png)

**Why this ranks #15**: 它给出 GRPO 在真实训练栈中的失效量化：每批优化步从 1 增到 32 时 GRPO 的 MATH-500 从 0.879 掉到 0.824、LiveCodeBench-v6 从 0.67 崩到 0.24，而去掉重要性比率的 RFPO 稳在 0.873-0.875 与 0.67。

---

### 16. Robo3D-VLM: Grounding Embodied Reasoning in 3D for Robotic Manipulation

**arXiv**: [2611.38702](https://arxiv.org/abs/2611.38702) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, 3d-grounding, vlm, reinforcement-fine-tuning, robotic-manipulation, geometric-reward, Northwestern Polytechnical University | **Categories**: cs.AI, cs.RO | **Pages**: 11

**Authors**: Mingchao Qi; Zihao Liu; Yuanjin Li; Jie Li; Yuebo Meng; Xing Liu; Zhengxiong Liu; Panfeng Huang

**Affiliation**: Northwestern Polytechnical University; Xi'an University of Architecture and Technology

**Abstract**

> Generalizable robotic manipulation requires embodied reasoning: understanding the scene, identifying what to manipulate, where to make contact, where to place it, and how it should move. However, existing vision-language models (VLMs) either reason in the image plane or address only isolated 3D capabilities, leaving a pixel-to-space gap between reasoning and physical execution. We propose Robo3D-VLM, a 7B VLM that grounds the full chain of embodied reasoning in 3D. It perceives metric geometry by fusing pixel-aligned point maps into its visual tokens and expresses every step as 3D points. Robo3D-VLM first acquires 3D spatial understanding via supervised fine-tuning (SFT), then extends it to the full chain via reinforcement fine-tuning (RFT) with rewards computed in 3D. To support training and evaluation, we construct Robo3D-3M, a large-scale dataset for 3D embodied reasoning, and Robo3D-Bench, a benchmark verifying it directly in 3D. Robo3D-VLM achieves the best overall performance across six spatial reasoning benchmarks and on Robo3D-Bench, and reaches 88.4% and 78.2% success rates on SimplerEnv WidowX and Google Robot and 88.0% across five real-world Franka tasks without any robot-specific action training, a 38.0-point improvement over the strongest baseline. It further handles long-horizon and contact-rich tasks with high-level planners and low-level controllers.

**Key findings**

- **Finding**: 奖励在 3D 里算比在图像平面算关键得多：换成 2D 奖励后 Robo3D-P 从 72.0% 掉到 52.6%（-19.4 点）、Robo3D-T 的 RMSE 增加 3.20，而 W2P 几乎不变（75.0% 对 74.6%）。
- **Inference**: 投影正确但深度错误的预测也能拿到图像平面奖励，于是 pixel-to-space 间隙在训练中被重新引入，强化学习只是把既有偏差放大。
- **Recommendation**: 复现 3D 具身推理时应把命中、距离、轨迹三类奖励都算在相机坐标系的三维几何上，并保留像素对齐的 3D 编码分支，消融显示去掉它 Robo3D-P 会掉 30.5 点。

**Key figures**

*Framework - Overview of Robo3D-VLM. Given an RGB image, its aligned point cloud, and a task instruction, Robo3D-VLM predicts 3D points (u, v, d) in a unified format. In the SFT stage, geometry from the*

![Robo3D-VLM: Grounding Embodied Reasoning in 3D for Robotic Manipulation - framework](res/2611.38702_framework.png)

*Result - Overview of Robo3D-3M. Left: statistics of (a) SFT data, (b) RFT data, and (c) data sources. Right: pipelines for 3D spatial understanding data, 3D embodied reasoning data, and 3D trajectory*

![Robo3D-VLM: Grounding Embodied Reasoning in 3D for Robotic Manipulation - result](res/2611.38702_result.png)

**Why this ranks #16**: 它是首个把整条具身推理链都落在 3D 上、并用三维计算的奖励做强化微调的 VLM：Robo3D-Bench 上拿到 72.0% 而所有基线不超过 9.1%，真机 Franka 五个任务零样本成功率 88.0%、比最强基线高 38.0 点。

---

### 17. Ultra-DPO: Reimagining LLM Alignment as a Semi-Supervised Task

**arXiv**: [2611.39347](https://arxiv.org/abs/2611.39347) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, dpo, semi-supervised, preference-alignment, reward-proxy-bias, online-self-alignment, University of Sydney | **Categories**: cs.LG | **Pages**: 33

**Authors**: Li He; Jiaxian Guo; Yaqing Wang; Yue Yang; He Zhao; Stephen Wan; Dadong Wang; Lina Yao; Tongliang Liu

**Affiliation**: The University of Sydney; CSIRO, Data61; Google Research; Beijing Institute of Mathematical Sciences and Applications; Maincode

**Abstract**

> Direct Preference Optimization (DPO) offers a streamlined one-stage alternative to Reinforcement Learning from Human Feedback (RLHF). However, our theoretical analysis reveals a structural distinction between the two: DPO and RLHF optimize alignment on different data distributions with different supervision sources. Specifically, DPO learns from ground-truth human preferences but within the off-policy support of an offline dataset, while RLHF optimizes on the on-policy rollouts but learns from pseudo-labels produced by a reward proxy. This distinction explains how each method may fail: DPO alignment collapses when the policy drifts away from the offline dataset support, and RLHF alignment is biased due to the extrapolation error of the reward proxy on out-of-distribution rollouts. To mitigate both failure modes, we propose a semi-supervised alignment objective: ground-truth preferences anchor alignment within the dataset support, and pseudo-labels on online rollouts extend it beyond. Applying DPO's reward reparameterization to this objective yields Ultra-DPO, a one-stage algorithm that augments direct human alignment with an online self-alignment mechanism. Across multiple benchmarks, Ultra-DPO consistently outperforms DPO, RLHF, and online preference learning methods. Our implementation is available at https://github.com/heli-stand/Ultra-DPO.

**Key findings**

- **Finding**: 离线 DPO 训练时留出集偏好准确率一路上升，但相对参考策略的胜率是先升后降；低 KL 区间 DPO 胜率高于 RLHF，而 RLHF 的奖励分与胜率始终同向上升。
- **Inference**: DPO 的失败源于策略漂出离线支撑集，RLHF 的偏差源于奖励代理在分布外 rollout 上的外推误差，二者是同一枚硬币的两面。
- **Recommendation**: 训练对齐时用真值偏好锚住离线支撑、用自生成的对数比伪奖励覆盖在线 rollout，并让 beta1 强于 beta2 以加大离线项的正则强度。

**Key figures**

*Framework - Alignment paradigms compared. (a) DPO directly aligns from ground-truth human preferences but is restricted to the off-policy support of a fixed offline dataset; alignment collapses when the*

![Ultra-DPO: Reimagining LLM Alignment as a Semi-Supervised Task - framework](res/2611.39347_framework.png)

*Result - Empirical comparison of offline DPO and GRPO-based RLHF on HH-RLHF. (a) DPO’s held-out preference accuracy improves while its win rate against the reference policy peaks and then declines. (*

![Ultra-DPO: Reimagining LLM Alignment as a Semi-Supervised Task - result](res/2611.39347_result.png)

**Why this ranks #17**: 它把 DPO 与 RLHF 的差异归结为优化分布与监督来源两个轴，并给出同时利用离线人工偏好与在线伪标签的一阶段方案：HH-RLHF 上奖励模型胜率 87.83±0.76 高过 DPO 的 84.33±0.49 与 GRPO 的 81.60±1.90。

---

### 18. MemRSI: Learning Self-Improving Memory Agents via Recursive Policy-Harness Evolution

**arXiv**: [2611.36706](https://arxiv.org/abs/2611.36706) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, memory-agent, grpo, self-improvement, harness-evolution, long-term-dialogue, Meta AI | **Categories**: cs.AI, cs.CL, cs.LG | **Pages**: 28

**Authors**: Litong Liu; Tianxin Wei; Yuanchen Bei; Sikai Cheng; Xuying Ning; Zihao Li; Zhining Liu; Jiaru Zou; Haonan Wang; Zhenrui Yue; Dongqi Fu; Jianhui Sun

**Affiliation**: Meta AI; Georgia Institute of Technology; University of Illinois Urbana-Champaign; Stanford University; National University of Singapore

**Abstract**

> Effective memory management enables personalized agents to use historical interactions and adapt to evolving user needs, and recent advances in reinforcement learning (RL) have opened new opportunities for learning memory management policies. However, memory policy learning typically relies on a harness designed in advance. As the policy improves, its remaining failure modes and learning needs change, while a fixed harness continues to organize interaction, feedback, and optimization according to its original design, which can limit further improvement. To address this challenge, this paper introduces MemRSI, a framework for learning self-improving personal memory agents through recursive policy-harness evolution. MemRSI builds a multimodal Memory Environment with a structured Memory Bank, validated operations, source evidence, and outcome feedback; initializes the manager through Memory Policy Learning with SFT and State-Conditioned GRPO (SC-GRPO); and applies Recursive Policy-Harness Evolution, in which the manager diagnoses its own failures, revises the harness, and keeps a revision only when further learning improves memory utility. On three main multimodal long-term conversational memory benchmarks, MemRSI raises the average judge score by 8.6 points over the strongest controlled baseline. A policy trained only on Mem-Gallery also improves over its untrained manager in all seven unseen evaluation settings without adaptation, by up to 11.3 points. The benefits hold across 4B, 9B, and 27B memory managers and extend to diverse answer models, including proprietary LLMs such as GPT and Claude.

**Key findings**

- **Finding**: MemRSI 在 Mem-Gallery、MemEye、LoCoMo 上平均评委分 77.5，较最强基线 UniversalRAG 高 8.6 点；只在 Mem-Gallery 训练的策略在 7 个未见评测设定里全部优于未训练管理器，最多高 11.3 点。
- **Inference**: 固定 harness 给出的反馈规则在策略成熟后必然失配，让策略带着自己的失败诊断去改写脚手架，比继续加算力更能打开提升空间。
- **Recommendation**: 复现时应把 harness 拆成记忆环境、反馈信号与优化设置三块分别开放修订，并只在固定读协议下验证效用确实提升后才保留新的策略与脚手架配对。

**Key figures**

*Framework - Fixed-harness RL versus MemRSI. Left: the harness stays fixed while the policy improves. Right: MemRSI uses the manager’s successes and failures to revise the harness, continues learning, and*

![MemRSI: Learning Self-Improving Memory Agents via Recursive Policy-Harness Evolution - framework](res/2611.36706_framework.png)

*Result - Memory Environment. The manager writes one transaction per session to the Memory Bank, forming a write trajectory τj. SC-GRPO compares transactions sampled for the same session from a shared*

![MemRSI: Learning Self-Improving Memory Agents via Recursive Policy-Harness Evolution - result](res/2611.36706_result.png)

**Why this ranks #18**: 它把记忆策略学习从固定 harness 中解放出来，让管理器自己改写训练脚手架：三个多模态长对话记忆基准上平均评委分 77.5、比最强基线 UniversalRAG 高 8.6 点，只在 Mem-Gallery 上训练也能在 7 个未见设定上最多涨 11.3 点。

---

### 19. Beyond Majority Vote: Judge-Guided Test-Time Reinforcement Learning for Vision-Language Models

**arXiv**: [2611.36766](https://arxiv.org/abs/2611.36766) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, test-time-rl, vlm-judge, reward-model, lora-adapter, distribution-shift, Temple University | **Categories**: cs.CV | **Pages**: 15

**Authors**: Parsa Esmaeilkhani; Longin Jan Latecki

**Affiliation**: Temple University

**Abstract**

> Test-time reinforcement learning (RL) adapts a vision-language model (VLM) to a new distribution using only unlabeled questions, typically by rewarding the answer that most of the model's samples agree on. This works on multiple-choice questions, where the prompt lists candidate answers, but often fails on open-ended ones, where the model must produce the answer itself: a correct answer the model already samples can lose the vote to a frequent mistake, and RL then reinforces the mistake. On six ImageNet and DomainNet distribution shifts, this agreement reward lowers open-ended recognition accuracy below the unadapted model on five shifts for Qwen2.5-VL-7B and on all six for InternVL3.5-8B. We instead reward each answer by combining how often it is sampled with the score of a learned judge: a LoRA adapter on the same frozen VLM that checks each candidate against the image and question. Even without test-time RL, the source-trained judge improves answer selection over majority voting on every recognition shift and VQA benchmark for both models. As an RL reward, it beats the agreement reward on all six recognition shifts and eight VQA benchmarks, including benchmarks it never saw, by 17.4 (recognition) and 9.8 (VQA) points on average for Qwen and 15.6 and 8.2 for InternVL. A judge trained once on labeled source data is thus a more reliable reward for test-time RL than agreement, and the adapted model needs no judge at inference. Code is available at https://github.com/ParsaKhani/test_time_RL.

**Key findings**

- **Finding**: 换成评判器奖励后，识别准确率对 Qwen 平均比共识奖励高 17.4 点、对 InternVL 高 15.6 点，VQA 上分别高 9.8 与 8.2 点，并且在 4 个未进评判器训练集的 VQA 基准上依然领先。
- **Inference**: 频率奖励只反映模型自身的自信分布，评判器带来了与正确性相关的外部信号，因此能救回那些投票时被多数错误答案淹没的正确答案。
- **Recommendation**: 做无标签测试时适配时，先在有标注源数据上训一个同骨干 LoRA 评判器，把打分与投票份额加权相加当奖励，适配完成后推理阶段完全移除评判器。

**Key figures**

*Framework - A correct answer can lose the vote. Test-time RL adapts a model using only unlabeled questions: the model samples several answers to each question, a reward scores them, and the model is upd*

![Beyond Majority Vote: Judge-Guided Test-Time Reinforcement Learning for Vision-Language Models - framework](res/2611.36766_framework.png)

*Result - Overview. (A) We train a judge once on labeled source data. The base model’s answers are graded against source labels, and the judge learns to say whether a proposed answer is correct. The j*

![Beyond Majority Vote: Judge-Guided Test-Time Reinforcement Learning for Vision-Language Models - result](res/2611.36766_result.png)

**Why this ranks #19**: 它诊断出共识奖励在开放式识别上的反向失效：6 个分布偏移中 Qwen2.5-VL 有 5 个、InternVL3.5 全部 6 个的准确率低于未适配模型，ImageNet-A 上 32 次采样含正确答案的问题占比从 61.5% 掉到 36.6%。

---

### 20. One Model, Two Modes: Joint Safety Alignment for Hybrid-Thinking Vision-Language Models

**arXiv**: [2611.36933](https://arxiv.org/abs/2611.36933) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, safety-alignment, hybrid-thinking, vlm, dual-mode, trace-reward, University of Science and Technology of | **Categories**: cs.CV | **Pages**: 12

**Authors**: Chao Wang; Zijin Yang; Yuang Qi; Rui Wang; Jun Yao; Yaofei Wang; Weiming Zhang; Kejiang Chen

**Affiliation**: University of Science and Technology of China; Hefei University of Technology; Beijing Zhongguancun Academy; Zhongguancun Institute of Artificial Intelligence

**Abstract**

> Vision-language models (VLMs) now serve a wide range of multimodal tasks, which differ in how much reasoning they require. To balance performance and speed, recent hybrid-thinking VLMs let users switch a single model between a Thinking (ON) and a Non-Thinking (OFF) mode. However, this mode-switching capability reveals a new safety disparity: across three representative models, the ON mode is consistently more vulnerable, 24.7%-30.8% of harmful inputs yield conflicting safety outcomes across modes, and reasoning traces may contain harmful content even when final responses are safe. Since users can invoke either mode, ensuring the safety of hybrid-thinking VLMs requires aligning both modes, yet existing methods primarily address direct-answer or reasoning models separately. To address this gap, we formalize four criteria for aligning both modes and propose DuoAlign, the first joint safety alignment framework tailored to hybrid-thinking VLMs. DuoAlign samples paired responses from both modes, scores final answers and complete ON outputs with separate trace-aware rewards, and couples the two modes on a shared advantage scale, using OFF as an in-model reference for ON whenever OFF is safer. Evaluated on three models against seven baselines, DuoAlign achieves the highest dual-mode safety-helpfulness harmonic mean on the challenging USB-Hard benchmark, improving it by 14.5-19.2 percentage points (pp) over the base models. It further reduces the cross-mode attack success rate (ASR) gap from 14.3-21.8 to 2.8-3.8 pp while preserving reasoning and general capabilities.

**Key findings**

- **Finding**: 三个模型在 USB-Hard 上的跨模式 ASR 差从 19.7/21.8/14.3 点压到 2.8/3.8/3.1 点，最弱模式的 WMB 从 61.5/62.3/65.0 升到 81.3/81.0/79.3，而无害输入上的双模式回答率只降 4.9-7.6 点。
- **Inference**: 差距来自 ON 模式把有害请求合理化，因此奖励必须同时惩罚推理链与最终答案，而共享优势刻度让较安全的一侧能反向牵引另一侧。
- **Recommendation**: 对混合思考模型做安全对齐时按 ON/OFF 成对采样、分别给推理段与答案段打分，并在同一尺度上归一化优势；只训 ON 会让调和均值与最弱模式平衡分别掉 5.0 与 4.7 点。

**Key figures**

*Framework - Cross-mode safety inconsistency. Top: Given the same input, Qwen3.5-4B [36] correctly refuses in OFF but rationalizes the request during ON reasoning and provides a modification plan. Bottom*

![One Model, Two Modes: Joint Safety Alignment for Hybrid-Thinking Vision-Language Models - framework](res/2611.36933_framework.png)

*Result - Overview of DuoAlign. (1) Paired-Mode Rollout samples responses from both modes for each input. (2) Trace-Aware Reward scores final answers and complete ON outputs separately. (3) Mode-Coupl*

![One Model, Two Modes: Joint Safety Alignment for Hybrid-Thinking Vision-Language Models - result](res/2611.36933_result.png)

**Why this ranks #20**: 它揭示混合思考 VLM 的两种模式并不同样安全——USB-Hard 上 ON 模式 ASR 比 OFF 高 14.3-21.8 点、24.7%-30.8% 的有害输入两模式结论相反——再用双模式联合对齐把安全与有用性的调和均值提升 14.5-19.2 个百分点。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- llm_vlm axis final count: 20
- Wild-cards in this axis: 0
- Figure assets: 2026-12-01/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-01_llm_vlm_entry.md`.
