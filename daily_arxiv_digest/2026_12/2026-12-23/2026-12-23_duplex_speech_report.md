# Mine Arxiv Daily Digest - 2026-12-23 (全双工语音与语音 LM Axis, 4 papers)

**Generated**: 2026-12-23 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-22 (announced 2026-12-23 01:00 UTC)

**Batch window**: 2026-12-12T19:00:00Z .. 2026-12-22T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: duplex_speech (4 papers, base 9, cap 35)

**Directions**: duplex_speech_core (3), speech_rl (1)

**Selection**: 4 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 全双工 / 实时 / 流式语音语言模型、speech-to-speech 语音助手、TTS / 语音克隆 / 语音转换，以及语音大模型的 RL 与奖励模型

**Wild-card**: 0 篇 —— duplex_speech_core 74 篇、speech_rl 4 篇够格候选，rel≥8 供给仅 10 篇；按「让出而不是被填充」的口径缺的 5 个名额让给其他轴，没有靠邻接选题补位。

本轴 4 篇 vs 基准 9，缺 5 个名额让给其他轴：duplex_speech_core 3 篇（基准 6，缺 3）、speech_rl 1 篇（基准 3，缺 2）。本轴 rel≥9 共 2 篇（core 1、speech_rl 1）全部入选；rel≥8 共 10 篇（core 9、speech_rl 1）；够格候选 core 74 篇、speech_rl 4 篇，按「薄 direction 让出而不是被填充」的口径不凑数，缺额由 rl 与 world_embodied 的超额吸收。

---

## 全双工语音与语音 LM · `duplex_speech_core` (3 papers)

3 篇（基准 6，缺 3 个名额），1 篇 rel9。Skydive-Neo 在冻结 27B VLM 上接因果音频适配器与 CrossLink 端口做原生全双工语音 CUA，470 ms 响应、OSWorld-Verified 47.50%，逼近闭源 Skydive；Movens-Live 为人形机器人端到端全双工模型，并发语音与全身动作，自建 Movens-Duplex，backchannel 接管率降 85.7%；Joi 1 把双向视频生成器转为因果流式 avatar 并做全双工 turn-taking，支持单卡 RTX 4090 部署、720p 在单张 H800 上达 35.13 FPS。

### 1. Skydive-Neo: An Open-Source Native Full-Duplex Voice Computer-Use Agent

**arXiv**: [2612.36607](https://arxiv.org/abs/2612.36607) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, full-duplex, computer-use-agent, voice-agent, multi-token-prediction, real-time-inference, XPeng | **Categories**: cs.CL, cs.HC, cs.SD | **Pages**: 26

**Authors**: Qize Yu; Yue Chen; Hongming Chen; Ziteng Cui; Minghua He; Haojun Zhang; Jiarui Lu; Ji Xie; Yuran Wang; Wenxuan Song; Yan Qin; Jiarui Wang

**Affiliation**: XPeng Inc.; Peking University; The University of Hong Kong; Chinese Academy of Sciences; National University of Singapore

**Abstract**

> Full-duplex interaction matters. It lets a computer-use agent (CUA) listen, perceive a live graphical user interface (GUI), and act without turn-locked waiting. OpenAI's recent release of Skydive demonstrated a major leap in desktop agency by uniting native voice interaction, live mid-task voice steering, and near-instantaneous action responsiveness, yet it remains closed-source while open efforts only wrap off-the-shelf models. Training an open-source native full-duplex voice CUA is hard because end-to-end audio fine-tuning degrades semantic comprehension and visual grounding, automatic speech recognition (ASR) cascades stall until utterance completion while stripping paralinguistic cues and hallucinating on transcription errors, and dual-backbone speech models suffer audio-visual clock tearing. Observing that a frozen vision-language model (VLM) backpropagates exact input gradients and serves as its own text teacher while continuous hidden states preserve vocal stress and pause cues absent from text, we introduce Skydive-Neo. This native full-duplex voice CUA jointly aligns a causal audio adapter and slot-selective CrossLink ports (0.43% VLM ports, zero added latency) onto a frozen 27B VLM along one interleaved 128K causal spine, and distills a post-hoc Multi-Token Prediction (MTP) organ. Zero-CE self-distillation cuts cross-modal KL by 58.3%, reaching 47.50% on synthesized-voice OSWorld-Verified (approaching closed-source Skydive at approximately 51.76% vs. 60.00% text input) and preserving 91.67% spoken GUI accuracy (0.0 px drift). Across Skydive-12, Skydive-Real-20, and live macOS deployment, speech-overlapped MTP lifts lossless decoding from 44.5 to 208.5 TPS (470 ms response at TP=2) and 662.6 TPS (313 ms voice TTFT at TP=8), charting a zero-drift asynchronous path from CUAs to physical agents.

**Key findings**

- **Finding**: 冻结 27B VLM 经 0.43% 端口 CrossLink 与零 CE 自蒸馏把跨模态 KL 降低 58.3%，合成语音 OSWorld-Verified 达 47.50%（文本输入 60.00%，闭源 Skydive 约 51.76%）。
- **Inference**: 全双工语音能力可以外挂到冻结 VLM 而不侵蚀其 GUI 定位与工具调用先验（保持 91.67% 语音 GUI 准确率、0.0 px 漂移），避免端到端音频微调造成的语义与视觉退化。
- **Recommendation**: 构建实时语音桌面 agent 的团队可复用冻结主干加轻量适配器范式，并用 MTP 将无损解码从 44.5 提升到 208.5 TPS（TP=2 下 470 ms 响应、TP=8 下 313 ms 语音 TTFT）。

**Key figures**

*Framework - Skydive-Neo. Slot-selective CrossLink (0.43% ports), folding, and MTP on a 27B VLM (center) enable live full-duplex control (left) at 470 ms, approaching Skydive on OSWorld-Verified (right).*

![Skydive-Neo: An Open-Source Native Full-Duplex Voice Computer-Use Agent - framework](res/2612.36607_framework.png)

*Result - Overview of Skydive-Neo. (a) Contrasting end-to-end audio fine-tuning (∆W̸ = 0, GUI drift), streaming ASR cascades (EOT wait and transcription errors), and dual-backbone speech models (audio-*

![Skydive-Neo: An Open-Source Native Full-Duplex Voice Computer-Use Agent - result](res/2612.36607_result.png)

**Why this ranks #1**: 首个开源原生全双工语音 computer-use agent：在冻结 27B VLM 上仅挂 0.43% 端口的 slot-selective CrossLink 与因果音频适配器，沿单条 128K 因果主干训练，零 CE 自蒸馏使跨模态 KL 降 58.3%，合成语音 OSWorld-Verified 达 47.50%。

---

### 2. Movens-Live: Humanoid Full-Duplex Interaction with Concurrent Speech and Whole-Body Motion

**arXiv**: [2612.33213](https://arxiv.org/abs/2612.33213) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, full-duplex, humanoid-robot, whole-body-motion, spoken-dialogue, turn-taking, Zhejiang University | **Categories**: cs.RO | **Pages**: 30

**Authors**: Tinghong Ye; Wendong Bu; Xinglei Pang; Zekai Li; Yujin Long; Zhiyuan Liu; Tao Ma; Juncheng Li; Jun Xiao; Yueting Zhuang; Siliang Tang

**Affiliation**: Zhejiang University; Unitree Robotics; Ant Group; Peking University; University of Chinese Academy of Sciences

**Abstract**

> Humanoid robots have shown significant promise for homes and public spaces, where they must keep understanding people while speaking and moving. However, current methods face critical limitations in such interaction, including reliance on pre-segmented instructions, deciding when to respond from speech alone, and a lack of motion continuity across interaction events. To address these challenges, we propose Movens-Live, an end-to-end humanoid full-duplex model that generates concurrent speech and whole-body motion from a continuous audiovisual stream. Specifically, we begin by designing shared understanding and separate memories, so speech and motion each identify external events calling for their response. Building on these memories, we further write behavior states back into the input as vocabulary tokens, so Movens-Live times each response with its ongoing behavior as reference. For mid-motion state switches, we then propose a cross-event transition learning strategy that keeps unexecuted frames, so every change starts from the ongoing motion. Furthermore, we build Movens-Duplex, the first dataset and benchmark for humanoid full-duplex interaction, jointly evaluating interaction decisions, response quality, and cross-event transition stability. Extensive experiments on Movens-Duplex demonstrate that Movens-Live reduces the motion takeover rate on backchannels by 85.7%, premature answers at hesitations by 35.7%, and jerk at interruptions by 63.5%. These results mark a step toward interaction intelligence, whose defining dimension is time.

**Key findings**

- **Finding**: 在 Movens-Duplex 上，Movens-Live 将 backchannel 触发的动作接管率降低 85.7%、犹豫（hesitation）时的过早回答减少 35.7%，跨事件迁移学习把打断时的 jerk 降低 63.5% 而 R-precision 几乎不变。
- **Inference**: 人形机器人全双工的关键不只是语音轮次判定，而是把行为状态 token 写回输入与记忆，让语音与全身动作各自判断哪些外部事件需要响应，从而不被 backchannel 或第三方语音误触发。
- **Recommendation**: 做具身交互系统的读者可关注其分离记忆加 gated cross-attention、以及跨事件保留未执行帧的 seam 时序差分损失设计，并以连续 audiovisual 流而非预切分指令来评估。

**Key figures**

*Framework - From turn-based to humanoid full-duplex interaction. The top row shows deployment, Movens-Duplex, and results. (a) Turn-based control relies on button presses. (b) Embodied full-duplex syste*

![Movens-Live: Humanoid Full-Duplex Interaction with Concurrent Speech and Whole-Body Motion - framework](res/2612.33213_framework.png)

*Result - Overview of Movens-Live. (a) Speech and motion share one stream understanding but keep separate memories, linked by gated cross-attention. The motion branch writes its behavior state back to*

![Movens-Live: Humanoid Full-Duplex Interaction with Concurrent Speech and Whole-Body Motion - result](res/2612.33213_result.png)

**Why this ranks #2**: 首个端到端人形机器人全双工模型：共享理解但分离记忆，把行为状态写回词表 token，并以跨事件迁移学习保留未执行帧；在自建 Movens-Duplex（260,197 个会话）上把 backchannel 动作接管率降 85.7%、犹豫期抢答降 35.7%、打断时 jerk 降 63.5%。

---

### 3. Joi 1: Real-Time Causal Streaming Avatar Generation and Full-Duplex Interactive Intelligence

**arXiv**: [2612.35768](https://arxiv.org/abs/2612.35768) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, full-duplex, streaming-avatar, real-time-video, knowledge-distillation, turn-taking, Tencent | **Categories**: cs.CV | **Pages**: 48

**Authors**: Zhengjia Li; Mingjun Zhao; Xiaopeng Sun; Siqi Chen; Jie Yang; Haolan Chen; Yanyifan Wang; Zhehao Fan; Jia He; Xiangheng He; Junjie Zhang; Wenbin Liu

**Affiliation**: Tencent

**Abstract**

> Interactive avatars must generate video continuously while accepting speech and action instructions during an ongoing session. Joi 1 is a real-time audiovisual interaction system built around Joi-Avatar-1.0 and Joi-interaction. Joi-Avatar-1.0 converts a bidirectional video generator into a causal streaming model that responds to newly arrived instructions. It combines Rolling Prompt Anchoring (RPA) for improved temporal instruction following with Audio Lookahead Attention (ALA) for speech synchronization. Its optimized distillation, super-resolution, and quantization pipeline supports single-GPU deployment on an RTX 4090 and reaches 35.13 FPS at 720p on one H800. Joi-interaction continuously listens, manages full-duplex turn-taking, and coordinates spoken responses with visual actions as a conversation unfolds. Together, the two components enable responsive, controllable, and long-running avatar interaction under practical latency and compute constraints.

**Key findings**

- **Finding**: Joi-Avatar-1.0 通过 chunk-causal attention 与 Clean-Audio DMD 三步蒸馏、mouth-aware pruning、W4A8 量化，在单张 H800 上实现 720p 35.13 FPS，并支持单张 RTX 4090 部署。
- **Inference**: 在 TTS 领先视频生成的流式设定下，让当前视频块预读最多两个后续音频块（ALA）可区分持续停顿与开口前静音以改善 pre-opening 口型，而 RPA 的局部时间锚点支撑 60 秒连续流的指令跟随。
- **Recommendation**: 评估全双工数字人时，可同时检查交互决策（Manager/Control/Thinker 三分支）与生成侧因果流式改造，并优先比较 H800 等效 GPU 数与 720p 端到端 FPS 之间的权衡。

**Key figures**

*Framework - Joi 1 follows online instructions in a continuous 60-second stream and matches the best overall quality among public avatar systems with fewer H800-equivalent GPUs.*

![Joi 1: Real-Time Causal Streaming Avatar Generation and Full-Duplex Interactive Intelligence - framework](res/2612.35768_framework.png)

*Result - Video data preparation for Joi-Avatar-1.0. (a) Screening recorded and synthetic clips. Gray branches show reasons for rejection and green branches indicate human spot checks. (b) The six step*

![Joi 1: Real-Time Causal Streaming Avatar Generation and Full-Duplex Interactive Intelligence - result](res/2612.35768_result.png)

**Why this ranks #3**: 腾讯 Joi 1 把双向视频生成器改成因果流式 avatar（RPA 做动作时间锚定、ALA 预读最多两个后续音频块做口型预备），结合 Clean-Audio DMD 三步蒸馏、W4A8 量化与语义超分，单张 RTX 4090 可部署、单张 H800 在 720p 达 35.13 FPS，并由 Joi-interaction 管理全双工轮次。

---

## 语音 LM 的 RL 与偏好优化 · `speech_rl` (1 papers)

仅 1 篇（够格候选 4 篇、rel≥8 仅 1 篇，即此篇 rel9）。AnyEnhance2 做通用音频修复，用一个 flow-matching 模型覆盖语音、歌唱与音乐，指出统一奖励优化会让已饱和领域继续被噪声更新，改为 Headroom-Anchored RL 并配合 Condition-Swap Guidance 控制生成自由度，音频修复 MOS 从 2.55 升到 4.12。按「薄 direction 让出而不是被填充」只留这一篇。

### 4. AnyEnhance2: Controlling Generative Freedom for Faithful and Universal Audio Restoration

**arXiv**: [2612.37562](https://arxiv.org/abs/2612.37562) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `speech_rl` | **Tags**: duplex-speech, audio-restoration, reward-post-training, flow-matching, guidance, headroom-anchored-rl, Chinese University of Hong Kong | **Categories**: cs.SD, eess.AS | **Pages**: 27

**Authors**: Junan Zhang; Chong Jing; Jing Yang; Yingda Shen; Yuancheng Wang; Fan Fan; Zhizheng Wu

**Affiliation**: The Chinese University of Hong Kong, Shenzhen; Institute of Media Technology and Experience Design, Huawei; Amphion Technology Co., Ltd.

**Abstract**

> Universal audio restoration aims to recover speech, singing, and music from diverse and compounded degradations with a single model. Generative models suit this goal because they synthesize clean content rather than simply filtering the degraded input, but this creative freedom can also produce hallucinations: plausible-sounding output unsupported by the original signal, so controlling how far generation departs from the input is essential. Two standard mechanisms govern this freedom: reward-based post-training refines the model toward perceptual quality targets, and inference-time guidance steers each sample toward the observed condition. As commonly implemented, each has a specific weakness that we address. Uniform reward optimization pushes every audio domain equally hard, so a domain that has saturated continues to receive noisy updates that degrade held-out quality; Headroom-Anchored RL instead tracks each domain on its own and, once reward signals become unreliable, shifts that domain back toward a stable supervised target. Classifier-free guidance (CFG) steers away from a null reference that discards the degraded input, the very evidence that faithful restoration relies on; Condition-Swap Guidance (CSG) replaces that null reference with a permuted copy of the input's own conditioning segments-same content, wrong timing-giving a structurally aware direction that improves perceptual quality and content accuracy together. Combining both mechanisms, AnyEnhance2, a single 500M flow-matching model, raises the mean opinion score of degraded inputs from 2.55 to 4.12 across six test sets and achieves the best spectral-fidelity and aesthetic scores among compared music systems. CSG also transfers to a discrete-token speech enhancement model, showing it is not limited to diffusion guidance. Demo page: https://anyenhance2.netlify.app

**Key findings**

- **Finding**: AnyEnhance2 是单个 500M flow-matching 模型，以 Qwen3-ASR、MuQ 与 STFT 三路条件统一复原语音、歌声与音乐；在 12 名听者、6 个测试集的主观评测中把 MOS 从 2.55 提升到 4.12（+1.57）。
- **Inference**: 多域共享一个生成模型时，统一 RL 更新强度会让已饱和域继续收到噪声更新（1k→3k 步 Fully-RL 音乐 LSD 由 6.987 升至 8.501，约为 Headroom 7.032→7.639 的 2.5 倍），按域门控回退到监督目标是稳定后训练的关键。
- **Recommendation**: 做生成式音频复原时可把 Headroom-Anchored RL 作为多域 RL 后训练的稳定器，并在推理端用 Condition-Swap Guidance（置换输入自身条件块作负参考）替代 CFG，因其无需重训即可迁移到离散 token 语音增强模型。

**Key figures**

*Framework - AnyEnhance2 overview. (a) A single flow-matching model restores speech, singing, full- song, and instrumental audio, conditioned on three complementary streams extracted from the de- graded*

![AnyEnhance2: Controlling Generative Freedom for Faithful and Universal Audio Restoration - framework](res/2612.37562_framework.png)

*Result - Headroom versus constant-gate schedules, all starting from SFT-50k; Fully-SFT, Fully- RL, and Fixed 0.5 hold the gate at ad=0, 1, and 0.5. (a) Music training reward (moving average over ±320*

![AnyEnhance2: Controlling Generative Freedom for Faithful and Universal Audio Restoration - result](res/2612.37562_result.png)

**Why this ranks #4**: 训练阶段采用奖励驱动的 RL 后训练（DiffusionNFT 上的 Headroom-Anchored RL）：按域跟踪 top-q 与均值奖励的 headroom，在奖励饱和时把该域回退到监督目标；1k–3k 步区间均匀 RL 的音乐 LSD 上升 1.51（6.987→8.501），约为 Headroom（7.032→7.639）的 2.5 倍，故按「训练方法用 RL」归入 speech_rl。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- duplex_speech axis final count: 4
- Wild-cards in this axis: 0
- Figure assets: 2026-12-23/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-23_duplex_speech_entry.md`.
