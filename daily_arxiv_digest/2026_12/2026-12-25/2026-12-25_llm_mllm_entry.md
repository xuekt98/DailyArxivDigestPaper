<!-- direction: llm_mllm -->

+ **M$^3$MoE: Multi-Level Routing Capacity Allocation for Extremely Sparse Multimodal MoE Inference**
[![paper](https://img.shields.io/badge/Arxiv_2612.33-blue)](https://arxiv.org/abs/2612.33424)
![architecture](https://img.shields.io/badge/M3MoE_Multi_Level_Routing-red)
![task](https://img.shields.io/badge/MoE-magenta)
![organization](https://img.shields.io/badge/National_Key_Laboratory_of_Parallel_and_Distributed_Computing_College_of_Computer_Science_and_Technology_National_University_of_Defense_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**M3MoE 面向 MoE 多模态大模型推理，先按层敏感度分配路由容量、再按视觉 token 路由权重重分配专家预算，在 8 个视觉语言基准上跳过超 91% 视觉 token 专家激活仍提升最高 5.57%。**</p>

+ **FisherQuant: Trajectory-Sensitive Low-Bit Quantization for Reasoning Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.33-blue)](https://arxiv.org/abs/2612.33476)
![architecture](https://img.shields.io/badge/FisherQuant_Trajectory_Sensitive_Quantization-red)
![task](https://img.shields.io/badge/Quantization-magenta)
![organization](https://img.shields.io/badge/Huawei_Technologies_Co._Ltd.-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**FisherQuant 是面向推理模型的离线免旋转低比特量化框架，按轨迹 Fisher 敏感度对齐量化网格，在 Qwen3-8B 上较 MSE 搜索将 AIME 提升 28.1 个百分点并缩短回复约 18%。**</p>

+ **DiffuMamba-H-8B: Efficient Diffusion Language Modeling with a Hybrid State-Space Backbone**
[![paper](https://img.shields.io/badge/Arxiv_2612.36-blue)](https://arxiv.org/abs/2612.36106)
![architecture](https://img.shields.io/badge/DiffuMamba_Hybrid_Block_Diffusion-red)
![task](https://img.shields.io/badge/State_Space_Model-magenta)
![organization](https://img.shields.io/badge/Mila-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DiffuMamba-H-8B 是从零训练的混合块扩散语言模型，交错 26 层双向 Mamba-2 与 6 层 GQA 实现精确缓存，GSM8K 上比 LLaDA-8B 快 4.8 倍且更准。**</p>

+ **Polyphase Looped Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.39-blue)](https://arxiv.org/abs/2612.39608)
![architecture](https://img.shields.io/badge/Polyphase_Looped_Language_Model-red)
![task](https://img.shields.io/badge/LLM_Architecture-magenta)
![organization](https://img.shields.io/badge/Georgia_Institute_of_Technology-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/ndrsn0208/Polyphase-Looped-Language-Models)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Polyphase 循环语言模型用正弦相位嵌入在隐状态邻域并行计算 K 个状态并平均预测分布，140M 到 1.3B 参数上验证损失与 LAMBADA、CORE 均优于 Parcae。**</p>

+ **HyLin: Modality-Aware Hybrid Attention for Efficient Long-Context Vision-Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.41-blue)](https://arxiv.org/abs/2612.41283)
![architecture](https://img.shields.io/badge/HyLin_Modality_Aware_Attention-red)
![task](https://img.shields.io/badge/Long_Context-magenta)
![organization](https://img.shields.io/badge/Institute_of_Automation_Chinese_Academy_of_Sciences-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**HyLin 为长上下文 VLM 设计模态路由混合线性注意力，视觉走线性流、文本保留精确 softmax 并仅留 25% 全注意力层，64K 下预填充加速 2.1 倍、解码 3.6 倍。**</p>

+ **AwSAM: One-Shot Vocabulary-Free Segmentation of Anything with SAM-3**
[![paper](https://img.shields.io/badge/Arxiv_2612.33-blue)](https://arxiv.org/abs/2612.33114)
![architecture](https://img.shields.io/badge/AwSAM_Concept_Token_Fitting-red)
![task](https://img.shields.io/badge/Visual_Grounding-magenta)
![organization](https://img.shields.io/badge/Department_of_Civil_and_Environmental_Engineering_University_of_Houston-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**AwSAM 利用冻结 SAM-3 共享提示空间做测试时概念 token 拟合，实现单样本无词表少样本分割，在 12 个基准上比最强先前方法高 11.3 mIoU。**</p>

+ **BlackHoleMerge: Content-Adaptive Visual Token Compression from Within Document Parsing VLMs**
[![paper](https://img.shields.io/badge/Arxiv_2612.33-blue)](https://arxiv.org/abs/2612.33950)
![architecture](https://img.shields.io/badge/BlackHoleMerge_Content_Adaptive_Merge-red)
![task](https://img.shields.io/badge/Document_Understanding-magenta)
![organization](https://img.shields.io/badge/Baidu_Inc.-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**BlackHoleMerge 以文档 VLM 自身 ViT Key 的 L2 范数作密度信号，在编码器内自适应合并视觉 token，在 OmniDocBench v1.6 上近 70% 压缩且解析精度近无损。**</p>

+ **HI-OPD: Hindsight-Informed On-Policy Distillation for Long-Horizon LLM Agent**
[![paper](https://img.shields.io/badge/Arxiv_2612.37-blue)](https://arxiv.org/abs/2612.37194)
![architecture](https://img.shields.io/badge/HI_OPD_Hindsight_Distillation-red)
![task](https://img.shields.io/badge/Distillation-magenta)
![organization](https://img.shields.io/badge/Shandong_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**HI-OPD 将标准在策略蒸馏与教师基于完整轨迹的回合级事后信度结合并用动态模仿权重平衡，把 Qwen3-30B 蒸馏到 4B 后在三个长程 agent 基准上超过教师。**</p>

+ **Two-pass Trajectory Calibration for Post-training Quantization**
[![paper](https://img.shields.io/badge/Arxiv_2612.37-blue)](https://arxiv.org/abs/2612.37417)
![architecture](https://img.shields.io/badge/Two_Pass_Trajectory_Calibration-red)
![task](https://img.shields.io/badge/Quantization-magenta)
![organization](https://img.shields.io/badge/University_of_Oslo_Integreat_-_Norwegian_Centre_for_Knowledge-driven_Machine_Learning_TRUST_-_The_Norwegian_Centre_for_Trustworthy_AI-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/JosepPeiro/2PTC)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**2PTC 先跑一遍 GPTQ/LDLQ 记录实际被舍入的轨迹并在其上重拟合码本，2-bit 下 36/36 组运行困惑度下降，GPTQ 平均降 15.5%，推理与存储零额外开销。**</p>

+ **BatonKV: Full-FOV Visual KV Group Selection for Unseen Multi-Turn Queries in Vision-Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.39-blue)](https://arxiv.org/abs/2612.39449)
![architecture](https://img.shields.io/badge/BatonKV_Visual_KV_Group_Selection-red)
![task](https://img.shields.io/badge/KV_Cache-magenta)
![organization](https://img.shields.io/badge/Embodied_Intelligence_Robotics_Institute_Beihang_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**BatonKV 在 GQA 组维度离线分配视觉 KV，25% 组下多轮未见查询得 83.75 逼近全 KV 的 83.78，且在线零选择开销、文本 KV 完整保留。**</p>

+ **Agent-Venus: Advancing the Capability-Safety Frontier in Efficient Agentic Intelligence**
[![paper](https://img.shields.io/badge/Arxiv_2612.39-blue)](https://arxiv.org/abs/2612.39625)
![architecture](https://img.shields.io/badge/Agent_Venus_Tri_Engine_MoE-red)
![task](https://img.shields.io/badge/Agent-magenta)
![organization](https://img.shields.io/badge/Venus_Team_Ant_Group-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/inclusionAI/Agent-Venus)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Agent-Venus 推出 125B/6B 与 35B/3B 激活的内在安全 MoE 智能体，20 个能力基准中 18 个最佳、生成 token 最多降 61.7%，并在 10 项行为安全聚合上领先。**</p>

+ **CCV: Compositional Consensus Verification for Multimodal Geometry Reasoning**
[![paper](https://img.shields.io/badge/Arxiv_2612.40-blue)](https://arxiv.org/abs/2612.40941)
![architecture](https://img.shields.io/badge/CCV_Compositional_Consensus_Verification-red)
![task](https://img.shields.io/badge/Verifier-magenta)
![organization](https://img.shields.io/badge/State_Key_Laboratory_of_Human-Machine_Hybrid_Augmented_Intelligence_and_Institute_of_Artificial_Intelligence_and_Robotics_Xian_Jiaotong_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/closss/neurips2026-paper)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CCV 让几何多模态推理候选同时给出答案与可执行符号 DSL，以跨通道一致性门控共识，在四个几何评测集上达到 81.0% 准确率，比多数投票高 10.4 个百分点。**</p>

+ **Task Identity Lives in a Subspace: Parameter-Free Routing and Geometry-Managed Expert Allocation for Continual Learning of Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.34-blue)](https://arxiv.org/abs/2612.34486)
![architecture](https://img.shields.io/badge/GEOROUTE_Subspace_Router-red)
![task](https://img.shields.io/badge/Test_Time_Adaptation-magenta)
![organization](https://img.shields.io/badge/King_Abdullah_University_of_Science_and_Technology_KAUST-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**GEOROUTE 利用冻结模型隐状态中任务专属低秩子空间做无训练专家路由，15 任务基准上 98.3% 选对专家、82.3% 平均准确率且遗忘仅 0.2 点。**</p>

+ **Equilibrium of Thoughts: Reasoning as Iterative Stabilization Under Adversarial Probing**
[![paper](https://img.shields.io/badge/Arxiv_2612.35-blue)](https://arxiv.org/abs/2612.35826)
![architecture](https://img.shields.io/badge/Equilibrium_Of_Thoughts-red)
![task](https://img.shields.io/badge/Reasoning-magenta)
![organization](https://img.shields.io/badge/Independent_Researcher-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**EoT 把推理重构为生成—对抗批评—修订的迭代稳定过程，跨模型批评者为 32B 模型在 AIME 挽回 20 分，与 ToT 组合在 AIME-2024 达 93.3 分。**</p>

