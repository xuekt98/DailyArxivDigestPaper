# Mine Arxiv Daily Digest - 2026-12-02 (全双工语音与语音 LM Axis, 2 papers)

**Generated**: 2026-12-03 10:30 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-11-28,2026-11-29,2026-11-30,2026-12-01 (announced 2026-12-02 01:00 UTC)

**Batch window**: 2026-11-27T19:00:00Z .. 2026-12-01T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: duplex_speech (2 papers, base 12, cap 20)

**Directions**: duplex_speech_core (2), speech_rl (0)

**Selection**: 2 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 全双工 / 实时 / 流式语音语言模型、speech-to-speech 语音助手、TTS / 语音克隆 / 语音转换，以及语音大模型的 RL 与奖励模型

**Wild-card**: 0 篇 —— duplex_speech_core 只有 49 篇够格候选（rel≥9 仅 2 篇）、speech_rl 够格候选仅 4 篇且 rel≥9 为 0，供给本身就不足；按「让出而不是被填充」的口径，缺的 10 个名额让给其他轴，没有一篇靠邻接选题补位。

本轴只有 2 篇 vs 基准 12，缺 10 个名额，是连续第 4 轮供给不足，也是四轮里断供最严重的一次。证据链完整：候选池 2444 篇里 primary 落在 duplex_speech_core 的有 49 篇够格候选（rel≥9 只有 2 篇），speech_rl 的够格候选只有 4 篇且 rel≥9 为 0。两个席位被那 2 篇 rel≥9 占据后，3 篇 rel≥8 的 speech_rl 候选与 1 篇 rel5 被挤掉。按「让出而不是被填充」的口径，缺的 10 个名额让给了 aigc_visual 与 world_embodied。

---

## 全双工语音与语音 LM · `duplex_speech_core` (2 papers)

2 篇都落在「实时」的硬指标上。ProactiveAudioBench 把「持续聆听、按规则主动提醒」做成基准：4 个任务族、22 个子任务、1999 条带参考触发时间的请求，23 个模型-接口配置里最高的完整执行率只有 35.1%，原生流式联合召回全部低于 12%、原生计数召回仅 0.8% 到 5.2%，说明瓶颈同时在规则执行与计数时序定位。Sage-Interaction 则把全双工音视频交互与异步任务委派合进同一个 omni 模型，FD-Bench V1.5 综合分 80.73、接管延迟 1.29 秒、委派出话 1.02 秒，并用 listen、speak、delegate 三个动作 token 显式学习「何时该说、何时该沉默」。

### 1. ProactiveAudioBench: Evaluating Condition-Driven Responses in Audio Streams

**arXiv**: [2611.41621](https://arxiv.org/abs/2611.41621) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, audio-stream, proactive-response, notification-timing, event-counting, benchmark, Tsinghua University | **Categories**: cs.AI, cs.SD, eess.AS | **Pages**: 29

**Authors**: Meng Gao; Yunfei Chu; Yifan Yang; Hui Wang; Wenxiang Guo; Qi Chen; Zihan Liu; Ling Wang; Yinsong Yan; Wen Huang; Xize Cheng; Yuxuan Wang

**Affiliation**: Tsinghua University; Alibaba Token Hub, Alibaba Group; Shanghai Jiao Tong University; Nankai University; Zhejiang University

**Abstract**

> As multimodal models advance from offline understanding to real-time interaction, audio assistants must continuously monitor user-specified targets and respond proactively when the requested conditions are met. Existing evaluations, however, do not systematically cover the diverse listening targets and notification requirements across sound, speech, and music. We introduce ProactiveAudioBench, comprising four task families and 22 subtasks across these three domains, including pronunciation correction, tool calling, musical section tracking, and matching against reference audio. These tasks combine diverse listening targets with rules specifying notifications at the first, every, or $N$th qualifying occurrence, while also testing whether models remain silent when conditions are unmet. The benchmark contains 1,999 listening requests with reference notification times and responses, curated through automated checks and two-stage human review. Our evaluation framework supports both simulated and native streaming and jointly assesses notification timing and response content. Experiments across 23 model-interface configurations show that high event coverage does not ensure reliable execution of listening requests, as models struggle to avoid both omissions and extra outputs. Further diagnostics reveal limitations in event counting and temporal grounding even without autonomous notification timing, suggesting that reliable listening requires improvements in both rule execution and the underlying audio capabilities.

**Key findings**

- **Finding**: 基准含 4 个任务族、22 个子任务、1,999 条聆听请求（声音 630 / 语音 759 / 音乐 610），正负样本 1,024 与 975 条，覆盖 1,583 个音频文件、约 26.1 小时。
- **Inference**: 事实问答与按原指令回应的配对实验中，4 模型 × 4 任务共 16 组里有 15 组是「事实答对、规则回错」，说明瓶颈同时在规则执行与计数时序定位，而非只是听感识别。
- **Recommendation**: 评测自己的音频助手时同时报负样本误报率与完整执行率，并把精确计数（三个开源模型仅 15.8%–31.7%）和时序定位 mIoU（5.9–10.5）当作独立能力基线单独跟踪。

**Key figures**

*Framework - Overview of ProactiveAudioBench.*

![ProactiveAudioBench: Evaluating Condition-Driven Responses in Audio Streams - framework](res/2611.41621_framework.png)

*Result - Data construction pipeline of ProactiveAudioBench, covering audio collection, annotation and composition, sample generation,*

![ProactiveAudioBench: Evaluating Condition-Driven Responses in Audio Streams - result](res/2611.41621_result.png)

**Why this ranks #1**: 把音频助手「持续聆听 + 按规则主动提醒」这一全双工核心能力做成可量化基准：23 个模型-接口配置里最高完整执行率只有 35.1%（Qwen3.5-Omni-Plus），原生流式联合召回全部低于 12%、原生计数召回仅 0.8%–5.2%，直接暴露实时语音交互的系统性短板。

---

### 2. Sage-Interaction, an Omni Interaction Model with Agentic Task Delegation

**arXiv**: [2612.02084](https://arxiv.org/abs/2612.02084) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, full-duplex, omni-model, task-delegation, turn-taking, agentic-assistant, Shanghai AI Lab | **Categories**: cs.AI | **Pages**: 17

**Authors**: Luxin Xu; Zhiqiu Zhang; Song Dai; Futing Wang; Yingpeng Ma; Yun Luo; Yansong Shi; Haodi Lei; Changlian Ma; Yuhan Zhu; Xuyang Hu; Yang Yang

**Affiliation**: Shanghai AI Lab

**Abstract**

> Assistants for everyday life and scientific work must engage with users in real time while carrying out tasks that can take substantially longer than a conversational response. We present Sage-Interaction, an interaction omni-model that combines full-duplex communication with agentic task delegation through asynchronous background execution. To train Sage-Interaction, we develop a role-playing multi-agent system that generates interaction data from real-world scenarios, such as travel planning and scientific calculation. We further introduce an asymmetric objective for audio-video supervision to account for denser audio signals and sparser video signals. At inference time, a real-time frontend delegates longer-running tasks to a backend while continuing to interact with the user; the frontend then incorporates returned results into the ongoing conversation. Across full-duplex audio evaluations, Sage-Interaction achieves state-of-the-art performance on FD-Bench V1.5 with an aggregate score of 80.73 and a turn-taking latency of 1.29 seconds. It also achieves strong performance on streaming video understanding, leading open-source video models. On agentic tasks, it achieves state-of-the-art delegation F1 on Daily Delegation, with a time-to-speech latency of 1.02 seconds.

**Key findings**

- **Finding**: Sage-Interaction 由 MiniCPM-o 4.5 初始化，FD-Bench V1.5 综合分 80.73（优于 Moss-Live 79.28、Realtime-Venus 78.84），FD-Bench V1 接管分数 84.87、延迟 1.29 秒，Daily Delegation 委派 F1 80.47、TimeSpeak 委派 F1 85.96。
- **Inference**: 训练目标对 <|listen|>、<|speak|>、<|delegate|> 分别赋权 1、5、30，且真实用户话轮结束处的 <|speak|> 权重升到 10，说明「何时不说话」被当作可学习的动作而不是副产品。
- **Recommendation**: 要复现全双工加异步委派路线可直接沿用其配方：音频 51.2k 条对话、视频每轮 877.2k 标注实例、64 张 H200、全局 batch 512、上下文 32,768，并把委派请求写成自包含 JSON 让后端独立执行。

**Key figures**

*Framework - Representative interaction scenarios for Sage-Interaction, spanning information retrieval, reminders, travel planning and scientific calculation.*

![Sage-Interaction, an Omni Interaction Model with Agentic Task Delegation - framework](res/2612.02084_framework.png)

*Result - Duplex format. The model receives successive <unit> blocks in stream order without explicit timestamp tokens. Each unit receives visual and audio embeddings at the corresponding placeholders*

![Sage-Interaction, an Omni Interaction Model with Agentic Task Delegation - result](res/2612.02084_result.png)

**Why this ranks #2**: 把全双工实时交互与异步任务委派合进同一个前端 omni 模型：FD-Bench V1.5 综合分 80.73（基线 MiniCPM-o 4.5 为 69.36）、接管分数 84.87、接管延迟 1.29 秒、委派出话时延 1.02 秒，并用 listen/speak/delegate 三动作 token 显式建模「何时该说、何时该沉默」，正落在全双工语音模型本体。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- duplex_speech axis final count: 2
- Wild-cards in this axis: 0
- Figure assets: 2026-12-02/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-02_duplex_speech_entry.md`.
