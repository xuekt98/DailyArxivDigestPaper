<!-- direction: duplex_speech_core -->

+ **Quantifying and Bridging the Spoken--Written Vocabulary Gap in Japanese TTS with Large-Scale Ruby-Guided Speech Synthesis**
[![paper](https://img.shields.io/badge/Arxiv_2611.37-blue)](https://arxiv.org/abs/2611.37197)
![architecture](https://img.shields.io/badge/Ruby_Guided_TTS-red)
![task](https://img.shields.io/badge/TTS-magenta)
![organization](https://img.shields.io/badge/The_University_of_Tokyo-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**量化日文书面语与口语的汉字词鸿沟，并用带 ruby 注音的教师模型合成 139k 小时、5930 万条语句的 HTR 数据集，纯文本 TTS 微调后目标句读音准确率从 52.9% 提升到 92.3%，缺席词从 50.0% 升到 88.7%。**</p>

+ **Mureka-Synth: Unified Zero-Shot Synthesis of Singing Voices and Instruments**
[![paper](https://img.shields.io/badge/Arxiv_2612.01-blue)](https://arxiv.org/abs/2612.01613)
![architecture](https://img.shields.io/badge/Mureka_Synth_DiT-red)
![task](https://img.shields.io/badge/Voice_Cloning-magenta)
![organization](https://img.shields.io/badge/Mureka_AI-green)
[![project](https://img.shields.io/badge/project-blue)](https://mureka-synth.github.io)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用 1B 参数 DiT 加 STFT VAE 统一零样本合成歌声与单乐器：92 首双语歌曲整体 MOS 4.14 高于 SoulX-Singer 的 3.45，60 段乐器 4.29 对 3.47；两步蒸馏版把实时因子压到 0.0282 且 SingMOS 反而升到 4.3152。**</p>

+ **Targeted Data Augmentation and Class-Aware Training for Bilingual Nonverbal Vocalization Recognition**
[![paper](https://img.shields.io/badge/Arxiv_2612.03-blue)](https://arxiv.org/abs/2612.03742)
![architecture](https://img.shields.io/badge/Class_Aware_NVV_ASR-red)
![task](https://img.shields.io/badge/Speech_Recognition-magenta)
![organization](https://img.shields.io/badge/Tencent_HY_Speech_Team-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**面向中英双语 16 类非语言发声，用带标签语音生成、声音转换与事件插入做定向增广，LoRA 微调 Qwen3-ASR-1.7B 后官方双语分 65.16、比基线高 31.84 分，中文 66.76 居首、英文 63.56 居次。**</p>

+ **VoxPivot: Interference-Aware Camera Selection for Target Speech Extraction**
[![paper](https://img.shields.io/badge/Arxiv_2612.04-blue)](https://arxiv.org/abs/2612.04187)
![architecture](https://img.shields.io/badge/VoxPivot_Prefix_Policy-red)
![task](https://img.shields.io/badge/Speech_Enhancement-magenta)
![organization](https://img.shields.io/badge/Huazhong_University_of_Science_and_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**在单路采集约束下用前缀策略决定先拍哪台相机：1,248 条留出演员混合上 SI-SDRi 比最佳固定相机高 0.829 dB，追回 94.2% 的 oracle 余量，相对纯音频选择器多 0.121 dB 且有害切换从 79 次降到 35 次。**</p>

<!-- direction: speech_rl -->

+ **Xing-Audio4.0-ASR Technical Report**
[![paper](https://img.shields.io/badge/Arxiv_2612.01-blue)](https://arxiv.org/abs/2612.01575)
![architecture](https://img.shields.io/badge/Xing_Audio4_MoE_ASR-red)
![task](https://img.shields.io/badge/RLVR_Speech-magenta)
![organization](https://img.shields.io/badge/Xingchen_AGI_Lab_China_Telecom-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出四级生成式语音识别范式与 Xing-Audio4.0-ASR：语音编码器加 MoE 适配器接 Qwen3-4B，覆盖 13 类语言方言，GigaSpeechBench WER 25.48%，并用四维可验证奖励做 RL、Domino 投机解码加速 3.67–7.98 倍。**</p>

