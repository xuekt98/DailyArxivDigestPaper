# Mine Arxiv Daily Digest - 2026-12-17 (全双工语音与语音 LM Axis, 5 papers)

**Generated**: 2026-12-17 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-16 (announced 2026-12-17 01:00 UTC)

**Batch window**: 2026-12-10T19:00:00Z .. 2026-12-16T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: duplex_speech (5 papers, base 9, cap 35)

**Directions**: duplex_speech_core (4), speech_rl (1)

**Selection**: 5 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 全双工 / 实时 / 流式语音语言模型、speech-to-speech 语音助手、TTS / 语音克隆 / 语音转换，以及语音大模型的 RL 与奖励模型

**Wild-card**: 0 篇 —— duplex_speech_core 38 篇、speech_rl 1 篇够格候选，rel≥8 供给仅 5 篇；按「让出而不是被填充」的口径缺的 4 个名额让给其他轴，没有靠邻接选题补位。

本轴 5 篇 vs 基准 9，缺 4 个名额让给其他轴：duplex_speech_core 4 篇（基准 6）、speech_rl 1 篇（基准 3，唯一够格候选 rel=6）；本轴 rel≥8 供给很薄（core 5 篇、speech_rl 0 篇），按「薄 direction 让出而不是被填充」的口径不凑数，缺的 4 个名额由其他轴吸收。

---

## 全双工语音与语音 LM · `duplex_speech_core` (4 papers)

4 篇里全双工与流式各占两块。Skydive Duo 用可微 latent harness（逐层低秩投影）把 100% 冻结的 27B/313B MoE LLM 与语音塔耦合，实现 4.30 倍实时统一语音理解合成与 160 ms 全双工首响应；cohere-transcribe-2.0 以 2B/0.5B 开源 ASR 在单次前向输出 10 ms 字级时间戳，2B 在 Open ASR 榜开源模型第一；纯语音 LM 的 IsoFLOP 缩放律指出 N* 随算力呈 0.70 次幂；LIVoice-Simul 做端到端流式同传并提 FluentS2STBench。

### 1. Skydive Duo: Bridge, Don't Swallow -- A Differentiable Latent Harness for Frozen-LM Multimodality and Full-Duplex Speech

**arXiv**: [2612.27098](https://arxiv.org/abs/2612.27098) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, full-duplex, frozen-llm, latent-bridge, barge-in, speech-lm, XPeng | **Categories**: cs.CL, cs.LG | **Pages**: 25

**Authors**: Qize Yu; Ziteng Cui; Yue Chen; Alex You; Haojun Zhang; Duyu Chen; Jiarui Lu; Yan Qin; Wenxuan Song; Minghua He; Zetian Song; Yuran Wang

**Affiliation**: XPeng Inc.; Peking University; The University of Hong Kong; Chinese Academy of Sciences; National University of Singapore

**Abstract**

> Bridging modalities matters. It determines how a large language model (LLM) perceives, reasons over, and acts upon continuous sensory streams without sacrificing post-trained intelligence. Yet prevailing designs either force the LLM to swallow raw tokens via brute-force alignment that degrades reasoning, or chain frozen models through discrete text harnesses that strip paralinguistic cues, sever gradients, and enforce turn-by-turn waiting. Observing that frozen linear layers backpropagate exact input-activation gradients while concurrent listening and speaking share one linguistic-acoustic prior across separate causal histories, we introduce Skydive Duo, a differentiable latent harness. Skydive Duo couples a 100% frozen LLM with a lightweight speech tower via layer-wise low-rank additive projections, and reuses that single frozen LLM and shared speech tower across four state-isolated lockstep streams trained on natural two-track dialogues with non-destructive silence gating. Across frozen 27B and 313B Mixture-of-Experts (MoE) backbones, it updates under 1% of parameters with zero text-path drift for 4.30x real-time unified speech understanding and synthesis, while full-duplex weight symmetry cuts trainable parameters by 44.7% and delivers 160 ms first-audible responses. Even with listening-stream text emission shut off, where text relays fail, the latent harness answers unseen spoken queries, bridges frozen speech experts to surpass the 130B monolith Chimera-130B, and couples frozen Wan2.1 video diffusion with a frozen pi0.5 policy (15.0% lower LIBERO error), showing that foundation models need not swallow every modality when a differentiable latent harness can grow and bridge specialist organs around frozen anchors.

**Key findings**

- **Finding**: 在冻结 27B 与 313B 混合专家骨干上仅更新不到 1% 参数且文本路径零漂移，报告 4.30× 实时的统一语音理解与合成，全双工权重对称再削减 44.7% 可训练参数、首音延迟 160 ms。
- **Inference**: 这说明以冻结模型为锚点、用可微低秩桥接展开模态，比撕裂式吞入或离散文本中继更能保住后训练推理能力，也避免了离散中继的韵律丢失与梯度断裂。
- **Recommendation**: 若要在现有大模型上扩展全双工语音，优先复现其 CrossLink 低秩加法投影与四路状态隔离流设计；barge-in 场景可对照其 160 ms 首音与 S2S PPL 4.04 对 5.58（对比 130B 单体模型）指标。

**Key figures**

*Framework - Skydive Duo. Differentiable CrossLink bridges (center) wire specialist organs onto frozen 27B/313B LLMs (< 1% updated, zero drift) for 160 ms dual-history full-duplex speech (left, −44.7% tra*

![Skydive Duo: Bridge, Don't Swallow -- A Differentiable Latent Harness for Frozen-LM Multimodality and Full-Duplex Speech - framework](res/2612.27098_framework.png)

*Result - Paradigm contrast, composable organ growth, and multi-benchmark comparison. (a) Contrasting monolithic swallowing (∆W̸ = 0, severe planning drift), discrete text harnesses (∇= 0, prosody loss*

![Skydive Duo: Bridge, Don't Swallow -- A Differentiable Latent Harness for Frozen-LM Multimodality and Full-Duplex Speech - result](res/2612.27098_result.png)

**Why this ranks #1**: Skydive Duo 冻结 27B/313B MoE 骨干、仅更新 <1% 参数，用层级低秩 CrossLink 把语音塔挂到冻结 LLM 上；四条状态隔离流共享同一语言-声学先验，实现 160 ms 首音响应与 4.30× 实时语音理解/合成，属全双工语音系统而非 RL 训练，故归 duplex_speech_core。

---

### 2. cohere-transcribe-2.0: Robust speech recognition with timestamps

**arXiv**: [2612.19230](https://arxiv.org/abs/2612.19230) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, asr, word-timestamps, forced-alignment, multilingual, inference-efficiency, Cohere | **Categories**: cs.CL, cs.LG, cs.SD | **Pages**: 33

**Authors**: Julian Mack; Ekagra Ranjan; Shaun Cassini; Bharat Venkitesh; Dhruti Joshi; Pierre Richemond; Acyr Locatelli

**Affiliation**: Cohere

**Abstract**

> We introduce cohere-transcribe-2.0, a family of two open automatic speech recognition models with 2B and 0.5B parameters, supporting 14 languages and released under the Apache 2.0 license. The 2B model ranks first among open models (third overall) on the Open ASR Leaderboard and also leads on the Far-field ASR Leaderboard. Both models produce high-precision, robust word-level timestamps from the same forward pass as the transcription by upsampling the encoder's frame output from an 80 ms resolution to a 10 ms resolution. Our timestamp prediction method also enables the encoder to operate as a standalone forced aligner. The model family tops the ranked FA-Bench leaderboard in both timestamping its own transcriptions and forced alignment. Both models additionally support automatic language identification and controllable verbatim and clean transcription. Through a redesigned architecture, both models lie on the accuracy-throughput Pareto frontier for open ASR models. When serving with word timestamps in vLLM, the 2B and 0.5B models deliver 4.3x and 6.6x the throughput of the fastest competing open model.

**Key findings**

- **Finding**: 2B 模型以 4.97% 的 Open ASR Leaderboard 九集平均 WER 位列开源第一、总榜第三，远场 ASR（FFASR）以 8.13% 领先全部 65 个开源竞品，0.5B 的 nano 版在 VITW 为 5.57%。
- **Inference**: 时间戳与转录共享一次编码器前向且编码器可独立做强制对齐，意味着该模型族把 ASR、ASR+TS 与 FA 三任务统一在同一模型中，并登上 FA-Bench 两榜第一。
- **Recommendation**: 需要词级时间戳或强制对齐的生产管线可直接评估该模型；vLLM 服务带时间戳时 2B/0.5B 分别达到最快开源竞品的 4.3×/6.6× 吞吐，2B 在单张 B200、batch size 1 下转录 60 秒音频仅 0.14 秒。

**Key figures**

*Framework - cohere-transcribe-2.0 outperforms the best open competitors across a range of speech recognition capabilities and we are competitive on many of these capabilities with commercial systems. Hi*

![cohere-transcribe-2.0: Robust speech recognition with timestamps - framework](res/2612.19230_framework.png)

*Result - Open-weights batch-offline Pareto frontier: the Open ASR Leaderboard’s published 9-set average English short-form WER [1] against the fastest published RTFx implementation for each model on*

![cohere-transcribe-2.0: Robust speech recognition with timestamps - result](res/2612.19230_result.png)

**Why this ranks #2**: cohere-transcribe-2.0 发布 2B 与 0.5B 两个开源 ASR 模型，支持 14 种语言；2B 模型在 Open ASR Leaderboard 开源第一、总榜第三，并将编码器 80 ms 帧输出上采样到 10 ms 以在同一次前向中给出词级时间戳，属语音识别系统改进，归 duplex_speech_core。

---

### 3. Scaling Laws for Speech-Only Language Models

**arXiv**: [2612.24604](https://arxiv.org/abs/2612.24604) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, scaling-laws, speech-lm, compute-optimal, unified-tokens, Engineering | **Categories**: cs.AI, cs.CL | **Pages**: 26

**Authors**: Adel Moumen; Eeshan Gunesh Dhekane; Dan Busbridge; Tatiana Likhomanenko; Zakaria Aldeneh; Jie Chi; Maureen de Seyssel

**Affiliation**: Department of Engineering, University of Cambridge; Apple

**Abstract**

> Recent unified speech tokenisers are designed to capture paralinguistic and acoustic cues alongside linguistic content, allowing speech-only language models (spoken LMs) to model not only what is said but also how it is spoken, without text supervision. Yet when one next-token objective must jointly model multiple scales of abstraction, from local acoustics to global linguistic structure, it remains unclear how spoken LMs scale with compute $C$ or compare with text LMs. Following an IsoFLOP approach across over 50 model configurations trained from scratch on speech drawn from a 7M-hour corpus, we first show that validation loss is a reliable proxy for core linguistic, vocal, and acoustic properties. Building on this link, we derive neural scaling laws describing how loss improves with capacity $N$ and data $D$, revealing a capacity-hungry regime ($N^* \propto C^{0.70}$ vs. $D^* \propto C^{0.34}$) that makes spoken LMs increasingly data-efficient at scale compared to text LMs. We validate extrapolation by training compute-optimal spoken LMs up to 7B parameters, predicting loss within 0.25% error and matching or surpassing text-initialised spoken LMs. Finally, comparing against text LMs trained on transcripts of the same corpus, we show that spoken and text LMs follow distinct scaling trajectories, with spoken LMs requiring orders of magnitude more compute to reach comparable linguistic accuracy.

**Key findings**

- **Finding**: IsoFLOP 拟合显示算力最优分配偏重参数，N* ∝ C^0.70 而 D* ∝ C^0.34；在 7M 小时语料的 50 余个配置中，验证损失被证明可代理语言、副语言与声学性质。
- **Inference**: 语音 LM 在算力增长时愈发数据高效，但与同语料转写文本训练的语言模型沿不同缩放轨迹，达到相近语言准确率需多若干数量级的算力。
- **Recommendation**: 规划仅语音 LM 的算力预算时按其容量饥饿区间（C^0.70 给参数）配置，而非照搬文本 LM 的经验比例，并把 0.25% 损失预测误差作为外推可信度锚点。

**Key figures**

*Framework - Evaluation metrics versus LibriHeavy test-clean-large validation loss across (a) linguistic and (b) paralinguistic,*

![Scaling Laws for Speech-Only Language Models - framework](res/2612.24604_framework.png)

*Result - IsoFLOP analysis for spoken LMs. (a) Validation loss versus non-embedding parameters N and (b) versus training tokens D*

![Scaling Laws for Speech-Only Language Models - result](res/2612.24604_result.png)

**Why this ranks #3**: 该文在统一语音 tokenizer（Mimi）上从零训练 50 余个配置、基于 7M 小时语料做 IsoFLOP 分析，给出仅语音语言模型的神经缩放律并外推到 7B 参数（损失预测误差 0.25%），属 spoken LM 缩放规律研究，故归 duplex_speech_core。

---

### 4. LIVoice-Simul Technical Report

**arXiv**: [2612.26159](https://arxiv.org/abs/2612.26159) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, simultaneous-translation, speech-to-speech, streaming, thinker-talker, benchmark, IEGG | **Categories**: cs.CL, cs.MM | **Pages**: 22

**Authors**: Hao Guo; Wenqiang Liu; Zeyang Song; Haoming Li; Yangjing Zhou; Zihan Li; Zezhong Jin; Zaitian Wang; Jin Li; Aokai Hao; Junyao Yang; Zhaoyu Wang

**Affiliation**: IEGG, Tencent

**Abstract**

> We introduce LIVoice-Simul, an open-weight family of end-to-end streaming models for simultaneous speech-to-speech translation. The 0.6B model translates between Chinese and English, and the 4B model supports ten directions across Chinese, English, Japanese, and Korean. Both use a Thinker--Talker architecture with explicit read/write decisions. A gated bridge passes committed text and contextual states to the Talker, and a causal acoustic backend renders speech in the source speaker's voice. A five-stage training curriculum teaches the models to maintain prosody across consecutive commits. At inference time, asynchronous queues coordinate streaming generation, RelayCache bounds the 4B model's cache memory, and an adjustable write threshold controls startup latency without retraining. A translation can start promptly and still stall mid-phrase. We introduce \textbf{FluentS2STBench}, a benchmark for playback continuity covering 13 subsets of RealSI, ACL~60/60, and FLEURS. Its core metric, the Grammar-Aware Pause Score (GAP), measures excess silence in seconds per 100 non-whitespace characters. GAP allows longer pauses between sentences than within words. LIVoice-Simul 4B ranks first or second by GAP on 12 of 13 subsets and achieves the lowest GAP in both directions into Korean. It averages 23.17 ASR-BLEU across ten FLEURS directions and ranks first in speaker similarity and prosody preservation on ACL~60/60 English-to-Chinese. On RealSI, the 0.6B model delivers first audio in a median of 1.33~s for English-to-Chinese and 1.38~s for Chinese-to-English.

**Key findings**

- **Finding**: 4B 模型覆盖中英日韩十个翻译方向，在 FluentS2STBench 13 个子集中有 12 个按 GAP 排名前二，十个 FLEURS 方向平均 ASR-BLEU 23.17，并在 ACL 60/60 英译中上说话人相似度与韵律保持排名第一。
- **Inference**: 单纯的首音延迟不足以刻画播放连续性，GAP 区分句间与词内停顿，能暴露「起播快但句中卡顿」的系统，因此更贴近同传实际体验。
- **Recommendation**: 评估流式同传不应只看首音延迟，应同时报告 GAP 与 ASR-BLEU；若需更低首音可参考其 0.6B 在 RealSI 中位首音 1.33 s（英→中）/1.38 s（中→英），并利用可调 write threshold 在延迟与质量间权衡。

**Key figures**

*Framework - FLEURS results for LIVoice-Simul 4B (purple) and baselines. Panels (a)–(f) average quality scores and median first-audio latencies across directions. Panels (g)–(j) show mean GAP on the FLEU*

![LIVoice-Simul Technical Report - framework](res/2612.26159_framework.png)

*Result - Unified streaming Thinker–Talker architecture shared by LIVoice-Simul 0.6B and LIVoice-Simul 4B, comprising the streaming audio encoder, Thinker, Dual-Path Gating Bridge, autoregressive Talk*

![LIVoice-Simul Technical Report - result](res/2612.26159_result.png)

**Why this ranks #4**: LIVoice-Simul 开源 0.6B/4B 两个端到端流式同声传译模型，采用 Thinker–Talker 架构与显式读/写决策，配套 FluentS2STBench 与 GAP 度量；4B 在 13 个子集中的 12 个按 GAP 排名前二，属实时语音到语音系统，归 duplex_speech_core。

---

## 语音 LM 的 RL 与偏好优化 · `speech_rl` (1 papers)

只有 1 篇够格且 relevance 仅 6：Audio-Compass 是 30B 免参考音频—文本评判与奖励模型，Compass-Hallucination 宏平均 87.27%，定位为细粒度音频奖励建模的基础。该方向当天 rel≥8 供给为 0 篇，够格候选也只有这 1 篇；按「薄 direction 让出而不是被填充」的口径只留这 1 篇，缺的 2 个名额让出，不靠邻接语音合成或语音理解论文凑数。

### 5. Audio-Compass: Reference-free Component-wise Evaluator for Audio-Text Semantic Alignment

**arXiv**: [2612.26688](https://arxiv.org/abs/2612.26688) | **Score**: 6.3 (relevance 6 x 0.7 + quality 7 x 0.3) | **Direction**: `speech_rl` | **Tags**: duplex-speech, audio-judge, reward-modeling, component-wise-evaluation, reference-free, audio-text-alignment, Sogang University | **Categories**: cs.AI, cs.CL, cs.SD | **Pages**: 42

**Authors**: Juseong Lee; Woongvi Park; Hwaran Lee

**Affiliation**: Sogang University

**Abstract**

> Existing audio-text evaluation metrics tend to emphasize what sounds occur, while insufficiently assessing how they sound and how they relate over time. We introduce Audio-Compass, a 30B reference-free audio judge that produces overall and component-wise scores for sound events, sources, acoustic attributes, and temporal relations, along with structured rationales of matched, missing, and incorrect information. To train Audio-Compass, we construct Compass-105k with 105k fine-grained caption evaluations over 17.5k audio clips. Our perception-reasoning cascade consolidates descriptions from selected audio-language models into high-quality synthetic references, against which GPT-5-mini evaluates candidate captions to generate scores and explanations as training targets. Fine-tuned on this supervision, Audio-Compass evaluates audio-text alignment directly without references at inference time. We evaluate Audio-Compass across BRACE, RELATE, PAM, and our newly introduced Compass-Hallucination benchmark for component-wise error detection. Audio-Compass achieves the highest pairwise accuracies for acoustic attributes (81.25%), temporal relations (79.93%), and macro-average accuracy (87.27%) on Compass-Hallucination among the reference-free evaluation methods. Experiments with continuous scoring heads demonstrate that our supervision supports competitive component-wise evaluation without autoregressive decoding, providing a promising foundation for fine-grained reward modeling. By making previously overlooked semantic errors both identifiable and consequential, Audio-Compass enables more comprehensive and interpretable audio-text evaluation.

**Key findings**

- **Finding**: 以 105k 条细粒度字幕评分为监督训练后，Audio-Compass 在自建 Compass-Hallucination 上取得声学属性 81.25%、时间关系 79.93%、宏平均 87.27% 的成对准确率，均为无参考方法最高；在 PAM 上 Spearman 相关达 0.636。
- **Inference**: 分项监督让声学属性与时间关系这类此前被整体打分掩盖的错误变得可识别，因此比 CLAPScore 或整体评委更适合作为细粒度奖励信号。
- **Recommendation**: 做音频生成或描述模型的奖励/评测时可采用其分项设分并加入连续评分头（LoRA 头的时间关系分在 RELATE(OS) 上 SRCC 0.487，优于 CAF-Score 的 0.436），避免自回归解码开销。

**Key figures**

*Framework - Compass-105k construction pipeline : We collect diverse candidate captions, consolidate selected LALM outputs into synthetic references, and use GPT-5-mini to generate component-wise evaluat*

![Audio-Compass: Reference-free Component-wise Evaluator for Audio-Text Semantic Alignment - framework](res/2612.26688_framework.png)

*Result - Examples of component-wise supervision and reference-free evaluation. (a) A Compass- 105k training example with synthetic references, a candidate caption, and GPT-5-mini target scores and ra*

![Audio-Compass: Reference-free Component-wise Evaluator for Audio-Text Semantic Alignment - result](res/2612.26688_result.png)

**Why this ranks #5**: Audio-Compass 是 30B 无参考音频评委，对声音事件、声源、声学属性与时间关系分项打分并给出结构化理由；其用 Compass-105k（105k 条评分、17.5k 段音频）训练，在 Compass-Hallucination 上取得声学属性 81.25%、时间关系 79.93%、宏平均 87.27% 的无参考最高成对准确率，因面向音频奖励/评审建模故归 speech_rl。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- duplex_speech axis final count: 5
- Wild-cards in this axis: 0
- Figure assets: 2026-12-17/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-17_duplex_speech_entry.md`.
