<!-- direction: duplex_speech_core -->

+ **Conversation FM: Tuning into Any Conversation in Acoustic Spaces**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12241)
![architecture](https://img.shields.io/badge/Single_Array_Conversation_Separation-red)
![task](https://img.shields.io/badge/Turn_Taking-magenta)
![organization](https://img.shields.io/badge/University_of_Washington-green)
[![project](https://img.shields.io/badge/project-blue)](https://youtu.be/2xAdnHCugEQ)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用单个紧凑四麦克风阵列把共享声学空间里的并发会话拆成独立频道：先分离说话人并输出带词级时间戳的转写，再由 0.6B 端侧小模型按轮次与内容把说话人归入会话；车内 2.5 小时实测中两到四人同时说话时 WER 从 90% 以上降到 7.8-16.1%。**</p>

+ **Easy to Reconstruct, Hard to Generate: Measuring the Writability of Speech Generation Targets**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14317)
![architecture](https://img.shields.io/badge/Talker_In_LLM_Input_Space-red)
![task](https://img.shields.io/badge/Speech_Tokenization-magenta)
![organization](https://img.shields.io/badge/Adventists_AI-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出可写性作为语音生成目标的第二把尺子：同一 350M talker、同样数据与训练步数下，语音 LLM 编码器空间距自身重建参考只差 0.38-0.77 个 CER 点，语义 token 差 1.92、codec token 差 2.85；并让该 talker 直接写 LLM 音频输入空间，首包 0.24 s 的全双工系统。**</p>

+ **DuplexWorld-Omni: Live benchmarking of full-duplex audio-visual agents on everyday tasks**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14354)
![architecture](https://img.shields.io/badge/Audio_Visual_Full_Duplex_Benchmark-red)
![task](https://img.shields.io/badge/Full_Duplex-magenta)
![organization](https://img.shields.io/badge/University_of_Maryland_College_Park-green)
[![project](https://img.shields.io/badge/project-blue)](https://duplexworld.github.io/omni)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DuplexWorld-Omni 在电脑操作、智能家居、Minecraft、行人导航与车载五个模拟环境里搭了 360 个三阶段任务，用 1,080 个视觉与听觉线索检验助手能否在持续对话中一边感知环境变化一边动手；9 个系统跑满 1,133 小时后，最强的闭源级联基线只有 31.7% 的任务能走完三个阶段。**</p>

+ **X-Live: Concurrent Speaking and Acting in Real-Time Voice Agents**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14829)
![architecture](https://img.shields.io/badge/Action_Gated_Dual_Branch_Frontend-red)
![task](https://img.shields.io/badge/Voice_Assistant-magenta)
![organization](https://img.shields.io/badge/MoE_Key_Lab_of_Artificial_Intelligence_X-LANCE_Lab_Shanghai_Jiao_Tong_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://hengtaowu.github.io/xlive)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**X-Live 把实时语音代理的说与做拆成两条并行解码分支：冻结 44 层骨干上挂对话与工具两条 LoRA 分支，由 5 路动作门控决定是否启动工具分支，并发布 100 集 AsyncVoiceBench 衡量异步长任务期间的对话连贯性，Pass@1 0.470，是最强外部基线 0.230 的两倍多。**</p>

+ **Mid-Layer Speech Alignment: From 2.4-Second Closed-Form Ridge to Local Full-Duplex Tool-Using Voice Agents**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14970)
![architecture](https://img.shields.io/badge/Mid_Layer_Speech_Bridge-red)
![task](https://img.shields.io/badge/Speech_LM-magenta)
![organization](https://img.shields.io/badge/HeyBubba_AI-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/aswincsekar/l3-voice)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**音频特征从 L=0 挪到 L=3，冻结 LLM 里就能对齐语音与文本：闭式 Ridge 在 Qwen3.5-4B 上 2.42 秒即拿到 76.7% 口语问答，L=0 只有 6.7-23.3%；再用 46 MB 的 12.5 Hz 桥接模块做文本教师 KL 蒸馏，BFCL-v3 Pass@1 从 2.5% 升到 52.5%。**</p>

<!-- direction: speech_rl -->

+ **SONATINE: Spatial Audio Understanding via Tool-Integrated Reasoning in Audio LLMs**
[![paper](https://img.shields.io/badge/Arxiv_2612.10-blue)](https://arxiv.org/abs/2612.10637)
![architecture](https://img.shields.io/badge/Tool_Integrated_Spatial_Reasoning-red)
![task](https://img.shields.io/badge/GRPO_Speech-magenta)
![organization](https://img.shields.io/badge/Department_of_Electrical_and_Computer_Engineering_Seoul_National_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SONATINE 把空间测量从模型权重搬到外部工具：音频大模型只看单声道 W 通道，调用方位角、轨迹、裁剪与距离工具时自己指定时间窗，用 14,990 条工具轨迹 SFT 再加 GRPO，SO-Bench 总分 60.65 超过内置空间基线的 57.47，重度源重叠下反超 9.07 个百分点。**</p>

+ **Qwen-Audio-3.1-Captioner Technical Report**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14740)
![architecture](https://img.shields.io/badge/Interleaved_Window_Captioner-red)
![task](https://img.shields.io/badge/Reward_Model_Audio-magenta)
![organization](https://img.shields.io/badge/Qwen-Audio_Team_Alibaba_Token_Foundry_Alibaba_Group-green)
[![project](https://img.shields.io/badge/project-blue)](https://huggingface.co/spaces/Jerrister/Qwen-Audio-3.1-Captioner)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Qwen-Audio-3.1-Captioner 把长音频压成一份五键 JSON：说话人归属语音段、声音事件段、背景层、说话人画像与全局场景，片段带 160 毫秒粒度时间戳，60 秒窗口交错生成可撑到约 40 分钟；再用多路奖励做 GRPO，总体分 72.22，比 Gemini-3.7-Flash 高约 11 分。**</p>

