# Mine Arxiv Daily Digest - 2026-12-11 (全双工语音与语音 LM Axis, 5 papers)

**Generated**: 2026-12-11 23:00 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-12-10 (announced 2026-12-11 01:00 UTC)

**Batch window**: 2026-12-06T19:00:00Z .. 2026-12-10T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: duplex_speech (5 papers, base 12, cap 20)

**Directions**: duplex_speech_core (3), speech_rl (2)

**Selection**: 5 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 全双工 / 实时 / 流式语音语言模型、speech-to-speech 语音助手、TTS / 语音克隆 / 语音转换，以及语音大模型的 RL 与奖励模型

**Wild-card**: 0 篇 —— duplex_speech_core 61 篇够格候选但 rel≥9 只有 1 篇、speech_rl 的 rel≥5 候选仅 4 篇，供给本身就不足；按「让出而不是被填充」的口径，缺的 7 个名额让给其他轴，没有一篇靠邻接选题补位。

本轴 5 篇 vs 基准 12，缺 7 个名额，是连续第 11 轮供给不足，比上一份日报的 7 篇持平。duplex_speech_core 的 rel≥9 供给只有 1 篇（另补 2 篇 rel8），speech_rl 的 2 篇 rel≥9 全部入选——两格的 rel≥9 加起来只有 3 篇，是本轮四个方向里最薄的一格。

---

## 全双工语音与语音 LM · `duplex_speech_core` (3 papers)

3 篇都在补「真实通话」这一段。评测：Cekura Bench 对实时语音 agent 做 cue-anchored 扰动评测（82 个场景、2,952 通真实多轮通话、pass^3 判定），在电话号里插 3 秒停顿就有 16/36 通传错号码。语料与栈：Xing-Audio 开源语音栈产出 196.5 万小时多方言结构化语料，DialectASR 与 NVVASR 领先，语音偏好评测上 REAL-Judge 与人类标注胜率的 Pearson 相关达 0.96。端侧流式：VoxNexus-ASR-v1 用一套权重同时支持 0.96 秒因果流式与离线解码，Open VN 上中文 CER 12.76%、英文 WER 13.09%，并开源 1,246 小时基准。本格 rel≥9 供给只有 1 篇，另有 2 篇 rel8 补位。

### 1. Cekura Bench: Benchmarking Realtime Voice Agents Under Cue-Anchored Perturbations

**arXiv**: [2612.12131](https://arxiv.org/abs/2612.12131) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, voice-agent-benchmark, cue-anchored-perturbation, pass3-reliability, tool-call-verification, live-audio-eval, Cekura | **Categories**: cs.AI, cs.CL, cs.SD | **Pages**: 24

**Authors**: Cekura Team; Dileep Chagam; Luis Ojeda Aguiar; Shashij Gupta

**Affiliation**: Cekura

**Abstract**

> Voice-agent benchmarks now repeat trials and check tool calls, but few combine repeated live calls, exact checks of the values an agent writes, and perturbations placed consistently across systems. On a production phone line a model that completes a call four times in five is not usable, and the values it writes through its tools matter as much as what it says. Cekura Bench covers 82 scenarios in two workflows, clinic scheduling and a compliance-heavy Medicare intake line. Each is a live multi-turn audio call against an agent whose tools are mock backends, so the arguments it passes are graded exactly. Interruptions, silences and noise are attached to lines of the caller's conditional script rather than to times, so a given event is scheduled at the same point in the dialogue for every system. An audit of recordings and transcripts found the scripted interruption, silence or cough executed in 460 of 468 calls. A scenario counts only when all three of its independent calls pass an outcome judge, a deterministic tool-call check and an infrastructure check (pass^3). We evaluate 11 realtime speech configurations and a cascaded reference in one shared open-source agent, over 2,952 calls. Three configurations passing 80 to 92% of scheduling scenarios on every attempt pass 4 to 9% of Medicare scenarios, and on Medicare 86% of the realtime configurations' failed calls are calls the outcome judge accepted and the tool check rejected. With a three-second pause inside a spoken phone number, 16 of 36 calls send a different number to the lookup tool, while most other scripted events co-occur with few failures. Against a cascaded reference, three realtime configurations are within statistical noise, one of them (a system we reran) numerically ahead, and the other eight score significantly lower (seven after a Holm correction). Test cases, agent code and recordings of every call are public.

**Key findings**

- **Finding**: 基准覆盖 82 个场景（预约 59 + Medicare 23），共 2,952 通通话；脚本化的插话、静默与咳嗽在带事件的 468 通里成功触发 460 通。
- **Inference**: 把扰动锚定在代理的对话线索上，使快慢不同的系统在同一逻辑位置受扰，说明它测的是对话级韧性而非固定时刻注入。
- **Recommendation**: 评测实时语音代理时应优先选同时判定对话结果与工具参数写入的基准，并亲自复核录音与工具调用轨迹。

**Key figures**

*Framework - pass3 on each workflow, with 95% scenario-bootstrap intervals; the grey bar joins a configuration’s two scores. Every configuration scores lower on Medicare intake, though by margins that di*

![Cekura Bench: Benchmarking Realtime Voice Agents Under Cue-Anchored Perturbations - framework](res/2612.12131_framework.png)

*Result - How a scenario becomes a score. Each line of the conditional script names a cue in the agent’s speech and the caller’s reply to it; a line may additionally carry an event, here a three-secon*

![Cekura Bench: Benchmarking Realtime Voice Agents Under Cue-Anchored Perturbations - result](res/2612.12131_result.png)

**Why this ranks #1**: 以 82 个场景、2,952 通实时电话评测 11 个实时语音配置加 1 个级联基线，把插话、静默与咳嗽锚定在对话线索而非固定秒数，是目前少数同时量化实时语音代理可靠性与工具写入正确性的基准，因此在本 direction 内排到首位。

---

### 2. Xing-Audio Technical Report

**arXiv**: [2612.14389](https://arxiv.org/abs/2612.14389) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, speech-data-pipeline, dialect-asr, nonverbal-vocalization, speech-preference-eval, open-speech-stack, Xingchen AGI Lab | **Categories**: cs.SD | **Pages**: 32

**Authors**: Yidan Cao; Hongjie Chen; Xiaomin Chen; Yu Chen; Mengjie Du; Wenxin Duo; Gao Gao; Fei Hao; Jiaxu He; Zhongjiang He; Qihan Hu; Jian Kang

**Affiliation**: Xingchen AGI Lab; China Telecom

**Abstract**

> We present Xing-Audio, an open speech technology stack for real-world speech understanding and generation, bringing together scalable data infrastructure, large-scale speech resources, specialized models, evaluation frameworks, and ASR and TTS services. At its foundation is an open-source distributed pipeline that has produced 1.965 million hours of structured speech resources across Mandarin, English, and 10 Chinese dialect groups. Our specialized models extend speech processing beyond conventional transcription to multidialect recognition, nonverbal vocalization recognition, speech restoration, and target speaker extraction. DialectASR achieves the lowest average character error rates among evaluated models on two public multidialect benchmarks, and NVVASR consistently outperforms all evaluated comparison models across four benchmarks. To assess capabilities beyond recognition accuracy, we develop TELEVAL for spoken interaction, GSREval for speech-grounded generative recognition, and REAL-Judge for fine-grained speech preference evaluation. REAL-Judge achieves a Pearson correlation of 0.96 with human-annotated system win rates. The stack further includes application-oriented ASR and TTS services supporting contextual understanding, structured outputs, and controllable speech generation. By providing reusable tools, data resources, models, and evaluation methods, Xing-Audio lowers the barriers to speech research and application development.

**Key findings**

- **Finding**: 分布式流水线从 2.526 million hours 原始音频筛出 1.965 million hours 可用语音，其中方言 465,192 hours、普通话 1 million hours、英语 500,000 hours，覆盖 10 个中文方言群。
- **Inference**: 方言与混合普通话语音的公开资源稀缺，是该栈把方言识别、非语言发声识别与目标说话人提取都做成独立模型的根本原因。
- **Recommendation**: 做中文方言或口语交互研究可直接复用其数据管线与 REAL-Judge，并把方言混合语音与真实对话单独列为评估项。

**Key figures**

*Framework - Xing-Audio technology stack. Solid arrows show conceptual relationships between layers; dashed arrows indicate intended evaluation and application feedback.*

![Xing-Audio Technical Report - framework](res/2612.14389_framework.png)

**Why this ranks #2**: 以 1.965 million hours 可用语音（原始 2.526 million hours）、普通话加英语加 10 个中文方言群为底座，配上面向 60 种方言的 LLM-ASR、支持双向流式与快速声音克隆的 LLM-TTS 服务，以及 TELEVAL、GSREval、REAL-Judge 三套评测，是中文方言语音研究少有的整套开源基座。

---

### 3. VoxNexus-ASR-v1: Compact On-Device Streaming Speech Recognition

**arXiv**: [2612.14803](https://arxiv.org/abs/2612.14803) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, on-device-asr, streaming-asr, zipformer-transducer, quantized-export, edge-benchmark, VoxNexusAI | **Categories**: cs.SD | **Pages**: 29

**Authors**: Mingjie Chen; Hengyao Bao; Xiao Li; Yuanzhong Zheng; Youhai Jiang; Xuemin Zhao

**Affiliation**: VoxNexusAI

**Abstract**

> Automatic speech recognition (ASR) faces a dual divide in deployment and evaluation: cloud APIs incur recurring costs and require connectivity, server-scale models exceed mobile budgets, and mainstream benchmarks and compact models remain skewed toward clean read speech -- leaving noisy, far-field, accented, code-switched, and child/senior speech underserved. We show that sub-30M models can narrow this gap across diverse real-world domains while running faster than real time even on budget phones. We make three contributions: (1) we release VoxNexus-ASR-zh-28M-v1 and VoxNexus-ASR-en-24M-v1, open-weight Zipformer transducers supporting 0.96 s causal streaming and offline decoding from one set of weights; (2) we open-source Open VN, a unified Chinese Mandarin and English ASR benchmark (47 components, 1,246 h) scoring 115 streaming and offline configurations across on-device, server-scale, and cloud systems; and (3) we profile on-device efficiency across six phones down to a 2 GB, 32-bit entry device. On Open VN, our models reach 12.76% Chinese Mandarin CER and 13.09% English WER in 0.96 s streaming -- beating 154M X-ASR (0.96 s), 809M Whisper large-v3-turbo, and 4.4B X2Streaming-ASR (0.08 s) -- and 11.35% / 11.81% offline (also beating 980M Canary-1B-v2 on English), with the widest gains outside clean read speech. On the seven public Open ASR Leaderboard sets, VoxNexus-ASR-en-24M-v1 reaches 8.03% offline (9.00% streaming) WER, beating Whisper large-v3-turbo while rivaling Canary-1B-v2. Across all six phones, quantized exports run faster than real time on open-source runtimes, while the VoxNexus-proprietary engine reaches 7.5-185x real time with sub-second English first-word latency. Models (ONNX and 8-bit MNN): https://huggingface.co/collections/voxnexusai/voxnexus-asr Open VN benchmark: https://github.com/VoxNexusAI/voxnexus-asr-bench

**Key findings**

- **Finding**: Open VN 含 47 个组件、116 个评测单元、约 1,246 小时（中文 20 组件约 380.0 小时、英文 27 组件约 865.6 小时），在同一协议下评测 115 种流式与离线配置。
- **Inference**: 打通端侧、服务器与云端系统的统一协议让流式与离线差距可以被直接读出，不再被单一干净朗读榜单掩盖。
- **Recommendation**: 端侧语音选型可直接采用其 0.96 秒流式 INT8 导出，并按 47 个组件的宏平均而非单一干净朗读集来评估精度。

**Key figures**

*Framework - VoxNexus-ASR-zh-28M-v1 (28M) and VoxNexus-ASR-en-24M-v1 (24M) push the lower-left accuracy–size Pareto frontier across all three benchmarks, matching or surpassing models with 4–40× more para*

![VoxNexus-ASR-v1: Compact On-Device Streaming Speech Recognition - framework](res/2612.14803_framework.png)

**Why this ranks #3**: 28M 的中文版与 24M 的英文版用同一套权重同时支持 0.96 秒因果流式与全上下文离线解码，在 Open VN 上取得 12.76% 中文 CER 与 13.09% 英文 WER，胜过 154M 的 X-ASR 与 809M 的 Whisper large-v3-turbo，并在 2GB 32 位入门机上跑出 7.5 至 185 倍实时，是端侧流式识别的性价比标杆。

---

## 语音 LM 的 RL 与偏好优化 · `speech_rl` (2 papers)

本轮 2 篇，rel≥9 供给正好 2 篇、全部入选。LLM-based ASR 端到端复现：CTC 预训练声学编码器、adapter 加 LM 解码器做 SFT，再用 GRPO 对解码器做 RL 后训练并逐阶段消融，1B 参数级英文 ASR 达到 SoTA。LongCat-AudioDiT2 统一 AR 与 NAR 扩散 TTS 的后训练：block-wise flow matching 扩展 NAR、扩散专用 RL、DMD 蒸馏与 Self-Forcing，蒸馏提速 7 到 20 倍且 RL 抵消了蒸馏掉点。这一格的 rel≥5 候选总共只有 4 篇，rel≥9 只有 2 篇——供给仍然是硬瓶颈。

### 4. How to Train a Frontier LLM-based ASR Model

**arXiv**: [2612.15931](https://arxiv.org/abs/2612.15931) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `speech_rl` | **Tags**: duplex-speech, llm-based-asr, grpo-reinforcement-learning, ctc-pretraining, encoder-adapter-decoder, ablation-study, Apple | **Categories**: cs.CL, cs.SD | **Pages**: 10

**Authors**: Shiladitya Dutta; Zakaria Aldeneh; Shaoen Qin; Loren Lugosch; Zijin Gu; Tatiana Likhomanenko

**Affiliation**: Apple

**Abstract**

> Public Automatic Speech Recognition (ASR) leaderboards are dominated by systems that attach an acoustic encoder to a pre-trained large language model (LLM). These models' training stages mirror those of LLMs: pre-training, supervised fine-tuning (SFT), and reinforcement learning (RL). Yet progress in state-of-the-art (SoTA) ASR models is almost exclusively documented through technical reports that omit many training and ablation details, leaving it unclear which decisions drive frontier performance. To address this gap in the literature, we build one such system end to end: CTC pre-training of the acoustic encoder, SFT of an adapter and language model decoder, and RL post-training of the decoder with GRPO. At each stage, we ablate and sweep the design space, reporting which architecture and training choices improve or degrade word error rate. The resulting model achieves SoTA performance on English ASR among competing systems in the 1-billion-parameter class.

**Key findings**

- **Finding**: 三阶段数据量递减——编码器预训练 48M 小时（98/2 伪标注与人工标注）、SFT 1M 小时（70/30）、RL 6k 小时全人工标注，GRPO 每条 utterance 采样 K=8 个 rollout。
- **Inference**: RL 相对 SFT 让 dev-avg 再降 0.56%，而同样数据上继续 SFT 反而让 dev-avg 退化 0.96%，说明增益来自训练方法而非数据曝光。
- **Recommendation**: 复现时优先调采样温度（0.3 到 0.8 对应 8.19% 到 8.02%）与 SpecAugment 域随机化，并去掉有害的 SFT 辅助交叉熵损失。

**Key figures**

*Framework - Diagram of LLM-based ASR architecture. An acoustic encoder processes audio into latent tokens which are fed through an adapter into the language model which then auto-regressively generates t*

![How to Train a Frontier LLM-based ASR Model - framework](res/2612.15931_framework.png)

**Why this ranks #4**: 把 995M 的 LLM-ASR 完整拆成 CTC 编码器预训练、适配器与语言模型 SFT、GRPO 后训练三段并逐段公开消融：RL 以负 WER 为奖励、每条采样 K=8 个 rollout，使 dev-avg 相对 SFT 再降 0.56%，最终 test-avg 7.67% WER 在 1B 以内档位领先。

---

### 5. LongCat-AudioDiT2: Unified Post-Training for Autoregressive and Non-Autoregressive Diffusion TTS

**arXiv**: [2612.16022](https://arxiv.org/abs/2612.16022) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `speech_rl` | **Tags**: duplex-speech, diffusion-tts, reinforcement-learning, few-step-distillation, self-forcing, reward-hacking, Meituan LongCat Team | **Categories**: cs.SD, eess.AS | **Pages**: 18

**Authors**: Detai Xin; Chengzuo Yang; Chen Huang; Guoqiao Yu; Guanglu Wan; Xunliang Cai

**Affiliation**: Meituan LongCat Team

**Abstract**

> Post-training for diffusion-based text-to-speech (TTS) relies on reinforcement learning (RL) and few-step distillation. However, existing literature largely investigates these components in isolation, lacking a cohesive post-training paradigm. To bridge this gap, we present a fully unsupervised, unified post-training framework applicable to both autoregressive (AR) and non-autoregressive (NAR) diffusion TTS. Initially, we extend the NAR LongCat-AudioDiT to an AR variant utilizing block-wise flow matching. We then introduce a diffusion-tailored RL algorithm to enhance generation capabilities, followed by Distribution Matching Distillation (DMD) to distill the model into a few-step generator for rapid inference. To ensure training stability, we design architecture-specific strategies, notably employing a Self-Forcing mechanism to mitigate the exposure bias inherent in AR diffusion TTS. Furthermore, we leverage Low-Rank Adaptation to enable parameter-efficient post-training, achieving performance on par with full-parameter fine-tuning at a fraction of the parameter cost. Extensive evaluations indicate that incorporating simple reward functions significantly improves model robustness and speech quality, while distillation yields a 7x to 20x speedup. Crucially, integrating RL mitigates the performance degradation typically associated with distillation, with the entire pipeline requiring no supervised data. Finally, our ablation shows that reinforcing the teacher before distillation yields larger gains than adding RL to student distillation, suggesting that teacher quality is the main factor limiting few-step student performance in our setting. The model weights, training code, and inference code will be publicly released.

**Key findings**

- **Finding**: 联合目标取 λNFT=1.0、λDMD=0.1，DMD 采用 D-DMD 形式且 CFG scale 为 4.0，RL 用 diffusionNFT，全流程只需无标注文本数据，LoRA 使显存占用下降超过 10 倍。
- **Inference**: 先强化教师再蒸馏的收益大于给学生的蒸馏过程加 RL，说明少步学生的上限主要由教师能力决定而非蒸馏与 RL 的联合技巧。
- **Recommendation**: 迁移到自回归扩散 TTS 时必须同时加 Self-Forcing 缓解暴露偏差与基于时长阈值的奖励惩罚，否则会出现语速异常的奖励黑客。

**Key figures**

*Framework - Overview of LongCat-AudioDiT2 featuring a unified post-training framework applicable to both NAR and AR diffusion-based TTS models. Our method applies DMD and diffusionNFT concurrently to a*

![LongCat-AudioDiT2: Unified Post-Training for Autoregressive and Non-Autoregressive Diffusion TTS - framework](res/2612.16022_framework.png)

*Result - Overview of the AR diffusion TTS model based on block conditional flow matching (BCFM) described in Section 3.2. Left: The training paradigm of BCFM. The three inputs are concatenated along*

![LongCat-AudioDiT2: Unified Post-Training for Autoregressive and Non-Autoregressive Diffusion TTS - result](res/2612.16022_result.png)

**Why this ranks #5**: 把少步蒸馏与强化学习合并成同一套无监督后训练流程：DMD 与 diffusionNFT 同时作用于预训练教师，得到 7 至 20 倍推理加速，同时用 WER、说话人相似度、UTMOS、DNSMOS 四个奖励守住质量，并针对自回归变体加入 Self-Forcing 与时长奖励抑制奖励黑客。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- duplex_speech axis final count: 5
- Wild-cards in this axis: 0
- Figure assets: 2026-12-11/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-11_duplex_speech_entry.md`.
