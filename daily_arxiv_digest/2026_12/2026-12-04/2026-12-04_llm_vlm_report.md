# Mine Arxiv Daily Digest - 2026-12-04 (LLM / VLM 与其强化学习 Axis, 20 papers)

**Generated**: 2026-12-04 23:00 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-11-30,2026-12-01,2026-12-02,2026-12-03 (announced 2026-12-04 01:00 UTC)

**Batch window**: 2026-11-29T19:00:00Z .. 2026-12-03T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: llm_vlm (20 papers, base 18, cap 20)

**Directions**: llm_core (10), vlm_core (5), llm_vlm_rl (5)

**Selection**: 20 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 大语言模型与视觉语言模型的设计、推理、agent、效率与上下文工作，以及面向 LLM / VLM 的 RL 与偏好优化、奖励模型

**Wild-card**: 0 篇 —— llm_core 722 篇、vlm_core 412 篇、llm_vlm_rl 116 篇够格候选远超本轴 20 个席位，其中 llm_vlm_rl 有 15 篇 rel≥9 而只拿到 5 篇；本轴已撞到 axis 上限 20，没有启用任何补位名额。

本轴 20 篇撞到 axis 上限 20，结构是 llm_core 10 篇（基准 8）、vlm_core 5 篇（基准 5）、llm_vlm_rl 5 篇（基准 5）。llm_core 超基准 2 个名额，由本轴 axis_surplus = 2 承接。本轴主线是「先把尺子量出来」：One Construct, Many Names 用 53,413 条准则证明只改准则命名就能打乱 LLM judge 排序。

---

## LLM 核心（架构 / 推理 / agent / 效率 / 上下文） · `llm_core` (10 papers)

10 篇里最扎实的是「先把尺子量出来」。评测：One Construct, Many Names 用 53,413 条准则证明，只改准则命名就能打乱 LLM judge 的排序，改写整段 prompt 反而影响更小；FantasticML 把 48 个 ML 前沿任务逐个专家把关，模型在 45/48 个任务上已超人类最好方法，但普遍广度大于深度。推理效率：DStreamer 让扩散 drafter 复用目标模型 KV 缓存，64 到 1024 并发下吞吐最高 3.8 倍、在线 RLVR 加速 1.93 到 2.15 倍；PreLat 用发送方一次 prefill 的隐状态当跨模型族消息，延迟比 128 token 文本低 8.2 到 9.0 倍。数据：ReleaseSynth 把版本发布拆成训练任务，Qwen3.6-27B 在 DeepSWE v1.1 从 13.3% 提到 33.3%。

### 1. SelfQuant: How Language Models Quantize Themselves Under a Fixed Memory Budget

**arXiv**: [2611.40586](https://arxiv.org/abs/2611.40586) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, self-quantization, mixed-precision, kl-divergence, post-training-quantization, llm-compression, [unverified] | **Categories**: cs.AI, cs.CL, cs.LG | **Pages**: 13

**Authors**: Linghua Zhang; Yunhe Li

**Affiliation**: [unverified]

**Abstract**

> Recent systems that design quantization for large language models rely on outside help, such as a frontier coding agent. We ask whether a model can compress itself with no stronger model, API, teacher or gold label in the loop, and study this as fixed-budget self-quantization. In SelfQuant, the frozen BF16 model is the only intelligence: starting from its own BF16 weights, eight independent sessions of the model per generation measure those weights with tools and write programs that return mixed-precision configurations over 2, 3, 4, 8 and 16 bits, stored in no more bytes than uniform 4-bit weight quantization. Each candidate is exported as a real low-bit checkpoint and scored by its KL divergence from the BF16 model on 256 of the model's own reasoning traces; the lowest score below the incumbent's is accepted. On Qwen3.8-27B, five generations lower this KL by 26.5%, from 0.003956 to 0.002908, 10.9% below uniform 4-bit GPTQ. At 3.88 bits per linear weight on average, the self-quantized model reaches 80.11% avg@16 on AIME24 and AIME25, 97.5% of the BF16 model's 82.19% and above uniform 4-bit GPTQ (79.27%), AWQ-lite (78.96%) and RTN (74.48%) on both sets.

**Key findings**

- **Finding**: 在 Qwen3.8-27B 上 5 代自量化把相对 BF16 的 KL 从 0.003956 降到 0.002908，累计下降 26.5%，比均匀 4-bit GPTQ 低 10.9%；线性权重平均 3.88 bit 时占 17.38 GiB，而 BF16 占 50.96 GiB。
- **Inference**: 只靠模型自身 256 条推理轨迹打分就能自动搜索出量化配置，说明「量化方案设计需要一个更强的外部代理」并非必要条件。
- **Recommendation**: 复现时按固定预算搭好流程——每代 8 路并行会话、2/3/4/8/16 bit 候选、256 条固定参考轨迹逐个导出真实低比特 checkpoint 再按 KL 排序。

**Key figures**

*Framework - One generation of SELFQUANT. The editor reads the incumbent’s KL to M0 and the archive of every earlier candidate (Observe); eight independent sessions of the frozen M0 with self-measurement*

![SelfQuant: How Language Models Quantize Themselves Under a Fixed Memory Budget - framework](res/2611.40586_framework.png)

*Result - Best candidate KL per generation on the 256 fixed reference traces (lower is better); each was accepted as the new incumbent. Dashed: uniform 4- bit GPTQ.*

![SelfQuant: How Language Models Quantize Themselves Under a Fixed Memory Budget - result](res/2611.40586_result.png)

**Why this ranks #1**: 冻结的 BF16 模型是环里唯一的智能体：每一代用 8 个独立会话产出 2、3、4、8、16 bit 的混合精度配置，再用自己 256 条推理轨迹的 KL 择优；5 代把 KL 从 0.003956 降到 0.002908（累计 -26.5%），平均 3.88 bit 就拿到 AIME24/AIME25 的 80.11% avg@16。

---

### 2. Fantastic ML Discoveries and Where to Find Them: Expert-Verified Evaluation of Agents at the Frontier of ML Research

**arXiv**: [2612.03329](https://arxiv.org/abs/2612.03329) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, ml-research-benchmark, expert-verified, agent-evaluation, reward-hacking, scientific-discovery, University of California | **Categories**: cs.LG | **Pages**: 107

**Authors**: Bohan Lyu; Hengyu Fu; Zhifei Li; Siqiao Huang; Jiaru Zhang; Fang Wu; Wenduo Cheng; Wenkun He; Zichen Wang; Ji Xie; Shuaike Shen; Bingda Tang

**Affiliation**: University of California, Berkeley; NVIDIA; Princeton University; Carnegie Mellon University; Stanford University

**Abstract**

> Large language models (LLMs) now make superhuman progress in fields with reliable verification, like mathematics and theoretical computer science. In empirical machine learning (ML), LLMs have not yet made such a breakthrough, because the field lacks trustworthy verification of progress. Benchmarks for AI-driven ML research have proliferated, but many are built automatically or by crowdsourcing, with limited involvement and validation by domain experts, and recent audits report issues in many of them. We introduce FantasticML, an expert-verified benchmark at the active frontier of ML research, with 48 tasks whose questions are among the most significant and active across its subfields in 2026. Each task re-establishes the frontier of its field by reproducing the competing methods up to the current state of the art. Its environment tests generalization and transfer, lets an agent change anything the question concerns and withstands reward hacking. At least two experts from the relevant field are deeply involved in every aspect of each task, holding it to the field's own standards. We also propose the first scoring rule that models how a research field actually progresses without heuristic anchors. Our results show that frontier LLMs develop methods that outperform the human state of the art on nearly every task. Expert review finds some non-trivial improvements and a few new mechanisms. Most methods, however, show breadth more than depth, exploiting existing techniques without diagnosing why existing methods fall short. All tasks still leave ample headroom above these methods, and we will maintain FantasticML as an open, living benchmark that tracks progress on each research question. To facilitate more efficient model development, we also develop FanML-Alchemy, a lightweight question-answering dataset that predicts a model's performance without agent runs.

**Key findings**

- **Finding**: 评测 7 个前沿 LLM 作为 coding agent，48 个任务中有 45 个至少有一个模型超过最好的人类方法，专家复核后找到若干真实改进与新机制。
- **Inference**: 专家把关加上「先复现人类 SOTA 再让 agent 攻」的基线设定足以暴露经验 ML 的真实前沿，但模型方法普遍广度大于深度，说明它们在复用既有技巧而非诊断现有方法为何失效。
- **Recommendation**: 把它当活基准持续跟踪各研究问题的进展，同时用 FanML-Alchemy 这类问答数据先筛模型，避免为每个任务付出完整 agent rollout 的代价。

**Key figures**

*Framework - The 48 FantasticML tasks, each with a few of its reference methods.*

![Fantastic ML Discoveries and Where to Find Them: Expert-Verified Evaluation of Agents at the Frontier of ML Research - framework](res/2612.03329_framework.png)

*Result - Reproduced methods and settings per task, with dashed curves marking their product.*

![Fantastic ML Discoveries and Where to Find Them: Expert-Verified Evaluation of Agents at the Frontier of ML Research - result](res/2612.03329_result.png)

**Why this ranks #2**: 面向 2026 年经验机器学习活跃前沿的专家验证基准：48 个任务全部由至少两位相关领域专家深度参与，并复现当前人类最好方法作为基线；7 个前沿 LLM 作为 coding agent 评测，其中 45/48 个任务至少有一个模型超过人类最好方法，但所有任务仍留有明显 headroom。

---

### 3. ENCORE: Private Retrieval Beyond Vector Similarity

**arXiv**: [2612.03596](https://arxiv.org/abs/2612.03596) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, private-information-retrieval, cross-encoder-reranking, quantized-embedding, reranking, ndcg, Hanyang University | **Categories**: cs.CR, cs.IR | **Pages**: 24

**Authors**: Yunki Kim; Sunpill Kim; Hyunjung Son; Jae Hong Seo

**Affiliation**: Hanyang University; Sookmyung Women's University

**Abstract**

> Information retrieval (IR) is widely used to obtain information relevant to a query, and a query reveals what its user intends to do; in retrieval-augmented generation (RAG), every user prompt becomes such a query. Private retrieval (PR) hides the query from the IR server, but so far at a large cost in retrieval quality: with the same encoder, Tiptoe, PACMANN and PILLAR reach only 30-47%, 54-77% and 73-91% of the nDCG@10 of non-private exhaustive search on seven text corpora. All three decide their final order by vector similarity. IR systems, in contrast, generally add a second stage that reranks the candidates with a stronger scorer, such as a cross-encoder, and adding such a stage to an existing PR protocol is not enough, since its candidates miss too many relevant documents. This paper presents ENCORE, a two-stage PR protocol that selects candidates with quantized embedding vectors and reranks them with a cross-encoder; the client fetches the records of both stages through private information retrieval (PIR). Because ranking is the cross-encoder's job, finer quantization buys almost nothing: on NQ, raising the bit budget from one to four bits per dimension lifts ANN recall@10 from 73.4% to 90.0% and moves final nDCG@10 by at most 0.75 points. With two bits, the first-stage database is 12.6-13.0 times smaller than at full precision, and ENCORE reaches 94-109% of the nDCG@10 of non-private exhaustive search on the seven text corpora. Across these corpora, of up to 32.9M passages, and two cross-modal workloads, ENCORE has the highest nDCG@10 on eight of the nine, even when the same cross-encoder reranks the other protocols' candidates. On the text corpora and costed on the same PIR, the two protocols closest to it in quality need 2.8-31.7 times its communication and 1.0-14.5 times its server computation.

**Key findings**

- **Finding**: NQ 上把每维比特预算从 1 bit 提到 4 bit 只让 ANN recall@10 从 73.40% 升到 89.97%，最终 nDCG@10 变动最多 0.75 点；2 bit 时一阶段库比全精度小 12.6–13.0 倍。
- **Inference**: 既然最终排序是 cross-encoder 的活，一阶段量化只需够选出可重排的候选，加比特预算的边际收益很低，所以瓶颈原本在候选召回而非向量精度。
- **Recommendation**: 部署时把预算花在 cross-encoder 重排与 PIR 通信上，先用 2 bit 的 SAQ 一阶段召回再本地重排，并在同一 PIR 上公平比较其他协议。

**Key figures**

*Framework - Top-ranked image for two AToMiC text-to-image queries after the same reranker, jina-reranker-m0, orders each system’s top 32 images (Section 6.3). Frames give the NIST judgment: green for re*

![ENCORE: Private Retrieval Beyond Vector Similarity - framework](res/2612.03596_framework.png)

*Result - Correctness (top) and security (bottom) experiments for batch PIR. In the security experiment, the adversary A adaptively makes at most 𝑄BatchPIR queries to Q𝑏, each with a pair of index seq*

![ENCORE: Private Retrieval Beyond Vector Similarity - result](res/2612.03596_result.png)

**Why this ranks #3**: 两阶段私有检索协议：先用量化嵌入经 PIR 取候选，再在客户端用 cross-encoder 重排；2 bit 时一阶段库比全精度小 12.6–13.0 倍，在 7 个文本语料上 nDCG@10 达到非私有穷举搜索的 94–109%，通信量比质量最接近的两个协议省 2.8–31.7 倍。

---

### 4. One Construct, Many Names: Synonyms Yield Divergent LLM Judgements

**arXiv**: [2612.00597](https://arxiv.org/abs/2612.00597) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, llm-judge, evaluative-lexicon, register-shift, prompt-sensitivity, evaluation-criteria, Stanford University | **Categories**: cs.AI, cs.CL | **Pages**: 44

**Authors**: Alexander Spangher; Daniel E. Ho; Sanmi Koyejo; Diyi Yang

**Affiliation**: Stanford University

**Abstract**

> LLM judges are often guided by prompts, constitutions and rubrics that verbalize normative criteria. Criteria can be coded in different dialects, formats and registers based on social group (Biber, 1988). Prior work tests LLM judges on paraphrased prompts and rubrics, but not on the different names communities use for the same criterion. We present the first large-scale analysis of evaluative lexicons across 11 creative domains (e.g., journalism, science, comedy, etc.): 53,413 criteria mined to saturation from online rubrics, professional guidance and community rules, drawn from texts spanning from ~350 BCE (in translation) to the present. We present three findings: (1) Register (i.e. formality of wording) differs by source: the rules communities write for themselves are worded less formally than criteria from institutional sources. (2) LLMs asked to name criteria speak at or above that institutional register, in every model tested; i.e. when one LLM writes a prompt for another, as in agentic pipelines, the criteria more often arrive in the formal register. (3) Naming choice (i.e. which of a construct's surface forms a rubric uses) changes what a judge measures: swapping only the name between register variants disrupts a judge's rankings while paraphrasing the entire surrounding prompt with the name held fixed does not. The register an agent chooses when it instructs another agent can therefore measurably change the agent's behavior. We release lexicon, source corpora, and silver labels as a dataset for studying coded evaluative knowledge across tasks.

**Key findings**

- **Finding**: 在 11 个创作领域共挖掘 53,413 条评价准则，覆盖从约公元前 350 年到当代的文本；把某条准则换成同一构念的另一种命名后，judge 标签偏移约一半。
- **Inference**: LLM 互相写 prompt 的 agent 流水线里，语体选择会直接改变评判结果，而这种改变比整体改写 prompt 更隐蔽也更难被评测者察觉。
- **Recommendation**: 做 agent 评测时应固定准则的命名与语体，并把同义名替换当作对照实验，用来估计评测的构念效度。

**Key figures**

*Framework - We collect 53k articulations of evaluative cri- teria (shown above as surface forms) from ∼350 BCE to the present and across 11 tasks (e.g. humor, shown here; journalism, math) and cluster t*

![One Construct, Many Names: Synonyms Yield Divergent LLM Judgements - framework](res/2612.00597_framework.png)

*Result - Norm specificity across eleven domains: the share of criteria that are general (travel across contexts: “the work should have a good style”), specific (document-particular rules: “the study*

![One Construct, Many Names: Synonyms Yield Divergent LLM Judgements - result](res/2612.00597_result.png)

**Why this ranks #4**: 首次大规模分析 11 个创作领域的评价性词表：从在线 rubric、专业指南与社区规则挖掘到饱和，共 53,413 条准则，文本跨度从约公元前 350 年到当代；关键结论是只替换同一构念的命名就会打乱 judge 的排序，而改写整段 prompt 反而影响更小。

---

### 5. ReleaseSynth: Scaling Data from Software Evolution for Long-Horizon Coding Agents

**arXiv**: [2612.01824](https://arxiv.org/abs/2612.01824) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, code-agent, data-synthesis, release-transition, long-horizon-task, sft-data, Chinese University of Hong Kong | **Categories**: cs.AI, cs.CL, cs.SE | **Pages**: 21

**Authors**: Man Ho Lam; Chaozheng Wang; Zongjie Li; Ting Peng; Yulun Wu; Hange Liu; Jen-tse Huang; Terry Yue Zhuo; Michael R. Lyu

**Affiliation**: The Chinese University of Hong Kong; Vera Praxis Lab; Independent Researcher; Johns Hopkins University; Shanghai Jiao Tong University

**Abstract**

> As coding-agent evaluation expands from issue resolution to long-horizon software development, existing training tasks mostly focus on single pull requests or small units of code. Software releases capture development at a coarser grain and highlight core features, but a whole version transition is too large to serve as a training task. We introduce ReleaseSynth, a pipeline that decomposes version transitions into individual changes, extracts the feature seeds, and synthesizes them into executable training tasks. From 8,604 transitions in 6,062 repositories, we use ReleaseSynth to construct 45,262 tasks whose reference solutions have a median of 400 changed lines across 7 files. Using DeepSeek-V4.1-Flash-1017 with Claude Code as a teacher, we successfully roll out 19,461 of these tasks. Fine-tuning Qwen3.6-27B, Qwen3.6-35B-A3B, and Qwen3.8-27B on them improves all three on DeepSWE v1.1, with Qwen3.6-27B rising from 13.3% to 33.3% (+20.0 pp). Training on feature implementation also improves Qwen3.6-27B on SWE-Bench Pro v2 (+12.1 pp), Terminal-Bench 2.1 (+12.6 pp), and NL2Repo-Bench (+10.5 pp), surpassing base Qwen3.8-27B. Code is available at https://github.com/DonaldLamNL/ReleaseSynth

**Key findings**

- **Finding**: 从 8,604 次版本迁移合成 45,262 个可验证任务，其中 19,461 条被 teacher 成功 rollout；进入训练集的部分参考解中位改动 225 行，约为对比数据集的 1.6 倍。
- **Inference**: 现有编码 agent 训练任务多停留在单个 PR 或小段代码，而发布级特征粒度更粗、无法直接当任务，先拆解再做成可执行验证是把它转成训练信号的关键一步。
- **Recommendation**: 需要长程编码训练数据时可直接复用这套迁移拆解流程，并注意 19,461 条训练实例中有 2,541 条（13.1%）至少发生过一次上下文压缩。

**Key figures**

*Framework - Overview of RELEASESYNTH: synthesizing feature tasks from version transitions for SFT.*

![ReleaseSynth: Scaling Data from Software Evolution for Long-Horizon Coding Agents - framework](res/2612.01824_framework.png)

*Result - Dataset coverage, reference-patch sizes, and trajectory lengths of RELEASESYNTH. (b) includes all 8,604 transitions yielding verified tasks. (e) and (f) show lengths before splitting and aft*

![ReleaseSynth: Scaling Data from Software Evolution for Long-Horizon Coding Agents - result](res/2612.01824_result.png)

**Why this ranks #5**: 把版本级发布拆成可执行训练任务：从 6,062 个仓库的 8,604 次版本迁移合成 45,262 个任务，参考解中位改动 400 行、跨 7 个文件；用 Claude Code 当 teacher 跑通 19,461 条后微调，Qwen3.6-27B 在 DeepSWE v1.1 上从 13.3% 升到 33.3%（+20.0 pp）。

---

### 6. PreLat: Prefill States as Latent Messages Between Model Families

**arXiv**: [2612.02983](https://arxiv.org/abs/2612.02983) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, latent-communication, cross-family-interface, prefill-state, perceiver-encoder, multi-hop-qa, Computer Science | **Categories**: cs.CL | **Pages**: 39

**Authors**: Zhen Lei; Jingyang He; Xin Shu; Ang Li

**Affiliation**: Department of Computer Science, Florida State University

**Abstract**

> Language models in multi-model systems usually exchange text, which any model can read but which must be decoded token by token. Latent channels avoid decoding, yet existing cross-family designs are typically trained per model pair, modify receiver internals, or keep most of their gains when messages are swapped with another example's. We present PreLat, a cross-family interface that builds messages directly from a sender's single question-conditioned prefill pass: a Perceiver-style encoder compresses the prefill states into latent slots, and a receiver-specific linear reader maps them into the input embeddings of a frozen receiver from another family. We train it by distilling the receiver's answers under the sender's best written candidate, so text guides training but is never decoded at inference. In multi-hop QA where only the sender sees the evidence (Llama-3.2-3B -> Gemma-3-4B), PreLat's gains depend on message content (35-64 F1 are lost when messages are swapped); it outperforms the base sender's text on HotpotQA, MuSiQue and 2WikiMultiHopQA and matches or exceeds text senders fine-tuned on the same messages, at 8.2-9.0x lower median single-request latency than 128-token text. Because the two sides are decoupled, a new model joins at O(1) training cost by training only its own interface: with new senders (Phi, Gemma, Falcon) and receivers (Mistral, Llama, OLMo), the nine pairs never trained together recover 0.72-0.88 of the text gain on held-out test splits, and training a new sender against a fixed two-model panel improves its link to receivers outside the panel at matched training steps in all four tests. Prefill states thus provide fast, reusable messages for cross-family information transfer.

**Key findings**

- **Finding**: 多跳 QA 中替换 PreLat 的消息会损失 35–64 个 F1，说明增益确实来自消息内容；其延迟比 128 token 文本消息低 8.2–9.0 倍，9 个从未联合训练的模型对可恢复文本增益的 0.72–0.88。
- **Inference**: 隐状态消息天然带内容绑定，因为它直接来自被提问条件化的 prefill，而不是事后生成的文本摘要，所以接口也能被拆成两侧独立训练的部件。
- **Recommendation**: 要把不同厂商的模型串起来时，用 PreLat 式接口只训练新模型自己的读出层，其余双方保持冻结，不必重训整个发送方–接收方对。

**Key figures**

*Framework - Text decoding versus one prefill pass. (a) PreLat: the sender reads the evidence c and question q in one prefill pass; an encoder*

![PreLat: Prefill States as Latent Messages Between Model Families - framework](res/2612.02983_framework.png)

*Result - Task gains can survive message substitution. For each*

![PreLat: Prefill States as Latent Messages Between Model Families - result](res/2612.02983_result.png)

**Why this ranks #6**: 用发送方一次问题条件化 prefill 的隐状态直接构造跨模型族消息：Perceiver 式编码器压成 latent slots，接收方专属线性读出映射进冻结接收者的输入嵌入；在只有发送方看到证据的多跳 QA 上，中位单请求延迟比 128 token 文本消息低 8.2–9.0 倍。

---

### 7. DLA: Decomposed Latent Attention for Looped Language Models

**arXiv**: [2612.02990](https://arxiv.org/abs/2612.02990) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, kv-cache-compression, looped-transformer, memory-reduction, contrast-codes, test-time-compute, Huawei Technologies | **Categories**: cs.CL | **Pages**: 12

**Authors**: Zhenhe Wu; Weihua He; Xinlai Kang; Yaping Jin; Haoyu Wang; Hanlin Xu; Weizhe Lin; Yonghan Dong; Yihang Lou; Xianjie Wu; Yaoyuan Wang; Jie Hu

**Affiliation**: Huawei Technologies; Peking University; Beijing Information Science & Technology University

**Abstract**

> Looped language models increase test-time computation by repeatedly applying shared Transformer layers, but storing key-value (KV) states from multiple loops introduces substantial inference memory overhead. We introduce Decomposed Latent Attention (DLA), which stores the full-dimensional mean across loops and compresses the remaining variation into low-dimensional contrast codes. Each loop reconstructs its historical KV states on demand. To address the discrepancy between parallel training and token-sequential inference, we further introduce DLA-SW, a sliding-window variant that retains exact KV states for recent tokens and completed compressed codes for distant history. When the training block fits within the window, block-parallel training preserves the cache dependencies of tokenwise decoding on the same prefix. DLA and DLA-SW are trained with the task loss only, without additional reconstruction supervision. We evaluate DLA and DLA-SW on Ouro-1.4B-Thinking and Huginn-3.5B across MATH-500, MBPP+, and QASPER using fixed cache hyperparameters. Averaged over these six settings, DLA reduces resident memory by 23.5% relative to LLA, while DLA-SW reduces by 15.2% relative to HLA. Across all twelve paired comparisons, the DLA variants improve task scores by 2.29 points on average.

**Key findings**

- **Finding**: 在 Ouro-1.4B-Thinking 与 Huginn-3.5B 的 MATH-500、MBPP+、QASPER 六种设置上，DLA 相对 LLA 降 23.5% 常驻显存、DLA-SW 相对 HLA 降 15.2%，12 组配对平均高 2.29 分；Huginn/MATH-500 下 FullKV 峰值达 44.00 GiB。
- **Inference**: 跨 loop 的 KV 共享一个强均值分量，残差主要落在低维子空间，所以把它压成对比码几乎不损精度，循环计算的冗余主要来自这一层。
- **Recommendation**: 在 looped LM 上优先试「均值 + 对比码」这种可重构压缩，需要长上下文时用 DLA-SW 滑窗版本并保证训练块落在窗口内。

**Key figures**

*Framework - Overview of DLA. For each token, layer, and KV head, DLA decomposes the loop trajectory into a full-dimensional shared mean and compact codes for contrasts across loops. The mean is stored d*

![DLA: Decomposed Latent Attention for Looped Language Models - framework](res/2612.02990_framework.png)

*Result - Decomposed Latent Attention. (a) The mean bypasses the bottleneck. Each contrast has a learned encoder and decoder, and row r of the fixed basis mixes the decoded contrasts for loop r. (b) A*

![DLA: Decomposed Latent Attention for Looped Language Models - result](res/2612.02990_result.png)

**Why this ranks #7**: 针对循环语言模型多轮存储 KV 的显存开销，把跨 loop 的键值分解为全维共享均值加低维对比码并按需重建；相对 LLA 常驻显存降 23.5%、DLA-SW 相对 HLA 降 15.2%，12 组配对比较的任务分平均高 2.29 分，且只用任务损失训练。

---

### 8. DStreamer: Acceptance-Aligned Diffusion Streaming for High-Throughput Serving and Online RLVR

**arXiv**: [2612.04814](https://arxiv.org/abs/2612.04814) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, speculative-decoding, diffusion-drafter, online-rlvr, serving-throughput, acceptance-alignment, Apple | **Categories**: cs.CL | **Pages**: 32

**Authors**: Nikhil Bhendawade; Chris Bartels; Lokesh Boominathan; Seyed Mohsen Moosavi Dezfooli; Moin Nabi; Irina Belousova

**Affiliation**: Apple

**Abstract**

> Long-form generation is increasingly the dominant cost in high-throughput LLM serving and online reinforcement learning with verifiable rewards (RLVR). Speculative decoding increases token progress per target-model invocation by verifying multiple proposals in parallel, but at throughput-oriented batch sizes its effectiveness depends on keeping proposal and state overhead low as concurrency and context grow. Online RLVR adds a distinct challenge: as the target policy changes during training, a drafter calibrated once can become progressively stale. We introduce DStreamer, a lossless speculative decoding framework with a single-pass diffusion-based in-model adapter that reuses the target model's cached KV state and requires no separate draft KV cache. DStreamer warm-starts the adapter with consistency distillation, then optimizes proposal paths with an acceptance-aligned reinforcement-learning objective under autoregressive verification, directly targeting the prefix-sensitive criterion that determines speculative utility. We evaluate DStreamer in the throughput-oriented regimes where speculative decoding is most constrained by proposal and state overhead: continuous-batched serving, long-form generation, and synchronous online RLVR. Across Qwen and GPT-OSS models, DStreamer expands the serving frontier under concurrencies 64-1024, outperforming DFlash and EAGLE-3 throughout the evaluated range and reaching up to 3.8x higher aggregate throughput than autoregressive decoding at matched per-request rate, while requiring no separate draft KV cache. DStreamer++ extends acceptance-oriented training to evolving policies while preserving exact on-policy rollouts, achieving 1.93-2.15x end-to-end RLVR speedup across Qwen3-4B, 8B, and 14B under synchronous 8xH100 training, while preserving final policy quality.

**Key findings**

- **Finding**: 在并发 64–1024 的连续批处理区间内全面超过 DFlash 与 EAGLE-3，同等每请求输出速率下整体吞吐最高为自回归解码的 3.8 倍；代表性 Qwen3-4B RLVR 运行中生成占单步墙钟时间的 94.5%。
- **Inference**: 吞吐受限时瓶颈在提案与状态开销，而在线 RLVR 还会让一次校准好的 drafter 随策略更新迅速失效，接受率对齐的训练目标恰好同时处理这两件事。
- **Recommendation**: 部署前先用接受率对齐目标预热 drafter，并在策略持续更新的在线 RLVR 中保持 on-policy rollout，避免提案分布与当前策略脱节。

**Key figures**

*Result - Generation bottlenecks in online RLVR. (a) Batched autoregressive rollout remains bandwidth-bound at long context. (b) Generation accounts for 94.5% of step time in a representative Qwen3-4B R*

![DStreamer: Acceptance-Aligned Diffusion Streaming for High-Throughput Serving and Online RLVR - result](res/2612.04814_result.png)

**Why this ranks #8**: 单趟扩散适配器复用目标模型的 KV 缓存、不需要独立 draft KV 缓存，先用一致性蒸馏热启动、再以「接受率对齐」的强化学习目标优化提案路径；在 64–1024 并发下整体吞吐最高达自回归解码的 3.8 倍，同步 8×H100 训练下给 Qwen3-4B/8B/14B 的 RLVR 带来 1.93–2.15 倍端到端加速。

---

### 9. CHALICE: Hardware-Legal Code and Scale Optimization for FP4 Quantization

**arXiv**: [2612.04850](https://arxiv.org/abs/2612.04850) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, fp4-quantization, mxfp4, nvfp4, post-training-quantization, scale-optimization, Qwen Business Unit of Alibaba | **Categories**: cs.LG | **Pages**: 18

**Authors**: Hongyaoxing Gu; Keke Li; Zhuoyuan Wu; Hengrui Ma; Ruilin Hu; Jun Zhang; Xinle Du; Jie Zhang; Wei Zhang; Yue Li; Mingcheng Wan

**Affiliation**: Qwen Business Unit of Alibaba

**Abstract**

> Post-training quantization (PTQ) compresses large language model weights to 4 bits, sharing one low-precision scale across a small block in MXFP4 and NVFP4: E8M0 for MXFP4, E4M3 plus an FP32 multiplier for NVFP4. That scale cannot be optimized continuously and rounded afterwards, because a new scale moves the boundary that decides the codes and new codes move the best scale. We present \textbf{CHALICE}, which optimizes the deployable configuration---codes, stored scales, and global multiplier---under one frozen quadratic objective on the layer output, for symmetric and asymmetric calibration alike. Existing PTQ algorithms generate candidates; one criterion accepts them. The global multiplier is solved in closed form per candidate, an incremental verifier scores candidates exactly at a cost quadratic in the move support rather than in the layer, and a coupled sweep over codes and scales returns an $\varepsilon$-locally optimal configuration on a declared neighborhood. Across ten model--format blocks (three Qwen, two Llama-3.1), perplexity stays within 0.09 of the strongest baseline in eight, and CHALICE leads the average in four blocks and AIME25 in three, by up to 2.6 points on Qwen3.5-9B at NVFP4; an ablation there lowers calibration layer loss from 3.82 to 3.13 and WikiText-2 perplexity from 9.28 to 8.81.

**Key findings**

- **Finding**: 在三款 Qwen 与两款 Llama-3.1 共 10 个 model–format block 上，困惑度在 8 个 block 里与最强基线相差不超过 0.09，平均分在 4 个 block 领先、AIME25 在 3 个 block 领先，Qwen3.5-9B 的 NVFP4 最高领先 2.6 分。
- **Inference**: scale 本身是离散坐标且与码互相耦合，把二者解耦求解会让解偏离层损失 1.71–2.60 倍（attention）乃至 4.69–11.92 倍（路由路径）。
- **Recommendation**: 复现 FP4 量化时按「codes + stored scales + global multiplier」联合求解，并注意全局乘子一改就会移动决定码的舍入边界。

**Key figures**

*Framework - One stored scale is a discrete coordinate. In each 16-weight region the BF16 optimum falls be- tween two adjacent E4M3 values, and that choice is the rounding boundary: the same 16 weights*

![CHALICE: Hardware-Legal Code and Scale Optimization for FP4 Quantization - framework](res/2612.04850_framework.png)

*Result - Frozen 𝛼flips the ranking. Region 𝐵 wins at a frozen 𝛼frz, region 𝐴at its own 𝛼∗.*

![CHALICE: Hardware-Legal Code and Scale Optimization for FP4 Quantization - result](res/2612.04850_result.png)

**Why this ranks #9**: 把后训练量化真正要部署的配置（码、存储 scale、全局乘子）放在同一个冻结的二次目标下联合优化，对称与非对称校准都适用；在 5 个模型、两种格式共 10 个 model–format block 上困惑度与最强基线差距不超过 0.09，Qwen3.5-9B 的 NVFP4 上 AIME25 最高领先 2.6 分。

---

### 10. The Budget Decides the Drafter: Cross-Entropy Rates for Speculative Decoding

**arXiv**: [2612.04869](https://arxiv.org/abs/2612.04869) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, speculative-decoding, drafter-sharpness, acceptance-rate, serving-budget, temperature-power, University of Melbourne | **Categories**: cs.CL, cs.IT, cs.LG | **Pages**: 67

**Authors**: Taiheng Pan

**Affiliation**: The University of Melbourne

**Abstract**

> Speculative decoding lets a small drafter propose tokens that a large target model verifies without changing its output distribution. Serving systems run one drafter at budgets from three-token chains to trees of hundreds of nodes, yet drafters are trained and compared with a single number. We show that the right number depends on the budget. A single draft token is accepted with a probability set by total variation, whereas a tree of $B$ draft nodes holding the drafter's most likely prefixes accepts about $\log B/C_T(q)$ tokens, with $C_T(q)$ the drafter's cross-entropy on the target's text. We prove this rate for dependent text. The budget also picks the protocol, with sampled chains at small budgets and trees at large ones, and the protocol sets how sharp the drafter should be. We set a drafter's sharpness by raising its probabilities to a power. Across thirteen drafters in three families, the best sharpness is higher for eight-token chains than for 256-node trees. With every choice fixed before testing, a sharpness calibrated for a 256-node tree costs under 1% more target calls on an eight-node tree than recalibrating, but 3% to 7% more on an eight-token sampled chain. On three larger Qwen3 and Gemma drafters, sharpness chosen from ten calibration responses cuts the tree's target calls on held-out responses by 10% to 14% over the untempered drafter. In vLLM with a Llama-3.2-1B draft model at temperature 1.5, sampled drafting runs 1.94 times faster than autoregressive decoding and default greedy drafting runs slower. Drafters should therefore be evaluated at their serving budget and tuned for its protocol.

**Key findings**

- **Finding**: 理论给出 B 节点树约接受 log B/C_T(q) 个 token；十三个 drafter 中有 8 个的最佳锐度在 8-token 链上高于 256 节点树，为树校准的锐度在 8-token 采样链上会多花 3%–7% 的目标调用。
- **Inference**: 用单一数字评估 drafter 掩盖了预算同时决定协议（小预算用采样链、大预算用树）与锐度的耦合，因此跨配置的结论并不通用。
- **Recommendation**: 在 vLLM 上做投机解码时先按实际预算定协议再调锐度：温度 1.5 的 Llama-3.2-1B 采样链比自回归快 1.94 倍，而默认贪心链反而更慢。

**Key figures**

*Framework - The budget decides the drafter. Left: three ways to spend B = 6 draft nodes after “The cat”. The q-priority tree keeps the*

![The Budget Decides the Drafter: Cross-Entropy Rates for Speculative Decoding - framework](res/2612.04869_framework.png)

*Result - The tree exits at the first passage over θB. Each token*

![The Budget Decides the Drafter: Cross-Entropy Rates for Speculative Decoding - result](res/2612.04869_result.png)

**Why this ranks #10**: 证明投机解码该报什么数字取决于服务预算：B 个节点的树大约接受 log B/C_T(q) 个 token，跨 十三个 drafter、3 个家族的实验显示 8-token 链的最优锐度高于 256 节点树，而为树校准的锐度在 8-token 采样链上要多花 3%–7% 的目标模型调用。

---

## VLM 核心（多模态架构 / 理解 / 视频 / GUI agent） · `vlm_core` (5 papers)

5 篇集中在「模型到底看见了什么」。幻觉检测：JAMES 用闭式 Jacobian lens 把视觉 token 映射到词表空间，COCO 上最高 95.6 AUROC，并零样本迁移到 Objects365 与 Pascal VOC；EgoProof 测出误导性指令能把选错率抬高 42.9 到 81.3 个百分点，而七种缓解配置里最好的 DCA 也只有 7.8%。视频理解：TGVMME 指出三个常用视频基准里分别有 33.33%、41.00%、12.46% 的题可走捷径，推理的收益集中在捷径题上（+3.99 个点），其余题反而是负的。空间与效率：GenesisPi 把 4B 模型的坐标解码从 320 毫秒压到 110 毫秒、27B 比 GPT-6 Astra 高 6.1 分；Agentic Geometric Perception 让 coding agent 现场搜推理流程，16 个设定里 15 个超过最强既有方法，最高 5.8 倍。

### 11. When Text Lies, Patches Don't: Jacobian Lenses for Object Hallucination Detection in Multimodal LLMs

**arXiv**: [2612.04517](https://arxiv.org/abs/2612.04517) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, hallucination-detection, jacobian-lens, visual-token, ml-interpretability, auroc, University of Modena and Reggio Emilia | **Categories**: cs.AI, cs.CV | **Pages**: 17

**Authors**: Davide Bucciarelli; Chongzhe Zhang; Driton Salihu; Marcella Cornia; Lorenzo Baraldi; Feng Liu

**Affiliation**: University of Modena and Reggio Emilia; University of Pisa; AI Reliability Lab, Huawei Heisenberg Research Center; Technical University of Berlin

**Abstract**

> While Multimodal Large Language Models (MLLMs) exhibit remarkable capabilities, they remain prone to hallucinating nonexistent objects when describing visual scenes. A natural approach to detect such hallucinations is to inspect intermediate hidden states via representation lenses to verify whether a generated object is genuinely supported by visual evidence. However, existing approaches fail when applied to visual tokens, which are typically masked from the language-modeling loss during training and follow a distribution misaligned with that of textual tokens. In this work, we decode intermediate visual representations by introducing a closed-form Jacobian lens that maps visual tokens to the vocabulary space by computing the sensitivity of supervised textual outputs with respect to intermediate visual states. Across semantic segmentation evaluations, our lens decodes object content with substantially higher accuracy than existing representation lenses throughout the network. We then show that multi-layer visual evidence extracted via our lens, paired with a text-side decoding state, provides strong complementary signals for object hallucination detection. Combining both sources with a lightweight linear classifier, our detector, JAMES (JAcobian MEntion Scorer), achieves state-of-the-art performance on COCO (up to 95.6 AUROC) and generalizes zero-shot to Objects365 and Pascal VOC, outperforming 14 recent competitors across six different MLLM backbones.

**Key findings**

- **Finding**: JAMES 在 COCO 上最高达 95.6 AUROC；只看视觉证据的 J-List 单独在六个模型上最高 93.3 AUROC 与 79.5 AUPR（Qwen3.5-4B），比最强零样本竞争者高 3.7–12.5 AUROC。
- **Inference**: 把输入–输出 Jacobian 的源位置与目标位置解耦后，视觉 patch 对被监督文本输出的因果影响可被直接读出，从而绕开了视觉 token 分布不对齐的问题。
- **Recommendation**: 想给 MLLM 的描述加一道幻觉过滤器时，可先用 J-List 读出做零样本筛查，不必先训练分类器，再按需要补轻量线性判别。

**Key figures**

*Framework - J-List vs. Logit Lens on a generated caption. For each object mention in the generated caption, we highlight the patches where the word appears in the top-5 lens readouts (color reflects tok*

![When Text Lies, Patches Don't: Jacobian Lenses for Object Hallucination Detection in Multimodal LLMs - framework](res/2612.04517_framework.png)

*Result - Overview of JAMES. (a) J-List is fitted on images paired with the object lists generated by the MLLM. (b) Each mention m of a generated caption is described by the visual evidence vm, read b*

![When Text Lies, Patches Don't: Jacobian Lenses for Object Hallucination Detection in Multimodal LLMs - result](res/2612.04517_result.png)

**Why this ranks #11**: 针对视觉 token 在训练中被 mask、与文本 token 分布不对齐的问题，提出闭式 Jacobian lens 把视觉 token 映射到词表空间；视觉侧证据与文本侧解码状态配对后用线性分类器打分的检测器 JAMES 在 COCO 上最高 95.6 AUROC，零样本泛化到 Objects365 与 Pascal VOC，在 6 个 MLLM 骨干上胜过 14 个近期方法。

---

### 12. Did It Actually Happen? Benchmarking Hallucinations in Instruction-Guided Procedural Video Understanding

**arXiv**: [2612.04816](https://arxiv.org/abs/2612.04816) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, process-hallucination, egocentric-video, misleading-instruction, dca-metric, video-benchmark, Karlsruhe Institute of Technology | **Categories**: cs.AI, cs.CV, cs.RO | **Pages**: 23

**Authors**: Zhihang Chen; Di Wen; Wenhao Guo; Haiwen Sun; Fei Teng; Chengzhi Wu; Yufan Chen; Ruiping Liu; Junwei Zheng; Lorenzo Venturoli; Pramish Paudel; M. Saquib Sarfraz

**Affiliation**: Karlsruhe Institute of Technology; Hunan University; INSAIT, Sofia University “St. Kliment Ohridski”; Mercedes-Benz

**Abstract**

> Multimodal large language models (MLLMs) are increasingly used to understand procedural activities from egocentric videos, often with the help of textual instructions. However, textual instructions may differ from what actually happens in the video, leading models to make claims that are not supported by visual evidence. Moreover, a correct final answer does not necessarily mean that the model has correctly understood the underlying actions. In this paper, we introduce EgoProof, a benchmark designed to investigate these failures in procedural video understanding. EgoProof contains 5,010 multiple-choice and 242 temporal-localization questions from three existing datasets: IMPACT, EgoOops, and HoloAssist. We evaluate models under four textual instruction conditions to measure how their predictions change when the accompanying instructions are neutral, helpful, or misleading. We further introduce Dependency-Complete Accuracy (DCA), which evaluates whether a model correctly answers not only a procedural question but also the underlying visual questions needed to support its answer. Our evaluation of 17 MLLMs reveals substantial weaknesses. Misleading instructions increase the selection of a designated incorrect answer by 42.9-81.3 percentage points (pp) compared to neutral instructions on questions initially answered correctly without instructions. Furthermore, seven hallucination mitigation configurations achieve at most 7.8% DCA under misleading instructions, showing that reducing susceptibility to misleading text does not necessarily improve the understanding of visual evidence. EgoProof provides a benchmark for evaluating both the reliability of procedural judgments and their consistency with the observed video evidence. Data, code, and evaluation tools are available at https://github.com/chen-psi/EgoProof.

**Key findings**

- **Finding**: 在原本无指令时答对的题上，误导性指令使指定错误答案被选中率上升 42.9–81.3 个百分点（Gemini 为 42.9 pp，Gemma 4 系为 81.3 pp）；7 种缓解配置在误导条件下 DCA 最高仅 7.8%，而清洁条件下直接回答可达 48.5%。
- **Inference**: 「最终答案对」会掩盖「过程理解错」，所以必须用依赖完整准确率 DCA 同时评估过程判断与所依据视觉证据的一致性。
- **Recommendation**: 评估流程视频理解时要同时报告 DCA 与误导指令下的表现，不要把抗幻觉指标当成视觉理解能力真的提升。

**Key figures**

*Framework - Final-answer accuracy can hide process errors. (a) Visible failure: both metrics penalize the wrong final answer. (b) Hidden failure: the final answer is correct despite a wrong prereq- uisi*

![Did It Actually Happen? Benchmarking Hallucinations in Instruction-Guided Procedural Video Understanding - framework](res/2612.04816_framework.png)

*Result - EgoProof construction and evaluation. Source annotations and targeted human review support E/R/S/C questions, followed by language refinement and semantic checks. Dependency links connect ea*

![Did It Actually Happen? Benchmarking Hallucinations in Instruction-Guided Procedural Video Understanding - result](res/2612.04816_result.png)

**Why this ranks #12**: 针对第一视角流程视频中「文本指令与画面不符」造成的幻觉，构建 EgoProof：5,010 道多选题加 242 道时序定位题，来自 IMPACT、EgoOops、HoloAssist 三个数据集；17 个 MLLM 上误导性指令会让原本答对的题选错率上升 42.9–81.3 个百分点，而 7 种缓解配置在误导指令下 DCA 最高只有 7.8%。

---

### 13. Does Inference-Time Reasoning Really Improve Video Understanding?

**arXiv**: [2612.04859](https://arxiv.org/abs/2612.04859) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, temporal-grounding, video-benchmark, shortcut-detection, frame-sampling, inference-time-reasoning, Carnegie Mellon University | **Categories**: cs.CL, cs.CV, cs.LG | **Pages**: 42

**Authors**: Zhuohao Yu; Yu Zhou; Zhecan Wang; Rui Sun; Kai-Wei Chang; Nanyun Peng

**Affiliation**: Carnegie Mellon University; University of California, Los Angeles

**Abstract**

> Video understanding models achieve impressive accuracy on recent benchmarks, but do these benchmarks truly measure genuine grounded understanding? We systematically investigate this question by controlling frame sampling density across VideoMME, Video-MMMU, and LVBench, pairing thinking and no-thinking modes on identical sampled frames. Our analysis identifies shortcuts in 33.33%, 41.00%, and 12.46% of questions, respectively, through world knowledge, answer-choice structure, or frame-level cues that allow models to answer correctly without engaging temporal visual evidence. Requiring temporal grounding---both correct answers and temporal localization---exposes a wide gap between answering questions and locating supporting evidence. To address these limitations, we introduce TGVMME, a temporally grounded benchmark with 1,500 questions requiring both answer correctness and temporal localization. Using TGVMME to analyze reasoning models, we find that inference-time reasoning yields small or mixed changes under sparse sampling and grows with frame sampling density across evaluated model families. On existing benchmarks, reasoning gains concentrate on detected shortcut questions in aggregate: +3.99 percentage points compared with -2.84 points on the remaining questions, a +6.83-point paired contrast with a 95% confidence interval of [+5.68, +7.98]. Finally, for Qwen3-VL on TGVMME, raising frame sampling density from 0.2 to 1 frame per second yields +19.84 answer-accuracy points, compared with +1.44 points from enabling reasoning at 1 frame per second, demonstrating the value of frame-efficient architectures and grounded video evaluation.

**Key findings**

- **Finding**: 三个基准中可被捷径答对的比例分别为 33.33%、41.00%、12.46%；开启推理后捷径题平均 +3.99 pp、其余题 -2.84 pp，配对差 +6.83 pp，95% 置信区间为 [+5.68, +7.98]。
- **Inference**: 现有视频基准有相当一部分分数来自不看视频也能答对的捷径，所以推理带来的提升不能直接当作视频理解能力。
- **Recommendation**: 评测视频模型务必控制抽帧密度并报告时序定位误差；对 Qwen3-VL，采样从 0.2 提到 1 帧/秒带来的准确率增益（+19.84）远大于开启推理（+1.44）。

**Key figures**

*Framework - When video benchmarks test everything except videos. Shortcut taxonomy across video bench- marks, spanning text-only shortcuts (world knowledge and answer-choice structure) and frame-level s*

![Does Inference-Time Reasoning Really Improve Video Understanding? - framework](res/2612.04859_framework.png)

*Result - TGVMME construction pipeline. Temporal video grounding annotations from TVG- Bench are expanded into multiple-choice questions paired with their reference time ranges through video-condition*

![Does Inference-Time Reasoning Really Improve Video Understanding? - result](res/2612.04859_result.png)

**Why this ranks #13**: 在 VideoMME、Video-MMMU、LVBench 上控制抽帧密度并配对 thinking 与 no-thinking 模式，识别出 33.33%、41.00%、12.46% 的问题可由世界知识、选项结构或帧级线索直接答对；据此构建需同时答对并定位时段的 1,500 题基准 TGVMME，显示推理收益集中在捷径题上（+3.99 pp 对 -2.84 pp，配对差 +6.83 pp）。

---

### 14. GenesisPi: Bidirectional Attention and Multi-Teacher Distillation for Embodied Spatial Reasoning

**arXiv**: [2612.05871](https://arxiv.org/abs/2612.05871) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, embodied-spatial-reasoning, bidirectional-attention, multi-teacher-distillation, gated-deltanet, grounding-primitive, Foundation Model Research Center | **Categories**: cs.CV | **Pages**: 37

**Authors**: Fan Yang; Yipu Wang; Han Wang; Shurong Zheng; Zhaowen Li; Yidong Ma; Jiang Shao; Hao Wu; Chaoyang Zhao; Ming Tang; Feng-Long Xie; Xu Tang

**Affiliation**: Foundation Model Research Center, Institute of Automation, Chinese Academy of Sciences; State Key Laboratory of Multimodal Artificial Intelligence Systems, Institute of Automation, Chinese Academy of Sciences; Institute of Automation, Chinese Academy of Sciences; University of Chinese Academy of Sciences; Northwestern Polytechnical University

**Abstract**

> Embodied spatial reasoning requires vision-language models to interleave language with visual grounding primitives such as points, boxes, and trajectories. Autoregressive decoding produces these primitives one coordinate at a time, so each coordinate is committed before the rest of its primitive has been modeled and decoding steps grow with primitive length. Recent methods let these coordinates attend to each other by editing the attention mask. Hybrid backbones such as Qwen3.5, however, interleave gated linear-attention layers with full attention at a 3:1 ratio, and the linear-attention layers carry a recurrent state rather than an attention matrix, so mask editing leaves three quarters of the layers causal. We present GenesisPi, 4B, 9B, and 27B embodied spatial reasoning models built on Qwen3.5. Its Primitive Bidirectional Attention (PBA) edits the mask in full-attention layers and, in Gated DeltaNet layers, rewrites the query of each coordinate position so that it exactly reads the state at the end of its primitive, with no additional parameters or extra recurrent pass. All coordinates of a primitive are then predicted in one parallel step. To unify tasks with different output formats, Spatial Multi-Teacher On-Policy Distillation (Spatial MOPD) first transfers localization knowledge from a grounding teacher through a forward-KL warm-up, then distills task-specialized teachers into one student on its own rollouts. For the 4B model, PBA reduces generation time from 320 ms with autoregressive coordinate decoding to 110 ms (2.9 times) while improving ScanRefer and RefSpatial-Bench by 4.4 and 7.0 points, and extending bidirectionality to linear-attention layers adds 1.3 and 3.5 points over mask editing alone. GenesisPi-27B averages 79.0 across ten spatial understanding and reasoning benchmarks, 6.1 points above GPT 6 Astra.

**Key findings**

- **Finding**: 4B 模型用 PBA 把坐标解码生成时间从 320 ms 降到 110 ms（2.9 倍），ScanRefer 与 RefSpatial-Bench 分别提高 4.4 和 7.0 分；只做掩码编辑时再把双向读出延伸到线性注意力层还能多拿 1.3 与 3.5 分；27B 在十项空间基准上平均 79.0，比 GPT 6 Astra 高 6.1 分。
- **Inference**: 因为 Gated DeltaNet 的线性注意力层带的是递归状态而非注意力矩阵，只改注意力掩码会让四分之三的层继续因果地解码坐标。
- **Recommendation**: 在 Qwen3.5 这类 3:1 混合注意力骨干上做空间原语时，要专门处理线性注意力层的原语末端读出，否则纯掩码方案会明显打折。

**Key figures**

*Framework - Overview of GenesisPi. Center: language interleaved with points, 2D/3D boxes, and trajectories forms one spatial representation, and PBA with Spatial MOPD trains a single model at 4B, 9B, and*

![GenesisPi: Bidirectional Attention and Multi-Teacher Distillation for Embodied Spatial Reasoning - framework](res/2612.05871_framework.png)

*Result - GenesisPi architecture. Encoding (top): visual, language, primitive, and coordinate tokens form one interleaved sequence. PBA decoder (middle): each block stacks three Linear PBA layers and o*

![GenesisPi: Bidirectional Attention and Multi-Teacher Distillation for Embodied Spatial Reasoning - result](res/2612.05871_result.png)

**Why this ranks #14**: 针对混合骨干里线性注意力层仍是因果的问题，用 Primitive Bidirectional Attention 在全注意力层改掩码、在 Gated DeltaNet 层重写 query 实现原语末端精确读出；4B 模型坐标解码生成耗时从 320 ms 降到 110 ms（2.9 倍），ScanRefer 与 RefSpatial-Bench 分别涨 4.4 和 7.0 分，27B 在十项基准上平均 79.0，比 GPT 6 Astra 高 6.1 分。

---

### 15. Agentic Geometric Perception

**arXiv**: [2612.06322](https://arxiv.org/abs/2612.06322) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, agentic-inference, test-time-search, geometric-perception, coding-agent, camera-pose, NVIDIA | **Categories**: cs.AI, cs.CV | **Pages**: 32

**Authors**: Seokju Cho; Chan Hee Song; Abhishek Badki; Hang Su; Bowen Wen; Ryo Hachiuma; Byung-Kwan Lee; Siyi Chen; Valts Blukis; Chiao-An Yang; Sifei Liu; Stan Birchfield

**Affiliation**: NVIDIA; University of Michigan, Ann Arbor; Purdue University; KAIST

**Abstract**

> AI agents enable a new paradigm of problem solving in which they dynamically compose tools, inspect intermediate results, and adapt their strategies rather than following a fixed procedure. We explore this capability in geometric perception, the recovery of 3D structure and motion from visual observations, where images and videos captured in the wild may require different sources of evidence and reasoning strategies. Existing methods, whether feed-forward, optimization-based, or their combination, follow inference procedures designed in advance, limiting their ability to handle unexpected inputs and to correct errors. We introduce Agentic Geometric Perception, a formulation in which an agent uses test-time computation to search over the inference procedure itself. We instantiate this formulation with an off-the-shelf coding agent that, given images or video, a natural language task description, and existing methods as tools, writes and executes a program tailored to each sample without task-specific training. Across 12 tasks spanning camera and object pose estimation, point tracking, and view synthesis, this minimal instantiation outperforms the strongest existing method in 15 of 16 benchmark settings, with accuracy improvements of up to 5.8x. Beyond improving accuracy, the programs constructed by the agent reveal useful combinations of information and geometric reasoning, suggesting directions for future geometric perception methods.

**Key findings**

- **Finding**: 在 12 个任务、16 个基准设置中，agentic 推理在 15 个设置上超过最强既有方法，准确率最高提升 5.8 倍，并超过了「逐样本从既有方法中挑最优」的 oracle（12/15 个设置）。
- **Inference**: 固定的前馈或优化式推理流程无法处理意外输入，而让 agent 现场组合工具并纠正错误，可以在完全不训练的前提下扩大覆盖面。
- **Recommendation**: 把既有几何方法包装成工具交给 coding agent 按样本编排，是无需重训模型就能拿到精度收益的低成本路径。

**Key figures**

*Framework - Agentic geometric perception across all benchmarks. The agent is compared with the strongest existing method on the main metric, on the 15 of 16 benchmark settings where it is more accurate*

![Agentic Geometric Perception - framework](res/2612.06322_framework.png)

*Result - Fixed versus searched inference procedures. (a) Feed-forward models predict the output 𝑦 from the input 𝑥in a single network evaluation. (b) Test-time optimization fits variables 𝜃to each i*

![Agentic Geometric Perception - result](res/2612.06322_result.png)

**Why this ranks #15**: 把几何感知重构成「用测试时计算搜索推理流程本身」：现成的 coding agent 拿到图像或视频、自然语言任务描述和既有方法作为工具，逐样本写出并执行程序，无需任务特定训练；在覆盖 12 个任务（相机与物体位姿、点跟踪、视图合成）的 16 个基准设置中，15 个超过最强既有方法，准确率最高提升 5.8 倍。

---

## LLM / VLM 的 RL 与偏好优化 · `llm_vlm_rl` (5 papers)

5 篇都在修 RL 训练里的某个具体故障。训练对象错位：Sampler Replay 指出 RLVR 该训练采样器而不是训练器，Sokoban 第 600 步 55.9% 对 Score Centering 的 45.6%。信用分配：SPACE 用可执行状态检查回溯进度信用，4B 上把中止率从 44.5% 压到 3.1% 以内，平均成功率比 GRPO 高 14.3 与 5.7 个点。观测污染：VeilGRPO 只在更新阶段随机遮蔽工具观测，WebShop 从 4.60% 升到 43.87%、ALFWorld 从 16.42% 升到 63.43%。数值诊断：Beyond Routing Flips 用逐行缩放的整数参考系把三个 MoE 家族 40.4%、59.7%、95.8% 的 BF16 路由翻转压到 0.000%，并把不稳定归因到 PPO 裁剪约 2:1 的非对称抑制。

### 16. RECAST: Training-Based Recursive Self-Improvement in VideoLLM

**arXiv**: [2611.40290](https://arxiv.org/abs/2611.40290) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, video-llm, recursive-self-improvement, on-policy-distillation, temporal-grounding, rlvr, China Telecom Artificial Intelligence | **Categories**: cs.AI, cs.CV | **Pages**: 29

**Authors**: Weijie Zhu; Yuzhe Zhang; Siyi Guo; Anzhi Lv; Hanyu Fu; Tianyi Ding; Feiran Liu; Rongpeng Zhu; Xin Wei; Zhiyu Lin; Hongbo Sun; Ye Yuan

**Affiliation**: China Telecom Artificial Intelligence Technology (Beijing) Co., Ltd.; University of Chinese Academy of Sciences; Peking University; Shanghai Jiao Tong University

**Abstract**

> Reliable video reasoning requires fine-grained feedback beyond sparse task rewards and local teacher preferences. We propose RECAST (Recursive Evolution through Chunk-Aware Student Training), a training-based recursive self-improvement framework alternating reward learning and teacher-guided optimization to renew an evidence-conditioned self-teacher from reward-induced policy changes. Future-Aware Semantic Credit (FASC) reweights sampled-token advantages using feedback from current and later semantic chunks, while Outcome-Grounded Decision Refinement (ODR) refines alternatives through reward-scored student continuations. We construct RECAST-100k, a 100,000-example dataset enriched with spatiotemporal evidence to support this training. Across nine benchmarks in video reasoning, temporal grounding, and general video understanding, RECAST-7B leads all compared open-source models, averaging 50.8 in reasoning-and-grounding and 65.0 in general-video understanding; ablations confirm complementary benefits and sustained teacher-renewal gains, while improvements across tasks and model scales highlight RECAST as a broadly applicable training path for recursive self-improvement in VideoLLMs.

**Key findings**

- **Finding**: 只加 FASC 或只加 ODR 时 Charades-STA mIoU 从 31.2% 升到 39.5% 或 38.4%，两者同时启用达到 50.6%，比最强单组件高 11.1 个百分点。
- **Inference**: 用带任务奖励的学生续写而不是教师概率来判定候选动作，说明递归自改进必须由奖励闭环来刷新自教师。
- **Recommendation**: 做 VideoLLM 强化学习可复用分块信用加续写奖励的组合，并按文中 K=12、α=0.5、H=2 的默认值起调。

**Key figures**

*Framework - RECAST for video understanding. Left: Unlike OPSD and training-free RSI, RECAST alternates reward- driven student updates and self-teacher renewal to produce spatiotemporally grounded respons*

![RECAST: Training-Based Recursive Self-Improvement in VideoLLM - framework](res/2611.40290_framework.png)

*Result - RECAST and RECAST-100k overview. Left: recursive student–teacher training. Right: task and source compo- sition.*

![RECAST: Training-Based Recursive Self-Improvement in VideoLLM - result](res/2611.40290_result.png)

**Why this ranks #16**: 把递归自改进从只改外部 harness 落到 VideoLLM 参数更新上，交替奖励学习与教师引导优化；RECAST-7B 在九个基准上推理与定位平均 50.8、通用视频理解 65.0，Charades-STA mIoU 50.6 比 VISD 高 6.0 个百分点。

---

### 17. Sampler Replay: Train The Sampler Not The Trainer in Reinforcement Learning with Verifiable Rewards

**arXiv**: [2611.41862](https://arxiv.org/abs/2611.41862) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, rlvr, train-inference-mismatch, quantization, hidden-state-replay, score-centering, Mila | **Categories**: cs.AI, cs.CL, cs.LG | **Pages**: 25

**Authors**: Milad Aghajohari; Kamran Chitsaz; Sarath Chandar; Alessandro Sordoni; Michael Noukhovitch; Aaron Courville

**Affiliation**: Mila; Université de Montréal; Polytechnique Montréal; Chandar Research Lab; Canada CIFAR AI Chair

**Abstract**

> Train-inference mismatch is a well-known problem that degrades reinforcement learning with verifiable rewards (RLVR) performance. This problem is currently framed as training the trainer with samples coming from an imperfect version of itself: a sampler optimized to meet some efficiency criteria. Therefore, current RLVR algorithms are designed to account for the discrepancy in the trainer's gradient due to the sampler's off-policy rollouts. In this paper, we reframe the problem: we argue that RLVR should strive to \emph{train the sampler}, since it is the sampler's performance at test time that we ultimately care about. Therefore, we view the trainer merely as a mechanism to get an approximation of the sampler's true gradient. We propose \emph{Sampler Replay}, an algorithm that replays the sampler's hidden states, logits, and routing decisions in the trainer's forward pass to better approximate the sampler's gradient. Across tasks and model scales, we show that Sampler Replay stabilizes training under severe train-inference mismatch induced by quantization (weights, activations, KV cache), weight perturbation, and staleness, outperforming strong baselines. Furthermore, we show that Sampler Replay is a generalization of techniques that have been widely used in the literature to address TIM but that, so far, have been treated independently. Notably, we mathematically prove that Score Centering is a special case of Sampler Replay, where only the logits are replayed.

**Key findings**

- **Finding**: 论文证明全词表 Score Centering 与只重放采样器 logits 的 Sampler Replay 梯度完全一致，同为 -A(e_y - q)。
- **Inference**: 过去分散处理的训练-推理不一致技巧其实是同一框架的特例，量化与数据陈旧可以在统一视角下一起修。
- **Recommendation**: 用量化采样器做 RLVR 时优先上 Sampler Replay 配 ATW，并检查 TIS 是否反而拖慢 Score Centering 的训练。

**Key figures**

*Framework - Left: Sampler replay. The sampler’s hidden states and its logits are replayed in the trainer’s forward pass. Right top: Qwen3-4B-Instruct-2507 on Sokoban with a W8A8 + INT4 KV sampler. Both*

![Sampler Replay: Train The Sampler Not The Trainer in Reinforcement Learning with Verifiable Rewards - framework](res/2611.41862_framework.png)

*Result - Qwen3-0.6B on Countdown with an INT8 sampler and fixed noise on sampler, and Qwen3-0.6B-Base on GSM8K with an INT4 KV cache. Sampler Replay is more stable and achieves the highest reward.*

![Sampler Replay: Train The Sampler Not The Trainer in Reinforcement Learning with Verifiable Rewards - result](res/2611.41862_result.png)

**Why this ranks #17**: 重新定义训练-推理不一致：RLVR 应训练采样器而非训练器，论文在训练器前向里重放采样器的隐状态、logits 与路由；Sokoban 上第 600 步 Replay+ATW 验证准确率 55.9%，而 Score Centering 只有 45.6%。

---

### 18. Beyond Routing Flips: Asymmetric Silencing, Phase Bifurcation, and Bitwise-Exact Diagnosis of MoE Reinforcement Learning

**arXiv**: [2612.02954](https://arxiv.org/abs/2612.02954) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, moe, train-inference-mismatch, grpo, ppo-clipping, routing-flips, University of Hertfordshire | **Categories**: cs.LG | **Pages**: 13

**Authors**: Zhiyuan Zhang

**Affiliation**: University of Hertfordshire

**Abstract**

> Prior work links train-inference mismatch to RL instability and MoE routing flips, yet leaves open how much mismatch survives routing replay, how upstream BF16 divergence interacts with PPO clipping at fixed weights, and why larger mismatch acts non-monotonically online. Using a bitwise-exact reference across three MoE families (16-48 layers) and 15 GRPO runs, we quantitatively resolve all three questions. Our row-scaled Ozaki integer reference reduces BF16 routing flips from 40.4% on OLMoE-1B-7B (16L), 59.7% on DeepSeek-V2-Lite (26L), and 95.8% on Qwen3-30B-A3B-Base (48L) to 0.000% ($|Δ\mathrm{ppl}| \le 0.04\%$), with zero divergence across RTX 4090, A100, H100, and 4.87M online RL tokens; full-layer integer KV caching speeds its A100 decoder $14.16\times$ (223.5 to 15.6 s, 0/788.6M BF16 diffs). When mismatch enters clipped GRPO ratios, PPO clipping--not ratio reweighting alone--induces asymmetric silencing that suppresses high-entropy positive-advantage signal ~2:1 over negative signal (-3.17% vs. -1.66%, driven by 3,427 unclipped $A<0, r>1.2$ tokens; 100/100 batches). Routing flips cascade $14.7\times$ across depth yet explain ~70% of silencing, leaving a ~30% zero-flip floor beyond single-step routing replay; paradoxically, low-entropy tokens flip routes more (48.3% vs. 42.1%) with 0.00% silencing, and silencing peaks at prefill position 0 (1.09%) rather than sequence tails. Finally, warm AdamW curvature damps step-50 parameter shifts $4.6$--$14.5\times$ below cold-start probes, and online rollouts decouple local clipping from endpoints: native logged runs over-sharpen in 3/3 seeds (exploratory -2.58 pp, 74.5% of the net drop on solidly solvable items), while $10\times$ heavier noisy clipping blocks sharpening in 3/3 seeds, producing an orthogonal phase bifurcation and a null preregistered interaction (+0.20 pp, 90% CI [-5.60, +6.00]).

**Key findings**

- **Finding**: 15 轮 OLMoE-1B-7B 在线 GRPO 实验里采样器分母进入 PPO 后 3/3 种子都掉点，裁剪把高熵 A>0 信号压掉 3.17%、A<0 只压 1.66%。
- **Inference**: 不稳定主因不是路由翻转本身而是 PPO 裁剪的非对称效应，只做路由重放最多解释约 70% 的信号损失。
- **Recommendation**: 复现 MoE 强化学习结果前先用位级一致参考系校准采样器，再讨论裁剪策略，否则差异多半来自执行路径而非算法。

**Key figures**

*Framework - Causal anatomy of train–inference mismatch in MoE GRPO (native 1:1 print width, 6.75 in). We trace mismatch across five linked stages: (01) BF16 rounding flips 40%–96% of tokens across three*

![Beyond Routing Flips: Asymmetric Silencing, Phase Bifurcation, and Bitwise-Exact Diagnosis of MoE Reinforcement Learning - framework](res/2612.02954_framework.png)

*Result - Multi-architecture scaling and perplexity fidelity across three MoE families (WikiText-2). (a) Native BF16 routing flips escalate steeply with MoE depth under K-order (solid) and Split-K/BS1*

![Beyond Routing Flips: Asymmetric Silencing, Phase Bifurcation, and Bitwise-Exact Diagnosis of MoE Reinforcement Learning - result](res/2612.02954_result.png)

**Why this ranks #18**: 用逐行缩放 Ozaki 整数参考系建立位级一致的执行锚点，把 3 个 MoE 家族的 BF16 路由翻转从 40.4%、59.7%、95.8% 压到 0.000%，并发现 PPO 裁剪对高熵正优势信号的抑制约为负信号的 2 倍。

---

### 19. VeilGRPO: Observation-Masked GRPO for Robust Multi-Turn LLM Agents

**arXiv**: [2612.05497](https://arxiv.org/abs/2612.05497) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, multi-turn-agent, observation-masking, grpo, context-robustness, tool-use, Anker Innovations | **Categories**: cs.AI | **Pages**: 25

**Authors**: Jianwei Sun; Jiaxuan Xie; Shichen Yang; Wenhui Luo; Yifeng He; Xuan Ji; Blaze Zhang; Alex Wei

**Affiliation**: Anker Innovations

**Abstract**

> Omission, truncation, and compression of historical tool results alter the decision basis of LLM agents in multi-turn interaction tasks, whereas GRPO training under full observation does not optimize for these conditions. We propose VeilGRPO, which samples full-context trajectories and, at the update stage, randomly masks input tool observations and excludes the immediately following response from the loss---without extra environment interaction. A gradient decomposition of the masked-view update explains the complementarity of observation masking and next-response filtering, and ablations confirm that only their combination is best or tied-best under every condition. On WebShop, ALFWorld, ScienceWorld, and DeepSearch multi-hop QA, VeilGRPO outperforms the baseline under full observation in most cases and substantially improves robustness under missing history: retaining only the latest tool observation, WebShop's 3-seed mean success rate rises from 4.60% to 43.87%; retaining only the latest interaction step, ALFWorld rises from 16.42% to 63.43%. The gains also generalize to perturbation unseen during training---summary compression and missing newly-arrived feedback. In all 40 conditions where the baseline drops $\geq 10$ percentage points, VeilGRPO drops less.

**Key findings**

- **Finding**: 消融显示遮蔽与过滤必须同时用，在 ScienceWorld 上只遮蔽会低于基线，两者结合在全部 8 个条件下都回到基线之上并高出 41.66 到 42.33 个百分点。
- **Inference**: 全观测 GRPO 学到的行为在退化上下文里并不保留，两视图梯度余弦只有 0.17 到 0.28，训练视图必须覆盖部署时的信息缺失。
- **Recommendation**: 给多轮 agent 做强化学习时把遮蔽概率设为 0.1 并配合响应过滤，注意遮挡同时减少训练目标、收益并非单调。

**Key figures**

*Framework - Overview of VeilGRPO. (1) The agent samples trajectories under full observation and computes group- relative advantages from the task rewards. (2) Only at the policy update stage, tool obser*

![VeilGRPO: Observation-Masked GRPO for Robust Multi-Turn LLM Agents - framework](res/2612.05497_framework.png)

*Result - Four-group component ablation on WebShop 4B (three-seed mean success rate). A: full-observation GRPO; M10: masks tool observations only; S10: filters the next response only; C10: both. Condi*

![VeilGRPO: Observation-Masked GRPO for Robust Multi-Turn LLM Agents - result](res/2612.05497_result.png)

**Why this ranks #19**: 只在 GRPO 更新阶段随机遮蔽工具观测并过滤其后紧跟的响应，不额外采样环境交互；WebShop 只保留最新一条观测时 3 种子平均成功率从 4.60% 升到 43.87%，ALFWorld 只留最新一步从 16.42% 升到 63.43%。

---

### 20. See, Plan, Act: Aligning Task Progress and Action Execution in GUI Reinforcement Learning

**arXiv**: [2612.05569](https://arxiv.org/abs/2612.05569) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, gui-agent, credit-assignment, mobile-rl, progress-anchor, execution-feedback, Shanghai Jiao Tong University | **Categories**: cs.AI | **Pages**: 22

**Authors**: Run Liu; Jiaxin Guo; Zhongwang Lun; Haosen Dong; Xuyi Yang; Chenxu Zhang; KaiKai Wang; Chen Yao; Xiaobin Hu

**Affiliation**: Shanghai Jiao Tong University; National University of Singapore; Fudan University; Independent Researcher; University of Science and Technology of China

**Abstract**

> Reinforcement learning (RL) enables GUI agents to learn to complete multi-step tasks using binary task-completion rewards. However, in long-horizon GUI tasks, outcome-based GRPO can reinforce incorrect actions in successful rollouts and penalize useful steps in failed ones. Moreover, identical terminal rewards within a rollout group yield zero advantages. Although step-level process rewards provide finer feedback, auxiliary models add training overhead, and shared step advantages still assign identical credit to sound planning and faulty execution. We propose SPACE (See-Plan-Act Credit Assignment), a fine-grained credit assignment method that requires no additional evaluation models. It uses evidence from online rollouts (See) to assign credit across steps based on task progress (Plan) and calibrate action updates using visual execution feedback within each step (Act). Trained on 844 GUI tasks that we construct with executable state checks and evaluated across four interactive mobile benchmarks, SPACE stabilizes RL training at 4B and improves average task success over GRPO by 14.3 and 5.7 percentage points at 4B and 9B, respectively. At 9B, it exceeds the reported performance of all compared models across the four benchmarks. Code and training data are available at https://github.com/lrandirene/SPACE-GUI.

**Key findings**

- **Finding**: 4B 上 GRPO 在第 20 次更新冲到峰值后崩溃，成功率跌到低于 SFT 且回合中止率升到 44.5%，SPACE 则全程稳定且中止率不超过 3.1%。
- **Inference**: 步级进度信用与步内执行质量必须分开判断，否则正确的规划会被误触坐标这类执行错误一并惩罚。
- **Recommendation**: 做长程 GUI 强化学习可先用可执行状态检查替代过程奖励模型，并按 λ=3、κ=0.25、置信阈值 0.8 起调。

**Key figures**

*Framework - Two credit-assignment challenges in long-horizon GUI RL. ❶Across steps (left): a shared outcome advantage penalizes valid progress and preparation in a failed trajectory (R = 0) while reward*

![See, Plan, Act: Aligning Task Progress and Action Execution in GUI Reinforcement Learning - framework](res/2612.05569_framework.png)

*Result - Overview of the two-level credit assignment. Progress anchors distribute gains across preceding steps and assign losses to the steps where they occur. Visual execution evidence reweights act*

![See, Plan, Act: Aligning Task Progress and Action Execution in GUI Reinforcement Learning - result](res/2612.05569_result.png)

**Why this ranks #20**: 不依赖额外评估模型的两级信用分配：可执行状态检查把进度信用回溯给准备步骤，视觉执行反馈只调整动作 token 幅度；844 个可验证 GUI 任务上，4B 与 9B 平均任务成功率比 GRPO 高 14.3 和 5.7 个百分点。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- llm_vlm axis final count: 20
- Wild-cards in this axis: 0
- Figure assets: 2026-12-04/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-04_llm_vlm_entry.md`.
