<!-- direction: duplex_speech_core -->

+ **Can a Voice Change Its Medium? A 0.1%-Parameter Bridge Between Frozen Speech Giants**
[![paper](https://img.shields.io/badge/Arxiv_2612.01-blue)](https://arxiv.org/abs/2612.01594)
![architecture](https://img.shields.io/badge/Frozen_Endpoint_Temporal_Bridge-red)
![task](https://img.shields.io/badge/Neural_Audio_Codec-magenta)
![organization](https://img.shields.io/badge/Independent_Researcher-green)
[![project](https://img.shields.io/badge/project-blue)](https://www.modelscope.cn/models/OrientLuna/OrTTS-Qwen3-LFM-0.6B)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用不到 0.2% 的参数在冻结的语音生成器与声学解码器之间搭一个前馈时序桥，让 Qwen3-TTS 直接继承 LiquidCodec 的 17.70 倍 CPU 解码提速（每 10 秒音频 4,844 毫秒降到 274 毫秒）。**</p>

+ **TranscribePsy-250M: Pareto-Optimal Multilingual Speech Recognition for On-Device Use**
[![paper](https://img.shields.io/badge/Arxiv_2612.01-blue)](https://arxiv.org/abs/2612.01891)
![architecture](https://img.shields.io/badge/FastConformer_TDT_Student-red)
![task](https://img.shields.io/badge/Speech_Recognition-magenta)
![organization](https://img.shields.io/badge/Tether_Data_S.A._de_C.V._d.b.a._Tether_AI_Research-green)
[![project](https://img.shields.io/badge/project-blue)](https://huggingface.co/collections/qvac/transcribepsy)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用结构化剪枝初始化加知识蒸馏把 627M 的 Parakeet-TDT-0.6B-v3 压成 254M 的多语端侧 ASR：Open ASR 榜 WER 8.02、MLS-8 6.58，手机端 RTF 0.026-0.075，ANE 上最高比实时快 403 倍，并提供 Q8_0 GGUF 与 6-bit Core ML 构建。**</p>

