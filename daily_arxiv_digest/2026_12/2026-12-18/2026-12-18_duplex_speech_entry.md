<!-- direction: duplex_speech_core -->

+ **RealTimeTurn: An Inspectable Real-Time System for Multiparty Turn-Taking via Causal Floor Awareness and Action Selection**
[![paper](https://img.shields.io/badge/Arxiv_2612.23-blue)](https://arxiv.org/abs/2612.23750)
![architecture](https://img.shields.io/badge/RealTimeTurn-red)
![task](https://img.shields.io/badge/Turn_Taking-magenta)
![organization](https://img.shields.io/badge/School_of_Information_Technology_Deakin_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**RealTimeTurn 每 100 ms 预测多方参与者未来 2 s 的发言活动（AMI AUPRC 0.823、AliMeeting 0.855），再用策略在 WAIT、BACKCHANNEL 与 SPEAK 间选择；在 44 场留出会议上比自动指标并做了 120 段盲评。**</p>

+ **Irodori-TTS v5 Technical Report**
[![paper](https://img.shields.io/badge/Arxiv_2612.20-blue)](https://arxiv.org/abs/2612.20156)
![architecture](https://img.shields.io/badge/Flow_Matching_DiT-red)
![task](https://img.shields.io/badge/TTS-magenta)
![organization](https://img.shields.io/badge/Independent_Researcher-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/Aratako/Irodori-TTS)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Irodori-TTS v5 是开源日语文本转语音模型：以 flow matching 扩散 Transformer 生成 48 kHz 语音 latent，支持最长 120 秒参考音频零样本克隆、voice caption 语音设计与标签控制，读音准确率达 95.1%，另有 4 步 MeanFlow 蒸馏版。**</p>

+ **DuplexKV: Understanding and Learning KV Cache Eviction in Full-Duplex Speech Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29415)
![architecture](https://img.shields.io/badge/DuplexKV-red)
![task](https://img.shields.io/badge/Full_Duplex-magenta)
![organization](https://img.shields.io/badge/KAIST_AI-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/jungwon-choi/DuplexKV)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DuplexKV 分析全双工语音模型 KV 缓存各 token 类型的丢失代价，训练轻量 L0-Gate 与骨干联合决定保留哪些 token，并用 LLM judge 的判定做 Judged Eviction Tuning；在 FDB 打断任务上以有限缓存预算取得最高的 judge 分数。**</p>

<!-- direction: speech_rl -->

+ **Streaming Contextual Biasing for On-Device Speech LLMs**
[![paper](https://img.shields.io/badge/Arxiv_2612.27-blue)](https://arxiv.org/abs/2612.27663)
![architecture](https://img.shields.io/badge/Streaming_Speech_LLM-red)
![task](https://img.shields.io/badge/GRPO_Speech-magenta)
![organization](https://img.shields.io/badge/Meta_Reality_Labs-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**该工作把 prompt-based 上下文偏置带入小型流式语音 LLM：先做偏置 SFT，再用 GRPO 风格 RL 奖励正确实体、惩罚错误实体，并用 masked list attention 与每步 top-32 检索降低设备端开销；1000 条列表下 WER 相对降 10%。**</p>

