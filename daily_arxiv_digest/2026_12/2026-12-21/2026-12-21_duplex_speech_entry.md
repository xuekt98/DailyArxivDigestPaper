<!-- direction: duplex_speech_core -->

+ **Distance-Selective Auditory Augmentation on Wireless Hearables**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22680)
![architecture](https://img.shields.io/badge/Delay_Cooperative_Hearable_Array-red)
![task](https://img.shields.io/badge/Speech_Enhancement-magenta)
![organization](https://img.shields.io/badge/Paul_G._Allen_School_of_Computer_Science_and_Engineering_University_of_Washington-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把一对助听器形态的无线耳机变成协作式双耳麦克风阵列，利用跨耳最高 30 ms 的陈旧音频提取距离线索，在设备端 5.35 ms 内完成推理、对越距说话人抑制 22.0 dB，并在 256 人听音试验中把同方向干扰下的言语接受阈降低 4–9 dB。**</p>

+ **Internalizing the Unspoken: Test-Time Self-Distillation for Implicit Response Control in Speech Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25816)
![architecture](https://img.shields.io/badge/SOFT-red)
![task](https://img.shields.io/badge/Spoken_Dialogue-magenta)
![organization](https://img.shields.io/badge/The_Chinese_University_of_Hong_Kong_Shenzhen-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/JensenYX/SOFT)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 SOFT：为语音语言模型维护 0.08M–0.13M 的会话 fast weights，每轮由冻结的全历史教师无标签蒸馏短窗学生，在长对话中持续跟随用户情绪、韵律与长程偏好，两个 SLM 骨干上均优于全上下文解码，且与全历史解码组合后提升精确回忆。**</p>

+ **Towards End-to-End Conversational Multi-Talker Speech-to-Speech Translation**
[![paper](https://img.shields.io/badge/Arxiv_2612.30-blue)](https://arxiv.org/abs/2612.30247)
![architecture](https://img.shields.io/badge/COMUS-red)
![task](https://img.shields.io/badge/Speech_to_Speech-magenta)
![organization](https://img.shields.io/badge/The_University_of_Texas_at_Dallas-green)
[![project](https://img.shields.io/badge/project-blue)](https://demopage-1.github.io/s2st-rebuttal-samples/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**COMUS 是端到端的会话级多说话人语音到语音翻译框架：基于 Qwen3-Omni 的 Thinker 单流自回归输出文本、说话人标签与 BiCodec 语音 token，并用约 26K 小时自建会话数据训练，在真实会议数据上取得说话人归属 ASR-BLEU 31.9（英→中）与 20.4（中→英）。**</p>

<!-- direction: speech_rl -->

+ **Ungrounded Spans and Unverified Claims: Auditing and Aligning Explain-then-Decide Models for Partial Audio Deepfake Detection**
[![paper](https://img.shields.io/badge/Arxiv_2612.28-blue)](https://arxiv.org/abs/2612.28147)
![architecture](https://img.shields.io/badge/Loc_GRPO_CF_BCE-red)
![task](https://img.shields.io/badge/GRPO_Speech-magenta)
![organization](https://img.shields.io/badge/Institute_of_Acoustics_Chinese_Academy_of_Sciences-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**审计两类 explain-then-decide 音频大模型，发现其时间戳报告严重不落地且判定几乎只看是否声称有编辑；随后用冻结声学编码器加 LoRA 的两阶段对齐（Loc-GRPO 定位 + 反事实监督核验）同时改善定位与声明核验，配对排序准确率升至 98.0%。**</p>

