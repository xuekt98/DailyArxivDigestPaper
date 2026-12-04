# Mine Arxiv Daily Digest - 2026-12-04 (全双工语音与语音 LM Axis, 6 papers)

**Generated**: 2026-12-04 23:00 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-11-30,2026-12-01,2026-12-02,2026-12-03 (announced 2026-12-04 01:00 UTC)

**Batch window**: 2026-11-29T19:00:00Z .. 2026-12-03T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: duplex_speech (6 papers, base 12, cap 20)

**Directions**: duplex_speech_core (3), speech_rl (3)

**Selection**: 6 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 全双工 / 实时 / 流式语音语言模型、speech-to-speech 语音助手、TTS / 语音克隆 / 语音转换，以及语音大模型的 RL 与奖励模型

**Wild-card**: 0 篇 —— duplex_speech_core 68 篇够格候选但 rel≥9 只有 3 篇、speech_rl 够格候选仅 3 篇且 rel≥9 也是 3 篇；这两格已把该轴全部 rel≥9 供给拿满，缺的 6 个名额让给其他轴，没有一篇靠邻接选题补位。

本轴只有 6 篇 vs 基准 12，缺 6 个名额，是连续第 6 轮供给不足，但比上一份日报的 5 篇好转。关键变化是 duplex_speech_core 3 篇与 speech_rl 3 篇——两格加起来正好等于这一轴 rel≥9 的全部供给，六篇全部入选、零落选。speech_rl 更是这一 direction 到目前覆盖率最高的一轮：够格候选总共 3 篇，全部入选。

---

## 全双工语音与语音 LM · `duplex_speech_core` (3 papers)

3 篇都在纠正「指标对了、系统未必对」。方言识别：BA 指出三个通行指标——最低 CER、最高相似度、最高预测质量——在 93%、95% 与超过 99% 的重采样里都一致选中了不达方言门槛的模型，18 名母语听者给 CER 最低的 Chatterbox V3 只有 1.96 分（5 分制）。选项接口：Optio-Audio-Jev 把选项从「位置」改成「内容」后，50 选项题从 23% 升到 84% 到 91%，219 选项仍有 80.6% 与 72.7%，而读出只多用 d+1 个参数。蒸馏：SN-OPD 发现反向 KL 的信息项会主动惩罚学生使用音频线索，固定同一份金标准笔记时纯转写教师把 7B 从 75.30% 打到 67.77%，共享学生笔记则升到 78.10%。

### 1. What Words Cannot Carry: Paralinguistic Listening Notes for On-Policy Speech Language Model Distillation

**arXiv**: [2612.01296](https://arxiv.org/abs/2612.01296) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, speech-language-model, on-policy-distillation, paralinguistic-cues, listening-notes, reverse-kl, Imperial College London | **Categories**: cs.SD | **Pages**: 21

**Authors**: Qiyang Sun; Hao Yang; Jiabin Xue; Yupei Li; Xiaoliang Wu; Xiaoyang Luo; Berrak Sisman; Björn W. Schuller

**Affiliation**: Imperial College London; Monash University; Independent Researcher; University of Southampton; Beijing Language and Culture University

**Abstract**

> A transcript preserves a speaker's words but omits the hesitation, stress or shift in tone that makes a different reply appropriate. In on-policy distillation from text-only language models to speech language models (SLMs), a transcript-only teacher's KL objective penalises conditional mutual information between the student's reply and the audio given the transcript. We introduce Shared-Note On-Policy Distillation (\snopd{}), a two-stage method. Stage~A trains the SLM to write compact paralinguistic listening notes, and Stage~B freezes the acoustic projector while aligning student and teacher predictions via reverse KL given the student's own note. Supplying identical gold notes on EchoMind-Human Level-2 separates using a cue from recognising it: 120 updates with a transcript-only teacher lower a 7B student's accuracy from 75.3\% after Stage~A to 67.8\%, whereas sharing its note raises accuracy to 78.1\%. With self-generated notes, Stage~B lifts the 7B student from 65.9\% to 69.7\%, while a 30B student already reaches 73.9\% after Stage~A and 74.1\% after Stage~B; both surpass a privileged-caption baseline whose teacher reads annotated cues during training. Zero-shot gains across six MMSU paralinguistic and prosodic tasks, reaching 62.4\% on 7B and 69.4\% on 30B, likewise arise mainly in Stage~A. On EchoMind-Human dialogue, two text judges rate 7B \snopd{} above transcript-only distillation, while differing on whether Stage~B improves further over Stage~A.

**Key findings**

- **Finding**: 7B 学生用同一份金标准笔记作答时，共享笔记教师升到 78.10%，纯转写教师降到 67.77%，中性笔记教师降到 64.80%（120 次回复更新、五个种子）。
- **Inference**: 反向 KL 目标里的条件互信息项 IS(Y;A|T) 会主动惩罚回复对音频线索的依赖，所以转写教师在训练中悄悄洗掉线索读取能力。
- **Recommendation**: 复现时先做「固定同一份金标准笔记、只换教师输入」的消融，再决定要不要引入共享笔记，否则容易把训练不稳误判成方法无效。

**Key figures**

*Framework - Teacher access to vocal delivery. A speaker mentions test results in a relieved or sobbing voice. (a) A transcript-only teacher gives identical targets to both clips. (b) In SN-OPD, the stud*

![What Words Cannot Carry: Paralinguistic Listening Notes for On-Policy Speech Language Model Distillation - framework](res/2612.01296_framework.png)

*Result - Overview of SN-OPD. In Stage A, the speech student learns to describe vocal delivery in a listening note. In Stage B, the student and the frozen text teacher read the same student-generated*

![What Words Cannot Carry: Paralinguistic Listening Notes for On-Policy Speech Language Model Distillation - result](res/2612.01296_result.png)

**Why this ranks #1**: 在 EchoMind-Human Level-2 的 600 道多选题上，纯转写教师的 120 次更新会把 7B 学生从 Stage A 的 75.30% 拉到 67.77%，共享学生笔记则升到 78.10%，说明这条 direction 的关键瓶颈不是识别线索而是生成回复时用不上线索。

---

### 2. BA: Right Words, Wrong Dialect. Standard Metrics Pick the Wrong Model for Egyptian Arabic Voice Cloning

**arXiv**: [2612.01343](https://arxiv.org/abs/2612.01343) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, voice-cloning, egyptian-arabic, dialect-evaluation, inference-time-engine, audio-watermarking, Queen's University | **Categories**: cs.CL, cs.SD, eess.AS | **Pages**: 21

**Authors**: Mahmoud Alyosify

**Affiliation**: Queen's University

**Abstract**

> Open zero-shot voice-cloning models are chosen on intelligibility (the character error rate, CER, of a speech recogniser), speaker similarity and predicted quality. For a dialect, none of these measures what listeners notice first. We evaluated seven open models in nine configurations on colloquial Egyptian Arabic, with every metric calibrated on real speech and a dialect bar set relative to real colloquial Egyptian. Among the licence-eligible base models, choosing by lowest CER, highest speaker similarity or highest predicted quality selects a Chatterbox model that fails the dialect bar in 93%, 95% and >99% of bootstrap resamples over texts and voices. Over three seeds on held-out sentences, VoxCPM2 and Chatterbox V3 cannot be told apart by CER or speaker similarity, and predicted quality prefers Chatterbox V3, yet a dialect classifier labels 85% of VoxCPM2's outputs Egyptian and 26% of Chatterbox V3's; a second classifier, trained on different data, agrees, and so do 18 native listeners in a blind test (1.96 against 3.83 on a five-point Egyptian scale). Our own selection rule, committed before any model ran, ranked by CER and chose the non-Egyptian model; we report its amendment. On VoxCPM2 we build BA, an engine that leaves the weights unchanged and adds Egyptian number normalisation, a loanword policy, automatic reference transcription, reference screening and checked long-text generation. On held-out sentences BA lowers CER from 0.060 to 0.029 and raises speaker similarity from 0.710 to 0.768, matching Chatterbox V3's CER while keeping the dialect. Ablations trace the gain to the automatic transcript and show that the Egyptian number normaliser is invisible to CER. BA is released with a consent step, no storage of uploads and a watermark on every output. It is named after the ancient Egyptian ba, the part of the soul that carries a person's individuality.

**Key findings**

- **Finding**: 三个许可可用的基座里最低 CER 规则在 89% 的重采样中选中 Chatterbox V3，而它只有 21% 的输出被判为埃及口语（真实口语为 90%，门槛 54%）。
- **Inference**: 标准指标与听者感知脱钩：Chatterbox V3 的 CER 最低，但 18 名母语听者给它的埃及语评分只有 1.96，VoxCPM2 与 BA 分别为 3.83 和 3.84。
- **Recommendation**: 给方言语音选基座时，先在真实口语上校准指标并把方言门槛固定下来，再按门槛筛模型，而不是先按 CER 排名后靠人工判断。

**Key figures**

*Framework - Egyptian CER against the share of outputs labelled Egyptian, under two independent dialect classifiers (bake-off, 96 utterances per system). Shaded: below the dialect bar, 60% of the share o*

![BA: Right Words, Wrong Dialect. Standard Metrics Pick the Wrong Model for Egyptian Arabic Voice Cloning - framework](res/2612.01343_framework.png)

**Why this ranks #2**: 在 7 个开源模型、9 种配置上按最低 CER、最高相似度或最高预测质量挑基座，会分别有 93%、95% 和 >99% 的 bootstrap 重采样选到不达方言门槛的模型，因此这条 direction 关注方言可核对性而非单一指标排名。

---

### 3. Optio-Audio-Jev: An Open, Truly Unified Interface for Audio Decisions

**arXiv**: [2612.04027](https://arxiv.org/abs/2612.04027) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, audio-decision, option-scoring, calibrated-probability, system-one-model, open-weights, Idiap Research Institute | **Categories**: cs.AI, cs.CL, cs.SD | **Pages**: 28

**Authors**: Sergio Burdisso; Hasindri Watawana; Diego A. Moreno-Galván; Shashi Kumar; Yanis Labrak; Dairazalia Sánchez-Cortés; Esaú Villatoro-Tello; Petr Motlicek

**Affiliation**: Idiap Research Institute; EPFL; Centro de Investigación en Matemáticas (CIMAT); Brno University of Technology

**Abstract**

> Audio models are increasingly asked for decisions rather than text, for instance: which emotion does the speaker convey, is this voice a deepfake, how natural does this synthetic speech sound. System One models such as Jev, and its audio counterpart Qwen-Audio-Jev, answer such questions in one forward pass with calibrated probabilities, but read them from fixed-size output heads: one trained slot per option position, up to a hard cap (64 options in Qwen-Audio-Jev, 255 in Jev), and a separate head for each decision type. These heads break as soon as a question has more options than the training questions had, and cannot go past the hard cap. We introduce Optio, a unified decision mechanism that scores each option by its content instead of its position. In a single forward pass, Optio encodes each option as the hidden state of an [OPT] token placed after it, and picks the option whose hidden state is closest to the decision's. The same mechanism thus covers any number of options and every decision type, with yes/no questions as two options and ratings as one option per level. Trained on the same data as Qwen-Audio-Jev and compared with it on two open backbones, Qwen2-Audio-7B and Qwen3-Omni-30B-A3B, Optio is as accurate on the training tasks and far ahead beyond them. On ESC-50 questions with 50 options, almost four times more than any training question and 46 of them never seen in training, Qwen-Audio-Jev reaches only 23% accuracy, while Optio reaches 84-91%; and as questions scale to more than 200 options, far beyond Qwen-Audio-Jev's hard cap, Optio still reaches 73-81%. Unlike Qwen-Audio-Jev, which releases no code or weights, Optio-Audio-Jev is fully open: code, training recipes and both models under Apache-2.0, with every design choice documented, to our knowledge the first such release of System One models for audio.

**Key findings**

- **Finding**: Optio 读出只有 d+1 个参数（一个 [OPT] 嵌入加一个缩放），而 Jev 头用 64 行绑定选项位置且每类决策各一个头，219 选项下 Optio 仍答对 80.6% 与 72.7%。
- **Inference**: 固定头的失败是结构性的——训练中从未出现的选项位置学不到权重，选项文本也只能经由单一决策状态传进分数，准确率因此随选项数塌陷。
- **Recommendation**: 需要多选项、跨决策类型的音频打分时优先换读出结构而不是加大固定头，并在训练数据里补入未见选项以缓解位置偏置。

**Key figures**

*Framework - The Jev head of Qwen-Audio-Jev scores one hidden state h with a fixed-size linear head per decision type; option text reaches the score only through h. Optio follows every option with an [OP*

![Optio-Audio-Jev: An Open, Truly Unified Interface for Audio Decisions - framework](res/2612.04027_framework.png)

**Why this ranks #3**: 在 ESC-50 的 50 选项任务上，固定头 Qwen-Audio-Jev 只有 23% 准确率而 Optio 达到 84-91%；选项扩到 219 个时 Optio 仍有 80.6% 与 72.7%，说明音频决策必须按选项内容打分而不是按位置绑定。

---

## 语音 LM 的 RL 与偏好优化 · `speech_rl` (3 papers)

本轮 3 篇，也是这一 direction 到目前覆盖率最高的一轮——候选池里够格候选总共只有 3 篇，全部 rel≥9、全部入选。感知选择：PERE 的 QRPO 用下游回答正确性当奖励训练「该感知什么」，在不给候选选项的开放式设定上拿到 6.20/10，高于 Qwen2.5-Omni-7B 的 5.68。奖励去偏：Dr.EMO 指出瓶颈在奖励模型本身——Emotion2vec 与人类判断只有 58.7% 一致，去偏到 84.1% 后情感表达性从 61.5% 与 56.7% 抬到 91.1% 与 91.7%。偏好监督：Warning-Elicited DPO 发现副语言属性在第 24 层仍可线性解码（AUC 0.798 到 0.991），但语音通道分离度从第 20 层的 7.8 掉到第 28 层的 0.3，瓶颈在实现层而非感知层。

### 4. Query-Oriented and Reasoning-Aware Perception for Versatile Speech Understanding

**arXiv**: [2612.01740](https://arxiv.org/abs/2612.01740) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `speech_rl` | **Tags**: duplex-speech, speech-understanding, reinforcement-learning, perceiver-reasoner, grpo, open-ended-evaluation, Chinese University of Hong Kong | **Categories**: cs.AI, cs.CL, eess.AS | **Pages**: 31

**Authors**: Weidong Chen; Yayue Deng; Rongjie Huang; Jiankun Zhao; Yuanyuan Wang; Helen M. Meng; Xixin Wu

**Affiliation**: The Chinese University of Hong Kong

**Abstract**

> Existing speech understanding systems rely on either implicit speech perception or query-agnostic speech perception, lacking the consideration of the relationship between perception and reasoning. What to perceive depends on the reasoning, while reasoning builds upon perceived information. To address this issue, we propose Query-oriented and Reasoning-aware Perception Optimization (QRPO), a reinforcement learning algorithm that trains a Perceiver to first determine what should be perceived for answering the query and then generate a reasoning-aware description for the perceived information. A Reasoner, which can be instantiated with arbitrary off-the-shelf large language model, performs downstream reasoning based on the description to generate the final response. The correctness of the response is further used as a reward signal to encourage the Perceiver to learn how to describe speech in a way that better supports downstream reasoning. We name the resulting PErceiver-REasoner framework PERE. Experimental results on the MMAU, MMSU, MMAR, and AIR-Bench benchmarks demonstrate that PERE achieves significant gains on speech understanding performance. Furthermore, PERE achieves state-of-the-art results under a more realistic open-ended setting where only the speech and query are provided without candidate answer options.

**Key findings**

- **Finding**: QRPO 用格式奖励、方面选择 F1 与回答正确性三项奖励（权重 0.1/0.2/0.7）组合，每个输入采样 8 条 rollout，按 GRPO 的组内归一化优势更新感知器。
- **Inference**: 把「该感知什么」的决策交给下游回答正确性来奖励，等于让感知模块按推理需求筛选证据，取代了与查询无关的通用描述。
- **Recommendation**: 评测语音理解时要同时报开放式设定，因为候选选项会让模型靠选项匹配取巧，MCQ 分数会明显高估真实能力。

**Key figures**

*Framework - Comparison of speech perception paradigms. (a) Implicit perception in direct-response SLMs. (b) Explicit perception via query-agnostic perception modules. (c) Query-oriented and reasoning-aw*

![Query-Oriented and Reasoning-Aware Perception for Versatile Speech Understanding - framework](res/2612.01740_framework.png)

*Result - Overview of the PERE framework. Given an input speech, a user query, and optionally a set of candidate choices, the Perceiver first identifies the speech aspects most relevant to answering t*

![Query-Oriented and Reasoning-Aware Perception for Versatile Speech Understanding - result](res/2612.01740_result.png)

**Why this ranks #4**: PERE 在 MMAU Test-mini 的 MCQ 准确率 74.47%、开放式设定评分 6.20，而同设定的 Qwen2.5-Omni-7B 只有 5.68；开放式不给候选选项，逼语音系统先想清楚该感知什么再作答。

---

### 5. Dr.EMO: De-biased Reward Optimization for Emotionally Expressive Text-to-Speech

**arXiv**: [2612.01849](https://arxiv.org/abs/2612.01849) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `speech_rl` | **Tags**: duplex-speech, emotionally-expressive-tts, reward-model-debiasing, multi-objective-grpo, speech-emotion-recognition, Northeastern University | **Categories**: cs.CL | **Pages**: 18

**Authors**: Haishu Zhao; Yuan Ge; Bingsen Zhou; Bingyu Liu; AoKai Hao; Kaiyang Ye; Junxiang Zhang; Chenglong Wang; Jingbo Zhu; Zhengtao Yu; Tong Xiao

**Affiliation**: Northeastern University; Kunming University of Science and Technology

**Abstract**

> Achieving natural and controllable emotional expression remains a key challenge in text-to-speech (TTS) synthesis. Reinforcement learning offers a promising approach through emotion reward optimization. However, such optimization relies on reward models that can reliably recognize emotions in synthesized speech. Since human-verified emotional labels for synthesized speech are scarce, existing methods typically employ speech emotion recognition (SER) models trained on real human speech as reward models. Yet, we identify a substantial misalignment between such models and human judgments on synthesized speech. To address this issue, we curate an open-source dataset of manually filtered synthesized speech with clear emotional expression and train a de-biased emotion reward model that better aligns with human judgments. Based on this model, we introduce Dr.EMO, a post-training framework that integrates human-aligned emotion reward modeling with multi-objective group relative policy optimization to enhance emotional expressiveness while preserving general TTS capabilities. Experiments demonstrate that Dr.EMO achieves state-of-the-art emotional expressiveness among the evaluated systems, with over 90% of synthesized utterances exhibiting clear emotional expression. Our findings highlight the importance of reliable, de-biased rewards for effective emotional TTS training.

**Key findings**

- **Finding**: 用 8K 条人工筛选的合成语音加 4K 条真实语音训练的去偏奖励模型 Qwen2.5-Omni-SER 与人类判断一致率达 84.1%，比原始 Qwen2.5-Omni 高 47.7 个百分点。
- **Inference**: 情感 RL 的上限由奖励模型的分布偏置决定，奖励若与听者判断脱节，策略只会学到 SER 认得但人听不出的假情绪。
- **Recommendation**: 做情感 TTS 的 RL 前先用人工标注核对奖励模型与人的一致率，并同时加 ASR 与时长奖励，避免模型靠放慢语速换取分数。

**Key figures**

*Framework - Overview of DR.EMO: reward model de-biasing and multi-objective GRPO for emotional TTS. (a) Emotion reward models trained on human speech produce biased predictions on synthe- sized speech b*

![Dr.EMO: De-biased Reward Optimization for Emotionally Expressive Text-to-Speech - framework](res/2612.01849_framework.png)

*Result - Emotion-wise human-labeled ESR (%) for the official CosyVoice2 and CosyVoice3 back- bones, representative open-source and commercial TTS models, and our Dr.EMO-trained variants. CosyVoice2∗a*

![Dr.EMO: De-biased Reward Optimization for Emotionally Expressive Text-to-Speech - result](res/2612.01849_result.png)

**Why this ranks #5**: 在 1K 条合成语音上，Emotion2vec 与人类判断只有 58.7% 一致、Qwen2.5-Omni 只有 36.4%；去偏后的奖励模型达到 84.1%，把两个骨干的情感表达成功率推到 91.1% 与 91.7%，说明情感 TTS 的 RL 奖励本身就是瓶颈。

---

### 6. Heard but Not Spoken: Locating and Mitigating the Paralinguistic Bottleneck in Spoken Language Models with Warning-Elicited Preference Training

**arXiv**: [2612.05670](https://arxiv.org/abs/2612.05670) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `speech_rl` | **Tags**: duplex-speech, spoken-language-model, direct-preference-optimization, paralinguistic-awareness, behavior-warning, speech-realization, National Taiwan University | **Categories**: cs.CL, eess.AS | **Pages**: 25

**Authors**: Hsiao-Ying Huang; Abdelrahman Mohamed; Hung-yi Lee

**Affiliation**: National Taiwan University; Meta Superintelligence Lab

**Abstract**

> Spoken language models (SLMs) struggle to produce paralinguistically appropriate responses in speech-to-speech interaction, but the source of these failures remains unclear. We examine three functional requirements in response generation --- perception, decision, and realization --- and find that paralinguistic attributes are linearly decodable from hidden states, but do not consistently guide appropriate response decisions. The Behavior-Warning prompting improves response content more than delivery, while attribute-related separation regarding speech realization diminishes toward the final speech-generation layers and is not reliably strengthened by prompting. We therefore propose Warning-Elicited Direct Preference Optimization, which uses the SLM's own guideline-elicited responses as preference supervision, enabling paralinguistic-aware single-pass generation without extra guidance. Our best variant improves overall win-rates against a fixed reference from 37.0% to 58.1% on SpeechParaling-Bench and from 33.2% to 53.6% on EchoMind, also surpassing its source two-pass prompting condition. Training further improves paralinguistic alignment and late-layer speech-channel separation while preserving general capability on VoiceBench.

**Key findings**

- **Finding**: 模型自身的失败被归纳成 6 类互斥机制并固化成行为警告准则，用带警告 elicit 出的回复做 chosen、普通提示回复做 rejected，不需要外部奖励模型或逐对偏好标注。
- **Inference**: 副语言属性在第 24 层仍可线性解码（macro AUC 0.798 到 0.991），但语音通道分离度从第 20 层的 7.8 掉到第 28 层的 0.3（单位 ×10^-4），瓶颈在实现而非感知。
- **Recommendation**: 先做感知、决策、实现的分层诊断再选后训练目标，否则容易把实现层的晚期衰减误判成奖励模型不够好。

**Key figures**

*Framework - Framework Overview; take a user utterance with the "Emotion: Depressed" label as an example.*

![Heard but Not Spoken: Locating and Mitigating the Paralinguistic Bottleneck in Spoken Language Models with Warning-Elicited Preference Training - framework](res/2612.05670_framework.png)

*Result - Effective cosine distance between attribute- contrast pairs across layers in speech and text channels, for the Base, +Warn, and DPO-mixed settings. Com- plete results with confidence interva*

![Heard but Not Spoken: Locating and Mitigating the Paralinguistic Bottleneck in Spoken Language Models with Warning-Elicited Preference Training - result](res/2612.05670_result.png)

**Why this ranks #6**: 对同一个固定参考系统，WE-DPO 在 SpeechParaling-Bench 把胜率从 37.0% 提到 58.1%、在 EchoMind 从 33.2% 提到 53.6%，且语音通道的有效 KL 由 0.335 升到 0.461（单位 ×10^-3），说明偏好训练确实作用到了语音实现层。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- duplex_speech axis final count: 6
- Wild-cards in this axis: 0
- Figure assets: 2026-12-04/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-04_duplex_speech_entry.md`.
