<!-- direction: duplex_speech_core -->

+ **Think Acoustically, Speak Expressively: Zero-Resource Agent-Driven Synthesis for Controllable Speech Dialogue**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21454)
![architecture](https://img.shields.io/badge/EchoLoc-red)
![task](https://img.shields.io/badge/Spoken_Dialogue-magenta)
![organization](https://img.shields.io/badge/Tianjin_Key_Laboratory_of_Cognitive_Computing_and_Application_School_of_Artificial_Intelligence_Tianjin_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/zwstyt/EchoLoc)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**EchoLoc 用多智能体闭环从小说挖掘情境对话并校验可控表达合成，产出 18.5K 条（76.4 小时）数据训练 Thinker-Talker 口语模型，使其先预测 VAD 与情绪轨迹再生成语音。**</p>

+ **AFTER: Intrinsic Alignment Feedback for Robust and Alignment-Aware Text-to-Speech**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21839)
![architecture](https://img.shields.io/badge/AFTER-red)
![task](https://img.shields.io/badge/TTS-magenta)
![organization](https://img.shields.io/badge/X-LANCE_Lab_School_of_Computer_Science_Shanghai_Jiao_Tong_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://x-lance.github.io/AFTER/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**AFTER 冻结预训练自回归 TTS，用逐头 GMM-HMM 推断注意力对齐并用软掩码约束解码，在不重训主干的前提下降低识别错误，并复用对齐状态实现离线与在线词边界跟踪。**</p>

+ **Fish Audio Automatic Turn Detection Technical Report**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21921)
![architecture](https://img.shields.io/badge/Fish_ATD-red)
![task](https://img.shields.io/badge/Turn_Taking-magenta)
![organization](https://img.shields.io/badge/Fish_Audio-green)
[![project](https://img.shields.io/badge/project-blue)](https://huggingface.co/fishaudio/realtime1-mini-atd)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Fish Audio ATD 是开源多语言流式回合检测器，以 0.6B 因果音频编码器加 4B 混合主干按 320 ms 分块预测回合事件，支持投机起草、barge-in 与 backchannel 区分及背景过滤。**</p>

<!-- direction: speech_rl -->

+ **LISTEN: A General Listwise Speech Reward Model with Test-Time Position Debiasing**
[![paper](https://img.shields.io/badge/Arxiv_2612.20-blue)](https://arxiv.org/abs/2612.20609)
![architecture](https://img.shields.io/badge/LISTEN-red)
![task](https://img.shields.io/badge/Speech_Reward_Model-magenta)
![organization](https://img.shields.io/badge/School_of_Computer_Science_Peking_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**LISTEN 是可处理任意数量候选（N∈[1,8]）的 listwise 语音质量奖励模型，输出分析、逐句分数与全局排序，并以免训练的测试时位置去偏接近人类一致性，还可作为 GRPO 奖励改进 TTS。**</p>

+ **Fish Audio Realtime1-Mini Technical Report**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21664)
![architecture](https://img.shields.io/badge/Realtime1_Mini-red)
![task](https://img.shields.io/badge/Audio_RL-magenta)
![organization](https://img.shields.io/badge/Fish_Audio-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/fishaudio/fish-realtime)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Fish Audio Realtime1-Mini 是面向全双工语音代理的语音输入文本输出推理模型，基于 35B-A3B 混合线性注意力 MoE 与因果流式编码器，经三阶段 GRPO 训练后可边听边思考、调用工具并应对打断。**</p>

+ **VoiceJudge: Human-Aligned Reward Models for Multidimensional Speech Evaluation and Post-Training**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18832)
![architecture](https://img.shields.io/badge/VoiceJudge-red)
![task](https://img.shields.io/badge/Speech_Reward_Model-magenta)
![organization](https://img.shields.io/badge/Audio_Speech_and_Language_Processing_Group_ASLP@NPU_School_of_Computer_Science_Northwestern_Polytechnical_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/ASLP-lab/VoiceJudge)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**VoiceJudge 面向中文合成语音的九个感知维度，基于 90,667 对成对偏好训练逐维音频奖励模型，可给出顺序一致的偏好判定，并在 Qwen3-TTS 的 GRPO 后训练中提升听感自然度。**</p>

