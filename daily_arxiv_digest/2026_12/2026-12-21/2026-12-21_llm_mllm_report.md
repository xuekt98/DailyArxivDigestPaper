# Mine Arxiv Daily Digest - 2026-12-21 (LLM 与多模态模型 Axis, 23 papers)

**Generated**: 2026-12-21 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-18 (announced 2026-12-21 01:00 UTC)

**Batch window**: 2026-12-12T19:00:00Z .. 2026-12-18T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: llm_mllm (23 papers, base 22, cap 35)

**Directions**: llm_mllm (23)

**Selection**: 23 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 语言模型与多模态模型的设计、推理、agent、效率、上下文与安全，含视频理解、GUI agent 与文档理解

**Wild-card**: 0 篇 —— llm_mllm 773 篇够格候选、rel≥8 共 44 篇远超本轴 23 个席位，名额全部由同方向更靠前的论文占满，没有启用任何补位名额。

本轴 23 篇超基准 1：llm_mllm 够格候选 773 篇、rel≥8 共 44 篇、rel≥9 共 10 篇，10 篇 rel9 全部入选，其余 13 个名额由 rel8 按分数补齐；全 direction 没有 rel≥9 落选，未撞到 axis 上限 35。多出的 1 个名额由其他轴让出吸收，本轴与 world_embodied（超 8）共同吸收了 aigc_3d 与 duplex_speech 共 15 个让出名额。

---

## LLM 与多模态模型（架构 / 推理 / agent / 效率 / 视频 / GUI） · `llm_mllm` (23 papers)

23 篇略超基准 22，10 篇 rel9 全部入选。长上下文与 KV 压缩最密：Reprise 用投影引导从可变上下文复用工具响应 KV 缓存，距全量重算 1.66% 以内、比 SOTA 高 8.0%；Varve 按时间分段分配流式视频 KV，18.3× 压缩仍保 90% 精度；KV-Cheese 学习式驱逐约 60% KV 仍匹配全量通过率，多轮服务峰值吞吐 +40%；ASA-Prune 用查询-帧亲和做免训练剪枝；ResGraft 用两种残差写归因压缩长视频 token。训练与系统：DSpruce 在并行块投机解码上做短名单串行修正；HadaSmooth 消除 9B MoE 残差流巨激活，通道能量降 54 倍；SAE-Locked LoRA 用冻结 SAE 坐标路由知识编辑，100 次序列编辑后仍留 91.8%；Batched Transformers 用多 lane 并行预测缩放，以 2.4% 算力把 4.5B 最终损失预测到 1.3 milli-nats；Kwen 把后训练 Qwen 转为定状态递推，4B 在 RULER 上均 96.5%。另有 R³-OPD、Encore、Tacit、TOSS、EvoGraph、AuthDiff、TRIM、VTU、OSE 与时间双钟基准 TwoclockBench（9 模型 ≤57.9%）。

### 1. ASA-Prune: Adaptive Frame Sampling and Token Allocation via Query-Frame Affinity for Video LLMs

**arXiv**: [2612.25709](https://arxiv.org/abs/2612.25709) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, video-llm, token-pruning, frame-sampling, training-free, College of Computer Science | **Categories**: cs.CV | **Pages**: 9

**Authors**: Xifeng Xue; Xiaokang Wang; Xinke Li; Ming-Ming Cheng; Guolei Sun

**Affiliation**: College of Computer Science, Nankai University; Nanjing University of Posts and Telecommunications

**Abstract**

> Recent Video Large Language Models (LLMs) generate a massive number of visual tokens, making inference highly expensive. Existing pruning methods typically rely on uniform frame sampling followed by global token pruning, which ignores query relevance and frame-level information, leading to suboptimal accuracy-efficiency trade-offs. This paper presents ASA-Prune, a novel training-free pruning framework for Video LLMs driven by query-frame affinity. ASA-Prune consists of two key components. First, we introduce Query-guided Adaptive Frame Sampling (QAFS), which dynamically selects a variable number of informative frames from the input video. By progressively sampling frames until the cumulative query-frame affinity reaches a predefined threshold, QAFS effectively filters out query-irrelevant and redundant frames before visual encoding. Second, we propose Query-guided Token Budget Allocation (QTBA), which formulates token distribution as a dynamic programming problem to assign higher token budgets to frames with stronger query affinity and lower budgets to less informative ones. Tokens are then pruned independently within each frame. Extensive experiments on two Video LLMs across five challenging benchmarks demonstrate the effectiveness of ASA-Prune. Notably, on LLaVA-OneVision-7B with only 10% token retention, ASA-Prune achieves 100.6% of the vanilla model's average accuracy while consuming merely 14.3% of the original FLOPs. It also significantly reduces Time-To-First-Token, offering a superior accuracy-efficiency trade-off.

**Key findings**

- **Finding**: 在 LLaVA-OneVision-7B 上只保留 10% token 时，ASA-Prune 达到原始模型平均精度的 100.6%，仅消耗 14.3% FLOPs，TTFT 从 2192.8 ms 降到 610.7 ms（3.6× 加速）。
- **Inference**: 精度不降而 FLOPs 大减，说明瓶颈在于视觉 token 冗余而非信息量，帧级 affinity 打分加动态规划做预算分配可把预算集中到 query 真正需要的帧。
- **Recommendation**: 5%–10% 极低保留率场景可直接复用 QAFS+QTBA；其中 QAFS 作为插件在 FlashVID/HoliTom 上也能带来 0.5–1.1 点增益，且作者报告 QAFS 自身仅 39.8 ms 开销。

**Key figures**

*Framework - Accuracy–efficiency trade-off across visual token budgets. Relative average accuracy over five video bench- marks versus total FLOPs on LLaVA-OneVision-7B across five retention ratios. ASA-P*

![ASA-Prune: Adaptive Frame Sampling and Token Allocation via Query-Frame Affinity for Video LLMs - framework](res/2612.25709_framework.png)

*Result - Benchmark-wise performance at 10% token re- tention. Accuracy on five video benchmarks for LLaVA- OneVision-7B and LLaVA-Video-7B, represented by the right and left semicircles, respectively*

![ASA-Prune: Adaptive Frame Sampling and Token Allocation via Query-Frame Affinity for Video LLMs - result](res/2612.25709_result.png)

**Why this ranks #1**: 训练无关的视频 LLM 剪枝框架：QAFS 按 query-frame affinity 自适应选帧，QTBA 用动态规划分配每帧 token 预算；在 LLaVA-OneVision-7B 上只保留 10% token 仍达原始模型平均精度的 100.6%，仅耗 14.3% FLOPs。

---

### 2. Recovering Tool Caches from Mutable Contexts via Projection Steering

**arXiv**: [2612.25827](https://arxiv.org/abs/2612.25827) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, kv-cache, tool-use, long-horizon-agent, context-compaction, School of Computer Science and Technology | **Categories**: cs.AI | **Pages**: 22

**Authors**: Nuowei Liu; Lu Wang; Hang Dong; Bo Qiao; Chaoyun Zhang; Fangkai Yang; Pu Zhao; Si Qin; Mingzheng Li; Zhengxin Zeng; Ruiheng Chang; Weihao Han

**Affiliation**: School of Computer Science and Technology, East China Normal University; Microsoft

**Abstract**

> Long-horizon agents solve complex tasks through multi-turn tool calling, where tool responses dominate the trajectory tokens and incur substantial prefill costs. Under periodic context compaction, identical tool responses frequently reappear after a different prefix and at different positions, yet they still have to be re-prefilled. Existing Key-Value (KV) cache reuse techniques either require identical prefixes or rely on caches precomputed offline, and thus cannot effectively reuse tool responses produced on the fly. The key challenge is that a cached tool response already encodes the influence of its original prefix, which must be removed and replaced by that of the new prefix at a lower cost than full recomputation, especially for hybrid models whose recurrent states compress the prefix and the response jointly. To this end, we propose Reprise, which steers the cached hidden states of tool responses along the mean representation directions of the original and new prefixes, rebuilding both the KV caches and the recurrent states with only a few recomputed tokens. On SWE-Bench Pro and BrowseComp-Plus, Reprise stays within 1.66% of full recomputation in mean accuracy across Pi and Codex. Meanwhile, it outperforms the state-of-the-art baseline by up to 8.00% and reduces its agent timeout rate by up to 47.17%, while recontextualizing long tool responses 1.46x faster.

**Key findings**

- **Finding**: 在 SWE-Bench Pro 与 BrowseComp-Plus 上，Reprise 与全量重算的平均精度差距在 1.66% 以内，比最强 PIC 基线 LinearKV 最高高 8.00%，并把其 agent 超时率最高降低 47.17%。
- **Inference**: 工具响应在压缩后重复出现是常态（重复响应占 Pi 与 Codex 在 BrowseComp-Plus 上工具调用的 49.5% 与 38.9%，token 加权缓存命中率 67.8% 与 71.0%），因此缓存复用属于高频刚需而非长尾优化。
- **Recommendation**: 为含 KV cache 与 recurrent state 的 hybrid 模型做 agent 服务时，应采用 projection steering 的 recontextualization 而非仅做 RoPE 重映射的 naive reuse；长工具响应的重上下文化速度还可比最快 PIC 基线快 1.46×。

**Key figures**

*Framework - Repeated tool calls in long-horizon agents powered by Qwen3.5-9B (Qwen Team, 2026a). (a) Two compaction scenarios: Codex repeats an evicted tool call, and Pi appends its retained history ver*

![Recovering Tool Caches from Mutable Contexts via Projection Steering - framework](res/2612.25827_framework.png)

**Why this ranks #2**: 解决上下文压缩后重复出现的工具响应无法复用 KV 缓存的问题：沿原前缀与新前缀的均值表示方向投影引导隐藏状态，同时重建 KV 与循环状态；SWE-Bench Pro 与 BrowseComp-Plus 上距离全量重算仅 1.66%，比 SOTA PIC 基线最高高 8.00%。

---

### 3. DSpruce: Shortlist-Restricted Serial Correction for Parallel Block Speculative Decoding

**arXiv**: [2612.25909](https://arxiv.org/abs/2612.25909) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, speculative-decoding, parallel-drafting, recurrent-head, inference-efficiency, School of Engineering | **Categories**: cs.CL, cs.LG | **Pages**: 18

**Authors**: Shiyu Nagao; Akihiro Inokuchi

**Affiliation**: School of Engineering, Kwansei Gakuin University

**Abstract**

> Parallel block drafters accelerate speculative decoding by predicting an entire block of future tokens in one forward pass. However, they predict each position without knowing which tokens were chosen at earlier positions, causing drafted tokens to conflict with one another and fail verification early. Existing sequential heads restore these token-to-token dependencies after the parallel pass, but they either project across the full vocabulary at a cost proportional to vocabulary size or renormalize probabilities within a small candidate set while discarding all remaining tokens. To resolve this trade-off, we introduce DSpruce, a speculative decoding framework with shortlist-restricted serial correction. DSpruce attaches a small recurrent head to a parallel drafter and updates scores only for the top-$M$ candidate tokens while leaving all other scores unchanged. Because the remaining scores do not change, DSpruce precomputes their maximum and normalization sum once in parallel, preserving the full-vocabulary distribution at a per-step cost independent of vocabulary size. Sharing this single parallel pass across branches, DSpruce advances only its recurrent state along each branch to build conditional draft trees without retraining. Across eight benchmarks on Qwen3-4B, Qwen3-8B, and Qwen3.5-4B, DSpruce reaches a mean acceptance length above 12 tokens at $N=256$ ($2.0\times$ DFlash and $1.2\times$ MFD) and accelerates autoregressive decoding by up to $11.4\times$ in Transformers ($1.6\times$ MFD and $1.8\times$ DARTree), $7.2\times$ in vLLM ($1.6\times$ DFlash), and $6.5\times$ in SGLang ($1.1\times$ MFD and $1.6\times$ DFlash).

**Key findings**

- **Finding**: 在 Qwen3-4B、Qwen3-8B、Qwen3.5-4B 的 8 个基准上，N=256 时平均接受长度 τ 超过 12 token（DFlash 的 2.0×、MFD 的 1.2×），Transformers 中解码加速最高 11.4×。
- **Inference**: 因为串行修正只改 top-M 分数、其余分数最大值与归一化和一次性并行算好，每步复杂度 O(Mr) 与词表规模 V 无关，才能同时保住全词表分布又把开销压下来。
- **Recommendation**: 可在已有 parallel drafter（DFlash/MFD/DARTree）上加装该 head 且无需重训骨架；部署按框架选预算：作者报 vLLM 7.2×、SGLang 6.5×、Transformers 11.4×。

**Key figures**

*Framework - Mean acceptance length τ (tokens committed per verification round) on Qwen3-8B across eight reasoning, coding, and dialogue benchmarks (non-thinking mode, max 2048 tokens; tree budget N = 25*

![DSpruce: Shortlist-Restricted Serial Correction for Parallel Block Speculative Decoding - framework](res/2612.25909_framework.png)

*Result - Overview of DSpruce. (a) In chain mode, DSpruce precomputes top-M shortlists Sj and off-shortlist tail summaries ℓj in parallel across all K slots, then updates recurrent states sj ∈Rr in or*

![DSpruce: Shortlist-Restricted Serial Correction for Parallel Block Speculative Decoding - result](res/2612.25909_result.png)

**Why this ranks #3**: 在并行 block 草稿器上挂一个小型循环头，只更新 top-M 候选 token 的分数、其余词表分数并行预计算，使每步串行开销与词表大小无关；Qwen3 系列上 N=256 时平均接受长度超过 12 token，Transformers 端解码最高加速 11.4×。

---

### 4. One Rollout Is Enough: Offline On-Policy Distillation for Vision-Language Models

**arXiv**: [2612.21623](https://arxiv.org/abs/2612.21623) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, on-policy-distillation, vision-language-model, offline-distillation, visual-reasoning, School of Computer Science and Technology | **Categories**: cs.AI, cs.CV | **Pages**: 16

**Authors**: Chunze Yang; Yutong Luo; Qidong Liu; Jiaqi Wang; Yongqi Liang; Jiusong Ge; Lei Wu; Di Zhang; Jiashuai Liu; Ni Zhang; Zeyu Gao; Xian Wu

**Affiliation**: School of Computer Science and Technology, Xi’an Jiaotong University; Tencent Jarvis Lab; University of Cambridge; Institute of Intelligent Medicine, Chinese Academy of Medical Sciences

**Abstract**

> On-policy distillation (OPD) improves small vision-language models (VLMs) on multimodal reasoning by scoring student-generated rollouts, and visual OPD methods further contrast original and degraded views to upweight visually critical tokens. However, both paradigms regenerate and score complete reasoning chains online at every step, making autoregressive rollout generation a major training bottleneck. Moving OPD offline by caching initial-student rollouts once eliminates repeated generation, but removes the online resampling required by scalar visual reweighting. Without resampling, suppressing a cached visual mistake shifts freed probability toward the student's own runner-up error, whereas caching full vocabulary distributions everywhere is storage-prohibitive. We introduce R$^3$-OPD, a one-rollout offline OPD framework built on the insight that one rollout already aligns on-policy prefixes, so explicitly redirecting only sparse visually sensitive tokens replaces online resampling. Given one cached rollout per input, Reread runs a training-free counterfactual pass with amplified image attention to locate lexical positions with the largest full-distribution shift; Redirect compresses the rereading distribution at those positions into a six-event target specifying explicit visual alternatives; and Reuse unloads the teacher to train the student offline across epochs with zero inference overhead. Across ten math reasoning and visual understanding benchmarks and 4B-32B teachers, R$^3$-OPD achieves the highest accuracy on every benchmark while cutting training GPU hours by $10.5\times$-$11.7\times$ over online visual OPD. Code is available at https://github.com/Pureeeee/R3-OPD.

**Key findings**

- **Finding**: 在十个数学推理与视觉理解基准、4B–32B 教师上，R3-OPD 取得全部最高精度，十基准平均从 54.9%（基线学生）与 57.2%（VA-OPD、Lightning OPD）升到 60.1%，训练 GPU 时仅为在线视觉 OPD 的 1/10.5–1/11.7。
- **Inference**: 一次 rollout 已经提供 on-policy 前缀对齐，离线失败的原因是缺少重采样时标量视觉重加权会把概率质量推给学生自己的次优错误，所以只需在极稀疏位置上做反事实重定向。
- **Recommendation**: 算力有限做 VLM 蒸馏时可直接用「单 rollout 缓存 + 稀疏位置重定向」配方，不必保留在线采样循环；即使只做 Reuse，数学平均也已从 off-policy KD 的 48.9% 提到 52.7%。

**Key figures**

*Framework - Comparison of VLM on-policy distillation paradigms: online visual OPD (A), visual offline OPD with scalar reweighting (B), and our one-rollout R3-OPD (C).*

![One Rollout Is Enough: Offline On-Policy Distillation for Vision-Language Models - framework](res/2612.21623_framework.png)

*Result - Accuracy versus training speedup across ten multi- modal benchmarks (Qwen3-VL-8B →2B on H20 GPUs; n = 4 for online OPD).*

![One Rollout Is Enough: Offline On-Policy Distillation for Vision-Language Models - result](res/2612.21623_result.png)

**Why this ranks #4**: 把视觉-语言的 on-policy 蒸馏离线化：只缓存初始学生的一次 rollout，Reread 用放大图像注意力的反事实前向定位稀疏视觉敏感 token，Redirect 压成六事件目标，Reuse 卸载教师后离线训练；十基准全部最高，训练 GPU 时比在线视觉 OPD 省 10.5–11.7×。

---

### 5. Keep the Recent, Tier the Past: Bounded KV Memory for Streaming Video with Hybrid VLMs

**arXiv**: [2612.22581](https://arxiv.org/abs/2612.22581) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, kv-cache, streaming-video, hybrid-vlm, memory-budget, Wuhan University | **Categories**: cs.CV | **Pages**: 11

**Authors**: Xiaohan Wang; Ziyu Xu; Chenlong Wang; Xuyi Yang; Anning Hu; Xiaoxing Wang; Zheng Ji

**Affiliation**: Wuhan University; Carnegie Mellon University; Johns Hopkins University; HKUST; Shanghai Jiao Tong University

**Abstract**

> A video stream can continue indefinitely, yet memory is always limited. The key challenge for a video assistant lies in determining what to retain and what to discard. We first examine the hybrid architecture of the Qwen3.5 series, which combines Gated DeltaNet layers with full-attention layers. Our study shows that retaining even randomly selected older key-value (KV) entries in full-KV attention layers improve question answering, despite the recurrent state having processed the entire stream. However, existing token importance scores exhibit distinct retention bias, allowing scoring preferences to directly shape which periods remain represented when historical entries compete in a single pool. We therefore introduce Varve, a training-free, query-independent KV-retention policy that allocates historical memory across age ranges before selecting tokens by importance. At matched memory on Qwen3.5-9B, Varve ranks first or second across seven benchmarks against 6 KV-compression baselines, achieving 67.1% on Video-MME and 69.9% M-Avg on MLVU. Memory sweeps show that it retains 90% of full-KV accuracy at 18.3$\times$ compression on DelayRecall and 8.2$\times$ on a CG-Bench development subset. This work highlights explicit temporal coverage as a design consideration, paving the way for future bounded-memory streaming systems.

**Key findings**

- **Finding**: 在 Qwen3.5-9B 等内存条件下，Varve 在 7 个基准上排第一或第二，Video-MME 67.1%、MLVU M-Avg 69.9%；保留全 KV 精度 90% 只需 172 MiB（DelayRecall，18.3× 压缩）与 185 MiB（CG-Bench 子集，8.2× 压缩）。
- **Inference**: 已有 token 重要性打分本身带有保留偏差（累计注意力在 5/20/35 分钟片段上仅保留 13.1%/0.9%/0.2% 的 cue token），把不同年代的历史放进同一池竞争会隐式决定哪段时间被表示，因此必须先做时间分层再排序。
- **Recommendation**: 流式视频助手应把时间覆盖作为显式设计维度；Varve 在长自然视频（CG-Bench/LVBench）收益最大，比最强基线高 3.0 与 4.5 点，且从 9B 降到 4B 时相对全 KV 的精度保留率反而上升。

**Key figures**

*Framework - VARVE keeps every period of a stream within a fixed memory. A question arrives at the current frame, but its evidence lies far in the past; faded frames have not arrived yet.*

![Keep the Recent, Tier the Past: Bounded KV Memory for Streaming Video with Hybrid VLMs - framework](res/2612.22581_framework.png)

*Result - VARVE allocates the history budget by age before selecting tokens. Each new chunk updates the fixed-size recurrent state (GDN layers) and appends new KV to the recent window (full-attention*

![Keep the Recent, Tier the Past: Bounded KV Memory for Streaming Video with Hybrid VLMs - result](res/2612.22581_result.png)

**Why this ranks #5**: 针对 Qwen3.5 这类 Gated DeltaNet 加全注意力的混合 VLM，提出训练无关、与 query 无关的 KV 保留策略：先按年龄分层分配历史内存预算再按重要性选 token；Qwen3.5-9B 上 7 个基准全部第一或第二，Video-MME 达 67.1%。

---

### 6. KV-Cheese: Proactive Learned KV Eviction for Long-Horizon Agents

**arXiv**: [2612.22802](https://arxiv.org/abs/2612.22802) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, kv-cache, kv-eviction, long-horizon-agent, serving-runtime, Tsinghua University | **Categories**: cs.CL | **Pages**: 15

**Authors**: Wenhui Sun; Ming Zhao; Jianhua Lu

**Affiliation**: Tsinghua University

**Abstract**

> In long-horizon tool-using agents, exploratory reasoning and tool observations typically occupy over two-thirds of resident context, exhausting GPU memory and triggering prefix-cache thrashing in local multi-session serving. While architectural compression and quantization reduce per-token KV footprint, attention caches still grow with trajectory length, and training-free eviction heuristics often inflate model turns and tool calls even when final pass rate appears unchanged. We introduce KV-CHEESE, co-designing proactive learned KV eviction with a low-intrusion sparse serving runtime. A lightweight Dual-Delta controller tracks episode history and committed removals in constant-size recurrent memory, while the runtime preserves logical prefix reuse, continues decoding without re-prefill, and asynchronously reclaims freed physical slots. Across SWE-Bench Pro V2 while evicting roughly 60% of the KV cache, KV-CHEESE matches FULL-KV pass rate with modest trajectory overhead, avoiding most of the extra turns, tool calls, and context growth incurred by training-free eviction heuristics. In multi-turn serving, converting evicted KV directly into reusable capacity without re-prefill raises peak throughput by around 40% over an elastically pooled no-eviction baseline, nearly doubling FULL-KV peak throughput, and delivers nearly $3\times$ higher full-batch solved-task throughput than FULL-KV on Hard-51.

**Key findings**

- **Finding**: 在 SWE-Bench Pro V2 全部 642 题、约 60% KV 驱逐下，KV-Cheese 通过率 92.2% 与 FULL-KV 的 91.6% 持平，工具调用比免训练启发式少 15–31%，总逻辑输入少 19–50%，held-out 四域前向 KL 降 62%。
- **Inference**: 免训练启发式虽然终点通过率接近，却把代价转嫁成更多轮次与工具调用（工具数膨胀 15–44%、输入增加 48–142%），说明驱逐决策应交给学到的高层状态控制器而非局部注意力启发式。
- **Recommendation**: 本地多会话服务 agent 时，可用该驱逐加免 re-prefill 的槽位回收把峰值吞吐提到 1.87× FULL-KV；其控制器在 Qwen3.8-27B 上仅 10.18M 参数（骨干 <0.04% 参数）且不占解码关键路径。

**Key figures**

*Framework - Context composition and FULL-KV prefix thrashing. (a) Token-weighted breakdown of final resident context across coding*

![KV-Cheese: Proactive Learned KV Eviction for Long-Horizon Agents - framework](res/2612.22802_framework.png)

*Result - Dual-Delta learned KV eviction controller. Each arriving 8-token group is encoded once via GroupEncoder to update write-once observation memory S and a rolling summary ring; at 512-token dec*

![KV-Cheese: Proactive Learned KV Eviction for Long-Horizon Agents - result](res/2612.22802_result.png)

**Why this ranks #6**: 面向长程工具型 agent 的主动式可学习 KV 驱逐加低侵入稀疏运行时：Dual-Delta 控制器用常量大小循环记忆跟踪轨迹与已提交驱逐；SWE-Bench Pro V2 上约 60% KV 驱逐时通过率 92.2% 与 FULL-KV 的 91.6% 持平，且把驱逐后物理槽位转为可复用容量免 re-prefill。

---

### 7. Screen Time Is Not World Time: Two Clocks for Understanding Temporally Desynchronized Video

**arXiv**: [2612.26095](https://arxiv.org/abs/2612.26095) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, video-understanding, benchmark, temporal-reasoning, chain-of-thought, Nanyang Technological University | **Categories**: cs.AI, cs.CV, cs.MM | **Pages**: 14

**Authors**: Annan Wang; Haoying Li; Xin Li; Kun Xu; Tianyi Wei; Kanchan Sarkar; Weisi Lin

**Affiliation**: Nanyang Technological University

**Abstract**

> We expose a blind spot of open-source vision-language models in video understanding: mistaking screen time for world time. A video carries two clocks: screen time, the position of a frame on the playback bar, and world time, the actual order and pace in which the depicted events unfold. Editing techniques such as replays, slow motion and cold opens routinely pull them apart, yet open-source models answer as if the two clocks always agreed. We formalize this problem as temporally desynchronized video understanding with a screen-to-world clock map, centered on clock-sensitive questions that only the world clock answers correctly. Counting, ordering or timing events in edited video requires the world clock. Since current benchmarks do not isolate this ability, we build TwoclockBench, with 17,724 questions on 2,867 videos from five common domains. We find that nine recent open-source models score at most 57.9\% on clock-sensitive questions and mostly give the screen-time answer. The same questions on synchronized clips show that desynchronization causes the failure. To address this problem, we propose Dual-Time Representation (DTR), a chain-of-thought training method that makes the model reason about time at inference. Before answering, the model writes an event table that places every event occurrence on both clocks. We also build TwoclockMix, a training set that pairs each clip with its clock map to supervise this table. DTR improves the benchmark accuracy from 50.7-57.2\% to 90.9-92.7\% in three models. Across three general video QA benchmarks, answer-only training, which fine-tunes on the answer alone, loses 8.2-18.9 points, while DTR gains 0.3-6.6 points. DTR learns the world clock without eroding general video understanding ability and writes an event table that can be checked against the video.

**Key findings**

- **Finding**: TwoclockBench 含 17,724 题、2,867 个视频与 5 个领域，9 个开源模型的时钟敏感题准确率仅 18.9–57.9%（均值 34.1%），而人对齐率为 87.5%；错误时钟敏感答案的 72.4–92.2% 来自照搬屏幕时间。
- **Inference**: 同一批题在同步片段上准确率 58.1–90.7% 但鲁棒性只有 21.8–53.9%（最强的 Qwen3.6-27B 也为 53.9%），说明失败根因是时间失同步而非感知或常识缺陷，扩大规模不能解决。
- **Recommendation**: 处理含回放、慢动作、倒叙剪辑的视频时，应引入事件表式的双时钟思维链监督：DTR 把三模型准确率从 50.7–57.2% 提到 90.9–92.7%，在三个一般视频问答基准上还涨 0.3–6.6 点（仅训答案反而掉 8.2–18.9 点）。

**Key figures**

*Framework - Common mistakes in large vision-language models: treating screen time as world time. Each column shows two moments from one temporally desynchronized video, and the ribbon maps each clip fro*

![Screen Time Is Not World Time: Two Clocks for Understanding Temporally Desynchronized Video - framework](res/2612.26095_framework.png)

*Result - Eight forms of desynchronization as clock maps. Each panel plots world time t against screen time τ. Blue segments show events live and orange segments re-show them (replay, flashback, flash*

![Screen Time Is Not World Time: Two Clocks for Understanding Temporally Desynchronized Video - result](res/2612.26095_result.png)

**Why this ranks #7**: 形式化「屏幕时间不等于世界时间」的时间失同步视频理解问题：构建 TwoclockBench（17,724 题、2,867 个视频），9 个开源模型在时钟敏感题上最高仅 57.9%、均值 34.1%，并提出让模型显式写出两套时钟事件表的 DTR 训练法。

---

### 8. Kwen: From Post-Trained Qwen to Fixed-State Recurrence

**arXiv**: [2612.28848](https://arxiv.org/abs/2612.28848) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, state-space-model, recurrent-architecture, knowledge-transfer, long-context, [unverified] | **Categories**: cs.AI, cs.CL, cs.LG | **Pages**: 23

**Authors**: Jiajun Huang; Chengyuan Li; Feiyu Yin; TungYu Yeung

**Affiliation**: [unverified]

**Abstract**

> Full attention lets language models access any past token, but its key-value (KV) cache grows with context length. Kimi Delta Attention (KDA) avoids this growth by compressing key-value pairs into a fixed-size recurrent state, but later updates can overwrite earlier associations before a relevant query arrives, impairing long-range retrieval. We propose Kwen (KDA reborn in Qwen), a fully recurrent model obtained by converting post-trained Qwen3.5 teachers. Kwen replaces the teacher's Gated Delta Network (GDN) layers with ordinary KDA and the teacher's full-attention layers with expanded-state KDA (ES-KDA), doubling the recurrent state capacity at those former attention layers. We transfer compatible teacher projections and GDN decay parameters, then adapt the replacement mixers under teacher supervision before fine-tuning the full model. Together, state expansion and parameter transfer support capability recovery after full attention is removed. At 2B and 4B scales, the converted models recover substantial performance on knowledge, mathematics, and coding tasks, with particularly strong recovery on knowledge and mathematics. Reasoning-intensive tasks improve more gradually. On RULER, Kwen 4B averages 96.5% over nine tasks and six input lengths from 4K to 128K while keeping request-state allocation fixed. At 128K input tokens, its request cache is 131 MiB compared with 4,158 MiB for Qwen3.5-4B, while optimized end-to-end runtime is 1.65 times faster. These results characterize teacher-guided conversion as a deployment-oriented approach for obtaining fixed-state recurrent models from post-trained hybrid language models.

**Key findings**

- **Finding**: Kwen 4B 在 RULER 九个任务、4K–128K 六个输入长度上平均 96.5%；128K 输入时请求缓存为 131 MiB，Qwen3.5-4B 为 4,158 MiB，优化后端到端运行快 1.65×。
- **Inference**: 循环状态容易被后续更新覆盖早期关联，所以在原注意力层用 H/2 头 × 256×256 的 ES-KDA 扩张容量，再配合教师投影与 GDN 衰减参数迁移，才能把移除全注意力后的能力损失补回来。
- **Recommendation**: 固定显存长上下文部署可走「教师引导转换」路线把已有后训练混合模型转成全循环模型；但推理密集型任务恢复较慢，应分别评估知识、数学与推理类任务后再决定上线。

**Key figures**

*Framework - Capability and inference overview at 2B and 4B. Top: Stage 1 CE students against Qwen3.5 on ten tasks from the think-mode comparison. Bottom: optimized RTX 4090 runtimes. E2E latency uses ba*

![Kwen: From Post-Trained Qwen to Fixed-State Recurrence - framework](res/2612.28848_framework.png)

*Result - Mixer architecture and parameter transfer from Qwen3.5 to Kwen. The FFNs, backbone normalization, and residual connections are omitted. 𝜎denotes sigmoid. Value mixing (*) reuses first-layer*

![Kwen: From Post-Trained Qwen to Fixed-State Recurrence - result](res/2612.28848_result.png)

**Why this ranks #8**: 把后训练好的 Qwen3.5 混合模型直接转成全循环固定状态模型：GDN 层换成普通 KDA、全注意力层换成扩展状态 ES-KDA（状态容量翻倍），并迁移教师投影与衰减参数；RULER 4B 平均 96.5%，128K 请求缓存 131 MiB 对比 4,158 MiB。

---

### 9. Ansight: Answer-Sensitive, Spatially Diverse Visual Token Pruning

**arXiv**: [2612.29796](https://arxiv.org/abs/2612.29796) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, visual-token-pruning, inference-efficiency, vision-language-model, token-selection, University of British Columbia | **Categories**: cs.AI, cs.CV | **Pages**: 34

**Authors**: Peyman Gholami; Robert Xiao; Leonid Sigal

**Affiliation**: University of British Columbia; Vector Institute for AI

**Abstract**

> Modern vision-language models process hundreds to thousands of visual tokens for every query, making inference expensive in both computation and memory. Token pruning methods aim to reduce this cost, but the proxies they commonly use for token importance are not explicitly designed to capture the visual representations that actually matter for the model's answer. We show that the sensitivity of a VLM's answer to each visual representation can provide effective supervision for token selection. We identify Gradient $\times$ Activation as an effective answer-label-free signal derived from the frozen model's own generated answer, and distill it into Ansight, a lightweight question-conditioned selector that operates before the language model. However, relevance alone can spend a small token budget on a single spatial region or on redundant evidence. We therefore combine Ansight with regional spatial coverage and global feature diversity, retaining visual evidence that is compact but complementary. Extensive experiments across several backbones, benchmarks, and retention budgets show that Ansight achieves the highest average relative performance in 13 of 15 backbone-budget settings, reducing the performance loss of the strongest prior method by 26%. On LLaVA-NeXT-7B, it retains 94.9% of full-model performance with only 5% of visual tokens, while cutting computation by 8.6$\times$, reducing KV-cache memory by 94%, and accelerating end-to-end inference by 2.7$\times$. We further show that Ansight transfers to long-video question answering without video-specific retraining and extends to multi-turn dialog over a fixed image.

**Key findings**

- **Finding**: 在五个骨干、六个基准、三个保留率下 Ansight 在 90 个匹配设置中 79 个排名前二；LLaVA-NeXT-7B 只用 5% 视觉 token 保留 94.9% 全模型性能，计算降 8.6×、KV 缓存省 94%、端到端加速 2.7×。
- **Inference**: 用模型自身生成答案的 teacher-forced 梯度做信号可行（其目标与真值答案目标高度一致，免去答案标签），但仅靠相关性会在小预算下挤到同一区域，所以需叠加空间覆盖与特征多样性。
- **Recommendation**: 高分辨率或多图场景优先试 Ansight+RCGD/RA：在 LLaVA 骨干上算力降 7.3–8.6×；它还能免视频专项重训迁移到长视频（>20× 压缩、保留 81.8% 全上下文答案），多轮对话中 25% 预算可跨问题复用。

**Key figures**

*Framework - Answer-sensitive visual-token selection. Proxy-based selectors retain evidence that can miss the queried content. Ansight combines (a) answer-sensitive relevance with (b) regional allocation*

![Ansight: Answer-Sensitive, Spatially Diverse Visual Token Pruning - framework](res/2612.29796_framework.png)

*Result - Ansight training and inference. Offline (top), the frozen VLM generates an answer, and a teacher-forced backward pass produces Gradient × Activation targets for distilling the lightweight sc*

![Ansight: Answer-Sensitive, Spatially Diverse Visual Token Pruning - result](res/2612.29796_result.png)

**Why this ranks #9**: 用模型答案对每个视觉表征的敏感度（Gradient×Activation）蒸馏出轻量 query 条件选择器，并配合区域空间覆盖与全局特征多样性；15 个骨干-预算设置中 13 个平均相对性能第一，LLaVA-NeXT-7B 只保留 5% token 仍维持 94.9% 性能。

---

### 10. ResGraft: Two-Regime Residual-Write Attribution and Selective Grafting for Long-Video MLLMs

**arXiv**: [2612.20615](https://arxiv.org/abs/2612.20615) | **Score**: 8.1 (relevance 9 x 0.7 + quality 6 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, visual-token-compression, long-video, inference-efficiency, mllm, University of Science and Technology of | **Categories**: cs.CV | **Pages**: 16

**Authors**: Qi Lu; Shiyan Tong; Shujie Li; Sen Li; Likun Shi; Xiaolong Jiang

**Affiliation**: University of Science and Technology of China; Southeast University; Xiaohongshu

**Abstract**

> Long-video multimodal large language models (MLLMs) incur severe prefill latency and memory overhead from dense visual token sequences. Existing compressors face coupled trade-offs: entry pruning drops early visual cues, late pruning retains full sequences across most layers with millions of added parameters, hard pruning loses fine details resisting language priors, and ungated merging injects distractors. We propose ResGraft, a unified two-regime framework aligning compression with early spatial consolidation and mid-decoder semantic convergence on a frozen backbone. ResGraft scores tokens via precomputed output-projection Gram attribution calibrated via compact counterfactual Direct Preference Optimization (DPO), guarded by a variance inflation factor (VIF) gate, and applies compatibility-gated sibling grafting within one millisecond per stage. With one frozen checkpoint per backbone, ResGraft leads all compressed baselines across LongVideoBench, Video-MME, and MLVU with up to 42.2% fewer token-layers than GlimpsePrune, transfers zero-shot to InternVL2.5-8B at 67.2% lower compute, reaches 34.77% description accuracy on EventHallusion, and boosts two-replica serving throughput by up to 20.6%. Our code is available at https://anonymous.4open.science/r/ResGraft-D6B5.

**Key findings**

- **Finding**: 在 Qwen3-VL-8B 与 LLaVA-Video-7B 上，ResGraft 取得评估压缩方法中最高的长视频问答平均精度，同时比 GlimpsePrune 少用 21.3% 与 42.2% 的视觉 token-layer。
- **Inference**: 单个冻结 checkpoint 即可工作，且零样本迁到 InternVL2.5-8B 保留 98.42% 原精度、计算降 67.2%，说明该两阶段归因与兼容性门控 graft 信号可跨架构迁移而非过拟合某一骨干。
- **Recommendation**: 长视频推理服务可用它降 prefill 开销：相对未剪枝 LLaVA-Video-7B，prefill FLOPs 降 55.0%、视觉 KV 降 57.7%、平均时延降 30.1%、单卡吞吐升 42.9%，并在 EventHallusion 描述上反超未剪枝模型。

**Key figures**

*Framework - Two-regime attribution and selective grafting. In*

![ResGraft: Two-Regime Residual-Write Attribution and Selective Grafting for Long-Video MLLMs - framework](res/2612.20615_framework.png)

*Result - Overview of the ResGraft framework. Left: two-regime inference compresses visual tokens across frozen early, mid,*

![ResGraft: Two-Regime Residual-Write Attribution and Selective Grafting for Long-Video MLLMs - result](res/2612.20615_result.png)

**Why this ranks #10**: 面向长视频 MLLM 的两阶段视觉 token 压缩：早期空间合并加解码器中期语义收敛，配合 Gram 归因、VIF 门控与同源嫁接；在 LongVideoBench/Video-MME/MLVU 取得评估压缩方法最高平均精度，比 GlimpsePrune 少最多 42.2% 的视觉 token-layer。

---

### 11. Why Use Rollouts Only Once? Encore: Efficient On-Policy Distillation with Anchored Rollout Reuse

**arXiv**: [2612.20324](https://arxiv.org/abs/2612.20324) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, on-policy-distillation, rollout-reuse, training-efficiency, gradient-alignment, UC Irvine | **Categories**: cs.LG | **Pages**: 19

**Authors**: Yu Fei; Simin Fan; Genglin Liu; Feng Yao; Jingbo Shang; Sameer Singh

**Affiliation**: UC Irvine; EPFL; UCLA; UCSD

**Abstract**

> On-policy distillation (OPD) is an effective way to transfer the capabilities of a large language model to a smaller one: the student model is trained on its own rollouts, with the teacher scoring every token. Existing OPD methods sample a fresh batch of rollouts for every update and use it only once. As a result, sampling and teacher scoring take most of the training time. Does a rollout have to be discarded \emph{only} after one update? We propose Encore, a drop-in speed-up for OPD that reuses each batch for several passes. Since each reused pass moves the student further from the rollouts it trains on, Encore clips the importance ratio between the current student and the one that sampled the batch, as in PPO, to keep the two close. Across OPD and several of its variants on two 1.7B students, Encore with 2 to 8 passes trains up to 4.4x faster and matches the accuracy of single-pass training on three math benchmarks. Simply repeating the standard update on the same batch overshoots instead: the response length swings and accuracy degrades. We then investigate why OPD tolerates reuse so well, and find that its gradients agree across batches (cosine 0.98 at the start of training, and well above RL throughout), so another pass over a batch does much of the work of a fresh one. In RL with a verifiable reward, this agreement is missing, and Encore loses half or more of the gain of single-pass training. Our findings motivate a closer study of the learning dynamics of OPD and RL, and more effective use of model rollouts.

**Key findings**

- **Finding**: 在两个 1.7B 学生、OPD 及其多个变体上，Encore 用 2–8 遍复用把训练加速 1.5–4.4× 并匹配单遍精度（15 次运行平均 +0.2 点、最差 −1.5 点）。
- **Inference**: OPD 梯度跨批次高度一致（训练初期余弦 0.98 且全程远高于 RL），多过一遍同一批近似于一次新采样；可验证奖励的 RL 缺少这种对齐，4/8 遍时增益从 7.4 点掉到 3.5 与 0.7 点。
- **Recommendation**: 给现有 OPD 配方加 Encore 的比率裁剪复用即可提速；但不能不加锚定地重复更新（8 遍时触长度上限比例在 5%–94% 摆动），单纯放大学习率也补不回（8× 学习率反低 3.2 点并崩溃）。

**Key figures**

*Framework - Encore reuses each sampled batch for several passes.*

![Why Use Rollouts Only Once? Encore: Efficient On-Policy Distillation with Anchored Rollout Reuse - framework](res/2612.20324_framework.png)

*Result - Accuracy against training time. Accuracy is the mean*

![Why Use Rollouts Only Once? Encore: Efficient On-Policy Distillation with Anchored Rollout Reuse - result](res/2612.20324_result.png)

**Why this ranks #11**: 质疑 OPD 每条 rollout 只用一次：复用同一批样本多遍并以 PPO 式重要性比率锚定采样学生，两个 1.7B 学生上 2–8 遍训练快 1.5–4.4× 且匹配单遍精度，并揭示 OPD 梯度跨批次余弦 0.98 的对齐性质。

---

### 12. Tacit: Learning to Learn from a Poor Gradient for Forward-Only Document Internalization

**arXiv**: [2612.23880](https://arxiv.org/abs/2612.23880) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, document-internalization, forward-only-learning, lora, memory-efficiency, Xiaohongshu | **Categories**: cs.AI, cs.CL, cs.LG | **Pages**: 30

**Authors**: Zhiyuan Gu; Xinxin Hu; Zehan Chen; Maofei Que; Weiyu Ning; Zicun Wang; Zherui Deng; Cen Luo; Yao Hu; Xiaolong Jiang; Pan Li

**Affiliation**: Xiaohongshu; Georgia Institute of Technology

**Abstract**

> Document internalization compiles a document into the weights of a language model, so that the model can answer later questions about the document without retaining the source text or its key-value cache. Existing approaches, however, face a trade-off between iterative feedback and deployment cost, since test-time backpropagation requires activation memory that grows with document length, while one-shot hypernetworks lack iterative error feedback, rely on very large training corpora, and often grow the adapter with document length. In light of recent progress in forward-only learning, we propose Tacit, a meta-trained compiler that streams documents of arbitrary length into a fixed-rank adapter over multiple forward passes. Tacit updates the adapter with a closed-form residual pseudo-gradient, which aligns poorly with the exact gradient in early layers, and we find that plugging this signal into an exact-gradient learner degrades accuracy, while meta-training under the same signal adapts the memory coordinates and step sizes and recovers most of the gap. On a 2B host model, Tacit stores a constant 15.3 MB state per document and keeps peak compilation memory at 7.8 GiB up to 60K tokens, where standard backpropagation runs out of memory at 4K tokens, and it runs more than twice as fast as chunked checkpointed backpropagation while using less memory. Trained on a fraction of the corpora of prior hypernetworks, Tacit achieves higher document binding than these hypernetworks across in-domain, long-document, and cross-domain benchmarks, succeeds where a hypernetwork trained on the same data collapses, and transfers across model families to an 8B host, where it needs less than a third of the peak memory of a hypernetwork at 60K tokens.

**Key findings**

- **Finding**: 2B 主机模型上 Tacit 每个文档只留 15.3 MB 的固定状态，60K token 时峰值编译显存 7.8 GiB，标准反向传播却在 4K token 就 OOM，且 Tacit 比分块 checkpoint 反向快两倍以上而内存更低。
- **Inference**: 伪梯度与精确梯度在中早期层余弦只有约 0.097（阻尼白化后 0.034），直接塞进精确梯度元学习器使 F1 掉 14.3 点；而在同一伪梯度下元训练能学到适配键空间几何的坐标与步长，收回 9.4 点（84.5% 增益）。
- **Recommendation**: 长文档问答若不想保留原文或 KV，可选 forward-only 编译路线；训练上必须元训练与推理同信号并更新全部层（只更新末 4/8/13 层的 F1 为 37.7/43.6/45.0，均低于全部 26 层的 45.75）。

**Key figures**

*Framework - Answering a question about a 15.5K-token document after compilation, where the answer lies in block 10.*

![Tacit: Learning to Learn from a Poor Gradient for Forward-Only Document Internalization - framework](res/2612.23880_framework.png)

*Result - Compilation of a document into a LoRA adapter with forward passes only.*

![Tacit: Learning to Learn from a Poor Gradient for Forward-Only Document Internalization - result](res/2612.23880_result.png)

**Why this ranks #12**: 纯前向的文档内化器：多遍前向把任意长文档流式写进固定秩 LoRA 适配器，用闭式残差伪梯度更新；2B 主机上每个文档恒定 15.3 MB 状态、60K token 峰值编译显存 7.8 GiB（反向传播 4K token 即 OOM）。

---

### 13. Grounding One Object at a Time: History Heads Read Generated Boxes to Avoid Repeating Objects in Vision-Language Models

**arXiv**: [2612.25911](https://arxiv.org/abs/2612.25911) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, visual-grounding, mechanistic-interpretability, contrastive-decoding, vision-language-model, University of Tokyo | **Categories**: cs.CV | **Pages**: 67

**Authors**: Yuya Masuda; Tatsuya Harada

**Affiliation**: The University of Tokyo; RIKEN

**Abstract**

> Recent vision-language models (VLMs) ground all objects of a given category by writing bounding boxes as text, one box at a time. They have no explicit step for removing duplicates, such as non-maximum suppression. On images with many objects, they sometimes fail to stop and keep writing the same box. Mechanistic interpretability studies have found localization heads that read object locations from the image. But the image does not change during generation, and the same heads are used for every box. The information needed to avoid objects that already have a box must therefore come from the model's own output. We discover a small set of attention heads in Qwen3-VL-2B and InternVL3.5-2B that read this information, and we name them history heads. They are the top 16 of the 448 heads in each model ranked by causal effect, and none of them is a localization head. Before each new box, history heads read all previously generated boxes and lower the localization heads' attention to the image regions those boxes point to. Their reading of these boxes accounts for most of the model's ability to avoid objects that already have a box. The information they read is formed at the text of each box in the context of the image and represents the image region the box points to. The generated boxes thus serve both as the output and as the model's own memory of which image regions are already covered. This finding enables a training-free inference-time intervention, namely contrastive decoding against a forward pass in which the history heads cannot read the generated boxes. It reduces non-terminating outputs from 25% to 2% for Qwen3-VL-2B and from 8% to 1% for InternVL3.5-2B and raises F1 for both models.

**Key findings**

- **Finding**: 两个模型各有 448 个注意力头，因果效应前 16 的 history heads 都不是 localization head；写第 7 个框前它们把 46%（Qwen3-VL-2B）与 41%（InternVL3.5-2B）的注意力投向已生成 6 个框的文本 token（16 个层匹配随机头为 28% 与 23%）。
- **Inference**: 禁止这 16 个头读取某一个已生成框后，模型在 95%/56% 的图像里会把该物体再写一遍（随机头为 0%），说明生成出的框同时充当了模型自己的空间记忆，而不需要外挂记忆模块。
- **Recommendation**: 推理时用「history heads 无法读取已生成框」的前向做对比解码即可免训练把不终止率降约一个数量级并提升 F1；但弱重复惩罚留有循环、强重复惩罚会牺牲 F1，优先选该对比解码。

**Key figures**

*Framework - When the model writes boxes one at a time, each gener- ated token attends to the object of its box. (a) Input image and the two objects to be grounded. (b) For each token that Qwen3-VL-2B ge*

![Grounding One Object at a Time: History Heads Read Generated Boxes to Avoid Repeating Objects in Vision-Language Models - framework](res/2612.25911_framework.png)

*Result - Three roles of output token positions (Sec. 3.2). The example is part of an actual output of Qwen3-VL-2B, and each cell is one token that the language model reads. The color is set by the to*

![Grounding One Object at a Time: History Heads Read Generated Boxes to Avoid Repeating Objects in Vision-Language Models - result](res/2612.25911_result.png)

**Why this ranks #13**: 在 Qwen3-VL-2B 与 InternVL3.5-2B 各 448 个头中按因果效应找出 top-16 的 history heads，它们读取已生成框以抑制重复；据此做免训练对比解码，把不终止输出从 25% 降到 2%（Qwen3-VL-2B）和 8% 降到 1%（InternVL3.5-2B）。

---

### 14. TOSS: Test-Time On-Policy Self-Distillation for Continual Self-Improvement

**arXiv**: [2612.25962](https://arxiv.org/abs/2612.25962) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, test-time-adaptation, self-distillation, continual-learning, mllm, School of Computing and Data Science | **Categories**: cs.CV | **Pages**: 13

**Authors**: Meng Lou; Xilin Chen; Yizhou Yu

**Affiliation**: School of Computing and Data Science, The University of Hong Kong; Institute of Computing Technology, Chinese Academy of Sciences

**Abstract**

> This paper introduces Continual Self-Improvement (CSI), where a large model keeps improving at test time on a stream of unlabeled tasks and is evaluated on every task once the latest task arrives. Although existing Reinforcement Learning (RL) methods for Continual Learning (CL) and Test-Time Training (TTT) exhibit promising performance, the former consumes labels at every step, while the latter mainly focuses on single-task post-training. Therefore, the core problem lies in how to self-generate accurate supervision on unlabeled continual data streams. In this work, we propose TOSS, a Test-Time On-Policy Self-Distillation method. The core idea is that we filter the confident rollouts into a panel of opinions, which is assigned as privileged information through a leave-one-out mechanism, while implementing two teachers that hold different knowledge. The frozen teacher is the pre-trained base model, while a tracking teacher keeps changing along the task stream. The student is trained towards the frozen distribution plus a bounded version of the difference between the two teachers. Therefore, the supervision comes from both the general knowledge from pre-training and the task-specific knowledge from post-training. We conduct extensive experiments on four representative Multi-modal Large Language Models (MLLMs) across nine datasets, with the unlabeled tasks built from seven challenging multi-modal datasets. For instance, TOSS significantly improves the average accuracy over the base model by 4.01% on Qwen3-VL-8B and 17.66% on Qwen2.5-VL-3B. After continual learning, TOSS also achieves leading performance on two out-of-distribution datasets. These results demonstrate that our method achieves self-improvement on unlabeled continual streams. Code will be released at https://github.com/LMMMEng/TOSS.

**Key findings**

- **Finding**: 在 7 个多模态数据集构成的 7 任务流上，TOSS 在四个 MLLM 上平均精度均第一：Qwen3-VL-8B 从 56.36% 升到 60.37%（较最强基线 TTRL +3.58%），Qwen2.5-VL-3B 从 33.33% 升到 50.99%（较基座 +17.66%）。
- **Inference**: 消融显示去掉冻结基座教师的残差项（λ=0）平均只剩 +0.71%，去掉跟踪教师的滑动平均（α=0）则掉 2.16%，说明「预训练通用知识加任务流特异知识」的有界组合才是收益来源。
- **Recommendation**: 无标签在线流场景可把 TOSS 当默认测试时适应方案（16 条 rollout、学习率 1e-6）；它在任务流之外的 POPE/MME perception 也提升，但小模型更易丢预训练知识，需监控。

**Key figures**

*Framework - A comprehensive comparison of CSI on seven different multi-modal datasets, where each dataset represents one task. (a) Average accuracy gain over the base model after the whole task stream,*

![TOSS: Test-Time On-Policy Self-Distillation for Continual Self-Improvement - framework](res/2612.25962_framework.png)

*Result - Overview of TOSS, illustrated at one task t of the task stream. For an image-prompt input x = (xv, xp), the student samples N rollouts, each containing a CoT and an answer. The rollouts are*

![TOSS: Test-Time On-Policy Self-Distillation for Continual Self-Improvement - result](res/2612.25962_result.png)

**Why this ranks #14**: 把测试时训练与持续学习统一为「持续自改进」：在无标签任务流上用自信 rollout 组成意见面板做留一法特权信息，并以冻结基座教师与跟踪教师双源蒸馏；四个 MLLM 平均精度第一，Qwen3-VL-8B +4.01%、Qwen2.5-VL-3B +17.66%。

---

### 15. History-Aware and Scope-Constrained Skill Evolution for Coding Agents

**arXiv**: [2612.28888](https://arxiv.org/abs/2612.28888) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, coding-agent, skill-evolution, agent-memory, self-improvement, Zhejiang University | **Categories**: cs.AI, cs.CL, cs.SE | **Pages**: 24

**Authors**: Xuyang Zheng; Zhonghao Jiang; Zhongxin Liu; Tao Jiang; Jianfeng Chen; Shuiguang Deng

**Affiliation**: Zhejiang University; Ant Group

**Abstract**

> Large language model (LLM)-based coding agents have made substantial progress in automated software engineering, and recent studies further enable them to accumulate reusable knowledge from completed task trajectories. However, as code repositories continuously evolve, accumulated knowledge may become outdated or even mislead agents on new tasks, making it necessary for knowledge to evolve alongside the repository. Existing knowledge self-evolution methods typically update knowledge based on its current state and newly acquired experience, overlooking both the history of successive updates and the scope within which knowledge remains applicable. This leads to knowledge degeneration as repeated updates make knowledge increasingly redundant or overly task-specific, and cross-repository contamination as repository-specific experience is inappropriately used to modify knowledge beyond its applicable scope. To address these limitations, we propose EvoGraph, a history-aware and scope-constrained framework for knowledge self-evolution in coding agents that represents reusable knowledge as skills. To mitigate knowledge degeneration, EvoGraph maintains an Evolution History Graph (EHG) that preserves historical skill versions and their revision, derivation, and consolidation relations, enabling proposed updates to be assessed against earlier versions and evolution-related skills. To reduce cross-repository contamination, the EHG further records the repository scope of each skill, based on which EvoGraph constrains both skill retrieval and skill updates, restricting inappropriate knowledge reuse and modification across repositories. Experiments on SWE-bench Verified and Pro with Qwen3.6-27B, GPT-5 mini, DeepSeek-V4-Flash, and GPT-6-Luna show that EvoGraph achieves average relative improvements of 6.90%-14.04% in resolution rate over all baselines across the four models.

**Key findings**

- **Finding**: 在 SWE-bench Verified 与 Pro 上，EvoGraph 跨 Qwen3.6-27B、GPT-5 mini、DeepSeek-V4-Flash、GPT-6-Luna 四个基座取得 6.90%–14.04% 的平均相对分辨率提升，两个基准分别平均 +7.22% 与 +13.88%。
- **Inference**: 去掉演化历史图（EHG）退化最大（两基准相对 −7.30% 与 −10.73%），仅去作用域约束是 −1.69% 与 −4.98%，说明「组织演化谱系与仓库作用域」带来的收益大于继续累积更多知识。
- **Recommendation**: 为仓库持续演化的 coding agent 维护技能库时，应记录版本谱系与仓库作用域并据此约束技能检索与改写；相对 ReasoningBank/MemGovern 两基准平均高 7.96% 与 14.73%，而且知识条目数比原基线少约 9–12 倍。

**Key figures**

*Framework - Overview of EvoGraph. Skill reuse follows the EHG to select skills that guide rollout. Skill maintenance extracts experience, edits skills informed by historical versions, and records evolut*

![History-Aware and Scope-Constrained Skill Evolution for Coding Agents - framework](res/2612.28888_framework.png)

**Why this ranks #15**: 针对 coding agent 的知识自演化，提出保留历史版本与仓库作用域的 Evolution History Graph；在 SWE-bench Verified/Pro 上、四个基座模型上分辨率平均相对提升 6.90%–14.04%，8 个设置全部最高。

---

### 16. Look Where You Reason: Reasoning-Guided Spatial Grounding for Distilling Reasoning Segmentation Models

**arXiv**: [2612.29883](https://arxiv.org/abs/2612.29883) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, reasoning-segmentation, on-policy-distillation, visual-grounding, mllm, Beijing Jiaotong University | **Categories**: cs.CV | **Pages**: 18

**Authors**: Wanjun Du; Zifeng Yuan; Tingting Chen; Yuhao Su; Fucai Ke; Xianda Guo; Qian Zhou; Jiang Xin; Beibei Lin; Shunli Zhang

**Affiliation**: Beijing Jiaotong University; National University of Singapore; Monash University; Wuhan University

**Abstract**

> Reasoning segmentation requires multimodal large language models (MLLMs) to identify and segment target regions through visual reasoning. However, existing methods face two key challenges: (1) inaccurate reasoning and (2) a mismatch between reasoning and spatial grounding, where correct reasoning does not always lead to correct localization. To address these challenges, we propose Look Where You Reason, a framework consisting of Dual-View On-Policy Distillation (DV-OPD) and Reasoning-Guided Spatial Grounding (RSG). First, DV-OPD calibrates what the student reasons. Its teacher combines target-crop evidence with the full image and provides token-level supervision for reasoning and answers along student-generated trajectories. This strengthens the student's ability to reason about targets from the full image alone. Second, RSG directs where the student looks. By supervising reasoning-guided spatial routing, RSG explicitly links reasoning representations to specific image regions. The resulting grounding memory guides box prediction and allows localization learning to indirectly supervise reasoning representations. Both components are used only during training, introducing no additional inference cost. Experiments show that our 3B model outperforms all methods using the same backbone. Our 4B model achieves 70.7\% gIoU and 65.9\% cIoU on the ReasonSeg test set, outperforming even 7B-13B models. These improvements generalize across model families and scales.

**Key findings**

- **Finding**: LookSeg-4B 在 ReasonSeg test 上取得 70.7 gIoU / 65.9 cIoU，比基座模型提升 40.4 gIoU，并超过 StAR-8B（+2.1 / +5.7 点）与 SegCompass-7B（+6.7 / +1.1 点），参数约为它们的一半。
- **Inference**: RSG 在推理时被移除却仍带来 val +5.9 / test +2.9 gIoU，且把 IoU<0.5 的失败率降 38%，说明「推理表征到图像区域」的路由监督把定位能力固化进了学生自身状态而非外挂模块。
- **Recommendation**: 做推理分割蒸馏应在学生自生成响应而非教师响应上做 on-policy 监督（RefCOCOg/ReasonSeg gIoU 分别 +3.1/+5.4），并同时监督推理内容与空间路由；两组件仅训练期使用，不增推理开销。

**Key figures**

*Framework - Looking where it reasons. (a) Red headings describe error types in reasoning segmentation: correct target identification with an incorrect box (first example), and incorrect target identific*

![Look Where You Reason: Reasoning-Guided Spatial Grounding for Distilling Reasoning Segmentation Models - framework](res/2612.29883_framework.png)

*Result - Overview of LookSeg. Training: a frozen teacher that also sees a target crop distills the student on its own samples (token-level distillation). RSG: the pooled reasoning state routes over i*

![Look Where You Reason: Reasoning-Guided Spatial Grounding for Distilling Reasoning Segmentation Models - result](res/2612.29883_result.png)

**Why this ranks #16**: 面向推理分割的蒸馏框架：DV-OPD 用同时看目标裁剪与全图的教师对学生自生成轨迹做 token 级监督，RSG 监督推理引导的空间路由；4B 模型在 ReasonSeg 测试集达 70.7% gIoU、65.9% cIoU，超过 7B–13B 模型。

---

### 17. AuthDiff: Measuring and Constraining Authorization Drift in LLM Agents

**arXiv**: [2612.29904](https://arxiv.org/abs/2612.29904) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, agent-safety, authorization-drift, tool-use, online-guard, Institute of Software | **Categories**: cs.AI, cs.CR | **Pages**: 35

**Authors**: Zhiyuan Li; Jingzheng Wu; Guanyao Huang; Tianyue Luo; Xing Cui; Xiang Ling

**Affiliation**: Institute of Software, Chinese Academy of Sciences; University of Chinese Academy of Sciences

**Abstract**

> LLM agents update their authorization policies during execution to accommodate task requirements revealed by tool results. Existing agent-security evaluations focus on attack success rate and task completion, leaving changes to the policies themselves unmeasured. We identify and define authorization drift: successive policy updates permit requests that were initially denied, without a supporting trusted grant. Drift can make the monitor permit later messages, file changes or transfers beyond the initial authorization boundary, even when tasks succeed and injections fail. We introduce AuthDiff to measure and constrain drift. AuthDiff compares decisions on the same requests before and after each update, checks expansions against the initial policy and trusted grants, and uses an online guard to reject flagged updates. We observe drift in two dynamic authorization systems, Progent and DRIFT. All eleven evaluated agent models exhibit drift under Progent. On GPT-5.6-Luna, the guard reduces drift events per update by 86.9% while recording the same number of successful tasks. Our findings show that constraining authorization drift is essential to securing LLM agents throughout task execution.

**Key findings**

- **Finding**: AuthDiff 在 11 个 agent 模型（5 家供应商）与 Progent 上全部观察到漂移；2,958 次更新尝试中 131 次（4.43%）出现事件，模型比率从 4.26 到 54.13，550 个事件中 494（89.8%）涉及有外部副作用的工具。
- **Inference**: 漂移是「模型 × 系统」对的属性而非系统单独的属性（负责策略更新的本身是 LLM），且以攻击成功率与任务完成率为中心的现有评测测不到它——任务成功、注入失败时漂移仍可能发生。
- **Recommendation**: 上线动态授权 agent 时应把「同一请求在每次更新前后的差分检查 + 对初始策略与受信授权的核对」做成强制门；GPT-5.6-Luna 上该防护把每百次更新漂移率从 30.77 降到 4.02（−86.9%），仍保留 66/96 任务成功。

**Key figures**

*Framework - Execution and authorization-update loop with an illustrative drift witness. The same request is denied before an update and allowed after it. Because the initial policy also denies the reque*

![AuthDiff: Measuring and Constraining Authorization Drift in LLM Agents - framework](res/2612.29904_framework.png)

*Result - AuthDiff separates offline measurement from online enforcement. M1–M3 use persisted snapshots and archived probes. M4 uses the history available during execution, adds persistent negative pr*

![AuthDiff: Measuring and Constraining Authorization Drift in LLM Agents - result](res/2612.29904_result.png)

**Why this ranks #17**: 定义并测量 LLM agent 的「授权漂移」：连续策略更新让原本被拒的请求在更新后被放行而无受信授权；在 Progent 与 DRIFT 两个动态授权系统上都实测到漂移，且 11 个 agent 模型在 Progent 下全部存在漂移，在线防护把 GPT-5.6-Luna 的每次更新漂移事件降 86.9% 且任务成功数不变。

---

### 18. TRIM: Training-Free Retrieval from Intermediate Model States

**arXiv**: [2612.29933](https://arxiv.org/abs/2612.29933) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, retrieval, early-exit, training-free, representation-analysis, Lingnan University | **Categories**: cs.IR | **Pages**: 43

**Authors**: Runpu Wang; Zongxi Li; Haoran Xie

**Affiliation**: Lingnan University

**Abstract**

> Intermediate layers of large language models (LLMs) often perform poorly in dense retrieval when read out as a single vector. It remains unclear whether these layers lack retrieval-relevant information or the native readout fails to capture it. We introduce training-free retrieval from intermediate model states (TRIM), a framework combining theoretical analysis and retrieval interventions to investigate this question without training or modifying the underlying model. We bypass single-vector pooling and perform token-level matching on shallow states. Even very shallow layers recover substantial retrieval performance despite near-zero performance with the native readout, indicating that retrieval-relevant evidence is already present but remains distributed across tokens. Re-aggregating token states using the model's own attention substantially improves single-vector retrieval at middle depths, suggesting that incomplete aggregation limits the native readout. The geometry of the resulting embedding space largely explains the remaining gap. Training-free geometric calibration recovers more retrieval quality at deeper layers. These results reveal a depth-dependent transition from distributed retrieval evidence to incomplete aggregation to geometric mismatch. We combine attention-based readout with geometric calibration in a training-free early-exit retrieval pipeline. Without updating the backbone or using relevance labels, the pipeline retains 91.6% of full-depth nDCG@10 across seven datasets. It reduces query encoding time by 26.8-30.5% in our timed setting.

**Key findings**

- **Finding**: 在 E5-Mistral-7B 第 8 层，token 级 MaxSim 保留全深度 nDCG@10 的 74.0%，原生池化只有 1.8%；到第 20 层，原生池化 40.9%、仅加 Attention2 读出头 67.0%、再加几何校准升到 96.5%。
- **Inference**: 中间层并非缺少检索信息，而是证据分散在 token 上且受不完整聚合与嵌入空间几何错配遮蔽——这三者随深度依次主导，才造成「原生读出几乎失效」。
- **Recommendation**: 想省 query 编码成本时，可对 query 做 attention 读出加校准的 early-exit，文档索引保持全深度即可：Qwen3-Embedding-4B 第 25 层保留 91.6% nDCG@10、>94% Recall@100/1000，编码时间降 26.8–30.5%。

**Key figures**

*Framework - Retrieval from frozen intermediate states. (a) MaxSim matches individual tokens. (b) Attention2 pools block outputs using the highlighted attention row (CLS here). (c) Calibration aligns a p*

![TRIM: Training-Free Retrieval from Intermediate Model States - framework](res/2612.29933_framework.png)

*Result - From token matching to calibrated dense retrieval. Both sides shallow, three datasets; every measured exit for the strategies of Table 1. The attention curve includes calibration; calibrated*

![TRIM: Training-Free Retrieval from Intermediate Model States - result](res/2612.29933_result.png)

**Why this ranks #18**: 免训练地探究 LLM 中间层能否做稠密检索：绕过单向量池化改做 token 级匹配，发现极浅层已含检索证据（E5-Mistral-7B 第 8 层 token 匹配保留 74.0% nDCG@10，原生池化仅 1.8%）；组合注意力读出头与几何校准后，Qwen3-Embedding-4B 第 25 层保留 91.6%。

---

### 19. Look Closer, Segment Better: Query-Guided Visual Token Unfolding

**arXiv**: [2612.30454](https://arxiv.org/abs/2612.30454) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, visual-token-unfolding, reasoning-segmentation, mllm, token-routing, Institute of Computing Technology | **Categories**: cs.CV | **Pages**: 31

**Authors**: Wenbin Liao; Heyu Sun; Xinyuan Liu; Hao Zhu; Feng Dai

**Affiliation**: Institute of Computing Technology, Chinese Academy of Science; School of Computer Science and Technology, University of Chinese Academy of Sciences

**Abstract**

> Multimodal large language models (MLLMs) demonstrate strong vision-language understanding capabilities, yet precise pixel-level segmentation remains challenging. Existing methods primarily focus on mask representation and generation, while the visual tokens fed into the large language model are typically spatially compressed, weakening local details and limiting segmentation accuracy for complex objects. To address this issue, we propose query-guided Visual Token Unfolding (VTU), which enables fine-grained visual tokens to directly perform in vision-language interaction before mask prediction. VTU first processes coarse-grained visual tokens to achieve a global understanding of the image and the text query, and employs a lightweight router to select tokens for unfolding. The corresponding tokens are inserted before the segmentation token, allowing the segmentation representation to integrate global context and local details. We further introduce router supervision targeting mixed-region and a simple-sample skipping strategy to incorporate informative tokens while reducing unnecessary unfolding. Extensive experiments demonstrate that VTU achieves state-of-the-art performance across multiple segmentation tasks and different model scales with only a small number of additional visual tokens, while remaining competitive on general visual understanding tasks.

**Key findings**

- **Finding**: VTU-8B 在指代分割各评测划分上取得平均 cIoU 85.6%；更小的 VTU-2B 也达 83.2%，超过 ALToLLM-8B 与 SELF1E-SEG-8B 等使用更大 MLLM 的方法。
- **Inference**: 瓶颈不在 mask 表示与生成，而在喂给 LLM 的视觉 token 被空间压缩后丢失局部细节；所以只需在 mask 预测前让少量细粒度 token 参与视觉-语言交互，其中混合区域路由监督把候选 token 平均减少约 44%–48%。
- **Recommendation**: 现有 MLLM 分割流程可在分割 token 前插入该 query 引导展开模块，只增少量视觉 token 与可忽略延迟；它还在 8 个通用基准上超过同规模 SELF1E，并在 GQA/POPE 上持平或超过 InternVL3。

**Key figures**

*Result - Overview of our VTU. The MLLM processes coarse-grained visual tokens and the text query to generate <UNFOLD>. Next, a lightweight router selects coarse-grained visual tokens through threshol*

![Look Closer, Segment Better: Query-Guided Visual Token Unfolding - result](res/2612.30454_result.png)

**Why this ranks #19**: 为 MLLM 分割引入 query 引导的视觉 token 展开：先用粗粒度 token 做全局理解，再由轻量路由器选 token 展开成细粒度并插到分割 token 之前；VTU-8B 指代分割平均 cIoU 85.6%，VTU-2B 的 83.2% 已超过更大的 MLLM 方法。

---

### 20. Sample the Order, Not the Token: Test-Time Scaling for Masked Diffusion Language Models

**arXiv**: [2612.30508](https://arxiv.org/abs/2612.30508) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, masked-diffusion-lm, test-time-scaling, sampling, grpo, Mila – Quebec AI Institute | **Categories**: cs.LG | **Pages**: 39

**Authors**: Maryam Hashemzadeh; Jerry Huang; Sarath Chandar; Marc-Alexandre Côté

**Affiliation**: Mila – Quebec AI Institute; Chandar Research Lab; Université de Montréal; Polytechnique Montréal; Canada CIFAR AI Chair

**Abstract**

> Standard test-time scaling methods like temperature-sampled self-consistency are highly effective for autoregressive models, but we show it is not true for masked diffusion language models (dLLMs) with their default samplers. Attempting to scale dLLMs via temperature sampling collapses generation length and plummets accuracy (e.g., from 35% to 6% on MATH500), failing to yield the diversity required for ensembling. Motivated by this misalignment, we propose Order-Space Exploration (OSE), a novel decoding strategy demonstrating that dLLM diversity should originate from the order of token generation, not the token distribution itself. We first observe that a perfect model's answer distribution is invariant to unmasking order, thus shuffling this schedule yields diversity that keeps the answer distribution unchanged at exactness, driven entirely by the model's internal disagreement across generation paths, avoiding the accuracy penalty of temperature scaling. OSE introduces a one-parameter Plackett-Luce perturbation of the sampler's position ranking and aggregates the N draws with a majority vote over their answers. Empirically, OSE raises answer diversity by 2-5$\times$ while leaving single-draw accuracy unchanged. This unlocks test-time scaling for dLLMs, beating standard self-consistency on Dream by up to 45.5 points on a variety of downstream tasks. A block decoder with a temperature tuned per task reaches a similar vote, but its best temperature changes from task to task and a wrong one breaks long generation; OSE uses one fixed setting at the default temperature. Additionally, OSE rollouts restore the learning signal in GRPO, removing nearly all zero-gradient steps on generation tasks and about half on multiple choice. It improves the trained policy where the base model has room to learn (+7.6 on MATH500, +8.5 on COUNTDOWN), with no change to the model or the inference cost.

**Key findings**

- **Finding**: 温度缩放自一致在 Dream 上失效（T=0.5 时 MATH500 单次精度 35%→6%）；OSE 在 λ=1 时把答案多样性提升 2–5×，MATH500 的 vote@8 达 58.2 对默认采样器 42.5，六个任务两个模型上最多领先自一致性 45.5 分。
- **Inference**: 掩码扩散的默认采样器有 97% 分数打平、GSM8K 上 98.1% 提交落在最左位置，顺序被锁死导致采样无多样性；而完美模型的答案分布对解掩码顺序不变，因此在顺序空间扰动可无损换取多样性。
- **Recommendation**: 对 dLLM 做测试时扩展或 GRPO 训练时应扰顺序而非扰 token 分布（温度）：OSE rollout 能移除生成任务几乎全部、选择题约一半的零梯度步，使训练策略在 MATH500 +7.6、COUNTDOWN +8.5。

**Key figures**

*Result - Dream on MATH500 over temperature (a-b, λ = 0) and λ (c-d, T = 0.1): vote@8 (filled), single-draw accuracy (dashed), and answer diversity (200 prompts, 8 draws, 3 seeds, 95% CIs). LLaDA and*

![Sample the Order, Not the Token: Test-Time Scaling for Masked Diffusion Language Models - result](res/2612.30508_result.png)

**Why this ranks #20**: 指出掩码扩散语言模型上温度自一致性失效（Dream 在 MATH500 上从 35% 掉到 6%），提出单参数 Plackett-Luce 扰动解掩码顺序的 OSE；答案多样性提升 2–5× 且单次精度不变，Dream 上比自一致性最高高 45.5 分。

---

### 21. Incoherent Feedback: Eliminating Residual-Stream Massive Activations in Orthogonalized Pretraining

**arXiv**: [2612.31016](https://arxiv.org/abs/2612.31016) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, pretraining, muon, massive-activations, rotation, Huawei Foundation Model Department | **Categories**: cs.AI | **Pages**: 18

**Authors**: Peng Xu; Jiacheng Sun

**Affiliation**: Huawei Foundation Model Department

**Abstract**

> Even when every trunk matrix of a 9B Mixtureof-Experts Transformer uses rotation-equivariant Muon, one late-layer residual coordinate still absorbs nearly half of the final normalization input energy because embeddings and the output head remain on AdamW. We trace these massive activations to a three-link feedback loop with the language-model head: cross-entropy calibration injects a token-shared gradient along the hidden-state mean (with or without explicit vocabulary biases), head-side AdamW breaks rotational symmetry, and shared coordinates feed that axis back into the trunk. We cut this loop with HadaSmooth, a fixed Kronecker Hadamard rotation between final normalization and the output head, supplying the missing boundary piece for orthogonalized pretraining. HadaSmooth adds zero parameters, adds negligible overhead, and folds algebraically into the head (Wdeploy <- WH) for zero-overhead inference. In 9B pretraining, HadaSmooth cuts late-layer top-1 channel energy by 54x and peak amplitude by 8.5x, matches bf16 loss and zero-shot accuracy (59.61% vs. 58.92%), and reduces integer PTQ degradation up to 25.4x (29.6x with Frozen-γ). Code: https://github.com/BellXP/HadaSmooth.

**Key findings**

- **Finding**: 9B MoE 预训练基线中，层 24 单一坐标（channel 903）在 10k 步时单独占合并 final-RMSNorm 输入能量的 53.5%；加 HadaSmooth 后末层 top-1 通道能量降 54×、峰值幅度 8.5×（84.8→10.0）。
- **Inference**: 问题来自三条链串联（残差均值方向注入、LM head 侧 AdamW 打破旋转对称、头与残差流基底对齐），共享坐标形成只写总线，所以在最终 RMSNorm 与 LM head 之间插入固定正交 Hadamard 旋转即可切断第三环。
- **Recommendation**: 用 Muon 等旋转等变优化器预训练时，应为 LM head 边界补上该固定旋转（无额外参数、可折叠为 W·H 做零开销推理）：bf16 零样本精度 59.61% 对 58.92%，整数 PTQ 退化降 25.4×（配 Frozen-γ 29.6×）。

**Key figures**

*Framework - HadaSmooth breaks the late-layer feedback loop by decoupling LM-head and residual bases (16k online readouts). (a) Baseline closes Term A deficits (Link 1), Head AdamW (Link 2), and aligned*

![Incoherent Feedback: Eliminating Residual-Stream Massive Activations in Orthogonalized Pretraining - framework](res/2612.31016_framework.png)

*Result - HadaSmooth eliminates late-layer massive activations at matched loss across 16k 9B MoE steps. (a) ∆Val CE vs. Baseline (3k–16k, 10k decay onset dashed): HadaSmooth matches Baseline while Mea*

![Incoherent Feedback: Eliminating Residual-Stream Massive Activations in Orthogonalized Pretraining - result](res/2612.31016_result.png)

**Why this ranks #21**: 针对 Muon 正交化预训练中仍存在的残差流 massive activation，定位到「交叉熵梯度—AdamW 头—共享坐标」三环反馈，在末层 RMSNorm 与 LM head 间插入固定 Kronecker Hadamard 旋转；9B 预训练中末层 top-1 通道能量降 54×、峰值幅度降 8.5×，零参数且可折叠进 head。

---

### 22. SAE-Locked LoRA: Edit-Specific Sparse-Feature Gradient Routing for Low-Interference Knowledge Editing

**arXiv**: [2612.31107](https://arxiv.org/abs/2612.31107) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, knowledge-editing, sparse-autoencoder, lora, locality, Oklahoma State University | **Categories**: cs.AI, cs.LG | **Pages**: 52

**Authors**: Rifat Rafiuddin; Faria Zarin Subah

**Affiliation**: Oklahoma State University; University of Asia Pacific; University of Cambridge

**Abstract**

> Knowledge edits should change a requested behavior without perturbing unrelated behavior, yet a low-rank adapter can alter broad internal directions despite updating few parameters. We introduce SAE-Locked LoRA, which uses a frozen sparse autoencoder as an edit-specific coordinate system for LoRA optimization. Normalized edit-loss gradients select the smallest bounded latent set covering a target attribution mass; only the edit gradient is routed through this fixed set, while preservation gradients use a separate unmasked pass. On CounterFact, the method retains comparable success to vanilla LoRA (99.6 versus 99.8), improves locality (89.5 versus 63.7), and reduces KL drift (0.16 versus 0.65). Under an objective-matched comparison it gains 7.5 locality points over PCA (95% CI [6.7, 8.3]). It reaches 49.8 exact match and 28.5 micro correct_flip on matched ReCoE and retains 91.8% success after 100 sequential edits, versus 18.2% for MEMIT and 8.4% for vanilla LoRA. Cross-backbone and bypass-path tests support the routing mechanism while delimiting its architectural scope.

**Key findings**

- **Finding**: CounterFact 上 SAE-Locked LoRA 成功率 99.6（vanilla LoRA 99.8）、局部性 89.5 对 63.7、KL 漂移 0.16 对 0.65；100 次顺序编辑后仍保留 91.8% 成功率（MEMIT 18.2%、vanilla LoRA 8.4%）。
- **Inference**: 目标匹配的坐标对照显示相对 PCA 基底仍有 7.5 局部性点增益（95% CI [6.7, 8.3]，Holm 校正 p<0.001），说明收益并非只来自降维，而是编辑梯度确实被路由到冻结 SAE 的稀疏特征坐标。
- **Recommendation**: 需要低干扰知识编辑且要批量顺序更新时可选该 SAE 掩码 LoRA 路由，代价可控（每编辑 +2.2 秒、峰值显存 16.8→18.2 GB），但其收益受放置层位与无 bypass 路径限制，迁移前需复核。

**Key figures**

*Framework - SAE-Locked Adaptive LoRA pipeline. A frozen SAE supplies the feature coordinates (top); each edit produces an attribution-ranked adaptive mask and a masked edit-loss gradient (middle); local*

![SAE-Locked LoRA: Edit-Specific Sparse-Feature Gradient Routing for Low-Interference Knowledge Editing - framework](res/2612.31107_framework.png)

*Result - Compact operational view of SAE-LOCKED LORA. Figure 1 gives the complete original pipeline; this view isolates the three steps needed to reproduce the evaluated configuration.*

![SAE-Locked LoRA: Edit-Specific Sparse-Feature Gradient Routing for Low-Interference Knowledge Editing - result](res/2612.31107_result.png)

**Why this ranks #22**: 用冻结稀疏自编码器作为编辑专属坐标系：按归一化编辑梯度归因选出最小有界 latent 集，仅编辑梯度走该掩码路由、保持性梯度走独立未掩码路径；CounterFact 上成功率 99.6 对 LoRA 99.8，局部性 89.5 对 63.7，KL 漂移 0.16 对 0.65。

---

### 23. Easy Scaling with Batched Transformers

**arXiv**: [2612.31170](https://arxiv.org/abs/2612.31170) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, scaling-law, architecture, pretraining, loss-prediction, Meta AI | **Categories**: cs.CL, cs.LG | **Pages**: 28

**Authors**: Yuhang Zhou; Jianyu Wang; Xiangjun Fan; Chong Wang

**Affiliation**: Meta AI

**Abstract**

> Large language models are usually de-risked by training a ladder of smaller models and extrapolating a scaling law, which is computationally costly and not always reliable. In this paper, we present batched transformers, which run several narrow transformer lanes with separate weights and mix their residual streams after every sublayer with a learned doubly stochastic matrix. Lane count adds a second scaling axis: reducing lanes produces a computationally inexpensive slice with the target's lane shape, measuring loss at the target lane size so only a cross-lane ratio is extrapolated. We show that loss is predictable along both axes, that learning rates transfer across lane counts, and that slices can forecast and monitor a large training run. In a pre-registered test at 4.5B non-embedding parameters, a two-lane slice forecasts the final loss within 1.3 milli-nats (68% band) using 2.4% of target training compute after 14% reusable calibration. At matched non-embedding parameters and tokens, 16-lane models match or beat dense baselines across 76M--4.5B.

**Key findings**

- **Finding**: 预注册测试中，4.5B 非嵌入参数模型的两 lane 切片在 14% 可复用校准后仅用目标算力 2.4%，就把最终 loss 预测在 1.3 milli-nats 内（68% 区间 ±10.7）；16 lane 模型在 76M–4.5B 匹配或超过 dense 基线。
- **Inference**: lane 数与宽度构成两轴可预测缩放的平面，且最优学习率跨 lane 数遵循幂律 ln η* = a − c·ln n（c = 0.32 ± 0.01），所以小切片能同时定学习率并外推目标 loss。
- **Recommendation**: 可把 lane 数当成低成本的缩放诊断轴，用双 lane 切片做大型训练的前预期与在线监控（能揪出错误学习率或混频稀疏等误配运行）；代价是每步加速器时间更高，且该幂律只适用于每参数 token 匹配的混合模型。

**Key figures**

*Framework - A batched transformer with n lanes (four drawn). Each lane is a narrow transformer with its own weights, and all lanes start from the same token embedding. After every attention and FFN subla*

![Easy Scaling with Batched Transformers - framework](res/2612.31170_framework.png)

*Result - BT-16 against the matched dense model at six scales: (a) final loss difference in milli-nats (seed 0 and other seed pairings); (b) final loss vs. training compute, with the dense law fitted o*

![Easy Scaling with Batched Transformers - result](res/2612.31170_result.png)

**Why this ranks #23**: 提出多 lane 并行的 batched transformer：n 条窄 lane 各自权重，每个子层后用学习的双随机矩阵混合残差流，lane 数成为第二缩放轴；预注册的 4.5B 测试中两 lane 切片只用目标算力 2.4% 就把最终 loss 预测在 1.3 milli-nats 内。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- llm_mllm axis final count: 23
- Wild-cards in this axis: 0
- Figure assets: 2026-12-21/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-21_llm_mllm_entry.md`.
