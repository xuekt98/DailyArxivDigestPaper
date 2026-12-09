# Mine Arxiv Daily Digest - 2026-12-09 (LLM / VLM 与其强化学习 Axis, 20 papers)

**Generated**: 2026-12-09 23:00 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-12-08 (announced 2026-12-09 01:00 UTC)

**Batch window**: 2026-12-04T19:00:00Z .. 2026-12-08T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: llm_vlm (20 papers, base 18, cap 20)

**Directions**: llm_core (8), vlm_core (5), llm_vlm_rl (7)

**Selection**: 20 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 大语言模型与视觉语言模型的设计、推理、agent、效率与上下文工作，以及面向 LLM / VLM 的 RL 与偏好优化、奖励模型

**Wild-card**: 0 篇 —— llm_core 533 篇、vlm_core 210 篇、llm_vlm_rl 91 篇够格候选远超本轴 20 个席位，其中 llm_vlm_rl 有 16 篇 rel≥9 而只拿到 7 篇；本轴已撞到 axis 上限 20，没有启用任何补位名额。

本轴 20 篇超 base 18 两篇，并**撞到 axis 上限 20**：llm_core 8 篇（基准 8）、vlm_core 5 篇（基准 5）、llm_vlm_rl 7 篇（基准 5，超 2）。llm_vlm_rl 有 16 篇 rel≥9 供给只拿到 7 篇，超基准名额由本轴的 axis_surplus 吸收而非跨轴转移。本轴主线是「把推理成本与视觉 token 用量量出来」。

---

## LLM 核心（架构 / 推理 / agent / 效率 / 上下文） · `llm_core` (8 papers)

8 篇的主线是「把推理成本与长度量出来」。停止条件：RAPS 用风险估计器自适应选探针间隔，四个 GPTQ W4A4 模型上准确率提 14.61 个点、生成 token 降 50.8%；LiTe 用 d+1 参数的逻辑回归线性探针在潜在 CoT 上判停，20 个冻结模型平均少 30% 潜在步而精度只差 0.31 分。记忆与稀疏：CarryKV 无训练保留原上下文 KV 并重定位 key，13 个模型平均 dual recovery 80.3% 对 SnapKV 39.9%；Corrected Fisher 用 per-head 记忆长度修正重要度，Gated DeltaNet 1.3B 上 2K token 校准即达 32K 剪枝性能、提速 2.03 倍；Poisson 核初始化让 5B 稀疏 MoE 少用 39% token 达基线损失。系统：QScientist 让 agent 自主搜量化方案，4 小时比 MACaQ 快 1.26 倍；700B MoE 加第二次循环只增 0.74% 参数却匹敌加 38% 参数的扩容，pass 率高 8.5 到 20.9 点。ForeAct 前瞻规划比 ReAct 高 8.6 点、死路进入率从 9.7% 降到 3.4%。

### 1. Shortening Reasoning Traces in Quantized Models via Risk-Adaptive Probe Scheduling

**arXiv**: [2612.12491](https://arxiv.org/abs/2612.12491) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, quantized-reasoning, probe-scheduling, early-stopping, gptq-w4a4, token-efficiency, Institute of Automation | **Categories**: cs.AI | **Pages**: 23

**Authors**: Zhilei Liu; Peisong Wang; Yuantian Shao; Chuangyi Li; Yuanteng Chen; Qinghao Hu; Gang Li; Jian Cheng

**Affiliation**: Institute of Automation, Chinese Academy of Sciences; School of Artificial Intelligence, University of Chinese Academy of Sciences; Zhongguancun Academy; NJUST

**Abstract**

> Low-bit quantization reduces per-token decoding costs, but quantized reasoning models often generate longer trajectories that offset these savings. Prior work seeks to reduce redundant reasoning but often relies on stopping cues that quantization can alter. We observe that asking quantized models for short answers during reasoning often yields stable, correct answers well before generation ends. This creates an opportunity to shorten reasoning through answer consistency, but closely spaced probes can repeat a temporary error, while widely spaced probes prolong redundant generation. We therefore propose Risk-Adaptive Probe Scheduling (RAPS), which builds a lightweight risk estimator using a small calibration set to adaptively choose a probe interval for each question and stops when two consecutive probe answers agree. Across four GPTQ W4A4 models and six benchmarks, RAPS improves mean accuracy by 14.61 percentage points and reduces generated-token cost by 50.8% on average relative to unmodified generation with the same quantized models, including all probe outputs. Qwen3.5-27B achieves measured speedups ranging from 1.20 to 3.61 times across five benchmarks.

**Key findings**

- **Finding**: 在四个 GPTQ W4A4 模型和六个基准上，RAPS 相对同款量化模型平均把准确率提高 14.61 个百分点，同时把生成 token 成本平均压低 50.8%，且该成本已计入探测输出。
- **Inference**: 量化推理链变长是低比特解码的副作用，因此缩短轨迹能同时改善精度与吞吐，而不只是省 token。
- **Recommendation**: 做低比特推理服务时可先接入答案一致性探测作基线，再按题目难度学习探测间隔，不要直接依赖容易被量化扰动的停止标记。

**Key figures**

*Framework - Quantization and early answer stability. (A) Mean Vanilla output tokens under BF16 and GPTQ W4A4 on both evaluated tasks. (B) For each W4A4 model and task, cells show the percentage of all q*

![Shortening Reasoning Traces in Quantized Models via Risk-Adaptive Probe Scheduling - framework](res/2612.12491_framework.png)

*Result - Probe timing in Qwen3.5-27B W4A4. (A) Ten sentence-end probes agree on a wrong answer be- fore a later diagnostic probe returns the correct answer. Fractions report answer losses among full-*

![Shortening Reasoning Traces in Quantized Models via Risk-Adaptive Probe Scheduling - result](res/2612.12491_result.png)

**Why this ranks #1**: 低比特量化会拉长推理链，作者用小校准集训练风险估计器，按题自适应选探测间隔，并以连续两次探测答案一致作为停止条件；四个 GPTQ W4A4 模型、六个基准上平均准确率提升 14.61 个百分点，生成 token 成本平均降低 50.8%，且已计入全部探测输出。

---

### 2. LiTe: A Linear Probe Is Enough to Stop Latent Reasoning

**arXiv**: [2612.12575](https://arxiv.org/abs/2612.12575) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, latent-cot, linear-probe, adaptive-compute, stopping-gate, inference-speedup, [unverified] | **Categories**: cs.CL, cs.LG | **Pages**: 15

**Authors**: Jinho Ju; Minhyeok Lee

**Affiliation**: [unverified]

**Abstract**

> Latent chain-of-thought (CoT) models reason through a fixed number K of continuous latent steps and spend the same computation on easy and hard questions. Their answers usually settle before step K, at a step that varies across questions. We show that a linear probe on the latent thoughts of a frozen model is enough to decide when to stop. LiTe (Linear Thought Exit) uses such a probe, a logistic regression with d+1 parameters, as a plug-and-play stopping gate. Its training labels are derived from the number of steps in the reference solution and require no additional annotation. At inference, reasoning ends at the first step whose stop probability exceeds a threshold chosen on validation data. Across 20 frozen models (five backbones, four methods), LiTe reduces latent steps by 30% on average and by up to 73% while keeping average accuracy within 0.31 points of the original models. This also lowers end-to-end latency. The number of steps adapts to difficulty, growing with the length of the reference solution and shrinking on easier test sets. Compared with two stopping methods that retrain the backbone (a reinforcement-learning policy and a jointly trained exit head), LiTe loses less accuracy and trains in minutes rather than tens of GPU-hours.

**Key findings**

- **Finding**: 在 20 个冻结模型（5 个骨干、4 种方法）上，LiTe 平均减少 30% 的隐式推理步数、最高减少 73%，而平均准确率与原模型的差距不超过 0.31 分。
- **Inference**: 答案在第 K 步之前就已收敛且收敛点随题目难度浮动，因此冻结表示上的轻量探针足以承担自适应算力分配。
- **Recommendation**: 想省算力又不想重训骨干时，可直接在隐式 CoT 模型上加一个线性停止头，标签由参考解步数自动生成。

**Key figures**

*Framework - Left: a latent-CoT model runs the same K latent steps on every question. Right: LiTe keeps the model frozen and adds one shared linear gate that reads each latent thought zk and outputs a st*

![LiTe: A Linear Probe Is Enough to Stop Latent Reasoning - framework](res/2612.12575_framework.png)

*Result - Accuracy when only part of the K latent steps is used, relative to full-K accuracy (averaged over the four main test sets). Thin lines: the 20 models. Thick lines: mean per method. Dotted li*

![LiTe: A Linear Probe Is Enough to Stop Latent Reasoning - result](res/2612.12575_result.png)

**Why this ranks #2**: 隐式 CoT 模型固定跑 K 步，答案其实早就收敛：作者用一个只有 d+1 个参数的逻辑回归线性探针读取冻结模型的隐式思维状态充当停止门，在 20 个冻结模型（5 个骨干、4 种方法）上平均减少 30% 隐式步数、最多 73%，平均准确率与原模型相差不超过 0.31 分，训练只需几分钟而非几十 GPU 小时。

---

### 3. Same Text, Different Bindings: Relational Memory in Contextualized KV States

**arXiv**: [2612.12618](https://arxiv.org/abs/2612.12618) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, kv-cache, relational-memory, contextualized-state, training-free, dual-recovery, Computer Science and Engineering | **Categories**: cs.AI, cs.CL | **Pages**: 24

**Authors**: Jeongho Yoon; Heuiseok Lim

**Affiliation**: Department of Computer Science and Engineering, Korea University

**Abstract**

> Two conversations can yield the same summary even when they assign a project to different teams. Can a language model still tell which team is responsible once the original conversation is gone? We show that the key-value(KV) states of summary tokens can preserve relationships that the text leaves unstated. We introduce CarryKV, a training-free method that retains the states computed in the original context and repositions their keys for reuse in a new context. We evaluate CarryKV using controlled entity and value lists and NatRel, a collection of 120 pairs of synthetic conversations spanning eight everyday relations. Within each pair, we swap the values assigned to two entities while keeping the memory and question tokens identical. We measure dual recovery, the fraction of swapped entities for which the model answers correctly in both histories. On NatRel, we compare CarryKV with head-wise SnapKV across 13 models at equal KV budgets. When the question is unknown at cache construction, CarryKV achieves higher dual recovery on all 13 models, averaging 80.3% versus 39.9% for SnapKV using the full memory to select source tokens. When the question is known, both methods exceed 92% mean dual recovery on that question. Reusing the same caches for other questions yields 81.4% for CarryKV and 19.2% for SnapKV.

**Key findings**

- **Finding**: 在 NatRel 的 120 对合成对话上，CarryKV 在全部 13 个模型上双恢复率都高于逐头 SnapKV，平均 80.3% 对 39.9%；问题在构造缓存时未知时差距最大。
- **Inference**: 摘要 token 的键值状态携带了文本未明说的实体绑定关系，因此换上下文复用缓存时保留源侧状态优于按匹配文本重算。
- **Recommendation**: 做长对话摘要缓存复用时，可直接迁移源上下文的键值状态并重定位键，而不必按新文本重新编码整段记忆。

**Key figures**

*Framework - Textual memory versus contextualized memory. A compact memory retains entities and val- ues without explicitly specifying their relations. Fresh Text recomputes memory KV without the source*

![Same Text, Different Bindings: Relational Memory in Contextualized KV States - framework](res/2612.12618_framework.png)

*Result - CarryKV and the matched-text restart. (a) Identical memory tokens acquire different KV states under counterfactual histories. (b) Source-side KV is discarded, while memory KV is retained and*

![Same Text, Different Bindings: Relational Memory in Contextualized KV States - result](res/2612.12618_result.png)

**Why this ranks #3**: 同一份摘要文本背后可能绑定了不同的实体关系，作者证明 KV 状态本身就保存了文本没写出的关系：免训练的 CarryKV 保留原上下文算出的键值状态并重新定位其键，在 NatRel 的 120 对、覆盖八种日常关系的合成对话上，13 个模型的双恢复率平均 80.3%，而 SnapKV 只有 39.9%。

---

### 4. Poisson-Kernel Attention Initialization for Sparse MoE Pretraining

**arXiv**: [2612.12933](https://arxiv.org/abs/2612.12933) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, sparse-moe, attention-init, rope-bias, expert-starvation, pretraining-efficiency, Independent Researcher | **Categories**: cs.CL, cs.LG | **Pages**: 25

**Authors**: Jiang Wu; Yutong Song; Hongbo Wang; Guanghe Cao; Jeff Lei Liang

**Affiliation**: Independent Researcher; University of California, Irvine; Google DeepMind; Oracle

**Abstract**

> Sparse Mixture-of-Experts (MoE) architectures substantially improve language model scaling, but routed experts in shallow layers are observed to stop updating and shrink early in pretraining as expert sparsity grows under AdamW. We address this issue with a simple, hyperparameter-free multi-scale attention initialization based on the Poisson kernel. Given standard rotary attention, our method initializes rotary query-key biases via RoPE's frequency hierarchy into local-to-global lookback windows across heads, and rescales each head's output projection to match the initial variance of uniform attention. On a 5B-parameter MoE activating 8 of 512 routed experts per token, our initialization reaches the 20k-step validation loss of standard, local-convolution, and auxiliary-loss baselines using 39%, 26%, and 18% fewer tokens, respectively. It also activates attention across all layers and keeps shallow experts actively learning without altering the model architecture or training objective. This approach is motivated by our finding that in bias-free rotary attention, purely positional scoring starts at a zero-gradient saddle point that deeper layers escape first. Once deeper layers monopolize local context, earlier attention layers stay idle and pass only single-token inputs to shallow experts, starving them of learnable signal.

**Key findings**

- **Finding**: 在 5B 参数、每 token 激活 8 个（共 512 个）路由专家的 MoE 上，Poisson Init 用 39%、26%、18% 更少的 token，分别追平标准、局部卷积和辅助损失三种基线的 20k 步验证损失。
- **Inference**: 标准训练下有 25.0% 的注意力参数和 45.6% 的路由专家参数停滞不更新，说明浅层专家饿死源于位置打分的零梯度鞍点而非容量不足。
- **Recommendation**: 做稀疏 MoE 预训练时可直接套用这一零成本初始化，它不改架构与训练目标，却能让浅层路由专家持续参与学习。

**Key figures**

*Framework - Step-zero attention windows under standard RoPE versus*

![Poisson-Kernel Attention Initialization for Sparse MoE Pretraining - framework](res/2612.12933_framework.png)

*Result - Early-layer expert starvation during 20k-step standard pretraining of a 5B MoE. Shallow routed experts (red) exhibit (a) high*

![Poisson-Kernel Attention Initialization for Sparse MoE Pretraining - result](res/2612.12933_result.png)

**Why this ranks #4**: 稀疏 MoE 预训练早期浅层路由专家会停止更新：作者指出无偏置 RoPE 下纯位置打分停在零梯度鞍点，深层先逃离、浅层注意力闲置，浅层专家因此收不到可学习信号；基于罗氏频率层级的多尺度初始化在 5B、每 token 激活 8/512 专家的 MoE 上少用 39% token 即达到基线的 20k 步验证损失。

---

### 5. Beyond the Calibration Window: Memory-Length-Aware State Pruning for Linear Attention

**arXiv**: [2612.12939](https://arxiv.org/abs/2612.12939) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, linear-attention, state-pruning, fisher-importance, calibration-bias, decoding-speedup, Electrical and Computer Engineering | **Categories**: cs.LG | **Pages**: 15

**Authors**: Sangheon Lee; Hyuk-Jae Lee

**Affiliation**: Department of Electrical and Computer Engineering, Seoul National University

**Abstract**

> In linear attention, pruning channels from recurrent states reduces memory and decoding costs, but uniform pruning can severely degrade retrieval performance. We show that per-head capacity allocation substantially affects pruning quality and identify a limitation of Fisher importance estimates for the allocation: when measured within a finite calibration window, they underestimate the relative importance of heads whose memory lengths are long compared with the window. This calibration-window bias appears in retrieval performance but is largely hidden in perplexity and zero-shot accuracy. We propose Corrected Fisher, a training-free state pruning method that corrects this bias using per-head memory lengths and the calibration-window length. A truncation model estimates the fraction of temporal contributions observed within the window, allowing importance to be corrected across heads while preserving intra-head channel rankings. On Gated DeltaNet 1.3B, Corrected Fisher uses only 2K-token calibration to achieve retrieval performance comparable to Fisher-based pruning with a 32K-token window and outperforms DRRQR with recovery fine-tuning on retrieval. At a 30% keep ratio, our method achieves a 2.03$\times$ end-to-end decoding speedup over the dense model on an A100 GPU at a batch size of 256. The correction also improves retrieval performance on the hybrid model Qwen3.5-2B, and an adapted correction reduces a similar calibration-window bias in recurrent-state quantization.

**Key findings**

- **Finding**: 在 Gated DeltaNet 1.3B 上，修正后的 Fisher 用仅 2K token 的校准窗口就取得与 32K 窗口 Fisher 剪枝相当的检索性能，并在检索上超过带恢复微调的 DRRQR。
- **Inference**: 校准窗口偏置主要通过记忆长度偏长的头起作用，所以偏差只在检索这类长程依赖任务上显形，被困惑度和零样本准确率掩盖。
- **Recommendation**: 裁剪线性注意力状态时不要只信 Fisher 排序，应按每头记忆长度修正权重，并单独看检索指标而不是只看困惑度。

**Key figures**

*Framework - Calibration-window bias and correction at ρ = 30%. Both methods use W-token prefixes of the 128 documents in the 32K calibration set. (a) Average accuracy over the six retrieval tasks. (b) W*

![Beyond the Calibration Window: Memory-Length-Aware State Pruning for Linear Attention - framework](res/2612.12939_framework.png)

*Result - Per-head capacity allocation at ρ = 30%. Each point is a head, plotted by its memory length τh and capacity dh, and stars mark the mean capacity within each decade of τh. All allocations use*

![Beyond the Calibration Window: Memory-Length-Aware State Pruning for Linear Attention - result](res/2612.12939_result.png)

**Why this ranks #5**: 线性注意力裁剪状态时用 Fisher 重要性分配各头容量，但有限校准窗口会低估长记忆头的相对重要性，且这一偏置在检索上暴露、在困惑度和零样本准确率上几乎看不见；作者用每头记忆长度与窗口长度做训练无关的修正，Gated DeltaNet 1.3B 上仅用 2K token 校准就达到 32K 窗口的效果，30% 保留率下端到端解码加速 2.03 倍。

---

### 6. Quantization Scientist: Agent-Driven Discovery of Optimized Quantization Recipes for LLM Serving

**arXiv**: [2612.12957](https://arxiv.org/abs/2612.12957) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, quantization-search, agent-harness, gpu-kernel, llm-serving, pareto-frontier, Imperial College London | **Categories**: cs.AI, cs.CL, cs.LG | **Pages**: 17

**Authors**: Jeffrey T. H. Wong; Cheng Zhang; Wayne Luk; Yiren Zhao

**Affiliation**: Imperial College London; Quettaflop AI

**Abstract**

> Quantization reduces the memory, bandwidth, and compute requirements of LLM inference, but its end-to-end benefits are highly deployment-dependent. Typically, human experts propose a single quantization method and attempt to demonstrate its superiority across all model-hardware combinations, overlooking opportunities for deployment-specific optimization. To this end, we introduce QScientist, the first fully automated agentic framework that discovers novel quantization schemes specialized to the deployment at hand and co-designs quantization with its underlying GPU kernels to fully leverage native hardware primitives. Without human intervention, QScientist surpasses the Pareto frontier of SoTA quantization methods on different downstream benchmarks, and consistently discovers genuinely novel quantization strategies across diverse GPU-model pairs. For instance, in a 4-hour exploration, QScientist discovers quantization schemes that, at matching downstream accuracy, outperform SoTA MACaQ by 1.26$\times$ on the RTX PRO 6000 and NVIDIA's NVFP4 by 1.23$\times$ on the H200 served with vLLM. QScientist enables practitioners to automatically obtain deployment-specific quantization schemes, without having to rely on generic solutions or costly manual co-design. More broadly, our results highlight the potential of autonomous agents to optimize critical infrastructure components, such as LLM serving quantization, showcasing the full RSI (Recursive Self-Intelligence) potential of these agents.

**Key findings**

- **Finding**: 4 小时的探索中，QScientist 找到的量化方案在同等下游精度下，于 RTX PRO 6000 上比 MACaQ 快 1.26 倍、在 vLLM 服务的 H200 上比 NVIDIA NVFP4 快 1.23 倍。
- **Inference**: 量化与 kernel 的最优组合随硬件而变，单一硬件的人工调优无法覆盖，收益主要来自针对具体部署的联合设计。
- **Recommendation**: 部署到新硬件时别急着套通用量化配方，可让 agent 在沙箱里同时搜索量化方案与配套 kernel，用质量-速度帕累托前沿来选。

**Key figures**

*Framework - Overview of QSCIENTIST. Left: Agents collaboratively develop quantization schemes and specialized kernels in a sandbox, with parallel workers optimizing individual components, an integrator*

![Quantization Scientist: Agent-Driven Discovery of Optimized Quantization Recipes for LLM Serving - framework](res/2612.12957_framework.png)

*Result - Evolution of the 60 h QSCIENTIST search for Qwen3.8-27B on the H200 (Loose budget). Top: decode speedup of the retained*

![Quantization Scientist: Agent-Driven Discovery of Optimized Quantization Recipes for LLM Serving - result](res/2612.12957_result.png)

**Why this ranks #6**: 量化收益高度依赖部署环境，专家通常只押一种通用方法；作者提出全自动 agent 框架 QScientist，让多个 agent 在沙箱中协同搜索面向特定模型与硬件对的量化方案并与 GPU kernel 协同设计，4 小时探索内就在 RTX PRO 6000 上以同等精度超过 MACaQ 1.26 倍、在 H200 上超过 NVFP4 1.23 倍，最高相对 BF16 加速 3.15 倍。

---

### 7. ForeAct: Training Autoregressive LLM Agents to Look Ahead, Not by Searching

**arXiv**: [2612.12987](https://arxiv.org/abs/2612.12987) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, lookahead, action-myopia, agent-finetuning, action-sketch, dead-end-avoidance, Xi'an Jiaotong-Liverpool University | **Categories**: cs.AI, cs.CL | **Pages**: 15

**Authors**: Taoran Fu; Ziqian Wang; Shugong Xu

**Affiliation**: Xi'an Jiaotong-Liverpool University; Beijing Institute of Technology, Zhuhai

**Abstract**

> Autoregressive LLM agents decode one action at a time, yet their next-token objective never asks the representation to encode whether future actions remain feasible. The result is action myopia: agents walk into irreversible dead ends on tasks that demand lookahead. Diffusion language models owe part of their planning advantage to jointly predicting future tokens, and ForeAct brings this joint prediction into agent training at action granularity, without test-time search. Two objectives act on lightweight heads attached to action-boundary states. Latent Future-Action Prediction forecasts distributions over future action sketches estimated from offline teacher continuations, while Plan-Consistency Regularization keeps successive forecasts consistent as the environment branches. The heads are removed at deployment, leaving the unchanged single-pass ReAct loop. Finetuned separately on $τ^2$-Bench Airline and Retail, AppWorld, and SWE-bench Verified, ForeAct improves macro-average success by 8.6 points over a ReAct agent finetuned on the same demonstrations, 4.3 times the gain of a deployment-matched multi-token-prediction control. On $τ^2$-Bench, dead-end entry falls from 9.7% to 3.4%. The effective lookahead depth, the farthest future action whose information still changes the next decision, rises from 2.1 to 6.5 actions on Airline and from 2.2 to 6.1 on Retail, a roughly threefold gain.

**Key findings**

- **Finding**: ForeAct 在 τ²-Bench Airline、Retail、AppWorld 与 SWE-bench Verified 上宏平均成功率比同数据微调的 ReAct 高 8.6 个点，是部署匹配的多 token 预测对照组的 4.3 倍。
- **Inference**: 骨干从 4B 扩到 32B 只能把有效前视深度从约 2 个动作推到 2.5 个，说明短视来自训练目标缺失而非模型容量不足。
- **Recommendation**: 训练智能体时可在动作边界加前瞻预测头并用离线教师续写造标签，部署时移除该头以保留原有的单次 ReAct 推理回路。

**Key figures**

*Framework - One 𝜏2-Airline request, two agents (schematic). Beams show the probed effective lookahead (ELD) to scale. ReAct-SFT, a ReAct agent finetuned on successful demon- strations, cancels the non-r*

![ForeAct: Training Autoregressive LLM Agents to Look Ahead, Not by Searching - framework](res/2612.12987_framework.png)

*Result - ForeAct training and deployment. Each column of the training scaffold is one future action 𝑎𝑡+ℎ. (1) A frozen Qwen3-32B teacher samples 𝐾= 8 continuations per sampled prefix, and the sketch*

![ForeAct: Training Autoregressive LLM Agents to Look Ahead, Not by Searching - result](res/2612.12987_result.png)

**Why this ranks #7**: 自回归 LLM 智能体逐 token 解码，目标函数从不要求表征编码“未来动作是否还可行”，于是陷入动作短视；作者在动作边界状态上加两个轻量目标（隐式未来动作预测与计划一致性正则），部署时直接删掉这些头，τ²-Bench 上死路进入率从 9.7% 降到 3.4%，有效前视深度从约 2 个动作提升到 6 个以上。

---

### 8. Scaling Looped Language Models: Regularization and Efficiency in Depth

**arXiv**: [2612.13385](https://arxiv.org/abs/2612.13385) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, looped-transformer, moe, depth-upcycling, agentic-sft, token-efficiency, LLM-Core Xiaomi | **Categories**: cs.CL | **Pages**: 18

**Authors**: Boyi Zeng; Jianyu Wei; Bo Yang; Zekang Li; Shijie Cao; Zhouhan Lin; Fuli Luo

**Affiliation**: LLM-Core Xiaomi; LUMIA Lab, Shanghai Jiao Tong University

**Abstract**

> Looped language models execute a block of layers more than once with shared weights, which adds computational depth without adding parameters. Controlled studies have so far stopped at tens of billions of parameters. We scale looping to a 700B-parameter mixture-of-experts (MoE) language model built on the HySparse2 architecture: we add a second pass over a 22-layer block of its self-decoder, fine-tune on agentic trajectories, and compare three loops with the unlooped model and depth upcycling, which gives the second pass its own copy of the block. The best of the three, the expert-tied loop, shares only the experts between its two passes; we call HySparse2 with this loop MiMiMo. At this scale, looping is parameter-efficient: this loop adds 0.74% to the parameter count, yet ends with the lowest validation and held-out losses of all models and matches depth upcycling, which adds 38%, on three agentic benchmarks. It is self-regularizing: on trajectories seen up to eight times, the looped model ends with a higher training loss than the unlooped model but an 11% lower validation loss, a gain that grows with repetition; under heavier training of a smaller model, where depth without shared weights overfits, the loop overtakes depth upcycling. And it is token-efficient: the looped model's pass rates are 8.5 to 20.9 points higher than the unlooped model's with 11% to 36% fewer generated tokens per rollout.

**Key findings**

- **Finding**: 700B MoE 上的专家共享环只增加 0.74% 参数，却在与未循环模型和参数多 38% 的深度升级方案的对比中取得最低验证损失与留存损失，并在三个智能体基准上追平深度升级。
- **Inference**: 在同一批轨迹最多重复八次的设定下，循环模型训练损失更高但验证损失低 11%，说明共享权重带来的额外深度本身就起了正则作用。
- **Recommendation**: 想给大模型加计算深度又不想加参数时，可只共享专家部分跑第二遍，并在智能体轨迹上做重复曝光微调以获得正则收益。

**Key figures**

*Framework - Looping in a 700B-parameter model is parameter-efficient, self-regularizing, and token-efficient. Supervised fine-tuning (SFT) of an MoE model on agentic trajectories seen up to eight times,*

![Scaling Looped Language Models: Regularization and Efficiency in Depth - framework](res/2612.13385_framework.png)

*Result - The MiMiMo architecture and the models we compare. (a) MiMiMo has the attention layout of HySparse2 and executes layers 2–23 of its self-decoder twice: the arrow sends the output of layer 23*

![Scaling Looped Language Models: Regularization and Efficiency in Depth - result](res/2612.13385_result.png)

**Why this ranks #8**: 以往对循环层的研究止步于百亿级模型，作者把它推到 700B 的 MoE：在 HySparse2 自解码器的一个 22 层块上再跑一遍，最优的专家共享环只增加 0.74% 参数，就追平了参数增加 38% 的深度升级方案，在 87B token 的智能体轨迹微调下验证损失还低 11%，每次 rollout 的生成 token 还少 11% 到 36%。

---

## VLM 核心（多模态架构 / 理解 / 视频 / GUI agent） · `vlm_core` (5 papers)

5 篇把视觉表示与长视频记忆拆开看。编码器：CausalViT 用 Kimi Delta Attention 递归状态加 Mixture-of-Time Attention 做百万 token 级因果视觉编码器，20B 图文加 1M 小时视频文本预训练后理解平均 +3.40 分，去掉 60% 到 75% 视觉 token 换 2.23 倍 prefill 加速。视频流式的三处失效与修法：RetractBench 用 6,141 段视频、869.5 小时造 8,005 条撤回测试项，CLAIM 在 12 种骨干上提 0.122 到 0.304；REVIVE 用可版本化事件子空间，同 6K token 预算比 HERMES 高 1.16% 到 3.32%，残余修订遗憾从 18 降到 7 点；VideoFS 把视频物化成带时间地址的文本工作区，LVBench 领先最强基线 8.4 分。反常识：VisArb 在视觉骨干与 MLP 间插稀疏自编码器，发现语言先验随规模放大，S_CB 由 0.35 升到 0.67。

### 9. CausalViT: A Native Causal Vision Encoder at Million-Token Scale

**arXiv**: [2612.11463](https://arxiv.org/abs/2612.11463) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, causal-vision-encoder, streaming-video, hybrid-attention, token-pruning, vision-pretraining, KlingAI Research | **Categories**: cs.CV | **Pages**: 25

**Authors**: Muxi Diao; Lele Yang; Jiankang Chen; Bin Wen; Jiapeng Chen; Yulong Chen; Haonan Fan; Kaiyu Jiang; Yingxin Li; Changyi Liu; Xinwei Long; Na Nie

**Affiliation**: KlingAI Research

**Abstract**

> We introduce CausalViT, a native causal vision encoder that scales to millions of visual tokens under constant history memory while preserving fine-grained spatial semantics. At its core lies a 3:1 hybrid spatiotemporal backbone pairing intra-frame bidirectional interaction with strict cross-frame causality: Kimi Delta Attention (KDA) propagates long-range temporal context through a fixed-size recurrent state, while Mixture-of-Time Attention (MoTA) provides direct access to bounded recent neighborhoods, backed by continuous-time encoding and bespoke hardware-efficient kernels. Pretrained in two stages---first on 20B image-text pairs, then on 5B image-text and 1M-hour video-text data (captions and QA)---CausalViT serves as a standalone, transferable visual backbone. To further cut downstream LLM prefill cost, we pair it with PatchSelector, a query-independent sparse token selector over CausalViT's contextualized features, and dense-to-sparse on-policy distillation (D2S-OPD). Under fair comparisons, CausalViT surpasses mainstream vision encoders across image retrieval, image understanding (+3.40 average), and frozen-encoder long-video benchmarks, while PatchSelector removes 60%-75% of visual tokens with near-lossless accuracy and delivers a 2.23x LLM prefill speedup at 256K context. These results establish CausalViT as a scalable, drop-in causal vision backbone for image understanding, hour-long video reasoning, live video streams, and multi-turn multimodal agents.

**Key findings**

- **Finding**: CausalViT 的 3:1 混合时空骨干结合帧内双向注意力与严格跨帧因果，配套的 PatchSelector 去掉 60%–75% 视觉 token 后几乎无损，并在 256K 上下文下带来 2.23 倍 LLM prefill 加速。
- **Inference**: 把跨帧上下文做进编码器内部后，视觉 token 成为可增量更新的有状态表示，因而能支撑百万级 token 的流式长视频推理。
- **Recommendation**: 做长视频或流式多模态系统时，可把因果视觉编码器与查询无关的稀疏 token 选择器组合，先压视觉 token 再进 LLM。

**Key figures**

*Framework - Spatiotemporal visual encoding paradigms. (a) Frame-wise ViTs encode each frame in isolation without temporal context; (b) global spa- tiotemporal attention attends across all frames (includi*

![CausalViT: A Native Causal Vision Encoder at Million-Token Scale - framework](res/2612.11463_framework.png)

*Result - Two-stage pretraining and downstream adaptation of CausalViT. Stage 1 learns image–text semantics on 20B pairs with joint SigLIP and SuperClass supervision; Stage 2 extends the Stage 1 encode*

![CausalViT: A Native Causal Vision Encoder at Million-Token Scale - result](res/2612.11463_result.png)

**Why this ranks #9**: 帧式 ViT 没有时序上下文，全局时空注意力又无法流式：作者用 3:1 混合时空骨干把帧内双向交互与严格跨帧因果结合起来（Kimi Delta Attention 的定长循环状态加 Mixture-of-Time Attention 的有界近邻），两阶段预训练用 20B 图文对、再用 5B 图文与 1M 小时视频文本，图像理解平均提升 3.40 分。

---

### 10. RetractBench: Measuring, Explaining, and Repairing Answer Retraction Failures in Streaming Video MLLMs

**arXiv**: [2612.12398](https://arxiv.org/abs/2612.12398) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, answer-retraction, streaming-video, self-commitment-anchoring, benchmark, attention-knockout, Shanghai Research Institute for | **Categories**: cs.CV | **Pages**: 9

**Authors**: Siqing Wu; Yu Wang; Shengjie Zhao

**Affiliation**: Shanghai Research Institute for Intelligent Autonomous Systems, Tongji University; School of Computer Science and Technology, Tongji University; Engineering Research Center of Key Software Technologies for Smart City Perception and Planning, Ministry of Education; Key Laboratory of Embedded System and Service Computing, Ministry of Education

**Abstract**

> Streaming video MLLMs can answer while a scene unfolds, but later frames can invalidate an answer that was correct when emitted. Existing benchmarks evaluate the current video state without testing whether a model withdraws its own standing answer. We introduce RetractBench, the first benchmark that evaluates whether a streaming video MLLM retracts its own prior answer while that answer remains readable as a standing commitment. It contains 8,005 items from 6,141 videos and 869.5 hours across nine sources. Overturn items require commitment, correction after invalidating evidence, and persistence, while stable controls penalize unwarranted revision. RetractF1 balances persistent retraction with stable hold. Before intervention, RetractF1 ranges from 0.176 to 0.578 across backbone configurations and streaming systems. Matched replays that vary only the readable answer history show that the retained answer suppresses revision, which reveals self-commitment anchoring. Targeted attention knockout traces this failure to a causal read path from the current decision to the retained answer. Deleting answer history increases initial correction but destabilizes it. We therefore propose CLAIM, a training-free framework that preserves claims as records while removing their evidential authority through provenance-aware attention quarantine, contrastive execution, and lifecycle control. CLAIM improves RetractF1 on all 12 backbone configurations by 0.122 to 0.304 and on all nine streaming systems by 0.135 to 0.215.

**Key findings**

- **Finding**: RetractBench 含 8005 条题目，来自 6141 段视频、869.5 小时、9 个数据源；干预前各骨干配置下 RetractF1 仅 0.176 到 0.578。
- **Inference**: 只改写可读答案历史的对照重放显示旧答案会抑制修正，说明失效在于自我承诺锚定，而非视觉证据缺失。
- **Recommendation**: 评测流式多模态模型时要额外测“改口”能力，并可用注意力敲除定位答案历史是否形成因果读取路径。

**Key figures**

*Framework - Retraction requires separating evidence from claims. The baseline stores observations and self-authored answers together, so its final decision repeats an invalidated answer. CLAIM stores ob*

![RetractBench: Measuring, Explaining, and Repairing Answer Retraction Failures in Streaming Video MLLMs - framework](res/2612.12398_framework.png)

*Result - RetractBench composition and temporal coverage. Panel A shows item roles. Panel B reports source composition and normalized flip positions for all 4,799 overturn items. Darker cells show lar*

![RetractBench: Measuring, Explaining, and Repairing Answer Retraction Failures in Streaming Video MLLMs - result](res/2612.12398_result.png)

**Why this ranks #10**: 流式视频模型能边看边答，后续帧却会让先前的正确答案失效，现有基准只测“当前状态答得对不对”：作者提出 RetractBench（8005 条题目、6141 段视频、869.5 小时），把模型自己的旧答案当作仍可读的承诺来测能否持续撤回，干预前 RetractF1 仅 0.176–0.578。

---

### 11. REVIVE: REVisable Inference-time Visual Event Memory for Streaming Video Understanding

**arXiv**: [2612.12422](https://arxiv.org/abs/2612.12422) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, streaming-video, revisable-memory, event-belief-state, training-free, memory-budget, School of Computer Science and Technology | **Categories**: cs.CV | **Pages**: 9

**Authors**: Dezhen Wang; Yu Wang

**Affiliation**: School of Computer Science and Technology, Tongji University

**Abstract**

> Streaming video understanding requires models to answer queries at arbitrary times from an ever-growing observed prefix under bounded memory and unknown future queries. Existing training-free controllers limit memory growth by evicting, merging, or summarizing visual tokens, but these irreversible operations prevent later evidence from correcting early event boundaries and linkages. The problem is acute near emerging boundaries, where transient changes, recurring objects, and delayed cues make early assignments uncertain. We call this Premature Memory Commitment (PMC). To address this problem, we propose REVIVE, a training-free controller that represents the history of a frozen MLLM as a versioned, revisable event belief state. A Provisional Event Ledger retains recent evidence for direct querying, while Versioned Event Subspace Memory compresses older evidence into event-local subspaces supporting bounded move, split, merge, and reopen operations. Source-linked boundary witnesses retain traceability, and revision-risk allocation directs fixed token and rank budgets toward unstable events. Across Qwen2.5-VL-7B, Qwen3-VL-4B, and LLaVA-OneVision-7B, REVIVE achieves the best StreamingBench score and OVO Real-Time/Backward mean for every backbone. At the same 6K-token budget, it outperforms HERMES by 1.16-3.32% and 1.70-5.08%, respectively. Capacity-matched ablations show that revision improves OVO Backward Tracing by 2.62 points and reduces residual revision regret from 18 to 7 points. These results highlight REVIVE's potential for robust long-horizon streaming video understanding under fixed memory by preserving both evidence and its organizational revisability.

**Key findings**

- **Finding**: 同样 6K token 预算下，REVIVE 在 Qwen2.5-VL-7B、Qwen3-VL-4B、LLaVA-OneVision-7B 上都比 HERMES 高 1.16–3.32 分（Stream-RT）和 1.70–5.08 分（OVO RT/BW 均值）。
- **Inference**: 容量对齐消融显示可修订机制本身就让 OVO 回溯准确率提高 2.62 分，并把残余修订遗憾从 18 分压到 7 分，说明瓶颈在记忆组织方式而非记忆容量。
- **Recommendation**: 做流式长视频时优先保留事件的边界见证与可回溯结构，把不可逆的合并推迟到证据稳定之后再做。

**Key figures**

*Framework - Premature Memory Commitment: later evidence reveals the queried relation, but irreversible memory cannot amend its early interpretation; REVIVE revises event orga- nization under the same bu*

![REVIVE: REVisable Inference-time Visual Event Memory for Streaming Video Understanding - framework](res/2612.12422_framework.png)

*Result - Overview of REVIVE. PEL delays irreversible consolidation, VESM stores versioned event evidence, and BWB preserves boundary tokens. A causal controller performs bounded local revisions, whil*

![REVIVE: REVisable Inference-time Visual Event Memory for Streaming Video Understanding - result](res/2612.12422_result.png)

**Why this ranks #11**: 现有免训练流式记忆靠淘汰、合并、摘要压缩视觉 token，这些不可逆操作让早期事件边界无法被后来的证据修正：作者把冻结 MLLM 的历史表示成带版本、可修订的事件信念状态，在三个骨干、同样 6K token 预算下比 HERMES 高 1.16–3.32 分（Stream-RT）与 1.70–5.08 分（OVO RT/BW 均值）。

---

### 12. VideoFS: Agentic Long-Form Video Understanding via File-System Workspaces

**arXiv**: [2612.12509](https://arxiv.org/abs/2612.12509) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, long-video, agentic-workflow, file-system-workspace, temporal-addressing, visual-verification, University of Science and Technology of | **Categories**: cs.AI, cs.CL, cs.CV, cs.MA, cs.MM | **Pages**: 9

**Authors**: Zetong Zhao; Pengyu Wang; Benfeng Xu; Shaohan Wang; Zheren Fu; Licheng Zhang

**Affiliation**: University of Science and Technology of China; Institute of Automation, Chinese Academy of Sciences; Metastone Technology

**Abstract**

> Long-form video understanding remains challenging for multimodal large language models. Videos often exceed practical context windows, while question-relevant evidence is sparse, temporally dispersed, and may depend on fine-grained visual details. We find that a file-system workspace offers a simple and effective way to address these challenges. We introduce VideoFS, which materializes each video into a searchable, time-organized textual workspace that provides a low-cost representation of the full timeline. Rather than repeatedly processing the entire video, the agent iteratively searches and reads the workspace to locate relevant evidence and follows temporal addresses to navigate the timeline. Because textual materialization inevitably loses visual information, VideoFS incorporates visual verification, allowing the agent to revisit the corresponding source frames when textual evidence is insufficient. To fairly evaluate agent methods, we compare complete systems using the same backbone and tool models within each setting. Across three backbones, VideoFS matches or outperforms the strongest baselines on Video-MME v2 while maintaining low online latency, and leads the strongest baseline by 8.4 points on LVBench. Ablations show that temporal addresses improve evidence navigation, while visual verification mitigates the information loss introduced by textual materialization.

**Key findings**

- **Finding**: VideoFS 在三个骨干上于 Video-MME v2 追平或超过最强基线且在线延迟更低，在 LVBench 上领先最强基线 8.4 分（69.9% 对 61.5%），无字幕的 Video-MME v2 上为 42.8% 对 41.5%。
- **Inference**: LVBench 上标注证据时长中位数只有 18 秒、对 60% 的问题不超过时间线的 1%，说明先检索再按时间地址定位比整段过一遍更划算。
- **Recommendation**: 处理超长视频时可先把字幕与描述物化成带时间戳的文件工作区，再用视觉回查补足文本丢失的细节。

**Key figures**

*Framework - The motivation of our paper. (a) A long-form video contains far more frames than a model’s context window can hold, so the model can only see a fraction of the video at a time. We materializ*

![VideoFS: Agentic Long-Form Video Understanding via File-System Workspaces - framework](res/2612.12509_framework.png)

*Result - The two stages of VideoFS. (a) Offline, a video is materialized into a plain-text workspace of caption and subtitle files. Both filenames and lines carry timestamps, so every piece of text i*

![VideoFS: Agentic Long-Form Video Understanding via File-System Workspaces - result](res/2612.12509_result.png)

**Why this ranks #12**: 长视频远超出上下文窗口，而证据稀疏且时间分散：作者把视频离线物化成可检索、带时间戳的纯文本工作区，agent 反复搜索阅读并沿时间地址跳转，文本不足时再回看原始帧做视觉校验，在 Video-MME v2 上以不到一半的在线延迟追平最强基线，在 LVBench 上领先 8.4 分。

---

### 13. Bigger Is Not Better: Inverse Scaling and Arbitration Failure in Counterfactual Visual Grounding

**arXiv**: [2612.12852](https://arxiv.org/abs/2612.12852) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, counterfactual-grounding, language-prior-bias, inverse-scaling, sparse-autoencoder, visual-arbitration, Technical University of Munich | **Categories**: cs.CV | **Pages**: 22

**Authors**: Fabian Grob; Sanghwan Kim; Cordelia Schmid; Zeynep Akata

**Affiliation**: Technical University of Munich; Helmholtz Munich; Munich Center for Machine Learning (MCML); Inria, École normale supérieure, CNRS, PSL Research University

**Abstract**

> Images that violate everyday semantic expectations, such as a dog with five legs, expose a limitation of multimodal large language models (MLLMs): they may rely more on learned priors than on the visual evidence itself. We ask when such failures worsen, why they arise, and how to mitigate them. Across six MLLM families and three counterfactual visual grounding benchmarks, language-prior bias grows with model size on VAB and ViLP and does not shrink on VLind-OE (when). Linear probing reveals that visual information is faithfully encoded throughout the LLM backbone, yet the model fails to act on it, reflecting an arbitration failure rather than a perceptual one. Further analysis suggests that language priors are shaped in the early layers, before visual signals integrate in the middle of the network, so the imbalance is best addressed at the first LLM layers (why). We propose Visual Arbitration for MLLMs (VisArb), where a sparse autoencoder (SAE) is inserted between the vision backbone and the MLP connector, replacing dense feature maps with sparse, concept-aligned representations that are legible to the arbitration mechanism from the first LLM layer onward (how). VisArb substantially improves counterfactual conflict recognition and reduces language-prior dominance on LLaVA-1.5 13B (VLind-Bench S_CB 0.35 to 0.67, S_LP 0.24 to 0.46) while preserving performance on standard VQA benchmarks.

**Key findings**

- **Finding**: 在 Gemma 3、InternVL3、LLaVA-1.5、LLaVA-OV、Qwen2.5-VL、Qwen3-VL 六个家族共 22 个检查点上，VAB 与 ViLP 的语言先验偏置在每个家族里都是最大模型高于最小模型。
- **Inference**: 线性探针显示视觉信息在 LLM 各层都被忠实编码，说明失败点在“用不用”而非“看不看得见”，所以视觉-语言接口才是该修的地方。
- **Recommendation**: 遇到反常图像 grounding 退化时先怀疑仲裁而非感知，可用概念向量引导或稀疏自编码器替换稠密特征图来恢复视觉主导。

**Key figures**

*Framework - Inverse scaling of visual grounding on VAB and ViLP, but not on VLind-OE. Row 1 (accuracy, ↑): (a) VAB; (b) ViLP; (c) VLind-OE. Row 2 (bias ratio, ↓): (d) VAB; (e) ViLP; (f) VLind- OE. On VA*

![Bigger Is Not Better: Inverse Scaling and Arbitration Failure in Counterfactual Visual Grounding - framework](res/2612.12852_framework.png)

**Why this ranks #13**: 反常图像（五条腿的狗）暴露 MLLM 更信语言先验：作者在六个 MLLM 家族的 22 个检查点上系统测量，发现 VAB 与 ViLP 上语言先验偏置随模型规模上升而加剧（VLind-OE 上不降），并用线性探针证明视觉信息其实被忠实编码——问题是仲裁失败而非感知失败。

---

## LLM / VLM 的 RL 与偏好优化 · `llm_vlm_rl` (7 papers)

7 篇都在修 RL 训练里的某个具体故障。critic 缺位：Proximal Actor-Critic 用与预训练对齐的 BCE 目标加 proximal 在线 critic 正则重拾 critic，0.6B 到 32B 可靠扩展，多轮搜索比 GRPO 样本效率最高 3.7 倍、零样本 OOD +7.4 分。奖励不可验证：VERST 用可转 SMT-LIB 的推理结构做过程监督 RLVR，Qwen3-4B 从 75.2% 提到 86.5%，超过 235B 的 84.2%。rollout 结构：7 种 RLVR 目标在单轮 rollout 下都不优于 SFT，让 rollout 内执行工具循环后 2B 模型 multi-turn GRPO 从 4.3% 升到 58.7%。解码：cd1 改连续段并行解码后代码准确率从 53.7% 升到 63.9%，平均超最强基线 13.4 分。奖励构造：OfficeRL 用 675 条 OOXML 规则合成任务，PPT-Eval +20.0 点并超过更大的 Qwen3.5-35B-A3B；Rosetta 四阶段 RL 加四门验证器，Track B 重执行通过率 85.37%、token 少 62%。

### 14. Proximal Actor-Critic

**arXiv**: [2612.10857](https://arxiv.org/abs/2612.10857) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, actor-critic, value-model, pretraining-aligned-loss, multi-turn-tool-use, sample-efficiency, Peking University | **Categories**: cs.AI, cs.CL, cs.LG | **Pages**: 21

**Authors**: Zikang Shan; Han Zhong; Xiaoyu Chen; Hangxing Wei; Li Zhao; Liwei Wang

**Affiliation**: Peking University; Microsoft Research Asia; Shanghai Jiao Tong University

**Abstract**

> Credit assignment drives sample efficiency in reinforcement learning (RL), especially as large language model (LLM) RL shifts toward long-horizon, multi-turn tool use. Although actor-critic methods address credit assignment via a learned value model, critics are largely abandoned in LLM RL because they are difficult to train reliably and rarely justify their cost. We revisit value modeling and identify two root causes of critic failure: a) squared-error regression conflicts with cross-entropy pretraining, failing to leverage pretrained representations, and b) under proximal policy updates, small value drift is buried in large return variance, corrupting the critic online. To address both, we propose Proximal Actor-Critic (PAC), which pairs a pretraining-aligned binary cross-entropy objective with proximal online critic regularization. This regularization reduces in closed form to value-space smoothing, suppressing return noise without letting estimation errors compound. Changing only a few lines of code at zero overhead over PPO, PAC scales critics reliably from 0.6B to 32B, tracks the evolving policy online, and unlocks aggressive bootstrapping. On multi-turn search, PAC accelerates training over GRPO with up to $3.7\times$ higher sample efficiency and $2.4\times$ end-to-end wall-clock speedup. Surprisingly, PAC also learns distinct policy behavior, improving accuracy by +3.3 points in-distribution and +7.4 points zero-shot out-of-distribution while generating $3.1\times$ fewer tokens and 26% fewer tool calls. These gains emerge only when bootstrapping on our pretraining-aligned critic, introducing a favorable bias that we hypothesize stems from pretrained prior regularization against reward misspecification. Our results challenge prevailing skepticism toward value models, unlocking fine-grained credit assignment for efficient and generalizable LLM RL.

**Key findings**

- **Finding**: PAC 只改 PPO 几行代码，把 MSE 换成二分类交叉熵并加 proximal 正则，critic 从 0.6B 平滑扩到 32B，相对 GRPO 采样效率最高 3.7 倍、端到端墙钟最高 2.4 倍。
- **Inference**: critic 失效的根因不是容量不足，而是平方误差目标与交叉熵预训练冲突、价值漂移被大回报方差淹没，因此换损失函数比堆参数更有效。
- **Recommendation**: 做多轮工具 RL 时先按论文把 critic 损失换成 BCE 并扫 proximal 权重 β，再与无 critic 的 GRPO 做同预算对比，不要默认价值模型只是净开销。

**Key figures**

*Framework - Proximal Actor-Critic (PAC) accelerates multi-turn RL while learning a more gener- alizable and concise policy. Left: Training Qwen3-8B on SearchGym, PAC learns much faster in H100 GPU hours*

![Proximal Actor-Critic - framework](res/2612.10857_framework.png)

*Result - Sensitivity to proximal weight β across critic scales. Final Overall EV for 0.6B to 8B value mod- els under the online adaptation setup of Table 2, taking the best learning rate at each β. R*

![Proximal Actor-Critic - result](res/2612.10857_result.png)

**Why this ranks #14**: 在 PPO 底座上把 critic 重新扶正：用与预训练一致的二分类交叉熵替代 MSE，并加 proximal 在线正则做值空间平滑。critic 规模从 0.6B 到 32B 全部可靠，相对无 critic 的 GRPO 最高 3.7 倍采样效率、2.4 倍端到端 H100 墙钟加速，零样本分布外准确率还高 7.4 分。

---

### 15. Interleaving and Process-Supervising Logical Reasoning with Verifiable Reasoning Structure

**arXiv**: [2612.10679](https://arxiv.org/abs/2612.10679) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, process-supervision, formal-verification, smt-lib, logical-reasoning, rlvr, National Key Laboratory for Novel | **Categories**: cs.AI | **Pages**: 29

**Authors**: Zhening Li; Renfei Dang; Shujian Huang

**Affiliation**: National Key Laboratory for Novel Software Technology, Nanjing University

**Abstract**

> Large language models have demonstrated strong reasoning capabilities through Reinforcement Learning with Verifiable Rewards (RLVR). However, RLVR typically uses outcome correctness as a binary reward and lacks a strict check on the logical validity of intermediate steps, which matters more in logical reasoning. In this paper, we propose VERST (VErifiable Reasoning Structure Training), a training framework that obtains a process supervision signal from a symbolic solver's formal verification. The framework introduces VERS, a verifiable reasoning structure of atomic facts and explicit inferences, which can be easily translated into SMT-LIB format and verified by a symbolic solver. Based on this, our two-stage training applies: In Reasoning Structure Learning stage, the model is trained to generate VERS at each step by supervised fine-tuning. In the Process-supervised RLVR stage, reinforcement learning is performed with a reward computed from the formal verification results of the VERS. On five logical reasoning benchmarks, VERST improves Qwen3-4B-Instruct-2507 from 75.2% to 86.5%, outperforming Qwen3-235B-A22B (84.2%) and becoming competitive with DeepSeek-V4-Pro-0813 (86.8%) and GPT-5.6-sol (87.8%). Further analysis shows that it improves reasoning quality and brings the impact to other reasoning domains. Our code is available at https://github.com/NJUNLP/VERST.

**Key findings**

- **Finding**: VERST 把推理步骤写成原子事实与显式推理的 VERS 并翻译成 SMT-LIB 交给符号求解器验证，Qwen3-4B-Instruct-2507 在五个逻辑推理基准上从 75.2% 升到 86.5%，同底座的 outcome RL 只有 83.5 分。
- **Inference**: 过程奖励的价值不在于再训练一个打分器，而在于能对每条 on-policy rollout 逐步做形式校验，这比 PRM 依赖启发式打分更可信也更可扩展。
- **Recommendation**: 做逻辑推理 RL 时先把推理改写成可翻译的原子事实加显式推理结构，再用求解器验证结果替代二值结果奖励做过程监督。

**Key figures**

*Framework - An example from MultilogiEval whose final answer is correct while a middle step is not, highlighted in red. Outcome reward accepts the response and a process reward model scores it highly, w*

![Interleaving and Process-Supervising Logical Reasoning with Verifiable Reasoning Structure - framework](res/2612.10679_framework.png)

*Result - Formal verification of a VERS example from MultilogiEval. Each reasoning step consists of a natural-language statement ni and its structured representation si. The first step shows how n1 is*

![Interleaving and Process-Supervising Logical Reasoning with Verifiable Reasoning Structure - result](res/2612.10679_result.png)

**Why this ranks #15**: 把每步推理改写成可形式化验证的 VERS 结构，用符号求解器的验证结果充当过程奖励，补上 RLVR 只看最终对错、缺中间步校验的短板：Qwen3-4B-Instruct-2507 在五个逻辑推理基准上从 75.2% 提到 86.5%，同底座的 outcome RL 只有 83.5 分。

---

### 16. DecompilAI: Training LLM Decompilers on Behaviour, Not Tests

**arXiv**: [2612.11061](https://arxiv.org/abs/2612.11061) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, behaviour-equivalence, differential-testing, reward-design, decompilation, grpo, Independent researcher | **Categories**: cs.CR, cs.LG, cs.SE | **Pages**: 14

**Authors**: Shreyas Avadhoot Gosavi

**Affiliation**: Independent researcher

**Abstract**

> Large language models (LLMs) now rewrite decompiler output into readable C, and they are trained and evaluated by whether that C compiles and passes a function's shipped tests. We show that this signal is weak: on HumanEval-Decompile, 8-33% of the outputs of five open models that pass every shipped test still behave differently from the original function on other inputs. We present DecompilAI, a test-free behaviour checker that uses no predefined or human-written test cases. It runs the original and the candidate side by side on seeded, type-aware inputs and a coverage-guided corpus, under sanitizers, and compares return values, written memory, reachable heap objects and printed output. Finding no divergence is evidence of agreement on the inputs tried, not a proof of equivalence. Comparing each of 164 functions with itself raises no false alarm, and the checker finds 41% of the injected bugs that the shipped tests miss. A cheap setting of the same checker is fast enough to serve as a reinforcement learning reward; of the outputs it accepts, 0.86-2.2% are rejected by the full setting. Using it as the only reward, six hours of GRPO with LoRA on a single L4 GPU raise Decaf-Gen-1.3B from 27.1% to 41.2% of the 656 HumanEval-Decompile prompts with no divergence found (+14.1 points; +13.6 after removing six evaluation functions found copied into the training data). The share of test-passing outputs that diverge falls from 33% to 11%. A second run with a different seed and prompt order reaches 41.8%. On FreshCode, a new set of 227 C functions (908 prompts) from repositories created after the evaluated models were released, the trained model goes from 13.4% to 25.8%. With options for structs and callees, added after these experiments, the checker can check 67% of 5,000 real functions from AnghaBench (65% against their gcc -O2 binaries), up from 2.8%. We release the checker under Apache-2.0.

**Key findings**

- **Finding**: 五个开源模型有 8%–33% 的输出通过了全部自带测试却在其他输入上与原函数行为不同；用无测试用例的差分检查器作唯一奖励，六小时单卡 L4 的 GRPO 把 Decaf-Gen-1.3B 从 27.1% 提到 41.2%，FreshCode 上从 13.4% 提到 25.8%。
- **Inference**: 把奖励从「测试通过」换成「未发现行为分歧」，优化的目标就从复现测试样例变成保持行为等价，这正是 RL 需要的稠密且可验证的信号。
- **Recommendation**: 给反编译或等价性任务设计奖励时先测出自带测试的漏检率，再用差分执行检查器作主奖励，并按完整设置与廉价奖励之间 0.86%–2.2% 的接受率差做抽检。

**Why this ranks #16**: 指出「能编译且跑通自带测试」这个反编译训练信号太弱：五个开源模型中 8%–33% 通过全部自带测试的输出在其他输入上行为已经变了。论文改用无预定义测试用例的行为差分检查器作唯一奖励，六小时单张 L4 上的 GRPO 把 Decaf-Gen-1.3B 从 27.1% 提到 41.2%。

---

### 17. cd1: Reinforcing Causal Diffusion Language Models with Exact Likelihood Policy Optimization over Contiguous Parallel Decoding

**arXiv**: [2612.11346](https://arxiv.org/abs/2612.11346) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, diffusion-language-model, exact-likelihood, parallel-decoding, policy-optimization, math-code-reasoning, Hong Kong University of Science and | **Categories**: cs.CL, cs.LG | **Pages**: 19

**Authors**: Qi He; Yiyang Fang; Minghao Liu; Guanyu Jiang; Zhennan Shen; James Kwok; Yi R. Fung

**Affiliation**: The Hong Kong University of Science and Technology

**Abstract**

> Causal diffusion language models (DLMs) combine the parallel decoding of diffusion with the tractability of autoregressive models. However, existing practice largely inherits its decoding order and reinforcement learning (RL) objective from bidirectional DLMs, leaving principles specific to the causal setting underexplored. We show that the confidence-based arbitrary order adopted from bidirectional DLMs is harmful, as it lets the model commit leap tokens before the context on their left is decided, and it lowers accuracy, exploration capability and decoding speed at inference. Decoding in the sequential order, in which every pass commits a contiguous run of tokens, removes leap tokens while keeping parallel commits and raises average code accuracy from 53.7% to 63.9%. We further show that under this contiguous parallel decoding the likelihood of a decoding trajectory can be computed exactly in a single forward pass, and propose Exact Likelihood Policy Optimization (ELPO), which optimizes the parallel decoding policy that is executed at inference. ELPO outperforms all baselines on math and code benchmarks across different backbones, exceeding the strongest baseline by up to 13.4 points in average accuracy, and it remains the most accurate method when all methods are decoded at the same speed. Together, contiguous parallel decoding and ELPO form cd1, a unified framework for decoding and reinforcing causal DLMs. Our code is publicly available at https://github.com/H0key-22/cd1.

**Key findings**

- **Finding**: 把因果 DLM 的解码顺序从置信度任意顺序改成连续并行解码后，WeDLM-7B 代码域平均准确率从 53.7% 升到 63.9%，pass@16 从 66.6% 升到 72.9%，每次前向生成 token 数从 1.45 升到 1.54。
- **Inference**: ELPO 优化的是推理时真正执行的并行解码策略的精确似然，而 GRPO 优化的是自回归逐 token 策略的似然，所以前者在四种设置下平均准确率都占优。
- **Recommendation**: 做扩散语言模型 RL 前先固定连续并行解码并确认轨迹似然能单次前向算出，再把 GRPO 里的似然项换成该精确似然，否则优化的是推理时不存在的策略。

**Key figures**

*Framework - One forward pass of three model families after the same*

![cd1: Reinforcing Causal Diffusion Language Models with Exact Likelihood Policy Optimization over Contiguous Parallel Decoding - framework](res/2612.11346_framework.png)

*Result - The two decoding orders commit different positions*

![cd1: Reinforcing Causal Diffusion Language Models with Exact Likelihood Policy Optimization over Contiguous Parallel Decoding - result](res/2612.11346_result.png)

**Why this ranks #17**: 先修解码顺序再修 RL 目标：因果扩散语言模型改用连续并行解码取代从双向 DLM 沿用的置信度任意顺序，WeDLM-7B 代码域平均准确率从 53.7% 升到 63.9%；再借该顺序下轨迹似然可单次前向精确计算的性质提出 ELPO，比最强基线最高高 13.4 分。

---

### 18. When the Loop Closes: Diagnosing and Repairing RLVR for Small Tool-Use Agents

**arXiv**: [2612.11854](https://arxiv.org/abs/2612.11854) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, rlvr-diagnosis, tool-use-agent, multi-turn-rollout, reward-informativeness, small-model-post-training, IntelCast | **Categories**: cs.AI, cs.CL, cs.LG | **Pages**: 9

**Authors**: Ajitabh Kumar

**Affiliation**: IntelCast

**Abstract**

> Single-turn reinforcement learning with verifiable rewards (RLVR) is the default recipe for post-training small tool-use agents after supervised fine-tuning (SFT) on distilled trajectories. We report a controlled null result: across seven RLVR objective formulations, spanning token-, sequence-, chunk-, and multi-objective-level ratios, sharing one anchor checkpoint, reward stack, and training budget, no formulation improves over its SFT initialization beyond seed noise. Training telemetry reveals why. On-policy importance ratios degenerate to unity, within-group reward variance collapses early, and the dominant evaluation failures, multi-turn trajectory pathologies such as redundant-reload loops, never occur inside single-turn rollouts, leaving the reward blind. Raising rollout entropy extends gradient-alive windows yet moves outcomes by nothing: the bottleneck is information, not exploration. We close the loop by executing the tool loop during rollout so the same rewards observe whole trajectories. This repairs the smallest model's collapse: the 2B SFT anchor, which completes only 4.3% of evaluation trajectories, reaches 58.7% under multi-turn GRPO (p = 4.5e-129, n = 3 seeds), matching a 4B SFT agent at half the parameters; and grounded finals (answers traceable to tool payloads) rise in lockstep, 3.7% to 56.0%. Checkpoint analysis traces the gain to the pre-saturation window: 48 of 52 points land by step 25; later steps neither help nor preserve the peak. Whether credit is assigned per trajectory or per turn is secondary (p = .086, consistent across seeds): once outcome rewards saturate at structural correctness, per-turn signal is largely redundant and the binding constraint shifts to reward informativeness. Two infrastructure masquerades each moved scores 10-14 points before trace forensics exposed them. We contribute the diagnosis, the repair, and the forensic protocol behind both.

**Key findings**

- **Finding**: 七种单轮 RLVR 目标都只在种子噪声内波动，训练遥测显示 on-policy 重要性比退化到 1、组内奖励方差在约第 60 步塌缩，而冗余重载循环这类多轮主要失败模式在单轮 rollout 里从不出现。
- **Inference**: 瓶颈是奖励看不到的信息而不是探索不足，所以在 rollout 里执行完整工具循环、让同一套奖励能观测整条轨迹，才是真正的修复。
- **Recommendation**: 给小工具模型做 RLVR 前先按论文的取证协议核对训练遥测并在 rollout 中真正执行工具循环，同时排查那些能移动 10–14 分却与算法无关的基础设施伪装问题。

**Key figures**

*Framework - Repair by training step (same harness as Table 1): 48 of the 52-point gain accrues by step 25, where advantages collapse to zero; post-saturation steps move the endpoint only mildly (64% →56*

![When the Loop Closes: Diagnosing and Repairing RLVR for Small Tool-Use Agents - framework](res/2612.11854_framework.png)

*Result - Single-turn training telemetry. (a) Within-group reward variance collapses by step ∼60 on every formulation. (b) Gradient-alive windows shrink accordingly. (c) Variance injection (temperatur*

![When the Loop Closes: Diagnosing and Repairing RLVR for Small Tool-Use Agents - result](res/2612.11854_result.png)

**Why this ranks #18**: 报告一个受控零结果：七种 RLVR 目标形式在共享同一 SFT 锚点、奖励栈与训练预算下都没能超过种子噪声，因为多轮轨迹病灶在单轮 rollout 里根本不出现，奖励是瞎的。把工具循环搬进 rollout 后，2B 锚点的轨迹完成率从 4.3% 升到 58.7%。

---

### 19. Rosetta: Reinforcement Learning for Binary Decompilation via Differential Execution

**arXiv**: [2612.12500](https://arxiv.org/abs/2612.12500) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, binary-decompilation, differential-execution, behavioural-verifier, gspo, security-poc, Rexion Intelligence | **Categories**: cs.AI, cs.CR, cs.LG, cs.SE | **Pages**: 17

**Authors**: Rahul Chandelkar

**Affiliation**: Rexion Intelligence

**Abstract**

> LLM decompiler refiners rewrite noisy static-decompiler pseudocode into cleaner C, yet models trained with supervised cross-entropy or sparse unit tests often fail agreement on verifier-tested behaviour, hallucinate symbols, and silently erase memory-safety vulnerabilities (Crash Absence). We introduce Rosetta, a 3.4B-active rank-32 LoRA family on Inkling-2-Mini (Rosetta, zero-thinking Rosetta-Fast, and an optional blind repair loop Rosetta-Repair on the same weights) trained over free Ghidra 12.2 inputs via four-stage reinforcement learning (GSPO, privileged-teacher Decomp-SDPO, and KL-anchored GSPO) on 5,908 tasks with no duplicate or near-duplicate rows detected by our audit. Every rollout is graded inside a bubblewrap sandbox by a four-gate verifier combining differential fuzzing, AddressSanitizer/UBSan, explicit Crash Parity, behaviour-gated readability, and AST anti-invention checks. On HumanEval-Decompile Track B, Rosetta's output passes the re-execution tests on 85.37% of stripped binaries, compared with 76.83% for the same backbone before post-training, using the same prompt and inference effort setting, while generating 62% fewer tokens. At higher effort, it achieves 86.59% re-execution on Track B and 81.09% exact agreement on differential fuzz tests across eight benchmarks (N = 1,481). On 454 out-of-distribution builds spanning 169 functions, it reaches 91.41%, a 3 74-point gain over the base model (paired, function-clustered 95% CI: 0.66-6.77 points), and yields 78/108 live ASan-verified PoCs under an independent Qwen3.8-27B security auditor (3.39x Raw Ghidra). With up to two rounds of repair using feedback from the binary, the same model reaches 90.48% across all eight benchmarks and 95.59% on the out-of-distribution builds without access to ground-truth signatures.

**Key findings**

- **Finding**: Rosetta 在 HumanEval-Decompile Track B 的重执行通过率从同底座的 76.83% 升到 85.37%，生成 token 少 62%；在 454 个分布外构建、169 个函数上达到 91.41%，比基线高 3.74 分。
- **Inference**: 反编译器真正要学的是行为等价与崩溃语义而非表面可读性，把差分模糊测试、ASan/UBSan 和 Crash Parity 做成硬门，比拿单元测试当奖励更贴近真实目标。
- **Recommendation**: 做二进制反编译 RL 时先搭四门行为验证器当奖励并核对 token 数是否同步下降，再用盲修复轮次与独立安全审计模型交叉验证，并配自动反投机检查防止奖励被绕过。

**Key figures**

*Framework - The behavioural verifier on a held-out RealWorld-CVE function (cve_2020_12403_chunk_neg, -O0), shown with the actual blind outputs of Rosetta (𝑒= 0.95) and SK2Decompile-6.7B. Both pass the*

![Rosetta: Reinforcement Learning for Binary Decompilation via Differential Execution - framework](res/2612.12500_framework.png)

*Result - a: Held-out 64-task blind dev exact match for Rosetta (thinking GSPO) and Rosetta-Fast (direct GSPO); rings mark the selected checkpoints (Step 60 and Step 40), also traced by the dotted gu*

![Rosetta: Reinforcement Learning for Binary Decompilation via Differential Execution - result](res/2612.12500_result.png)

**Why this ranks #19**: 用四阶段 RL（Stage-0 GSPO、特权教师 Decomp-SDPO、KL 锚定 GSPO、长度校准 KL-GSPO）在 5,908 个无重复任务上训练 3.4B 激活的 rank-32 LoRA，每次 rollout 都在 bubblewrap 沙箱里过差分模糊测试、ASan/UBSan 等四道门，Track B 重执行通过率从 76.83% 升到 85.37%，token 还少 62%。

---

### 20. OfficeRL: Training Office-Editing Agents via Verified Task Synthesis

**arXiv**: [2612.13448](https://arxiv.org/abs/2612.13448) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, office-editing-agent, verifiable-reward, ooxml-rules, group-relative-rl, document-editing, College of Computer Science and | **Categories**: cs.AI, cs.CL, cs.HC | **Pages**: 23

**Authors**: Mingxuan Li; Jingbo Zhou; Le Zhang; Dejing Dou; Hua Wu

**Affiliation**: College of Computer Science and Artificial Intelligence, Fudan University; Large Model Frontier Research Department, Baidu Inc.; BEDI Cloud

**Abstract**

> Large language model (LLM) agents show promise for improving productivity in knowledge work, where editing documents, spreadsheets, and presentations is a routine activity. Prior work has focused largely on application-specific tasks such as generating slides and performing spreadsheet calculations. How to systematically train agents through reinforcement learning (RL) to make precise, user-specified edit actions across applications remains underexplored. A central challenge is to translate the intended effects of diverse Office operations into conditions that can be verified reliably in the saved file. We present OfficeRL, to our knowledge the first open RL environment for training Office-editing agents with verifiable rewards across Word, Excel, and PowerPoint. We unify editing tasks across the three applications by encoding the expected effects of Office operations as 675 executable rules over Office Open XML (OOXML) files. Then we use a synthesis pipeline that combines rules to create multi-goal editing tasks for documents retrieved from Common Crawl or generated by LLMs. A deterministic scorer applies the relevant rules and whole-file integrity checks to each submitted document. We train Qwen3.5-9B on these tasks in OfficeRL using group-relative RL (DPPO-TV). The resulting model, OfficeRL-9B, outperforms its base model on four external professional benchmarks (SpreadsheetBench Verified, PPT-Eval, WordEval, and OmegaUse-OfficeVal) and surpasses the larger Qwen3.5-35B-A3B on each benchmark's primary metric. Relative to Qwen3.5-9B, it improves the success rate on PPT-Eval by 20.0 percentage points and the pass rate on SpreadsheetBench Verified by 18.8 points. We openly release all assets at https://github.com/baidu-frontier-research/OfficeRL.

**Key findings**

- **Finding**: OfficeRL 用 675 条针对 OOXML 的可执行规则加确定性打分器作奖励，group-relative RL（DPPO-TV）训出的 OfficeRL-9B 在 PPT-Eval 上成功率相对 Qwen3.5-9B 高 20.0 个百分点，在 SpreadsheetBench Verified 上通过率高 18.8 点。
- **Inference**: 把编辑意图落成保存文件里可判定的属性后，文档编辑这类开放任务才第一次有了能可靠复现的奖励，这是 RL 训练能够成立的前提而非锦上添花。
- **Recommendation**: 要给办公软件编辑做 RL，先把每类操作映射成针对 OOXML 的可执行规则并配确定性打分器与整文件完整性检查，再用组内相对 RL 训练，别依赖模型自评。

**Key figures**

*Framework - OfficeRL-9B vs. Qwen3.5-9B (baseline) and the larger open-weight Qwen3.5-35B-A3B under our unified sandbox protocol. (a) Held-out validation rule score and strict success rate (SR), overall*

![OfficeRL: Training Office-Editing Agents via Verified Task Synthesis - framework](res/2612.13448_framework.png)

*Result - Overview of OfficeRL.*

![OfficeRL: Training Office-Editing Agents via Verified Task Synthesis - result](res/2612.13448_result.png)

**Why this ranks #20**: 把 Word、Excel、PowerPoint 三类编辑意图统一编码成 675 条针对 OOXML 的可执行规则，再用确定性打分器作奖励，以 group-relative RL（DPPO-TV）训练 Qwen3.5-9B。得到的 OfficeRL-9B 在 PPT-Eval 上成功率高 20.0 个百分点、SpreadsheetBench Verified 通过率高 18.8 点，并超过更大的 Qwen3.5-35B-A3B。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- llm_vlm axis final count: 20
- Wild-cards in this axis: 0
- Figure assets: 2026-12-09/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-09_llm_vlm_entry.md`.
