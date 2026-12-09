<!-- direction: duplex_speech_core -->

+ **Speak Early, Commit Late: An Anchor-Producer Architecture for Thinking While Speaking in a Full-Duplex Voice Model**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12517)
![architecture](https://img.shields.io/badge/Anchor_EP_Full_Duplex-red)
![task](https://img.shields.io/badge/Speech_to_Speech-magenta)
![organization](https://img.shields.io/badge/Adventists_AI-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/adventists-ai/sophon-realtime)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Sophon-Realtime v2 用一套 27B 权重同时扮演主持人、制片人与轮次裁判，靠「先开口、后承诺」策略把 1,000 条语音推理基准上的口播准确率从 83.1% 拉到 97.6%，撤回率降到 2.2%。**</p>

+ **Pikaia Chord: Strictly Causal Cross-Architecture Stereo Transformers for Full-Duplex Turn-Taking**
[![paper](https://img.shields.io/badge/Arxiv_2612.10-blue)](https://arxiv.org/abs/2612.10640)
![architecture](https://img.shields.io/badge/Log_Odds_Cross_Architecture_Ensemble-red)
![task](https://img.shields.io/badge/Turn_Taking-magenta)
![organization](https://img.shields.io/badge/Pikaia_AI-green)
[![project](https://img.shields.io/badge/project-blue)](https://pikaia.ai/research/pikaia-chord/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Pikaia Chord 把三套异构因果 Transformer 检查点按 0.45/0.30/0.25 权重在 log-odds 空间融合成 93.88M 参数的轮次检测器，在 Sesame TurnBench v1 测试榜上打断检测第 1、轮次结束第 2，且全程零前瞻。**</p>

+ **SkyAudio-V1: Full-Scene Audio Understanding, Generation, and Editing**
[![paper](https://img.shields.io/badge/Arxiv_2612.11-blue)](https://arxiv.org/abs/2612.11830)
![architecture](https://img.shields.io/badge/Transfusion_MoT_Audio_LM-red)
![task](https://img.shields.io/badge/Audio_LM-magenta)
![organization](https://img.shields.io/badge/Skywork_AI-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/SkyworkAI/SkyAudio-V1)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SkyAudio-V1 用 128 维、25 Hz 的连续音频 token 配 Transfusion-MoT 骨干，在约五百万小时音频池上统一训练理解、生成与 70 余种编辑任务，语音生成覆盖 400 多种语言和 26 种汉语方言。**</p>

+ **AmphionLive: An Open-Source Full-Duplex Voice Interaction Agent**
[![paper](https://img.shields.io/badge/Arxiv_2612.13-blue)](https://arxiv.org/abs/2612.13684)
![architecture](https://img.shields.io/badge/Thinker_Talker_Duplex_Frontend-red)
![task](https://img.shields.io/badge/Full_Duplex-magenta)
![organization](https://img.shields.io/badge/Amphion_Technology_Co._Ltd.-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/AmphionTeam/AmphionLive)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**AmphionLive 开源全双工语音交互代理：1.7B/4B/9B 三档 Thinker-Talker 前端每 80 ms 决策轮次与抢话，配套 55.8k 小时 EmiliaDuplex 语料和可接入 Codex CLI 的实时语音 harness。**</p>

<!-- direction: speech_rl -->

+ **Beyond Hard Transcripts: A Continuous Interface to Pre-trained TTS for Dysarthric Speech Reconstruction**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12745)
![architecture](https://img.shields.io/badge/Continuous_Prefix_DSR-red)
![task](https://img.shields.io/badge/GRPO_Speech-magenta)
![organization](https://img.shields.io/badge/The_Hong_Kong_Polytechnic_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://mors20.github.io/CP-DSR/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CP-DSR 用 CTC 对齐把连续语音特征压成软前缀喂给预训练 TTS，再用冻结 ASR 的转写误差作奖励做 GRPO，在 TORGO 上把词错误率从最强基线 40.51% 降到 30.43%。**</p>

