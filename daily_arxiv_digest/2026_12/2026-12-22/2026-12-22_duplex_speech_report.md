# Mine Arxiv Daily Digest - 2026-12-22 (全双工语音与语音 LM Axis, 3 papers)

**Generated**: 2026-12-22 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-21 (announced 2026-12-22 01:00 UTC)

**Batch window**: 2026-12-12T19:00:00Z .. 2026-12-21T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: duplex_speech (3 papers, base 9, cap 35)

**Directions**: duplex_speech_core (2), speech_rl (1)

**Selection**: 3 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 全双工 / 实时 / 流式语音语言模型、speech-to-speech 语音助手、TTS / 语音克隆 / 语音转换，以及语音大模型的 RL 与奖励模型

**Wild-card**: 0（本 axis 本批次够格供给充足，未启用补位名额）

---

## 全双工语音与语音 LM · `duplex_speech_core` (2 papers)

### 1. Duplex-Qwen3-4B: A Full-Duplex Language Model That Listens While It Speaks

**arXiv**: [2612.28729](https://arxiv.org/abs/2612.28729) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, full-duplex, turn-taking, speech-llm, self-play, [unverified] | **Categories**: cs.CL, cs.SD | **Pages**: 24

**Authors**: Aradhye Agarwal

**Affiliation**: [unverified]

**Abstract**

> Spoken conversation is not a sequence of turns. People start before the other has finished, stop when they are interrupted, say "mm-hmm" without taking the floor, and wait through a pause when a sentence is unfinished. We present Duplex-Qwen3-4B, a full-duplex language model built from Qwen3-4B-Instruct-2507 that runs on an 80 ms clock. In every frame it reads one token from the other side, whose words arrive as they are heard, and writes one of its own, either a word piece or silence. A factored output head separates when to speak from what to say. The model is trained on 4,237 synthetic conversations (65.8 h) written from a registry of 397 turn-taking cases, spoken with TTS and force-aligned so that every word has a time, plus 1,000 synthetic collisions; no action in the data depends on words the speaker could not yet have heard. Every conversation is trained from both sides, so one checkpoint plays the assistant or the user, and two copies can talk to each other in self-play. Told to speak first, the model starts within 1 s in 99-100% of held-out openings; told to wait, it never does. In self-play it settles simultaneous starts with spoken backoffs and follows spoken timing rules. Because its input and output are token streams on a speech-rate clock, it is designed as the backbone of an open-source full-duplex speech-to-speech model. We release the weights and both datasets.

**Key findings**

- **Finding**: 模型在 80 ms 帧时钟下每帧读入对方 1 个 token、输出 1 个 token（词片或静音），训练语料为 397 个转折案例生成的 4,237 段合成对话（65.8 h）加 1,000 段合成碰撞，可训练参数 521 M（约占基座 13%）。
- **Inference**: 把「何时开口」交给独立的三分类头、把「说什么」留给冻结的基座词表头，可在不重训基座的前提下获得可控开场、抢话退让与发言规则跟随等时间行为。
- **Recommendation**: 复现时先核对 EPAD/词片语法约束与 1,000 条碰撞样本，并用双副本自播放检验首句延迟与打断后的恢复情况。

**Key figures**

*Framework - Duplex-Qwen3-4B at a glance. (a) In every 80 ms frame the model reads the other side’s token and its own previous token, and a small head decides when to speak before the LLM’s own head pick*

![Duplex-Qwen3-4B: A Full-Duplex Language Model That Listens While It Speaks - framework](res/2612.28729_framework.png)

*Result - Two token channels on one clock. Every 80 ms frame the model reads one token from the other speaker and writes one of its own. A user word enters the input channel as text shortly after it h*

![Duplex-Qwen3-4B: A Full-Duplex Language Model That Listens While It Speaks - result](res/2612.28729_result.png)

**Why this ranks #1**: 在 Qwen3-4B-Instruct-2507 上加 LoRA（r=64）和三分类类型头，以 80 ms 帧时钟逐帧读一个 token、写一个 token，在 397 个转折案例合成的 4,237 段对话（65.8 h）上训练，属全双工对话语言模型核心架构。

---

### 2. Note to Self: Grounded Entity Memory for Conversational ASR

**arXiv**: [2612.23471](https://arxiv.org/abs/2612.23471) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, conversational-asr, entity-memory, soft-token, retrieval, Hippocratic AI | **Categories**: cs.CL, cs.SD | **Pages**: 12

**Authors**: Shanil Puri; Woojeong Jin; Yashish M. Siriwardena; Cindy Tseng; Jayadev Billa; Tanmay Laud; Mufan Sang; Shinji Watanabe; Subhabrata Mukherjee

**Affiliation**: Hippocratic AI; Language Technologies Institute, Carnegie Mellon University

**Abstract**

> Human listeners adapt to a conversation's recurring vocabulary as a call unfolds; ASR systems do not. Conversational ASR is open-world: useful entities are unknown in advance and new ones emerge mid-call. Existing text biasing assumes a pre-specified vocabulary or trusted history within a bounded window, while feeding back a recognizer's own transcripts propagates errors and degrades recognition. We introduce open-vocabulary hypothesis-written memory (HWM), a grounded entity store in the shared text-audio embedding space of a frozen speech-LLM recognizer. HWM writes entities from its own ASR hypotheses as soft tokens; a lightweight retrieval head queries the store with projected audio and injects matching entries to guide decoding. No preknown vocabulary or ground truth is needed, and one mechanism serves both batch and chunk-streaming inference. Because retrieval is keyed by sound, memory adapts the frozen recognizer to the call's vocabulary, with acoustic queries offering suggestive tolerance to spoken variation. On TRADE, HWM achieves lower WER point estimates than the no-context floor in every evaluated cell (p < 0.001 under conversation- or recording-level paired bootstrap across Fisher, AgentCalls, and 15 unseen TEDLIUM talks), yielding 13.1-14.6% relative WER reduction (WERR) in batch and 27.0-29.0% WERR over the streaming floor (recovering 76-84% of the chunking penalty vs. the offline floor) on Fisher, 4.3-6.0% WERR on AgentCalls, and 12.7% batch / 14.6% streaming WERR on clean TEDLIUM. On public frozen Canary-Qwen-2.5B, HWM achieves lower point-estimate WER in all eight evaluated cells (significant in six), retaining roughly half of the read gain on AgentCalls. When one side of a conversation is known, as with a voice agent's turns, a co-trained text adaptor adds further gains.

**Key findings**

- **Finding**: 只训练 4.5 M 参数（读适配器 3.2 M + 检索头 1.3 M），在 Fisher 上把干净 / 10 dB WER 从 10.40 / 14.14 降到 9.04 / 12.07，并在 640/960 ms 分块流式下相对流式下限取得 27.0–29.0% 的相对 WER 降幅。
- **Inference**: 增益主要来自潜空间软 token 读入通道而不是实体词表本身——把同样的 HWM 条目当调优文本提示注入时在 AgentCalls 上反而劣于无上下文下限，说明声学检索加固定注入预算是关键。
- **Recommendation**: 部署时把写入阈值 tau_w 设为 1、存储上限 C 取 128、注入 K 取 32，并注意仅当对话一侧文本已知（如语音助手自身回合）时再叠加文本适配器。

**Key figures**

*Framework - Backbone-agnostic system architecture. Blue, the frozen recognizer behind the required embedding interface. Orange, the only trained components (read adaptor and retrieval head, 4.5M paramet*

![Note to Self: Grounded Entity Memory for Conversational ASR - framework](res/2612.23471_framework.png)

*Result - The two trained modules. (a) The read adaptor maps an entry’s mean-pooled subword embeddings through a two-layer MLP with a segment offset to the soft token mj (Eq. 1). (b) The retrieval hea*

![Note to Self: Grounded Entity Memory for Conversational ASR - result](res/2612.23471_result.png)

**Why this ranks #2**: 面向开放世界对话 ASR：在冻结语音 LLM 的共享文本-音频嵌入空间里，用自身假设把实体写成软 token（存储 C<=128、注入 K=32），由投影音频检索注入，只训练 4.5 M 参数，同一机制服务批量与分块流式解码。

---

## 语音 LM 的 RL 与偏好优化 · `speech_rl` (1 papers)

### 3. Muguet: Precise Audio Editing - Change What You Want, Preserve the Rest

**arXiv**: [2612.29252](https://arxiv.org/abs/2612.29252) | **Score**: 6.7 (relevance 7 x 0.7 + quality 6 x 0.3) | **Direction**: `speech_rl` | **Tags**: duplex-speech, audio-editing, reinforcement-learning, rubric-reward, diffusion-art, Nanjing University | **Categories**: cs.SD, eess.AS | **Pages**: 3

**Authors**: Hao Liang; Shangyue Jia; Xu Shen; Shiyu Lou; Siyu Chen; Jingru Ma; Enze Zhao; Wenhao Li; Lijian Yang; Yike Zhu; Jingbin Hu; Huakang Chen

**Affiliation**: Nanjing University; Jilin University; Waseda University; Tsinghua University; Northwestern Polytechnical University

**Abstract**

> A key challenge in audio editing is to accurately follow natural-language instructions while preserving the content and acoustic attributes of non-target audio. To address this challenge, we propose Muguet, an audio editing system that combines supervised fine-tuning with reinforcement learning guided by fine-grained rubrics. In the ICASSP 2027 Audio Editing Challenge, Muguet achieves an exact match rate of 21.13%, ranking second in the single-model track. Demos are available at https://nju-aslp.github.io/Muguet/.

**Key findings**

- **Finding**: 在 ICASSP 2027 Audio Editing Challenge 单模型赛道以 21.13% 精确匹配率（EMR）排名第二，基线为 7.00%；MMAE 开发集 1,003 条样本上 SFT 把 EMR 从 7.58% 提到 11.63%，DiffusionART 进一步提到 15.02% 且 IFR 从 42.42% 升到 51.98%。
- **Inference**: ART 阶段在显著抬高指令遵循度的同时把一致性从 91.88% 拉回 86.51%，说明 rubric 奖励权重在「按要求改」与「保留非目标音频」之间存在可调配的取舍。
- **Recommendation**: 复现时先在 MMAE 开发集上确认 SFT 到 ART 的这一趋势，并像论文那样预先固定随机种子、统一用 32 步 Euler 与 CFG=2 的推理配置。

**Why this ranks #3**: Muguet 在 AuK 主干上先用约 1.3M 三元组做 LoRA SFT（rank 16），再用 DiffusionART 以细粒度 rubric 奖励（0.55 sIF + 0.25 sC + 0.20 sEM）做强化学习，属作用在音频生成/编辑模型上的 RL，归 speech_rl。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- duplex_speech axis final count: 3
- Wild-cards in this axis: 0
- Figure assets: 2026-12-22/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-22_duplex_speech_entry.md`.
