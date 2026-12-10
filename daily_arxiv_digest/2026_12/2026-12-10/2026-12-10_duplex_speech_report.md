# Mine Arxiv Daily Digest - 2026-12-10 (全双工语音与语音 LM Axis, 7 papers)

**Generated**: 2026-12-10 23:00 CST

**Source**: arXiv cs.CV, cs.SD, eess.AS, cs.CL, cs.AI, cs.RO, cs.LG, cs.IR submissions, listing day 2026-12-09 (announced 2026-12-10 01:00 UTC)

**Batch window**: 2026-12-05T19:00:00Z .. 2026-12-09T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: duplex_speech (7 papers, base 12, cap 20)

**Directions**: duplex_speech_core (5), speech_rl (2)

**Selection**: 7 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 60 papers across 4 axes (target 60)

**Scope**: 全双工 / 实时 / 流式语音语言模型、speech-to-speech 语音助手、TTS / 语音克隆 / 语音转换，以及语音大模型的 RL 与奖励模型

**Wild-card**: 0 篇 —— duplex_speech_core 61 篇够格候选但 rel≥9 只有 5 篇、speech_rl 的 rel≥5 候选仅 4 篇，供给本身就不足；按「让出而不是被填充」的口径，缺的 5 个名额让给其他轴，没有一篇靠邻接选题补位。

本轴 7 篇 vs 基准 12，缺 5 个名额，是连续第 10 轮供给不足，但比上一份日报的 5 篇多了 2 篇。duplex_speech_core 的 5 篇 rel≥9 供给全部入选，speech_rl 拿到 2 篇（1 篇 rel≥9 + 1 篇 rel8）——该格的 rel≥5 候选本轮只有 4 篇，rel≥9 只有 1 篇，比上一轮略好。

---

## 全双工语音与语音 LM · `duplex_speech_core` (5 papers)

5 篇都在解「真实场景下语音到底好不好使」。分离：Conversation FM 用单个紧凑麦克风阵列在共享声学空间分离对话流，车内 2.5 小时真实多人对话把 2 到 4 人同时说话时的 WER 从超 90% 降到 7.8% 到 16.1%，0.6B 分组模型胜过 552B 语言模型。评测：DuplexWorld-Omni 是首个全双工视听实时交互 benchmark，360 个三阶段任务覆盖五个环境，九个系统 1133 小时实测中最强级联基线只有 31.7% 的任务能完成全部三阶段、仅处理 49.0% 的用户音频线索。并发与延迟：X-Live 用 action-gated 双分支并发说话与调用工具，AsyncVoiceBench 上 Pass@1 0.470 对最强外部基线 0.230；中层语音对齐把语音特征注入冻结 LLM 的第 3 到 8 层，17.68M 桥接层把 BFCL-v3 Pass@1 从 2.5% 提到 52.5%，本地 agent 仅占 3.15GB 内存。

### 1. Conversation FM: Tuning into Any Conversation in Acoustic Spaces

**arXiv**: [2612.12241](https://arxiv.org/abs/2612.12241) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, conversation-separation, microphone-array, speaker-grouping, on-device-llm, in-car-audio, University of Washington | **Categories**: cs.SD | **Pages**: 16

**Authors**: Liu Yang; Jinzhu Chen; Kamran Ali; Fan Bai; Shyamnath Gollakota

**Affiliation**: University of Washington; Zhejiang University; General Motors

**Abstract**

> We present Conversation FM, a novel system that separates every conversation in a shared acoustic space into its own stream using audio alone, so that users and AI agents can tune into the conversation they choose, like a radio station. Our key insight is that people in the same conversation coordinate when they speak and what they say, while people in different conversations do not. Conversation FM separates speakers with a single compact microphone array, transcribes each stream with word-level timestamps, and uses a small fine-tuned language model to group speakers into conversations. It estimates the number of conversations on the fly, handles groups of variable size, including a person on a phone call, and follows people as they move between conversations. We deploy Conversation FM in a car and compare mounting the array on the ceiling and on the dashboard, where occupants at the same angle must be separated by distance. In about 2.5 h of natural, concurrent conversations among up to four people in the car, Conversation FM reduces the word error rate with two to four simultaneous talkers from over 90% to 7.8-16.1%, and gets every conversation right in 85.4% and 82.5% of decisions with the ceiling and dashboard arrays, including phone calls, merges, splits and switches. Its 0.6B-parameter grouping model also outperforms a 552B-parameter language model across multiple conditions. System demo: https://youtu.be/2xAdnHCugEQ

**Key findings**

- **Finding**: 车内约 2.5 小时、最多四人的自然并发对话评测中，两到四名说话人同时发声时词错误率从超过 90% 降到 7.8-16.1%，顶置与仪表盘阵列下每个会话都判对的比例为 85.4% 与 82.5%。
- **Inference**: 把时间信息写进带词级时间戳的转写、再让语言模型同时权衡轮次与内容，比只用时间（84.3%）或只用内容（78.3%）都准，说明会话归属必须让文本语义与时序联合建模。
- **Recommendation**: 共享声学空间里的语音助手可直接复用分离加带时间戳转写加小模型聚类这条链路，端侧只需 0.6B 模型每 10 秒用前 150 秒转写重估一次会话归属。

**Why this ranks #1**: 它把谁在跟谁说话变成可解码问题：单个紧凑四麦克风阵列先分离出每个座位并输出带词级时间戳的转写，再由 0.6B 小模型按时间与内容把说话人归入会话；车内约 2.5 小时自然并发对话中，2 到 4 人同时说话时 WER 从 90% 以上降到 7.8-16.1%，顶置与仪表盘阵列的会话全对率为 85.4% 与 82.5%，0.6B 分组模型还反超 552B 的 DeepSeek-V4.1-Flash。

---

### 2. Easy to Reconstruct, Hard to Generate: Measuring the Writability of Speech Generation Targets

**arXiv**: [2612.14317](https://arxiv.org/abs/2612.14317) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, writability, speech-representation, speech-llm, talker, full-duplex, Adventists AI | **Categories**: cs.CL, cs.SD | **Pages**: 17

**Authors**: Jie Jin; Ziyin Ma; Min Yin; Jinyu Chen; Haigang Song; Zhaoyi Zhang; Shude Yang; Yu Yao

**Affiliation**: Adventists AI; College of Computer Science and Technology, Zhejiang University; Future Design Lab, ZJU Yangtze Delta Region Institute, Zhejiang University; University of Virginia; The University of Sydney

**Abstract**

> Speech generators are usually built on representations chosen for how faithfully they reconstruct audio: acoustic codec tokens or semantic speech tokens. We argue for a second criterion: how close a generator trained under a fixed budget gets to the representation's own reconstruction reference, which we call writability. We train the same 350M autoregressive talker, with the same data, architecture, steps and audio exposure, to write ten targets. With reconstruction references within 0.4 CER points, the writability gap on long Chinese and English replies is +0.4-0.8 points for the audio encoder space of a speech LLM (before or after its projector), +1.9 for semantic S3 tokens at a matching frame rate, and +2.9 for codec tokens, across two training seeds. Discreteness accounts for a large part of the codec's gap: regressing the continuous latent of the same codec, rendered by the same decoder, lowers it to +0.9-1.2, though independent recognisers still place it behind the encoder spaces. Continuity is not sufficient either: off-the-shelf Whisper features are as hard as semantic tokens (+2.2), whereas two encoders initialised from the same Whisper model and then trained inside audio LLMs, Qwen2-Audio and Kimi-Audio, are as easy to write as ours (+0.4 and +0.8). Fine-tuning Whisper on in-domain transcription roughly halves its gap whether it is read by its own decoder (+1.0) or by an LLM (+0.7); the difference between readers is within run-to-run variation. On short read sentences only the token targets stay clearly behind, and in a listening test the codec path is rated least natural. We then describe a full-duplex system that speaks in a speech LLM's own audio-input embedding: a 350M talker writes it (2.6% CER), a streaming decoder renders it with a prompted voice, the same frozen LLM reads its own output without re-encoding audio, and first audio arrives in 0.24 s on one H100.

**Key findings**

- **Finding**: 同一个 350M 自回归 talker 在相同数据、架构与 40k 步预算下，语音 LLM 编码器空间的可写性差距只有 +0.38 到 +0.77 个 CER 点，语义 S3 token 为 +1.92、codec token 为 +2.85，而同一 codec 的连续隐变量回归后降到 +0.96 与 +1.10。
- **Inference**: 重建能力最好的 codec 反而最难被生成，说明离散量化本身是主要障碍，而连续性也不是充分条件：现成 Whisper 特征仍和语义 token 一样难写（+2.22），必须像 Qwen2-Audio、Kimi-Audio 那样在音频 LLM 里继续训练才降到 +0.38 与 +0.75。
- **Recommendation**: 选语音生成目标时把可写性差距和重建质量一起报告，并优先考虑语音 LLM 自己的编码器空间；同一套系统还用 350M talker 直接写 LLM 输入空间，实现 0.24 s 首音的听说闭环。

**Key figures**

*Framework - Overview. The ear (frozen speech encoder and audio*

![Easy to Reconstruct, Hard to Generate: Measuring the Writability of Speech Generation Targets - framework](res/2612.14317_framework.png)

**Why this ranks #2**: 它先换掉评价标准：语音生成目标不只看重建保真度，还要看可写性，也就是固定预算下生成器距离该表示自身重建参考有多远。同一个 350M 自回归 talker、同样数据与 40k 步训练下，语音 LLM 编码器空间只差 0.38-0.77 个 CER 点，语义 S3 token 差 1.92，codec token 差 2.85；把同一 codec 的连续隐变量交给回归头，差距降到 0.96 与 1.10，并给出 350M talker 直接写 LLM 自身音频输入空间、首包 0.23-0.26 s 的全双工系统。

---

### 3. DuplexWorld-Omni: Live benchmarking of full-duplex audio-visual agents on everyday tasks

**arXiv**: [2612.14354](https://arxiv.org/abs/2612.14354) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, full-duplex, audio-visual-agent, tool-use, benchmark, simulated-environment, University of Maryland | **Categories**: cs.AI, cs.CV, cs.SD | **Pages**: 38

**Authors**: Aryan Vijay Bhosale; Kaousheik Jayakumar; Harshit Rajgarhia; Akhil Pothanapalli; Ramani Duraiswami; Abhishek Mukherji; Dinesh Manocha

**Affiliation**: University of Maryland, College Park; Centific Global Solutions, Inc.

**Abstract**

> Personal AI assistants must perceive and understand changes in their surroundings while interacting with them and simultaneously maintaining a conversation with the user. Existing benchmarks do not evaluate full-duplex audio-visual interaction in evolving environments where an assistant's actions shape subsequent events and task outcomes. We introduce DuplexWorld-Omni, a benchmark for real-time audio-visual full-duplex interaction comprising 360 three-stage tasks across five simulated environments: computer use, smart homes, Minecraft, pedestrian navigation and in-car assistance. Each task evaluates tool use across three stages and audio-visual perception through three cues that require agents to distinguish relevant events from distractors. We extend the $τ^2$-bench framework with streaming video and interactive simulated environments to evaluate audio-visual perception and tool use during ongoing conversations. The strongest audio-visual speech system, a closed cascaded baseline, completes all three task stages in only 31.7% of tasks, handles 49.0% of user audio cues and only 32.6% of positive visual cues. Through extensive evaluation across 9 systems over 1,133 hours of live audio-visual evaluation, we show that models struggle to perceive audio-visual cues and complete tasks while maintaining full-duplex interaction.

**Key findings**

- **Finding**: 基准含 360 个三阶段任务、5 个环境、1,080 个阶段与 1,080 个线索，9 个系统在 1,133 小时实时音视频评测中，最强的闭源级联基线仅有 31.7% 的任务完成全部三个阶段，用户音频线索处理率 49.0%、正向视觉线索仅 32.6%。
- **Inference**: 纯文本加视觉的消融基线阶段完成率 ptask@1 达 41.9%，而只有音频、不看画面的全双工基线仅 24.8%，说明现阶段音视频全双工系统的主要短板在感知与轮次控制，而不在工具推理本身。
- **Recommendation**: 评测全双工助手时要把阶段完成率与线索处理率分开报告，并保留去掉音频、去掉视觉两种消融，否则容易把感知失败误判成对话或工具能力不足。

**Key figures**

*Framework - Overview of DuplexWorld-Omni. Top left. Streaming video benchmarks ask questions about a pre-recorded clip, so the model’s answers cannot change what it sees. In DuplexWorld-Omni, the world*

![DuplexWorld-Omni: Live benchmarking of full-duplex audio-visual agents on everyday tasks - framework](res/2612.14354_framework.png)

*Result - The Five DuplexWorld-Omni Environments. One example task in each environment (x, ⌂, , ° , and ). From left to right, each row shows the environment, the agent’s view at the start of the task*

![DuplexWorld-Omni: Live benchmarking of full-duplex audio-visual agents on everyday tasks - result](res/2612.14354_result.png)

**Why this ranks #3**: 它第一次把边聊边看边动手放进会响应助手动作的模拟环境：360 个任务、5 个环境（电脑操作、智能家居、Minecraft、行人导航、车载），每任务 3 个阶段加 3 个线索，合计 1,080 阶段与 1,080 线索，9 个系统跑满 1,133 小时实时音视频评测。结果显示最强的闭源级联基线只有 31.7% 的任务能走完三个阶段，用户音频线索处理率 49.0%、正向视觉线索 32.6%。

---

### 4. X-Live: Concurrent Speaking and Acting in Real-Time Voice Agents

**arXiv**: [2612.14829](https://arxiv.org/abs/2612.14829) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, full-duplex, dual-branch, tool-calling, asynchronous-task, streaming-speech, MoE Key Lab of Artificial Intelligence | **Categories**: cs.CL, cs.SD | **Pages**: 24

**Authors**: Hengtao Wu; Zhanxun Liu; Ningkai Wu; Yifan Duan; Xie Chen

**Affiliation**: MoE Key Lab of Artificial Intelligence, X-LANCE Lab, Shanghai Jiao Tong University; Shanghai Innovation Institute

**Abstract**

> Real-time voice agents are evolving from pure conversation to performing tasks for users during interaction, making it essential to sustain natural dialogue while long-running tasks execute. Recent frontend-backend dual-agent architectures separate real-time conversation from backend execution, yet the frontend model still handles speaking and acting within a single generation stream, causing mutual interference. We present X-Live, a full-duplex voice agent system for real-time conversation and asynchronous background task execution. Its frontend model, X-Live Dual, uses an action-gated dual-branch architecture that generates natural dialogue and tool control concurrently across two parallel branches. Existing benchmarks, such as Full-Duplex-Bench v3, primarily focus on synchronous tool invocation and do not cover long-running asynchronous workflows. To bridge this gap, we introduce AsyncVoiceBench, a streaming speech benchmark for concurrent multi-task control and multi-turn dialogue. On Full-Duplex-Bench v3, X-Live leads open-source systems and matches or surpasses GPT-Realtime. On AsyncVoiceBench, it more than doubles the strongest external baseline's Pass@1 (0.470 vs. 0.230) and achieves substantial gains in response quality (0.471), naturalness (0.618), and follow-up answer rate (72.4%), demonstrating the effectiveness of dual-branch parallelism for speaking and acting. Code, models, dataset, and benchmark are available at https://hengtaowu.github.io/xlive.

**Key findings**

- **Finding**: X-Live Dual 在 FDB-v3 上拿到 ToolSel 0.887、ArgAcc 0.680、RespQual 0.680、Pass@1 0.600，工具选择、参数准确与 Pass@1 追平 GPT-Realtime（对方 RespQual 0.792 更高），轮次成功率 100%、误打断 7.0%，但填充语率高达 93.5%；在 AsyncVoiceBench 上 Pass@1 0.470 对最强外部基线 0.230。
- **Inference**: 去掉共享 Action Embedding 后任务成功率几乎不动（FDB-v3 Pass@1 0.600 降到 0.590，AVB 0.470 升到 0.480），但 AVB 响应质量从 0.471 掉到 0.360、追问应答率从 72.4% 掉到 51.5%，并出现 45.2% 的对话与工具错配，说明瓶颈是对话与后台任务状态的同步而非操作本身。
- **Recommendation**: 评估异步语音代理时除 Pass@1 外必须同时看响应质量与追问应答率，并报告去掉动作条件后的退化幅度，否则会把任务做对但答非所问当成成功。

**Key figures**

*Framework - Overview of X-Live Dual. A frozen back- bone encodes the input once; the Action Gate predicts the task action from the last token’s hidden state, injects its Action Embedding, and enables th*

![X-Live: Concurrent Speaking and Acting in Real-Time Voice Agents - framework](res/2612.14829_framework.png)

*Result - Evolution of voice agent architectures. (a) Turn-based assistants follow a sequential interaction workﬂow. (b) Conventional full-duplex assistants listen and speak simultaneously but rely on*

![X-Live: Concurrent Speaking and Acting in Real-Time Voice Agents - result](res/2612.14829_result.png)

**Why this ranks #4**: 它把说话和做事从同一条生成流里拆出来：X-Live Dual 用 44 层冻结骨干加 45-48 层的对话与工具双 LoRA 分支并行解码，5 路 Action Gate 只在需要时开启工具分支，并配 100 集 AsyncVoiceBench 测长任务执行期间的对话连贯性；Pass@1 达 0.470，是最强外部基线 0.230 的两倍多，响应质量 0.471、自然度 0.618、追问应答率 72.4%。

---

### 5. Mid-Layer Speech Alignment: From 2.4-Second Closed-Form Ridge to Local Full-Duplex Tool-Using Voice Agents

**arXiv**: [2612.14970](https://arxiv.org/abs/2612.14970) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `duplex_speech_core` | **Tags**: duplex-speech, mid-layer-injection, closed-form-ridge, frozen-llm, speech-alignment, on-device-agent, HeyBubba AI | **Categories**: cs.CL, cs.LG, cs.SD | **Pages**: 13

**Authors**: Aswin Chandrasekaran

**Affiliation**: HeyBubba AI

**Abstract**

> Most Speech-LLMs inject audio features into the language model's input embeddings (layer L=0) and train over thousands of hours of speech. We show that injecting just 3 to 8 layers deeper inside a frozen LLM is dramatically easier--both with zero gradients and under 2 USD of end-to-end distillation. Stage 1 (zero gradients): Across four frozen 4-bit LLMs (Qwen3.5-4B/2B, Qwen3-4B, Llama-3.2-3B), closed-form Ridge regression fails at L=0 (6.7-23.3% QA) because token embeddings are a discrete lookup table, yet jumps to 76.7% spoken QA at L=3 of Qwen3.5-4B in 2.42 s on a laptop (p=3.5e-8), beating a 30-epoch L=0 MLP by +66.7 pp. Pure LibriSpeech audiobooks (0 TTS) yield 73.3% QA and 80.0% Word F1, with 0.0 pp QA drop at +10 dB pink noise. Stage 2 (46 MB bridge): Wrapping frozen L=3 Ridge inside a 17.68M-parameter 12.5 Hz Conv+Transformer bridge and training with Text-Teacher Logit KL Distillation (~2.5 hrs on one L4 GPU, ~2 USD, ~35 hrs speech) beats an identical L=0 bridge by +50.0 pp Spoken BFCL-v3 Pass@1 (52.5% vs. 2.5%; 5.7x lower KL). Direct L=3 beats a full Whisper-turbo cascade on BFCL Function (77.1%) and Argument Accuracy (70.2%) while running 369 ms faster, and beats VoiceChat-11B by +19.5 pp Pass@1 / +26.0 pp Arg. Zero-Whisper-decoder Self-Echo raises 6-subset VoiceBench by +22.8 pp to 51.3% (100% AdvBench). Wrapped in macOS kernel VoiceProcessingIO AEC (100% bare-speaker barge-in recall vs. 0% for neural L=4 AEC), the full Pure-MLX agent runs locally in 3.15 GB MLX memory with async tool calling and no ASR decoder.

**Key findings**

- **Finding**: 四个冻结 4-bit LLM 上闭式 Ridge 在 L=0 只有 6.7-23.3% 的问答，Qwen3.5-4B 的 L=3 却达 76.7%（笔记本 2.42 秒求解，p=3.5e-8）；纯 LibriSpeech 有声书（0 TTS）也有 73.3% 问答与 80.0% Word F1，在 +10 dB 粉噪下问答不降 0.0 个百分点。
- **Inference**: L=0 是子词离散查找表、L=3 附近已混入子词语义向量，因此深度能替代一部分语音训练量；而混合同注意力模型在 L=3-4 达峰、纯 GQA 模型在 L=6-8 达峰，说明最优注入深度由架构而非模型规模决定。
- **Recommendation**: 做 Speech-LLM 时先在冻结模型上试 L=3-8 的闭式 Ridge 再决定是否值得训投影器，并把回声消除放进系统音频内核：本文神经 AEC 的裸扬声器打断召回是 0%（0/60），而内核 AEC 是 100%（140/140）。

**Key figures**

*Result - and Table 2 highlight three scaling behaviors:*

![Mid-Layer Speech Alignment: From 2.4-Second Closed-Form Ridge to Local Full-Duplex Tool-Using Voice Agents - result](res/2612.14970_result.png)

**Why this ranks #5**: 它只改音频特征注入到 LLM 的哪一层：闭式 Ridge 在冻结 4-bit Qwen3.5-4B 的 L=3 上 2.42 秒求解即得 76.7% 口语问答，而四个冻结模型在 L=0 上只有 6.7-23.3%（Fisher 精确检验 p=3.5e-8），比训练 30 个 epoch 的 L=0 MLP 高 66.7 个百分点；再用 17.68M 参数的 12.5 Hz 桥接模块做文本教师 KL 蒸馏（约 2.5 小时单卡 L4、约 2 美元、约 35 小时语音），Spoken BFCL-v3 Pass@1 从 L=0 的 2.5% 拉到 52.5%，整套代理只占 3.15 GB MLX 内存。

---

## 语音 LM 的 RL 与偏好优化 · `speech_rl` (2 papers)

本轮 2 篇，是这一 direction 连续第 6 轮后第一次回到非零，且比上一轮的 1 篇翻倍：SONATINE 把空间声学测量外化成工具、由 Audio LLM 指定时间窗调用，用 14,990 条工具轨迹 SFT 后接 GRPO，7B 模型在 SO-Bench 超过全部内化空间基线且重源重叠时优势最大；Qwen-Audio-3.1-Captioner 在 CPT 与 SFT 之后接 GRPO 强化学习，multi-head reward 结合转写与重叠处理的规则验证器与 LLM judge（rel8，本轮唯一一篇 rel8 入选）。

### 6. SONATINE: Spatial Audio Understanding via Tool-Integrated Reasoning in Audio LLMs

**arXiv**: [2612.10637](https://arxiv.org/abs/2612.10637) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `speech_rl` | **Tags**: duplex-speech, spatial-audio, tool-integrated-reasoning, grpo, ambisonics, audio-llm, Electrical and Computer Engineering | **Categories**: cs.AI, cs.SD | **Pages**: 27

**Authors**: Donghun Kang; Che Hyun Lee; Sangkwon Park; Youngho Cho; Jiheum Yeom; Junho Kim; Heeseung Kim; Sungroh Yoon

**Affiliation**: Department of Electrical and Computer Engineering, Seoul National University; Interdisciplinary Program in Artificial Intelligence, Seoul National University; Department of Artificial Intelligence, University of Seoul; AIIS, ASRI, INMC, and ISRC, Seoul National University

**Abstract**

> Most general-purpose Audio Large Language Models (Audio LLMs) accept only single-channel audio and therefore cannot use inter-channel spatial cues. Existing approaches to spatial audio understanding internalize these cues by feeding dense features extracted from multichannel First-Order Ambisonics (FOA) recordings into the model, at a potential cost to general audio understanding. Spatial measurement can instead be externalized: signal-processing estimators compute quantities such as sound direction directly from FOA recordings and provide their outputs to an unchanged Audio LLM. To reliably measure the queried target, however, such an estimator must operate on a target-informative window in which the queried sound is clear and overlap is limited. We introduce SONATINE, a tool-integrated reasoning framework in which spatial estimators act as tools and the Audio LLM, which receives only the question and the mono channel, specifies a time window as an argument to each tool call. To teach this adaptive window selection and general spatial tool use, we construct SONATINE-15k, a dataset of 14,990 tool-use trajectories, and use it for Supervised Fine-Tuning (SFT), followed by Group Relative Policy Optimization (GRPO). On SO-Bench, our 7B model surpasses all evaluated internalized spatial baselines while using far fewer spatial QA examples, with its largest advantage under heavy source overlap. By externalizing spatial measurement, SONATINE also enables spatial audio understanding in closed-source models through prompting alone, helps retain general audio understanding, and supports transfer from FOA to a six-channel format without further training by changing only the tool implementations.

**Key findings**

- **Finding**: SONATINE-15k 只用 14,990 条工具调用轨迹做 SFT 再加 GRPO，就把 Qwen2.5-Omni-7B 在 SO-Bench 上的总分从 27.20% 提到 60.65%（GRPO 相对 SFT 再加 0.29 个百分点），而内置空间基线 Spatial-Omni-7B 需要约 787K 条训练样本才到 57.47%。
- **Inference**: 空间测量外置后模型只需学何时调用、调哪个工具、选哪个时间窗，收益因此集中在源竞争最激烈的场景：SONATINE 7B（SFT+GRPO）在重度重叠下比 Spatial-Omni-7B 高 9.07 个百分点，而在直接空间估计整体上仍落后 2.65 个百分点。
- **Recommendation**: 给单声道音频大模型补空间能力时，优先构造带时间窗选择的工具调用监督并用 GRPO 收敛，而不是重训多通道特征；跨格式迁移只需替换工具实现，FOA 训好的策略迁到六通道后方位角 MAE 为 10.1 度，基座为 21.7 度。

**Key figures**

*Framework - Overview of the SONATINE framework. (a) Tool-integrated reasoning: given a query and mono audio, the Audio LLM calls spatial tools until it has sufficient evidence to answer. (b) Adaptive wi*

![SONATINE: Spatial Audio Understanding via Tool-Integrated Reasoning in Audio LLMs - framework](res/2612.10637_framework.png)

*Result - Overall retention on MMAU and MMAU-Pro. Teal denotes SONATINE and gray internalized spatial baselines; higher is better.*

![SONATINE: Spatial Audio Understanding via Tool-Integrated Reasoning in Audio LLMs - result](res/2612.10637_result.png)

**Why this ranks #6**: 它把空间测量外置成工具，让音频大模型只拿单声道 W 通道也能回答方位问题：构造 14,990 条工具调用轨迹 SONATINE-15k 做 SFT 再加 GRPO，7B 模型在 SO-Bench 上从骨干的 27.20% 提到 60.65%，超过内置空间基线 Spatial-Omni-7B 的 57.47%，而后者要用约 787K 条训练样本，多出约 52 倍。

---

### 7. Qwen-Audio-3.1-Captioner Technical Report

**arXiv**: [2612.14740](https://arxiv.org/abs/2612.14740) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `speech_rl` | **Tags**: duplex-speech, audio-captioning, grpo, multi-head-reward, long-audio, diarization, Qwen-Audio Team | **Categories**: cs.SD, eess.AS | **Pages**: 17

**Authors**: Xin Shu; Jianwei Yu; Xingchen Song; Qixi Zheng; Haina Zhu; Yuhang Dai; Chaohong Tan; Yanni Chen; Yunjie Ji; Jingbei Li; Zengxi Li; Yexin Lu

**Affiliation**: Qwen-Audio Team, Alibaba Token Foundry, Alibaba Group

**Abstract**

> We present Qwen-Audio-3.1-Captioner, an audio-language model that produces dense, structured captions for long-form real-world audio. Given an input audio, the model generates a single JSON description organized into five keys: speaker-attributed speech segments with language, intonation, and other paralinguistic attributes, including non-verbal vocalizations; sound-event segments with tags and acoustic descriptions; background segments that track concurrent ambience and music layers; speaker profiles summarizing voice characteristics; and a global account of scene and mood. The model interleaves audio windows with captions that give fine-grained timestamps for overlapping events. A segment spanning windows appears once with its full interval in the caption for the window where it ends. The model is trained through continued pretraining (CPT) and supervised fine-tuning (SFT), followed by GRPO-based reinforcement learning. Its multi-head reward combines rule-based verifiers for transcription accuracy, diarization, and overlap handling with LLM-based judges that assess the semantic quality of sound-event and background descriptions. Evaluations cover speaker-diarized transcription, sound-event and background description, paralinguistic attributes, timestamp alignment, and holistic caption quality, demonstrating the model's ability to convert long, complex audio into faithful structured descriptions.

**Key findings**

- **Finding**: 模型把录音切成 60 秒窗口并与字幕交错写入同一上下文，最长约 40 分钟、上下文 128K、时间戳粒度 160 毫秒；五项基准平均的总分 72.22，高于 Seed 2.1 Lite 的 62.25、Gemini-3.7-Flash 的 61.37 与 LongCap-35B-A3B 的 57.71。
- **Inference**: 多路奖励把 DER、tcpWER、重叠召回与精度、音效覆盖率、背景最长遗漏分开计分，因此能区分 DER 相同但漏掉不同重叠片段这类 token 级似然看不出来的差异。
- **Recommendation**: 训练结构化音频描述模型时，应把转写、说话人归属、时间对齐、音效与背景覆盖拆成独立可验证的奖励头，而不是只依赖 SFT 的 token 级似然。

**Key figures**

*Framework - Overview of Qwen-Audio-3.1-Captioner. The model timestamps speech, sound effects and background audio as a recording unfolds, then summarizes the speakers and the scene.*

![Qwen-Audio-3.1-Captioner Technical Report - framework](res/2612.14740_framework.png)

*Result - Radar chart comparing five models on speaker diarization and transcription, speech and speaker attribute identification, and sound detection, localization and description. Scores on each axi*

![Qwen-Audio-3.1-Captioner Technical Report - result](res/2612.14740_result.png)

**Why this ranks #7**: 它把长音频描述做成一份固定五键 JSON，并在 GRPO 阶段用多路奖励而不是单一似然来训：每条录音采样 8 个 rollouts，奖励拆成转写准确（tcpWER）、说话人归属（DER）、重叠说话召回与精度、音效语义覆盖率与背景最长遗漏等头；60 秒窗口交错生成可撑到约 40 分钟、上下文 128K、时间戳粒度 160 毫秒，总体分 72.22，比 Gemini-3.7-Flash 的 61.37 高出约 11 分。

---

## Footer

- Total papers reviewed across all 4 axes: 60
- duplex_speech axis final count: 7
- Wild-cards in this axis: 0
- Figure assets: 2026-12-10/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-10_duplex_speech_entry.md`.
