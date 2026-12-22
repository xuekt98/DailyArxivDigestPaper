# Mine Arxiv Daily Digest - 2026-12-22 (LLM 与多模态模型 Axis, 18 papers)

**Generated**: 2026-12-22 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-21 (announced 2026-12-22 01:00 UTC)

**Batch window**: 2026-12-12T19:00:00Z .. 2026-12-21T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: llm_mllm (18 papers, base 22, cap 35)

**Directions**: llm_mllm (18)

**Selection**: 18 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 语言模型与多模态模型的设计、推理、agent、效率、上下文与安全，含视频理解、GUI agent 与文档理解

**Wild-card**: 0（本 axis 本批次够格供给充足，未启用补位名额）

---

## LLM 与多模态模型（架构 / 推理 / agent / 效率 / 视频 / GUI） · `llm_mllm` (18 papers)

### 1. SHORE: Parallel Decoding of Masked Diffusion LLMs under Spatial Uncertainty

**arXiv**: [2612.20394](https://arxiv.org/abs/2612.20394) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, diffusion-llm, parallel-decoding, training-free, kv-cache, Northeastern University | **Categories**: cs.LG | **Pages**: 37

**Authors**: Junzhao Huang; Tai Yu; Yiming Zhou; Ziyi Guo; Zhenhua Xu; Fengqi Yu; Yunyang Lu; Ziqian Gao; Changchun Zhou; Liang Xie

**Affiliation**: Northeastern University; Xi'an Jiaotong University; National University of Singapore; Duke University; Southeast University

**Abstract**

> Masked diffusion large language models (dLLMs) generate tokens in parallel by iteratively unmasking a response canvas within a fixed forward-pass budget. Abandoning left-to-right order introduces spatial uncertainty over where a response ends and which masked slots can be committed together. Ranking slots independently can cause premature truncation and same-pass repetition, whereas fixed blocks restrict lookahead and static positional schedules remain sensitive to canvas length. We propose SHORE, a training-free decoder that addresses both global boundary and local positional uncertainty without extra forward passes. Globally, change-point horizon pacing separates active content from tail padding, scales per-pass quotas by entropy, and reopens premature stops within budget. Locally, readout-aligned footprint repulsion spaces out uncertain near-duplicates without delaying confident adjacent tokens. At 64 passes, SHORE improves mean accuracy over the strongest baseline across four math and code benchmarks by 14.77 percentage points on LLaDA-8B and 17.54 on Dream-7B. It remains robust across the tested canvas lengths, transfers directly to Chinese math, and adapts to base models through a structural stopping rule. On a matched timing panel, 32-pass SHORE with horizon-guided dual KV caching achieves lower latency and higher pooled accuracy than 64-pass cached semi-autoregressive decoding. Our code is available at https://github.com/sugarblock233/SHORE.

**Key findings**

- **Finding**: 论文报告在 64 passes 下，SHORE 在 LLaDA-8B 与 Dream-7B 上的平均准确率分别比最强基线高 14.77 与 17.54 个百分点。
- **Inference**: 全局边界节奏与局部位置排斥两类修正，可在不增加前向次数的情况下缓解过早截断与同轮重复。
- **Recommendation**: 做 dLLM 并行解码时优先复现其 change-point horizon pacing 与 footprint repulsion 两个免训练模块。

**Key figures**

*Framework - Trajectory and population rasters (Dream-7B, LLaDA-8B, B=64). (a) GSM8K #221 decoding order (underlines: same-pass duplicates and revisions). (b) Length-sorted rasters across samples (dots:*

![SHORE: Parallel Decoding of Masked Diffusion LLMs under Spatial Uncertainty - framework](res/2612.20394_framework.png)

*Result - Two-scale SHORE decoding. Left: Multi-pass evolution of active content, tail padding, and stop reopening. Right: Readout-aligned (j−δ) macro horizon (H), wavefront ordering (O), and micro re*

![SHORE: Parallel Decoding of Masked Diffusion LLMs under Spatial Uncertainty - result](res/2612.20394_result.png)

**Why this ranks #1**: 针对掩码扩散 LLM 并行解码时的空间不确定性提出免训练解码器 SHORE；在 64 passes 下，于四个数学与代码基准上平均准确率比最强基线高 14.77（LLaDA-8B）与 17.54（Dream-7B）个百分点。

---

### 2. Do Linear Layers Really Remember? Disentangling Recurrent Memory from Softmax Free-Riding in Hybrid LLMs

**arXiv**: [2612.20573](https://arxiv.org/abs/2612.20573) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, hybrid-llm, recurrent-memory, linear-attention, long-context, University of Science and Technology of | **Categories**: cs.CL | **Pages**: 26

**Authors**: Qi Lu; Shiyan Tong; Shujie Li; Sen Li; Likun Shi; Xiaolong Jiang

**Affiliation**: University of Science and Technology of China; Southeast University; Xiaohongshu

**Abstract**

> Hybrid language models interleave recurrent linear layers with few softmax layers, cutting key-value (KV) cache memory by three quarters to preserve long-context accuracy. Yet existing standard evaluations leave one question untested: whether linear layers support standalone prefix retrieval or rely on retained softmax caches. Evaluating causal prefix isolation across eight distilled 75%-hybrid Qwen3-4B models and pretrained Qwen3.5-4B and Granite-4.0-H-Micro shows every model drops to zero standalone exact recall when softmax prefix caches are masked despite strong intact-cache accuracy. We attribute this to softmax free-riding in 75%-linear hybrids, alongside coupled path dependence in 90%-linear Granite and correlated-key cross-talk. To address this, we introduce the Covariance-Whitened Key Delta Network (CW-KDN), which allocates an online precision state across U-shaped intake and hub layers via a chunk-parallel Cholesky-Woodbury solver with cross-chunk adjoints and bounded step sizes, and Full-KV-to-Recurrent Disentangled Distillation (FK2R), which masks softmax prefixes under selective-plasticity dual-horizon anchoring. Under matched distillation, CW-KDN beats baselines at one quarter KV cache while cutting 64K memory and prefill latency below native attention. After FK2R, CW-KDN unlocks 85.2% 16-fact recall and 87.5% prefix with 75.0% 7-digit 8K RULER transfer while lifting perplexity, MMLU, and GSM8K. Our code is available at https://anonymous.4open.science/r/CW-KDN-BFFC.

**Key findings**

- **Finding**: 对八个 75%-hybrid Qwen3-4B 蒸馏模型的因果前缀隔离实验显示，遮蔽 softmax 前缀缓存后所有模型的独立精确召回降为零。
- **Inference**: 混合 LLM 的长上下文能力可能主要依赖保留下来的 softmax KV 缓存，线性层并未独立承担前缀记忆。
- **Recommendation**: 评估混合架构时务必加入前缀缓存隔离测试，避免把 softmax free-riding 误判为线性层记忆能力。

**Key figures**

*Framework - Causal diagnosis of softmax free-riding and key interference in 75%-hybrid Qwen3-4B. Panels 1 and 2 show a 32-fact counterfactual prefix where a standard hybrid collapses under Query-Local m*

![Do Linear Layers Really Remember? Disentangling Recurrent Memory from Softmax Free-Riding in Hybrid LLMs - framework](res/2612.20573_framework.png)

*Result - Overview of CW-KDN and FK2R. Left: GQA-shared keys update Pt on 16 U-shaped hubs via on-chip Cholesky–Woodbury solves alongside 11 zero-precision trunk layers, driving DPLR updates with step*

![Do Linear Layers Really Remember? Disentangling Recurrent Memory from Softmax Free-Riding in Hybrid LLMs - result](res/2612.20573_result.png)

**Why this ranks #2**: 诊断八个 75%-hybrid Qwen3-4B 蒸馏模型与 Qwen3.5-4B、Granite-4.0-H-Micro，发现遮蔽 softmax 前缀缓存后独立精确召回降为零，并给出 CW-KDN 与 FK2R 方案。

---

### 3. UniVIA: A Unified Video Intelligence Architecture for Offline Understanding and Duplex Streaming Interaction

**arXiv**: [2612.24193](https://arxiv.org/abs/2612.24193) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, streaming-video, full-duplex, vlm, kv-cache, CASIA | **Categories**: cs.CV | **Pages**: 16

**Authors**: Weisong Liu; Zheng Chang; Yin Xie; Feilong Tang; Zhangquan Chen; Xiang An; Xiangru Chen; Zheyu Yang; Ziyong Feng; Jiankang Deng; Zhaoxiang Zhang

**Affiliation**: CASIA; USTC; Glint Lab; Monash University; Tsinghua University

**Abstract**

> Streaming video interaction requires a model to keep perceiving an evolving video while deciding when to respond and generating complete answers. Existing single-model approaches place perception and generation inside one sequence, forcing a trade-off between blocking new frames until an answer ends and splitting answers across interleaved frames in a way that breaks offline complete-answer supervision, whereas multi-model systems split parameters across roles. We present UniVIA, a unified video intelligence architecture that serves offline video understanding and full-duplex streaming interaction with one shared vision-language model by decoupling perception and generation in execution state rather than in weights. At inference, an asynchronous fork-and-commit mechanism keeps a persistent parent stream watching incoming frames while each trigger forks a child stream over shared KV-cache pages to decode a complete answer from a fixed causal snapshot and commit it back as memory. To align training and data with this boundary, we build a causal streaming pipeline with coarse-to-fine onset localization and prefix-only answer generation, reorder offline video QA into question-first sequences (QVA), split episodes into response-ended delayed-commit samples, and optimize sparse triggers with a Segment-Balanced Focal Loss (SBFL). Across StreamingBench, OVO-Bench, OmniMMI, and eleven offline video metrics, our 8B model improves over its base VLM on every comparable streaming metric and eight of eleven offline metrics, while our 9B model ranks first among open-source models on seven of ten streaming tasks and nine of eleven offline metrics. Meanwhile, asynchronous forking keeps the added perception delay from answering within 63-94 ms at 1 FPS for answers up to 1,024 tokens.

**Key findings**

- **Finding**: 异步 forking 在 1 FPS、答案最长 1,024 tokens 时把新增感知延迟控制在 63-94 ms。
- **Inference**: 在权重共享前提下把感知与生成拆成不同执行状态，可同时服务离线完整答案监督与在线流式触发。
- **Recommendation**: 做流式视频助手的团队可参考其 QVA 重排与 Segment-Balanced Focal Loss 做稀疏触发训练。

**Key figures**

*Framework - Streaming execution strategies and proactive accuracy. Left: When a new frame arrives during generation, Blocking stalls the stream, Interleaved splits answer A into chunks (A1, A2), and Mul*

![UniVIA: A Unified Video Intelligence Architecture for Offline Understanding and Duplex Streaming Interaction - framework](res/2612.24193_framework.png)

*Result - Overview of UniVIA. Offline training, online training, and streaming inference share one VLM with parameters θ; ⟨s⟩and ⟨R⟩ denote silence and response control tokens. (a) Offline QVA: the qu*

![UniVIA: A Unified Video Intelligence Architecture for Offline Understanding and Duplex Streaming Interaction - result](res/2612.24193_result.png)

**Why this ranks #3**: 用共享 VLM 通过异步 fork-and-commit 解耦感知与生成；8B 模型在所有可比流式指标上优于基座 VLM，9B 模型在十项流式任务中七项居开源第一。

---

### 4. StreamReason: Observer-Centric Streaming Reasoning over Persistent Spatial Memory

**arXiv**: [2612.26331](https://arxiv.org/abs/2612.26331) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, streaming-video, spatial-memory, spatial-reasoning, 3d-geometry, Tsinghua University | **Categories**: cs.CV | **Pages**: 11

**Authors**: Guangyu Chen; Qiwei Liang; Shaolong Zhu; Yifan Xie; Ruicheng Zhang; Wenhao Zhang; Renjing Xu; Wenbo Ding

**Affiliation**: Tsinghua University; The Hong Kong University of Science and Technology (Guangzhou); Peking University

**Abstract**

> Streaming spatial understanding requires models to accumulate scene information as video frames continuously arrive and to reason under changing observer viewpoints and temporal contexts. However, repeated observations increase redundancy in historical representations, while accumulated spatial information must be transformed into inputs suited to the current observer. We present StreamReason, a framework for streaming spatial understanding that combines persistent spatial storage in a world coordinate frame with observer- and time-conditioned readout. StreamReason uses 3D geometry to associate observations across frames, fuses visual semantics in a capacity-limited spatial map, and maintains compact records of observation and revisit times. Map updates proceed independently of the question. At each decision, StreamReason re-encodes all retained entries for the current viewpoint and temporal context, using the latest map to decide whether to continue observing or answer. StreamReason achieves state-of-the-art performance on Stream3D-Bench and competitive results on VSI-Bench while using approximately 81% fewer visual input tokens.

**Key findings**

- **Finding**: StreamReason 在 Stream3D-Bench 上取得 SOTA、VSI-Bench 上具竞争力，同时视觉输入 token 减少约 81%。
- **Inference**: 将冗余观测压进容量受限的世界坐标空间图，比逐帧累加视觉表示更省 token 且更利于顺应视角变化。
- **Recommendation**: 构建流式空间问答系统时采用世界坐标系地图存储加决策时按当前观察者重编码的分离设计。

**Key figures**

*Framework - Offline and streaming spatial understanding. Offline queries use a complete video, whereas streaming queries arrive during observation and may require subsequent frames to resolve changes re*

![StreamReason: Observer-Centric Streaming Reasoning over Persistent Spatial Memory - framework](res/2612.26331_framework.png)

*Result - Overview of StreamReason. Incoming frames update a persistent world-frame map using visual and geometric observations. At each decision, only the latest accumulated map is re-encoded using t*

![StreamReason: Observer-Centric Streaming Reasoning over Persistent Spatial Memory - result](res/2612.26331_result.png)

**Why this ranks #4**: 在世界坐标系持久化空间存储并按观察者与时序条件重编码；在 Stream3D-Bench 取得 SOTA、VSI-Bench 有竞争力，同时少用约 81% 视觉输入 token。

---

### 5. SightLine: What a Vision-Language Model Reads From an Image Is Not What It Answers From

**arXiv**: [2612.28565](https://arxiv.org/abs/2612.28565) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, interpretability, vision-language-model, mechanistic-analysis, probing, Harbin Institute of Technology | **Categories**: cs.CL, cs.CV | **Pages**: 60

**Authors**: Qingtao Xia; Siyao Cheng; Jiahua Bao; Yuanjun Jiang; Jie Liu

**Affiliation**: Harbin Institute of Technology

**Abstract**

> Information about an image can often be read from a vision-language model's internal states. It is natural to conclude that the model answers from this information. We show that the language model overwrites a perfectly readable label and answers through a different pathway. SightLine tests this by changing a value inside the model, verifying the new value with an independent probe, and checking whether the answer follows. In a legend-lookup task, a symbol's pixels stay identical when its assigned label changes. A probe still reads the assigned label from the symbol's visual tokens with perfect accuracy: the vision encoder wrote it there from the surrounding legend. On both Qwen models, the language model overwrites a different label installed at these tokens by its middle layers and keeps its original answer. Re-imposing it at every layer still fails to redirect the answer. The answer follows the printed label through eight attention heads, and this separation and pathway replicate in three model families. A row identity at the symbol's tokens can redirect which legend entry is read. On Qwen2.5-VL-7B, injecting it without training switches the answer to the predicted label on 68% and 88% of evaluation pairs in two layouts, and reversing it switches the answer back. The injection steers the same eight heads to a different printed label. On real charts, the answer also follows the printed label. On natural benchmarks, an image-quality feature is readable in four model families and generalizes across degradations, yet does not predict which items the model gets wrong. Overwriting, not reading, is the test of use. More experiments and code are provided in the appendix and https://anonymous.4open.science/r/sightline-supplement/.

**Key findings**

- **Finding**: 在 Qwen2.5-VL-7B 上，无训练注入行身份即可在两种版面分别以 68% 与 88% 的评估对把答案切换到预测标签。
- **Inference**: 模型内部可读出信息不等于它据此作答，判断信息是否被使用要以覆写实验为准。
- **Recommendation**: 做 VLM 可解释性分析时用改写内部值、探针确认、看答案是否跟随的三步因果验证，而非仅凭探针可读性。

**Key figures**

*Result - Quantitative evidence for Fig. 1’s pathway. Qwen2.5-VL-7B. Recovery on 64 pairs per layout. Certification and answer control on 192 held-out pairs (encoder dating: Qwen3-VL-8B). Bars: vertic*

![SightLine: What a Vision-Language Model Reads From an Image Is Not What It Answers From - result](res/2612.28565_result.png)

**Why this ranks #5**: 通过改写内部值并用独立探针验证，发现 VLM 的视觉编码器已把图例标签写进符号 token，但语言模型在中层覆写它，并沿八个注意力头走另一条通路作答。

---

### 6. Judging the Thinking Pattern Enables Self-Distillation on Hard Reasoning Tasks

**arXiv**: [2612.35406](https://arxiv.org/abs/2612.35406) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, self-distillation, reasoning, verifier, long-cot, Carnegie Mellon University | **Categories**: cs.AI, cs.CL, cs.LG | **Pages**: 22

**Authors**: Jingwu Tang; Xingzhi Guo; Chen Henry Wu; Zhiwei Steven Wu; Fei Fang; Joo-Kyung Kim

**Affiliation**: Carnegie Mellon University; Amazon

**Abstract**

> Self-distillation has emerged as a strong alternative to reinforcement learning with verifiable rewards (RLVR). A self-teacher with privileged information (e.g., a reference solution) provides dense token-level supervision on hard problems where RLVR rarely receives positive reward. In practice, however, on-policy self-distillation (on-policy SD) often fails on long chain-of-thought tasks such as mathematical reasoning. Privileged information induces a distribution gap -- the teacher reasons very differently than the student, causing the student's reasoning to collapse. Prior methods constrain the teacher with token-level similarity rewards, which are easily reward-hacked and fail to semantically preserve thinking patterns of the student. To address this challenge, we introduce Jupiter, where we use the frozen base model as a judge to reward traces that reason faithfully and match the student's own thinking pattern. Jupiter teachers produce traces that reliably improve the student's reasoning performance without reasoning collapse. On hard reasoning problems where RLVR receives little reward signal (e.g., problems the model cannot get correct in 64 attempts), students trained from Jupiter surpass GRPO, whereas on-policy SD and existing pedagogical-teacher methods cause reasoning collapse. Notably, we find that once the self-teacher is trained in the right way, on-policy SD is not required to learn from this teacher -- supervised fine-tuning (SFT) on teacher traces becomes a strong default. Furthermore, on-policy distillation from the SFT student back into the original model mitigates the slight distribution shift SFT introduces and can outperform SFT alone on out-of-distribution benchmarks, including hard problems from a domain it was not trained on.

**Key findings**

- **Finding**: 在模型 64 次尝试仍得不到正确奖励的难题上，Jupiter 训练出的学生超过 GRPO，而 on-policy SD 与既有教师方法出现推理坍缩。
- **Inference**: 自教师能被正确训练后，直接对教师轨迹做 SFT 即可成为强默认选项，不必依赖 on-policy 蒸馏。
- **Recommendation**: 在长思维链自蒸馏里先用冻结基座做语义级思维模式一致性裁判训练教师，再尝试 SFT 与从 SFT 学生回蒸。

**Key figures**

*Framework - Jupiter trains a self-teacher to reason as the student would. (a) Both teachers omit 𝑎1. The untrained teacher turns to the reference for the answer, while the trained teacher checks a small*

![Judging the Thinking Pattern Enables Self-Distillation on Hard Reasoning Tasks - framework](res/2612.35406_framework.png)

*Result - On-policy SD with the untrained self-teacher on hard math (Qwen3-4B-Instruct-2507). (a) Pass@1 relative to the start, in distribution (hard problems) and out of distribution (AIME and HMMT).*

![Judging the Thinking Pattern Enables Self-Distillation on Hard Reasoning Tasks - result](res/2612.35406_result.png)

**Why this ranks #6**: 指出特权信息引发的分布差距会让 on-policy 自蒸馏坍缩，改用冻结基座作裁判奖励忠实且匹配学生思维模式的轨迹；在 64 次尝试仍做不对的难题上学生超过 GRPO。

---

### 7. LoopServe: Efficient Serving of Looped Language Models at Loop-Step Granularity

**arXiv**: [2612.20507](https://arxiv.org/abs/2612.20507) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, serving-system, looped-lm, kv-cache, adaptive-depth, Korea Advanced Institute of Science and | **Categories**: cs.LG, cs.OS | **Pages**: 18

**Authors**: Sukmin Cho; Jihoon Kim; Seungjae Moon; Sangjin Choi; Youngjin Kwon

**Affiliation**: Korea Advanced Institute of Science and Technology (KAIST)

**Abstract**

> Looped language models (LoopLMs) iterate a weight-shared Transformer block across multiple loop steps per token, and adaptive-depth decoding varies that depth per request or per token. Existing LLM serving systems schedule only at inter-token boundaries and treat each token as a black box. Preserving exact per-step semantics across diverse LoopLMs, depth modes, and step-indexed 2D KV policies forces prior systems into model-specific patches, while naive exact step batching still loses 36-76% of GPU time to coupled control, execution, and memory bubbles. We present LoopServe, a serving system that inserts a dedicated intra-token Step Layer below an unchanged Token Layer. Models bind their policies through a declarative loop specification, separating model diversity from one single-writer, host-owned Step State. Over this unified state, LoopServe coordinates a dedicated host Control Core, bucketed wave dispatch, and zero-copy 2D KV translation. Across four LoopLMs, LoopServe raises active-kernel GPU time to 77-90% and achieves 1.69x geomean capacity over unmodified fixed-depth vLLM under per-request depth, plus 1.38-1.80x under iso-accuracy early exit on dense models. Under identical adaptive criteria, it supports 2.0x geomean higher request rates than loop-sglang and 2.7x over patched vLLM at matched latency. The same system binds exact adaptive self-speculation in 15 LoopSpec lines, achieving 1.55x geomean capacity over fixed-depth vLLM and up to 23.8% higher saturation throughput than static self-speculation.

**Key findings**

- **Finding**: 在四个 LoopLM 上，LoopServe 将活跃内核 GPU 时间提升至 77-90%，在按请求深度下对未改动固定深度 vLLM 取得 1.69x 几何平均容量。
- **Inference**: 把调度粒度下沉到 loop step 而非 token 边界，是消除控制、执行与内存气泡的关键。
- **Recommendation**: 部署自适应深度或循环模型服务时，用声明式 loop specification 绑定模型策略而非按模型打补丁。

**Key figures**

*Framework - Intra-token serving abstraction and GSM8K peak throughput. (a) Inter-token serving coordinates planes only at token boundaries, wasting steps s3–s4. (b) LOOPSERVE coordinates all three plane*

![LoopServe: Efficient Serving of Looped Language Models at Loop-Step Granularity - framework](res/2612.20507_framework.png)

*Result - Token decoding in (a) a standard LM (1D KV) vs. (b) an adaptive-depth LoopLM (§2) pairing 1D prelude/coda layers with a weight-shared loop body and 2D KV cache.*

![LoopServe: Efficient Serving of Looped Language Models at Loop-Step Granularity - result](res/2612.20507_result.png)

**Why this ranks #7**: 为 LoopLM 在 token 内引入 Step Layer 与声明式 LoopSpec，把活跃内核 GPU 时间提升到 77-90%；在按请求深度下对固定深度 vLLM 取 1.69x 几何平均容量，比 loop-sglang 高 2.0x 请求率。

---

### 8. WorkMem: Evolving Workspace Memory for Long-Horizon Agents

**arXiv**: [2612.20547](https://arxiv.org/abs/2612.20547) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, agent-memory, long-horizon, temporal-graph, benchmark, Shanghai Jiao Tong University | **Categories**: cs.AI | **Pages**: 35

**Authors**: Zirui Tang; Le Zhou; Qinya Li; Xuanhe Zhou; Fan Wu

**Affiliation**: Shanghai Jiao Tong University; ByteDance; Theseus Labs

**Abstract**

> Long-horizon agents must carry work across sessions while goals, decisions, and constraints evolve. Since new user instructions rarely restates this history, agents must (1) recover requirements established in earlier messages, meetings, and documents; and (2) determine which decisions still apply and what they imply for the current task. Drawing on real-world workflows in Lark and Doubao Work, we formulate Evolving Workspace Memory as the maintenance of evidence-grounded task requirements across an evolving workspace. It separates the evidence of what happened (Workspace Context) from a revisable account of what that evidence implies for subsequent work (Workspace Memory). When a team decision changes the acceptance criteria for the next deliverable, memory must reflect the change while preserving earlier records and carrying forward requirements that still apply. To help agents carry these revisions across tasks, we propose WorkMem, a user-centric memory system that organizes workspace records into a temporal graph and uses hierarchical replay to reconstruct work episodes across timescales and distill them into source-linked memory. Agents consult this memory and its supporting records to determine which requirements apply, while new outcomes and feedback inform subsequent revisions. We evaluate this approach on three public memory benchmarks and on ProjectBench, a benchmark we build to test whether agents can recover current requirements from evolving work histories. Its 41 questions draw on 12 months of authorized workspace records from two participants in Lark and require connecting evidence across sources and over time. WorkMem scores highest among the evaluated methods on all four benchmarks, exceeding the strongest ProjectBench baseline by 16.16 percentage points in weighted score.

**Key findings**

- **Finding**: 自建 ProjectBench 的 41 个问题来自两位参与者在 Lark 与 Doubao Work 的 12 个月授权工作区记录，WorkMem 加权分超最强基线 16.16 个百分点。
- **Inference**: 把“发生了什么”的证据与“意味着什么”的可修订记忆显式分离，有助于在需求演化时既保留旧记录又更新结论。
- **Recommendation**: 设计长时程 agent 记忆时增加基于证据的修订机制与来源链接，便于回答当前哪些要求仍适用。

**Key figures**

*Framework - Evolving workspace memory for long-horizon work. (A) The same request to write a retrieval-system paper draws on different records and leads to different evaluation and disclosure requirement*

![WorkMem: Evolving Workspace Memory for Long-Horizon Agents - framework](res/2612.20547_framework.png)

*Result - Schematic comparison of memory paradigms. (a) Access mechanisms index documents and retrieve evidence. (b) Explicit memory extracts structured records and reconciles state changes. (c) Skill*

![WorkMem: Evolving Workspace Memory for Long-Horizon Agents - result](res/2612.20547_result.png)

**Why this ranks #8**: 面向长时程工作区记忆，用时序图与分层回放把工作历史蒸馏成带来源链接的记忆；在四个基准（含自建 ProjectBench，41 题来自 12 个月记录）上均最高，超最强基线 16.16 个百分点。

---

### 9. CogSpace: Unleashing Spatial Intelligence in MLLMs via Decoupled Cognitive Agent

**arXiv**: [2612.20859](https://arxiv.org/abs/2612.20859) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, spatial-reasoning, agent, mllm, keyframe-sampling, College of Information Science & | **Categories**: cs.AI | **Pages**: 29

**Authors**: Haolin Yu; Yingming Li

**Affiliation**: College of Information Science & Electronic Engineering, Zhejiang University

**Abstract**

> Building upon Multimodal Large Language Models (MLLMs), visual agents have attracted much attention in the 3D spatial intelligence research community. However, existing works typically expose low-level computer vision APIs and complex geometric calculations directly to MLLMs, resulting in severe coupling among perception, reasoning, and computation, and thus limiting generalization performance. To address this challenge, we propose an agent framework CogSpace that adopts a deep decoupling scheme and fundamentally aligns with processes of human spatial cognition. In particular, we first introduce Spatial Mirror, an external, interactively constructed metric-level 3D representation module that explicitly simulates human mental modeling to provide a globally consistent physical foundation. Furthermore, we design a suite of spatial cognitive primitives that abstract away low-level geometric operations and form the required spatial abilities for subsequent reasoning. This empowers the agent to formulate logical planning as programmatic pseudocode in a manner more closely aligned with human cognitive logic, while deterministic computation is delegated to an execution engine. Experiments across seven benchmarks demonstrate that CogSpace, equipped with a novel motion-aware spatially uniform keyframe sampling strategy for optimal multi-view observation, achieves SOTA or highly competitive results, with gains on several evaluated spatial reasoning tasks.

**Key findings**

- **Finding**: CogSpace 在七个基准上取得 SOTA 或高度有竞争力的空间推理结果，并采用运动感知的空间均匀关键帧采样。
- **Inference**: 将低层几何计算从 MLLM 剥离、以伪代码规划加确定性执行的方式，可减轻感知-推理耦合导致的泛化受限。
- **Recommendation**: 做 3D 空间智能 agent 时先构建交互式外部度量级表示，再把空间能力封装成可组合原语供规划调用。

**Key figures**

*Framework - Comparison of spatial reasoning paradigms. (Left- Top) Vanilla MLLMs excel at language semantics but halluci-*

![CogSpace: Unleashing Spatial Intelligence in MLLMs via Decoupled Cognitive Agent - framework](res/2612.20859_framework.png)

*Result - Overview of CogSpace. The framework systematically decouples spatial reasoning into three stages. (a–c) Perception: Given vision inputs, visual expert models extract dense scene features to*

![CogSpace: Unleashing Spatial Intelligence in MLLMs via Decoupled Cognitive Agent - result](res/2612.20859_result.png)

**Why this ranks #9**: 把空间推理解耦为外部度量级 3D 表示 Spatial Mirror、空间认知原语与确定性执行引擎；在七个基准上取得 SOTA 或有竞争力结果，并被 AAAI 2027 主会接收。

---

### 10. Language Models Reject Claims Made in Their Own Explanations

**arXiv**: [2612.22117](https://arxiv.org/abs/2612.22117) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, explanation-faithfulness, chain-of-thought, evaluation, llm-behavior, Technion - Israel Institute of Technology | **Categories**: cs.AI, cs.CL | **Pages**: 19

**Authors**: Sahar Admoni; Assaf Hallak; Ofra Amir; Yftah Ziser

**Affiliation**: Technion - Israel Institute of Technology; Nvidia Research

**Abstract**

> Large language models are often asked to explain their answers, yet it remains unclear whether they stand behind the claims made in those explanations. We investigate this question in chain-of-thought and post-hoc explanations by extracting commitments, claims asserted as true that stand on their own, and asking the generating model to judge them in isolation. Across five instruction-tuned models and three benchmarks, we find that models reject 10.8% of their commitments, with 46.6% of explanations containing at least one rejected commitment. These rejections persist across validity checks, occur even in explanations of correct answers, and are not simply corrections of factual mistakes: 71% of rejected commitments are true according to independent LLM judges. Investigating this inconsistency, we find that presenting the original question again, even without the answer or explanation, restores endorsement of 63-86% of previously rejected commitments, substantially more than unrelated or lexically similar questions. Our findings reveal a form of explanation inconsistency distinct from factual incorrectness and faithfulness: models can assert claims as reasons for their answers without consistently endorsing those same claims when asked about them independently.

**Key findings**

- **Finding**: 再次呈现原问题（不含答案与解释）可恢复 63-86% 此前被否定的承诺，显著高于无关或词汇相似问题。
- **Inference**: 这种不一致不同于事实错误与不忠实，说明模型可把某论断当作理由却不在独立询问时认可它。
- **Recommendation**: 为模型解释做自洽性审计时，把解释中承诺拆出后在无上下文条件下再问一遍，以检测此类不一致。

**Key figures**

*Framework - An illustrative example. Asked which animal is a mammal, an LLM answers correctly in both modes, and both explanations rule out the crocodile because it does not feed its young with milk. As*

![Language Models Reject Claims Made in Their Own Explanations - framework](res/2612.22117_framework.png)

*Result - Share of commitments each model breaks as the threshold on pself moves (Q: Qwen2.5, L: Llama- 3.1); a flat line means clear yes-or-no probabilities, so the threshold changes little. Our thre*

![Language Models Reject Claims Made in Their Own Explanations - result](res/2612.22117_result.png)

**Why this ranks #10**: 在五个指令微调模型与三个基准上提取承诺并单独判定，发现模型否定自己 10.8% 的承诺、46.6% 的解释至少含一条被否定承诺，且 71% 被否承诺按独立 LLM 裁判为真。

---

### 11. Trading Loops for Layers: Distilling Recurrent-Depth Transformers into Feed-Forward Students

**arXiv**: [2612.26865](https://arxiv.org/abs/2612.26865) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, distillation, recurrent-depth, transformer, efficiency, Fin AI Research | **Categories**: cs.CL, cs.LG | **Pages**: 24

**Authors**: James O' Neill; Fergal Reid

**Affiliation**: Fin AI Research

**Abstract**

> Recurrent-depth transformers such as Ouro and Huginn apply a shared block of layers several times. This buys depth without adding parameters, and it charges a full pass through the block for every loop at inference. We study the opposite trade. We unroll $t$ loops of a pretrained looped model into $t$ untied copies of its block, an ordinary feed-forward transformer with the layer evaluations of the teacher at $t$ loops, and train it towards the teacher's full-loop behaviour with a rank-32 adapter per block, fitted on gold-labelled multiple-choice data and merged into the weights at a scale of $0.7$. Where the copy does not reproduce the teacher, as for Ouro beyond one loop, the student is first distilled on a few billion tokens. We show that when the teacher's per-loop updates shrink at rate $ρ$, its output at $t$ loops is within $O(ρ^{2t})$ nats per token of its output at any larger loop count, so the depth a student needs does not grow with the number of loops it replaces. For Huginn we measure $ρ\approx0.85$. On a ten-task suite, Ouro-1.4B students with 24 and 48 layers exceed the teacher at the same number of layer evaluations by $11.1$ and $3.3$ points, and the 72-layer student matches the teacher at three and four loops. On six multiple-choice tasks, Huginn-3.5B students exceed the teacher at the same recurrence count by $6.7$ to $10.5$ points. Trained without labels on the 32-step teacher's outputs alone, a 12-step student matches the teacher at 32 steps. A looped control with one shared adapter of the same size matches the students at 4 and 8 steps and falls $2.9$ points behind at 12. The price is weight memory, $t$ copies of the block for Ouro and under $5\%$ more parameters for Huginn. The gains are largest on multiple-choice tasks, and on generative reasoning the 72-layer student trails the three-loop teacher by $3.5$ points.

**Key findings**

- **Finding**: 在十任务套件上，Ouro-1.4B 的 24 层与 48 层学生在相同层评估数下分别高出教师 11.1 与 3.3 分，72 层学生可匹配教师三到四循环。
- **Inference**: 教师每循环更新按 ρ 收缩，意味着替代多循环所需的学生深度不随被替代循环数增长。
- **Recommendation**: 若推理受限于循环模型的串行开销，可用展开非共享层加 rank-32 适配器蒸馏换取并行深度。

**Key figures**

*Framework - From loops to layers, drawn for T = 4 and t = 2. The looped teacher runs one block Rθ at every loop. The student has t < T blocks with separate parameters, each initialised as a copy of the*

![Trading Loops for Layers: Distilling Recurrent-Depth Transformers into Feed-Forward Students - framework](res/2612.26865_framework.png)

*Result - Students against the looped teacher at the same number of layer evaluations. Left: Ouro-1.4B on the ten-task suite. Right: Huginn-3.5B on six multiple-choice tasks. Labels give the student’s*

![Trading Loops for Layers: Distilling Recurrent-Depth Transformers into Feed-Forward Students - result](res/2612.26865_result.png)

**Why this ranks #11**: 把循环深度模型展开成 t 个非共享层的学生，理论上输出误差为 O(ρ^{2t})；Huginn 实测 ρ 约 0.85，Ouro-1.4B 的 24 与 48 层学生在相同层评估数下分别超教师 11.1 与 3.3 分。

---

### 12. Web2LongTraj: Scaling Long-Horizon Agent Trajectories from Natural Web Corpora for Mid-Training

**arXiv**: [2612.29491](https://arxiv.org/abs/2612.29491) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, agent-trajectory, mid-training, data-generation, long-horizon, Tencent Hy Team | **Categories**: cs.CL, cs.LG | **Pages**: 33

**Authors**: Weize Liu; Yunhao Wang; Zongxia Li; Chen Qian; Chengcheng Xu; Jiangtao Guan; Feng Zhang

**Affiliation**: Tencent Hy Team

**Abstract**

> Long-horizon agent trajectories are expensive to obtain because most existing pipelines synthesize them in manually engineered executable environments. We present Web2LongTraj, a corpus-first pipeline that mines natural web corpora for real multi-step problem-solving records and compiles them into source-grounded agent trajectories, with actions and outcomes constrained by the source and observations audited for machine-output form. Screening 317 million web records, Web2LongTraj first yields 1.15 million audited trajectories. We then propose two operators that expand short trajectories into long-horizon supervision along two axes: within-task dependency distance and multi-task composition. AnchorStretch extends dependency distances within a trajectory: it first identifies an early premise and a later step that depends on it, then inserts topically similar audited episodes between them. ArtifactStitch composes multi-task sessions by walking a graph that connects trajectories through shared artifacts and compatible working contexts. By expanding the 1.90B-token audited pool, the two operators generate 10.6B long-horizon trajectory tokens, more than a fivefold expansion without building new task environments. Mid-training Olmo-3-7B and Olmo-3-32B on Web2LongTraj yields consistent gains over equal-budget baselines on tool calling, multi-step interaction, long-horizon memory, and coding benchmarks under both Instruct and Think post-training recipes, while preserving general capabilities. On Olmo-3-7B, the full Web2LongTraj recipe improves all eight benchmarks by an average of 4.7 points under Instruct SFT and 9.9 points under Think SFT; its five-benchmark general-capability mean also increases by 0.4 and 3.3 points, respectively. These results establish corpus-first trajectory construction as a practical complement to environment-first synthesis for training long-horizon agents.

**Key findings**

- **Finding**: Web2LongTraj 筛查 317M 网页记录得到 1.15M 审计轨迹，并把 1.90B token 池扩至 10.6B 长程轨迹 token。
- **Inference**: 以语料为先、无需新建可执行环境的轨迹构造，可作为环境优先合成路线的实用补充。
- **Recommendation**: 训练长时程 agent 时可在 mid-training 阶段引入此类源约束轨迹，并用 AnchorStretch 扩展任务内依赖距离。

**Key figures**

*Framework - Overview of Web2LongTraj. Web records are reconstructed into audited short trajectories; An- chorStretch separates a premise from its dependent continuation, while ArtifactStitch composes re*

![Web2LongTraj: Scaling Long-Horizon Agent Trajectories from Natural Web Corpora for Mid-Training - framework](res/2612.29491_framework.png)

*Result - Construction of SeedTraj through readiness scoring, source-grounded multi-step reconstruction, and rejection of narrated observations.*

![Web2LongTraj: Scaling Long-Horizon Agent Trajectories from Natural Web Corpora for Mid-Training - result](res/2612.29491_result.png)

**Why this ranks #12**: 从 317M 网页记录筛出 1.15M 审计轨迹，用 AnchorStretch 与 ArtifactStitch 把 1.90B token 扩到 10.6B 长程轨迹；Olmo-3-7B 上八个基准在 Instruct 与 Think SFT 下平均提升 4.7 与 9.9 分。

---

### 13. TriAD: A Tri-Mode Autoregressive-Diffusion Language Model

**arXiv**: [2612.29567](https://arxiv.org/abs/2612.29567) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, diffusion-llm, speculative-decoding, low-rank, adapter, Georgia Institute of Technology | **Categories**: cs.AI, cs.CL | **Pages**: 18

**Authors**: Yong Liu; Yeonjoon Jung; Xiaoyou Wu; Yuxuan Lou; Scott Hoang; Ajay Jaiswal; Faith Ilhan; Han-byul Kim; Lauren Hannah; Richa Dixit; Minsik Cho; Cho-Jui Hsieh

**Affiliation**: Georgia Institute of Technology; National University of Singapore; Apple; University of California, Los Angeles

**Abstract**

> Standard autoregressive (AR) decoding generates one token per sequence per forward pass, limiting throughput. Diffusion language models predict multiple tokens in parallel, but many AR-to-diffusion conversion methods rely on costly full fine-tuning. We investigate whether low-rank updates can recover diffusion performance on a frozen AR backbone. Approximating the weight updates via truncated singular value decomposition (SVD) preserves most of the benchmark performance of Fast-dLLM v2 and OPDLM but yields poor results on Dream-Base and Efficient-DLM. For the latter two models, refining the low-rank factors and normalization parameters on 300M tokens nearly restores their original diffusion performance. Motivated by these findings, we introduce \textbf{TriAD}, which supports AR generation, standalone diffusion, and self-speculative decoding on a single frozen AR backbone. Starting from a pretrained AR checkpoint, we train only switchable low-rank adapters and separate normalization parameters. TriAD uses the unmodified AR model for both AR generation and draft verification. Its shallow diffusion drafter combines layer skipping, FFN skipping, and reuse of the AR model's prefix KV cache. Extending adaptation to all decoder layers enables standalone diffusion generation. On Qwen3-8B, TriAD achieves a mean standalone diffusion score of 70.7 across eight benchmarks, versus 69.9 for Nemotron-Labs-Diffusion. Across seven decoding benchmarks on a single NVIDIA H200 at batch size one, TriAD achieves a mean decode-phase speedup of $5.47\times$ over greedy AR decoding, outperforming EAGLE-3 and DFlash in both mean acceptance length and speedup.

**Key findings**

- **Finding**: 在单张 NVIDIA H200、batch size 1 下，TriAD 在七个解码基准上相对贪心 AR 解码取得 5.47x 平均解码阶段加速。
- **Inference**: 冻结 AR 骨干上仅调低秩适配器即可在保留 AR 行为的同时支持扩散与自投机模式，降低 AR-to-diffusion 转换成本。
- **Recommendation**: 想低成本获得扩散式并行解码时，先验证低秩 SVD 近似能否保留目标模型扩散性能再补 300M token 精修。

**Key figures**

*Framework - TriAD achieves higher average accuracy than Nemotron-*

![TriAD: A Tri-Mode Autoregressive-Diffusion Language Model - framework](res/2612.29567_framework.png)

*Result - Diffusion performance after training-free SVD projection of AR-to-diffusion updates. Bars average HumanEval and MBPP*

![TriAD: A Tri-Mode Autoregressive-Diffusion Language Model - result](res/2612.29567_result.png)

**Why this ranks #13**: 在冻结 AR 骨架上只训练可切换低秩适配器，支持 AR 生成、独立扩散与自投机解码三种模式；Qwen3-8B 上八个基准平均扩散得分 70.7（对比 69.9），单卡 batch size 1 解码阶段平均加速 5.47x。

---

### 14. Native Sparse DeltaNet: Scaling Recurrent State via Hardware-Aligned Paging

**arXiv**: [2612.30355](https://arxiv.org/abs/2612.30355) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, linear-attention, recurrent-state, long-context, memory-paging, Beijing University of Posts and | **Categories**: cs.CL | **Pages**: 20

**Authors**: Lele Yang; Muxi Diao; Zhonghao Yan; Jiankang Chen; Bin Wen; Tingting Gao; Wentao Zhang; Kongming Liang; Zhanyu Ma; Weiran Xu

**Affiliation**: Beijing University of Posts and Telecommunications; Zhongguancun Academy

**Abstract**

> Linear attention compresses sequence history into a fixed-size recurrent state, enabling linear-time processing yet bounding long-context recall. Sparse recurrent memory expands state capacity without increasing per-token computation, but row-wise addressing introduces scattered memory accesses that limit hardware efficiency. We introduce Native Sparse DeltaNet (NSD), a purely recurrent, linear-time architecture that organizes recurrent memory into hardware-aligned 4 KiB matrix pages and shares a learned within-page update direction across selected pages. To mitigate associative interference, NSD separates read-only pretrained memory from zero-decay, copy-on-write session memory and gates session updates with local prediction residuals. We derive an exact block-sparse WY algorithm for parallel training. Our analysis predicts that doubling the number of memory rows or halving the write rate doubles the memory horizon at fixed mean write strength. At 0.13B and 0.4B, NSD achieves the highest mean zero-shot accuracy across ten benchmarks. At 64K, our 1.3B model pretrained on 4K-token sequences raises mean RULER answer-token accuracy from 20.9% to 53.0% and lowers PG19 perplexity from 44.99 to 40.52 relative to 3:1 KDA + Full GQA. In single-needle retrieval, peak GPU memory stays at 10.56 GiB as the sequence grows from 128K to 10M tokens. Finally, 4 KiB-aligned paging accelerates block-sparse WY training by 5.9x and enables host-resident session decoding, cutting GPU memory by up to 85% while retaining over 96% of GPU throughput.

**Key findings**

- **Finding**: 1.3B 模型在 4K 序列上预训练后，64K 下把平均 RULER 答案 token 准确率由 20.9% 提升到 53.0%，PG19 困惑度由 44.99 降到 40.52。
- **Inference**: 页级稀疏记忆加上只读预训练记忆与零衰减会话记忆的分离，可在固定每 token 计算下扩展记忆容量。
- **Recommendation**: 需要超长检索的线性注意力模型可尝试 4 KiB 页对齐的块稀疏 WY 训练与主机端会话缓存。

**Key figures**

*Framework - Native Sparse DeltaNet. (a) A group of three KDA layers and one NSD layer repeats throughout the model. (b) The local KDA*

![Native Sparse DeltaNet: Scaling Recurrent State via Hardware-Aligned Paging - framework](res/2612.30355_framework.png)

*Result - From dense to block-sparse updates. (a) A dense key updates the full state. (b) SDM addresses individual rows. (c) NSD*

![Native Sparse DeltaNet: Scaling Recurrent State via Hardware-Aligned Paging - result](res/2612.30355_result.png)

**Why this ranks #14**: 把循环记忆组织为硬件对齐的 4 KiB 矩阵页并共享页内更新方向；1.3B 模型在 64K 下把 RULER 答案 token 准确率从 20.9% 提升到 53.0%，128K 到 10M 序列峰值显存保持 10.56 GiB。

---

### 15. MirrorQuant: Learnable Householder Rotations for Low-Bit LLM Quantization

**arXiv**: [2612.32221](https://arxiv.org/abs/2612.32221) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, quantization, low-bit, householder, rotation, SMULL Lab | **Categories**: cs.CL, cs.CV | **Pages**: 33

**Authors**: Jiawen Guan; Weikang Meng; Zheng Zhang

**Affiliation**: SMULL Lab, Harbin Institute of Technology

**Abstract**

> Orthogonal rotations have become an effective technique for low-bit LLM quantization by expressing hidden representations in more quantization-friendly bases. However, existing approaches predominantly parameterize learned rotations as dense matrices, incurring quadratic learned state and costly optimization. Their deployment efficiency largely depends on foldability: at non-foldable interfaces, dense rotations must remain on the inference path, with both quadratic storage and computation of the rotation dimension. To overcome these limitations, we propose MirrorQuant, a unified framework for efficient and learnable rotations across Transformer interfaces. MirrorQuant parameterizes learned rotations using short chains of Householder reflections, a construction that preserves exact orthogonality, reduces the learned state to linear in the rotation dimension for fixed chain depth, and enables learnable log-linear online execution without materializing dense rotation matrices. We further introduce projection-guided learning, which complements representation reconstruction by penalizing quantization distortion after the immediate downstream linear projection. Experiments across 23 matched settings spanning model families, scales, and low-bit configurations demonstrate accuracy and efficiency gains. MirrorQuant improves 0-shot$_9$ accuracy over DartQuant in every setting, with gains up to 1.81%, while its online rotation reduces prefill latency by 29.6% relative to a dense implementation. Code is available at https://github.com/jiawenGuan1/MirrorQuant.

**Key findings**

- **Finding**: 在 23 组跨模型家族、规模与低比特配置的匹配设置中，MirrorQuant 的 0-shot_9 准确率全部高于 DartQuant，最高提升 1.81%。
- **Inference**: 用短 Householder 反射链替代稠密旋转矩阵，可在保持严格正交的同时降低学习状态与在线执行开销。
- **Recommendation**: 做低比特量化时把不可折叠接口的旋转替换为 Householder 链，并加入投影引导损失以补偿重构目标。

**Key figures**

*Framework - Efficient rotation learning and online execution. (a) Trade-offs in quantization error, training throughput, and peak GPU memory under W4A4KV4 across three model scales. (b) Com- pared with*

![MirrorQuant: Learnable Householder Rotations for Low-Bit LLM Quantization - framework](res/2612.32221_framework.png)

*Result - Deployment of MirrorQuant rotations across a Transformer block. R1 defines the residual-stream basis, R2,ℓrotates the attention context immediately before the output projection, and R3 appli*

![MirrorQuant: Learnable Householder Rotations for Low-Bit LLM Quantization - result](res/2612.32221_result.png)

**Why this ranks #15**: 用 Householder 反射链参数化可学习旋转，把学习状态从二次降为线性；在 23 组匹配设置中 0-shot 准确率全面超过 DartQuant（最高 +1.81%），在线旋转较稠密实现降低 29.6% prefill 时延。

---

### 16. RAPID: Extreme KV Cache Compression At Near-Full Quality from the Context Alone

**arXiv**: [2612.32443](https://arxiv.org/abs/2612.32443) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, kv-cache, compression, long-context, quantization, Columbia University | **Categories**: cs.AI, cs.IR, cs.LG | **Pages**: 68

**Authors**: Yuval Shemla; Eldar Kleiner; Edo Liberty; Alexandr Andoni

**Affiliation**: Columbia University; SailPoint; Pinecone & Google

**Abstract**

> The size of KV caches is a dominant bottleneck in long-context model serving. Modern KV compression algorithms fall short on at least one of the following objectives. 1. To maintain uncompressed generation quality. 2. To compress fast, without heavy training, data generation, or model use (beyond context itself). 3. To achieve best possible compression: SOTA as of mid-2026 is over 10X rate as compared to full KV cache storage at half-precision floating points. We introduce RAPID (Rank And Precision allocation with Independent per-layer Distillation) which our evaluations show to be the closest to satisfying all three objectives. RAPID combines layer-wise latent representations, cross layer budget allocation, per token dimension reduction, per dimension quantization, and intra-layer optimization using query vectors from the context only. The representation and the allocation both follow from a second-order model of the attention-output error around the uncompressed cache. RAPID needs no training data, and no model weights beyond the reads of the context that capture its data and each layer's attention projections. We evaluate RAPID on four models: Qwen3-4B, Llama-3.1-8B, GLM-4.7-Flash (an MLA model whose cache is already compressed), and GPT-OSS-120B (mixture-of-experts). At 20X compression on LongHealth and RULER, a variant of our algorithm, RAPID++, is at most 1 point below the full cache quality on three of the models and at most 2.3 points below on the fourth. RAPID++ combines several steps, but is designed to be fast. On one H200, it compresses a GPT-OSS-120B 64K-token context by 20X in 153 seconds.

**Key findings**

- **Finding**: 在 LongHealth 与 RULER 的 20X 压缩下，RAPID++ 在四个模型中的三个至多落后全缓存 1 分、第四个至多落后 2.3 分。
- **Inference**: 仅用上下文中的 query 向量对注意力输出误差做二阶建模，即可在不依赖训练数据的情况下逼近满缓存质量。
- **Recommendation**: 长上下文服务若缺训练数据，可用 RAPID 的逐层独立蒸馏加跨层预算分配路线做 20X 缓存压缩。

**Key figures**

*Result - Extended questions at 20× on Qwen3-4B and Llama-3.1-8B. (a) Accuracy (%) on the answerable extended questions vs attention-output error (top) and KL divergence (bottom), all three measured o*

![RAPID: Extreme KV Cache Compression At Near-Full Quality from the Context Alone - result](res/2612.32443_result.png)

**Why this ranks #16**: 用层间预算分配、逐 token 降维与逐维量化，仅依赖上下文本身无需训练；20X 压缩下在四个模型的 LongHealth 与 RULER 上最多落后全缓存 2.3 分，单张 H200 用 153 秒压缩 GPT-OSS-120B 的 64K 上下文。

---

### 17. Encode, Mix, then Read: An Adapted Token-Pruning Strategy for Encoder-Free Omnimodal LLMs

**arXiv**: [2612.33695](https://arxiv.org/abs/2612.33695) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, token-pruning, omnimodal, encoder-free, inference-efficiency, LTCI | **Categories**: cs.LG, eess.AS, eess.IV | **Pages**: 17

**Authors**: Hugo Malard; Michel Olvera; Prem Seetharaman; Slim Essid; Gaël Richard; Juan Pablo Bello; Stéphane Lathuilière

**Affiliation**: LTCI, Télécom Paris, Institut Polytechnique de Paris; Adobe Research; NVIDIA; New York University; Inria at Université Grenoble Alpes, CNRS, LJK

**Abstract**

> Encoder-free omnimodal models use a shared model for audio-visual representation learning and language processing. This end-to-end design adapts perceptual features to downstream tasks without coordinating separate modality networks. However, long sequences of raw audio and visual tokens make inference costly. Pruning could reduce this cost, but existing methods expect pre-encoded features and a clear encoder boundary; encoder-free models provide neither. We find that effective pruning must jointly consider modality ordering, which controls causal information flow, and depth-dependent token allocation, which follows changing token roles. These findings yield a training-free strategy that improves the accuracy-compute trade-off, retaining near-dense accuracy at roughly half the compute cost. They also allow for more effective adaptations of existing pruning methods to encoder-free models.

**Key findings**

- **Finding**: 论文报告兼顾模态顺序与深度相关 token 分配的免训练剪枝策略，在约一半计算量下保持接近稠密的准确率。
- **Inference**: 无编码器模型缺少天然剪枝界面，其早期层像单模态编码器、中层做跨帧融合、末层读条件文本与近期视觉后缀，剪枝应按这种角色变化分配。
- **Recommendation**: 在 encoder-free 全模态模型上做 token 剪枝时，同时搜索模态块顺序与逐层保留比例而非套用编码器模型的固定阈值。

**Key figures**

*Framework - From encoder-interface pruning to regime-aware com- pression. Encoder-based models expose semantically formed uni- modal features at a natural pruning interface, whereas an encoder- free dec*

![Encode, Mix, then Read: An Adapted Token-Pruning Strategy for Encoder-Free Omnimodal LLMs - framework](res/2612.33695_framework.png)

*Result - Layout accuracy and final-layer representations. (a) AVUT accuracy for all four Gemma modality-block orders. (b) Paired final-layer same-modality distances over AVUT clips: changing ATV to V*

![Encode, Mix, then Read: An Adapted Token-Pruning Strategy for Encoder-Free Omnimodal LLMs - result](res/2612.33695_result.png)

**Why this ranks #17**: 针对无编码器全模态 LLM，发现剪枝需联合考虑模态顺序与随深度变化的 token 分配，提出免训练策略在约一半算力下保持接近稠密的准确率。

---

### 18. Temporal Wave Intelligence: Damped Complex Resonators and Phase-Coherent Attention for Language Models Without Positional Embeddings

**arXiv**: [2612.34766](https://arxiv.org/abs/2612.34766) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, positional-encoding, attention, long-context, resonator, Edukom – Association for Education | **Categories**: cs.CL, cs.LG | **Pages**: 31

**Authors**: Dejan Dodić; Srđan Jovković; Dejan Blagojević

**Affiliation**: Edukom – Association for Education, Communications, and Modern Technologies; Independent researcher

**Abstract**

> Positional encodings of Transformers either fail beyond the training length or impose one fixed distance penalty on every input. We introduce Temporal Wave Intelligence (TWI), a decoder without positional embeddings. Each block feeds the sequence through damped complex resonators with token-dependent memory and then through an attention layer whose queries and keys are built from the amplitude and phase of the resonator state. A distance penalty with an input-dependent horizon folds exactly into the dot product, so TWI runs on an unmodified FlashAttention kernel at 4 to 8% extra cost. We compared TWI with ALiBi, KERPLE, FIRE, RoPE, YaRN and the Forgetting Transformer (FoX) at 13M to 350M parameters, training on 512-token sequences under equal time and equal steps. TWI has the lowest perplexity from 512 to 8192 tokens at 13M, 31M and 125M, except against FoX at 8192 tokens at 13M. At 125M with equal steps it leads ALiBi by 4.2% at 512 tokens and stays ahead at 32,768 tokens. At 350M it is within 0.5% of ALiBi inside the training length and 2.5 to 2.9% better beyond it. It matches ALiBi on four zero-shot tasks, lowers LAMBADA perplexity by 11.8% and gives a hidden passkey a higher probability. Pre-registered ablations show that the gain comes from the resonator phase together with the query-dependent horizon. Without the phase, perplexity at 8192 tokens rises by 13.6 to 19.8%. A resonator in front of ALiBi attention does not reproduce it. The advantage appears after about two training tokens per parameter.

**Key findings**

- **Finding**: 13M 到 350M 参数、512 token 训练下，TWI 在 13M/31M/125M 上 512-8192 区间困惑度最低（除 13M 的 8192 对 FoX），350M 时超训练长度仍比 ALiBi 好 2.5 到 2.9%。
- **Inference**: 预注册消融显示增益来自谐振器相位与 query 相关视野窗口，单独把谐振器放在 ALiBi 注意力前无法复现。
- **Recommendation**: 替换位置编码为 TWI 时可用其可折进点积的距离惩罚直接跑未修改的 FlashAttention，并注意优势在训练一定量后才显现。

**Key figures**

*Framework - One TWI block. The resonator bank produces a residual update yt and a complex state ht. The attention layer forms its queries and keys from ht and from the normalized hidden vector. Thin lin*

![Temporal Wave Intelligence: Damped Complex Resonators and Phase-Coherent Attention for Language Models Without Positional Embeddings - framework](res/2612.34766_framework.png)

*Result - Real part of the impulse response (9) for three resonator channels, with the envelope ±e−k/τ*

![Temporal Wave Intelligence: Damped Complex Resonators and Phase-Coherent Attention for Language Models Without Positional Embeddings - result](res/2612.34766_result.png)

**Why this ranks #18**: 提出无位置嵌入解码器，用阻尼复谐振器与相位一致注意力形成输入相关距离惩罚；13M 到 350M 参数下 125M 时比 ALiBi 在 512 token 困惑度低 4.2%，LAMBADA 困惑度降 11.8%，仅增 4 到 8% 开销。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- llm_mllm axis final count: 18
- Wild-cards in this axis: 0
- Figure assets: 2026-12-22/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-22_llm_mllm_entry.md`.
