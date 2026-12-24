<!-- direction: world_model -->

+ **DR-JEPA: Dead Reckoning with JEPA World Models for Long-Horizon Manipulation under Unreliable Vision**
[![paper](https://img.shields.io/badge/Arxiv_2612.35-blue)](https://arxiv.org/abs/2612.35193)
![architecture](https://img.shields.io/badge/DR_JEPA-red)
![task](https://img.shields.io/badge/JEPA-magenta)
![organization](https://img.shields.io/badge/School_of_Automation_Science_and_Electrical_Engineering_Beihang_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 DR-JEPA：仅 30M 参数轻量 JEPA 世界模型，联合学习前向与逆向动力学构建共享潜在空间，用前向预测器维护信念状态并经新观测校正，按子目标分解长程语言条件任务；每 50 步仅一帧时 LIBERO 平均成功率 75.7%，陈旧相机流下 58.9%，支持缺帧延迟下持续操作。**</p>

+ **MV-JEPA: A World Model for Planning across Observation Conditions**
[![paper](https://img.shields.io/badge/Arxiv_2612.39-blue)](https://arxiv.org/abs/2612.39254)
![architecture](https://img.shields.io/badge/MV_JEPA-red)
![task](https://img.shields.io/badge/JEPA-magenta)
![organization](https://img.shields.io/badge/Hosei_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/Qingfeng-Liu/MV-JEPA)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 MV-JEPA 多视角联合嵌入预测世界模型：对同步多视角轨迹每个时间步做动作条件预测并匹配所有视角的下一状态潜在表示，预测损失精确分解为共识项与成对对齐项；三环境错配观测下平均规划成功率 28.6%（LeWorldModel 1.2%、无跨视角基线 0.6%），18 种组合全面胜出，规划时仅需单视角与一张目标图。**</p>

+ **The Geometry of Action-Induced Change in World Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.39-blue)](https://arxiv.org/abs/2612.39633)
![architecture](https://img.shields.io/badge/L2_WM-red)
![task](https://img.shields.io/badge/World_Model-magenta)
![organization](https://img.shields.io/badge/Pennsylvania_State_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**揭示视觉规划世界模型中动作诱导的潜在响应局部低维且主子空间随物理构型旋转，据此提出 L2WM：残差保留完整潜在状态，将转移分解为历史条件低秩更新子空间与动作条件坐标混合器；四个基准三个种子平均规划成功率 93.3%，较 LeWM 高 10.0 个百分点，平均规划延迟降为原来的 1/9.66。**</p>

+ **Bidirectional Latent World Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.34-blue)](https://arxiv.org/abs/2612.34388)
![architecture](https://img.shields.io/badge/ReWorldModel-red)
![task](https://img.shields.io/badge/Planning_with_World_Model-magenta)
![organization](https://img.shields.io/badge/Humboldt_Universität_zu_Berlin-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/Thiggel/ReWorldModel)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 ReWorldModel，用单一预测器学习正反向时间动力学，规划时从目标反向 rollout 自生成子目标，无需存储观测、距离函数或策略；同预算下反向子目标把 PushT 远距离目标成功率由 45.7% 升至 68.0%、Two-Room 由 51.8% 升至 82.7%，在九室迷宫和 Reacher 上也优于前向规划器。**</p>

+ **Roll-JEPA: Compressing the World Without Losing Control**
[![paper](https://img.shields.io/badge/Arxiv_2612.37-blue)](https://arxiv.org/abs/2612.37438)
![architecture](https://img.shields.io/badge/Roll_JEPA-red)
![task](https://img.shields.io/badge/JEPA-magenta)
![organization](https://img.shields.io/badge/Tianjin_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://teee000.github.io/Roll-JEPA/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 Roll-JEPA：把未来潜在预测分解为按短动作块条件的逐步更新，与动作监督联合优化的端到端 JEPA，无需目标网络或显式防坍缩正则；推理仅 20M 参数，单张 RTX 5090 训练两小时后 40 个 LIBERO 任务成功率 96.7%，DexJoCo 64.3%、RoboTwin 2.0 为 86.3%/83.7%。**</p>

+ **PAVE: Prompt-Aligned Video Exploration via Training-Free Inpainting-to-Video World Model**
[![paper](https://img.shields.io/badge/Arxiv_2612.37-blue)](https://arxiv.org/abs/2612.37847)
![architecture](https://img.shields.io/badge/PAVE-red)
![task](https://img.shields.io/badge/Video_as_World_Model-magenta)
![organization](https://img.shields.io/badge/University_of_Chicago-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出免训练 PAVE 框架，用虚拟 3D 锚点衔接文本引导图像修复与冻结视频世界模型，并把生成观测增量配准到持久全局 3D 地图补齐短程记忆；WorldScore-Static 写实划分上 Object Control 从 53.50 升至 88.12，81 条多段 rollout 显示对象插入与保持提升但照片一致性有所下降。**</p>

+ **ERP-JEPA: A Latent World Model for Planning in Enterprise Software**
[![paper](https://img.shields.io/badge/Arxiv_2612.38-blue)](https://arxiv.org/abs/2612.38630)
![architecture](https://img.shields.io/badge/ERP_JEPA-red)
![task](https://img.shields.io/badge/JEPA-magenta)
![organization](https://img.shields.io/badge/Runtime_Agent_Labs-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/RuntimeAgentlabs/ERP-JEPA)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 ERP-JEPA：面向企业 ERP 软件的动作条件联合嵌入世界模型，同时预测下一页面的潜在表示与数据库隐藏业务状态而不生成文本，并发布含 218,509 条 ERPNext 转移的 ERP-200k 数据集；在四种未见文档类型规划任务上平均选对动作 68.9%、排名正确率 94.8%，远超值预测与 2B 语言模型基线。**</p>

+ **WorldVerse: Any Views To Compose, One World To Traverse**
[![paper](https://img.shields.io/badge/Arxiv_2612.39-blue)](https://arxiv.org/abs/2612.39578)
![architecture](https://img.shields.io/badge/WorldVerse-red)
![task](https://img.shields.io/badge/Video_as_World_Model-magenta)
![organization](https://img.shields.io/badge/School_of_Artificial_Intelligence_University_of_Chinese_Academy_of_Sciences-green)
[![project](https://img.shields.io/badge/project-blue)](https://world-verse.github.io)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出统一视频扩散世界模型 WorldVerse，用逐帧 VAE 潜变量与双向联合注意力自由组合离散、连续与混合视角布局，以按 3D 位姿排序的 RankRoPE 保持轨迹平滑与重访空间记忆，并用点云或 3DGS 统一 3D 渲染引导；适配 4 步自回归流式变体，覆盖单图探索、稀疏视角新视角合成与 3DGS 增强。**</p>

<!-- direction: embodied -->

+ **MirrorMan: Closing the Loop from Monocular Video to Real-Time Humanoid Imitation**
[![paper](https://img.shields.io/badge/Arxiv_2612.34-blue)](https://arxiv.org/abs/2612.34555)
![architecture](https://img.shields.io/badge/MirrorMan-red)
![task](https://img.shields.io/badge/Humanoid_Control-magenta)
![organization](https://img.shields.io/badge/Nanjing_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://yeelou.github.io/MirrorMan-web)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出端到端 MirrorMan 框架，将姿态估计与重定向降级为引导先验，以执行动作与真实人体一致性为单一系统目标，用可微世界模型把视频级梯度闭环回传感知；训练期用足底压力地毯与上肢监督处理歧义，相对两阶段级联摔倒减少 2.6–14 倍，以 30 帧/秒、0.26 秒延迟因果运行并零样本部署于 Unitree G1。**</p>

+ **4DTac: Imagining Touch from Visual Geometry for Contact-Rich Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.36-blue)](https://arxiv.org/abs/2612.36281)
![architecture](https://img.shields.io/badge/4DTac-red)
![task](https://img.shields.io/badge/Tactile_Sensing-magenta)
![organization](https://img.shields.io/badge/Arizona_State_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://haoming99.github.io/4DTac)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 4DTac，把触觉当作 3D 几何：从物体几何与位姿合成伪触觉信号，训练 1.9M 参数轻量渲染器仅凭相机几何与机器人运动学推断，作为 4D 模态接入世界动作模型；无传感器下 UniVTAC 上 flex-π 从 78.8% 升至 82.8%，UR5 真机零样本从 63.3% 升至 73.3%。**</p>

+ **Not Your Average Joe: Role-Guided Robot Acclimation at Deployment**
[![paper](https://img.shields.io/badge/Arxiv_2612.38-blue)](https://arxiv.org/abs/2612.38641)
![architecture](https://img.shields.io/badge/Role_Guided_Acclimation-red)
![task](https://img.shields.io/badge/Embodied_Agent-magenta)
![organization](https://img.shields.io/badge/Stanford_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出「适应期」部署前探索阶段：用机器人角色等粗粒度先验经基础模型推断未来任务涉及物件类别，再以决策加权价值信息量选择勘察地点与保留经验来特化具身规划器而技能策略不变；在约 440,000 次仿真任务评估与 255 次真机试验中，最小仓储预算下任务成功率接近覆盖式探索的三倍。**</p>

+ **ShiftBack: Coordinated Spatial and Visual Correction for Imitation-Learned Robot Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.32-blue)](https://arxiv.org/abs/2612.32225)
![architecture](https://img.shields.io/badge/ShiftBack-red)
![task](https://img.shields.io/badge/Manipulation-magenta)
![organization](https://img.shields.io/badge/National_University_of_Singapore-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/ThoughtToTorque/ShiftBack)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出推理期方法 ShiftBack，从示范夹爪事件提取抓放空间参考，测试用 OWLv2 与标定相机估计位移，再平移机器人起始位姿与第三人称图像，把冻结策略输入拉回训练分布；四个 LIBERO-Pro 套件 OOD 成功率从 16/46/34/7% 升至 74/70/50/17%，真机 Franka 从 0/10 升至 7/10。**</p>

+ **OmniCone: Beyond Dense Depth with Compact Panoramic Geometry for Lightweight Omnidirectional Autonomous Flight**
[![paper](https://img.shields.io/badge/Arxiv_2612.33-blue)](https://arxiv.org/abs/2612.33360)
![architecture](https://img.shields.io/badge/OmniCone-red)
![task](https://img.shields.io/badge/Visual_Navigation-magenta)
![organization](https://img.shields.io/badge/Nanyang_Technological_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://kafeiyin00.github.io/OmniCone/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 OmniCone 框架，用单张紧凑全景自由空间场（每个角锥以序数生存函数给出自由距离界）支撑全向飞行的引导、轨迹生成与验证；四张鱼眼图输入、2.8 GMAC/帧，RK3588 板载 10 Hz 运行，真机最高 3.1 m/s，八个真实场景孪生 160 个闭环任务无碰撞到达率 95.0%，优于七个基线最高的 80.0%。**</p>

+ **Keep-In-Touch (KIT): Preserving Task-Critical Contact in Humanoid Loco-Manipulation Using Generated Human Video**
[![paper](https://img.shields.io/badge/Arxiv_2612.37-blue)](https://arxiv.org/abs/2612.37691)
![architecture](https://img.shields.io/badge/Keep_In_Touch-red)
![task](https://img.shields.io/badge/Humanoid_Control-magenta)
![organization](https://img.shields.io/badge/Stanford_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://hojjunekim.github.io/kit)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 Keep-In-Touch，用生成人类视频中显式表示的身体与物体/地面接触时间和位置，统一引导 3D 重建、带灵巧手的仿人重定向以及基于可微世界模型的策略学习；三项多物体任务各仅从一段生成视频学习，成功率 83.8–92.5%，平均 2.7 GPU 小时每条策略，并在 Unitree G1 真机上演示。**</p>

+ **DexGauge: Benchmarking Dexterous Manipulation Beyond Task Success**
[![paper](https://img.shields.io/badge/Arxiv_2612.38-blue)](https://arxiv.org/abs/2612.38303)
![architecture](https://img.shields.io/badge/DexGauge-red)
![task](https://img.shields.io/badge/Dexterity-magenta)
![organization](https://img.shields.io/badge/LinkerBot_Evolabs-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 DexGauge：面向视觉-触觉-语言-动作策略的灵巧操作仿真基准，含单手控制、双手协调、变形物体三类共七个任务、LinkerHand L20 与 O6 两种手型及 700 条脚本示范；独立评估器度量任务进度与接触力、运动、形变约束违反，并通过触觉开关配对试验揭示任务成功无法区分的策略差异。**</p>

+ **TrackMotif: Compositional Generalization for Visual Navigation on Nano-Quadrotors**
[![paper](https://img.shields.io/badge/Arxiv_2612.38-blue)](https://arxiv.org/abs/2612.38358)
![architecture](https://img.shields.io/badge/TrackMotif-red)
![task](https://img.shields.io/badge/Visual_Navigation-magenta)
![organization](https://img.shields.io/badge/University_of_Illinois_at_Urbana-Champaign-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 TrackMotif：让仅靠机载单目相机与陀螺仪的视觉导航策略在两到三道门的短基元上学习机动，飞行时按赛道布局组合基元并由学习式切换器推进下一道门；在纳米四旋翼上对全部未见赛道完成 40 次真机飞行，190/190 道门通过、速度最高 2.8 m/s，全程机载运行。**</p>

+ **Beyond Representation Collapse: How Action Learning Reshapes JEPA Features for Robot Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.39-blue)](https://arxiv.org/abs/2612.39328)
![architecture](https://img.shields.io/badge/LeWM_ActionHead-red)
![task](https://img.shields.io/badge/Manipulation-magenta)
![organization](https://img.shields.io/badge/Zhejiang_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://oionus.github.io/brc)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**检验 LeWM 的 SIGReg 高斯匹配与有效秩对操控影响，发现更近高斯或更高秩未必带来更好控制，微调保留 SIGReg 反而三次训练全部降低成功率；提出 17M 参数紧凑动作头端到端训练，把 40 个 LIBERO 任务成功率从 54.77% 升至 86.82%，Piper 真机以 101/120 优于基线 83/120。**</p>

+ **SafeRobo: Real-World Data for Training Generalist Robots in Safe Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.35-blue)](https://arxiv.org/abs/2612.35137)
![architecture](https://img.shields.io/badge/SafeRobo-red)
![task](https://img.shields.io/badge/Robot_Foundation_Pretraining-magenta)
![organization](https://img.shields.io/badge/Ant_Group-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 SafeRobo：首个面向机器人操作的真实世界安全数据集，含 500 小时、38,148 条完整轨迹与 14,924 条不同指令，覆盖四类机器人平台及徒手与手持物干扰、非目标障碍回避；配合继续预训练与任务后训练可提升真机安全响应、自主恢复与任务表现，并支持少样本安全适配与跨本体泛化。**</p>

+ **OpenXNav: A Generalist Physical Agent for Any Open-World Navigation**
[![paper](https://img.shields.io/badge/Arxiv_2612.39-blue)](https://arxiv.org/abs/2612.39195)
![architecture](https://img.shields.io/badge/OpenXNav-red)
![task](https://img.shields.io/badge/Visual_Navigation-magenta)
![organization](https://img.shields.io/badge/Shanghai_Jiao_Tong_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://zyt-aim.github.io/OpenXNav)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出通用物理智能体 OpenXNav，无需预定义任务类别或显式子任务分解，以全景观测与机器人位姿历史为上下文、调用数字地图并用像素目标引导运动；在 16 次累计 5.270 km 实地试验中实现夜间借助白天照片导航、自主读站点地图找建筑、穿越楼梯扶梯电梯与乘公交，并完成 1.723 km 室内外送餐。**</p>

