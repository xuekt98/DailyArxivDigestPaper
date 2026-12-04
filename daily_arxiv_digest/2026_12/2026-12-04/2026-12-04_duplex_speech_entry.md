<!-- direction: duplex_speech_core -->

+ **What Words Cannot Carry: Paralinguistic Listening Notes for On-Policy Speech Language Model Distillation**
[![paper](https://img.shields.io/badge/Arxiv_2612.01-blue)](https://arxiv.org/abs/2612.01296)
![architecture](https://img.shields.io/badge/Shared_Note_On_Policy_Distillation-red)
![task](https://img.shields.io/badge/Speech_LM-magenta)
![organization](https://img.shields.io/badge/Imperial_College_London-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**让语音学生先写出副语言听写笔记，再把同一份笔记共享给文本教师做两阶段反向 KL 蒸馏，使模型在生成回复时真正用上调子里隐含的情绪线索，而不是只依据文字转写来作答。**</p>

+ **BA: Right Words, Wrong Dialect. Standard Metrics Pick the Wrong Model for Egyptian Arabic Voice Cloning**
[![paper](https://img.shields.io/badge/Arxiv_2612.01-blue)](https://arxiv.org/abs/2612.01343)
![architecture](https://img.shields.io/badge/Dialect_Aware_Voice_Cloning_Engine-red)
![task](https://img.shields.io/badge/Voice_Cloning-magenta)
![organization](https://img.shields.io/badge/Queens_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://huggingface.co/mahmoudalyosify/BA)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**在七个开源零样本克隆模型上证明 CER、说话人相似度与预测质量都看不见埃及方言，转而在不改权重的推理引擎上加数字归一化和参考转写，把 CER 从 0.060 降到 0.029。**</p>

+ **Optio-Audio-Jev: An Open, Truly Unified Interface for Audio Decisions**
[![paper](https://img.shields.io/badge/Arxiv_2612.04-blue)](https://arxiv.org/abs/2612.04027)
![architecture](https://img.shields.io/badge/Optio_Unified_Decision_Readout-red)
![task](https://img.shields.io/badge/Audio_Understanding-magenta)
![organization](https://img.shields.io/badge/Idiap_Research_Institute-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/idiap/optio-audio-jev)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用 [OPT] token 把每个候选答案编码成自己的隐藏状态并按内容打分，把音频决策从固定长度的输出头里解放出来，选项扩到两百多个时准确率仍在七成以上而固定头早已失效。**</p>

<!-- direction: speech_rl -->

+ **Query-Oriented and Reasoning-Aware Perception for Versatile Speech Understanding**
[![paper](https://img.shields.io/badge/Arxiv_2612.01-blue)](https://arxiv.org/abs/2612.01740)
![architecture](https://img.shields.io/badge/PERE_Perceiver_Reasoner_Framework-red)
![task](https://img.shields.io/badge/GRPO_Speech-magenta)
![organization](https://img.shields.io/badge/The_Chinese_University_of_Hong_Kong-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把语音感知与推理解耦成 Perceiver 与冻结的 Reasoner，用下游回答正确性作奖励做 GRPO 训练，让感知器按查询挑选该描述的证据，在四个基准上取得开源最好成绩。**</p>

+ **Dr.EMO: De-biased Reward Optimization for Emotionally Expressive Text-to-Speech**
[![paper](https://img.shields.io/badge/Arxiv_2612.01-blue)](https://arxiv.org/abs/2612.01849)
![architecture](https://img.shields.io/badge/Dr_EMO_Multi_Objective_GRPO-red)
![task](https://img.shields.io/badge/RL_for_TTS-magenta)
![organization](https://img.shields.io/badge/Northeastern_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/965002973/De-biased-Reward-Optimization)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**先用人工筛选的合成语音把情感奖励模型去偏，再以情感、ASR 与时长三路奖励做多目标 GRPO，让两个 TTS 骨干的情感表达成功率都提升到九成以上，同时保住内容与说话人一致性。**</p>

+ **Heard but Not Spoken: Locating and Mitigating the Paralinguistic Bottleneck in Spoken Language Models with Warning-Elicited Preference Training**
[![paper](https://img.shields.io/badge/Arxiv_2612.05-blue)](https://arxiv.org/abs/2612.05670)
![architecture](https://img.shields.io/badge/Warning_Elicited_DPO-red)
![task](https://img.shields.io/badge/DPO_Speech-magenta)
![organization](https://img.shields.io/badge/National_Taiwan_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把语音模型自身的失败归纳成行为警告准则，用被警告后 elicit 出的回复当偏好对做 DPO，让原本只停留在中间层的副语言感知真正落到语音生成的最后一层。**</p>

