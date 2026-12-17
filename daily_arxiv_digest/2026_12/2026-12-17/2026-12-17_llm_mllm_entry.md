<!-- direction: llm_mllm -->

+ **Thanks for Failing: Better Test-Time Search from Wrong Attempts**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21487)
![architecture](https://img.shields.io/badge/Failure_Logit_Extrapolation-red)
![task](https://img.shields.io/badge/Test_Time_Compute-magenta)
![organization](https://img.shields.io/badge/Meta_Superintelligence_Labs-green)
[![project](https://img.shields.io/badge/project-blue)](https://zwcolin.github.io/flex/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**免训练的对比解码方法 FLEx，同时运行干净上下文与失败条件上下文并对两者 logit 差做外推，跨 6 个基准、8 个 4B 到 235B 模型把 solve@8 较独立采样提升 3.3pp，并提升答案多样性。**</p>

+ **TailKeep: Query-Agnostic Visual KV-Cache Compression via Spectral-Tail Selection**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18394)
![architecture](https://img.shields.io/badge/TailKeep_Spectral_Selection-red)
![task](https://img.shields.io/badge/KV_Cache-magenta)
![organization](https://img.shields.io/badge/Athena_Research_Center-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**TailKeep 是免训练、与问题无关的视觉 KV 缓存压缩方法，按 Value 能量与谱尾多样性选 token，在 100 页 DocVQA、583 题上高驱逐率时 exact match 比强基线高 8.75 至 12.35 个百分点。**</p>

+ **Modality-Depth Routing for Visual Reasoning in VLM Post-Training**
[![paper](https://img.shields.io/badge/Arxiv_2612.26-blue)](https://arxiv.org/abs/2612.26203)
![architecture](https://img.shields.io/badge/Modality_Depth_Attention-red)
![task](https://img.shields.io/badge/Visual_Instruction_Tuning-magenta)
![organization](https://img.shields.io/badge/Tsinghua_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**指出标准 SFT 会让 VLM 跨模态 CKA 上升约 12% 并同质化模态-深度通路，提出仅增 0.05% 参数的 Modality-Depth Attention，在 Qwen3-VL-2B 上把推理均值较 SFT 提升 3.9。**</p>

+ **DartMoQP: A Unified Framework for Mixed-Precision Quantization and Pruning of Mixture-of-Experts Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18252)
![architecture](https://img.shields.io/badge/DartMoQP-red)
![task](https://img.shields.io/badge/Quantization-magenta)
![organization](https://img.shields.io/badge/State_Key_Laboratory_of_Parallel_and_Distributed_Processing_National_University_of_Defense_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DartMoQP 把 0-bit 当作普通候选位宽，用精确动态规划在 micro-expert 粒度统一分配 MoE 的量化比特与结构化剪枝，5 个 MoE 模型 0.5–3 bpw 上达 SOTA，1 bpw 时下游分从 0.30+ 升到 0.50+。**</p>

+ **Config2Weights: Generating LLM Initializations from Architecture Configurations**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18451)
![architecture](https://img.shields.io/badge/Config2Weights-red)
![task](https://img.shields.io/badge/Pretraining-magenta)
![organization](https://img.shields.io/badge/KAIST_AI-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Config2Weights 按架构配置条件生成 LLM 初始化权重，含直接映射与潜空间条件流两种变体，在 held-out Llama 上让 LoRA 适配器 HellaSwag 比随机初始化最多高 12.35 点，GPT-2 困惑度 115.8–131.0。**</p>

+ **From Tokens to Physical Evidence: Query-Aware Visual Compression for Efficient 3D-VLMs**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18487)
![architecture](https://img.shields.io/badge/Q3DPress-red)
![task](https://img.shields.io/badge/Inference_Efficiency-magenta)
![organization](https://img.shields.io/badge/Dalian_University_of_Technology-green)
[![project](https://img.shields.io/badge/project-blue)](https://qiaomu0516.github.io/Q3DPress/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Q3DPress 把 3D-VLM 的视觉压缩单元从单个 token 换成 query 感知的物理证据组，两阶段做组选择、锚定融合与空间去重，10% 保留率下仍保住 95.4% 与 89.5% 原性能。**</p>

+ **SLA: Sample- and Layer-Adaptive Acceleration for Multimodal In-Context Learning Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18674)
![architecture](https://img.shields.io/badge/Sample_Layer_Adaptive_Acceleration-red)
![task](https://img.shields.io/badge/In_Context_Learning-magenta)
![organization](https://img.shields.io/badge/School_of_Computer_Science_Northwestern_Polytechnical_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SLA 是面向多模态上下文学习的免训练加速框架，按样本不确定性决定是否启用 M-ICL 并按层动态剪枝视觉 token，8 基准 4 个 LVLM 上平均相对性能 +3.4%，FLOPs 与延迟降约六成。**</p>

+ **OpenOCRv2 Technical Report: Towards the 2.0 Era of Open-Source General OCR Systems**
[![paper](https://img.shields.io/badge/Arxiv_2612.19-blue)](https://arxiv.org/abs/2612.19433)
![architecture](https://img.shields.io/badge/OpenOCRv2-red)
![task](https://img.shields.io/badge/OCR-magenta)
![organization](https://img.shields.io/badge/Institute_of_Trustworthy_Embodied_AI_Fudan_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**OpenOCRv2 用对齐三个异构标注器的数据引擎构建 90M+ 识别裁片与 9M+ 检测图，配 9M 检测器与 37M AR 或 22M CTC 识别器，35 个任务中 AR 管线有 29 个进前三，单管线不足 50M 参数。**</p>

+ **Vidi3: Toward Fine-grained Perception for Video Understanding and Creation**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21337)
![architecture](https://img.shields.io/badge/Vidi3-red)
![task](https://img.shields.io/badge/Video_Understanding-magenta)
![organization](https://img.shields.io/badge/TikTok-green)
[![project](https://img.shields.io/badge/project-blue)](https://bytedance.github.io/vidi-website/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Vidi3 以视频解析为核心，输出身份一致 tracklet、镜头边界与说话人对齐转写等结构化视听表示，五项 VUE-VP 指标超过 Gemini 4 Argon 与 GPT-6 Astra，并支持叙事推理与编辑智能体。**</p>

+ **When Seeing Overrides Hearing: Mitigating Visual Dominance and Cross-Modal Hallucination in Audio-Visual LLMs**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21914)
![architecture](https://img.shields.io/badge/ABC_Attention_Balancing-red)
![task](https://img.shields.io/badge/Multimodal_Hallucination-magenta)
![organization](https://img.shields.io/badge/Inha_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ABC 是面向音视频 LLM 的免训练解码框架，用注意力平衡 IAB 与选择性跨模态校正 SCMC 缓解视觉主导幻觉，在 MMA-Bench 平均比基模型高 10.69 个百分点，AVHBench 问答准确率提升 3.37 个百分点。**</p>

+ **CoKV: Accelerating Multi-Agent Serving with KV Page Ownership**
[![paper](https://img.shields.io/badge/Arxiv_2612.23-blue)](https://arxiv.org/abs/2612.23532)
![architecture](https://img.shields.io/badge/CoKV-red)
![task](https://img.shields.io/badge/KV_Cache-magenta)
![organization](https://img.shields.io/badge/University_of_Washington-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CoKV 让数据并行 rank 协同管理 KVCache：统一前缀目录、每页由唯一 owner 跨层托管并经 NVLink 重分布，在 8 张 B200 上服务 GLM-5.3 时 prefill 吞吐最高提升 37%，95 分位 TTFT 降 5 倍。**</p>

+ **TraceGym: Failure-Driven Environment Synthesis for Training Terminal Agents**
[![paper](https://img.shields.io/badge/Arxiv_2612.23-blue)](https://arxiv.org/abs/2612.23755)
![architecture](https://img.shields.io/badge/TraceGym-red)
![task](https://img.shields.io/badge/Agent-magenta)
![organization](https://img.shields.io/badge/Salesforce_AI_Research-green)
[![project](https://img.shields.io/badge/project-blue)](https://openlair.github.io/tracegym/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**TraceGym 把终端 agent 的失败轨迹诊断为 failure contract 并合成保留原 verifier 的训练环境，从 Qwen3.6-27B 失败中得到 225 个环境，把 Terminal-Bench 2.1 成功率从 48.8% 提到 56.2%。**</p>

