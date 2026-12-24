# Mine Arxiv Daily Digest - 2026-12-24 (全双工语音与语音 LM Axis, 9 papers)

**Generated**: 2026-12-24 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-23 (announced 2026-12-23 01:00 UTC)

**Batch window**: 2026-12-18T19:00:00Z .. 2026-12-23T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: duplex_speech (9 papers, base 9, cap 35)

**Directions**: duplex_speech_core (5), speech_rl (4)

**Selection**: 9 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 全双工 / 实时 / 流式语音语言模型、speech-to-speech 语音助手、TTS / 语音克隆 / 语音转换，以及语音大模型的 RL 与奖励模型

**Wild-card**: 0 篇 —— duplex_speech_core 42 篇、speech_rl 5 篇够格候选，rel≥8 供给合计仅 11 篇（core 7、speech_rl 4）；本轴 9 个席位按基准正好打满（core 5 + speech_rl 4），没有启用任何补位名额，也不靠邻接选题凑数。

本轴 9 篇正好打满基准：duplex_speech_core 5 篇（基准 6，缺 1）、speech_rl 4 篇（基准 3，超 1）。本轴 rel≥9 共 1 篇（speech_rl）已入选；rel≥8 共 11 篇（core 7、speech_rl 4），speech_rl 的 4 篇全部 rel≥8 因此比基准多占 1 个名额，同轴 core 相应让出 1 个席位。够格候选 core 42 篇、speech_rl 5 篇，按「薄 direction 让出而不是被填充」的口径不凑数。

---

## 全双工语音与语音 LM · `duplex_speech_core` (5 papers)

5 篇（基准 6，缺 1 个名额），无 rel9。VOX 让 Qwen3-4B 直接在 24 kHz 波形上以 1,024 采样 patch 发声，不要离散音频词表与 vocoder，Seed-TTS-Eval 英文 WER 2.59%、SIM-O 0.66、UTMOS 3.89；LiveAct 用 1 s 时钟解耦抢话控制与异步工具执行，仅 1,082 小时语音；DuplexCUA-Bench 覆盖 15 个 Web 与 14 个 macOS 应用、14 类干扰，stop 请求通过率 26/30 对 4/30；Bandera 级联 VLM 规划与独立 turn-taking，AV-DuplexBench 交互分 70.4、超 GPT-Realtime-2.1 17.7 分；NextDuplex 用三层基准在 1.5 s 实时预算下评中文电话 agent，30+ 模型 3,240 次试验。

### 1. VOX: Language Models Speak in Waveforms

**arXiv**: [2612.38633](https://arxiv.org/abs/2612.38633) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, raw-waveform-tts, llm-tts, zero-shot-tts, chunk-autoregression, Independent Researcher | **Categories**: cs.SD, eess.AS | **Pages**: 17

**Authors**: Albert Du; Yanqing Liu

**Affiliation**: Independent Researcher; Microsoft

**Abstract**

> Across generative modalities, a foundational question is re-emerging: must generative models rely on lossy tokenizers and separate decoders, or can they operate directly in raw signal space? While pixel-space vision models (e.g., JiT, PixelDiT) show that large-patch x-prediction with hierarchical refinement eliminates VAEs, zero-shot TTS still relies heavily on discrete codecs, continuous codec latents, or mel-spectrograms with external vocoders. First-generation raw-waveform TTS models such as WavTTS (160 samples at 16 kHz) and BareWave (768 samples at 24 kHz) use from-scratch non-autoregressive DiTs that require upfront duration estimates, lack KV-caching, and are incompatible with causal autoregressive multimodal LLMs. We present VOX, a single-stage framework enabling a pretrained text LLM (Qwen3-4B) to speak directly in raw 24 kHz waveforms at a 1,024-sample patch scale (24 Hz), with no discrete audio vocabulary, duration predictor, or standalone vocoder. VOX unifies inter-chunk causal autoregression (KV-cache across 2-second chunks and dynamic stopping) with intra-chunk bidirectional x-prediction flow matching. To overcome the Three Walls of large-patch raw-waveform LMs (the semantic-phase gap, frequency-resolution bottleneck, and speaker-context entanglement), VOX introduces time-frequency decoupling: (1) a dual-resolution hierarchy (24 Hz Semantic Backbone to 96 Hz Harmonic Refiner) separates semantic planning from fine harmonic synthesis; and (2) Acoustic Grounding with early-time WavLM REPA anchors phonetic formation, while late-time speaker supervision and decoupled speaker conditioning preserve speaker identity without compromising intelligibility or fidelity. Trained on 100K hours of Emilia speech, VOX achieves 2.59% WER, 0.66 SIM-O, and 3.89 UTMOS at 32 NFE on Seed-TTS-Eval (EN) in 24 kHz raw waveform space, establishing the first AR Waveform Space benchmark.

**Key findings**

- **Finding**: 在 100K 小时 Emilia 数据上训练的 VOX 于 Seed-TTS-Eval（EN）达 2.59% WER、0.66 SIM-O、3.89 UTMOS（32 NFE，+SWA），LibriSpeech-PC test-clean 为 3.09% WER、3.96 UTMOS。
- **Inference**: 24 Hz 大 patch 原始波形空间配合 24 Hz 语义骨干到 96 Hz 谐波精修器的双分辨率层级，已能在零样本 TTS 上匹配依赖 codec+vocoder 的方案，说明无词表端到端语音生成路线可行。
- **Recommendation**: 复现时同时报告 32 NFE 下的计算开销（论文称 32 NFE 对应每秒 16 次 LLM 前向）与 24 Hz token 率，并与 codec 级联方案对比 WER/SIM-O/UTMOS 三项指标。

**Key figures**

*Framework - Overview of VOX. A pretrained text LLM (Qwen3-4B) processes text tokens, a raw- waveform speaker prompt, and clean historical chunks causally (with KV-cache), while predicting each 2-second*

![VOX: Language Models Speak in Waveforms - framework](res/2612.38633_framework.png)

*Result - Hybrid Causal–Blockwise Attention and KV-Cached Chunk-AR Decoding. (a) Train- ing: In a single parallel forward pass, text c, prompt P, and clean history X(0..2) follow strict causal attenti*

![VOX: Language Models Speak in Waveforms - result](res/2612.38633_result.png)

**Why this ranks #1**: 把预训练文本 LLM（Qwen3-4B）直接改造成 24 kHz 原始波形 TTS，以 1,024 采样点 patch（24 Hz）为粒度、2 秒块做 KV-cache 自回归，无需离散音频词表、时长预测器或声码器；在 Seed-TTS-Eval (EN) 上报告 2.59% WER、0.66 SIM-O、3.89 UTMOS。

---

### 2. LiveAct: A Lightweight Agentic Full-Duplex Speech-to-Speech Framework

**arXiv**: [2612.32383](https://arxiv.org/abs/2612.32383) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, full-duplex, agentic-speech, speech-to-speech, barge-in, Institute of Computing Technology | **Categories**: cs.CL | **Pages**: 16

**Authors**: Shoutao Guo; Mengyu Bu; Yan Zhou; Yun Hong; Yang Feng

**Affiliation**: Institute of Computing Technology, Chinese Academy of Sciences; Key Laboratory of AI Safety, Chinese Academy of Sciences; University of Chinese Academy of Sciences

**Abstract**

> End-to-end full-duplex speech models continuously process incoming audio and autonomously decide when to listen and speak, enabling more natural interaction than turn-based cascades. However, full-duplex dialogue demands second-level immediacy, whereas agentic tasks require long-horizon reasoning, schema binding, and variable-latency tool execution. Existing approaches either embed tools inside monolithic acoustic models, which scales poorly under spoken disfluency, or train collaborative architectures with tens of thousands of hours of supervised fine-tuning and costly reinforcement learning. We propose LiveAct, a lightweight agentic full-duplex framework that decouples floor control from asynchronous tool execution while utilizing only 1,082 hours of speech. LiveAct combines a minimalist 1s-clock delegation interface, a two-stage distractor-aware training strategy, and a non-blocking harness with optional causal speech recognition grounding and instant mid-turn barge-in abort. Across multiple benchmarks spanning duplex agentic evaluation, full-duplex interaction, and spoken dialogue, LiveAct achieves frontier open-source performance, matches or surpasses leading proprietary real-time systems in several aspects, and preserves general spoken intelligence with sub-second steady-state speaking latency.

**Key findings**

- **Finding**: LiveAct 基于 8B MiniCPM-o 4.5，仅更新 1.32% 参数（rank-32 LoRA 加全量音频投影）并以 1,082 小时语音训练，输出 24 kHz 流式音频，摘要称稳态说话延迟为亚秒级。
- **Inference**: 把长时延工具调用交给异步后端、对话层只学 1s 粒度的 listen/speak/delegate 决策，可让轻量训练的全双工模型保持 spoken intelligence 的同时获得 agentic 能力。
- **Recommendation**: 做语音 agent 时优先把工具执行移出音频模型，只训练委托 token 与干扰抑制，再按需要可选打开基于 Whisper-large-v3 的因果 ASR grounding。

**Key figures**

*Framework - Overview of LiveAct over a 0 s–6 s interaction. On a 1s clock, LiveAct (Fast Interactive Layer) encodes 1s user speech units and*

![LiveAct: A Lightweight Agentic Full-Duplex Speech-to-Speech Framework - framework](res/2612.32383_framework.png)

**Why this ranks #2**: 把全双工楼层控制与异步工具执行解耦：在 MiniCPM-o 4.5（8B）上仅用 1,082 小时语音数据、训练 1.32% 参数，用 1s 时钟委托接口和两阶段 distractor-aware 训练衔接非阻塞 agentic harness，并支持即时 barge-in 中断。

---

### 3. DuplexCUA-Bench: Benchmarking Full-Duplex Voice Agents for Computer Use

**arXiv**: [2612.32416](https://arxiv.org/abs/2612.32416) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, benchmark, full-duplex, voice-agent, computer-use, Institute of Software | **Categories**: cs.AI | **Pages**: 26

**Authors**: Jingduo Pan; Kaidi Yang; Junfang Wang; Xinxin Song; Yinan Shi; Xiangyu Wang; Yawei Jueluo; Yuxiao Cheng; Zhao Yang

**Affiliation**: Institute of Software, Chinese Academy of Sciences; Institute of Computing Technology, Chinese Academy of Sciences; Huazhong University of Science and Technology; Tsinghua University; CyboPal Lab

**Abstract**

> Recent advances in full-duplex speech models and computer-use agents have opened up new possibilities for continuous human-agent interaction. Through speech, users can guide, correct, or redirect agents while they perform computer tasks. However, existing benchmarks provide limited insight into how reliably agents adapt their ongoing actions to user speech. We introduce DuplexCUA-Bench, a bilingual benchmark for evaluating full-duplex voice agents across 15 Web and 14 native macOS applications. The 14 item types fall into six groups (baseline, disfluent opening, goal change, same goal, side talk or background, and stop). The benchmark comprises 421 Web items per language (English and Chinese) and 274 English macOS items, each with recorded and synthesized speech. We control the timing of speech playback, align speech events with element-level GUI actions, and verify the resulting application states programmatically. This framework lets us assess task success, action adjustment, responsiveness, interaction selectivity, and autonomy. We evaluated nine systems. On English Web tasks with human recordings, GPT-Realtime 2.1 and GPT-Live 1.1 (Astra) achieved similar overall pass rates (45.6% and 46.6%), yet differed sharply in their responses to stop requests, passing 26 and 4 of 30 tasks, respectively. When users spoke to someone else, GPT-Realtime 2.1 completed 5.0% (1/20) of the tasks it had passed without interruption, compared with 52.6% (10/19) for Gemini 4 Live. Because Skydive replies only in text and does not expose tool calls, we evaluated it separately on 589 of the 695 English tasks in the main evaluation. It passed 462 tasks (78.4%), with pass rates of 74.1% on the Web and 85.0% on macOS. These results show why speech and action should be evaluated together.

**Key findings**

- **Finding**: 在 421 条英文 Web 任务（人类录音）上 GPT-Realtime 2.1 与 GPT-Live 1.1 (Astra) 总通过率接近（45.6% 对 46.6%），但 Stop 请求分别只通过 26/30 与 4/30。
- **Inference**: 总通过率会掩盖交互选择性的巨大差异，评估全双工语音 agent 必须把何时该停、何时该忽略旁谈单独计分。
- **Recommendation**: 复现时把 side-talk 与 stop 子集单列报告：论文中 GPT-Realtime 2.1 在旁谈子集仅完成 5.0%（1/20），而 Gemini 4 Live 为 52.6%（10/19）。

**Key figures**

*Framework - DuplexCUA-Bench overview. A One playlist task illustrates six interaction groups. B Five Web examples, with QloApps at the center. Agents observed only accessibility trees. C We time response*

![DuplexCUA-Bench: Benchmarking Full-Duplex Voice Agents for Computer Use - framework](res/2612.32416_framework.png)

*Result - Six groups and 14 item types. Brackets indicate context or pauses. For Stop, we verify prior task activity and check calls issued after the user finishes speaking. Web counts are per language*

![DuplexCUA-Bench: Benchmarking Full-Duplex Voice Agents for Computer Use - result](res/2612.32416_result.png)

**Why this ranks #3**: 面向 computer-use 的全双工语音 agent 双语基准：覆盖 15 个 Web 与 14 个 macOS 原生应用、14 种 item 类型分 6 组，含 421 条/语言 Web 题与 274 条英文 macOS 题，并在 9 个系统上同时评估任务成功与对口语插话的响应。

---

### 4. Bandera: A Cascaded Multimodal Full-Duplex System with Audio-Visual Turn-Taking

**arXiv**: [2612.37717](https://arxiv.org/abs/2612.37717) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, full-duplex, multimodal, turn-taking, cascaded-system, University of Massachusetts Amherst | **Categories**: cs.CV | **Pages**: 13

**Authors**: Zeyuan Yang; Jiaben Chen; Yuncong Yang; Haoyu Zhen

**Affiliation**: University of Massachusetts Amherst

**Abstract**

> During a shared activity, an AI assistant may need to interrupt its own explanation, speak up after a prolonged silence, or remain quiet despite changes in the surrounding scene. Making these decisions requires understanding both the user's intent and the evolving visual context. We present Bandera, a cascaded multimodal full-duplex system that decouples reasoning from real-time turn-taking. A vision-language model interprets user requests and specifies what visual events to monitor, while a separate turn-taking model continuously processes audio and video to determine when to speak, wait, or interrupt. External ASR and TTS modules handle spoken interaction, allowing us to upgrade each component independently. This design enables existing vision-language models to participate in full-duplex interaction without additional training of the underlying reasoning model. On AV-DuplexBench, Bandera achieves an overall interaction score of 70.4 with Qwen3.8-27B, outperforming GPT-Realtime-2.1 by 17.7 points. Through controlled experiments, we investigate how visual guidance, temporal context, and dialogue history affect interaction decisions. Our results demonstrate the potential of modular architectures for real-time multimodal interaction and highlight the remaining challenges in determining when an assistant should intervene.

**Key findings**

- **Finding**: Bandera 在 AV-DuplexBench 上用本地 Qwen3.8-27B 取得 70.4 总体交互分（换 Claude Opus 5 为 70.7），分别领先 GPT-Realtime-2.1 17.7 分、Gemini-4-Live 19.5 分，视觉打断成功率 57.1%。
- **Inference**: 模块化级联可以在不训练全双工推理模型的前提下取得领先交互分，说明何时行动的 turn-taking 决策可以和后端理解模型解耦。
- **Recommendation**: 搭建共享活动助手时可采用 Bandera 的分工：让 VLM 显式输出要监测的视觉事件，再交给轻量 turn-taking 模型按音频与画面实时触发。

**Key figures**

*Framework - Multimodal full-duplex interaction with Bandera. Bandera can see and listen while speaking, allowing both spoken*

![Bandera: A Cascaded Multimodal Full-Duplex System with Audio-Visual Turn-Taking - framework](res/2612.37717_framework.png)

*Result - Audio and visual turn-taking. Both speech and visual events can prompt Bandera to initiate or interrupt a response. The first*

![Bandera: A Cascaded Multimodal Full-Duplex System with Audio-Visual Turn-Taking - result](res/2612.37717_result.png)

**Why this ranks #4**: 把多模态全双工拆成「VLM 决定看什么、独立 turn-taking 模型决定何时说/打断、外部 ASR/TTS 处理语音」，无需微调底层 VLM；在 AV-DuplexBench 上用 Qwen3.8-27B 取得 70.4 总分，超过 GPT-Realtime-2.1 17.7 分。

---

### 5. NextDuplex: A Three-Tier Benchmark for Real-World Chinese Contact-Center Voice Agents

**arXiv**: [2612.39541](https://arxiv.org/abs/2612.39541) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, benchmark, voice-agent, contact-center, full-duplex, chinese, [unverified] | **Categories**: cs.AI, cs.SD | **Pages**: 15

**Authors**: NextDuplex Team; Zheqian Chen; Jiaqiang Hong; Zhicheng Huang; Xinghua Jiang; Yuanyang Jin; Dongsen Liu; Qing Sun; Sitao Tan; Chenye Wang; Zetian Wang; Xi Wu

**Affiliation**: [unverified]

**Abstract**

> Telephone customer-service agents operate over narrowband channels with background bystander speech, mid-utterance pauses, overlapping turns, and strict real-time latency budgets. Isolated module tests miss real-time cross-module interactions, while adaptive multi-turn simulations diverge once two agents respond differently, preventing matched turn-level comparisons. We present NextDuplex, a three-tier benchmark for Chinese contact-center voice agents. Tier P1 benchmarks nine standalone tasks spanning target-speaker voice activity detection (VAD), automatic speech recognition (ASR), causal stereo turn control, audio and reference-text knowledge-base (KB) retrieval, text-based tool calling, and post-call form extraction and disposition classification. Tier P2 uses 300 fixed-prefix, two-track audio probes across Pause & Turn-End, Overlap & Barge-In, and Tool & KB Grounding suites under a unified 1.5 s real-time telephony budget to compare live decisions under identical context. Tier P3 evaluates 120 multi-turn episodes (five domains x six archetypes x four controlled stress variants) in a three-view sandbox pairing an empirical caller simulator, a virtual user phone, and four-gate verification (State, Safety, Stream, and Speech gates) across cascaded (P1-P3), end-to-end speech (P2-P3), and specialized full-duplex voice agents. Across 30+ P1 models and 3,240 live P2/P3 trials, we release de-identified P1 splits and standardized, oracle-verified P2/P3 suites that expose the telephony latency-reliability-duplex trade-off.

**Key findings**

- **Finding**: NextDuplex 的 Tier P3 由 120 个多轮 episode 组成（5 领域 × 6 原型 × 4 种受控压力变体），以 State、Safety、Stream、Speech 四个 gate 校验；Tier P2 为 300 条双轨探针，统一 1.5 s 实时预算。
- **Inference**: 把模块能力（P1）、同一上下文下的关键决策（P2）与多轮任务完成（P3）分开计分，能定位电话场景的延迟—可靠—全双工取舍来自哪一环。
- **Recommendation**: 评估中文电话客服 agent 时应优先看 P2 在 1.5 s SLA 下的 barge-in 与停顿处理表现，而不是只报 P1 单模块分数。

**Key figures**

*Framework - Overview of NEXTDUPLEX: three-tier taxonomy, dataset scales, and agent routing across Tiers P1–P3.*

![NextDuplex: A Three-Tier Benchmark for Real-World Chinese Contact-Center Voice Agents - framework](res/2612.39541_framework.png)

*Result - Illustrative contact-center call grounded in service logs: successful full-duplex execution (a) vs. multi-stage P1–P3 failure diagnosis (b).*

![NextDuplex: A Three-Tier Benchmark for Real-World Chinese Contact-Center Voice Agents - result](res/2612.39541_result.png)

**Why this ranks #5**: 面向中文呼叫中心语音 agent 的三层基准：Tier P1 跑 9 个单模块任务（30+ 模型）、Tier P2 用 300 条固定前缀双轨音频探针在 1.5 s 实时预算下比较、Tier P3 含 120 个多轮 episode，共完成 3,240 次在线 P2/P3 试验。

---

## 语音 LM 的 RL 与偏好优化 · `speech_rl` (4 papers)

4 篇超基准 3（超 1 个名额），含 1 篇 rel9，够格候选仅 5 篇。ExpCritic 用平坦↔有表现力的双向重合成造偏好对训练 judge，ExpCritic-Eval AUC 82.25%（+7.14%），作为 GRPO 奖励模型让 CosyVoice 3 拿到 59.2%–76.5% 人类胜率；Search-ASR 训练语音 agent 自己调网络搜索补长尾实体，英文 WER 降 53.1%、中文 CER 降 25.5%；dots.scribe 对 30B MoE 做语音后训练，CHiME-8 NOTSOFAR-1 单通道 23.25% tcpWER@5s、5.43% DER；SPARC 端到端流式说话人归属 ASR 加直接偏好优化，AMI 全长 cpWER 31.9%/44.7%。

### 6. ExpCritic: A Human-Aligned Judge Model for Speech Expressiveness via Bidirectional Synthetic Preference Augmentation

**arXiv**: [2612.38581](https://arxiv.org/abs/2612.38581) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `speech_rl` | **Tags**: duplex-speech, reward-model, speech-expressiveness, grpo, tts, Tsinghua University | **Categories**: cs.SD, eess.AS | **Pages**: 21

**Authors**: Runchuan Ye; Weiqin Li; Haoxu Wang; Bajian Xiang; Jiawei Jin; Cheng Wen; Han Zhao; Xiangang Li; Zhiyong Wu

**Affiliation**: Tsinghua University; Alibaba Token Foundry, Alibaba Group

**Abstract**

> Reinforcement learning (RL) post-training can effectively align text-to-speech with human preferences, yet extending it to speech expressiveness leaves two open questions: can we automatically construct expressiveness preferences to augment human annotations, thereby training a reliable judge, and can we deploy such a judge as a reward model to guide RL post-training? To answer both questions, we introduce \textbf{ExpCritic}, a human-aligned expressiveness judge trained via \textbf{bidirectional synthetic preference augmentation}. We first design a bidirectional synthesis pipeline that resynthesizes flat utterances into expressive ones and vice versa while preserving text and timbre, forming clean contrastive pairs without extra labeling. Augmenting human annotations with these synthetic pairs, we fine-tune an audio large language model via pairwise modeling, reaching 82.25\% AUC (+7.14\% over the best baseline) on \textsc{ExpCritic-Eval} and generalizing well across related perceptual tasks. Finally, deploying ExpCritic as a reward model for GRPO in CosyVoice 3 yields 59.2\%--76.5\% human expressiveness win rates on SeedTTS-Eval while keeping content accuracy and speaker timbre comparable. Our code, checkpoints, and demo are available at https://github.com/QwenAudio/FunResearch/tree/main/ExpCritic

**Key findings**

- **Finding**: ExpCritic 用双向合成偏好加人工标注混合训练，ExpCritic-Eval 上 AUC 82.25%，比最强基线高 7.14 个点，比其 MiMo-Audio-7B-Instruct 底座高 22.12 个点。
- **Inference**: 合成方向标签与人类听觉在 120 对盲听样本上一致率达 90.83%，说明表现力偏好可低成本自动扩增而不依赖纯人工标注。
- **Recommendation**: 给表达性 TTS 做 RL 时可直接把 ExpCritic 作为 reward model 接入 GRPO，同时保留内容奖励与音色约束，以免牺牲可懂度。

**Key figures**

*Framework - Impact of bidirectional synthetic preference augmentation on human alignment. Left (EXPCRITIC- EVAL): predicted scores (y-axis) vs. ground-truth NO/YES labels (x-axis). Right (AES-NS-CE): pr*

![ExpCritic: A Human-Aligned Judge Model for Speech Expressiveness via Bidirectional Synthetic Preference Augmentation - framework](res/2612.38581_framework.png)

*Result - Overview of our work. (a) Hybrid preference supervision combines human-annotated and bidirectional synthetic pairs (Sec. 2.1). (b) ExpCritic learns to rank paired recordings by expressivenes*

![ExpCritic: A Human-Aligned Judge Model for Speech Expressiveness via Bidirectional Synthetic Preference Augmentation - result](res/2612.38581_result.png)

**Why this ranks #6**: 针对 TTS 表现力偏好：用双向合成（平淡↔有表现力、保留文本与音色）自动造对比对并与人工标注混合，微调音频 LLM 做 pairwise 判定，在 ExpCritic-Eval 达 82.25% AUC（+7.14）；再作 GRPO 奖励模型在 CosyVoice 3 上取得 59.2%–76.5% 人类表现力胜率。

---

### 7. Search-ASR: Training Speech Agents to Search for Entity-Aware Speech Recognition

**arXiv**: [2612.38649](https://arxiv.org/abs/2612.38649) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `speech_rl` | **Tags**: duplex-speech, agentic-asr, tool-use, reinforcement-learning, entity-recognition, Alibaba Token Hub | **Categories**: cs.CL | **Pages**: 33

**Authors**: Yuezhang Peng; Hao-Xiang Xu; Yuxin Liu; Yunchong Xiao; Jiajun He; Wupeng Wang; Peixin Chen; Zhifu Gao; Xie Chen; Xiangang Li

**Affiliation**: Alibaba Token Hub, Alibaba Group; University of Science and Technology of China; Shanghai Jiao Tong University

**Abstract**

> Large language models have advanced automatic speech recognition (ASR), improving multilingual and dialectal recognition and contextual understanding. However, despite accurately transcribing most of an utterance, ASR systems still struggle with emerging and long-tail entities owing to static parametric knowledge and limited coverage of prebuilt hotword retrieval resources. This paper introduces Search-Augmented Agentic ASR (Search-ASR), which trains speech agents to autonomously query Web search engines using acoustic cues and utterance context, retrieve candidate names and semantic information, and combine this evidence with the audio to produce transcriptions. We further develop a multi-stage post-training framework and a multi-agent data synthesis system that establish search capabilities through supervised finetuning and reinforcement learning while reducing redundant searches and unnecessary rewriting. Experiments on English and Chinese entity-focused ASR benchmarks show that Search-ASR outperforms all evaluated open-source baselines and remains competitive with evaluated closed-source systems. Compared with its initialization model, Qwen3-Omni, Search-ASR reduces English word error rate and Chinese character error rate by 53.1% and 25.5%, while improving entity recall in both languages.

**Key findings**

- **Finding**: Search-ASR 在 Qwen3-Omni 基础上做四阶段后训练，英/中实体识别基准上相对初始化模型 WER 降 53.1%、CER 降 25.5%，且两种语言的实体召回均提升。
- **Inference**: 对长尾与新兴实体，让模型按声学线索与上下文自主决定何时搜索、并抑制冗余搜索与不必要改写，比静态参数知识或固定热词表更能补足覆盖。
- **Recommendation**: 复现时重点检查搜索触发策略与拒绝采样过滤：论文用 Google Serper 做 Web 搜索并在 8 张 NVIDIA H100 上训练。

**Key figures**

*Framework - Entity recognition with three ASR approaches. (a) Direct ASR misspells the entity. (b) Hotword retrieval is limited by vocabulary coverage and semantic context. (c) Our Search-ASR uses Web e*

![Search-ASR: Training Speech Agents to Search for Entity-Aware Speech Recognition - framework](res/2612.38649_framework.png)

*Result - Overview of Search-ASR. (a) The agent either transcribes directly or searches for entity knowledge and transcribes. (b) Cold-start SFT and search RL establish tool-use capabilities, while re*

![Search-ASR: Training Speech Agents to Search for Entity-Aware Speech Recognition - result](res/2612.38649_result.png)

**Why this ranks #7**: 把 Web 搜索作为 ASR 语音 agent 的可调用工具：基于 Qwen3-Omni 走冷启动 SFT → search RL → rejection-sampling SFT → mixed-data RL 四阶段后训练，相对初始化模型英文 WER 降 53.1%、中文 CER 降 25.5%。

---

### 8. dots.scribe Technical Report

**arXiv**: [2612.37240](https://arxiv.org/abs/2612.37240) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `speech_rl` | **Tags**: duplex-speech, speaker-attributed-asr, moe, gspo, overlap-speech, [unverified] | **Categories**: cs.SD | **Pages**: 26

**Authors**: Yufeng Ma; Jing Peng; Junfeng Tian; Da Zheng; Bohan Li; Hankun Wang; Shi Lian; Changtao Li; Chiyang Zeng; Yun Xing; Yun Tian; La Mi

**Affiliation**: [unverified]

**Abstract**

> Real-world multi-party speech transcription requires jointly determining who spoke, what was said, and when across natural conversations with frequent speaker turns, heavy overlapping speech, and varying durations. We present dots$.$scribe, a unified end-to-end bilingual (English and Chinese) speaker-attributed ASR (SA-ASR) model fine-tuned from Qwen3-Omni-30B-A3B-Instruct, coupling a 0.65B audio tower with a 30B-parameter (3B active) Mixture-of-Experts (MoE) language model. Primarily targeting 2-8 speaker conversations, dots$.$scribe processes recordings in a single inference pass without sliding windows and extrapolates to 12+ speakers and an estimated 25-30 minutes within its 64K token context. We introduce interleaved decimal timestamps for accurate temporal grounding without vocabulary expansion, and post-train the MoE language model with GSPO-token stabilized by Rollout Routing Replay (R3) and truncated importance correction (IcePOP). To expose overlap avoidance in evaluation, we pair standard transcription and diarization metrics with frame-level overlap F1 (ovF1) and Sustained Overlap Recall at 0.6 s (SOR@0.6s). Evaluated single-pass on the official blind CHiME-8 NOTSOFAR-1 single-channel test set, dots$.$scribe reaches 23.25% tcpWER@5s and 5.43% DER@0.25s. Across six standardized bilingual meeting splits covering short (<=60 s) and long (~10 min) sessions on AMI, AliMeeting, and AISHELL-4, it achieves state-of-the-art joint transcription and diarization accuracy over open-weight and proprietary baselines. On a human-annotated out-of-domain test set spanning 18 conversational scenarios, it achieves the lowest diarization error and lowest English cpWER. Across every evaluated suite, dots$.$scribe obtains the highest suite-level ovF1 and overlap recall, demonstrating reliable resolution of heavy overlapping speech.

**Key findings**

- **Finding**: dots.scribe 在 CHiME-8 NOTSOFAR-1 单通道测试集单次推理得 23.25% tcpWER@5s 与 5.43% DER@0.25s，并在 6 个双语会议切分上取得最优联合转写与日志化准确率。
- **Inference**: 把说话人、文本与时间戳序列化进同一 token 流（交错小数秒时间戳、零词表扩展，词表大小 152,064），再以 GSPO-token 强化后训练，可让单一 MoE 模型同时稳住转写、归属与重叠处理。
- **Recommendation**: 评估重叠语音时除标准 cpWER/DER 外应同时报告帧级 ovF1 与 SOR@0.6s；复现时按 2–8 人、单次约 25–30 分钟的设定控制输入长度。

**Key figures**

*Framework - Overview of dots.scribe. (a) Unified end-to-end SA-ASR maps short and long multi- party audio directly into timestamped, speaker-attributed transcripts with overlapping turns. (b) Benchmark*

![dots.scribe Technical Report - framework](res/2612.37240_framework.png)

*Result - Architecture of dots.scribe. Following the task prompt prefix, 16 kHz multi-speaker audio (primarily 2–8 speakers, extrapolating to an estimated 25–30 min in a single pass) is processed by t*

![dots.scribe Technical Report - result](res/2612.37240_result.png)

**Why this ranks #8**: 端到端双语说话人归属 ASR（SA-ASR）：0.65B 音频塔接 30B（3B 激活）MoE，从 Qwen3-Omni-30B-A3B-Instruct 微调，用 GSPO-token 强化后训练并以 R3 与 IcePOP 稳定，单次前向处理 64K 上下文、主要面向 2–8 人对话。

---

### 9. End-to-end Streaming Speaker-Attributed ASR for Continuous Audio

**arXiv**: [2612.38703](https://arxiv.org/abs/2612.38703) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `speech_rl` | **Tags**: duplex-speech, streaming-asr, speaker-attributed-asr, dpo, long-form-audio, Amazon AGI | **Categories**: eess.AS | **Pages**: 17

**Authors**: Abhinav Jain; Soumyajit Mitra; Prabhat Pandey; Mohamed Rizwan Khan; K V Vijay Girish

**Affiliation**: Amazon AGI

**Abstract**

> Speaker-attributed automatic speech recognition (SA-ASR) on continuous audio must answer "who spoke what and when" as the audio arrives: transcribing overlapping speech, attributing every word to a speaker, and keeping those speaker labels consistent over recordings with no fixed end, all at low latency. Most existing SA-ASR systems assume offline processing of short, pre-segmented audio, and streaming systems either do not scale to long recordings or sacrifice accuracy. We present SPARC, an end-to-end streaming SA-ASR framework that consumes audio in fixed chunks whose length exposes a controllable accuracy-latency trade-off. A sliding context window with online enrollment keeps speaker labels consistent over recordings of arbitrary length, using no external speaker model, clustering, or offline reconciliation. We train it on a large-scale synthetic multi-speaker corpus with multi-task training, and refine it with direct preference optimization on its own continuous-inference outputs. On full-length AMI recordings, SPARC at low latency more than halves the cpWER of the previous end-to-end streaming system (31.9% on IHM-Mix, 44.7% on SDM), and it sets a new short-form state of the art on utterance-group AMI: 12.3% and 17.9%.

**Key findings**

- **Finding**: 在 AMI 全长录音上，低延迟 SPARC-DPO-8s 得 31.9% cpWER（IHM-Mix）与 44.7%（SDM），SPARC-DPO-4s 为 36.0%/50.6%；在 utterance-group AMI 上 SPARC-30s 创下 12.3% 与 17.9% 的短语音新 SOTA。
- **Inference**: 滑动窗口加在线 enrollment 可让任意长连续音频的说话人标签保持一致，而用模型自身推理输出做 DPO 能弥合 teacher-forcing 与连续推理之间的差距。
- **Recommendation**: 部署长时会议流式归属时先按延迟预算选 chunk 长度（4s/8s/30s 三档），并用 8K token 滑动窗口与保留最近两个历史 chunk 的设置复现其在线 enrollment。

**Key figures**

*Framework - Serialization schemes for serialized out- put training in multi-speaker ASR. SPARC emits rich utterance-based FIFO output: a speaker label, its text, and its time boundaries per utterance.*

![End-to-end Streaming Speaker-Attributed ASR for Continuous Audio - framework](res/2612.38703_framework.png)

*Result - SPARC architecture and streaming inference. Audio is consumed in fixed chunks; the encoder carries a compact left context across chunk boundaries and the speech LLM decodes speaker-attribute*

![End-to-end Streaming Speaker-Attributed ASR for Continuous Audio - result](res/2612.38703_result.png)

**Why this ranks #9**: 流式说话人归属 ASR：固定 chunk 输入暴露精度—延迟取舍，滑动上下文窗口加在线 speaker enrollment 维持说话人标签一致（不用外部说话人模型或聚类），并用自身连续推理输出做 DPO 精修；低延迟下把前一流式系统 cpWER 减半以上（IHM-Mix 31.9%、SDM 44.7%）。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- duplex_speech axis final count: 9
- Wild-cards in this axis: 0
- Figure assets: 2026-12-24/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-24_duplex_speech_entry.md`.
