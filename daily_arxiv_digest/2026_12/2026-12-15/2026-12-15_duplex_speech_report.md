# Mine Arxiv Daily Digest - 2026-12-15 (全双工语音与语音 LM Axis, 6 papers)

**Generated**: 2026-12-15 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-14 (announced 2026-12-15 01:00 UTC)

**Batch window**: 2026-12-08T19:00:00Z .. 2026-12-14T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: duplex_speech (6 papers, base 9, cap 35)

**Directions**: duplex_speech_core (3), speech_rl (3)

**Selection**: 6 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 全双工 / 实时 / 流式语音语言模型、speech-to-speech 语音助手、TTS / 语音克隆 / 语音转换，以及语音大模型的 RL 与奖励模型

**Wild-card**: 0 篇 —— duplex_speech_core 47 篇、speech_rl 5 篇够格候选，本轴只拿到 6 个席位（基准 9）；按「让出而不是被填充」的口径，缺的 3 个名额让给其他轴，没有靠邻接选题补位。

本轴 6 篇 vs 基准 9，缺 3 个名额让给 world_embodied：duplex_speech_core 3 篇（基准 6）、speech_rl 3 篇（基准 3，正好打满，3 篇全是 rel≥9）；本轴 rel≥8 供给偏薄（core 4 篇、speech_rl 4 篇），按「薄 direction 让出而不是被填充」的口径不凑数，缺的 3 个名额由 world_embodied 轴吸收，本轴没有 rel≥9 落选。

---

## 全双工语音与语音 LM · `duplex_speech_core` (3 papers)

3 篇围绕全双工语音的「数据、中断、轮次」。EchoLoc 用多智能体零资源造出 18.5K 条（76.4 小时）可控表达口语对话数据，让 Thinker-Talker 先预测 VAD 与情绪轨迹再合成语音，VStyle 总分 3.43 升至 4.57（英）；AFTER 不重训自回归 TTS，用逐头 GMM-HMM 推断注意力对齐，VoxCPM2 中文 CER 6.58% 降到 3.60%，并复用对齐状态给出打断时的词进度；Fish Audio ATD 是开放权重多语言流式回合检测器，英文 EOT F1 92.5%、单会话中位延迟 7.5 ms。

### 1. Think Acoustically, Speak Expressively: Zero-Resource Agent-Driven Synthesis for Controllable Speech Dialogue

**arXiv**: [2612.21454](https://arxiv.org/abs/2612.21454) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, spoken-dialogue, expressive-tts, zero-resource-data, multi-agent, Tianjin Key Laboratory of Cognitive | **Categories**: cs.SD, eess.AS | **Pages**: 9

**Authors**: Siyuan Zhang; Tianrui Wang; Junyu Wang; Jian Zong; Peiyuan Jiang; Xiaobao Wang; Longbiao Wang; Shihai Xiao; Wang Geng; Bo Wen; Yuexian Hou; Jianwu Dang

**Affiliation**: Tianjin Key Laboratory of Cognitive Computing and Application, School of Artificial Intelligence, Tianjin University; Huawei Technologies Co., Ltd.; Shenzhen Institute of Advanced Technology, Chinese Academy of Sciences

**Abstract**

> Generating contextually appropriate expressiveness requires spoken language models to render complex, fine-grained nuances. While explicit control modeling addresses this, scaling annotated data is prohibitively expensive. Existing LLM-plus-TTS pipelines provide a scalable alternative, but often entangle speaker timbre with emotion, and assume, rather than verify, that the specified controls can be acoustically realized. To overcome this, we propose EchoLoc, a zero-resource data generation paradigm dedicated to controllable, highly expressive synthesis. EchoLoc leverages a multi-agent collaboration framework to mine situated queries from fiction and plan hierarchical expressive specifications, including valence-arousal-dominance coordinates and explicit emotion trajectories. A dual-path synthesis strategy assigns global timbre and local affect to complementary disentangled configurations. To ensure these complex controls are acoustically realizable, an automated closed loop diagnoses synthesis failures and iteratively refines the specifications. Crucially, we use this high-quality corpus to train a Thinker-Talker dialogue model that embeds these explicit controls as an intermediate representation. Rather than a black-box generation, the model is trained to first think by predicting the explicit control variables based on context before it talks to render the acoustic speech. Experiments demonstrate that internalizing this explicit control planning significantly enhances the model's contextual appropriateness, making complex and controllable expressiveness a reality, while ablation studies confirm the contribution of closed-loop calibration.

**Key findings**

- **Finding**: 从公有领域小说挖掘 20.8K 上下文与 20K 情境查询（10.4K 英文 / 9.6K 中文），首过评论器接受率 79.0%、修订再回收 13.7%，最终得到 18.5K 条（76.4 小时）训练语料，其中 46.2% 含句内情绪转换。
- **Inference**: 用 Spec Critic 与 Audio Critic 串联闭环（接受阈值 γ=0.72）把「可听性验证」前置到数据构造，能筛掉声学上不可实现的控制标注，从而支撑显式控制中间表示的监督学习。
- **Recommendation**: 构建可控表达语音数据时，可复用其双路合成（Design/Custom）+ 失败诊断回修 + 记忆检索的闭环，并让 Thinker 先预测 VAD/强度/情绪轨迹、Talker 仅依据该显式接口渲染。

**Key figures**

*Framework - Two gaps between understanding and expressive speech. Top: TTS follows an intended contour (a), whereas an SLM collapses understanding to text and produces flat speech (b). Bottom: An LLM→TT*

![Think Acoustically, Speak Expressively: Zero-Resource Agent-Driven Synthesis for Controllable Speech Dialogue - framework](res/2612.21454_framework.png)

*Result - EchoLoc. Top: Cooperating agents mine situated queries, construct hierarchical Global/Control plans, and synthesize candidate responses. The Spec and Audio Critics accept candidate samples a*

![Think Acoustically, Speak Expressively: Zero-Resource Agent-Driven Synthesis for Controllable Speech Dialogue - result](res/2612.21454_result.png)

**Why this ranks #1**: EchoLoc 是零资源、多智能体驱动的可控表达口语对话数据范式：从公有领域小说挖掘 20.8K 上下文与 20K 情境查询，首过评论器接受率 79.0%、修订再回收 13.7%，得到 18.5K 条（76.4 小时）训练语料，其中 46.2% 含句内情绪转换；基于 Qwen3-Omni 的 Thinker-Talker 先输出显式 VAD 与情绪轨迹控制再合成语音，VStyle 总分从 3.43 升至 4.57（英）/3.28 升至 4.44（中），属于 duplex_speech_core 的可控表达口语对话与 TTS 合成核心线。

---

### 2. AFTER: Intrinsic Alignment Feedback for Robust and Alignment-Aware Text-to-Speech

**arXiv**: [2612.21839](https://arxiv.org/abs/2612.21839) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, autoregressive-tts, attention-alignment, full-duplex, training-free, X-LANCE Lab | **Categories**: eess.AS | **Pages**: 18

**Authors**: Hankun Wang; Borui Zhang; Bohan Li; Zhihan Li; Yiwei Guo; Kai Yu

**Affiliation**: X-LANCE Lab, School of Computer Science, Shanghai Jiao Tong University; MoE Key Lab of Artificial Intelligence, Jiangsu Key Lab of Language Computing

**Abstract**

> Autoregressive (AR) text-to-speech (TTS) models can stream high-quality speech, making them attractive for full-duplex dialogue. However, adapting these models for full-duplex systems poses two challenges. The model must reliably synthesize difficult or long responses, and the dialogue system must know how much of a reply was spoken before an interruption. Addressing both challenges through model retraining or fine-tuning is costly, yet a pretrained TTS model's attention already encodes the correspondence between text and speech. We propose AFTER, a framework that uses this intrinsic alignment feedback for robust and alignment-aware synthesis while keeping the pretrained model frozen. We fit a Gaussian mixture hidden Markov model to each head's attention to infer its alignment state during synthesis. In Attention-Constrained Inference 2, these states guide soft masks that preserve each selected head's characteristic attention pattern and are applied efficiently within fused attention kernels. A lightweight calibrator reuses the same states to estimate text-speech alignment. Experiments across four AR TTS families show relative recognition-error reductions of up to 25.7% for English and 45.2% for Chinese on challenging inputs compared with unconstrained decoding, while preserving speaker similarity and predicted speech quality. Moreover, alignment calibration enables frozen TTS models to recover word boundaries both offline and online, achieving alignment accuracy comparable to dedicated forced aligners. Together, these results show that intrinsic alignment feedback can turn frozen pretrained AR TTS models into reliable, interruption-aware backbones for full-duplex spoken dialogue.

**Key findings**

- **Finding**: 在 Qwen3-TTS、CosyVoice3、VoxCPM2、dots.tts 四个 AR TTS 家族上，ACI 2 相比无约束解码在困难文本上最高相对降低英文识别错误 25.7%、中文 45.2%；VoxCPM2 英文 WER 从 9.56% 降到 7.10%，中文 CER 从 6.58% 降到 3.60%。
- **Inference**: 以各头拟合分布生成软掩码（默认 λ=0.99、τ=0.01）并保留注意力汇分量，比硬窗口 ACI/LACI 更能保留正确生成所需的注意力结构，且把控制融合进注意力核后无需重扫历史、适合流式服务。
- **Recommendation**: 若已有开源 AR TTS 要接入全双工对话，可先用 GMM-HMM 筛选对角对齐头并启用 ACI 2，再在少量 MFA 标注上训练轻量校准器获得在线词边界与打断进度估计，无需重训主干。

**Key figures**

*Framework - Overview of AFTER. Attention modeling infers alignment states from a pretrained TTS model. ACI 2 uses these states to guide decoding, while alignment calibration uses them to track synthesis p*

![AFTER: Intrinsic Alignment Feedback for Robust and Alignment-Aware Text-to-Speech - framework](res/2612.21839_framework.png)

*Result - Attention modeling and adaptive inference control. (a) A GMM-HMM captures each head’s characteristic attention pattern. (b) At each speech step, the inferred text position selects a head-speci*

![AFTER: Intrinsic Alignment Feedback for Robust and Alignment-Aware Text-to-Speech - result](res/2612.21839_result.png)

**Why this ranks #2**: AFTER 在不微调预训练自回归 TTS 主干的前提下，对每个注意力头拟合 3 分量 GMM-HMM 以推断对齐状态：Attention-Constrained Inference 2（ACI 2）用软掩码约束解码，在四个 AR TTS 家族、困难文本上最高相对降低英文识别错误 25.7%、中文 45.2%，VoxCPM2 英文 WER 9.56%→7.10%、中文 CER 6.58%→3.60%；轻量校准器复用同一状态输出离线/在线词边界以支撑全双工打断时的进度跟踪。

---

### 3. Fish Audio Automatic Turn Detection Technical Report

**arXiv**: [2612.21921](https://arxiv.org/abs/2612.21921) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, turn-detection, streaming, barge-in, voice-agent, Fish Audio | **Categories**: cs.SD | **Pages**: 20

**Authors**: Yifan Cheng; Shijia Liao; Jiahua Liu; Qingzheng Wang; Chang Zeng; Haoyang Zhang; Xiangyu Zhang; Xin Chen; Zeyuan Cui; Tianyi Guan; Shidong Li; Tianyu Li

**Affiliation**: Fish Audio

**Abstract**

> Natural spoken interaction with a voice agent requires knowing when to speak, wait, and yield the floor based on semantics, prosody, and conversational context. To enable this, we introduce Fish Audio Automatic Turn Detection (ATD), an open-weight multilingual streaming turn detector built to drop cleanly into modular voice-agent pipelines. Across multiple languages, ATD triggers revocable speculative reply drafting after semantically complete utterances and waits through brief mid-sentence pauses. During assistant playback, it separates backchannels such as "mm-hmm" from true barge-ins while filtering out third-party voices and background sounds. ATD combines a causal audio encoder with a 4B-parameter hybrid language-model backbone. It streams the user's audio in 320 ms chunks alongside a binary assistant-state token, predicting a turn token per chunk in a single forward pass. On one NVIDIA H200, our internal multi-session serving engine reaches 7.5 ms median per-chunk latency for a single session and 53.3 ms 99th-percentile latency across 640 concurrent real-time sessions under sustained load. We release ATD's model weights on Hugging Face (https://huggingface.co/fishaudio/realtime1-mini-atd). Readers can also explore and build voice agents at https://fish.ai.

**Key findings**

- **Finding**: 内部英文真实对话测试集上部署解码链达到 end of turn F1 92.5%、eager end of turn 90.7%、backchannel 92.3%，十种评估语言 end of turn F1 为 85.3%–92.8%；单张 H200 上 640 并发会话 10 分钟老化压测 p99 延迟 53.3 ms，最坏块延迟 138.3 ms。
- **Inference**: 把回合结束拆为可撤销的 eager end of turn、resumed 与最终 end of turn 三个事件 token，配合每块 320 ms 的单向推理，能在不反馈模型自身输出的同时把「语义完成即起草」与「续说即丢弃」纳入同一流式架构。
- **Recommendation**: 模块化语音代理可把 ATD 作为独立 turn detector 插入现有 ASR/TTS 级联；上线前建议在 −10 dB SNR 的噪声条件与 backchannel/第三方人声干扰下回归，并保留确认窗口与回合状态机约束事件序列。

**Key figures**

*Framework - Fish Audio ATD decides when a voice agent should listen, draft a reply, speak, and stop. Pink marks user speech, violet marks assistant speech, and gray marks third-party and background soun*

![Fish Audio Automatic Turn Detection Technical Report - framework](res/2612.21921_framework.png)

*Result - Fish Audio ATD architecture. Each 320 ms chunk appends an eight-token chunk row to the backbone: a fixed turn-slot placeholder (no output feedback), four causal audio-encoder embeddings from*

![Fish Audio Automatic Turn Detection Technical Report - result](res/2612.21921_result.png)

**Why this ranks #3**: Fish Audio ATD 是开源多语言流式 turn 检测器：0.6B 因果音频编码器 + Qwen3.5-4B 混合主干，按 320 ms 块单次非自回归前向预测 8 个 turn token，分离 eager end of turn / resumed / end of turn 与 backchannel、turn taken，内部英文真实对话集 F1 为 EOT 92.5%、eager EOT 90.7%、backchannel 92.3%，十种语言 EOT F1 85.3%–92.8%；单张 H200 上单会话中位延迟 7.5 ms、640 并发会话 p99 53.3 ms。

---

## 语音 LM 的 RL 与偏好优化 · `speech_rl` (3 papers)

3 篇把语音后训练的「奖励从哪来」补齐。LISTEN 把语音奖励做成 listwise：单模型处理 N∈[1,8] 个候选并给出全局排序，加免训练测试时位置去偏后排名 Spearman 0.390、ICC 0.394，接近人类一致性 Oracle 的 0.424/0.419，作为 GRPO 奖励还能改进 TTS。VoiceJudge 为中文合成语音建了 90,667 对偏好的九维奖励模型族，内部 3,256 对自然度与听众一致率 67.35%（跨系统 76.40%）。Fish Audio Realtime1-Mini 用 35B-A3B 混合线性注意力 MoE 与三阶段 GRPO 训出全双工语音输入代理，每轮思考缩短约 21%（179→142 token）。

### 4. LISTEN: A General Listwise Speech Reward Model with Test-Time Position Debiasing

**arXiv**: [2612.20609](https://arxiv.org/abs/2612.20609) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `speech_rl` | **Tags**: duplex-speech, speech-reward-model, listwise-ranking, position-debiasing, grpo, School of Computer Science | **Categories**: cs.SD | **Pages**: 14

**Authors**: Songcheng Xu; Yunzhe Hao; Hao Gu; Jun Yuan; Zhengkun Tian; Xiaocheng Yang; Jinkun Chen; Ye Bai; Zhao You; Shidong Shang

**Affiliation**: School of Computer Science, Peking University; Tencent; Institute of Automation, Chinese Academy of Sciences

**Abstract**

> Evaluating synthesized speech is a key bottleneck for Text-to-Speech (TTS) systems, as WER and Speaker Similarity have largely plateaued. The central challenge is judging higher-order expressiveness such as prosody, emotion, and naturalness. Human listening tests are accurate but labor-intensive and costly, limiting scalability; MOS predictors output an uninterpretable scalar per clip. Proprietary multimodal LLMs are costly, rate-limited, and cannot be trained. Recent dedicated speech reward models partially close this gap, yet they remain local (limited to pointwise or pairwise judgments), rigid in input cardinality, and biased by candidate ordering. Thus, we present LISTEN, a listwise speech-quality reward model that ingests a text prompt with a variable number of candidates and emits an interpretable analysis, fine-grained per-utterance scores, and a global ranking. LISTEN is built on three ideas: (i) Stronger: listwise judging conditions on all candidates jointly, injecting global ranking information that pointwise and pairwise judging cannot capture, thereby avoiding the intransitive preferences that local comparisons induce; (ii) Broader: a variable-cardinality model handles any number of candidates within one framework, unifying pointwise, pairwise, and listwise judging; and (iii) Fairer: Test-time Position Debiasing (TPD), a training-free procedure that marginalizes out position bias by averaging per-utterance scores over input permutations. LISTEN attains strong agreement with human judgments on scores and rankings, approaching Human Inter-Rater Consistency (Oracle) with only a 0.025 gap, while improving Ranking Spearman Correlation over Gemini-3-Pro by 46%. It also selects higher-quality samples, and improves TTS quality as a GRPO reward. Thus, it turns speech evaluation from an opaque scalar into an interpretable, rankable, trainable and alignable reward infrastructure.

**Key findings**

- **Finding**: 在 800 条人工标注测试集（N∈[1,8]，每基数 100 条，10 名标注员）上，Listen 通用版 SFT+GRPO 加 TPD 取得排名 Spearman 0.390、ICC 0.394，人类一致性 Oracle 为 Spearman 0.424、ICC 0.419，Gemini-3-Pro Listwise w/TPD 为 0.327 / 0.318。
- **Inference**: 位置偏差是系统性偏差，重复同序自反思（RSR）只降方差，而按平衡排列平均（K∈[4,6] 后趋于饱和）的 TPD 同时消除偏差与方差，因此在同等推理预算下稳定优于 RSR。
- **Recommendation**: 把语音奖励模型接入 TTS 的 GRPO 时，建议采用 TPD 并考虑与 CER+SpkSim 组合：论文表 3 中 Qwen3-TTS 在 zh-hard 上 CER 从 7.620 降至 5.820、GPT-Eval 从 8.115 升至 8.244。

**Key figures**

*Framework - Overview of Listen. From local (Pointwise / Pair- wise) to global (Listwise) speech-quality judgment.*

![LISTEN: A General Listwise Speech Reward Model with Test-Time Position Debiasing - framework](res/2612.20609_framework.png)

*Result - Pipeline Overview. The framework consists of three components: (a) Reasoning Dataset Construction and Supervised Finetuning (SFT) as Cold Start; (b) Heterogeneous-Supervision GRPO; and (c) T*

![LISTEN: A General Listwise Speech Reward Model with Test-Time Position Debiasing - result](res/2612.20609_result.png)

**Why this ranks #4**: LISTEN 把语音质量评估从逐句/成对扩展到 listwise：单个变基数模型统一处理 N∈[1,8] 个候选，联合输出分析、逐句分数与全局排序，并提出免训练的测试时位置去偏 TPD（对平衡排列取平均）；在 800 条人工标注测试集上，通用版 SFT+GRPO 加 TPD 的排名 Spearman 0.390、ICC 0.394，已接近人类间一致性 Oracle（0.424 / 0.419），且作为 GRPO 奖励可提升 Qwen3-TTS 质量，属于 speech_rl 的语音奖励模型与 RL 后训练线。

---

### 5. Fish Audio Realtime1-Mini Technical Report

**arXiv**: [2612.21664](https://arxiv.org/abs/2612.21664) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `speech_rl` | **Tags**: duplex-speech, full-duplex, voice-agent, grpo, hybrid-moe, Fish Audio | **Categories**: cs.AI, cs.CL, cs.SD | **Pages**: 14

**Authors**: Yifan Cheng; Shijia Liao; Jiahua Liu; Qingzheng Wang; Chang Zeng; Haoyang Zhang; Xiangyu Zhang; Xin Chen; Zeyuan Cui; Tianyi Guan; Shidong Li; Tianyu Li

**Affiliation**: Fish Audio

**Abstract**

> We present Fish Audio Realtime1-Mini, the speech-in, text-out reasoning model behind Fish Audio's full-duplex real-time voice agent. It pairs a causal streaming audio encoder with Realtime1-Mini-Thinker, a 35B-A3B hybrid linear-attention mixture-of-experts language model that reasons in an explicit thinking block before it replies or calls a tool. We convert a pre-trained non-causal audio encoder into a causal one, so that audio can be encoded as it arrives and never has to be encoded again, then align it to the frozen Realtime1-Mini-Thinker and keep it frozen for the rest of training. Realtime1-Mini-Thinker is then trained with audio-text mid-training, supervised fine-tuning for reasoning and voice-agent behavior, and three stages of reinforcement learning, the last on simulated noisy phone calls with interrupting callers, where one outcome reward trains how the model uses what it hears together with how it thinks and acts; during this stage its thinking per turn became about a fifth shorter. With a language model that activates 3B of its 35B parameters per token, our voice agent reaches an index of 84.9 on the Artificial Analysis Speech-to-Speech leaderboard, fifth among 23 systems; among the flagship real-time systems of major labs that we compare against, it is third on the index and first on Big Bench Audio (99.7) and $τ$-Voice 2.0 (80.7). On Audio MultiChallenge, evaluated on the standalone Thinker model (offline text-output, not the full-duplex voice agent) using the open-source release, Realtime1-Mini passes 63.6% of the multi-turn spoken dialogues; only Gemini 4 models score higher on the official text-output leaderboard. We open-source Realtime1-Mini, and readers can try our real-time voice agents at https://fish.audio.

**Key findings**

- **Finding**: 在 352 条留出模拟通话上，agentic RL 阶段后模型每轮平均思考从 179 降到 142 token（−21%）、中位数 97→85，思考超过 512 token 的轮次占比从 7.1% 降到 3.7%，整通电话思考总量从 4,090 降到 3,379 token（−17%），同时任务成功率更高。
- **Inference**: 结果奖励中只对超出每轮预算的思考 token 计费（预算 512/1,024，超出 2,500 部分双倍计费）并对失败通话同样计费，可以只用单一结果信号同时驱动「如何利用所听音频、思考多久、如何行动」三者的权衡。
- **Recommendation**: 复现实时语音代理时，可参考其把非因果音频编码器改造成因果滑窗（仅看过去 255 token、块内前瞻不超过 70 ms）并对齐后全程冻结的做法，以及不设 KL 惩罚、每组 8 样本、clip ratio 0.2 的 GRPO 配方与打断式模拟通话环境。

**Key figures**

*Result - Fish Audio Realtime1-Mini in the voice agent. Fish Audio ATD detects the end of the caller’s turn; inside Realtime1-Mini, a causal encoder encodes the caller’s audio and Realtime1-Mini-Think*

![Fish Audio Realtime1-Mini Technical Report - result](res/2612.21664_result.png)

**Why this ranks #5**: Fish Audio Realtime1-Mini 是面向全双工实时语音代理的语音输入、文本输出推理模型：因果流式音频编码器 + 35B-A3B 混合线性注意力 MoE（每 token 激活 3B）的 Realtime1-Mini-Thinker，经音频-文本 mid-training、两阶段 SFT 与三阶段 GRPO（最后阶段在带打断与噪声的模拟通电中仅用结果奖励，且不设 KL 惩罚）训练；其语音代理在 Artificial Analysis S2S 指数得 84.9（23 个系统中第 5），Big Bench Audio 99.7、τ-Voice 2.0 80.7，最终 RL 阶段使每轮思考缩短约 21%（179→142 token）。

---

### 6. VoiceJudge: Human-Aligned Reward Models for Multidimensional Speech Evaluation and Post-Training

**arXiv**: [2612.18832](https://arxiv.org/abs/2612.18832) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `speech_rl` | **Tags**: duplex-speech, speech-reward-model, pairwise-preference, multidimensional-evaluation, grpo, Audio | **Categories**: cs.SD, eess.AS | **Pages**: 20

**Authors**: Jingbin Hu; Wenkang Hou; Jianguo Zheng; Haoyu Zhang; Qirui Zhan; Xiaming Ren; Zihang Yang; Shengming Ling; Bengu Wu; Guirong Chang; Yingying Sun; Yunxiang Chen

**Affiliation**: Audio, Speech and Language Processing Group (ASLP@NPU), School of Computer Science, Northwestern Polytechnical University; Yutu Zhineng; Shenzhen Pimei Technology Co., Ltd.; State Key Laboratory of Novel Software Technology, Nanjing University; School of Intelligence Science and Technology, Nanjing University

**Abstract**

> An utterance can reproduce the intended words and speaker identity yet sound unnatural. We present VoiceJudge, a family of audio-only reward models for nine perceptual dimensions of Chinese synthesized speech. We construct 90,667 unique audio pairs by comparing candidates generated for the same text and reference voice, both within and across synthesis systems. Each model learns a dimension-specific scalar reward from pairwise preferences. On 3,256 internal naturalness comparisons, VoiceJudge agrees with listeners on 67.35\% of pairs, with higher accuracy across systems (76.40\%) than within a system (55.80\%). On 158 external pairs, it predicts 94 preferences correctly (59.49\%), compared with 91 for SpeechJudge-GRM, and selects the same utterance on every input-order reversal. In an A/B naturalness test on Qwen3-TTS, the mean listener preference for the model trained with VoiceJudge-guided group relative policy optimization was 59.2\%, with stronger preferences on difficult phrasing and narrative material. Our model will be open-sourced.

**Key findings**

- **Finding**: 在 3,256 条内部自然度比较上 VoiceJudge 与听众偏好一致率 67.35%（跨系统 76.40%、系统内 55.80%），在 158 条外部比较上正确 94 条（59.49%，SpeechJudge-GRM 为 91 条），并在全部输入顺序翻转中选出同一音频。
- **Inference**: 逐句独立打分再取分数差天然保证顺序一致，但系统内一致率 55.80% 仅略高于多数类基线 54.90%，表明同系统重复生成的细粒度偏好仍是当前奖励模型的主要瓶颈。
- **Recommendation**: 做中文 TTS 多维评测可按其九维拆分与质检流程构建成对数据；用于强化学习时建议把自然度奖励与字符错误率、说话人相似度联合优化，并用 150 条提示的 A/B 听测（GRPO 版偏好 59.2%）做最终验收。

**Key figures**

*Framework - Text distributions used in prompt construction. The left panel groups 20,215 texts by prosodic subtype. The right panel groups 33,516 records by application domain. Percentages use the total*

![VoiceJudge: Human-Aligned Reward Models for Multidimensional Speech Evaluation and Post-Training - framework](res/2612.18832_framework.png)

*Result - Illustrative reconstruction of the A/B annotation interface. Each utterance is rated on a five-point scale for each applicable dimension. The example shows five general dimensions and the sp*

![VoiceJudge: Human-Aligned Reward Models for Multidimensional Speech Evaluation and Post-Training - result](res/2612.18832_result.png)

**Why this ranks #6**: VoiceJudge 是面向中文合成语音九个感知维度（自然度、可懂度、表现力、标点/句内停顿及强调、省音、弱化、中英混读自然度）的纯音频奖励模型族，由 50 名筛选标注员在匹配文本与参考音色条件下构建 90,667 对偏好数据（57,982 跨系统 + 32,685 系统内）训练，逐维独立打分；内部 3,256 对自然度比较上与听众一致率 67.35%（跨系统 76.40%、系统内 55.80%），外部 158 对正确 94 对（59.49%，SpeechJudge-GRM 为 91），并以自然度奖励做 DPO、拒绝采样与 Qwen3-TTS 的 GRPO，A/B 听测平均人类偏好 59.2%，归属 speech_rl 语音奖励模型与后训练线。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- duplex_speech axis final count: 6
- Wild-cards in this axis: 0
- Figure assets: 2026-12-15/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-15_duplex_speech_entry.md`.
