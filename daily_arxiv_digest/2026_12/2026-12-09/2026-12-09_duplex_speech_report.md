# Mine Arxiv Daily Digest - 2026-12-09 (全双工语音与语音 LM Axis, 5 papers)

**Generated**: 2026-12-09 23:00 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-12-08 (announced 2026-12-09 01:00 UTC)

**Batch window**: 2026-12-04T19:00:00Z .. 2026-12-08T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: duplex_speech (5 papers, base 12, cap 20)

**Directions**: duplex_speech_core (4), speech_rl (1)

**Selection**: 5 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 全双工 / 实时 / 流式语音语言模型、speech-to-speech 语音助手、TTS / 语音克隆 / 语音转换，以及语音大模型的 RL 与奖励模型

**Wild-card**: 0 篇 —— duplex_speech_core 45 篇够格候选但 rel≥9 只有 4 篇、speech_rl 的 rel≥5 候选仅 4 篇，供给本身就不足；按「让出而不是被填充」的口径，缺的 7 个名额让给其他轴，没有一篇靠邻接选题补位。

本轴 5 篇 vs 基准 12，缺 7 个名额，是连续第 9 轮供给不足，但比上一份日报的 8 篇又少了 3 篇。duplex_speech_core 有 45 篇够格候选但 rel≥9 只有 4 篇、speech_rl 的 rel≥5 候选仅 4 篇且 rel≥9 只有 1 篇——两格的 rel≥9 供给全部入选，没有一篇靠邻接选题补位。

---

## 全双工语音与语音 LM · `duplex_speech_core` (4 papers)

4 篇里有 3 篇在解「全双工怎么不抢话、也不说错」。架构：Sophon-Realtime v2 用单模型 27B 实现 anchor-producer 分工与承诺策略，1000 道 Big Bench Audio 上口播准确率从 83.1% 升到 97.6%、撤回率从 11.6% 降到 2.2%，首声只多 0.34 秒。轮次切换：Pikaia Chord 用三个严格因果的立体声 Transformer 检查点（93.88M 参数），Sesame TurnBench v1 上 INT 召回 0.991、FPR 0.073、p50 568 ms 排名第一（31 队）。全场景音频：SkyAudio-V1 用音频 tokenizer 加 Transfusion 骨干统一理解、生成与编辑，支持 400 多种语言与 26 种方言、3 秒到 5 分钟时长及 70 多类编辑任务。开源全双工：AmphionLive 用单节点 LoRA 适配文本 LLM，每 80 毫秒决策轮次切换与打断，发布 55.8k 小时 EmiliaDuplex 数据。

### 1. Speak Early, Commit Late: An Anchor-Producer Architecture for Thinking While Speaking in a Full-Duplex Voice Model

**arXiv**: [2612.12517](https://arxiv.org/abs/2612.12517) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, full-duplex, think-while-speaking, commitment-policy, streaming-synthesis, voice-assistant, Adventists AI | **Categories**: cs.AI, cs.CL, cs.SD | **Pages**: 10

**Authors**: Jie Jin; Ziyin Ma; Min Yin; Jinyu Chen; Haigang Song; Zhaoyi Zhang; Shude Yang; Yu Yao

**Affiliation**: Adventists AI; College of Computer Science and Technology, Zhejiang University; Future Design Lab, Zhejiang University; University of Virginia; The University of Sydney

**Abstract**

> A voice assistant must start replying within a second, but a hard question needs seconds of reasoning. A live news anchor faces the same constraint: the anchor keeps the programme flowing without dead air, while an executive producer (EP) in the earpiece works out the facts, figures and conclusions. We build this division of labour into one full-duplex audio-language model: in Sophon-Realtime v2, a single 27B model on one GPU judges when the user has finished, reasons privately from the user's audio as the EP, and speaks as the anchor, clause by clause, reading whatever reasoning has arrived. The central question is when a spoken utterance may commit to an answer, since once heard it can only be retracted. Our commitment policy lets the anchor talk freely but not state a verdict or a number until the EP supports it. On the same weights and 1,000 Big Bench Audio questions, with thinking while speaking already in place, this policy alone raises the accuracy of the spoken answer from 83.1% to 97.6% and cuts retractions from 11.6% to 2.2% (159 questions corrected, 14 lost), for 0.34 s of extra delay to the first sound. Pacing, which lets the anchor write its next clause only when the queued speech is about to run out, holds its output to the speed of speech and leaves the compute to the EP. Against answering directly, the full structure raises Big Bench Audio from 52.7% to 97.6% (+40 to +51 points in each question type), VoiceBench BBH from 68.0 to 88.5 and MMSU from 59.2 to 82.3, and speaks 4.4 s earlier than thinking first. The released 29B system scores 97.1% judged on the audio it actually speaks, above every OpenAI realtime model on the public leaderboard. We also describe how the roles are trained to cooperate, where the structure helps and where it does not, and engineering lessons. Weights, code and evaluation scripts are released (Apache-2.0).

**Key findings**

- **Finding**: 在相同权重、GPU 与 1,000 道 Big Bench Audio 上，仅加入承诺策略，口播准确率由 83.1% 升到 97.6%，首次陈述答案正确率由 81.2% 升到 97.0%，撤回率由 11.6% 降到 2.2%。
- **Inference**: 制约语音推理体验的不是首音延迟，而是「已经说出口就收不回」的承诺时机，把发言权与推理权在结构上分开才是主要收益来源。
- **Recommendation**: 做全双工语音助手时，先实现「允许自由说话但不许断言结论」的提交策略并按口播音频评测，再去优化首音延迟。

**Key figures**

*Framework - One reply. The EP and the anchor’s first clause start during the pause, before the turn is taken. Each clause ci is written with the reasoning available at that moment and streamed to the sp*

![Speak Early, Commit Late: An Anchor-Producer Architecture for Thinking While Speaking in a Full-Duplex Voice Model - framework](res/2612.12517_framework.png)

**Why this ranks #1**: 同一套 27B 权重在 1,000 条 Big Bench Audio 上，光靠一条「可以说但不许下结论」的承诺策略，就把口播答案准确率从 83.1% 提到 97.6%、撤回率从 11.6% 压到 2.2%，代价只是首音多等 0.34 s，因此在本轴排第一。

---

### 2. Pikaia Chord: Strictly Causal Cross-Architecture Stereo Transformers for Full-Duplex Turn-Taking

**arXiv**: [2612.10640](https://arxiv.org/abs/2612.10640) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, turn-taking, strictly-causal, stereo-audio, end-of-turn, interruption-detection, Pikaia AI | **Categories**: cs.CL, cs.SD | **Pages**: 15

**Authors**: Xuanxuan Lin

**Affiliation**: Pikaia AI

**Abstract**

> We present Pikaia Chord, a strictly causal, audio-only 48 kHz dual-channel turn-taking system evaluated on both tasks of Sesame TurnBench v1: End-of-Turn (EOT) and Interruption (INT) detection. Pikaia Chord ensembles three 25 Hz causal stereo Transformer checkpoints across two architectures totaling 93.88M predictor parameters -- one 10-layer RoPE model (27.32M) and two 10-layer SwiGLU ALiBi models (33.28M each) with multi-scale causal dilated convolutions -- blended in weighted log-odds space and coupled to a native 32 ms decoder clock using the released Silero VAD 6.3 weights. The three predictors are trained on OpenYap-1K and a subset of otoSpeech Turn 104h (the TurnBench training release), excluding TurnBench Dev and Test from gradient updates and feature normalization. On the official held-out TurnBench v1 Test leaderboard (snapshot December 2, 2026; 116 conversations with private reference annotations), Pikaia Chord ranks #1 of 31 on INT (0.991 recall, 0.073 FPR, 568 ms p50) and #2 of 30 on EOT (0.981 recall, 0.066 FPR, 634 ms p50), gaining +5.4 pp EOT recall (-2.4 pp FPR, +249 ms p50) and +2.6 pp INT recall (+2.2 pp FPR, +188 ms p50) over our prior entry Pikaia-Duplex Pro v6 (C2). Because TurnBench v1 allows multiple fires per positive window, we report Dev first-match counts alongside confirmation-disabled ablations: setting confirm=0 shifts Dev EOT from 98.58% @ 7.53% to 96.22% @ 6.96%, with 553 of 1,832 matched positive windows still firing multiple times. Removing exact stream-close EOF emits gives 97.53% @ 7.53%, and a 12-cut raw 48 kHz prefix audit matches all 1,307 cumulative regular-stream event entries with zero mismatches and zero backfill.

**Key findings**

- **Finding**: TurnBench v1 测试榜（2026 年 12 月 2 日快照、116 段对话）上 INT 召回 0.991 @ FPR 0.073、p50 568 ms 排第 1，EOT 召回 0.981 @ FPR 0.066、p50 634 ms 排第 2，两项误报率都不到 15% 资格上限的一半。
- **Inference**: 加权 log-odds 融合三种异构架构比单个更大模型更有效，说明轮次检测的收益来自结构多样性而非单纯堆参数。
- **Recommendation**: 复现严格因果轮次系统时，优先保证 32 ms 提交时钟与 40 ms 神经帧零前瞻对齐，并同时披露多重触发与 confirm=0 消融结果。

**Key figures**

*Framework - End-to-end strictly causal streaming pipeline of Pikaia Chord. Both the 25 Hz cross- architecture neural branch and the 32 ms Silero VAD 6.3 branch consume the same causal Butterworth IIR 16*

![Pikaia Chord: Strictly Causal Cross-Architecture Stereo Transformers for Full-Duplex Turn-Taking - framework](res/2612.10640_framework.png)

*Result - Selected TurnBench Dev EOT decoder ablations (all on the same 38-conversation Dev split and neural ensemble; labels show FPR and median p50 latency). Dropping armed_neural (r7) leaves TP/FP*

![Pikaia Chord: Strictly Causal Cross-Architecture Stereo Transformers for Full-Duplex Turn-Taking - result](res/2612.10640_result.png)

**Why this ranks #2**: 在 Sesame TurnBench v1 官方测试榜（116 段对话）上，把三套异构因果 Transformer 检查点按 0.45/0.30/0.25 权重在 log-odds 空间融合、共 93.88M 参数，打断检测排 31 组第 1（0.991 召回、0.073 FPR、p50 568 ms），轮次结束排 30 组第 2（0.981 召回、634 ms p50）。

---

### 3. SkyAudio-V1: Full-Scene Audio Understanding, Generation, and Editing

**arXiv**: [2612.11830](https://arxiv.org/abs/2612.11830) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, audio-tokenizer, transfusion, mixture-of-transformers, flow-matching, audio-editing, Skywork AI | **Categories**: cs.SD | **Pages**: 50

**Authors**: Guibin Chen; Xiaoguang Xuan; Hongwen Sun; Chengfang Luo; Zheng Chen; Baoxuan Gu; Zhengcong Fei; Hao Zhang; Yiyong Xiao; Jiacheng Xu; Sheng Chen; Chaojie Wang

**Affiliation**: Skywork AI

**Abstract**

> We present SkyAudio-V1, a unified model for full-scene audio understanding, generation, and editing. SkyAudio-V1 combines an audio tokenizer designed to support understanding, reconstruction, and generation with a Transfusion backbone. It handles speech, music, sound effects, and complex acoustic scenes that combine multiple audio elements. Its speech generation capabilities span over 400 languages and 26 Chinese dialects, supporting both standalone speech and speech embedded in rich acoustic scenes with background sounds and music. The model generates audio with durations ranging from 3 seconds to 5 minutes. Beyond generation, SkyAudio-V1 supports over 70 distinct editing task types, spanning both single- and multi-audio editing, with input clips serving as editing targets or references that guide the requested changes. Evaluations across a broad suite of public benchmarks demonstrate strong performance on speech synthesis and audio editing benchmarks, with competitive results across other audio domains. We further introduce SkyAudio-EditBench, a comprehensive benchmark for single- and multi-audio editing across diverse audio domains and complex mixed-audio scenes. The benchmark is publicly available at https://github.com/SkyworkAI/SkyAudio-V1.

**Key findings**

- **Finding**: 任务感知连续 tokenizer 的瓶颈输出 128 维、25 Hz 连续潜变量，每 token 约合 40 ms 音频，并同时接受重建、多任务语言监督与无条件流匹配三项目标的联合约束。
- **Inference**: 把语义监督与生成式目标直接写进 tokenizer 预训练，可以让同一套表征同时服务理解与生成，避免重建保真与语义可用性二选一。
- **Recommendation**: 搭全场景音频模型时应先定能被三类目标同时监督的连续 tokenizer，再选骨干结构，而不是先选骨干再回头补表征能力。

**Key figures**

*Framework - Overview of the task-aware continuous audio tokenizer. The shared encoder builds on the TRBs of SAME [15]. Pre-bottleneck features H feed a jointly trained Qwen3-8B semantic decoder [36] thr*

![SkyAudio-V1: Full-Scene Audio Understanding, Generation, and Editing - framework](res/2612.11830_framework.png)

*Result - Unified Transfusion–MoT architecture and task configurations. (a) The pretrained text MoE and the dense audio pathway interact through joint self-attention, with timestep-conditioned adaptiv*

![SkyAudio-V1: Full-Scene Audio Understanding, Generation, and Editing - result](res/2612.11830_result.png)

**Why this ranks #3**: 在约五百万小时音频池上训练的统一模型，用 128 维、25 Hz 的连续音频 token（每 token 约 40 ms）配 Transfusion-MoT 骨干，一套权重同时覆盖理解、生成与 70 余种编辑任务，语音生成覆盖 400 多种语言和 26 种汉语方言。

---

### 4. AmphionLive: An Open-Source Full-Duplex Voice Interaction Agent

**arXiv**: [2612.13684](https://arxiv.org/abs/2612.13684) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, full-duplex, barge-in, async-delegation, lora-adaptation, voice-agent, Amphion Technology Co. | **Categories**: cs.AI, cs.CL, cs.SD | **Pages**: 42

**Authors**: Jiaqi Li; Yutong Bian; Yanglin Zhang; Zihao Wang; Wancheng Niu; Luoyuan Zhang; Junjie Ma; Yingda Shen; Yuxiang Wang; Zhizheng Wu

**Affiliation**: Amphion Technology Co., Ltd.; The Chinese University of Hong Kong, Shenzhen

**Abstract**

> We introduce AmphionLive, an open-source full-duplex voice interaction agent, releasing the data, models, and a live agent harness. Following the interaction model paradigm, AmphionLive pairs a fast, always-on spoken frontend with an asynchronous backend LLM agent, handling direct conversation and tool calls while letting users hear progress, interrupt, or steer ongoing tasks. Our data and models handle interleaved speech and typed or pasted text, including code, exact identifiers, and mid-call corrections. EmiliaDuplex provides 55.8k generated hours of multilingual two-channel dialogue. To our knowledge, it is the first public corpus for interaction models with asynchronous delegation. Our AmphionLive-1.0 suite (1.7B, 4B, and 9B) adapts public text LLMs via lightweight single-node LoRA training into a Thinker-Talker frontend that makes turn-taking and barge-in decisions every 80 ms, letting speaking, tool calling, and listening run concurrently in real time. Across Full-Duplex-Bench v1.0, v1.5, and v3, $τ$-Voice, VoiceBench, and OpenAudioBench, AmphionLive-1.0-9B delivers low latency with natural turn-taking and leads evaluated open full-duplex models on tool use. We open-source the dataset, models, and the AmphionLive agent harness, which integrates directly into DeepSeek Harness, Pi, Claude Code, and Codex CLI. The release is at https://github.com/AmphionTeam/AmphionLive and the live demo page is at https://amphionlive.github.io

**Key findings**

- **Finding**: Full-Duplex-Bench v1.0 上平均回复延迟 1.00 s、抢跑率 4.2%（对照 Moshi 0.44 s / 84.9%、PersonaPlex-7B 0.68 s / 17.6%），v1.5 上 backchannel 续听 92.9%、用户打断成功率 88.0%。
- **Inference**: 关键设计是让 57.8M 参数的 yield 决策头在 Writing 帧改用可学习空隐状态推理，避免自回归文本生成压制抢话 logit。
- **Recommendation**: 做实时语音代理时把「让出话轮」做成独立判决头，并在文本生成阶段屏蔽隐状态以保住早打断能力；数据集也要显式标注 backchannel 与打断时刻。

**Key figures**

*Framework - AmphionLive-1.0-9B vs. reference full-duplex models. In (d), our test, w/ deleg. uses delegation tool with the shared DeepSeek V4.1 Flash backend. †: published result.*

![AmphionLive: An Open-Source Full-Duplex Voice Interaction Agent - framework](res/2612.13684_framework.png)

*Result - Architecture of AmphionLive-1.0.*

![AmphionLive: An Open-Source Full-Duplex Voice Interaction Agent - result](res/2612.13684_result.png)

**Why this ranks #4**: 每 80 ms 做一次轮次与抢话决策的 AmphionLive-1.0-9B，在 Full-Duplex-Bench v1.0 上 1.00 s 应答、仅 4.2% 轮次抢跑，v1.5 上 92.9% 回应 backchannel、88.0% 打断成功率；配套 55.8k 小时 EmiliaDuplex 语料与 1.7B/4B/9B 三档模型全开源。

---

## 语音 LM 的 RL 与偏好优化 · `speech_rl` (1 papers)

本轮 1 篇，是这一 direction 连续第 5 轮后第一次回到非零：候选池里 primary 落在 speech_rl 的够格候选（rel≥5）总共 4 篇，但 rel≥9 只有 1 篇——CP-DSR 用 CTC 对齐去掉空白帧并池化成连续前缀喂给预训练 TTS，再用 GRPO 以「生成语音的 ASR 转写与目标词接近程度」为奖励微调生成器，TORGO 上 WER 30.43% 对基线 40.51%。另 3 篇是 rel8、rel8 与 rel5（Janus-Talker 的 EmoGRPO、空间声学工具的 GRPO、R²Sing 歌唱克隆的奖励引导采样），按优先级排在 60 篇 rel≥9 之后。

### 5. Beyond Hard Transcripts: A Continuous Interface to Pre-trained TTS for Dysarthric Speech Reconstruction

**arXiv**: [2612.12745](https://arxiv.org/abs/2612.12745) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `speech_rl` | **Tags**: duplex-speech, grpo, dysarthric-speech, ctc-alignment, tts-adaptor, speech-reconstruction, Hong Kong Polytechnic University | **Categories**: cs.AI, cs.CL, cs.SD | **Pages**: 21

**Authors**: Haoshen Wang; Shuai Wang; Nizhuan Wang; Wai Ting Siok

**Affiliation**: The Hong Kong Polytechnic University; Shenzhen SolidMind Technology Co., Ltd.; Nanjing University; Shenzhen Loop Area Institute

**Abstract**

> Dysarthria is a motor speech disorder that impairs speech intelligibility through imprecise articulation and atypical timing. Dysarthric speech reconstruction (DSR) aims to restore intelligibility so that listeners can recover the speaker's intended message. However, recognition--synthesis cascades can propagate transcription errors, while direct speech-to-speech systems face the joint challenge of recovering the intended words from impaired speech and rendering them with clear articulation, appropriate duration, and natural prosody. To address this, we propose Continuous-Prefix Dysarthric Speech Reconstruction (CP-DSR), a modular framework that uses linguistic alignment to guide pre-trained text-to-speech (TTS) models while retaining acoustic cues from the source speech. Specifically, using connectionist temporal classification (CTC) alignment, we discard blank-aligned frames and pool the encoder features within each run of identical non-blank labels into one vector, reducing the influence of prolonged sounds. A speech adaptor maps these vectors to a continuous prefix, allowing each TTS backbone to generate speech with its learned timing and prosody. We further refine the generator with group relative policy optimization (GRPO), rewarding reconstructions whose ASR transcripts more closely match the intended words. We evaluate CP-DSR with four pre-trained TTS backbones on TORGO. All four variants outperform the strongest baseline, fine-tuned ASR--TTS, with the best variant achieving 30.43\% word error rate (WER) versus 40.51\% for the baseline. This variant also outperforms the strongest published comparator on UASpeech isolated-word reconstruction (57.38\% vs.\ 62.19\% WER) and achieves the lowest overall character error rate (41.88\%) among the reconstruction systems compared on Mandarin CDSD.

**Key findings**

- **Finding**: GRPO 阶段每条话语采样 K=4 个候选（温度 0.8、top-p 0.95、top-k 25），用冻结 ASR 转写与参考文本的误差作奖励，组内归一化后只更新 AR 生成器的可训练参数。
- **Inference**: 教师强制优化的是 token 似然而非自由生成的可懂度，因此序列级 ASR 奖励补的是一条必需的训练信号，而不是锦上添花。
- **Recommendation**: 重建类任务可直接复用「冻结 ASR + 组内相对优势」配方，只训生成侧参数并冻结前端与波形合成，以免破坏预训练先验。

**Key figures**

*Framework - Overview of CP-DSR. An SSL encoder extracts frame features H. The greedy CTC path ˆπ guides compression by mean pooling within each non-blank run into continuous content Z, which a speech ad*

![Beyond Hard Transcripts: A Continuous Interface to Pre-trained TTS for Dysarthric Speech Reconstruction - framework](res/2612.12745_framework.png)

*Result - Three-stage training of CP-DSR. Stage 1 adapts the SSL encoder and frontend CTC head. Stage 2 trains the speech adaptor, auxiliary CTC head, and selected generator parameters using speech-to*

![Beyond Hard Transcripts: A Continuous Interface to Pre-trained TTS for Dysarthric Speech Reconstruction - result](res/2612.12745_result.png)

**Why this ranks #5**: 论文称是首次把 GRPO 用于构音障碍语音重建：每句采 4 个候选、用冻结 ASR 的转写误差作奖励做组内归一化，CosyVoice2 版本在 TORGO 上把词错误率从最强基线 40.51% 压到 30.43%，并在 UASpeech 孤立词上以 57.38% 超过已发表的 62.19%。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- duplex_speech axis final count: 5
- Wild-cards in this axis: 0
- Figure assets: 2026-12-09/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-09_duplex_speech_entry.md`.
