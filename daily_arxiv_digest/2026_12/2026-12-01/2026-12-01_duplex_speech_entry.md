<!-- direction: duplex_speech_core -->

+ **Babelfish: Balancing Quality and Latency in SimulST**
[![paper](https://img.shields.io/badge/Arxiv_2611.37-blue)](https://arxiv.org/abs/2611.37088)
![architecture](https://img.shields.io/badge/Prefix_To_Prefix_Supervision-red)
![task](https://img.shields.io/badge/Real_Time_Speech-magenta)
![organization](https://img.shields.io/badge/Timekettle-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/timekettle/Babelfish-SimulST)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Babelfish 从 Qwen3-Omni-30B-A3B 出发，用离线模型在变长音频前缀上的打分轨迹造出前缀到前缀训练数据，推理时以 320 ms 一步、无 VAD 与独立读写策略直接决定发词或等待，在 11 个测试集上 COMET 拿到 10 个第一，平均 LAAL 为 1.74 s 与 2.08 s。**</p>

+ **Towards High-performance and Fine-grained SSL Speech Foundation Models Pruning Using Sparsity-Aware Self-Pinching Gates**
[![paper](https://img.shields.io/badge/Arxiv_2611.38-blue)](https://arxiv.org/abs/2611.38714)
![architecture](https://img.shields.io/badge/Sparsity_Aware_Self_Pinching_Gates-red)
![task](https://img.shields.io/badge/Speech_Recognition-magenta)
![organization](https://img.shields.io/badge/Chinese_University_of_Hong_Kong-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/hanyxu/SASPG-pruning)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SASPG 用每个被剪模块一个可学习阈值的自夹门把剪枝与参数更新合成一次优化，在 LibriSpeech 上把 wav2vec2.0-Base 90% 稀疏节点级剪枝的平均 WER 从 68.11 压到 16.13、HuBERT-Large 压低 7.61 个点，并实现最高 1.87 倍实测加速与 2056 倍剪枝开销缩减。**</p>

+ **CaDiS: Causal Diffusion Transformer for Streaming Speech Generation**
[![paper](https://img.shields.io/badge/Arxiv_2611.38-blue)](https://arxiv.org/abs/2611.38447)
![architecture](https://img.shields.io/badge/Causal_Diffusion_Transformer-red)
![task](https://img.shields.io/badge/Streaming_TTS-magenta)
![organization](https://img.shields.io/badge/Adobe_Research-green)
[![project](https://img.shields.io/badge/project-blue)](https://cadis.pages.dev)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CaDiS 把预训练双向 DiT 语音教师因果化，用自回归扩散适配、因果一致性蒸馏（32 步降到 4 步）与分布匹配细化三段配方拿到 286 ms 首包延迟与 0.31 实时率的流式 TTS，并在流式 VC 上以 3.09 的 WER 和零前视取得最优可懂度。**</p>

+ **The Beyond Transcription Challenge: End-to-End Long Clinical Audio Summarization**
[![paper](https://img.shields.io/badge/Arxiv_2611.39-blue)](https://arxiv.org/abs/2611.39970)
![architecture](https://img.shields.io/badge/Clinical_Audio_SOAP_Generation-red)
![task](https://img.shields.io/badge/Audio_Understanding-magenta)
![organization](https://img.shields.io/badge/The_Ohio_State_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://betrac.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**BeTraC 挑战赛用 8,800 段合成医患对话（约 1,300 小时）考察长音频直接生成 SOAP 病历，禁止推理期传递任何转写文本，并以概念 F1 排名：9 支队伍参赛，TalTech 重型组在合成集与真实 OSCE 上取得 0.563 与 0.556，逐条幻觉率低至 0.08%。**</p>

<!-- direction: speech_rl -->

+ **Crossfeed: Self-Improving Unified Audio Models across Understanding, Judging, and Generation with Zero External Data**
[![paper](https://img.shields.io/badge/Arxiv_2611.36-blue)](https://arxiv.org/abs/2611.36734)
![architecture](https://img.shields.io/badge/Self_Improving_Unified_Audio_Model-red)
![task](https://img.shields.io/badge/Speech_Preference_Learning-magenta)
![organization](https://img.shields.io/badge/National_Taiwan_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/YuXiangLin1234/Crossfeed)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Crossfeed 让统一音频模型在零外部数据、零教师模型下自产合成样本、QA 伪标签与偏好对，再用 DPO 与 Diffusion-DPO 自训并保留一半更新的自合并，在 UNISON 与 Audex-2B 上把理解平均准确率从 66.73 与 59.37 提升到 69.08 与 63.40。**</p>

