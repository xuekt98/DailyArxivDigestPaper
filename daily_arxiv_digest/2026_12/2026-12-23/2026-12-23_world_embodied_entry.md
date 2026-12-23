<!-- direction: world_model -->

+ **LaDrive: End-to-End Driving Can Be Simpler Than You Think with World-Action Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25437)
![architecture](https://img.shields.io/badge/LaDrive_FrozenVFM_Transformer-red)
![task](https://img.shields.io/badge/World_Action_Model-magenta)
![organization](https://img.shields.io/badge/Archimedes_Athena_Research_Center-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/Sta8is/LaDrive)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**LaDrive 冻结 DINOv2/V-JEPA 等视觉基础模型，仅用约 0.4B 可训练参数联合学习未来场景潜空间与自车动作，单前向完成规划，在 NAVSIM 上表现强劲并零样本迁移到 HUGSIM，闭环驾驶常胜过更复杂模型。**</p>

+ **Language-Reasoning JEPA: A Latent World Model for Planning over Language**
[![paper](https://img.shields.io/badge/Arxiv_2612.35-blue)](https://arxiv.org/abs/2612.35332)
![architecture](https://img.shields.io/badge/Language_Reasoning_JEPA-red)
![task](https://img.shields.io/badge/JEPA-magenta)
![organization](https://img.shields.io/badge/Humboldt-Universität_zu_Berlin-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**LR-JEPA 将语言推理的每个推导步视为动作，从零训练预测下一句嵌入，并用时序差分能量头估计剩余步数；测试时在潜空间想象候选步骤后果再执行，解决全部演绎问题并外推到训练时更长的链。**</p>

+ **EgoUniVerse: Unified Egocentric World Modeling via Video-Like Embodied Representations**
[![paper](https://img.shields.io/badge/Arxiv_2612.37-blue)](https://arxiv.org/abs/2612.37754)
![architecture](https://img.shields.io/badge/EgoUniVerse-red)
![task](https://img.shields.io/badge/Video_as_World_Model-magenta)
![organization](https://img.shields.io/badge/Seoul_National_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://kyungwoncho.github.io/EgoUniVerse/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**EgoUniVerse 用统一第一人称世界模型联合生成或估计视频、公制头戴相机轨迹与重力对齐全身运动，把位姿表示为类视频 2D 图并在位姿流形上做流匹配，在 NymeriaPlus 与 Ego-Exo4D 上超越专用方法。**</p>

+ **HWM-0 Technical Report: Scaling Robot Learning through Unified World Modeling**
[![paper](https://img.shields.io/badge/Arxiv_2612.24-blue)](https://arxiv.org/abs/2612.24933)
![architecture](https://img.shields.io/badge/HWM_0_Unified_World_Model-red)
![task](https://img.shields.io/badge/World_Action_Model-magenta)
![organization](https://img.shields.io/badge/Horizon_Robotics_World_Model_Team-green)
[![project](https://img.shields.io/badge/project-blue)](https://horizonrobotics.github.io/HWM)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**HWM-0 是统一理解、世界预测与动作预测的世界模型，从超过 10 万小时人类、机器人与仿真经验中学习，单 checkpoint 跨五个机器人基准取得有竞争力表现，并验证第一人称经验规模化的收益。**</p>

+ **LARO: Look-Ahead and Roll-Out with a Dual-Mode World-Action Model for Visual Navigation**
[![paper](https://img.shields.io/badge/Arxiv_2612.26-blue)](https://arxiv.org/abs/2612.26008)
![architecture](https://img.shields.io/badge/LARO_Dual_Mode_WAM-red)
![task](https://img.shields.io/badge/World_Action_Model-magenta)
![organization](https://img.shields.io/badge/Zhejiang_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://laronav.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**LARO 提出双模式世界动作模型，用一个共享潜世界模型分别做目标条件前瞻与候选 rollout 评估，在四个真实导航数据集达到 1.13/0.33 macro ATE/RPE、仿真 41.5% 与零样本四足 86.7% 成功率并 10 Hz 机载运行。**</p>

+ **LeShell: Planning on the Gaussian Shell of LeWorldModel**
[![paper](https://img.shields.io/badge/Arxiv_2612.27-blue)](https://arxiv.org/abs/2612.27309)
![architecture](https://img.shields.io/badge/LeShell_Beam_Search-red)
![task](https://img.shields.io/badge/Planning_with_World_Model-magenta)
![organization](https://img.shields.io/badge/School_of_Computer_Science_Wuhan_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**LeShell 发现冻结 LeWorldModel 嵌入虽落在高斯薄壳上仍保留时间进度信息，据此构建无需重训、无奖励的离线潜空间规划器，用高斯混合 beam 搜索加进度引导，平均成功率提升 14.6-38.3 点、规划快 49.3 倍。**</p>

+ **Can Action-Free Vision Mislead World-Action Models?**
[![paper](https://img.shields.io/badge/Arxiv_2612.30-blue)](https://arxiv.org/abs/2612.30659)
![architecture](https://img.shields.io/badge/Future_Supervision_Poisoning-red)
![task](https://img.shields.io/badge/World_Action_Model-magenta)
![organization](https://img.shields.io/badge/The_Hong_Kong_Polytechnic_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**该工作提出 future-supervision poisoning 干预：给部分训练样本加视觉标记、去掉动作标签并把未来目标换成静态场景，标记下成功率由 95.5% 跌至 0.2% 而干净任务不受影响，揭示动作无关视觉可悄然误导 WAM 策略。**</p>

+ **ORBIT: On-Manifold Bayesian Rollout Inference and Planning for World Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.32-blue)](https://arxiv.org/abs/2612.32033)
![architecture](https://img.shields.io/badge/ORBIT_Bayesian_Rollout-red)
![task](https://img.shields.io/badge/Planning_with_World_Model-magenta)
![organization](https://img.shields.io/badge/Intuit-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ORBIT 提出免训练、零反向传播的流形上贝叶斯 rollout 推断与规划框架，针对摩擦、质量等隐藏物理参数漂移，在四个 2D/3D 域与三类世界模型上通过跨片段一致性与迭代可靠性重加权优于表征平均和测试时梯度。**</p>

+ **WorldState: Scalable Implicit Memory for Interactive Video World Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.34-blue)](https://arxiv.org/abs/2612.34122)
![architecture](https://img.shields.io/badge/WorldState_Hybrid_Attention-red)
![task](https://img.shields.io/badge/Video_as_World_Model-magenta)
![organization](https://img.shields.io/badge/Beihang_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**WorldState 为交互式视频世界模型设计可扩展隐式记忆，解耦擦写与写入并按对数增长隔离历史状态、辅以上下文感知路由，在长时程生成与空间复访上把 PSNR 从 14.27/14.33 提升至 16.76/16.25 并保持效率。**</p>

+ **KinePart: Self-Discovered Kinematic Part States for 4D Controllable Video World Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.34-blue)](https://arxiv.org/abs/2612.34143)
![architecture](https://img.shields.io/badge/KinePart_KPS_Adapter-red)
![task](https://img.shields.io/badge/Video_as_World_Model-magenta)
![organization](https://img.shields.io/badge/Fudan_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**KinePart 提出运动学部件状态 KPS，用静态背景点云加 SE(3) 部件椭球轨迹实现相机与关节部件的 4D 可控视频世界模型，构建 106.5K 片段数据集，FVD 28.8 且端点跟踪误差比 4Director/VerseCrafter 降低 65.4%/67.2%。**</p>

+ **Moonwalk: Recursive Backward Suffix Grafting in a Frozen Visual World Model**
[![paper](https://img.shields.io/badge/Arxiv_2612.34-blue)](https://arxiv.org/abs/2612.34362)
![architecture](https://img.shields.io/badge/Moonwalk_Backward_Suffix_Grafting-red)
![task](https://img.shields.io/badge/Planning_with_World_Model-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Moonwalk 在冻结 DINO-WM 的 MPC 中训练 20.12M 参数反向预测器从目标生长后缀树，再在前向树中匹配并用冻结模型回放验证，在 PushT/PointMaze/Wall 的 90 组对比中 83 组成功率高于 Forward RRT、KPIECE 与 iCEM。**</p>

+ **W$^4$Mem: Relevance, Reliability, and Timing for Long-Horizon Video World Memory**
[![paper](https://img.shields.io/badge/Arxiv_2612.35-blue)](https://arxiv.org/abs/2612.35621)
![architecture](https://img.shields.io/badge/W4Mem_Role_Factorized_Memory-red)
![task](https://img.shields.io/badge/Video_as_World_Model-magenta)
![organization](https://img.shields.io/badge/Mohamed_bin_Zayed_University_of_Artificial_Intelligence-green)
[![project](https://img.shields.io/badge/project-blue)](https://tldbn.github.io/W4Mem-page/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**W4Mem 把长时程视频世界记忆拆分为相关性、可靠性与时机三因子，通过角色分解检索、扩散记忆条件与去噪阶段路由，在 Minecraft 500 帧 rollout 上 MSE 降 36.1%、FID 降 82.0%、PSNR 升 3.68 dB 且推理快 23.5%。**</p>

+ **State-Readout Decoupling for Latent World Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.36-blue)](https://arxiv.org/abs/2612.36436)
![architecture](https://img.shields.io/badge/State_Readout_Decoupling-red)
![task](https://img.shields.io/badge/Latent_Dynamics-magenta)
![organization](https://img.shields.io/badge/The_University_of_Hong_Kong-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SRD 提出状态-读出解耦，把潜世界模型的多步 rollout 改为规划时域循环隐状态序列加共享 readout，避免预测误差回流，在 LeWM/PLDM 四个任务上八设置中七个成功率更高、预测器参数少 53-58%、评估时间省 44%。**</p>

+ **World Representation Policy: Predictive World Modeling for Scalable Robot Learning Beyond Visual Reconstruction**
[![paper](https://img.shields.io/badge/Arxiv_2612.36-blue)](https://arxiv.org/abs/2612.36783)
![architecture](https://img.shields.io/badge/World_Representation_Policy-red)
![task](https://img.shields.io/badge/World_Action_Model-magenta)
![organization](https://img.shields.io/badge/THU-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**WRP 提出以语义、时空与几何等动作相关表征替代视觉重建作为世界动作模型的预测目标，仅用 10,000 小时第一人称视频预训练即媲美 1,000 小时机器人轨迹预训练，两者联合后进一步提升泛化。**</p>

+ **When World Models Stall: Execution-Conditioned Planning in Latent Space**
[![paper](https://img.shields.io/badge/Arxiv_2612.37-blue)](https://arxiv.org/abs/2612.37206)
![architecture](https://img.shields.io/badge/Execution_Conditioned_Planning-red)
![task](https://img.shields.io/badge/Planning_with_World_Model-magenta)
![organization](https://img.shields.io/badge/Tongji_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://ecp-jepa.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ECP 用单回合执行历史检测潜世界模型规划中的停滞极限环，记住失败状态并提高未完成本体目标权重且不引入新参数；PushObj 上冻结 ResNet 世界模型成功率从 43.7% 升至 72.3%，优于在线自适应的 AdaJEPA。**</p>

<!-- direction: embodied -->

+ **Identifying Embodiment Gaps as Context for Cross-Embodiment Robotic Policy Learning**
[![paper](https://img.shields.io/badge/Arxiv_2612.24-blue)](https://arxiv.org/abs/2612.24804)
![architecture](https://img.shields.io/badge/INSIDE-red)
![task](https://img.shields.io/badge/Imitation_Learning-magenta)
![organization](https://img.shields.io/badge/Beihang_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**INSIDE 借鉴系统辨识，从机器人交互中以实测运动为参照推断动力学与观测上下文来条件化共享生成策略，在五机器人具身仿真基准取得 52.0% 成功率（基线 40.0%），真实双臂平台从 42.6% 升至 60.7%。**</p>

+ **WBC-Agent: Scaling Self-Improving Agents for Humanoid Whole-Body Control**
[![paper](https://img.shields.io/badge/Arxiv_2612.32-blue)](https://arxiv.org/abs/2612.32725)
![architecture](https://img.shields.io/badge/WBC_Agent-red)
![task](https://img.shields.io/badge/Humanoid_Control-magenta)
![organization](https://img.shields.io/badge/University_of_Southern_California-green)
[![project](https://img.shields.io/badge/project-blue)](https://wbc-agent.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**WBC-Agent 构建面向人形全身控制的自改进 agent 框架，由技能开发、探索与 grounding Agent 在仿真反馈下迭代技能程序，超过 1,300 agent 小时获得约 200 个技能，并在 Unitree G1 上演示感知驱动的全身长时程任务。**</p>

+ **Think Slow, Act Fast: Distilling Slow Frontier Agents for Dynamic Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.32-blue)](https://arxiv.org/abs/2612.32909)
![architecture](https://img.shields.io/badge/Think_Slow_Act_Fast-red)
![task](https://img.shields.io/badge/Sim_to_Real-magenta)
![organization](https://img.shields.io/badge/National_Taiwan_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://think-slow-act-fast.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**TSAF 提出 real-to-sim-to-real 框架，从无专家演示的短视频重建仿真任务，让高延迟前沿 Agent 在可暂停物理的仿真中演示动态操作，再用每任务 20 条演示蒸馏实时策略，接球/投掷/弹跳球真实成功率 75%/65%/45%。**</p>

+ **TARGET-VLA: Mask-Guided Visual Retrieval for Robotic Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.32-blue)](https://arxiv.org/abs/2612.32937)
![architecture](https://img.shields.io/badge/TARGET_VLA_MGQT-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/Fudan_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**TARGET-VLA 用 SAM3 按文本提示生成物体与末端掩码，经掩码引导 query transformer 聚合分割与深度特征供动作专家，无机器人动作预训练即在 CALVIN 达 4.68 任务链长、零样本 88.8%、真实任务 83.3%（π0.5 为 70.6%）。**</p>

+ **Boosting Compositional Generalization in VLAs with World Understanding from JEPA**
[![paper](https://img.shields.io/badge/Arxiv_2612.33-blue)](https://arxiv.org/abs/2612.33834)
![architecture](https://img.shields.io/badge/JEPA_Action_Expert_Conditioning-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/ZigLeap_Inc.-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**该工作把预训练 V-JEPA 2 表征注入冻结 π0.5 的动作专家，在 RoboCasa365 上使组合任务成功率约为基线四倍，并发现仅有观测历史或潜动作表征不足以带来组合泛化，直接动作专家条件化优于 VLM 前缀注入。**</p>

+ **Cardea: Learning How Much Robot Policies Should Rely on Imagination**
[![paper](https://img.shields.io/badge/Arxiv_2612.27-blue)](https://arxiv.org/abs/2612.27229)
![architecture](https://img.shields.io/badge/Cardea_Imagination_Gate-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/University_of_Massachusetts_Amherst-green)
[![project](https://img.shields.io/badge/project-blue)](https://orangesodahub.github.io/Cardea/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Cardea 让联合视频-动作策略学习每个状态该多大程度依赖想象未来，通过轻量 imagination gate 缩放动作对未来想象的注意力；RoboTwin 2.0 七个困难任务达 63.8%、真机 45%，均优于固定依赖或不依赖的端点策略。**</p>

+ **Canonical Observation Pretraining for Visuomotor Control**
[![paper](https://img.shields.io/badge/Arxiv_2612.31-blue)](https://arxiv.org/abs/2612.31736)
![architecture](https://img.shields.io/badge/Canonical_Observation_Pretraining-red)
![task](https://img.shields.io/badge/Robot_Learning-magenta)
![organization](https://img.shields.io/badge/New_York_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://agenticlearning.ai/canonical/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Canonical 提出面向视运动控制的自监督预训练，把相机视角变化建模为 SO(3) 旋转并在预训练中把特征变换到共享正则坐标系，部署时从图像预测视角旋转；纯视觉 LIBERO-Goal 未见视角成功率 78%，远超多视角基线 50%。**</p>

+ **Anneal: Hand Pose, Camera Trajectory, and Action Language from a Single World Model for Egocentric Video**
[![paper](https://img.shields.io/badge/Arxiv_2612.24-blue)](https://arxiv.org/abs/2612.24835)
![architecture](https://img.shields.io/badge/Anneal_Cosmos3_MoT-red)
![task](https://img.shields.io/badge/Dexterity-magenta)
![organization](https://img.shields.io/badge/Tongji_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://anneal.dex-gem.com)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Anneal 对冻结 15.2B Cosmos 3 世界模型做参数高效适配，单次前向同时输出双手 3D 姿态、公制头部相机轨迹与逐手动作语言，16 秒片段单卡 6.7 s，手部帧准确率近满分并附带 49 段视频的 AnnealBench 基准。**</p>

+ **Benchmarking Embodied Fluid Intelligence**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29393)
![architecture](https://img.shields.io/badge/Flint_Benchmark-red)
![task](https://img.shields.io/badge/Embodied_Agent-magenta)
![organization](https://img.shields.io/badge/Apple-green)
[![project](https://img.shields.io/badge/project-blue)](https://apple-aiml-research.github.io/ml-flint/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Flint 是包含 283 个沉浸式 3D 物理谜题的具身流体智能基准，要求智能体从第一人称视觉推断环境目标并物理操作机关；前沿模型成功率从 25.6% 升至 98.1%，人类平均 92.9%，六个月内失败率降 39 倍。**</p>

+ **MatVLA: Material Knowledge to Action in Vision-Language-Action Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.33-blue)](https://arxiv.org/abs/2612.33271)
![architecture](https://img.shields.io/badge/MatVLA_Force_Map-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/Sookmyung_Women’s_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MatVLA 在 VLA 的 VLM 上以 2,742 物体 5,772 部件的标注数据训练适配器与头，预测部件材质、脆性与质量并转为安全抓取力窗口以引导采样与握力，在 160 个 RoboCasa 场景把冻结 π0.5 无损成功率从 18.1% 提至 61.9%。**</p>

+ **Visual Memory as Evidence: Persistent Task-State Reasoning in World-Action Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.36-blue)](https://arxiv.org/abs/2612.36341)
![architecture](https://img.shields.io/badge/State_WAM_RSR-red)
![task](https://img.shields.io/badge/Manipulation-magenta)
![organization](https://img.shields.io/badge/Nanyang_Technological_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**State-WAM 在 WAM 的视觉 KV 缓存之外增加循环状态推理器，持续整合历史证据与任务状态以调制动作生成；RoboMME 总成功率 53.75% 高于 RTP 的 48.63%，移除该通路降至 41.58%，真实任务平均 61.7%。**</p>

+ **Raiden: Multi-Modal Data Collection and Digital-Twin Policy Evaluation for Bimanual YAMs**
[![paper](https://img.shields.io/badge/Arxiv_2612.36-blue)](https://arxiv.org/abs/2612.36361)
![architecture](https://img.shields.io/badge/Raiden_Digital_Twin-red)
![task](https://img.shields.io/badge/Robot_Learning-magenta)
![organization](https://img.shields.io/badge/Toyota_Research_Institute-green)
[![project](https://img.shields.io/badge/project-blue)](https://raiden.tri.global)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Raiden 开源双臂 YAM 的数据采集、评测工具链及数字孪生 Raiden-Sim，含九个任务各 200 条遥操作演示；3,150 次真实 rollout 显示孪生评测与真机逐任务 Pearson r 达 0.82（分布内）/0.86（分布外）且策略排名一致。**</p>

