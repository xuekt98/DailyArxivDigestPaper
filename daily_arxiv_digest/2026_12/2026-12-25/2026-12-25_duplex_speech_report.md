# Mine Arxiv Daily Digest - 2026-12-25 (全双工语音与语音 LM Axis, 6 papers)

**Generated**: 2026-12-25 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-24 (announced 2026-12-24 01:00 UTC)

**Batch window**: 2026-12-19T19:00:00Z .. 2026-12-24T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: duplex_speech (6 papers, base 9, cap 35)

**Directions**: duplex_speech_core (5), speech_rl (1)

**Selection**: 6 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 全双工 / 实时 / 流式语音语言模型、speech-to-speech 语音助手、TTS / 语音克隆 / 语音转换，以及语音大模型的 RL 与奖励模型

**Wild-card**: 0 篇 —— duplex_speech_core 47 篇、speech_rl 3 篇够格候选，rel≥8 供给合计仅 6 篇（core 5、speech_rl 1）且全部入选；缺的 3 个席位不凑数，没有启用任何补位名额，缺额由其他轴吸收。

本轴 6 篇 vs 基准 9，缺 3 个名额：duplex_speech_core 5 篇（基准 6，缺 1）、speech_rl 1 篇（基准 3，缺 2）。本轴 rel≥9 共 0 篇；够格候选 50 篇（core 47、speech_rl 3），rel≥8 仅 6 篇（core 5、speech_rl 1）且全部入选。按「薄 direction 让出而不是被填充」的口径不凑数，缺的 3 个名额让给其他轴，由 rl 与 world_embodied 的超额吸收。

---

## 全双工语音与语音 LM · `duplex_speech_core` (5 papers)

5 篇（基准 6，缺 1 个名额），无 rel9，rel≥8 供给 5 篇全部入选。LeanTTS 只有 58M 参数，RTF 0.669，英文 WER 2.86%、中文 CER 2.74%，4 步 DMD 再把 RTF 降 59%；SpeechReader 在 MMAU 达 83.7%，SpeechEditBench 超最强基线 6.9 与 10.4 点，WER 从 28.6% 降到 5.4%；Tango-Realtime 有 36B 与 Lite 9B 两版，Daily-Omni 83.46% 对 79.78%；Manushya-7B 用 16,503 小时数据，backchannel 95.0% 对人类 55.0%；Imagining 用 36,000 条纯文本对话，在 6 个基准里 5 个取胜；五篇覆盖语音合成、语音理解、实时对话与副语言行为四类任务。

### 1. LeanTTS: Compact Zero-Shot Text-to-Speech for Real-Time Streaming

**arXiv**: [2612.38755](https://arxiv.org/abs/2612.38755) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, streaming-tts, zero-shot-tts, flow-matching, compact-model, distribution-matching, Key Laboratory of Speech Acoustics and | **Categories**: cs.SD | **Pages**: 10

**Authors**: Xin Jin; Biao Liu; Haoyuan Xie; Zengqiang Shang; Pengyuan Zhang

**Affiliation**: Key Laboratory of Speech Acoustics and Content Understanding, Institute of Acoustics, Chinese Academy of Sciences

**Abstract**

> Real-time zero-shot text-to-speech must preserve the voice of an unseen speaker while delivering audio fast enough for continuous playback. We present LeanTTS, a 58M-parameter model for streaming English and Mandarin synthesis. LeanTTS uses chunkwise flow matching to generate acoustic latents conditioned on the target text, a short reference recording, and previously generated chunks. Each completed chunk is decoded and released immediately. With eight sampling steps per chunk and reference audio registered in advance, LeanTTS achieves a real-time factor of 0.669, below all four compact baselines. On both language subsets of Seed-TTS, it achieves higher speaker similarity than all four compact baselines, with an English word error rate of 2.86% and a Mandarin character error rate of 2.74%. Four-step distribution matching distillation further reduces the real-time factor by 59% and the median time to first audio by 268 ms, with a modest decrease in synthesis quality. Demo page: https://11jo17e.github.io/LeanTTS-demo-page/

**Key findings**

- **Finding**: LeanTTS 用 58M 参数、每块 8 步采样的 chunkwise flow matching，在匹配 CPU 请求上取得实时因子 0.669，低于全部四个紧凑基线；Seed-TTS 上英语 WER 2.86%、中文 CER 2.74%。
- **Inference**: 非对称块调度（短首块起播、后续长块联合精修）配合参考特定引导，让紧凑模型在 CPU 上同时兼顾首音延迟、持续吞吐与说话人相似度。
- **Recommendation**: 做端侧实时零样本 TTS 可把「短首块 chunkwise flow matching + 参考特定引导 + 四步轨迹预热与分布匹配蒸馏」当作基线配方。

**Key figures**

*Result - Effect of sampling steps and generation mode on synthesis quality. Within each row, the vertical axes have equal spans and dataset-specific limits.*

![LeanTTS: Compact Zero-Shot Text-to-Speech for Real-Time Streaming - result](res/2612.38755_result.png)

**Why this ranks #1**: 58M 参数的流式零样本 TTS：chunkwise flow matching 逐块生成连续声学潜变量，每块 8 步采样、参考音频预先注册，在匹配 CPU 请求上实时因子 0.669，低于全部四个紧凑基线；Seed-TTS 英语 WER 2.86%、中文 CER 2.74%，四步分布匹配蒸馏再把实时因子降 59%、首音中位时间减少 268 ms。

---

### 2. SpeechReader: Text LLMs Understand, Edit, and Generate Speech without Ever Hearing It

**arXiv**: [2612.39974](https://arxiv.org/abs/2612.39974) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, speech-representation, spectrotext, text-llm, speech-editing, voice-cloning, University of Texas at Austin | **Categories**: cs.AI, cs.CL, cs.SD, eess.AS | **Pages**: 35

**Authors**: Yi-Jen Shih; Haohe Liu; Puyuan Peng; David Harwath; Abdelrahman Mohamed

**Affiliation**: The University of Texas at Austin; FAIR, Meta Superintelligence Labs

**Abstract**

> Recent speech LLMs can both listen and speak, typically by adapting a text LLM to speech representations. However, this adaptation demands substantial paired data and training compute, and often degrades the underlying text LLM's capabilities. We instead ask whether speech can be represented solely in plain text so that any frozen text LLM can process it directly. We propose SpeechReader, whose encoder describes an utterance's spectrogram in SpectroText, a plain-text sequence of phones annotated with their duration, pitch, loudness, and spectral shape in physical units. A decoder trained via reconstruction synthesizes speech from any SpectroText, preserving linguistic content, timing, and most acoustic properties. A frozen text LLM can then read, edit, and generate speech through SpectroText, guided by a syntax definition, and optionally few-shot examples or a learned skill. Evaluated across speech understanding, editing, and voice cloning, frontier text LLMs that have never heard audio perform strongly on most tasks even zero-shot, with few-shot prompting and learned skills yielding further gains. They achieve up to 83.7% accuracy on the speech questions of MMAU test-mini, outperforming every open speech LLM that we evaluate, and surpass the best closed-weight and open speech LLMs on compositional edits in SpeechEditBench by 6.9 and 10.4 points, while a learned skill reduces voice-cloning word error rate on Seed-TTS-eval from 28.6% to 5.4%. SpeechReader also unlocks new capabilities, such as multi-turn feedback speech editing. Finally, our analyses show that an LLM's acoustic-phonetic knowledge predicts its performance with SpectroText, suggesting that SpeechReader will naturally improve as text LLMs advance. The entire pipeline, from the SpectroText representation to the learned skills, remains human-readable and interpretable.

**Key findings**

- **Finding**: SpeechReader 把频谱图编码为带物理单位时长、音高、响度与频谱形状的逐 phone 文本 SpectroText，冻结文本 LLM 在 MMAU test-mini 语音题最高 83.7% 准确率，并在 SpeechEditBench 组合编辑上领先 6.9 与 10.4 分。
- **Inference**: 用可读文本充当语音中间表示，可绕开为语音适配 LLM 所需的大规模配对数据与训练算力，同时保留人类可读可解释的编辑接口。
- **Recommendation**: 需要可解释语音编辑、多轮反馈修改或低资源语音处理的研究者，可把 SpectroText 搭配少样本示例与学习技能作为免训练路线尝试。

**Key figures**

*Framework - Overview of SpeechReader. An encoder converts speech into SpectroText, a plain-text format listing each phone alongside its duration, pitch, loudness, and spectral shape. Given the SpectroTex*

![SpeechReader: Text LLMs Understand, Edit, and Generate Speech without Ever Hearing It - framework](res/2612.39974_framework.png)

*Result - Encoder, decoder, and training objective of SpeechReader. (a) The encoder runs fixed analysis tools on the input speech and formats the measurements as SpectroText z, color-coded by source to*

![SpeechReader: Text LLMs Understand, Edit, and Generate Speech without Ever Hearing It - result](res/2612.39974_result.png)

**Why this ranks #2**: 把频谱图编码为纯文本 SpectroText（逐 phone 标注时长、音高、响度与频谱形状，均为物理单位），让冻结文本 LLM 直接读、改、生成语音；冻结文本 LLM 在 MMAU test-mini 语音题最高 83.7% 准确率，超过所测所有开源语音 LLM，SpeechEditBench 组合编辑领先最优闭源与开源语音 LLM 6.9 与 10.4 分，学习技能把 Seed-TTS-eval 克隆 WER 从 28.6% 降到 5.4%。

---

### 3. Tango-Realtime: Adapting Turn-Based Models to Full-Duplex Streaming Interaction

**arXiv**: [2612.40543](https://arxiv.org/abs/2612.40543) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, full-duplex, streaming-interaction, dual-branch, audiovisual, omni-model, Today Lab | **Categories**: cs.CL | **Pages**: 24

**Authors**: Mengze Hong; Brian Li; Hongyu Shan; Ethan Liu; Liang Zhu; Aaron Zecheng Qiu; Minlong Peng; Xianjie Wu; Chengzhi Wang; Zhanghao Hu; Jiawei Zhou; Robin Zhou

**Affiliation**: Today Lab

**Abstract**

> Human interaction is inherently streaming and always-on, yet most strong omnimodal models remain turn-based, and single-sequence streaming protocols interleave observations with reply tokens in ways that disrupt generation and shift the base output distribution. We present Tango-Realtime-36B and Tango-Realtime-Lite (9B), rapidly adapting turn-based backbones to full-duplex audiovisual interaction. Under shared parameters, our dual-branch protocol separates streaming decisions from continuous generation: the decision branch monitors incoming audio, video, and committed text each tick to stay silent, speak, break, or delegate, while the output branch decodes uninterrupted replies from the onset context and syncs committed text back to the main history. We pair this protocol with a four-stage dual-simulator data pipeline (combining text sources, real media, speech/video synthesis, and turn-level review) and joint dual-branch training. Across ten benchmarks and 80 scripted human evaluations, Tango-36B scores 83.46% on Daily-Omni versus 79.78% for Qwen3.8-Omni-Flash-Realtime. On MMAU-Pro, it scores 66.66 versus 64.22 for Qwen. Its FDB v3 tool-selection F1 reaches 96.73, ahead of Qwen (91.80) and Gemini 3.8 Live (88.10). On OmniInteract, Tango and Lite score 53.79 and 45.29 IA-QTF1, respectively, versus 43.14 for Qwen and 42.97 for Gemini, along with a mean interaction-experience rating of 3.39 compared with 3.31 for Qwen. These empirical results support a promising technical roadmap for developing future interaction models.

**Key findings**

- **Finding**: 在十个基准与 80 个脚本化人类评测上，Tango-Realtime-36B 在 Daily-Omni 得 83.46%（对 Qwen 79.78%）、MMAU-Pro 66.66（对 64.22）、FDB v3 工具选择 F1 96.73（Qwen 91.80、Gemini 3.8 Live 88.10），OmniInteract 53.79 IA-QTF1（Qwen 43.14），9B Lite 亦达 45.29。
- **Inference**: 将流式控制决策与不受打断的回复生成拆成两条分支，可避免单条交织序列破坏基座输出分布，使 36B 与 9B 两档规模都获得全双工增益。
- **Recommendation**: 要把既有回合制全模态模型改造成实时全双工，可参考「双分支协议 + 四阶段双模拟器数据 + 联合训练」，并同时报告工具选择 F1 与严格端到端通过率。

**Key figures**

*Framework - Performance comparison of Tango-36B and Lite against baselines on nine benchmarks.*

![Tango-Realtime: Adapting Turn-Based Models to Full-Duplex Streaming Interaction - framework](res/2612.40543_framework.png)

*Result - Dual-branch full-duplex reply generation mapped to Sections 2.1–2.3. At the start of each tick t, committed output from tick t−1 and new inputs are backfilled into Ht, after which the stream*

![Tango-Realtime: Adapting Turn-Based Models to Full-Duplex Streaming Interaction - result](res/2612.40543_result.png)

**Why this ranks #3**: 把回合制骨干快速改造成全双工视听交互：双分支协议把每 tick 的流式决策（沉默、说话、打断、委托）与连续回复生成解耦，并配四阶段双模拟器数据管线与联合训练；36B 与 9B Lite 在十个基准上，36B 于 Daily-Omni 83.46%（Qwen3.8-Omni-Flash-Realtime 79.78%）、MMAU-Pro 66.66（对 64.22）、FDB v3 工具选择 F1 96.73（Qwen 91.80、Gemini 3.8 Live 88.10）、OmniInteract 53.79 IA-QTF1（Qwen 43.14）。

---

### 4. Imagining: Text-Only Training for Streaming Omni-Modal Interaction

**arXiv**: [2612.38500](https://arxiv.org/abs/2612.38500) | **Score**: 7.4 (relevance 8 x 0.7 + quality 6 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, streaming-interaction, text-only-training, omni-modal, proactive-reply, qwen3-omni, Chinese University of Hong Kong | **Categories**: cs.AI, eess.AS, eess.IV | **Pages**: 12

**Authors**: Haolin He; Zheqi Dai; Yuan Feng; Kexin Huang; Yudi Shi; Qi Chen; Dongchao Yang; Ziyue Jiang; Qize Yang; Hangrui Hu; Yunfei Chu; Qiuqiang Kong

**Affiliation**: The Chinese University of Hong Kong; Alibaba Token Hub; Fudan University; Shanghai Jiao Tong University

**Abstract**

> A streaming omni interaction model (SOIM) processes audio, video, audio-visual, or text input chunk by chunk. After each chunk, the SOIM decides whether to reply in text or remain silent. Learning to stay silent for long intervals and respond proactively requires diverse, precisely annotated streaming data. For example, a user may ask a question long before it can be answered. A single user query can also prompt the model to respond multiple times. User queries vary widely in type and span a broad range of scenarios. Video and audio-visual recordings of such interactions are hard to obtain. To address this challenge, we introduce Imagining, a text-only method that trains omni models for streaming interaction. During training, the model is instructed to imagine a multimodal stream from successive chunks of text descriptions. Each chunk is paired with a target reply or a silence marker. At inference, this instruction is removed, and real video and audio are processed by the original encoders. We convert turn-based Qwen3-Omni into a SOIM by fine-tuning its language component with Imagining on 36,000 text-only dialogues. Our model outperforms four open-source SOIMs on five of six benchmarks.

**Key findings**

- **Finding**: Imagining 仅用 36,000 条纯文本对话（31,776 条视频、4,224 条音视频，来自 72 张任务卡）微调 Qwen3-Omni-30B-A3B 的语言组件，在 23,705 题的六个流式基准中五个领先四个开源 SOIM。
- **Inference**: 把多模态流表示为逐秒文字并让模型预测回复或 [silence]，可在缺少真实流式音视频交互数据时教会全模态模型等待与主动作答。
- **Recommendation**: 若缺少带精确时间标注的流式音视频数据，可先用任务卡合成文本时间线微调语言组件，再在推理端接回冻结的音视频编码器。

**Key figures**

*Framework - Imagining turns Qwen3-Omni from a turn-based model into a streaming interaction model by ﬁne-tuning its language component on 36,000 text-only dialogues. At inference, the model processes re*

![Imagining: Text-Only Training for Streaming Omni-Modal Interaction - framework](res/2612.38500_framework.png)

*Result - Streaming Interaction over Three Seconds. The assistant waits for the beep, reports the weight once, and stays silent as the reading changes again. Arrows trace successive inputs and outputs*

![Imagining: Text-Only Training for Streaming Omni-Modal Interaction - result](res/2612.38500_result.png)

**Why this ranks #4**: 纯文本训练流式全模态交互模型：用 36,000 条纯文本对话（72 张任务卡每卡 500 条，含 31,776 条仅视频与 4,224 条音视频）微调 Qwen3-Omni-30B-A3B 的语言组件，训练时按秒描述想象多模态流并配对回复或 [silence] 标记，推理时移除该指令直接接原编码器；在六个流式基准中的五个领先四个开源 SOIM，共 23,705 题。

---

### 5. Manushya-7B: Full-Duplex Spoken Dialogue in Hindi

**arXiv**: [2612.40799](https://arxiv.org/abs/2612.40799) | **Score**: 7.4 (relevance 8 x 0.7 + quality 6 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, full-duplex, hindi, speech-to-speech, moshi, data-curation, Lingo Research Group | **Categories**: cs.AI | **Pages**: 11

**Authors**: Indrayudh Mandal; Vandan Raval; Mayank Singh

**Affiliation**: Lingo Research Group, IIT Gandhinagar

**Abstract**

> Full-duplex speech models listen while they speak, but building one for a new language has so far required thousands of hours of natively recorded two-channel conversation. We show that speaker-separated web audio can serve as the main training source instead. Our curation pipeline turns Creative Commons-licensed YouTube recordings into 16,503 hours of speaker-separated, word-aligned Hindi dialogue in 477,387 clips. On this corpus we train Manushya-7B, a 7.7 billion-parameter Moshi-based model with a 32,000-token Hindi vocabulary, pretrained for one epoch (about 6.7 billion supervised tokens) and finetuned on 150 hours of native two-channel IndicVoices conversation, in about 600 H200 GPU-hours on a single node. In a paired comparison under identical inputs, decoding and streaming harness with Human-1, the public Hindi model trained on about 26,000 hours of native recordings, Manushya-7B lets the user keep the floor in 95.0\% of backchannel tests against 55.0% (exact McNemar p = 0.00014). It also scores higher on pause handling and on judged reply quality in scripted Hindi service calls. We release the model weights, SAIL, a 1,000-hour subset of the training corpus, and the curation pipeline.

**Key findings**

- **Finding**: Manushya-7B 在 16,503.4 小时、477,387 段说话人分离且逐词对齐的印地语网页对话上训练，模型为 7.7B 参数的 Moshi 架构、32,000 词印地语词表，单节点 H200 约 600 GPU 小时。
- **Inference**: 在相同输入、解码与流式框架下，以分离网页音频为主的数据比约 26,000 小时原生双声道录音更能让全双工模型学会不抢话（95.0% 对 55.0%）。
- **Recommendation**: 为低资源语言构建全双工语音模型时，可先建带逐词对齐的说话人分离数据管线，再配少量原生双声道数据微调，并用成对回放测试检查抢话与停顿处理。

**Key figures**

*Framework - Manushya-7B against Human-1 on identical inputs. Left: share of listening tests in which the model lets the user keep the floor, with 95% Wilson intervals. Right: judged reply quality over 2*

![Manushya-7B: Full-Duplex Spoken Dialogue in Hindi - framework](res/2612.40799_framework.png)

*Result - The curation pipeline. The selection phase (top) keeps only two-speaker Hindi conversation; the annotation phase (bottom) produces one speaker per channel and timed words for both speakers.*

![Manushya-7B: Full-Duplex Spoken Dialogue in Hindi - result](res/2612.40799_result.png)

**Why this ranks #5**: 把说话人分离的网页音频当作全双工印地语对话主训练源：从 CC 许可 YouTube 音频整理出 16,503.4 小时、477,387 段逐词对齐印地语对话，单节点 H200 约 600 GPU 小时训练 7.7B 的 Moshi 模型（32,000 词印地语词表，预训练 1 epoch 约 6.7B 监督 token，再用 150 小时 IndicVoices 双声道对话微调）；相同输入下让用户保住话轮比例 95.0% 对 Human-1 55.0%（McNemar p=0.00014）。

---

## 语音 LM 的 RL 与偏好优化 · `speech_rl` (1 papers)

1 篇（基准 3，缺 2 个名额），无 rel9，够格候选仅 3 篇，rel≥8 仅 1 篇且已入选。DuplexOne 是 9.5B 的全双工语音助手，用强化学习做后训练，Full-Duplex-Bench v3 达 55% Pass@1、工具 F1 94.8%、DuplexCUA-Ubuntu 56.1%。该方向是本轴最薄的一格，本轮只有唯一一篇论文达到 rel≥8，按「薄 direction 让出而不是被填充」的口径，缺的 2 个名额不凑数，也不从相邻方向借稿。

### 6. DuplexOne: Real-Time Tool and Computer Use with a Single Full-Duplex Policy

**arXiv**: [2612.40869](https://arxiv.org/abs/2612.40869) | **Score**: 7.4 (relevance 8 x 0.7 + quality 6 x 0.3) | **Direction**: `speech_rl` | **Tags**: duplex-speech, full-duplex, tool-calling, computer-use, online-rl, gui-agent, DuplexOne Team | **Categories**: cs.AI | **Pages**: 34

**Authors**: Yuxiao Cheng; Xinxin Song; Zhao Yang; Kaidi Yang; Shiyu Zhang; Jingduo Pan; Yinan Shi; Yawei Jueluo

**Affiliation**: DuplexOne Team

**Abstract**

> Full-duplex speech models enable natural voice interaction by listening, speaking, and handling interruptions simultaneously, yet they cannot call external tools or control a live desktop GUI. Conversely, tool and GUI agents expect turn-based prompts, while cascade and foreground--background pipelines struggle with pause timing and cannot reliably halt or redirect actions mid-execution. We introduce DuplexOne, a 9.5B full-duplex multimodal model that unifies continuous speech, live screen observations, tool invocation, and GUI control on a shared real-time timeline... We train the model in three phases: reasoning-augmented agentic SFT for core tool-calling and computer-use capabilities, full-duplex SFT for direct real-time turn-taking and interruption handling, and closed-loop online reinforcement learning on live Ubuntu desktops to directly optimize multi-step execution and real-time decision making from environment feedback. On Full-Duplex-Bench v3 for spoken tool calling, DuplexOne RL surpasses all released open-weight baselines with 55% Pass@1 and 94.8% Tool F1 (within 1pt of DuplexOne SFT at 56% Pass@1 and 96.0% Tool F1), while ranking first among released open-weight models on Full-Duplex-Bench v1.5 overlap discrimination (82.00% overall, exceeding GPT-Live-1 and Gemini 4 Live) and preserving strong turn-taking on Full-Duplex-Bench v1. To evaluate real-time full-duplex computer use, we further construct DuplexCUA-Ubuntu, a bilingual live-Ubuntu desktop benchmark of 834 episodes assessing collaborative agency across hesitations, mid-task interruptions, and background speech. On DuplexCUA-Ubuntu, DuplexOne achieves 56.1% overall success and 55.7% across full-duplex interactions (96.7% retention), surpassing 12B--19B cascade and foreground--background baselines at 2.3--3.9x lower completion latency.

**Key findings**

- **Finding**: DuplexOne 是 9.5B 全双工多模态模型，训练含 4.57M 多模态轨迹 SFT 与 4,437 条 Ubuntu 在线 RL 音频任务（每任务 G=8 rollout、程序化二元奖励）；FDB v3 口语工具调用 55% Pass@1、94.8% Tool F1。
- **Inference**: 在真实桌面做闭环在线 RL 可直接优化多步执行与交互时机，但 RL 后 55% Pass@1 与 SFT 的 56% 基本持平，说明其增益更多体现于交互决策而非工具解析。
- **Recommendation**: 构建边听边操作的全双工智能体时可沿「agentic SFT→全双工 SFT→真实环境在线 RL」推进，并在含犹豫、打断与背景语音的基准上同时评估保持率与延迟。

**Key figures**

*Framework - Controlled streaming evaluation comparing DuplexOne (9.5B) against open-weight full-duplex baselines (9B– 19B total parameters) on (a) DuplexCUA-Ubuntu (N = 834, Table 3) and (b) Full-Duplex-*

![DuplexOne: Real-Time Tool and Computer Use with a Single Full-Duplex Policy - framework](res/2612.40869_framework.png)

*Result - DuplexOne architecture, unrolled over four 1 s chunks. Each chunk appends microphone audio at, a screenshot vt when the screen changes (or every 10 s), and any completed tool result rt to a s*

![DuplexOne: Real-Time Tool and Computer Use with a Single Full-Duplex Policy - result](res/2612.40869_result.png)

**Why this ranks #6**: 9.5B 全双工多模态模型把连续语音、实时屏幕观测、工具调用与 GUI 控制统一到同一时间线，三阶段训练为推理增强 agentic SFT（4.57M 轨迹）、全双工 SFT、真实 Ubuntu 桌面闭环在线 RL（4,437 条音频任务、每任务 G=8 rollout、程序化二元奖励）；FDB v3 口语工具调用 RL 达 55% Pass@1、94.8% Tool F1，DuplexCUA-Ubuntu 834 回合整体成功 56.1%、全双工交互 55.7%（96.7% 保持率），延迟较 12B–19B 级联基线低 2.3–3.9 倍。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- duplex_speech axis final count: 6
- Wild-cards in this axis: 0
- Figure assets: 2026-12-25/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-25_duplex_speech_entry.md`.
