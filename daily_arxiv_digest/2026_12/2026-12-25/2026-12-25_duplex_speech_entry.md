<!-- direction: duplex_speech_core -->

+ **LeanTTS: Compact Zero-Shot Text-to-Speech for Real-Time Streaming**
[![paper](https://img.shields.io/badge/Arxiv_2612.38-blue)](https://arxiv.org/abs/2612.38755)
![architecture](https://img.shields.io/badge/LeanTTS-red)
![task](https://img.shields.io/badge/Streaming_TTS-magenta)
![organization](https://img.shields.io/badge/Key_Laboratory_of_Speech_Acoustics_and_Content_Understanding_Institute_of_Acoustics_Chinese_Academy_of_Sciences-green)
[![project](https://img.shields.io/badge/project-blue)](https://11jo17e.github.io/LeanTTS-demo-page/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**LeanTTS 是 58M 参数的流式零样本 TTS，用 chunkwise flow matching 逐块生成声学潜变量，实时因子 0.669，Seed-TTS 英语 WER 2.86%、中文 CER 2.74%，四步分布匹配蒸馏再降 59% 实时因子。**</p>

+ **SpeechReader: Text LLMs Understand, Edit, and Generate Speech without Ever Hearing It**
[![paper](https://img.shields.io/badge/Arxiv_2612.39-blue)](https://arxiv.org/abs/2612.39974)
![architecture](https://img.shields.io/badge/SpeechReader-red)
![task](https://img.shields.io/badge/Speech_Editing-magenta)
![organization](https://img.shields.io/badge/The_University_of_Texas_at_Austin-green)
[![project](https://img.shields.io/badge/project-blue)](https://atosystem.github.io/SpeechReader-Demo)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SpeechReader 把语音编码为带音高、响度与时长等物理标注的纯文本 SpectroText，冻结文本 LLM 无需听音频即可理解、编辑与生成语音，MMAU 语音题最高准确率 83.7%。**</p>

+ **Tango-Realtime: Adapting Turn-Based Models to Full-Duplex Streaming Interaction**
[![paper](https://img.shields.io/badge/Arxiv_2612.40-blue)](https://arxiv.org/abs/2612.40543)
![architecture](https://img.shields.io/badge/Tango_Realtime-red)
![task](https://img.shields.io/badge/Full_Duplex-magenta)
![organization](https://img.shields.io/badge/Today_Lab-green)
[![project](https://img.shields.io/badge/project-blue)](https://tango.today.ai/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Tango-Realtime 用双分支协议把回合制多模态骨干快速改造成全双工视听交互，36B 与 9B 两档在十个基准上领先：Daily-Omni 83.46%、MMAU-Pro 66.66、FDB v3 工具选择 F1 96.73。**</p>

+ **Imagining: Text-Only Training for Streaming Omni-Modal Interaction**
[![paper](https://img.shields.io/badge/Arxiv_2612.38-blue)](https://arxiv.org/abs/2612.38500)
![architecture](https://img.shields.io/badge/Imagining-red)
![task](https://img.shields.io/badge/Turn_Taking-magenta)
![organization](https://img.shields.io/badge/The_Chinese_University_of_Hong_Kong-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/HarlandZZC/Imagining)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Imagining 用 36,000 条纯文本对话微调 Qwen3-Omni 语言组件，把回合制模型变成流式全模态交互模型，学会何时回复或保持沉默，六个流式基准中五个领先四个开源基线。**</p>

+ **Manushya-7B: Full-Duplex Spoken Dialogue in Hindi**
[![paper](https://img.shields.io/badge/Arxiv_2612.40-blue)](https://arxiv.org/abs/2612.40799)
![architecture](https://img.shields.io/badge/Manushya_7B-red)
![task](https://img.shields.io/badge/Full_Duplex-magenta)
![organization](https://img.shields.io/badge/Lingo_Research_Group_IIT_Gandhinagar-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Manushya-7B 用 16,503 小时说话人分离的印地语网页对话训练 7.7B Moshi 模型，单节点约 600 GPU 小时；让用户保住话轮比例 95.0% 对 Human-1 55.0%，并发布 1,000 小时 SAIL 子集。**</p>

<!-- direction: speech_rl -->

+ **DuplexOne: Real-Time Tool and Computer Use with a Single Full-Duplex Policy**
[![paper](https://img.shields.io/badge/Arxiv_2612.40-blue)](https://arxiv.org/abs/2612.40869)
![architecture](https://img.shields.io/badge/DuplexOne-red)
![task](https://img.shields.io/badge/Dialogue_Policy_Optimization-magenta)
![organization](https://img.shields.io/badge/DuplexOne_Team-green)
[![project](https://img.shields.io/badge/project-blue)](https://duplexone.github.io)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DuplexOne 是 9.5B 全双工多模态模型，统一实时语音、屏幕观测、工具调用与 GUI 控制，经三阶段 SFT 与真实 Ubuntu 在线 RL；FDB v3 工具调用 55% Pass@1、94.8% Tool F1，延迟较级联基线低 2.3–3.9 倍。**</p>

