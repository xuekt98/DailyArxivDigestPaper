<!-- direction: world_model -->

+ **DreamJEPA: Scaling Observation Fidelity from Traffic Maps to Cameras**
[![paper](https://img.shields.io/badge/Arxiv_2612.37-blue)](https://arxiv.org/abs/2612.37926)
![architecture](https://img.shields.io/badge/DreamJEPA-red)
![task](https://img.shields.io/badge/Dreamer-magenta)
![organization](https://img.shields.io/badge/Intelligent_Systems_Group_Kiel_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DreamJEPA 把 DreamerV3 的像素解码器换成 JEPA 嵌入预测并加 SIGReg 与方差下限，15 个 CarDreamer 驾驶任务相机观测成功率 68.7% 对 47.3%，鸟瞰地图上落下风。**</p>

+ **WorldRUA: Zero-Shot Robot-Use Agents with a Built-in World Model**
[![paper](https://img.shields.io/badge/Arxiv_2612.38-blue)](https://arxiv.org/abs/2612.38306)
![architecture](https://img.shields.io/badge/WorldRUA-red)
![task](https://img.shields.io/badge/World_Model-magenta)
![organization](https://img.shields.io/badge/Shanghai_Jiao_Tong_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://wuro-ai.github.io/WorldRUA/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**WorldRUA 让 robot-use agent 边操作边自建世界模型，排练后只执行认证安全的步骤；RoboTwin 2.0 成功率 90.6% 对 85.0%，真机 12 次成功 8 次，场景记忆使后续任务快 1.7 倍。**</p>

+ **Fine-Tuning World Models Without Losing Their Sense of External Forces**
[![paper](https://img.shields.io/badge/Arxiv_2612.38-blue)](https://arxiv.org/abs/2612.38820)
![architecture](https://img.shields.io/badge/Force_Input_World_Model-red)
![task](https://img.shields.io/badge/World_Model-magenta)
![organization](https://img.shields.io/badge/University_of_Notre_Dame-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文发现微调世界模型时未记录的外力会被内化：模拟 Unitree G1 仅检出 20 N 拉力中的 2%；把原模型力估计作为额外输入（使用时置零）后检出 100%，预测误差仍改善。**</p>

+ **Inferring counterfactual traffic worlds under heterogeneous driving styles: A diverse interactive world model**
[![paper](https://img.shields.io/badge/Arxiv_2612.40-blue)](https://arxiv.org/abs/2612.40652)
![architecture](https://img.shields.io/badge/DIWM-red)
![task](https://img.shields.io/badge/Driving_Simulation-magenta)
![organization](https://img.shields.io/badge/Politecnico_di_Torino-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DIWM 用成对递归架构同时演化事实与反事实车流，并组合风格调制映射异构驾驶风格；Waymo Open Motion 上物理有效风格多样性提升 3 倍以上，闭环测试暴露 1.7 至 2.9 倍制动规划器缺陷。**</p>

+ **ORIGIN-0: Embracing Action-Centric Physical AI Pretraining**
[![paper](https://img.shields.io/badge/Arxiv_2612.40-blue)](https://arxiv.org/abs/2612.40796)
![architecture](https://img.shields.io/badge/World_Transformer-red)
![task](https://img.shields.io/badge/World_Action_Model-magenta)
![organization](https://img.shields.io/badge/ZYT_AI_Team-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ORIGIN-0 提出动作中心的 RAW 学习与 World Transformer 时空动作骨干，以 next-latent 自监督从零单阶段预训练 1B 模型，汇集 28,000 小时驾驶、操作、导航与第一人称数据。**</p>

+ **MoRA-World: A World Robots Can Practice In**
[![paper](https://img.shields.io/badge/Arxiv_2612.40-blue)](https://arxiv.org/abs/2612.40964)
![architecture](https://img.shields.io/badge/MoRA_World-red)
![task](https://img.shields.io/badge/Neural_Simulator-magenta)
![organization](https://img.shields.io/badge/World_Model_Team-green)
[![project](https://img.shields.io/badge/project-blue)](https://morphi-ai.github.io/world-engine/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MoRA-World 是视频生成与 3D 引导结合的混合神经模拟器，预训练于 5,000 多小时多平台操作视频，蒸馏后 24 fps 支持 VR 遥操作；OMP 数据使真机平均成功率从 18% 升到 66%。**</p>

+ **PHYSCAST: Accurate and Efficient Neural Simulation for Rigid Bodies**
[![paper](https://img.shields.io/badge/Arxiv_2612.41-blue)](https://arxiv.org/abs/2612.41311)
![architecture](https://img.shields.io/badge/PHYSCAST-red)
![task](https://img.shields.io/badge/Neural_Simulator-magenta)
![organization](https://img.shields.io/badge/Westlake_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**PHYSCAST 直接预测每个物体的 SE(3) 运动并一次预测所有未来帧，在 4 个 MOVi 与 2 个关节体数据集上精度高 100 倍、速度快 300 倍，是首个对关节体有效的神经刚体模拟器。**</p>

<!-- direction: embodied -->

+ **RITE: Reference Interrupts for Time-Critical Evasion in Humanoids**
[![paper](https://img.shields.io/badge/Arxiv_2612.33-blue)](https://arxiv.org/abs/2612.33269)
![architecture](https://img.shields.io/badge/RITE-red)
![task](https://img.shields.io/badge/Humanoid_Control-magenta)
![organization](https://img.shields.io/badge/Tongji_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**RITE 在任务源与冻结全身跟踪器之间加一层反射：头部深度预测接触并临时抢占优先级；仿真 5,019 次行走遭遇避碰成功率 75.5%，真机 Unitree G1 30 次威胁避开 22 次且零摔倒。**</p>

+ **MARPLE: Large Language Models Are Scalable Robot Policy Learners**
[![paper](https://img.shields.io/badge/Arxiv_2612.39-blue)](https://arxiv.org/abs/2612.39169)
![architecture](https://img.shields.io/badge/MARPLE-red)
![task](https://img.shields.io/badge/Robot_Foundation_Model-magenta)
![organization](https://img.shields.io/badge/HUST-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MARPLE 用 next-waypoint 预测把机器人动作写成数值文本并复用 MLLM 原生词表，27B 模型联合微调后 LIBERO 93.5%、RoboTwin Clean 76.4%，PAD 投机解码让动作生成最高加速 8.95 倍。**</p>

+ **TacSpace: Kinematic Hand-Cloud Querying with Spatial Tactile-Geometric Fusion for Contact-Rich Dexterous Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.39-blue)](https://arxiv.org/abs/2612.39639)
![architecture](https://img.shields.io/badge/TacSpace-red)
![task](https://img.shields.io/badge/Dexterity-magenta)
![organization](https://img.shields.io/badge/Tsinghua_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://tacspace2026.github.io)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**TacSpace 用前向运动学把关节手采样进 RGB-D 场景云与指尖触觉云，在共享手锚点融合视触特征并注入 flow-matching 策略；6 个真实接触密集任务平均成功率 77.8%。**</p>

+ **EquiKey: Object-Centric SE(3)-Equivariant Keypose Guidance for One-Shot VLA Adaptation**
[![paper](https://img.shields.io/badge/Arxiv_2612.40-blue)](https://arxiv.org/abs/2612.40587)
![architecture](https://img.shields.io/badge/EquiKey-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/Zhejiang_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**EquiKey 用对象中心 SE(3) 等变关键位姿预测器为冻结的 VLA 提供稀疏几何目标以实现单示范适配；RoboTwin 2.0 十个 one-shot 任务成功率 77.1%/76.9%，真机 73.3%。**</p>

+ **Democritus: Hierarchical Semantic Post-Training for World-Action Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.33-blue)](https://arxiv.org/abs/2612.33364)
![architecture](https://img.shields.io/badge/Democritus-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/Beijing_Innovation_Center_of_Humanoid_Robotics_X-Humanoid-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Democritus 用下游示范对预训练世界-动作模型做原子到组合的分层语义后训练且不改架构；RoboTwin 2.0 Clean2Random 成功率 48.7%→71.0%，RMBench 19.0%→91.0%。**</p>

+ **Self-Fulfilling Views: Robot Policies Act Where They Look, Not on What They See**
[![paper](https://img.shields.io/badge/Arxiv_2612.35-blue)](https://arxiv.org/abs/2612.35085)
![architecture](https://img.shields.io/badge/Anchor_Conflict-red)
![task](https://img.shields.io/badge/Manipulation-magenta)
![organization](https://img.shields.io/badge/Shanghai_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文揭示主动视角策略把自身注视点当视觉证据：换色后 Unitree G1-D 20 次中 19 次伸向旧注视点的物体，而定位器能在 14 mm 内找到目标；anchor conflict 训练可纠偏。**</p>

+ **Physical intelligence through interaction and unified belief-grounded reasoning**
[![paper](https://img.shields.io/badge/Arxiv_2612.37-blue)](https://arxiv.org/abs/2612.37187)
![architecture](https://img.shields.io/badge/Interaction_Belief_Reasoning-red)
![task](https://img.shields.io/badge/Manipulation-magenta)
![organization](https://img.shields.io/badge/The_Hong_Kong_University_of_Science_and_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**该工作提出信念锚定推理框架，用动作结果持续修正物理信念并引导决策：超 100 quadrillion 种装载配置的推物任务成功率 97.1%，负载变化后预测误差从 15.5 mm 降至 3.1 mm。**</p>

+ **ReCycle: Training Visuomotor Diffusion Policies on Unlabeled Data with Cycle-Consistency**
[![paper](https://img.shields.io/badge/Arxiv_2612.38-blue)](https://arxiv.org/abs/2612.38769)
![architecture](https://img.shields.io/badge/ReCycle-red)
![task](https://img.shields.io/badge/Diffusion_Policy-magenta)
![organization](https://img.shields.io/badge/NEC_Laboratories_America-green)
[![project](https://img.shields.io/badge/project-blue)](https://aniket004.github.io/ReCycle)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ReCycle 以循环一致性把无动作视频变成扩散策略监督：要求推断潜动作足以前向演化，并用潜变量 mixup 与方差重加权稳定训练；插入 CP/UVA/VP 后最高提升 40.0 分。**</p>

+ **SSPARC: Stable Streaming Parallel Text-to-Motion Humanoid Robot Controller**
[![paper](https://img.shields.io/badge/Arxiv_2612.39-blue)](https://arxiv.org/abs/2612.39819)
![architecture](https://img.shields.io/badge/SSPARC-red)
![task](https://img.shields.io/badge/Humanoid_Control-magenta)
![organization](https://img.shields.io/badge/Mohamed_bin_Zayed_University_of_Artificial_Intelligence-green)
[![project](https://img.shields.io/badge/project-blue)](https://rcl-robotics.github.io/ssparc-project/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SSPARC 在原生人形运动空间生成流式多轨文本动作，并用可微世界模型训练统一全身控制器与跌倒恢复；HumanML3D-G1 生成 FID 0.015，物理仿真执行成功率 97.1%。**</p>

+ **Virtual Hand: Test-Time Grasp Canonicalization for Sim-Trained VLAs in Precision Insertion**
[![paper](https://img.shields.io/badge/Arxiv_2612.40-blue)](https://arxiv.org/abs/2612.40013)
![architecture](https://img.shields.io/badge/Virtual_Hand-red)
![task](https://img.shields.io/badge/Sim_to_Real-magenta)
![organization](https://img.shields.io/badge/Xian_Jiaotong-Liverpool_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Virtual Hand 面向 sim-to-real 精密插入：用数字孪生重渲染名义抓取并旋转真机夹爪对齐，使任意抓取分布内化；仿真 45° 倾斜成功率 99%，真机 120 次试验 90.8%。**</p>

+ **NetScribe: Learning to Write Robot Policy Networks from Expert Networks**
[![paper](https://img.shields.io/badge/Arxiv_2612.40-blue)](https://arxiv.org/abs/2612.40615)
![architecture](https://img.shields.io/badge/NetScribe-red)
![task](https://img.shields.io/badge/Robot_Foundation_Model-magenta)
![organization](https://img.shields.io/badge/University_of_Macau-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**NetScribe 让 VLM 依指令与初始图像自回归生成策略网络权重并接入共享基网络，实现零样本闭环视觉控制；三基准已见任务成功率 93.2%，零样本新任务 29.2%。**</p>

+ **$η_0$: On the Emergence of Robot Use Capabilities in Agentic Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.40-blue)](https://arxiv.org/abs/2612.40976)
![architecture](https://img.shields.io/badge/ETA0-red)
![task](https://img.shields.io/badge/Embodied_Agent-magenta)
![organization](https://img.shields.io/badge/OpenETA_Team-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**η0 是 27B 的 robot-use agentic 模型，经 OpenETA 接口控制仿真与真机；仅 2,083 条 LIBERO 仿真轨迹微调即把 RoboCasa 厨房任务从 25.0% 提到 50.4%，LIBERO-Pro 达 81.0%。**</p>

+ **GroundedRUA: Local Physical Grounding for Long-Horizon Robot-Use Agents**
[![paper](https://img.shields.io/badge/Arxiv_2612.41-blue)](https://arxiv.org/abs/2612.41331)
![architecture](https://img.shields.io/badge/GroundedRUA-red)
![task](https://img.shields.io/badge/Long_Horizon_Task-magenta)
![organization](https://img.shields.io/badge/Westlake_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**GroundedRUA 为冻结基础模型加轻量确定性物理接地（可行性校验、偏差诊断、进度连续性）支撑长时域机器人使用，BEHAVIOR-1K 全 100 任务 300 回合成功率 70.7%。**</p>

+ **ProDigi: Towards Generalized Dexterous Manipulation with Agentic Policies**
[![paper](https://img.shields.io/badge/Arxiv_2612.41-blue)](https://arxiv.org/abs/2612.41434)
![architecture](https://img.shields.io/badge/ProDigi-red)
![task](https://img.shields.io/badge/Dexterity-magenta)
![organization](https://img.shields.io/badge/Proception_AI-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ProDigi 是面向双臂灵巧操作的 agentic 策略，执行前自写感知/规划/抓取代码，任务中为 Proception 1 全部 57 个关节逐秒规划；RoboLab-Dex 120 任务解出 110 个，真机 12/15。**</p>

+ **Certified Exciting Trajectories to Identify the Limbs of a Full-Size Humanoid for Sim-to-Real Imitation**
[![paper](https://img.shields.io/badge/Arxiv_2612.33-blue)](https://arxiv.org/abs/2612.33252)
![architecture](https://img.shields.io/badge/Certified_SysID-red)
![task](https://img.shields.io/badge/Sim_to_Real-magenta)
![organization](https://img.shields.io/badge/LAAS-CNRS_Université_de_Toulouse_CNRS-green)
[![project](https://img.shields.io/badge/project-blue)](https://gepetto.github.io/robot-motion/certified-sysid/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文用列生成构造带逐参数精度与耦合证书的最短激励轨迹辨识人形机器人肢体：模拟 H1-2 上臂 74 s、腿 24 s，辨识模型把 CAD 力矩误差降至 1/4 与 1/2，真机 60 次运行模仿策略更稳。**</p>

+ **Ego2Dex: Learning Dexterous Manipulation through Shared Human-Robot Hand Latents**
[![paper](https://img.shields.io/badge/Arxiv_2612.39-blue)](https://arxiv.org/abs/2612.39252)
![architecture](https://img.shields.io/badge/Ego2Dex-red)
![task](https://img.shields.io/badge/Dexterity-magenta)
![organization](https://img.shields.io/badge/Institute_of_Trustworthy_Embodied_AI_Fudan_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://robbyant-research.github.io/Ego2Dex)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Ego2Dex 用共享 32 维手部潜在空间连接人手姿态与多种灵巧手关节，以 world-action model 联合预测未来视觉潜变量与动作块；仅约 2,000 h 第一视角数据预训练，DexJoCo 总成功率 57.8%。**</p>

+ **Vision-Language-Action Models are Inherent Verifiers: Test-Time-Scaling via Likelihood-Based Visual Prompting**
[![paper](https://img.shields.io/badge/Arxiv_2612.36-blue)](https://arxiv.org/abs/2612.36153)
![architecture](https://img.shields.io/badge/LVP-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/KAIST-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**LVP 是免训练免验证器的 VLA 测试时扩展框架：把候选动作投影为 2D 视觉提示并改写为多选 VQA，用模型自身似然评分排序；Simpler-Fractal 最高 +17.3%，真机分布内 +18.8%。**</p>

+ **DexDual: Coordination-Aware and Contact-Guided Action Generation for High-DoF Bimanual Dexterous Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.36-blue)](https://arxiv.org/abs/2612.36161)
![architecture](https://img.shields.io/badge/DexDual-red)
![task](https://img.shields.io/badge/Dexterity-magenta)
![organization](https://img.shields.io/badge/Linkerbot_EvoLabs-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DexDual 为高自由度双臂灵巧操作引入双臂协作模式嵌入与接触引导的异步 flow-matching 生成；DexJoCo 五任务平均成功率 56.67%/41.73%，较 π0.5 高 24.77/23.43 个百分点。**</p>

+ **MemSeek: Learning Whole-Body Search and Spatial-Memory Recall for Humanoid VLAs**
[![paper](https://img.shields.io/badge/Arxiv_2612.36-blue)](https://arxiv.org/abs/2612.36166)
![architecture](https://img.shields.io/badge/MemSeek-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/Georgia_Institute_of_Technology-green)
[![project](https://img.shields.io/badge/project-blue)](https://dscho1234.github.io/MemSeek/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MemSeek 是全身人形 VLA，从地图锚定物体记忆选目标并协调视觉搜索与记忆返回，基于 60 小时遥操作全身+灵巧手+颈部示范训练；搜索省 39.8% 时间，记忆返回比 π0.5 省 64.2%。**</p>

+ **SLOVA: Multi-Task Policy Learning via Visual-Action Alignment for Separating Look-Alike Observations Whose Actions Differ**
[![paper](https://img.shields.io/badge/Arxiv_2612.36-blue)](https://arxiv.org/abs/2612.36421)
![architecture](https://img.shields.io/badge/SLOVA-red)
![task](https://img.shields.io/badge/Imitation_Learning-magenta)
![organization](https://img.shields.io/badge/Graduate_School_of_Information_Science_and_Electrical_Engineering_Kyushu_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SLOVA 在多任务模仿学习中加视觉特征与动作自编码潜变量的对比对齐损失，专门分离相似观测但动作不同的样本；LIBERO 五套件 130 任务平均成功率 96.2%，LIBERO-90 达 95.7%。**</p>

+ **InfoGainVLA: Maximizing Visual Information Gain through Action Guided Multi-View Sparsification**
[![paper](https://img.shields.io/badge/Arxiv_2612.37-blue)](https://arxiv.org/abs/2612.37219)
![architecture](https://img.shields.io/badge/InfoGainVLA-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/The_University_of_Hong_Kong-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**InfoGainVLA 冻结 VLA 主干，只训练 0.725M 参数的 AGTP 跨视角分配视觉 token 预算；LIBERO 上 25% token 略超稠密基线，87.5% 剪枝下仍达 95.9% 成功率并加速 1.89 倍。**</p>

+ **Towards Generalist 6-DoF Grasp Quality Estimation via Equivariant Heterogeneous Graph Networks**
[![paper](https://img.shields.io/badge/Arxiv_2612.38-blue)](https://arxiv.org/abs/2612.38039)
![architecture](https://img.shields.io/badge/GE_HGN-red)
![task](https://img.shields.io/badge/Manipulation-magenta)
![organization](https://img.shields.io/badge/College_of_Intelligence_Science_and_Technology_National_University_of_Defense_Technology-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/Minakanmi-Yuki/GenRe)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**GE-HGN 是基于 C2 等变异构图网络的通用 6-DoF 抓取质量估计器（GENRE 框架），建模夹爪-表面几何，在 GraspNet-1Billion 超 18 基线，AP 提升 +13.7/+11.1，真实成功率 +14.3%。**</p>

+ **Code of Conduct: Code-Only Policies for Embodied Urban Navigation**
[![paper](https://img.shields.io/badge/Arxiv_2612.38-blue)](https://arxiv.org/abs/2612.38342)
![architecture](https://img.shields.io/badge/CoCo-red)
![task](https://img.shields.io/badge/Visual_Navigation-magenta)
![organization](https://img.shields.io/badge/Shanghai_Innovation_Institute_ESI_Lab-green)
[![project](https://img.shields.io/badge/project-blue)](https://sii-esilab.github.io/coco)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CoCo 是面向具身城市导航的代码即策略框架：离线编码 agent 递归自改可执行技能，街头用离散技能约束连续规划器、零在线 LLM 调用；CityNav 安全成功率 33.60%，单步算力仅 27%。**</p>

+ **LATCH: Sim-to-Real Visual-Force Learning to Assemble a Terminal into a Connector Housing with Recovery**
[![paper](https://img.shields.io/badge/Arxiv_2612.38-blue)](https://arxiv.org/abs/2612.38887)
![architecture](https://img.shields.io/badge/LATCH-red)
![task](https://img.shields.io/badge/Sim_to_Real-magenta)
![organization](https://img.shields.io/badge/Department_of_Robotics_and_Mechatronics_Engineering_DGIST-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**LATCH 是面向连接器端子插入与恢复的 sim-to-real 视触力模仿学习框架，把实测锁紧力曲线注入仿真；仅 3,424 条仿真示范训练单策略，真机 20 次试验成功 19 次，恢复从 1/15 升至 15/15。**</p>

+ **Intuit-WAM: An Intuition-First World Action Model That Predicts Only What Its Memory Lacks**
[![paper](https://img.shields.io/badge/Arxiv_2612.39-blue)](https://arxiv.org/abs/2612.39582)
![architecture](https://img.shields.io/badge/Intuit_WAM-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/Tongji_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Intuit-WAM 在冻结世界-动作模型前加直觉记忆与识知感门控，按熟悉度在直觉、融合、预测三模式选路；LIBERO-Spatial 直觉模式 99.4% 且零 WAM 调用，扰动场景 44% 决策省去全计算。**</p>

+ **What Should We Collect Next? Budget-Aware Data Mixture Allocation for Policy Hill Climbing**
[![paper](https://img.shields.io/badge/Arxiv_2612.39-blue)](https://arxiv.org/abs/2612.39999)
![architecture](https://img.shields.io/badge/BudgetMix-red)
![task](https://img.shields.io/badge/Robot_Learning-magenta)
![organization](https://img.shields.io/badge/School_of_Computing_and_Augmented_Intelligence_Arizona_State_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://liuuuxy.github.io/budgetmix/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**BudgetMix 用代理模型预测候选示范混合对任务成功率的影响，在策略爬坡每步预算约束下按来源采集成本自适应分配数据混合；五种仿真与真机 Unitree G1 上累计采集成本最多降半。**</p>

+ **SplatWorlds: Scaling Visual Environment Diversity with 3D Gaussian Splatting World Model for Generalizable Robot Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.40-blue)](https://arxiv.org/abs/2612.40948)
![architecture](https://img.shields.io/badge/SplatWorlds-red)
![task](https://img.shields.io/badge/Manipulation-magenta)
![organization](https://img.shields.io/badge/East_China_Normal_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://vpx-ecnu.github.io/SplatWorlds-web)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SplatWorlds 是 3DGS 世界模型驱动的机器人数据引擎，解耦静态环境与交互并离线重组复用；单张 H20 上每样本 3.2 秒，构建 1,116 个 3DGS 操作环境，π0.5 未见环境成功率达 82.7%。**</p>

+ **WAM Beats VLA on Most Tasks in a Controlled Comparison**
[![paper](https://img.shields.io/badge/Arxiv_2612.41-blue)](https://arxiv.org/abs/2612.41454)
![architecture](https://img.shields.io/badge/W_WAM-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/Peking_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/iPPLab/WAM-vs-VLA)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文在规模相当骨干与同设计 638M 动作专家下受控对比 WAM 与 VLA：W-WAM 在三大仿真基准 114 任务赢 62 个，真机标准任务 78% 对 72%，消融显示优势来自视频预测监督。**</p>

