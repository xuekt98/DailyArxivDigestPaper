<!-- direction: duplex_speech_core -->

+ **Skydive Duo: Bridge, Don't Swallow -- A Differentiable Latent Harness for Frozen-LM Multimodality and Full-Duplex Speech**
[![paper](https://img.shields.io/badge/Arxiv_2612.27-blue)](https://arxiv.org/abs/2612.27098)
![architecture](https://img.shields.io/badge/Skydive_Duo_CrossLink-red)
![task](https://img.shields.io/badge/Full_Duplex-magenta)
![organization](https://img.shields.io/badge/XPeng_Inc.-green)
[![project](https://img.shields.io/badge/project-blue)](https://skywalker-yqz.github.io/SkydiveDuo/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Skydive Duo 用可微低秩 CrossLink 把轻量语音塔接到 100% 冻结的 27B/313B LLM 上，以四条状态隔离流实现 160 ms 首音、4.30× 实时全双工语音理解与合成，且仅更新 <1% 参数。**</p>

+ **cohere-transcribe-2.0: Robust speech recognition with timestamps**
[![paper](https://img.shields.io/badge/Arxiv_2612.19-blue)](https://arxiv.org/abs/2612.19230)
![architecture](https://img.shields.io/badge/FastConformer_AED-red)
![task](https://img.shields.io/badge/Speech_Recognition-magenta)
![organization](https://img.shields.io/badge/Cohere-green)
[![project](https://img.shields.io/badge/project-blue)](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Cohere 开源 cohere-transcribe-2.0（2B）与 nano（0.5B）两个语音识别模型，覆盖 14 种语言，2B 在 Open ASR Leaderboard 开源第一，同一次前向以 10 ms 粒度输出词级时间戳并支持强制对齐。**</p>

+ **Scaling Laws for Speech-Only Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.24-blue)](https://arxiv.org/abs/2612.24604)
![architecture](https://img.shields.io/badge/Mimi_Spoken_LM-red)
![task](https://img.shields.io/badge/Speech_LM-magenta)
![organization](https://img.shields.io/badge/Department_of_Engineering_University_of_Cambridge-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**在统一语音 tokenizer 上对 50 余个配置、7M 小时语音做 IsoFLOP 分析，得到 spoken LM 缩放律（N* ∝ C^0.70、D* ∝ C^0.34），外推到 7B 参数时损失预测误差 0.25%。**</p>

+ **LIVoice-Simul Technical Report**
[![paper](https://img.shields.io/badge/Arxiv_2612.26-blue)](https://arxiv.org/abs/2612.26159)
![architecture](https://img.shields.io/badge/Thinker_Talker-red)
![task](https://img.shields.io/badge/Speech_to_Speech-magenta)
![organization](https://img.shields.io/badge/IEGG_Tencent-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/Tencent/LIVoice-Simul)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**腾讯开源 LIVoice-Simul 0.6B/4B 端到端流式同声传译模型，基于 Thinker–Talker 架构与显式读写控制，并提出 GAP 连续性基准 FluentS2STBench；4B 在 13 个子集中 12 个 GAP 前二。**</p>

<!-- direction: speech_rl -->

+ **Audio-Compass: Reference-free Component-wise Evaluator for Audio-Text Semantic Alignment**
[![paper](https://img.shields.io/badge/Arxiv_2612.26-blue)](https://arxiv.org/abs/2612.26688)
![architecture](https://img.shields.io/badge/Audio_Compass_Judge-red)
![task](https://img.shields.io/badge/Reward_Model_Audio-magenta)
![organization](https://img.shields.io/badge/Sogang_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Audio-Compass 是 30B 无参考音频评委，对声源、声学属性与时间关系分项打分并给结构化理由；在 105k 条 Compass-105k 监督上训练，Compass-Hallucination 宏平均准确率 87.27%。**</p>

