# Mine Arxiv Daily Digest - 2026-12-03 (全双工语音与语音 LM Axis, 5 papers)

**Generated**: 2026-12-03 23:00 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-11-27,2026-11-28,2026-11-29,2026-11-30,2026-12-01,2026-12-02 (announced 2026-12-03 01:00 UTC)

**Batch window**: 2026-11-26T19:00:00Z .. 2026-12-02T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: duplex_speech (5 papers, base 12, cap 20)

**Directions**: duplex_speech_core (4), speech_rl (1)

**Selection**: 5 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 全双工 / 实时 / 流式语音语言模型、speech-to-speech 语音助手、TTS / 语音克隆 / 语音转换，以及语音大模型的 RL 与奖励模型

**Wild-card**: 0 篇 —— duplex_speech_core 80 篇够格候选但 rel≥9 只有 2 篇、speech_rl 够格候选仅 4 篇，供给本身就不足；按「让出而不是被填充」的口径，缺的 7 个名额让给其他轴，没有一篇靠邻接选题补位。

本轴只有 5 篇 vs 基准 12，缺 7 个名额，是连续第 5 轮供给不足。候选池里 primary 落在 duplex_speech_core 的有 80 篇够格候选但 rel≥9 只有 2 篇，speech_rl 更只有 4 篇够格候选、rel≥9 为 1 篇。两个席位给掉那 2 篇 rel≥9 之后，3 篇 rel≥8 的 speech_rl 候选被挤掉；按让出而不是被填充的口径，缺的 7 个名额让给了 llm_vlm 与 world_embodied。

---

## 全双工语音与语音 LM · `duplex_speech_core` (4 papers)

4 篇集中在「难读的字与难选的角度」。日文 TTS：Ruby_Guided_TTS 量化了书面语与口语的汉字词鸿沟，用带 ruby 注音的教师合成 139k 小时、5930 万条语句的 HTR 数据，目标句读音准确率由 52.9% 升到 92.3%、缺席词从 50.0% 升到 88.7%。歌声与乐器：Mureka_Synth_DiT 用 1B DiT 统一两者，92 首双语歌曲整体 MOS 4.14 压过 SoulX-Singer 的 3.45，两步蒸馏版把实时因子压到 0.0282。ASR 与增强：Class_Aware_NVV_ASR 靠定向增广把双语分从 33.32 提到 65.16；VoxPivot 先选相机再分离语音，SI-SDRi 比最佳固定相机高 0.829 dB。

### 1. Quantifying and Bridging the Spoken--Written Vocabulary Gap in Japanese TTS with Large-Scale Ruby-Guided Speech Synthesis

**arXiv**: [2611.37197](https://arxiv.org/abs/2611.37197) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, japanese-tts, ruby-annotation, synthetic-data, rare-words, pronunciation, University of Tokyo | **Categories**: cs.CL, cs.SD | **Pages**: 16

**Authors**: Hikaru Asano; Yotaro Kubo; So Kuroki

**Affiliation**: The University of Tokyo; Sakana AI

**Abstract**

> Text-to-speech (TTS) models learn pronunciation from transcribed speech but must read written text, whose vocabulary is often rare in speech. This gap is especially severe in Japanese, where many written kanji words are rarely spoken and hard to read from their characters. We quantify this gap and bridge it with large-scale synthetic speech. Comparing 247k hours of podcast transcripts with written text, we find nearly twice as many distinct kanji words in writing at equal size, and 9.4% of written sentences with kanji contain a word seen fewer than ten times in podcasts. Our pilot experiment shows that difficult readings require hundreds of exposures per word. We therefore build the HardToRead (HTR) Dataset: 139k hours (59M verified utterances) covering 126k speech-rare, writing-frequent word-reading pairs misread by the base model, synthesized by a ruby-guided teacher given each reading. On SpeechFreq-Yomi, our 15,150-sentence pronunciation benchmark stratified by transcript frequency, adding the HTR Dataset to podcast fine-tuning raises plain-text TTS accuracy on targeted sentences from 52.9% to 92.3% and matches the ruby-guided teacher on words absent from the transcripts.

**Key findings**

- **Finding**: 播客微调 215k 小时只能把缺席词准确率从 41.3% 抬到 50.0%，而定向合成后同一批缺席词升到 88.7%、目标句从 52.9% 升到 92.3%，整体 SpeechFreq-Yomi 准确率 95.6% 对基座 82.6%。
- **Inference**: 自然语音再多也补不上长尾——试点显示每个难读音需约 512 次曝光才进入平台（512 到 1,024 次曝光准确率稳定在 77–78%），所以必须用可定向的合成数据而不是继续扩语料。
- **Recommendation**: 复现时先做 ruby 教师合成加自动校验（81.2M 条生成后保留 59.3M 条、保留率 73.0%，11 个参考音色），每个词-读音对准备约 512 句不同表述，再剥掉 ruby 标注做纯文本学生微调。

**Key figures**

*Framework - Pronunciation accuracy on SpeechFreq-Yomi by target-word frequency in podcast transcripts (groups 1–10 from rarest to most frequent, and absent words). Podcast-only fine-tuning helps little*

![Quantifying and Bridging the Spoken--Written Vocabulary Gap in Japanese TTS with Large-Scale Ruby-Guided Speech Synthesis - framework](res/2611.37197_framework.png)

*Result - Overview. (a) Distinct kanji words by sample size; at equal size, written text has 1.9× as many (§3). (b) SpeechFreq-Yomi accuracy by podcast frequency (1 = rarest; absent: unseen); podcast-*

![Quantifying and Bridging the Spoken--Written Vocabulary Gap in Japanese TTS with Large-Scale Ruby-Guided Speech Synthesis - result](res/2611.37197_result.png)

**Why this ranks #1**: 把日文书面语与口语的汉字词鸿沟量化清楚：同为 627M token 规模时书面语的不重复汉字词接近播客的 1.9 倍，播客出现不足 10 次的词占 LLM-jp 汉字 token 的 2.3%，却出现在 9.4% 的含汉字句子里；据此用带 ruby 注音的教师合成 139k 小时、5930 万条语句、覆盖 12.6 万组词-读音对的 HTR 数据集，目标句读音准确率由 52.9% 升到 92.3%。

---

### 2. Mureka-Synth: Unified Zero-Shot Synthesis of Singing Voices and Instruments

**arXiv**: [2612.01613](https://arxiv.org/abs/2612.01613) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, zero-shot-synthesis, diffusion-transformer, flow-matching, singing-voice, distillation, Mureka AI | **Categories**: cs.MM, cs.SD, eess.AS, eess.SP | **Pages**: 48

**Authors**: Yijin Xing; Jianyi Chen; Changhao Jiang; Heyang Xue; Fuqiang Jiang; Hangyu Liu; Yi Peng; Bo Zhu; Jiuxin Lin; Weiya You; Tianfan Xu; Yixiao Zhang

**Affiliation**: Mureka AI

**Abstract**

> Score-driven neural synthesizers for singing voices and solo instruments have evolved as separate pipelines. Unifying both in one zero-shot model requires exact score adherence and expressive timbre cloning from short references. We present Mureka-Synth, a 1B-parameter Diffusion Transformer (DiT) trained with conditional flow matching over continuous variational autoencoder (VAE) latents under discrete MIDI notes or continuous fundamental frequency (F0) contours. Sharing one latent space and F0 interface across singing, speech, and instruments enables playing an instrument into singing without MIDI authoring, humming into an instrument track, speech-to-singing, and voice conversion. SingerDINO preserves cross-register identity via multi-slot self-distillation, Joint Latent Fine-Tuning co-adapts the VAE and DiT with equal-weighted flow-matching and entropy gradients, and residual-orthogonal distribution matching with dual critics distills 20-step sampling into two-step Mureka-Synth (Distilled). On 92 bilingual zero-shot songs (24 listeners), Mureka-Synth reaches 4.05 timbre similarity, 4.21 audio quality, and 4.14 overall listening mean opinion score (MOS) against SoulX-Singer (3.17, 3.54, and 3.45) and non-zero-shot ACE Studio (4.02 audio quality and 3.97 overall), with 5.51% English word error rate and 1.74% Mandarin syllable error rate. On 60 unseen monophonic instrument clips (13 listeners), it achieves 4.39, 4.35, and 4.29 MOS against TokenSynth (3.23, 3.52, and 3.47), with 100.0% timbre consistency. Mureka-Synth (Distilled) cuts single-GPU real-time factor by 11.9x (to 0.0282, and 0.0097 on 30 s clips) while raising SingMOS from 4.2431 to 4.3152. Human panels cover Mandarin and English singing and monophonic instruments, whereas Japanese singing, speech-to-singing, two-pass controls, and Mureka-Synth (Distilled) are evaluated objectively.

**Key findings**

- **Finding**: 共享同一 1B DiT 与 STFT VAE 潜空间后，92 首双语歌曲（24 名听者）拿到 4.05 音色相似度、4.21 音质、4.14 整体 MOS，对 SoulX-Singer 的 3.17/3.54/3.45 全胜，英文词错率 5.51%、中文音节错率 1.74%。
- **Inference**: 唱、说、乐器三域能共存说明先前的跨域退化来自管线割裂而非任务冲突——只需统一 F0 接口和潜空间，并用 K=4 个 SingerDINO 槽位替代单一说话人向量来守住跨音区身份。
- **Recommendation**: 需要交互延迟时直接用两步蒸馏版（单卡实时因子 0.3344 降到 0.0282、快 11.9 倍，30 秒片段 0.0097），且 SingMOS 从 4.2431 升到 4.3152、日语假名错率从 21.71% 降到 13.65%。

**Key figures**

*Result - Three-stage training pipeline of Mureka-Synth. Stage 1 pretrains the 1B dual-mode DiT on a proprietary multi-domain corpus covering singing voices, speech, and solo instruments over a frozen*

![Mureka-Synth: Unified Zero-Shot Synthesis of Singing Voices and Instruments - result](res/2612.01613_result.png)

**Why this ranks #2**: 一个 1B 参数 DiT 配 23.7M 参数 STFT VAE 就同时覆盖歌声与单乐器：92 首双语零样本歌曲（24 名听者）整体 MOS 4.14、音色相似度 4.05，压过 SoulX-Singer 的 3.45 与 3.17；60 段未见单乐器片段 MOS 4.29 对 TokenSynth 3.47，音色一致性 100%，故列本 direction 前列。

---

### 3. Targeted Data Augmentation and Class-Aware Training for Bilingual Nonverbal Vocalization Recognition

**arXiv**: [2612.03742](https://arxiv.org/abs/2612.03742) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, nonverbal-vocalization, asr, data-augmentation, lora, long-tail, Tencent HY Speech Team | **Categories**: eess.AS | **Pages**: 5

**Authors**: Yun Chen; Taihui Wang; Ziyu Zhang; Jinzheng Zhao; Arshdeep Singh; Rilin Chen; Philip J. B. Jackson; Mark D. Plumbley

**Affiliation**: Tencent HY Speech Team; King’s College London; CVSSP, University of Surrey

**Abstract**

> Conventional ASR systems often omit nonverbal vocalizations (NVVs) that carry important paralinguistic information. Track~1 of the NVVSpeech Challenge requires bilingual tagged transcription of 16 NVV categories, jointly evaluating lexical recognition, category prediction, and transcript-relative tag placement. The task is complicated by fragmented and long-tailed resources, scarce natural recordings, and language-dependent error patterns. To address these challenges, we adapt Qwen3-ASR-1.7B along three dimensions. At the data level, we combine tagged speech generation and voice conversion with aligned insertion of isolated NVVs into natural recordings. At the training level, class-aware sampling and language-dependent tag weighting are used during LoRA fine-tuning. At inference time, language- and class-specific decoding calibration adjusts residual precision--recall imbalance. On the official test set, our system achieves official language-specific scores of 66.76 for Chinese and 63.56 for English, ranking first and second in the respective language tracks. Its official bilingual score of 65.16 ranks second and exceeds the official baseline by 31.84 absolute points.

**Key findings**

- **Finding**: 官方测试集上双语分 65.16（基线 33.32），中文 66.76 超 System A 的 66.39，英文 63.56 落后 2.68 分；micro-F1 由 0.3325 升到 0.6364（中），mNTD 由 0.6602 降到 0.3412。
- **Inference**: 瓶颈在长尾分布而非模型容量——LoRA rank 8、8 张 H20 训 2 轮、训练流仅 208,704 条（中 140,368 / 英 68,336），类别感知的采样与定向增广带来 46.93 到 62.43 的 15.50 分跃升。
- **Recommendation**: 优先做定向增广而非换 backbone：中文打呵欠 F1 提升 60.74 个百分点、英文喷嚏 48.86 个百分点；但英语呻吟加样本最多只涨 10.24 点、 hiss 反而降 4.98 点，增广要按声学兼容性选类。

**Key figures**

*Framework - Overview of the proposed data augmentation pipeline. The generative branch synthesizes speech from tagged transcripts and applies voice conversion to increase speaker diversity. The event in*

![Targeted Data Augmentation and Class-Aware Training for Bilingual Nonverbal Vocalization Recognition - framework](res/2612.03742_framework.png)

**Why this ranks #3**: 面向中英双语 16 类非语言发声（NVV）的 ASR 系统：LoRA 微调 Qwen3-ASR-1.7B 后官方双语分 65.16，比官方基线 33.32 高 31.84 分，中文 66.76 居首、英文 63.56 居次；其中定向数据增强单独贡献 15.50 分，是全系统收益的主要来源。

---

### 4. VoxPivot: Interference-Aware Camera Selection for Target Speech Extraction

**arXiv**: [2612.04187](https://arxiv.org/abs/2612.04187) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, target-speech-extraction, audio-visual, camera-selection, ridge-regression, speaker-disjoint, Huazhong University of Science and | **Categories**: cs.CV | **Pages**: 27

**Authors**: Haoyang Wu; Ziqian Wang; Shoudong Han; Taoran Fu; Chaoyue Li; Heng Li; Wen Yang; Jiachen Luo; Zhenhao Zhang; Hao Geng; Zhenyang Xie

**Affiliation**: Huazhong University of Science and Technology; Beijing Institute of Technology; Xi’an Jiaotong-Liverpool University; Independent Researcher; Tsinghua University

**Abstract**

> Audio-visual target speech extraction uses facial video to recover a designated speaker from a single-microphone mixture. Under a one-stream acquisition constraint, a system must select a camera using only the audio and current view observed so far. We show that changing the interferer can reverse which view yields better extraction, even when the target videos and extractor remain fixed. We propose VoxPivot, a causal camera-selection policy that predicts the difference in extraction quality between two views from audio-visual prefix statistics. Offline paired-view replay supplies supervision with the mixture and extractor fixed. Inference uses audio statistics, mouth motion, and their correlations, without the alternative view or future frames. Our analysis shows that outperforming the best fixed camera requires the prefix-conditional expected quality difference to take both positive and negative values; view reversals alone are insufficient. On 1,248 mixtures from held-out actors, VoxPivot improves scale-invariant signal-to-distortion ratio improvement (SI-SDRi) by 0.829 dB over the best fixed camera, recovering 94.2% of the per-mixture oracle headroom. Compared with an audio-only ridge selector, it gains 0.121 dB and reduces harmful switches from 79 to 35. The advantage persists across six actor folds and three extraction backbones.

**Key findings**

- **Finding**: 只换干扰者就让 32 组矩阵里 5 个目标片段的最优相机翻转，符号差从 +11.934 dB 变成 −10.498 dB；VoxPivot 在 1,248 条测试混合上 SI-SDRi 3.180 dB，最佳固定相机 2.352 dB，oracle 余量 0.880 dB 追回 94.2%。
- **Inference**: 选择信号必须来自干扰者而非画质——图像质量规则对每条混合都选正面机，反而落后侧面机 3.13 dB；读真实信噪比的规则也只赚 0.159 dB，而前缀策略在 6 个演员折上稳定赚 0.812±0.059 dB。
- **Recommendation**: 部署时只喂 0.6 秒前缀的 23 维统计（15 个频带能量特征、嘴部运动 2 项、5 个同刻相关性加保持视角指示位），用 24 参数 ridge 拟合符号差并把阈值 τ 调到 0，再用离线成对视角回放生成训练标签。

**Key figures**

*Framework - The camera that helps extraction more depends on the interferer, and it must be chosen before its frames arrive. (a) A front and a side camera film one target while one microphone records th*

![VoxPivot: Interference-Aware Camera Selection for Target Speech Extraction - framework](res/2612.04187_framework.png)

**Why this ranks #4**: 单路采集约束下先决定拍哪台相机：1,248 条留出演员混合上 SI-SDRi 达 3.180 dB，比最佳固定相机的 2.352 dB 高 0.829 dB，追回 94.2% 的逐混合 oracle 余量；相对纯音频 ridge 选择器还多 0.121 dB，有害切换从 79 次降到 35 次。

---

## 语音 LM 的 RL 与偏好优化 · `speech_rl` (1 papers)

本轮 1 篇。候选池里 primary 落在 speech_rl 的只有 4 篇够格候选，其中仅 1 篇 rel≥9（2612.01575），3 篇 rel≥8 与 1 篇 rel5 因「rel≥9 入选数最大化」而让位。入选的是 Xing-Audio4.0-ASR：第三阶段用逆向难例挖掘加四维可验证奖励（转写、后处理、双热词 F1、格式合规）训练语音基座，覆盖 13 类语言方言，GigaSpeechBench WER 25.48%、方言子集 11.95%，Domino 投机解码再加速 3.67 到 7.98 倍。

### 5. Xing-Audio4.0-ASR Technical Report

**arXiv**: [2612.01575](https://arxiv.org/abs/2612.01575) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `speech_rl` | **Tags**: duplex-speech, speech-foundation-model, rlvr, moe-adapter, speculative-decoding, dialect-asr, Xingchen AGI Lab | **Categories**: cs.CL, cs.SD, eess.AS | **Pages**: 37

**Authors**: Bing Ma; Boqing Liu; Changhao Shan; Chao Wang; Guangmin Xia; Hang Lv; Hongjie Chen; Hui Zhang; Jian Kang; Jie Li; Jing Zhou; Kelan Kuang

**Affiliation**: Xingchen AGI Lab, China Telecom

**Abstract**

> Traditional Automatic Speech Recognition (ASR) focuses primarily on verbatim transcription, limiting its ability to support text normalization, disfluency removal, dialect translation, and contextual adaptation. We introduce Generative Speech Recognition (GSR), an instruction-following, audio-grounded paradigm with four progressive levels: Verbatim Transcription, Normalized Reformulation, Semantic Reformulation, and Speech-Grounded Structuring. Based on GSR, we present Xing-Audio4.0-ASR, a unified speech foundation model integrating a speech encoder, a Mixture-of-Experts (MoE) adapter, a CTC auxiliary branch, and a pretrained Large Language Model (LLM). We further propose Domino, a speculative decoding framework that accelerates autoregressive generation by 3.67x-7.98x through parallel block drafting and low-rank logit-space correction. Trained on a large-scale corpus covering 13 language and dialect categories and 60 regional varieties, Xing-Audio4.0-ASR adopts a three-stage pipeline involving ReCoT self-distillation, structured fine-tuning, and reinforcement learning with verifiable rewards. We evaluate the model using GSREval, public benchmarks, and internal telecommunications datasets, covering ASR, dialect translation, contextual understanding, summarization, speaker diarization, and turn state detection. Results demonstrate competitive performance, including 25.48% WER on GigaSpeechBench, 11.95% WER on WenetSpeech dialect subsets, 4.61%-5.90% DER on public meeting benchmarks, and up to 98.92% turn detection accuracy. Evaluation scripts and protocols will be released to support reproducible research.

**Key findings**

- **Finding**: 三阶段训练的第三阶段用 Reverse Hard-Case Mining 配四维可验证奖励做强化学习，奖励由转写准确率、后处理准确率、双热词 F1 与格式合规四项组成；模型在 GigaSpeechBench 上 WER 25.48%，WenetSpeech 方言子集 11.95%，公开会议集 DER 4.61%–5.90%，轮次检测最高 98.92%。
- **Inference**: 输出被指令化之后，语音 RL 不必依赖主观 MOS 标注——四项奖励都能程序化判定，因此可以像文本推理一样做规模化 RL 与难例挖掘。
- **Recommendation**: 上线时保留自回归解码的等价性再用 Domino 提速：5 层并行草稿骨干加 GRU 低秩（256 维）logit 修正把解码加速 3.67–7.98 倍，只额外增加约 7500 万参数。

**Key figures**

*Framework - TeleAGI-GSR-2.0 Framework*

![Xing-Audio4.0-ASR Technical Report - framework](res/2612.01575_framework.png)

*Result - Overview of the Domino draft model training and inference pipeline.*

![Xing-Audio4.0-ASR Technical Report - result](res/2612.01575_result.png)

**Why this ranks #5**: 把语音识别升级成指令跟随的生成式识别（GSR 四级层级），并把 RL 带进语音基础模型：第三阶段用逆向难例挖掘加四维可验证奖励（转写、后处理、双热词 F1、格式合规）训练，覆盖 13 类语言方言、60 个地域变体，GigaSpeechBench WER 25.48%、方言子集 11.95%。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- duplex_speech axis final count: 5
- Wild-cards in this axis: 0
- Figure assets: 2026-12-03/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-03_duplex_speech_entry.md`.
