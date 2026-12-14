# Mine Arxiv Daily Digest - 2026-12-14 (全双工语音与语音 LM Axis, 5 papers)

**Generated**: 2026-12-14 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-11 (announced 2026-12-14 01:00 UTC)

**Batch window**: 2026-12-07T19:00:00Z .. 2026-12-11T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: duplex_speech (5 papers, base 9, cap 35)

**Directions**: duplex_speech_core (3), speech_rl (2)

**Selection**: 5 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 全双工 / 实时 / 流式语音语言模型、speech-to-speech 语音助手、TTS / 语音克隆 / 语音转换，以及语音大模型的 RL 与奖励模型

**Wild-card**: 0 篇 —— duplex_speech_core 43 篇（rel≥9 只有 1 篇）、speech_rl 仅 4 篇（rel≥9 2 篇），rel≥5 供给本身就薄；本轴 5 篇 vs 基准 9 的缺口按「让出而不是被填充」的口径让给其他轴，没有一篇靠邻接选题补位。

本轴 5 篇 vs 基准 9，缺 4 个名额：duplex_speech_core 3 篇（基准 6）、speech_rl 2 篇（基准 3）。两格 rel≥9 供给分别只有 1 与 2 篇、共 3 篇，全部入选；core 另从 4 篇 rel8 候选补 2 篇，speech_rl 的 rel≥5 候选总共只有 4 篇。按「让出而不是被填充」的口径，这 4 个名额让给其他轴，没有靠邻接方向凑数。

---

## 全双工语音与语音 LM · `duplex_speech_core` (3 papers)

3 篇只有 1 篇 rel≥9，主线是「把语音评测拉长、拉真，并选对声学目标」。长语音：AVOLA-360 收 360 段 60 秒视频、合计 6 小时、平均每段 158 词，C3LS 在 LRS3 上 VSR WER 15.53%；论文指出 LLM 纠错在一分钟段落上把连贯性降低 70%，而同批视频的短片段上只降 47%，说明以 WER 为中心会掩盖语义漂移。声学目标：把 mel 换成连续 codec 潜变量后 WER 从 2.24% 降到 1.74%、MOS 从 3.90 升到 4.14，追平基线只需约 18 万步而非 40 万步。评测迁移：端点检测基准增益只有一部分能跨录音管线转移，4,303 轮独立客服对话上领先变成 −48 毫秒。

### 1. Beyond Intelligibility: Minute-Long Lip-to-Speech

**arXiv**: [2612.12748](https://arxiv.org/abs/2612.12748) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, lip-to-speech, benchmark, visual-speech-recognition, streaming, content-metrics, Waseda University | **Categories**: cs.CV, cs.SD | **Pages**: 50

**Authors**: Hayata Yuasa; Hiroki Nishizawa; Hirokatsu Kataoka; Shigeo Morishima

**Affiliation**: Waseda University; National Institute of Advanced Industrial Science and Technology (AIST); Visual Geometry Group (VGG), University of Oxford

**Abstract**

> Lip-to-speech (L2S), which synthesizes synchronized speech from lip movements, plays a crucial role in assistive communication and audio reconstruction for silent video. While large-scale datasets and generative models have pushed L2S toward lower WER (Word Error Rates) and tighter lip synchronization, evaluation benchmarks remain limited to short utterances and constrained scenarios, obscuring semantic drift and cross-utterance contradictions in longer speech. In practice, however, clear, synchronized audio is insufficient without preserving the speaker's message across continuous speech, making content-level evaluation essential. To address this, we introduce AVOLA-360 (Audio-Visual One-minute Lip-to-speech Assessment), a benchmark of 360 one-minute videos across three scenarios: presentations, monologues, and dialogues. It also defines three content metrics: semantic fidelity, discourse coherence, and linguistic fluency. To improve content quality, we introduce C3LS (Cascaded LLM-Integrated Lip-to-Speech), an L2S pipeline combining Visual Speech Recognition (VSR), context-aware LLM refinement, and LTTS (Lip and Text-to-Speech) for lip-synchronized speech generation, along with its streaming mode, C3LS-stream, which mitigates API latency for real-time applications. Experiments show that AVOLA-360 exposes model errors hidden by short, constrained benchmarks. Meanwhile, C3LS achieves a state-of-the-art VSR WER of 15.53% on LRS3 among methods using only public labeled video, and outperforms prior methods in speech quality, naturalness, and content preservation, even under real-time inference with C3LS-stream.

**Key findings**

- **Finding**: AVOLA-360 收录 360 段 60 秒视频、合计 6 小时、平均每段 158 词，三种场景各 120 段；C3LS 在 LRS3 上 VSR WER 为 15.53%，是只用公开标注视频方法中的最好水平。
- **Inference**: 短片段评测会系统性低估上下文感知纠错的收益——LLM 纠错在一分钟段落上把连贯性 C 降低 70%，在同批视频的短片段上只降低 47%，说明以 WER 为中心的指标掩盖了语义漂移。
- **Recommendation**: 评估长语音合成时改用内容级指标而非 WER，并把流式设定固定为 6 秒上下文、2 秒块、1 秒前瞻；C3LS 流式的 Fi 损失为 9.9%、离线为 5.3%，优于既有系统的 18.4% 与 16.1%。

**Key figures**

*Framework - L2S can support communication when the voice is unavailable, for example for people who cannot phonate, and can add speech to silent footage, but existing benchmarks, pipelines, and metrics*

![Beyond Intelligibility: Minute-Long Lip-to-Speech - framework](res/2612.12748_framework.png)

*Result - What the content measures count. (a) WER counts every word difference. Fi counts those that change the information, C the subset of these that a listener cannot follow, and Fl wording errors*

![Beyond Intelligibility: Minute-Long Lip-to-Speech - result](res/2612.12748_result.png)

**Why this ranks #1**: 把口型转语音从几秒短片段推到 60 秒长语音：AVOLA-360 含 360 段 1 分钟视频（共 6 小时）、每段平均 158 词，覆盖演讲、独白、对话三种场景，并新增语义保真、话语连贯、语言流畅三项内容指标。

---

### 2. Beyond Mel-Spectrograms: Continuous Codec Latents as Acoustic Targets for Alignment-Free Flow-Matching TTS

**arXiv**: [2612.12071](https://arxiv.org/abs/2612.12071) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, flow-matching-tts, neural-codec, acoustic-target, alignment-free, speech-synthesis, SPRING Lab | **Categories**: cs.AI, cs.SD | **Pages**: 10

**Authors**: Gauri Tripathi; Akash Paswan; Adarsh Arigala; Srinivasan Umesh

**Affiliation**: SPRING Lab, Indian Institute of Technology Madras

**Abstract**

> Mel-spectrograms are widely used as acoustic targets for alignment-free flow-matching text-to-speech (TTS). We explore continuous neural codec latents as an alternative, demonstrating improvements in synthesis quality and training convergence with AudioDec. Within A-DMA, we replace mel-spectrogram targets with continuous AudioDec latents and reconstruct speech through a frozen codec decoder. On LibriSpeech-PC test-clean, the AudioDec-based system achieves 1.74% word error rate and 4.16 UTMOS, compared with 2.24% and 4.05 for the mel-based baseline. A 23-listener study further supports improved perceived speech quality, with MOS increasing from 3.90 to 4.14. Under the adopted frame-based batching configuration, the system reaches the baseline's final word error rate in approximately 180k rather than 400k updates. Improvements in intelligibility and predicted quality also extend to noisy and bandwidth-degraded reference conditions. Reconstruction studies across AudioDec, EnCodec, and DAC, together with a learned DAC bottleneck experiment, provide complementary analysis of acoustic target selection. These results demonstrate the potential of continuous AudioDec targets and motivate acoustic target design as a practical direction for improving alignment-free TTS.

**Key findings**

- **Finding**: AudioDec 潜变量目标的 A-DMA 在 LibriSpeech-PC test-clean 上取得 1.74% WER 与 4.16 UTMOS，优于 mel 基线的 2.24% 与 4.05；23 名听众的主观 MOS 从 3.90 提高到 4.14。
- **Inference**: 在基于帧的批处理配置下约 18 万次更新即可追平基线 40 万次更新才达到的最终 WER，说明连续 codec 潜变量不仅更准，收敛也更快。
- **Recommendation**: 做对齐自由 TTS 时把声学目标设计当作独立变量来试，先横向比较 AudioDec、EnCodec 与 DAC 的重建表现，再用生成侧指标复核——重建保真度并不等价于生成适用性。

**Key figures**

*Framework - Overview of the AudioDec-based TTS framework. (a) Training: a frozen AudioDec encoder provides continuous acoustic targets, and a text-conditioned A-DMA model learns a conditional velocity f*

![Beyond Mel-Spectrograms: Continuous Codec Latents as Acoustic Targets for Alignment-Free Flow-Matching TTS - framework](res/2612.12071_framework.png)

*Result - WER and UTMOS across training updates on LibriSpeech-PC test-clean using cross-sentence genera- tion.*

![Beyond Mel-Spectrograms: Continuous Codec Latents as Acoustic Targets for Alignment-Free Flow-Matching TTS - result](res/2612.12071_result.png)

**Why this ranks #2**: 把 flow-matching TTS 的声学目标从 mel 频谱换成连续 AudioDec 潜变量：LibriSpeech-PC test-clean 上 WER 由 2.24% 降到 1.74%、UTMOS 由 4.05 升到 4.16，23 人听测 MOS 由 3.90 升到 4.14，追平基线最终 WER 只需约 18 万步而非 40 万步。

---

### 3. Benchmark Gains in End-of-Turn Detection Only Partly Transfer: Seven Training Sources Tested on Independent Calls

**arXiv**: [2612.17185](https://arxiv.org/abs/2612.17185) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, end-of-turn-detection, voice-agent, benchmark-transfer, turn-taking, speech-representation, Neuvox | **Categories**: cs.CL, cs.SD, eess.AS | **Pages**: 16

**Authors**: Amro Eid

**Affiliation**: Neuvox Inc.

**Abstract**

> End-of-turn detectors decide when a caller has finished speaking. We train one architecture, a fine-tuned Whisper-tiny encoder fused with the Smart Turn v3.2 score, on seven sources (eot-bench's own calls in other languages, task-call, casual, meeting and synthetic corpora), which also differ in labels and channel. We test on eot-bench and on 4,303 customer turns from independent, role-played call-centre dialogues (AppTek), with a decision rule fixed in advance. In English, the model trained on eot-bench's source beats all four outside sources on eot-bench (SpokenWOZ +388 ms [86, 675] at a 5% false-cutoff budget). On AppTek at 5% its lead over task-call speech is not detectable (-48 ms [-192, 13]), so our pre-declared hypothesis is not supported; at 10% the lead is small but detectable (+47 ms [24, 79]). Casual and meeting corpora trail by 222 to 252 ms at 5%, less for two of them in a post-hoc rerun with a matched recipe and three seeds. On the 1,888 English rows that eot-bench v1.1 added, a post-hoc test shows the lead over SpokenWOZ again (+258 ms [105, 418]), mostly on accented turns; it cannot tell a pipeline effect from an advantage on agent-directed speech. NVT-Ext, trained only on outside data but selected on earlier eot-bench rows, is sixth of 16 systems on those new rows and fourth at 5% on all v1.1 English rows; its text models need about 250 ms of GPU time per new word, which the benchmark does not charge. Benchmark gains should be confirmed on calls recorded through another pipeline.

**Key findings**

- **Finding**: 用 eot-bench 自带语料训练的模型在 eot-bench 上对 SpokenWOZ 领先 +388 ms [86, 675]（5% 误切预算），但换到 4,303 轮独立客服对话 AppTek 后，对 task-call 语料的领先变成 −48 ms [−192, 13]，10% 预算下也只有 +47 ms [24, 79]。
- **Inference**: 训练与测试共享录音管线的收益难以迁移到另一套麦克风与切分规则，casual 与 meeting 语料在 5% 预算下还要落后 222 到 252 ms，说明榜单名次不等于真实部署收益。
- **Recommendation**: 选型端点检测模型时不要照搬公开 benchmark 排名，应在自有录音管线上按固定误切预算复测端点延迟；同时注意 NVT-Ext 在 eot-bench v1.1 新增的 1,888 条英文行上仅排 16 个系统中的第 6，且其文本模型每新增一个词要约 250 ms GPU 时间而 benchmark 并未计入。

**Key figures**

*Framework - Study design. The architecture and its in- puts are fixed; the training source changes, and with it the pause labels, the channel and, for four sources, the training schedule (Table 8). Ever*

![Benchmark Gains in End-of-Turn Detection Only Partly Transfer: Seven Training Sources Tested on Independent Calls - framework](res/2612.17185_framework.png)

*Result - On independent calls, task-call sources are at or below Smart Turn used as is at 5%; casual, meeting and synthetic sources are above it at 10%. Mean end-of-turn delay on 4,303 AppTek custome*

![Benchmark Gains in End-of-Turn Detection Only Partly Transfer: Seven Training Sources Tested on Independent Calls - result](res/2612.17185_result.png)

**Why this ranks #3**: 用同一架构（微调 Whisper-tiny 编码器融合 Smart Turn v3.2 分数）在 7 个训练源上做受控对比，并在 4,303 轮独立客服对话上检验迁移性，结论是 benchmark 增益只有一部分能跨录音管线迁移。

---

## 语音 LM 的 RL 与偏好优化 · `speech_rl` (2 papers)

2 篇全部 rel≥9，主线是「语音/音频模型上的 RL 后训练与蒸馏」。AudioMixdown 针对 2.2B 的 AudioX 分音效、器乐、背景音乐三个域各训一个多奖励专家（BGM 训 100 步、SFX 与器乐 300 步），再用路由式 on-policy 蒸馏回单一模型——同一感知属性在不同域方向相反，无法用共享加权奖励统一优化。WaveRL 用波形做师生公共接口，把冻结 TTS 教师的对数似然当声学奖励并用 GRPO 优化：Fun-Audio-Chat-8B 的 VStyle Overall 相对提升 8.4%、StepAudio2-mini 提升 9.1%，EmoAlign 从 35.80 升到 42.48；去掉语义奖励后共情分从 4.45 掉到 2.40。这一格 rel≥5 候选总共只有 4 篇，供给仍是硬瓶颈。

### 4. AudioMixdown: Specialize with Multi-Reward RL, Then Distill into One Video-to-Audio Generative Model

**arXiv**: [2612.16135](https://arxiv.org/abs/2612.16135) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `speech_rl` | **Tags**: duplex-speech, multi-reward-rl, video-to-audio, diffusion-rl, on-policy-distillation, reward-modeling, Georgia Institute of Technology | **Categories**: cs.CV, cs.SD | **Pages**: 20

**Authors**: Sichen Zhu; Leslie Famularo; Andrea Fanelli

**Affiliation**: Georgia Institute of Technology; Dolby Laboratories

**Abstract**

> Reinforcement learning (RL) with reward models improves pretrained image and video generative models, but a general-purpose video-to-audio (V2A) generative model must serve various audio domains that may disagree on what to reward. Some rewards apply to only one audio domain. A shared reward can be valued in opposite directions in different domains. Domains also need different amounts of RL training. We introduce AudioMixdown, a post-training recipe built on this observation and the final video-to-audio model it produces. We train one expert per audio domain from the same pretrained weights, each with diffusion RL on its own mix of general and domain-specific rewards, and keep a checkpoint at its own step. We then distill the domain experts into a single student model by routed on-policy distillation: the student generates its own samples and, at every sampler timestep, matches the velocity of the expert for each sample's domain. In our experiments, the distilled model preserves most of the experts' gains in their domains, resulting in a unified model that improves on the base model in every expert's audio domain. We apply the proposed recipe to AudioX for sound effects, instrument music, and background music video-to-audio generation, exploring an effective recipe to keep RL affordable on the 2.2B-parameter model. The resulting AudioMixdown model improves on its base model on almost every metric in each input mode, including metrics never used as rewards, and outperforms PrismAudio, the prior RL-trained video-to-audio model, on most evaluation metrics.

**Key findings**

- **Finding**: 三个域专家各自使用通用奖励加域内奖励，BGM 专家训练 100 步即停，SFX 与器乐音乐专家训练 300 步；单一联合 RL 跑法需要把所有奖励模型同时常驻显存，并要求所有域在同一停止步数收尾。
- **Inference**: 同一感知属性在不同音频域里可能方向相反——制作复杂度在孤立音效里是缺陷、在背景音乐里却是加分项，因此必须域内专门化后再蒸馏，而不能靠一个共享加权奖励统一优化。
- **Recommendation**: 做通用音频生成后训练时先按域拆专家并各自早停，再用路由式 on-policy 蒸馏回单一模型；评测时保留从未用作奖励的留出指标，避免只对着奖励项优化。

**Key figures**

*Framework - AudioMixdown: specialize, then distill. Step 1: one RL expert per audio domain, each trained from the same pretrained model on its own domain-specific data with its own mix of general and do*

![AudioMixdown: Specialize with Multi-Reward RL, Then Distill into One Video-to-Audio Generative Model - framework](res/2612.16135_framework.png)

*Result - Unwanted content on VidAudio-Bench (% of clips, lower is better), from the per-clip Qwen3-Omni judgments. Bar length: clips in which the judge hears any content type that should not be there*

![AudioMixdown: Specialize with Multi-Reward RL, Then Distill into One Video-to-Audio Generative Model - result](res/2612.16135_result.png)

**Why this ranks #4**: 针对 2.2B 参数的 AudioX 视频转音频模型，先按音效、器乐音乐、背景音乐三个域各训一个多奖励 diffusion RL 专家（BGM 专家训 100 步，SFX 与器乐专家训 300 步），再用路由式 on-policy 蒸馏合成单一模型，在 VidAudio-Bench 上多数指标优于底模并超过此前 RL 训练的 PrismAudio。

---

### 5. WaveRL: Reinforcement Learning for Expressive Speech Distillation in Large Audio Language Models

**arXiv**: [2612.18324](https://arxiv.org/abs/2612.18324) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `speech_rl` | **Tags**: duplex-speech, speech-expressiveness, grpo, audio-language-model, teacher-student-distillation, tts-teacher, Zhejiang University | **Categories**: cs.SD | **Pages**: 38

**Authors**: Tianle Liang; Chong Deng; Yifu Chen; Shengpeng Ji; Yijun Chen; Jingyu Lu; Qian Chen; Xiangang Li; Xiaoda Yang; Changhao Pan; Yangzhuo Li; Fan Zhuo

**Affiliation**: Zhejiang University; Token Foundry, Alibaba Group

**Abstract**

> Large Audio Language Models (LALMs) must not only generate semantically correct responses but also produce natural, appropriate, and expressive speech. However, compared with specialized text-to-speech (TTS) models, current LALMs still lag in acoustic expressiveness. Transferring specialized TTS capabilities to LALMs is therefore an important direction for improving speech expressiveness. On-policy distillation (OPD) offers a promising approach to this transfer by leveraging teacher feedback on the student's outputs. However, conventional token-level OPD relies on compatible output representations between teacher and student models. Since LALMs and specialized TTS models often employ different speech tokenizers and codebook structures, directly matching their output distributions is challenging. We propose WaveRL, a reinforcement learning framework that uses waveforms as a common interface to distill expressive speech generation capabilities from specialized TTS models into LALMs without requiring shared speech vocabularies or explicit token alignment. Specifically, WaveRL decodes student-generated speech into waveforms and encodes them using a frozen TTS teacher. Given the response text and target expressive conditions, the teacher computes the candidate speech's conditional log likelihood as an acoustic reward. We combine this reward with semantic rewards and speech quality constraints, and employ Group Relative Policy Optimization (GRPO) to optimize the student policy. Experiments on Fun-Audio-Chat-8B and StepAudio2-mini show relative improvements of 8.4\% and 9.1\% in VStyle Overall, and 5.6\% and 4.4\% in EchoMind VES, respectively, over their respective base models. VoiceBench results further show that WaveRL largely preserves general speech understanding and interaction capabilities while improving speech expressiveness.

**Key findings**

- **Finding**: WaveRL 在 Fun-Audio-Chat-8B 与 StepAudio2-mini 上把 VStyle Overall 分别提升到 4.14 与 3.49，EchoMind VES 分别相对提升 5.6% 与 4.4%；前者的 EmoAlign 从 35.80 升到 42.48，后者的 role play 从 2.19 升到 2.79。
- **Inference**: 去掉语义奖励后 VStyle Overall 降到 3.98 与 2.65，StepAudio2-mini 的共情分从 4.45 掉到 2.40，说明纯声学奖励会牺牲表达意图的落实，必须与语义奖励联合。
- **Recommendation**: 想把专用 TTS 的表现力搬进 LALM 时优先走波形桥接路线，避免要求师生共享语音词表或做 token 对齐；同时把静音片段排除在奖励聚合之外，否则高置信静音 token 会虚假抬高平均似然。

**Key figures**

*Framework - Overview of WaveRL and its comparison with conventional token level OPD. WaveRL bridges heterogeneous speech representations through waveforms and obtains token level conditional log probabi*

![WaveRL: Reinforcement Learning for Expressive Speech Distillation in Large Audio Language Models - framework](res/2612.18324_framework.png)

*Result - Reward changes under different durations of inserted silence for Qwen3-TTS and CosyVoice3.*

![WaveRL: Reinforcement Learning for Expressive Speech Distillation in Large Audio Language Models - result](res/2612.18324_result.png)

**Why this ranks #5**: 用波形做师生之间的公共接口，把冻结 TTS 教师对候选语音的条件对数似然当作声学奖励，并用 GRPO 优化 LALM：在 Fun-Audio-Chat-8B 与 StepAudio2-mini 上 VStyle Overall 相对提升 8.4% 与 9.1%，EchoMind VES 相对提升 5.6% 与 4.4%。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- duplex_speech axis final count: 5
- Wild-cards in this axis: 0
- Figure assets: 2026-12-14/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-14_duplex_speech_entry.md`.
