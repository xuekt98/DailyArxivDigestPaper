<!-- direction: world_model -->

+ **PAN 2: Joint Conceptual and Perceptual Modeling Enables World Simulation and Simulative Reasoning**
[![paper](https://img.shields.io/badge/Arxiv_2611.38-blue)](https://arxiv.org/abs/2611.38268)
![architecture](https://img.shields.io/badge/PAN2-red)
![task](https://img.shields.io/badge/World_Model-magenta)
![organization](https://img.shields.io/badge/Institute_of_Foundation_Models_Mohamed_bin_Zayed_University_of_Artificial_Intelligence-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/ifm-ai/PAN2)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把预训练 LLM 的概念预测与从零训练的 29B 潜扩散模型的感知预测接进生成式潜变量预测架构，六个物理智能维度得分 84.5%，多步计划整段完成率 34.0%、单步 75.1%，且两条路径缺一整段完成率即归零。**</p>

+ **Persistence Floors: What Copying the Last Frame Already Scores in World-Model Evaluation**
[![paper](https://img.shields.io/badge/Arxiv_2611.39-blue)](https://arxiv.org/abs/2611.39709)
![architecture](https://img.shields.io/badge/Persistence_Floor_Lift-red)
![task](https://img.shields.io/badge/World_Model-magenta)
![organization](https://img.shields.io/badge/Cyber@BGU_Ben-Gurion_University_of_the_Negev-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**为世界模型评测补上被普遍忽略的「直接复制上一帧」平凡基线：在四个已发布模型上纯复制于 38 个模型-环境-读出格子中的 28 个就越过 0.5 阈值，并给出对读出方式不变、可解释为 MSE 技巧分的 lift 指标。**</p>

+ **Temporally Abstract Bisimulation in Learned World Models**
[![paper](https://img.shields.io/badge/Arxiv_2611.38-blue)](https://arxiv.org/abs/2611.38427)
![architecture](https://img.shields.io/badge/Temporally_Abstract_Bisimulation-red)
![task](https://img.shields.io/badge/Planning_with_World_Model-magenta)
![organization](https://img.shields.io/badge/Department_of_Computer_Science_Yale_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把双模拟从原始动作的一步转移推广到技能诱导的半 MDP，证明技能复合保持时间抽象双模拟且允许更粗的状态抽象，并用变分目标联合学技能、抽象状态与世界模型，在 D4RL 与 OGBench 上以稀疏奖励直接规划。**</p>

+ **Fast Plasticity Recalibrates a Frozen World Model**
[![paper](https://img.shields.io/badge/Arxiv_2611.39-blue)](https://arxiv.org/abs/2611.39073)
![architecture](https://img.shields.io/badge/Fast_Plasticity_Correction-red)
![task](https://img.shields.io/badge/Model_Based_RL-magenta)
![organization](https://img.shields.io/badge/KAIST_AI-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/SunwooHong/fast-plasticity)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把 512 维潜偏置以 delta rule 写入冻结的 TD-MPC2 世界模型，不反传也不改权重即可在线重标定：Walker Walk 由 705 提到 861、Cheetah Run 由 350 提到 446、Hopper Hop 由 243 提到 296，状态量比键控矩阵小 64 倍。**</p>

+ **Swerve, Don't Wait: In-Flight Action Response for Interactive World Models**
[![paper](https://img.shields.io/badge/Arxiv_2611.40-blue)](https://arxiv.org/abs/2611.40351)
![architecture](https://img.shields.io/badge/Swerve_Denoising_State_Editor-red)
![task](https://img.shields.io/badge/Video_as_World_Model-magenta)
![organization](https://img.shields.io/badge/Beijing_Jiaotong_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://paprikkam9.github.io/swerve-project/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**发现少步采样器的去噪惯性——首步决定轨迹、后续步几乎不读动作——据此在生成中途改写首步并保留可复用精修，交互式视频世界模型在 minWM 与 HY-WorldPlay 上分别早 2.61 倍与 1.87 倍响应，LPIPS 仅 0.040 与 0.025。**</p>

+ **GOLeWM: Learning Object-Centric World Models with Joint Global and Slot Prediction**
[![paper](https://img.shields.io/badge/Arxiv_2611.41-blue)](https://arxiv.org/abs/2611.41536)
![architecture](https://img.shields.io/badge/GOLeWM-red)
![task](https://img.shields.io/badge/JEPA-magenta)
![organization](https://img.shields.io/badge/AREA_Science_Park-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**在共享 Slot Attention 编码器上并联全局与槽位级动作条件预测，用 SIGReg 抑制塌缩、免重建免预训练地从像素学出实体级动力学，四个视觉控制环境平均成功率 92.9%，高于 LeWorldModel 79.8%、Sub-JEPA 86.1% 与 DINO-WM 84.8%。**</p>

+ **Reciprocal World Models: Mutual Refinement of Planning and Imagination**
[![paper](https://img.shields.io/badge/Arxiv_2611.41-blue)](https://arxiv.org/abs/2611.41827)
![architecture](https://img.shields.io/badge/RecWM-red)
![task](https://img.shields.io/badge/World_Action_Model-magenta)
![organization](https://img.shields.io/badge/University_of_Washington-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/F1y1113/RecWM)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用掩码离散扩散把推理、动作与观测放进同一生成过程，两阶段训练后以 Reciprocal Decoding 在 rollout 内重估已提交动作，平均规划成功率从 70.9% 升到 79.1%，末帧 DreamSim 从 0.155 降到 0.130。**</p>

<!-- direction: embodied_ai -->

+ **Deploying Embodied Model with Online Residual Imitation**
[![paper](https://img.shields.io/badge/Arxiv_2611.40-blue)](https://arxiv.org/abs/2611.40852)
![architecture](https://img.shields.io/badge/Online_Residual_Imitation-red)
![task](https://img.shields.io/badge/Imitation_Learning-magenta)
![organization](https://img.shields.io/badge/Z-Lab_Z.AI-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**在线残差模仿的新范式：残差头不读基座动作，从而避免退化为抵消基座的行为克隆。三类动作模型在 LIBERO-Plus 与 BEHAVIOR-1K 上提升 19 到 36 个百分点，真机插座插入用两小时人工数据把 π0.5 从 10.0% 提到 53.3%。**</p>

+ **DiffNeuSim: A Differentiable Neuromechanical Simulator for Full-Body Musculoskeletal Motion**
[![paper](https://img.shields.io/badge/Arxiv_2611.41-blue)](https://arxiv.org/abs/2611.41579)
![architecture](https://img.shields.io/badge/DiffNeuSim-red)
![task](https://img.shields.io/badge/Physics_Simulator-magenta)
![organization](https://img.shields.io/badge/Department_of_Mechanical_and_Industrial_Engineering_Northeastern_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://diffneusim.neumove.org/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**GPU 加速的可微全身肌肉骨骼仿真器，含 356 条 Hill 型肌肉与弹性肌腱，单卡 RTX 4090 上 4096 个并行世界合计约 8800 倍实时、带梯度 3800 倍，通用模仿 14.2 分钟达 93.5% 成功率，并复现人类步态与最优步行速度。**</p>

+ **Perceptive whole-body loco-manipulation in the wild**
[![paper](https://img.shields.io/badge/Arxiv_2612.00-blue)](https://arxiv.org/abs/2612.00607)
![architecture](https://img.shields.io/badge/Perceptive_WholeBody_Policy-red)
![task](https://img.shields.io/badge/Mobile_Manipulation-magenta)
![organization](https://img.shields.io/badge/ETH_Zurich-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把崎岖地形移动与任务空间末端 twist 跟踪统一进一套全身策略：地形自适应控制系、恒定 twist 的螺旋插值与基座运动补偿三者叠加，楼梯写草书误差 4.9 cm、抛物速度 7.7 m/s，真机末端精度 1.58 cm 与 0.91 度。**</p>

+ **SageVLA-D0: A Dual-System Framework for High-Frequency Interaction-Aware Dexterous Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.02-blue)](https://arxiv.org/abs/2612.02556)
![architecture](https://img.shields.io/badge/SageVLA_D0_DualSystem-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/Shanghai_Artificial_Intelligence_Laboratory-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**首个把通用任务级规划器与高频交互专家异步耦合的 VLA 框架：System 1 以 10 Hz 出臂手计划，System 0 用位姿与腕部力矩历史以 40 Hz 修臂，六个真机接触丰富任务平均成功率 85.7%，比单用 System 1 高 40.0 个百分点。**</p>

+ **ATLAS: Agentic Harness for Whole-Body Intelligence from Human Video**
[![paper](https://img.shields.io/badge/Arxiv_2611.39-blue)](https://arxiv.org/abs/2611.39194)
![architecture](https://img.shields.io/badge/ATLAS_Agentic_Harness-red)
![task](https://img.shields.io/badge/Embodied_Agent-magenta)
![organization](https://img.shields.io/badge/UC_Berkeley-green)
[![project](https://img.shields.io/badge/project-blue)](https://atlas-humanoid.github.io)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**一段人类视频加一句提示即可驱动人形完成全身移动-操作：预训练智能体把动作拆成导航与交互段并按可供性对齐目标物体，冻结的全身跟踪器跟随，执行期用在线模型式 RL 补跟踪差距，真机地面拾取成功率由 25% 提到 63%。**</p>

+ **Unlocking Hidden Skills of Generalist Robot Policies by Steering Them in the Right Direction**
[![paper](https://img.shields.io/badge/Arxiv_2611.39-blue)](https://arxiv.org/abs/2611.39249)
![architecture](https://img.shields.io/badge/Contrastive_Direction_Steering-red)
![task](https://img.shields.io/badge/Policy_Diffusion-magenta)
![organization](https://img.shields.io/badge/University_of_California_Berkeley-green)
[![project](https://img.shields.io/badge/project-blue)](https://berkegokmen1.github.io/contrastive-direction-steering/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**指出策略分布中概率极低的正确动作只能靠稀有采样命中，而在每个去噪步加小推力可直接抵达；由此提出免标签、免改权重的对比方向引导，在 LIBERO 保留任务上把基座成功率放大 3.7 到 7.8 倍，真机 Franka 得分从 32% 升到 79%。**</p>

+ **STRING: A Schema-Thinking Robot Agent That Learns from Embodied Experience in a Multiphysics World**
[![paper](https://img.shields.io/badge/Arxiv_2611.39-blue)](https://arxiv.org/abs/2611.39251)
![architecture](https://img.shields.io/badge/STRING_Schema_Agent-red)
![task](https://img.shields.io/badge/Dexterity-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**自建多物理引擎 STRING World，让智能体从一段人类演示中抽象出以接触反力与求解器状态为可观测量的物理 schema，再迁移到真机双臂灵巧机器人；十个任务平均成功率 50.0%，同演示同引擎下最强通用智能体仅 2.5%。**</p>

+ **Parameter-Efficient Multi-Task Reinforcement Learning for Vision-Language-Action Models**
[![paper](https://img.shields.io/badge/Arxiv_2611.39-blue)](https://arxiv.org/abs/2611.39685)
![architecture](https://img.shields.io/badge/PE_RL_SVDZero_Adapter-red)
![task](https://img.shields.io/badge/Robot_Learning-magenta)
![organization](https://img.shields.io/badge/Tsinghua_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**诊断出多任务 RL 后训练中适配器之间的差距主要来自学习率到策略步长的映射而非容量本身，达到同一目标步长所需学习率相差 65 倍；据此用零残差主方向初始化加在线闭环步长调节，用不到 0.5% 的参数追平全参数 RL。**</p>

+ **Why Stop at Software? Recursive Self-Improvement Reaches Robot Hardware**
[![paper](https://img.shields.io/badge/Arxiv_2611.39-blue)](https://arxiv.org/abs/2611.39816)
![architecture](https://img.shields.io/badge/HardwareRSI_Redesign_Loop-red)
![task](https://img.shields.io/badge/Manipulation-magenta)
![organization](https://img.shields.io/badge/Physical_Intelligence_Lab_Tongji_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**让闭环操作智能体同时改造自己的机械结构与传感器配置，并用每次改造后的观测指导下一次改动；在八个真实作业类别共 36 个仿真任务、每任务 30 次尝试的预算内完成 33 个，其中 30 个依赖重新设计的硬件。**</p>

+ **HoloMotion-1.5: Training a 0.4B MoE Transformer for Humanoid Motion Tracking on 10,000+ Hours of Data within 100 GPU-Hours**
[![paper](https://img.shields.io/badge/Arxiv_2611.39-blue)](https://arxiv.org/abs/2611.39976)
![architecture](https://img.shields.io/badge/HoloMotion_MoE_Tracker-red)
![task](https://img.shields.io/badge/Humanoid_Control-magenta)
![organization](https://img.shields.io/badge/Horizon_Robotics-green)
[![project](https://img.shields.io/badge/project-blue)](https://horizonrobotics.github.io/robot_lab/holomotion_1_5)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**0.4B 稀疏 MoE Transformer 人形动作跟踪器用共享控制、残差专精、全局路由三阶段，把动作用量从两千多小时扩到一万小时以上而训练只花 83 个 GPU 小时，不足上一版 9200 GPU 小时的 1%，留出集成功率 90.36%。**</p>

+ **AIRoA MoMa: A Fleet-Scale Platform for Mobile-Manipulation Data Collection, Conversion, and VLA Pre-Training**
[![paper](https://img.shields.io/badge/Arxiv_2611.40-blue)](https://arxiv.org/abs/2611.40310)
![architecture](https://img.shields.io/badge/AIRoA_MoMa_Fleet_Platform-red)
![task](https://img.shields.io/badge/Robot_Foundation_Pretraining-magenta)
![organization](https://img.shields.io/badge/AI_Robot_Association_AIRoA-green)
[![project](https://img.shields.io/badge/project-blue)](https://research.airoa.io/publications/moma/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用 56 台丰田 HSR 在八个站点采集超过 80000 小时遥操作数据并逐步记录成败，发布转换工具 rebake 与 5025 小时成功步数据集，再用 15952 小时内部数据持续预训练 π0.5 并开源检查点，真机 70 次试验成功 60 次即 85.7%。**</p>

+ **EZCAM: Data, Benchmark, and Policy for Embodied Photography**
[![paper](https://img.shields.io/badge/Arxiv_2611.40-blue)](https://arxiv.org/abs/2611.40699)
![architecture](https://img.shields.io/badge/EZCAM_FlowMatching_Policy-red)
![task](https://img.shields.io/badge/Diffusion_Policy-magenta)
![organization](https://img.shields.io/badge/Shanghai_Artificial_Intelligence_Laboratory-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把摄影构图交给具身智能体：跨互联网视频、游戏引擎与 3D 高斯泼溅造出 443811 条分数升序轨迹，训练带美学预训练编码器与分数条件的流匹配 DiT 预测 32 步 6-DoF 动作块，在 1590 组盲评中以 93.8% 胜过逐场景最优基线。**</p>

+ **RoboVerify: A Self-Verification Framework for Agentic Robotics**
[![paper](https://img.shields.io/badge/Arxiv_2611.40-blue)](https://arxiv.org/abs/2611.40769)
![architecture](https://img.shields.io/badge/RoboVerify_Grounded_SelfCheck-red)
![task](https://img.shields.io/badge/Computer_Use_Embodied-magenta)
![organization](https://img.shields.io/badge/Stanford_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://roboverify.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**面向失败接管的免训练自验证框架：每次决策采样多个候选动作，由同一模型依据代码算出的几何证据而非自述挑选一个；在 520 个 π0.5 真实失败的基准上以低 7.4 到 10.3 倍成本弥合与前沿智能体 83% 的差距，真机成功率 20.8% 升到 75.0%。**</p>

