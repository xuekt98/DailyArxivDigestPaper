# Mine Arxiv Daily Digest - 2026-12-07 (LLM / VLM 与其强化学习 Axis, 18 papers)

**Generated**: 2026-12-07 23:00 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-12-04 (announced 2026-12-07 01:00 UTC)

**Batch window**: 2026-12-03T19:00:00Z .. 2026-12-04T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: llm_vlm (18 papers, base 18, cap 20)

**Directions**: llm_core (8), vlm_core (5), llm_vlm_rl (5)

**Selection**: 18 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 大语言模型与视觉语言模型的设计、推理、agent、效率与上下文工作，以及面向 LLM / VLM 的 RL 与偏好优化、奖励模型

**Wild-card**: 0 篇 —— llm_core 690 篇、vlm_core 421 篇、llm_vlm_rl 123 篇够格候选远超本轴 18 个席位，其中 llm_vlm_rl 有 16 篇 rel≥9 而只拿到 5 篇；本轴正好打满基准，没有启用任何补位名额。

本轴 18 篇正好打满基准 18，结构是 llm_core 8 篇（基准 8）、vlm_core 5 篇（基准 5）、llm_vlm_rl 5 篇（基准 5）。它明明有 40 篇 rel≥9 供给却没拿到更多，是因为它没有超过基准、富余名额轮不到它——而 duplex_speech 让出的 10 个名额全被两个顶格轴吸收了。

---

## LLM 核心（架构 / 推理 / agent / 效率 / 上下文） · `llm_core` (8 papers)

8 篇里最锋利的是把「模型怎么记东西」量出来：Lost After the First Sentence 揭示微调按文档位置而非内容存事实——首句事实召回 97%、靠后段只剩 53%，Anywhere 训练（逐 epoch 重排句序、半数样本整句遮蔽）在 4 个模型 15/16 个问题方向上超过 demasking。另一篇把「持续推理」变成可控问题：Jacobian steering 用预训练 Jacobian lens 的 25 个 token 方向在首 9 到 33 步做一次干预，362 道 OlympiadBench 上 14B 从 60.9% 升到 80.8%、8B 救援题从 9.4% 升到 70.0%，且 93% 与 96% 的长输出仍保留 Wait 类自检标记。效率侧：MSA2 让每 token 每层 KV cache 降 4 倍、FP8 稀疏注意力 TFLOP/s 达 4.48 与 8.00 倍，已全量部署于 MiniMax-M4；SiblingAttention 集成 vLLM 后端到端吞吐 +15.4%、P95 TTFT 降 27.7%。检索侧：GBR 诊断多跳 RAG 的 query-invisible bridge 失效，7255 条查询上 recall@5 全部第一且解码 token 少 3.5 倍。

### 1. Lost After the First Sentence: How Fine-Tuning Stores Facts

**arXiv**: [2612.00901](https://arxiv.org/abs/2612.00901) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, fact-recall, context-position, fine-tuning, reversal-curse, data-augmentation, Nanyang Technological University | **Categories**: cs.CL, cs.LG | **Pages**: 17

**Authors**: Zhiyun Shi; ChiChih Hsieh; Yuxuan Chen; ChengXi Song; Qingzhi Zeng

**Affiliation**: Nanyang Technological University; Shenzhen University; Independent Researcher

**Abstract**

> Fine-tuning a language model on a document stores each fact by where it sits in that document, not by what it says. Existing methods undo this within a sentence, which lifts the reversal curse there; across sentences, both the extraction curse and the reversal curse remain. Under demasking, the state of the art, a fact in a Wiki document's first sentence is recalled 97% of the time, a fact further in only 53%. Shuffling each document once in training moves recall with the facts: a fact moved to the front rises from 27% to 58%, one moved out of it falls from 95% to 60%. The later facts are not lost: shown the sentences before them, even shuffled, the model recalls 96% of them. A reversed question fails for the same reason: it starts from a later fact and asks for the name in the first sentence. Anywhere takes fixed positions away: every epoch shows each document in a new sentence order, half the samples mask whole sentences, and some show only the subject, the cue a question gives; replaying a few of the base model's own maths solutions protects its general ability. No text about the documents is generated. On four models from 3B to 8B it outscores demasking in 15 of 16 question directions, 14 significantly, and beats the numbers demasking's authors report in 14 of 16, with GSM8K and IFEval never more than 4 points below demasking. With no document in context, it answers 90-92% of reversed Biography questions on 7B and 8B models, and 94-96% on 3B and 4B models with LLM paraphrases.

**Key findings**

- **Finding**: 在 demasking 基线下，Wiki 文档首句事实的召回率为 97%，更靠后的事实只有 53%；把某条事实移到文首可从 27% 升到 58%，移出则从 95% 降到 60%。
- **Inference**: 微调把事实与其前面的句子绑在一起，所以从后文事实回问首句人名的逆序问句必然失败——模型并非忘了内容，而是按位置做索引。
- **Recommendation**: 用微调模型做知识注入时不要沿用固定文档顺序，应照搬 Anywhere 的逐 epoch 重排加整句掩码配方，并把反序问句作为必测指标。

**Key figures**

*Framework - Fine-tuning files each fact behind the sentences before it. (a) After demasking fine-tuning on a biography, the model continues the document word for word from its first sentence, yet a ques*

![Lost After the First Sentence: How Fine-Tuning Stores Facts - framework](res/2612.00901_framework.png)

**Why this ranks #1**: 它把「事实按位置而非语义被存入」变成可量化的机制问题：demasking 下首句事实召回 97%、靠后事实只有 53%，Anywhere 用逐轮重排与整句掩码把它推到 15/16 个问题方向领先 demasking、其中 14 个显著，GSM8K 与 IFEval 最多只落后 4 分。

---

### 2. A Brief Write Induces Sustained Reasoning: Jacobian Steering of Reasoning Modes

**arXiv**: [2612.02867](https://arxiv.org/abs/2612.02867) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, activation-steering, reasoning-mode, jacobian-lens, non-thinking, test-time-intervention, Rutgers University | **Categories**: cs.AI, cs.CL, cs.LG | **Pages**: 27

**Authors**: Yicun Wu; Tianyang Gu; Shuren Xia; Jorge Ortiz

**Affiliation**: Rutgers University; Independent Researcher

**Abstract**

> We show that a brief activation intervention at one transformer layer can induce sustained reasoning behavior in Qwen3 models configured for non-thinking generation. Jacobian steering fits the hidden-state difference between thinking and non-thinking modes with 25 token-associated directions from a pretrained Jacobian lens and applies the intervention during the first 9-33 decoding steps, after which the models continue to produce extended reasoning traces. On 362 OlympiadBench problems selected independently of model performance, the intervention raises accuracy from 60.9% to 80.8% on Qwen3-14B and from 58.5% to 70.1% on Qwen3-8B in pre-specified three-seed runs. On held-out rescue problems selected because non-thinking fails and thinking succeeds, it raises accuracy from 9.4% to 70.0% on Qwen3-8B (56.7% under the whole-output rule fixed before the run) and from 6.7% to 74.2% on Qwen3-14B; after 512 generated tokens, 93% and 96% of these outputs still contain at least three self-check markers such as "Wait" or "Let me check", against 1% and 3% without the intervention. A pre-specified Qwen3-8B confirmation on new problems repeats the gain (8.4% to 39.8% on non-thinking failures and 13.7% to 42.8% on recent competition problems). On Qwen3-8B, the four readable J-lens vectors, whose tokens express reasoning or self-talk, match the accuracy of the full intervention, while the other 21 contribute substantially less. The decomposition thus identifies, on Qwen3-8B, a token-labeled and causally effective part of a reasoning-mode intervention.

**Key findings**

- **Finding**: 一次只持续前 9-33 步解码的激活干预，把 Qwen3-14B 在 362 道 OlympiadBench 题上的准确率从 60.9% 提到 80.8%，Qwen3-8B 从 58.5% 提到 70.1%。
- **Inference**: 推理与非推理模式在隐空间里可被少数 token 方向近似线性分离，说明模式切换是可被外部干预的表示级现象，而不只能靠训练获得。
- **Recommendation**: 想低成本给非思考模型加推理能力，先试单层短程 steering 并逐方向消融找出真正起效的 token，而不是直接投入长链 CoT 蒸馏。

**Key figures**

*Framework - Jacobian steering. (1) The mean residual difference between thinking-on and thinking-off replies to the same prompts over*

![A Brief Write Induces Sustained Reasoning: Jacobian Steering of Reasoning Modes - framework](res/2612.02867_framework.png)

*Result - Accuracy gain of each model’s write over non-thinking*

![A Brief Write Induces Sustained Reasoning: Jacobian Steering of Reasoning Modes - result](res/2612.02867_result.png)

**Why this ranks #2**: 它证明单层激活干预就能把 Qwen3 的非思考模式推入持续推理：362 道 OlympiadBench 题上 14B 从 60.9% 升到 80.8%、8B 从 58.5% 升到 70.1%，而 25 个方向里仅 4 个可读向量就复现了全量干预的效果。

---

### 3. Solving One Problem with Another: Linear-Cost Diffusion for Long-Context Language Modeling

**arXiv**: [2612.05460](https://arxiv.org/abs/2612.05460) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, linear-attention, masked-diffusion, long-context, rwkv, diffusion-lm, Artificial Intelligence Innovation and | **Categories**: cs.AI, cs.CL | **Pages**: 14

**Authors**: Jiaquan Zhang; Yunbo Long; Pengze Li; Zihang Zeng; Xi Chen

**Affiliation**: Artificial Intelligence Innovation and Incubation Institute, Fudan University; Department of Engineering, University of Cambridge; Shanghai Innovation Institute

**Abstract**

> Long-context generation must integrate distant evidence while controlling the cost of repeated token prediction. We present LaLanD (Linear Attention Language Diffusion), which combines absorbing-mask diffusion with bidirectional RWKV-7 recurrence. Each round predicts unresolved tokens from the observed context and previously revealed answer tokens. Independently parameterized forward and reverse RWKV-7 streams are combined by a token- and feature-dependent gate. Noise-level modulation conditions the fused representation on the denoising stage. This design integrates visible evidence from both directions within each pass, while the evolving answer canvas supplies updated conditioning across rounds. LaLanD 1.3B, trained from scratch on 120B DCLM tokens, achieves lower masked-diffusion perplexity estimates on five of seven test corpora than published full-attention MDLM and DiffuMamba results at the same DCLM token budget. Its six-task zero-shot accuracy reaches 40.11%, competitive with the 7.2B RWKV-pretrained B$^3$D-RWKV and above DiffuMamba. LaLanD also leads DiffuMamba on 14 of 16 LongBench-derived tasks, including all seven reading tasks, and preserves a 64K-to-1K relative perplexity of 0.901 versus 21.720. With fixed-size recurrent states, its $K$ full-canvas denoising rounds require $O(K(H+N))$ sequence-mixing operations.

**Key findings**

- **Finding**: LaLanD 1.3B 用 120B DCLM token 从零训练，在 7 个测试语料中的 5 个上取得低于全注意力 MDLM 与 DiffuMamba 的掩码扩散困惑估计，六任务零样本准确率达 40.11%。
- **Inference**: 固定尺寸循环状态配合逐轮揭示的答案画布，让长上下文整合不再随序列长度平方增长，但每轮都必须重跑一次全画布去噪。
- **Recommendation**: 判断长上下文模型是否真能记住远处证据时，优先看 64K 到 1K 的相对困惑（0.901 对比 21.720），它比单点困惑分数更能暴露衰减。

**Key figures**

*Framework - From causal recurrence to LaLanD. Left: RWKV-7 predicts tokens causally. Middle: absorbing-state discrete diffusion (Austin et al., 2021) corrupts tokens and learns a reverse clean-token den*

![Solving One Problem with Another: Linear-Cost Diffusion for Long-Context Language Modeling - framework](res/2612.05460_framework.png)

*Result - LaLanD denoiser and full-canvas diffusion. (a) Learned sigmoid fusion combines forward and reverse RWKV-7 Time Mix streams after realigning the reverse output. Noise-level features from σ(t)*

![Solving One Problem with Another: Linear-Cost Diffusion for Long-Context Language Modeling - result](res/2612.05460_result.png)

**Why this ranks #3**: 它用双向 RWKV-7 递归替换全注意力来做扩散语言建模：LaLanD 1.3B 从零训练消耗 120B DCLM token，在 7 个测试语料中的 5 个上拿下低于全注意力 MDLM 与 DiffuMamba 的掩码扩散困惑，64K 到 1K 的相对困惑 0.901 对比全注意力的 21.720。

---

### 4. SiblingAttention: Efficient Prefill-Decode Attention Parallelism via Tensor-Vector Specialization

**arXiv**: [2612.05716](https://arxiv.org/abs/2612.05716) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, attention-kernel, prefill-decode, tensor-vector, serving-engine, hopper, University of Science and Technology of | **Categories**: cs.AR, cs.LG | **Pages**: 13

**Authors**: Jianxing Xu; Yuanbo Wen; Yihan Wang; Jun Bi; Jianuo Xin; Xiyue Yu; Zidong Du; Qi Guo

**Affiliation**: University of Science and Technology of China; State Key Lab of Processors, Institute of Computing Technology, Chinese Academy of Sciences; University of Chinese Academy of Sciences

**Abstract**

> To improve GPU utilization, modern large language model (LLM) serving systems leverage hybrid batching and chunked prefill techniques to process prefill and decode requests together. While such batching naturally enables joint processing of prefill and decode tokens in the model's token-wise layers, attention requires dedicated techniques to exploit prefill-decode parallelism. POD-Attention enables concurrent prefill-decode attention execution within the same GPU streaming multiprocessor (SM), but contention between prefill and decode attention for tensor units (Tensor Cores) causes serialization while leaving vector units (CUDA Cores) underutilized. In this paper, we propose SiblingAttention, an attention kernel that enables effective intra-SM prefill-decode parallelism via tensor-vector specialization. SiblingAttention specializes warpgroups within each persistent CTA to execute either prefill or decode attention, mapping their major computations to the tensor and vector units, respectively, thus mitigating compute unit contention. Building on this, we introduce on-chip storage optimizations that reduce the memory footprints of individual warpgroups and asymmetrically allocate the register and shared memory resources, ensuring prefill-decode attention co-residency under hardware constraints. Furthermore, we develop adaptive work-tile scheduling that allows prefill warpgroups to switch roles and atomically acquire remaining decode work tiles, alleviating workload imbalance under decode-heavy scenarios. Evaluations on Hopper GPUs show that SiblingAttention achieves up to 2.07x mean speedup in prefill-decode attention over POD-Attention across diverse hybrid batch configurations, with near-optimal parallelism efficiency. When integrated into vLLM, SiblingAttention further improves end-to-end serving throughput by up to 15.4% and reduces P95 TTFT by up to 27.7% over POD-Attention.

**Key findings**

- **Finding**: 在 Hopper GPU 上 SiblingAttention 相对 POD-Attention 的 prefill-decode 注意力平均加速最高 2.07 倍，接入 vLLM 后端到端服务吞吐最高提升 15.4%、P95 TTFT 最多降低 27.7%。
- **Inference**: 并发本身不是瓶颈，prefill 与 decode 争抢同一批张量单元才让标称并行退化，因此必须把两类工作分派到不同计算单元。
- **Recommendation**: 在 Hopper 上做混合批处理时，按 warpgroup 拆分张量与向量工作，并允许 prefill warpgroup 原子抢占剩余 decode 工作块以缓解负载不均。

**Key figures**

*Framework - Parallel speedups of POD-Attention on H20 with one 𝐶= 1024 prefill chunk with varying context length and decode batch size. A speedup of 1× indicates serial execution.*

![SiblingAttention: Efficient Prefill-Decode Attention Parallelism via Tensor-Vector Specialization - framework](res/2612.05716_framework.png)

*Result - Tensor unit utilization and effective attention throughput of POD-Attention on H20 with Llama-3-8B at- tention settings, measured separately for prefill and decode.*

![SiblingAttention: Efficient Prefill-Decode Attention Parallelism via Tensor-Vector Specialization - result](res/2612.05716_result.png)

**Why this ranks #4**: 它直击混合批处理下 prefill 与 decode 争抢 Tensor Core 造成的串行化：把 warpgroup 分别映射到张量单元与向量单元后，Hopper 上注意力平均加速最高 2.07 倍，接入 vLLM 后端到端吞吐最高提升 15.4%、P95 TTFT 最多降低 27.7%。

---

### 5. RSInfer: Re-architecting LLM Serving Engines for Fast, Safe, and Accountable Self-Improvement

**arXiv**: [2612.05815](https://arxiv.org/abs/2612.05815) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, serving-engine, recursive-self-improvement, hot-reload, gpu-kernel, tla-plus, HKUST | **Categories**: cs.AI, cs.DC | **Pages**: 32

**Authors**: Tianyuan Wu; Wei Gao; Ruibo Fan; Chaokun Chang; Hanfeng Lu; Yuechen Tao; Yinghao Yu; Wei Wang

**Affiliation**: HKUST; Alibaba Group

**Abstract**

> In agent-driven Recursive Self-Improvement (RSI), coding agents iteratively probe, rewrite, and benchmark schedulers, caches, and GPU kernels on a live LLM serving engine every few minutes. Existing engines (vLLM, SGLang, DeepInfer) bind mutable code to context-bound GPU weights, memory pools, communicators, and CUDA graphs, forcing 1-15.5 min restarts across 1-4 GPUs, while in-place patching and host dynamic updaters silently replay stale graphs, deadlock lockstep collectives, or mask bugs behind residual warm state. We present RSInfer, an LLM serving engine re-architected for fast, safe, and accountable RSI. RSInfer keeps early GPU binding on the data plane while turning state ownership, bindings, and identity into statically checked control-plane contracts. A stable, domain-agnostic microkernel decouples resident state units from stateless logic units so all serving code reloads in place in seconds (fast); typed GPU bindings (live, by-address, by-value) drive minimal rebuilds under a TLA+-checked epoch-aligned multi-rank transaction (safe); and canonical state identities pair residue-free reverts with asynchronous cold-start verification (accountable). RSInfer commits 1-GPU code and configuration edits in 1.00-2.22 s (32x-99x faster than warm vLLM/SGLang restarts) and 4-GPU graph reloads in a 5.18 s median. Across 4-12 h autonomous campaigns on three 27B-1.0T models (1-4 GPUs), it blocks 12 silent-corrupting kernels, reverts regressions with zero HBM residue, and catches a warm-masked cold-start bug. All three evolved engines outperform SGLang and prefix-cached DeepInfer, reaching 19.0%-31.8% higher output throughput on unseen 256K AgentX traces and 1.74x higher peak throughput on colocated 1.0T MoE traffic.

**Key findings**

- **Finding**: RSInfer 在 1 GPU 上提交代码与配置编辑耗时 1.00 到 2.22 秒，比 vLLM 与 SGLang 的热重启快 32 到 99 倍，4 GPU 图重载中位 5.18 秒。
- **Inference**: 把状态归属与硬件绑定显式化为可静态检查的控制面契约后，热更新才能既快又可回滚，而不必付出 1 到 4 GPU 上 1 到 15.5 分钟的重启代价。
- **Recommendation**: 想让 agent 自动优化 GPU kernel，先把无残留回滚与异步冷启动校验写进引擎契约，否则每上一个新内核都要付一次重启与脏状态调试成本。

**Key figures**

*Framework - Idealized zero-cost-update view of a 4.0 h autonomous optimization session on 4×SM100 DS4.1. Omitting update latency exposes 95 full-stack updates spanning all five engine layers, including*

![RSInfer: Re-architecting LLM Serving Engines for Fast, Safe, and Accountable Self-Improvement - framework](res/2612.05815_framework.png)

*Result - Restart cost on SGLang 0.5.23 with default CUDA graphs. (a) Single-restart latency breakdown on 1×SM100 Qwen3.8 (warm) and 4×SM100 DS4.1 (warm and cold plus kernel JIT/autotune). (b) End-to-*

![RSInfer: Re-architecting LLM Serving Engines for Fast, Safe, and Accountable Self-Improvement - result](res/2612.05815_result.png)

**Why this ranks #5**: 它把「编码 agent 每几分钟改一次线上推理引擎」变成可控操作：1 GPU 上代码与配置编辑 1.00 到 2.22 秒提交，比 vLLM/SGLang 热重启快 32 到 99 倍，4 GPU 图重载中位 5.18 秒，4 到 12 小时自主迭代中拦下 12 个静默损坏内核。

---

### 6. Multi-Hop Attention Graph Sampling for Masked Diffusion LLMs

**arXiv**: [2612.06029](https://arxiv.org/abs/2612.06029) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, masked-diffusion, parallel-decoding, attention-graph, sampler, training-free, Technion – Israel Institute of Technology | **Categories**: cs.AI, cs.CL, stat.ML | **Pages**: 36

**Authors**: Harel Mendelman; Shaked Brody; Roi Ronen; Tsachi Blau; Niv Nayman; Shai Mazor; Ronen Talmon; Shahar Tsiper; Alona Golts

**Affiliation**: Technion – Israel Institute of Technology; Amazon Web Services, AGI

**Abstract**

> Masked Diffusion LLMs can accelerate language generation through parallel decoding, but unmasking incompatible token combinations can degrade quality. Recent attention-based dependency-aware samplers construct a graph where the masked positions are nodes and the edges correspond to direct attention map weights. Though achieving impressive acceleration, these consider only direct or single-hop relations in the graph, disregarding multi-hop connectivity. We introduce GRID -- Graph Resistance Independent Decoding -- a training-free sampler that replaces the direct-edge coupling score with effective resistance, a parameter-free connectivity measure that aggregates both direct and indirect routes between masked positions. To analyze how samplers perform on complex multi-hop graph structures, we introduce Dep-Bench, a controlled benchmark with five datasets spanning four graph structures and known dependencies at varying depths. On Dep-Bench, GRID's advantage over direct-edge methods grows consistently with depth. On ParallelBench, a public benchmark focused on parallel decoding, GRID achieves up to 2x decoding-step speedup over the fastest competing sampler, for a given quality threshold of 95% of the category-level top-1 score. Finally, across 16 leading model and LLM reasoning benchmark combinations, GRID achieves 3-10x speedup over top-1 decoding and 7-11% improvement over the fastest competing sampler, at comparable accuracy. The combined results validate that multi-hop connectivity is a valuable and underutilized signal for dependency-aware parallel decoding.

**Key findings**

- **Finding**: 在 16 个模型与推理基准组合上，GRID 相对 top-1 解码加速 3 到 10 倍，相对最快的竞争采样器再提升 7% 到 11%，且准确率保持相当。
- **Inference**: 注意力图中的多跳路径才是不兼容 token 同时解掩的真正风险来源，只用直接边耦合分数会把间接依赖误判为可并行。
- **Recommendation**: 做掩码扩散并行解码时改用有效电阻类连通性指标，并先在依赖深度不同的 Dep-Bench（五个数据集、四种图结构）上测深度敏感的加速比。

**Key figures**

*Framework - GRID – intuition and results highlights. In the sentence above: the baker and cake nodes have a low direct-attention coupling score, as shown in (a), but looking at the dependency graph reve*

![Multi-Hop Attention Graph Sampling for Masked Diffusion LLMs - framework](res/2612.06029_framework.png)

*Result - HumanEval with LLaDA- 8B-Instruct. Shaded bands denote ±SEM across diagnostic states.*

![Multi-Hop Attention Graph Sampling for Masked Diffusion LLMs - result](res/2612.06029_result.png)

**Why this ranks #6**: 它指出并行解码的依赖图只看直接边会漏掉多跳连接：改用有效电阻做耦合评分后，在 16 个模型与推理基准组合上相对 top-1 解码取得 3 到 10 倍加速、相对最快竞争采样器再高 7% 到 11%，而精度相当。

---

### 7. Reranking Misses the Bridge: Diagnosing Multi-Hop RAG Failures with Grounded-Bridge Reranking

**arXiv**: [2612.06892](https://arxiv.org/abs/2612.06892) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, multi-hop-rag, reranker, bridge-entity, training-free, retrieval, Raondata | **Categories**: cs.AI, cs.CL, cs.IR | **Pages**: 14

**Authors**: Jeewoo Yoon; Seong Choi; Jinyoung Han

**Affiliation**: Raondata; Sungkyunkwan University

**Abstract**

> Retrieval-augmented generation (RAG) has become the standard recipe for knowledge-intensive question answering, and its hardest setting is multi-hop QA, where evidence must be chained across passages. However, the reranker that selects which retrieved passages reach the reader often fails in this setting: standard cross-encoders and listwise LLM rerankers are unstable or even harmful on multi-hop queries. We trace this failure to the query-invisible bridge: a later-hop gold passage is relevant to an intermediate bridge entity rather than to the query surface, so relevance-based rerankers demote or drop gold that is already in the candidate pool; we confirm this diagnosis causally with an oracle bridge-injection probe. To address this issue, we propose Grounded-Bridge Reranking (GBR), a training-free reranker that (i) recovers the bridge entity through a citation-backed reasoning chain in a single LLM call, and (ii) grounds the recovered bridge against the corpus through a named-entity index with a global-frequency gate, promoting the query-invisible gold into the top-5 with no extra LLM call and no graph. Extensive experiments with four retrievers on six benchmarks, covering 7,255 multi-hop, single-hop, and news-domain queries, demonstrate that GBR ranks first on recall@5 in every evaluated retriever x benchmark cell (by up to 15 points over no reranking, with the gain significant on every multi-hop cell) and is never significantly worse than any baseline on F1, while decoding 3.5x fewer tokens than listwise reranking.

**Key findings**

- **Finding**: 在 4 个检索器与 6 个基准共 7,255 条查询上，GBR 在每个单元的 recall@5 都排名第一，比不做重排最高提升 15 个点，且解码 token 比 listwise 重排少 3.5 倍。
- **Inference**: 后跳金标准被相关度重排器降权，是因为它与中间桥接实体相关而非与查询表面相关，相关度排序与多跳检索需求天然冲突。
- **Recommendation**: 评估重排器时单独统计查询词重叠低的金标准样本排名，并按一次 LLM 调用恢复桥接实体再接实体索引接地的思路改造流水线。

**Key figures**

*Framework - GBR overview: a single-call Grounded Bridge stage plus an LLM-free entity-grounding stage; training-free and retriever-orthogonal. The figure shows five of the ten entity types of §4.*

![Reranking Misses the Bridge: Diagnosing Multi-Hop RAG Failures with Grounded-Bridge Reranking - framework](res/2612.06892_framework.png)

*Result - The query-invisible bridge and its remedy. (a) Low query-overlap gold is ranked deeper in the pool, across the three Wikipedia benchmarks and, more strongly, MultiHop- RAG (MHRAG). (b) The g*

![Reranking Misses the Bridge: Diagnosing Multi-Hop RAG Failures with Grounded-Bridge Reranking - result](res/2612.06892_result.png)

**Why this ranks #7**: 它把多跳 RAG 的失败归因到 query-invisible bridge：跨 4 个检索器、6 个基准、7,255 条查询，GBR 在每个检索器乘基准单元的 recall@5 上都排第一，比不做重排最高高 15 个点，且比 listwise 重排少解码 3.5 倍 token。

---

### 8. MiniMax Sparse Attention 2: Hardware-Efficient Long-Context Modeling at Frontier Scale

**arXiv**: [2612.07395](https://arxiv.org/abs/2612.07395) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, sparse-attention, long-context, hardware-co-design, kv-cache, moe, MiniMax | **Categories**: cs.AI, cs.CL, cs.LG | **Pages**: 52

**Authors**: Xunhao Lai; Vito Zhang; Yufeng Yang; Weiqi Xu; Xiaoyu He; Xiaolong Li; Yanxi Wu; Haichao Zhu; Qingliang Zhang; Da Chen; Zihang Ma; Xingyi Han

**Affiliation**: MiniMax; Peking University; Zhejiang University; Tsinghua University; Hangzhou Dianzi University

**Abstract**

> Sparse attention bounds the number of tokens each query attends to, yet reducing theoretical FLOPs does not automatically translate into end-to-end speedups. On modern GPUs, realized efficiency is governed by matrix-units arithmetic intensity, special-function hardware throughput, and the orchestration of computation, communication, and memory access. We present MiniMax Sparse Attention 2 (MSA2), which is co-designed with these hardware constraints. The Main Branch introduces a shared-KV MQA with expanded query heads and larger head dimensions, which elevates arithmetic intensity, amortizes softmax exponential costs, and enables fine-grained block selection. The Index Branch scores blocks by a simple maximum over multi-head logits using only low-precision matrix multiplications and max reductions, and compresses its keys with a learned softmax pooling. A 2-layer lookahead further feeds each indexer from earlier hidden states, moving index scoring and KV loading off the critical path and enabling full KV-cache offloading during decoding. On the systems side, we develop highly efficient kernels for sparse attention, Top-k selection, and the KL loss that achieve high hardware utilization. For training, our context-parallel system, MagiSparse, balances causal workloads and overlaps mask-aware, hierarchical KV communication with computation at low compute-unit cost. Deployed in every attention layer of MiniMax-M4, MSA2 reduces the per-token, per-layer KV cache by 4 times over MiniMax-M3 and achieves 4.48 times and 8.00 times the sparse attention TFLOP/s of MSA in FP8 prefill and decoding.

**Key findings**

- **Finding**: MSA2 部署于 MiniMax-M4 的每一个注意力层，每 token 每层 KV cache 相对 MiniMax-M3 缩小 4 倍，FP8 prefill 与解码的稀疏注意力 TFLOP/s 分别达到 MSA 的 4.48 倍与 8.00 倍。
- **Inference**: 稀疏注意力的收益不取决于理论 FLOPs，而取决于矩阵单元算术强度与特殊函数吞吐，所以索引分支必须只走低精度矩阵乘与最大归约。
- **Recommendation**: 评测稀疏注意力方案时同时看每 token 每层 KV cache 与实测 TFLOP/s，并用 2 层前瞻把索引打分与 KV 载入移出解码关键路径。

**Key figures**

*Framework - Overview of MSA2. Left: 2-layer lookahead, where the Index Branch of layer 𝑛reads the pre-MoE hidden states 𝑋′*

![MiniMax Sparse Attention 2: Hardware-Efficient Long-Context Modeling at Frontier Scale - framework](res/2612.07395_framework.png)

**Why this ranks #8**: 它把稀疏注意力的系统成本算到底：MSA2 用共享 KV 的 MQA 加多头最大池化索引分支，在 MiniMax-M4 每个注意力层部署后，每 token 每层 KV cache 相对 MiniMax-M3 缩小 4 倍，FP8 prefill 与解码的稀疏注意力 TFLOP/s 分别达到 MSA 的 4.48 倍与 8.00 倍。

---

## VLM 核心（多模态架构 / 理解 / 视频 / GUI agent） · `vlm_core` (5 papers)

5 篇把「模型到底看见了什么」做成可测量的。文档与图表：DocGallery 用程序生成 120 份 7655×6106 像素富文档与 932 道多跳题，18 个前沿模型准确率 40.2% 到 88.7%，十跳以上没有模型超过 81%。主动感知：Rethinking Active Perception 证明预训练 VLM 本就会探索，17 个任务 2420 个问题上与 oracle 视图只差 0.7 与 2.5 个点，真机移动机械臂 160 问答中 66.9% 对初始视图 24.4%。生成器当视觉求解器：只调制冻结图像生成器的层特征输出、配合测试时单个视觉示例对，六个生成器在 Generalist Vision Bench 上平均分从 20% 升到 55%、测试从 23% 升到 57%。定位与场景图：FoveaFocus 用纯坐标驱动的注视式重采样免微调即在 ScreenSpot-Pro 最多提升 18.47 分；免训练开放词表场景图 PSG 上 SGDet 达 27.8 R@100。

### 9. DocGallery: Diagnosing Multi-Hop Visual Reasoning in Rich Documents

**arXiv**: [2612.01118](https://arxiv.org/abs/2612.01118) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, benchmark, multi-hop-reasoning, rich-documents, evaluation, high-resolution, School of Artificial Intelligence | **Categories**: cs.CV | **Pages**: 103

**Authors**: Zhiheng Li; Zongyi Li; Hengrui Zhang; Ziyu Su; Jun Lan; Beibei Zhang; Yansi Li; Linhan Cao; Zhiyin Yu; Jiaxian Chen; Jianing Zhang; Haobo Lin

**Affiliation**: School of Artificial Intelligence, University of Chinese Academy of Sciences; Ant Group; Institute of Automation, Chinese Academy of Sciences; JLU; NWPU

**Abstract**

> Multimodal models now obtain near-saturated scores on established document and chart benchmarks, which leaves little room to distinguish frontier systems or to identify where they still fail. We introduce DocGallery, a benchmark for multi-hop visual reasoning in rich documents. It comprises 120 documents rendered from agent-written source code, spanning maps, handwritten records, engineering drawings, and dense tables at a mean resolution of 7,655$\times$6,106 pixels, and 932 questions that each require composing evidence from several regions of a page. Reference answers are computed by programs, and each question comes with its evidence regions and intermediate results. Across 18 frontier models, accuracy ranges from 40.2% to 88.7%. Accuracy declines with the length of the evidence chain, by 9 to 42 points between questions with at most three hops and those with ten or more. The more accurate models also reason more efficiently: the four most accurate models produce 638 to 1,883 output tokens per question on average, whereas three of the five lowest-scoring models produce over 18,000 and exhaust their budget on more than half of the questions. On all questions, tool access removes about a fifth of the errors of Claude Fable 5.2, GPT-6.1 Sol, and Claude Opus 5.5. DocGallery thus leaves clear headroom: no model exceeds 81% on questions with ten or more hops, and fourteen of the 18 models trail the leading model by 14 to 48 points.

**Key findings**

- **Finding**: DocGallery 含 120 份文档与 932 道多跳问题，平均分辨率 7,655 乘 6,106 像素，18 个前沿模型的准确率落在 40.2% 到 88.7% 之间。
- **Inference**: 准确率随证据链拉长下滑 9 到 42 个点，而最准的四个模型每题只输出 638 到 1,883 个 token，最差的五个里有三个输出超过 18,000 个 token 并在半数以上问题上耗尽预算。
- **Recommendation**: 评测文档多跳推理时改用 DocGallery 而非已饱和的旧基准，按跳数分层看结果，并同时记录输出 token 数与预算耗尽率。

**Key figures**

*Framework - DocGallery at a glance. Example documents from the ten domains; the wheel lists the document types of each domain. The two central panels show documents from architecture and engineering and*

![DocGallery: Diagnosing Multi-Hop Visual Reasoning in Rich Documents - framework](res/2612.01118_framework.png)

*Result - From a fact ledger to a document image. Left: the structure of a document. Right: construction steps and final renders of (A) handwritten entries (DG004), (B) a geologic map (DG014), (C) ins*

![DocGallery: Diagnosing Multi-Hop Visual Reasoning in Rich Documents - result](res/2612.01118_result.png)

**Why this ranks #9**: 它给出文档理解基准的剩余空间：120 份程序渲染文档、平均 7,655 乘 6,106 像素，932 道多跳问题让 18 个前沿模型的准确率从 40.2% 拉到 88.7%，而在十跳以上的问题上没有模型超过 81%。

---

### 10. Rethinking Active Perception with Passive VLMs

**arXiv**: [2612.03306](https://arxiv.org/abs/2612.03306) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, active-perception, passive-vlm, exploration, evidence-seeking, embodied, POSTECH | **Categories**: cs.AI, cs.CV, cs.RO | **Pages**: 47

**Authors**: Sangoh Lee; Sangwoo Mo; Wook-Shin Han

**Affiliation**: POSTECH, GSAI; POSTECH, IME

**Abstract**

> Vision-language models (VLMs) excel at interpreting what they see, but the evidence a question needs is often out of view, e.g., inside a closed container or behind an occluding object. Active perception acquires such missing evidence, yet choosing an informative action requires anticipating a view not yet seen. This choice often comes from an exploration strategy developed separately from the model that interprets observations. We show that pretrained VLMs already know how to explore, and identify the conditions under which this capability approaches oracle-view accuracy. One frozen VLM selects camera and interaction commands and decides when to answer, without additional active perception training or an external exploration strategy. We elicit this capability by having the model state the evidence it needs, predict what an action will reveal, and review the resulting observation before choosing its next action. Across 17 tasks and 2,420 ESI-Bench questions, Qwen3.8-27B and Muse Glimmer-30B reach 72.8% and 68.3% average task accuracy, within 0.7 and 2.5 points of their oracle-view accuracies, and on held-out scenes Qwen exceeds the strongest of five exploration baselines by 11.2 points with fewer actions. This elicitation helps when the model reasons over it, raising Qwen's accuracy over the benchmark's original setup by 5.9 points with reasoning but only 0.5 points without it. Most remaining errors come from answering incorrectly despite sufficient evidence or stopping before acquiring it, not from running out of actions. On a physical mobile manipulator, Qwen answers 66.9% of 160 questions across eight tasks, against 24.4% from the initial view and 71.9% from oracle views captured by a human operator.

**Key findings**

- **Finding**: 在 17 个任务、2,420 道 ESI-Bench 题目上，冻结的 Qwen3.8-27B 平均任务准确率 72.8%、距 oracle 视角仅 0.7 个点，真机移动机械臂上答对 160 题中的 66.9%。
- **Inference**: 让模型先说出需要的证据、预测动作将看到什么、再复查观测，就能把选动作与解释观测合并，因而不再需要独立的探索策略模块。
- **Recommendation**: 做主动感知任务先尝试零训练的证据-预测-复查提示法，同时分开统计「证据够却答错」与「没拿到证据就停」两类错误占比。

**Key figures**

*Framework - Passive VLMs already know how to explore. A common prior design separates a VLM that interprets observations from an action module that plans, learns, or ranks observation choices. Our pretr*

![Rethinking Active Perception with Passive VLMs - framework](res/2612.03306_framework.png)

*Result - A frozen VLM approaches its oracle-view accuracy. Frozen Qwen3.8-27B on 2,420 ESI-Bench questions, without ad- ditional active perception training. Full-thinking task accuracies compare benc*

![Rethinking Active Perception with Passive VLMs - result](res/2612.03306_result.png)

**Why this ranks #10**: 它证明主动感知不必另训策略：单个冻结 VLM 自选相机与交互命令，17 个任务、2,420 道 ESI-Bench 上 Qwen3.8-27B 平均任务准确率 72.8%、距 oracle 视角仅 0.7 个点，真机移动机械臂上答对 160 题中的 66.9%。

---

### 11. Probing Pretrained Image Generators for Universal Vision Tasks

**arXiv**: [2612.04585](https://arxiv.org/abs/2612.04585) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, probing, test-time-adaptation, image-generator, few-shot, feature-modulation, Stanford | **Categories**: cs.CV | **Pages**: 13

**Authors**: Tiange Xiang; Kristine Lu; Ehsan Adeli; Li Fei-Fei

**Affiliation**: Stanford; MIT

**Abstract**

> Modern image generators are trained to follow text instructions, yet text alone struggles on vision tasks that demand exact pixel layouts and output formats. We hypothesize that such large-scale pretraining already gives these models broad visual knowledge, and that all we need is a better method to bring it out. In this research, we find that a good probing method can be as simple as modulating layer feature outputs while keeping all pretrained weights frozen. With guidance from even a single visual demonstration pair at test time, pretrained generators can be steered toward the desired output distribution. We create Generalist Vision Bench, collecting thirteen established vision tasks scored from 0\% (copying the input) to 100\% (ground truth). Our experiments show that with only 16 randomly chosen demonstration pairs, the average performance of six pretrained generators rises from 20\% to 55\% on validation and from 23\% to 57\% on test (17,511 queries). This simple probe also reveals interesting properties, including shared task structure and the ability to predict heavy fine-tuning rankings. Its potential is further validated on additional official vision benchmarks and more challenging tasks within and beyond vision tasks.

**Key findings**

- **Finding**: 只用 16 对随机演示、冻结全部预训练权重并拟合逐通道调制参数，六个预训练生成器的平均表现在验证集从 20% 升到 55%、测试集从 23% 升到 57%。
- **Inference**: 生成器内部已经编码了这些视觉任务所需的知识，缺的只是把对应方向的特征拉出来的读取方式，因此无需任何参数规模的训练。
- **Recommendation**: 需要分割、深度这类精确输出的视觉任务时，先试冻结生成器加少量演示拟合调制参数，再用官方视觉基准复核，避免直接重训扩散模型。

**Key figures**

*Framework - Probing a frozen image generator with paired visual demonstrations to approach universal vision tasks. In this exam- ple, with language instructions alone, native editing misinterprets the i*

![Probing Pretrained Image Generators for Universal Vision Tasks - framework](res/2612.04585_framework.png)

**Why this ranks #11**: 它证明预训练图像生成器已有通用视觉知识、只差一个提取手段：冻结全部权重、只拟合逐通道调制参数，16 对随机演示就把六个生成器的平均分从 20% 提到 55%（验证集）、从 23% 提到 57%（测试集，共 17,511 次查询）。

---

### 12. FoveaFocus: Foveated Width-and-Depth Visual Test-Time Scaling for GUI Grounding

**arXiv**: [2612.05094](https://arxiv.org/abs/2612.05094) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, gui-grounding, test-time-scaling, foveation, training-free, screen-spot-pro, Peking University | **Categories**: cs.AI, cs.CV | **Pages**: 14

**Authors**: Zihang Li; Kean Shi; Baobao Chang

**Affiliation**: Peking University

**Abstract**

> GUI grounding translates natural-language instructions into precise screen coordinates for visual GUI agents. On high-resolution professional interfaces, however, single-pass predictions suffer from region-level ambiguity and fine-grained click imprecision, whereas naive local crop-and-zoom often cuts off distant labels or headers needed to disambiguate candidates. We propose FoveaFocus, a training-free visual test-time scaling framework that unifies parallel width exploration and adaptive depth refinement via coordinate-driven foveated resampling. Using only predicted coordinates from a frozen model, FoveaFocus explores search width by clustering sampled full-screen clicks into candidate regions, bridges global and local views via a per-cluster density warp that magnifies nearby rows and columns while preserving full-screen context, and regulates refinement depth via local verification and a consistency gate. Across four frozen open-weight (7B-32B) and proprietary API backbones, FoveaFocus consistently improves grounding without fine-tuning, boosting accuracy by up to 18.47 points on ScreenSpot-Pro (reaching 76.79% on Qwen3-VL-32B-Instruct and 72.55% on non-reasoning GPT-6 Luna) and up to 7.06 points on OSWorld-G (reaching 84.51% and 87.65%). Code is available at https://github.com/idd-d/FoveaFocus

**Key findings**

- **Finding**: 在 ScreenSpot-Pro 上 FoveaFocus 最高提升 18.47 个点，Qwen3-VL-32B-Instruct 达 76.79%、非推理版 GPT-6 Luna 达 72.55%；OSWorld-G 上最高提升 7.06 个点，达到 84.51% 与 87.65%。
- **Inference**: 直接裁剪放大虽提升局部精度却会切掉用于消歧的远处标签与表头，所以局部视图必须保留全屏上下文，这也是用密度形变而非纯裁剪的理由。
- **Recommendation**: 做高精度 GUI 定位时用多次全屏采样聚类候选区域，再用密度形变放大邻近行列并保留全屏上下文，比单纯的 crop-and-zoom 更稳。

**Key figures**

*Framework - Diagnostic analysis of full-screen predictions on ScreenSpot-Pro. Evaluated with Qwen3-VL-8B- Instruct across 24 draws per task: (a) Pass@k coverage rises steadily with additional draws, mot*

![FoveaFocus: Foveated Width-and-Depth Visual Test-Time Scaling for GUI Grounding - framework](res/2612.05094_framework.png)

*Result - Finding the video-track zoom handle in Premiere Pro. Local crop-and-zoom cuts off the left- edge track headers needed to identify which right-edge handle belongs to the video track, whereas*

![FoveaFocus: Foveated Width-and-Depth Visual Test-Time Scaling for GUI Grounding - result](res/2612.05094_result.png)

**Why this ranks #12**: 它是无训练的 GUI grounding 测试时扩展：仅靠冻结模型预测的坐标做广度聚类、逐簇密度形变与局部校验，ScreenSpot-Pro 上最高提升 18.47 个点、Qwen3-VL-32B 达 76.79%，OSWorld-G 上最高提升 7.06 个点。

---

### 13. Geometry-Guided Relational Reasoning for Open-Vocabulary Scene Graph Generation

**arXiv**: [2612.07312](https://arxiv.org/abs/2612.07312) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, scene-graph, open-vocabulary, training-free, set-of-mark, answer-set-programming, HafenCity University Hamburg | **Categories**: cs.CV | **Pages**: 23

**Authors**: Lukas Arzoumanidis; Jannik Matijevic; Youness Dehbi

**Affiliation**: HafenCity University Hamburg, Computational Methods Lab

**Abstract**

> Scene graph generation (SGG), the task of representing an image as a graph of objects and their pairwise relationships, is dominated by models that are trained or fine-tuned on task-specific annotations. Such models generalize poorly beyond the vocabulary and the conventions of their training data, which limits their use in new domains. We present an approach for open-vocabulary SGG that needs no task specific training. It combines frozen foundation models with explicit geometry-guided relational reasoning and logical derivation. A multimodal large language model (MLLM) first identifies visible thing and stuff categories, which a vision foundation model segments and deterministic rules canonicalize into disjoint scene nodes. To guide single-pass relational inference, the approach pairs Set-of-Mark prompting with image-plane geometry, suggesting pairs from pixel-level contact and size-relative gaps. Finally, deterministic graph assembly retains one predicate per ordered pair and applies answer set programming for symmetry closure. We evaluate on the full PSG test split in both PredCls and SGDet using open-weight and commercial MLLMs, and on a VG150 subset in SGDet with open-weight MLLMs. With GPT-6.1 Sol, we achieve 27.8 R@100 and 26.0 mR@100 in SGDet on PSG. This exceeds the best previous training-free results by 12.1 and 8.6 points and establishes a new state of the art for approaches that require no task-specific training, while even outperforming two recent approaches that fine-tune MLLMs on scene graphs.

**Key findings**

- **Finding**: 用 GPT-6.1 Sol 在 PSG 测试集 SGDet 上达到 27.8 R@100 与 26.0 mR@100，比此前最好的免训练方法分别高 12.1 与 8.6 个点。
- **Inference**: 让 MLLM 负责命名可见类别、视觉基础模型负责分割、确定性规则负责规范化与几何提示，关系推断就不必依赖昂贵的场景图标注微调。
- **Recommendation**: 需要开放词表场景图时优先试命名-分割-几何提示-答案集程序对称闭包这条免训练链路，再决定是否值得投入标注微调。

**Key figures**

*Framework - Example of a simplified grounded scene graph, with regions from our approach (see Fig. S10 for the complete output). Numbers link each node to its region, and only the grounding shows which*

![Geometry-Guided Relational Reasoning for Open-Vocabulary Scene Graph Generation - framework](res/2612.07312_framework.png)

*Result - The proposed approach. Blue marks neural predictions, grey explicit operations, orange logical derivation, and teal the inputs and the output. In the closed-vocabulary benchmark settings, an*

![Geometry-Guided Relational Reasoning for Open-Vocabulary Scene Graph Generation - result](res/2612.07312_result.png)

**Why this ranks #13**: 它用冻结基础模型加显式几何规则替代场景图微调：GPT-6.1 Sol 在 PSG 的 SGDet 上取得 27.8 R@100 与 26.0 mR@100，比此前最好的免训练方法高 12.1 与 8.6 个点，甚至超过两种微调 MLLM 的方案。

---

## LLM / VLM 的 RL 与偏好优化 · `llm_vlm_rl` (5 papers)

5 篇都在修 RL 训练里的某个具体故障。评委失效：CrossExam 用 5713 个四元组评测 15 个多模态 LLM 评委，判错率 37% 到 84%——关键在于「隐藏态的线性读出比评委自己的判断高 6 到 41 个点」，修复后 6 个评委提升 5.5 到 29.1 个点，而 RL 去偏完全无效、复读自身状态才有效。rollout 分配：CARAT 按 token 而不是按条数给 GRPO 计价，较 GRPO 提升 5.0 到 6.1 分、较 VIGOR 与 DUET 提升 1.6 到 2.1 分，并以 2.4 到 3.0 倍速度达到同等精度。监督位置：DoubtMem 把记忆 agent 的 RL 奖励从最终 QA 结果下移到每次记忆操作，HaluMem 上 QA 准确率 68.00%、幻觉率 11.83%。自举：MinRSI 去掉外部脚手架，用二元答案校验加 rank-32 LoRA 加 Dr. GRPO 从基座自举，22 代后与 ScafRSI 持平却只用约十分之一加速器小时。

### 14. Seen but Overruled: Why Multimodal LLM Judges Miss Visual Errors and What Repairs Them

**arXiv**: [2612.03224](https://arxiv.org/abs/2612.03224) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, cross-exam-benchmark, judge-internals, linear-probe, reward-model-audit, abstention, Paul G. Allen School of Computer Science | **Categories**: cs.CL, cs.CV, cs.LG | **Pages**: 52

**Authors**: Shuyang Hou; Xuan Qi; Ting Ye; Simon Shaolei Du

**Affiliation**: Paul G. Allen School of Computer Science & Engineering, University of Washington; Department of Biostatistics, University of Washington

**Abstract**

> Multimodal LLM judges score model outputs and supply training rewards, yet they often reward fluent responses that contradict the image. Is such a judge blind to the contradiction, or does it see it and rule against it anyway? We answer in three steps. Measure: CrossExam, 5,713 quadruples, crosses two paired images with two responses, each true of exactly one image, so that a correct verdict must follow the image and a judge's scores split into visual evidence and a preference for one response; eleven open judges and four closed judges behind APIs each misjudge 37-84% of the quadruples, and in most of these the evidence has the right sign but a preference matches or outweighs it. Explain: in every open judge a linear read-out of the hidden state ranks the quadruples correctly more often than the judge's own verdict, by 6 to 41 points, and activation patching traces the image to the verdict: the claim tokens read it at mid-depth, ten attention heads carry it on, and late MLPs write it into the score together with the response preference that outweighs it. Repair: under one pointwise protocol, making the judge look harder, amplifying this route and reinforcement-learning debiasing do not repair it; re-reading its own state does. Fused with the score, a read-out fitted on the benchmark's counterfactual labels improves all six judges tested by 5.5 to 29.1 points (4.3 to 27.1 when ties are not counted as errors) and transfers to natural errors, and the same signal supports abstention with a risk guarantee in distribution.

**Key findings**

- **Finding**: 5,713 个反事实四元组上，11 个开源判官与 4 个闭源判官误判率为 37-84%，且 49-80% 的失败里响应偏好 |B| 直接压过视觉证据 C。
- **Inference**: 判官并非看不见矛盾，而是判决没用上自己状态里已经解码出的证据，所以强化学习去偏根本提不动证据项。
- **Recommendation**: 评测多模态奖励模型前先做图像与响应的反事实交叉测试，并直接读出隐藏状态，而不是只信最终分数。

**Key figures**

*Framework - Seen but overruled. A CrossExam quadruple: two paired images (rows) and two responses that differ only in the claim (columns), each true of one image. Measure: one of the judge, LLaVA-OneVis*

![Seen but Overruled: Why Multimodal LLM Judges Miss Visual Errors and What Repairs Them - framework](res/2612.03224_framework.png)

*Result - The judge’s state holds a better verdict than the one it gives. (a) AUROC on test of a linear read-out of consistency in Qwen2.5-VL-7B, by position and layer. The ring marks the site that cr*

![Seen but Overruled: Why Multimodal LLM Judges Miss Visual Errors and What Repairs Them - result](res/2612.03224_result.png)

**Why this ranks #14**: 它把多模态判官当作奖励模型来审：CrossExam 用 5,713 个反事实四元组测出 11 个开源与 4 个闭源判官误判率高达 37-84%，并证明多数错误是看见了却被响应偏好压过——线性读出比判官自己的判决高 6 到 41 个百分点，融合读出后 6 个判官全部提升 5.5 到 29.1 个百分点。

---

### 15. VAI-1.3: Sovereign Vietnamese LLMs through Frontier-Scale Post-Training

**arXiv**: [2612.05507](https://arxiv.org/abs/2612.05507) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, vietnamese-llm, continual-pretraining, rlvr, grpo-alignment, on-policy-distillation, Viettel AI | **Categories**: cs.AI, cs.CL | **Pages**: 45

**Authors**: Manh Quy Nguyen; Ngoc Dung Nguyen; Dinh Hoan Trinh; Manh Quan Tran; Hoang Hung Nguyen; Xuan Duy Ta; Quang Huy Phung; Hoang Hiep Lai; Minh Duc Truong; Ngoc Mai Thieu; Ha Dinh; Duy Tung Doan

**Affiliation**: Viettel AI, Viettel Group; NVIDIA

**Abstract**

> Developing sovereign large language models for low-resource languages requires strengthening language-specific knowledge without eroding the reasoning, coding, multilingual, and agentic abilities of frontier-scale pretrained models. We present VAI-1.3, a sovereign Vietnamese LLM built from the pretrained Nemotron 3 Super 120B-A12B Base model. Rather than adapting an already aligned model, VAI-1.3 rebuilds an end-to-end adaptation and post-training pipeline: continual pretraining (CPT), two-stage supervised fine-tuning (SFT-8K and SFT-128K), multi-environment reinforcement learning with verifiable rewards (RLVR), and on-policy distillation (OPD) with GRPO-based alignment, drawing on a Vietnamese data ecosystem providing more than 80B Vietnamese token exposures across the training stages. CPT builds Vietnamese knowledge while limiting catastrophic forgetting; SFT develops instruction following, long-context, and tool-use skills; RLVR improves reasoning and task completion; and OPD transfers behaviors from stronger teachers while aligning the model to Vietnamese deployment. We subsequently recalibrate the multi-token prediction head to speed up speculative decoding. Compared with the Nemotron 3 Super instruction-tuned model, VAI-1.3 improves VMLU from 76.56 to 85.47 and Vi-Safety from 81.54 to 97.99 while retaining strong general performance, including 93.33 on AIME and 78.00 on Tau2-Airline. On our Vietnamese Legal Harness Benchmark, the final checkpoint reaches 88.78 document recall, beating the larger DeepSeek-V4-Flash (87.19) and the RLVR checkpoint (80.15), while the RLVR checkpoint achieves the best Combined F1 (66.25). These results show a practical path to frontier-scale sovereign LLMs through capability-preserving language adaptation.

**Key findings**

- **Finding**: 全流程累计超过 80B 越南语 token 曝光，CPT 阶段单独约占 60 billion；相对 Nemotron 3 Super 指令模型，VMLU 从 76.56 升到 85.47、Vi-Safety 从 81.54 升到 97.99，AIME 保持 93.33、Tau2-Airline 78.00。
- **Inference**: 从预训练底座重建后训练而不是在已对齐模型上继续微调，才是同时保住推理能力与提升本土语言能力的可行路径。
- **Recommendation**: 低资源语言后训练可照此排布：先 CPT 建立语言底座，SFT-128K 用 85% 回放稳住通用能力，再上多环境 RLVR 与带 GRPO 对齐的蒸馏。

**Key figures**

*Framework - VAI-1.3 achieves the strongest Vietnamese performance among open-weight models of comparable scale, leading on both Vietnamese knowledge (VMLU, 85.5) and Vietnamese safety alignment (Vi-Safe*

![VAI-1.3: Sovereign Vietnamese LLMs through Frontier-Scale Post-Training - framework](res/2612.05507_framework.png)

*Result - Training Pipeline of VAI-1.3*

![VAI-1.3: Sovereign Vietnamese LLMs through Frontier-Scale Post-Training - result](res/2612.05507_result.png)

**Why this ranks #15**: 它给出低资源语言主权模型的一条可复制后训练路线：从 Nemotron 3 Super 120B-A12B Base 出发，跨 CPT 与 SFT 累计超过 80B 越南语 token 曝光，再用多环境 RLVR 强化可验证推理、最后用内嵌 GRPO 对齐的 OPD 收尾，VMLU 从 76.56 升到 85.47、Vi-Safety 从 81.54 升到 97.99。

---

### 16. CARAT: Contrast-Aware Token-Normalized Rollout Allocation for Efficient Group-Relative Policy Optimization

**arXiv**: [2612.05757](https://arxiv.org/abs/2612.05757) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, rollout-allocation, grpo, token-budget, water-filling, rlvr-efficiency, University of Bristol | **Categories**: cs.LG | **Pages**: 18

**Authors**: Caleb Nguyen; Meilin Chen; Nadia Kowalski; Arjun Subramanian

**Affiliation**: University of Bristol; ETH Zurich

**Abstract**

> Group Relative Policy Optimization (GRPO) drives modern reinforcement learning with verifiable rewards (RLVR), yet rollout generation dominates training compute while spending a large share of tokens on zero-gradient groups. Recent prompt selectors and adaptive rollout allocators reduce this waste by targeting non-degenerate prompts, but retain two structural mismatches: they price cost in rollouts rather than generated tokens---ignoring that failing reasoning traces are often $2\times$--$3\times$ longer than successful ones---and they treat group informativeness as a binary non-degeneracy event rather than a continuous gradient-contrast quantity. We introduce CARAT (Contrast-Aware Rollout Allocation per Token), a multi-wave rollout allocator built on within-group effective contrast $C(n,k)=k(n{-}k)/n$. We derive an exact closed-form Beta--Binomial decomposition of the expected marginal contrast gain into aleatoric frontier variance and an imbalance-rescue term, couple it with a concave signal-to-noise utility $U(C)=C/(C{+}τ)$ and a lightweight dual-head conjugate predictor of outcome probabilities and conditional success/failure lengths, and dispatch variable-size rollout waves by water-filling over marginal utility per expected token. We prove that token-weighted water-filling strictly dominates unit-cost allocators by an exact factor $1+CV_w^2(\sqrt{\ell})$, and introduce a wave-causal baseline that eliminates optional-stopping gradient bias. Across four backbones (1.5B--7B) and six math benchmarks, CARAT surpasses GRPO by $+5.0$ to $+6.1$ average points and outperforms the strongest 2026 baselines (VIGOR, DUET) by $+1.6$ to $+2.1$ points at matched compute while reaching GRPO's accuracy $2.4\times$--$3.0\times$ faster.

**Key findings**

- **Finding**: CARAT 把全错 prompt 的 token 占比从 GRPO 的 37.2% 压到 5.6%，前沿区间从 33.4% 提到 76.4%；单位 token 收割的有效对比度达 107.2 到 116.4，是 GRPO 的 2.4 到 2.5 倍。
- **Inference**: 按 rollout 条数计价必然把预算喂给又长又失败的 prompt，只有按生成 token 计价才能避开长度与正确率的负相关陷阱。
- **Recommendation**: 用 GRPO 训练时把 rollout 分配换成按期望 token 的边际对比度水填充，并配 wave-causal 基线消除自适应停止带来的梯度偏差。

**Key figures**

*Framework - Two blind spots in rollout-count allocators. (a) Outcome–length asymmetry: on R1-Distill-1.5B and Qwen3-4B-Base, all-wrong zero-gradient groups average 3.1×–3.3× more tokens per rollout than*

![CARAT: Contrast-Aware Token-Normalized Rollout Allocation for Efficient Group-Relative Policy Optimization - framework](res/2612.05757_framework.png)

*Result - CARAT architecture. Across W batched waves per RL step, free rollout telemetry (ri,j, ℓi,j, ei,j) feeds a dual-head conjugate predictor maintaining a Beta outcome posterior and conditional s*

![CARAT: Contrast-Aware Token-Normalized Rollout Allocation for Efficient Group-Relative Policy Optimization - result](res/2612.05757_result.png)

**Why this ranks #16**: 它直接冲着 GRPO 最贵的浪费开刀：失败推理链常比成功的长 2 到 3 倍，论文在 R1-Distill-1.5B 上量到全错零梯度组平均 3,490 token 每条 rollout、全对组只有 1,120；改用有效对比度 C(n,k)=k(n-k)/n 按期望 token 做水填充分配后，六个数学基准平均比 GRPO 高 5.0 到 6.1 个点、达到同等精度快 2.4 到 3.0 倍。

---

### 17. DoubtMem: Operation-Level Faithfulness Rewards for Hallucination-Resistant Memory Extraction

**arXiv**: [2612.06943](https://arxiv.org/abs/2612.06943) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, memory-hallucination, operation-level-reward, group-relative-optimizer, doubt-check, memory-agent, Wuhan University | **Categories**: cs.AI, cs.CL | **Pages**: 8

**Authors**: Zepeng Bao; Tao Ruan; Sheng Yan; Luowen Liu; Kun Huang; Qianlong Xie; Xingxing Wang; Tieyun Qian

**Affiliation**: Wuhan University; Meituan

**Abstract**

> Large language model (LLM) agents that serve the same user across sessions rely on persistent memory, built through a pipeline in which extraction writes memory entries, update revises them, and question answering retrieves them to respond. This pipeline is vulnerable to memory hallucination at the extraction stage, where an agent may fabricate an unstated fact or mistake an assistant suggestion for a user preference. The unsupported entry enters the bank, propagates through later updates and retrieval, and corrupts downstream answers. Current RL-based memory agents are trained only with outcome rewards such as final QA accuracy, so a hallucinated memory that happens to support a correct answer is rewarded the same as a faithful one, leaving extraction-stage hallucination unsupervised. We close this gap by formulating reliable memory formation as operation-level faithfulness optimization, which moves supervision from the delayed final answer to the operation where an error first enters the bank. We propose DoubtMem, a framework that learns a faithful memory transition policy by supervising each memory operation at the point where it is taken. The policy verifies the source and grounding of each candidate before acting, and each operation type is optimized on a separate faithfulness axis, so feedback reaches the exact action that introduced an error, with no downstream QA used as a training signal. On HaluMem, DoubtMem attains 68.00\% QA accuracy with an 11.83\% hallucination rate, confirming that operation-level faithfulness supervision improves both memory reliability and end-task utility.

**Key findings**

- **Finding**: 在 HaluMem-Medium 上 DoubtMem 抽取 recall 63.53%、F1 75.80%，QA 正确率 68.00%、幻觉率 11.83%；把三条轴合成一个标量后 F1 降到 74.20%、QA 正确率降到 62.37%、幻觉率升到 17.97%。
- **Inference**: 延迟的会话级奖励无法分辨写错了与该拒绝却没拒绝，把保真度拆成独立轴才能让反馈落到真正出错的那个动作上。
- **Recommendation**: 训练记忆体智能体时为写入、更新、拒绝分别设奖励轴，并把组相对优势按操作类型只分发到对应 token。

**Key figures**

*Framework - From outcome supervision to operation-level faith- fulness. (a) Memory hallucination propagation pipeline. (b) Existing methods: outcome-based supervision. (c) Doubt- Mem: operation-level fa*

![DoubtMem: Operation-Level Faithfulness Rewards for Hallucination-Resistant Memory Extraction - framework](res/2612.06943_framework.png)

*Result - Overview of DoubtMem. Top: The faithful memory transition policy Fθ verifies each candidate through a structured doubt-check before executing it as a write, update, or reject, and each opera*

![DoubtMem: Operation-Level Faithfulness Rewards for Hallucination-Resistant Memory Extraction - result](res/2612.06943_result.png)

**Why this ranks #17**: 它把记忆幻觉的监督信号从最终 QA 奖励搬到出错的那一步：write、update、reject 三条保真轴各算独立的精确率与召回率 F1，再用组相对优势只回传到产生该操作的 token 上，在 HaluMem-Medium 上把抽取 F1 提到 75.80%、QA 正确率提到 68.00%，同时把 QA 幻觉率压到 11.83%。

---

### 18. Minimalist Recursive Self-Improvement: Autonomous Strategy Evolution and Its Stability Limits

**arXiv**: [2612.07676](https://arxiv.org/abs/2612.07676) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, recursive-self-improvement, math-reasoning, dr-grpo, lora, minimal-training, Northeast Normal University | **Categories**: cs.AI, cs.CL, cs.LG | **Pages**: 37

**Authors**: Yuxiang Lu; Dongjie Wang; Yanjie Fu; Yanyong Huang; Dong Han; Wei Fan

**Affiliation**: Northeast Normal University; University of Macau; Southwestern University of Finance and Economics; University of Auckland

**Abstract**

> Does sustained reasoning improvement require greater complexity in training design, training compute, and inference compute? We study Qwen2.5-Math-1.5B on a fixed, predominantly K12 mathematics corpus. Scaffolded supervised self-training (ScafRSI) improves over 22 generations but slows as entropy contracts sharply. Removing external scaffolds yields MinRSI, which learns directly from the base model via binary answer verification, rank-32 LoRA, and Dr. GRPO, without supervised warm-up, distillation, or learned reward models. Across three seeds, MinRSI matches ScafRSI's mean terminal accuracy in roughly one-tenth of its reported native accelerator-hours and surpasses it after 15 generations in under 30 A100-hours per text-only lineage. Uniform sampling sustains learning. Without length rewards, MinRSI more than doubles internal token efficiency. Under a shared 3,000-token inference budget, it outperforms long-reasoning baselines and rivals official Instruct performance, surpassing it on several benchmarks. Gains across 24 external mathematical views accompany generally modest non-mathematical degradation, with domain-specific losses. Programmatic reasoning emerges as a transient behavioral scaffold: Python code generation and simulated execution follow inverted-U trajectories across three dynamic Text seeds and Uniform, as do global and conditional execution benefits across three dynamic seeds, while accuracy rises. Forking matched R5 checkpoints into live Python training sustains tool invocation and improves tool-enabled accuracy at a cost to tool-free performance. Extending one online lineage to R17 reveals a mirrored failure mode: tool invocation rises while accuracy falls in both inference modes. These findings show that sustained self-improvement can accompany reductions in complexity and that strategy utilization is not a monotonic proxy for reasoning capability.

**Key findings**

- **Finding**: MinRSI 三种子在 R15 达到 Unified Audit 67.78%±0.99、ShadowAudit 71.28%±1.04，比 ScafRSI M22 高 10.51 与 11.89 个百分点；占用 29.42 到 29.91 A100·h，而 ScafRSI 需要 108.02 到 111.50 RTX 4090·h。
- **Inference**: 支撑长期自我改进的是正确的二元奖励反馈本身，外部脚手架、教师蒸馏与自适应课程都不是必要前提。
- **Recommendation**: 想复现自我改进先从裸基座加 LoRA 的二值验证版本做起，并监控策略使用量而不是把准确率当成唯一代理指标。

**Key figures**

*Framework - Overview of experimental systems, mid-training R5 fork, and matched controls. A: Shared Qwen2.5-Math-1.5B Base (M0) trained via four-action supervised self-training (ScafRSI, three seeds ove*

![Minimalist Recursive Self-Improvement: Autonomous Strategy Evolution and Its Stability Limits - framework](res/2612.07676_framework.png)

*Result - Minimalist self-improvement across training design, training compute, and inference compute complexity. A: ScafRSI three-seed native ShadowAudit accuracy (n = 3,967, top; M11 marker) alongsi*

![Minimalist Recursive Self-Improvement: Autonomous Strategy Evolution and Its Stability Limits - result](res/2612.07676_result.png)

**Why this ranks #18**: 它质疑持续自我改进必须越来越复杂：只保留二值答案校验、rank-32 LoRA 与 Dr. GRPO 的 MinRSI 从 Qwen2.5-Math-1.5B Base 直接起步，一路自改进到 R15 后在 Unified Audit 拿到 67.78%，比四动作 ScafRSI 的 57.28% 高 10.51 个百分点，而占用的原生设备时长只有对方的 7.78% 到 9.47%。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- llm_vlm axis final count: 18
- Wild-cards in this axis: 0
- Figure assets: 2026-12-07/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-07_llm_vlm_entry.md`.
