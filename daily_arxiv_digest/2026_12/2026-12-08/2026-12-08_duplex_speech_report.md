# Mine Arxiv Daily Digest - 2026-12-08 (全双工语音与语音 LM Axis, 8 papers)

**Generated**: 2026-12-08 23:00 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-12-05,2026-12-06,2026-12-07 (announced 2026-12-08 01:00 UTC)

**Batch window**: 2026-12-04T19:00:00Z .. 2026-12-07T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: duplex_speech (8 papers, base 12, cap 20)

**Directions**: duplex_speech_core (7), speech_rl (1)

**Selection**: 8 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 全双工 / 实时 / 流式语音语言模型、speech-to-speech 语音助手、TTS / 语音克隆 / 语音转换，以及语音大模型的 RL 与奖励模型

**Wild-card**: 0 篇 —— duplex_speech_core 66 篇够格候选但 rel≥9 只有 7 篇、speech_rl 的 rel≥5 候选仅 4 篇，供给本身就不足；按「让出而不是被填充」的口径，缺的 4 个名额让给其他轴，没有一篇靠邻接选题补位。

本轴 8 篇 vs 基准 12，缺 4 个名额，是连续第 8 轮供给不足，但比上一份日报的 2 篇翻了两番。duplex_speech_core 有 66 篇够格候选但 rel≥9 只有 7 篇，speech_rl 的 rel≥5 候选总共 4 篇、rel≥9 只有 1 篇。这一格的恢复靠的是新批次里出现了真正的语音 RL 论文（Spero-1 的 anchored DPO 加 online Dr. GRPO）。

---

## 全双工语音与语音 LM · `duplex_speech_core` (7 papers)

7 篇里最尖锐的是评测：AudioAgentBench 固定音频轨迹评测多轮实时语音 agent，7 个系统 420 次会话、14,907 轮判定，动作轮工具调用准确率最高只有 61.4%；AV-DuplexBench 按助手状态、线索模态与期望行为构成 2×2×2 分类、实例化 9 个交互任务与 845 段音视频，指出实时系统在说话时用视觉流 grounding 这一环薄弱。压缩与预训练：CA2D 把学习式压缩搬到复数 STFT 的二维时频场，69M 参数单模型覆盖 16/24/48kHz，约 800bps 质量可比或优于 BigCodec；Caesura 用约 96k 小时无文本对话语音预训练 515M 语音 LM。效率：MSMTP 让解码器在声学历史缺失处也预测下一个真 token，训练仅 116 GPU 小时、加速 1.34 到 1.77 倍；VoXtream3 把 32 个码本压到每帧 4 步，103.3k 小时训练下说 80 语种、11 倍实时。

### 1. AudioAgentBench: Evaluating Multi-Turn Voice Agents on Real-World Tasks

**arXiv**: [2612.04598](https://arxiv.org/abs/2612.04598) | **Score**: 9.0 (relevance 9 x 0.7 + quality 9 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, voice-agent-benchmark, tool-use, multi-turn, error-cascading, turn-level-diagnostics, Intelligence Company | **Categories**: cs.AI | **Pages**: 19

**Authors**: Gardenia Liu; Yi-Hao Peng; Kamryn Ohly; Oliver Johansson; Hileamlak Yitayew; Jaden Zhang; Grace Li

**Affiliation**: The Intelligence Company

**Abstract**

> Realtime voice agents increasingly support appointment scheduling, grocery orders, and event planning. Reliable deployment requires accurate listening, grounded tool use, state tracking, knowledge base access, and recovery from user corrections. Existing benchmarks often score final database state or per-call tool accuracy, obscuring cascading errors. We introduce AudioAgentBench, a fixed-trace benchmark with six multi-turn tasks, 221 turns of prerecorded audio, golden tool calls, tool schemas, knowledge bases, and matched TTS and human-recorded variants. Fixed audio traces enable reproducible turn-level evaluation across tool use, state tracking, ambiguity handling, knowledge grounding, and instruction following. An LLM judge compares model outputs against golden tool calls, task state, and knowledge bases, using realignment and penalty absorption to avoid double-counting cascading errors. We evaluate seven realtime voice agent systems across 420 continuous session runs. The top model achieves an 80.3% average pass rate, but the top four models have overlapping 95% confidence intervals, and no model leads on more than two tasks. Across 408 runs and 14,907 judged turns, tool use accuracy on action-bearing turns peaks at 61.4% and drops to 32.3% on a confusable-name scheduling task. Errors cascade by up to 3.15x in stateful tasks, and tool use accuracy on a 30-turn grocery task falls by 40.5 percentage points between halves. Scoring only action-bearing turns reduces apparent tool use accuracy by 22-44 percentage points across models. Additional text/ASR and open-weight audio baselines also exhibit an action bottleneck. AudioAgentBench identifies action, state, and recovery failures that final success metrics obscure.

**Key findings**

- **Finding**: 七个实时语音系统在 420 场连续会话上的领先者平均通过率为 80.3%（95% CI ±2.3），前四名相差在 3.2 个点以内且置信区间重叠；带动作轮的 tool use 准确率最高 61.4%（GPT Realtime），在 25 轮的 AppointmentBench 上跌到 32.3%。
- **Inference**: 会话长度本身解释不了退化——30 轮杂货任务的 tool use 在前后半段掉 40.5 个点、状态跟踪掉 40.4 个点，75 轮的会议任务只掉 11.5 个点还涨了 6.4 个点；差别在于杂货任务几乎每轮都在改同一辆购物车，一次错单就污染下一轮，级联放大倍数达 3.15×。
- **Recommendation**: 评测多轮语音 agent 时按「带动作轮单独计分」并保留跨轮 realignment 与条件吸收规则，否则朴素打分会把 tool use 虚高 22–44 个点（Ultravox +23.1、GPT +22.4、Nova +33.4、GLM +44.0），顺带把强弱模型的差距一起抹平。

**Key figures**

*Framework - Evaluation pipeline. Each run uses original text, prerecorded audio, or an ASR transcript. The harness records responses and tool events. The judge compares them with reference answers and e*

![AudioAgentBench: Evaluating Multi-Turn Voice Agents on Real-World Tasks - framework](res/2612.04598_framework.png)

*Result - Realignment credits Turn 13’s late call and preserves Turn 12’s missed action. The state error at Turn 14 absorbs the later accurate “no record found” replies, but does not absorb fabricated*

![AudioAgentBench: Evaluating Multi-Turn Voice Agents on Real-World Tasks - result](res/2612.04598_result.png)

**Why this ranks #1**: 它是 duplex_speech_core 里第一个把实时语音 agent 的失败定位到「哪一轮、哪一维」而不是只看最终数据库状态的基准：六个多轮任务、221 轮预录音频配黄金工具调用与知识库，七个实时语音系统跑 420 场连续会话（210 场 TTS、210 场真人录音），共 14,907 个被判分轮次；它给出三个可核对的硬结论——领先模型平均通过率 80.3%，但前四名相差 3.2 个点以内且 95% 置信区间互相重叠，没有任何模型在六个任务里领先超过两个；带动作轮的 tool use 准确率最高只有 61.4%，在 25 轮的牙医预约任务上掉到 32.3%；按前后半段对比，30 轮杂货任务 tool use 掉 40.5 个点而 75 轮会议任务只掉 11.5 个点——退化由状态拓扑而不是对话长度决定。

---

### 2. 2D Learned Speech Compression with Content-Adaptive Time-Frequency Modeling

**arXiv**: [2612.04940](https://arxiv.org/abs/2612.04940) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, neural-audio-codec, learned-image-compression, time-frequency, entropy-coding, multi-rate, School of Information Science and | **Categories**: eess.AS | **Pages**: 19

**Authors**: Yuhan Liu; Jun Xu; Fengxi Zhang; Zhengxue Cheng; Li Song

**Affiliation**: School of Information Science and Electronic Engineering, Shanghai Jiao Tong University

**Abstract**

> Neural speech codecs often compress speech into a one-dimensional sequence, making it difficult to model time and frequency explicitly across sampling rates. We introduce CA2D, a codec that applies learned image compression to the two-dimensional time-frequency field of a complex short-time Fourier transform. CA2D organizes tokens according to local content, stabilizes entropy skipping, and merges coded streams into a compact bitstream. A single 69M-parameter model processes speech at 16, 24, and 48 kHz without sampling-rate-specific branches. At around 800 bps, CA2D achieves quality comparable to or better than BigCodec (159M parameters, 1040 bps). At 48 kHz, its quality is comparable to that of FlowDec operating at 6 kbps.

**Key findings**

- **Finding**: CA2D 用 69M 参数的单一模型覆盖 16/24/48 kHz，约 800 bps 时质量达到或超过 159M 参数、1040 bps 的 BigCodec；48 kHz 下 978 bps 的 ViSQOL-A 4.154、2fmodel 52.91 超过 FlowDec 在 3–7.5 kbps 的所有工作点，MUSHRA 十名听者给出 16 kHz 92.50（隐藏参考 92.42）、48 kHz 93.39。
- **Inference**: 把频率抬成与时间并列、间距恒定的空间轴，采样率变化就退化成频率轴分辨率变化，同一套权重因此能覆盖多倍带宽；反观 1D 编解码器把频率折叠进表示相关的维度，改采样率必然引发频率扭曲，连带共振峰与带宽整体偏移。
- **Recommendation**: 做极低码率或需要跨采样率的统一编解码时，先把信号搬到二维时频场再做学习压缩，并把熵跳过改成「训练期全似然、编比特率时才跳」——复现 ECC 时发现掩码似然下关掉跳过会让码率从约 3 kbps 暴涨到 23 kbps 以上，全似然训练直接消除该失效。

**Key figures**

*Framework - From 1D sequence compression to 2D time-frequency learning. The scalable F-axis lets CA2D unify multi-rate audio compression in one model, achieving lower bitrate at higher quality.*

![2D Learned Speech Compression with Content-Adaptive Time-Frequency Modeling - framework](res/2612.04940_framework.png)

*Result - Overall architecture of the proposed 2D learned speech compression framework.*

![2D Learned Speech Compression with Content-Adaptive Time-Frequency Modeling - result](res/2612.04940_result.png)

**Why this ranks #2**: 它把语音编解码从「一维时间序列」改写成「时间-频率二维场」上的学习图像压缩：复数 STFT 的对数幅度、实部、虚部三通道成为显式空间轴，采样率只改变频率轴分辨率而不改模型结构，于是 69M 参数的单一模型直接覆盖 16/24/48 kHz 而不需要按采样率分支；关键数字是它在约 800 bps 就达到或超过 159M 参数、1040 bps 的 BigCodec，48 kHz 下 978 bps 的 ViSQOL-A 4.154 与 2fmodel 52.91 超过 FlowDec 在 3–7.5 kbps 的全部工作点，十名听者的 MUSHRA 在 16 kHz 给到 92.50（隐藏参考 92.42）、48 kHz 给到 93.39；它还顺手修掉了熵编码的算法规缺陷——原始 11 路算术流每路带 32-bit 头，在 2.55 秒 16 kHz 语音上是 138 bps、占 1 kbps 码流的 13.8%，合并成单流 8-bit 头后降到约 3.14 bps。

---

### 3. Learning to Speak Before Learning to Read: Conversational Speech Pretraining for Text-to-Speech

**arXiv**: [2612.05410](https://arxiv.org/abs/2612.05410) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, text-to-speech, speech-pretraining, conversational-speech, codec-token-model, naturalness, Manifestro | **Categories**: cs.CL, eess.AS | **Pages**: 18

**Authors**: Bagzhan Karl

**Affiliation**: Manifestro

**Abstract**

> Most text-to-speech systems are trained on read speech and sound like it: even, clean and a little too perfect. People talking to each other pause, hesitate, speed up and change pitch, and these habits are learned most easily from conversation, which rarely comes with transcripts. We present Caesura, an English text-to-speech model built in two stages. First, a 515M speech language model is pretrained without any text on about 96k hours of conversational speech, as Mimi codec tokens. Second, the same model is taught to read: the script, a voice prompt and an optional turn of the other speaker are placed before the target speech in one sequence, and the model is fine-tuned on 7,053 hours of transcribed speech. New inputs start at zero, so fine-tuning begins exactly from the pretrained model. With equal reading budgets, starting from the pretrained model gives a validation loss 0.19 nats lower on the first codebook and 0.86 nats lower on the acoustic codebooks than starting from scratch, and predicted naturalness (UTMOS) 0.9 higher, although single takes are not read more accurately. We find that text normalisation, not phoneme input or model changes, fixes most reading errors on hard words; that the model reads with a tempo close to real speech and adds fillers on its own; and that the voice prompt is used strongly while the other speaker's turn is hardly used, so the reply does not yet take its manner from it. A manner level from calm to lively, with guidance at inference, sets how many fillers the model adds. On a 30-text comparison set, with the best of five takes chosen by a different recogniser than the scoring one and no manner level, Caesura reaches a word error rate of 0.016 (0.025 with a single take), against 0.014 and 0.002 for single takes of two commercial systems, at the same speaking rate. Code and weights are released under Apache-2.0.

**Key findings**

- **Finding**: 515M 参数的文本自由语音 LM 预训练约 96k 小时对话语音（Mimi 32 个码本取前 8、12.5 Hz），再用 7,053 小时转写语音做前缀式朗读微调；等预算下比从零训练第一码本验证 CE 低 0.19 nats、声学码本低 0.86 nats（3.80 对 4.66），UTMOS 高 0.9。
- **Inference**: 对话语音里的停顿、语气词、语速变化属于「声学先验」而不是「读音知识」，无文本预训练正好把这部分先验单独学进来，所以微调时省下的是韵律与节奏；难词准确率仍得靠文本规范化来补，hard recall 从 0.54–0.64 提到 0.81。
- **Recommendation**: 做 TTS 时把「先学怎么说话、再学怎么读」拆成两段，并把朗读错误先查文本规范化而不是换音素前端；选型时注意它在 30 句比较集上 best-of-5 的 WER 为 0.016（单次 0.025），而两个商用系统单次分别是 0.014 与 0.002。

**Key figures**

*Framework - The speech language model. For each frame, a looped temporal transformer reads the sum of the frame’s 8 codebook embeddings: two prelude layers, a core of four layers applied four times (an*

![Learning to Speak Before Learning to Read: Conversational Speech Pretraining for Text-to-Speech - framework](res/2612.05410_framework.png)

*Result - Reading as a prefix language model. Audio pieces are Mimi codes (8 codebooks, 12.5 Hz) and enter the pretrained model as in pretraining; text positions take a token embedding, to which a zer*

![Learning to Speak Before Learning to Read: Conversational Speech Pretraining for Text-to-Speech - result](res/2612.05410_result.png)

**Why this ranks #3**: 它回答的是「朗读像不像人话」这个被读语音语料掩盖的问题：先在没有文本的条件下用约 96k 小时对话语音预训练一个 515M 的语音 LM（Mimi 前 8 个码本、12.5 Hz），再用 7,053 小时转写语音教它朗读，等预算对照下从预训练起步比从零训练在第一码本上验证交叉熵低 0.19 nats、声学码本上低 0.86 nats（3.80 对 4.66），UTMOS 在 30 句比较集上高 0.9（3.76 对 2.84）；但它诚实地说明预训练买到的是「自然度」而不是「单次朗读更准」——预训练版的 30 句里有 5 句单次采样直接撞上帧上限，从零训练的一句都没有。

---

### 4. EmoPilot: Label-Free Emotion Cue Prediction for Zero-Shot Text-to-Speech

**arXiv**: [2612.05671](https://arxiv.org/abs/2612.05671) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, emotion-control, zero-shot-tts, prompt-retrieval, label-free, speaker-prompt, University of Zurich | **Categories**: eess.AS | **Pages**: 7

**Authors**: Yiyang Chen; Tianze Xu; Aref Farhadipour; Sergio Burdisso; Pawel Cyrta; Volker Dellwo; Srikanth Madikeri; Ricard Marxer; Petr Motlicek

**Affiliation**: University of Zurich; Idiap Research Institute; Stenograf; CNRS, ILLS & LIS, Université de Toulon

**Abstract**

> Modern zero-shot text-to-speech (TTS) systems can clone a speaker from a short reference prompt. Yet expressive emotional control still relies on a suitable emotion prompt manually provided by the user, which is labor-intensive for long-form generation where each sentence may require a different emotional delivery. Existing automatic attempts reduce manual prompting by mapping text to symbolic emotion labels; however, this label-based abstraction can collapse subtly different emotional deliveries into the same category. We propose EmoPilot, a family of label-free systems that predict TTS backend emotion embeddings from target text alone or together with a speaker prompt. The predictors learn from paired audio embeddings without explicit emotion-category or Valence-Arousal-Dominance (VAD) annotation targets. The predicted embeddings support audio-prompt retrieval or direct latent conditioning. On MSP-Podcast with IndexTTS2, our best label-free retrieval system achieves 0.81 prompt-level cosine similarity (Prompt-CoS) and 3.42 generation mean opinion score (G-MOS), approaching the 3.67 G-MOS upper bound obtained with the ground-truth emotion prompt. Label-free prediction thus offers scalable emotional expressiveness for long-form TTS.

**Key findings**

- **Finding**: 在 MSP-Podcast 96 句平衡测试集与 148,911 条说话人无关检索池上，无标签的 L0-RET-TTF 取得 Prompt-CoS 0.81±0.14、G-MOS 3.42±0.23，L0-DIR-TTF 的 Gen-CoS 0.77、G-MOS 3.43；真值情绪提示的上界是 G-MOS 3.67、Gen-CoS 0.84，显式 VAD 检索只有 0.66 与 2.56。
- **Inference**: 把文本映射到离散情绪标签或 VAD 会把细微情绪差异压成同一类，而直接在后端嵌入空间回归可以让提示保持可审计、可替换；标签式预测一旦出错反而会把检索带偏——只用说话人提示的 IndexTTS2 基线 Gen-CoS 已有 0.64、G-MOS 2.90，高于自动 VAD 路由的 0.55 与 2.13。
- **Recommendation**: 长文本情感 TTS 不要让用户逐句选情绪提示，改成预测后端情绪嵌入再检索或直接条件化；注意说话人身份信号在 IndexTTS2 嵌入里很弱（Speaker-ID top-1 仅 0.38%，随机基线 0.05%），检索池覆盖不到目标情绪时上限仍受限于池子。

**Key figures**

*Framework - Inference overview of EmoPilot. Given target text B and speaker prompt A, EmoPilot predicts a target-side emotion cue ˆeB, which is used either to retrieve prompt X⋆or to provide direct latent*

![EmoPilot: Label-Free Emotion Cue Prediction for Zero-Shot Text-to-Speech - framework](res/2612.05671_framework.png)

**Why this ranks #4**: 它把「长文本 TTS 每句都要手工挑情绪提示」变成自动预测，而且不经过离散情绪标签：预测器直接输出 TTS 后端的情绪嵌入空间（IndexTTS2 的 1,280 维），用冻结的 Qwen3-Embedding-0.6B 文本向量做监督，预测结果既可拿去检索音频提示也可直接作隐变量条件；在 MSP-Podcast 96 句平衡测试集与 148,911 条说话人无关的检索池上，最佳无标签检索系统 Prompt-CoS 达 0.81、G-MOS 3.42，逼近用配对真值录音当情绪提示的 3.67 上界，而显式 VAD 路由只有 0.66 与 2.56。

---

### 5. Fast Training, Faster Inference: Mask-Driven Multi-Token Prediction for Speech LLMs

**arXiv**: [2612.06192](https://arxiv.org/abs/2612.06192) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, multi-token-prediction, speech-llm, masked-training, decoding-speedup, kv-cache, Chinese University of Hong Kong | **Categories**: cs.AI, eess.AS | **Pages**: 16

**Authors**: Haoning Xu; Zhaoqing Li; Shuang Liu; Huimeng Wang; Youjun Chen; Wenqian Cui; Jiajun Deng; Tianzi Wang; Wang Geng; Xiang Wen; Xunying Liu

**Affiliation**: The Chinese University of Hong Kong; Tencent Hunyuan; Huawei Technologies

**Abstract**

> Speech language models encode a few seconds of audio as hundreds of acoustic tokens. Predicting several tokens in one forward pass can shorten synthesis, but inserting extra prediction positions during training leaves less room for real speech in each sequence. We introduce Mask-Driven Speech Multi-Token Prediction (MSMTP), which replaces contiguous spans of speech tokens with masks at their original positions. The decoder learns to predict the next real token even where part of its acoustic history is missing. At inference, its native output head predicts up to K+1 tokens from the final real position and K appended masks. The decoder commits those predictions directly and removes the masks from its cache. On VocalNet-8B, four epochs took 116 GPU-hours for MSMTP, 161 for the TiDAR speech adaptation and 467 for the YLKF adaptation (seed 2026). On SEED-TTS English and Chinese, generating up to three speech tokens per forward pass (K=2) accelerated waveform synthesis by 1.34-1.77x over matched autoregressive baselines on an NVIDIA H800. English word and Chinese character error rates rose by 0.25 and 0.10 percentage points on CosyVoice 2, respectively, and by 1.23 and 1.38 points on CosyVoice 3. Mean naturalness scores from five listeners ranged from 4.40 to 4.95 out of five at this setting. MSMTP thus combines lower training cost with faster speech generation in a single model, without a separate draft model or verification stage.

**Key findings**

- **Finding**: VocalNet-8B 上四个 epoch，MSMTP 用 116.04 GPU 小时、WER 2.816%，TiDAR 160.61 小时、3.012%，YLKF 467.35 小时、3.285%；单步能容纳的最大真实语音 token 分别是 9,500、4,700 与 1,581，前一半历史被随机 token 污染后 MSMTP 仍保有干净准确度的 53%，两个扩展布局各只有 43%。
- **Inference**: 扩展式 mask 布局把训练序列拉到 2× 或 6×，既摊薄了每条序列里的真实语音又把可容纳上下文砍到三分之一以下；而原地替换让模型始终在「原长度、位置不变」的序列上训练，等于免费获得对残缺声学历史的鲁棒性。
- **Recommendation**: 要给语音 LM 与 TTS 加速时优先做原地 mask 的多 token 预测，并按识别误差一起选 K——CosyVoice 3 英文 WER 从 1.643% 升到 2.872%、中文 CER 从 1.211% 升到 2.595%，K=0 到 K=2 之间新增的 632 处编辑里有 362 处是插入。

**Key figures**

*Result - Comparison of training mask strategies for a block with three probes: (a) YLKF (Samragh et al. 2025) uses global causal attention with a 4× sequence expansion. (b) TiDAR (Liu et al. 2025b) u*

![Fast Training, Faster Inference: Mask-Driven Multi-Token Prediction for Speech LLMs - result](res/2612.06192_result.png)

**Why this ranks #5**: 它解决语音 LM 加速里一个被忽略的代价：为了多 token 预测而插 mask 会把训练序列撑长、挤掉真实语音；MSMTP 把连续语音 token 原地替换成 mask，序列长度保持 1×，推理时只用原生头一次提交最多 K+1 个 token，既不需要草稿模型也不需要验证阶段。在 VocalNet-8B 上四个 epoch 只要 116 GPU 小时（TiDAR 161、YLKF 467），WER 2.816 对 3.012 与 3.285；K=2 时 CosyVoice 2 与 CosyVoice 3 的端到端加速分别是 1.71–1.77 倍与 1.34–1.45 倍。

---

### 6. VoXtream3: Efficient Streaming Multilingual TTS

**arXiv**: [2612.07804](https://arxiv.org/abs/2612.07804) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, streaming-tts, multilingual, ipa-phoneme, mixture-of-gaussians, codec-tokenizer, Speech | **Categories**: cs.CL, cs.LG, cs.SD, eess.AS | **Pages**: 23

**Authors**: Nikita Torgashov; Gustav Eje Henter; Gabriel Skantze

**Affiliation**: Department of Speech, Music and Hearing, KTH Royal Institute of Technology

**Abstract**

> We present VoXtream3, a zero-shot text-to-speech (TTS) model that speaks 80 languages and streams both its text input and its audio output. It extends the full-stream VoXtream models in two ways. First, a hybrid head generates the 32 codebooks of the Mimi codec in four steps per frame, three autoregressive steps and one mixture-of-Gaussians step that predicts the continuous latent of the remaining 28 codebooks, instead of one autoregressive step per codebook. Second, text is represented by phonemes of the International Phonetic Alphabet rather than by subwords: every phoneme is decomposed into a root and its stress, length, tone and articulation attributes, so that 157 root phonemes are shared by all languages, and a language embedding is added to every phoneme. Trained on 103.3k hours of speech, against 0.6M to more than 10M hours for comparable systems, VoXtream3 is competitive with much larger models on English, Chinese, multilingual and cross-lingual zero-shot benchmarks, and its character error rate is below 10% in 71 of the 72 FLEURS languages it was evaluated on. It generates speech 11 times faster than real time with a first-packet latency of 20 ms on a consumer GPU, runs in real time on a single CPU core, and keeps both intelligibility and the voice of the prompt over several minutes of speech. The code https://github.com/herimor/voxtream and the model https://huggingface.co/herimor/voxtream3 are available.

**Key findings**

- **Finding**: 混合头把 Mimi 的 32 个码本从 31 步自回归降到 4 步（三步 AR + 一步 MoG 直接预测剩余 28 个码本的连续潜变量），去掉 59M 参数、可训练参数从 514M 降到 456M；103.3k 小时训练、覆盖 80 种语言，FLEURS 上 66 种语言 CER ≤5%、71 种 <10%。
- **Inference**: Mimi 前四个声学码本承载了 89% 的能量，所以把离散采样只留给最关键的前几个码本、其余用连续潜变量一次性拟合，既保住了需要采样的层次，又免掉 28 张码本嵌入表的参数量与串行步数。
- **Recommendation**: 做端侧或与 LLM 同机的流式 TTS 时优先看「首包延迟 + 实时率 + 码本步数」而不是参数量——它 20 ms 首包、RTX 3090 上 11 倍实时、单 CPU 核 4 倍实时，长文本上 LibriSpeech-Long 的 WER 为 1.63% 且说话人相似度在三分半内基本不漂。

**Key figures**

*Framework - Architecture of VoXtream3. The Phoneme Transformer encodes the phoneme stream; the Temporal Transformer predicts the semantic and the duration token of every frame (inset A: the monotonic al*

![VoXtream3: Efficient Streaming Multilingual TTS - framework](res/2612.07804_framework.png)

**Why this ranks #6**: 它同时解决多语言覆盖与流式延迟两头的问题：文本侧用分解式 IPA 词表（157 个根音素、3 个重音、1 个长度、17 个声调、16 个次级发音标记，共 210 个嵌入向量）覆盖 80 种语言 99.9% 以上的音素 token，音频侧把 Mimi 的 32 个码本从 31 步自回归压到 4 步（三步 AR + 一步 K=1024 的高斯混合直接预测剩余 28 个码本的连续潜变量），用 103.3k 小时训练出 0.47B 参数模型；数字是 FLEURS 72 种语言里 66 种 CER ≤5%、71 种 <10%，RTX 3090 上 11 倍实时、首包延迟 20 ms，8-bit 版本在 M4 单核上也有 4 倍实时。

---

### 7. AV-DuplexBench: Benchmarking Interaction Dynamics in Full-Duplex Audio-Visual Dialogue

**arXiv**: [2612.11004](https://arxiv.org/abs/2612.11004) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, full-duplex, audio-visual-dialogue, turn-taking, benchmark, behavior-preservation, Gaoling School of Artificial Intelligence | **Categories**: cs.CL | **Pages**: 17

**Authors**: Yijing Chen; Shaojie Zhang; Kaipeng Huang; Wenhui Tan; Ruoceng Zhang; Xin Cheng; Kaisi Guan; Pei Fu; Jian Luan; Ruihua Song

**Affiliation**: Gaoling School of Artificial Intelligence, Renmin University of China; MiLM Plus, Xiaomi Inc.

**Abstract**

> Natural human-AI interaction in real-world settings is inherently audio-visual and full-duplex: whether speaking or silent, an assistant must continuously integrate incoming audio and visual streams to determine when to change its behavior and when to preserve it. However, existing benchmarks capture only partial interaction dynamics and lack a unified evaluation of both behavioral change and preservation across assistant states and cue modalities. To address this gap, we introduce AV-DuplexBench, a unified benchmark for full-duplex audio-visual interaction. AV-DuplexBench organizes interactions along three orthogonal dimensions: assistant state (speaking vs. silent), cue modality (audio vs. visual), and expected behavior (change vs. preserve), forming a 2x2x2 taxonomy. These eight combinations are further instantiated into nine interaction tasks across 845 curated audio-video clips. Across these tasks, our benchmark employs task-specific metrics to evaluate whether an assistant appropriately changes or preserves its behavior, and aggregates paired change-and-preservation performance via harmonic means into an overall interaction score. Comprehensive evaluations of existing real-time audio-visual interaction systems reveal substantial performance gaps: current models struggle to ground interaction decisions in continuous visual streams, especially while they are speaking, and fail to balance timely behavior change with robust behavior preservation. We hope AV-DuplexBench facilitates the development of more natural and capable full-duplex audio-visual interaction assistants.

**Key findings**

- **Finding**: AV-DuplexBench 含 845 段约 90 秒片段（Ego4D 448 段加网络视频 397 段，约 21 小时），覆盖九个任务；在 13 个系统上最佳总体交互分只有 51.8（Moss-live），说话态下视觉线索的调和均值仅 14.2 而音频线索 66.3，静默态则是 16.4 对 55.1。
- **Inference**: 级联系统用外部 VAD 停播并对任何语音活动起新轮次，因此改变分高而保持分低，典型落在 Cg 大于 Pg 的一侧；端到端模型反过来更会保住当前回答却漏掉真实打断，而视觉线索在说话时几乎失效——13 个系统里有 9 个在静默视觉态的主动响应率 PRR 不超过 15.0%，伴随 51.0–95.0% 的误触发率。
- **Recommendation**: 评测全双工系统时务必同时算改变与保持并用调和平均合成，否则偏保守或偏激进的一方都能拿高分；另外说话态的视觉感知明显更难，同一批系统从静默视觉态的 30.0–54.8 换到说话视觉态的 13.3–28.0，调和均值掉了 1.6–3.1 倍。

**Key figures**

*Framework - Illustration of the three orthogonal interaction dimensions in AV-DuplexBench, exemplified by the Visual Interruption task. Given an initial spoken request containing a visually conditioned*

![AV-DuplexBench: Benchmarking Interaction Dynamics in Full-Duplex Audio-Visual Dialogue - framework](res/2612.11004_framework.png)

*Result - Temporal dynamics of the nine interaction tasks in AV-DuplexBench.*

![AV-DuplexBench: Benchmarking Interaction Dynamics in Full-Duplex Audio-Visual Dialogue - result](res/2612.11004_result.png)

**Why this ranks #7**: 它把全双工交互拆成三条正交维度——助手状态（说话/静默）、线索模态（音频/视觉）、期望行为（改变/保持），构成 2×2×2 分类下的九个任务、845 段约 90 秒的音视频片段，并给每个任务配指标、再把「改变分」与「保持分」用调和平均合成总分；评测 13 个现有实时音视频交互系统后，最佳总体交互分只有 51.8，且 13 个系统在说话态下的视觉线索调和均值只有 14.2，而音频线索是 66.3，静默态则是 16.4 对 55.1。

---

## 语音 LM 的 RL 与偏好优化 · `speech_rl` (1 papers)

本轮 1 篇，也是这一 direction 连续第 4 轮后第一次回到非零：候选池里 primary 落在 speech_rl 的够格候选（rel≥5）总共 4 篇，但 rel≥9 只有 1 篇——Spero-1 用 anchored DPO（5 步）加 online Dr. GRPO（60 步）做零 MOS 后训练，硬缺陷降 35.3% 与 46.7%、Whisper WER 降 32.5% 与 36.4%、Design Arena 以 1,437 Elo 排第一。另 3 篇是 rel8、rel8 与 rel5（Janus-Talker 的 EmoGRPO、空间声学工具的 GRPO、R²Sing 歌唱克隆的奖励引导采样），按优先级排在 60 篇 rel≥9 之后。

### 8. Spero-1: An open-weight English text-to-speech system with zero-MOS post-training, defect-gated synthesis, and lossless Triton serving

**arXiv**: [2612.08475](https://arxiv.org/abs/2612.08475) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `speech_rl` | **Tags**: duplex-speech, tts-post-training, grpo, dpo, zero-mos, serving-engine, PatientDesk AI | **Categories**: cs.CL, cs.SD | **Pages**: 60

**Authors**: Sezgin Saygili; Emre Kaplaner; Oncel Ozgul; Fikri San Koktas

**Affiliation**: PatientDesk AI

**Abstract**

> Spero-1 is an open-weight English text-to-speech system released under Apache-2.0 with its full serving stack. It pairs Qwen3-TTS-12Hz-1.7B-Base with 38.5M-parameter rank-32 LoRA adapters and 2,048-d speaker tags for two US English voices, spero-f1 and spero-m1, synthesizing 24 kHz speech at 12.5 Hz across 16 codebooks. Before training, a pre-registered validation showed that a five-judge reference-free MOS panel went 1 of 13 against human Elo on same-voice commercial upgrades and tracked voice identity rather than acoustic quality. We therefore trained and selected Spero-1 without any learned MOS predictor. Starting from a zero-training WiSE-FT anchor (alpha = 0.50) that breaks the supervised fade-versus-identity Pareto wall, we post-trained spero-f1 with anchored DPO (5 steps) and spero-m1 with online Dr. GRPO (60 steps) in 6.65 H100-hours using strictly physical and dual-ASR rewards. On 112 held-out prompts (single pass, before best-of-6), hard defects drop 35.3% and 46.7%, Whisper WER drops 32.5% and 36.4%, long-passage fade drops 38.8% and 23.8%, and yes/no question rise reaches +2.23 and +4.37 semitones. At inference time, a lossless BF16 Triton engine collapses 640 CUDA graphs to 2, running 6-stream heterogeneous sampling with an in-batch text normalizer, batched parallel defect gating, zero-MOS physical prosody reranking, and Theil-Sen gain riding at 2.85-3.74x real time on RTX PRO 6000 Blackwell and 152 ms streaming TTFA (91.7x RT at 104 ms p50 across 36 MPS workers on 6xH200). On Design Arena Audio Realism (December 4, 2026), Spero v1 ranks #1 among TTS models at 1,437 Elo (32 below human speech; snapshot caveats in Section 11). We also report negative results on continued pretraining, four direction routes, and a detector flagging 20.05% of Emilia-YODAS English (25/25 blind precision).

**Key findings**

- **Finding**: 预注册的五评委零权重 MOS 面板在 Google 同音色阶梯上以 10,000 个片段只与人类 Elo 一致 1/13（预注册门槛 11/13），13 组里 12 组方向相反；作者因此在评测、RL 奖励与推理重排中彻底不用学习式 MOS，只用物理声学与双 ASR，f1 用锚定 DPO 5 步、m1 用在线 Dr. GRPO 60 步，合计 6.65 H100 小时。
- **Inference**: 无参考 MOS 预测器奖励的是旧合成语料上学来的平滑、低方差录音室质感，会惩罚现代英语 TTS 里人类偏好的音高起伏、微停顿与气声；它们主要在跟踪音色身份——公共榜单上自有音色溢价平均 +59.9 Elo，Provider 与 Controlled 两个榜之间还差 105.8 Elo，用这类分数当奖励等于奖励掉词与削波。
- **Recommendation**: 给语音模型做 RL 前先做一次预注册的「自动裁判对人类 Elo」对齐检验，并改用可验证的物理量（强制对齐停顿、pyworld F0、双 ASR 词错）构造奖励；该文的 27 项缺陷门在 ECAPA 身份守则下 0/2,012 误报，24 句生产集硬缺陷降到 0/24，中位段落衰减从 12.1 降到 4.1 dB。

**Key figures**

*Framework - Spero-1 turns raw English text into 24 kHz speech via two-graph BF16 Triton decode, six-stream defect-gated synthesis, and zero-MOS prosody selection. Shown with the measured 24 kHz spectrogr*

![Spero-1: An open-weight English text-to-speech system with zero-MOS post-training, defect-gated synthesis, and lossless Triton serving - framework](res/2612.08475_framework.png)

*Result - The Spero-1 engineering lifecycle: shipped spine versus closed dead ends. Every stage on the cobalt main spine passed a pre-registered gate before entering the Apache-2.0 release. Four coral*

![Spero-1: An open-weight English text-to-speech system with zero-MOS post-training, defect-gated synthesis, and lossless Triton serving - result](res/2612.08475_result.png)

**Why this ranks #8**: 它是 speech_rl 里少见的一条由负面结论驱动的路线：先做预注册验证，发现五评委无参考 MOS 面板在同音色商业升级阶梯上只对上人类 Elo 的 1/13（预注册过线要求 11/13），于是彻底把学习式 MOS 从评测、奖励与推理选择中剔除，改用纯物理量与双 ASR 奖励做后训练——spero-f1 用锚定 DPO 走 5 步、spero-m1 用在线 Dr. GRPO 走 60 步，共 6.65 H100 小时；在 112 条留出提示的单次生成上，硬缺陷分别降 35.3% 与 46.7%，Whisper WER 降 32.5% 与 36.4%。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- duplex_speech axis final count: 8
- Wild-cards in this axis: 0
- Figure assets: 2026-12-08/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-08_duplex_speech_entry.md`.
