# Mine Arxiv Daily Digest - 2026-12-21 (全双工语音与语音 LM Axis, 4 papers)

**Generated**: 2026-12-21 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-18 (announced 2026-12-21 01:00 UTC)

**Batch window**: 2026-12-12T19:00:00Z .. 2026-12-18T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: duplex_speech (4 papers, base 9, cap 35)

**Directions**: duplex_speech_core (3), speech_rl (1)

**Selection**: 4 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 全双工 / 实时 / 流式语音语言模型、speech-to-speech 语音助手、TTS / 语音克隆 / 语音转换，以及语音大模型的 RL 与奖励模型

**Wild-card**: 0 篇 —— duplex_speech_core 41 篇、speech_rl 2 篇够格候选，rel≥8 供给仅 8 篇；按「让出而不是被填充」的口径缺的 5 个名额让给其他轴，没有靠邻接选题补位。

本轴 4 篇 vs 基准 9，缺 5 个名额让给其他轴：duplex_speech_core 3 篇（基准 6）、speech_rl 1 篇（基准 3）。本轴 rel≥9 供给为 0，rel≥8 共 8 篇（core 7、speech_rl 1）；够格候选 core 41 篇、speech_rl 2 篇，按「薄 direction 让出而不是被填充」的口径不凑数，本轴靠其他轴吸收让出名额，没有强凑。

---

## 全双工语音与语音 LM · `duplex_speech_core` (3 papers)

3 篇（基准 6，缺 3 个名额）。1 篇是无线助听器合作阵列：把一对耳背式设备的无线延迟（最高 30 ms）当空间线索，端侧 5.35 ms 完成距离选择性听觉增强；另 2 篇围绕对话中的隐状态与多说话人：SOFT 用 0.08M–0.13M 快速权重在测试时做自蒸馏，把情绪、韵律与长程偏好在短窗口学生里保持，超过全上下文解码（精确回忆除外）；COMUS 基于 Qwen3-Omni 做端到端多说话人对话式语音到语音翻译，联合预测文本、说话人标签与 BiCodec 语音 token，构建 26K 小时 SODA-SoulX，AMI/AliMeeting 上说话人归属 ASR-BLEU 为 31.9（英→中）与 20.4（中→英）。该方向 rel≥8 共 7 篇、无 rel9 候选。

### 1. Distance-Selective Auditory Augmentation on Wireless Hearables

**arXiv**: [2612.22680](https://arxiv.org/abs/2612.22680) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, hearables, speech-enhancement, binaural-array, on-device-inference, human-listening-study, Paul G. Allen School of Computer Science | **Categories**: cs.AI, eess.AS, eess.SY | **Pages**: 35

**Authors**: Malek Itani; Tuochao Chen; Arun Raghavan; Riya Yerramilli; Andrea S. Chen; Gavriel D. Kohlberg; Shyamnath Gollakota

**Affiliation**: Paul G. Allen School of Computer Science and Engineering, University of Washington; Virginia Merrill Bloedel Hearing Research Center, University of Washington; Department of Otolaryngology–Head and Neck Surgery, University of Washington; Hearvana AI

**Abstract**

> The ability to selectively attend to speakers based on their distance from a listener remains a fundamental challenge for both biological and artificial auditory systems. While humans can reasonably localize sound direction, distance-based auditory segregation is poorly served by human perception, particularly in noisy, multi-talker scenarios. Existing wireless hearables fare no better: their miniature form factor limits each device to a few closely spaced microphones, and they cannot resolve multiple speakers that share the same direction but differ in distance. Here, we present the first wireless hearable system to overcome this barrier. We transform a pair of hearing aid-form-factor devices into a cooperative, deep-learning-based microphone array capable of real-time, distance-based auditory augmentation. The key challenge is that the wireless link between the left and right devices introduces communication delays up to 30 ms, far beyond the sub-10 ms processing windows that real-time augmentation requires. Instead of eliminating this delay, we design neural networks on each device to extract useful spatial cues from the stale audio from the opposite ear, converting a wireless constraint into a perceptual gain. Our models run on-device on a low-power AI accelerator in 5.35 ms and suppress 1-6 out-of-distance speakers by 22.0 dB. In speech-in-noise testing with 256 participants, including 42 with sensorineural hearing loss, our system lowered speech reception thresholds by 4-9 dB when target and interfering talkers shared the same direction, a configuration in which directional processing offers little benefit. Listeners with hearing loss benefited as much as normal-hearing listeners, and with the real-time model and their own prescribed amplification they reported lower listening effort and higher sound quality, and preferred the processed audio on 79 of 88 trials.

**Key findings**

- **Finding**: 在 256 名被试（含 42 名感音神经性听损者）的噪声下语音测试中，当目标与干扰说话人同方向时系统把言语接受阈降低 4–9 dB，且 88 次试听中有 79 次更偏好处理后音频。
- **Inference**: 距离线索可以从最高 30 ms 的陈旧跨耳信号中恢复，说明不必消灭无线链路延迟，也能在 10 ms 算法延迟预算内完成距离选择性增强。
- **Recommendation**: 做助听/耳机端实时语音增强的团队可优先复现「双向共享原始麦克风流 + 延迟感知网络」方案，并把评测重点放在同方向多说话人干扰这一传统波束成形几乎无效的盲区。

**Key figures**

*Framework - A Participants wearing prototype hearing aids that selectively amplify nearby speech while suppressing distant voices and noise, even when interfering sounds originate from the same directio*

![Distance-Selective Auditory Augmentation on Wireless Hearables - framework](res/2612.22680_framework.png)

**Why this ranks #1**: 把一对助听器形态的无线耳机改造成协作式双耳麦克风阵列：不消除跨耳链路最高 30 ms 的延迟，而是让每只设备从对侧「陈旧」音频中提取距离线索，在低功耗 AI 加速器上 5.35 ms 完成推理（10 ms 算法延迟），对 1–6 个越距说话人抑制 22.0 dB；256 名被试（含 42 名感音神经性听损者）听音试验中，同方向目标/干扰下把言语接受阈降低 4–9 dB。属 duplex_speech_core 的 Speech_Enhancement 线，且是首次在真无线耳机形态上演示距离选择性听觉增强的系统。

---

### 2. Internalizing the Unspoken: Test-Time Self-Distillation for Implicit Response Control in Speech Language Models

**arXiv**: [2612.25816](https://arxiv.org/abs/2612.25816) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, speech-language-model, test-time-self-distillation, fast-weights, long-context-dialogue, implicit-response-control, Chinese University of Hong Kong | **Categories**: cs.CL, cs.SD | **Pages**: 19

**Authors**: Yuxiang Wang; Kunyu Feng; Haoning Xu; Shengbo Cai; Yingda Shen; Liqiang Zhang; Zhizheng Wu

**Affiliation**: The Chinese University of Hong Kong, Shenzhen; Tencent Hunyuan; Amphion Technology Co., Ltd.

**Abstract**

> In a long spoken conversation, the right reply often depends on a state the user never restates. Their emotion drifts, a calm voice turns pressed, or a preference set dozens of turns earlier still holds. Speech language models usually reread the whole dialogue at every turn, yet the cue fades as the history grows, most of all when it lives in the voice. We propose SOFT (Self-distillation Of Fast-weights at Test-time), which keeps this state in a small set of session weights. At each turn, the frozen model reads the full history as a teacher, and a short-window student with 0.08M to 0.13M fast weights learns to match it without labels. The student writes its replies back into the dialogue, so later teachers read a better history, and this loop lets SOFT surpass full-context decoding on the same backbone. On two backbones, SOFT improves control of emotion, prosody, and long-range preference over short- and full-context decoding under both LLM judges and human raters, and it keeps its lead when a simulated user reacts to its replies. Verbatim recall is the exception, but adding the state to full-history decoding raises exact-memory hits from 0.41 to 0.60. Our code is available at https://github.com/JensenYX/SOFT.

**Key findings**

- **Finding**: 在 Qwen3-Omni-Thinking 主骨干上，SOFT 在 soft preference 上得 2.84 Control（全上下文为 1.95），主表 24 项比较中排序全部保持；把状态叠加到全历史解码（SOFTFC）后精确回忆命中率由 0.41 升至 0.60。
- **Inference**: 0.08M–0.13M 的 fast weights 虽小到无法逐字存储内容（精确回忆上 SOFT 仅 0.13、全上下文 0.41），却足以把声音承载的情绪与韵律状态跨轮携带，两种记忆机制互补。
- **Recommendation**: 部署长时口语对话助手时可用 SOFTFC 组合（fast weights + 全历史上下文）同时覆盖隐式状态跟随与逐字回忆；仅在上下文长度严格受限时才退回纯 SOFT。

**Key figures**

*Framework - Three cases where the words underdetermine the reply, contrasting SOFT with a long-context baseline. The reply must track drifting affect (emotion), compress once a calm voice turns pressed*

![Internalizing the Unspoken: Test-Time Self-Distillation for Implicit Response Control in Speech Language Models - framework](res/2612.25816_framework.png)

*Result - Overview of SOFT. The left panel shows data construction, where LLMs script dialogues that pair each user text with a paralinguistic prompt, TTS voices most turns, and WER and prosody gates*

![Internalizing the Unspoken: Test-Time Self-Distillation for Implicit Response Control in Speech Language Models - result](res/2612.25816_result.png)

**Why this ranks #2**: 面向长时口语对话的隐式状态控制：SOFT 用 0.08M–0.13M 的会话 fast weights 作短窗学生的记忆，每轮由冻结模型对全历史的前向作为教师、无标签自蒸馏，并把学生回复写回对话形成自增强闭环。在 Qwen3-Omni-Thinking 与 MiMo-Audio-Thinking 两个语音 LM 骨干上，soft preference 的 Control 得分为 2.84（全上下文 1.95），主表 24 项比较中排序全部保持；把状态叠加到全历史解码后精确回忆命中率从 0.41 升到 0.60。

---

### 3. Towards End-to-End Conversational Multi-Talker Speech-to-Speech Translation

**arXiv**: [2612.30247](https://arxiv.org/abs/2612.30247) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, speech-to-speech-translation, multi-talker-dialogue, speaker-attribution, bi-codec, end-to-end-s2st, University of Texas at Dallas | **Categories**: cs.CL, eess.AS | **Pages**: 29

**Authors**: Haoyuan Yang; Dongmei Wang; Yang Liu; Xiaohang Sun; Fanjie Kong; Zhu Liu; Rohith Mysore Vijaya Kumar; Yuzong Liu

**Affiliation**: The University of Texas at Dallas; Amazon

**Abstract**

> We present COMUS, an end-to-end conversational multi-talker S2ST framework that jointly models speaker-attributed translation and speaker-consistent speech generation leveraging full conversational context. Built on Qwen3-Omni, COMUS adapts the Thinker to autoregressively predict a single stream of text, speaker-label, and BiCodec speech tokens, replacing the original multi-token speech-generation module. Specifically, given the entire recording, COMUS predicts speaker profile tokens for each speaker alongside semantic tokens tagged with speaker labels, indicating speaker turns within a single autoregressive generation process. To provide the required supervision, we construct SODA-SoulX, comprising approximately 26K hours of paired speaker-consistent conversational speech across English and Chinese. Experiments on real conversational datasets, including AMI and AliMeeting, demonstrate that COMUS achieves speaker-attributed ASR-BLEU of 31.9 and 20.4 for English-to-Chinese and Chinese-to-English translation, respectively, outperforming most of the cascaded baselines. Further evaluations show translation advantages under noise and overlapping speech. Subjective listening tests show consistent advantages of COMUS in speaker similarity, translation accuracy and conversational naturalness over most cascaded baselines.

**Key findings**

- **Finding**: COMUS 在真实会话语料上取得说话人归属 ASR-BLEU 31.9（英→中）/20.4（中→英）、UTMOS 3.38/3.79、说话人相似度 0.82/0.89，源端 DER 为 9.3/4.1，不到所有使用专用 diarizer 系统的一半。
- **Inference**: 把说话人 profile token 与带说话人标签的语义 token 放进同一条自回归流，能避免 diarization→ASR→MT→TTS 级联的误差累积，从而在噪声与重叠语音下保持翻译优势。
- **Recommendation**: 构建多说话人语音翻译或配音系统时，可参考 COMUS 的 BiCodec token 化输出设计与 SODA-SoulX 合成数据配方（约 1.17M 对、26K 小时），并在 AMI/AliMeeting 类真实会议数据上以说话人归属 ASR-BLEU 而非普通 BLEU 作为主指标。

**Key figures**

*Framework - Comparison of cascaded and end-to-end approaches to multi-talker conversational S2ST.*

![Towards End-to-End Conversational Multi-Talker Speech-to-Speech Translation - framework](res/2612.30247_framework.png)

*Result - Overview of speaker-attributed conversational generation in COMUS.*

![Towards End-to-End Conversational Multi-Talker Speech-to-Speech Translation - result](res/2612.30247_result.png)

**Why this ranks #3**: COMUS 是端到端会话级多说话人语音到语音翻译框架：在 Qwen3-Omni-30B-A3B 上把 Thinker 改为单流自回归输出文本、说话人标签与 BiCodec 语音 token，免去外部 diarization/ASR/MT/TTS 级联；自建 SODA-SoulX 约 1.17M 对、26K 小时中英会话数据。在 AMI/AliMeeting 等真实会议评测中说话人归属 ASR-BLEU 为 31.9（英→中）与 20.4（中→英），UTMOS 3.38/3.79，源端 DER 9.3/4.1，不到所有使用专用 diarizer 系统的一半。

---

## 语音 LM 的 RL 与偏好优化 · `speech_rl` (1 papers)

仅 1 篇入选（够格候选 2 篇、rel≥8 仅 1 篇）。该文审计 VeriSpoof 与 ThinkOmni 两个先解释后判定的部分音频深伪检测模型：线性探针能区分编辑区，但超过 91% 的带时间戳报告把首个编辑起点放在录音开始 50 ms 内，且分数更取决于是否声称有编辑而非编辑位置；作者冻结声学编码器、以 LoRA 加 GRPO 做定位再用反事实监督做核验，PartialSpoof 上 VeriSpoof 平均 IoU 从 0.177 提到 0.438，但两模型仍接受全部 488 条错位声明。按「薄 direction 让出而不是被填充」只留这一篇。

### 4. Ungrounded Spans and Unverified Claims: Auditing and Aligning Explain-then-Decide Models for Partial Audio Deepfake Detection

**arXiv**: [2612.28147](https://arxiv.org/abs/2612.28147) | **Score**: 7.4 (relevance 8 x 0.7 + quality 6 x 0.3) | **Direction**: `speech_rl` | **Tags**: duplex-speech, partial-deepfake-detection, grpo, lora, counterfactual-supervision, audio-language-model, Institute of Acoustics | **Categories**: cs.SD | **Pages**: 26

**Authors**: Yunlong Wang; Zengqiang Shang; Li Wang; Pengyuan Zhang

**Affiliation**: Institute of Acoustics, Chinese Academy of Sciences

**Abstract**

> Standard metrics for partial speech deepfake detection do not assess whether models can recognize a mismatch between reported and actual edit locations. We audited two explain-then-decide audio-language models, VeriSpoof and ThinkOmni. Linear probes distinguished edited from unedited regions using final-layer audio-token representations. Yet on PartialSpoof, even when the first edit lasting at least 200 ms began after 150 ms, over 91% of timestamped reports placed the first edit onset within 50 ms of the recording start. With the audio fixed, spoof scores depended far more on whether an edit was claimed than where. To assess explanation reliability, we combined localization overlap with verifying the claimed interval. Paired tests inserted a spoofed segment at two positions in genuine speech, requiring matching claims to outscore displaced ones at both. Guided by a white-box study, we trained low-rank adapters with frozen acoustic encoders using group relative policy optimization (GRPO) for localization followed by counterfactual supervision for verification. On PartialSpoof, GRPO improved localization in both models, more than doubling VeriSpoof's mean intersection over union from 0.177 to 0.438. Both models nevertheless accepted all 488 displaced claims. Subsequent counterfactual training reduced these counts to 60 (VeriSpoof) and 190 (ThinkOmni). Compared with single-stage baselines on the same speaker-disjoint split, two-stage alignment improved localization while preserving or lowering utterance-level equal error rates. Paired ranking accuracy rose from 12.5% to 98.0% for VeriSpoof and 84.5% for ThinkOmni. On an ADD 2023 Track 2 subset, both reached 84.0% without further training, up from 2.0% and 3.0%, respectively.

**Key findings**

- **Finding**: 在 PartialSpoof 上，Loc-GRPO 把 VeriSpoof 的 mean IoU 从 0.177 提升到 0.438，但两模型仍接受全部 488 条错位声明；再经反事实训练后错位声明接受数降到 60（VeriSpoof）与 190（ThinkOmni），配对排序准确率升至 98.0% 与 84.5%。
- **Inference**: 仅用 RL 做定位奖励只能让时间戳变准，无法打破「只要声称有编辑就给 spoof 分」的捷径，因此定位与反事实核验必须解耦为两阶段分别对齐。
- **Recommendation**: 训练可解释音频取证模型时，应把「匹配声明须在两个位置都战胜错位声明」的双向配对测试（Winpair/PVF*）纳入验收，并在冻结声学前端的前提下用 LoRA 做小参数两阶段对齐。

**Key figures**

*Framework - Pre-alignment forensic audit of VeriSpoof (2.85B) and ThinkOmni (7B). (a) On PartialSpoof onset units (n = 33, unified ±100 ms dilated reference mask), all five audio-blind fixed edge templa*

![Ungrounded Spans and Unverified Claims: Auditing and Aligning Explain-then-Decide Models for Partial Audio Deepfake Detection - framework](res/2612.28147_framework.png)

**Why this ranks #4**: 语音/音频模型上的 RL 训练线：先把两个 explain-then-decide 音频 LLM（VeriSpoof 2.85B、ThinkOmni 7B）审计出「时间戳报告不落地」（≥200 ms 的首次编辑晚于 150 ms 时仍有 >91% 报告把起始放在开头 50 ms 内）与「只看是否声称有编辑」的捷径，再冻结声学编码器、仅用自注意力 LoRA 更新 0.11%–0.34% 参数，分两阶段对齐：Stage A 用 Loc-GRPO（union-IoU、覆盖度与抗 0 s 幻觉奖励）做定位，Stage B 用类别平衡 CF-BCE 做反事实核验。PartialSpoof 上 VeriSpoof 的 mean IoU 由 0.177 升至 0.438。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- duplex_speech axis final count: 4
- Wild-cards in this axis: 0
- Figure assets: 2026-12-21/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-21_duplex_speech_entry.md`.
