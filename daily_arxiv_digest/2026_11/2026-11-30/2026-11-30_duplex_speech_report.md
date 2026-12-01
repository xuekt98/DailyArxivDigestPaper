# Mine Arxiv Daily Digest - 2026-11-30 (全双工语音与语音 LM Axis, 2 papers)

**Generated**: 2026-12-01 18:41 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-11-26,2026-11-27 (announced 2026-11-30 01:00 UTC)

**Batch window**: 2026-11-25T19:00:00Z .. 2026-11-27T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: duplex_speech (2 papers, base 12, cap 20)

**Directions**: duplex_speech_core (1), speech_rl (1)

**Selection**: 2 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 全双工 / 实时 / 流式语音语言模型、speech-to-speech 语音助手、TTS / 语音克隆 / 语音转换，以及语音大模型的 RL 与奖励模型

**Wild-card**: 0 篇 —— duplex_speech_core 只有 34 篇够格候选（rel≥8 仅 4 篇）、speech_rl 够格候选仅 2 篇，供给本身就不足；按「让出而不是被填充」的口径，缺的 10 个名额让给其他轴，没有一篇靠邻接选题补位。

本轴只有 2 篇 vs 基准 12，缺 10 个名额，是最近几轮里最大的结构性缺口。证据链完整：候选池 1878 篇里 primary 落在 duplex_speech_core 的有 34 篇（够格 rel≥5 的 34 篇、rel≥8 仅 4 篇），而 speech_rl 的够格候选只有 2 篇——这一批 arXiv 里只出现了 1 篇用 GRPO 训练语音模型的论文，不是归类漏了，是供给本身断档。缺的 10 个名额按规则流向 aigc_visual、llm_vlm 与 world_embodied。

---

## 全双工语音与语音 LM · `duplex_speech_core` (1 papers)

1 篇是整条语音线本批唯一的入口，而且它不是模型而是基准。μ-Bench 构造了 20 个领域 800 个用例（其中 408 个带工具增强）的全双工多用户语音 agent 基准，用 JTS 与 ATC 两个指标度量，13 个语音 agent 里最强商用系统 tool-free 只有 62.24%、tool-augmented 65.44%，开源权重模型全部低于 20%。这三件事被放进同一个基准里——共享上下文里的多用户、工具调用与全双工打断，正好是全双工语音助手真正的难点所在。

### 1. $μ$-Bench: Benchmarking Multi-User Task Completion in Shared Interaction Voice Agents

**arXiv**: [2611.34920](https://arxiv.org/abs/2611.34920) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, multi-user-voice-agent, full-duplex, joint-task-success, atc-diagnostics, tool-authorization, Shanghai Artificial Intelligence | **Categories**: cs.AI, cs.CL | **Pages**: 28

**Authors**: Qihao Lin; Guanxu Chen; Shuhang Zheng; Xiaoya Lu; Jingyi Yang; Terumi Chiba; Wenyi Yu; Chao Zhang; Zhuan Shi; Jing Shao

**Affiliation**: Shanghai Artificial Intelligence Laboratory; Shanghai Jiao Tong University; University of Chinese Academy of Sciences; Fudan University; Tsinghua University

**Abstract**

> Voice agents in shared spaces must satisfy interdependent multi-user requests while upholding per-user authority, privacy, and task constraints. Existing evaluations offer limited coverage when participants react throughout a session. We introduce $μ$-Bench, a benchmark for joint task completion in closed-loop, full-duplex multi-user voice interaction. Simulated participants act from isolated profiles of goals, knowledge, and permissions, adapting to the agent's speech and tool outcomes. Across 20 domains, 100 scenarios vary group size, acoustics, and follow-up demands to form 800 cases (408 tool-augmented, 392 tool-free). Joint Task Success (JTS) requires all user goals, privacy boundaries, and terminal states to hold jointly, while Pure JTS further disallows unauthorized tool calls; Attribution, Threading, and Coordination (ATC) diagnostics localize failures. Across 13 voice agents, proprietary systems peak at 62.24\% tool-free and 65.44\% tool-augmented success, while open-weight models remain below 20\%. ATC diagnostics show that open-weight models lag primarily in multi-turn attribution and threading, and controlled contrasts reveal that larger groups consistently degrade joint task success across capable systems. By coupling reactive multi-user simulation with verifiable session-level outcomes, $μ$-Bench provides a rigorous testbed for shared voice agents.

**Key findings**

- **Finding**: 基准覆盖 20 个领域、100 个基础场景，按群体规模 / 声学真实性 / 追问需求三个二元轴的 2^3 组合扩成 800 个用例（408 工具增强、392 无工具）；13 个语音代理中闭源最高为 62.24%（Grok Voice 3.0，无工具）与 65.44%（GPT-Realtime-2，工具增强）JTS，8 个开源模型全部低于 20%（MiniCPM-o 4.5 为 19.39%）。
- **Inference**: 开源模型的 Threading 最高仅 8.07%（Freeze-Omni 为 0.00%），而 Coordination 却高达 76.43–87.17%，说明只守住权限与隐私边界、丢掉多轮线程的模型会在会话级 JTS 上直接崩盘，单看合规率会严重高估其多用户能力。
- **Recommendation**: 评测共享场景语音代理时同时报 JTS 与 Pure JTS，并按 2–3 人与 4–7 人做匹配对比：21.81–71.81% 的工具增强 episode 含越权调用，剔除后 JTS 再掉 11.0–24.0 个百分点，而人数从 2–3 扩到 4–7 使闭源聚合 JTS 相对下降 19.64–29.48%。

**Key figures**

*Framework - Overview of µ-Bench: multi-user task coordination and domain coverage. Left (Top): A shared full-duplex voice agent*

![$μ$-Bench: Benchmarking Multi-User Task Completion in Shared Interaction Voice Agents - framework](res/2611.34920_framework.png)

*Result - Overview of the µ-Bench simulation and evaluation framework. Left (Multi-User Simulator): Guided by a Playbook,*

![$μ$-Bench: Benchmarking Multi-User Task Completion in Shared Interaction Voice Agents - result](res/2611.34920_result.png)

**Why this ranks #1**: 闭环全双工多用户语音代理基准：20 个领域、100 个基础场景经 2^3 因子设计扩成 800 个用例（408 工具增强 / 392 无工具），13 个被测代理里闭源最高 62.24%（无工具）与 65.44%（工具增强）JTS，8 个开源模型全部低于 20%（MiniCPM-o 4.5 为 19.39%）。它评的是全双工交互本体（架构、数据、评测、benchmark），全程不使用 RL，按「RL 优先」的归类口径应留在 duplex_speech_core 而非 speech_rl。

---

## 语音 LM 的 RL 与偏好优化 · `speech_rl` (1 papers)

1 篇把「用 RL 训语音模型」落到了 TTS 的多目标指令跟随上。InstructTTS-OPD 不是直接用 RL 训一个多目标模型，而是先用 GRPO 训出三个单目标教师，再用 on-policy distillation 把它们融合，并用 conflict-aware velocity fusion 处理多目标之间互相抬高又互相压制的「见涨效应」。这条路径对全双工语音同样有参考价值：单目标专家加蒸馏，比直接对多目标做奖励设计要稳。

### 2. InstructTTS-OPD: On-Policy Distillation for Multi-Objective Instruction-Following TTS

**arXiv**: [2611.33937](https://arxiv.org/abs/2611.33937) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `speech_rl` | **Tags**: duplex-speech, on-policy-distillation, grpo-teacher, flow-matching-tts, conflict-aware-fusion, dnsmos-reward, Zhejiang University | **Categories**: cs.AI, cs.LG, eess.AS | **Pages**: 15

**Authors**: Haitao Li; Tian Tan; Yuguang Yang; Guanrou Yang; Wenhao Guan; Chenglin Li; Shan Yang; Xie Chen

**Affiliation**: Zhejiang University; Shanghai Innovation Institute; Shanghai Jiao Tong University; Xiamen University; Tencent Hunyuan

**Abstract**

> Instruction-following text-to-speech (Instruct-TTS) renders a target transcript in the manner described by a free-form natural-language instruction, and a good rendition must succeed on three fronts at once: following the instruction, pronouncing the transcript correctly, and sounding natural. Reinforcement learning has become the standard way to post-train such generative models toward human preferences, and TTS systems increasingly adopt it. When the three objectives are optimized together under a single scalar reward, typically with group relative policy optimization (GRPO), training tends to be unstable: the objectives compete, and the shared update drifts toward whichever one is easiest to improve, producing a seesaw among them. We instead adapt on-policy distillation (OPD), which fuses several single-objective teachers by matching their velocity fields on the student's own rollouts. Realizing this for Instruct-TTS first calls for a sound reward on each axis, which we analyze carefully: a distilled Qwen-Omni proxy for the costly Gemini judge, dialect-free data for the WER reward, and DNSMOS in place of the language-biased UTMOS. We then train three single-objective teachers with GRPO and fuse them with OPD, routing each rollout to the instruction-following or WER teacher by its data domain and letting every rollout additionally follow the MOS teacher for quality. This lets instruction following and intelligibility improve together without a trade-off, but the quality target conflicts with instruction following, so following it additively reintroduces the seesaw. We therefore propose conflict-aware velocity fusion, which projects the quality target off the direction that opposes the primary objective before fusing, and show that it markedly reduces the instruction-following/quality trade-off. The fused model improves over scalar-reward GRPO on all three objectives at once.

**Key findings**

- **Finding**: 蒸馏出的 Qwen2.5-Omni-7B IF 奖励代理在 42 个（模型, 训练步）检查点上与 Gemini 裁判高度一致（Pearson r=0.953、Spearman ρ=0.913）；最终融合模型在 zh DSD 上 IF 81.1%、CER 2.25%、DNSMOS 3.28，优于标量奖励 GRPO 的 77.0% / 2.34 / 3.25。
- **Inference**: 训练约 15 步后质量更新方向与主目标方向的中位余弦相似度转负、冲突帧几乎占满全部帧，说明指令遵循与质量的跷跷板是逐帧几何冲突的必然产物，标量奖励权重再怎么调也只能平移平衡点。
- **Recommendation**: 做多目标 TTS 后训练先把三轴奖励分别做对：WER 教师必须用无方言数据（带方言时 IF 停在 10% 附近，去掉方言后高 3–7 倍），质量用 DNSMOS 而非有中英偏置的 UTMOS（英文比中文高 0.72 分、占其量程 17.9%），再用按数据域路由加冲突感知速度融合。

**Key figures**

*Framework - Overview of InstructTTS-OPD. Three single-objective teachers (IF, WER, MOS), each trained with GRPO, are evaluated on the student’s own on-policy flow-matching rollouts and supply dense per-*

![InstructTTS-OPD: On-Policy Distillation for Multi-Objective Instruction-Following TTS - framework](res/2611.33937_framework.png)

*Result - Distilled Qwen-Omni IF proxy vs. the Gemini judge, one point per (model, step) checkpoint scored on zh DSD. x = proxy IFqwen, y = Gemini IF.*

![InstructTTS-OPD: On-Policy Distillation for Multi-Objective Instruction-Following TTS - result](res/2611.33937_result.png)

**Why this ranks #2**: 先用 GRPO 训出 IF / WER / MOS 三个单目标 teacher，再在学生自己的流匹配 rollout 上用 on-policy 蒸馏做速度场融合：zh DSD 上 IF 81.1%、CER 2.25%、DNSMOS 3.28，三轴同时优于标量奖励 GRPO 的 77.0% / 2.34 / 3.25，单轴 IF 教师可达 82.1。训练方法是 RL 后训练 TTS 模型，因此归 speech_rl。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- duplex_speech axis final count: 2
- Wild-cards in this axis: 0
- Figure assets: 2026-11-30/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-11-30_duplex_speech_entry.md`.
