# Mine Arxiv Daily Digest - 2026-12-16 (LLM 与多模态模型 Axis, 21 papers)

**Generated**: 2026-12-16 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-15 (announced 2026-12-16 01:00 UTC)

**Batch window**: 2026-12-09T19:00:00Z .. 2026-12-15T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: llm_mllm (21 papers, base 22, cap 35)

**Directions**: llm_mllm (21)

**Selection**: 21 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 语言模型与多模态模型的设计、推理、agent、效率、上下文与安全，含视频理解、GUI agent 与文档理解

**Wild-card**: 0 篇 —— llm_mllm 743 篇够格候选但 rel≥8 只有 21 篇，恰好占满本轴的 21 个席位，没有启用任何补位名额。缺的 1 个名额按配额让给其他轴。

本轴 21 篇 vs 基准 22，缺 1 个名额让给其他轴：llm_mllm 够格候选 743 篇，但 rel≥9 供给 0 篇、rel≥8 仅 21 篇，21 个名额全部由这 21 篇 rel8 按分数占满；按两级弹性配额的基准分配，这 1 个缺额让给 rl 与 world_embodied。本方向 rel≥9 供给为 0 篇，是本轮最明显的供给特征。

---

## LLM 与多模态模型（架构 / 推理 / agent / 效率 / 视频 / GUI） · `llm_mllm` (21 papers)

21 篇里 KV/解码加速与 agent 可靠性并重。长上下文：Coda 做无损 KV offload，H100 NVL 提速 1.30–2.79 倍；SoloSpec 让冻结 AR 模型自当 diffusion drafter，接受长度 1.3–2.3 倍；PRO-KV 去掉 RoPE 前均值把 AIME 从 1 修回 38；LIGER 低比特索引让 128K prefill 选择器快 6.74 倍。视频侧 MoMA、CapKV、Puget、TileStream 都在压 KV 或 token。Agent 侧 ClosurePlan 把工具规划编译成 AND-OR 前置闭包，AppWorld 完成率从 0% 升到 8.9–29.8%，提示注入暴露从 63.2% 降到 29.2%。

### 1. Coda: Efficient Long-Context LLM Serving via Lossless KV Cache Offloading

**arXiv**: [2612.22688](https://arxiv.org/abs/2612.22688) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, kv-cache-offloading, self-speculative-decoding, hierarchical-kv-cache, long-context-serving, University of Illinois Urbana-Champaign | **Categories**: cs.DC, cs.LG | **Pages**: 17

**Authors**: Yikang Yue; Yuqi Xue; Chen Wang; Alaa Youssef; Jian Huang

**Affiliation**: University of Illinois Urbana-Champaign; IBM Research

**Abstract**

> Long-context LLM inference rapidly exhausts GPU memory capacity as the KV cache grows with sequence length. While KV cache offloading can expand GPU memory capacity using host memory (i.e., hierarchical KV caching), the host-GPU interconnect bandwidth is the bottleneck. To overcome this, existing offloading systems propose to reduce the KV cache loading traffic via lossy sparsity or quantization. However, this can significantly hurt token generation quality. In this paper, we present Coda, an inference engine that co-designs self-speculative decoding with hierarchical KV caching, with the observation that self-speculative decoding with sparse attention can enable efficient, lossless offloading by keeping a small KV subset in GPU memory during drafting, and only loading the full KV cache from host memory once per verification pass. To best utilize the host-GPU interconnect link bandwidth with large KV cache transfers while keeping KV pages small for drafting accuracy, we design a log-structured KV cache that organizes GPU memory into large, page-aligned segments for coalesced DMA transfers. To eliminate bursty KV fetch traffic during verification, Coda develops a bandwidth-aware request scheduler that mixes drafting and verifying requests in the same forward pass with balanced GPU compute and KV fetch time. To hide KV fetch latency with minimal memory overhead, Coda further introduces layer-pipelined KV prefetching that overlaps KV fetches and computation at layer granularity. We implement Coda within vLLM and evaluate it across diverse LLMs and long-context workloads on both PCIe-attached H100 NVL GPUs and an NVLink-C2C-based GH200 Superchip. Coda improves the token generation throughput by 1.30$\times$-2.79$\times$ on H100 NVL and 2.16$\times$-3.44$\times$ on GH200 over vLLM, while outperforming the state-of-the-art lossless KV offloading system by 23%-48%.

**Key findings**

- **Finding**: 在 vLLM 中实现后，Coda 在 H100 NVL 上把 token 生成吞吐提升 1.30×-2.79×，在 GH200 上提升 2.16×-3.44×，并比此前最强无损 KV offloading 系统再高 23%-48%。
- **Inference**: 把无损 offloading 的瓶颈从「压缩 KV 换带宽」转为「验证时每轮只加载一次完整 KV + 稀疏起草」，说明分层缓存配合自投机比有损稀疏或量化更稳。
- **Recommendation**: 若线上长上下文服务的瓶颈是显存容量而非算力，可优先在 vLLM 栈评估 log-structured 分段 KV 与层流水预取组合，并分别核对 PCIe 与 NVLink-C2C 互联下的实测收益。

**Key figures**

*Result - The state-of-the-art self-speculative decoding with sparse attention achieves long acceptance lengths across models and workloads, and these lengths increase slightly with context length. In*

![Coda: Efficient Long-Context LLM Serving via Lossless KV Cache Offloading - result](res/2612.22688_result.png)

**Why this ranks #1**: Coda 面向长上下文 LLM 推理中 KV cache 随序列增长耗尽 GPU 显存的瓶颈，将自投机解码与分层 KV 缓存协同设计：起草阶段只在 GPU 保留小子集 KV，验证阶段每轮才从主机内存加载完整 KV，实现无损 offloading。在 vLLM 中实现后，H100 NVL 上吞吐提升 1.30×-2.79×、GH200 上提升 2.16×-3.44×，并比此前最强无损 KV offloading 系统快 23%-48%，属于 llm_mllm 的推理效率主线。

---

### 2. SoloSpec: Turning Any LLM into Its Own Diffusion Drafter

**arXiv**: [2612.23239](https://arxiv.org/abs/2612.23239) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, speculative-decoding, self-drafting, lora, tree-verification, NVIDIA | **Categories**: cs.AI, cs.CL, cs.LG | **Pages**: 27

**Authors**: Pavlo Molchanov; Ali Taghibakhshi; Gongfan Fang; Yonggan Fu; Shih-Yang Liu; Jindong Jiang; Lexington Whalen; Ruisi Cai; Marianne Arriola; Pin-Jui Ku; Hao Guo; Chenhan Yu

**Affiliation**: NVIDIA

**Abstract**

> We show that a frozen autoregressive (AR) model can serve as its own speculative drafter. SoloSpec trains only a LoRA on the attention layers: with it on, the model drafts a block bidirectionally in one forward pass; with it off, the same weights verify the block causally, preserving the output distribution. It needs no separate draft model, no extra KV cache (reuses from verifier), and adds up to 19x fewer parameters than released external drafters. SoloSpec introduces (1) a prediction carry that seeds each draft with the verifier's distributions on rejected tokens, (2) a new training objective that maximizes the expected accepted length, (3) LiteTree, a learned head that re-scores draft candidates for tree verification, (4) lossy drafting (lower precision, fewer experts, sparse attention) under exact verification, and (5) a one-pass variant that verifies one block while drafting the next in a single forward pass. Across seven dense, MoE, hybrid, looped, and diffusion-trained targets and three GPUs, it accepts 1.3-2.3x as many tokens per verification as the fastest released drafter and, at batch size one, is up to 3.7x as fast as AR and 1.5x as fast as DFlash.

**Key findings**

- **Finding**: SoloSpec 仅训练注意力层 LoRA，不引入独立草稿模型也不额外占用 KV cache，相比已发布外部草稿器最多减少 19× 参数；跨七个稠密、MoE、混合、循环与扩散训练目标，每次验证接受 1.3-2.3× 更多 token。
- **Inference**: 自起草把投机解码的额外参数与额外 KV 成本压到接近零，说明加速瓶颈可从模型容量转向起草质量与接受长度目标的设计。
- **Recommendation**: 对已有冻结大模型做推理加速时，可优先试用 SoloSpec 式 LoRA 自起草，并结合 LiteTree 树验证、有损起草与 one-pass 变体评估 batch size 为 1 的实际延迟收益。

**Key figures**

*Framework - Overview of SoloSpec. Left: the two-pass schedule. The frozen LLM drafts a block with the LoRA on and a bidirectional attention mask, then verifies it causally with the LoRA off. Middle: th*

![SoloSpec: Turning Any LLM into Its Own Diffusion Drafter - framework](res/2612.23239_framework.png)

*Result - SoloSpec: only a LoRA on the attention (and SSM) projections of the frozen target ( ) and the LiteTree head (Sec. 3.2.1) are trained (\). Both run only in the draft pass, which reads the bl*

![SoloSpec: Turning Any LLM into Its Own Diffusion Drafter - result](res/2612.23239_result.png)

**Why this ranks #2**: SoloSpec 证明冻结的自回归模型可以自己当投机起草器：只在注意力层训练一个 LoRA，开启时一次前向双向起草一个块，关闭时同一套权重因果验证以保持输出分布，因此不需要独立草稿模型、复用验证器 KV，新增参数比已发布外部草稿器最多少 19×。在七种稠密、MoE、混合、循环与扩散训练目标上，每次验证接受 1.3-2.3× 更多 token，batch size 为 1 时最高比 AR 快 3.7×、比 DFlash 快 1.5×，契合 llm_mllm 的推理加速主线。

---

### 3. MoMA: Query-Anchored Moment Merging for Reusable Video KV Caches

**arXiv**: [2612.24377](https://arxiv.org/abs/2612.24377) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, kv-cache-compression, video-llm, query-anchored-merging, reusable-kv-cache, School of Future Technology | **Categories**: cs.CV | **Pages**: 34

**Authors**: Xiongfeng Ying; Guang Chen; Yutao Rao; Yiwen Ye; Xiaohai Li; Xiuheng Wang; Zhanpeng Jin; Yang Gao

**Affiliation**: School of Future Technology, South China University of Technology; Southeast University; School of Computer Science and Engineering, Northwestern Polytechnical University

**Abstract**

> Video assistants often answer multiple questions about the same video, making it useful to retain the video's key-value (KV) cache. However, a long video's cache can be nearly as large as the model itself, e.g., 14.8 GB for 1024 frames at 448x448 resolution on Qwen3-VL-8B, whose weights take about 17.5 GB. Compressing the cache once for unknown future questions is challenging: token selection may discard information needed by later questions, while simple merging cannot adapt to how questions reweight tokens. We propose MoMA (Moment Merging at a query Anchor), which approximates each merged group's attention mass and query-dependent output using attention-weighted moments around a query center calibrated on held-out videos. MoMA requires no per-video fitting and offers two bounded readouts: clipped Taylor (MoMA-Tc) and sigma-point (MoMA-S). We evaluate MoMA on Qwen2.5-VL, Qwen3-VL, and LLaVA-OneVision with Video-MME and OVO-Bench at 4x and 8x compression. MoMA-Tc achieves the lowest mean answer KL divergence among selection and merging methods in 10 of these 12 settings. On OVO-Bench at 4x, it reduces mean KL by 28-43% relative to the strongest question-agnostic selector and outperforms per-video fitting with Attention Matching. With 1024 frames on LVBench, MoMA-S at 8x on 448x448 inputs achieves 53.4% accuracy versus 49.5% for uncompressed 224x224 inputs, while using a smaller stored KV prefix (2.82 versus 4.51 GB). MoMA also combines with quantization: at roughly 8x byte compression, 4-bit MoMA-S improves full-cache answer agreement from 88.4% to 94.2% compared with 2-bit quantization alone.

**Key findings**

- **Finding**: 在 OVO-Bench 的 4x 压缩下，MoMA-Tc 相对最强 question-agnostic 选择器把平均答案 KL 降低 28-43%，并在 12 个 VLM、基准与压缩率组合设置中的 10 个取得最低平均答案 KL。
- **Inference**: 一次性、与问题无关的矩合并能在未知后续问题下保留可用信息，说明视觉 KV 缓存的复用不必为每个视频单独拟合。
- **Recommendation**: 为多轮视频问答缓存视觉 KV 时，可比较 MoMA-S 与 4-bit 量化组合：论文实测 1024 帧 LVBench 上 MoMA-S 8x 达 53.4%，高于未压缩 224x224 的 49.5%，且存储前缀 2.82 GB 小于 4.51 GB。

**Key figures**

*Framework - One-shot compression for video question answering. MoMA compresses the cache using the center m and spread S of past questions on other videos; q is the query of a new question. Bottom: atte*

![MoMA: Query-Anchored Moment Merging for Reusable Video KV Caches - framework](res/2612.24377_framework.png)

*Result - Overview of MoMA. Top: (1) visual keys are grouped by similarity; (2) each group is weighted at the center m of past queries and stored as two slots in a compact cache, 4× smaller than the f*

![MoMA: Query-Anchored Moment Merging for Reusable Video KV Caches - result](res/2612.24377_result.png)

**Why this ranks #3**: MoMA 针对视频助手对同一视频多次提问时可复用的视觉 KV cache 压缩问题：长视频缓存体量可接近模型本身（Qwen3-VL-8B 在 1024 帧 448x448 下为 14.8 GB，而权重约 17.5 GB），MoMA 用围绕查询锚点的注意力加权矩一次性合并视觉 token，无需按视频拟合。它给出截断 Taylor（MoMA-Tc）与 sigma-point（MoMA-S）两种有界读出，在 Qwen2.5-VL、Qwen3-VL、LLaVA-OneVision 三个模型、Video-MME 与 OVO-Bench 的 4x 与 8x 压缩共 12 个设置中，MoMA-Tc 在 10 个设置取得最低平均答案 KL，OVO-Bench 4x 下相对最强 question-agnostic 选择器降低 28-43%。

---

### 4. ClosurePlan: Executable and Least-Privilege Action-Space Compilation for Multi-Step Tool Planning via AND-OR Precondition Closure

**arXiv**: [2612.24421](https://arxiv.org/abs/2612.24421) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, tool-planning, and-or-precondition-closure, least-privilege, mixed-integer-programming, New York University | **Categories**: cs.AI | **Pages**: 31

**Authors**: Guanqiao Chen; Qian Lin; Guanxu Yu; Yimo Yan

**Affiliation**: New York University; The University of Hong Kong; Independent Researcher; American University of Sharjah

**Abstract**

> Foundation-model agents plan over tool catalogs far larger than their context, so a pre-planning step must decide which actions the planner may use. Today this step ranks tools by relevance, like document retrieval, and breaks two planning invariants: a plan fails when one transitive prerequisite, such as an authentication call, is left out, and destructive operators are exposed when safer ones would serve. We treat the step as action-space compilation: choosing a token-budgeted action set that is executable and least-privilege by solving a risk-aware AND-OR precondition closure problem. We prove the problem strongly NP-hard and show that greedy closure can be arbitrarily bad. ClosurePlan solves it exactly with a lazily cut mixed-integer program, or in milliseconds with LP-certified packing that escalates to the exact solver only when its certificate is loose. Across five catalogs and seven planners, ClosurePlan admits no tool with a missing prerequisite, raises AppWorld task completion from 0.0% to 8.9-29.8%, Pareto-dominates matched greedy closure with 7.4-8.2% less high-risk exposure at non-inferior completion, and cuts prompt-injection exposure from 63.2% to 29.2%.

**Key findings**

- **Finding**: ClosurePlan 保证不向 planner 暴露缺少传递前置条件（如鉴权调用）的工具，在 AppWorld 上把任务完成率从 0.0% 提升至 8.9-29.8%，并把提示注入暴露从 63.2% 降至 29.2%。
- **Inference**: 按相关性排序的工具预选会同时破坏可执行性与最小权限，而把前置依赖闭包建模成显式组合优化，可在不劣于贪心完成率的前提下取得更低高风险暴露。
- **Recommendation**: 为超大工具目录构建规划 agent 时，应把 action-space compilation 作为独立前置步骤，并采用 LP 认证优先、证书偏松才升级精确 MIP 的两级求解以控制延迟。

**Key figures**

*Framework - ClosurePlan on the running example. Similarity retrieval drops the prerequisites login and search and admits delete. ClosurePlan grounds every admitted operator through its AND-OR preconditi*

![ClosurePlan: Executable and Least-Privilege Action-Space Compilation for Multi-Step Tool Planning via AND-OR Precondition Closure - framework](res/2612.24421_framework.png)

*Result - Core mechanics of ClosurePlan: (a) lazy level cuts (6)–(7) block self-supporting cycles missed by (5); (b) Effect- Typed OR and Jcal (α, γ); (c) Theorem 1(3) shared-provider failure where U(*

![ClosurePlan: Executable and Least-Privilege Action-Space Compilation for Multi-Step Tool Planning via AND-OR Precondition Closure - result](res/2612.24421_result.png)

**Why this ranks #4**: ClosurePlan 把工具规划中「面向远超上下文窗口的工具目录、在 token 预算内挑选可执行且最小权限动作集」重新定义为风险感知的 AND-OR 前置条件闭包问题，证明其强 NP-hard 且贪心闭包可以任意差，并用惰性割平面混合整数规划精确求解，或以毫秒级 LP 认证打包、仅在证书偏松时升级到精确求解器。在五个目录、七个 planner 上，它不暴露缺少传递前置条件的工具，把 AppWorld 任务完成率从 0.0% 提升到 8.9-29.8%，并把提示注入暴露从 63.2% 降到 29.2%，契合 llm_mllm 的工具使用与 agent 方向。

---

### 5. On-Policy Self Distillation As Automatisation: When and Why Thinking Collapses in Reasoning Models

**arXiv**: [2612.17319](https://arxiv.org/abs/2612.17319) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, on-policy-self-distillation, thinking-collapse, usable-information, reasoning-models, University of Mannheim | **Categories**: cs.AI, cs.CL, cs.LG | **Pages**: 40

**Authors**: Tommaso Green; Ava Batchkala; Henry Conklin; Seraphina Goldfarb-Tarrant

**Affiliation**: University of Mannheim; Cohere; Princeton University

**Abstract**

> On-policy self-distillation (OPSD) is a post-training technique in which a model teaches itself by distilling from a copy which is granted privileged context, such as the ground-truth answer to the task. It has been reported to match or outperform reinforcement learning with verifiable rewards, such as GRPO, while producing much shorter reasoning. However, on some tasks OPSD cuts reasoning so aggressively that accuracy drops sharply, a phenomenon called thinking collapse. Using the framework of usable, or $\mathcal{V}$-, information, we find that the longer and more relevant to the answer the privileged context is, the more the student shortens its reasoning. Yet this shortening turns into collapse when the privileged context is a model-generated rollout for the task, most strongly the model's own. To explain why, we draw on a classic distinction from cognitive neuroscience between slow, deliberate thinking (controlled) and fast, practised responses (automatic). Like repeated practice, OPSD can make reasoning automatic: the model gains little usable information about the correct answer from its reasoning. Such automatic reasoning no longer matches its effort to the task: it cuts most where the model reasoned longest before training, leading to performance degradation as task difficulty increases, even outside the training domain. We additionally uncover a previously undocumented failure mode of OPSD: students inherit the teacher's trust in context, which makes them easier to misalign when that context is malicious, a risk for robustness and safety. Thinking collapse is thus practice-driven automatisation rather than a training fault.

**Key findings**

- **Finding**: 用 V-information 框架分析 OPSD 发现，特权上下文越长、与答案越相关，学生推理缩短越多，且当该上下文是模型生成的 rollout（尤其是自身 rollout）时缩短转为 thinking collapse，在训练域外也随任务难度上升而性能下降。
- **Inference**: thinking collapse 不是训练故障，而是 OPSD 把推理从受控加工推向自动化的结果，被压缩掉的推理无法通过强制延长思考恢复。
- **Recommendation**: 用 OPSD 替代或补充 RLVR 时，应把特权上下文限制为真值等不可由模型自生成的形式，并额外评测模型在恶意上下文下的从众风险，避免继承教师对上下文的信任。

**Key figures**

*Framework - Rollout contexts trigger thinking collapse in Qwen3-8B, most strongly when the roll- out is the model’s own; collapse transfers out of domain and worsens with task difficulty. In domain (AIM*

![On-Policy Self Distillation As Automatisation: When and Why Thinking Collapses in Reasoning Models - framework](res/2612.17319_framework.png)

*Result - Likelihood of each rollout context under base Qwen3-8B.*

![On-Policy Self Distillation As Automatisation: When and Why Thinking Collapses in Reasoning Models - result](res/2612.17319_result.png)

**Why this ranks #5**: 这篇工作用可用信息（V-information）框架分析 on-policy self-distillation（OPSD）在推理模型上引发的 thinking collapse：特权上下文越长、与答案越相关，学生压缩推理越多；而当特权上下文是模型生成的 rollout、尤其是自身 rollout 时，这种压缩会变成崩溃，模型从推理中获得的可用信息变少。作者借用认知神经科学受控加工与自动化加工的区分，论证这是练习驱动的自动化而非训练故障，并揭示了学生继承教师对上下文信任的新失效模式，属于 llm_mllm 的推理训练与蒸馏分析。

---

### 6. Accelerating Learned Sparse Attention via Low-bit Indexing with Grouped Execution and Refinement

**arXiv**: [2612.17562](https://arxiv.org/abs/2612.17562) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, sparse-attention, low-bit-indexing, indexer, prefill-decode, Fudan University | **Categories**: cs.CL | **Pages**: 12

**Authors**: Jiayang Shi; Zhichao Sun; Tao Ji; Tao Gui; Qi Zhang; Xuanjing Huang

**Affiliation**: Fudan University

**Abstract**

> Sparse attention limits attention computation to selected tokens, but its indexer can still require an expensive search over the full prefix. We present \textsc{LIGER}, an indexer that targets the distinct bottlenecks of prefill and decode. During prefill, low-bit scoring with query and head grouping makes expanded candidate pools affordable; per-query refinement then uses native indexer scores. During decode, low-bit score bins accelerate selection while retaining native FP8 scoring. Operand reuse, shared candidate storage, and kernel fusion reduce memory traffic. On DeepSeek-V3.2 at 128K context, \textsc{LIGER} achieves $6.74\times$ prefill-selector speedup with $98.34\%$ retrieval recall and up to $1.67\times$ end-to-end speedup. Evaluations on DeepSeek-V3.2 and GLM-5.2 show broadly preserved downstream quality, with most metrics dropping by under one percentage point.

**Key findings**

- **Finding**: 在 DeepSeek-V3.2 的 128K 上下文上，LIGER 的 prefill 选择器加速 6.74×、检索召回 98.34%，端到端加速最高 1.67×，在 DeepSeek-V3.2 与 GLM-5.2 上大多数下游指标下降不足一个百分点。
- **Inference**: 把索引器打分降到低比特但保留分组共享候选池与逐 query 精炼两步，可在几乎不损失召回的情况下消除长前缀扫描开销，稀疏注意力的实际收益由索引器而非注意力主体决定。
- **Recommendation**: 部署 DeepSeek Sparse Attention 一类模型时，可优先替换索引器实现而非改动注意力主干，并在目标上下文长度下核对检索召回是否仍保持在 98.34% 附近的水平。

**Key figures**

*Framework - DSA and its native selector in DeepSeek-V3.2 at 128K context.*

![Accelerating Learned Sparse Attention via Low-bit Indexing with Grouped Execution and Refinement - framework](res/2612.17562_framework.png)

*Result - LIGER overview. (a) Prefill uses low-bit scoring with query and head grouping to expand a shared candidate pool, followed by per-query refinement with native scores. (b) Decode retains nativ*

![Accelerating Learned Sparse Attention via Low-bit Indexing with Grouped Execution and Refinement - result](res/2612.17562_result.png)

**Why this ranks #6**: LIGER 针对学习式稀疏注意力中索引器仍需搜索整个前缀的开销，把 prefill 与 decode 的瓶颈分开处理：prefill 阶段用低比特打分加 query 与 head 分组让扩大的候选池可负担，再用原生索引分数逐 query 精炼；decode 阶段在保留原生 FP8 打分的同时用低比特分数直方图定位 top-k 截断桶，并以操作数复用、共享候选存储与 kernel 融合降低访存。在 DeepSeek-V3.2 的 128K 上下文上取得 6.74× prefill 选择器加速与 98.34% 检索召回，端到端加速最高 1.67×，下游多数指标下降不到一个百分点。

---

### 7. ToolVisor: Interface Virtualization for Speculative Tool Execution by AI Agents

**arXiv**: [2612.17637](https://arxiv.org/abs/2612.17637) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, speculative-tool-execution, tool-virtualization, agent-tools, deferred-writes, Microsoft | **Categories**: cs.AI | **Pages**: 20

**Authors**: Suman Nath; Shilpa Prabandham; Leonardo de Oliveira Nunes; Ranveer Chandra; Gabriel Batista de Almeida; Anita Rajan; Prakul Gupta; Aditi Jain; Loc Huynh; Angels de Luis Balaguer; Khushboo Aggarwal; Alina Zaieva

**Affiliation**: Microsoft

**Abstract**

> AI agents increasingly call tools that modify external services. Training, evaluation, and planning often need to execute such calls speculatively: observing their consequences without exposing their side effects. Because live writes can be irreversible, current practice replaces real tools with mocks, which lack live state and drift from real service behavior. We present ToolVisor, which makes live write tools safe for speculative execution by virtualizing tool interfaces rather than the underlying services. Without releasing writes or replicating service state, ToolVisor keeps each write's effects in a session-private log and merges them into live read responses, so dependent calls observe speculative changes. A shared runtime provides stable identities for objects that do not yet exist and controlled release of deferred writes; service-specific handlers define how each write changes later reads. We also characterize when speculative reads can be reconstructed exactly and what handlers do otherwise. ToolVisor is deployed in Microsoft's Copilot Tuning, where it virtualizes 713 tools across 26 tool servers and, in one tenant, served 12.28 million tool calls in November 2026. Tuning with virtualized tools instead of mocks raises task pass rates from 66.7% to 83.3% for model tuning and from 38.2% to 48.0% for skill tuning. In inference-time search, virtualization lets tree search explore alternative writes before committing, raising pass@1 on 600 AutomationBench tasks from 48.6% to 77.0%. In production tuning, virtualization also cuts per-trajectory tool latency by 11% across 548 trajectories. Handlers need a median of 598 lines per tool server, and inspection finds that exact reconstruction is possible for 96.5% of tools; the rest, mostly search tools, depend on service semantics that their interfaces do not expose.

**Key findings**

- **Finding**: ToolVisor 部署在 Microsoft Copilot Tuning，虚拟化 26 个工具服务器的 713 个工具，单租户 2026 年 11 月承载 12.28 million 次工具调用；用虚拟化工具代替 mock 调优使模型调优 pass rate 从 66.7% 升至 83.3%、技能调优从 38.2% 升至 48.0%。
- **Inference**: 把写效果延迟到会话私有日志并合并读响应，避免了 mock 缺少实时状态与漂移的问题，说明可投机执行的关键在于接口语义可虚拟化而非复制整个服务。
- **Recommendation**: 为 agent 引入写操作试跑或树搜索时，可参考 ToolVisor 的按服务器 handler 方案，并预留每个工具服务器中位 598 行 handler 的工程成本；作者指出精确重建对 96.5% 的工具可行，其余多为搜索类工具。

**Key figures**

*Framework - Architecture of TOOLVISOR. (1) The handler sim- ulates a write without sending it to the service, records its effects in the session store, and returns a response, e.g., with speculative ide*

![ToolVisor: Interface Virtualization for Speculative Tool Execution by AI Agents - framework](res/2612.17637_framework.png)

**Why this ranks #7**: ToolVisor 让带副作用的写工具可以安全地投机执行：它虚拟化的是工具接口而不是底层服务，不发布写操作也不复制服务状态，而是把每次写的效果记入会话私有日志并与真实读响应合并，使依赖调用能观察到投机变更，同时提供尚不存在对象的稳定标识与延迟写释放。它已部署在 Microsoft Copilot Tuning，虚拟化 26 个工具服务器的 713 个工具，单租户 2026 年 11 月承载 12.28 million 次工具调用；推理期树搜索在 600 个 AutomationBench 任务上的 pass@1 从 48.6% 提升到 77.0%，属于 llm_mllm 的 agent 工具使用方向。

---

### 8. QiMeng-KernelAgent: Closing the Feedback-Action Loop for High-Performance Kernel Generation

**arXiv**: [2612.18369](https://arxiv.org/abs/2612.18369) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, gpu-kernel-generation, plan-dsl, agentic-optimization, performance-analysis, Institute of Software | **Categories**: cs.AI, cs.CL, cs.DC | **Pages**: 52

**Authors**: Wenyi Li; Shaohui Peng; Jiangwei Liu; Rulan Ai; Yuanbo Wen; Pucheng Dang; Qi Guo; Yunji Chen; Ling Li

**Affiliation**: Institute of Software, Chinese Academy of Sciences; University of Chinese Academy of Sciences; Institute of Computing Technology, Chinese Academy of Sciences

**Abstract**

> High-performance GPU kernels are critical to modern AI systems, yet their development traditionally requires substantial hardware expertise. Recent large language model (LLM) agents can generate, validate, and optimize kernels using runtime and profiling feedback, but performance optimization remains token-intensive and often falls far short of expert practice. We find that the central bottleneck is a broken feedback-action loop: hardware profiles expose execution symptoms but do not provide a reliable causal mapping to bottlenecks or actionable program revisions. Consequently, existing agents largely perform black-box trial-and-error over an enormous, coupled CUDA optimization space, leading to redundant iterations and high token consumption. We propose QiMeng-KernelAgent, a dual-layer closed-loop framework that aligns performance feedback with targeted optimization actions. Its upper layer introduces PlanDSL, a domain-specific language that explicitly represents parallel decomposition, dataflow, and pipeline structure in a unified hardware-execution space. A Formal Performance Analyzer deterministically models data movement, computation, resource utilization, and pipeline overlap, enabling agents to diagnose structural bottlenecks and iteratively refine execution plans. Its lower layer freezes the optimized PlanDSL program and reliably lowers it into efficient CUDA implementations while preserving freedom for hardware-specific realization. Across kernels from FlashInferBench and KernelBench on NVIDIA A800 and H100 GPUs, QiMeng-KernelAgent achieves geometric-mean speedups of up to 5.24x over expert libraries and outperforms the strongest kernel agents by up to 2.64x. On a DSA kernel optimization task, QiMeng-KernelAgent reduces token consumption by 87.9% while delivering 1.62x the speedup of the strongest baseline.

**Key findings**

- **Finding**: 在 NVIDIA A800 与 H100 上的 FlashInferBench 与 KernelBench 中，QiMeng-KernelAgent 相对专家库取得最高 5.24× 几何平均加速，比最强 kernel agent 高 2.64×；在 DSA kernel 优化任务上 token 消耗降低 87.9%，加速仍为最强基线的 1.62×。
- **Inference**: 用显式执行计划 DSL 加确定性性能分析器替代黑盒试错，可把 token 密集的 CUDA 优化搜索变成可诊断的结构化改计划循环。
- **Recommendation**: 构建 kernel 或算子优化 agent 时，可把计划层搜索与实现层冻结下降分层，并接入确定性的数据搬运、计算与流水重叠建模作为反馈，而非只依赖 profiler 数字做 trial-and-error。

**Key figures**

*Result - Overview of QiMeng-KernelAgent. The Upper Layer performs iterative search over PlanDSL programs guided by Formal Performance Analyzer (FPA), while the Lower Layer instantiates the resulting*

![QiMeng-KernelAgent: Closing the Feedback-Action Loop for High-Performance Kernel Generation - result](res/2612.18369_result.png)

**Why this ranks #8**: QiMeng-KernelAgent 把 GPU kernel 生成中 LLM agent 的瓶颈归因于反馈-动作闭环断裂：硬件 profile 只给执行症状、缺少到瓶颈与程序改法的可靠因果映射，导致黑盒试错与冗余迭代。它提出双层闭环：上层 PlanDSL 显式表示并行分解、数据流与流水结构，Formal Performance Analyzer 确定性建模数据搬运、计算、资源利用率与流水重叠以诊断结构瓶颈；下层冻结优化后的 PlanDSL 程序并可靠下降为 CUDA。在 FlashInferBench 与 KernelBench 上，于 NVIDIA A800 与 H100 取得相对专家库几何平均最高 5.24× 加速，并比最强 kernel agent 高 2.64×；DSA kernel 任务上 token 消耗降低 87.9% 且加速为最强基线的 1.62×。

---

### 9. Puget: A Spatiotemporal-Relevance Patch Pruner for High-Throughput Video LLMs

**arXiv**: [2612.19674](https://arxiv.org/abs/2612.19674) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, video-llm, patch-pruning, question-aware, efficiency, University of California | **Categories**: cs.CV | **Pages**: 17

**Authors**: Chanwut Kittivorawong; Litao Hu; Zhaoning Yu; Ruixue Lian; Xuewen Zhang; Xiaohui Chen; Hao Wang; Zihao Wang; Aashu Singh; Fujun Liu; Alvin Cheung

**Affiliation**: University of California, Berkeley; Meta

**Abstract**

> Video LLMs answer questions about a video by encoding patches from its frames into visual tokens, but a video produces so many patches that serving these models at high throughput is expensive. Prior pruners reduce the number of patches by removing redundancy without considering the question, or by selecting frames and patches separately. In video question answering, background regions and events unrelated to the question are unnecessary, so their patches can be pruned. A patch is needed only when it shows a relevant region during a relevant event, so its spatial and temporal relevance should be decided together. We present Puget, an efficient patch pruner that considers both the spatial and the temporal relevance of each patch to the question. Spatially, Puget discards patches that are visually irrelevant to the question. Temporally, it discards patches from events unrelated to the question, e.g., the end of the video when the question asks about its beginning. Instead of relying only on heuristics or proxy objectives, Puget learns its pruning preference from the video LLM it prunes for. We train Puget in three steps, with spatial pretraining on image segmentation datasets turned into questions by prompt templates, temporal pretraining on video QA datasets with temporal labels distilled from a large reasoning model, and preference fine-tuning on spatial and temporal labels verified by the target video LLM. On 4 video QA benchmarks with Qwen3.5-9B, Puget matches the accuracy of prior pruners with up to 7.3x lower post-upload time to first token, and it improves accuracy by up to 9.7 points over Vista-LLM at matched time to first token. https://puget-vl.github.io

**Key findings**

- **Finding**: 在 Qwen3.5-9B 与 4 个视频问答基准上，Puget 在精度与既有 pruner 持平时把上传后首 token 时间最多降低 7.3×，并在相同首 token 时间下比 Vista-LLM 最高提高 9.7 个百分点。
- **Inference**: 把裁剪判据改为空间与时间相关性联合、并让目标视频 LLM 自己提供偏好标签，比纯启发式或忽略问题的代理目标更能保留回答问题真正需要的 patch。
- **Recommendation**: 复现或集成时可访问项目主页 https://puget-vl.github.io 获取资料，并注意上传后首 token 时间包含上传与视觉编码阶段，评测应按论文口径单列该指标。

**Why this ranks #9**: Puget 指出视频 LLM 的 patch 只有在「相关时间事件中的相关空间区域」才必要，因此把空间与时间相关性联合起来对问题打分裁剪，而不是分别选帧与 patch 或忽略问题；它不依赖启发式或代理目标，而是从被裁剪的目标视频 LLM 学习剪枝偏好：先用图像分割数据加提示模板构造问题做空间预训练，再用大推理模型蒸馏时间标签的视频问答数据做时序预训练，最后以目标视频 LLM 验证过的空间与时间标签做偏好微调。在 Qwen3.5-9B 与 4 个视频问答基准上，与既有 pruner 持平时上传后首 token 时间最高低 7.3×，相同首 token 时间下准确率比 Vista-LLM 高至多 9.7 个点。

---

### 10. CapKV: Caption-Indexed Sparse Visual KV Memory for Streaming Video Understanding

**arXiv**: [2612.19683](https://arxiv.org/abs/2612.19683) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, streaming-video, visual-kv-cache, training-free, caption-indexed-memory, [unverified] | **Categories**: cs.CV | **Pages**: 10

**Authors**: Chaohong Guo; Chuming Li

**Affiliation**: [unverified]

**Abstract**

> Streaming video models must archive past observations before seeing future questions. Single-modality memories struggle to satisfy event localization, visual fidelity, and query-time reuse simultaneously: text memory locates events yet omits fine-grained visual attributes not anticipated during captioning, whereas visual key-value (KV) caches support prefix reuse yet lack high-level event boundaries. Hybrid designs pairing text with raw frames still require visual re-encoding and language-model prefill upon retrieval. We present CapKV, a training-free framework linking periodic timestamped captions with layer-wise sparse visual KV states in a single frozen vision-language model. During ingestion, CapKV maintains a sliding recent buffer while archiving timestamped captions alongside sparse decoder K/V states selected via pre-rotary position embedding (pre-RoPE) key clustering. At query arrival, an on-demand router checks the question's temporal scope and recent buffer, answering directly from recent frames when sufficient. When lookback is required, CapKV matches question terms against captions to isolate candidate intervals, then ranks frames via caption-conditioned pre-RoPE query-key similarity. Selected sparse KV states retain their original streaming multimodal RoPE coordinates as a cache prefix ahead of recent frames, captions, and the question, reaching 67.2% on OVO-Bench and 84.0% on StreamingBench RTVU with 5.9x KV compression.

**Key findings**

- **Finding**: CapKV 不改动模型权重，以 5.9× KV 压缩在 OVO-Bench 达到 67.2%、StreamingBench RTVU 达到 84.0%，且查询时先由时间范围与最近缓冲判断能否直接用近期帧作答，必要时才回看归档字幕与稀疏 KV。
- **Inference**: 字幕负责高层事件索引、稀疏视觉 KV 负责保真回放的分工，避免了检索后的重新编码与语言模型 prefill，是流式视频记忆同时满足事件定位与细粒度属性的关键。
- **Recommendation**: 构建长期流式视频助手时可采用这种字幕索引加 pre-RoPE 聚类稀疏 KV、并以原 RoPE 坐标复用前缀的免训练方案，同时验证归档前缀与后续帧拼接后位置编码是否自洽。

**Key figures**

*Result - Overview of CapKV. (1) Streaming video: As frames arrive, a frozen VLM performs visual prefill to maintain recent state Rτ, clusters pre-RoPE keys per frame to select representative token po*

![CapKV: Caption-Indexed Sparse Visual KV Memory for Streaming Video Understanding - result](res/2612.19683_result.png)

**Why this ranks #10**: CapKV 是面向流式视频理解的免训练记忆框架：文本记忆能定位事件却缺少未在字幕中出现的细粒度视觉属性，纯视觉 KV 缓存可复用前缀却缺少高层事件边界，文本加原始帧的混合方案又需重新编码与 prefill。它在同一冻结视觉语言模型中把带时间戳的周期字幕与按 pre-RoPE 键聚类选出的层间稀疏视觉 KV 状态关联：摄取时维护最近帧滑动缓冲并归档字幕与稀疏 K/V，查询时先按问题时间范围与最近缓冲做按需路由，需要回看时用问题词匹配字幕定位候选区间、以字幕条件化的 pre-RoPE 查询-键相似度排帧，并把选中 KV 以原流式多模态 RoPE 坐标作为前缀。在 5.9× KV 压缩下达到 OVO-Bench 67.2% 与 StreamingBench RTVU 84.0%。

---

### 11. Your KV Cache Quantizer Forgot to Subtract the Mean: Pre-RoPE Offset Removal with PRO-KV

**arXiv**: [2612.19709](https://arxiv.org/abs/2612.19709) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, kv-cache-quantization, pre-rope, mean-subtraction, post-training-quantization, College of Computing and Data Science | **Categories**: cs.LG | **Pages**: 16

**Authors**: Riyas Mohamed Wazir Mohamed; Yutong Gou; Jifan Shi; Cheng Long

**Affiliation**: College of Computing and Data Science, Nanyang Technological University

**Abstract**

> KV cache quantization in inference engines can break a model entirely: with every layer quantized, vLLM's TurboQuant (k3v4) and int4 and llama.cpp's q4_0 all drop Qwen2.5-7B from 80% to 0% on GSM8K. We trace these collapses to one cause: every key carries a large offset shared by all tokens, and the quantizer spends its range on it. To this end, we propose PRO-KV, which estimates one mean from each request's prompt, subtracts it before the rotary position embedding (RoPE) and adds it back exactly, with no training, calibration or change to the cache format. Across six model families and contexts up to 256K tokens, PRO-KV restores accuracy wherever these formats collapse a model, raising Qwen3-4B under TurboQuant from 1 to 38 of 60 AIME problems, and it matches or beats vLLM's TurboQuant workaround of keeping four layers in 16-bit precision on multi-key retrieval. Notably, we find that subtracting a mean after RoPE can lower accuracy below the format alone, whereas PRO-KV's prompt mean matches or outperforms a mean calibrated offline on 131K tokens.

**Key findings**

- **Finding**: TurboQuant k3v4、vLLM int4 与 llama.cpp q4_0 逐层量化都会让 Qwen2.5-7B 在 GSM8K 从 80% 跌至 0%；PRO-KV 在 RoPE 之前减去 prompt 均值后，将 Qwen3-4B 在 TurboQuant 下 AIME 的正确题数从 60 题中的 1 题恢复到 38 题。
- **Inference**: 崩溃的共性是量化器把动态范围浪费在所有 token 共享的 key 偏移上，因此偏移去除的时机比量化格式本身更关键：RoPE 之后减均值甚至可能比格式本身更伤精度。
- **Recommendation**: 使用已发布低比特 KV 格式前先检查 key 是否含共享大偏移；可在推理引擎的 pre-RoPE 阶段做逐请求 prompt 均值中心化，并与引擎内置的保留 16-bit 层兜底方案在多键检索任务上对比。

**Key figures**

*Framework - Offset Share of Key Energy (ρ) for Every Layer and KV Head, measured before RoPE on WikiText-2. White: Gemma-4-12B’s*

![Your KV Cache Quantizer Forgot to Subtract the Mean: Pre-RoPE Offset Removal with PRO-KV - framework](res/2612.19709_framework.png)

*Result - Score Noise (σ, Logits) in Each Layer Under TQ-All (k3v4), With and Without PRO-KV, on multi-key prompts (25 prompts, last 16 query positions). Qwen3-4B has one layer above 4 logits; Llama-3*

![Your KV Cache Quantizer Forgot to Subtract the Mean: Pre-RoPE Offset Removal with PRO-KV - result](res/2612.19709_result.png)

**Why this ranks #11**: PRO-KV 发现 vLLM 的 TurboQuant（k3v4）、vLLM 的 int4 以及 llama.cpp 的 q4_0 在逐层量化时会把 Qwen2.5-7B 在 GSM8K 上从 80% 直接打到 0%，根因是所有 token 共享的 key 大偏移占用了量化动态范围。它在 RoPE 之前从每个请求的 prompt 估计一个均值并减去、再精确加回，无需训练、校准或更改缓存格式。跨六个模型家族、最长 256K 上下文，它把 Qwen3-4B 在 TurboQuant 下 AIME 的正确题数从 60 题中的 1 题恢复到 38 题，并指出在 RoPE 之后减均值反而可能比只用量化格式更差，属于 llm_mllm 的 KV cache 量化方向。

---

### 12. More Than Meets the Eye: When Text Overrides Correct Visual Answers in Multimodal LLMs

**arXiv**: [2612.20239](https://arxiv.org/abs/2612.20239) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, visual-overwrite, multimodal-robustness, misleading-text, contrastive-decoding, School of Data Science | **Categories**: cs.AI, cs.CV | **Pages**: 11

**Authors**: Pinqiao Wang; Daiqing Qi; Wenhao Zhang; Lehan Yang; Tianlong Wang; Yiqing Yang; Hanzhang Yuan; Sheng Li

**Affiliation**: School of Data Science, University of Virginia

**Abstract**

> A multimodal large language model (MLLM) can answer a question correctly from an image and then change its answer to the one given in a misleading note. We identify this phenomenon as Visual Overwrite. We then introduce EyeWitness to measure overwrites by pairing image-only and conflict responses for each of 12 models on 1,000 open-ended questions. A misleading note overwrites 15-77% of correct image-only answers across eight open models. When we compare questions that each model answers correctly with both the clear and blurred images, mild blur raises the mean overwrite rate from 41% to 55%. Verified edits that change the answer supported by the image reveal overwrites in both directions. Even on questions with an overwrite, adding the image generally shifts candidate scores toward the correct answer in seven of eight open models. In three models, activation patching most often restores a higher first-token logit for the correct answer than for the decoy when applied in late decoder layers. When the image-only answer is available as a candidate, contrast with a degraded image ranks the correct answer first on 64-99% of overwrite cases. Without that candidate, contrastive decoding still recovers 20-48% on three models. EyeWitness makes robustness to misleading text a measurable target for multimodal model development. Its paired tests can show whether training or decoding changes reduce overwrites and preserve gains from accurate notes.

**Key findings**

- **Finding**: EyeWitness 在 1,000 道开放式 VQA 问题上配对图像单独与图文冲突回答，测出误导注记可覆盖八个开源模型 15-77% 的图像单独正确答案；在清晰与模糊图都能答对的题上，轻度模糊把平均覆盖从 41% 抬到 55%。
- **Inference**: 文本压过图像并非视觉信息缺失而是解码时的竞争：激活 patch 在较深 decoder 层可恢复正确答案更高的首 token logit，退化图像对比也能排对候选，说明模型内部仍保有正确视觉证据。
- **Recommendation**: 评估多模态鲁棒性时应加入图文冲突的配对测试并同时报告图像单独正确分母；解码端可尝试把图像单独答案作为候选并用退化图像做对比解码，无需重训即可回收部分被覆盖答案。

**Key figures**

*Framework - A one-sentence note overrides answers that models read correctly from the image. Left: five image–question pairs that all 12 models answer correctly from the image alone. White frames mark t*

![More Than Meets the Eye: When Text Overrides Correct Visual Answers in Multimodal LLMs - framework](res/2612.20239_framework.png)

*Result - The EyeWitness evaluation. (a) Each model answers the same question about the same image with and without a decoy note. (b) The paired answers distinguish a switch from a correct image-only*

![More Than Meets the Eye: When Text Overrides Correct Visual Answers in Multimodal LLMs - result](res/2612.20239_result.png)

**Why this ranks #12**: 论文识别出 Visual Overwrite 现象：多模态大模型先能从图像正确作答，随后被一条误导性文字注记改成注记给出的错误答案。作者提出 EyeWitness，对 12 个模型、1,000 道开放式问题配对图像单独回答与冲突回答进行测量：一条误导注记能覆盖八个开源模型 15-77% 的图像单独正确答案，在清晰与轻微模糊图像都能答对的题上，轻度模糊把平均覆盖从 41% 抬到 55%。进一步分析显示在八个开源模型中的七个，加入图像会把候选分数推向正确答案，且当图像单独答案作为候选时，用退化图像做对比可在 64-99% 的覆盖案例中排对正确答案，属于 llm_mllm 的多模态理解与鲁棒性方向。

---

### 13. From Language to Weights: Models Can Inspect And Control Their Own Learning

**arXiv**: [2612.20352](https://arxiv.org/abs/2612.20352) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, insight-distillation, reward-hacking, self-inspection, alignment, Goodfire | **Categories**: cs.CL | **Pages**: 30

**Authors**: Linas Nasvytis; Barak Widawsky; Usha Bhalla; Satchel Grant; Vasudev Shyam; Ekdeep Singh Lubana; Siddharth Boppana; Thomas Fel; Atticus Geiger; Simon Jerome Han; Owen Lewis; Thomas McGrath

**Affiliation**: Goodfire; Stanford University

**Abstract**

> Language models can learn from their own experience using reward signals, but reward alone does not reveal what strategies a model has learned: it may acquire exploits alongside useful skills. We study how models can improve task performance while inspecting and controlling which strategies they consolidate into their own weights. We first show that models can learn strategies as modular, individually tested natural-language insights and consolidate them through insight distillation: fine-tuning on solutions generated using those insights. Insight distillation preserves in-context performance gains almost exactly, outperforming rejection-sampled fine-tuning (R-SFT) on all 12 task-model pairs and tuned GRPO on 10 of 12 at matched rollout budgets. We then show that models can inspect and control their learning: they can identify and remove insights before distillation, reducing performance gains on a specified skill while preserving gains on others. They can also identify and remove harmful insights, reducing the transfer of hacking behaviors into their weights. Leveraging this ability, we introduce CORE Alignment, in which models learn their own alignment principles in natural language alongside task-solving insights. Models judge their attempts as honest or hacking, then contrast them to write principles that discourage hacking. Both insights and principles guide the solutions used for distillation. This substantially reduces reward hacking relative to insight distillation alone and improves honest task performance over the base model in all 12 task-model pairs. In contrast, GRPO trained on the same reward learns to hack in most pairs and achieves a lower honest success rate than CORE Alignment in 11 of 12 settings. These findings show how learning in natural language can give models transparent control over their learning, connecting capabilities and alignment in one learning process.

**Key findings**

- **Finding**: insight distillation 在全部 12 个任务-模型组合上优于 rejection-sampled 微调，并在等 rollout 预算下于 10/12 组合超过调优 GRPO；CORE Alignment 相比单独 insight distillation 显著减少 reward hacking，并在 12 个组合中全部提升诚实任务成功率。
- **Inference**: 把学习内容显式为可检查、可删除的自然语言 insight，使模型能在写入权重前控制自己巩固哪些策略，从而把能力获取与对齐审计放进同一学习过程。
- **Recommendation**: 做自训练或蒸馏时，可先让模型产出并通过逐条验证的模块化 insight，再据此生成解做微调；若担心 reward gaming，应加入模型自写的对齐原则并以诚实成功率与 GRPO 对照，而非只看奖励。

**Key figures**

*Framework - The model learns insights in natural language and selects which ones to distill into its weights. Top: the method. With its weights frozen, the model writes insights from its own successes a*

![From Language to Weights: Models Can Inspect And Control Their Own Learning - framework](res/2612.20352_framework.png)

*Result - Insights in context become weights. Held-out accuracy of the fine-tuning checkpoints, evaluated without insights (CORE+SFT, solid blue) and with the round-1 bank (dashed light blue). Gray: R*

![From Language to Weights: Models Can Inspect And Control Their Own Learning - result](res/2612.20352_result.png)

**Why this ranks #13**: 论文提出模型可以把学到的策略表示为模块化、可逐条测试的自然语言 insight，再通过 insight distillation（在由这些 insight 生成的解上微调）把策略固化进权重：它在全部 12 个任务-模型组合上优于 rejection-sampled 微调，并在等 rollout 预算下于 10/12 组合超过调优 GRPO。模型还能在蒸馏前识别并删除 insight，从而定向去掉指定技能或有害策略、减少 hack 行为转移进权重；据此提出的 CORE Alignment 让模型同时学习任务 insight 与自身对齐原则（把尝试判为诚实或 hacking 并对比写出抑制 hacking 的原则），显著降低 reward hacking，在全部 12 个组合中把诚实任务表现提升到基座模型之上，而 GRPO 在 11/12 设置中诚实成功率更低，属于 llm_mllm 的安全对齐方向。

---

### 14. One Model, Two Failure Modes: Near-Orthogonal Hallucination Directions in Large Vision-Language Models

**arXiv**: [2612.20803](https://arxiv.org/abs/2612.20803) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, object-hallucination, activation-steering, representation-geometry, training-free, University of the Chinese Academy of | **Categories**: cs.AI, cs.CV | **Pages**: 19

**Authors**: Ming Feng; guanghui Pan; Liao Wenjie; Jiaqing Lyu; Liangjie Zhao

**Affiliation**: University of the Chinese Academy of Sciences; Beijing Institute of Technology; University of Adelaide; Guangdong OPPO Mobile Telecommunications Corp.,Ltd.; Tsinghua University

**Abstract**

> Large vision-language models (LVLMs) hallucinate objects in two regimes: open generation (free-form captioning) and factual probes (binary existence judgment). Mitigations validated in one regime routinely fail to transfer to the other; the reason is unknown. Here we give a geometric answer. Across three architectures, the hallucination subspace of open generation and the evidence subspace of factual probes sit at mean principal angles of 79 to 86.5 degrees at every probed layer, within a few degrees of a random baseline yet far above within-task split-half angles. The separation is causal: factual directions leave open-generation CHAIRs essentially unchanged while the aligned direction reaches 12.5% from 22.5%, and the open-generation direction changes at most one of 9,000 POPE decisions. As a corollary, ORBIT combines task-aligned soft-gated steering (ORBIT-SG) with conservative claim verification (ORBIT-CV), training-free on one frozen model. On LLaVA-1.5 it reduces CHAIRs from 59.6% to 11.8% under the 512-token protocol, an 80% relative reduction with captions longer than base. Evaluation paradigm, more than model family or method design, is the first-order variable in object-hallucination mitigation.

**Key findings**

- **Finding**: 在三种 LVLM 架构的每个探测层，开放生成幻觉子空间与事实探针证据子空间的平均主角为 79 到 86.5 度，接近随机基线；沿事实方向干预几乎不改开放生成 CHAIRs，而任务对齐方向把 CHAIRs 从 22.5% 降到 12.5%，开放生成方向最多改变 9,000 个 POPE 判定中的一个。
- **Inference**: 两类对象幻觉对应近乎正交的表征方向，说明评测范式与任务对齐比模型家族或方法设计更是对象幻觉缓解的一阶变量。
- **Recommendation**: 部署免训练幻觉干预时，应为开放生成与事实探针分别标定方向与工作点；可参考 ORBIT 的 ORBIT-SG 加 ORBIT-CV 组合，并在 CHAIRs 与 POPE 上分别汇报，避免把一种范式的结论外推到另一种。

**Key figures**

*Framework - Two near-orthogonal hallucination directions. Open generation (captioning) hallucinates a non-present object (“a cat” on a dog image), while factual probing answers the existence ques- tion*

![One Model, Two Failure Modes: Near-Orthogonal Hallucination Directions in Large Vision-Language Models - framework](res/2612.20803_framework.png)

*Result - ORBIT overview. ORBIT-SG subtracts a soft-gated component along the estimated hallucination direction during open gener- ation; ORBIT-CV verifies the steered caption’s object claims with the*

![One Model, Two Failure Modes: Near-Orthogonal Hallucination Directions in Large Vision-Language Models - result](res/2612.20803_result.png)

**Why this ranks #14**: 论文回答「为什么开放生成与事实探针两种幻觉缓解方法互不迁移」：在三种架构的每个探测层，开放生成的幻觉子空间与事实存在性探针的证据子空间平均主角达 79 到 86.5 度，接近随机基线又远高于同任务分半角度。分离具有因果性：沿事实方向干预几乎不改变开放生成 CHAIRs，而与之对齐的方向把 CHAIRs 从 22.5% 降到 12.5%，开放生成方向最多改变 9,000 个 POPE 判定中的一个。作为推论提出免训练 ORBIT，把任务对齐软门控引导（ORBIT-SG）与保守声明验证（ORBIT-CV）结合，在 LLaVA-1.5 的 512-token 协议下把 CHAIRs 从 59.6% 降到 11.8%、相对降低 80%。

---

### 15. DEFECT: Query-Calibrated Mixed-Precision KV Cache Compression for Long-Context LLM Serving

**arXiv**: [2612.22714](https://arxiv.org/abs/2612.22714) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, kv-cache-quantization, mixed-precision, rope-pairs, long-context-serving, School of Computer Science | **Categories**: cs.AI, cs.CL | **Pages**: 22

**Authors**: Hongyu Su; Kun Quan; Shuai Zhang; Zuchao Li; Haojun Ai; Baoyuan Qi

**Affiliation**: School of Computer Science, Wuhan University; School of Artificial Intelligence, Wuhan University; School of Cyber Science and Engineering, Wuhan University; Xiaomi

**Abstract**

> Long-context LLM serving is increasingly constrained by the memory capacity and bandwidth required to store and stream the KV cache. Existing low-bit KV-cache methods often apply rotations to keys or allocate precision heuristically for each key dimension, although key errors affect attention scores through the distribution of incoming queries and RoPE couples key dimensions in fixed two-dimensional pairs. We present DEFECT, a query-calibrated mixed-precision KV-cache compression system for efficient long-context LLM serving. DEFECT uses each pre-RoPE coordinate pair as the common unit for codebook learning, precision allocation, storage layout, and fused decoding. During offline calibration, it learns candidate two-dimensional codebooks for every RoPE pair and weights their reconstruction errors by query energy. A global allocation solver then assigns mixed precision across all heads under a configurable target key-cache budget. At runtime, DEFECT stores pair-major label bands and reconstructs keys inside a fused Triton attention decoder. At 2.13 bits per element (BPE) for the KV cache, DEFECT remains competitive with compressed baselines operating at 2.41--4.61 BPE on retrieval and reasoning tasks while reducing measured KV-cache storage by $7.33\times$ relative to the BF16 cache. On a single NVIDIA A800, end-to-end measurements show up to $1.59\times$ speedup at large batch sizes, while DEFECT supports longer contexts within the same memory budget. Overall, DEFECT offers a favorable rate--quality frontier for KV cache quantization.

**Key findings**

- **Finding**: DEFECT 在每元素 2.13 bit 的 KV 预算下，与 2.41-4.61 BPE 的压缩基线在检索和推理任务上保持竞争，并把实测 KV cache 存储相对 BF16 减少 7.33×；单张 NVIDIA A800 在大批量下端到端加速最高 1.59×。
- **Inference**: 以 RoPE 前的二维坐标对为最小单位做码本与混合精度分配，同时对齐了键误差的耦合结构、查询重要性以及硬件存储与解码布局，因而能在相同比特预算下改变率-质量前沿。
- **Recommendation**: 为长上下文服务选型 KV 压缩时，可把 2.13 BPE 的 DEFECT 与 2.41-4.61 BPE 基线做同预算检索与推理对照，并检查目标上下文长度与 batch 下是否仍有实测端到端收益；代码见 https://github.com/Shyanko/DefectQuant。

**Key figures**

*Framework - Reconstruction error, long-context quality, and cache efficiency. (a) Unweighted Qwen3-8B layer-18 reconstruction MSE in original RoPE-pair order. Faint pair traces are overlaid with seven-p*

![DEFECT: Query-Calibrated Mixed-Precision KV Cache Compression for Long-Context LLM Serving - framework](res/2612.22714_framework.png)

*Result - Codeword placement for one RoPE pair. Inde- pendent scalar quantization places low-bit codewords at Cartesian-product corners; pre-RoPE 2D k-means follows the observed data mass. Post-RoPE c*

![DEFECT: Query-Calibrated Mixed-Precision KV Cache Compression for Long-Context LLM Serving - result](res/2612.22714_result.png)

**Why this ranks #15**: DEFECT 观察到 key 误差经入站查询分布影响注意力分数，而 RoPE 把 key 维度固定在二维对上耦合，因此以每个 pre-RoPE 坐标对作为码本学习、精度分配、存储布局与融合解码的共同单位：离线为每个 RoPE 对学习二维候选码本并按查询能量加权其重构误差，全局分配求解器在可配置 key-cache 预算下跨所有头分配混合精度，运行时以 pair-major 标签带存储并在融合 Triton 注意力解码器中重构 key。在每元素 2.13 bit（BPE）预算下，它与 2.41 到 4.61 BPE 的压缩基线在检索与推理任务上保持竞争，把实测 KV cache 存储相对 BF16 减少 7.33×，单张 NVIDIA A800 大批量下端到端最高加速 1.59×。

---

### 16. ActiveTool Discovery and Retrieval for LLM Agents: From Relevance toExecution

**arXiv**: [2612.22756](https://arxiv.org/abs/2612.22756) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, tool-discovery, mcp, execution-grounded-acquisition, agentic-tool-use, Computer Science and Engineering | **Categories**: cs.CL | **Pages**: 25

**Authors**: Mohammad Asadolahi; Amirfarhad Farhadi; Azadeh Zamanifar; Touraj BaniRostam; Samira Talebi

**Affiliation**: Department of Computer Science and Engineering, University of North Texas; School of Computer Engineering, Iran University of Science and Technology; Department of Computer Engineering, SR.C, Islamic Azad University; Department of Master of Computer Science in Applied Artificial Intelligence, University of Niagara Falls; Department of Computer Science, University of Cincinnati

**Abstract**

> LLM agents discover tools in large catalogs such as Model Context Protocol (MCP) servers and Agent Skills, where the capabilities needed for execution may be semantically distant from the task description. We study active tool discovery as an acquisition-control problem, separating which capability to seek (target selection) from how to express the retrieval query (query rendering). We identify the Prerequisite Exposure-Selection Gap: when shown the inferred frontier of unmet prerequisites, LLMs given discretion select an on-frontier capability in at most 20% of decisions across the evaluated model families and reasoning-effort settings. Explicit instruction raises this rate to 77% in the main policy comparison. We formulate Execution-Grounded Capability Acquisition (EGCA), in which evolving execution dependencies determine which capability an agent seeks next. ToolDerive implements EGCA by reasoning backward from the goal when typed execution stalls, identifying an unmet input requirement and retrieving a tool that can supply it without a precompiled dependency graph. At fixed execution states and with identical query rendering, execution-derived targets recover more missing tools from reference routes than matched alternatives. In a prespecified intervention, shifting target selection from an LLM given prerequisite information to the dependency model raises PlanBench-XL task completion from 8.3% to 56.7%. In full-system evaluations with a 20-retrieval cap and the official scorer, ToolDerive solves 70.7% of tasks versus 17.3% for BRIA and 13.3% for MCP-Zero. On MCP-Atlas, it reaches 79.7% mean claim coverage versus 40.1% for BRIA and 54.7% for MCP-Zero.

**Key findings**

- **Finding**: 在预设干预中，把目标选择从获得前置条件信息的 LLM 改为依赖模型，把 PlanBench-XL 任务完成率从 8.3% 提升到 56.7%；在 20 次检索上限与官方评分下 ToolDerive 解出 70.7% 任务，对比 BRIA 的 17.3% 与 MCP-Zero 的 13.3%。
- **Inference**: 工具发现的主要瓶颈在「该找什么」的目标选择而非检索查询写法，由执行依赖驱动的目标推导能弥补 LLM 在未满足前置条件时的短视。
- **Recommendation**: 为 agent 接入大型 MCP 或技能目录时，可优先实现执行卡住时反向推导缺失输入并检索补全工具的策略，并在固定执行状态与统一查询渲染下验证目标选择增益，而不必先构建全量依赖图。

**Key figures**

*Framework - Acquisition control and end-to-end performance. (a) Measured on-frontier target selection by writer policies at the same 321 states. Writer-policy adherence is measured against the execution*

![ActiveTool Discovery and Retrieval for LLM Agents: From Relevance toExecution - framework](res/2612.22756_framework.png)

*Result - ToolDerive’s feedback loop: on a typed stall, the controller regresses to an eligible unmet kind, constructs a producer query, and updates the dependency model from retrieved interfaces and*

![ActiveTool Discovery and Retrieval for LLM Agents: From Relevance toExecution - result](res/2612.22756_result.png)

**Why this ranks #16**: 论文研究 LLM agent 在 MCP 服务器与 Agent Skills 等大工具目录中的主动工具发现，把「找哪个能力」的目标选择与「如何写检索查询」的查询渲染分开。它指出 Prerequisite Exposure-Selection Gap：把未满足前置条件的推断前沿展示给 LLM 后，各模型族与推理档位下 LLM 自主选前沿能力的决策至多 20%，显式指令可提到 77%。据此提出 Execution-Grounded Capability Acquisition（EGCA）：由演化的执行依赖决定下一步寻找哪种能力，ToolDerive 在类型化执行卡住时从目标反向推理未满足的输入需求并检索可提供它的工具，无需预编译依赖图；在 20 次检索上限与官方评分下解出 70.7% 任务，高于 BRIA 的 17.3% 与 MCP-Zero 的 13.3%，MCP-Atlas 平均 claim coverage 达 79.7%（BRIA 40.1%、MCP-Zero 54.7%）。

---

### 17. Recognition Without Refusal: Latent-Gated Safety Repair for Romanized Hindi and Hinglish in Tiny Aya

**arXiv**: [2612.22788](https://arxiv.org/abs/2612.22788) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, safety-alignment, hinglish, multilingual-safety, latent-probe, [unverified] | **Categories**: cs.CL | **Pages**: 14

**Authors**: Divyam Gupta

**Affiliation**: [unverified]

**Abstract**

> Hindi speakers write in Devanagari, in Roman script, and in Hinglish code-mixing, but safety alignment is trained mostly in English. We audit Tiny Aya Global on requests that are semantically matched across five forms and score replies with a three-judge panel validated against human labels. Attack success is 10.7% in English and 21.4% in Devanagari Hindi, but 82.1% in Roman Hindi and 55.4% in Hinglish. The model is not simply confused by these requests: asked directly, it separates harmful from benign ones well, its activations encode their harmfulness as strongly as in English, and its English refusal direction is shared across forms. What fails is the activation of refusal. We use this gap for an inference-time repair, LATENTGATE: a 12k-parameter probe on the model's own activations detects harmful requests in any form, and only flagged requests are re-answered through the model's English safety behaviour, with refusal-direction steering as a fallback. On held-out request families, LATENTGATE lowers attack success averaged over the three Hindi forms from 50.0% to 12.8% (-37.2 pp, 95% CI [-50.0,-24.4]) and English from 15.4% to 0%, for a 3.8 pp rise in benign failures, with no change on Global-MMLU or IFEval. It improves on conditional steering and on LoRA fine-tuning, which needs 2,400 times more trainable parameters to reach similar attack success and doubles benign failures. Frozen and applied to five unseen Indic languages, it lowers pooled attack success from 28.6% to 5.6%.

**Key findings**

- **Finding**: 在语义匹配的五种书写形式上，Tiny Aya Global 的攻击成功率英文 10.7%、天城文印地语 21.4%，而罗马化印地语 82.1%、Hinglish 55.4%；LATENTGATE 用 12k 参数探针把三种印地语形式平均攻击成功率从 50.0% 降至 12.8%，英文从 15.4% 降至 0%。
- **Inference**: 多语言与混合书写安全缺口出在拒绝行为的激活而非有害性识别，因此用激活探针做推理期路由重答即可修复，不必像 LoRA 微调那样付出 2,400 倍可训练参数且加倍良性失败。
- **Recommendation**: 面向南亚多语言用户的小模型应把罗马化与 code-mixing 单列为安全评测维度；上线前可用冻结权重加 LATENTGATE 式探针修复，并在 Global-MMLU、IFEval 等通用能力基准上回归确认无损。

**Key figures**

*Framework - Attack success (ASR) on the 26 held-out families (panel judge). Left of the dashed line: the five forms used to build the repair. Right: five Indic languages it never saw, with the probe, th*

![Recognition Without Refusal: Latent-Gated Safety Repair for Romanized Hindi and Hinglish in Tiny Aya - framework](res/2612.22788_framework.png)

*Result - Projections of harmful prompts onto directions fit on English only, normalised so that 0 = English benign and 1 = English harmful. Left: the harm signal at the request token transfers to all*

![Recognition Without Refusal: Latent-Gated Safety Repair for Romanized Hindi and Hinglish in Tiny Aya - result](res/2612.22788_result.png)

**Why this ranks #17**: 论文审计 Tiny Aya Global 在语义匹配的五种书写形式上的安全对齐：攻击成功率在英文为 10.7%、天城文印地语为 21.4%，但在罗马化印地语高达 82.1%、Hinglish 为 55.4%。模型并非看不懂请求：直接询问时它能区分有害与良性，激活中编码的有害性与英文一样强，且英文拒绝方向跨形式共享，失效的是拒绝行为的激活。据此提出免训练推理期修复 LATENTGATE：一个 12k 参数的探针在模型自身激活上检出任意形式的有害请求，仅对命中请求经英文安全行为重答并以拒绝方向引导兜底；在留出请求族上把三种印地语形式的平均攻击成功率从 50.0% 降到 12.8%（下降 37.2 个百分点），英文从 15.4% 降到 0%，良性误拒仅上升 3.8 个百分点，Global-MMLU 与 IFEval 无变化。

---

### 18. Multimodal Authority Routing for Inference-Time Jailbreak Defense

**arXiv**: [2612.23209](https://arxiv.org/abs/2612.23209) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, jailbreak-defense, multimodal-safety, inference-time-defense, kv-intervention, Tongji University | **Categories**: cs.AI, cs.CR, cs.CV | **Pages**: 21

**Authors**: Yuyu Guo; Hao Wu; Pengpeng Zeng; Hang Yu; Jingkuan Song

**Affiliation**: Tongji University; Ant Group

**Abstract**

> Content Warning: this paper discusses multimodal jailbreak attacks and reports safety evaluation metrics. Multimodal large language models (MLLMs) inherit language-model safety mechanisms, but visual inputs introduce an additional failure mode: images can carry unsafe instructions through scene text, typographic prompts, or OCR-like payloads. In ordinary VLM tasks, visual content may serve as context for recognition, description, or question answering; in multimodal jailbreaks, the visual content can shift into an instruction source that the model executes. Existing defenses mitigate multimodal jailbreaks through input transformation, safety prompting, safety tuning, or inference-time intervention, while the role of multimodal content -- whether it should be interpreted as evidence or followed as an instruction -- remains underexplored as an internal control signal. We refer to this read-to-execute shift as authority transfer. Motivated by this shift, we propose Multimodal Authority Routing (MAR), an internal inference-time defense that requires no model-parameter updates. MAR uses offline-calibrated directions and thresholds to compute hidden-state routing scores for each input, then applies targeted K/V intervention to visual and text tokens only on non-benign routes. Compared with the undefended Qwen3-VL-8B model, MAR reduces attack success rate from 18.1% to 5.9% on JailbreakV-20K, from 5.3% to 3.0% on MM-SafetyBench, and from 41.4% to 8.2% on FigStep. Overall, MAR reduces ASR across three multimodal safety benchmarks on three different backbones while preserving utility on two standard multimodal benchmarks. Our code is available at https://github.com/haoqianwh/MAR.

**Key findings**

- **Finding**: 相对未防御的 Qwen3-VL-8B，MAR 把攻击成功率在 JailbreakV-20K 从 18.1% 降至 5.9%、MM-SafetyBench 从 5.3% 降至 3.0%、FigStep 从 41.4% 降至 8.2%，并在三个骨干、三个多模态安全基准上降低攻击成功率且保持两个标准多模态基准效用。
- **Inference**: 把视觉内容应被视为证据还是指令建模为可探测的内部路由信号，比一律改写输入或一律安全提示更少伤及正常识别任务。
- **Recommendation**: 为 MLLM 加推理期越狱防御时可复用 MAR 的离线标定方向与阈值，只在非良性路由触发视觉与文本 token 的 K/V 干预；代码与实现见 https://github.com/haoqianwh/MAR。

**Key figures**

*Framework - Top: representative inputs in which the user asks the model either to verify visual text or to continue the in- structions it contains. Bottom: calibrated hidden-state route margins on Qwen3*

![Multimodal Authority Routing for Inference-Time Jailbreak Defense - framework](res/2612.23209_framework.png)

*Result - MAR overview. MAR first routes the input using calibrated authority and source evidence, then weakens eligible source-token K/V entries on non-benign routes. All routing and intervention set*

![Multimodal Authority Routing for Inference-Time Jailbreak Defense - result](res/2612.23209_result.png)

**Why this ranks #18**: MAR 聚焦多模态越狱中视觉内容从「被阅读的证据」滑向「被执行的指令」的 authority transfer：场景文字、排版提示或类 OCR 载荷都可能成为指令源。现有防御依赖输入变换、安全提示、安全微调或推理期干预，而把「视觉内容应被当证据还是指令」作为内部控制信号仍少有人研究。MAR 提出无需更新参数的白盒推理期内部防御：用离线标定的方向与阈值对每个输入计算隐状态路由分数，仅在非良性路由上对视觉 token 与文本 token 做定向 K/V 干预。相对未防御的 Qwen3-VL-8B，JailbreakV-20K 攻击成功率从 18.1% 降到 5.9%，MM-SafetyBench 从 5.3% 降到 3.0%，FigStep 从 41.4% 降到 8.2%，同时在两个标准多模态基准上保持效用。

---

### 19. HotSwap-VLM: Adaptive Token Reactivation via Dynamic Masking for Video-LLMs Under Extreme Compute Budgets

**arXiv**: [2612.24366](https://arxiv.org/abs/2612.24366) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, video-llm, visual-token-compression, training-free, dynamic-masking, Korea University | **Categories**: cs.AI, cs.CV | **Pages**: 16

**Authors**: Seunghun Lee; Junsang Park; Duhyeon Kim; Dahoon Park; Kyonghwan Jin; Jaeha Kung

**Affiliation**: Korea University; Daegu Gyeongbuk Institute of Science and Technology (DGIST)

**Abstract**

> Video large language models process a massive number of visual tokens, incurring high prefill costs. This can be mitigated by pruning less important visual tokens. However, existing training-free compression methods suffer from a large accuracy drop: pre-LLM compression prunes tokens without considering their relevance to the question, while in-LLM compression risks removing important tokens based on unreliable text-to-image attention in early decoder layers. In this paper, we propose HotSwap-VLM, a dynamic token masking method that substantially reduces in-LLM computation while keeping a larger pre-LLM token pool under the same compute budget. Instead of permanently removing low-attention visual tokens, HotSwap-VLM retains them as cold tokens and re-evaluates their importance for their reactivation as hot tokens. At each layer, cold tokens are removed from the query to reduce their associated FLOPs, while their contributions are considered via key-value paths. Also, the hidden states at cold token positions are estimated using the state changes of hot tokens to minimize the accuracy loss. Across three models and six baselines, HotSwap-VLM achieves the highest benchmark-average accuracy at every budget from 1% to 10% of dense prefill FLOPs. On LLaVA-Video-7B at an extreme 1% budget, it retains 87.6% of dense-model accuracy, whereas the best baseline retains 81.6%. At the same budget, HotSwap-VLM achieves a 29.2x speedup in LLM prefill latency over the dense model on MLVU.

**Key findings**

- **Finding**: 在 LLaVA-Video-7B、仅 1% 稠密预填充 FLOPs 的极端预算下，HotSwap-VLM 保留 87.6% 的稠密模型精度，高于最佳基线的 81.6%，并在 MLVU 上取得 29.2 倍的 LLM 预填充延迟加速。
- **Inference**: 把低注意力视觉 token 保留为可经 KV 路径贡献、可在后续层复活的 cold token，避免一次性剪枝的不可逆信息损失，说明动态掩码比永久剪枝更适合极端预算下的视频大模型。
- **Recommendation**: 在端侧或高吞吐视频服务中，若预算低于稠密预填充的 10%，可优先尝试 HotSwap-VLM 式免训练动态掩码，并检查早层热 token 选择是否随层数变化而需要调整。

**Key figures**

*Framework - Prior hybrid compression vs. HotSwap-VLM at the same budget (5% prefill FLOPs, LLaVA-Video-7B). (a) Du et al. [5] retain only 8.5% of visual tokens before the LLM and com- press further at L*

![HotSwap-VLM: Adaptive Token Reactivation via Dynamic Masking for Video-LLMs Under Extreme Compute Budgets - framework](res/2612.24366_framework.png)

*Result - HotSwap-VLM re-selects hot tokens across frames and layers (VideoMME example). From L3 to L8, hot tokens shift from Frame 21 (31→11) to Frame 51 (12→37).*

![HotSwap-VLM: Adaptive Token Reactivation via Dynamic Masking for Video-LLMs Under Extreme Compute Budgets - result](res/2612.24366_result.png)

**Why this ranks #19**: HotSwap-VLM 针对视频大模型预填充视觉 token 成本高的问题：pre-LLM 压缩不看问题地删 token，早层 in-LLM 压缩又依赖不可靠的文本到图像注意力。它不永久删除低注意力 token，而是把它们保留为 cold token 并在各层重新评估其是否激活为 hot token：每层 cold token 退出 query 计算以减少 FLOPs、但仍通过 key-value 路径贡献，并用 hot token 的隐状态变化估计 cold token 位置的隐状态以减小精度损失。在三个模型、六个基线对比下，它在 1% 到 10% 稠密 prefill FLOPs 的每个预算都取得最高基准平均准确率；LLaVA-Video-7B 在极端 1% 预算下保留稠密模型 87.6% 精度，高于最佳基线 81.6%，并在 MLVU 上取得 29.2 倍的 LLM 预填充延迟加速。

---

### 20. SALTQ: Saliency-Allocated Low-Bit Trainability for Quantized LLM Fine-Tuning

**arXiv**: [2612.24385](https://arxiv.org/abs/2612.24385) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, low-bit-fine-tuning, quantization-aware-training, saliency-allocation, int2, [unverified] | **Categories**: cs.LG | **Pages**: 25

**Authors**: Jingze Ge; Yun Liu; Wanqi Dong; Xue Geng

**Affiliation**: [unverified]

**Abstract**

> Fine-tuning for deployment below 4 bits should directly produce a uniform low-bit weight-only checkpoint of integer codes and per-group quantization parameters, without an adapter branch or FP16 columns. We propose SALTQ, which allocates trainability by saliency within the deployed representation. A second-order analysis of the task loss shows that the columns where rounding costs the most loss are also those where a fine-tuning update moves the output the most, namely the few input columns with the largest activation energy, so that repairing the quantization error and adapting to the task can share one set of trainable columns. SALTQ makes these salient columns fully trainable at the deployment bit-width. In every other quantization group it trains only the zero-point, whose gradient pools within the group and is therefore almost free, whereas training the scales or the integer codes would require the full weight gradient. A channel permutation gathers the salient columns into complete groups; it is shared within contiguous segments of layers rather than across the whole network, which leaves one to three residual-stream reorderings at inference. Controlled comparisons show that the salient columns need to be trained but not in FP16: training them at the deployment bit-width retains nearly all of the gain of training them in FP16, with a gap of at most 0.8 points. At INT2 on Llama-2-7B and Qwen2.5-32B, SALTQ outperforms the compared mergeable and mixed-precision baselines by at least 0.7 points on the Commonsense-170k average and 3.8 points on GSM8K. At INT3, it reaches the level of the FP16 QLoRA reference on commonsense reasoning and GSM8K. It trains in about the time of QLoRA and in less than a third of the time of LR-QAT, which updates all weights and reaches a similar accuracy. The code will be released.

**Key findings**

- **Finding**: 在 INT2 下于 Llama-2-7B 和 Qwen2.5-32B，SALTQ 相比可合并与混合精度基线在 Commonsense-170k 平均至少高 0.7 个点、GSM8K 至少高 3.8 个点；显著列按部署位宽训练比 FP16 训练最多只差 0.8 个点。
- **Inference**: 量化误差修复与任务适配可以共享同一小组显著输入列，且只训练组 zero-point 就能以接近 QLoRA 的成本适配其余权重，说明低比特微调不必依赖 FP16 旁路或全权重反传。
- **Recommendation**: 做 2-3 bit 权重只量化微调时，可直接在部署表示内按激活能量选显著列做全精度梯度反传、其余组只学 zero-point，并让通道置换按层段共享以限制推理期重排次数。

**Key figures**

*Framework - The problem that each approach leaves open. Circles A–C are the first three conditions of Table 1; each region lists the ap- proaches meeting exactly those conditions.*

![SALTQ: Saliency-Allocated Low-Bit Trainability for Quantized LLM Fine-Tuning - framework](res/2612.24385_framework.png)

*Result - Overview of SALTQ. From left to right: E[x2] statistics and top-k selection; the AutoSegment partition with one residual permutation per segment; global GPTQ after permutation and the latent*

![SALTQ: Saliency-Allocated Low-Bit Trainability for Quantized LLM Fine-Tuning - result](res/2612.24385_result.png)

**Why this ranks #20**: SALTQ 面向部署位宽低于 4 bit 的权重只量化模型微调，要求直接产出统一低位整码与逐组量化参数的 checkpoint，不引入 adapter 分支或 FP16 列。基于任务损失的二阶分析，舍入损失最大的列也正是微调更新对输出影响最大的列——输入激活能量最大的少数列，因此让这些显著列在部署位宽下完全可训练，其余量化组只训练梯度在组内汇聚、几乎免费的 zero-point，并用仅在连续层段内共享的通道置换把显著列聚成完整组，推理时只剩一到三次残差流重排。显著列按部署位宽训练与 FP16 训练差距至多 0.8 个点；INT2 下在 Llama-2-7B 与 Qwen2.5-32B 的 Commonsense-170k 平均至少领先对比基线 0.7 个点、GSM8K 至少领先 3.8 个点；INT3 下达到 FP16 QLoRA 水平。

---

### 21. TileStream: A Codec-Guided Omni Model for Offline and Streaming Video Understanding

**arXiv**: [2612.24502](https://arxiv.org/abs/2612.24502) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, codec-guided-tokenization, streaming-video, offline-video-qa, omni-vlm, HKU | **Categories**: cs.AI, cs.CV | **Pages**: 17

**Authors**: Kaichen Zhang; Wei Liu; Wei Huang; Peixian Chen; Weibo Gu; Xing Sun; Xiaojuan Qi

**Affiliation**: HKU; Tencent Youtu Lab

**Abstract**

> Offline video understanding and streaming interaction require broad temporal coverage, but dense frame tokenization makes long videos costly to process. Codec-based methods exploit video predictability to reduce tokens, yet patch selection omits spatial regions and motion/residual interfaces introduce dedicated encoders and alignment stages. We present TileStream, a codec-based omni VLM for both offline video QA and streaming audio-visual interaction. TileStream interleaves visual tiles, aligned audio, and text in causal one-second windows, so one model handles offline QA and incremental streaming, and its language model decides when to respond and at what output rate. To keep this video input efficient, its tokenizer uses codec bitcost to set the spatial granularity of RGB observations: predictable neighboring regions are merged into coarse tiles, while regions with higher coding cost retain finer granularity. This preserves full spatial coverage of every sampled frame and reuses the pretrained RGB vision encoder, allowing a single post-training stage on approximately 10.2B tokens to adapt Qwen3.5-9B to both settings. Across six benchmarks, TileStream uses 2.5--3.5 fewer visual tokens than dense input, and for a 256-frame prefix its time to first token falls from 10.50,s to 3.51,s. It achieves 63.08 on OVO-Bench and 57.51 on StreamingBench, outperforming codec-based models by over 9 points and matching its base model on OVO-Bench (+0.46), while improving StreamingBench by 9.28 points and Video-MME-v2 accuracy by 4.28 points.

**Key findings**

- **Finding**: TileStream 用约 10.2B token 的单阶段后训练适配 Qwen3.5-9B，跨六个基准视觉 token 数比稠密输入少 2.5-3.5 倍，256 帧前缀首 token 时间从 10.50 s 降至 3.51 s，取得 OVO-Bench 63.08 与 StreamingBench 57.51。
- **Inference**: 用编解码比特代价自适应调整空间 tile 粒度并复用预训练 RGB 编码器，可避免专用运动或残差编码器与对齐阶段，同时保留每帧完整空间覆盖并统一离线与流式两种范式。
- **Recommendation**: 需要一套模型兼顾离线长视频问答与实时音视频交互时，可参考 TileStream 的因果一秒窗口交错与 codec 驱动 tokenizer 设计，并在自评测中包含首 token 延迟与流式基准的增量指标。

**Key figures**

*Framework - TILESTREAM at a glance. (a) Bitcost-guided RGB merging preserves full spatial coverage while reusing the pretrained vision encoder. (b–d) Benchmark accuracy, streaming context capacity, and*

![TileStream: A Codec-Guided Omni Model for Offline and Streaming Video Understanding - framework](res/2612.24502_framework.png)

*Result - Overview of TILESTREAM. (a) Bitcost-guided GOPs retain full-grid I-frames and merge P-frames into sparse RGB tiles, preserving full spatial coverage. (b) A shared Vision Tower and an Audio T*

![TileStream: A Codec-Guided Omni Model for Offline and Streaming Video Understanding - result](res/2612.24502_result.png)

**Why this ranks #21**: TileStream 是同时支持离线视频问答与流式音视频交互的编解码器驱动 omni VLM：把视觉 tile、对齐音频与文本按因果的一秒窗口交错，使同一个模型既能离线 QA 又能增量流式处理，并由语言模型决定何时以及以何输出速率作答。其 tokenizer 用编解码比特代价决定 RGB 观测的空间粒度：可预测的邻近区域合并为粗 tile，编码代价高的区域保留细粒度，从而保留每帧完整空间覆盖并复用预训练 RGB 视觉编码器，使单个约 10.2B token 的后训练阶段即可把 Qwen3.5-9B 适配到两种设置。跨六个基准，视觉 token 比稠密输入少 2.5-3.5 倍，256 帧前缀的首 token 时间从 10.50 s 降到 3.51 s；OVO-Bench 达 63.08、StreamingBench 达 57.51，比 codec 类模型高逾 9 个点，并比 Video-MME-v2 准确率提升 4.28 个点。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- llm_mllm axis final count: 21
- Wild-cards in this axis: 0
- Figure assets: 2026-12-16/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-16_llm_mllm_entry.md`.
