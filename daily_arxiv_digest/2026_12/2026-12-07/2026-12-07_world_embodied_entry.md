<!-- direction: world_model -->

+ **Beyond Single Goal Images: Learning Goal Metrics for LeWorldModel Planning**
[![paper](https://img.shields.io/badge/Arxiv_2612.01-blue)](https://arxiv.org/abs/2612.01869)
![architecture](https://img.shields.io/badge/Goal_Projector_Adapter-red)
![task](https://img.shields.io/badge/Planning_with_World_Model-magenta)
![organization](https://img.shields.io/badge/Department_of_Computer_Science_Technical_University_of_Dortmund-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把单张目标图换成可学习的「目标集度量」：冻结 LeWorldModel 的编码器与动作条件潜动力学，只训练一个 goal projector，用投影潜向量与目标均值的距离充当 MPC 代价，三个环境平均成功率达 90.8%、100.0% 与 52.3%。**</p>

+ **EventWorld: Forecasting Future Geometry from Events Alone**
[![paper](https://img.shields.io/badge/Arxiv_2612.03-blue)](https://arxiv.org/abs/2612.03691)
![architecture](https://img.shields.io/badge/Event_Structure_Motion_Fusion-red)
![task](https://img.shields.io/badge/World_Model-magenta)
![organization](https://img.shields.io/badge/Wuhan_University_of_Technology-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/yan391/EventWorld)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**只用事件相机流预测未来几何：用两个冻结编码器分别抽取结构与运动特征，再让结构引导运动的使用，单次前向即可输出任意时域的深度与点云，平均深度误差比最好的 RGB 方法低 19.1%，低光照无微调场景仍低 50.4%。**</p>

+ **Crashtral: A Foundation Model for Full-Vehicle Crash Simulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.04-blue)](https://arxiv.org/abs/2612.04257)
![architecture](https://img.shields.io/badge/Armadillo_Geodesic_Patch_Transformer-red)
![task](https://img.shields.io/badge/Neural_Simulator-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![project](https://img.shields.io/badge/project-blue)](https://mistral.ai/news/mistral-crash-dynamics)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**首个整车正面碰撞仿真的基础模型：用测地补丁多尺度 Transformer 建模整车有限元网格，在 55k 次仿真（40k 用于预训练、约 1.5PB 数据）上预训练，网格比预训练细 10 倍时微调即可达到 3% 相对误差。**</p>

+ **SpecWAM: Unlocking Real-Time World Action Models in One GPU-Hour with Draft-and-Correct Decoding**
[![paper](https://img.shields.io/badge/Arxiv_2612.05-blue)](https://arxiv.org/abs/2612.05210)
![architecture](https://img.shields.io/badge/Cache_Aware_Draft_Correct-red)
![task](https://img.shields.io/badge/World_Action_Model-magenta)
![organization](https://img.shields.io/badge/Zhejiang_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**给世界动作模型做实时解码：让缓存感知的草稿学生一次出完整动作块，再把草稿加噪到低/高两级后合成一次 teacher 调用，低噪副本修正已接受草稿、高噪副本重画被拒草稿，只训 3.3M LoRA 参数、不到 1 GPU 小时。**</p>

+ **Taming First-Order Gradients in Differentiable World Models for Agile Humanoid Control**
[![paper](https://img.shields.io/badge/Arxiv_2612.05-blue)](https://arxiv.org/abs/2612.05318)
![architecture](https://img.shields.io/badge/Gradient_Fidelity_WM_BPTT-red)
![task](https://img.shields.io/badge/Model_Based_RL-magenta)
![organization](https://img.shields.io/badge/Humanoid_Robotics_Shanghai_Co._Ltd.-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**给可微世界模型控制修一阶梯度：长程 BPTT 加中位数截断与余弦退火、存活与跟踪分离的 Sobolev critic、误差感知优先采样三件事一起上，在 29 自由度 G1 上以 2.7 倍与 3.1 倍更少 GPU 小时达到 SuperMimic 的收敛精度。**</p>

+ **WBench-Long: Benchmarking Interactive World Models from Minute to Hour**
[![paper](https://img.shields.io/badge/Arxiv_2612.05-blue)](https://arxiv.org/abs/2612.05396)
![architecture](https://img.shields.io/badge/WBench_Long_Protocol-red)
![task](https://img.shields.io/badge/Video_as_World_Model-magenta)
![organization](https://img.shields.io/badge/Fudan_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://meituan-longcat.github.io/WBench/long/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**首个把交互式世界模型从 1 分钟测到 1 小时的基准：120 个环境、840 段第一人称导航会话配等时长逆向动作脚本与门控回访校验，17 个开源权重模型暴露出三类短会话评测看不到的失效。**</p>

+ **Ithaca: Geometry-Aware 3D Memory for Revisiting Generated Worlds**
[![paper](https://img.shields.io/badge/Arxiv_2612.06-blue)](https://arxiv.org/abs/2612.06631)
![architecture](https://img.shields.io/badge/Geometry_Aware_3D_Memory-red)
![task](https://img.shields.io/badge/Video_as_World_Model-magenta)
![organization](https://img.shields.io/badge/University_of_Arizona-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**让视频世界模型把自己的生成结果写进持久 3D 记忆：冻结的几何基础模型抬升出带 RGB 与特征的点云，生成的关键帧按指令位姿写进尚未覆盖的区域，重访时是复现而非重新想象。**</p>

+ **Efficient Latent Planning with Pretrained Encoders**
[![paper](https://img.shields.io/badge/Arxiv_2612.06-blue)](https://arxiv.org/abs/2612.06637)
![architecture](https://img.shields.io/badge/Frozen_Eyes_Adapter-red)
![task](https://img.shields.io/badge/Latent_Dynamics-magenta)
![organization](https://img.shields.io/badge/University_of_California_Berkeley-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把冻结视觉特征压成单个 192 维状态做快速潜规划：DINOv2 ViT-S 在 Push-T 达 90.0% 成功率、规划耗时 0.63 秒（比 DINO-WM 快约 209 倍），下游训练只要 1.8 小时。**</p>

+ **World Model Predictive Safety Filtering**
[![paper](https://img.shields.io/badge/Arxiv_2612.06-blue)](https://arxiv.org/abs/2612.06735)
![architecture](https://img.shields.io/badge/Rollout_Based_Safety_Monitor-red)
![task](https://img.shields.io/badge/Planning_with_World_Model-magenta)
![organization](https://img.shields.io/badge/Department_of_Electrical_and_Computer_Engineering_Princeton_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用世界模型的想象当模型预测安全滤波器的运行时仿真器：每次决策先想象候选动作加若干回退行为再决定是否干预，仿真里碰撞减少约 56%、任务成功率提高 80% 以上，真机上失败率减半。**</p>

+ **ExAbs-JEPA: Learning Execution-Aware Abstractions for Hierarchical World Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.07-blue)](https://arxiv.org/abs/2612.07358)
![architecture](https://img.shields.io/badge/Execution_Aware_Abstraction-red)
![task](https://img.shields.io/badge/Planning_with_World_Model-magenta)
![organization](https://img.shields.io/badge/Guangdong_Laboratory_of_Artificial_Intelligence_and_Digital_Economy_SZ-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**让分层世界模型的抽象学会「执行者够得到」：用可达性模型挑选段边界与候选路点，用 PETAL 把冻结规划器的决策蒸馏成源点相对的效应表示，困难 Maze 成功率从 77.5% 升到 90.0%。**</p>

+ **PokéWorld: Training Video World Models for an Hours-Long Role-Playing Game**
[![paper](https://img.shields.io/badge/Arxiv_2612.07-blue)](https://arxiv.org/abs/2612.07628)
![architecture](https://img.shields.io/badge/Stateful_Paired_Rollout_Training-red)
![task](https://img.shields.io/badge/Video_as_World_Model-magenta)
![organization](https://img.shields.io/badge/Seoul_National_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://sisyphm.com/pokeworld-page/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**让视频世界模型记住几小时前的游戏状态：短片段预训练、贯穿整局的有状态训练、成对 rollout 训练三阶段配方，把伙伴回忆从 31% 提到 91%、历史分数从 1% 提到 86%。**</p>

+ **Beyond Pixels: Grounding Video World Models with State-Centric Information**
[![paper](https://img.shields.io/badge/Arxiv_2612.07-blue)](https://arxiv.org/abs/2612.07837)
![architecture](https://img.shields.io/badge/Dual_Stream_State_Centric_WM-red)
![task](https://img.shields.io/badge/World_Model-magenta)
![organization](https://img.shields.io/badge/Kyutai-green)
[![project](https://img.shields.io/badge/project-blue)](http://kyutai.org/beyondpixels)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**给视频世界模型接上显式状态：对状态流与帧流分别加噪的双流模型只需 10% 的配对片段就能训练，与全配对模型的 gFID 差距在 0.4 以内，还能顺带给出世界状态的不确定性度量。**</p>

<!-- direction: embodied_ai -->

+ **S$^2$Mem: From Sparse Cues to Decision-Relevant Memory in Vision-Language-Action Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.06-blue)](https://arxiv.org/abs/2612.06133)
![architecture](https://img.shields.io/badge/Multi_Scale_Event_Memory-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/School_of_Artificial_Intelligence_Jilin_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://jiahangbai.github.io/S2Mem/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**给视觉-语言-动作模型加一层可用的记忆：多尺度事件记忆保留关键帧、LoRA 约束的表征保持适配避免历史被擦除、掩码历史事件重建补上稀疏监督，RoboTwin-MeM 成功率 96.3%、真机七个场景均值 80.9%。**</p>

+ **$Ψ_{0.1}$: A Steerable Humanoid VLA Model for Long-Horizon Loco-Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.06-blue)](https://arxiv.org/abs/2612.06431)
![architecture](https://img.shields.io/badge/Future_Image_Conditioned_VLA-red)
![task](https://img.shields.io/badge/Humanoid_Control-magenta)
![organization](https://img.shields.io/badge/USC_Physical_Superintelligence_Lab-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用人形 VLA 做可操纵的长程移动操作：先把指令与当前观测变成一张未来图像，再让 VLA 以这张图为条件输出动作，由 SONIC 全身控制器实时执行，支持约 5 分钟的自主连续作业。**</p>

+ **DrillMem: Progressive Retrieval over Hierarchical Memory for Long-Horizon Robotic Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.06-blue)](https://arxiv.org/abs/2612.06747)
![architecture](https://img.shields.io/badge/Hierarchical_Memory_Driller-red)
![task](https://img.shields.io/badge/Long_Horizon_Task-magenta)
![organization](https://img.shields.io/badge/The_Hong_Kong_University_of_Science_and_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**按需下钻的长程操作记忆：把交互历史存成事件摘要、物体动作记录加关键帧、完整事件视频三级，工作记忆跟踪尚未解决的信息需求，逐级检索到足够证据后只调一次 VLM 规划器。**</p>

+ **GRACE-VLA: Geometry-Guided Rapid and Adaptive Contact-Aware Execution for Flow-Matching Vision-Language-Action Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.06-blue)](https://arxiv.org/abs/2612.06802)
![architecture](https://img.shields.io/badge/Geometry_Guided_Adaptive_Execution-red)
![task](https://img.shields.io/badge/Policy_Diffusion-magenta)
![organization](https://img.shields.io/badge/Xiamen_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**给流匹配视觉-语言-动作模型加几何引导：一个只用观测、20 步前向运动学学出的 3D 锚点零初始化注入，同时管住接触精度与少步去噪，再用 CPU 上的路由 MLP 按接触情况动态调执行 horizon。**</p>

+ **Genie Master-Harness: An Embodied Continual Harness for Persistent Multi-Robot Work**
[![paper](https://img.shields.io/badge/Arxiv_2612.06-blue)](https://arxiv.org/abs/2612.06958)
![architecture](https://img.shields.io/badge/Embodied_Execution_Protocol-red)
![task](https://img.shields.io/badge/Embodied_Agent-magenta)
![organization](https://img.shields.io/badge/AGIBOT_Innovation_Shanghai_Technology_Co._Ltd.-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**面向持久多机器人作业的具身持续框架：用「具身执行协议」把能力调用、策略引导、物理反馈与任务连续性做成双向契约，六个真实任务宏平均成功率 78.67%，对照 VLM 双系统基线只有 38.83%。**</p>

+ **AutoStageRL: From Human Video to Long-Horizon Loco-Manipulation Across Embodiments**
[![paper](https://img.shields.io/badge/Arxiv_2612.06-blue)](https://arxiv.org/abs/2612.06980)
![architecture](https://img.shields.io/badge/VLM_Supervised_Stage_Rewards-red)
![task](https://img.shields.io/badge/Robot_Learning-magenta)
![organization](https://img.shields.io/badge/Department_of_Mechanical_and_Automation_Engineering_The_Chinese_University_of_Hong_Kong-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**从一条人类视频造出跨本体的长程策略：视觉语言模型把任务拆成阶段并写阶段奖励，再用奖励可行性检查与技能连续性约束处理掉 95% 无学习信号的奖励，三种本体九个组合成功率 68.1%–98.6%。**</p>

+ **Robot morphology bridges task intent and robot-native action for embodied intelligence**
[![paper](https://img.shields.io/badge/Arxiv_2612.07-blue)](https://arxiv.org/abs/2612.07456)
![architecture](https://img.shields.io/badge/Typed_Morphology_Graph-red)
![task](https://img.shields.io/badge/Robot_Foundation_Pretraining-magenta)
![organization](https://img.shields.io/badge/School_of_Artificial_Intelligence_Central_South_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**让机器人形态成为可迁移的表示：把标准机器人描述解析成带类型约束的运动学图，配套 110,602 个可追溯构型的大规模数据集预训练，零样本跨本体迁移成功率从 8.1% 提到 44.8%。**</p>

+ **A Simple World Action Model**
[![paper](https://img.shields.io/badge/Arxiv_2612.07-blue)](https://arxiv.org/abs/2612.07966)
![architecture](https://img.shields.io/badge/Feature_To_Action_Regression-red)
![task](https://img.shields.io/badge/Imitation_Learning-magenta)
![organization](https://img.shields.io/badge/UCSD-green)
[![project](https://img.shields.io/badge/project-blue)](https://haodong2000.github.io/FAR/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**一个刻意做简单的世界动作模型：冻结预训练视觉骨干，只用一个 L1 损失直接回归动作块，不做未来想象也不迭代去噪，LIBERO 成功率 98.50%、H100 中位延迟 5.70 毫秒，真机传送带 6.0 cm/s 下成功 60%。**</p>

