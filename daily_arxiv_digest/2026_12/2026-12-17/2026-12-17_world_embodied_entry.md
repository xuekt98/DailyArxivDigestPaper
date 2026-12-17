<!-- direction: world_model -->

+ **EtherWM: Large Video Models for Minute-Long Robot World Modeling**
[![paper](https://img.shields.io/badge/Arxiv_2612.26-blue)](https://arxiv.org/abs/2612.26939)
![architecture](https://img.shields.io/badge/EtherWM_Motion_Tower_H3-red)
![task](https://img.shields.io/badge/Video_as_World_Model-magenta)
![organization](https://img.shields.io/badge/THU-green)
[![project](https://img.shields.io/badge/project-blue)](https://etherwm.github.io)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**EtherWM 冻结 33B MiniMax-H3 主干，用 Motion Tower 预测潜状态转移与解析去噪校正，在分钟级机器人视频预测末段窗口把 PSNR 提到 20.2 dB，真机轨迹重排成功率较 MiniWorld 高 25 个百分点。**</p>

+ **Operator Language Model: a world model of PDEs with the precision of numerical solvers**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22806)
![architecture](https://img.shields.io/badge/Operator_Language_Model-red)
![task](https://img.shields.io/badge/JEPA-magenta)
![organization](https://img.shields.io/badge/Division_of_Applied_Mathematics_Brown_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**算子语言模型（OLM）以联合嵌入预测架构把 30 类偏微分方程组织进统一算子潜空间，经预测-校正与经典求解器结合把误差最低降到 10^-11，可从文字描述、稀疏测量或样例直接求解。**</p>

+ **Correlation Is Not Agreement: Rethinking World Models as Robot Policy Evaluators**
[![paper](https://img.shields.io/badge/Arxiv_2612.26-blue)](https://arxiv.org/abs/2612.26425)
![architecture](https://img.shields.io/badge/Ego_100k_World_Model-red)
![task](https://img.shields.io/badge/World_Model-magenta)
![organization](https://img.shields.io/badge/Zhejiang_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**TwinTrial 在 Franka DROID 的 419 个真实试次上对照世界模型与真机判定，指出策略排序相关（τ=1）不等于逐条一致：46% 判定错误、成功率低估 43 个百分点，闭环一致率仅 48-52%。**</p>

+ **Planning Far by Imagining Near: Long-Horizon Control with Short-Horizon World Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.20-blue)](https://arxiv.org/abs/2612.20149)
![architecture](https://img.shields.io/badge/Trajectory_Prior_World_Model-red)
![task](https://img.shields.io/badge/Planning_with_World_Model-magenta)
![organization](https://img.shields.io/badge/Rutgers_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**TP-WM 用去噪先验想象中间子目标与未来关键帧，引导短时程世界模型规划长时程任务，三个导航与操作基准平均成功率 70.3%，每任务 4-5 条示范即可达 59.5-75.6%。**</p>

+ **Contact-Aware Neural Reduced Dynamics for Robot Policy Learning**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21354)
![architecture](https://img.shields.io/badge/Contact_Aware_NRD-red)
![task](https://img.shields.io/badge/Learned_Simulator-magenta)
![organization](https://img.shields.io/badge/Department_of_Mechanical_Engineering_University_of_Wisconsin-Madison-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**接触感知神经约化动力学把仿真器蒸馏为自由运动、接触识别、速度修正三网络模型，256 个 MuJoCo 开发任务解出 251-253 个，真机视觉策略 50 次试验成功 36 次，四足沙地行走也更快。**</p>

+ **GaLaDrive: An Efficient World-Action Model in Semantic Gaussian Latent Space**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22137)
![architecture](https://img.shields.io/badge/GaLaDrive_Semantic_Gaussian_WAM-red)
![task](https://img.shields.io/badge/World_Action_Model-magenta)
![organization](https://img.shields.io/badge/The_University_of_Tokyo-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**GaLaDrive 在 3D 语义高斯潜空间用 Mixture-of-Transformers 联合建模世界动态与驾驶动作，仅 421M 在线参数便在 NAVSIM v2 Navtest 与 Navhard 上取得 90.0 与 36.7 EPDMS。**</p>

+ **Drift-JEPA: Drift-Aware Joint-Embedding Predictive World Models for Long-Horizon Visual Planning**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22331)
![architecture](https://img.shields.io/badge/Drift_JEPA-red)
![task](https://img.shields.io/badge/JEPA-magenta)
![organization](https://img.shields.io/badge/The_Hong_Kong_University_of_Science_and_Technology_Guangzhou-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Drift-JEPA 用漂移经验池与漂移风险估计器训练潜世界模型以抵消自回归推理漂移，六任务平均规划成功率 69.9%，分别超出 JEPA-WM 与 DINO-WM 22.2 和 29.2 个百分点。**</p>

+ **360°-JEPA: Latent Prediction Is All You Need**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22573)
![architecture](https://img.shields.io/badge/360_JEPA-red)
![task](https://img.shields.io/badge/JEPA-magenta)
![organization](https://img.shields.io/badge/Wuhan_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://deepcybo-physai.github.io/360-JEPA)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**360°-JEPA 用沿对齐物理射线的潜预测目标适配未改动预训练编码器，85k 张全景单遍仅需 1.5 GPU 小时，DINOv3-L 深度精度提升超 10 分，16 个骨干中 15 个受益并发布 360RepBench。**</p>

<!-- direction: embodied -->

+ **WAIM: Scaling Cross-Embodiment Manipulation with World Action Image Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.26-blue)](https://arxiv.org/abs/2612.26898)
![architecture](https://img.shields.io/badge/World_Action_Image_Models-red)
![task](https://img.shields.io/badge/Manipulation-magenta)
![organization](https://img.shields.io/badge/National_University_of_Defense_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**WAIM 把末端位姿与夹爪状态渲染为动作图像，与未来 RGB 观测一起由预训练视频扩散骨干联合预测，约 7,000 小时跨具身数据训练后在真机平均成功率高 π0.5 10.84 个百分点。**</p>

+ **CoMaR: Collecting Contact Map Representation for Cross-Embodiment Dexterous Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22294)
![architecture](https://img.shields.io/badge/Contact_Map_Representation-red)
![task](https://img.shields.io/badge/Dexterity-magenta)
![organization](https://img.shields.io/badge/BrainCo-green)
[![project](https://img.shields.io/badge/project-blue)](https://zuozuojia.github.io/comar)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CoMaR 用头部相机系下带时间的 3D 接触位置、法向与力作为形态无关接口，可穿戴系统接触点误差 5.26 mm、75 项任务成功率 98.5%，采集比遥操作快 4.4 倍并开源约 100 小时数据。**</p>

+ **LinkAgent 1.0: Bridging Continuous Human-Robot Interaction and Long-Horizon Embodied Task Execution**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22771)
![architecture](https://img.shields.io/badge/LinkAgent_Omni_Task-red)
![task](https://img.shields.io/badge/Long_Horizon_Task-magenta)
![organization](https://img.shields.io/badge/AGIBOT-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**LinkAgent 1.0 是具身多智能体框架，用 Omni Agent 归属多用户需求、Task Agent 以分层任务图执行长时程任务，FDB v3 得 79.12%、RealTalk-CN 时序召回 85.00%，并部署于真机 AgiBot A3 Ultra。**</p>

+ **Playing to Their Strengths: Matching Task Objectives to Humanoid Motion-Tracker Capabilities**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22832)
![architecture](https://img.shields.io/badge/MATCHA_Tracker_Scheduler-red)
![task](https://img.shields.io/badge/Humanoid_Control-magenta)
![organization](https://img.shields.io/badge/Amazon_FAR_Frontier_AI_&_Robotics-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MATCHA 把任务目标编码为四项权重，按机器人状态在冻结运动跟踪器间切换并回退参考起点，长任务完成率 IsaacSim 84.1%、MuJoCo 68.5%，真机 G1 30 次在线运行完成 28 次。**</p>

+ **CR-Grasp: Dexterous Grasp Optimization via Differentiable Contact Refinement**
[![paper](https://img.shields.io/badge/Arxiv_2612.23-blue)](https://arxiv.org/abs/2612.23841)
![architecture](https://img.shields.io/badge/CR_Grasp-red)
![task](https://img.shields.io/badge/Dexterity-magenta)
![organization](https://img.shields.io/badge/School_of_Instrument_Science_and_Engineering_Southeast_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CR-Grasp 是免训练灵巧抓取优化框架，利用执行中二值接触反馈经正运动学构造可微目标优化腕位姿与关节角，真机成功率较开环提升 34.7-39.3 个百分点，换手后从 55.7% 升至 90.0%。**</p>

+ **INVAR: Randomization-Invariant Visual Representations for Zero-Shot Sim-to-Real**
[![paper](https://img.shields.io/badge/Arxiv_2612.23-blue)](https://arxiv.org/abs/2612.23888)
![architecture](https://img.shields.io/badge/INVAR-red)
![task](https://img.shields.io/badge/Sim_to_Real-magenta)
![organization](https://img.shields.io/badge/Amazon_FAR-green)
[![project](https://img.shields.io/badge/project-blue)](https://xinyunsunshine.github.io/INVAR/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**INVAR 利用仿真同一状态配对渲染做自蒸馏得到随机化不变视觉编码器，无需真实图像；冻结编码器后零样本真机迁移将灵巧操作成功率从 0.30 提到 0.61、平行夹爪从 0.32 提到 0.65。**</p>

+ **Cosmos-Latent-Policy: Video Foundation Model is Action Policy Learner in Latent Space**
[![paper](https://img.shields.io/badge/Arxiv_2612.23-blue)](https://arxiv.org/abs/2612.23913)
![architecture](https://img.shields.io/badge/Cosmos_Latent_Policy-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/NVIDIA-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Cosmos-Latent-Policy 用约 1M 参数的可学习查询搭起冻结视频世界模型推理器与生成器间的潜网关，不生成视频即可输出动作，9B 参数胜 16B 基座，LIBERO 99.1%、真机平均 81.0%。**</p>

+ **STAR: Stratified Invariance and Action Refinement Empower Tiny Policies to Rival Billion-Parameter VLAs**
[![paper](https://img.shields.io/badge/Arxiv_2612.23-blue)](https://arxiv.org/abs/2612.23995)
![architecture](https://img.shields.io/badge/STAR-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/Hunan_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://hnu-zlab.github.io/STAR/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**STAR 用干净示范自蒸馏对齐损坏视图并细化动作块，STAR-0.5M 仅 0.59M 参数、4.28 ms 即达 96.45% 干净与 65.95% LIBERO-Plus 成功率，参数量比十亿级 VLA 少近 13,000 倍。**</p>

+ **ARISE: Rehearsing Robot Actions with a Self-Evolving Stage-Structured Skill Tree**
[![paper](https://img.shields.io/badge/Arxiv_2612.24-blue)](https://arxiv.org/abs/2612.24235)
![architecture](https://img.shields.io/badge/ARISE-red)
![task](https://img.shields.io/badge/Manipulation-magenta)
![organization](https://img.shields.io/badge/Fudan_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ARISE 在执行前让 VLM 借图像与 3D 点查询预演 TCP 轨迹，用自演进的阶段结构化技能树组织修订；三轮自改进后 RoboTwin 2.0 Hard 达 94.2%、RoboDojo 达 58.1%，技能树词数仅扁平提示的 42%。**</p>

+ **Knowing Where to Go: Generalizing Mobile Manipulation to Unseen Environments from a Single Video**
[![paper](https://img.shields.io/badge/Arxiv_2612.24-blue)](https://arxiv.org/abs/2612.24470)
![architecture](https://img.shields.io/badge/Hierarchical_Spatial_Guidance-red)
![task](https://img.shields.io/badge/Mobile_Manipulation-magenta)
![organization](https://img.shields.io/badge/Georgia_Institute_of_Technology-green)
[![project](https://img.shields.io/badge/project-blue)](https://pairlab.github.io/know-where-to-go)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**该方法仅凭一段新环境视频导览与显式 3D 结构预测为冻结 VLA 推断子任务和导航目标位置，十个移动操作任务最难未见布局上把 XR-1 成功率从 4.0% 提到 18.5%，放置率从 19.5% 提到 49.6%。**</p>

+ **Camera is All You Need: Teaching VLA Contact-rich Manipulation without Force Sensors**
[![paper](https://img.shields.io/badge/Arxiv_2612.24-blue)](https://arxiv.org/abs/2612.24864)
![architecture](https://img.shields.io/badge/ExTra-red)
![task](https://img.shields.io/badge/Manipulation-magenta)
![organization](https://img.shields.io/badge/Lund_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ExTra 从柔顺臂示范中命令与到达位置的接触偏移出发，用外部关节力矩估计预测接触残差，无需力传感器即在四项真机接触密集任务把 π0.5 成功率从 40% 提到 85%。**</p>

+ **EgoTrack: Learning Humanoid Loco-Manipulation from Human Egocentric Demonstrations**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25410)
![architecture](https://img.shields.io/badge/EgoTrack-red)
![task](https://img.shields.io/badge/Humanoid_Control-magenta)
![organization](https://img.shields.io/badge/Zhejiang_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**EgoTrack 用 308K 渲染第一视角 episode 预训练 6B 世界-动作模型，经迭代学习控制仿真回放和少量遥操作适配，在 Unitree G1 三项真机任务上取得 63.2% 平均过程成功率，遥操作为 32.9%。**</p>

+ **Web-VLA: Pretraining Generalist Vision-Language-Action Models on In-the-Wild Internet Videos**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25745)
![architecture](https://img.shields.io/badge/Web_VLA-red)
![task](https://img.shields.io/badge/Robot_Foundation_Pretraining-magenta)
![organization](https://img.shields.io/badge/Peking_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://fffstrong.github.io/Web-VLA/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Web-VLA 从 1.5M 小时野生互联网视频蒸馏出 85K 小时带显式动作监督的预训练数据，经三阶段训练在 RoboTwin 2.0 C2R 取得 76.22% 平均成功率，真机分布外评测优于 π0.5。**</p>

+ **Demonstration-Free VLA Adaptation by Inferring Actions from Task-Agnostic Probing**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25949)
![architecture](https://img.shields.io/badge/ProBE-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/Seoul_National_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://donghyun1228.github.io/projects/probe/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ProBE 通过任务无关探测运动让 VLA 用同一动作专家学逆动力学，并以任务保持的分层正则约束更新，无演示即把 LIBERO 六种配置变化平均成功率从 54.0% 提到 87.7%、真机 UR10e 从 54.2% 提到 92.4%。**</p>

+ **HOI2ROI: Toward Reliable Indoor Humanoid Loco-Manipulation from Generated Human-Object Interaction**
[![paper](https://img.shields.io/badge/Arxiv_2612.26-blue)](https://arxiv.org/abs/2612.26246)
![architecture](https://img.shields.io/badge/HOI2ROI-red)
![task](https://img.shields.io/badge/Humanoid_Control-magenta)
![organization](https://img.shields.io/badge/German_Research_Center_for_Artificial_Intelligence_DFKI-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**HOI2ROI 保持生成式人-物交互规划器冻结，用在线潜转向与缺陷感知增强微调 SONIC 跟踪器，在 HOI2ROI-Bench 346 项任务中把拾取成功率从 0% 提到 88.7%/87.1%，真机 G1 达 88.3%。**</p>

+ **InSpatio-R2S2R: An Open-Source Real-to-Sim-to-Real System for Learning Robot Manipulation from Simulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21930)
![architecture](https://img.shields.io/badge/InSpatio_R2S2R-red)
![task](https://img.shields.io/badge/Sim_to_Real-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/inspatio/InSpatio-R2S2R)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**InSpatio-R2S2R 是开源 real-to-sim-to-real 系统，自动标定工位孪生并把照片转为物理校验仿真资产，三类策略零真机示范部署于双机械臂，并开源 1,000 多个仿真商品资产。**</p>

+ **LIBERO-Belt: Benchmarking Vision-Language-Action Models When the World Keeps Moving**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25945)
![architecture](https://img.shields.io/badge/LIBERO_Belt-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/Physical_Intelligence_Lab_LG_AI_Research-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**LIBERO-Belt 沿移动物体与重复次数两条时间轴扩展 LIBERO 并把实测推理延迟计入仿真时间，评测显示第二帧输入收益最大、延迟会改变排名，双差分通道 πΔ 平均领先最强基线 13.7 个百分点。**</p>

+ **World-Model-Based System Identification and Adaptive Humanoid Control**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25700)
![architecture](https://img.shields.io/badge/WMsysID-red)
![task](https://img.shields.io/badge/Humanoid_Control-magenta)
![organization](https://img.shields.io/badge/Foundation_Future_Industries_Inc.-green)
[![project](https://img.shields.io/badge/project-blue)](https://wenxichen2746.github.io/WMsysID/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**WMsysID 以可微世界模型的多步预测误差梯度做系统辨识，可扩展至 94 个域随机化参数，65 个参数联合估计误差 0.073，真机借助不确定度细化把不必要踏步从 24.9% 降到 5.9%。**</p>

+ **ADAPT-M: Adaptive Observation-Conditioned Priors for Multi-Task Robotic Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25728)
![architecture](https://img.shields.io/badge/ADAPT_M-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/Department_of_Computer_Science_Rutgers_University-New_Brunswick-green)
[![project](https://img.shields.io/badge/project-blue)](https://ru-arcl.github.io/ADAPT-M/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ADAPT-M 把 ACT 式 CVAE 动作头的固定潜先验换成由部署观测预测的自适应先验，仅此一步将 LIBERO 与 RoboTwin2.0 的 SFT 成功率提到 97.5% 和 65.8%，残差细化后达 98.6% 与 79.5%。**</p>

+ **Narcissus: Any-Video, Any-Robot Real-to-Sim for Sim-to-Real Agent Evolution**
[![paper](https://img.shields.io/badge/Arxiv_2612.26-blue)](https://arxiv.org/abs/2612.26114)
![architecture](https://img.shields.io/badge/Narcissus-red)
![task](https://img.shields.io/badge/Sim_to_Real-magenta)
![organization](https://img.shields.io/badge/NVIDIA-green)
[![project](https://img.shields.io/badge/project-blue)](https://jin-cao-tma.github.io/narcissus/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Narcissus 是开源任意视频、任意机器人 real-to-sim 框架，解耦物理与路径追踪光学并统一求解刚体与可变形体，在双臂 YAM 上失败驱动规则演化解成整板拼图，校准一次即迁移五个未见布局且零安全停机。**</p>

+ **You Only Denoise Once: $L_1$ Fine-Tuning for One-Step Action Prediction in World Action Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.27-blue)](https://arxiv.org/abs/2612.27170)
![architecture](https://img.shields.io/badge/L1FT-red)
![task](https://img.shields.io/badge/Policy_Diffusion-magenta)
![organization](https://img.shields.io/badge/UCSD-green)
[![project](https://img.shields.io/badge/project-blue)](https://haodong2000.github.io/L1FT)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**L1FT 用示范动作块上的 L1 损失把预训练世界-动作模型从迭代动作去噪改为一步预测，RoboTwin 2.0 上较原生一步去噪提升 22.2/57.4/24.6 个百分点，较原多步策略加速 3.3~4.3 倍。**</p>

