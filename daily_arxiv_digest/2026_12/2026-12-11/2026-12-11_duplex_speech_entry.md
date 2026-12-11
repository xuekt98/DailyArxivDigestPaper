<!-- direction: duplex_speech_core -->

+ **Cekura Bench: Benchmarking Realtime Voice Agents Under Cue-Anchored Perturbations**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12131)
![architecture](https://img.shields.io/badge/Cue_Anchored_Perturbation_Bench-red)
![task](https://img.shields.io/badge/Voice_Assistant-magenta)
![organization](https://img.shields.io/badge/Cekura-green)
[![project](https://img.shields.io/badge/project-blue)](https://benchmarks.cekura.ai)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Cekura Bench 用 82 个场景和 2,952 通实时电话评测 11 个实时语音配置，把插话、静默与咳嗽锚定在对话线索而非固定时间，并同时判定对话结果与工具写入参数，揭示评测器与工具检查之间的系统性分歧。**</p>

+ **Xing-Audio Technical Report**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14389)
![architecture](https://img.shields.io/badge/Xing_Audio_Open_Speech_Stack-red)
![task](https://img.shields.io/badge/Audio_LM-magenta)
![organization](https://img.shields.io/badge/Xingchen_AGI_Lab-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/XingChen-AGI/Xing-Audio-DataPipeline)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Xing-Audio 开源整套语音技术栈，用分布式流水线产出 1.965 million hours 普通话、英语与 10 个中文方言组语音数据，提供方言 ASR、非语言发声识别、语音修复与目标说话人提取模型，并发布 TELEVAL、GSREval、REAL-Judge 三个评测框架。**</p>

+ **VoxNexus-ASR-v1: Compact On-Device Streaming Speech Recognition**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14803)
![architecture](https://img.shields.io/badge/Zipformer_Transducer_Stream_Offline-red)
![task](https://img.shields.io/badge/Streaming_ASR-magenta)
![organization](https://img.shields.io/badge/VoxNexusAI-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/VoxNexusAI/voxnexus-asr-bench)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**VoxNexus-ASR-v1 以 28M 与 24M 参数的 Zipformer 转写器用一套权重同时支持 0.96 秒因果流式与离线解码，在含 47 个组件、约 1,246 小时的 Open VN 基准上取得 12.76% 中文 CER 与 13.09% 英文 WER，并开源端侧量化导出与真机测速。**</p>

<!-- direction: speech_rl -->

+ **How to Train a Frontier LLM-based ASR Model**
[![paper](https://img.shields.io/badge/Arxiv_2612.15-blue)](https://arxiv.org/abs/2612.15931)
![architecture](https://img.shields.io/badge/LLM_ASR_Three_Stage_Pipeline-red)
![task](https://img.shields.io/badge/RL_for_ASR-magenta)
![organization](https://img.shields.io/badge/Apple-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Apple 团队端到端复现 995M 参数的 LLM-ASR 系统，逐段公开 CTC 编码器预训练、适配器与语言模型 SFT、GRPO 后训练的设计空间与消融数据，说明以负 WER 为奖励的强化学习能带来 0.56% dev-avg 增益并达到 7.67% test-avg WER。**</p>

+ **LongCat-AudioDiT2: Unified Post-Training for Autoregressive and Non-Autoregressive Diffusion TTS**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16022)
![architecture](https://img.shields.io/badge/Block_Wise_Flow_Matching_TTS-red)
![task](https://img.shields.io/badge/RL_for_TTS-magenta)
![organization](https://img.shields.io/badge/Meituan_LongCat_Team-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/meituan-longcat/LongCat-AudioDiT2)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**LongCat-AudioDiT2 给出统一的无监督后训练范式，用 DMD 少步蒸馏与 diffusionNFT 强化学习同时训练扩散 TTS 教师与学生，推理加速 7 至 20 倍，并针对自回归块状流匹配引入 Self-Forcing 与时长奖励以抑制奖励黑客导致的语速异常。**</p>

