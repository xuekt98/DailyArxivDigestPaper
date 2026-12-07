# Mine Arxiv Daily Digest - 2026-12-07 (全双工语音与语音 LM Axis, 2 papers)

**Generated**: 2026-12-07 23:00 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-12-04 (announced 2026-12-07 01:00 UTC)

**Batch window**: 2026-12-03T19:00:00Z .. 2026-12-04T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: duplex_speech (2 papers, base 12, cap 20)

**Directions**: duplex_speech_core (2), speech_rl (0)

**Selection**: 2 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 全双工 / 实时 / 流式语音语言模型、speech-to-speech 语音助手、TTS / 语音克隆 / 语音转换，以及语音大模型的 RL 与奖励模型

**Wild-card**: 0 篇 —— duplex_speech_core 67 篇够格候选但 rel≥9 只有 2 篇、speech_rl 的 rel≥5 候选为 0 篇，供给本身就不足；按「让出而不是被填充」的口径，缺的 10 个名额让给其他轴，没有一篇靠邻接选题补位。

本轴只有 2 篇 vs 基准 12，缺 10 个名额，是连续第 7 轮供给不足，也是至今最低。duplex_speech_core 有 67 篇够格候选但 rel≥9 只有 2 篇，speech_rl 的 rel≥5 候选是 0 篇（全池只有 1 篇 primary 为 speech_rl 的 rel3 论文，纯音乐生成）。上一份日报的 3 篇 speech_rl 已被发过，这一格只能靠新批次补充。

---

## 全双工语音与语音 LM · `duplex_speech_core` (2 papers)

本轮这一格只剩 2 篇，方向是「把大模型拆小、把接口接活」。跨语音巨头：Can a Voice Change Its Medium? 用两端点合计参数不超过 0.1%（最低 0.007%）的轻量前馈时序桥，把冻结的语音生成器接到三种异构冻结声学解码器上（FSQ-iSTFT / RVQ / Mel-iSTFT，6 个生成器 × 3 个解码器共 8 组配对），LiquidCodec 带来 17.7 倍 CPU 解码加速、ARM64 上 6.1 到 7.4 倍提速，论文还给出「什么会让缝合失效」的负面结论。端侧识别：TranscribePsy-250M 由 Parakeet-TDT-0.6B-v3 结构化剪枝并用 564k 小时语音蒸馏，Open ASR Leaderboard WER 8.02、MLS 八语种 6.58，手机端实时率 0.026 到 0.075、ANE Core ML 版最快比实时快 403 倍。

### 1. Can a Voice Change Its Medium? A 0.1%-Parameter Bridge Between Frozen Speech Giants

**arXiv**: [2612.01594](https://arxiv.org/abs/2612.01594) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, model-stitching, neural-audio-codec, frozen-pretraining, parameter-efficient, tts-decoder-swap, Independent Researcher | **Categories**: cs.SD, eess.AS | **Pages**: 24

**Authors**: Shengjie Chen; Bohan Li

**Affiliation**: Independent Researcher; National University of Singapore

**Abstract**

> Modern neural speech systems bind a strong generator to its jointly trained acoustic decoder. We ask whether a strictly frozen speech generator can instead drive an independently pretrained, frozen neural acoustic decoder through a tiny learned interface, without retraining either endpoint. We show that a compact feedforward temporal bridge (no attention, diffusion, or recurrence, and at most one frame / 80 ms of lookahead) suffices to map free-running generative trajectories across heterogeneous frame rates and coding manifolds, using only ~0.1% (down to 0.007%) of the combined endpoint parameters. (1) Low-cost stitching. Across eight pairings of six generators and three frozen decoders spanning FSQ-iSTFT, RVQ, and Mel-iSTFT paradigms, sub-0.2% bridges let a frozen generator inherit an external decoder's strengths, e.g., LiquidCodec's 17.7x faster CPU decoding for Qwen3-TTS at <2% bridge overhead, or Vocos's fidelity for Audio8-TTS. (2) What makes stitching work. Deeply fused source taps and warm-start adaptation enable near-native intelligibility, whereas early semantic-speaker decoupling and coarse multi-frame latent patches break it. A controlled Qwen3-TTS -> LiquidCodec study shows why the bridge can be so small: single-frame maps already explain most target variance, the correspondence is frame-local, and 5 h of data trained for about six minutes on one GPU nearly matches the full 25 h pool. (3) Downstream deployment. Removing the decoding bottleneck enables generator-side co-optimization that reaches 6.1x-7.4x speedups on ARM64 CPUs. These results suggest a modular, mix-and-match path for speech and omni-modal foundation models.

**Key findings**

- **Finding**: 主实验覆盖 6 个生成器与 3 个冻结解码器的 8 种配对，Qwen3-TTS→LiquidCodec 的 1.48M 参数桥在 40 条多语请求（680 个评测单元）上总错误率 1.18%（原生 1.03%），中文 CER 为 0.0%。
- **Inference**: 跨流形对接之所以能用极小的桥完成，是因为源表示与目标对应关系是逐帧局部的——单帧映射已解释目标的大部分方差，因果与前瞻匹配的消融在完整训练下达到 87.5% 的纯自回归 R²。
- **Recommendation**: 换解码器时照这套做法：桥保持纯前馈并把前瞻压到 1 帧（80 毫秒），取深层语义-声学融合 tap 而不是早期说话人解耦表示，先热启动再用 5 小时数据训练约 6 分钟已基本追上 25 小时数据池。

**Key figures**

*Framework - Stitching pretrained speech components through a minimal learned interface. (a) A feedforward temporal bridge translates a selected source representation to a frozen target decoder while bot*

![Can a Voice Change Its Medium? A 0.1%-Parameter Bridge Between Frozen Speech Giants - framework](res/2612.01594_framework.png)

*Result - Intelligibility and fidelity across source–target pairings. (a) Qwen3-TTS-0.6B paired with LiquidCodec, Mimi, and Vocos (40 multilingual requests). (b) Audio8-TTS paired with LiquidCodec and*

![Can a Voice Change Its Medium? A 0.1%-Parameter Bridge Between Frozen Speech Giants - result](res/2612.01594_result.png)

**Why this ranks #1**: 它把「生成器能不能换声学解码器」做成可量化的命题：只用两端点合计参数的 0.007%-0.16%（≥99.84% 全冻结）搭一个纯前馈时序桥，就能让自由运行轨迹跨帧率与编码流形对齐；Qwen3-TTS 换上 LiquidCodec 后解码提速 17.70 倍（每 10 秒音频 4,844 毫秒降到 274 毫秒），桥本身只加 5.45 毫秒、不到 2%。

---

### 2. TranscribePsy-250M: Pareto-Optimal Multilingual Speech Recognition for On-Device Use

**arXiv**: [2612.01891](https://arxiv.org/abs/2612.01891) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, multilingual-asr, knowledge-distillation, structured-pruning, on-device-inference, quantization, Tether Data | **Categories**: cs.AI, cs.CL, cs.SD | **Pages**: 22

**Authors**: Tianchi Liu; Nicholas Moratelli; Mohammadreza Zolfaghari; Khurram Azeem Hashmi; Rishabh Jain; Louis Lu; Chang Dae Park; Pengfei Wei; Amril Nazir

**Affiliation**: Tether Data, S.A. de C.V. d.b.a. Tether AI Research

**Abstract**

> In this technical report, we introduce TranscribePsy-250M, a family of compact multilingual speech recognition models for on-device use. TranscribePsy-250M-EU covers 25 European languages and uses CAFE, a feature distillation method with language-routed adapters. TranscribePsy-250M-EU-sub covers the eight languages of Multilingual LibriSpeech (MLS). We also release two on-device builds of each model: an 8-bit (Q8_0) GGUF model and a 6-bit palettized Core ML model for the Apple Neural Engine (ANE). All models are initialized by structured pruning of Parakeet-TDT-0.6B-v3 and trained by knowledge distillation on 564k hours of speech. TranscribePsy-250M-EU reaches a word error rate (WER) of 8.02 on the 16 English and multilingual test sets of the Open ASR Leaderboard, 6.58 on the MLS test sets of eight languages and 21.56 on the Common Voice v25 test sets of 24 languages, ahead of every model of similar size that we evaluate. TranscribePsy-250M-EU-sub lowers the first two to 7.50 and 5.87, and sets the new Pareto frontier of multilingual WER and model size on the official Open ASR Leaderboard. On six phones, the GGUF builds of both models run at a real-time factor of 0.026 to 0.075 and have lower latency and memory than all six other systems we compare. On the ANE, the Core ML build of TranscribePsy-250M-EU runs up to 403 times faster than real time. Compared with a state-of-the-art Core ML model, TranscribePsy-250M-EU-sub-coreml is better on every inference metric we measure. All models are released under the Apache 2.0 license.

**Key findings**

- **Finding**: TranscribePsy-250M-EU 用 254M 参数在 Open ASR Leaderboard 的 16 个测试集拿到 8.02 WER、MLS-8 为 6.58、Common Voice v25（24 种语言）为 21.56；EU-sub 把前两项降到 7.50 与 5.87，并在官方榜 26-10-2026 版上以 0.25B 参数、6.52 WER 成为 WER-体积 Pareto 前沿上最小的模型。
- **Inference**: 精度损失主要来自剪枝后的容量而非量化——Q8_0 与 6-bit 调色板量化在同一 400 句 MLS 子集上只差 0.03 个 WER 点，Core ML 构建与 FP32 检查点也只差 -0.26 到 +0.54 点，所以压缩预算应该优先投给结构化剪枝与蒸馏。
- **Recommendation**: 做端侧多语 ASR 可直接复用其工程链路：结构化剪枝初始化 + logit 蒸馏（温度 2、系数 5）+ 用 CAFE 把特征损失限制在语言路由适配器里，再出 Q8_0 GGUF 与 6-bit Core ML 两套构建，Core ML 侧再让 CPU 算 mel、ANE 编解码做流水。

**Key figures**

*Framework - Multilingual WER against model size on the Open ASR Leaderboard [1]. All data in the plot are taken from the oﬀicial leaderboard page (https://huggingface.co/spaces/hf-audio/open_asr_leaderb*

![TranscribePsy-250M: Pareto-Optimal Multilingual Speech Recognition for On-Device Use - framework](res/2612.01891_framework.png)

*Result - Overview of the TranscribePsy-250M family. TranscribePsy-250M-EU and TranscribePsy-250M-EU-sub are trained in two separate runs. Both start from the structured pruning of Parakeet-TDT-0.6B-v*

![TranscribePsy-250M: Pareto-Optimal Multilingual Speech Recognition for On-Device Use - result](res/2612.01891_result.png)

**Why this ranks #2**: 它给出端侧多语 ASR 的完整配方：254M 参数学生由 627M 的 Parakeet-TDT-0.6B-v3 结构化剪枝初始化、在 564,102 小时语音上蒸馏而来，Open ASR 榜 16 个测试集 WER 8.02、MLS-8 为 6.58，GGUF 构建在 6 款手机上 RTF 0.026 到 0.075，ANE 上最高比实时快 403 倍。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- duplex_speech axis final count: 2
- Wild-cards in this axis: 0
- Figure assets: 2026-12-07/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-07_duplex_speech_entry.md`.
