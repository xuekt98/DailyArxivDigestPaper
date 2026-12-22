<!-- direction: llm_mllm -->

+ **SHORE: Parallel Decoding of Masked Diffusion LLMs under Spatial Uncertainty**
[![paper](https://img.shields.io/badge/Arxiv_2612.20-blue)](https://arxiv.org/abs/2612.20394)
![architecture](https://img.shields.io/badge/SHORE-red)
![task](https://img.shields.io/badge/Inference_Efficiency-magenta)
![organization](https://img.shields.io/badge/Northeastern_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/sugarblock233/SHORE)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出免训练解码器 SHORE，从全局边界与局部位置两侧处理掩码扩散 LLM 的空间不确定性，在四个数学与代码基准上显著超越强基线，并在匹配时序面板上兼顾低时延。**</p>

+ **Do Linear Layers Really Remember? Disentangling Recurrent Memory from Softmax Free-Riding in Hybrid LLMs**
[![paper](https://img.shields.io/badge/Arxiv_2612.20-blue)](https://arxiv.org/abs/2612.20573)
![architecture](https://img.shields.io/badge/CW_KDN-red)
![task](https://img.shields.io/badge/LLM_Architecture-magenta)
![organization](https://img.shields.io/badge/University_of_Science_and_Technology_of_China-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**揭示 75% 线性混合 LLM 的线性层依赖 softmax 缓存“搭便车”，并提出 CW-KDN 与 FK2R 解耦蒸馏，在四分之一 KV 缓存下恢复前缀召回。**</p>

+ **UniVIA: A Unified Video Intelligence Architecture for Offline Understanding and Duplex Streaming Interaction**
[![paper](https://img.shields.io/badge/Arxiv_2612.24-blue)](https://arxiv.org/abs/2612.24193)
![architecture](https://img.shields.io/badge/UniVIA-red)
![task](https://img.shields.io/badge/Video_Understanding-magenta)
![organization](https://img.shields.io/badge/CASIA-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**UniVIA 用共享视觉语言模型同时做离线视频理解与全双工流式交互，以异步 fork-and-commit 拆分感知与生成，新增延迟仅 63-94 ms。**</p>

+ **StreamReason: Observer-Centric Streaming Reasoning over Persistent Spatial Memory**
[![paper](https://img.shields.io/badge/Arxiv_2612.26-blue)](https://arxiv.org/abs/2612.26331)
![architecture](https://img.shields.io/badge/StreamReason-red)
![task](https://img.shields.io/badge/Spatial_Reasoning-magenta)
![organization](https://img.shields.io/badge/Tsinghua_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**StreamReason 以世界坐标系持久化空间地图并按当前观察者与时序条件读出，实现流式空间推理，在 Stream3D-Bench 达 SOTA 且省约 81% 视觉 token。**</p>

+ **SightLine: What a Vision-Language Model Reads From an Image Is Not What It Answers From**
[![paper](https://img.shields.io/badge/Arxiv_2612.28-blue)](https://arxiv.org/abs/2612.28565)
![architecture](https://img.shields.io/badge/SightLine-red)
![task](https://img.shields.io/badge/MLLM-magenta)
![organization](https://img.shields.io/badge/Harbin_Institute_of_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SightLine 用改写内部值加独立探针验证证明：视觉编码器写进符号 token 的标签会被语言模型在中层覆写，答案经八个注意力头沿另一通路给出，该分离在三个模型家族复现。**</p>

+ **Judging the Thinking Pattern Enables Self-Distillation on Hard Reasoning Tasks**
[![paper](https://img.shields.io/badge/Arxiv_2612.35-blue)](https://arxiv.org/abs/2612.35406)
![architecture](https://img.shields.io/badge/Jupiter-red)
![task](https://img.shields.io/badge/Reasoning_Distillation-magenta)
![organization](https://img.shields.io/badge/Carnegie_Mellon_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Jupiter 用冻结基座作为裁判，奖励既忠实又匹配学生思维模式的自教师轨迹，避免长思维链自蒸馏坍缩，并在 64 次尝试仍做不对的难题上让学生超过 GRPO。**</p>

+ **LoopServe: Efficient Serving of Looped Language Models at Loop-Step Granularity**
[![paper](https://img.shields.io/badge/Arxiv_2612.20-blue)](https://arxiv.org/abs/2612.20507)
![architecture](https://img.shields.io/badge/LoopServe-red)
![task](https://img.shields.io/badge/Inference_Efficiency-magenta)
![organization](https://img.shields.io/badge/Korea_Advanced_Institute_of_Science_and_Technology_KAIST-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**LoopServe 在 token 内插入 Step Layer 统一调度循环语言模型的逐 step 执行，活跃 GPU 时间升至 77-90%，容量较固定深度 vLLM 提升 1.69x。**</p>

+ **WorkMem: Evolving Workspace Memory for Long-Horizon Agents**
[![paper](https://img.shields.io/badge/Arxiv_2612.20-blue)](https://arxiv.org/abs/2612.20547)
![architecture](https://img.shields.io/badge/WorkMem-red)
![task](https://img.shields.io/badge/Agent_Memory-magenta)
![organization](https://img.shields.io/badge/Shanghai_Jiao_Tong_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**WorkMem 将工作区记录组织成时序图并以分层回放蒸馏为带来源链接的记忆，在三个公开记忆基准与自建 ProjectBench 上均取得最高分，超最强基线 16.16 个百分点。**</p>

+ **CogSpace: Unleashing Spatial Intelligence in MLLMs via Decoupled Cognitive Agent**
[![paper](https://img.shields.io/badge/Arxiv_2612.20-blue)](https://arxiv.org/abs/2612.20859)
![architecture](https://img.shields.io/badge/CogSpace-red)
![task](https://img.shields.io/badge/Spatial_Reasoning-magenta)
![organization](https://img.shields.io/badge/College_of_Information_Science_&_Electronic_Engineering_Zhejiang_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/fhfjsd1/CogSpace)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CogSpace 提出解耦式空间认知 agent，以外部 Spatial Mirror 度量级 3D 表示、空间认知原语与执行引擎分工，在七个空间推理基准上取得 SOTA 或竞争力结果。**</p>

+ **Language Models Reject Claims Made in Their Own Explanations**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22117)
![architecture](https://img.shields.io/badge/CommitmentConsistency-red)
![task](https://img.shields.io/badge/LLM_Evaluation-magenta)
![organization](https://img.shields.io/badge/Technion_-_Israel_Institute_of_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**在五个指令微调模型与三个基准上，模型否定自己解释中 10.8% 的承诺，46.6% 的解释至少含一条被否定承诺，再次呈现原问题可恢复其中 63-86% 的认可。**</p>

+ **Trading Loops for Layers: Distilling Recurrent-Depth Transformers into Feed-Forward Students**
[![paper](https://img.shields.io/badge/Arxiv_2612.26-blue)](https://arxiv.org/abs/2612.26865)
![architecture](https://img.shields.io/badge/LoopToLayer_Distill-red)
![task](https://img.shields.io/badge/Distillation-magenta)
![organization](https://img.shields.io/badge/Fin_AI_Research-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**将循环深度 Transformer 展开为 t 个非共享层学生并蒸馏，Ouro 与 Huginn 学生在同层评估数或同循环数下超过教师，代价是权重内存，论文给出输出误差按 ρ 收缩的理论界。**</p>

+ **Web2LongTraj: Scaling Long-Horizon Agent Trajectories from Natural Web Corpora for Mid-Training**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29491)
![architecture](https://img.shields.io/badge/Web2LongTraj-red)
![task](https://img.shields.io/badge/Agent-magenta)
![organization](https://img.shields.io/badge/Tencent_Hy_Team-green)
[![project](https://img.shields.io/badge/project-blue)](https://attention-is-all-i-need.github.io/Web2LongTraj/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Web2LongTraj 从 317M 网页记录挖出真实多步问题记录并审计为 agent 轨迹，经两种扩展算子把 1.90B token 池扩至 10.6B，mid-training 提升多项基准。**</p>

+ **TriAD: A Tri-Mode Autoregressive-Diffusion Language Model**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29567)
![architecture](https://img.shields.io/badge/TriAD-red)
![task](https://img.shields.io/badge/Inference_Efficiency-magenta)
![organization](https://img.shields.io/badge/Georgia_Institute_of_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**TriAD 在冻结自回归骨架上训练可切换低秩适配器，同时支持 AR 生成、独立扩散与自投机解码，Qwen3-8B 上平均扩散得分 70.7、解码加速 5.47x。**</p>

+ **Native Sparse DeltaNet: Scaling Recurrent State via Hardware-Aligned Paging**
[![paper](https://img.shields.io/badge/Arxiv_2612.30-blue)](https://arxiv.org/abs/2612.30355)
![architecture](https://img.shields.io/badge/Native_Sparse_DeltaNet-red)
![task](https://img.shields.io/badge/State_Space_Model-magenta)
![organization](https://img.shields.io/badge/Beijing_University_of_Posts_and_Telecommunications-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Native Sparse DeltaNet 将循环记忆组织为 4 KiB 硬件对齐矩阵页并分离只读与零衰减会话记忆，是纯循环线性时间架构，64K 检索准确率由 20.9% 升至 53.0%。**</p>

+ **MirrorQuant: Learnable Householder Rotations for Low-Bit LLM Quantization**
[![paper](https://img.shields.io/badge/Arxiv_2612.32-blue)](https://arxiv.org/abs/2612.32221)
![architecture](https://img.shields.io/badge/MirrorQuant-red)
![task](https://img.shields.io/badge/Quantization-magenta)
![organization](https://img.shields.io/badge/SMULL_Lab_Harbin_Institute_of_Technology-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/jiawenGuan1/MirrorQuant)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MirrorQuant 用 Householder 反射链表示可学习正交旋转并配投影引导学习，23 组匹配设置下 0-shot 准确率均超 DartQuant，在线旋转降低 29.6% prefill 时延。**</p>

+ **RAPID: Extreme KV Cache Compression At Near-Full Quality from the Context Alone**
[![paper](https://img.shields.io/badge/Arxiv_2612.32-blue)](https://arxiv.org/abs/2612.32443)
![architecture](https://img.shields.io/badge/RAPID-red)
![task](https://img.shields.io/badge/KV_Cache-magenta)
![organization](https://img.shields.io/badge/Columbia_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**RAPID 仅凭上下文本身对 KV 缓存做逐层秩与精度分配和量化，在四个模型 20X 压缩下距满缓存质量最多 2.3 分，单卡 153 秒可压 GPT-OSS-120B 64K 上下文。**</p>

+ **Encode, Mix, then Read: An Adapted Token-Pruning Strategy for Encoder-Free Omnimodal LLMs**
[![paper](https://img.shields.io/badge/Arxiv_2612.33-blue)](https://arxiv.org/abs/2612.33695)
![architecture](https://img.shields.io/badge/Encode_Mix_Read-red)
![task](https://img.shields.io/badge/MLLM-magenta)
![organization](https://img.shields.io/badge/LTCI_Télécom_Paris_Institut_Polytechnique_de_Paris-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**面向无编码器全模态 LLM，分析模态顺序与随深度变化的 token 角色，提出免训练剪枝策略，在约一半算力下保持接近稠密的准确率，并可用来适配既有剪枝方法。**</p>

+ **Temporal Wave Intelligence: Damped Complex Resonators and Phase-Coherent Attention for Language Models Without Positional Embeddings**
[![paper](https://img.shields.io/badge/Arxiv_2612.34-blue)](https://arxiv.org/abs/2612.34766)
![architecture](https://img.shields.io/badge/Temporal_Wave_Intelligence-red)
![task](https://img.shields.io/badge/LLM_Architecture-magenta)
![organization](https://img.shields.io/badge/Edukom_-_Association_for_Education_Communications_and_Modern_Technologies-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/serious017/twi-lm)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Temporal Wave Intelligence 用阻尼复谐振器与相位一致注意力构造无位置嵌入解码器，距离惩罚可折进点积，LAMBADA 困惑度降低 11.8% 且仅增 4 到 8% 开销。**</p>

