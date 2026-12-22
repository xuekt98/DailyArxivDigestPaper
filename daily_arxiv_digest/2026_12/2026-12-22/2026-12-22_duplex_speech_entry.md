<!-- direction: duplex_speech_core -->

+ **Duplex-Qwen3-4B: A Full-Duplex Language Model That Listens While It Speaks**
[![paper](https://img.shields.io/badge/Arxiv_2612.28-blue)](https://arxiv.org/abs/2612.28729)
![architecture](https://img.shields.io/badge/Duplex_Qwen3_4B-red)
![task](https://img.shields.io/badge/Full_Duplex-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![project](https://img.shields.io/badge/project-blue)](https://huggingface.co/aradhye/duplex-qwen3-4b)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**在 Qwen3-4B-Instruct-2507 上用 LoRA 与三分类类型头构建 80 ms 帧同步的全双工语言模型：每帧读对方一个 token 并输出词片或静音，用 397 个转折案例合成的 4,237 段对话训练，支持可控开场与双副本自播放。**</p>

+ **Note to Self: Grounded Entity Memory for Conversational ASR**
[![paper](https://img.shields.io/badge/Arxiv_2612.23-blue)](https://arxiv.org/abs/2612.23471)
![architecture](https://img.shields.io/badge/Hypothesis_Written_Memory-red)
![task](https://img.shields.io/badge/Streaming_ASR-magenta)
![organization](https://img.shields.io/badge/Hippocratic_AI-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出假设写入记忆 HWM：在冻结语音 LLM 的文本-音频嵌入空间里，用自身 ASR 假设把实体写成软 token，再由音频检索注入，仅训 4.5 M 参数；Fisher 干净 WER 由 10.40 降到 9.04，流式相对降低 27.0–29.0%。**</p>

<!-- direction: speech_rl -->

+ **Muguet: Precise Audio Editing - Change What You Want, Preserve the Rest**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29252)
![architecture](https://img.shields.io/badge/Muguet_AuK_LoRA-red)
![task](https://img.shields.io/badge/RL_for_Audio_Generation-magenta)
![organization](https://img.shields.io/badge/Nanjing_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://nju-aslp.github.io/Muguet/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Muguet 是面向指令式音频编辑的两阶段系统：在 AuK 上用约 1.3M 三元组做 LoRA SFT，再以细粒度 rubric 奖励的 DiffusionART 强化学习优化，挑战赛单模型赛道以 21.13% 精确匹配率排名第二。**</p>

