<!-- direction: llm_core -->

+ **Lost After the First Sentence: How Fine-Tuning Stores Facts**
[![paper](https://img.shields.io/badge/Arxiv_2612.00-blue)](https://arxiv.org/abs/2612.00901)
![architecture](https://img.shields.io/badge/Anywhere_Position_Invariant_FineTuning-red)
![task](https://img.shields.io/badge/In_Context_Learning-magenta)
![organization](https://img.shields.io/badge/Nanyang_Technological_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**诊断微调模型为何只记得第一句：事实按文档位置而非语义被存储，Anywhere 用逐轮重排与整句掩码训练解除位置依赖，在 15/16 个问题方向上领先 demasking。**</p>

+ **A Brief Write Induces Sustained Reasoning: Jacobian Steering of Reasoning Modes**
[![paper](https://img.shields.io/badge/Arxiv_2612.02-blue)](https://arxiv.org/abs/2612.02867)
![architecture](https://img.shields.io/badge/Jacobian_Steering_Intervention-red)
![task](https://img.shields.io/badge/Reasoning-magenta)
![organization](https://img.shields.io/badge/Rutgers_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用一次 brief write 激活干预把 Qwen3 的非思考模式推入持续推理：362 题上 14B 准确率 60.9% 升到 80.8%，生成 512 token 后仍有九成以上输出保留自检标记。**</p>

+ **Solving One Problem with Another: Linear-Cost Diffusion for Long-Context Language Modeling**
[![paper](https://img.shields.io/badge/Arxiv_2612.05-blue)](https://arxiv.org/abs/2612.05460)
![architecture](https://img.shields.io/badge/LaLanD_Bidirectional_RWKV7-red)
![task](https://img.shields.io/badge/Long_Context-magenta)
![organization](https://img.shields.io/badge/Artificial_Intelligence_Innovation_and_Incubation_Institute_Fudan_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把吸收态掩码扩散与双向 RWKV-7 递归结合成 LaLanD：用固定尺寸循环状态实现线性代价长上下文建模，1.3B 模型在 120B DCLM token 上于七个语料中的五个超越全注意力扩散基线。**</p>

+ **SiblingAttention: Efficient Prefill-Decode Attention Parallelism via Tensor-Vector Specialization**
[![paper](https://img.shields.io/badge/Arxiv_2612.05-blue)](https://arxiv.org/abs/2612.05716)
![architecture](https://img.shields.io/badge/Tensor_Vector_Specialized_Attention-red)
![task](https://img.shields.io/badge/Inference_Efficiency-magenta)
![organization](https://img.shields.io/badge/University_of_Science_and_Technology_of_China-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**针对 POD-Attention 中 prefill 与 decode 争抢 Tensor Core 导致并发退化为串行的问题，SiblingAttention 用 warpgroup 级张量-向量专用化加自适应工作块调度，在 Hopper 上取得最高 2.07 倍注意力加速。**</p>

+ **RSInfer: Re-architecting LLM Serving Engines for Fast, Safe, and Accountable Self-Improvement**
[![paper](https://img.shields.io/badge/Arxiv_2612.05-blue)](https://arxiv.org/abs/2612.05815)
![architecture](https://img.shields.io/badge/Hot_Reloadable_Serving_Engine-red)
![task](https://img.shields.io/badge/Training_Infrastructure-magenta)
![organization](https://img.shields.io/badge/HKUST-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/open-agent-infra/RSInfer)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**RSInfer 重构 LLM 服务引擎的状态归属与硬件绑定契约，让编码 agent 能在数秒内热更新 GPU kernel 而无需重启，在 4 到 12 小时自主迭代中拦下 12 个静默损坏内核并实现零残留回滚。**</p>

+ **Multi-Hop Attention Graph Sampling for Masked Diffusion LLMs**
[![paper](https://img.shields.io/badge/Arxiv_2612.06-blue)](https://arxiv.org/abs/2612.06029)
![architecture](https://img.shields.io/badge/Effective_Resistance_Decoding-red)
![task](https://img.shields.io/badge/Inference_Efficiency-magenta)
![organization](https://img.shields.io/badge/Technion_-_Israel_Institute_of_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**GRID 用有效电阻替代直接注意力边作为掩码扩散解码的耦合评分，把多跳依赖纳入并行决策，在 16 个模型与推理基准组合上取得 3 到 10 倍加速且精度不降。**</p>

+ **Reranking Misses the Bridge: Diagnosing Multi-Hop RAG Failures with Grounded-Bridge Reranking**
[![paper](https://img.shields.io/badge/Arxiv_2612.06-blue)](https://arxiv.org/abs/2612.06892)
![architecture](https://img.shields.io/badge/Grounded_Bridge_Reranking-red)
![task](https://img.shields.io/badge/RAG-magenta)
![organization](https://img.shields.io/badge/Raondata-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/jeewooyoon-raondata/GBR-AAAI27)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**诊断出多跳 RAG 中重排器漏掉查询不可见桥接的失败模式，Grounded-Bridge Reranking 用一次 LLM 调用恢复桥接实体并做实体索引接地，在全部检索器乘基准单元上把 recall@5 做到第一。**</p>

+ **MiniMax Sparse Attention 2: Hardware-Efficient Long-Context Modeling at Frontier Scale**
[![paper](https://img.shields.io/badge/Arxiv_2612.07-blue)](https://arxiv.org/abs/2612.07395)
![architecture](https://img.shields.io/badge/Two_Branch_Sparse_Attention-red)
![task](https://img.shields.io/badge/Sparse_Attention-magenta)
![organization](https://img.shields.io/badge/MiniMax-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MiniMax Sparse Attention 2 用共享 KV 的 MQA 主分支加多头最大池化索引分支重写稀疏注意力，在 MiniMax-M4 全层部署后把每 token 每层 KV cache 降到四分之一，FP8 下稀疏注意力吞吐最高达前代的 8 倍。**</p>

<!-- direction: vlm_core -->

+ **DocGallery: Diagnosing Multi-Hop Visual Reasoning in Rich Documents**
[![paper](https://img.shields.io/badge/Arxiv_2612.01-blue)](https://arxiv.org/abs/2612.01118)
![architecture](https://img.shields.io/badge/Program_Generated_Document_Benchmark-red)
![task](https://img.shields.io/badge/Document_Understanding-magenta)
![organization](https://img.shields.io/badge/School_of_Artificial_Intelligence_University_of_Chinese_Academy_of_Sciences-green)
[![project](https://img.shields.io/badge/project-blue)](https://DocGallery.github.io)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DocGallery 用 120 份程序渲染的复杂文档与 932 道多跳问题替代已饱和的文档基准，18 个前沿模型准确率从 40.2% 到 88.7%，十跳以上问题上无一超过 81%。**</p>

+ **Rethinking Active Perception with Passive VLMs**
[![paper](https://img.shields.io/badge/Arxiv_2612.03-blue)](https://arxiv.org/abs/2612.03306)
![architecture](https://img.shields.io/badge/Frozen_VLM_Active_Perception-red)
![task](https://img.shields.io/badge/Computer_Use-magenta)
![organization](https://img.shields.io/badge/POSTECH_GSAI-green)
[![project](https://img.shields.io/badge/project-blue)](https://leesangoh.github.io/rethinking-active-perception/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把主动感知从另训一个探索策略改写成让冻结 VLM 自行规划观察：模型需先陈述所需证据、预测动作结果再复查观测，在 17 个任务上逼近 oracle 视角准确率。**</p>

+ **Probing Pretrained Image Generators for Universal Vision Tasks**
[![paper](https://img.shields.io/badge/Arxiv_2612.04-blue)](https://arxiv.org/abs/2612.04585)
![architecture](https://img.shields.io/badge/Frozen_Generator_Layer_Modulation-red)
![task](https://img.shields.io/badge/Test_Time_Adaptation-magenta)
![organization](https://img.shields.io/badge/Stanford-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**对冻结的预训练图像生成器做探针式测试时适配：仅拟合逐通道调制参数，16 对演示就把六个生成器在十三项通用视觉任务上的平均分从 20% 推到 55%（验证集）、从 23% 推到 57%（测试集）。**</p>

+ **FoveaFocus: Foveated Width-and-Depth Visual Test-Time Scaling for GUI Grounding**
[![paper](https://img.shields.io/badge/Arxiv_2612.05-blue)](https://arxiv.org/abs/2612.05094)
![architecture](https://img.shields.io/badge/Coordinate_Driven_Foveated_Resampling-red)
![task](https://img.shields.io/badge/Visual_Grounding-magenta)
![organization](https://img.shields.io/badge/Peking_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/idd-d/FoveaFocus)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**FoveaFocus 用坐标驱动的注视式重采样做无训练 GUI grounding 扩展：并行全屏探索宽度、逐簇密度形变保上下文、局部校验控深度，ScreenSpot-Pro 上最高提升 18.47 个点。**</p>

+ **Geometry-Guided Relational Reasoning for Open-Vocabulary Scene Graph Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.07-blue)](https://arxiv.org/abs/2612.07312)
![architecture](https://img.shields.io/badge/Geometry_Guided_Scene_Graph-red)
![task](https://img.shields.io/badge/Spatial_Reasoning-magenta)
![organization](https://img.shields.io/badge/HafenCity_University_Hamburg_Computational_Methods_Lab-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**GeoSGG 用冻结基础模型加显式几何规则做免训练的开放词表场景图生成：MLLM 命名类别、视觉模型分割、几何规则建议关系对、答案集程序做对称闭包，PSG 上 R@100 达 27.8。**</p>

<!-- direction: llm_vlm_rl -->

+ **Seen but Overruled: Why Multimodal LLM Judges Miss Visual Errors and What Repairs Them**
[![paper](https://img.shields.io/badge/Arxiv_2612.03-blue)](https://arxiv.org/abs/2612.03224)
![architecture](https://img.shields.io/badge/CrossExam_Readout_Fusion-red)
![task](https://img.shields.io/badge/VLM_Reward_Model-magenta)
![organization](https://img.shields.io/badge/Paul_G._Allen_School_of_Computer_Science_&_Engineering_University_of_Washington-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CrossExam 用 5,713 个反事实四元组把多模态判官的视觉证据与响应偏好分开，发现 37-84% 的误判源于看见了却被偏好压过，用隐藏状态线性读出融合分数可提升 5.5 到 29.1 个百分点。**</p>

+ **VAI-1.3: Sovereign Vietnamese LLMs through Frontier-Scale Post-Training**
[![paper](https://img.shields.io/badge/Arxiv_2612.05-blue)](https://arxiv.org/abs/2612.05507)
![architecture](https://img.shields.io/badge/VAI1_3_Post_Training-red)
![task](https://img.shields.io/badge/RLVR-magenta)
![organization](https://img.shields.io/badge/Viettel_AI_Viettel_Group-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**VAI-1.3 从 Nemotron 3 Super Base 重建后训练：CPT、两段 SFT、多环境 RLVR 与内嵌 GRPO 对齐的 OPD 累计消化超过 80B 越南语 token 曝光，VMLU 从 76.56 升到 85.47、Vi-Safety 从 81.54 升到 97.99，AIME 仍为 93.33。**</p>

+ **CARAT: Contrast-Aware Token-Normalized Rollout Allocation for Efficient Group-Relative Policy Optimization**
[![paper](https://img.shields.io/badge/Arxiv_2612.05-blue)](https://arxiv.org/abs/2612.05757)
![architecture](https://img.shields.io/badge/CARAT_Contrast_Aware_Allocator-red)
![task](https://img.shields.io/badge/GRPO-magenta)
![organization](https://img.shields.io/badge/University_of_Bristol-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CARAT 指出 GRPO 按 rollout 条数计价会把预算喂给又长又失败的 prompt（R1-Distill-1.5B 全错组 3,490 token），改用有效对比度 C(n,k)=k(n-k)/n 按 token 做水填充分配，六个数学基准平均比 GRPO 高 5.0 到 6.1 个点并快 2.4 到 3.0 倍。**</p>

+ **DoubtMem: Operation-Level Faithfulness Rewards for Hallucination-Resistant Memory Extraction**
[![paper](https://img.shields.io/badge/Arxiv_2612.06-blue)](https://arxiv.org/abs/2612.06943)
![architecture](https://img.shields.io/badge/DoubtMem_Axis_Faithfulness_Policy-red)
![task](https://img.shields.io/badge/Reward_Modeling-magenta)
![organization](https://img.shields.io/badge/Wuhan_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DoubtMem 把记忆幻觉的监督从最终 QA 奖励前移到出错那一步：write、update、reject 三条保真轴各算 F1，组相对优势只回传给对应操作的 token，在 HaluMem 上取得抽取 F1 75.80%、QA 正确率 68.00%、幻觉率 11.83%。**</p>

+ **Minimalist Recursive Self-Improvement: Autonomous Strategy Evolution and Its Stability Limits**
[![paper](https://img.shields.io/badge/Arxiv_2612.07-blue)](https://arxiv.org/abs/2612.07676)
![architecture](https://img.shields.io/badge/MinRSI_LoRA_GRPO_Loop-red)
![task](https://img.shields.io/badge/RL_for_Reasoning-magenta)
![organization](https://img.shields.io/badge/Northeast_Normal_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/TheKingOfFPS/MinRSI)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MinRSI 去掉监督预热、蒸馏与奖励模型，只用 rank-32 LoRA 加 Dr. GRPO 和二值答案校验持续自我改进，R15 端点在 Unified Audit 达 67.78%，比四动作 ScafRSI 高 10.51 个点而原生设备时长仅占其 7.78% 到 9.47%。**</p>

