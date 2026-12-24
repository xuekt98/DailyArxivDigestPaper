<!-- direction: duplex_speech_core -->

+ **VOX: Language Models Speak in Waveforms**
[![paper](https://img.shields.io/badge/Arxiv_2612.38-blue)](https://arxiv.org/abs/2612.38633)
![architecture](https://img.shields.io/badge/VOX_ChunkAR_Waveform_LLM-red)
![task](https://img.shields.io/badge/TTS-magenta)
![organization](https://img.shields.io/badge/Independent_Researcher-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**VOX 让预训练文本 LLM（Qwen3-4B）直接输出 24 kHz 原始波形：1,024 采样点 patch（24 Hz）、2 秒块 KV-cache 自回归，无离散词表与声码器，在 Seed-TTS-Eval (EN) 达 2.59% WER、0.66 SIM-O、3.89 UTMOS。**</p>

+ **LiveAct: A Lightweight Agentic Full-Duplex Speech-to-Speech Framework**
[![paper](https://img.shields.io/badge/Arxiv_2612.32-blue)](https://arxiv.org/abs/2612.32383)
![architecture](https://img.shields.io/badge/LiveAct_Agentic_Duplex-red)
![task](https://img.shields.io/badge/Full_Duplex-magenta)
![organization](https://img.shields.io/badge/Institute_of_Computing_Technology_Chinese_Academy_of_Sciences-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/ictnlp/LiveAct)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**LiveAct 是轻量 agentic 全双工语音框架：基于 MiniCPM-o 4.5，仅用 1,082 小时语音、训练 1.32% 参数，以 1s 时钟委托接口解耦楼层控制与异步工具执行，支持即时 barge-in 中断。**</p>

+ **DuplexCUA-Bench: Benchmarking Full-Duplex Voice Agents for Computer Use**
[![paper](https://img.shields.io/badge/Arxiv_2612.32-blue)](https://arxiv.org/abs/2612.32416)
![architecture](https://img.shields.io/badge/DuplexCUA_Bench-red)
![task](https://img.shields.io/badge/Full_Duplex-magenta)
![organization](https://img.shields.io/badge/Institute_of_Software_Chinese_Academy_of_Sciences-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/cybopal/full-duplex-cua-bench)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DuplexCUA-Bench 是面向 computer-use 的全双工语音 agent 双语基准：15 个 Web 与 14 个 macOS 应用、14 种 item 类型共 6 组，421 条/语言 Web 题与 274 条英文 macOS 题，评估 9 个系统对口语插话的任务成功与响应。**</p>

+ **Bandera: A Cascaded Multimodal Full-Duplex System with Audio-Visual Turn-Taking**
[![paper](https://img.shields.io/badge/Arxiv_2612.37-blue)](https://arxiv.org/abs/2612.37717)
![architecture](https://img.shields.io/badge/Bandera_Cascaded_Duplex-red)
![task](https://img.shields.io/badge/Turn_Taking-magenta)
![organization](https://img.shields.io/badge/University_of_Massachusetts_Amherst-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Bandera 是级联多模态全双工系统：VLM 解析用户意图并指定待监测视觉事件，独立 turn-taking 模型处理音视频决定发言、等待或打断；AV-DuplexBench 上 Qwen3.8-27B 总分 70.4，超 GPT-Realtime-2.1 17.7 分。**</p>

+ **NextDuplex: A Three-Tier Benchmark for Real-World Chinese Contact-Center Voice Agents**
[![paper](https://img.shields.io/badge/Arxiv_2612.39-blue)](https://arxiv.org/abs/2612.39541)
![architecture](https://img.shields.io/badge/NextDuplex_Three_Tier-red)
![task](https://img.shields.io/badge/Voice_Assistant-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/zhivita/NextDuplex)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**NextDuplex 是面向中文客服电话语音 agent 的三层基准：P1 九项单模块任务、P2 300 条双轨探针（统一 1.5 s 实时预算）、P3 120 个多轮 episode，覆盖 30+ P1 模型与 3,240 次在线 P2/P3 试验。**</p>

<!-- direction: speech_rl -->

+ **ExpCritic: A Human-Aligned Judge Model for Speech Expressiveness via Bidirectional Synthetic Preference Augmentation**
[![paper](https://img.shields.io/badge/Arxiv_2612.38-blue)](https://arxiv.org/abs/2612.38581)
![architecture](https://img.shields.io/badge/ExpCritic_Judge-red)
![task](https://img.shields.io/badge/Speech_Reward_Model-magenta)
![organization](https://img.shields.io/badge/Tsinghua_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/QwenAudio/FunResearch/tree/main/ExpCritic)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ExpCritic 用双向合成偏好增强训练音频 LLM 作文本到语音的表现力评委：ExpCritic-Eval AUC 82.25%（+7.14），并作为 GRPO 奖励模型在 CosyVoice 3 上取得 59.2%–76.5% 人类表现力胜率。**</p>

+ **Search-ASR: Training Speech Agents to Search for Entity-Aware Speech Recognition**
[![paper](https://img.shields.io/badge/Arxiv_2612.38-blue)](https://arxiv.org/abs/2612.38649)
![architecture](https://img.shields.io/badge/Search_ASR_Agent-red)
![task](https://img.shields.io/badge/RL_for_ASR-magenta)
![organization](https://img.shields.io/badge/Alibaba_Token_Hub_Alibaba_Group-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/QwenAudio/FunResearch/tree/main/Search-ASR)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Search-ASR 把 Web 搜索作为工具交给 ASR 语音 agent：基于 Qwen3-Omni 经四阶段 SFT+RL 后训练，在英/中实体识别基准上相对初始化模型 WER 降 53.1%、CER 降 25.5% 并提升实体召回。**</p>

+ **dots.scribe Technical Report**
[![paper](https://img.shields.io/badge/Arxiv_2612.37-blue)](https://arxiv.org/abs/2612.37240)
![architecture](https://img.shields.io/badge/dots_scribe-red)
![task](https://img.shields.io/badge/GRPO_Speech-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/studio-dots-ai/dots.scribe)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**dots.scribe 是端到端双语说话人归属 ASR 模型：0.65B 音频塔加 30B（3B 激活）MoE，以 GSPO-token 与 R3/IcePOP 强化后训练，单次 64K 上下文，CHiME-8 NOTSOFAR-1 达 23.25% tcpWER@5s、5.43% DER@0.25s。**</p>

+ **End-to-end Streaming Speaker-Attributed ASR for Continuous Audio**
[![paper](https://img.shields.io/badge/Arxiv_2612.38-blue)](https://arxiv.org/abs/2612.38703)
![architecture](https://img.shields.io/badge/SPARC_Streaming_SA_ASR-red)
![task](https://img.shields.io/badge/DPO_Speech-magenta)
![organization](https://img.shields.io/badge/Amazon_AGI-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SPARC 是端到端流式说话人归属 ASR：按固定 chunk 消费音频、滑动上下文窗口加在线 speaker enrollment 维持说话人标签，并以 DPO 精修，AMI 长录音低延迟 cpWER 降至 31.9%（IHM-Mix）和 44.7%（SDM）。**</p>

