# Mine Arxiv Daily Digest - 2026-12-03 (LLM / VLM 与其强化学习 Axis, 20 papers)

**Generated**: 2026-12-03 23:00 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-11-27,2026-11-28,2026-11-29,2026-11-30,2026-12-01,2026-12-02 (announced 2026-12-03 01:00 UTC)

**Batch window**: 2026-11-26T19:00:00Z .. 2026-12-02T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: llm_vlm (20 papers, base 18, cap 20)

**Directions**: llm_core (10), vlm_core (5), llm_vlm_rl (5)

**Selection**: 20 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 大语言模型与视觉语言模型的设计、推理、agent、效率与上下文工作，以及面向 LLM / VLM 的 RL 与偏好优化、奖励模型

**Wild-card**: 0 篇 —— llm_core 829 篇、vlm_core 430 篇、llm_vlm_rl 155 篇够格候选远超本轴 20 个席位，其中 llm_vlm_rl 有 27 篇 rel≥9 而只拿到 5 篇；本轴已撞到 axis 上限 20，没有启用任何补位名额。

本轴 20 篇撞到 axis 上限 20，结构是 llm_core 10 篇（基准 8）、vlm_core 5 篇（基准 5）、llm_vlm_rl 5 篇（基准 5）。llm_core 超基准 2 个名额，由本轴 axis_surplus = 2 承接。本轴主线是「把等待与搬运的浪费算出来」：Proactive_Compute 把 agent 的空闲时间变成预研，FreeLong 与 SplitVerify 分别处理长上下文的起草器范围与 PCIe 瓶颈。

---

## LLM 核心（架构 / 推理 / agent / 效率 / 上下文） · `llm_core` (10 papers)

10 篇围绕「别让空闲时间和搬运开销吃掉预算」。端侧配方：MobileLLM_R2 只用 1.2T token 训出的 2.5B 模型在 AIME'24 达 59.4%、SWE-Bench Verified 30.9%，领先次优 15.3 个点，32K 上下文推理内存仅 3.0 GiB。数据：GC_LLM 用自然语言规格换掉规则流水线，同一 Common Crawl 池产出 DCLM 的 13.5 倍 token、bpb 最多低 12.9%，并蒸馏出与 LLM 筛选器 94.6% 一致、吞吐快 921 倍的 GC-Cascade。推理效率：FreeLong 把长上下文投机接受率提到原起草器的 1.8 到 2.6 倍，SplitVerify 最高比 TriForce 高 4.3 倍，Arbora 靠重排候选把接受长度抬高 25.5%。

### 1. Sampler Drift and Learning Error in Self-Distilled Masked Diffusion Language Models

**arXiv**: [2611.39463](https://arxiv.org/abs/2611.39463) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, masked-diffusion, self-distillation, sampler-drift, parallel-decoding, National University of Singapore | **Categories**: cs.CL, cs.LG | **Pages**: 33

**Authors**: Zhong Han

**Affiliation**: National University of Singapore

**Abstract**

> Masked diffusion language models decode several tokens per step, sampling them independently given the decoded context, and a growing set of methods trains them on their own outputs. Such a loop drifts even when learning is perfect, because a parallel sampler $S$ does not reproduce the distribution it samples from; a self-distilled model may be degraded by its sampler or by its training, and its outputs do not show which. We study one round as the map $q\mapstoλp+(1-λ)S(q)$, with a fraction $λ$ of real data $p$, and give tools that tell the two sources apart. Under perfect learning, schedules that do not look at the state multiply each interaction among positions, near independence, by an explicit factor per round, and real data set the fixed point; far from independence, one round can make a rare event frequent; with $n$ tokens per step and an end-token probability that ignores content, a round lowers the probability of no end token before a block end at most to its $n$-th power, a speed limit. In small models with exact conditionals, neighbouring dependence follows the map under such schedules and keeps drifting under deterministic confidence rules, where the map stops. In four rounds of self-distilling LLaDA-8B and Dream-7B with random remasking, the mean position of the first end token moves from $199.4$ to $47.0$ and from $169.6$ to $52.9$ while text continues after it; in the first round of both models, learning error moves it about as far as the trained model's parallel step, which stays within the speed limit; LLaDA's round exceeds the limit through learning error. With low-confidence remasking, the rule used in practice, answers grow more alike and, unless filtered, accuracy falls.

**Key findings**

- **Finding**: 四轮随机重掩码自蒸馏中，LLaDA-8B 首个结束符平均位置从 199.4 移到 47.0，Dream-7B 从 169.6 移到 52.9，pass@1 同时降到 0.030 与 0.023。
- **Inference**: 位置塌缩与准确率下降说明自蒸馏退化既来自并行采样器不复现被采样分布，也来自训练本身，两者必须分开度量才谈得上修复。
- **Recommendation**: 复现该方向时应同时记录结束符位置与截断准确率，并在使用低置信度重掩码时加答案过滤，否则文本趋同会直接拉低准确率。

**Key figures**

*Framework - Four rounds of self-distillation of two pretrained masked diffusion language models on their own GSM8K answers (4 tokens per*

![Sampler Drift and Learning Error in Self-Distilled Masked Diffusion Language Models - framework](res/2611.39463_framework.png)

*Result - Small models with exact conditionals (mean ± one standard error; three seeds, five in (c)). (a), (b) Nearest-neighbour covariance*

![Sampler Drift and Learning Error in Self-Distilled Masked Diffusion Language Models - result](res/2611.39463_result.png)

**Why this ranks #1**: 把掩码扩散语言模型的一轮自蒸馏写成混合映射并给出分离两种退化来源的工具，是训练方法学层面的诊断：四轮自蒸馏中 LLaDA-8B 首个结束符平均位置从 199.4 移到 47.0、Dream-7B 从 169.6 移到 52.9，pass@1 同步下滑。

---

### 2. MobileLLM-R2: Advancing On-Device Language Models from Reasoning to Agents

**arXiv**: [2611.39870](https://arxiv.org/abs/2611.39870) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, on-device-llm, agentic-training, data-mixture, inference-efficiency, Meta AI | **Categories**: cs.AI, cs.CL, cs.LG | **Pages**: 26

**Authors**: Changsheng Zhao; Ernie Chang; Zechun Liu; Dylan R. Ashley; Matteo Paltenghi; Vikas Chandra; Yangyang Shi; Raghuraman Krishnamoorthi

**Affiliation**: Meta AI

**Abstract**

> Recent advances in agentic models are expanding the role of language models from reasoning and responding to interacting with applications and acting on behalf of users. Bringing this transition to on-device intelligence requires developing reliable agentic capabilities within stringent memory and computational budgets. Existing work, however, either develops proprietary construction recipes for large-scale models or optimizes post-training in isolation, leaving the end-to-end training of small agentic models poorly understood. We show that downstream agentic performance is strongly conditioned on the capabilities and behavioral support established during pre-training; post-training sharpens what the base model can already express, but does not reliably recover what it cannot. We recursively optimize pre-training and mid-training data mixtures through influence-based selection and performance feedback, introducing synthetic cross-domain bridge data to mitigate capability competition. We identify sampling lift as an early indicator of post-training potential and develop a readiness predictor to anticipate diminishing returns from pre-training. During post-training, joint supervision accommodates the distinct reasoning patterns of single-turn deliberation and multi-turn agentic interaction. We further identify structural and trajectory distribution alignment during SFT as critical to effective on-policy distillation, motivating chat protocol adaptation and teacher rewriting from both initial prompts and student-induced intermediate states. Together, these findings establish an end-to-end training recipe for compact agentic models. Trained from scratch with only 1.2T pre-training tokens, our 2.5B model achieves the best performance on AIME'24, LiveCodeBench, and other tasks among evaluated models up to 7.3B parameters, with a substantial 15.3-percentage-point lead on SWE-Bench Verified.

**Key findings**

- **Finding**: 2.5B 参数、1.2T 预训练 token 的 MobileLLM-R2 在 AIME'24 达 59.4%、LiveCodeBench 47.3%、SWE-Bench Verified 30.9%，SWE-Bench Verified 上领先最强基线 15.3 个百分点。
- **Inference**: 下游 agent 表现被预训练阶段建立的能力与行为支撑强条件化，后训练只能锐化基座已能表达的部分，无法可靠补回它本不具备的能力。
- **Recommendation**: 训小型 agent 模型应把预算放在预训练与中训练数据混合上（桥接数据占 15.8%、约 189B token），并用 sampling lift 提前预判后训练的收益上限。

**Key figures**

*Framework - Performance comparison across reasoning, coding, and agentic benchmarks. With only 2.5B parameters and 1.2T pre-training tokens, MobileLLM-R2 outperforms OLMo-3-7B-Instruct (7.3B parameters,*

![MobileLLM-R2: Advancing On-Device Language Models from Reasoning to Agents - framework](res/2611.39870_framework.png)

**Why this ranks #2**: 给出小型 agent 模型的端到端训练配方并量化其上限：仅 1.2T 预训练 token 训出的 2.5B 模型在 AIME'24 达 59.4%、LiveCodeBench 47.3%、SWE-Bench Verified 30.9%，领先次优 15.3 个百分点，32K 上下文推理内存仅 3.0 GiB。

---

### 3. Generative Curation Yields Bigger and Better Data for Pretraining LLMs

**arXiv**: [2612.02061](https://arxiv.org/abs/2612.02061) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, data-curation, web-extraction, bits-per-byte, pretraining-corpus, Stanford University | **Categories**: cs.AI, cs.CL | **Pages**: 45

**Authors**: Michael J. Ryan; William Held; Suhas Kotha; Yejin Choi; Diyi Yang; Percy Liang

**Affiliation**: Stanford University; Open Athena

**Abstract**

> Modern large language models (LLMs) are pretrained largely on data curated from the internet. Because of the web's vast scale, pretraining relies on inexpensive curation: heuristic rules and classifiers to extract text from HTML and filter documents. We introduce Generative Curation with LLMs (GC-LLM), which replaces both stages with an LLM and a natural language specification of useful training data. The LLM follows the spec to transform raw HTML into training text or discard unsuitable documents. On a fixed pool of Common Crawl data, GC-LLM yields 13.5 times as many training tokens as DCLM and 1.3 times as many as Nemotron-CC. Across models with 157M, 1B, and 2.9B parameters and two LM evaluation suites, models pretrained on these tokens achieve lower bits per byte (bpb) than both baselines by up to 12.9%. To make this approach practical at web scale, we distill GC-LLM into a fast cascade comprising FastText, a 26M-param transformer, and a 68M-param BERT model, which we call Generative Curation with Cascade (GC-Cascade). GC-Cascade agrees with the LLM curator on 94.6% of filtering decisions and further reduces best observed bpb by 5.3-9.1% on 1B and 2.9B models. We use this cascade to construct Atlantic-CC, a 17.1T-token dataset, and release code and models to reproduce our data.

**Key findings**

- **Finding**: 在固定的 DCLM 400M-1x Common Crawl 池上，GC-LLM 产出的训练 token 是 DCLM 的 13.5 倍、Nemotron-CC 的 1.3 倍，2.9B 模型在 Olmix 评测上 bpb 比五个常见数据集低 7.6% 到 36.3%。
- **Inference**: 传统规则加分类器的抽取会误删含数学与代码的页面，把什么样的数据有用写成自然语言规格交给 LLM 执行，同时放大了数据量与数据质量。
- **Recommendation**: 复现该管线应直接用 GC-Cascade（FastText、26M transformer 与 68M BERT 三级），它与 LLM 筛选器在 94.6% 的过滤决策上一致且吞吐提升 921 倍，数据集 Atlantic-CC 有 17.1T token。

**Key figures**

*Framework - Traditional Web Data Curation relies on a chain of rule-based extractors and filters, while GC-LLM and GC-Cascade perform the process with models. Generative Curation yields more to- kens an*

![Generative Curation Yields Bigger and Better Data for Pretraining LLMs - framework](res/2612.02061_framework.png)

*Result - Left: Traditional data curation pipeline (here DCLM (Li et al., 2024)) drops a math page due to the language ID and token repetition, and deletes code due to extraction rules. Right: On the*

![Generative Curation Yields Bigger and Better Data for Pretraining LLMs - result](res/2612.02061_result.png)

**Why this ranks #3**: 把网页数据清洗的两级流水线换成一次 LLM 调用加自然语言规格，属于数据构建范式转变：在同一 Common Crawl 池上 token 产出是 DCLM 的 13.5 倍，2.9B 模型 bpb 最多低 12.9%，并据此产出 17.1T token 的 Atlantic-CC。

---

### 4. Arbora: Candidate-Aware Mixture of Speculators for Block Diffusion Drafters

**arXiv**: [2611.38735](https://arxiv.org/abs/2611.38735) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, speculative-decoding, block-diffusion, mixture-of-speculators, candidate-reranking, University of Sydney | **Categories**: cs.CL, cs.LG | **Pages**: 23

**Authors**: Yongzhe Wang; Fengxiang Bie; Yiyang Guo; Ziyan Chen; Cheng Luo; Zunhai Su; Xiaoxia Wu; Tianyi Zhang; Shuaiwen Leon Song; Zhongzhu Zhou

**Affiliation**: University of Sydney; FutureMLS (Future Machine Learning & Systems Lab); University of California, Santa Cruz; Tsinghua University; Together AI

**Abstract**

> In speculative decoding, a lightweight drafter proposes several future tokens, and the target model verifies them in one pass. Block diffusion drafters such as DFlash2 draft a whole block at once, with several candidates per position, but the target verifies only one path through them. We find that when the target rejects a drafted token, the token it wanted is usually among the candidates but not on this path. We present Arbora, a method that makes better use of these candidates while the trained drafter stays frozen. Where DFlash2 follows only the best next token, Arbora's path scorer ranks whole paths, and the target verifies a tree of the highest-scoring paths in one pass. Arbora experts, small networks on the frozen drafter, form a mixture of speculators and learn different preferences where the drafter gives several candidates close scores. Aggregating their scores re-ranks these candidates, making the correct token more likely to be verified. Adding an expert also lets Arbora learn a new domain online with almost no forgetting. Arbora losslessly raises accept length by 25.5% and throughput by 21.6% over DFlash2 on average, across target sizes and architectures, including GLM-5.3-Flash and MiniMax-M3.1-Flash. Code is available at https://github.com/FutureMLS-Lab/Arbora.

**Key findings**

- **Finding**: Qwen3.8-27B 上 DFlash2 每步草拟 15 个 token 而目标模型平均只接受 4.03 个，且 86% 的拒绝案例中正确 token 就在候选集内，只是不在被验证的那条路径上。
- **Inference**: 瓶颈是验证路径的选择而非候选多样性，取前 4、8、16 个候选时命中率升到 58%、75%、86%，接受长度却仍停在 5.03、5.07、5.07 不动。
- **Recommendation**: 部署块扩散起草器时应让目标模型一次验证多条高分路径而非只走最优路径；Arbora 平均把接受长度抬高 25.5%、吞吐抬高 21.6%，且新增专家可近乎无损在线学新领域。

**Key figures**

*Result - Overview of Arbora. The center shows one decoding step in five numbered steps, from drafting to the verified output. On the right, the path scorer multiplies pair scores into path scores and*

![Arbora: Candidate-Aware Mixture of Speculators for Block Diffusion Drafters - result](res/2611.38735_result.png)

**Why this ranks #4**: 指出块扩散起草器浪费候选的核心机制并给出不重训起草器的修法：目标模型拒绝时正确 token 有 86% 就在候选集里，Arbora 用路径打分器加专家混合重排候选后，接受长度平均提高 25.5%、吞吐提高 21.6%。

---

### 5. SplitVerify: CPU-GPU Speculative Verification for Exact Long-Context Decoding

**arXiv**: [2611.39543](https://arxiv.org/abs/2611.39543) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, kv-offload, cpu-gpu-split, long-context, speculative-verification, Microsoft | **Categories**: cs.DC, cs.LG | **Pages**: 15

**Authors**: Aswin Raj R

**Affiliation**: Microsoft

**Abstract**

> When a long context's KV cache exceeds GPU memory capacity, it must be offloaded to host memory and transferred over PCIe, which often becomes the performance bottleneck. Speculative decoding amortizes this transfer cost across multiple drafted tokens. However, some existing systems either transfer the entire offloaded KV cache to the GPU for each verification step or perform approximate attention on the CPU. The former leaves the CPU underutilized, despite its ability to read KV cache 6-12 times faster than PCIe, while the latter compromises model accuracy. We observe that speculative decoding's verification phase creates an opportunity for efficient CPU attention by increasing memory reuse: verification processes $γ+1$ tokens at a time, allowing the CPU to reuse each fetched KV block across multiple query tokens. In this paper, we present SplitVerify, which partitions each layer's verification attention between the host CPU and GPU, allowing the CPU to attend to a portion of the offloaded KV cache in place. We develop a simple cost model to determine when CPU-GPU partitioning is beneficial and how to optimally divide attention computation between the two processors. Since SplitVerify modifies only the verification phase, it is compatible with any drafter and preserves exactness by computing full attention over the entire KV cache. On A100 and H100 servers with 128K-token contexts, SplitVerify achieves up to 2.5 times higher decoding throughput than our reimplementation of SpecStream and up to 4.3 times higher throughput than TriForce, using TriForce's own evaluated model.

**Key findings**

- **Finding**: 128K 上下文下 Llama-3.1-8B 每 token 存 128 KiB，缓存占 16 GiB 再加 15 GiB 权重，普通卸载在 A100 上只有 1.2 到 1.6 token 每秒，而 CPU 读 KV 比 PCIe 快 6 到 12 倍。
- **Inference**: 验证阶段一次处理 γ+1 个 token，让 CPU 能把取回的 KV 块在多个 query 间复用，因此可以按层分摊注意力而不必牺牲精度去做近似。
- **Recommendation**: 长上下文解码应按成本模型把验证注意力切给 CPU 与 GPU，而不是整块搬运或改用近似注意力；SplitVerify 最高比 TriForce 高 4.3 倍且仍算全量 KV 注意力。

**Key figures**

*Framework - Splitting each layer’s attention keeps both the CPU and PCIe busy. Streaming leaves the CPU idle and CPU-only leaves PCIe idle. SplitVerify gives each path part of the tokens, so both finish*

![SplitVerify: CPU-GPU Speculative Verification for Exact Long-Context Decoding - framework](res/2611.39543_framework.png)

*Result - Time to attend one layer’s offloaded KV cache at 128K context (Llama-3.1-8B) during verification. Streaming time does not depend on 𝛾, while CPU time stays low for short drafts and then grow*

![SplitVerify: CPU-GPU Speculative Verification for Exact Long-Context Decoding - result](res/2611.39543_result.png)

**Why this ranks #5**: 针对长上下文解码的 PCIe 传输瓶颈给出系统级解法：CPU 读 KV 比 PCIe 快 6 到 12 倍，SplitVerify 把每层验证注意力分给主机与 GPU，在 A100 与 H100 的 128K 上下文上吞吐最高是 SpecStream 的 2.5 倍、TriForce 的 4.3 倍且保持精确。

---

### 6. Scaling Proactive Compute: When Agents Anticipate the Task

**arXiv**: [2612.00191](https://arxiv.org/abs/2612.00191) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, proactive-compute, agent-scaling, context-study, inference-time-budget, Stanford University | **Categories**: cs.AI | **Pages**: 59

**Authors**: Shayan Talaei; Gino Chiaranaipanich; Amirreza Zeinali; Amir Youssefi; Azalia Mirhoseini; Amin Saberi

**Affiliation**: Stanford University; Meta

**Abstract**

> Agents often have access to the context of their environment, like a code repository or a company's filesystem, even before the task arrives. Yet they spend much of their time waiting for the task to arrive and for each tool call to return. Agents can use this time to anticipate the task and prepare for it, spending what we call proactive compute. We scale proactive compute at the token level using budget forcing and measure how performance, computational cost, and test-time efficiency change with it, evaluating four model families over nine benchmarks spanning software engineering, legal work, algorithmic reasoning, and mathematics. Before the task arrives (offline case), a 128k-token study lets a solver at T=64 reach accuracy that otherwise takes a 15x larger test budget on SWE-QA-Pro and 7x on StudyBench. Proactive studying reduces the test-time work the solver needs: on SWE-QA-Pro, a 16k-token study more than halves test-time reasoning and cuts tool calls tenfold at matched performance. When the context outgrows one context window, as in Harvey LAB's 112M-token legal filesystem, we design structured and multi-agent studying methods whose test-time efficiency keeps improving as proactive compute grows. After the task arrives (online case), agents that keep working while their commands run reach the median human score 1.6-2.0x sooner on eight MLE-Bench tasks. Overall, these results establish proactive compute as another axis of scaling large language model performance, complementary to test-time compute.

**Key findings**

- **Finding**: SWE-QA-Pro 上 128k-token 的预研让求解器在 T=64 时达到 74% 准确率，不预研需要约 950 token 即 15 倍的测试预算；16k-token 预研把测试期思考减半、工具调用降到十分之一。
- **Inference**: 主动预研把准确率与测试期计算的曲线整体左移，说明任务未到达与工具未返回的这段时间是此前被浪费的免费算力。
- **Recommendation**: 部署 agent 时应在任务到达前预研环境上下文，并在工具执行期间继续工作；MLE-Bench 八个任务上主动 agent 比被动 agent 早 1.6 到 2.0 倍达到人类中位分。

**Key figures**

*Framework - Proactive compute lets an agent anticipate and prepare for future tasks. (Left, offline) Studying before the task arrives shifts the accuracy curve to the left. With a 128k-token study, the*

![Scaling Proactive Compute: When Agents Anticipate the Task - framework](res/2612.00191_framework.png)

*Result - Environment–agent timelines for proactive and reactive agents. Before a task arrives (offline setting), the proactive agent studies the available context. After the task arrives (online sett*

![Scaling Proactive Compute: When Agents Anticipate the Task - result](res/2612.00191_result.png)

**Why this ranks #6**: 把 agent 等待任务与等待工具的空闲时间变成可量化的第三个扩展轴：128k-token 预研让 SWE-QA-Pro 上 T=64 的求解器达到 74% 准确率，而无预研需约 950 token 即 15 倍预算，16k-token 预研把测试期思考减半、工具调用降到十分之一。

---

### 7. AlignKV: Exact Evidence Recovery via Future-Use Distillation and Block-Aligned KV Selection

**arXiv**: [2612.01782](https://arxiv.org/abs/2612.01782) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, kv-cache, exact-recovery, block-alignment, future-use-distillation, [unverified] | **Categories**: cs.LG | **Pages**: 9

**Authors**: Shanchen Pang; Junyi Li; Chenhao Zhang; Xiaojian Liao; Meng Han

**Affiliation**: [unverified]

**Abstract**

> KV cache compression reduces the memory footprint and memory-access overhead of long-context LLM inference while often preserving aggregate inference quality. Most existing methods rely on hand-crafted heuristics, such as accumulated attention scores or fixed positional rules, to estimate token importance and evict low-value tokens. However, our empirical analysis shows that token-level retention decisions can disrupt the continuity of critical evidence, leaving low-redundancy spans incomplete and often fragmented, coinciding with poor exact-recall performance. We refer to this structured failure mode as retention fragmentation and construct Flag-in-Haystack, a diagnostic benchmark over contiguous low-redundancy spans, including UUIDs and Base64 strings, to measure exact recovery after cache eviction. We propose AlignKV, which selects contiguous blocks as the primary retention unit and distills FullKV future-use attention into a lightweight 75,778-parameter block-aligned scorer coupled with fixed-budget structured selection. On Llama-3.1-8B-Instruct at $B = 512$, AlignKV attains 90.6% (116/128) exact span recovery, approaching FullKV's 95.3% (122/128) and far exceeding our matched heuristic control's 14.8% (19/128; SnapKV: 9.4%, 12/128). It also reaches 84.89 on the confirmatory RULER-Test split (vs. 72.22--76.03) and 47.70 on LongBench (vs. 47.67--47.82) against the three prespecified compressed comparators, with no detectable aggregate LongBench difference among the four methods. Ablations show that prompt negative log-likelihood is especially useful to the learned scorer for high-entropy strings such as UUIDs. Distilling future attention instead of using span labels gives its clearest benefit on the broader RULER task mix, not on Flag exact recovery.

**Key findings**

- **Finding**: Llama-3.1-8B-Instruct 上 B=512 时 AlignKV 精确恢复 116/128 即 90.6%，逼近 FullKV 的 122/128 即 95.3%，而匹配启发式对照只有 19/128 即 14.8%，SnapKV 仅 12/128 即 9.4%。
- **Inference**: token 级保留会打断低冗余证据的连续性，造成留存碎片化，所以保留单元必须是连续块，重要性打分只是次要因素。
- **Recommendation**: 需要精确召回 UUID、Base64 这类低冗余串时必须用块对齐选择；AlignKV 在 RULER-Test 上 84.89 分（对照 72.22 到 76.03），打分器仅 75,778 个参数。

**Key figures**

*Framework - Flag-in-Haystack example 118 (32K, B = 512). FullKV and AlignKV recover both UUIDs exactly; all nine compressed comparators fail.*

![AlignKV: Exact Evidence Recovery via Future-Use Distillation and Block-Aligned KV Selection - framework](res/2612.01782_framework.png)

*Result - previews this pattern on three further cases before the full analysis in Section 2.*

![AlignKV: Exact Evidence Recovery via Future-Use Distillation and Block-Aligned KV Selection - result](res/2612.01782_result.png)

**Why this ranks #7**: 先给出 KV cache 压缩的结构性失效诊断，再以块为单位保留并蒸馏未来使用注意力：B=512 时精确证据恢复 116/128 即 90.6%，逼近 FullKV 的 122/128，远超同预算启发式对照的 19/128 与 SnapKV 的 12/128。

---

### 8. Lumine 2: An Open Generalist Agent for Completing Full-Length AAA Games

**arXiv**: [2612.02332](https://arxiv.org/abs/2612.02332) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, game-playing-agent, long-horizon, multimodal-memory, real-time-inference, Nanyang Technological University | **Categories**: cs.AI, cs.CL | **Pages**: 57

**Authors**: Weihao Tan; Zhiyuan Hu; Bairen Yi; Longtao Zheng; Yuze Ma; Wentao Zhang; Liyuan Tan; Rundong Wang; Huihui Li; Qi Xiong; Rui Huang; Hongnan Ma

**Affiliation**: Nanyang Technological University; National University of Singapore; Independent Researcher; University of Bristol; ETH Zurich

**Abstract**

> We introduce Lumine 2, an open generalist agent that completes full-length modern AAA games in real time and generalizes across seen and unseen worlds. Operating directly from raw pixels to keyboard and mouse actions, Lumine 2 pairs a 24-second recent history with a multi-minute episodic history. Together with a custom serving engine, our Sliding-And-Sawtooth Hybrid (SASH) inference maintains this two-timescale memory over arbitrarily long sessions while running in real time on a single consumer-grade RTX 5090 GPU shared with the game. Trained on over 10,000 hours of gameplay across 134 games, Lumine 2 is, to our knowledge, the first agent to complete the entire main storylines of modern AAA games, finishing Cyberpunk 2077 in 23.7 hours and Marvel's Spider-Man 2 in about 23 hours. Starting from a fresh account, it completes the Mondstadt storyline of Genshin Impact in 14.3 hours. Notably, it also completes the main storyline of the Cyberpunk 2077: Phantom Liberty expansion, which was never seen during training. Beyond these titles, Lumine 2 delivers strong performance and makes hours of meaningful progress across more than 30 additional games spanning diverse genres, including World of Warcraft, Black Myth: Wukong, The Witcher 3, Diablo IV, and Death Stranding 2, as well as unseen titles such as Honkai: Star Rail and Phantom Blade Zero. Our analysis shows that low-level control is no longer the primary bottleneck; instead, recurring failures point to multimodal memory and in-context learning as the next frontier. We openly release the model weights, gameplay data, training recipe, and inference engine as a shared foundation toward multimodal intelligence living in continuous worlds.

**Key findings**

- **Finding**: Lumine 2 训练用时逾 10,000 小时并覆盖 134 款游戏（公开其中 8,788 小时操作数据），在单张 RTX 5090 上实时通关 Cyberpunk 2077 用 23.7 小时、Spider-Man 2 约 23 小时，全新账号 14.3 小时完成原神蒙德主线。
- **Inference**: 能连续玩完整部 AAA 主线说明低层操作已不是瓶颈，反复出现的失败集中在多模态记忆与上下文学习上。
- **Recommendation**: 复现长时程 agent 需照搬 SASH 双时间尺度记忆：近期历史按锯齿周期清空（最多 120 帧即 24 秒），情节历史用滑动窗口保留，上下文预算从 32K 扩到 128K。

**Key figures**

*Framework - Lumine 2, the first AI agent to beat entire AAA games and generalize across seen and unseen worlds.*

![Lumine 2: An Open Generalist Agent for Completing Full-Length AAA Games - framework](res/2612.02332_framework.png)

*Result - The 35 games on which we evaluate Lumine 2, covering a wide spectrum of genres, gameplay styles, mechanics, and worlds, such as open-world role-playing, action, shooting, racing, survival, and*

![Lumine 2: An Open Generalist Agent for Completing Full-Length AAA Games - result](res/2612.02332_result.png)

**Why this ranks #8**: 首次以原始像素到键鼠动作跑完现代 AAA 主线的开放 agent：训练逾 10,000 小时、覆盖 134 款游戏，单张 RTX 5090 上实时通关 Cyberpunk 2077 用 23.7 小时，靠 SASH 双时间尺度记忆把上下文从 32K 扩到 128K。

---

### 9. Far, Not Just Long: What Limits Long-Context Speculative Decoding

**arXiv**: [2612.03576](https://arxiv.org/abs/2612.03576) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, speculative-decoding, long-context, drafter-effective-range, attention-placement, TU Darmstadt | **Categories**: cs.AI, cs.CL | **Pages**: 36

**Authors**: Xiaolin Lin; Kai-Chiang Wu; Freddy Gabbay; Shaoyi Huang; Bing Li; Grace Li Zhang

**Affiliation**: TU Darmstadt; NYCU; The Hebrew University of Jerusalem; Stevens Institute of Technology; TU Ilmenau

**Abstract**

> Speculative decoding speeds up large language models: a small drafter proposes several tokens, and the target model verifies them in one step. However, the acceptance of widely used drafters drops sharply on long inputs that the target handles well. We find that this drop comes mainly from distance: a drafter keeps its acceptance while the text it needs lies well within its effective range, the farthest distance it met in training and can attend to, and loses much of it once this text lies farther back. A longer input also lowers acceptance, but less. We observe this proximity law in EAGLE-3, DFlash and DSpark drafters of several targets, whether training or an attention window sets the range. It leads to a placement principle: a method restores much of the lost acceptance when it places the needed text within the effective range. As one way to apply this principle, we propose FreeLong, a training-free and lossless method that moves the needed text into the drafter's effective range. The target picks the needed sentences with its own attention, and the drafter reads only these sentences and the most recent tokens, in a 2K token working set. Across ten released drafters at 32K and 128K tokens, FreeLong raises acceptance to 1.8-2.6 times that of the original drafters on RULER and 1.2-2.6 times on AgentLongBench. In SGLang, it decodes 1.6-6.6 times faster than the target alone and 1.2-2.3 times faster than the original drafters.

**Key findings**

- **Finding**: 十个已发布起草器在 32K 与 128K 输入上接受率普遍下滑，FreeLong 把 RULER 上的接受度提到原起草器的 1.8 到 2.6 倍、AgentLongBench 上 1.2 到 2.6 倍，Qwen3-4B 的 DFlash 从 1.67 升到 4.03 token 每步。
- **Inference**: 损失主要来自距离而非长度，所需文本一旦落在起草器有效范围（训练或注意力窗口能达到的最远距离）之外，接受率就会显著下降。
- **Recommendation**: 长上下文下应把所需句子用目标模型注意力挑出来、只给起草器 2K token 的工作集，这是免训练且无损的部署级改动，SGLang 中解码比目标模型单独跑快 1.6 到 6.6 倍。

**Key figures**

*Framework - The target accepts fewer tokens when the needed text*

![Far, Not Just Long: What Limits Long-Context Speculative Decoding - framework](res/2612.03576_framework.png)

*Result - One dot per drafter. y: loss in τ (%) as the needle moves*

![Far, Not Just Long: What Limits Long-Context Speculative Decoding - result](res/2612.03576_result.png)

**Why this ranks #9**: 给出长上下文投机解码失效的近邻律与免训练无损修法：十个已发布起草器在 32K 与 128K 上接受率普遍下滑，FreeLong 用目标模型注意力挑出所需句子、只给起草器 2K token 工作集，接受率升到原来的 1.8 到 2.6 倍。

---

### 10. AutoCache: Agentic Search for LLM Prefix Cache Compression

**arXiv**: [2612.03651](https://arxiv.org/abs/2612.03651) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, prefix-cache, agentic-search, cache-compression, hybrid-recurrent-state, Cornell University | **Categories**: cs.AI | **Pages**: 27

**Authors**: Chi-Chih Chang; Chien-Yu Lin; Yahya Emara; Ziang Song; Zihao Lin; Xilai Dai; Xuan Kelvin Zou; Kai-Chiang Wu; Carole-Jean Wu; Yang Song; Qifan Wang; Ziheng Jiang

**Affiliation**: Cornell University; Meta; University of California, Davis; National Yang Ming Chiao Tung University

**Abstract**

> Storing and reusing computed states allows LLM serving systems to avoid redundant prefill computation for shared prefixes, reducing time to first token. As context lengths and the number of reusable prefixes grow, however, limited cache capacity forces evictions and expensive recomputation, making storage efficiency critical. This challenge is further complicated by modern hybrid architectures that maintain recurrent and sliding-window states in addition to KV caches, requiring compression strategies that account for model architecture, workload characteristics, and reconstruction cost. We present AutoCache, an agent-driven framework that automatically discovers compression and reconstruction programs for prefix caches. Given a model, dataset, and accuracy target, AutoCache explores a large combinatorial space of compression techniques to compose effective cache-compression recipes, refine existing methods, and discover data- and model-architecture-specific compression opportunities. On the RULER benchmark with 32K context, AutoCache achieves 291.1x KV-cache compression on Qwen3.5-9B, compared with 16.0x for the strongest evaluated baseline. It does so by composing factorization, quantization, entropy coding, and protection of high-saliency cache entries in ways that would be difficult to design manually. More importantly, AutoCache can seamlessly extend compression beyond KV caches to recurrent states in hybrid models. By discovering and exploiting a previously unexploited low-rank structure in these recurrent states, AutoCache achieves 222.6x compression of the total cache memory footprint. These results demonstrate the potential of automatically discovering compression algorithms that are tailored to the model architecture and workload, therefore enabling substantially more storage-efficient prefix caching for LLM serving.

**Key findings**

- **Finding**: RULER 32K 上 AutoCache 对 Qwen3.5-9B 达成 291.1 倍 KV 压缩，最强评估基线只有 16.0 倍；把混合模型的循环状态一并压缩后，总缓存内存占用压缩达 222.6 倍。
- **Inference**: 只压 KV 会漏掉混合架构中的循环与滑窗状态，32K 下这部分已占 Qwen3.5-9B 缓存的 4.5%、Gemma-4-12B 的 38%，不处理就会成为剩余瓶颈。
- **Recommendation**: 前缀缓存服务应把压缩目标扩展到完整缓存状态并用 agent 搜索组合配方；AutoCache 保持约 95% 的未压缩精度、命中率高于 90%、中位 TTFT 约 5 秒，一轮 20 次迭代约 20 小时。

**Key figures**

*Framework - Left: comparison of general compression plugins (top) and agentic search (bottom). Given a model, workload, and objective, the agent iteratively proposes, implements, and evaluates com- pres*

![AutoCache: Agentic Search for LLM Prefix Cache Compression - framework](res/2612.03651_framework.png)

*Result - Cached-state composition, prefix reuse, and compressibility. (a) Tokens whose state each component retains (top), and total cached state for 256 prefixes of 32K tokens (bottom). (b) Prefix-*

![AutoCache: Agentic Search for LLM Prefix Cache Compression - result](res/2612.03651_result.png)

**Why this ranks #10**: 把前缀缓存压缩从人工配方变成可自动搜索的程序：RULER 32K 上对 Qwen3.5-9B 达成 291.1 倍 KV 压缩而最强基线仅 16.0 倍，并利用混合模型循环状态此前无人利用的低秩结构，把总缓存占用压到 222.6 倍。

---

## VLM 核心（多模态架构 / 理解 / 视频 / GUI agent） · `vlm_core` (5 papers)

5 篇把 VLM 的两个老毛病量化。空间侧：MEANDER 用 12K 问答、120K 标注视频评测 19 个模型，外观变化下前沿模型仍有 97% 以上准确率，换视角却掉到 33.5% 到 76.4%，MapMaker 以结构化文本地图零样本提升 6.8 个点。效率与能力侧：SparseGUI 保留全分辨率完整截图历史再逐层挑 token，264 个远距离依赖动作上严格准确率 48.9%（短历史仅 9.8%），峰值显存从 46.6 GiB 降到 24.3 GiB；Words_To_Masks 不挂外部分割器就达 70.0% cIoU，全量适配 80.0%。

### 11. MEANDER: Diagnosing and Bridging the Motion-Geometry Gap in Vision-Language Models

**arXiv**: [2612.02737](https://arxiv.org/abs/2612.02737) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, motion-geometry, egocentric-video, vlm-benchmark, spatial-reasoning, Google DeepMind | **Categories**: cs.AI, cs.CV | **Pages**: 33

**Authors**: Raphi Kang; Junhwa Hur; Maks Ovsjanikov; Pietro Perona; Deqing Sun; Leonidas Guibas; Ming-Hsuan Yang

**Affiliation**: Google DeepMind; California Institute of Technology

**Abstract**

> Can vision-language models (VLMs) reason about 3D motion trajectories across viewpoints, or do they mainly rely on 2D image-plane cues and appearance shortcuts? To investigate this motion-geometry gap, we introduce MEANDER (Motion Equivalence under Appearance, Novel-view, Domain, Ego/exo, and Rendering shifts), a scalable pipeline rendering human trajectories from synchronized third-person, egocentric, and moving cameras across distinct environments. We construct MEANDER-bench (12K QA pairs across synthetic videos and real Ego-Exo4D videos) and MEANDER-data (120K labeled videos). Evaluating 19 open-source and proprietary VLMs reveals a stark divide: frontier models handle appearance shifts (>97% accuracy) yet drop sharply under camera and ego-exo viewpoint changes, while open models (4B-30B) fall to or below chance, and all models favor screen-space over egocentric descriptions. To bridge this motion-geometry understanding gap, we propose MapMaker, a modular front-end combining geometric vision tools and two lightweight probes to reconstruct ground-plane, image-plane, or camera ego-motion as structured text maps. Plugged zero-shot into nine frozen VLMs, MapMaker significantly improves average accuracy by 6.8p on MEANDER and 5.8p across six external motion, navigation, and driving benchmarks. LoRA finetuning further raises MEANDER accuracy by 6.8-12.7 points over zero-shot maps. Code and data will be shared upon release.

**Key findings**

- **Finding**: 评测 19 个 VLM 时，外观变化下前沿模型准确率仍高于 97%，但换相机视角后掉到 33.5% 到 76.4%、换 ego-exo 视角后掉到 26.8% 到 48.0%，而 4B 到 30B 的开源模型整体只有 22.1% 到 33.9%（随机水平 25%）。
- **Inference**: 所有模型都偏向屏幕空间而非自我中心描述，说明它们依赖 2D 图像平面线索与外观捷径，并没有建立可跨参考系变换的运动几何。
- **Recommendation**: 评估 VLM 运动理解必须做换视角与换参考系的受控测试；工程上可把地面平面、像平面或相机自运动重建为结构化文本地图注入，零样本即提升 6.8 个点。

**Key figures**

*Framework - 3D motion understanding is multi-faceted. A VLM that understands kinematic motion should be able to infer how a trajectory looks from another perspective (ground-plane motion), how it moves*

![MEANDER: Diagnosing and Bridging the Motion-Geometry Gap in Vision-Language Models - framework](res/2612.02737_framework.png)

*Result - MEANDER renders the same trajectories from many synchronized cameras (static, panning/jittering, and each actor’s ego- centric view) across geometrically and kinematically diverse paths in d*

![MEANDER: Diagnosing and Bridging the Motion-Geometry Gap in Vision-Language Models - result](res/2612.02737_result.png)

**Why this ranks #11**: 针对 VLM 的运动—几何鸿沟给出基准与修法：19 个模型在外观变化下准确率仍高于 97%，换视角却掉到 33.5% 到 76.4%，MapMaker 以结构化文本地图零样本提升 6.8 个点，LoRA 微调再涨 6.8 到 12.7 点。

---

### 12. SparseGUI: Accelerating Long-Horizon GUI Agents with Learned Sparse Attention

**arXiv**: [2612.02762](https://arxiv.org/abs/2612.02762) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, gui-agent, sparse-attention, long-context, visual-token-selection, University of Pennsylvania | **Categories**: cs.AI, cs.CV | **Pages**: 22

**Authors**: Qianran Ma; Xiao Liang; Lu Lu; Lyle Ungar

**Affiliation**: University of Pennsylvania

**Abstract**

> Graphical user interface (GUI) agents often need precise visual details from screenshots observed many steps earlier. Retaining the full screenshot history preserves this evidence but increases attention costs, while truncating or downsampling history risks losing important visual information. We introduce SparseGUI, a learned query-aware sparse attention framework that accelerates GUI agents while retaining the full screenshot history at its original resolution. A lightweight indexer learns from a frozen agent's dense attention and selects context tokens for each decoding query and layer. We also construct a long-range visual-dependency benchmark containing 264 actions that require evidence from distant screenshots. On this benchmark, SparseGUI achieves 48.9% strict accuracy, matching full-history dense attention, compared with 9.8% for short history. It also achieves comparable accuracy on a general evaluation set and comparable mean task scores on OSWorld-Verified. Across five 100-step replays with EvoCUA-8B, SparseGUI achieves a $1.28\times$ overall model-time speedup over shared steps and a $1.48\times$ per-step model-time speedup at 160-196k context tokens, with a $1.84\times$ decoding speedup. With optional KV offloading, SparseGUI completes 100-step replays at 24.3 GiB peak GPU memory, compared with 46.6 GiB for the GPU-resident dense baseline, which runs out of memory before completing all steps.

**Key findings**

- **Finding**: 在 264 个需要远距离截图证据的动作基准上 SparseGUI 严格准确率 48.9%，与全历史稠密注意力持平，短历史只有 9.8%；把关键截图全部遮掉会让稠密基线从 48.9% 掉到 14.4%，遮等量无关截图则仍是 48.9%。
- **Inference**: GUI 历史里视觉 token 占输入的 95.2%、其中 91.8% 来自历史截图，截断或降采样必然丢掉远景细节，只能靠查询感知的稀疏选择替代。
- **Recommendation**: 长时程 GUI agent 应保留全分辨率完整历史再按层挑 top-B 上下文 token：EvoCUA-8B 上索引器仅 655,360 个可训练参数，160 到 196k 上下文单步加速 1.48 倍、解码加速 1.84 倍，配 KV 卸载峰值显存仅 24.3 GiB。

**Key figures**

*Framework - Visual evidence selection and inference time. Left: historical evidence regions (green boxes), indexer selections, and Oracle attention. Right: (A) median model time per step in five-step bi*

![SparseGUI: Accelerating Long-Horizon GUI Agents with Learned Sparse Attention - framework](res/2612.02762_framework.png)

*Result - SparseGUI overview. The indexer selects the top-B eligible context tokens for each decoding query and layer; attention combines them with resident and current-reply tokens while preserving t*

![SparseGUI: Accelerating Long-Horizon GUI Agents with Learned Sparse Attention - result](res/2612.02762_result.png)

**Why this ranks #12**: 解决 GUI agent 长时程推理中保留全截图历史与算力成本的矛盾：264 个远距离依赖动作上严格准确率 48.9% 与稠密持平而短历史仅 9.8%，160 到 196k 上下文单步加速 1.48 倍、峰值显存从 46.6 GiB 降到 24.3 GiB。

---

### 13. Words to Masks: Pixel Grounding by Reading Out Pretrained MLLM Representations

**arXiv**: [2612.02971](https://arxiv.org/abs/2612.02971) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, pixel-grounding, referring-segmentation, frozen-mllm, representation-readout, University of California | **Categories**: cs.CV | **Pages**: 12

**Authors**: Yejie Guo; Haobo Yuan; Haotao Wang; Chung-Chi Tsai; Lee Hsin-Ying; Ming-Hsuan Yang

**Affiliation**: University of California, Merced; Qualcomm Technologies, Inc.

**Abstract**

> Pixel-level grounding enables multimodal large language models (MLLMs) to translate visual understanding into precise interactions for AI assistants and embodied agents. However, existing methods rely on costly specialist segmenters or segmentation-specific adaptations, increasing computation and risking degradation of general vision-language capabilities. Our key insight is that pretrained multimodal representations already contain substantial segmentation-relevant information, and the main challenge is accessing it effectively. We introduce Words to Masks (W2M), a lightweight interface where native visual features retrieve target cues from contextualized text states via spatially adaptive cross-attention, without external segmenters, dedicated SEG embeddings, or attention modifications. Remarkably, training only the decoder with a frozen MLLM achieves 70\% cIoU on referring segmentation, rising to 80\% with full adaptation. Controlled experiments confirm that text-state guidance outperforms SEG-state conditioning, while decoding from native visual features better preserves general vision-language capabilities. Across tasks, W2M matches or surpasses specialist-assisted methods with 83\% fewer added parameters and 87\% lower inference latency than a representative SAM-based baseline, highlighting the potential of pretrained representation readout for accurate, efficient segmentation. All code and model weights will be released to public.

**Key findings**

- **Finding**: 冻结整个 MLLM 只训解码器时 W2M 在 RefCOCO/+/g 上平均 cIoU 达 70.0%，LoRA 适配后 77.5%、全量混合 80.0%，而全文本状态、末 token、平均池化三种冻结读出只有 64.5% 到 65.5%。
- **Inference**: 关键在于用空间自适应交叉注意力读出原生视觉特征而非引入 SEG 嵌入，所以文本状态引导优于 SEG 状态条件化，也更能保住通用视觉语言能力。
- **Recommendation**: 需要像素级 grounding 时不必挂载 SAM 类专用分割器；该方案新增参数比 Sa2VA-8B 少 83%、推理延迟低 87%，且平均 VQA 只降 1.3%，代码与权重已公开。

**Key figures**

*Framework - Words to Masks. (Left) Native image patches selectively retrieve object and relational cues from contextualized text states to predict target masks. (Middle) Pretrained readout reaches 70+%*

![Words to Masks: Pixel Grounding by Reading Out Pretrained MLLM Representations - framework](res/2612.02971_framework.png)

*Result - MLLM segmentation interfaces. Unlike (a) specialist- assisted [28, 84] and (b) specialist-free adaptations [55, 65, 87], (c) our native representation readout connects contextualized text st*

![Words to Masks: Pixel Grounding by Reading Out Pretrained MLLM Representations - result](res/2612.02971_result.png)

**Why this ranks #13**: 证明分割信息本就存在于预训练多模态表征中，无需外挂专用分割器：冻结整个 MLLM 只训解码器即达 70.0% cIoU，全量适配到 80.0%，相对 Sa2VA-8B 新增参数少 83%、推理延迟低 87%，平均 VQA 仅掉 1.3%。

---

### 14. Grasp Any Region v2: Generalist Multimodal Region Experts at Scale

**arXiv**: [2612.03255](https://arxiv.org/abs/2612.03255) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, region-understanding, multimodal-distillation, mask-replay, dual-teacher, [unverified] | **Categories**: cs.CV | **Pages**: 29

**Authors**: Yuhao Wang; Haobo Yuan; Haochen Wang; Yueyi Sun; Yunhai Tong; Lu Qi; Zhaoxiang Zhang; Ming-Hsuan Yang; Jason Li

**Affiliation**: [unverified]

**Abstract**

> Multimodal large language models (MLLMs) describe whole images well but remain unreliable about specific regions, especially in cluttered scenes or across interacting objects. Our conference work, Grasp Any Region (GAR), enables region-level captioning and reasoning via RoI-aligned feature replay. However, its training data contains noisy captions, while the model requires custom vision modules and suffers from catastrophic forgetting of general skills. In this paper, we address these limitations in two steps. First, we present GAR-v2, a dedicated expert for mask-based region understanding. We train it on a 2M regional dataset built by filtering mislabeled or out-of-mask captions and expanding multi-region reasoning data. Then, to avoid custom vision modules and catastrophic forgetting, we distill GAR-v2 into an original general-purpose MLLM, GAR-Lite, via privileged dual-teacher on-policy distillation. GAR-Lite generates responses from boxes and optional crops alone. Frozen GAR-v2 supervises its regional outputs with masks and RoI features, and the original MLLM supervises general prompts. On GAR-Bench, GAR-v2-9B achieves 75.0% on both VQA and captioning, outperforming GAR-8B by 15.1% and 8.3%, respectively. Across 11 general benchmarks, GAR-Lite-9B reaches 81.4%, close to its Qwen3.5-9B backbone at 81.7%, while improving by 12.4% to 21.7% on four region benchmarks to closely match its GAR-v2-9B teacher. Together, GAR-v2 and GAR-Lite offer a practical path to region-level understanding that is both accurate and general. Code, models, and demo are available at https://msalab-pku.github.io/projects/Grasp-Any-Region-v2/index.html.

**Key findings**

- **Finding**: 用掩码过滤掉 DAM 的 40.8% 与 Fine-Grained Dataset-456K 的 34.1% 噪声描述后，干净率从 53.6% 升到 66.0%、无重大缺陷率从 71.3% 升到 83.5%，据此训练的 GAR-v2-9B 在 GAR-Bench 问答与描述上同为 75.0%，比 GAR-8B 高 15.1% 与 8.3%。
- **Inference**: 区域理解的瓶颈一半在脏数据、一半在定制视觉模块造成的灾难性遗忘，所以必须先做专用专家再蒸馏回通用 MLLM，而非直接改通用模型。
- **Recommendation**: 训区域模型应先用掩码校验类别正确性与忠实度过滤描述，再以掩码专家加原 MLLM 做双教师在策略蒸馏；GAR-Lite-9B 在 11 个通用基准 81.4%，四个区域基准提升 12.4% 到 21.7%。

**Key figures**

*Framework - Qualitative comparison among GAR-v1, GAR-v2, and GAR-Lite. (a) Detailed localized captioning, where GAR-v2 substantially reduces category misidentification and mask-external leakage. (b) Mult*

![Grasp Any Region v2: Generalist Multimodal Region Experts at Scale - framework](res/2612.03255_framework.png)

*Result - Overall performance comparison across regional and general multimodal benchmarks. GAR-v2 substantially strengthens the specialized regional expert (right hemisphere), while GAR-Lite transfers*

![Grasp Any Region v2: Generalist Multimodal Region Experts at Scale - result](res/2612.03255_result.png)

**Why this ranks #14**: 解决区域理解的两难：数据带噪且通用能力易遗忘，GAR-v2 先清洗训专家（GAR-Bench 问答与描述同为 75.0%），再用双教师在策略蒸馏回通用 MLLM，通用基准 81.4% 接近骨干 81.7%，四个区域基准反涨 12.4% 到 21.7%。

---

### 15. Looked Up, Not Reconstructed: Vision-Language Models Retrieve Each Box Coordinate at Its Own Decoding Steps

**arXiv**: [2612.03683](https://arxiv.org/abs/2612.03683) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, box-coordinate, attention-analysis, grounding-accuracy, vlm-internals, Alibaba Group | **Categories**: cs.CV | **Pages**: 23

**Authors**: Bo Zeng; Chris Biemann; Xintong Wang

**Affiliation**: Alibaba Group; Universität Hamburg

**Abstract**

> Vision-language models (VLMs) write a bounding box as plain text, yet how each coordinate is produced remains unclear. Existing work assumes that the box is determined before writing and that coordinates come from an image grid reconstructed from the model's position ids. Intervening only during one coordinate's decoding steps, across fifteen models from four families, we find that neither holds. First, each coordinate is determined as it is written: moving its edge in the pixels shifts the coordinate when shown during those steps, not before, overriding a coarse earlier draft; the precise edge is read while it is written. Second, coordinates are read from the vision encoder, not reconstructed by the language model: with pixels fixed, shifting the vision encoder's positional encoding moves the coordinate as predicted, whereas shifting the language model's position ids leaves it unchanged. While writing a coordinate, attention keys find the edge token by its visual features and values read its position. Pre-decoding attention therefore finds the object but misses its edges, and many wrong edges arise when attention lands on the wrong token; whether a coordinate is accurate thus hinges on this search. Comparing where attention lands with the written coordinate flags failed boxes without the ground-truth box at test time (+0.09-0.12 AUROC over digit confidence), and re-encoding the 30% most suspicious boxes on a finer grid recovers 42-50% of the full Acc@0.9 gain.

**Key findings**

- **Finding**: 在四个家族的 15 个模型上只干预单个坐标的解码步骤，坐标中位跟随仅在其解码期间发生的边缘移动达 93%，若只在其解码前移动则仅跟随 1%；Gemma-4-31B 的 x2 由 671 变为 717。
- **Inference**: 坐标是边写边从视觉编码器位置查出来的，而不是语言模型按 position id 重建图像网格，因此移动视觉编码器位置编码会改变坐标、移动语言侧 position id 则毫无影响。
- **Recommendation**: 用注意力落点与写出坐标的一致性可在无真值下标记失败框（AUROC 比数字置信度高 0.09 到 0.12），并把最可疑的 30% 框用更细网格重新编码，可收回 Acc@0.9 完整收益的 42% 到 50%。

**Key figures**

*Framework - A VLM looks up each box coordinate as it writes it. Qwen3-VL-8B, “skater on the left”. (a) Common view: the box is formed, then printed. (b) Our finding: before writing, the model holds a dr*

![Looked Up, Not Reconstructed: Vision-Language Models Retrieve Each Box Coordinate at Its Own Decoding Steps - framework](res/2612.03683_framework.png)

*Result - Only the image seen while a coordinate is written sets it. Gemma-4-31B writes x2 = 671; with the right edge moved (pink) only while x2 is written, 717. Moving the edge only before x2 gives 6*

![Looked Up, Not Reconstructed: Vision-Language Models Retrieve Each Box Coordinate at Its Own Decoding Steps - result](res/2612.03683_result.png)

**Why this ranks #15**: 用解码期干预推翻「先成像再打印坐标」的通行假设，给出可操作的落地检测手段：15 个模型上坐标中位跟随仅在解码期间发生的边缘移动 93%，只跟随解码前移动的 1%，注意力落点与写出坐标比对可让失败框检测的 AUROC 提升 0.09 到 0.12。

---

## LLM / VLM 的 RL 与偏好优化 · `llm_vlm_rl` (5 papers)

5 篇回答 RL 训练里的具体问题。异步训练：348 次运行、8 张 H200 重测表明加上行为策略比值与 clipping 后滞后 2 到 8 步几乎无损（82.2%、83.2%、81.1% 对在线 80.8%），而按版本号或散度丢弃样本会再掉 1.3 到 10.5 点。判定与奖励：Verified_Visual_Search 用 1,759 对正负查询测出 Gemini-3.7-Flash 配对准确率也只有 41.5%，VERVE-Train 把 Qwen3.5-9B 从 20.1% 推到 55.3%；Plan_Step_Factorized_PRM 把 PRM 拆成 plan 与 step 两路标签，Best-of-8 平均 63.4%、多闭合 14.0% 的 oracle 差距。

### 16. Gradient-Aware Scheduling: Coupling Curriculum and Staleness for Async Reinforcement Learning

**arXiv**: [2612.00091](https://arxiv.org/abs/2612.00091) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, async-rl, staleness, off-policy, clipping, divergence, Independent Researcher | **Categories**: cs.AI, cs.LG | **Pages**: 16

**Authors**: Xinyu Zhang

**Affiliation**: Independent Researcher

**Abstract**

> Asynchronous reinforcement learning trains a language-model policy on rollouts produced by older weights. Gradient-Aware Scheduling (GAS) proposed tightening allowed staleness exponentially with task difficulty, arguing that loss curvature grows exponentially. We test this proposal with exact per-sample lag control, held-out evaluation, at least four seeds per main comparison, direct measurements of divergence, gradient alignment and Fisher curvature, and 348 runs on eight H200 GPUs. Three results emerge. (1) Correction matters most: without the behaviour-policy ratio, training collapses to zero pass rate in 7 of 26 runs at lags of 2 to 16 updates; with the clipped ratio, lags up to 8 cost nothing, while lags of 16 to 32 cost 2.5 to 7.7 points of on-policy pass rate and nothing measurable on held-out problems. (2) The allocation intuition survives: at lag 32, making only hard curriculum levels stale costs 5.8 points on those levels, versus 0.6 for easy levels. The mechanism is not curvature: sequence-level divergence grows as $L^{0.98}τ^{1.30}$ with generated tokens $L$ and lag $τ$, while the Fisher spectrum is flat within a small factor where a 39-fold rise was claimed. Lag 4 is free on code but costs 17 points on GSM8K, where divergence is over ten times larger. (3) The remedy fails: in an emulated eight-actor system, every stale-sample rejection rule tested, including GAS, a version cap and a divergence threshold, lowers pass rate by 1.3 to 10.5 points by discarding long responses that drive learning. Keeping all samples matches synchronous training update for update while making updates 1.9 times faster. A 7B model shows the same pattern. The practical recipe is to record behaviour log-probabilities, clip, keep the data, and spend unavoidable lag on short responses.

**Key findings**

- **Finding**: 不做行为策略比值修正时，滞后 2–16 步的 26 次运行中有 7 次在线通过率归零，GSM8K 上滞后 4 步的 4 次运行中 3 次归零。
- **Inference**: 崩溃源于无修正目标的正反馈而非曲率——序列级散度按 D ∝ L^0.98 τ^1.30 增长（R²=0.98），真正吃滞后的是长回复而不是难任务。
- **Recommendation**: 异步 RL 务必记录行为策略 log-probability 并做 clipping，保留全部陈旧样本（各拒绝规则会再掉 1.3–10.5 点），把不可避免的滞后花在短回复上。

**Key figures**

*Framework - Controlled lag, learning rate 10−4. On-policy pass rate over all five levels, mean of four seeds. (a) With the behaviour-policy*

![Gradient-Aware Scheduling: Coupling Curriculum and Staleness for Async Reinforcement Learning - framework](res/2612.00091_framework.png)

*Result - Selective staleness. Final on-policy pass rate when only some samples are trained on at a lag (solid bars: 16 updates; hatched:*

![Gradient-Aware Scheduling: Coupling Curriculum and Staleness for Async Reinforcement Learning - result](res/2612.00091_result.png)

**Why this ranks #16**: 在 1.5B 代码模型上用 348 次运行、8 张 H200 重测异步 RL 的陈旧样本方案：加行为策略比值与 clipping 后滞后 2–8 步几乎无损（82.2%/83.2%/81.1% 对 on-policy 80.8%），而原 GAS 声称的 39 倍曲率增长被实测否定（各水平 Fisher 顶特征值仅 2.2–9.4 倍），故列首位。

---

### 17. VERVE: Verified Visual Search

**arXiv**: [2612.00589](https://arxiv.org/abs/2612.00589) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, visual-search, hallucination, grpo, self-verification, mllm, Technical University of Munich | **Categories**: cs.CV | **Pages**: 45

**Authors**: Rui Xiao; Yiran Huang; Stephan Alaniz; Zeynep Akata

**Affiliation**: Technical University of Munich; Munich Center for Machine Learning (MCML); Helmholtz Munich; LTCI, Télécom Paris, Institut Polytechnique de Paris

**Abstract**

> Recent visual search methods improve perception in high-resolution images, but these gains can come at a cost: reduced ability to recognize when no target satisfies the query (hallucination). We introduce Verified Visual Search (VERVE), a framework for measuring and mitigating this perception-hallucination trade-off. Our VERVE-MCQ benchmark pairs positive visual search queries with minimally edited negative counterparts for which no matching target exists, testing both target identification and query verification. We find that state-of-the-art visual search methods surprisingly underperform their own base models on VERVE-MCQ. To diagnose the root cause, VERVE-Binary simplifies the queries into a yes/no task. Yet the failure persists for open methods, indicating a broader loss of discriminativeness. To tackle this, we propose VERVE-Train, a GRPO-based method that trains models to verify rather than assume target existence, adding negative queries (plain mode) and further on-policy self-verification rewards (OPSV mode). Notably, our trained Qwen3.5-9B surpasses Gemini-3.7-Flash by 13.8% on VERVE-MCQ. Crucially, VERVE-Train effectively reduces hallucinations across six benchmarks and remains competitive on eight perception benchmarks. Furthermore, these improvements broadly extend to seven external benchmarks across tasks, domains, and modalities. Code and data are available at our project page: https://sean-xr.github.io/verve_project/.

**Key findings**

- **Finding**: VERVE-MCQ 上 Gemini-3.7-Flash 配对准确率仅 41.5%（人类 70.5%），Kimi-K3（3T）26.6%，Thyme 2.7%；Vision-OPD 15.6% 比基座 Qwen3.5-9B 的 20.1% 低 4.5 点。
- **Inference**: 失败不是细节看不清而是默认目标存在——把问题简化成 yes/no 的 VERVE-Binary 上开源方法仍只有 55.5–59.5%，说明判别力被搜索专项训练削弱。
- **Recommendation**: 评测 MLLM 视觉搜索时必须成对加入最小编辑的负查询，训练侧用 GRPO 的正确率奖励配覆盖率奖励，并用正确率门控覆盖率以防重复刷分。

**Key figures**

*Framework - Left: Example shows how models succeed on perception questions yet struggle with simple hallucination questions. Middle: Thinking trace of Verve-9B shows it successfully identifies the false*

![VERVE: Verified Visual Search - framework](res/2612.00589_framework.png)

*Result - VERVE-MCQ EXAMPLES sorted by negative edited slots (TARGET, 1-HOP, 2-HOP) Both Qpos (green) and Qneg (red) with their ground-truth choice (same color) are shown, together with model predicti*

![VERVE: Verified Visual Search - result](res/2612.00589_result.png)

**Why this ranks #17**: 用 1,759 对人工校验的正负视觉搜索查询暴露「感知提升、幻觉变差」的权衡：Gemini-3.7-Flash 配对准确率也只有 41.5%，Vision-OPD 15.6% 反而低于基座 20.1%；VERVE-Train 用 GRPO 加负查询与自验证覆盖率奖励，把 Qwen3.5-9B 推到 55.3%、超 Gemini 13.8 点。

---

### 18. Duet-PRM: Factorizing Plan Reliability and Step Correctness in Process Reward Models

**arXiv**: [2612.02167](https://arxiv.org/abs/2612.02167) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, process-reward-model, best-of-n, plan-reasoning, step-supervision, tool-integrated-reasoning, Soochow University | **Categories**: cs.AI, cs.CL, cs.LG | **Pages**: 20

**Authors**: Zhimin Lin; Morunliu Yang; Chen Zhong; Juntao Li; Min Zhang

**Affiliation**: Soochow University; Huawei, 2012 Labs; Harbin Institute of Technology, Shenzhen

**Abstract**

> Process reward models (PRMs) provide fine-grained supervision for multi-step reasoning, but most existing approaches collapse different sources of reasoning failure into a single step-level reward. We identify this issue as plan-step conflation: an incorrect trajectory may arise either from an unreliable plan or from incorrect execution of an otherwise reasonable plan. To address this, we propose Duet-PRM, a generative PRM that separately predicts plan-level reliability and step-level correctness. We construct the required factorized supervision through a fully automated pipeline based on multiple independent executions, without human annotation or auxiliary LLMs. Across four mathematical reasoning benchmarks, the two reward signals provide complementary information, and their combination consistently improves chain discrimination and Best-of-N selection over either component alone. Duet-PRM achieves the highest average Best-of-8 accuracy of 63.4% among the evaluated PRMs, closing 14.0% of the remaining gap between majority voting and oracle accuracy, nearly twice the 7.4% achieved by the strongest competing PRM. Further analysis links higher predicted plan scores to higher reasoning success rates and shows that plan-level evidence can correct selection errors. Beyond post-hoc selection, we further use the two scores to guide replanning and local step repair during generation, improving final-answer accuracy on trajectories with accepted interventions.

**Key findings**

- **Finding**: DUET-PRM 的 Best-of-8 平均准确率 63.4%（随机 54.5%、多数投票 61.7%、oracle 73.8%），闭合剩余差距 14.0%，而 Qwen2.5-PRM-7B 只闭合 7.4%、PRM800K-7B 仅 0.8%。
- **Inference**: 两路信号确实互补——只用 plan 或只用 step 时 OlympiadBench 的 Best-of-8 分别为 40.4 与 41.0，合并后升到 42.7；MATH500 上也从 67.4/67.8 升到 69.6。
- **Recommendation**: 做工具集成推理的候选筛选时，用「多方案 × 多执行」自动生成 plan/step 两路监督并按 α=0.3 加权合并，再用同一对分数驱动重规划与局部步骤修复。

**Key figures**

*Framework - Illustration of plan-step conflation in process reward models. A low unified reward may arise either from an unreliable plan or from incorrect execution of an otherwise sound plan. DUET- PRM*

![Duet-PRM: Factorizing Plan Reliability and Step Correctness in Process Reward Models - framework](res/2612.02167_framework.png)

*Result - Overview of our fully automated pipeline for constructing plan-step factorized supervision. For each problem, multiple plans and independent executions are sampled. Plan-level supervision is*

![Duet-PRM: Factorizing Plan Reliability and Step Correctness in Process Reward Models - result](res/2612.02167_result.png)

**Why this ranks #18**: 把 PRM 的单一分数拆成 plan 可靠性与 step 正确性两个三分量标签，用 4 个方案 × 4 次独立执行自动构造约 52 万条步级监督（无人工标注、无辅助 LLM）；四个数学推理集上 Best-of-8 平均 63.4%，闭合 14.0% 的 oracle 差距，接近最强基线 Qwen2.5-PRM-7B 的 7.4% 的两倍。

---

### 19. DR Tulu 2: Scaling Simulated Environments for Deep Research Agents

**arXiv**: [2612.02821](https://arxiv.org/abs/2612.02821) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, deep-research-agent, long-horizon-rl, simulated-environment, retrieval, grpo, Allen Institute for AI | **Categories**: cs.CL, cs.LG | **Pages**: 32

**Authors**: Zijian Chen; Gonçalo Faria; Jingming Zhuo; Rulin Shao; Shashank Gupta; Dongfu Jiang; Luke Zettlemoyer; Pang Wei Koh; Noah A. Smith; Faeze Brahman; Pradeep Dasigi; Akari Asai

**Affiliation**: Allen Institute for AI; University of Waterloo; University of Washington; Carnegie Mellon University

**Abstract**

> Long-horizon reinforcement learning (RL) for Deep Research agents is challenging to scale. Repeated live web search API calls make long rollouts slow and costly, and synthesizing realistic tasks beyond entity-centric web questions remains difficult. Inspired by automatic environment construction for coding agents, we introduce DR-Anything, a framework that co-designs research tasks and simulated search environments for long-horizon RL. Given a document collection and a small set of seeds, DR-Anything uses a Deep Research agent to synthesize questions and verifiers grounded in the collection, and expands the local search corpus with web pages an agent is likely to issue queries for. We use DR-Anything to construct training environments for general web search, finance, and science. Local retrieval reduces search wait time per rollout 233-fold, enabling substantially higher training throughput without per-query API fees. We observe no sim-to-real gap across the three domains, with agents trained in simulation matching the performance of those trained using live search. Trained entirely in these simulated environments, our model, DR-Tulu2-4B, sets a new state of the art among open Deep Research agents on 9 of 10 diverse benchmarks, outperforming specialized agents nearly 10 times its size and on par with general models nearly 100 times its size.

**Key findings**

- **Finding**: 三个环境（通用 web 1,131 题、金融 100 题、科学 100 题）上的本地检索把搜索等待从 186 秒降到 0.8 秒、每题 API 成本从 4,548 美元降到 17.52 美元，95 分位等待也从 207 秒降到 2.54 秒。
- **Inference**: 先前「本地搜索训练存在 sim-to-real gap」的判断不成立——在三个环境上模拟训练得到 38.2 的 live-web 准确率，反而高于用真实 web 训练的 35.4，瓶颈原本是 API 限流。
- **Recommendation**: 训长程检索/研究 agent 时把任务与搜索环境一起自动构造，并优先用 BM25 这类 CPU 检索器：它比稠密检索器快一个数量级，还能诱导更持久的搜索行为。

**Key figures**

*Framework - Left: Average accuracy over the ten benchmarks in Table 1 against API cost per question (Appendix B); the shaded region contains every point no baseline beats on both. Among the open Deep Res*

![DR Tulu 2: Scaling Simulated Environments for Deep Research Agents - framework](res/2612.02821_framework.png)

*Result - Overview of DR-Anything, on a real example from building the Science environment (Section 3). The seed is a real user query from Asta Scholar QA (Singh et al., 2025), and D0 is a collection o*

![DR Tulu 2: Scaling Simulated Environments for Deep Research Agents - result](res/2612.02821_result.png)

**Why this ranks #19**: 用 DR-Anything 从文档集合加 100 个种子自动生成研究问题、验证器与本地搜索环境，把每条 rollout 的搜索等待从 186 秒压到 0.8 秒（快 233 倍）、API 成本降 260 倍；纯 RL 无 SFT 的 DR-Tulu2-4B 在 10 个 Deep Research benchmark 上平均 49.3，比最强开源 DR agent 的 39.6 高近 10 点。

---

### 20. Grounded Policy Learning for Computer Use Agents

**arXiv**: [2612.04357](https://arxiv.org/abs/2612.04357) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, computer-use-agent, preference-optimization, screen-grounding, counterfactual, gui-agent, KAIST | **Categories**: cs.AI, cs.CL, cs.CV | **Pages**: 23

**Authors**: Hyunseo Yang; Byungwoo Jeon; Jinheon Baek; Jinwoo Shin

**Affiliation**: KAIST; Seoul National University

**Abstract**

> Multi-modal large language models have given rise to computer use agents (CUAs) that perceive screenshots and operate real desktop applications over long horizons. However, these agents frequently take actions that are plausible for the task at hand but not grounded in the given screen. We attribute this behavior to imitation learning on human demonstrations, in which nearly every action has its intended effect. The agent can therefore predict the next action from the instruction and its previous actions without reading the current screen. To address this, we introduce Grounded Policy Learning (GPL), a simple, yet effective reinforcement learning framework that rewards a CUA for actions that match the current screen rather than for actions that are merely plausible for the given task. Specifically, to prevent the agent from earning this reward without reading the screen, GPL first constructs counterfactual state pairs and then trains the agent using the pairs. Each pair keeps the instruction and previous actions the same and contrasts a screenshot and the screen description that the agent writes before acting with a realistic variant. The variant replaces either one sentence of the description with a sentence that describes the previous or next screen, or one interface element in the screenshot with a similar element from another screenshot. We also introduce a new benchmark called CUASense, whose screen sensitivity index measures how much the actions of a CUA change when only the current screenshot is edited. With only 1K AgentNet demonstrations, GPL improves the OSWorld-Verified success rate from 37.6% to 48.0% on Qwen3.5-9B and from 63.6% to 68.3% on UI-Venus-2-9B, while increasing screen sensitivity index from 54.7 to 63.0 on Qwen3.5-9B.

**Key findings**

- **Finding**: 只用 1K 条轨迹、零环境交互与零人工标注，Qwen3.5-9B 的 OSWorld-Verified 成功率从 37.6% 升到 48.0%，UI-Venus-2-9B 从 63.6% 升到 68.3%，SSI 分别从 54.7 升到 63.0、从 72.1 升到 75.5。
- **Inference**: CUASense 的 SSI 与 OSWorld 成功率的跨模型相关系数为 Pearson r=0.72、Spearman ρ=0.63，说明不读屏幕的因果混淆是 GUI agent 失败的一个可测量来源。
- **Recommendation**: 训 GUI agent 时把奖励从「动作成功」换成「动作与截图一致」，并用同一轨迹的真实像素做元素级反事实——只用文本反事实 40.6%、只用图像 41.9%，两者合用才到 48.0%。

**Key figures**

*Framework - Grounded Policy Learning (GPL) and CUASense Benchmark. CUASense evaluates screen sensitivity of CUAs by swapping the latest screenshot and testing whether the action changes (left). CUAs act*

![Grounded Policy Learning for Computer Use Agents - framework](res/2612.04357_framework.png)

*Result - Overview of GPL. (a) Each step of a demonstration is annotated with a screen description, a list of statements about the current screen. (b) A text counterfactual differs from the screen des*

![Grounded Policy Learning for Computer Use Agents - result](res/2612.04357_result.png)

**Why this ranks #20**: 把「动作是否与当前屏幕一致」变成可训练奖励：从 1K 条 AgentNet 轨迹构造文本与图像反事实对并用 DPO/mDPO 训练，Qwen3.5-9B 的 OSWorld-Verified 成功率从 37.6% 升到 48.0%（+10.4 点），屏幕敏感度指数 SSI 从 54.7 升到 63.0。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- llm_vlm axis final count: 20
- Wild-cards in this axis: 0
- Figure assets: 2026-12-03/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-03_llm_vlm_entry.md`.
