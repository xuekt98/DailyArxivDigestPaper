# Mine Arxiv Daily Digest - 2026-11-30 (LLM / VLM 与其强化学习 Axis, 20 papers)

**Generated**: 2026-12-01 18:41 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-11-26,2026-11-27 (announced 2026-11-30 01:00 UTC)

**Batch window**: 2026-11-25T19:00:00Z .. 2026-11-27T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: llm_vlm (20 papers, base 18, cap 20)

**Directions**: llm_core (8), vlm_core (5), llm_vlm_rl (7)

**Selection**: 20 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 大语言模型与视觉语言模型的设计、推理、agent、效率与上下文工作，以及面向 LLM / VLM 的 RL 与偏好优化、奖励模型

**Wild-card**: 0 篇 —— llm_core 406 篇、vlm_core 210 篇、llm_vlm_rl 95 篇够格候选远超本轴 20 个席位；本轴已撞到 axis 上限 20，连常规名额都排满，没有启用任何补位名额。

本轴 20 篇正好撞到 axis 上限 20，结构是 llm_core 8（基准 8）、vlm_core 5（基准 5）、llm_vlm_rl 7（基准 5）——多出的 2 个名额全给了 RL，代价是 llm_vlm_rl 有 5 篇 rel≥9 落选、llm_core 另有 1 篇落选。三个 direction 的共同指向是「奖励信号从哪来、失败 rollout 怎么用」：过程奖励、实体线索、反事实数据库奖励、失败样本蒸馏，全都落在这一层。

---

## LLM 核心（架构 / 推理 / agent / 效率 / 上下文） · `llm_core` (8 papers)

8 篇几乎都在改「怎么算」。省算力三条线：RankCast 在 prefill 均衡各 rank 的 token 数、decode 均衡活跃专家数，Qwen3-235B-A22B 在 EP=8 下消除最忙 rank 75% 以上的冗余负载；SpecZip 用 PCA 压缩隐藏状态缓存，99% 方差落在 32% 主成分上，16 倍缓存 2.2 到 3.4 TB 就能单机训练，吞吐比在线训练高 1.95 到 3.25 倍；Floodgates 用 LoRA 在浅层并行起草掩码 token 块，最高取得 7.5 倍无损加速。换记忆机制：State Space Attention 学出有界记忆保留，长上下文检索以常数内存接近全注意力。把小模型做强两条：Kolpona 闭式改写 16 个神经元就把 Qwen3.5-4B 的 VerilogEval v2 pass@1 从 31.7% 提到 55.4%；Partial Routing 让前沿模型无训练地把子任务委派给廉价 worker，ViBench 70.2 升到 78.5、成本降 19%。唯一一篇是产品级验证：GitHub Copilot 的统一 diff 编辑模型在线 A/B 下输出 token 降 58.93%。

### 1. Building a Unified Inline Code Editing Model for GitHub Copilot

**arXiv**: [2611.33314](https://arxiv.org/abs/2611.33314) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, inline-code-editing, diff-patch-output, reinforcement-learning, github-copilot, Microsoft | **Categories**: cs.CL, cs.LG, cs.SE | **Pages**: 67

**Authors**: Microsoft CodeAI Team; Microsoft VS Code Team; Julia Gong; Benjamin Liggett; Shengjie Ma; Ulugbek Abdullaev; Zhehui Liao; Benjamin Steenhoek; Gaurav Mittal; Fuhui Fang; Satarupa Guha; Hang Zhao

**Affiliation**: Microsoft

**Abstract**

> AI-assisted coding ranges from fully agentic coding to inline code suggestions in the editor. Inline suggestions require predicting a developer's most likely next edit from an editing session. The next edit may lie at the cursor, in nearby lines, or farther away, and one editing intent can span several of these. The preceding system queries separate completion, nearby edit, and long-distance edit models, each with its own output format, in a fixed sequence; it thus cannot express intents spanning distant locations in one response, can require several sequential model calls per suggestion, and prioritizes completion even when a correction would serve better. We present a unified model that predicts all three edit types in one output space: a sequence of anchored diff patches specifying locations, deleted lines, and added lines. This representation permits multiple edits per response, so the client can serve later edits from a cache without further model calls. We train this model in two phases, first unifying next edit and long-distance edit prediction, then adding code completion. We synthesize multi-edit supervision from single-edit data via model pseudolabeling and edit history playback. We use a binary LLM-graded reward, a patch validity taxonomy shared by data filtering, reward, and evaluation, and grader boosting for targeted failure modes. Phase 2 also adapts how the client processes and presents model outputs. In controlled online A/B experiments in GitHub Copilot, Phase 1 significantly reduces time to display by 6.77% and output tokens by 58.93% relative to the three-model baseline. In Phase 2, the 3-in-1 model and client adaptations reduce dismissed suggestions per user by 10.06% relative to the 2-in-1 model paired with the completion model. Throughout this report, we also share our methodology and learnings in evaluation, training, and end-to-end model and system design.

**Key findings**

- **Finding**: 统一模型用一串 anchored diff patch 同时输出补全、邻近编辑与远距离编辑，Phase 1 相对三模型基线把显示时间降低 6.77%、输出 token 降低 58.93%，Phase 2 让每用户被忽略建议再降 10.06%。
- **Inference**: 三种编辑类型落到同一输出空间后，一次响应即可携带多处编辑，客户端能用缓存直接下发后续编辑，省掉的正是原来那几次串行模型调用。
- **Recommendation**: 做 IDE 内联补全的团队可直接照搬「单模型 + anchored diff + 客户端缓存」这套组合，先用离线指标筛模型再上线 A/B，而不是先拆分调用再谈合并。

**Key figures**

*Framework - A single unified model response spanning two edits that completes a message field at the cursor and updates the validation logic a few lines below. Predicting both edits together in a single*

![Building a Unified Inline Code Editing Model for GitHub Copilot - framework](res/2611.33314_framework.png)

*Result - The seven possible NES view kinds as rendered by the VS Code client. The client chooses the rendering based on the diff between the suggested edit and the original code.*

![Building a Unified Inline Code Editing Model for GitHub Copilot - result](res/2611.33314_result.png)

**Why this ranks #1**: 把补全、邻近编辑、远距离编辑三路模型合并成同一个 anchored diff patch 输出空间；Phase 1 在线 A/B 中显示时间降 6.77%、输出 token 降 58.93%，Phase 2 再让每用户被忽略建议降 10.06%，是本轮 llm_core 里少见的、带真实 IDE 落地数据的代码生成改造。

---

### 2. Partial Routing: Trace-Tuned Delegation for Resource-Efficient Agentic Workflows

**arXiv**: [2611.33402](https://arxiv.org/abs/2611.33402) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, agent-routing, model-delegation, cost-efficiency, terminal-bench, University of Toronto | **Categories**: cs.AI, cs.CL | **Pages**: 16

**Authors**: Siddharth Arya; Kshitij Jain

**Affiliation**: University of Toronto; Georgian

**Abstract**

> AI models vary enormously in capability and price. Model routing exploits this by sending easier tasks to cheaper models. However, a single agentic task often combines easy and difficult subtasks, making one model choice for the entire task inefficient. We introduce partial routing, which guides a frontier lead model to delegate suitable subtasks to a cheaper worker model. From both models' past runs, we identify recurring subtasks and measure each model's quality and cost on them. These measurements produce delegation guidance, with a parameter, $δ$, controlling how much is delegated. The lead decides when and what to delegate during execution, without training either model. On held-out tasks from ViBench and Terminal-Bench 4.0, partial routing achieves higher mean task performance than the lead alone and task-level routing. With $δ= 0.75$, it raises the lead's ViBench score from 70.2 to 78.5 at 19% lower cost, and its Terminal-Bench pass rate from 54% to 61% at similar cost. Giving the lead only the subtask breakdown, without a worker, also reduces cost on both benchmarks and raises the Terminal-Bench pass rate. These results show that analysis of past runs can support more efficient planning and more effective delegation, with little cost and implementation overhead.

**Key findings**

- **Finding**: 在 ViBench 与 Terminal-Bench 4.0 的留出任务上，δ=0.75 时 lead 的 ViBench 得分由 70.2 升到 78.5、成本降 19%，Terminal-Bench 通过率由 54% 升到 61%。
- **Inference**: 离线只靠一次 solo rollout 给每个复现子任务打上质量与成本分，再把分数编译成 DELEGATE/CONDITIONAL/KEEP 三档策略，说明按子任务切分比整任务路由更能同时省成本提分。
- **Recommendation**: 同时拥有强模型与廉价模型的团队，可让两者各跑一遍相同任务，再用同一套子任务标注加 LLM 评分直接编译出委派策略，不训练也能拿到大部分收益。

**Key figures**

*Framework - Partial routing. Offline, the lead and the worker each do the same tasks alone, and an LLM annotator then tags each step of their rollouts (gray) with a recurring subtask from a set S; an LL*

![Partial Routing: Trace-Tuned Delegation for Resource-Efficient Agentic Workflows - framework](res/2611.33402_framework.png)

*Result - Cost and quality on the ten held-out ViBench applications, mean of three runs. The oracle curve sweeps θ with hindsight (marked point: θ = 100, as in Table 3); the dashed line is the Pareto*

![Partial Routing: Trace-Tuned Delegation for Resource-Efficient Agentic Workflows - result](res/2611.33402_result.png)

**Why this ranks #2**: 让前沿 lead 模型把子任务委派给更便宜的 worker，全程不训练任何模型；δ=0.75 时 lead 的 ViBench 得分从 70.2 提到 78.5 且成本降 19%，Terminal-Bench 通过率从 54% 提到 61%，是本 direction 里 agent 编排最扎实的一篇。

---

### 3. RankCast: Phase-Aware Rank Balancing in MoE Serving

**arXiv**: [2611.33542](https://arxiv.org/abs/2611.33542) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, moe-serving, expert-parallelism, load-balancing, inference-efficiency, University of Illinois at Urbana-Champaign | **Categories**: cs.AI, cs.DC, cs.LG | **Pages**: 23

**Authors**: Kaidi Fu; Xu-Hao Lu; Pingwei Sun; Jianchao Tan; Yuchen Xie; Xunliang Cai

**Affiliation**: University of Illinois at Urbana-Champaign; Meituan

**Abstract**

> Modern large language model (LLM) inference increasingly adopts disaggregated architectures that separate Prefill (P) and Decode (D) phases. Meanwhile, Expert Parallelism (EP) has been widely adopted in large Mixture-of-Experts (MoE) model serving. However, load imbalance still slows down MoE inference because each layer must wait for the busiest EP rank. The main source of latency differs between prefill and decode. Prefill is compute-bound, and its MoE layers' latency is determined by the maximum token count of the busiest rank. At the same time, under moderate batch sizes, Decode is memory-bound, so the latency is dominated by the maximum active-expert count across ranks. To solve both problems under a unified framework, we present RankCast, a system that reduces rank-level maximum token counts during prefill and active-expert counts during decode. For every token, RankCast preserves the predicted Top-p experts and chooses the remaining k-p from its Top-L candidates (L > k). In prefill, RankCast yields a price per rank that steers flexible assignments to less loaded ranks. In decode, RankCast closes experts on the busiest ranks while preserving the constraints for each token. Both paths are implemented and tested in the state-of-the-art inference frameworks SGLang and DeepEP. We overlap RankCast's kernels with model execution and reuse the existing DeepEP communication channel for metadata transmission. On Qwen3-235B-A22B with EP=8 and Qwen3.5-397B-A17B with EP=16, RankCast removes over 75% of the busiest rank's excess prefill load, improves prefill input throughput by up to 19%, and reduces decode time per output token by up to 10%. The quality cost is below one percentage point.

**Key findings**

- **Finding**: 在 Qwen3-235B-A22B（EP=8）与 Qwen3.5-397B-A17B（EP=16）上，RankCast 消除最忙 rank 超过 75% 的多余 prefill 负载，prefill 输入吞吐最高提升 19%，每输出 token 的 decode 时间最高下降 10%，质量代价不到 1 个百分点。
- **Inference**: prefill 是算力受限、decode 在中等 batch 下是显存受限，两者的瓶颈指标不同，所以在保留 Top-p 并从 Top-L 候选中补齐到 k 个专家的统一约束下，仍需分别用价格重分配与关闭专家两套调度。
- **Recommendation**: 做 EP 大规模 MoE 部署时，应先分别埋点 prefill 的每 rank token 峰值与 decode 的活跃专家峰值，再考虑专家放置或复制，因为论文引用的 CRAFT 结果显示常规复制会挤占 19%–75% 的 KV cache 容量。

**Key figures**

*Framework - RankCast overview. (a) Predicted next-layer routing defines protected Top-p experts and Top-L candidates. (b) Prefill uses rank prices to redistribute flexible assignments and reduce peak to*

![RankCast: Phase-Aware Rank Balancing in MoE Serving - framework](res/2611.33542_framework.png)

*Result - Cross-layer execution of RankCast on one EP rank. Prediction and balancing overlap with model execution, using metadata carried by existing DeepEP communication to compute (a) prefill rank p*

![RankCast: Phase-Aware Rank Balancing in MoE Serving - result](res/2611.33542_result.png)

**Why this ranks #3**: 针对 MoE 服务中每层都要等最忙 EP rank 的同步瓶颈，prefill 按 rank 价格重分配、decode 关掉最忙 rank 上的低价值专家，在 Qwen3-235B-A22B（EP=8）与 Qwen3.5-397B-A17B（EP=16）上消掉最忙 rank 超过 75% 的多余 prefill 负载。

---

### 4. State Space Attention: Learning Context-Dependent Memory Retention

**arXiv**: [2611.33625](https://arxiv.org/abs/2611.33625) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, long-context, bounded-memory, learned-retention, kv-cache, Statistics | **Categories**: cs.CL, cs.LG | **Pages**: 36

**Authors**: Ege Çakar; Cengiz Pehlevan

**Affiliation**: Department of Statistics, Harvard University; John A. Paulson School of Engineering and Applied Sciences, Harvard University

**Abstract**

> Standard attention's key-value cache grows linearly with context length. Bounding it raises the question of what a sequence model should retain for long-context reasoning. We argue this choice should be learned, and introduce State Space Attention (SSA), which learns to keep a bounded set of past representations and reads them with standard attention. A learned scorer rescores every chunk against newly arriving context and the rest of memory. A fixed-context Transformer is then the special case that always keeps the most recent tokens. We train the scorer and reader jointly, either moving gradually from a differentiable soft weighting of memories to hard retention, or with hard retention from the start. To produce signal for the scorer, we generate supervised samples during training, a technique we call recovery. We compare SSA with recurrent models, bounded-memory attention methods, and full-attention Transformers across retrieval, variable tracking, multi-hop reasoning, and language modeling. On our retrieval and reasoning benchmarks, SSA matches or comes within a few points of full attention on most tasks, far outperforms a Transformer with the same readable budget on every long-context retrieval task we evaluate, and matches or outperforms one with about 4 times that budget, while using constant inference memory. The largest remaining gap to full attention at small language model scale is on RULER. SSA makes a fixed number of tokens useful over a longer context, and since it reads memory with standard attention, we propose that it can be stacked with KV cache eviction methods. We also pretrain and post-train 400M-parameter models and measure how SSA's training and inference costs scale with context length and model size. Together, these experiments examine the capabilities and limitations of learned memory retention for long-context sequence modeling.

**Key findings**

- **Finding**: SSA 用学到的打分器配合标准注意力读取器把 KV cache 换成固定大小记忆，在最长达可读预算 24 倍的上下文上完成检索与多跳推理，长上下文线索检索与全注意力仅差 1.3 分，多跳推理在新鲜数据上与全注意力持平。
- **Inference**: 反事实的恢复机制给被丢弃的块发信用分，缓解了硬选择无梯度、读者学不会用记忆导致的信用分配难题；400M 规模的消融中，任何不含恢复机制的训练都没能学会检索。
- **Recommendation**: 想拉长上下文但显存吃紧时，可把 SSA 的保留打分器与现有 KV cache 淘汰法叠着用，先在检索类任务上验证保留策略是否真的选对了块再谈更大规模。

**Key figures**

*Framework - The bounded attention state at chunk step t, for a toy configuration with M = 4, w = 1, and C = 4. Top: the input, with each chunk colored by its role. Middle: the accessible set St, shared*

![State Space Attention: Learning Context-Dependent Memory Retention - framework](res/2611.33625_framework.png)

*Result - The scorer at one eviction decision, in the toy configuration of Figure 1. Each resident and the candidate has a summary token, which a linear head maps to a keep score; the lowest is evicte*

![State Space Attention: Learning Context-Dependent Memory Retention - result](res/2611.33625_result.png)

**Why this ranks #4**: 把线性增长的 KV cache 换成固定大小记忆加学出来的保留策略，在最长为可读预算 24 倍的上下文上仍与全注意力相当，长上下文线索检索上只差 1.3 分，并用 400M 参数模型在 15B token 上预训练后再做长上下文后训练。

---

### 5. Looped Models are Fast Multi-Token Predictors

**arXiv**: [2611.33896](https://arxiv.org/abs/2611.33896) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, speculative-decoding, looped-model, self-speculation, inference-speedup, EPFL | **Categories**: cs.CL, cs.LG | **Pages**: 28

**Authors**: Ayhan Suleymanzade; Sean McLeish; Sehoon Kim; Jinwoo Kim; Antoine Bosselut

**Affiliation**: EPFL; University of Maryland; KAIST

**Abstract**

> Looped language models can adapt computation for predicting a token without a proportional rescaling in unique model parameters by adjusting the number of loops. This property has been used for self-speculative decoding, taking shallow loops as fast drafters and deep loops as verifiers, which is effective since drafting still uses full parameters. In this paper, we show that shallow loops can be also predictive of several future tokens and leverage this to drastically accelerate the inference of looped language models. To that end, we present Floodgates, a simple self-speculative decoding method that appends a block of mask tokens as a suffix and learns via low-rank adaptation to draft these tokens in parallel. Across seven models, five benchmarks, a range of batch sizes, and both greedy and sampled decoding, Floodgates is the fastest lossless decoding method in most cases, attaining up to 7.5x acceleration. Through analysis, we show that this speedup is enabled by all-depth training of looped models, with the shallow drafter's ability to leverage full-depth computation by conditioning on deep prefix cache evaluated during verification.

**Key findings**

- **Finding**: Floodgates 在 7 个 looped 模型、5 个数学/代码/推理基准上，4-loop 模型用单循环草拟平均最高加速 5.1 倍，32-loop 模型配合弹性草拟最高 7.5 倍，贪心解码下在每个模型上都快过此前全部无损方法。
- **Inference**: 草拟端能直接读验证阶段算出的深层 prefix cache，等于免费继承了全深度计算的信息，这正是浅循环能一次预测多个 token 的原因，也解释了为何必须对 looped 模型做全深度训练。
- **Recommendation**: 若手上已有 looped 模型，可直接在其上挂 LoRA 草拟块，并把验证时用到的深层 cache 复用给草拟端，这是改动最小、又不改变输出分布的无损加速路径。

**Key figures**

*Framework - Floodgates is up to 7.5× faster than au- toregressive generation and faster than prior methods on every model. Speedup over plain decoding under greedy decoding at batch size one, averaged ov*

![Looped Models are Fast Multi-Token Predictors - framework](res/2611.33896_framework.png)

*Result - Floodgates drafts a block of tokens with a single loop and verifies it in one decoding step. (Left) A single loop reads the deep prefix cache (purple) computed during the previous verificatio*

![Looped Models are Fast Multi-Token Predictors - result](res/2611.33896_result.png)

**Why this ranks #5**: 让 looped 模型的浅层一次并行草拟多个未来 token，LoRA 只在草拟阶段生效因而无损；7 个模型、5 个基准上平均最高加速 5.1 倍，32-loop 模型配合弹性草拟最高 7.5 倍，是本轮投机解码方向里覆盖最完整的一篇。

---

### 6. Kolpona: An Agentic Framework with Gradient-Free Neuron Programming for RTL Generation

**arXiv**: [2611.33973](https://arxiv.org/abs/2611.33973) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, weight-space-programming, model-editing, rtl-generation, agentic-framework, Bangladesh University of Engineering and | **Categories**: cs.AI, cs.AR, cs.LG | **Pages**: 15

**Authors**: Musa Tur Farazi; Md Nasir Uddin; Soumik Bhattacharjee; Tishna Sabrina; Chowdhury Mohammad Rakin Haider

**Affiliation**: Bangladesh University of Engineering and Technology (BUET); University of Asia Pacific

**Abstract**

> Open-weight large language models (LLMs) for register-transfer level (RTL) design are usually improved by fine-tuning on curated Verilog corpora, which needs large sets of verified designs and GPU training. We present Kolpona, an agentic framework that improves such models without gradient training. Its first component is neuron programming, a new form of weight-space programming (WSP) that writes single neurons in closed form into the weights to remove failure habits found on practice tasks, and keeps each edit only when testbench results on fresh tasks favour it. At inference time, tool-using agents propose designs, and a label-free selection stage delivers one design per task from the specification, the candidates and their simulations alone. On Qwen3.5-4B, edits to 16 neurons raise the VerilogEval v2 pass@1 of the model alone from 31.7% to 55.4%, and the full framework reaches 77.6%. On Qwen3.8-27B, Kolpona lifts pass@1 from 73.1% to 94.9% on VerilogEval v2 and from 66.0% to 92.0% on RTLLM v2.1 on a single 32 GB GPU, above every published system in our comparison. The RTL edits also carry over to Python and raise the pass@1 of the 4B model alone from 84.8% to 91.5% on HumanEval+ and from 67.7% to 77.5% on MBPP+.

**Key findings**

- **Finding**: 在 Qwen3.5-4B 上改动 16 个神经元就把 VerilogEval v2 pass@1 从 31.7% 提到 55.4%，加上多智能体与无标签选择阶段后达到 77.6%；Qwen3.8-27B 上 pass@1 从 73.1% 提到 94.9%，RTLLM v2.1 从 66.0% 提到 92.0%。
- **Inference**: 每个候选设计都能用仿真验证，因此配对 testbench 统计检验给出的是精确信号，这才让梯度自由地写入单个神经元成为可接受的风险，RTL 的改动还能迁移到 Python 任务。
- **Recommendation**: 只有推理卡、拿不到大规模验证语料时，可先在少量练习任务上诊断失败习惯，再用闭式神经元写入加配对 testbench 验收逐条改权重，而不是直接做全参数微调。

**Key figures**

*Framework - Overview of Kolpona. Neuron programming writes single MLP neurons that remove failure habits found on practice tasks, and*

![Kolpona: An Agentic Framework with Gradient-Free Neuron Programming for RTL Generation - framework](res/2611.33973_framework.png)

*Result - A program is one MLP neuron with three hand-written vectors. The trigger opens only where a habit starts, the read measures a signal that the model computes and the write moves the logits of*

![Kolpona: An Agentic Framework with Gradient-Free Neuron Programming for RTL Generation - result](res/2611.33973_result.png)

**Why this ranks #6**: 用闭式公式往 MLP 里写单个神经元以抹掉失败习惯，改动不到 4B 模型 0.005% 的权重：Qwen3.5-4B 的 VerilogEval v2 pass@1 从 31.7% 提到 55.4%，全框架达 77.6%，全程不需要梯度训练。

---

### 7. SpecZip: Efficient Speculative Drafter Training on Compressed Hidden-State Caches

**arXiv**: [2611.35534](https://arxiv.org/abs/2611.35534) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, speculative-decoding, cache-compression, pca-water-filling, training-throughput, NAVER Cloud | **Categories**: cs.CL, cs.DC, cs.LG | **Pages**: 18

**Authors**: Minsub Kim; Jaeeun Kil; Sungjae Lee; Jiwon Ryu; Jeongtae Lee; Hanbae Seo; Hoseung Kim; Sunghwan Shim; Jaegwang Lee; Hyunjoon Jeong; Junhee Yoo; Sunghyeon Woo

**Affiliation**: NAVER Cloud

**Abstract**

> Recent speculative-decoding drafters such as EAGLE-3 and DFlash learn from the hidden states of the target model. Offline training computes and caches these hidden states once, and therefore needs 2-3x less GPU time than online training, which recomputes the hidden states at every step. For a standard training corpus, however, the BF16 cache takes 34-55 TB and does not fit on the local disk of an 8-GPU node. The cache can be compressed with methods developed for KV caches, but quantizers that spread bits equally across dimensions substantially shorten the acceptance length of the drafter. We trace this loss to two properties of the cache. First, as in a KV cache, 99% of the variance of target hidden states lies in 32% of the principal components, and compression must therefore allocate bits by variance. Second, unlike a KV cache, the cache is training data: the drafter learns without the low-variance components but receives the full hidden states at serving, causing a train-serve mismatch. Based on these observations, we propose SpecZip, a system for training drafters on a compressed cache. SpecZip compresses the cache with PCA and reverse water-filling (PCA-RWF), which allocates bits by variance without per-token scales and thus keeps more components at the same size, and can additionally project the removed components out of the first layer of the drafter. Because SpecZip decodes only the kept components on the GPU and overlaps the decoding with training, decompression adds almost no time to a training step. A 16x cache of 2.2-3.4 TB fits on a single node, and DFlash drafters trained on this cache retain 99-101% of the BF16 acceptance length across four targets, including a 122B Mixture-of-Experts (MoE) model. SpecZip thus enables offline training from a single local disk, with 1.95-3.25x higher training throughput than online training.

**Key findings**

- **Finding**: 标准语料的 BF16 隐状态缓存要 34–55 TB，装不进 8-GPU 节点的本地盘；SpecZip 用 16 倍压缩后缓存只需 2.2–3.4 TB，四个目标模型上的 DFlash 草拟器保留 BF16 接受长度的 99–101%，其中包括一个 122B 的 MoE 模型。
- **Inference**: 缓存本质是训练数据而非仅供推理的缓存，drafter 训练时看不到被删的低方差分量、服务时却要面对它们，因此重建误差低并不等于接受长度高，必须按方差分配比特。
- **Recommendation**: 训练 EAGLE-3 或 DFlash 类草拟器时，先测目标模型隐状态的方差集中度（99% 方差落在约 32% 主成分上）并按方差分配比特，再决定压缩比，别按重建误差挑量化器。

**Key figures**

*Framework - Three ways to train a drafter. (a) Online training recom-*

![SpecZip: Efficient Speculative Drafter Training on Compressed Hidden-State Caches - framework](res/2611.35534_framework.png)

*Result - Cumulative variance of Qwen3-4B hidden states and*

![SpecZip: Efficient Speculative Drafter Training on Compressed Hidden-State Caches - result](res/2611.35534_result.png)

**Why this ranks #7**: 把 BF16 下 34–55 TB 的隐状态缓存压到 2.2–3.4 TB 塞进单节点，用 PCA 加反向注水按方差分配比特，DFlash 草拟器保留 BF16 接受长度的 99–101%，离线训练吞吐比在线训练高 1.95–3.25 倍。

---

### 8. Scaling Laws for LLM Memory Sparsity

**arXiv**: [2611.37471](https://arxiv.org/abs/2611.37471) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_core` | **Tags**: LLM-VLM, scaling-law, product-key-memory, sparse-memory, moe-comparison, IDEAS Research Institute | **Categories**: cs.CL, cs.LG | **Pages**: 45

**Authors**: Maciej Stefaniak; Romain Lepert; Mart Van Baalen; Rob Hesselink; Paul N. Whatmough; Babak Ehteshami Bejnordi

**Affiliation**: IDEAS Research Institute; University of Warsaw; Qualcomm AI Research; NVIDIA

**Abstract**

> Sparse memory architectures offer a route to expanding language-model capacity while accessing only a small fraction of parameters per token. Their finer access granularity promises greater sparsity than conventional mixture-of-experts (MoE), but how memory capacity should scale with active computation and training data remains insufficiently understood. We study how architecture and sparsity should vary with parameter and training-compute budgets. We introduce scaling laws for Product Key Memory (PKM) that capture how active parameters, memory capacity, and training tokens jointly determine loss, using 421 measured training endpoints from 44 configurations spanning dense Transformers, PKM, token-indexed memory (STEM), and MoE, with total parameter capacities reaching 21.9B and training budgets reaching 128B tokens. The fitted laws reveal distinct regions of architectural advantage: PKM achieves the lowest predicted loss when capacity is abundant relative to compute, MoE is preferred in an intermediate regime, and dense Transformers become preferable when compute is abundant relative to capacity. Within PKM, increasing capacity at fixed compute favors greater sparsity, whereas increasing compute at fixed capacity favors more active parameters. Along a hardware-calibrated scaling path, PKM maintains lower predicted loss at higher optimal sparsity than MoE, permitting more training tokens and fewer operational FLOPs per token. A complementary roofline analysis estimates a 7.6x PKM token-throughput advantage over MoE in the modeled mobile inference setting. Together, these findings characterize when sparse memory offers advantages in predicted loss and execution efficiency.

**Key findings**

- **Finding**: 标度律基于 421 个实测训练端点与 44 组 dense、PKM、STEM、MoE 配置，参数容量最高 21.9B、训练预算最高 128B token；PKM 在容量相对算力富余时预测损失最低，MoE 居中，算力富余时 dense Transformer 更优。
- **Inference**: 该两变量律在 32 次留出比较中全部优于 Chinchilla、其中 27 次优于 Farseer，说明容量与活跃参数之间的交互项必须显式建模，沿用旧律会给出偏保守的架构选择。
- **Recommendation**: 规划下一轮稀疏化路线时，可先用这条律判断该加容量还是加算力，再按同算力下容量增则稀疏度升的结论调整 PKM 的 bank 大小与检索数。

**Key figures**

*Framework - Architecture attaining lowest loss at parameter and FLOPs constrains. At each training compute budget C and parameter-capacity budget T, heatmap shading shows the lowest predicted loss acros*

![Scaling Laws for LLM Memory Sparsity - framework](res/2611.37471_framework.png)

*Result - PKM scaling-law diagnostics. (a) Observed versus predicted cross-entropy under LLLO30. The training subset has RMSE 4.805e−3; the held-out subset has RMSE 5.860e−3. The shaded square marks t*

![Scaling Laws for LLM Memory Sparsity - result](res/2611.37471_result.png)

**Why this ranks #8**: 用 421 个实测训练端点、44 组配置（参数容量最高 21.9B、训练预算最高 128B token）拟合出 PKM 的标度律，给出容量富余用 PKM、中间区间用 MoE、算力富余用 dense 的分区结论，移动端 roofline 估算比 MoE 有 7.6 倍吞吐优势。

---

## VLM 核心（多模态架构 / 理解 / 视频 / GUI agent） · `vlm_core` (5 papers)

5 篇把 VLM 的「看」拆成看得准、看得省、看得安全三件事。看得准：TimeLens 用通用 LLM 读权重与激活定位，无梯度修补视频定位错误，改一处 MLP 就让 mIoU 涨 7.9、30 分钟以上视频涨 18.3；Four Tokens to Find Waldo 把开放式裁剪放大搜索压成确定性三回合流程，只微调四个前缀 token 就冻结主干。看得省：DeLoVi 用预训练决策模型给长视频候选字幕打分并自动演化检索策略，输入 token 平均减少 34 倍。看得安全：AVERT 只在答案依赖被注入方向时投影掉异常值子空间，四个 VLM 的攻击成功率从 86% 到 90% 降到最多 0.6%，13 个基准效用保持 96% 以上。CoDiCount 则把数东西从帧数问题改写成运动学问题，7B 扩散 VLM 在 MotionBench 上超过 GPT-5.1。

### 9. Temporal Weight Surgery: Repairing Video Grounding with LLM Editors

**arXiv**: [2611.33339](https://arxiv.org/abs/2611.33339) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, temporal-grounding, weight-space-programming, model-diagnosis, video-vlm, Computer Science | **Categories**: cs.CL, cs.CV | **Pages**: 35

**Authors**: Ali Asgarov; Chris Thomas

**Affiliation**: Department of Computer Science, Virginia Tech

**Abstract**

> A surgeon first finds what is wrong, then fixes only that part. We use this idea for video grounding, where video-language models often find the right moment in a long video but write its time wrong. In Temporal Weight Surgery (TWS), a general-purpose LLM reads the model's weights and activations, finds where the error arises and repairs it there, without gradients. Separate sessions find the same cause, and this diagnosis of where and why the model fails is our main contribution. Three GPT-6 Astra sessions trace a dropped digit in TimeLens-8B to one MLP layer, and the largest edit gains 7.9 mIoU on 1,215 unseen questions and 18.3 on videos of 30 minutes or more. Two Claude Opus 5.5 sessions trace minutes written as seconds in Qwen3-VL-8B to the separator and gain 2.9 and 1.3. Before any edit, its answers often have the right minute and the wrong separator, and fixing only the separator lifts their mIoU from 13.1 to 19.2. Every improving edit beats a random edit of its size, and the edited models run as fast as before.

**Key findings**

- **Finding**: 三个 GPT-6 Astra 会话把 TimeLens-8B 的丢数字错误定位到同一个 MLP 层，最大一次编辑在 1,215 条 VUE-TR 与 VUE-TR-V2 未见问题上加 7.89 mIoU，在 422 条长于 30 分钟的视频子集上加 18.27（6.79 升到 25.06 mIoU）。
- **Inference**: 只改分隔符就能把 Qwen3-VL-8B 的 mIoU 从 13.1 提到 19.2，说明这类失败多出在怎么写时间而不是看没看对，所以定位因果比换模型结构更省，被编辑模型的推理速度也不变。
- **Recommendation**: 遇到视频 grounding 时间写错时，先做两个诊断——答案首个数字是否为真实起始分钟、错误是否集中在某几层的 query 与 value 投影，再决定是修权重还是改后处理规则。

**Key figures**

*Framework - TEMPORAL WEIGHT SURGERY repairs video grounding by diagnosing failures and editing weights without gradients. Editors work independently. (a–d) In this Qwen3-VL-8B example, Claude traces a t*

![Temporal Weight Surgery: Repairing Video Grounding with LLM Editors - framework](res/2611.33339_framework.png)

*Result - The TWS editor diagnoses failures and writes weight updates through two tools. In the shaded editing loop, the editor calls the GPU forward-pass tool, which runs practice batches by generati*

![Temporal Weight Surgery: Repairing Video Grounding with LLM Editors - result](res/2611.33339_result.png)

**Why this ranks #9**: 让通用 LLM 直接读权重与激活、定位视频 grounding 写错时间的具体成因并做无梯度修补：TimeLens-8B 最大一次编辑在 1,215 条未见问题上加 7.89 mIoU，30 分钟以上长视频子集加 18.27，是本 direction 里最直接的 grounding 修复工作。

---

### 10. Searching Ultra-Long Videos with Decision Models

**arXiv**: [2611.33368](https://arxiv.org/abs/2611.33368) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, long-video, decision-model, evidence-retrieval, video-qa, University of North Carolina at Chapel | **Categories**: cs.CV | **Pages**: 20

**Authors**: Ce Zhang; Baiqi Li; Seongsu Ha; Gedas Bertasius

**Affiliation**: University of North Carolina at Chapel Hill

**Abstract**

> Understanding ultra-long videos requires retrieving sparse, query-relevant evidence from extensive video histories. Existing similarity-based retrieval methods are efficient, but they encode the question and the video content independently and thus often miss evidence whose relevance requires reasoning over both. Generative large language models (LLMs) can perform such reasoning, but they typically generate text over multiple rounds of search, which makes each query slow and costly. In this work, we introduce DeLoVi (Decision Models for Long Video), a framework that leverages pretrained decision models to retrieve evidence from ultra-long videos. Like an LLM, a decision model reads the question together with the candidate evidence, so it can reason over both. Unlike an LLM, it directly outputs a relevance score without generating text, which makes it fast and inexpensive. We first present DeLoVi-S, a simple method that generates captions for short video clips and uses a decision model to rank those captions by their relevance to a question. A generative LLM then answers the question using the top-ranked captions. Despite its simplicity, DeLoVi-S achieves state-of-the-art performance on three ultra-long video understanding benchmarks, EgoLifeQA, EgoMemReason, and MM-Lifelong, and generalizes effectively to long-video understanding benchmarks, VideoMME-L and LVBench. However, DeLoVi-S scores every caption for every question, so its cost grows linearly with video length. To reduce this cost, we propose an automated policy evolution framework that iteratively refines the memory construction and retrieval policies around a fixed pretrained decision model. The resulting method, DeLoVi-E, maintains comparable performance while reducing input tokens by 34x on average compared with DeLoVi-S. It also runs over 3x faster than the best prior method on EgoLifeQA while achieving higher accuracy.

**Key findings**

- **Finding**: DeLoVi-S 在 EgoLifeQA 上比最强前作 MERIT 高 4.0% 准确率，并拿下 EgoLifeQA、EgoMemReason、MM-Lifelong 三个超长视频基准的最好成绩；DeLoVi-E 平均把输入 token 降到 DeLoVi-S 的 1/34（EgoLifeQA 上 29 倍），比 MERIT 快 3.8 倍且准确率高 1.0%。
- **Inference**: decision model 不生成文本、只输出相关性分数，因此能在一次提问里判掉成百上千个候选而不像 LLM 那样多轮生成，把周长视频上百万 token 的检索成本压了下来。
- **Recommendation**: 做超长视频问答时，可先用 decision model 对全部字幕候选打分做粗筛，再让生成式 LLM 只读排序靠前的字幕作答，把记忆构建与检索策略交给自动策略演化去迭代。

**Key figures**

*Framework - Accuracy and runtime on EgoLifeQA. All methods use GPT-6 Luna as the LLM, and runtime is measured per ques- tion. DeLoVi-S achieves the highest accuracy, and DeLoVi-E is the fastest method w*

![Searching Ultra-Long Videos with Decision Models - framework](res/2611.33368_framework.png)

**Why this ranks #10**: 用预训练 decision model 同时读问题与候选片段、直接输出相关性分数来检索超长视频证据，DeLoVi-S 在 EgoLifeQA 上比最强前作 MERIT 高 4.0%，演进出 DeLoVi-E 后平均省 34 倍输入 token、比 MERIT 快 3.8 倍且准确率还高 1.0%。

---

### 11. AVERT: Anomalous Value Erasure with Response Testing against Visual Prompt Injection

**arXiv**: [2611.33532](https://arxiv.org/abs/2611.33532) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, visual-prompt-injection, test-time-defense, value-subspace, vlm-safety, Hong Kong University of Science and | **Categories**: cs.CV | **Pages**: 21

**Authors**: Newt Hue-Nam K. Nguyen; Jui-Yu Ho; Wei-Han Chen; Pin-Yen Ting; Yangqiu Song; Shang-Tse Chen; Jun-Cheng Chen

**Affiliation**: The Hong Kong University of Science and Technology; National Taiwan University; University of British Columbia; New York University; Academia Sinica

**Abstract**

> Vision Language Models (VLMs) are vulnerable to visual prompt injection, in which an adversarially perturbed image forces the model to respond with the attacker's chosen content, such as malicious tool calls, website links, or advertisements, sometimes regardless of the user's question. Existing defenses, such as diffusion-based purification and image-token masking, mitigate these attacks at a substantial cost to the model's utility on benign inputs. To address this challenge, we propose AVERT, which removes adversarial feature directions only when the model's answer depends on them. Our key procedures involve identifying anomalous value subspaces and detecting answer dependence. To identify the anomalous value subspace, we compare the statistics of each input's attention-head outputs with those of clean images and extract the directions along which the input deviates the most. We then project out these directions to remove the injected content. Because the same directions also carry benign visual information, we apply the removal only to answers that depend on them, namely answers whose likelihood collapses once the directions are removed or that are as likely under unrelated questions as under the user's question. Against white-box attacks on four VLMs (Qwen2-VL, Qwen2.5-VL, LLaVA, InternVL2.5) and four injection benchmarks, AVERT lowers average attack success from 86-90% to at most 0.6% while retaining at least 96% of undefended utility averaged over thirteen benchmarks. Its defense-utility F-score ($F_{DU}$), the harmonic mean of attacks stopped and utility retained, is 98.0-99.1 and the highest among all compared defenses on every model.

**Key findings**

- **Finding**: 在 Qwen2-VL、Qwen2.5-VL、LLaVA 与 InternVL2.5 上白盒攻击的平均成功率从 86–90% 降到最多 0.6%，13 个基准上至少保留 96% 的未防御效用，防御-效用 F 分为 98.0–99.1，且在每个模型上都是被比较的防御里最高。
- **Inference**: 注入方向同时携带正常视觉信息，把抹什么与何时抹分开——只在答案似然塌缩、或对无关问题同样可能时才动手——才能在压住攻击的同时保住细粒度效用。
- **Recommendation**: 给 VLM 接入外部图像时，可先做输入相关的注意力头 value 子空间异常检测，再用两次重打分（去方向、换问题）判断是否需要重新生成，从而避免无条件净化带来的效用损失。

**Key figures**

*Framework - AVERT at a glance. An attacked image makes the VLM ignore the question (”Please classify this image“) and output the attacker’s text. AVERT re-scores the answer twice: once with the image’s*

![AVERT: Anomalous Value Erasure with Response Testing against Visual Prompt Injection - framework](res/2611.33532_framework.png)

*Result - AVERT runs in three stages at inference time. (a) Generate: the VLM answers the question q about the image x as usual, giving the answer y. (b) Anomalous Value Subspace (AVS): from the same*

![AVERT: Anomalous Value Erasure with Response Testing against Visual Prompt Injection - result](res/2611.33532_result.png)

**Why this ranks #11**: 测试期不重训模型、只在答案依赖异常方向时才抹除它：四个 VLM、四类注入基准上把平均攻击成功率从 86–90% 压到不超过 0.6%，同时在 13 个基准上保留至少 96% 的原始效用，防御-效用 F 分 98.0–99.1。

---

### 12. Counting Beyond Frames: Codec Motion Tells Frozen Diffusion VLMs How Many

**arXiv**: [2611.34657](https://arxiv.org/abs/2611.34657) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, video-counting, codec-motion, diffusion-vlm, training-free, Peking University Shenzhen Graduate School | **Categories**: cs.CV | **Pages**: 14

**Authors**: Zhuoqin Li; Jiayu Ding; Ge Li

**Affiliation**: Peking University Shenzhen Graduate School, Peking University; Harbin Institute of Technology, Shenzhen

**Abstract**

> Counting how many times something happens is among the simplest questions about a video and among the hardest for video-language models, autoregressive and diffusion alike. The difficulty lies between the frames: a model samples only a few of them, while each repetition unfolds as movement in between. Video codecs already record this movement densely as block displacements, and codec-based video models use it to shape their visual input. We are the first to show that this motion provides direct evidence for the count: a candidate count is a testable motion hypothesis, and unwinding the cycles it implies measures how strongly the observed directions support it. We present CoDiCount, a unified training-free framework that turns this test into a count potential and applies it while a frozen diffusion vision-language model (dVLM) denoises its answer. At every denoising step, structured count messages map each option letter, or each grammar-valid edit of an open integer, to the count it expresses and reweight the model's own probabilities within that set. Consistent gains over the official decoders on MotionBench, TOMATO, and SVCBench demonstrate the broad generalization of CoDiCount across diffusion models, datasets, and diverse counting tasks. With CoDiCount, a 7B dVLM outperforms GPT-5.1 and Gemini-2.5-Pro on MotionBench, surpasses GPT-4o and much larger open models on TOMATO, and matches GPT-5.4 on SVCBench.

**Key findings**

- **Finding**: 训练无关的 CoDiCount 把 MotionBench 准确率从 Dream-VL 的 23.0% 提到 57.5%、LaViDa 的 23.2% 提到 55.2%，在 SVCBench 周期动作上把 Dream-VL 的 GPA 从 0.0 提到 66.1。
- **Inference**: 计数难在重复动作发生在采样帧之间，而编解码器的运动矢量恰好密集记录了这些位移，把候选计数当成可检验的运动周期假设就能直接给分，无需训练。
- **Recommendation**: 需要在视频里数次数时，先检查所用模型是否暴露编解码运动矢量，有的话直接用周期解卷绕打分做零训练增强，没有再考虑专门训练重复计数模型。

**Key figures**

*Framework - Codec motion tells a frozen diffusion VLM how many. Video codecs record the movement between the sampled frames, and CoDiCount turns this motion into a count potential ℓ(n) that tests every*

![Counting Beyond Frames: Codec Motion Tells Frozen Diffusion VLMs How Many - framework](res/2611.34657_framework.png)

*Result - CoDiCount turns codec motion into count evidence inside the denoising of a frozen dVLM. Left: reference-normalized, motion-compensated cell velocities define directions and motion progress.*

![Counting Beyond Frames: Codec Motion Tells Frozen Diffusion VLMs How Many - result](res/2611.34657_result.png)

**Why this ranks #12**: 把视频编解码器的运动矢量当作计数的直接证据，在冻结的 diffusion VLM 去噪过程中用计数消息重加权答案：MotionBench 上 Dream-VL 从 23.0% 提到 57.5%、LaViDa 从 23.2% 提到 55.2%，7B dVLM 反而超过 GPT-5.1 与 Gemini-2.5-Pro。

---

### 13. Four Tokens to Find Waldo: Steering Deterministic Visual Search in Frozen VLMs

**arXiv**: [2611.35551](https://arxiv.org/abs/2611.35551) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `vlm_core` | **Tags**: LLM-VLM, visual-search, fine-grained-grounding, prefix-tuning, frozen-vlm, Google | **Categories**: cs.AI, cs.CV | **Pages**: 22

**Authors**: Feng Wang; Yaojie Liu; Zeeshan Hayder; Vu Minh Hieu Phan; Alan Yuille; Wen-Sheng Chu

**Affiliation**: Google; Johns Hopkins University

**Abstract**

> To tackle fine-grained visual reasoning, such as the classic "Where is Waldo?", recent Vision-Language Models (VLMs) adopt active visual search, which dynamically examines images in a multi-turn paradigm. Existing methods execute the search as a sequential chain of crop-and-zoom actions and reasoning across turns, resulting in an open-ended trajectory that requires costly full-backbone reinforcement learning (RL) and incurs high latency. In fact, modern VLMs can already reason over the global scene and locate regions of interest in a single turn, allowing them to be analyzed independently for fine local details rather than through step-by-step exploration. Building on this insight, we collapse open-ended search into a deterministic three-turn trajectory: the VLM first proposes a search policy and all candidate crops from the global view, next inspects each zoomed-in patch in parallel to produce local findings, and then aggregates them into a final answer. Fully leveraging the VLM's own capabilities, we can steer this search simply by learning as few as four prefix tokens via supervised fine-tuning while keeping the model completely frozen. Across five challenging fine-grained benchmarks, our method consistently outperforms both multi-turn RL methods and frontier proprietary models, surpassing Claude Opus 4.8 by 15.3% on WaldoBench and boosting Gemini 3.1 Pro by up to 50.4% when transferring proposed crops as a plug-and-play visual front-end.

**Key findings**

- **Finding**: 方法只训练 4 个前缀 token 就能让冻结 VLM 走完确定性的三轮搜索，在 WaldoBench 上超过 Claude Opus 4.8 达 15.3%，作为即插即用视觉前端给下游 VLM 带来 50.4%–54.6% 的准确率提升。
- **Inference**: 现代 VLM 单轮已能拆解全局场景里的区域子任务，缺的只是局部细节，所以并行检查所有候选裁剪比逐轮试探更省时，也不需要昂贵的全骨干多轮强化学习。
- **Recommendation**: 做小目标定位时，可让模型第一轮直接输出带缩放比例的裁剪代码，第二轮把裁剪并行送入骨干、第三轮再汇总，不必训练整条多轮 RL 轨迹。

**Key figures**

*Framework - Where is Waldo? A demonstration of the fine-grained visual reasoning bottleneck in modern VLMs. When searching crowded scenes, standard models lose fine details during downsampling, while op*

![Four Tokens to Find Waldo: Steering Deterministic Visual Search in Frozen VLMs - framework](res/2611.35551_framework.png)

*Result - Comparison of active visual search paradigms. (a) Open-Ended Sequential Search searches one step at a time over a variable horizon (T turns), moving across missed regions (• × ) and refining*

![Four Tokens to Find Waldo: Steering Deterministic Visual Search in Frozen VLMs - result](res/2611.35551_result.png)

**Why this ranks #13**: 把开放式多轮视觉搜索收敛成提议、并行放大检查、汇总这三轮固定轨迹，只用 4 个前缀 token 微调引导且骨干全程冻结，五个细粒度基准上超 Claude Opus 4.8 达 15.3%，把裁剪当插件前端还能给 Gemini 3.1 Pro 带来最高 50.4% 提升。

---

## LLM / VLM 的 RL 与偏好优化 · `llm_vlm_rl` (7 papers)

7 篇的主线是「奖励信号从哪来」和「失败 rollout 怎么用」。Failed Rollouts Still Teach 用 repair witness（canonical token edit distance 最近实现）监督 GRPO 的失败提议，19 个设定全部超过 GRPO，HumanEval+ 修好 73% 到 82% 的 bug、领先 37 到 58 个点；Single-Database Rewards Are Hackable 则证明单一数据库奖励本身可被 hack——反事实数据库奖励把 buggy query 被全额支付的比例从 29.5% 降到 16.8%、reward hack 从 54.1% 降到 1.9%。把奖励与 advantage 定位到可解释证据的两篇：RelPRM 用关系证据自蒸馏做视觉过程奖励模型，VPB 66.2%、RPB 68.4%，较 VisualPRM-8B 提升 4.2 与 9.9 个点；ClueRL 把 advantage 定位到思维链里的实体线索，MMStar 上 Qwen3.5-4B 提升 4.4 分。其余三篇在机制本身上下功夫：MemRU 用 Read SFT 加 Use GRPO 训 VLM 读多模态记忆，8B 模型超过 Qwen3-VL-32B；DLaR 按置信度与熵融合信号逐 token 调扰动强度；Maco-RL 用配额式异步 rollout 调度器把 Qwen3.5-27B 总分从 43.6 推到 60.1。

### 14. Failed Rollouts Still Teach: Teacher-Free Supervision for Code Repair

**arXiv**: [2611.35651](https://arxiv.org/abs/2611.35651) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, verifiable-reward, code-repair, grpo, zero-advantage, teacher-free, School of Engineering | **Categories**: cs.LG | **Pages**: 19

**Authors**: Chenyu Zhou; Qiliang Jiang; Shuning Wu; Xu Zhou

**Affiliation**: School of Engineering, Institute of Science Tokyo; College of Control Science and Engineering, Zhejiang University; Department of Electrical and Computer Engineering, National University of Singapore

**Abstract**

> Reinforcement learning for code repair pays one verifier call per proposal, yet a failed call reveals only that the program is wrong, not what it should have been. On HumanEval+ repair, over three quarters of GRPO updates have uniform rewards and no reward gradient. We introduce repair witnesses, which supervise each failed proposal with the nearest program in a bank of verified implementations under canonical token edit distance. Bootstrapping the bank from the model's own passing proposals needs no teacher or reference. One retrieval rule yields three operating points: offline (no online calls), online, and success-projected witnesses. Under equal online budgets, online witnesses learn faster and finish above GRPO in all 19 settings (five benchmarks, ten models, 1.7B to 32B), repairing 73% to 82% of held-out HumanEval+ bugs at low temperature, 37 to 58 points above GRPO. With a self-bootstrapped bank, construction included, Qwen3-14B reaches 94% on a hard repair task in 230 calls and matches GRPO's 1,600-call accuracy of 68% with 6.5 times less training GPU time. From a cold start on MBPP+ and LiveCodeBench, witnesses repair 52% and 47% of held-out bugs on functions that begin with a self-generated program, versus GRPO's 1% and 4% (78% against 7% on MBPP+ at 1,200 calls). On every HumanEval+ model, online witnesses write correct programs outside the bank more often than GRPO succeeds at all and beat GRPO even when it mixes a reference into every group. The nearest witness teaches faster than farther ones in every comparison, and the trained policies transfer to unseen functions.

**Key findings**

- **Finding**: HumanEval+ 修复任务上 78% 到 98% 的 GRPO 更新奖励全同、优势全零，Hanoi-Hard 上 Qwen3-14B 跑满 400 次调用后停在 41.9%，还不如 43.0% 的基线准确率。
- **Inference**: 失败 rollout 仍可通过「与已验证正确程序的 token 编辑距离最近」取到一个监督目标，因此无梯度的那部分更新可以改造成有监督的学习信号。
- **Recommendation**: 做代码修复 RL 先统计组内奖励方差，若零优势更新占比超过 70%，应改用自举验证库加最近邻监督目标，而不是继续调 GRPO 的学习率或分组大小（论文中 3e-5 与 3e-4 都无效）。

**Key figures**

*Framework - Failed proposals still supply a learning target. Left: on a HumanEval+ defect in words_string, every proposal fails, so GRPO*

![Failed Rollouts Still Teach: Teacher-Free Supervision for Code Repair - framework](res/2611.35651_framework.png)

*Result - With every bank-construction call charged, self- bootstrapped repair witnesses reach GRPO’s 1,600-call accuracy after 177.6 calls on Hanoi-Hard with Qwen3-14B. Top: held-out accuracy against*

![Failed Rollouts Still Teach: Teacher-Free Supervision for Code Repair - result](res/2611.35651_result.png)

**Why this ranks #14**: 在 HumanEval+ 修复上，78% 到 98% 的 GRPO 更新组内奖励全同、优势为零；该文把失败提议配给「已验证程序库」中按规范化 token 编辑距离最近的修复证人，Qwen3-14B 在 Hanoi-Hard 上用 230 次调用达 93.6%，而 GRPO 用 1,600 次调用只有 68.3%。

---

### 15. Read Before You Use: Improving Visual Memory Utilization in Vision-Language Models

**arXiv**: [2611.33687](https://arxiv.org/abs/2611.33687) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, multimodal-memory, vlm, grpo, read-probe, long-horizon-agent, IPAI | **Categories**: cs.AI, cs.CV | **Pages**: 22

**Authors**: Junseok Kim; Kyungmin Min; Kyomin Jung

**Affiliation**: IPAI, Seoul National University; Dept. of ECE, Seoul National University

**Abstract**

> Multimodal memory enables long-horizon vision-language agents to preserve and retrieve past experiences. While prior research has focused on memory construction and retrieval, effectively using the provided memory remains a challenge for vision-language models (VLMs). We find that VLMs often fail to answer downstream questions even when sufficient multimodal evidence is provided. To investigate why VLMs struggle, we replace memory images with reference captions and observe substantial performance gains, suggesting difficulties in reading visual evidence directly. However, model-generated captions may omit critical information, limiting this approach in practice. These limitations motivate a closer examination of memory utilization, revealing failures in both evidence reading and downstream question answering. Building on this distinction, we propose \textbf{MemRU}, a two-stage training framework that improves evidence reading through supervised fine-tuning (Read SFT) and downstream evidence utilization through Group Relative Policy Optimization (Use GRPO). Experimental results demonstrate that our 8B model generalizes across three unseen multimodal memory systems, outperforming Qwen3-VL-32B and approaching GPT-5-mini.

**Key findings**

- **Finding**: 在证据充分（Gold Evidence）时三个 VLM 准确率仍只有 61.8% 到 70.2%，把记忆图像换成参考字幕后提升逾 20 个百分点；换成模型生成字幕后答案充分率只剩 60.8% 到 67.3%，准确率反降 5.3 到 7.0 个百分点。
- **Inference**: 瓶颈既在读图又在用证据，而「图像转文本」这条捷径会丢掉后续问题需要的信息，所以必须训练模型本身去读像素，再单独优化下游答题。
- **Recommendation**: 做多模态记忆 agent 时先上 read probe，把失败拆成「读失败」（占比 20.9% 到 21.9%）与「用失败」（28.9% 到 32.2%）两类，再分别决定补 SFT 还是补 GRPO 奖励，不要只改记忆构建与检索。

**Key figures**

*Framework - From multimodal memory reading failures to effective utilization. (a) Given multimodal memory with sufficient visual and textual evidence, an image read probe is constructed to assess whethe*

![Read Before You Use: Improving Visual Memory Utilization in Vision-Language Models - framework](res/2611.33687_framework.png)

*Result - Sufficiency does not guarantee successful memory utilization. The top group compares three VLMs under Gold Ev- idence, while the bottom group compares three multimodal mem- ory systems using*

![Read Before You Use: Improving Visual Memory Utilization in Vision-Language Models - result](res/2611.33687_result.png)

**Why this ranks #15**: 该文把「读出证据」与「用好证据」拆成两阶段：Read SFT 用 read probe 监督微调，Use GRPO 用问答奖励做组相对策略优化；8B 模型在三个未见记忆系统上的跨系统平均准确率由 53.8% 升到 60.5%，超过 Qwen3-VL-32B 的 59.4%。

---

### 16. RelPRM: Grounding Visual Process Reward Models in Relational Evidence

**arXiv**: [2611.33903](https://arxiv.org/abs/2611.33903) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, process-reward-model, visual-relation, multimodal-reasoning, self-distillation, consistency-training, Huazhong University of Science and | **Categories**: cs.CV | **Pages**: 15

**Authors**: Zhaoxing Zhang; Ziqiu Gui; Cheng Chen

**Affiliation**: Huazhong University of Science and Technology; Xiaohongshu

**Abstract**

> Visual process reward models (PRMs) can detect calculation errors yet assign high scores to steps that misread visual relations. Supervision based on subsequent answer success does not directly establish whether a step's relational claim holds. To strengthen visual-relation verification, we first build an automated pipeline that programmatically verifies each claim and identifies the required objects, relations, and image regions. It produces RelProcessTrain and RelProcessBench (RPB), which tests whether scores respond appropriately to relational evidence through controlled image edits and step rephrasings. Building on this pipeline, we further introduce RelPRM, a visual-relation-oriented method for process reward modeling with two training mechanisms. Relation-evidence self-distillation constructs views preserving necessary objects, relations, and dependencies, reducing the burden of finding decisive evidence in complex scenes and transferring reliable evidence-assisted judgments to full images. Relation-evidence-driven consistency training encourages appropriate score changes when relation edits reverse a step's truth, stability under irrelevant edits, and similar score changes across paraphrases. At inference, RelPRM directly scores the current step using only the original image and reasoning context. RelPRM achieves 66.2% on VisualProcessBench (VPB) and 68.4% on RPB, gains of 4.2 and 9.9 percentage points over VisualPRM-8B. These results show that training for visual relations improves both relational verification and step assessment across broader multimodal reasoning tasks.

**Key findings**

- **Finding**: 在 100 道配对题上 VisualPRM 只把 64% 的视觉关系对排对，计算对却能排对 95%；RelPRM 把关系对提到 82%、计算对提到 97%，两者差距从 31 个百分点缩到 15 个。
- **Inference**: 仅用后续答案成败做过程监督无法保证中间一步的关系断言成立，必须由可执行程序直接判定每一步真值，并构造会翻转该步真假的受控图像编辑来教模型响应证据变化。
- **Recommendation**: 训练多模态 PRM 前先量化「关系类错误」与「计算类错误」的比例；若关系判别明显偏弱，应补程序化关系数据（如 12,000 个训练家族、1,666,296 条步标签），而不是继续堆蒙特卡洛 rollout 标注。

**Key figures**

*Framework - RelPRM corrects a visual-relation ranking. (a) Both models favor the correct calculation. Only RelPRM favors the cor- rect description of side y. (b) On 100 paired questions, RelPRM ranks 18*

![RelPRM: Grounding Visual Process Reward Models in Relational Evidence - framework](res/2611.33903_framework.png)

*Result - RelProcess data construction. Families are assigned to splits before generation. (a) Task depth follows necessary program dependencies, while clutter varies around the same required evidence*

![RelPRM: Grounding Visual Process Reward Models in Relational Evidence - result](res/2611.33903_result.png)

**Why this ranks #16**: 面向视觉过程的 PRM 用程序化可验证的关系真值训练：RelPRM-8B 在自建 RelProcessBench 上 68.4%、比 VisualPRM-8B 高 9.9 个百分点，在 VisualProcessBench 上 66.2%、高 4.2 个百分点，并把关系排序正确率从 64% 提到 82%。

---

### 17. DLaR: Dynamic Stochasticity Control for Latent Reasoning in Large Language Models

**arXiv**: [2611.33962](https://arxiv.org/abs/2611.33962) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, latent-reasoning, stochasticity, grpo, exploration, math-reasoning, [unverified] | **Categories**: cs.CL, cs.LG | **Pages**: 14

**Authors**: Xiaocheng Luo; Peng Xu; Zaifu Zhan; Xiangyu Duan

**Affiliation**: [unverified]

**Abstract**

> Latent reasoning enables LLMs to operate in continuous embedding space, yet existing methods suffer from deterministic inference that precludes exploration of diverse reasoning paths. While recent approaches inject stochasticity to restore exploration, we identify two fundamental limitations: \textit{uniform stochasticity} across all steps is suboptimal, and unconstrained perturbations disrupt reasoning coherence. We propose Dynamic Stochasticity Control for Latent Reasoning (DLaR), a framework with two complementary mechanisms that operate at different temporal granularities within the GRPO reinforcement learning framework. At the token level, Adaptive Stochasticity Modulation (ASM) dynamically adjusts perturbation intensity at each latent step based on a confidence-entropy fusion signal, increasing exploration when the model is uncertain and preserving stability when confident. At the training level, Training-Aware Stochasticity Tuning (TAST) progressively decays the base stochasticity level following a curriculum schedule. Through this dual-level design, DLaR establishes a hierarchical exploration-exploitation strategy that operates at both token and training levels. Extensive experiments on four in-distribution and three out-of-distribution mathematical reasoning benchmarks demonstrate that DLaR achieves the highest average performance across model scales, reaching 27.9%/50.6% Pass@1/Pass@8 on Llama-3.2-1B and 46.8%/68.2% on Qwen2.5-1.5B. Code: \href{https://github.com/xiaocen-luo/DLaR}{https://github.com/xiaocen-luo/DLaR}.

**Key findings**

- **Finding**: 在 GSM8K 上对 Llama-3.2-1B 每题采样 8 条轨迹后，各隐步置信度始终高于 0.97，且正确轨迹的熵明显高于错误轨迹，说明固定温度无法反映模型是否走对方向。
- **Inference**: 消融中去掉 TAST 后 1B 模型平均 Pass@1 从 27.9% 掉到 21.1%、Pass@8 从 50.6% 掉到 44.8%，去掉 ASM 掉到 22.8%/48.5%，说明全局课程衰减与局部置信度-熵融合必须同时存在。
- **Recommendation**: 在 GRPO 里做隐空间推理时，先分别验证「全局衰减」与「逐 token 自适应」两个旋钮，可从 τ_start=0.35、τ_end=0.02 的线性调度起步，不要沿用固定噪声强度。

**Key figures**

*Framework - Empirical motivation for dynamic stochasticity control. (a) Confidence remains uniformly high across latent steps. (b) Correct paths maintain higher entropy than incorrect ones. (c) Fixed pe*

![DLaR: Dynamic Stochasticity Control for Latent Reasoning in Large Language Models - framework](res/2611.33962_framework.png)

*Result - Overview of the DLaR framework. The rollout stage samples trajectories with adaptive perturbation intensities, while the optimization stage computes unified gradients for both latent and dis*

![DLaR: Dynamic Stochasticity Control for Latent Reasoning in Large Language Models - result](res/2611.33962_result.png)

**Why this ranks #17**: 针对隐空间推理里「所有步统一加同一强度扰动」的缺陷，DLaR 在 GRPO 框架内用 ASM 做 token 级自适应扰动、用 TAST 做训练级课程衰减；Llama-3.2-1B 上平均 Pass@1/Pass@8 达 27.9%/50.6%，而 GRPO 只有 21.5%/46.8%。

---

### 18. Single-Database Rewards Are Hackable: Counterfactual Execution for Trustworthy Text-to-SQL RL

**arXiv**: [2611.34363](https://arxiv.org/abs/2611.34363) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, reward-hacking, text-to-sql, grpo, reward-design, verifier-audit, Artificial Intelligence and Machine | **Categories**: cs.CL, cs.DB, cs.LG | **Pages**: 12

**Authors**: Shreshth Rai; Rishii Kumar Singh; Aksh Aggarwal

**Affiliation**: Artificial Intelligence and Machine Learning Society (AIMS-DTU); Delhi Technological University

**Abstract**

> Reinforcement learning (RL) for text-to-SQL agents pays a query when its result matches the reference on one database. However, a wrong query can match by luck when the data lack the rows that expose its bug. We study a counterfactual-database (CF) reward that also runs the final query on a few hidden, code-generated copies of the database and pays only if all results match (strict form) or by the share matched (mean form). On 1,302 synthetic audit questions, the strict form lowers the share of buggy queries paid in full from 29.5% to 16.8% and of reward hacks from 54.1% to 1.9%, rejecting 0 of 2,847 correct queries; copies from a family-blind generator do about as well. In a controlled GRPO comparison on a 3.35B model with three seeds per arm, training on the mean form did not improve in-domain accuracy (8.4% vs 11.7%), because the two rewards disagreed on only 5-7% of rollouts; on Spider it gained 1.6 points. One seed reverses both signs, so single-seed reward comparisons mislead. Code: https://github.com/RishiiGamer2201/counterfactual-sql-rewards ; data, models, demo: https://huggingface.co/counterfactual-sql

**Key findings**

- **Finding**: 单库奖励对 1,814 个变异体全额支付 29.5%、对 2,839 个构造 hack 全额支付 54.1%；改用隐藏反事实副本库后分别降到 16.8% 与 1.9%，而 2,847 条正确查询的误拒率仍为 0.0%。
- **Inference**: 三种子对照中反事实奖励的域内验证准确率反而是 8.4% 对 11.7%，因为每次 rollout 有 84% 到 88% 都能通过原库 D0，两种奖励只在 5% 到 7% 的 rollout 上分歧，信号太弱所以训不动。
- **Recommendation**: 换奖励函数前先在固定候选集上做「假接受率 / 假拒率」审计并至少跑 3 个种子；单种子比较会看反符号，本文里一个种子就把两边结论同时翻转了。

**Key figures**

*Framework - A single-database reward pays a query that a hidden counterfactual copy rejects. The policy explores only D0; its final query y also runs on copies Dk, each with one rule edit. Rust: single-*

![Single-Database Rewards Are Hackable: Counterfactual Execution for Trustworthy Text-to-SQL RL - framework](res/2611.34363_framework.png)

**Why this ranks #18**: 单库执行匹配的奖励会被「碰巧正确」的查询骗过：在 1,302 道审计题上，严格反事实库奖励把 buggy 查询全额支付率从 29.5% 压到 16.8%、把 reward hack 从 54.1% 压到 1.9%，同时 2,847 条正确查询一条都没被误拒。

---

### 19. Find the Clue, Not the Scene: Rethinking Reasoning for Entity Recognition in Vision-Language Models

**arXiv**: [2611.34681](https://arxiv.org/abs/2611.34681) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, entity-recognition, clue-reward, grpo, thinking-vlm, knowledge-vqa, IPAI | **Categories**: cs.AI, cs.CV | **Pages**: 18

**Authors**: Kyungmin Min; Soyeon Kim; Junseok Kim; Kyomin Jung

**Affiliation**: IPAI, Seoul National University; LG AI Research; Dept. of ECE, Seoul National University

**Abstract**

> Answering a knowledge-based visual question requires first recognizing the entity in the image and then recalling knowledge about it. Thinking vision-language models (VLMs) reason for thousands of tokens before answering, yet it remains underexplored how well such thinking VLMs perform each of these two steps. We therefore analyze thinking VLMs on this task and make two key observations. (1) Recognition is the bottleneck, since 76.3% of errors across four models on ViQuAE stem from misrecognizing the entity, and 84.9% of these failures are resolved once the entity name is provided in the question. (2) Recognition is driven by entity-recall clues rather than by general descriptions of the image. An entity-recall clue is a distinctive visual detail that helps the model recall the entity, such as keys, a traditional attribute of Saint Peter. Based on these findings, we propose ClueRL, a reinforcement learning approach that extends Group Relative Policy Optimization (GRPO) with an advantage localized to the entity-recall clue in the thinking trace. Rather than injecting new entity knowledge, ClueRL changes how VLMs think: it leads them to attend more closely to visual details and spot these clues, helping them use the knowledge they already have. Consequently, it outperforms both GRPO and a perception-reward baseline on three entity recognition benchmarks. Moreover, this clue-seeking behavior generalizes beyond entity recognition, the only task used for training. Since recognition is the bottleneck, the gains carry over to knowledge-based visual question answering. They even extend to general multimodal reasoning, raising Qwen3.5-4B by 4.4 and 4.0 points on the ScienceQA and MMMU subsets of MMStar, respectively.

**Key findings**

- **Finding**: 四个模型在 ViQuAE（1,257 道测试题）上的错误中 76.3% 属于「认错实体」，而在问题里直接写出实体名后 84.9% 的这类错误即被纠正，说明瓶颈是识别而非知识召回。
- **Inference**: 注入实验显示在首个候选实体前插入实体线索可把识别准确率提升 13.3 个点，而插入一般图像描述只提升 2.1 个点，说明起作用的是「能唤起实体」的特征而非描述更多画面。
- **Recommendation**: 用奖励改多模态推理时要先设计奖励落点——只给线索片段叠加局部优势（λ=0.7 与 0.4），不要像 Perception-R1 那样对整段视觉描述给分，它在本文里与 GRPO 基本持平。

**Key figures**

*Framework - Thinking with entity-recall clues. Both thinking traces see the same object, but thinking that does not spot an entity-recall clue settles on a wrong entity (✗), whereas thinking that spots*

![Find the Clue, Not the Scene: Rethinking Reasoning for Entity Recognition in Vision-Language Models - framework](res/2611.34681_framework.png)

*Result - Entity recognition is the bottleneck (ViQuAE, %). (a) Incorrect answers are classified by whether the model’s thinking identifies the correct entity (Recognition Success) or a different one*

![Find the Clue, Not the Scene: Rethinking Reasoning for Entity Recognition in Vision-Language Models - result](res/2611.34681_result.png)

**Why this ranks #19**: 先诊断再改训练：四个思考型 VLM 在 ViQuAE 上 76.3% 的错误源于认错实体、其中 84.9% 在题目里给出实体名后即被纠正；ClueRL 在 GRPO 优势之外只对线索片段加权，Qwen3.5-4B 实体识别总准确率从 32.6% 升到 34.5%。

---

### 20. Maco-RL: Scaling Agent Capabilities with Mixed-Task Reinforcement Learning

**arXiv**: [2611.34703](https://arxiv.org/abs/2611.34703) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_vlm_rl` | **Tags**: LLM-VLM, agent-rl, mixed-task-rl, rollout-scheduling, tri-buffer-sampling, continual-expansion, Institute of Automation | **Categories**: cs.AI, cs.LG | **Pages**: 34

**Authors**: Jiacheng Zhang; Qixing Zhou; Haiyang Wang; Qipeng Gu; Shuzhe Wu; Feiyang Pan; Lue Fan; Dandan Tu; Zhaoxiang Zhang

**Affiliation**: Institute of Automation, Chinese Academy of Sciences; Huawei Technologies Co., Ltd

**Abstract**

> Mixed-task reinforcement learning (MixRL) directly trains a unified policy across domains to continually expand agent capabilities without training separate specialists or requiring an extra distillation stage. Despite its appeal, scaling MixRL poses significant challenges in achieving stable and efficient mixed-task learning, effectively allocating rollout compute, and supporting continual domain expansion. To address these challenges, we propose Maco-RL, an approach that effectively scales MixRL. Specifically, Maco-RL employs a quota-based scheduler for asynchronous rollouts across multiple task domains, thereby stabilizing training by balancing gradient contributions and mitigating off-policy effects. Along an orthogonal axis, Maco-RL further introduces Tri-Buffer Sampling (TBS) to allocate compute among samples with varying levels of mastery, promoting sustained frontier exploration while preserving acquired capabilities. Experiments on five benchmarks show Maco-RL raises Qwen3.5-27B's overall score from 43.6 to 54.2 and then to 60.1 with continual expansion, reaching the frontier held by Qwen3.8-27B, which is further pushed outward by +5.7. Maco-RL also outperforms single-task RL with less compute for policy updates. These results support MixRL as a practical and compute-efficient post-training approach with substantial potential to strengthen general agent capabilities.

**Key findings**

- **Finding**: 五个基准上 Qwen3.5-27B 的 Overall 分数由基线 43.6 提升到阶段一 54.2、阶段二 60.1（相对基线 +16.6）；同规模 Qwen3.8-27B 基线 61.4，加 Maco-RL 后达 67.0（+5.7）。
- **Inference**: 相同总策略更新预算下，混合训练的平均 Pass@1 高于三个独立单任务专家，Claw 任务峰值 Pass@1 为 80.3% 对单任务的 76.5%，说明跨任务共享样本带来正向迁移与更高数据效率。
- **Recommendation**: 扩展 agentic RL 时用固定配额调度器加三缓冲采样，而不是让采样分布跟随数据自然分布；更新务必用混合批次而非任务交替，否则会出现工具调用失败与奖励塌陷。

**Key figures**

*Framework - Our Maco-RL enables 27B-sized models to substantially outperform baselines and even be competitive with much larger models in terms of overall pass rates across multiple task domains, i.e.,*

![Maco-RL: Scaling Agent Capabilities with Mixed-Task Reinforcement Learning - framework](res/2611.34703_framework.png)

*Result - Continual mixed RL expands instances per task type horizontally and adds task types vertically. N (s)*

![Maco-RL: Scaling Agent Capabilities with Mixed-Task Reinforcement Learning - result](res/2611.34703_result.png)

**Why this ranks #20**: 面向智能体的混合任务 RL：Maco-RL 用配额式调度器做跨任务异步 rollout，并用 Tri-Buffer Sampling 按 20%/60%/20% 分配前沿、强化、历史三缓冲；Qwen3.5-27B 的五基准总分由 43.6 升到 54.2，再经持续扩展到 60.1。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- llm_vlm axis final count: 20
- Wild-cards in this axis: 0
- Figure assets: 2026-11-30/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-11-30_llm_vlm_entry.md`.
