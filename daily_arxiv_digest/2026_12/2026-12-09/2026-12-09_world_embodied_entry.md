<!-- direction: world_model -->

+ **SlipWM: A Transmission-Aware World Model for Robotic Colonoscopy**
[![paper](https://img.shields.io/badge/Arxiv_2612.08-blue)](https://arxiv.org/abs/2612.08226)
![architecture](https://img.shields.io/badge/SlipWM_Transmission_Aware_World_Model-red)
![task](https://img.shields.io/badge/World_Model-magenta)
![organization](https://img.shields.io/badge/University_of_Houston-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**面向机器人结肠镜的传动感知世界模型，先由光流与编码器推断隐藏的传动状态，再用两阶段扩散先预测图像运动、再预测尖端轨迹；作为无需 EM 追踪的虚拟传感器，提前一秒预判停滑的 AUC 达 0.93。**</p>

+ **PhotoKoopman-ODE: Photometrically Calibrated Dual-Scale 3D Gaussian World Models for Causal Future Forecasting**
[![paper](https://img.shields.io/badge/Arxiv_2612.08-blue)](https://arxiv.org/abs/2612.08790)
![architecture](https://img.shields.io/badge/PhotoKoopman_ODE_Dual_Scale-red)
![task](https://img.shields.io/badge/Video_Prediction-magenta)
![organization](https://img.shields.io/badge/University_of_Science_and_Technology_of_China-green)
[![project](https://img.shields.io/badge/project-blue)](https://fateaxs.github.io/PhotoKoopman-ODE/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**双尺度 3D 高斯世界模型，用谱有界的 2×2 Real-Schur Koopman 族演化全局运动、用稀疏控制图上的二阶神经 ODE 建模局部形变，22 个场景上取得 22.70 dB PSNR，动力学训练每场景仅 22.3 秒。**</p>

+ **RoboWorld100: Learning and Evaluating Robot World Models from Diverse Play**
[![paper](https://img.shields.io/badge/Arxiv_2612.11-blue)](https://arxiv.org/abs/2612.11069)
![architecture](https://img.shields.io/badge/RoboWorld100_Play_Benchmark-red)
![task](https://img.shields.io/badge/Action_Conditioned_Prediction-magenta)
![organization](https://img.shields.io/badge/Simate-green)
[![project](https://img.shields.io/badge/project-blue)](https://boardersmoved.github.io/roboworld100-page/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**融合人类游戏式数据采集与世界模型训练评测的基准框架，覆盖 10 类交互、104 个任务-平台设置、9 个采集平台与 6 类相机视角，除画质外还用动作一致性与任务进度一致性检验模型是否真的忠实于所给动作。**</p>

+ **Short Hops, Long Plans: Training-Free Long-Horizon Planning with JEPA World Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.11-blue)](https://arxiv.org/abs/2612.11606)
![architecture](https://img.shields.io/badge/Short_Hop_Graph_Planning-red)
![task](https://img.shields.io/badge/Planning_with_World_Model-magenta)
![organization](https://img.shields.io/badge/Tel_Aviv_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**定位并修复了 JEPA 世界模型的长程规划失效：目标从 25 步移远到 50、75 步时成功率由 92% 跌至 31% 与 17%，改用离线数据图上的短跳规划后，训练-free 地把 50 步成功率从 29% 提到 70%。**</p>

+ **Kinodynamic Motion Diffusion via Temporal-Difference Learning**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12040)
![architecture](https://img.shields.io/badge/F2OMO_TD_Motion_Diffusion-red)
![task](https://img.shields.io/badge/Model_Based_RL-magenta)
![organization](https://img.shields.io/badge/FAIR_at_Meta-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用时序差分学习把运动扩散世界模型当作目标条件决策问题的转移，由价值函数承担长程视野并经 Rolling Value Guidance 引导生成；F2OMO 参数量仅为 Ardy 的五分之一、延迟低 20 倍，Unitree G1 平地到达率 94.6%。**</p>

+ **Contact as a Unified World-Model Interface for Humanoid Whole-Body Interaction**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12429)
![architecture](https://img.shields.io/badge/ContactWM_Contact_Token_Interface-red)
![task](https://img.shields.io/badge/World_Model-magenta)
![organization](https://img.shields.io/badge/Singapore_Management_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**以成对接触 token 统一表示环境的世界模型，用可微几何查询在机器人连杆、物体与场景之间找最近表面配对并预判撞击；OmniRetarget 攀爬跟踪成功率 56.0%，远高于高度栅格的 18.4% 与去掉几何的 3.5%。**</p>

+ **DriveMoT: A Mixture of Transformers with Plug-in Visual Experts for Driving World Action Modeling**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12541)
![architecture](https://img.shields.io/badge/DriveMoT_Plug_in_Visual_Expert-red)
![task](https://img.shields.io/badge/World_Action_Model-magenta)
![organization](https://img.shields.io/badge/Uber_AV_Labs-green)
[![project](https://img.shields.io/badge/project-blue)](https://jiamingliu-jeremy.github.io/DriveMoT)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**为面向规划的驾驶世界动作模型加入即插即用的视觉专家，用冻结的 DINOv3 或度量深度教师监督中间未来表示且推理时可整块移除；navhard 上 DriveMoT-DINO 达 41.0 EPDMS，比最强对照 WAM 高 7.6%。**</p>

<!-- direction: embodied_ai -->

+ **Fully autonomous long-horizon robotic in vivo surgery enabled by structural priors and embodied foundation model**
[![paper](https://img.shields.io/badge/Arxiv_2612.09-blue)](https://arxiv.org/abs/2612.09684)
![architecture](https://img.shields.io/badge/SharpSurg_Autonomous_Surgical_System-red)
![task](https://img.shields.io/badge/Long_Horizon_Task-magenta)
![organization](https://img.shields.io/badge/School_of_Advanced_Manufacturing_and_Robotics_Peking_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**首个基于基础模型自主完成长程在体腹腔镜流程的手术系统，结合结构先验任务规划、置信度量化异常管理与呼吸相位条件化 VLA，在 3 头未见活猪上完成 25 子任务胆囊切除并化解全部 41 个术中异常。**</p>

+ **Ego2Multi: Zero-Shot Transfer from Human Egocentric Demonstrations to Multi-View Robot Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.09-blue)](https://arxiv.org/abs/2612.09895)
![architecture](https://img.shields.io/badge/Ego2Multi_Simulation_Replay-red)
![task](https://img.shields.io/badge/Imitation_Learning-magenta)
![organization](https://img.shields.io/badge/Peking_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/LogSSim/Ego2Multi)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**无机器人数据的跨视角迁移框架，把单目人类演示的 3D 手-物轨迹锚定到统一 marker 坐标系后在自建 MuJoCo 场景回放渲染，训练双视角 flow-matching 策略；每任务 50 条人类演示即可在仿真重遮挡下取得 76.6% 成功率。**</p>

+ **ConAct: Contact as Action for Multi-Fingered Robot Hand Policies from Human Videos**
[![paper](https://img.shields.io/badge/Arxiv_2612.09-blue)](https://arxiv.org/abs/2612.09925)
![architecture](https://img.shields.io/badge/ConAct_Contact_Intensity_Action-red)
![task](https://img.shields.io/badge/Dexterity-magenta)
![organization](https://img.shields.io/badge/KAIST-green)
[![project](https://img.shields.io/badge/project-blue)](https://beomjun02.github.io/conact)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把接触强度扩展进点式动作表示的多指手策略：约 100 万条第一视角视频的接触标签自动标注、无需触觉传感器，仅 20 条遥操作演示就把最强基线平均成功率从 17.2% 提到 41.7%，并在部署时无传感器地调整施力。**</p>

+ **Dex-DAgger: Correcting Dexterous Hand Policies with a Compliant Active Leader Glove**
[![paper](https://img.shields.io/badge/Arxiv_2612.10-blue)](https://arxiv.org/abs/2612.10550)
![architecture](https://img.shields.io/badge/Dex_DAgger_Compliant_Glove-red)
![task](https://img.shields.io/badge/Imitation_Learning-magenta)
![organization](https://img.shields.io/badge/NVIDIA-green)
[![project](https://img.shields.io/badge/project-blue)](https://research.nvidia.com/labs/gear/dex-dagger/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**以 16 自由度柔顺主动手套做远程 DAgger 纠正：手套与目标手关节运动学匹配并与运行中策略同步，策略不停机地接收意图与接触两路反馈，6 个真机灵巧手任务上每任务 20 条纠正回合把成功率从 0.29 提到 0.69。**</p>

+ **PhysQuant: A Study of Quantitative Physical Understanding, Control, and Planning in Vision-Language-Action Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.11-blue)](https://arxiv.org/abs/2612.11964)
![architecture](https://img.shields.io/badge/PhysQuant_Quantitative_Benchmark-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/AICV_Lab_University_of_Arkansas-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**面向 VLA 定量物理理解的大规模基准，含 50K 条演示轨迹与 9 个任务族，横跨空间理解、空间控制和长程规划，用参数化生成与域随机化自动采集；评测 7 个 VLA 后最强模型整体成功率也仅 3.6%。**</p>

+ **HumanoidDojo: A Comprehensive Humanoid Loco-Manipulation Benchmark for Whole-Body Coordination and Long-Horizon Tasks**
[![paper](https://img.shields.io/badge/Arxiv_2612.11-blue)](https://arxiv.org/abs/2612.11989)
![architecture](https://img.shields.io/badge/HumanoidDojo_Loco_Manipulation_Benchmark-red)
![task](https://img.shields.io/badge/Humanoid_Control-magenta)
![organization](https://img.shields.io/badge/Harbin_Institute_of_Technology_Shenzhen-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**以真实工作流直接反推任务的人形 loco-操作基准：主集 40 个任务跨三档难度与四个仿真环境，另有 20-DoF 手灵巧操作、触觉与真机设置，并提供 2,800 条全身遥操作演示和分阶段加权的细粒度评测协议。**</p>

+ **Scalable Simulation of Humanoid Walking on Sand with Learned Contact**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12146)
![architecture](https://img.shields.io/badge/NeSC_Learned_Sand_Contact-red)
![task](https://img.shields.io/badge/Physics_Simulator-magenta)
![organization](https://img.shields.io/badge/NVIDIA-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用学习到的接触代理替代粒子模拟的训练方案：NeSC 只读形变沙面高程图、足端侵入几何与近期运动并预测各表面元的抗力上限，在留出 MPM 接触上把归一化 RMSE 从 60.7% 降到 32.1%，策略训练从 120 GPU 小时降到 2 小时。**</p>

+ **Kinex: One Self-Improving Agent for Every Robot**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12448)
![architecture](https://img.shields.io/badge/Kinex_Self_Improving_Harness-red)
![task](https://img.shields.io/badge/Embodied_Agent-magenta)
![organization](https://img.shields.io/badge/Georgia_Institute_of_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**给任意基础模型用的通用可自改进机器人 harness：类型化 ROS 2 设备层、asyncio 执行层与统一世界时钟对齐、渐进披露的技能层，在 RoboDojo 上零样本达 77.4% 成功率且 API 成本低至 4.8 分之一，自改进后升到 79.8%。**</p>

+ **RoboRAS: A Unified Calibration and Domain Randomization System for Zero-Shot Sim-to-Real**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12589)
![architecture](https://img.shields.io/badge/RoboRAS_Posterior_Driven_Calibration-red)
![task](https://img.shields.io/badge/Sim_to_Real-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/Roboparty/RoboRAS)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**打通 Real-to-Sim-to-Real 的标定与域随机化系统：在乘积流形上做 MAP 标定并用二阶矩协方差标定消除后验坍缩，再把标定后验投影成免调参的域随机化分布，使零样本操作成功率达 88%、90% 置信覆盖率从不足 2% 回到 93.3%。**</p>

+ **Structured Experience Distillation for VLA Self-Improvement**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12927)
![architecture](https://img.shields.io/badge/StED_Structured_Experience_Distillation-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/Nanjing_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/NJU-RL/StED)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把搜索经验转为结构化监督的 VLA 自改进框架：用带增强分支探索的 MCTS 采集多样成功行为并记录同状态下的备选动作结果，按动作价值加权蒸馏，EB-Habitat 上提升 27.2 点，真机双臂任务成功率从 38.3% 提到 57.8%。**</p>

+ **Robota-RSI: Toward Unified Harness Pre-Training, Consolidation, and Post-Training for Robot-Use Agents**
[![paper](https://img.shields.io/badge/Arxiv_2612.13-blue)](https://arxiv.org/abs/2612.13193)
![architecture](https://img.shields.io/badge/Robota_RSI_Harness_Evolution-red)
![task](https://img.shields.io/badge/Robot_Foundation_Pretraining-magenta)
![organization](https://img.shields.io/badge/NVIDIA-green)
[![project](https://img.shields.io/badge/project-blue)](https://robota-ai.github.io/robota-rsi/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**自动化机器人 harness 递归自改进的框架：预训练学跨任务共享的策略与工具库，固化成原生技能得到 Robota-Harness，后训练再适配具体任务；34 个 RoboDojo 配置上成功率从 9.1% 提到 49.4%，共同布局上完成时间从 10.12 分钟降到 6.81 分钟。**</p>

+ **Contact-Informed Visuomotor Interface: Learning Force-Vision Fusion in Image Space for Contact-Rich Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.13-blue)](https://arxiv.org/abs/2612.13510)
![architecture](https://img.shields.io/badge/CIVI_Force_to_Image_Renderer-red)
![task](https://img.shields.io/badge/Tactile_Sensing-magenta)
![organization](https://img.shields.io/badge/Northwestern_Polytechnical_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把力与力矩编码进 RGB 观测的接触感知接口：动作监督教师学出接触敏感表示、学生渲染器蒸馏成图像残差并由接触门控控制，同一冻结渲染器可被多种视觉运动策略共享，Weight Sort 上 π0 成功率从 44.5% 提到 79.0%。**</p>

+ **Touch in the Loop: Hierarchical Visuo-Tactile World Action Models for Contact-Rich Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.13-blue)](https://arxiv.org/abs/2612.13532)
![architecture](https://img.shields.io/badge/TouchCompass_Hierarchical_WAM-red)
![task](https://img.shields.io/badge/Action_Chunking-magenta)
![organization](https://img.shields.io/badge/Beihang_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://bl9cksheep.github.io/touch-in-the-loop/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**视触觉闭环方案：TouchAtlas 提供 32,081 条多模态轨迹、覆盖 105 个任务与 26 种接触行为，TouchCompass 用慢速世界动作模型、快触觉纠正与交互状态调制三层闭环，真机平均任务分 73.75、比最强基线高 23 分。**</p>

