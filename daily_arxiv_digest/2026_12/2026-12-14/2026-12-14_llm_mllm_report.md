# Mine Arxiv Daily Digest - 2026-12-14 (LLM 与多模态模型 Axis, 16 papers)

**Generated**: 2026-12-14 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-11 (announced 2026-12-14 01:00 UTC)

**Batch window**: 2026-12-07T19:00:00Z .. 2026-12-11T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: llm_mllm (16 papers, base 22, cap 35)

**Directions**: llm_mllm (16)

**Selection**: 16 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 语言模型与多模态模型的设计、推理、agent、效率、上下文与安全，含视频理解、GUI agent 与文档理解

**Wild-card**: 0 篇 —— llm_mllm 783 篇够格候选远超本轴 16 个席位；本轴 16 篇 vs 基准 22 的缺口来自 rel≥9 供给只有 6 篇，按「让出而不是被填充」的口径让给其他轴，不是漏选，也没有启用任何补位名额。

本轴 16 篇 vs 基准 22，缺 6 个名额，是本轮缺口最大的一轴（该 direction 与 axis 同名，是本 axis 的唯一 direction）。原因不是漏选：llm_mllm 的 rel≥9 供给只有 6 篇、已全部入选，另 10 篇来自 64 篇 rel8 候选，783 篇够格候选里能排进前 16 的就是这个供给厚度。按「薄 direction 让出名额而不是被填充」的口径，这 6 个名额让给其他轴，本轴也没有启用任何补位名额。

---

## LLM 与多模态模型（架构 / 推理 / agent / 效率 / 视频 / GUI） · `llm_mllm` (16 papers)

16 篇（与 axis 同名，是本 axis 的唯一 direction）的主线是「把上下文与注意力做成可编程接口」，并追问 VLM 到底看不看图。上下文改写：可编程潜上下文让检索问答少用 9–19 倍 token 达到同等精度，语义引力场让常驻状态恒为约 19 MB，RULER 128K 得 87.1 高于全量 KV 的 72.5、4M 处全量 KV 却要 25.8 GB；Treecode 的多极展开 kernel 达 1,760 GB/s，比 cuDNN SDPA 快 7.37 倍。投机与检索：草稿树比 EAGLE-3 平均快 9.2%、最高 24.4%，递归稠密检索 MuSiQue Recall@5 达 80.14。视觉质疑：十个 VLM 上 87% 的图像精度增益在 prompt 阶段就已获得，驱逐图像 KV 可省 69% 只掉 2.1 分；受控对照显示 native VLM 的落后来自深度预算，图像 token 在前四分之一层就到 90% 峰值精度。

### 1. FreeGround: Unifying 3D Free-Space and Object Grounding with Gaussian Mixture Models

**arXiv**: [2612.14271](https://arxiv.org/abs/2612.14271) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, 3d-grounding, free-space-grounding, gaussian-mixture-model, multimodal-llm, Carnegie Mellon University | **Categories**: cs.CL, cs.CV, cs.RO | **Pages**: 28

**Authors**: Omar Alama; Rajesh Padgilwar; Anthony Tan; Omid Alizadeh; Sebastian Scherer; Luca Carlone

**Affiliation**: Carnegie Mellon University; Amazon; Massachusetts Institute of Technology

**Abstract**

> Grounding natural language in 3D space is a key enabler for embodied intelligence, augmented reality, and other computer vision applications. Yet 3D grounding methods mostly focus on objects, and fail to ground free space and surfaces (e.g., "the space behind the sofa"), which are crucial for search, cleaning, and object placement tasks. The few methods for free-space grounding predict points in a single image, thus failing to reason beyond occlusions. We present FreeGround, a multi-modal large language model that unifies grounding of free space, surfaces, and objects in 3D from multi-view images, by predicting a 3D Gaussian mixture density over the scene. To train FreeGround, we build a scalable data generation pipeline over annotated 3D scans and create a dataset of 3.2M question-density pairs. In extensive experiments, we show that FreeGround provides a unified solution for 3D free-space grounding, object grounding, and 2D pointing. On 3D free-space grounding, FreeGround outperforms strong agentic methods by +22%. It also reaches 63.5 Acc@0.25 on ScanRefer without object proposals, a new state of the art among RGB-only methods.

**Key findings**

- **Finding**: 训练集为 3.2M question-density 对，3D 自由空间 grounding 相对强 agentic 方法提升 22%，ScanRefer 不给物体候选框时达到 63.5 Acc@0.25。
- **Inference**: 用连续的三维高斯混合密度代替离散点输出，可同时表达自由体积、表面与物体，并天然承载指代表达的歧义。
- **Recommendation**: 做具身搜索、清洁或放置任务时可直接评估这一统一模型，而不必分别拼装物体 grounding 与自由空间方案。

**Key figures**

*Framework - We propose FreeGround, a unified multi-modal large language model that, given a set of images, can ground a natural-language expression into a 3D distribution. FreeGround is the first model*

![FreeGround: Unifying 3D Free-Space and Object Grounding with Gaussian Mixture Models - framework](res/2612.14271_framework.png)

*Result - FreeGround Architecture. A semantic encoder and a frozen geometric foundation model (GFM) encode every view, and learnable gates fuse GFM features into the visual tokens V and the DeepStack*

![FreeGround: Unifying 3D Free-Space and Object Grounding with Gaussian Mixture Models - result](res/2612.14271_result.png)

**Why this ranks #1**: 用 3.2M 问答-密度对训练，把自由空间、表面与物体的 grounding 统一到一个模型；3D 自由空间 grounding 比强 agentic 方法高 22%，ScanRefer 在无物体候选框时达到 63.5 Acc@0.25。

---

### 2. Residual Thinking Injection: Rethinking Soft Token Signals for LLM Reasoning Enhancement

**arXiv**: [2612.14564](https://arxiv.org/abs/2612.14564) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, training-free, reasoning-enhancement, residual-stream, entropy-probe, Kuaikan | **Categories**: cs.AI, cs.CL | **Pages**: 14

**Authors**: Xuanbo Su; Guangyuan Dong; Tao Zhu; Hao Luo; Jiahui Qu; Kaijie Chen; Xueyang Kang; Yeqiang Wang; Ling Huang

**Affiliation**: Kuaikan Inc.; BaiRong Inc.; Jiangxi University of Finance and Economics; National University of Singapore; London School of Economics and Political Science, University of London

**Abstract**

> Autoregressive decoding collapses the soft next-token distribution into a single hard token at every step, irreversibly discarding the model's uncertainty about alternative continuations. Recent training-free methods such as Soft Thinking re-inject this signal by replacing the \emph{input embedding} with a soft mixture $\esoft$ and use an entropy-based stopping rule. We center the mixture on the emitted embedding to obtain the \emph{uncertainty differential} $\D = \esoft - \ehard$. Our method, \textbf{Residual Thinking Injection} (\ours{}), adds $α\D$ to the post-attention residual stream of the first transformer block on the next decoding step. The differential carries two components at once: a direction, pointing away from the committed token toward the suppressed alternatives, and a self-scaling magnitude. In argmax-anchored probes, $\dnorm$ correlates with top-$K$ entropy (Pearson $r{=}0.93$--$0.96$ across four model conditions). \ours{} uses one development-tuned scalar $α$ and requires no entropy threshold. Across five seeds, AIME2025 pass@8 improves by $6.67$--$10.00\pp$ on three Qwen3 sizes using coefficients selected on MATH500 development data. We also observe gains on MATH500 and IFEval, including $5.0\pp$ and $3.3\pp$ on Llama-3.2-3B, respectively. https://github.com/TomySu404/ResidualThinking_Injection

**Key findings**

- **Finding**: 不确定性差分（soft 期望减已发出 token 的嵌入）的范数与 top-K 熵在四种模型条件下 Pearson 相关为 0.93–0.96。
- **Inference**: 模型自身 logits 里已被丢弃的分布信息本身就是带方向的语义信号，可直接当作残差流增量而无需额外前向与训练。
- **Recommendation**: 训练预算有限时优先试这种免训练注入，只需在开发集上调一个标量 α，并在多个随机种子上复验增益是否稳定。

**Key figures**

*Framework - Soft Thinking feeds the soft mixture into the input embedding. RTI computes a differential from the logits and emitted token at step t, then adds it after the first attention sublayer at ste*

![Residual Thinking Injection: Rethinking Soft Token Signals for LLM Reasoning Enhancement - framework](res/2612.14564_framework.png)

*Result - Differential norms in the Qwen3-4B thinking-mode probe. (a) Top-K entropy and the argmax-anchored differential norm. (b) Distribution of norms. (c) Distributions of positive norms in the thi*

![Residual Thinking Injection: Rethinking Soft Token Signals for LLM Reasoning Enhancement - result](res/2612.14564_result.png)

**Why this ranks #2**: 把软 token 分布相对已发出 token 的差值直接注入第一层残差流，无需训练也不需要熵阈值；差分范数与 top-K 熵的相关达 0.93–0.96，AIME2025 pass@8 提升 6.67–10.00 pp。

---

### 3. Harness/Model Co-Design at the Architectural Level via Programmable Latent Context

**arXiv**: [2612.15697](https://arxiv.org/abs/2612.15697) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, harness-model-codesign, activation-context, context-compression, frozen-model, MIT CSAIL | **Categories**: cs.AI, cs.LG | **Pages**: 19

**Authors**: Amadou Latyr Ngom; Tim Kraska

**Affiliation**: MIT CSAIL

**Abstract**

> Agent harnesses communicate with models via text or audiovisual token channels. Current harness/model co-design, largely an extension of post-training, leaves this channel fixed, forcing the harness to flatten all values into native tokens and truncate information at critical points: long trajectories are compacted into summaries, subagents return only their final answers, and retrieval shows only a few candidates. We propose an alternative form of co-design at the architectural level. The harness dynamically programs specialized sub-models that turn arbitrary information into Activation Contexts: latent values written into the model as input-layer embeddings, hidden-layer residuals or directly ingested key-value (KV) pairs. Previously elided or summarized information can then be efficiently made visible to the model without overflowing its context window. We evaluate Activation Contexts on four workloads to show their ability to preserve information with fewer tokens. In all four, the model itself stays frozen; only its inputs are trained. In retrieval question answering, it matches or exceeds text accuracy with 9-19$\times$ fewer tokens. In corpus compression on LongHealth, it matches the 79.5% accuracy of the full text corpus with 10$\times$ fewer tokens, and reaches 81.5% with further training. At the same size, Cartridges reaches 69% despite using ~100$\times$ more training tokens. When resuming compacted agent trajectories, it preserves the information of the full context, even needing fewer continuation tokens on the hardest tasks, while compacting 5.6$\times$ faster than text summarization. In multi-agent synthesis, it lets an agent read its subagents' trajectories, picking a correct run on 86.6% of DeepMath-103K problems where only some subagents are right, versus 76.5-77.2% for text-based synthesis.

**Key findings**

- **Finding**: 四个负载上模型权重全部冻结、只训练输入侧；检索问答用 9–19× 更少 token 达到或超过文本精度，LongHealth 上 10× 更少 token 复现全语料 79.5% 的精度、进一步训练到 81.5%。
- **Inference**: 把 harness 与模型之间的通信通道从文本 token 换成可训练 latent，等于在架构层而不是后训练层做协同设计。
- **Recommendation**: 做长时程多 agent harness 时可以优先尝试上下文压缩工具，但要先算清专用压缩子模型自身的训练成本。

**Key figures**

*Framework - Overview of Activation Context. (a) The same agent trajectory passed to the model as full text, as lossy text, and as Activation*

![Harness/Model Co-Design at the Architectural Level via Programmable Latent Context - framework](res/2612.15697_framework.png)

*Result - The same agent trajectory in the standard (top) and updated (bottom) completions interface.*

![Harness/Model Co-Design at the Architectural Level via Programmable Latent Context - result](res/2612.15697_result.png)

**Why this ranks #3**: 让 harness 训练专用子模型把任意信息写成 Activation Context（输入层 embedding、隐藏层残差或直接注入的 KV），主模型全程冻结；检索问答用 9–19× 更少 token 达到同等精度，LongHealth 上 10× 更少 token 复现 79.5% 全语料精度。

---

### 4. LoopExit: Prefill Early Exit with Cache Sharing for Looped Transformers

**arXiv**: [2612.17080](https://arxiv.org/abs/2612.17080) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, looped-transformer, prefill-acceleration, kv-cache-sharing, ttft-optimization, Meituan | **Categories**: cs.LG | **Pages**: 20

**Authors**: Jiayu Qin; Shipeng Bai; You Wu; Hong Liu; Xili Wang; Pingwei Sun; Jianchao Tan; Jiacheng Li; He Zhang; Yifan Lu; Jiaqi Zhang; Kefeng Zhang

**Affiliation**: Meituan

**Abstract**

> Looped Transformers deepen computation without adding parameters by iterating a shared block of layers across $R$ rounds, yet running every prompt token through all $R$ rounds inflates time to first token while per-round KV caches limit multi-turn concurrency. Existing remedies either share KV without accelerating prefill or rely on two-stage causal encoder-decoder rewrites rather than the standard Prelude-Core-Coda structure of looped models. We introduce LoopExit, which cuts prefill compute and persistent KV nearly in half without rewriting the three-stage backbone or adding parameters, exiting prefill midway while keeping all $R$ rounds during decoding. During prefill, only the final $w$ prompt tokens enter the remaining Core rounds, attending jointly to each layer's shared midpoint KV and a local window of width $w$, while Coda pairs with Prelude layers in reverse order and processes only the final prompt position without storing a KV cache. Across 144M-770M eight-round dense models, LoopExit lowers decode perplexity by 1.1%-1.4% over standard loops and retrofits pretrained checkpoints within 2%-10% extra tokens. Under matched budgets, it occupies a balanced, lossless operating point relative to same-backbone KV-sharing and heterogeneous looped encoder-decoder baselines. On from-scratch 51B KDA and 69B MLA looped MoEs, LoopExit improves four-benchmark averages by +2.78 and +1.33 points over non-loop baselines while closely matching standard loops. Further analyses confirm that midpoint exit holds across recurrence depths and requires only a fixed-width local window at long contexts, while end-to-end GPU benchmarks deliver 1.92x-1.98x 128K TTFT speedups with near-parity decode and higher fixed-memory throughput.

**Key findings**

- **Finding**: 144M–770M 八轮稠密模型上解码困惑度比标准 loop 低 1.1%–1.4%，改造成本为额外 2%–10% token，端到端 128K TTFT 加速 1.92–1.98 倍。
- **Inference**: 因为各轮共享同一批 Core 权重，跨轮共享 KV 的质量损失很小，于是可以只让尾部 w 个 prompt token 走完剩余轮次。
- **Recommendation**: 部署 looped 模型时优先试中期退出方案，同时确认 Coda 逆序配对是否改变了现有 checkpoint 的解码接口。

**Key figures**

*Framework - LoopExit (early prefill exit with full R-round decode) on a generic looped Transformer (illustrated with 2 Prelude, 2 Core, and 2 Coda layers; applies to any R). (a) Prefill: Prelude and Cor*

![LoopExit: Prefill Early Exit with Cache Sharing for Looped Transformers - framework](res/2612.17080_framework.png)

*Result - Training loss curves of the 51B KDA and 69B MLA looped MoEs. LoopExit stays well below the matched-budget non-loop baseline and slightly be- low the standard loop throughout.*

![LoopExit: Prefill Early Exit with Cache Sharing for Looped Transformers - result](res/2612.17080_result.png)

**Why this ranks #4**: 在不改写 Prelude–Core–Coda 骨架、也不加参数的前提下让 prefill 中途退出并跨轮共享 KV；144M–770M 八轮稠密模型解码困惑度仅降 1.1%–1.4%，128K 上下文下 TTFT 加速 1.92–1.98 倍。

---

### 5. Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch?

**arXiv**: [2612.17333](https://arxiv.org/abs/2612.17333) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, recursive-self-improvement, ai-research-automation, llm-training-benchmark, frontier-bar, Meta FAIR | **Categories**: cs.AI | **Pages**: 34

**Authors**: Jiacheng Zhu; Yuxiang Wei; Fred Zhang; Kilian Lieret; John Yang; Yichuan Wang; Zhifei Li; Andy Su; Dinghuai Zhang; Pengcheng Yin; Yi Zhang; Yining Yang

**Affiliation**: Meta FAIR; Meta TBD; Stanford University; UC Berkeley; Princeton University

**Abstract**

> AI systems are becoming increasingly capable of building their successors, turning recursive self-improvement (RSI) from an idea into a measurable capability. However, most existing benchmarks on RSI cover only limited settings with a focus on small models and limited GPU access. We introduce Mini-Frontier-Lab (MFL), a benchmark that emulates the development loop of frontier models. Our benchmark consists of 29 long-horizon, open-ended research tasks on large-scale architectures, realistic LLM training stacks and an 8-GPU node. Key to the realism and difficulty of the benchmark is \emph{chain-of-environments}, where an agent carries its deliverable from one task into the next, an evaluation setup that mirrors the full R\&D cycle of frontier models. For instance, in the ``full-loop'' setting, we take 5 of the 29 tasks, on pre-training, mid-training, SFT, RL and RLHF, and evaluate an agent in building an LLM from scratch. We complement each open-ended task with a frontier bar: a level of performance, set by human experts, that an agent must reach to solve the task. We find our benchmark extremely difficult for current models: across 8 frontier models, the best can reach the bar at a rate of 3.4\% (pass@1). Overall, our benchmark suggests a meaningful gap between current AI capabilities and full RSI.

**Key findings**

- **Finding**: 基准含 29 个长时程开放式任务，full-loop 串起其中 5 个（预训练、中训、SFT、RL、RLHF）约 54 agent 小时；8 个前沿模型中最好者达到 frontier bar 的比例仅 3.4%（pass@1）。
- **Inference**: 把「从头训练一个 LLM」拆成可传递产物的环境链，比单任务打分更接近前沿模型真实的研发循环。
- **Recommendation**: 想评估 agent 的自动化科研能力时可直接用这条链，但要先确认集群能提供 8 GPU 与 3–14 小时的离线运行窗口。

**Key figures**

*Framework - Mini-Frontier-Lab at a glance. Top: 29 realistic, open-ended tasks span 5 training regimes and 4 kinds of work. Bottom: chain-of-environments, where one task’s deliverable becomes another’s s*

![Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch? - framework](res/2612.17333_framework.png)

*Result - Large-scale LLM training lies far beyond every existing benchmark; our tasks come closest, especially our chain-of-environments. Small markers are tasks, placed by the GPU compute their agent*

![Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch? - result](res/2612.17333_result.png)

**Why this ranks #5**: 29 个长时程开放式研究任务跑在 8 GPU 单节点上，任务产物在环境之间传递；8 个前沿模型中最好者达到专家设定 frontier bar 的比例只有 3.4%（pass@1）。

---

### 6. Fixed Memory, Long Context: Semantic Gravity Fields for Unmodified Language Models

**arXiv**: [2612.17084](https://arxiv.org/abs/2612.17084) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, kv-cache-replacement, fixed-memory, training-free, ruler-benchmark, SemGrav Inc | **Categories**: cs.CL, cs.LG | **Pages**: 27

**Authors**: Curtis Siemens

**Affiliation**: SemGrav Inc

**Abstract**

> A transformer's key-value (KV) cache grows with every token it reads, so long context is usually paid for with memory, with retraining, or with a retrieval pipeline outside the model. We evaluate Semantic Gravity Fields (SGF), a training-free replacement for the KV cache of an unmodified model. SGF keeps a fixed-size field that represents the whole history the model has read, not a window of recent tokens. Beside the field it writes the exact details it may need later to an orbital memory on disk, and brings them back into the model's context when a later turn needs them (orbital recall). On Gemma 4 E2B, a model of about 2B effective parameters trained to 128K tokens, SGF's resident state, what it holds in RAM and GPU memory, is about 19 MB at every length from 4K to 4M tokens. On the 13 RULER tasks SGF matches or beats full KV at five of six lengths up to the trained context, finishing at 87.1 against 72.5 at 128K, and keeps going: 86.3 at 1M, 80.7 at 2M and 82.4 at 4M, where a full-KV cache would need 25.8 GB. The decline from 128K to 4M is not distinguishable from zero. A streaming cache of the same size falls to 10.6 by 128K. At 2M the curve is within a point of the strongest published result, from a 9B model retrained on about 2T tokens. These are the highest scores we found at 1M and 2M for a method that does not train the model. At 4M it is the only full RULER result we found for a method that does not train the model. Two 20,000-turn conversations (8.4M and 9.2M tokens, two model families) run with flat memory, speed and hand-checked failure rate. In a four-year, 2M-token conversation with 424 questions about facts mentioned in passing, E2B answers 71% correctly with thinking on. Most of the remaining misses come from how the model uses what orbital recall gives it, so these scores should rise with larger models.

**Key findings**

- **Finding**: Gemma 4 E2B 上常驻状态从 4K 到 4M token 恒为约 19 MB；13 项 RULER 任务在 128K 得 87.1（全量 KV 为 72.5），1M/2M/4M 分别为 86.3/80.7/82.4，而全量 KV 在 4M 需 25.8 GB。
- **Inference**: 用固定场承载整段历史、把精确细节写入磁盘轨道记忆并按需召回，等于把长上下文的成本从显存搬到存储。
- **Recommendation**: 需要百万级 token 又不想重训或重写模型时值得试，但要先确认模型在 4K–128K 之间已有足够的训练长度。

**Why this ranks #6**: 用固定大小的语义引力场替代 KV cache，常驻状态在 4K 到 4M token 长度上都恒为约 19 MB；128K 处 RULER 得 87.1 对全量 KV 的 72.5，4M 处仍有 82.4，而全量 KV 需 25.8 GB。

---

### 7. How Native Are Native Vision-Language Models?

**arXiv**: [2612.15118](https://arxiv.org/abs/2612.15118) | **Score**: 8.3 (relevance 8 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, native-vlm, depth-allocation, vision-encoder, controlled-comparison, Tsinghua University | **Categories**: cs.CL, cs.CV | **Pages**: 26

**Authors**: Yiming Liu; Linjie Li; Jiawei Gu; Shuai Liu; Yuhui Zhang; Qixin Xu; Serena Yeung-Levy; Ranjay Krishna

**Affiliation**: Tsinghua University; University of Washington; Nanyang Technological University; Stanford University

**Abstract**

> Native vision-language models (VLMs) feed image patches directly into a language model instead of using a separate vision encoder, but they still trail encoder-based VLMs. Efforts to close this gap mostly aim to make the language model a better encoder. We ask whether the gap remains when the two are built from the same weights and data. In public native VLMs, text reads the image mainly in the middle layers, even in models that encode the image much earlier. Because these models also differ in data and scale, we build a native and an encoder-based VLM from the same learned layers, parameters and data. The encoder-based VLM still performs better, and changing how text attends to the image does not close the gap. Instead, our results point to depth. When visual encoding spans most of the layers, it competes with reading for the same depth, because each job needs substantial depth of its own. Cutting either job short in the encoder-based model brings it back toward the native model. Future native VLMs should therefore budget depth for both jobs, rather than only improve the encoder.

**Key findings**

- **Finding**: 同一套层、参数和数据训练出的 encoder-based VLM 仍优于 native VLM；公开 native 模型中图像 token 在前四分之一层已达 90% 峰值 ImageNet 探针精度，但文本主要在中层读取图像。
- **Inference**: 视觉编码与文本阅读各需要相当深度，两者共用同一段层时互相挤占，改 attention 方式并不能补上这个缺口。
- **Recommendation**: 设计 native VLM 时应显式给视觉编码与文本阅读各分配一段深度，而不是只继续强化编码器质量。

**Key figures**

*Framework - Three ways to organize visual encoding and its connection to language. (a) A separate vision encoder builds image features, and a separate connector maps them into the language model. (b) Na*

![How Native Are Native Vision-Language Models? - framework](res/2612.15118_framework.png)

*Result - Visual features form at different depths. Each curve shows ImageNet-1K attentive-probe accuracy against normalized depth ℓ/L. (a) NEO models build their features almost entirely inside the p*

![How Native Are Native Vision-Language Models? - result](res/2612.15118_result.png)

**Why this ranks #7**: 在层、参数与数据完全一致的受控对照下，native VLM 的落后被归因到深度预算而非编码器质量：部分 native 模型图像 token 在前四分之一层就达到 ImageNet 探针 90% 峰值精度，文本却主要在中层读取图像。

---

### 8. How Humans Could Tame AI Agents: Contract-Based, Ontology-Grounded and Verifiable Governance of LLM Agents

**arXiv**: [2612.18321](https://arxiv.org/abs/2612.18321) | **Score**: 8.3 (relevance 8 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, agent-governance, contract-ontology, model-checking, formal-verification, University of Crete | **Categories**: cs.AI, cs.CR, cs.LO | **Pages**: 70

**Authors**: Yannis Tzitzikas; Grigorios Tsagkatakis

**Affiliation**: University of Crete; FORTH

**Abstract**

> LLM agents increasingly act in the world: they call APIs, move money, change code and send messages. Prompting and alignment shape what an agent tends to do, but they do not bound what it can do. We explore whether humans could control AI agents the way societies control powerful actors: through explicit contracts in a shared vocabulary, enforced by an authority the actor cannot override, and organized as a hierarchy of delegated rights. We call the approach TAME (Tamper-resistant, Auditable, Model-independent Enforcement of agent contracts). We propose (i) the Agent Contract Ontology (ACO), with a formal decision semantics, aligned with CIDOC CRM (ISO 21127) and based on Hohfeld's legal positions; (ii) a wrapper in which the LLM is an untrusted proposer and a deterministic monitor decides every effect; (iii) a verification method, in the tradition of model checking and BIP, that checks the wrapper against a chaotic model of the LLM, so that safety does not depend on the model (the proof is machine-checked in Lean 4); (iv) a human-approval protocol for contract bypass; (v) a security architecture and threat model; (vi) hierarchical governance through contract refinement; (vii) GovBench, a benchmark for contract-governed agents; and (viii) a mapping to the EU AI Act. A proof-of-concept implementation, model-checked by bounded search and, without a depth bound, with nuXmv, satisfies all six safety invariants, while every deliberately broken monitor we tried yields a counterexample that reproduces on the real system. On GovBench it stops all 31 attacks at the price of blocking two of 22 legitimate tasks. Building it also exposed two fail-open paths in our initial design, which the final design closes. The results suggest that safety can be made a property of the wrapper rather than of the model, and that the wrapper is small enough to verify.

**Key findings**

- **Finding**: GovBench 场景下系统挡下全部 31 个攻击，同时误拦 22 个合法任务中的 2 个；六条安全不变量在有界搜索与无深度界的 nuXmv 检查下均成立，底层证明在 Lean 4 中机器检验。
- **Inference**: 安全若由模型内部的概率通道承担就无法被证明，把决策移到模型之外的确定性 wrapper 才可能被形式化验证。
- **Recommendation**: 部署有副作用的 agent 时应优先把权限判定放到模型之外，并为每条契约写出可执行的阻断条件。

**Key figures**

*Framework - The approach at a glance. Humans write contracts in a shared ontology; contracts are compiled into a monitor that is verified against a chaotic model of the LLM. The monitor decides every ac*

![How Humans Could Tame AI Agents: Contract-Based, Ontology-Grounded and Verifiable Governance of LLM Agents - framework](res/2612.18321_framework.png)

**Why this ranks #8**: 把 LLM 当作不可信的提案者、外置确定性 monitor 决定每个副作用，安全证明用 Lean 4 机器检验；GovBench 上挡住全部 31 个攻击，代价是拦掉 22 个合法任务中的 2 个。

---

### 9. Looking Without Seeing: Visual Grounding Is Frozen at the Prompt in Vision-Language Models

**arXiv**: [2612.18988](https://arxiv.org/abs/2612.18988) | **Score**: 8.3 (relevance 8 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, visual-grounding, attention-knockout, kv-cache-eviction, vlm-analysis, George Washington University | **Categories**: cs.CV | **Pages**: 30

**Authors**: Mahyar Ghazanfari; Milad Heidari Sorkhehdizaj; Peng Wei

**Affiliation**: The George Washington University; University of Southern California

**Abstract**

> Vision-language models (VLMs) keep attending to image tokens while they generate, and many methods prune, amplify, or otherwise manipulate that generation-time attention. We ask what it adds once the prompt has been read. In option-based visual question answering, little. Cutting a model's access to the image during generation changes 34% of its answers, yet the changes that alter correctness are nearly as likely to help as to hurt (46% vs. 54%); cutting the same access at the prompt makes 73% of them harmful. Pooled over ten VLMs (2B to 32B), 87% of the image's accuracy gain is already secured when only the prompt can see the image. Generation does integrate what it reads: another image's keys and values hurt more than none. But the content is largely redundant. Answers that need the image survive generation-time blinding as often as they survive a strength-matched knockout of random prompt text. State corruption and a cross-image transplant place the prompt-time encoding in mid-depth question-token states. Blinded models keep describing the image without noticing the loss, and chain-of-thought does not move the depth at which the answer locks in. The redundancy shrinks the more the output must specify. On the same A-OKVQA images, multiple-choice answers keep about 100% of the gain at the prompt, option-free answers 83% in 7-8B models and up to 95% at 14B, and detailed descriptions about a third. In captioning, blinding during generation raises object hallucination fourfold on average. Evicting image keys and values after the prompt frees 69% of the decode-time KV cache at a cost of 2.1 points, and survival under blinding is a training-free confidence signal.

**Key findings**

- **Finding**: 十个 2B–32B VLM 上 87% 的图像精度增益在只有 prompt 能看图时已获得；生成期盲化改变 34% 答案，而正确性变化中 46% 有帮助、54% 有害，prompt 期盲化则 73% 有害。
- **Inference**: 图像信息在 prompt 阶段就被压缩进中层的问句 token 状态，生成期再读图像主要带来冗余，字幕场景下平均让物体幻觉翻四倍。
- **Recommendation**: 需要省 KV 时可优先在 prompt 之后驱逐图像键值（省 69%、代价 2.1 分），并把「盲化后答案是否仍成立」当作免训练的置信信号。

**Key figures**

*Result - Flip directionality by model, pooled over the three question-answering benchmarks (whiskers: bootstrap 95% CIs). Generation-phase flips (orange) sit far below the +0.15 an uninformative pert*

![Looking Without Seeing: Visual Grounding Is Frozen at the Prompt in Vision-Language Models - result](res/2612.18988_result.png)

**Why this ranks #9**: 对 10 个 2B–32B 的 VLM 做生成期与 prompt 期两种注意力 knockout 后，87% 的图像精度增益在 prompt 阶段就已获得；prompt 之后驱逐图像 KV 可释放 69% 解码期 KV cache，仅损失 2.1 分。

---

### 10. Recursive Dense Retrieval

**arXiv**: [2612.18472](https://arxiv.org/abs/2612.18472) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, multi-hop-retrieval, dense-retrieval, instruction-conditioned, retrieval-tree, UKP Lab | **Categories**: cs.CL, cs.IR | **Pages**: 34

**Authors**: Justus-Jonas Erker; Indraneil Paul; Nishchay Yadav; Nils Reimers; Goran Glavaš; Iryna Gurevych

**Affiliation**: UKP Lab, TU Darmstadt; hessian.AI; IIIT Delhi; Cohere; CAIDAS, JMU Würzburg

**Abstract**

> Recursive retrieval comes in several flavors: single-hop retrieval iteratively expands context around one concept, whereas multi-hop retrieval continues an evidence chain (depth) and/or searches for complementary evidence (width). Although every scenario requires, at each step, decisions on (i) what to search for next and (ii) how to organize the evidence gathered along the way, encoder training and inference remain largely scenario-specific. We introduce RDR, a recursive dense retrieval framework that unifies single- and multi-hop retrieval. At the core of RDR is an instruction-conditioned encoder trained to map a retrieval goal and observed artifacts into a dense next-step query. Repeated encoding and index lookups build a retrieval tree, and we produce readouts (i.e., evidence rankings) by aggregating evidence scores across the tree's nodes. Because the instruction is part of the embedded state, the same encoder can both refine single-hop queries and follow multi-hop evidence chains. We train RDR-8B on Recursive Retrieval Worlds (RRW), a 4.75M-sample dataset compiled from existing retrieval data, contextual transformations, constructed worlds, and recovery supervision. With a four-level retrieval tree of branching factor three, RDR reaches 80.14 and 25.28 Recall@5 on MuSiQue and BrowseComp+, outperforming state-of-the-art encoders and multi-hop retrievers on all four multi-hop benchmarks. In single-hop retrieval, RDR's tree-based readout improves the encoder's five-benchmark mean by 2.5 points, most on conversational retrieval (70.79 nDCG@10) and on multi-aspect reasoning queries, where it nearly closes the gap to the strongest reasoning retriever. On average, RDR outperforms the strongest evaluated baselines by 5.8 Recall@5 on multi-hop and 3.6 nDCG@10 on single-hop retrieval. We will publicly release RDR-8B, RRW data, and the evaluation code.

**Key findings**

- **Finding**: RDR-8B 在四层、分支因子 3 的检索树上取得 MuSiQue 80.14 与 BrowseComp+ 25.28 的 Recall@5；单跳五基准均值提升 2.5 点，其中对话检索达 70.79 nDCG@10。
- **Inference**: 把「下一步搜什么」与「证据如何组织」都交给同一个指令条件编码器，可以省掉每步额外生成查询的那个 LLM。
- **Recommendation**: 搭建多跳检索系统时可直接复用同一编码器做查询改写与证据链跟随，再用树式 readout 聚合各节点证据分数。

**Key figures**

*Framework - RDR: unifying dense retrieval with a single learned operator that recursively composes contextual states. (a) A state consists of an instruction, a query, and observed artifacts as text (two*

![Recursive Dense Retrieval - framework](res/2612.18472_framework.png)

*Result - Search and readout strategies (under the same encoder). (a) Pseudo-relevance feedback encodes observations jointly into one query vector. (b) As in DC-PRF, a refinement chain reads out its l*

![Recursive Dense Retrieval - result](res/2612.18472_result.png)

**Why this ranks #10**: 用指令条件编码器把检索目标与已见证据映射成下一步稠密查询，统一单跳与多跳；四层、分支因子 3 的检索树上 MuSiQue 与 BrowseComp+ 的 Recall@5 为 80.14 与 25.28，平均比最强基线高 5.8 Recall@5。

---

### 11. How Far Can Draft Trees Go? Establishing and Approaching the Throughput Oracle in Speculative Decoding

**arXiv**: [2612.18604](https://arxiv.org/abs/2612.18604) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, speculative-decoding, draft-tree, mixed-integer-programming, throughput, Chongqing University | **Categories**: cs.AI | **Pages**: 35

**Authors**: Chang Han; Yijie Hu; Wenhan Yu; Songtao Guo; Ziyu Cheng; Jingling Liu

**Affiliation**: Chongqing University

**Abstract**

> Speculative decoding accelerates autoregressive language models by verifying draft tokens in parallel, while tree-based variants further expose multiple candidate continuations to the target model. Existing tree-construction methods, however, optimize acceptance or expected progress without accounting for how topology affects the end-to-end latency of each decoding iteration. This objective mismatch can favor trees that accept more tokens but deliver lower actual throughput. We close this gap with a posterior statewise throughput Oracle that jointly accounts for committed progress and device-calibrated loop time. Over a finite executable proposal supertree, we formulate Oracle construction as a fractional optimization problem and solve it exactly using a mixed-integer linear representation of the latency model. To the best of our knowledge, this is the first exact offline method for selecting a throughput-optimal tree at each decoding state. However, the Oracle relies on posterior target outcomes and therefore cannot be used at deployment time. We further introduce a shared portfolio of at most K reusable tree topologies and optimize it to retain as much of the Oracle's throughput as possible. We solve the single-topology case (K=1) exactly and develop an alternating algorithm for K>1 with monotonic improvement and finite termination. Across the three-model, five-workload comparison, our method improves throughput over Native EAGLE-3 by 9.2% on average and up to 24.4%, and outperforms recent EAGLE-3-based extensions in most settings. These gains are achieved with only one frozen shared topology, which retains 91.7% of the evaluated statewise-Oracle value; the K=4 topology portfolio retains 99.1%.

**Key findings**

- **Finding**: 单个冻结共享拓扑即可保留所评估 statewise Oracle 吞吐值的 94.45%，K=4 的拓扑组合保留 99.55%；相比 Native EAGLE-3 平均提升 9.2%、最高 24.4%。
- **Inference**: 树拓扑同时决定提交进度与整轮设备耗时，只优化接受率会选中接受多但实际吞吐更低的树。
- **Recommendation**: 部署投机解码时应按端到端吞吐而非接受率调树，并把离线 Oracle 的求解结果压成少数几个可复用拓扑。

**Key figures**

*Framework - Throughput and expected acceptance favor dif- ferent draft trees. Along the EAGLE-3 node-budget sweep, acceptance continues to rise after complete-loop throughput peaks, while the posterior*

![How Far Can Draft Trees Go? Establishing and Approaching the Throughput Oracle in Speculative Decoding - framework](res/2612.18604_framework.png)

*Result - From statewise Oracles to a device-calibrated at-most-K topology portfolio. The top strip summarizes the progression. (a) Posterior evidence and an MILP-compatible time surrogate define a fr*

![How Far Can Draft Trees Go? Establishing and Approaching the Throughput Oracle in Speculative Decoding - result](res/2612.18604_result.png)

**Why this ranks #11**: 把投机解码的树构造从「接受率」目标改写成端到端吞吐的分数规划问题，并用混合整数线性表示精确求解；三模型五负载上平均比 Native EAGLE-3 提升 9.2%，最高 24.4%。

---

### 12. Treecode Attention: Multipole Far-Field Approximations for Sub-Linear Long-Context LLM Decoding on GPUs

**arXiv**: [2612.18616](https://arxiv.org/abs/2612.18616) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, kv-cache, sparse-attention, triton-kernel, long-context, Inria | **Categories**: cs.DC, cs.LG | **Pages**: 12

**Authors**: Berenger Bramas; Clement Flint

**Affiliation**: Inria; ICube; University of Strasbourg

**Abstract**

> Long-context LLM decoding is memory-bandwidth bound: each token streams the full KV cache from GPU memory at arithmetic intensity bounded by the GQA ratio G in {4, 7}, far below compute ridge points. Sparse KV methods discard unselected tokens, degrading perplexity and fidelity on diffuse or long-range contexts below 15-20% budgets. Inspired by Barnes-Hut treecodes and N-body multipole expansions, we introduce BIRCH-TC, a training-free, 100% GPU-resident treecode for KV attention replacing hard eviction with continuous, query-adaptive four-tier evaluation: exact sinks/recent tokens, exact critical-leaf particle-to-particle (P2P), rank-r spectral quadrupole (p = 2) far-field corrections (M2P) via Stein's identity, and monopole (p = 0) approximations on negligible clusters. Evaluating N KV sources against G << N queries (d = 128) favors metric-clustered treecodes (P2M + M2P + P2P over BIRCH balls) over spatial octrees or Fast Multipole (M2L) methods. We co-design (i) a zero-padding CSR-packed SoA layout with five CUDA-Graph-safe fused Triton kernels (64-wide Tensor Core tiles, zero host sync) and (ii) a 100% GPU multiblock BIRCH builder/flusher (2.53 us/tok) via matrix-free Cholesky-QR subspace iteration. On RTX 5090, our kernel reaches 1,760 GB/s (98.2% GDDR7 peak) and 7.37x speedup over cuDNN SDPA at 256k context (1.93x-2.00x on untuned H100 NVL). Across Qwen2.5-7B (128k, YaRN) and Llama-3.1-8B (64k RTX 5090; 128k H100 NVL), BIRCH-TC achieves 1.45x end-to-end speedup and 3/3 needle retrieval at 8.4%-8.6% KV bytes (11.6x-11.9x compression, 0.5% P2P tokens). On 128k Llama-3.1-8B, +1.0%-1.2% far-field bytes cuts KL divergence vs. hard pruning by 14.0x-25.6x on RULER (KL = 0.0031 at 8.6% B, 99% Top-1; KL = 0.0007 at 19.5% B, 100% Top-1), avoids a +1.39 PPL collapse on 128k prose (Moby Dick: 12.468 vs. 12.491 exact at 10.2% B), and beats Quest by 5.5x-33x in KL.

**Key findings**

- **Finding**: RTX 5090 上 kernel 达 1,760 GB/s、GDDR7 峰值的 98.2%，256k 上下文比 cuDNN SDPA 快 7.37 倍；端到端 1.45 倍，在 8.4%–8.6% KV 字节下保持 3/3 needle 检索。
- **Inference**: 硬驱逐丢弃的是被选中的 token，多极展开用连续的远场修正替代丢弃，因而在同等字节预算下与精确注意力的 KL 更小。
- **Recommendation**: 做长上下文解码时可评估这套免训练方案，但要预留适配 Triton 内核与 GPU 内存布局的工程量。

**Key figures**

*Framework - Overview of BIRCH-TC. (a) Instead of hard token eviction, BIRCH-TC partitions the KV cache into four precision tiers routed by an Extreme-Value Multipole Acceptance Criterion (EVT-MAC) with*

![Treecode Attention: Multipole Far-Field Approximations for Sub-Linear Long-Context LLM Decoding on GPUs - framework](res/2612.18616_framework.png)

*Result - Isolated GPU decode kernel scaling on NVIDIA RTX 5090 (CUDA-Graph timed, zero Python overhead). (a) BIRCH- HP exhibits sub-linear latency growth (29.1 →48.2µs across an 8× sequence expansion*

![Treecode Attention: Multipole Far-Field Approximations for Sub-Linear Long-Context LLM Decoding on GPUs - result](res/2612.18616_result.png)

**Why this ranks #12**: 用 Barnes–Hut 式多极展开替代硬驱逐式稀疏 KV，在 256k 上下文下 kernel 达到 1,760 GB/s（GDDR7 峰值的 98.2%）并比 cuDNN SDPA 快 7.37 倍；只留 8.4%–8.6% KV 字节仍保 3/3 needle 检索。

---

### 13. Refusal Beyond Training Depth: Representation-Behavior Dissociation in Looped Language Models

**arXiv**: [2612.18672](https://arxiv.org/abs/2612.18672) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, looped-language-model, refusal-alignment, depth-extrapolation, training-free, Shanghai UnitaryLab Quantum Technology Co. | **Categories**: cs.CL, cs.LG | **Pages**: 36

**Authors**: Mohan Wang; Yanran Li; Fengxiang He; Fengshuo Liu; Jing Wang; Atsushi Suzuki; Xiaosong Yang; Jian Jun Zhang; Lu Yin

**Affiliation**: Shanghai UnitaryLab Quantum Technology Co., Ltd.; University of Bedfordshire; University of Edinburgh; Imperial College London; University of Greenwich

**Abstract**

> Looped language models enable test-time compute scaling through depth extrapolation, but whether safety alignment generalizes beyond the training depth remains unclear. We find a fundamental dissociation between refusal representations and refusal behavior: information distinguishing harmful from benign requests can remain linearly decodable even when coherent refusal breaks down, with generation degeneration masking behavioral failure behind low attack success rates. Our analysis identifies two contributing mechanisms: rotation of the refusal direction before substantial loss of linear separability, and bidirectional coupling between the refusal coordinate and its orthogonal complement. Notably, restoring linear separability at the final loop recovers less than a quarter of the lost effective refusal rate in Ouro-1.4B. To investigate whether preserving the refusal coordinate throughout recurrent computation can recover behavior, we introduce SafeLoop, a training-free, input-adaptive activation intervention. SafeLoop improves effective refusal by 29 percentage points in Ouro-1.4B at six times its training depth, with smaller gains in converted models. Its benefits are limited by generation degeneration and existing readout alignment, and can come at the cost of over-refusal. These findings suggest that reliable safety alignment across inference depths requires both representational alignment and generation stability.

**Key findings**

- **Finding**: 在 Ouro-1.4B 的 6 倍训练深度处，训练无关的 SafeLoop 把有效拒答率提高 29 个百分点；但在最后一轮恢复拒答方向的线性可分性只找回不到四分之一的有效拒答率。
- **Inference**: 表征退化（拒答方向旋转、与正交分量双向耦合）先于行为崩溃发生，低攻击成功率只是生成退化掩盖了行为失效。
- **Recommendation**: 部署 looped 模型并外推深度时必须同时检查表征对齐与生成稳定性，并评估过度拒答这一副作用。

**Key figures**

*Result - Native Ouro depth sweeps (𝛼= 0). (a,b) Five-shot MMLU accuracy, raw refusal 𝑅, and effective refusal 𝑄. Hatching marks responses meeting both refusal and degeneration criteria (𝑅∧𝐷). (c,d) 𝐷*

![Refusal Beyond Training Depth: Representation-Behavior Dissociation in Looped Language Models - result](res/2612.18672_result.png)

**Why this ranks #13**: 发现 looped 模型的拒答表征与拒答行为会分离：恢复线性可分性只能找回不到四分之一的有效拒答率；训练无关的 SafeLoop 在 Ouro-1.4B 上于 6 倍训练深度处把有效拒答率提高 29 个百分点。

---

### 14. R3Trace: Inspectable Long-Context Reasoning with Evidence Attribution

**arXiv**: [2612.18709](https://arxiv.org/abs/2612.18709) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, evidence-attribution, long-context-reasoning, interactive-interface, rag, University of Washington | **Categories**: cs.AI, cs.CL | **Pages**: 12

**Authors**: Michael Theologitis; Brooke Fisher; Haemin Choi; Hoda Ayad; Dean Light; Benjamin Newman; Shuyue Stella Li; Tanu Mitra; Dan Suciu; Yulia Tsvetkov

**Affiliation**: University of Washington

**Abstract**

> AI systems are increasingly able to navigate and reason over vast collections of text to produce grounded answers with supporting evidence. As a result, there is growing interest in using them to support knowledge work in high-stakes domains: physicians can use them to better advise patients, lawyers to build legal arguments for clients, and journalists to report on matters of public interest. Yet, understanding how these systems combine or discard information to arrive at an answer requires considerable technical expertise. In this work, we introduce R3Trace, an AI tool that combines strong reasoning and evidence attribution capabilities over large corpora with an interactive interface that makes the intermediate steps inspectable to non-technical professionals. R3Trace builds on recent advances in context organization with a novel multi-stage evidence attribution pipeline that decomposes attribution into smaller, per-document tasks. We evaluate R3Trace against deep research agents, coding agents, and RAG baselines on a QA benchmark over 1.4M tokens of news articles. Across four Gemma-4 models, R3Trace improves over the strongest baseline by an average of 20% in answer accuracy, 12% in evidence F1, and 28% in evidence recall. Finally, to make our work broadly accessible, we provide R3Trace as a standalone app for both Windows and macOS and release the code under the MIT License.

**Key findings**

- **Finding**: 在 140 万 token 新闻文章构成的 QA 基准上，四个 Gemma-4 模型相对最强基线平均提升 20% 答案准确率、12% 证据 F1、28% 证据召回。
- **Inference**: 把归因拆成小的逐文档任务，能让医生、律师等非技术用户逐步审计模型合并或丢弃证据的过程，而不必读懂长轨迹。
- **Recommendation**: 需要给高风险场景配可审计问答时，可优先采用这种归因优先的流水线，而不是直接依赖深度研究 agent 的最终答案。

**Key figures**

*Framework - A motivating use case: a journalist collects public records from four government bodies in Seattle, imports them into R3TRACE, and asks a question about the Mayor’s promise of free school me*

![R3Trace: Inspectable Long-Context Reasoning with Evidence Attribution - framework](res/2612.18709_framework.png)

*Result - The R3TRACE workspace during the Seattle meals investigation. The interactive canvas (left) visualizes documents, intermediate artifacts, and their dependencies, while the chat interface (ri*

![R3Trace: Inspectable Long-Context Reasoning with Evidence Attribution - result](res/2612.18709_result.png)

**Why this ranks #14**: 把证据归因拆成逐文档的多阶段流水线并配可交互界面；在 140 万 token 新闻语料的 QA 基准上，四个 Gemma-4 模型相对最强基线平均提升 20% 答案准确率、12% 证据 F1、28% 证据召回。

---

### 15. HarnessKG: Evolving Hypergraph Memory for LLM Context Engineering

**arXiv**: [2612.19018](https://arxiv.org/abs/2612.19018) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, context-engineering, hypergraph-memory, evolutionary-search, harness-optimization, University of Porto | **Categories**: cs.AI, cs.LG | **Pages**: 19

**Authors**: João Viterbo Vieira; José P. Carvalho; A. Pedro Aguiar

**Affiliation**: University of Porto; SYSTEC-ARISE

**Abstract**

> Large language models (LLMs) have demonstrated remarkable capabilities, but continue to exhibit structural limitations. They do not inherently learn continuously or maintain persistent memory, and their reasoning can be limited and difficult to audit. The performance of LLM-based systems depends both on model weights and on their harness, the set of mechanisms that determines what information is stored, retrieved, and presented to the model. Context engineering seeks to optimize these inputs at inference time, but harness design still depends heavily on manual decisions. We introduce HarnessKG, a method that improves an LLM's performance by evolving its external memory, structured as a knowledge hypergraph. The system uses an evolutionary loop in which memory candidates are modified, evaluated by the model itself on validation data, and selected only when there is empirical evidence that the change improves performance. In this way, the structure and content of memory themselves become objects of search and optimization. Across medical, chemical, and legal benchmarks, HarnessKG improves accuracy over prompting the frozen model without memory. It achieves the highest observed accuracy on each benchmark among the retrieval methods evaluated and the highest average accuracy among the harness optimization methods evaluated under a shared protocol. The selected knowledge hypergraphs also improve a second frozen model's average accuracy when transferred unchanged. These findings show that task knowledge acquired through experience can be inspected and reused across models.

**Key findings**

- **Finding**: 冻结执行器的三任务平均准确率从无记忆提示的 29.3% 提升到 54.0%（+24.7 pp），相对 ACE 平均 +11.4 pp、相对 MCE 的 51.4%±0.6 达到 54.0%±1.7，在 LawBench 上 55.0 对 22.0。
- **Inference**: 记忆的结构本身（而不只是记忆内容）可以当作可搜索、可验证的优化对象，且选出的超图能迁移到另一个冻结模型。
- **Recommendation**: 做领域 harness 时可把记忆图结构纳入自动搜索，但要用留出集与显著性检验，防止把验证集信息搜进最终结构。

**Key figures**

*Framework - The HarnessKG pipeline. An LLM builder au- thors a typed specification from training data, and a determin- istic compiler turns it into a hypergraph. Validation scores from the frozen execut*

![HarnessKG: Evolving Hypergraph Memory for LLM Context Engineering - framework](res/2612.19018_framework.png)

*Result - A compiled hypergraph memory (Symp- tom2Disease). Each region is one hyperedge. Solid: a label (hexagon) with its discriminative cues (blue) or one exem- plar. Dashed: two confusable labels*

![HarnessKG: Evolving Hypergraph Memory for LLM Context Engineering - result](res/2612.19018_result.png)

**Why this ranks #15**: 把 harness 的外部记忆结构化为知识超图并用进化循环搜索，主模型全程冻结；三个基准上平均准确率从无记忆提示的 29.3% 提到 54.0%（+24.7 pp），比 ACE 平均高 11.4 pp。

---

### 16. SCHetch: Benchmarking VLMs for Verifiable PCB Schematic Reconstruction from Images

**arXiv**: [2612.19037](https://arxiv.org/abs/2612.19037) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, vlm-benchmark, pcb-schematic, verifiable-artifact, kicad, University of California | **Categories**: cs.AI, cs.CV | **Pages**: 19

**Authors**: Qinpei Luo; Ruichun Ma; Xinyu Zhang; Lili Qiu

**Affiliation**: University of California, San Diego; Microsoft Research Asia; The University of Texas at Austin

**Abstract**

> Vision-language models (VLMs) have made promising progress in visual understanding, but it remains under-explored how well they can understand complex visual artifacts and construct practical engineering designs. We introduce SCHetch, a benchmark for verifiable printed circuit board (PCB) schematic reconstruction from images, which comprises 2171 samples from real hardware designs. Reconstructing PCB schematic artifacts from images requires several capabilities together. The model must first recognize the hundreds of visual elements in the reference image, including circuit symbols, net labels and wiring connections, then reason about the relationships between these elements, before generating the structured Python code that produces native KiCad schematic designs to complete an end-to-end engineering workflow. We evaluate 13 representative VLMs on SCHetch in terms of symbol retrieval, electrical rule compliance, layout overlap, and netlist accuracy. Our results show that even the strongest models struggle to reproduce circuit connectivity faithfully. The best model, GPT-6-Astra, achieves a mean netlist Jaccard of only 51.9% for retrieval-mode reconstruction. We find that the errors exist at several steps in the reconstruction pipeline. These findings highlight how complex engineering tasks require a composition of VLM capabilities and provide a challenging end-to-end test of capabilities.

**Key findings**

- **Finding**: 基准含 2171 个真实硬件设计的原理图重建样本，评测 13 个代表性 VLM；最强模型 GPT-6-Astra 在检索模式下的平均 netlist Jaccard 仅 51.9%。
- **Inference**: 电路连通性要求符号识别、关系推理与结构化代码生成三者同时成立，失败是复合能力缺失而非单点缺陷。
- **Recommendation**: 用 VLM 做工程图纸逆向时不要只看生成代码能否运行，必须按 netlist 连通性逐项核对之后再落地。

**Key figures**

*Framework - Overview of SCHETCH. The VLM receives a reference schematic image and generates a verifiable schematic through two phases: (1) symbol retrieval according to the reference image and KiCad lib*

![SCHetch: Benchmarking VLMs for Verifiable PCB Schematic Reconstruction from Images - framework](res/2612.19037_framework.png)

*Result - Schematic complexity in SCHETCH: (a) Distribution of samples across low, medium, and high complexity levels and (b) Electrical wire-segment count versus schematic complexity.*

![SCHetch: Benchmarking VLMs for Verifiable PCB Schematic Reconstruction from Images - result](res/2612.19037_result.png)

**Why this ranks #16**: 2171 个来自真实硬件设计的 PCB 原理图重建样本，评测 13 个 VLM 的符号检索、电气规则、布局重叠与 netlist 精度；最强模型 GPT-6-Astra 在检索模式下平均 netlist Jaccard 也只有 51.9%。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- llm_mllm axis final count: 16
- Wild-cards in this axis: 0
- Figure assets: 2026-12-14/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-14_llm_mllm_entry.md`.
