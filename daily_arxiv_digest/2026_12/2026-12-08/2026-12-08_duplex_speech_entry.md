<!-- direction: duplex_speech_core -->

+ **AudioAgentBench: Evaluating Multi-Turn Voice Agents on Real-World Tasks**
[![paper](https://img.shields.io/badge/Arxiv_2612.04-blue)](https://arxiv.org/abs/2612.04598)
![architecture](https://img.shields.io/badge/audioagentbench_turn_diagnostics-red)
![task](https://img.shields.io/badge/Voice_Assistant-magenta)
![organization](https://img.shields.io/badge/The_Intelligence_Company-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/Design-Arena/audio-agent-bench)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用 221 轮固定音频轨迹评测七个实时语音 agent 系统，把失败定位到具体轮次与维度：带动作轮的工具调用准确率最高仅 61.4%，30 轮杂货任务前后半段掉 40.5 个点。**</p>

+ **2D Learned Speech Compression with Content-Adaptive Time-Frequency Modeling**
[![paper](https://img.shields.io/badge/Arxiv_2612.04-blue)](https://arxiv.org/abs/2612.04940)
![architecture](https://img.shields.io/badge/ca2d_time_frequency_codec-red)
![task](https://img.shields.io/badge/Neural_Audio_Codec-magenta)
![organization](https://img.shields.io/badge/School_of_Information_Science_and_Electronic_Engineering_Shanghai_Jiao_Tong_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把语音编解码重写成复数 STFT 时频场上的二维学习压缩，69M 参数单模型覆盖 16/24/48 kHz，约 800 bps 质量追平 159M 参数的 BigCodec，48 kHz 主观 MUSHRA 达 93.39。**</p>

+ **Learning to Speak Before Learning to Read: Conversational Speech Pretraining for Text-to-Speech**
[![paper](https://img.shields.io/badge/Arxiv_2612.05-blue)](https://arxiv.org/abs/2612.05410)
![architecture](https://img.shields.io/badge/caesura_two_stage_speech_lm-red)
![task](https://img.shields.io/badge/TTS-magenta)
![organization](https://img.shields.io/badge/Manifestro-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/Manifestro/caesura)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**先用约 96k 小时无文本对话语音预训练 515M 语音 LM，再教它朗读：等预算下验证损失比从零训练低 0.19 与 0.86 nats，UTMOS 高 0.9，但单次朗读准确率反而不占优。**</p>

+ **EmoPilot: Label-Free Emotion Cue Prediction for Zero-Shot Text-to-Speech**
[![paper](https://img.shields.io/badge/Arxiv_2612.05-blue)](https://arxiv.org/abs/2612.05671)
![architecture](https://img.shields.io/badge/emopilot_label_free_cue_predictor-red)
![task](https://img.shields.io/badge/Expressive_TTS-magenta)
![organization](https://img.shields.io/badge/University_of_Zurich-green)
[![project](https://img.shields.io/badge/project-blue)](https://emopilot-demo.pages.dev/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**不依赖情绪标签，直接从目标文本预测 TTS 后端的情绪嵌入再做提示检索或直接条件化，在 MSP-Podcast 上 Prompt-CoS 达 0.81、G-MOS 3.42，逼近真值提示的 3.67。**</p>

+ **Fast Training, Faster Inference: Mask-Driven Multi-Token Prediction for Speech LLMs**
[![paper](https://img.shields.io/badge/Arxiv_2612.06-blue)](https://arxiv.org/abs/2612.06192)
![architecture](https://img.shields.io/badge/msmtp_inplace_mask_mtp-red)
![task](https://img.shields.io/badge/Speech_LM-magenta)
![organization](https://img.shields.io/badge/The_Chinese_University_of_Hong_Kong-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把连续语音 token 原地换成 mask，训练序列长度保持不变，推理只用原生头一次提交最多三个 token：VocalNet-8B 四个 epoch 仅 116 GPU 小时，K=2 端到端加速 1.34–1.77 倍。**</p>

+ **VoXtream3: Efficient Streaming Multilingual TTS**
[![paper](https://img.shields.io/badge/Arxiv_2612.07-blue)](https://arxiv.org/abs/2612.07804)
![architecture](https://img.shields.io/badge/voxtream3_hybrid_mog_head-red)
![task](https://img.shields.io/badge/Streaming_TTS-magenta)
![organization](https://img.shields.io/badge/Department_of_Speech_Music_and_Hearing_KTH_Royal_Institute_of_Technology-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/herimor/voxtream)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用分解式 IPA 词表覆盖 80 种语言、用「三步自回归 + 一步高斯混合」的混合头把 32 个码本压到 4 步，0.47B 模型在 FLEURS 71 种语言 CER 低于 10%，首包延迟 20 毫秒。**</p>

+ **AV-DuplexBench: Benchmarking Interaction Dynamics in Full-Duplex Audio-Visual Dialogue**
[![paper](https://img.shields.io/badge/Arxiv_2612.11-blue)](https://arxiv.org/abs/2612.11004)
![architecture](https://img.shields.io/badge/av_duplex_bench_taxonomy-red)
![task](https://img.shields.io/badge/Full_Duplex-magenta)
![organization](https://img.shields.io/badge/Gaoling_School_of_Artificial_Intelligence_Renmin_University_of_China-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/SeerRay-Lab/AV-DuplexBench)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把全双工交互拆成状态、线索模态与期望行为三条正交维度，构造九个任务、845 段音视频片段并用调和平均同时考核改变与保持：13 个系统的最佳总体分仅 51.8。**</p>

<!-- direction: speech_rl -->

+ **Spero-1: An open-weight English text-to-speech system with zero-MOS post-training, defect-gated synthesis, and lossless Triton serving**
[![paper](https://img.shields.io/badge/Arxiv_2612.08-blue)](https://arxiv.org/abs/2612.08475)
![architecture](https://img.shields.io/badge/spero1_zero_mos_anchored_rl-red)
![task](https://img.shields.io/badge/RL_for_TTS-magenta)
![organization](https://img.shields.io/badge/PatientDesk_AI-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/0daycloud/spero-1)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**先用预注册检验否掉五评委无参考 MOS 面板（同音色阶梯只对上人类 Elo 的 1/13），改用物理量与双 ASR 奖励做锚定 DPO 与在线 Dr. GRPO，112 条留出提示上硬缺陷分别降 35.3% 与 46.7%。**</p>

