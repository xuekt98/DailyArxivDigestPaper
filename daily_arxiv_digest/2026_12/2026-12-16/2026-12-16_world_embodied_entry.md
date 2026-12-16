<!-- direction: world_model -->

+ **RoboWorld4D: A Coherent 4D World Model Toward Real-Time Scene Forecasting for Robotic Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.23-blue)](https://arxiv.org/abs/2612.23210)
![architecture](https://img.shields.io/badge/RoboWorld4D-red)
![task](https://img.shields.io/badge/World_Model-magenta)
![organization](https://img.shields.io/badge/Technical_University_of_Munich-green)
[![project](https://img.shields.io/badge/project-blue)](https://cnlintum.github.io/RoboWorld4D/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**RoboWorld4D 是 query-centric 4D 世界模型，单次前向预测任意查询点的度量级 3D 运动并用 RMC 约束刚性共动，LIBERO 96.1%、ManiSkill3 87.2%，比 DiT 基线快近 20×，以 10 Hz 引导 Franka 实机策略。**</p>

+ **Planning from Imitation: Slow Features and On-Policy Data for JEPA World Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22322)
![architecture](https://img.shields.io/badge/Planning_from_Imitation-red)
![task](https://img.shields.io/badge/JEPA-magenta)
![organization](https://img.shields.io/badge/University_of_Electronic_Science_and_Technology_of_China-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/rzh-98/planning-from-imitation)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**该工作诊断 JEPA 世界模型规划失效的两因——潜在 L2 距离饱和与预测器过度乐观，提出用模仿策略初始化、慢特征距离打分并在线自训练，PushT 官方 84.6%、跨轨迹 59.4%。**</p>

+ **From Representation Learning to Reshaping Latent Geometry in World Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.19-blue)](https://arxiv.org/abs/2612.19374)
![architecture](https://img.shields.io/badge/LatentGeometryReshaping-red)
![task](https://img.shields.io/badge/Latent_Dynamics-magenta)
![organization](https://img.shields.io/badge/Carnegie_Mellon_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**该工作指出潜在世界模型的欧氏距离与真实任务代价排序不一致，提出 metric consistency 并用任务距离或时序顺序重塑 latent 几何，TwoRoom 冻结编码器后规划成功率由 11% 升至 88–90%。**</p>

+ **Bri4Dge: Bridging Agent Reasoning with World Model Prediction through 4D Point Steering**
[![paper](https://img.shields.io/badge/Arxiv_2612.19-blue)](https://arxiv.org/abs/2612.19475)
![architecture](https://img.shields.io/badge/Bri4Dge-red)
![task](https://img.shields.io/badge/World_Action_Model-magenta)
![organization](https://img.shields.io/badge/Stanford_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://lol-png.github.io/bri4dge/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Bri4Dge 用预训练视频扩散 Transformer 联合生成视频与度量 4D 点轨迹，VLM agent 可编辑点轨迹再重生成动作，FurnitureBench 20.8%→47.5%、RoboCasa365 7.7%→27.4%。**</p>

+ **CoFa-Plan: Compact Factorized World Models for Generative Visual Planning**
[![paper](https://img.shields.io/badge/Arxiv_2612.24-blue)](https://arxiv.org/abs/2612.24422)
![architecture](https://img.shields.io/badge/CoFa_Plan-red)
![task](https://img.shields.io/badge/Planning_with_World_Model-magenta)
![organization](https://img.shields.io/badge/Shenzhen_Kaihong_Digital_Industry_Development_Co._Ltd.-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CoFa-Plan 是带物理纠错写回与预测到达状态解码的因子化世界模型规划器，约 6.6M 部署参数，四环境平均成功率 98.43%，250 个长程 Cube-double 任务 81.2%、中位延迟 53.22 ms。**</p>

+ **LRTI: Latent Real-Time Iteration for Per-Step Feedback in World-Model Planning**
[![paper](https://img.shields.io/badge/Arxiv_2612.19-blue)](https://arxiv.org/abs/2612.19749)
![architecture](https://img.shields.io/badge/LRTI-red)
![task](https://img.shields.io/badge/Planning_with_World_Model-magenta)
![organization](https://img.shields.io/badge/University_of_Pennsylvania-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**LRTI 是冻结图像世界模型的执行层：在两次搜索间用最新图像对剩余计划做一次 Gauss–Newton 校正，无需反向传播或重训；四场景五个世界模型平均任务成功率 69%→83%，自有组合 79%→91%。**</p>

+ **WorldEdit: Agents Edit the Weights, a Differentiable World Model Checks and Refines Them**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21440)
![architecture](https://img.shields.io/badge/WorldEdit-red)
![task](https://img.shields.io/badge/Model_Based_RL-magenta)
![organization](https://img.shields.io/badge/University_of_California_Berkeley-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**WorldEdit 让 LLM agent 写权重编辑程序、由可微世界模型在想象中校验假设并提供梯度；改动四足上 3 万步预算内早期达源回报 70%，G1 人形 61%、灵巧手 62%，但满预算时从头训练可追平。**</p>

+ **ReWAM: A Unified Framework for Representation-Centric Analysis of World-Action Modeling**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22746)
![architecture](https://img.shields.io/badge/ReWAM-red)
![task](https://img.shields.io/badge/World_Action_Model-magenta)
![organization](https://img.shields.io/badge/Westlake_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ReWAM 在统一架构下比较 9 种世界表征与 IDM/WM/WAM 三种范式对规划的影响，发现视觉基础模型特征更优，达 navtest 91.6 PDMS、navhard 39.3 EPDMS，高效变体 59 ms 下保持 91.6 PDMS。**</p>

+ **Just-in-Time Worlds: An Agentic World Model That Grows Where You Go**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22951)
![architecture](https://img.shields.io/badge/JiT_World-red)
![task](https://img.shields.io/badge/World_Model-magenta)
![organization](https://img.shields.io/badge/Zhejiang_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://volcverse.github.io/JiT-World)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**JiT-World 让编码 agent 按需搭建 3D 盒子世界并投影成 2D 盒子条件，驱动流式视频模型实时生成新区块与 NPC，无需 3D 标注，30 场景视觉质量 3.53 高于最强基线 3.33。**</p>

+ **Resolving Rotational Ambiguity in JEPA World Models with Anisotropic Predictors**
[![paper](https://img.shields.io/badge/Arxiv_2612.24-blue)](https://arxiv.org/abs/2612.24874)
![architecture](https://img.shields.io/badge/AP_JEPA-red)
![task](https://img.shields.io/badge/JEPA-magenta)
![organization](https://img.shields.io/badge/Independent_Researcher-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出闭式各向异性预测器 AP-JEPA 与 PairSIGReg，把 latent 坐标对齐到不同时间尺度的物理因子；六基准平均 MCC 由 .636 升至 .778，LeWM 上 Two-Room 规划成功率 85%→100%、Cube 72.7%→78.0%。**</p>

<!-- direction: embodied -->

+ **Direct Text-Driven Humanoid Control as Motion Diffusion**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22772)
![architecture](https://img.shields.io/badge/DIRECT-red)
![task](https://img.shields.io/badge/Humanoid_Control-magenta)
![organization](https://img.shields.io/badge/Khoury_College_of_Computer_Sciences_Northeastern_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://neu-3dvi.github.io/DIRECT/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DIRECT 用运动空间 diffusion 直接训练文本驱动人形控制器，把去噪 Transformer、闭环动作头与可微世界模型合为复合去噪器；单步生成 FID 156.6 优于 KIMODO+SONIC 的 205.4，算力少 1,000× 以上。**</p>

+ **From Visual Priors to Actions: Vision-First Language-Conditioned Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.24-blue)](https://arxiv.org/abs/2612.24082)
![architecture](https://img.shields.io/badge/VisionFirst_MoT-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/Sun_Yat-sen_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**该工作让 DINO-v3 与 PE-Spatial 预训练 ViT 成为策略主工作区、语言仅作任务条件，经 Mixture-of-Transformers 与层级动作读出输出动作块；LIBERO 96.95%、LIBERO-Plus 68.3%、实机 73.64%。**</p>

+ **PHASE: History-Aware Perception for Memory-Dependent Robot Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.24-blue)](https://arxiv.org/abs/2612.24579)
![architecture](https://img.shields.io/badge/PHASE-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/Fudan_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://phase-policy.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**PHASE 把记忆当作感知上下文：冻结编码器将历史写入紧凑缓存，当前帧读取历史调制策略视觉 token；仅加 0.3% 可训练参数，X-VLA 12.8%→58.2%，QwenOFT 版 RMBench 达 77.1%。**</p>

+ **PhAIL: Real-Robot Policy Benchmarking from First Principles**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16633)
![architecture](https://img.shields.io/badge/PhAIL-red)
![task](https://img.shields.io/badge/Robot_Learning-magenta)
![organization](https://img.shields.io/badge/Positronic_Robotics-green)
[![project](https://img.shields.io/badge/project-blue)](https://phail.ai)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**PhAIL 是闭环实机策略基准：用加性 log-odds 模型分离策略能力与任务/会话噪声并按信息/分钟主动排期，在 3,800 次实机试次、289 个 DROID 任务上给出带 95% 置信区间的完成率。**</p>

+ **REVEAL: Agentic In-Hand Manipulation for Visual Exploration**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16866)
![architecture](https://img.shields.io/badge/REVEAL-red)
![task](https://img.shields.io/badge/Dexterity-magenta)
![organization](https://img.shields.io/badge/HKUST_Guangzhou-green)
[![project](https://img.shields.io/badge/project-blue)](https://reveal-inhand.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**REVEAL 让 agent 自主决定把手中物体转到哪个视角、看多久并选呈现朝向，底层用遮挡鲁棒位姿估计的局部策略稳定握持；六仿真物体 70.4% 成功率、四实物 87.5%（基线 66.25%）。**</p>

+ **DexAnchor: Relation-Space Retargeting for Body-Referenced Geometry on Dexterous Humanoids**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18819)
![architecture](https://img.shields.io/badge/DexAnchor-red)
![task](https://img.shields.io/badge/Humanoid_Control-magenta)
![organization](https://img.shields.io/badge/ETH_Zürich-green)
[![project](https://img.shields.io/badge/project-blue)](https://leggedrobotics.github.io/dexanchor/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DexAnchor 用关系空间重定向把单目视频的身体与手部动作迁移到灵巧人形，保留接触对的空间关系而非独立关键点；恢复 77% 标注接触（基线 50%），共语手势 62% 对 23%，覆盖 5,348 个手语词。**</p>

+ **Nav2Manip: Bridging Long-Horizon Navigation and Physical Manipulation with a Unified Model**
[![paper](https://img.shields.io/badge/Arxiv_2612.20-blue)](https://arxiv.org/abs/2612.20732)
![architecture](https://img.shields.io/badge/Nav2Manip-red)
![task](https://img.shields.io/badge/Mobile_Manipulation-magenta)
![organization](https://img.shields.io/badge/Peking_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Nav2Manip 是首个统一视觉-语言导航与操作模型，用非对称时序记忆与相关性感知噪声强制做 flow matching 全身动作，仅仿真训练即在 40 场景基准上比基线高 18.8 个百分点，实机零样本 58%。**</p>

+ **I-WAM: Data-Efficient In-Context Learning from Human Videos with Supervised Interaction Tokens**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21000)
![architecture](https://img.shields.io/badge/I_WAM-red)
![task](https://img.shields.io/badge/Imitation_Learning-magenta)
![organization](https://img.shields.io/badge/University_of_Macau-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**I-WAM 把人类示范解析为交互区域/状态/关系三组显式监督 token 并条件化冻结视频世界动作模型，主训练仅约 4.4K 配对视频，RoboTwin 2.0 未见任务 51.7%、实机 10 任务 57.4%。**</p>

+ **Super Visual Mimic: Learning Perceptive Humanoid Control in Hours**
[![paper](https://img.shields.io/badge/Arxiv_2612.23-blue)](https://arxiv.org/abs/2612.23596)
![architecture](https://img.shields.io/badge/Super_Visual_Mimic-red)
![task](https://img.shields.io/badge/Humanoid_Control-magenta)
![organization](https://img.shields.io/badge/Yale_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://supervisualmimic.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Super Visual Mimic 用地形感知可微世界模型单阶段联合训练特权动作跟踪器与视觉人形策略；parkour 上不到 2 GPU-hours 超过训练 41 GPU-hours 的 PHP，单卡 7 小时得 185 项基准 166.7 分。**</p>

+ **Learning What Not to See: Saliency-Guided Counterfactual Recomposition for Robust Vision-Language-Action Policies**
[![paper](https://img.shields.io/badge/Arxiv_2612.24-blue)](https://arxiv.org/abs/2612.24176)
![architecture](https://img.shields.io/badge/SGCR-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/China_Mobile_Hangzhou_Information_Technology_Co._Ltd.-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SGCR 用动作损失对视觉输入的梯度定位低归因区域，从其他训练场景重采样内容并扰动光照、要求动作不变，为 VLA 注入不变性；RoboTwin 2.0 随机场景成功率 40.0%→61.5%。**</p>

+ **PokeBot: Physics-Ready Digital Twins from a Phone and a Poke**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25144)
![architecture](https://img.shields.io/badge/PokeBot-red)
![task](https://img.shields.io/badge/Physics_Simulator-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![project](https://img.shields.io/badge/project-blue)](https://poke-it-bot.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**PokeBot 用 20 美元力探针加手机 LiDAR 深度从人类推挤片段做系统辨识，产出含摩擦与质量的数字孪生；404 次留出 poke 上预测误差比 VLM 猜测物理低 58–72%，完成 129 次实机迁移。**</p>

