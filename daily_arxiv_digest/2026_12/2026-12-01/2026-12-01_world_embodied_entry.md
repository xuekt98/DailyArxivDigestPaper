<!-- direction: world_model -->

+ **Predicting Sight and Sound for Audio-Visual Perception, World Modeling and Intuitive Physics**
[![paper](https://img.shields.io/badge/Arxiv_2611.37-blue)](https://arxiv.org/abs/2611.37579)
![architecture](https://img.shields.io/badge/jep_av_world_model-red)
![task](https://img.shields.io/badge/JEPA-magenta)
![organization](https://img.shields.io/badge/Meta_Superintelligence_Labs-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/facebookresearch/jep-av)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**JEP-AV 用单个 transformer 在共享时间轴上编码视频与音频，以 ProtoLoss 在 token 与 500 ms chunk 级预测教师原型；其上的 AVJ-WM 在 AVNav-Bench 取得 39.6% 与 19.1% 的图像与声音目标成功率，并推出必须跨模态才能解的 IntPhys-X 基准。**</p>

+ **LeMémoire: Memory-Conditioned JEPA World Models for Planning in Changing Worlds**
[![paper](https://img.shields.io/badge/Arxiv_2611.38-blue)](https://arxiv.org/abs/2611.38780)
![architecture](https://img.shields.io/badge/memory_conditioned_jepa_predictor-red)
![task](https://img.shields.io/badge/Planning_with_World_Model-magenta)
![organization](https://img.shields.io/badge/Concordia_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://sadmanpinon.github.io/lememoire/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**LeMémoire 让 JEPA 预测器读取跨 episode 保留的自身转移记忆，推断当前世界的动力学编码，测试时只写记忆不改任何权重；在 PushT 上把训练范围外成功率从 50% 提到 72%，未见动力学再提升 18 个点，并优于 test-time training。**</p>

+ **Recursive Self-Models for Efficient and Long-Horizon JEPA Planning**
[![paper](https://img.shields.io/badge/Arxiv_2611.39-blue)](https://arxiv.org/abs/2611.39342)
![architecture](https://img.shields.io/badge/recursive_self_model_planner-red)
![task](https://img.shields.io/badge/Planning_with_World_Model-magenta)
![organization](https://img.shields.io/badge/New_York_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**RS-JEPA 把分层规划的上层从「抽象动作下的世界演化」改成「自己下层规划器追 subgoal 时的落点」，只用真实执行轨迹与事后重标注训练；每个套件约 1 万次自我改进后 LIBERO-Long 达 50.7%，模型评估次数比 V-JEPA 2-AC 少约 44 倍。**</p>

+ **Planning as Likelihood Evaluation: A Score-Based Theory of Joint-Embedding World Models**
[![paper](https://img.shields.io/badge/Arxiv_2611.39-blue)](https://arxiv.org/abs/2611.39990)
![architecture](https://img.shields.io/badge/score_based_likelihood_planning-red)
![task](https://img.shields.io/badge/Planning_with_World_Model-magenta)
![organization](https://img.shields.io/badge/New_York_University_Abu_Dhabi-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**S-JEPA 把联合嵌入世界模型的规划改写为似然评估：去噪分数匹配下的训练能量即目标处的负对数似然上界，每个候选只前向一次、不做 rollout 也不用手写距离；在 CALVIN 验证窗口上从指令出发完成 63%，真机 100 次试验完成 85 到 94 次。**</p>

+ **Elucidating the Design Space of End-to-end Latent Representation Learning in World Action Models**
[![paper](https://img.shields.io/badge/Arxiv_2611.41-blue)](https://arxiv.org/abs/2611.41351)
![architecture](https://img.shields.io/badge/end_to_end_latent_wam-red)
![task](https://img.shields.io/badge/World_Action_Model-magenta)
![organization](https://img.shields.io/badge/Tsinghua_University-green)
[![project](https://img.shields.io/badge/project-blue)](http://e2ewam.github.io)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**E2EWAM 把世界动作模型的潜空间与策略感知一起端到端学习，论文发现通用视觉表示里的抗坍塌手段不够用：端到端训练会产生「慢特征捷径」侵蚀操作所需的时间动态；修正后 1.6B 模型在 LIBERO-Plus 达 84.46%、RoboTwin 2.0 随机化场景达 56.78%。**</p>

+ **World-R0: A Unified Representation for World Modeling**
[![paper](https://img.shields.io/badge/Arxiv_2611.37-blue)](https://arxiv.org/abs/2611.37003)
![architecture](https://img.shields.io/badge/causal_world_representation-red)
![task](https://img.shields.io/badge/World_Model-magenta)
![organization](https://img.shields.io/badge/Ke_Holdings_Inc.-green)
[![project](https://img.shields.io/badge/project-blue)](https://xmw666.github.io/world-r0-pages/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**World-R0 用非对称蒸馏把双向 V-JEPA2.1 的时空先验与逐帧 DINOv3 的细粒度语义蒸进只读当前与过去帧的因果编码器，成为视频、动作与 3D 场景生成的统一接口；视频 gFVD 达 114.96/66.07/51.51，LIBERO 平均成功率 97.75%。**</p>

+ **SE-JEPA: Self-Evolving Latent World Models**
[![paper](https://img.shields.io/badge/Arxiv_2611.39-blue)](https://arxiv.org/abs/2611.39434)
![architecture](https://img.shields.io/badge/self_evolving_latent_world_model-red)
![task](https://img.shields.io/badge/JEPA-magenta)
![organization](https://img.shields.io/badge/Tongji_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://celveen.github.io/SE-JEPA-Page/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SE-JEPA 把部署经验沉淀为可复用的预测知识：快速 episode 内适应与慢速跨 episode 巩固解耦，轨迹被自动归入预测域并各自训练慢速预测器；相对 AdaJEPA 在未见形状与视觉偏移上提升 15 到 19 个点，重复目标流在线成功率从 65.3% 升到 75.5%。**</p>

+ **ActTrail: Action-Faithful Video World Modeling with Predicted Point Trajectories**
[![paper](https://img.shields.io/badge/Arxiv_2611.40-blue)](https://arxiv.org/abs/2611.40621)
![architecture](https://img.shields.io/badge/action_guided_point_trajectory-red)
![task](https://img.shields.io/badge/Video_Prediction-magenta)
![organization](https://img.shields.io/badge/University_of_Science_and_Technology_of_China-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ActTrail 从初始 RGB 图像与动作序列预测稠密 2D 点的累积位移，把低维控制转成显式多步运动引导并写回视频扩散 transformer 的潜时间片；BridgeData V2 上平均累积位移误差比 DreamDojo 低 42.4%，真机 52 次试验的成败判断一致率达 94.2%。**</p>

+ **Four Logged Interactions for Control of New Shapes: A Frozen Vision-Language Model Meets Latent World Models**
[![paper](https://img.shields.io/badge/Arxiv_2611.41-blue)](https://arxiv.org/abs/2611.41017)
![architecture](https://img.shields.io/badge/practice_record_frozen_vlm-red)
![task](https://img.shields.io/badge/World_Model-magenta)
![organization](https://img.shields.io/badge/Sun_Yat-sen_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/HCPLab-SYSU/PREP)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**PREP 把四段已记录的动作序列改造成带结果反馈的预测问答记录并冻结，复用同一个冻结 VLM 直接做目标图像控制；350 个 PushObj episode 上成功率从 12.9% 提到 65.4%，在三个未见过形状上仍有 62.7%，而用 2 万条轨迹训练的潜世界模型只有 14.7% 到 28.7%。**</p>

<!-- direction: embodied_ai -->

+ **Reinforcement Learning for VLAs Requires Updating Only a Single Layer**
[![paper](https://img.shields.io/badge/Arxiv_2611.37-blue)](https://arxiv.org/abs/2611.37735)
![architecture](https://img.shields.io/badge/single_layer_vla_online_rl-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/Peking_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文系统研究在线 RL 到底要放开多少 VLA 容量：在五个 LIBERO 任务上只更新 π0.5 的一个动作专家层就达到与全量微调相当的最终成功率，三个真机精密操作任务上每任务 30/30 成功；局部更新还会引起下游冻结层的注意力再分配。**</p>

+ **Metric-VLA: Closing the Loop Between 3D Object Pose and Action**
[![paper](https://img.shields.io/badge/Arxiv_2611.37-blue)](https://arxiv.org/abs/2611.37830)
![architecture](https://img.shields.io/badge/metric_vla_pose_loop-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/Technical_University_of_Munich-green)
[![project](https://img.shields.io/badge/project-blue)](https://colin-de.github.io/Metric-VLA/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Metric-VLA 把 3D 物体位姿接进 VLA 回路：目标推理器把指令翻译成 3D 目标位姿，两个位姿 token 提供当前位姿与剩余残差，动作块执行后由无 CAD 跟踪器更新；LIBERO-Pose 总体成功率从 17.4% 提到 71.3%，真机 ROP 从 24.0% 提到 72.7%。**</p>

+ **$\nabla$PO: Ultra-Efficient Policy Optimization Through Environment Gradients**
[![paper](https://img.shields.io/badge/Arxiv_2611.39-blue)](https://arxiv.org/abs/2611.39503)
![architecture](https://img.shields.io/badge/nabla_po_env_gradient_opt-red)
![task](https://img.shields.io/badge/Humanoid_Control-magenta)
![organization](https://img.shields.io/badge/UC_Davis-green)
[![project](https://img.shields.io/badge/project-blue)](https://sailab.ai/nablapo/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**∇PO 用一阶梯度替代 PPO 的零阶估计，配合自研 GPU 物理引擎 NablaEngine 计算精确 MuJoCo 接触伴随（比 MuJoCo Warp 快 8 到 12 倍）；单卡 1.5 分钟达到 6 小时 PPO 的平台回报，40 段 LAFAN1 动作的渐近回报 0.929 对 0.890 且零摔倒。**</p>

+ **FreeAct: Demonstration-Free Robot Adaptation via Action-Grounded Generated Videos**
[![paper](https://img.shields.io/badge/Arxiv_2611.40-blue)](https://arxiv.org/abs/2611.40406)
![architecture](https://img.shields.io/badge/latent_action_grounded_video-red)
![task](https://img.shields.io/badge/Sim_to_Real-magenta)
![organization](https://img.shields.io/badge/BNRist_Department_of_Computer_Science_and_Technology_Tsinghua_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://freeact.pages.dev)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**FreeAct 免示范地把生成视频转为物理上有依据的监督：先从多实验室机器人视频学离散潜动作空间，并与相机系末端执行器 SE(3) 运动及夹爪状态对齐，再据此为生成的目标域视频打伪标签；仅用生成视频把预训练 VLA 成功率从 2% 提到 57%，自我进化后达 74%。**</p>

+ **RoboPSer: Reliable and Diverse Robotic Pen Spinning via Guided Model-to-Policy Refinement**
[![paper](https://img.shields.io/badge/Arxiv_2611.41-blue)](https://arxiv.org/abs/2611.41908)
![architecture](https://img.shields.io/badge/guided_model_to_policy_refine-red)
![task](https://img.shields.io/badge/Dexterity-magenta)
![organization](https://img.shields.io/badge/Tsinghua_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://robopser.pages.dev/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**RoboPSer 用三阶段引导式模型到策略精修把笔旋转技能从零成功率推到可靠执行：离线人工指导定位接触偏差、物理试验优化得到初始成功轨迹、混合仿真器提供精修底座，最后真机残差强化学习直接优化；十个任务各 50 次试验的平均成功率从 0% 升到 98%。**</p>

+ **TEEM: Task-Guided Event Evidence Memory for Long-Horizon Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2611.37-blue)](https://arxiv.org/abs/2611.37109)
![architecture](https://img.shields.io/badge/task_guided_event_evidence_memory-red)
![task](https://img.shields.io/badge/Long_Horizon_Task-magenta)
![organization](https://img.shields.io/badge/Fudan_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**TEEM 用子任务关联目标引导采样任务相关的视觉证据：VLM 规划器先拆出有序的子任务目标与证据描述，执行时以运动显著度、目标条件视觉质量与时间稳定性选出每个计划节点的代表帧并送入策略自带记忆通道；LIBERO-Long 平均成功率从 90.0% 升到 91.8%。**</p>

+ **DFM-WAM: Discrete Flow Matching World-Action Models from Pretraining to Post-Training**
[![paper](https://img.shields.io/badge/Arxiv_2611.39-blue)](https://arxiv.org/abs/2611.39651)
![architecture](https://img.shields.io/badge/discrete_flow_world_action_model-red)
![task](https://img.shields.io/badge/Robot_Foundation_Pretraining-magenta)
![organization](https://img.shields.io/badge/Shanghai_Jiao_Tong_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DFM-WAM 把世界动作模型整体离散化：1.7B 离散流匹配视频专家加 0.6B 动作专家共 2.3B 参数，在 5.579 亿训练窗口上联合预训练；无具身预训练即在 LIBERO 达 95.35%，具身预训练后 RoboTwin 2.0 五十任务 Full 为 91.47%，在线 RL 再推到 99.7%。**</p>

+ **WorldAug: Augmenting Robot Demonstrations through Physical-World Randomization and Controlled Perturbations**
[![paper](https://img.shields.io/badge/Arxiv_2611.40-blue)](https://arxiv.org/abs/2611.40282)
![architecture](https://img.shields.io/badge/physical_demonstration_augmentation-red)
![task](https://img.shields.io/badge/Imitation_Learning-magenta)
![organization](https://img.shields.io/badge/College_of_Information_Sciences_and_Technology_Pennsylvania_State_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**WorldAug 把一条验证过的种子演示变成可重复的物理数据生成流程：Doer 机器人带受控扰动执行任务并复位目标，Randomizer 机器人逐步加入并挪动干扰物，八个种子演示产出 480 个额外回合；微调 π0.5 后目标位置变化下成功率从 8.33% 升到 95.83%，11 个干扰物时从 4.17% 升到 66.67%。**</p>

+ **CaAP: Code as Adaptive Policies for Cold-Start Robot Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2611.40-blue)](https://arxiv.org/abs/2611.40563)
![architecture](https://img.shields.io/badge/code_as_adaptive_policy-red)
![task](https://img.shields.io/badge/Manipulation-magenta)
![organization](https://img.shields.io/badge/Harbin_Institute_of_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CaAP 让生成的程序掌握自己的执行：trial 内用自适应过程监控决定何时观测、用可继承交接在前提失效时挂起并保留现场，trial 间把成败沉淀为声明式经验与可复用工具；LIBERO-PRO 六十任务零样本平均成功率 53.9%，每任务 15 次在线适应后升到 73.1%。**</p>

+ **DemoFlow: From One Demonstration to Unseen Interactions via 3D Flow**
[![paper](https://img.shields.io/badge/Arxiv_2611.40-blue)](https://arxiv.org/abs/2611.40688)
![architecture](https://img.shields.io/badge/flow_edited_one_shot_imitation-red)
![task](https://img.shields.io/badge/Imitation_Learning-magenta)
![organization](https://img.shields.io/badge/Korea_Institute_of_Science_and_Technology_KIST-green)
[![project](https://img.shields.io/badge/project-blue)](https://gistailab.github.io/demoflow/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DemoFlow 把 3D 流当作单样本模仿的载体：一次点级编辑同时改写点、其流与机器人手部即可生成新演示，策略只从流预测动作；12 个双臂 RLBench2 任务上单条编辑演示把平均成功率从 21.1% 提到 73.1%，真机四个任务以 71% 对 35% 胜过 25 条未编辑演示。**</p>

+ **TwinScaler: Scaling Up Real-world Robot Demonstrations via Automated Digital Twin Reconstruction, Identification, and Simulation**
[![paper](https://img.shields.io/badge/Arxiv_2611.41-blue)](https://arxiv.org/abs/2611.41005)
![architecture](https://img.shields.io/badge/automated_digital_twin_scaling-red)
![task](https://img.shields.io/badge/Scene_Reconstruction-magenta)
![organization](https://img.shields.io/badge/University_of_Sydney-green)
[![project](https://img.shields.io/badge/project-blue)](https://dexhand.github.io/TwinScaler_Official/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**TwinScaler 用自动化数字孪生重建与辨识替代额外扫描：VLM 智能体给出场景理解与物理先验，迭代优化纹理、尺度与位姿对齐真实观测，再用基于重放的物理辨识标定参数；每任务 10 条真机演示扩成 300 条合成轨迹后，仿真与真机成功率绝对提升 35.39% 与 39.06%。**</p>

