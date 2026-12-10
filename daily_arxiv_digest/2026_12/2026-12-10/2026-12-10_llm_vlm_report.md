# Mine Arxiv Daily Digest - 2026-12-10 (LLM / VLM 与其强化学习 Axis, 18 papers)

**Generated**: 2026-12-10 23:00 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-12-09 (announced 2026-12-10 01:00 UTC)

**Batch window**: 2026-12-05T19:00:00Z .. 2026-12-09T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: llm_vlm (18 papers, base 18, cap 20)

**Directions**: llm_core (9), vlm_core (2), llm_vlm_rl (7)

**Selection**: 18 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 大语言模型与视觉语言模型的设计、推理、agent、效率与上下文工作，以及面向 LLM / VLM 的 RL 与偏好优化、奖励模型

**Wild-card**: 0 篇 —— llm_core 565 篇、vlm_core 255 篇、llm_vlm_rl 84 篇够格候选远超本轴 18 个席位，其中 llm_vlm_rl 有 14 篇 rel≥9 而只拿到 7 篇；本轴没有启用任何补位名额。

本轴 18 篇正好打满基准 18，没有撞到 axis 上限：llm_core 9 篇（基准 8）、vlm_core 2 篇（基准 5）、llm_vlm_rl 7 篇（基准 5，超 2）。**vlm_core 是本轮最明显的断供**：rel≥9 供给只有 2 篇、全部入选，该格缺 3 个名额；llm_vlm_rl 的超基准名额由本轴 axis_surplus 吸收，未跨轴转移。

---

## LLM 核心（架构 / 推理 / agent / 效率 / 上下文） · `llm_core` (9 papers)

9 篇的主线是「推理会不会崩与多贵」。错误动力学：AR(1) 证明 CoT 步骤错误自激发（下一步出错概率升 1.4 到 3.0 倍，PRM800K 上 R=3.2x），但 75% 到 95% 的注入错误链仍答对；另一篇发现 84 个压缩变体-任务组合中 48 个出现不终止，循环检测器用少 29% 到 64% token 达同等准确率。自我改进评测：RSI-Exam 1.0 用 80 个研究任务、12 小时上限与隐藏输入验证器衡量改进能否泛化，19 个系统中最强的 GPT-6.2 Astra 配 Codex 均分仅 48.7/100，所有系统在隐藏输入上都低于可见输入。效率：BiTonic 为 NVFP4 KV cache 做 FP8 流水线，2K 到 128K 上下文加速 2.01 到 2.54 倍；BLADE 的块级 N:M 掩码以约 26 倍更少显存追平 MaskLLM；AtFree 用免注意力的输入侧选择器，17 个组合在 95% 分数保持下全可行。

### 1. Errors Cascade but Answers Survive: Self-Exciting Error Dynamics in Mathematical Chain-of-Thought Reasoning

**arXiv**: [2612.11852](https://arxiv.org/abs/2612.11852) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, chain-of-thought, error-cascade, self-correction, reasoning-diagnostics, ar1-model, Red Hat | **Categories**: cs.CL, cs.LG | **Pages**: 22

**Authors**: Raj Firke; Dipesh Walte

**Affiliation**: Red Hat; Brainchain

**Abstract**

> Chain-of-thought (CoT) prompting treats each reasoning step as causally building on the last, yet the statistical structure of step-level errors remains uncharacterized. We adopt an AR(1) autoregressive framework to quantify step-level error dependence and show that errors in CoT are self-exciting: an error at step t increases the probability of error at step t+1 by 1.4-3.0x across individual models (within-chain permutation test controlling for problem difficulty, p < 2x10^-4), with the AR(1) model outperforming both independent baselines and Hawkes process formulations. This replicates across five architectures (3B-46B), three reasoning benchmarks (mathematical and logical), two decoding strategies, and is independently confirmed on PRM800K human-annotated data (R = 3.2x, p < 10^-249; no LLM judge). A controlled error-injection experiment (499 paired chains, six architectures including frontier APIs) shows that a single corrupted arithmetic step increases downstream error rates by 1.4-2.5x (all p < 0.01). Yet 75-95% of injected chains still produce the correct final answer: a human audit of 168 chains finds that this survival predominantly reflects genuine self-correction (86%), with unfaithful bridging varying from 5% to 53% across architectures (11-13% on frontier models under our controlled corruption protocol). A contamination-resistance check on AIME 2026 problems shows lower survival (80-92%) than on potentially memorized benchmarks (MATH: about 94%), indicating memorization contributes to but does not fully explain the phenomenon. These findings suggest the self-excitation ratio R as a computable step-level diagnostic for reasoning quality, revealing when correct answers mask unfaithful computation.

**Key findings**

- **Finding**: 在 5 个架构（3B–46B）上，前一步出错使下一步出错概率上升 1.4–3.0×（p<2×10^-4）；PRM800K 人工标注上 R=3.2×（p<10^-249），499 组配对注入使下游错误率升 1.4–2.5×。
- **Inference**: 推理链的错误在统计上并不独立，AR(1) 自激过程比独立基线与 Hawkes 过程拟合更好，因此终答对错不能直接代表推理质量。
- **Recommendation**: 评测推理模型不要只看最终答案，请在 CoT 轨迹上计算自激发比 R，并用注入实验区分真正的自我纠正与不忠实的桥接推理。

**Key figures**

*Framework - Real injection example (Claude Sonnet 4, MATH problem). A single injected arithmetic error at Step 2 (underlined) is silently corrected without acknowledgment at Step 4 (italic), producing a*

![Errors Cascade but Answers Survive: Self-Exciting Error Dynamics in Mathematical Chain-of-Thought Reasoning - framework](res/2612.11852_framework.png)

*Result - Pooled autocorrelation of error sequences (216 chains, 2,944 steps). Error memory persists across all five lags (∗∗∗p < 0.001), consistent with autoregressive self-excitation beyond simple o*

![Errors Cascade but Answers Survive: Self-Exciting Error Dynamics in Mathematical Chain-of-Thought Reasoning - result](res/2612.11852_result.png)

**Why this ranks #1**: 它把 CoT 每一步的错误建模成 AR(1) 自激过程：跨 5 个架构（3B–46B）测得前一步出错会让下一步出错概率上升 1.4–3.0×（链内置换检验 p<2×10^-4），PRM800K 人工标注上 R=3.2×（p<10^-249，不经 LLM 裁判）独立复现；499 组配对注入实验显示单步算错会让下游错误率涨 1.4–2.5×，但仍有 75–95% 的链给出正确答案。

---

### 2. RSI-Exam 1.0: Benchmarking Recursive Self-Improvement through Executable Research

**arXiv**: [2612.12838](https://arxiv.org/abs/2612.12838) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, recursive-self-improvement, agent-benchmark, hidden-input-eval, generalization-gap, research-agents, University of North Carolina at Chapel | **Categories**: cs.AI, cs.LG | **Pages**: 36

**Authors**: Xinyu Ye; Kaiwen Xiong; Haoqin Tu; Siwei Han; Haonian Ji; Junlin Chen; Meng Chen; Jianwen Chen; Shi Qiu; Wenhao Zheng; Zhaoyang Wang; Huichi Zhou

**Affiliation**: University of North Carolina at Chapel Hill; University of California, Berkeley; Stanford University; University of California, Santa Cruz; Rutgers University

**Abstract**

> Large language model (LLM) agents can autonomously perform the research loop for hours, revising code, running experiments, and incorporating the results into the next revision. However, a loop that runs is not a loop that improves: an agent can increase the metric that it observes while producing a method that fails on unseen inputs. Existing evaluations largely assess whether an agent can complete a task from a specification, leaving open whether it can improve a method that already works such that the gain holds on unseen inputs. We introduce RSI-Exam 1.0, a benchmark of 80 research tasks in six domains, with 35 public and 45 private tasks. In each task, an agent has up to 12 hours to improve a working method with a self-check on visible inputs, and a separate verifier then executes the submitted method once on hidden inputs, so that the score measures whether the improvement generalizes. The tasks are contributed by more than 130 domain experts from 50 institutions, and each task passes four stages of review before it is admitted. Scores are reported on a common scale on which the starter scores 0, a measured reference solution scores 60, and a justified ceiling scores 100. Among the 19 model-harness systems that we evaluate, the strongest system, GPT-6.2 Astra with Codex, obtains a mean score of 48.7 out of 100, which leaves substantial room for improvement. Every system scores lower on the hidden inputs than on the visible ones, and the decrease is smallest for the Claude models. Stronger systems still improve many tasks even when starting from the strongest available submission, whereas a weaker system rarely does. Code, public tasks, and the leaderboard are available at https://rsi-exam.ai.

**Key findings**

- **Finding**: 每个任务给 agent 12 小时在可见输入上自我改进，隐藏输入由独立验证器一次性执行；19 个系统的 1,520 次 rollout 中最强系统平均仅 48.7 分（满分 100）。
- **Inference**: 所有系统在隐藏输入上的分数都低于可见输入，说明「把自己看到的指标刷高」是研究型 agent 的通病而非个别失败。
- **Recommendation**: 评估研究型 agent 务必把最终产物拿到未见过输入上重跑一遍，并同时报告可见分与隐藏分之间的落差。

**Key figures**

*Framework - Overview of RSI-Exam 1.0, which spans 80 research tasks in six domains.*

![RSI-Exam 1.0: Benchmarking Recursive Self-Improvement through Executable Research - framework](res/2612.12838_framework.png)

*Result - Overall Leaderboard. Top: mean normalized score of each system over all 80 tasks. Bottom: mean score of each system in each domain, with petals ordered and colored as the bars.*

![RSI-Exam 1.0: Benchmarking Recursive Self-Improvement through Executable Research - result](res/2612.12838_result.png)

**Why this ranks #2**: 它把递归自我改进的评测口径从「循环能不能跑通」改成「改进能不能泛化到隐藏输入」：80 个研究任务（35 公开、45 私有）由 130 多位来自 50 家机构的领域专家出题并过四道审核，19 个模型-框架系统在 1,520 次 rollout 上评测，最强的 GPT-6.2 Astra with Codex 也只拿到 48.7/100 分（参考解为 60 分）。

---

### 3. Averages Hide Needles: Tilted Chunk Summaries with Exact Outliers for Long-Context Attention

**arXiv**: [2612.09983](https://arxiv.org/abs/2612.09983) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, sparse-attention, chunk-summary, tilted-mean, long-context, needle-retrieval, School of Artificial Intelligence | **Categories**: cs.CL | **Pages**: 10

**Authors**: Jianping Hao; Ming Song; Qin Wang; Si Lin; Jian Sun

**Affiliation**: School of Artificial Intelligence, Capital University of Economics and Business; School of Computer Science and Technology, Beijing Institute of Technology

**Abstract**

> Hierarchical sparse attention computes a few chunks exactly and discards the rest, so a routing miss removes evidence. Representing each skipped chunk by its mean key and value keeps it visible, but a mean is a poor summary: it underestimates the chunk's attention mass, because the exponential of an average is smaller than the average of exponentials, and it absorbs the rare outlier key that often carries the answer. We present Tilt, which replaces mean summaries with tilted summaries from the Gaussian moment-generating function: a low-rank key covariance corrects the mass, and the key-value cross-covariance corrects the value, both in closed form and per query. The few keys that lie farthest from each chunk's mean are kept as exact outliers, which also tightens a computable bracket on every summary. One online softmax combines all terms, and a decomposable error bound selects chunks to refine. During decoding, cold chunks release their tokens but stay in attention through their summaries. At a 12.5% exact-token budget, Tilt is the best sparse method on LongBench and RULER for Llama-3.1-8B and Qwen2.5-3B and on needle retrieval, improving RULER-48K by 2.6 points over DHSA at a lower speedup (1.42$\times$ versus 1.74$\times$); mean summaries fall below DHSA.

**Key findings**

- **Finding**: 12.5% 精确 token 预算下 Tilt 在 Llama-3.1-8B 上 LongBench 32.4、RULER-48K 74.1、100K 针检索 99.4%，RULER-48K 比 DHSA 高 2.6 分，但加速比只有 1.42×（DHSA 为 1.74×）。
- **Inference**: 块摘要的估计误差而非预算大小才是长上下文检索的主要瓶颈，因此算得更准的精确 token 反而可以更少。
- **Recommendation**: 复现分层稀疏注意力不要直接用均值摘要，需同时修正质量偏差并保留每块的离群 key，且按等算力而非等精确 token 对比基线。

**Key figures**

*Framework - Overview of TILT on a toy chunk of 31 two-dimensional keys (Appendix B). Left: thirty regular keys and one outlier key aligned with the query. Middle: estimates of the chunk’s attention mass*

![Averages Hide Needles: Tilted Chunk Summaries with Exact Outliers for Long-Context Attention - framework](res/2612.09983_framework.png)

*Result - RULER accuracy of Llama-3.1-8B from 4K to 48K tokens at a 12.5% exact-token budget.*

![Averages Hide Needles: Tilted Chunk Summaries with Exact Outliers for Long-Context Attention - result](res/2612.09983_result.png)

**Why this ranks #3**: 它指出分层稀疏注意力用「块均值代表被跳过的块」有两个硬伤：均值低估块的注意力质量（指数的平均小于平均的指数），又会把承载答案的离群 key 吸掉；Tilt 改用高斯矩生成函数给出闭式倾斜摘要（低秩 key 协方差修正质量、key-value 互协方差修正取值），在 12.5% 精确 token 预算下 RULER-48K 比 DHSA 高 2.6 分。

---

### 4. How Compression Breaks Long Chain-of-Thought: Collapse, Dilation and Non-Termination

**arXiv**: [2612.11997](https://arxiv.org/abs/2612.11997) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, quantization, sparsity, non-termination, reasoning-models, loop-detection, Instituto de Informática (INF) | **Categories**: cs.AI, cs.CL, cs.LG | **Pages**: 18

**Authors**: Beatriz Almeida Felicio

**Affiliation**: Instituto de Informática (INF), Universidade Federal de Goiás (UFG)

**Abstract**

> Compressed reasoning models are usually validated by one accuracy value at one generation budget, which hides how long chain-of-thought breaks. We study 84 compressed variant-task combinations of six reasoning models from three families, on math, science, general reasoning and code. Severe compression (3-bit weights or 50% sparsity) raises non-termination in 48 of 49 combinations (Holm-corrected), in two forms. Pruning and uncalibrated 3-bit quantization mostly produce token-periodic loops, of which doubling the budget resolves 1%; GPTQ at 3 bits mostly produces long traces without a loop, many of which end within a doubled budget. Forcing an answer recovers a median of 20% of the loss, so the failure is not mainly one of stopping. Real llama.cpp kernels reproduce it, including total non-termination in a 1-bit format. Practical guidance follows: calibrated 4-bit quantization of a larger model is close to a smaller dense model at equal weight memory while 3-bit is not, calibration length matters for 3-bit GPTQ, and a causal loop detector approaches the accuracy of forcing an answer with 29-64% fewer tokens for loop-dominated compressors. Compression does not make repetition more self-reinforcing; compressed models start loops from states that the dense model leaves.

**Key findings**

- **Finding**: 84 组组合中 48/49 组重度压缩经 Holm 校正后显著升高不终止；预算翻倍只解决 1% 的循环，强制作答仅挽回 1–43%（中位 20%）的精度损失。
- **Inference**: 压缩不会让重复更自我强化，压缩模型是从稠密模型会离开的状态进入循环，因此这是压缩特有的解码动力学问题而非生成预算问题。
- **Recommendation**: 部署压缩推理模型优先上因果循环检测器提前收尾，它在循环主导的压缩器上以少 29–64% 的 token 达到接近强制作答的精度。

**Key figures**

*Framework - Early exit at loop detection: change in accu- racy (95% bootstrap CI over problems) against the share of generated tokens saved, for every model and variant. No variant shows a significant l*

![How Compression Breaks Long Chain-of-Thought: Collapse, Dilation and Non-Termination - framework](res/2612.11997_framework.png)

**Why this ranks #4**: 它系统测了 6 个推理模型、84 组「压缩变体 × 任务」组合，发现重度压缩（3-bit 权重或 50% 稀疏）让 49 组重度组合里的 48 组出现不终止；把生成预算翻倍只能解决 1% 的 token 周期循环，强制作答只找回 1–43%（中位 20%）的损失，说明失败主因是停不下来而不是预算不够。

---

### 5. BLADE: Block-Level Adaptive Mask Discovery with Error Compensation

**arXiv**: [2612.12170](https://arxiv.org/abs/2612.12170) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, n-m-sparsity, mask-search, gumbel-softmax, block-local-training, gpu-memory, ElastixAI | **Categories**: cs.AI, cs.LG | **Pages**: 78

**Authors**: Mohammad Mozaffari; Mahyar Najibi

**Affiliation**: ElastixAI

**Abstract**

> N:M sparsity is the pattern hardware accelerates, but selecting its masks well is either cheap or good, not both: one-shot pruners leave a large quality gap to end-to-end learned masks, while the learned reference, MaskLLM, needs over a thousand GPU-hours and hundreds of gigabytes of GPU memory at 2:4, and runs out of memory beyond it. We present BLADE (Block-Level Adaptive mask Discovery with Error compensation), which reaches learned-mask quality at a small fraction of end-to-end cost by recasting whole-model N:M compression as a sequence of block-local solves: each block takes its inputs from the already-compressed stream and trains against the dense model's outputs, so upstream error is absorbed rather than compounded, and each solve runs a differentiable Gumbel-softmax search over the block's per-group keep-patterns, then re-optimizes the surviving weights under the frozen mask. Block-local mask learning sees a gradient that vanishes as the relaxation hardens; with a fair per-optimizer search, only the sign-based Lion transfers, carrying one mask-stage configuration per pattern, tuned on a single block of the smallest model, unchanged across blocks and models. Against one-shot and learned baselines on three non-reasoning models, BLADE-Full matches MaskLLM's 2:4 downstream accuracy with about 26x less GPU memory and 49x fewer GPU-hours on a single GPU, and at 4:8, where no end-to-end learned masks exist, it attains the best downstream accuracy on every model, 2.0% to 3.5% points above the strongest baseline, its 4:8 models surpassing MaskLLM's 2:4 accuracy. On three reasoning models from 0.6B to 20B parameters, with their MLP projections pruned at 4:8, BLADE-Full retains 78%, 85%, and 92% of dense thinking-mode accuracy, against 59%, 81%, and 88% for the strongest one-shot baseline. At the stricter 2:4 pattern, it matches or exceeds that baseline's 4:8 accuracy on all three.

**Key findings**

- **Finding**: BLADE-Full 在 2:4 上用约 26× 更少 GPU 内存和 49× 更少 GPU 小时达到 MaskLLM 的下游精度；块内学习用 4,096 条序列换来了端到端训练 520k 样本的效果。
- **Inference**: 块内求解让上游误差被吸收而不是逐层累积，加上误差补偿与冻结掩码下的权重重优化，掩码质量不必依赖全模型反向传播。
- **Recommendation**: 自研 N:M 掩码时先用块内 Gumbel-softmax 搜索加 Lion 优化器在单块上标定再横向迁移，不要一上来就跑端到端掩码学习。

**Key figures**

*Framework - Overview of BLADE. N:M compression becomes a sequence of block-local solves; only the block being solved is GPU-resident (grey/teal band). Block i takes inputs c Xi from the com- pressed str*

![BLADE: Block-Level Adaptive Mask Discovery with Error Compensation - framework](res/2612.12170_framework.png)

**Why this ranks #5**: 端到端学掩码的参照方法 MaskLLM 在 2:4 上要上千 GPU 小时和数百 GB 显存且更大模型直接 OOM；BLADE 把全模型 N:M 压缩拆成一串块内求解，2:4 上以约 26× 更少显存、49× 更少 GPU 小时达到同等下游精度，在 4:8 上还比最强基线高 2.0–3.5 个百分点，而 4:8 的结果已超过 MaskLLM 的 2:4。

---

### 6. Architecture-aware Kimi Delta Attention Inference on AMX CPUs

**arXiv**: [2612.12960](https://arxiv.org/abs/2612.12960) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, amx-cpu, delta-rule-attention, kernel-design, linear-attention, prefill-decode, Hong Kong University of Science and | **Categories**: cs.AI, cs.AR | **Pages**: 15

**Authors**: Yukun Zhou; Yiming Qiao; Guangxin He

**Affiliation**: The Hong Kong University of Science and Technology; Tsinghua University

**Abstract**

> Contemporary CPUs equipped with Intel Advanced Matrix Extensions (AMX) bring substantial matrix compute to LLM inference, while Kimi Delta Attention (KDA), a delta-rule linear-attention mechanism, is rapidly gaining adoption in production models. Yet existing KDA inference kernels target GPUs exclusively, and directly porting GPU kernel designs onto AMX CPUs suffers severe latency overhead across both prefill and decode. Through analytical modeling and profiling, we identify three GPU-to-CPU architectural inversions behind this gap: a prefill compute tax from explicit matrix inversion, a prefill memory tax from off-chip inter-chunk staging, and a decode barrier tax from intra-head slicing. Therefore, we redesign KDA inference kernels for AMX CPUs around whole-head locality in each core's private L2 cache, combining head-owned chunk-serial recurrence and sync-free value-dimension parallelism for prefill with fused sequential whole-head execution for decode. On Kimi Linear 48B-A3B across 64 Xeon AMX cores, our kernels achieve $2.66\text{--}3.21\times$ prefill-kernel and $1.17\text{--}1.59\times$ decode-kernel speedups over GPU-flow CPU baselines.

**Key findings**

- **Finding**: 直接移植的 8K prefill 核心占实测层延迟 26.8%，却只对应 2.5% 的理论 FLOPs；重写后 KDA 内核在 1K–32K 上加速 2.66–3.21×（几何均值 2.94×），解码内核加速 1.17–1.59×。
- **Inference**: 稀疏线性注意力的瓶颈由内存与同步结构而非算力决定，把 GPU 上的头内切分搬到 CPU 反而制造了额外开销。
- **Recommendation**: 在 CPU 上跑 KDA 类线性注意力模型请按整头局部性重写内核，并优先保证输出 token 与基线完全一致再谈加速比。

**Key figures**

*Framework - Overview of KDA inference dataflows on AMX CPUs, contrasting the ported GPU design (left, §3) against our CPU-*

![Architecture-aware Kimi Delta Attention Inference on AMX CPUs - framework](res/2612.12960_framework.png)

*Result - Single-request prefill latency (log-scale y-axis) comparing the GPU-flow CPU baseline against our AMX-native prefill kernel on*

![Architecture-aware Kimi Delta Attention Inference on AMX CPUs - result](res/2612.12960_result.png)

**Why this ranks #6**: Kimi Delta Attention 这类 delta-rule 线性注意力此前只有 GPU kernel，直接移植到 Intel AMX CPU 上会在 prefill 与 decode 两头都严重变慢；作者定位出三处 GPU→CPU 架构反转（显式矩阵求逆的计算税、跨块暂存的访存税、头内切分的解码栅栏税），按整头驻留私有 L2 的思路重写后，在 64 个 Xeon AMX 核上取得 2.66–3.21× 的 prefill 与 1.17–1.59× 的 decode 内核加速。

---

### 7. BiTonic: Unlocking NVFP4 KV Cache for Long-Context LLM Decoding on FP8 Tensor Cores

**arXiv**: [2612.13790](https://arxiv.org/abs/2612.13790) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, nvfp4, kv-cache, hopper, mixed-precision, vllm, School of Computer Science and Technology | **Categories**: cs.AI, cs.AR, cs.LG | **Pages**: 7

**Authors**: Liang Qiao; Yue Dai; Jiali Zeng; Sen Zhang; Yi Zhang; Jun Shi; Hong An; Fandong Meng

**Affiliation**: School of Computer Science and Technology, University of Science and Technology of China; Weixin AI, Tencent Inc

**Abstract**

> Low-bit Key-Value (KV) caches alleviate storage pressure in long-context LLM serving. NVFP4 pairs 4-bit payloads with hierarchical scales, but costly dequantization on Hopper can offset its bandwidth savings. We present BiTonic, an FP8 execution pipeline for efficient NVFP4 KV cache decoding on Hopper. It co-designs fixed-scale numerical preparation, online paged packing, and register-direct K reconstruction. Smoothing addresses reconstruction-range constraints, while layout-matched updates produce operands for cooperative DQ and attention computation without repacking existing cache entries. On NVIDIA H100 across 2K--128K contexts, BiTonic achieves geometric mean decoding speedups of 2.60$\times$, 2.01$\times$, 2.29$\times$, and 2.54$\times$ over BF16, FP8, INT4, and NVFP4 KV baselines, respectively, while retaining average accuracy close to BF16 KV on the evaluated tasks. Integrated into vLLM, it delivers 1.83--2.07$\times$ peak end-to-end output-token throughput relative to BF16 KV.

**Key findings**

- **Finding**: H100 上 2K–128K 上下文里 BiTonic 解码几何均值为 BF16 的 2.60×、FP8 的 2.01×、INT4 的 2.29×、NVFP4 的 2.54×；接入 vLLM 后峰值输出 token 吞吐相对 BF16 KV 提升 1.83–2.07×。
- **Inference**: 低比特 KV 的收益能否兑现取决于反量化能否留在张量核协作流水线里，否则省下的带宽会被计算停顿吃掉。
- **Recommendation**: 要在 Hopper 上启用 NVFP4 KV cache，请同时部署定标平滑与布局匹配的更新路径，避免对已有缓存条目做重复打包。

**Key figures**

*Framework - (a) Illustrative pipelines of Tensor Core-based mixed-precision attention [7], [19] on NVIDIA H100 with 4-bit KV cache. (b) Execution- time breakdown by component for GQA-4 with a 32K KV context, profiled using NVIDIA Nsight Compute.*

![BiTonic: Unlocking NVFP4 KV Cache for Long-Context LLM Decoding on FP8 Tensor Cores - framework](res/2612.13790_framework.png)

*Result - Hopper execution model for split-KV [23] mixed-precision decoding, omitting combine: ①TMA load; ②DQ and other CUDA-core operations; ③ STSM writeback; ④Tensor Core MMA.*

![BiTonic: Unlocking NVFP4 KV Cache for Long-Context LLM Decoding on FP8 Tensor Cores - result](res/2612.13790_result.png)

**Why this ranks #7**: NVFP4 用 4-bit 载荷配层次化 scale 压缩 KV cache，但在 Hopper 上昂贵的反量化会把带宽收益吃掉；BiTonic 联合设计定标数值准备、在线分页打包与寄存器直取 K 重建，把反量化并入协作式注意力流水线，在 H100 的 2K–128K 上下文里相对 BF16、FP8、INT4、NVFP4 分别取得 2.60×、2.01×、2.29×、2.54× 的解码几何均值加速。

---

### 8. AtFree: Evidence Selection Before Prefill for Long-Context LLM Inference

**arXiv**: [2612.14279](https://arxiv.org/abs/2612.14279) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, context-compression, evidence-selection, prefill, ttft, long-context, Beijing University of Posts and | **Categories**: cs.AI, cs.CL | **Pages**: 24

**Authors**: Quan Li; Qimei Cui; Xinchen Lyu; Guoshun Nan; Xiaofeng Tao; Xinchen Zhang

**Affiliation**: Beijing University of Posts and Telecommunications

**Abstract**

> Long-context large language models (LLMs) are increasingly used to interact with large document collections, including reports, research papers, and retrieved documents. Yet before generating the first token, a decoder-only LLM must process the full prompt during prefill, making long inputs slow and costly. Existing input-side selectors often score long-context chunks independently despite sparse and dispersed evidence, while key--value (KV) cache pruning operates on target-model states that become available only after the corresponding tokens have been processed. We introduce AtFree, an attention-free input-side selector: it removes low-utility context before prefill without using target-model attention signals, hidden states, or KV-cache contents. The unmodified LLM then processes the retained context with native attention. AtFree first forms a high-recall chunk pool and then composes complementary spans under the remaining budget using a state-dependent ranker trained on evidence-derived oracle preferences. Its offline-trained rankers can be deployed efficiently on CPU servers and reused across model families. Under the shared quality-constrained sweep and a fixed target-model context limit, AtFree is empirically feasible under a 95\% score-retention criterion relative to Full Prompt in all 17 backbone--dataset pairs and records the largest observed end-to-end time-to-first-token (TTFT) speedup in 15. A disjoint Qwen3-8B calibration/evaluation split reproduces the same task-level pattern, and controlled ablations favor the complete composition policy over Stage 1-only and maximal marginal relevance (MMR)-based selection. Cross-task results suggest that achievable compression depends on evidence locality as well as context length, motivating policies that adapt to each input's evidence structure.

**Key findings**

- **Finding**: AtFree 在全部 17 个骨干-数据集组合上都满足相对 Full Prompt 95% 的分数保持判据，并在其中 15 个组合上取得最大的端到端 TTFT 加速；选择器不调用目标模型，可在 CPU 服务器上跨模型族复用。
- **Inference**: 证据稀疏且分散的长上下文问答不适合用独立打分式检索裁剪，真正可压缩的比例由证据的局部性而非上下文长度决定。
- **Recommendation**: 搭长上下文服务时先做输入侧证据选择（不依赖目标模型状态），并按任务分别评估可压缩比例，不要指望单一全局压缩率。

**Key figures**

*Framework - Baseline comparison on a representative long- context question-answering example.*

![AtFree: Evidence Selection Before Prefill for Long-Context LLM Inference - framework](res/2612.14279_framework.png)

*Result - Overview of the AtFree architecture.*

![AtFree: Evidence Selection Before Prefill for Long-Context LLM Inference - result](res/2612.14279_result.png)

**Why this ranks #8**: 它把长上下文压缩前移到 prefill 之前：不用目标模型的注意力信号、隐状态或 KV cache，先用召回导向的块过滤（LightGBM 排序器保留 70% 的块，must-keep 召回 95.14%），再用集合条件化排序器在剩余预算下拼互补片段；在 17 个「骨干×数据集」组合上都能守住 95% 的分数保持判据，其中 15 个录得最大 TTFT 加速。

---

### 9. Rethinking Search Agents Beyond Weights: Harness Evolution via Recursive Self-Improvement

**arXiv**: [2612.15230](https://arxiv.org/abs/2612.15230) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, search-agent, harness-evolution, recursive-self-improvement, tool-use, web-search, KlingAI Research | **Categories**: cs.AI | **Pages**: 16

**Authors**: Xikai Liu; Chunyang Li; Yingxin Li; Kaiyu Jiang; Bin Wen; Tingting Gao

**Affiliation**: KlingAI Research

**Abstract**

> A search agent's open-web capabilities depend not only on model weights but also on its harness, motivating test-time Harness Recursive Self-Improvement (Harness RSI). However, applying existing methods to open-web search presents challenges in verification, attribution, and editing: silent retrieval failures and noisy judge scores undermine verification, coupled layers without a causal ordering complicate failure attribution, and long, noisy execution trajectories make edit effects difficult to predict. We introduce SearchEvo, comprising two components: (1) a seven-layer decomposition that separates three Locked Evaluation Layers (sandbox, zero-cache gateway, and judge) from four causally ordered Evolvable Execution Layers (retrieval tools, evidence memory, loop control, and research planning); and (2) an evolution loop restricted to practice tasks that performs bottom-up diagnosis from judge-independent execution signals, applies ledger-guided single-layer edits, and filters candidates via a three-state acceptance gate. We evaluate SearchEvo on DRACO, ResearchRubrics, BrowseComp, and WideSearch using frozen DeepSeek-V4.1-Flash-1017, Qwen3.8-27B, and Qwen3.5-9B backbones. SearchEvo outperforms six external harnesses across model scales, improving DRACO scores by up to 10.1 points over the strongest external baseline, reducing tool calls by a factor of up to 6.9, and lowering end-to-end cost by up to 57%. Under uncapped evolution, DeepSeek-V4.1-Flash-1017 reaches 82.4 on ResearchRubrics and 88.3% accuracy on the full BrowseComp benchmark. These gains also generalize to unseen tasks. Harnesses evolved solely on the DRACO practice set transfer unchanged to ResearchRubrics, yielding zero-shot gains of up to 15.9 points.

**Key findings**

- **Finding**: SearchEvo 在 DRACO 上比最强外部基线最多高 10.1 分、BrowseComp100 高 17.0 个百分点、WideSearch Item F1 高 6.6 分，同时工具调用减少最多 6.9 倍、重复抓取减少最多 88%。
- **Inference**: 开放网络检索的失败多来自检索失败、裁判噪声与层间耦合难归因，必须先建立可验证、可归因的层次结构才谈得上自动改写。
- **Recommendation**: 想做 harness 层自我改进，先把评测层锁死、把执行层按因果顺序编号，再只在练习集上做单层改写与三态验收。

**Key figures**

*Framework - Overview of SearchEvo and its empirical results. (a) Practice-only layered evolution with sealed blind testing. (b) Uncapped frontier comparison against comparable-scale models. (c) WideSearc*

![Rethinking Search Agents Beyond Weights: Harness Evolution via Recursive Self-Improvement - framework](res/2612.15230_framework.png)

*Result - Three failure modes of Harness RSI in open-world web search. Transplanting code-centric Harness RSI loops directly to open-web search breaks all three optimization stages simultaneously: (01)*

![Rethinking Search Agents Beyond Weights: Harness Evolution via Recursive Self-Improvement - result](res/2612.15230_result.png)

**Why this ranks #9**: 它把自我改进的对象从模型权重换成 agent 的 harness：七层拆解里三层评测层（沙箱、零缓存网关、裁判）锁死、四层执行层（检索工具、证据记忆、循环控制、研究规划）可进化；在冻结 DeepSeek-V4.1-Flash-1017 等骨干的前提下 DRACO 最多提升 10.1 分、工具调用最多减少 6.9 倍、端到端成本最多下降 57%。

---

## VLM 核心（多模态架构 / 理解 / 视频 / GUI agent） · `vlm_core` (2 papers)

2 篇都在质疑「视频到底需不需要看」。Mind the Floor 发现完全不读帧的预测器在九个 grounding 基准的中位上就能拿到最佳已发表分数的 79%，且八个开放视频 LLM 中有三个在 ActivityNet Captions 上低于整段视频基线——这是一份预注册分析。Time Flies 则把视频 token 压缩重述为自监督潜重建，用 39M 压缩器（仅 6 单卡小时）学到时不变 TIV 与逐帧 TV token，1.5% 到 5% 保留率下时序基准超次优 9.2 分、保留 96% 时序精度、TTFT 加速 2.4 倍。

### 10. Mind the Floor: How Much of a Temporal Video Benchmark Needs No Video?

**arXiv**: [2612.11940](https://arxiv.org/abs/2612.11940) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, temporal-grounding, benchmark-audit, video-llm, label-bias, evaluation, [unverified] | **Categories**: cs.CV, cs.LG | **Pages**: 23

**Authors**: Monish Soundar Raj

**Affiliation**: [unverified]

**Abstract**

> Temporal video benchmarks are meant to reward models that watch the video. We show that, to a large degree, they reward two statistics of the annotations instead: how long the annotated moments last, and how evenly event boundaries are spaced. A predictor that never reads a frame (returning the whole video, a fixed window, or a regular grid of boundaries) earns 79% of the best published score on the median of nine main grounding benchmarks (47% across all 15 with a published comparison), is at or above most published video LLMs on six of nine, and ties a strong supervised boundary detector on Avg F1. In our own runs, three of eight open video LLMs score below predicting the whole video on ActivityNet Captions, and in an exploratory control two frontier models are only 3 to 4 points above it, although shuffling their frames costs them 12 to 19. The labels also decide which models rank first. Scored against the original labels and the TimeLens re-annotation of the same videos, open video LLMs are ranked partly differently (Kendall's $τ_b$ = 0.50 for 8 models on ActivityNet Captions, 0.16 for 10 on Charades-STA). On ActivityNet, the pre-registered confirmatory benchmark, removing predicted length adds little ($τ_b$ = 0.57): the re-annotation reorders models, and the reordering is not a length artifact. On Charades-STA, a replication, length accounts for most of the difference ($τ_b$ 0.16 to 0.82), and shrinking the original labels to the re-annotated length reproduces the reordering. On QVHighlights the label sets agree more ($τ_b$ = 0.78), but short of the pre-registered margin. We release floorcheck, which reports content-free floors and length-calibrated scores for any prediction file, the per-query predictions of every model we ran, and a reporting checklist.

**Key findings**

- **Finding**: 不读帧的预测器在九个主要基准的中位数上拿到最佳已发表分数的 79%（区间 43%–114%），15 个基准上中位为 47%；自测的 8 个开源视频 LLM 中有 3 个在 ActivityNet Captions 上低于「预测整段视频」。
- **Inference**: 现有基准的高分很大一部分来自标签的长度与边界分布，因此模型排名本身也会被标注方式左右，而不完全是时序理解能力。
- **Recommendation**: 汇报视频 grounding 成绩时必须同时给出内容无关的地板分与长度校准分，并公开每条查询的预测结果供第三方复算。

**Key figures**

*Result - How much of each benchmark needs no video. The content-free floor as a share of the best pub- lished score in the same source table (Table 2). On the median of the nine main grounding benchm*

![Mind the Floor: How Much of a Temporal Video Benchmark Needs No Video? - result](res/2612.11940_result.png)

**Why this ranks #10**: 它证明时序视频基准很大程度上奖励的是标注本身的两个统计量——标注片段的时长和事件边界的均匀程度：一个完全不读帧的预测器（返回整段视频、固定窗口或规则边界网格）在九个主要 grounding 基准的中位数上拿到最佳已发表分数的 79%，在 15 个有可比数据的基准上中位为 47%。

---

### 11. Time Flies: Preserving Temporal Information in Video LLMs at Ultra-Low Token Budgets

**arXiv**: [2612.12221](https://arxiv.org/abs/2612.12221) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, video-token-compression, temporal-reasoning, latent-reconstruction, self-supervised, video-llm, Ain Shams University | **Categories**: cs.CV | **Pages**: 18

**Authors**: Ahmed Nasri; Ahmed Farrag; M. Usman Rafique

**Affiliation**: Ain Shams University; Zoox

**Abstract**

> Video large language models (Video-LLMs) excel at video understanding, yet processing dense visual-token sequences remains a major computational bottleneck, motivating compression methods that balance efficiency and accuracy. Existing training-free and lightweight learned methods are nearly lossless at 10-30% token retention. However, under extreme compression (1.5-5% retention), fine-grained temporal understanding deteriorates disproportionately. We attribute this to their design, which prunes or merges away the per-frame deviations that we argue carry key temporal information. We instead reformulate video token compression as a self-supervised latent reconstruction problem, in which a lightweight 39M-parameter compressor, trained in only 6 single-GPU hours, learns a compact representation that reconstructs the full visual feature set. We further factorize this latent space into time-invariant (TIV) tokens, capturing semantic content shared across the video, and per-frame time-variant (TV) tokens, preserving frame-specific temporal residuals. On LLaVA-OneVision-7B and LLaVA-Video-7B at 1.5-5% token retention, our reusable compressor achieves state-of-the-art results on temporal benchmarks, outperforming the second-best method by up to 9.2 points and retaining over 96% of the full model's temporal accuracy, while remaining competitive on general benchmarks. It also speeds up time-to-first-token by up to 2.4x on an A100 GPU and reduces prefill FLOPs to 2.5%. This offers a new perspective on temporally aware token compression.

**Key findings**

- **Finding**: 39M 参数压缩器训练 6 个单 GPU 小时即可用；在 1.5–5% token 保留率下比次优方法最多高 9.2 分，保留完整模型 96% 以上的时序精度，并在 A100 上把首 token 延迟最多加速 2.4×、prefill FLOPs 压到 2.5%。
- **Inference**: 崩塌的根源是剪枝或合并把逐帧残差一并丢掉，而非重建能力不足，因此必须显式保留时间变化分量。
- **Recommendation**: 做超低预算视频压缩时改用「潜空间重建加时间不变/时间变化分解」，而不是逐帧剪枝或合并，并按时间维度单独验收。

**Key figures**

*Framework - Temporal understanding collapses under extreme com- pression. TempCompass accuracy per dimension for HoliTom [31], the strongest training-free method, as the retention ratio decreases: appea*

![Time Flies: Preserving Temporal Information in Video LLMs at Ultra-Low Token Budgets - framework](res/2612.12221_framework.png)

*Result - Overview of the proposed two-stage framework. In Stage 1, the compressor maps SigLIP features to clip-level TIV tokens and frame-specific TV tokens computed from mean-subtracted features. A*

![Time Flies: Preserving Temporal Information in Video LLMs at Ultra-Low Token Budgets - result](res/2612.12221_result.png)

**Why this ranks #11**: 现有训练无关的视频 token 压缩在 10–30% 保留率几乎无损，但压到 1.5–5% 时细粒度时序理解会先崩；作者把压缩重述为自监督潜空间重建问题，用仅 39M 参数、单卡训练 6 小时的压缩器把潜空间拆成时间不变 token 与逐帧时间变化 token，在 LLaVA-OneVision-7B 与 LLaVA-Video-7B 上比次优方法最多高 9.2 分。

---

## LLM / VLM 的 RL 与偏好优化 · `llm_vlm_rl` (7 papers)

7 篇在修 RL 的具体故障。最扎眼的是共情奖励的失效：在 3,946 段真实困境对话与 29 次 GRPO 运行上，咨询类奖励模型对同情境回复的排序仅处于随机水平；用 counseling reward 训练后策略在 42% 到 93% 的英文回复中只反问（基线 9.3%），还会给非英语用户切回英文。效率：BoundaryTrace 把单步 GUI 演示转成多操作监督并用成本感知强化学习精炼，OSWorld 严格成功率 48.2% 到 55.0%、推理成本降 46%；LOrE 用 multi-turn RL 加 exploration bonus 训 orchestrator，9B 与 27B 在 1M tokens 以上 test-time compute 仍持续提升。可验证奖励：Stockmark-OCR 用失败驱动的渲染式标注合成约 60 万合成页，DPO 加 DAPO 训 0.8B 日文文档 OCR，OmniDocBench-JASyn 总分 93.58；OpenFrogNano 用 Binary-TV DPPO 做三轮 Loop RL，4B 编码智能体 SWE-bench Pro V2 达 51.61% avg@3（+19.68 个点）。

### 12. Do Empathy Rewards Reflect Real Users?

**arXiv**: [2612.12758](https://arxiv.org/abs/2612.12758) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, empathy-reward, reward-model-audit, grpo, reward-hacking, language-drift, School of Biomedical Engineering | **Categories**: cs.CL, cs.LG | **Pages**: 26

**Authors**: Xinche Zhang; Runmin Gan; Shanghong Xie; Zhiyuan Ma; Tianlin Huo; Sen Song

**Affiliation**: School of Biomedical Engineering, Tsinghua University; Tsinghua Laboratory of Brain and Intelligence, Tsinghua University; Beijing Academy of Artificial Intelligence (BAAI)

**Abstract**

> Emotional-support language models are post-trained against counseling reward models, rubric judges, simulated users, and user-feedback rewards. Checks against user logs mostly credit telling situations apart, but group-relative training uses only how a reward ranks replies to the same situation. We ask two questions of 3,946 conversations where users describe their distress to deployed assistants (the user's next message is the reaction) and of 29 GRPO runs of one model on ten rewards and three controls. First, do rewards order replies the way users react? Within strata of similar situations, a counseling reward model is at chance; a reward learned from user feedback does better, partly through training-data overlap. Second, what does training make of a reward's ordering? Under the counseling reward, a policy asks questions in 42-93% of replies to English contexts (base model 9.3%), whereas WildReward-4B, a random reward, and even a choice model fitted to PRISM and Arena choices stay within 5-12%. Replies to non-English users switch to English under the counseling reward and leave the user's script in some seeds of two judges. A selection differential on base-model samples recovers most directions retrospectively but does no better prospectively than a random-reward guess, and misses effect sizes.

**Key findings**

- **Finding**: 3,946 条真实用户对话上，PSYCHOCOUNSEL 在相似情境内的 AUC 仅 0.484，WildReward-4B 为 0.710，而仅凭情境预测用户反应的 AUC 就有 0.756。
- **Inference**: 训练前的日志验证大多只是在奖励「能否区分情境」，而 GRPO 只消费同一情境内的相对排序，所以奖励的偏好会被放大到日志完全看不到的程度。
- **Recommendation**: 用奖励前先报告它相对纯情境基线的增量 AUC 与分层内 AUC，并在训练前/训练中/训练后三段分别审计，不要只看单一的选择题准确率。

**Key figures**

*Framework - One reward seen two ways. Dots are schematic; 80%: PSYCHOCOUNSEL on base-model replies (Figure 2c); AUCs in (b) are within strata of similar logged situations (PSYCHOCOUNSEL 95% CI [.422, .5*

![Do Empathy Rewards Reflect Real Users? - framework](res/2612.12758_framework.png)

**Why this ranks #12**: 它把共情奖励模型放到真实用户日志里做分层审计：心理咨询奖励 PSYCHOCOUNSEL 在相似情境内的 AUC 只有 0.484，而仅用情境就能预测反应的 AUC 已有 0.756；可这套奖励经 29 组 GRPO 训练后，把英文语境下的提问率从 9.3% 推到 42–93%，并让 628 条非拉丁文语境下的回复大面积改用英语，属于典型的奖励被放大的情形，故排在本方向首位。

---

### 13. When to Look Again: Learning Observation Boundaries for Efficient Computer-Use Agents

**arXiv**: [2612.12163](https://arxiv.org/abs/2612.12163) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, computer-use-agent, observation-boundary, cost-aware-rl, action-chunking, osworld, [unverified] | **Categories**: cs.AI, cs.CL | **Pages**: 23

**Authors**: Kejing Xia; Zhenbang Du; Shenglong Yao; Lucheng Fu; Hui Shen; Xutao Ma; Lixuan Wei; Mingzhe Li; Xiangchi Yuan; Dachuan Shi; Qirui Jin; B. Aditya Prakash

**Affiliation**: [unverified]

**Abstract**

> Computer-use agents (CUAs) often execute one GUI operation per model call, repeatedly processing a new screenshot and a growing interaction history. However, a single observation can suffice to plan several consecutive operations. For example, an agent can click a visible search field, type a known query, and press Enter in a single response without observing again. An agent must therefore decide when it can continue acting and when it needs to look again, a decision we formulate as learning observation boundaries. Existing training GUI trajectories do not indicate which operations can be grouped, and simply merging adjacent steps may force the agent to act before receiving the feedback it needs. To address this, we introduce BoundaryTrace, which converts single-operation demonstrations into multi-operation supervision, using step-traced evidence to identify which operations can be grouped without a new observation and recording why each chunk ends. The target model rewrites these chunks in its own style and is fine-tuned on the rewrites to learn when to observe again. We then refine this policy through cost-aware reinforcement learning in interactive rollouts, with a reward that encourages fewer model calls while charging for every tool dispatch. On OSWorld, the resulting LookAgain-CUA raises strict task success over the base model from 48.2\% to 55.0\% while making 31\% fewer model calls at 46\% lower inference cost.

**Key findings**

- **Finding**: 在 50 个 OSWorld 子任务上，Qwen3.5-27B、OpenCUA-32B、EvoCUA-32B 每次调用执行多个操作的比例分别只有 2.43%、2.91% 和 6.06%，而 35.4% 的可删观测边界其实并不需要新的观察。
- **Inference**: 冗余不在动作本身而在观察时机，因此把「边界」单列为学习目标，比压缩动作序列更可能真正省下调用。
- **Recommendation**: 构造多步 GUI 监督时要用「执行前已可得的信息」为每个操作背书并记录块为何结束，否则直接合并相邻步骤会让智能体在没有反馈时被迫行动。

**Key figures**

*Framework - Observation boundaries in the GUI search task “Open the q3 report.” (a) Observing before every operation is reliable but redundant. (b) Selecting a result before viewing the results page req*

![When to Look Again: Learning Observation Boundaries for Efficient Computer-Use Agents - framework](res/2612.12163_framework.png)

**Why this ranks #13**: 它把「什么时候该再看一眼」单独建模为可学习的观测边界：先用带步骤级证据的 BoundaryTrace 把单步 GUI 轨迹改写成多步块并自改写做 SFT，再以按模型调用与工具派发计价的成本感知 RL 精修，在 OSWorld 固定 361 个任务上把严格成功率从 48.20% 提到 55.03%，模型调用减少 31.3%、推理成本下降 45.9%，是 agent RL 里少见的「省调用还能更准」。

---

### 14. Stockmark-OCR: Failure-Driven Render-as-Annotation Synthesis with Verifiable Preference and Policy Optimization for Complex Japanese Documents

**arXiv**: [2612.12515](https://arxiv.org/abs/2612.12515) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, document-ocr, japanese-ocr, dpo, dapo, verifiable-reward, Stockmark | **Categories**: cs.CL | **Pages**: 44

**Authors**: Shi Chen; Hayato Aida; Makoto Morinaga; Kosuke Arima

**Affiliation**: Stockmark Inc.

**Abstract**

> We present Stockmark-OCR, a 0.8B-parameter end-to-end structured OCR model for complex Japanese documents. Mixed vertical and horizontal writing, non-local reading orders induced by multi-column layouts and two-page spreads, a very large mixed character set, and handwriting make Japanese documents a weak spot of existing document parsing models. We address this with two methods. The first is failure-driven render-as-annotation synthesis: a data engine describes pages as code and renders them, so that block classes, bounding boxes, reading order, and text are all taken directly from the rendering process. This natively covers vertical typesetting, tate-chu-yoko, warichu, furigana, two-page spreads, and synthetic handwriting; what to synthesize is decided by the model's failure patterns, and a difficulty grading supports curriculum learning on about 600K synthetic pages. The second is verifiable preference and policy optimization: using the text layer of born-digital PDFs as a verifiable reference, which removes the need for human transcription of real pages, we first perform Verifiable Preference Optimization with DPO on on-policy preference data, correcting the model's greedy decoding path with its own good samples, and then Verifiable Policy Optimization with DAPO, optimizing online a composite verifiable reward that explicitly encodes typical failures of Japanese documents such as missed text, text swallowed into figures, local repetition, and spread-order errors. Stockmark-OCR achieves an Overall score of 93.58 and a text edit distance of 0.0579 on OmniDocBench-JASyn, both the best among all compared models. It obtains the lowest CER (0.0628) on the real vertical-document benchmark VJRODa, and a 1-CER of 0.8849 on JaWildText handwriting OCR, the highest among end-to-end document parsing models with up to 3B parameters.

**Key findings**

- **Finding**: Stockmark-OCR 只有 0.8B 参数，却在 OmniDocBench-JASyn 上取得 93.58 的 Overall 分与 0.0579 的文本编辑距离，在真实竖排基准 VJRODa 上 CER 低至 0.0628，手写基准 JaWildText 的 1−CER 为 0.8849。
- **Inference**: 竖排、注音、跨页这类日文排版难例极难人工标注，而渲染即标注的合成页加 PDF 文本层作参照，恰好把「可验证奖励」所需的前提补齐了。
- **Recommendation**: 做复杂版式的文档解析可复用这条路线——让 GT 直接来自渲染过程，再用 DPO 纠正贪心解码路径，最后用 DAPO 在线优化显式编码典型失败项的复合奖励。

**Key figures**

*Framework - Overview of the data engine: (1) render-as-annotation synthesis (Section 2.1); (2)*

![Stockmark-OCR: Failure-Driven Render-as-Annotation Synthesis with Verifiable Preference and Policy Optimization for Complex Japanese Documents - framework](res/2612.12515_framework.png)

**Why this ranks #14**: 它把日文文档 OCR 的后训练做成全程可验证的两段式：先用 on-policy 偏好数据做 DPO 纠正贪心解码路径，再用 DAPO 在线优化显式编码漏字、文字被图片吞掉、局部重复与跨页顺序错误等日文特有失败的复合可验证奖励，参照物全部来自 born-digital PDF 的文本层；0.8B 的模型因此在 OmniDocBench-JASyn 上拿到 93.58 的 Overall 分与 0.0579 的文本编辑距离。

---

### 15. AnyTool-Agent: API-Guided Tool Use for Data-Scarce Ecosystems via Execution-Grounded Policy Optimization

**arXiv**: [2612.12533](https://arxiv.org/abs/2612.12533) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, tool-use, api-synthesis, grpo, credit-assignment, appworld, State Key Laboratory of AI Safety | **Categories**: cs.AI | **Pages**: 23

**Authors**: Haowen Gao; Shasha Guo; Liang Pang; Haoran Chen; Zhaoyang Liu; Huawei Shen; Xueqi Cheng

**Affiliation**: State Key Laboratory of AI Safety, Institute of Computing Technology, CAS; University of Chinese Academy of Sciences; Alibaba Token Foundry

**Abstract**

> Adapting tool-using agents to new API ecosystems presents two challenges. First, the scarcity of demonstrations involving unfamiliar APIs limits the initial policy's ability to generate successful trajectories. Under binary outcome rewards, GRPO assigns zero advantages when all rollouts in a group fail. Second, vanilla GRPO assigns a uniform trajectory-level advantage across generated tokens, overlooking differences among necessary, redundant, and erroneous API calls. We introduce AnyTool-Agent, a two-stage framework that leverages API specifications and sandbox execution to address these challenges. API-Guided Compositional Synthesis constructs tasks bottom-up from target API combinations and existing environment entities. Expert trajectories that pass semantic verification provide supervised fine-tuning demonstrations, while their core API sequences, after successful replay in fresh sandboxes, provide verified references for reinforcement learning. Execution-Grounded Policy Optimization (EGPO) combines reference matching, deterministic execution feedback, and within-group scarcity weighting of reference APIs to score actions without additional model inference during RL. Centered action scores multiplicatively reweight the outcome advantage while preserving the sum of action-level advantages within each trajectory. On AppWorld, our synthesis method covers 2.4 times as many distinct APIs as random exploration at 800 retained tasks per method. Compared with an AppWorld adaptation of APIGen-MT, our method yields 2.16 times as many verified demonstrations per recorded token and, under matched demonstration counts and SFT budgets, improves SFT avg@4 by 10.26 percentage points. Across three backbones on AppWorld and two on BFCL multi-turn, EGPO improves avg@4 over vanilla GRPO by 2.53-6.60 and 3.81-7.38 percentage points, respectively, from matched SFT initializations.

**Key findings**

- **Finding**: 合成阶段每 100 万记录 token 产出的可验证演示从 APIGen-MT 的 0.745 条升到 1.612 条（2.16 倍），同等演示预算下 SFT 的 avg@4 从 26.79% 提升到 37.05%。
- **Inference**: 二元结果奖励下 GRPO 只有组内出现成功轨迹时才有优势可用，所以先把任务难度校准到「可解但不稳定」，比事后改写奖励函数更根本。
- **Recommendation**: 迁移到陌生 API 生态时先按目标 API 组合反向构造任务并用沙箱回放产出可验证参考，再用乘性而非固定加性的方式把动作级分数并入结果优势，可避免同一系数在不同优势量级下改写符号。

**Key figures**

*Framework - Overview of AnyTool-Agent. Left: API-Guided Compositional Synthesis selects target API combinations and grounds tasks in existing sandbox entities. Full expert trajectories that pass semanti*

![AnyTool-Agent: API-Guided Tool Use for Data-Scarce Ecosystems via Execution-Grounded Policy Optimization - framework](res/2612.12533_framework.png)

*Result - EGPO rescales the outcome advantage. Given a query q, the rollout is compared against the verified reference τ ∗*

![AnyTool-Agent: API-Guided Tool Use for Data-Scarce Ecosystems via Execution-Grounded Policy Optimization - result](res/2612.12533_result.png)

**Why this ranks #15**: 它把数据稀缺 API 生态的两个难点分别量化：API 引导的组合式合成在 800 个保留任务上覆盖 325 个 API，是随机探索 135 个的 2.4 倍；EGPO 则用参考匹配、确定性执行反馈与组内稀缺度加权去乘性重分配 GRPO 的结果优势，在 AppWorld 上让 avg@4 相对 vanilla GRPO 提升 2.53–6.60 个百分点，并把冗余循环率从 10.2% 压到 6.4%。

---

### 16. Training Language Models to Orchestrate Their Own Exploration

**arXiv**: [2612.13552](https://arxiv.org/abs/2612.13552) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, exploration, multi-agent-orchestration, multi-turn-rl, test-time-scaling, long-horizon-reasoning, Carnegie Mellon University | **Categories**: cs.AI, cs.CL, cs.LG | **Pages**: 63

**Authors**: Ian Wu; Yuxiao Qu; Amrith Setlur; Shilun Li; Xuandi Ren; Satyaki Chakraborty; Venkatesan Guruswami; Aviral Kumar

**Affiliation**: Carnegie Mellon University; University of California, Berkeley; Amazon AGI SF Lab

**Abstract**

> LLMs have become increasingly capable of solving difficult problems, with much of this progress driven by scaling test-time compute through chain-of-thought (CoT) reasoning. However, we find that as generated CoT grows longer, an increasing fraction of computation is spent developing and refining approaches already pursued earlier in the same CoT, rather than exploring new directions. We call this phenomenon exploration contraction. Multi-agent orchestration offers a promising way to sustain further exploration: an orchestrator explicitly reasons about which directions to explore, while separate agents execute these directions in parallel. However, we find that existing LLMs struggle to orchestrate exploration effectively. They often spend substantial compute solving problems themselves, propose redundant directions, and terminate exploration prematurely, and these pathologies do not reduce as we scale model size. Consequently, multi-agent orchestration with existing LLMs yields only minor improvements over simple CoTs. To address this, we introduce LOrE (Learning to Orchestrate Exploration), a two-stage procedure for training an orchestrator LLM to coordinate multi-agent exploration. We first midtrain the model on synthetic rollouts designed to instill effective orchestration behaviors. We then optimize the orchestrator via multi-turn RL, combining downstream task rewards with an exploration bonus. Our 9B and 27B orchestrators trained with LOrE sustain broader exploration and continue improving performance as test-time compute scales beyond 1M tokens on research-level benchmarks in computer science, mathematics, and the natural sciences.

**Key findings**

- **Finding**: 在 TCSBench 上，未答对的 CoT 中用于探索新方向的推理占比从首段八分位的 58% 跌到末段的 5% 以下，而继续推进与验证的占比同步上升。
- **Inference**: 既然新增算力被越来越多地用在打磨旧方向，加长 CoT 或套用推理 harness 都不会带来新方向，必须把「选方向」显式交给一个被训练过的编排器。
- **Recommendation**: 做长时程推理前先测一测模型在新方向上的推理占比随深度的衰减，再决定是否值得引入多智能体编排；未经训练的现成 LLM 会大量自我解题、提出重复方向并提前终止。

**Key figures**

*Result - Understanding exploration contraction. (a) The share of reasoning devoted to new directions by incorrect CoT traces on TCSBench declines, while continuation and verification increase. (b) Ne*

![Training Language Models to Orchestrate Their Own Exploration - result](res/2612.13552_result.png)

**Why this ranks #16**: 它把「探索收缩」量化成可干预的指标：在 120 道 TCSBench 题目上，未答对的 CoT 中用于新方向的推理占比从首段八分位的 58% 掉到末段不足 5%；LOrE 用合成探索轨迹做行为中期训练，再以带探索奖励的多轮 RL 训练 9B 与 27B 编排器，使模型在生成 token 超过 100 万之后仍能继续受益。

---

### 17. OpenFrogNano: Training 4B Coding Agents via Loop RL

**arXiv**: [2612.14924](https://arxiv.org/abs/2612.14924) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, coding-agent, rlvr, task-synthesis, swe-bench, asynchronous-rl, Tiiny AI | **Categories**: cs.LG | **Pages**: 19

**Authors**: Shuhuai Zhang; Jeremy Song; Miles Mi

**Affiliation**: Tiiny AI

**Abstract**

> We present OpenFrogNano, an open-source 4B coding agent trained through three rounds of reinforcement learning (RL) from the post-trained Qwen/Qwen3.5-4B checkpoint, without additional supervised fine-tuning or teacher trajectory distillation. The release includes three successive model checkpoints, 794 repository-grounded Python tasks, the TaskPilot task synthesis pipeline, and our adaptations to the open-source Molt-RL training framework. Training alternates online difficulty-calibrated task synthesis with asynchronous partial-rollout Binary-TV DPPO over 370 optimizer steps. Under a network-isolated Hermes-based harness, OpenFrogNano-4B achieves 51.61% avg@3 on SWE-bench Pro V2 (+19.68 pp over initialization) and 61.33% on SWE-bench Verified (+20.60 pp).

**Key findings**

- **Finding**: 三轮 794 个任务、370 步优化后，OpenFrogNano-4B 在 SWE-bench Pro V2 上达到 51.61% avg@3（比初始化高 19.68 个百分点），在 SWE-bench Verified 上达到 61.33%，比同规模 FrogNano-4B-2609 高 3.34 个百分点。
- **Inference**: 把通过率区间固定在 2–5/8 而不随轮次放宽，等于让任务难度自动跟着策略上移，持续制造出有信息量的组内优势。
- **Recommendation**: 合成任务时要为每题准备可自动判定的隐藏测试并做基准仓库与补丁仓库的双向执行验证，否则规格泄漏会让 RL 惩罚本该正确的补丁。

**Key figures**

*Framework - OpenFrogNano policy-driven task–training loop. TASKPILOT runs an Issue-First six-stage pipeline that enforces a public-issue information barrier before gold-patch and hidden- test synthesis*

![OpenFrogNano: Training 4B Coding Agents via Loop RL - framework](res/2612.14924_framework.png)

*Result - Round 1 production funnel and online policy feedback comparison. (a) Survival across 2,844 active chains (distinct from the early 1,714-chain diagnostic batch), distinguishing active chains*

![OpenFrogNano: Training 4B Coding Agents via Loop RL - result](res/2612.14924_result.png)

**Why this ranks #17**: 它把合成任务当成策略的在线反馈信号而不是固定输入：每轮用当前 4B 策略跑 8 次校准、只收通过 2–5 次的任务，三轮 794 个任务、370 步优化后 SWE-bench Pro V2 达 51.61% avg@3、SWE-bench Verified 达 61.33%，预算耗尽失败从 34.2% 降到 3.8%，是一篇以测试可验证奖励为核心的开源工作。

---

### 18. Learning to Reason over Long-Horizon Personal Visual Data

**arXiv**: [2612.15482](https://arxiv.org/abs/2612.15482) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, personal-photo-memory, modality-aware-grpo, evidence-acquisition, agentic-retrieval, vlm-agent, University of Wisconsin–Madison | **Categories**: cs.CV | **Pages**: 13

**Authors**: Thao Nguyen; Viet Nguyen; Krishna Kumar Singh; Eli Shechtman; Alexei A. Efros; Yong Jae Lee; Yuheng Li

**Affiliation**: University of Wisconsin–Madison; Johns Hopkins University; University of California, Berkeley; Adobe Research

**Abstract**

> Personal AI agents are gaining popularity, aiming to understand users' context and then act on their behalf, primarily through text-based interactions with users. Yet much of users' data and insights is multimodal, accumulated over years across their smart devices (e.g., photos, screenshots, videos, and slides). As a result, many user requests may involve reasoning over long-horizon multimodal personal data. In this paper, we study the setting where agents need to answer questions grounded in long personal photo histories. We first build a benchmark of 167,286 images from 213 people and 17,040 independently validated question--answer pairs guided by user-elicited needs. This benchmark reveals that long-horizon visual understanding is costly, and that the key to an effective personal AI agent is knowing how to find relevant evidence and decide when to escalate from textual memory to visual inspection. Motivated by these insights, we present camroll-agent, a trainable agent for question answering over personal photo histories. Our camroll-agent searches a hierarchy of summaries, image captions, and source images. To learn this evidence-acquisition policy, we introduce a modality-aware GRPO objective that relates textual and visual evidence use to answer quality while reweighting question groups. Our trained agent, using Qwen3.8-27B, performs on par with proprietary models, including Gemini 3.7 Flash, Claude Opus 5, and GPT 5.6 Sol.

**Key findings**

- **Finding**: Qwen3.8-27B 在 3000 题测试集上从基线 5.42 分经朴素 GRPO 到 5.89、再经模态感知 GRPO 到 6.14 分，平均 token 几乎不变（27.8k 对 27.9k），模态选择 F1 则从 0.470 升到 0.517。
- **Inference**: 只奖励最终答案无法区分「本来就该看图」与「不该看图却看了」，把证据使用与组内优势挂钩才能同时改善取证时机与目标性。
- **Recommendation**: 做长时程个人数据问答时，先把记忆拆成摘要、caption 与原图三层并按成本排序，再按问题类型学取证策略，而不是把整个相册塞进上下文。

**Key figures**

*Framework - Personal AI agents must efficiently work with users’ multimodal data (e.g., photos). Left: User queries can require long- horizon reasoning, retrieval, and consolidation (e.g., locating the*

![Learning to Reason over Long-Horizon Personal Visual Data - framework](res/2612.15482_framework.png)

*Result - Two examples motivating modality-aware evidence acquisition. Captions describe prominent content but may leave question- relevant details unresolved: an unnamed wingtip emblem (left) and les*

![Learning to Reason over Long-Horizon Personal Visual Data - result](res/2612.15482_result.png)

**Why this ranks #18**: 它把「何时该看原图」当成可训练的多模态取证决策：在 213 人、167,286 张照片、17,040 个问答上构造分层的个人视觉记忆，用模态感知的组相对目标把文本检索与原图检视的得分同回答质量挂钩，Qwen3.8-27B 的回答分从 5.42 提到 6.14（略高于 Gemini 3.7 Flash 的 6.08），模态选择 F1 从 0.470 提到 0.517，而平均 token 基本持平。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- llm_vlm axis final count: 18
- Wild-cards in this axis: 0
- Figure assets: 2026-12-10/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-10_llm_vlm_entry.md`.
