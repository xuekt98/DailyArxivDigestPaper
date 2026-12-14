<!-- direction: duplex_speech_core -->

+ **Beyond Intelligibility: Minute-Long Lip-to-Speech**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12748)
![architecture](https://img.shields.io/badge/C3LS_Cascaded_Lip_to_Speech-red)
![task](https://img.shields.io/badge/Speech_to_Speech-magenta)
![organization](https://img.shields.io/badge/Waseda_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 AVOLA-360：360 段 60 秒口型转语音视频、6 小时英文语音，配套语义保真、话语连贯、语言流畅三项内容指标；C3LS 流水线在 LRS3 上 VSR WER 达 15.53%，并支持流式推理。**</p>

+ **Beyond Mel-Spectrograms: Continuous Codec Latents as Acoustic Targets for Alignment-Free Flow-Matching TTS**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12071)
![architecture](https://img.shields.io/badge/AudioDec_Codec_Latent_A_DMA-red)
![task](https://img.shields.io/badge/TTS-magenta)
![organization](https://img.shields.io/badge/SPRING_Lab_Indian_Institute_of_Technology_Madras-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**在 A-DMA 对齐自由流匹配 TTS 中以连续 AudioDec codec 潜变量替代 mel 频谱作声学目标，test-clean 上 WER 1.74%、UTMOS 4.16，听测 MOS 由 3.90 升至 4.14，收敛步数由 40 万降至约 18 万。**</p>

+ **Benchmark Gains in End-of-Turn Detection Only Partly Transfer: Seven Training Sources Tested on Independent Calls**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17185)
![architecture](https://img.shields.io/badge/Whisper_Tiny_Smart_Turn_Fusion-red)
![task](https://img.shields.io/badge/Turn_Taking-magenta)
![organization](https://img.shields.io/badge/Neuvox_Inc.-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**同一架构在 7 个训练源上对比端点检测：用 benchmark 自带语料训练在 eot-bench 上领先 SpokenWOZ 388 ms，但在 4,303 轮独立客服对话上领先消失，说明公开榜单增益只有部分可迁移。**</p>

<!-- direction: speech_rl -->

+ **AudioMixdown: Specialize with Multi-Reward RL, Then Distill into One Video-to-Audio Generative Model**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16135)
![architecture](https://img.shields.io/badge/Routed_OnPolicy_Distillation-red)
![task](https://img.shields.io/badge/RL_for_Audio_Generation-magenta)
![organization](https://img.shields.io/badge/Georgia_Institute_of_Technology-green)
[![project](https://img.shields.io/badge/project-blue)](https://sichenzhu.github.io/audiomixdown)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**AudioMixdown 给出「先专精后蒸馏」的视频转音频 RL 配方：在 2.2B 参数 AudioX 上按音效、器乐、背景音乐分别训练多奖励专家（BGM 100 步、音效与器乐 300 步），再路由式 on-policy 蒸馏为单一模型。**</p>

+ **WaveRL: Reinforcement Learning for Expressive Speech Distillation in Large Audio Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18324)
![architecture](https://img.shields.io/badge/Waveform_Bridged_Speech_Distillation-red)
![task](https://img.shields.io/badge/GRPO_Speech-magenta)
![organization](https://img.shields.io/badge/Zhejiang_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://mm-speech.github.io/WaveRL/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**WaveRL 以波形为师生公共接口，用冻结 TTS 教师算出的条件对数似然作声学奖励并用 GRPO 优化 LALM，Fun-Audio-Chat-8B 与 StepAudio2-mini 的 VStyle Overall 相对提升 8.4% 与 9.1%。**</p>

