<!-- direction: world_model -->

+ **VidPhysOracle: Benchmarking Video World Models Against Physically Grounded Futures**
[![paper](https://img.shields.io/badge/Arxiv_2612.11-blue)](https://arxiv.org/abs/2612.11319)
![architecture](https://img.shields.io/badge/VidPhysOracle_Physics_Oracle_Benchmark-red)
![task](https://img.shields.io/badge/Video_as_World_Model-magenta)
![organization](https://img.shields.io/badge/Shanghai_Jiao_Tong_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://syh555.github.io/VidPhysOracle-project)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**VidPhysOracle 用物理仿真产生的 oracle 轨迹评测视频世界模型，覆盖刚体、软体、液体与气体共 12 个场景族，在相同初始条件下横向评测 7 个开源模型，并用外观变换把仿真视频转成写实画面。**</p>

+ **WorldRehearsal: A Training-Free Agent System for Control and Memory in Video World Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.13-blue)](https://arxiv.org/abs/2612.13168)
![architecture](https://img.shields.io/badge/WorldRehearsal_Training_Free_Agent_Harness-red)
![task](https://img.shields.io/badge/Planning_with_World_Model-magenta)
![organization](https://img.shields.io/badge/Peking_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://worldrehearsal.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**WorldRehearsal 在不训练的前提下把世界推理与持久记忆外置到 agent harness，冻结 5 个视频生成骨干，在 158 个 WBench 任务与 100 个 WorldMark 任务上导航与场景回访一致性大幅提升，而画面质量基本不变。**</p>

+ **Self-Supervised Camera-Controllable World Models with Latent Transform Attention**
[![paper](https://img.shields.io/badge/Arxiv_2612.15-blue)](https://arxiv.org/abs/2612.15909)
![architecture](https://img.shields.io/badge/Latent_Transform_Attention-red)
![task](https://img.shields.io/badge/Latent_Dynamics-magenta)
![organization](https://img.shields.io/badge/Seoul_National_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://joon-stack.github.io/LTA/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Latent Transform Attention 把隐式动作表示成正交矩阵并当作注意力里的相对变换，使复合性从使用方式中自然浮现；视频世界模型在 192 帧超训练视界生成上全面领先，并达到与 SE(3) 位姿条件化相当的水平。**</p>

+ **Think Like Doctor Strange: Marginalizing over Imagined Futures in Latent World-Action Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16972)
![architecture](https://img.shields.io/badge/MIRAI_Latent_World_Action_Model-red)
![task](https://img.shields.io/badge/World_Action_Model-magenta)
![organization](https://img.shields.io/badge/Hong_Kong_Baptist_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MIRAI 是潜在世界动作模型，在约 1,400 小时无动作标签视频上自监督预训练，用 Minimum Bayes Risk 解码在测试时对多个潜在未来做边缘化，LIBERO 平均成功率 98.8%，CALVIN 连续完成数从 3.73 升到 4.34。**</p>

+ **Boosting Driving World Models with LiDAR Supervision**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17126)
![architecture](https://img.shields.io/badge/JoLI_Joint_LiDAR_Image_WorldModel-red)
![task](https://img.shields.io/badge/Driving_Simulation-magenta)
![organization](https://img.shields.io/badge/Valeo.ai-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/stephecw/JoLI)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**JoLI 是首个联合生成 RGB 视频与 LiDAR 深度图的开放驾驶世界模型，用射线式跨模态注意力把 360° LiDAR 当作训练期几何监督，nuScenes 上 FVD 59、平均 ADE 相对最强基线降 43%，并可零样本迁移到其他驾驶数据集。**</p>

+ **Diagnose Before You Distill: Few-Step World-Action Models Without Training**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17052)
![architecture](https://img.shields.io/badge/Few_Step_WAM_Diagnosis-red)
![task](https://img.shields.io/badge/World_Action_Model-magenta)
![organization](https://img.shields.io/badge/Harvard_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Diagnose Before You Distill 把少步世界动作模型的性能损失拆成视频到动作条件失配、单步 CFG 过强与噪声端点速度标定失准三类机制，免训练修正最多挽回 96% 损失，修正后的 LingBot-VA 达 88.6% 成功率并反超蒸馏学生 4.6 分。**</p>

+ **DriveVerse: Agentic Driving World Modeling for Generation, Simulation and Evaluation**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17071)
![architecture](https://img.shields.io/badge/DriveVerse_Agentic_Driving_World_Model-red)
![task](https://img.shields.io/badge/Driving_Simulation-magenta)
![organization](https://img.shields.io/badge/Peking_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DriveVerse 用 VLM 子代理与交通执行层自主构造安全攸关驾驶场景，配合可控多视角视频生成器形成闭环仿真；其 90 个 Waymo 基准场景在 720 次 rollout 中让 8 种策略配置的成功率只有 20%–50%，清楚暴露能力缺口。**</p>

<!-- direction: embodied_ai -->

+ **Agentic Progress Estimation for Robotic Tasks**
[![paper](https://img.shields.io/badge/Arxiv_2612.13-blue)](https://arxiv.org/abs/2612.13848)
![architecture](https://img.shields.io/badge/Agentic_Progress_Estimation-red)
![task](https://img.shields.io/badge/Embodied_Agent-magenta)
![organization](https://img.shields.io/badge/KAIST-green)
[![project](https://img.shields.io/badge/project-blue)](https://mlnha.github.io/agentic-progress-estimation/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Agentic Progress Estimation 用三个现成 VLM 代理分别跟踪夹爪运动、物体状态与物理接触，把进度从单一标量升级为含失败时机、类型与重入点的结构化状态，在 RoboCasa365 上诊断 F1 最多提升 28.5 分，GR00T N1.5 成功率从 24.3% 升至 41.4%。**</p>

+ **SoLO: Single-lookahead Latent Humanoid cOntroller for Robust Trajectory Tracking**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14127)
![architecture](https://img.shields.io/badge/SoLO_Single_Lookahead_Latent_Controller-red)
![task](https://img.shields.io/badge/Humanoid_Control-magenta)
![organization](https://img.shields.io/badge/University_of_Waterloo-green)
[![project](https://img.shields.io/badge/project-blue)](https://yhc-1.github.io/SoLO/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SoLO 在冻结的隐式技能先验之上只用一个前瞻目标驱动人形机器人，用标定多项式把命令速度映射为前瞻距离；50 条赛道、2–5 m/s 下平均 CTE 0.20 m、完成率 90.6%，1,300 条真实篮球轨迹中 96% 落在 1 m 走廊内。**</p>

+ **Follow the BEEP: Belief over Entities for Embodied Spatial Perception**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14252)
![architecture](https://img.shields.io/badge/BEEP_Belief_Over_Entities-red)
![task](https://img.shields.io/badge/Embodied_Agent-magenta)
![organization](https://img.shields.io/badge/Yale_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**BEEP 直接从 RGB 视图预测场景实体位置、尺寸与朝向的度量 3D 分布，连只被部分看见或完全看不见的实体也一并估计；仅用 3D 标注训练就在 13 个基准中的 12 个领先，ReVSI 比最好先前方法高 8.1 分，自建 BEEP-Bench 高 24.9 分。**</p>

+ **RoboEscape: A Physical Escape-Room Benchmark for Diagnosing Dual-System VLAs**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14646)
![architecture](https://img.shields.io/badge/RoboEscape_Dual_System_Diagnostic_Benchmark-red)
![task](https://img.shields.io/badge/Long_Horizon_Task-magenta)
![organization](https://img.shields.io/badge/Seoul_National_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**RoboEscape 在 Isaac Sim 中构造串联的密室逃脱谜题，用替换 System 2 规划器或 System 1 执行器的特权参考把两类失败解耦，并按六条人工评定的难度轴报告；8 个 VLM 规划器中最好的也只解出一道场景，执行器成功率仅 43%–73%。**</p>

+ **FlashVLA: Wiener-Gated Asynchronous Event-VLA for High-Speed, Extreme Low-Light, and 3D Dynamic Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14717)
![architecture](https://img.shields.io/badge/FlashVLA_Wiener_Gated_Event_VLA-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/AstroUp_Lab-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**FlashVLA 把预训练视觉语言骨干锚到 50 Hz 事件体素流，用免场景阈值的 Wiener 可靠性估计自校准 RGB 门控，并实现 10 Hz VLM 与 50 Hz 事件异步控制；高速暗光抓取成功率 92.4±7.3%，0.70 m/s 下 PUMA 仅 4.4±3.8%。**</p>

+ **Expert-Inversion Priors: Where Frozen Flow-Matching Policies Should Begin**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14764)
![architecture](https://img.shields.io/badge/Expert_Inversion_Prior-red)
![task](https://img.shields.io/badge/Diffusion_Policy-magenta)
![organization](https://img.shields.io/badge/Huazhong_University_of_Science_and_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Expert-Inversion Prior 从专家示范反演出的起点学习观察条件先验，用来引导流匹配策略的初始采样而不改动动作生成器；12 个仿真任务上在 FM-UNet 上提升 25.5 与 25.8 个百分点，四个真实任务上提升 27.5 与 25.0 点。**</p>

+ **GeoAlign-WAM: A 4D World Action Model for Generalizable and Robust Robot Manipulation Using Video Foundation Prior**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16256)
![architecture](https://img.shields.io/badge/GeoAlign_WAM_Geometry_Action_Alignment-red)
![task](https://img.shields.io/badge/Manipulation-magenta)
![organization](https://img.shields.io/badge/School_of_Mechanical_and_Aerospace_Engineering_Nanyang_Technological_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://lzrbit.github.io/GeoAlign-WAM/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**GeoAlign-WAM 把机器人基座坐标系下的像素对齐 pointmap 与预训练视频先验编码成可对齐潜网格，用对称的几何—动作对齐损失约束动作专家与辅助动作头；LIBERO 成功率 97.4%、LIBERO-Plus 81.0%，遮挡下相对 Fast WAM 平均高 11.9 个百分点。**</p>

+ **Equations, Not Networks: LLM-Written Robot Models for Data-Efficient Control from One Video**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16265)
![architecture](https://img.shields.io/badge/LLM_Written_Equations_Physics_Model-red)
![task](https://img.shields.io/badge/Physics_Simulator-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Equations, Not Networks 让大模型看一段演示视频后写出机器人紧凑可微的物理方程，用少量真实轨迹标定常数后在该代理模型内训练控制器；6 个任务上中位分数 0.80–1.00，仅需 3.0k–37.5k 个环境步，而真物理里的模型自由强化学习要 88M–610M 步。**</p>

+ **CodeScaff: From Agent-Written Programs to Zero-Shot Mobile Bimanual Visuomotor Policies**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16912)
![architecture](https://img.shields.io/badge/CodeScaff_Program_Scaffold_RL_Teacher-red)
![task](https://img.shields.io/badge/Imitation_Learning-magenta)
![organization](https://img.shields.io/badge/The_University_of_Sydney-green)
[![project](https://img.shields.io/badge/project-blue)](https://123qwedsa123.github.io/CodeScaff/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CodeScaff 把编码代理写出的程序当作强化学习的临时脚手架，教师仅在评论器判断程序动作回报更高时才模仿它；10 个物理随机化仿真任务上教师平均成功率 95.9%、原程序仅 21.9%，学生无需额外训练即可部署到移动双臂真机。**</p>

+ **MiDiVLA: Pretraining Vision-Language-Action Models with Multi-Scale Decoupled Latent Actions from Internet Videos**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16918)
![architecture](https://img.shields.io/badge/MiDiVLA_Multi_Scale_Latent_Actions-red)
![task](https://img.shields.io/badge/Robot_Foundation_Pretraining-magenta)
![organization](https://img.shields.io/badge/School_of_Computer_Science_and_Technology_Harbin_Institute_of_Technology-green)
[![project](https://img.shields.io/badge/project-blue)](https://weiyu0726.github.io/midivla/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MiDiVLA 从互联网视频学习多尺度解耦的隐式动作，用退化约束把时间关键动态集中到最粗尺度、并加时序复合分支；用 EgoDex 预训练后 SimplerEnv 平均成功率从 52.1% 提到 64.6%，四个真实 Franka 任务从 38.7% 提到 61.7%。**</p>

+ **From My Robot to Yours: Turning Local Experience into Transferable Robot Skills**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17072)
![architecture](https://img.shields.io/badge/OpenSauce_Skill_Transfer_Platform-red)
![task](https://img.shields.io/badge/Computer_Use_Embodied-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![project](https://img.shields.io/badge/project-blue)](https://robot-opensauce.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**OpenSauce 把与平台无关的任务技能和平台绑定的环境 MCP 分离，让编码代理蒸馏出的显式技能被另一台机器人适配；8 个仿真平台与 2 种真机上 sim-to-real 成功率从 30.0% 升到 89.4%，适配时间缩短 33.5%–46.5%，成本仅 0.88 美元。**</p>

+ **Real-Time VLAs with World Model Foresight**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17132)
![architecture](https://img.shields.io/badge/WM4VLA_Execution_Aligned_Forecasting-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/Tsinghua_Shenzhen_International_Graduate_School_Tsinghua_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://wm4vla.github.io)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**WM4VLA 让世界模型先预测执行时刻的观测、再由 VLA 规划下一段动作，消除异步动作分块的观测—执行错位；端到端加速把单张 RTX 4090 上的延迟从 4.18 s 降到 31.3 ms，学生宏平均成功率 63.17% 几乎追平 4.18 s 教师的 63.40%。**</p>

+ **PhysHow: Grounding Procedural Knowledge into Physical Experience**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17324)
![architecture](https://img.shields.io/badge/PhysHow_Procedural_To_Physical-red)
![task](https://img.shields.io/badge/Household_Task-magenta)
![organization](https://img.shields.io/badge/Stanford_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**PhysHow 让编码代理把文字操作指南编译成带安全约束的子目标与物理交互规则，并用物理 fail-to-pass 检查反复修改环境；物理有效性超 90%、产出 500 个环境，而六个前沿代理策略的完整任务成功率只有 12.2%–28.9%。**</p>

