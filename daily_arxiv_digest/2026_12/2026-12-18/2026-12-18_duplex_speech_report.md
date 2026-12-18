# Mine Arxiv Daily Digest - 2026-12-18 (全双工语音与语音 LM Axis, 4 papers)

**Generated**: 2026-12-18 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-17 (announced 2026-12-18 01:00 UTC)

**Batch window**: 2026-12-11T19:00:00Z .. 2026-12-17T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: duplex_speech (4 papers, base 9, cap 35)

**Directions**: duplex_speech_core (3), speech_rl (1)

**Selection**: 4 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 全双工 / 实时 / 流式语音语言模型、speech-to-speech 语音助手、TTS / 语音克隆 / 语音转换，以及语音大模型的 RL 与奖励模型

**Wild-card**: 0 篇 —— duplex_speech_core 41 篇、speech_rl 4 篇够格候选，rel≥8 供给仅 5 篇；按「让出而不是被填充」的口径缺的 5 个名额让给其他轴，没有靠邻接选题补位。

本轴 4 篇 vs 基准 9，缺 5 个名额让给其他轴：duplex_speech_core 3 篇（基准 6）、speech_rl 1 篇（基准 3）；本轴 rel≥8 供给很薄（core 5 篇、speech_rl 1 篇），按「薄 direction 让出而不是被填充」的口径不凑数，缺的 5 个名额由其他轴吸收。

---

## 全双工语音与语音 LM · `duplex_speech_core` (3 papers)

3 篇覆盖多方可视化轮次系统与流式语音。RealTimeTurn 每 100 ms 预测 2 秒内发言活动（AMI AUPRC 0.823、AliMeeting 0.855），在 44 场留出会议中选择 WAIT/BACKCHANNEL/SPEAK，插话与误启动分别降 71%/76%；Irodori-TTS v5 用 flow matching 扩散 Transformer 生成音频 VAE 连续 latent，支持 120 秒零样本克隆，读法基准 95.1%，训练数据约 123,000 小时；DuplexKV 分析全双工 KV 缓存并提 L0-Gate 与 JET，Full-Duplex-Bench 打断任务判审得分最高。

### 1. RealTimeTurn: An Inspectable Real-Time System for Multiparty Turn-Taking via Causal Floor Awareness and Action Selection

**arXiv**: [2612.23750](https://arxiv.org/abs/2612.23750) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, turn-taking, multiparty-dialogue, real-time-system, backchannel-prediction, causal-prediction, School of Information Technology | **Categories**: cs.CL | **Pages**: 9

**Authors**: Rutherford A. Patamia; Tianyuan Liu; Ye Zhu; Akan Cosgun; Wei Luo; Ming Liu

**Affiliation**: School of Information Technology, Deakin University; Frontier AI Limited; Arm

**Abstract**

> In multiparty conversations, a voice agent must determine whether to remain silent, acknowledge a speaker, or take the floor based on the audio context. Previous research has primarily focused on turn-taking predictions in two-party dialogues; however, accurate speech forecasts alone do not dictate appropriate agent actions. We introduce RealTimeTurn, an inspectable real-time system for causal multiparty floor awareness and action selection. Every 100 ms, a future-activity predictor estimates participants' speech activity up to 2 s ahead (AUPRC: 0.823 on AMI English and 0.855 on AliMeeting Mandarin), while an action policy selects WAIT, BACKCHANNEL (BC), or SPEAK for silent participants. Across 44 held-out meetings, a support-aligned policy (SA Policy) improves macro-F1 over a gradient-boosted policy (GB Policy) under plausibility-filtered evaluation (0.369 vs. 0.329; paired difference 0.040, 95% CI [0.018, 0.061]), reducing cut-ins and false starts by 71% and 76%, respectively. However, the legacy corpus-event evaluation reverses this ranking. A blind bilingual study of 120 clips found no reliable overall difference in perceived appropriateness (SA minus GB: -0.29, 95% CI [-0.80, 0.21]), motivating retention of the GB Policy for the demonstration. Through replay, live microphone, and hybrid modes, RealTimeTurn exposes predictions, uncertainty, actions, and latency, making the gap between predictive accuracy and action quality inspectable.

**Key findings**

- **Finding**: FA Predictor 的未来发言活动 AUPRC 在 AMI 上 0.823、在 AliMeeting 上 0.855，均高于最佳规则基线的 0.620 与 0.709。
- **Inference**: 因果多方未来活动预测明显强于手工规则，但预测精度不等于动作选择质量——换用 legacy corpus-event 评测时 SA 与 GB 的策略排名会反转。
- **Recommendation**: 多方语音 agent 应把预测头与动作策略分开评测，并同时用 plausibility-filtered 指标与盲评人评复核策略选择。

**Key figures**

*Framework - REALTIMETURN architecture: causal participant-level projections feed an action policy every 100 ms. SA adds targeted WAIT supervision; the live demo uses GB.*

![RealTimeTurn: An Inspectable Real-Time System for Multiparty Turn-Taking via Causal Floor Awareness and Action Selection - framework](res/2612.23750_framework.png)

*Result - GB Policy replay of the English DEV excerpt (AMI ES2003a). Four projection rows per lane (brighter = likelier), speech, uncertainty, and BC (circle) and SPEAK (triangle) selections; the righ*

![RealTimeTurn: An Inspectable Real-Time System for Multiparty Turn-Taking via Causal Floor Awareness and Action Selection - result](res/2612.23750_result.png)

**Why this ranks #1**: 面向多方对话的因果 floor 感知与动作选择系统：每 100 ms 预测参与者未来 2 s 的发言活动（AMI AUPRC 0.823、AliMeeting 0.855），并在 44 场留出会议上对比 SA 与 GB 两种策略（macro-F1 0.369 vs 0.329，减少 cut-in 71%、false start 76%）。

---

### 2. Irodori-TTS v5 Technical Report

**arXiv**: [2612.20156](https://arxiv.org/abs/2612.20156) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, japanese-tts, voice-cloning, flow-matching, voice-design, meanflow-distillation, Independent Researcher | **Categories**: cs.SD, eess.AS | **Pages**: 16

**Authors**: Chihiro Arata

**Affiliation**: Independent Researcher

**Abstract**

> We present Irodori-TTS v5, an open Japanese text-to-speech model. It is a diffusion transformer trained with flow matching that generates the continuous latents of an audio variational autoencoder (VAE). A single model supports zero-shot voice cloning from up to 120 seconds of reference audio, voice design from a free-form description of the speaker, style control from a description of the delivery, local control through tags written inside the text, and continuation of an existing recording. It is trained on about 123,000 hours of speech whose captions and tags were written by a fine-tuned audio language model. On the Joyo Kanji Yomi Benchmark: Parakeet Edition, Irodori-TTS v5 reaches a reading accuracy of 95.1% without reference audio, the highest among the open models we compare with. We also release a MeanFlow-distilled model that generates in four steps without classifier-free guidance and stays close to the 40-step model in reading accuracy and speaker similarity. Code and weights are available at https://github.com/Aratako/Irodori-TTS and https://huggingface.co/Aratako/Irodori-TTS-v5-Small.

**Key findings**

- **Finding**: 在 JKYB-Parakeet（13,536 句）上无参考音频读音准确率 95.09%±0.10，高于次优 Fish Audio Drama 3 的 92.88%。
- **Inference**: 不使用音素化器、直接用预训练语言模型建模文本，让模型自行消解日语汉字读音，且有无参考音频的准确率基本持平。
- **Recommendation**: 需要低延迟部署时可用 MeanFlow 4 步版（读数准确率 94.72% vs 40 步的 95.09%），但该蒸馏版不支持 voice design。

**Key figures**

*Framework - Architecture of Irodori-TTS v5. The conditions are encoded separately, and the diffusion transformer attends to all encoded conditions in every block. The Duration Predictor sets the number*

![Irodori-TTS v5 Technical Report - framework](res/2612.20156_framework.png)

**Why this ranks #2**: 开源日语 TTS：flow matching 扩散 Transformer 生成 32 维 audio-VAE 连续 latent（48 kHz），训练约 123,000 小时语音；Joyo Kanji Yomi 基准读音准确率 95.1% 为开源模型最高，并提供 4 步、无需 CFG 的 MeanFlow 蒸馏模型。

---

### 3. DuplexKV: Understanding and Learning KV Cache Eviction in Full-Duplex Speech Models

**arXiv**: [2612.29415](https://arxiv.org/abs/2612.29415) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, kv-cache-eviction, full-duplex, l0-gate, learned-eviction, speech-llm, KAIST AI | **Categories**: cs.CL, cs.LG, cs.SD | **Pages**: 37

**Authors**: Jungwon Choi; Saehoon Kim; Byungseok Roh; Juho Lee

**Affiliation**: KAIST AI; Kakao

**Abstract**

> Full-duplex spoken dialogue models listen and speak at once, and every audio frame of both speakers appends key-value states to the cache, so its memory grows with elapsed session time, even during silence, rather than only with the amount of speech exchanged. We first analyze what this cache holds on two full-duplex models, MiniCPM-o 4.5 and Raon-SpeechChat. The cost of losing a token depends not only on its recency and accumulated attention but also on its content and on whether the token belongs to the user or to the agent. Eviction under a budget can also leave the model taking the turn while the reply loses its content, a failure that the next-token loss tracks poorly because the loss scores a given reply token by token rather than the reply that the model generates under eviction. We propose DuplexKV, a lightweight $L_0$-Gate trained jointly with the backbone under a fixed cache budget with an $L_0$-regularized objective and combined with attention and recency at inference, together with Judged Eviction Tuning (JET), which tunes the gate on an LLM judge's verdicts about the replies the model generates. On the user interruption task of Full-Duplex-Bench, DuplexKV with JET attains the highest judge score among prior eviction policies on both backbones even at small budgets, responding to almost every interruption, and its advantage grows as conversations become longer.

**Key findings**

- **Finding**: 在 MiniCPM-o 4.5 上移除仅占会话 6.5% 的 turn-control token 会使 judge score 下降 4.03，降幅与移除全部用户音频相同。
- **Inference**: 全双工缓存中 token 的价值不由占比或新旧决定，轮次控制 token 异常关键，因此保留策略需结合内容与说话方而非只依赖注意力或新近度。
- **Recommendation**: 长会话全双工部署应采用有预算的学习式缓存（DuplexKV + JET）并优先保护 turn-control token；在 MiniCPM-o 4.5 上其相对基线的优势随录音历史变长由 0.01 扩大到 0.85。

**Key figures**

*Framework - Overview of DuplexKV and JET. At inference, each KV head keeps the M tokens with the highest rank-aggregated score of the gate, attention and recency. In JET the LLM judge labels only the to*

![DuplexKV: Understanding and Learning KV Cache Eviction in Full-Duplex Speech Models - framework](res/2612.29415_framework.png)

*Result - Effect of removing each token type from the Full KV cache on FDB v1.0 user interruption, with 95% paired intervals.*

![DuplexKV: Understanding and Learning KV Cache Eviction in Full-Duplex Speech Models - result](res/2612.29415_result.png)

**Why this ranks #3**: 针对全双工语音模型 KV 缓存随会话时长线性增长的问题，分析 MiniCPM-o 4.5 与 Raon-SpeechChat 的缓存组成，提出联合训练的轻量 L0-Gate + 推理期注意力/新近度排序 + LLM judge 调优 JET；FDB v1.0 打断任务 M=32 时 Raon-SpeechChat judge 分数由 3.53 提升到 3.90，两个骨干上均为最优。

---

## 语音 LM 的 RL 与偏好优化 · `speech_rl` (1 papers)

仅 1 篇入选（rel≥8 供给仅 1 篇）：Streaming Contextual Biasing 在小流式 speech LLM 上先做含大量干扰项的偏置 SFT，再做奖励正确实体、惩罚错误实体的 biasing-aware RL，1,000 条列表下 6 个公开测试集 WER 降 10%、非公开联系列表降 46%，4-bit 设备上 top-k 检索使单步解码快 1.9×。该方向够格候选仅 4 篇，按「薄 direction 让出而不是被填充」的口径只留这 1 篇。

### 4. Streaming Contextual Biasing for On-Device Speech LLMs

**arXiv**: [2612.27663](https://arxiv.org/abs/2612.27663) | **Score**: 7.4 (relevance 8 x 0.7 + quality 6 x 0.3) | **Direction**: `speech_rl` | **Tags**: duplex-speech, contextual-biasing, speech-llm, grpo, on-device-asr, streaming-asr, Meta Reality Labs | **Categories**: cs.CL, cs.SD | **Pages**: 25

**Authors**: Mohammad Sadegh Rasooli; Chao-Wei Huang; Suwon Shon

**Affiliation**: Meta Reality Labs

**Abstract**

> Prompt-based contextual biasing, which gives a speech large language model (speech LLM) a list of relevant names in its prompt, improves automatic speech recognition, but current models are too large and too slow with long lists for devices such as wearables. We bring prompt-based biasing to a small streaming speech LLM through two parallel efforts. For accuracy, biasing supervised fine-tuning (SFT) on lists that mix true entities with many distractors is followed by biasing-aware reinforcement learning (RL) that rewards the right list entries and penalizes wrong ones. For efficiency, batch-shared lists let training utterances share one list, masked list attention exposes the list to only a few decoder layers, and a train-free per-step top-k retrieval keeps only the best-matching entries visible at each step. With 1000-entry lists, the model reduces word error rate (WER) by 10% on six public test sets, with 69% fewer entity-word errors, and by 46% on non-public test sets with each user's contact list, all relative to non-biasing baselines. On device with 4-bit weights, top-k retrieval makes each decoding step 1.9x faster than attending to the whole list, and without a list, the model stays within 0.2 WER points of a model trained without lists.

**Key findings**

- **Finding**: 1000 条列表下 Biasing RL 把六个公开测试集平均 B-WER 从 17.83%（fixed-SI RL）降到 5.45%，WER 从 9.22% 降到 8.26%。
- **Inference**: GRPO 风格的组相对优势叠加「命中正确实体加分、命中干扰项扣分」的奖励，能显著提高实体召回（MLS 上 69%→95%），但会带来少量 false alarm。
- **Recommendation**: 设备端可只在 4/14 个解码层读列表并配合每步 top-32 检索，4-bit 权重下每步解码比读全列表快 1.9 倍，代价约为 1.4 个 B-WER 点。

**Key figures**

*Framework - Motivating example. The user says “Call Mikayla”. Without the contact list, a speech LLM writes a common spelling such as Michaela, Makayla or Mikaela, so the call cannot be matched to a con*

![Streaming Contextual Biasing for On-Device Speech LLMs - framework](res/2612.27663_framework.png)

*Result - Model overview. The entity list sits in the system prompt but is visible only to four decoder layers. At inference, top-k retrieval keeps only the k highest- scoring entries visible at each*

![Streaming Contextual Biasing for On-Device Speech LLMs - result](res/2612.27663_result.png)

**Why this ranks #4**: 把 prompt-based contextual biasing 带入 417M 的小型流式 speech LLM：先做偏置 SFT，再用 GRPO 风格 RL 奖励正确列表实体、惩罚错误实体；1000 条实体列表下六个公开测试集 WER 降 10%、实体词错误降 69%，非公开联系人列表测试集 WER 降 46%。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- duplex_speech axis final count: 4
- Wild-cards in this axis: 0
- Figure assets: 2026-12-18/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-18_duplex_speech_entry.md`.
