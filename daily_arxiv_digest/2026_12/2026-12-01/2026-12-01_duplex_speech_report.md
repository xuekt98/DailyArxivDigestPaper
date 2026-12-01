# Mine Arxiv Daily Digest - 2026-12-01 (全双工语音与语音 LM Axis, 5 papers)

**Generated**: 2026-12-01 23:00 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-11-28,2026-11-29,2026-11-30 (announced 2026-12-01 01:00 UTC)

**Batch window**: 2026-11-27T19:00:00Z .. 2026-11-30T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: duplex_speech (5 papers, base 12, cap 20)

**Directions**: duplex_speech_core (4), speech_rl (1)

**Selection**: 5 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 全双工 / 实时 / 流式语音语言模型、speech-to-speech 语音助手、TTS / 语音克隆 / 语音转换，以及语音大模型的 RL 与奖励模型

**Wild-card**: 0 篇 —— duplex_speech_core 只有 40 篇够格候选（rel≥8 仅 6 篇）、speech_rl 够格候选仅 1 篇，供给本身就不足；按「让出而不是被填充」的口径，缺的 7 个名额让给其他轴，没有一篇靠邻接选题补位。

本轴只有 5 篇 vs 基准 12，缺 7 个名额。证据链完整：候选池 2068 篇里 primary 落在 duplex_speech_core 的有 40 篇够格候选（rel≥8 仅 6 篇），speech_rl 的够格候选只有 1 篇——这一批 arXiv 里只出现了 1 篇用偏好优化训练音频模型的论文（Crossfeed）。不是归类漏了，是供给本身断档，缺的 7 个名额让给其他轴。

---

## 全双工语音与语音 LM · `duplex_speech_core` (4 papers)

4 篇都在处理「实时」这件事。Babelfish 从 Qwen3-Omni-30B 微调出英中双向同传，用离线模型对渐进音频前缀打分来构造 prefix-to-prefix 流式监督，推理时按 320 毫秒块决定输出还是等待，11 个测试集 COMET 平均比 Hy-SimulMT 高 2.9 与 2.3 分、平均 LAAL 1.74 与 2.08 秒。CaDiS 问的是预训练的双向扩散模型能否逐块实时生成，用块因果注意力加一致性蒸馏把采样压到四步，TTS 首包延迟 286 毫秒、实时率 0.31。SASPG 把剪枝与参数更新合一，wav2vec2.0-Base 与 HuBERT-Large 的 WER 最多降 51.98% 与 7.61% 绝对值。BeTraC 则把长临床音频直接出 SOAP 笔记做成挑战赛，并暴露自动指标在低分系统上的盲区。

### 1. Babelfish: Balancing Quality and Latency in SimulST

**arXiv**: [2611.37088](https://arxiv.org/abs/2611.37088) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, simultaneous-speech-translation, prefix-to-prefix, streaming-inference, qwen3-omni, latency-quality-tradeoff, Timekettle | **Categories**: cs.CL | **Pages**: 13

**Authors**: Shiyang Deng; Nanjie Li; Haihua Xu; Wei Shi; Hao Huang

**Affiliation**: Timekettle; Xinjiang University

**Abstract**

> Simultaneous speech translation requires deciding both when to translate and what to output from an incomplete speech input. We present Babelfish, an open end-to-end model for English-to-Chinese and Chinese-to-English simultaneous speech-to-text translation, fine-tuned from Qwen3-Omni-30B-A3B-Instruct. Our key idea is to derive streaming supervision from an offline model: Qwen3-Omni scores teacher-generated translations conditioned on progressively longer audio prefixes, and changes in these scores indicate when target content is likely to be supported by the observed speech. We use these signals to construct prefix-to-prefix (P2P) training data without external alignment tools, using pseudo-labels for both translations and emission times. At inference time, Babelfish processes speech in 320 ms chunks and either emits translation tokens or waits after each chunk, without voice activity detection or a separate read/write policy. A bounded audio window and text context enable translation of unsegmented streams of arbitrary length. Across 11 sentence-level and long-form test sets, Babelfish achieves the highest COMET scores on 10 sets and the highest CometKiwi scores on 9 among the evaluated systems, including Hy-SimulMT and four commercial simultaneous interpretation services. It outperforms Hy-SimulMT in COMET on all 11 sets, with average gains of 2.9 points for English-to-Chinese and 2.3 points for Chinese-to-English. Average LAAL is 1.74 s and 2.08 s for the two directions, respectively. Latency is lower than Hy-SimulMT on 7 sets. Babelfish also achieves lower reported latency than the commercial services, although their wall-clock measurements include network and server-side processing delays. These results demonstrate a strong translation quality-latency trade-off among the evaluated systems. We release the model weights and inference code.

**Key findings**

- **Finding**: Babelfish 以 320 ms 为步长处理语音、保留最近 24 s 音频与至多 256 个已发射 token，在 11 个测试集上 COMET 拿到 10 个第一、CometKiwi 9 个第一，平均 COMET 85.5（英→中）与 80.9（中→英），比 Hy-SimulMT 高 2.9 与 2.3 分，平均 LAAL 为 1.74 s 与 2.08 s。
- **Inference**: 从离线模型自身的分数轨迹里挖发射时机比外挂策略网络更省事——发射时刻是训练期用 δ=1.0 的阈值穿越加累积最大值推出来的，推理时模型只需在每个音频块后决定「发 EOS 等待」还是「继续出词」，因此文本一旦发出就不再改写，代价是早期上下文不足时无法回滚。
- **Recommendation**: 若要把离线大模型改造成流式系统，照本文做法用「离线分数轨迹 → 前缀到前缀伪标签」造训练数据，推理时直接用 EOS 表示等待；评估务必同时看 COMET 与 BLEU——本文里 Babelfish 的 BLEU 平均排名只有 3.4（第 1 是 Seed LiveInterpret 2.0），只看 BLEU 会误判它只在 CoVoST 2 两个方向拿到第一。

**Why this ranks #1**: 同时语音翻译要同时决定「何时译」与「译什么」，本文让冻结的 Qwen3-Omni 在逐步变长的音频前缀上给教师译文打分，用分数相对全音频分数的阈值穿越（δ=1.0）反推每个词的发射时刻，再经累积最大值对齐到 320 ms 音频块，从而完全免掉 read/write 策略网络、VAD 与推理期置信阈值：11 个测试集上 COMET 有 10 个第一、CometKiwi 9 个第一，平均比 Hy-SimulMT 高 2.9（英→中）与 2.3（中→英）分，平均 LAAL 为 1.74 s 与 2.08 s。

---

### 2. Towards High-performance and Fine-grained SSL Speech Foundation Models Pruning Using Sparsity-Aware Self-Pinching Gates

**arXiv**: [2611.38714](https://arxiv.org/abs/2611.38714) | **Score**: 8.3 (relevance 8 x 0.7 + quality 9 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, ssl-speech-models, model-pruning, knowledge-distillation, self-pinching-gates, wer-reduction, Chinese University of Hong Kong | **Categories**: eess.AS | **Pages**: 15

**Authors**: Haoning Xu; Zhaoqing Li; Youjun Chen; Huimeng Wang; Zengrui Jin; Guinan Li; Jiajun Deng; Chengxi Deng; Tianzi Wang; Shujie Hu; Mingyu Cui; Mengzhe Geng

**Affiliation**: Chinese University of Hong Kong; Tsinghua University; National Research Council Canada

**Abstract**

> This paper presents a scalable speech foundation model compression approach integrating model pruning and parameter update into one cycle. Highly compact sparsity-aware self-pinching gates (SASPG) each containing a single learnable threshold are layer-level tied. They are jointly learned with uncompressed models using either CTC cost for ASR task-specific model pruning, or distillation loss in task-agnostic pruning. Fine-grained node-level unstructured and coarse-grained channel-level structured pruning adjust the trade-off between performance and hardware-friendly speedup. Experiments on the LibriSpeech-100hr, LibriSpeech-960hr and SUPERB datasets suggest consistent performance improvements over parameter magnitude-based offline pruning, coarse-grained NAS and DPHuBERT-based integrated pruning approaches. Average ASR word error rate (WER) reductions of up to 51.98% and 7.61% absolute (76.32% and 46.04% relative) are obtained using SASPG across the LibriSpeech dataset (dev-clean, dev-other, test-clean, and test-other) over parameter magnitude pruned wav2vec2.0-Base and HuBERT-Large models, respectively. Node-level SASPG achieves statistically lossless 5x (80% sparsity) and 3.3x (70% sparsity) compression ratios on wav2vec2.0-Base and HuBERT-Large, respectively. Channel-level SASPG achieves maximum average WER reductions of 13.50% and 2.47% absolute over its magnitude-based counterparts on wav2vec2.0-Base and HuBERT-Large, respectively. Measured speedups reach up to 1.62$\times$ and 1.87$\times$, respectively. SASPG's performance superiority over magnitude-based pruning and DPHuBERT is demonstrated across 9, 8, 9 and 8 SUPERB subtasks out of 10 on wav2vec2.0-Base, HuBERT-Base, WavLM-Base+ and HuBERT-Large models, respectively, while achieving a 2056x reduction in pruning-specific parameter overhead compared to DPHuBERT. Our code is available at https://github.com/hanyxu/SASPG-pruning.

**Key findings**

- **Finding**: 在 LibriSpeech 上做 90% 稀疏的节点级剪枝，SASPG 把 wav2vec2.0-Base 的平均 WER 从离线幅度剪枝的 68.11 降到 16.13（绝对降 51.98 个点、相对降 76.32%），HuBERT-Large 从 16.53 降到 8.92（绝对降 7.61 个点、相对降 46.04%）；节点级可达到统计无损的 5 倍与 3.3 倍压缩比，通道级实测加速最高 1.62 倍与 1.87 倍。
- **Inference**: 幅度剪枝在 90% 稀疏时 WER 崩到 68.11，说明「哪些参数冗余」本身不是静态量、必须让剪枝阈值与任务损失一起动；SASPG 每个被剪模块只留一个阈值就能让每层自定该剪多狠，同时把剪枝专用参数压到 HuBERT-Large 的 48 个（DPHuBERT 需要 98688 个），开销几乎不随权重规模增长。
- **Recommendation**: 压缩 SSL 语音模型优先用可学习阈值联合剪枝与微调，而不是一次性幅度剪枝后再补救；评测时务必把稀疏度与 WER 对应关系一起报并做显著性检验（论文用 mAPSSWE、α=0.05），因为通道级与节点级的可用上限差别很大——HuBERT-Large 节点级在 70% 稀疏就基本无损，通道级要到更激进的设置才有明显收益。

**Key figures**

*Framework - Minimal structural units considered for channel-level structured pruning: attention heads (left) and feed-forward intermediate neurons (right).*

![Towards High-performance and Fine-grained SSL Speech Foundation Models Pruning Using Sparsity-Aware Self-Pinching Gates - framework](res/2611.38714_framework.png)

*Result - Illustration of Uniform Magnitude-based Pruning (UMP). (a) Unstructured Pruning: Individual scalar weights are evaluated independently by their absolute magnitudes |[Wl*

![Towards High-performance and Fine-grained SSL Speech Foundation Models Pruning Using Sparsity-Aware Self-Pinching Gates - result](res/2611.38714_result.png)

**Why this ranks #2**: 给自监督语音基础模型做剪枝时，「先剪后调」的两段式流程会让剪枝目标与任务目标脱节，本文用每个被剪模块只挂一个可学习阈值的稀疏感知自夹门把两者合成一次优化：wav2vec2.0-Base 上 90% 稀疏的节点级剪枝平均 WER 从离线幅度剪枝的 68.11 降到 16.13（绝对 51.98 个点、相对 76.32%），HuBERT-Large 降 7.61 个点（相对 46.04%），节点级可做到统计无损的 5 倍（80% 稀疏）与 3.3 倍（70% 稀疏）压缩，通道级实测加速最高 1.62 倍与 1.87 倍，而剪枝专用参数开销比 DPHuBERT 低 2056 倍。

---

### 3. CaDiS: Causal Diffusion Transformer for Streaming Speech Generation

**arXiv**: [2611.38447](https://arxiv.org/abs/2611.38447) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, causal-diffusion, streaming-tts, voice-conversion, consistency-distillation, low-latency, Adobe Research | **Categories**: cs.SD, eess.AS | **Pages**: 29

**Authors**: Baotong Tian; Ke Chen; Yunyun Wang; Haonan Chen; Zeyu Jin

**Affiliation**: Adobe Research; University of Rochester

**Abstract**

> Diffusion and flow-matching models have advanced high-fidelity speech generation. However, their bidirectional attention requires generating a full utterance before playback, and iterative sampling adds further delay. Most streaming systems therefore rely on autoregressive generators and use diffusion only for acoustic decoding. In this paper, we ask instead whether a pretrained offline diffusion model can generate speech chunk by chunk in real time. We present CaDiS, an offline-to-streaming framework built on a causal diffusion transformer that decouples the architectural and acceleration challenges into a three-stage recipe: autoregressive diffusion adaptation finetunes the bidirectional model with block-causal attention to generate each chunk from past speech alone; causal consistency distillation reduces sampling to four steps; and distribution matching refinement restores teacher-level quality. We adapt CaDiS to two streaming tasks, text-to-speech (TTS) and voice conversion (VC), with dedicated task-specific efforts: a normalized positional encoding for asynchronously aligned text in TTS, and content-vector distillation plus reference-anchored positional re-encoding to address the voice consistency and artifact challenges in VC. We evaluate CaDiS on objective and subjective metrics across natural human and expressive anime voices. CaDiS preserves offline-teacher quality while streaming: its TTS model attains a 286 ms first-packet latency and 0.31 real-time factor on an A100 GPU, while its VC model achieves the best intelligibility and perceptual quality among streaming baselines with no look-ahead. Moreover, CaDiS attains among the best overall streaming efficiency profiles, demonstrating the potential of diffusion speech generators in streaming scenarios.

**Key findings**

- **Finding**: CaDiS 用三段配方把双向 DiT 教师改造成因果四步流式模型：TTS 在 Seed-TTS-eval 上首包延迟 286 ms、实时率 0.31，WER 从离线教师的 1.75 变成 1.69、UTMOS 从 4.29 变成 4.19；VC 的 WER 3.09 是流式基线最低（Seed-VC 5.85、X-VC 3.41、MeanVC-2 6.20），前视 0 ms，节奏与表现力 MOS 为 4.00 与 3.82。
- **Inference**: 三段各自只解决一个独立瓶颈——阶段一加块因果注意力仅带来小幅损失（TTS WER 1.73），阶段二把 32 步压到 4 步时质量明显下滑（WER 2.05），阶段三让学生在自己生成的上下文上做分布匹配才把质量拉回（1.69），说明「少步数」与「不漂移」必须分开解决；VC 侧把历史窗口压到 0.5–1 s 能基本按住音色漂移，10 s 窗口只能缓解而无界历史会严重退化。
- **Recommendation**: 要把现成的扩散语音模型改成流式，按「块因果适配 → 一致性蒸馏 → 分布匹配」三步走，蒸馏后务必让学生在自己的生成上下文上再训一轮；同时照论文的量级配资源——离线教师 0.8B 参数训 50 万步，AR 教师 5 万步、一致性学生 3 万步、DMD 学生仅 1000 步，评测时把首包延迟与实时率同质量指标一起报。

**Key figures**

*Framework - The proposed CaDiS architecture and the three-stage recipe. Left: how CaDiS serves streaming TTS and VC tasks. Right: the three-stage recipe to adapt the offline teacher through autoregressi*

![CaDiS: Causal Diffusion Transformer for Streaming Speech Generation - framework](res/2611.38447_framework.png)

*Result - RAPR prevents speaker timbre drift in long-form streaming VC.*

![CaDiS: Causal Diffusion Transformer for Streaming Speech Generation - result](res/2611.38447_result.png)

**Why this ranks #3**: 流式语音生成长期由自回归生成器占据，扩散模型因双向注意力与多步采样难以落地；本文把预训练的双向 DiT 教师因果化，用「自回归扩散适配 → 因果一致性蒸馏（32 步压到 4 步）→ 分布匹配细化」三段配方同时解掉因果性、采样效率与长程稳定性三个问题：TTS 在 A100 上首包延迟 286 ms、实时率 0.31，WER 从离线教师的 1.75 变成 1.69，VC 侧 WER 3.09 为流式基线最优且前视为 0 ms。

---

### 4. The Beyond Transcription Challenge: End-to-End Long Clinical Audio Summarization

**arXiv**: [2611.39970](https://arxiv.org/abs/2611.39970) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, clinical-audio-summarization, audio-language-models, long-audio-understanding, soap-notes, llm-as-judge, Ohio State University | **Categories**: cs.AI, cs.SD, eess.AS | **Pages**: 8

**Authors**: Jiyun Chun; Samuele Cornell; Syed-Amad Hussain; Leibny Paola Garcia Perera; Ahmed Hassoon; Markus Müller; Thomas Schaaf; Andrew Perrault

**Affiliation**: The Ohio State University; Carnegie Mellon University; Nationwide Children’s Hospital; Johns Hopkins University; Karlsruhe Institute of Technology

**Abstract**

> Recent open large audio language models perform well on short audio but struggle with long, multi-speaker conversations. Clinical documentation is a useful setting for evaluating this ability: in doctor-patient conversations, symptoms, medical history, examination findings, clinical assessments, and treatment plans are distributed across the conversation. In this setting, end-to-end models that generate SOAP notes directly from audio often add unsupported information or omit relevant details, and cascaded ASR-then-summarization pipelines are commonly reported to outperform them. We introduce the Beyond Transcription Challenge (BeTraC) to address this gap. Participating systems must generate SOAP notes directly from long doctor-patient conversation audio without intermediate transcription. BeTraC includes a Lightweight Track for a single end-to-end model with at most 6 billion parameters and a Heavyweight Track that allows multi-model systems, tools, and agent-based architectures with at most 36 billion parameters in total. Training data, in the form of synthetic doctor-patient conversation audio and SOAP pairs (Synth-DoPaCo), was provided to the teams. Official rankings used Open Medical Concept F1 on held-out Synth-DoPaCo, while post-competition evaluation assessed Faithfulness, Coverage, Structure, and Conciseness with an LLM judge and tested generalization to recorded OSCE interviews. Results showed strong transfer from synthetic to real data under both metrics. The two metrics agreed closely for high-scoring systems but diverged for low-scoring ones, exposing systematic blind spots in the automated metric.

**Key findings**

- **Finding**: BeTraC 用 8,800 段合成医患对话（约 1,300 小时）作训练评测，官方指标是 Open Medical Concept F1：TalTech 拿下轻量与重型双冠，重型组 C-F1 在合成集 0.563、真实 OSCE 上 0.556，逐条幻觉率 0.08% 与 0.30%（参赛系统最低）；零样本基线 Qwen2.5-Omni-3B 只有 0.309 与 0.251，幻觉率 8.91% 与 19.72%。
- **Inference**: 合成到真实的迁移在概念 F1 上几乎无损（轻量组 ID→OOD 的 r=0.97、重型组 r=1.00），说明在合成对话上做 RLVR 奖励优化足以把长上下文音频理解练出来；而两个指标在高分段一致、低分段背离，是因为 C-F1 不处理否定——ASLP 大量记录「否认咳嗽、胸痛」这类参考病历很少提及的阴性陈述，否定项贡献了其相对 TalTech 约 57% 的精确率差距与 35% 的 F1 差距。
- **Recommendation**: 想复刻这条路，先明确「无转写」约束下能用什么（ASR 编码器只能当不解码的特征提取器，推理期不得在组件间传文本），评测则同时用概念 F1 与 LLM 裁判：论文显示单一自动指标不可信，C-F1 对否定、重复、可读性都不敏感，LLM 裁判虽能捕捉这些却对量化与服务栈敏感（FP8 下偏宽松约 0.1 分、vLLM 比 Ollama 宽松约 0.4 分）。

**Key figures**

*Framework - Relationships between evaluation performance on the ID and OOD subsets across primary submissions, contrast systems, and baselines. (a) C-F1 vs. the aggregate LLM-as-a-judge score on ID and OO*

![The Beyond Transcription Challenge: End-to-End Long Clinical Audio Summarization - framework](res/2611.39970_framework.png)

**Why this ranks #4**: 长音频上的音频语言模型在直接生成临床 SOAP 病历时容易幻觉，而「ASR 转写再摘要」的级联又拿不到语调、停顿、咳嗽等非词汇线索，还让「音频理解」与「文本摘要」两件事混在一起；本文用 BeTraC 挑战赛强制推理期不传任何音频派生文本，并以 Open Medical Concept F1 作官方指标：9 支队伍参赛（轻量 8、重型 5），冠军 TalTech 重型组在合成集与真实 OSCE 上的 C-F1 为 0.563 与 0.556，逐条幻觉率仅 0.08% 与 0.30%。

---

## 语音 LM 的 RL 与偏好优化 · `speech_rl` (1 papers)

1 篇把「用偏好优化训语音模型」落到了统一音频模型的自改进上。Crossfeed 不依赖任何外部语料、教师模型或评委，而是让模型自己从生成的字幕、转写与对话脚本合成非语音与语音，再用这些自产输出构造标注数据与偏好对来训练自己，把理解、评判与生成三种能力一起拉起来；self-merging 保留每次微调更新的一半，让各能力之间的收益更一致。abstract 只说在 UNISON 与 Audex-2B 上多数基准提升，没有给出具体数字。

### 5. Crossfeed: Self-Improving Unified Audio Models across Understanding, Judging, and Generation with Zero External Data

**arXiv**: [2611.36734](https://arxiv.org/abs/2611.36734) | **Score**: 6.7 (relevance 7 x 0.7 + quality 6 x 0.3) | **Direction**: `speech_rl` | **Tags**: duplex-speech, self-improving, preference-optimization, diffusion-dpo, unified-audio-model, self-merging, National Taiwan University | **Categories**: cs.AI, cs.CL, cs.SD | **Pages**: 22

**Authors**: Yu-Xiang Lin; Hung-yi Lee

**Affiliation**: National Taiwan University

**Abstract**

> Recent post-training methods have explored ways to improve the audio understanding of large audio language models, but they typically rely on real audio corpora or external models such as audio synthesizers, teachers, and judges. The ability of unified audio models to generate both text and audio raises a natural question: can these models generate their own training data and use it to improve themselves? We introduce Crossfeed, a post-training framework that improves the understanding, judging, and generation capabilities of a unified audio model with zero external data and no teacher models. In this framework, the model synthesizes non-speech sound and speech from self-generated captions, transcripts, and dialogue scripts. By constructing labeled data and preference pairs from its own outputs, the model trains itself to improve all three capabilities. We also find that self-merging, which retains half of each fine-tuning update, leads to more consistent improvements across model capabilities. Experiments on UNISON and Audex-2B show that Crossfeed improves performance on most benchmarks spanning understanding, judging, and generation.

**Key findings**

- **Finding**: CROSSFEED 在零外部数据、零教师模型下只用 5,000 条自生成指令、单张 H200 训练，就让 UNISON 理解平均准确率从 66.73 升到 69.08、Audex-2B 从 59.37 升到 63.40（对比自洽投票的 65.77 与 59.49，且只需 1 次推理而非 8 次）；评判任务上 UNISON 音频质量 Pearson 从 0.379 升到 0.431、MSE 从 0.695 降到 0.569，Audex-2B 语音质量 Pearson 从 0.449 升到 0.550。
- **Inference**: 自产偏好对要真的有效，前提是底座模型已具备该项能力——Audex-2B 的时长误差 3.00 甚至差于静音基线 2.54、频率误差 1.46 接近静音基线 1.50，因此它在 AudioTime 上无法自我改进；而自合并（固定保留每次微调更新的一半）把 UNISON 的零样本 TTS CV3-Hard WER 从 36.00 压到 32.06，同时把说话人相似度守在基线附近，说明合并起的主要是「防止单项退化」的保险作用。
- **Recommendation**: 用统一模型做自改进时，把「自生成 + 自判定 + 偏好优化」当成一条流水线来搭：先让模型给同一条指令生成多个候选并做 Pareto 支配筛选，再用指令扰动（改事件顺序、重复次数、同音词替换）造语义负样本配对，最后一定要做权重合并并固定合并系数 0.5，否则 Audex-2B 在 Seed-TTS 与 CV3-Hard 上的 WER 会反而高于基线。

**Key figures**

*Framework - Overview of CROSSFEED. Generation, un- derstanding, and judging each contribute to training data construction, and their outputs jointly supervise the model itself without external data or t*

![Crossfeed: Self-Improving Unified Audio Models across Understanding, Judging, and Generation with Zero External Data - framework](res/2611.36734_framework.png)

*Result - Overview of the CROSSFEED training framework.*

![Crossfeed: Self-Improving Unified Audio Models across Understanding, Judging, and Generation with Zero External Data - result](res/2611.36734_result.png)

**Why this ranks #5**: 统一音频模型既能生成又能评判，于是可以自己造数据造监督：本文让 UNISON 与 Audex-2B 从自生成的字幕、转写与对话脚本合成语音与非语音声，再用自洽投票过滤 QA、用 G-Eval 与 AQAScore 的概率平均当伪标签，最后由升级后的模型给自己的样本打质量与相关度分构成偏好对做 DPO 与 Diffusion-DPO；全程零外部数据、零教师模型，单张 H200 上用 5,000 条自生成指令就让理解平均准确率从 66.73 升到 69.08（UNISON）、59.37 升到 63.40（Audex-2B）。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- duplex_speech axis final count: 5
- Wild-cards in this axis: 0
- Figure assets: 2026-12-01/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-01_duplex_speech_entry.md`.
