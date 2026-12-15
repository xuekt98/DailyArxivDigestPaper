<!-- direction: world_model -->

+ **EgoExoWM: Agent-Environment Factorization for World Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.13-blue)](https://arxiv.org/abs/2612.13857)
![architecture](https://img.shields.io/badge/EgoExoWM-red)
![task](https://img.shields.io/badge/World_Model-magenta)
![organization](https://img.shields.io/badge/Advanced_Machine_Intelligence_Labs-green)
[![project](https://img.shields.io/badge/project-blue)](https://raktimgg.github.io/egoexowm-website/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 EgoExoWM，把世界模型拆成解析的智能体（ego）模型与学习的环境交互模型，在 OGBench 上以约三分之一参数量超越基线 13 个百分点，并对控制器增益与频率变化更鲁棒。**</p>

+ **Imagine Beyond, Plan the Next: Future-Context Planning with Latent World Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18243)
![architecture](https://img.shields.io/badge/Future_Context_Planning-red)
![task](https://img.shields.io/badge/Planning_with_World_Model-magenta)
![organization](https://img.shields.io/badge/Beijing_University_of_Posts_and_Telecommunications-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 Future Context Planning：先由未来上下文生成器预测稀疏远期状态，再以其为固定条件求解近端可执行子目标，在冻结隐世界模型上把 Scene2 成功率从 48.67% 提升到 70.67%，FourRoom 长程导航达 100%。**</p>

+ **Don't Shoot from One End: A Preplay Planner for Frozen JEPA World Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21260)
![architecture](https://img.shields.io/badge/Preplay-red)
![task](https://img.shields.io/badge/Planning_with_World_Model-magenta)
![organization](https://img.shields.io/badge/University_of_Southern_California-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/Zihan-Zoe/PreplayWM)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 Preplay 规划器，以「逆动力学提议动作 + 冻结世界模型验证」的可执行性检验把训练轨迹拼成转移图，无需反传；长绕路成功率从 8.0% 升至 85.0%，世界模型调用少约 1,400 倍。**</p>

+ **ExFlow: Learning Executable Control Plans through Rollout-Grounded Training across Diverse World Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16079)
![architecture](https://img.shields.io/badge/ExFlow-red)
![task](https://img.shields.io/badge/Planning_with_World_Model-magenta)
![organization](https://img.shields.io/badge/Zhejiang_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 ExFlow 两阶段框架：先用动作重建与递归多步 rollout 学出紧凑可执行计划接口，再用完整候选 rollout 训练目标条件 Flow 提议，在五个 LeWM 任务上达 98.37% 平均成功率，推理提速 61.8–84.0 倍。**</p>

+ **Forward Proposals, Backward Anchors: Bidirectional Planning in Hierarchical World Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.19-blue)](https://arxiv.org/abs/2612.19224)
![architecture](https://img.shields.io/badge/FoBA-red)
![task](https://img.shields.io/badge/Planning_with_World_Model-magenta)
![organization](https://img.shields.io/badge/Tsientang_Institute_for_Advanced_Study-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 FoBA，在冻结分层 JEPA 模型上把前向提议与目标条件后向锚点拼接，并用可达性头排序；不微调世界模型即在七项任务全面超越官方规划器，成功率最高提升 47 个百分点且 FLOPs 不增。**</p>

+ **FAWN: Future-Aligned World-Model Navigation**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14854)
![architecture](https://img.shields.io/badge/FAWN-red)
![task](https://img.shields.io/badge/Latent_Dynamics-magenta)
![organization](https://img.shields.io/badge/Sapienza_University_of_Rome-green)
[![project](https://img.shields.io/badge/project-blue)](https://rvp-group.github.io/fawn)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 FAWN，用目标条件自回归隐世界模型预测未来视觉状态并直接解码为导航路点，无需动作输入或 RGB 重建；在 Habitat MP3D 零样本闭环中成功率高出 RAE-NWM 约 11/30 个百分点且快约 8,300 倍。**</p>

+ **Deletion Tuning for JEPA World Models: Subtractive Adaptation for Robot Control**
[![paper](https://img.shields.io/badge/Arxiv_2612.20-blue)](https://arxiv.org/abs/2612.20225)
![architecture](https://img.shields.io/badge/Deletion_Tuning-red)
![task](https://img.shields.io/badge/JEPA-magenta)
![organization](https://img.shields.io/badge/Department_of_Applied_Mathematics_University_of_Waterloo-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 Deletion Tuning，只学 MLP 上投影的二值掩码而不改 RoboJEPA 预训练权重；4B 上删除不到 1% 权重即达全量微调改进的 96.7%–98.5%，推理掩码仅 29.1–41.2 MiB 且几乎不遗忘源域。**</p>

<!-- direction: embodied -->

+ **NablaEngine: Efficient Differentiable Simulation with Exact Gradients of Convex Soft-Contact Dynamics for Robotics**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14423)
![architecture](https://img.shields.io/badge/NablaEngine-red)
![task](https://img.shields.io/badge/Physics_Simulator-magenta)
![organization](https://img.shields.io/badge/University_of_California_Davis-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 NablaEngine，面向 MuJoCo 凸软接触动力学的 GPU 可微物理引擎，以隐式微分与伴随 kernel 给出精确梯度；人形基准前向约快 5 倍、反向少于一次前向，可支撑摩擦接触规划、策略训练与系统辨识。**</p>

+ **Lend Me Your Hands: Exploring Egocentric-Only Pretraining of World Action Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.15-blue)](https://arxiv.org/abs/2612.15069)
![architecture](https://img.shields.io/badge/Egocentric_WAM_Pretraining-red)
![task](https://img.shields.io/badge/Robot_Foundation_Pretraining-magenta)
![organization](https://img.shields.io/badge/Shanghai_Artificial_Intelligence_Laboratory-green)
[![project](https://img.shields.io/badge/project-blue)](https://kevin2000a.github.io/lend_me_your_hands/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**系统研究第一人称人类视频用于世界行动模型预训练的设计选择，并在 17.5k 小时数据上验证：完全不用机器人数据即可拿到机器人预训练（8.3k 小时）增益的约 90%，在 LIBERO-Plus 与 RoboTwin 上均成立。**</p>

+ **Emelia: An Exploration-Mastery-Distillation Loop for Generalizable Humanoid Locomanipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16207)
![architecture](https://img.shields.io/badge/Emelia-red)
![task](https://img.shields.io/badge/Humanoid_Control-magenta)
![organization](https://img.shields.io/badge/Zhejiang_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://nangongyeee.github.io/Emelia/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 Emelia，一个「探索-掌握-蒸馏」自提升闭环：稀疏目标执行通过结果与过程检查后加入参考动作库，再用 DAgger 把掌握反馈蒸馏回探索者；三轮把覆盖率从 32% 提到 100%，Unitree G1 上 122/128 次成功。**</p>

+ **DexReach: GPU-Accelerated, Task-Driven Whole-Body Grasp and Contact-Aware Motion Generation with Online Safety Filtering**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17331)
![architecture](https://img.shields.io/badge/DexReach-red)
![task](https://img.shields.io/badge/Dexterity-magenta)
![organization](https://img.shields.io/badge/University_of_Maryland-green)
[![project](https://img.shields.io/badge/project-blue)](https://clintonenwerem.com/dexreach)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 DexReach，GPU 加速的任务驱动全身抓取、接触感知运动生成与在线安全过滤框架，统一批量 SDF、IK、内点 LP 旋量认证与带状 Gauss-Newton 联合优化；177 物体四本体上转移完成数高出解耦基线 24%–182%。**</p>

+ **Gesture-in-the-Loop: Continuous and Compositional Human-Robot Interaction with Vision-Language-Action Policies**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17870)
![architecture](https://img.shields.io/badge/Gesture_In_the_Loop-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/China_Mobile_Hangzhou_Information_Technology_Co._Ltd.-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 Gesture-in-the-Loop，用自然人手势为 VLA 策略提供持续在线引导，仅靠原子演示微调即泛化到未见交互组合；建立 GiL-Bench（2,608 个真机评估单元），中途切换成功率 81.3%–95.3%。**</p>

+ **Ego-MINT: Learning Generalist Manipulation Policies from Ego-Centric Human and Robot Data**
[![paper](https://img.shields.io/badge/Arxiv_2612.19-blue)](https://arxiv.org/abs/2612.19892)
![architecture](https://img.shields.io/badge/Ego_MINT-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/Shanghai_Jiao_Tong_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://renming-huang.github.io/EgoMINT/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 Ego-MINT，在 11,128 小时机器人、仿真与人类第一人称数据上训练通用 VLA：把人类手映射为虚拟夹爪、用粗细粒度共享行为词表做 next-scale 自回归预测，并以流匹配专家接地到连续动作。**</p>

+ **Beyond Force History: Coupled Force-Displacement Encoding and Active Probing for Contact-Rich VLAs**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21396)
![architecture](https://img.shields.io/badge/Coupled_Force_Displacement-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/fanxuyu02/CoFD)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出耦合力-位移编码的接触丰富 VLA 策略：从接触开始联合编码腕部力/力矩与末端位移，并在被动观测歧义时触发一次短探测存入记忆；擦拭达标时间占比提升超 41 个百分点，卡死按钮安全退出 73.3%。**</p>

+ **Don't Retrain, Re-Frame: Kinematic Re-Anchoring as a Geometric Interface for Spatial Generalization of Frozen VLAs**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22954)
![architecture](https://img.shields.io/badge/Kinematic_Re_Anchoring-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/Université_Paris-Saclay_CentraleSupélec-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出运动学重锚定这一免训练、模型无关的几何接口：System 2 每回合给出物体与目标相对演示位置的偏移，包装器把冻结 VLA 的状态与图像映回训练帧；LIBERO-PRO 位置偏移下 π0.5 从 335/750 升至 713/750。**</p>

+ **Dynamism of a Trajectory: Encoding Coarse Intent into the Source of Flow-Matching Policies**
[![paper](https://img.shields.io/badge/Arxiv_2612.13-blue)](https://arxiv.org/abs/2612.13884)
![architecture](https://img.shields.io/badge/Command_Source_Flow-red)
![task](https://img.shields.io/badge/Policy_Diffusion-magenta)
![organization](https://img.shields.io/badge/University_of_Illinois_Urbana-Champaign-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把动作块的粗运动写进流匹配策略的源噪声（固定正交基上的 command），让流模型只学残差细运动；四旋翼过门在视觉偏移下成功率从 45%→73%（π0）与 58%→92%（π0.5），并可执行轨道、8 字等分布外机动。**</p>

+ **Dataset as Policy: Generalizing Dexterity through Agentic Composition**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14378)
![architecture](https://img.shields.io/badge/Dataset_as_Policy-red)
![task](https://img.shields.io/badge/Dexterity-magenta)
![organization](https://img.shields.io/badge/Sharpa_Robotics-green)
[![project](https://img.shields.io/badge/project-blue)](https://jingliangli.com/DaP/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 Dataset as Policy，把 300 小时双 22-DoF 触觉手遥操作数据切成接触片段并按手部状态连图，由编码智能体组合成新任务程序；真机未见任务成功 80%，远高于无片段智能体 18% 与微调 VLA 的 0%。**</p>

+ **Physical-Action Distillation: Learning VLA Policies from Heterogeneous Black-Box Teachers**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14407)
![architecture](https://img.shields.io/badge/Physical_Action_Distillation-red)
![task](https://img.shields.io/badge/Imitation_Learning-magenta)
![organization](https://img.shields.io/badge/NVIDIA-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 Physical-Action Distillation，把教师当作黑盒物理动作源，用学生在混合 rollout 状态查询到的动作按学生统计归一化后作为其流匹配目标；LIBERO-Long 上未见演示的 π0.5 学生从 0.2% 升至 91.9%。**</p>

+ **Practice to Recover, Learn to Practice: Recursive Self-Improvement of Assembly Recovery through Real-to-Sim Practice**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18043)
![architecture](https://img.shields.io/badge/RePract-red)
![task](https://img.shields.io/badge/Sim_to_Real-magenta)
![organization](https://img.shields.io/badge/University_of_Connecticut-green)
[![project](https://img.shields.io/badge/project-blue)](https://repract.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 RePract，用激光检测与真实失败记录选择能复现失败类的仿真模型，优先练习当前恢复程序解不出的状态并由编码智能体改进程序；六项装配任务 sim-to-sim 成功率 71.7% vs 52.3%，真机 8/10 与 10/10。**</p>

+ **DexGS: Learning Dynamic Dexterous Grasping via Large-Scale Reverse Trajectory Pre-Training**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18062)
![architecture](https://img.shields.io/badge/DexGS-red)
![task](https://img.shields.io/badge/Dexterity-magenta)
![organization](https://img.shields.io/badge/Department_of_Computer_Science_and_Technology_Dalian_University_of_Technology-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/wmtlab/DexGS)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出逆轨迹策略 RTS 与 DexGS 数据集：从已验证的静态抓取反向规划合成 500 万条动态多指抓取轨迹，预训练后用 25% 人类演示微调即超越用全量真实数据从零训练的基线，并部署真机做抓取与交接。**</p>

+ **Kin-$π$: Physics-Normalized Policies for Zero-Shot Humanoid Control**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18220)
![architecture](https://img.shields.io/badge/Kin_Pi-red)
![task](https://img.shields.io/badge/Humanoid_Control-magenta)
![organization](https://img.shields.io/badge/NaturalPad-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 Kin-π，3.25M 参数的运动链 Transformer，通过骨盆再根、Buckingham-Π 无量纲化、关节轴符号对称与运动链注意力实现物理归一化，单卡 RTX 4070 不足 6 小时训练并零样本迁移到 28 个本体。**</p>

+ **DuplexWAM: Memory Deserves Its Own Expert in World Action Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.20-blue)](https://arxiv.org/abs/2612.20826)
![architecture](https://img.shields.io/badge/DuplexWAM-red)
![task](https://img.shields.io/badge/Long_Horizon_Task-magenta)
![organization](https://img.shields.io/badge/Shenzhen_International_Graduate_School_Tsinghua_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 DuplexWAM，让独立权重的记忆专家 MemoryDiT 作为第三专家接入混合 Transformer，与当前窗口 VideoDiT 分工；RMBench 上达 72.6% Avg-9、九项任务八项第一，真机成功率 85.0%。**</p>

+ **CAPE-VLA: Correntropy-Based Progressive Robust Learning for Continuous-Action VLA Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21666)
![architecture](https://img.shields.io/badge/CAPE_VLA-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/Institute_of_Artificial_Intelligence_and_Robotics_Xian_Jiaotong_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 CAPE-VLA 训练框架：以动作块最大相关熵准则 AC-MCC 抑制极端残差主导，并以结构化鲁棒课程 SRCT 渐进引入扰动后干净主导恢复；LIBERO 上扰动成功率由 33.3% 升至 86.0%，干净任务仍达 96.8%。**</p>

+ **AuxGeoWAM: Auxiliary Geometry Denoising for World Action Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21728)
![architecture](https://img.shields.io/badge/AuxGeoWAM-red)
![task](https://img.shields.io/badge/Manipulation-magenta)
![organization](https://img.shields.io/badge/Tsinghua_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 AuxGeoWAM，在世界行动模型训练中增加只读视觉特征、去噪当前与未来 XYZ 点图的辅助几何分支，推理时移除；LIBERO 达 99.25%、RoboTwin 2.0 达 93.17%，真机抓放 75.0% 高基线 22.5 个百分点。**</p>

+ **How Far Next: Interaction-Guided Adaptive Action Chunking for Vision-Language-Action Policies**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16123)
![architecture](https://img.shields.io/badge/Interaction_Guided_Action_Chunking-red)
![task](https://img.shields.io/badge/Action_Chunking-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出交互引导动作分块 IGAC：用并行候选动作的分歧度确定初始执行步长，并以夹爪反馈和腕部视角观测驱动隐半马尔可夫模型自适应调整；在 LIBERO、RoboCasa、LIBERO-Pro 与真机上显著优于固定时域方法。**</p>

+ **Visual State-Attention Stagnation for Detecting and Escaping VLA Failures**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16143)
![architecture](https://img.shields.io/badge/Visual_State_Attention_Stagnation-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/Seoul_National_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://hyeonbeomchoi.github.io/projects/vsas/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**揭示 VLA 失败前的「视觉状态-注意力停滞」(VSAS) 现象，提出免训练失败检测器与放大视觉状态差异的 AVS 纠偏方法，每决策仅一次前向；在四种 VLA 策略、分布外设置与真机上优于现有检测与缓解方法。**</p>

+ **LAXE: Learning a Unified Latent Action Space across Embodiments**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17745)
![architecture](https://img.shields.io/badge/LAXE-red)
![task](https://img.shields.io/badge/Robot_Foundation_Pretraining-magenta)
![organization](https://img.shields.io/badge/University_of_California_Irvine-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 LAXE，用隐动作编码器与世界行动模型解码器（还原视频与各本体动作）学习跨本体统一隐动作空间；隐变量可跨视角与本体迁移，仅预测隐变量的策略在 RoboLab-120 上超过开源最优模型。**</p>

+ **PLAMI: Efficient Robot Agents for Long-Horizon Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.19-blue)](https://arxiv.org/abs/2612.19034)
![architecture](https://img.shields.io/badge/PLAMI-red)
![task](https://img.shields.io/badge/Long_Horizon_Task-magenta)
![organization](https://img.shields.io/badge/Inria_École_normale_supérieure_CNRS_PSL_Research_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://www.di.ens.fr/willow/research/plami/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 PLAMI，一个规划-监控-干预式智能体框架：把子任务交给冻结 VLA，用结构化执行报告与紧凑视觉摘要监控，并在失败时选择重试或直接修正；RoboCasa365 上成功率提升 16.7 个百分点且推理成本降 3.6 倍。**</p>

+ **MemoryDP: Memory-Augmented Causal Diffusion Policy for State-Ambiguous Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.20-blue)](https://arxiv.org/abs/2612.20459)
![architecture](https://img.shields.io/badge/MemoryDP-red)
![task](https://img.shields.io/badge/Policy_Diffusion-magenta)
![organization](https://img.shields.io/badge/Fudan_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://memorydp.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 MemoryDP，把观测历史分为锚点、工作与情节记忆库，以检索记忆 token 与历史动作前缀条件化因果扩散去噪；同时提出状态歧义基准 SABench，在仿真与真机任务上优于代表基线并消融各记忆库贡献。**</p>

+ **WindowWorld0: The Interface Between Video Prediction and Robot Control**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22650)
![architecture](https://img.shields.io/badge/WindowWorld0-red)
![task](https://img.shields.io/badge/Robot_Foundation_Model-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 WindowWorld0，单个 Transformer 共享流时间下去噪每相机两个未来视频隐变量与 32 步动作块，围绕独立相机编码、2+2 窗口与相对法兰位姿三个接口决策设计；混合 25.75 TB 视频与 7,000 小时遥操作预训练，真机成功率 65.1%。**</p>

+ **Scaling Native Robot Control in Foundation Models from Pre-Training to Real-Time Deployment**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22941)
![architecture](https://img.shields.io/badge/SPAR-red)
![task](https://img.shields.io/badge/Robot_Foundation_Model-magenta)
![organization](https://img.shields.io/badge/Meituan-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/manyuan97/spar)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 SPAR，面向原生机器人控制的全流程训练范式与实时推理系统，将约 500K 真机轨迹转为多轮动作对话，经具身持续预训练、278K 上下文 Co-SFT 与多轮 RL；SPAR-9B 在 LIBERO 达 99.55%，单卡 92.0 ms/step。**</p>

