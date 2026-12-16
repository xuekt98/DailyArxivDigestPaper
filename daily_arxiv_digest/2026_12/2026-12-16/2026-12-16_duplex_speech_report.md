# Mine Arxiv Daily Digest - 2026-12-16 (全双工语音与语音 LM Axis, 3 papers)

**Generated**: 2026-12-16 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-15 (announced 2026-12-16 01:00 UTC)

**Batch window**: 2026-12-09T19:00:00Z .. 2026-12-15T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: duplex_speech (3 papers, base 9, cap 35)

**Directions**: duplex_speech_core (2), speech_rl (1)

**Selection**: 3 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 全双工 / 实时 / 流式语音语言模型、speech-to-speech 语音助手、TTS / 语音克隆 / 语音转换，以及语音大模型的 RL 与奖励模型

**Wild-card**: 0 篇 —— duplex_speech_core 35 篇、speech_rl 1 篇够格候选，rel≥8 供给仅 3 篇；按「让出而不是被填充」的口径缺的 6 个名额让给其他轴，没有靠邻接选题补位。

本轴 3 篇 vs 基准 9，缺 6 个名额让给 rl 与 world_embodied：duplex_speech_core 2 篇（基准 6）、speech_rl 1 篇（基准 3）；本轴 rel≥8 供给很薄（core 2 篇、speech_rl 1 篇、没有 rel≥9），按「薄 direction 让出而不是被填充」的口径不凑数，缺的 6 个名额由其他轴吸收。本轴是本轮最薄的一个轴，两个 direction 合计 rel≥8 只有 3 篇。

---

## 全双工语音与语音 LM · `duplex_speech_core` (2 papers)

2 篇（rel≥8 供给本来就薄）。Small Enough for One Core 训出 4.6M 参数 8 语言流式 TTS，单核运行、平均 WER 2.4% 低于 Piper 0.9 分，流式与整句音频差 −59 dB，另给 5.0M 声音克隆变体；Bridge-Duplex 用桥接注意力连接语义流与生成流，配对话 next-latent 预测与选择性桥接注意力，提升全双工语音到语音多轮对话质量与推理效率。

### 1. Small Enough for One Core: Multilingual Streaming TTS with 4.6M Parameters

**arXiv**: [2612.24460](https://arxiv.org/abs/2612.24460) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, streaming-tts, multilingual-tts, lightweight-model, source-filter-vocoder, voice-cloning, University of Belgrade | **Categories**: cs.CL, cs.LG, cs.SD, eess.AS | **Pages**: 45

**Authors**: Andrija Petrović; Boris Delibašić; Miloš Milićević; Vasilije Todorović

**Affiliation**: University of Belgrade, Faculty of Organizational Sciences; University of Belgrade, Faculty of Mathematics; Factory Group

**Abstract**

> Speech synthesisers that cover many languages and clone voices have hundreds of millions of parameters and need a graphics card; those of a few million run on a processor but serve one language each. We build one model of 4.6 million parameters that speaks eight languages as text arrives, on one processor core. First, voice and language enter the network as separate lookup tables, so that a voice recorded in one language reads the other seven with no speaker recorded in two. Second, attention and convolutions see only chunks of words and the past, so that streamed and whole-utterance audio match to 59 dB below the signal, at a cost of 0.19 in predicted naturalness and none in word error. Third, losses that match the temporal spread of pitch and spectral envelope to recordings reduce over-smoothing that made low voices robotic and that word error missed. On 123 hours of public recordings the model reaches a mean word error rate of 2.4%, 0.9 points below Piper and 6.7 below MMS-TTS (4.4 without Arabic), at 16-69 times real time on one core and 13-80 ms of computation to first audio. A 5.0-million-parameter variant clones unseen voices with lower word error than XTTS-v2 and OmniVoice but lower speaker similarity; with two speaker networks as judges in training, a cloned voice is as similar to its speaker in other languages as in English. Code and model are released.

**Key findings**

- **Finding**: 4.6M 参数模型在 8 种语言上平均 WER 2.4%，比 Piper 低 0.9 个百分点、比 MMS-TTS 低 6.7 个百分点（去掉阿拉伯语为 4.4 个百分点），单核 16–69 倍实时、首音计算 13–32 ms（阿拉伯语约 80 ms），单卡 3.4 小时一次训练即可复现结果。
- **Inference**: 声音表与语言表分离的查表条件化让 88 个声音都能读 8 种语言，跨语言仅增加 0.4 个百分点 WER 且与录音时长无关，说明极小参数预算下多语言与多说话人能力来自条件解耦而非容量堆叠。
- **Recommendation**: 端侧或单核服务多语言 TTS 时可直接参考其随机分块因果注意力 + 无神经上采样源-滤波器声码器配方，并加入音高/倒谱包络时间展宽损失来修复低声部过平滑机械感，同时同时报告 WER、说话人相似度与自然度三类指标。

**Key figures**

*Framework - Speed and computation time to the first audio of our two models and of the systems we compare with (parameters in brackets). For the cloning model and for the other systems, which need the w*

![Small Enough for One Core: Multilingual Streaming TTS with 4.6M Parameters - framework](res/2612.24460_framework.png)

*Result - The model (4.6 M parameters). Blue: phoneme rate. Orange: frame rate. Green: the vocoder, which has no neural upsampling network: the network predicts two cepstral envelopes per frame, and a*

![Small Enough for One Core: Multilingual Streaming TTS with 4.6M Parameters - result](res/2612.24460_result.png)

**Why this ranks #1**: 4.6M 参数单核多语言流式 TTS：8 种语言、88 个声音、123 小时公开语料，平均 WER 2.4%（比 Piper 低 0.9 个百分点、比 MMS-TTS 低 6.7 个百分点），单核 16–69 倍实时、首音计算 13–32 ms（阿拉伯语约 80 ms），流式与整句输出差异在 59 dB 以下，另有 5.0M 参数零样本克隆变体。

---

### 2. Bridge-Duplex: Bridging Semantic and Generative Streams for Full-Duplex Speech-to-Speech Dialogue

**arXiv**: [2612.23558](https://arxiv.org/abs/2612.23558) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, full-duplex, speech-to-speech, dual-stream, semantic-memory, sparse-attention, Korea University | **Categories**: cs.CL, cs.SD | **Pages**: 26

**Authors**: Deok-Hyeon Cho; Hyung-Seok Oh; Jun-Hak Yun; Seung-Bin Kim; Max Morrison; Seong-Whan Lee

**Affiliation**: Korea University; Murf AI

**Abstract**

> Full-duplex speech-to-speech (S2S) dialogue requires dialogue-level semantic processing to remain coordinated with continuous frame-wise generation as conversational evidence evolves. Existing systems increasingly make semantic computation explicit, but how semantic state should persist, inform ongoing generation, and be updated throughout dialogue remains underexplored. We propose Bridge-Duplex, a persistent semantic-generative dual-stream framework for full-duplex S2S dialogue. Bridge attention connects the two streams on a shared causal timeline, exposing persistent semantic memory to ongoing generation. Dialogue next-latent prediction further regularizes semantic state evolution by predicting each subsequent semantic state from the current user-system state pair and next-token evidence during training. Bridge-Duplex improves multi-turn dialogue quality and context consistency over the underlying full-duplex models. Selective bridge attention preserves most of the multi-turn semantic performance of dense bridge attention while improving inference efficiency through selective semantic memory access. Audio samples are available at https://anonymous77077.github.io/Bridge-Duplex_Demo/

**Key findings**

- **Finding**: 在 F-Actor 骨干上，Selective Bridge-Duplex 将 MTR-DB 的 DQ/CC 从 2.73/3.90 提升到 3.03/4.09、Behavior-SD 从 3.51/4.13 提升到 3.68/4.31，同时把端到端 RTF 从 1.0055 降至 0.8287；Moshi 骨干上也从 1.99/2.64 提升到 3.01/4.34。
- **Inference**: 层间 K/V 可移除分析显示生成流对历史冗余容忍度高、语义流依赖更宽的历史上下文，因此用查询相关的语义块检索替代稠密桥接，能在保留多轮语义收益的同时降低解码开销。
- **Recommendation**: 做全双工语音对话时可把角色分离的持久文本流作为语义记忆接入生成流，配合 Top-k 语义块检索与配对的 Dialogue NextLat 训练；但注意到其对轮流、打断、backchannel 等交互指标相对骨干是有升有降，需单独评测交互行为。

**Key figures**

*Framework - Conceptual comparison of semantic processing approaches for full-duplex S2S dialogue.*

![Bridge-Duplex: Bridging Semantic and Generative Streams for Full-Duplex Speech-to-Speech Dialogue - framework](res/2612.23558_framework.png)

*Result - Layer-wise loss-constrained K/V removability. Error bars denote conversation-level 95% bootstrap confi- dence intervals.*

![Bridge-Duplex: Bridging Semantic and Generative Streams for Full-Duplex Speech-to-Speech Dialogue - result](res/2612.23558_result.png)

**Why this ranks #2**: 面向全双工 S2S 对话的持续语义-生成双流框架：在共享因果时间线上用 bridge attention 把角色分离的对话文本记忆暴露给逐帧生成流，选择性 Top-k 语义块检索保留几乎全部多轮语义收益并把端到端 RTF 从 1.0055 降到 0.8287（约 18%），并以 Dialogue NextLat 正则化语义状态演化。

---

## 语音 LM 的 RL 与偏好优化 · `speech_rl` (1 papers)

本轮仅 1 篇够格（rel≥8 供给 1 篇）：Hojo-TTS-Light V2 是轻量流式零样本 TTS（ARDM 框架），SFT 后用 Stop-Aware RL 后训练，Seed-ZH CER 1.19%、RTX4090 上 RTF 0.032。该方向当天够格候选仅 1 篇，语音与音频模型上的强化学习供给持续偏薄；Hojo-TTS-Light V2 以轻量流式与 Stop-Aware 后训练为代表，属于典型的语音模型 RL 后训练工作。按「薄 direction 让出而不是被填充」的口径不凑数，缺的 2 个名额留在本轴之外。

### 3. Hojo-TTS-Light V2 Technical Report

**arXiv**: [2612.20795](https://arxiv.org/abs/2612.20795) | **Score**: 7.4 (relevance 8 x 0.7 + quality 6 x 0.3) | **Direction**: `speech_rl` | **Tags**: duplex-speech, streaming-tts, zero-shot-tts, rl-post-training, autoregressive-diffusion, few-step-distillation, Hojo AI | **Categories**: eess.AS | **Pages**: 14

**Authors**: Feipeng Wang; Wanli Sun; Mingjie Jin; Haihai Ren; Guohui Cui; Dan Su

**Affiliation**: Hojo AI

**Abstract**

> We present Hojo-TTS-Light V2, a lightweight streaming zero-shot text-to-speech (TTS) model based on the autoregressive diffusion model (ARDM) framework. Unlike conventional TTS systems that rely on discrete speech tokens, Hojo-TTS-Light V2 directly employs frame-level continuous VAE features as the modeling units of the autoregressive backbone, avoiding discrete quantization and retaining rich acoustic information for high-fidelity speech generation. To further enhance the reconstruction of fine-grained acoustic details, a diffusion-based generative head models the continuous speech latents conditioned on the autoregressive representations. To improve generation stability in this compact autoregressive architecture, we introduce Stop-Aware Reinforcement Learning (RL) as a post-training strategy following supervised fine-tuning. This further improves synthesis quality and mitigates generation instability, particularly in challenging synthesis scenarios. Extensive evaluations show that Hojo-TTS-Light V2 achieves a new performance level among models of approximately 100M parameters, attaining 1.19% CER on Seed-ZH and 1.85% WER on Seed-EN. It also achieves strong speaker similarity, with performance remaining competitive against substantially larger models without parameter-count constraints. Furthermore, we apply few-step distillation with classifier-free guidance (CFG) to substantially reduce the diffusion sampling cost, enabling synthesis with as few as 1~4 function evaluations while largely preserving intelligibility and speaker similarity. These results highlight the potential of Hojo-TTS-Light V2 for efficient on-device deployment. On an NVIDIA GeForce RTX 4090 GPU, the distilled model achieves a mean first-audio latency of 11.9 ms and a real-time factor (RTF) of 0.032, while on an Intel Xeon CPU, it achieves 105.1 ms mean first-audio latency and an RTF of 0.71.

**Key findings**

- **Finding**: 加入 Stop-aware RL 后，Seed-EN WER 从 SFT 的 2.25% 降到 1.85%、Seed-ZH CER 从 1.65% 降到 1.19%，LS-PC A-WER 从 2.32% 降到 1.99%，三套测试集的说话人相似度同步提升（Seed-EN 0.684→0.711、Seed-ZH 0.736→0.754）。
- **Inference**: 该 RL 奖励组合了转录长度奖励、波形时长奖励与帧级停止头监督，约束的是自回归 LM-DiT 的终止与尾部插入行为而非纯音质，因此在 157M 参数的小模型上最明显的收益集中在稳定性相关指标。
- **Recommendation**: 复现轻量 AR+扩散头 TTS 时建议在 SFT 后串联 Stop-Aware RL 与 CFG 引导少步蒸馏（NFE 从 10 降到 1–4）：1 步学生仍保持 Seed-EN WER 1.86%、Seed-ZH CER 1.13%，RTX 4090 上首音延迟 11.9 ms、RTF 0.032，便于端侧部署评测。

**Key figures**

*Framework - The overview of Hojo-TTS-Light V2*

![Hojo-TTS-Light V2 Technical Report - framework](res/2612.20795_framework.png)

**Why this ranks #3**: 轻量流式零样本 TTS，在 SFT 之后引入 Stop-Aware RL 后训练：采用 GROW 框架结合 ASR 尾部插入、漏读与波形时长惩罚奖励以及帧级停止头监督，抑制自回归 LM-DiT 的尾部插入与延迟终止；最终 Seed-ZH CER 1.19%、Seed-EN WER 1.85%，LM 86.5M + DiT 70.5M 参数。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- duplex_speech axis final count: 3
- Wild-cards in this axis: 0
- Figure assets: 2026-12-16/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-16_duplex_speech_entry.md`.
