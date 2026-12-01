<!-- direction: world_model -->

+ **Most of the Way There: Turning a Strong Video Prior into an Action-Conditioned World Model**
[![paper](https://img.shields.io/badge/Arxiv_2611.34-blue)](https://arxiv.org/abs/2611.34435)
![architecture](https://img.shields.io/badge/Dianjing_Unified_Action_Conditioning-red)
![task](https://img.shields.io/badge/Action_Conditioned_Prediction-magenta)
![organization](https://img.shields.io/badge/UC_San_Diego-green)
[![project](https://img.shields.io/badge/project-blue)](https://xmz111.github.io/Dianjing/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Dianjing 冻结 33B 的 MiniMax H3 视频基础模型，只训练 0.34% 参数、用约 65 小时两种本体的机器人视频，在 WorldOracle 五条轨道中四条拿第一，说明强视频先验经轻量动作接地已能充当世界模型。**</p>

+ **GroundedDream: Aligning Physical Dynamics in World Models for Policy Optimization**
[![paper](https://img.shields.io/badge/Arxiv_2611.36-blue)](https://arxiv.org/abs/2611.36926)
![architecture](https://img.shields.io/badge/GroundedDream_Physical_Dynamics_Alignment-red)
![task](https://img.shields.io/badge/Model_Based_RL-magenta)
![organization](https://img.shields.io/badge/The_Hong_Kong_University_of_Science_and_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**GroundedDream 在冻结 V-JEPA 2 潜空间训练条件 critic，用其估计的 Wasserstein 距离联合对齐多段视频 rollout 的物理动态，再把它当作想象环境做模型式 RL，实机成功率比初始 SFT 策略高 20.0 个百分点。**</p>

+ **OnCue: Generating Safety-Critical Driving Scenarios under Occlusion with Temporal Control**
[![paper](https://img.shields.io/badge/Arxiv_2611.33-blue)](https://arxiv.org/abs/2611.33439)
![architecture](https://img.shields.io/badge/OnCue_Temporal_Scenario_Generation-red)
![task](https://img.shields.io/badge/Driving_Simulation-magenta)
![organization](https://img.shields.io/badge/Korea_Advanced_Institute_of_Science_&_Technology-green)
[![project](https://img.shields.io/badge/project-blue)](https://mankasto.github.io/oncue/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**OnCue 用几何构造的隐藏起点与定时路点生成行人、骑行者与车辆轨迹，把障碍暴露时刻和参考接触时刻一起控住，在 Waymo Open Motion 上 90.1–96.6% 的有效轨迹满足正负 0.2 s 的时刻要求，用来评测遮挡下的规划器。**</p>

+ **Dynamic Forcing: Learning Action-Grounded Sparse Dynamic Representations with Dense Future Guidance for World Action Models**
[![paper](https://img.shields.io/badge/Arxiv_2611.33-blue)](https://arxiv.org/abs/2611.33799)
![architecture](https://img.shields.io/badge/CompactWAM_Dynamic_Forcing-red)
![task](https://img.shields.io/badge/World_Action_Model-magenta)
![organization](https://img.shields.io/badge/Shanghai_Jiao_Tong_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CompactWAM 提出稀疏与密集联合预测框架，训练时用直接动作监督加特权密集未来引导塑造紧凑动态 token，推理只需一次视觉前向；仅用 9.2% 的密集未来 token 预算就保住 LIBERO 98.3%、LIBERO-Plus 76.6% 的成功率。**</p>

+ **ShowNow: Fine-Grained Speculative Streaming for Responsive World Models**
[![paper](https://img.shields.io/badge/Arxiv_2611.34-blue)](https://arxiv.org/abs/2611.34693)
![architecture](https://img.shields.io/badge/ShowNow_Speculative_Streaming-red)
![task](https://img.shields.io/badge/World_Model-magenta)
![organization](https://img.shields.io/badge/Show_Lab_National_University_of_Singapore-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/showlab/ShowNow)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ShowNow 用单潜变量提交加提前准备，把世界模型的生成动作搬到用户输入之前，单卡 H100 上 5B 模型维持 480p 16 fps 并预置八条未来分支，ViZDoom 端到端中位延迟从 620 ms 降到 208 ms。**</p>

+ **EponaX: Recipes for Training and Deploying World-Action Models in the Real World**
[![paper](https://img.shields.io/badge/Arxiv_2611.35-blue)](https://arxiv.org/abs/2611.35081)
![architecture](https://img.shields.io/badge/EponaX_TrajLoop_WAM-red)
![task](https://img.shields.io/badge/World_Action_Model-magenta)
![organization](https://img.shields.io/badge/Horizon_Robotics-green)
[![project](https://img.shields.io/badge/project-blue)](https://garlicba.github.io/EponaX)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**EponaX 在约 35K 小时真实驾驶数据上训练世界动作模型，把标定环视观测压成紧凑多视表示并用 TrajLoop 随轨迹假设更新块内条件，NAVSIM v1 得分 91.9 PDMS、GRPO 后 92.5，并以 10 Hz 在约 240 km 四条城市路线上车运行。**</p>

+ **BoschDreams-7V: Controllable Surround-View Video World Model for Long-Horizon Autonomous Driving**
[![paper](https://img.shields.io/badge/Arxiv_2611.36-blue)](https://arxiv.org/abs/2611.36334)
![architecture](https://img.shields.io/badge/BoschDreams7V_Causal_DiT-red)
![task](https://img.shields.io/badge/Video_as_World_Model-magenta)
![organization](https://img.shields.io/badge/Bosch-green)
[![project](https://img.shields.io/badge/project-blue)](https://jiangchaokang.github.io/boschdreams-7v-report)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**BoschDreams-7V 把物理状态演化交给显式 3D 仿真、渲染交给 28 块因果 DiT，七路环视相机在 480p 单步档达每相机 10.85 FPS，七视图 FVD 80.19、自车轨迹 ADE 7.02 m，用于闭环驾驶验证。**</p>

<!-- direction: embodied_ai -->

+ **M$^{2}$AdaptVLA: Multimodal Memory-Augmented Vision-Language-Action Model with Predictive Test-Time Adaptation**
[![paper](https://img.shields.io/badge/Arxiv_2611.34-blue)](https://arxiv.org/abs/2611.34560)
![architecture](https://img.shields.io/badge/M2AdaptVLA_TTT_Bank-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/X_SQUARE_ROBOT-green)
[![project](https://img.shields.io/badge/project-blue)](https://tlf-tlf.github.io/M2AdaptVLAPage/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**M2AdaptVLA 用 TTT 快权重承载视觉记忆、用上下文门控控制扳手记忆的引用强度，并以实测扳手做预测式测试时适配，在 8 个真机任务上取得 82.71% 平均成功率，比最强基线绝对高 31.46 个百分点。**</p>

+ **SAGE-3D: Semantic-Aware 3D Representations for Generalizable Vision-Language-Action Models**
[![paper](https://img.shields.io/badge/Arxiv_2611.36-blue)](https://arxiv.org/abs/2611.36815)
![architecture](https://img.shields.io/badge/SAGE3D_SAFG_Reasoning_Tokens-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/Zhejiang_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://sage3d-vla.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SAGE-3D 用 3D 语义感知特征生成器把 RGB 语义、深度与指令融成 3D 推理 token，经 FiLM 几何条件解码器调制动作头，LIBERO 四套件成功率 100.0/99.8/99.2/97.0，LIBERO-Pro 零样本平均成功率从 0.23 提到 0.44。**</p>

+ **PROVE: Predict-to-Specify and Observe-to-Verify for Human-Aligned Evaluation of Mobile Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2611.33-blue)](https://arxiv.org/abs/2611.33733)
![architecture](https://img.shields.io/badge/PROVE_Predict_Specify_Verify-red)
![task](https://img.shields.io/badge/Mobile_Manipulation-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![project](https://img.shields.io/badge/project-blue)](https://sj-li.com/projects/prove/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**PROVE 先从指令、初始场景与参考图规定成功条件，再核对终止状态，在 6500 条人工标注 rollout 上达到 96.83% 一致率，蒸馏出的 4B 版 PROVE-Lite 仍有 91.20% 且快约 38 倍，可作策略后训练的奖励来源。**</p>

+ **Triage Before Fine-Tuning: Feasibility-Gated Selection and Monitored Adaptation of Embodied Foundation Models for a Fixed Physical Platform**
[![paper](https://img.shields.io/badge/Arxiv_2611.33-blue)](https://arxiv.org/abs/2611.33772)
![architecture](https://img.shields.io/badge/TRIAGE_Feasibility_Gated_Selection-red)
![task](https://img.shields.io/badge/Robot_Foundation_Model-magenta)
![organization](https://img.shields.io/badge/University_of_Wisconsin-Madison-green)
[![project](https://img.shields.io/badge/project-blue)](https://zilin-huang.github.io/Triage/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**TRIAGE 按可修复性把部署差距拆成传感、延迟与分布三类，执行传感门控、端到端延迟门控、十分钟本地日志探针、在可行候选中按任务相关分数排序，再做闭环监控微调，公开基座模型上固定平台可照此流程执行。**</p>

+ **$\widetilde{\varepsilon}$: Does Initial Noise Induce Directional Bias in Vision-Language-Action Models?**
[![paper](https://img.shields.io/badge/Arxiv_2611.33-blue)](https://arxiv.org/abs/2611.33816)
![architecture](https://img.shields.io/badge/Antithetic_Mean_Centered_Noise-red)
![task](https://img.shields.io/badge/Policy_Diffusion-magenta)
![organization](https://img.shields.io/badge/Yonsei_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://june65.github.io/Epsilon-Tilde)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**该文揭示扩散式 VLA 的初始噪声会在动作空间引入与噪声时间均值同向的偏置，用反噪声对 (ε, −ε) 训练加推理端去时间均值两步修正，把 π0.5 真机平均成功率从 40% 提升到 68%，仿真上 LIBERO 平均成功率也从 93.8% 升到 98.6%。**</p>

+ **X-World: Transferring Video Priors to Cross-Embodiment Robot Control**
[![paper](https://img.shields.io/badge/Arxiv_2611.33-blue)](https://arxiv.org/abs/2611.33914)
![architecture](https://img.shields.io/badge/XWorld_QFormer_Flow_Expert-red)
![task](https://img.shields.io/badge/Robot_Foundation_Pretraining-magenta)
![organization](https://img.shields.io/badge/School_of_Data_Science_Fudan_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**X-World 先在大规模机器人与人类视频上适配预训练视频扩散骨干，冻结后只训练 Q-Former 与共享 flow-matching 动作专家，在侧装双臂 UR5e 六个任务上平均成功率 81.7%，推理以 20 Hz 异步分块与执行重叠。**</p>

+ **SEEK: Self-Evolution through Execution Knowledge for Agentic Robot Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2611.33-blue)](https://arxiv.org/abs/2611.33915)
![architecture](https://img.shields.io/badge/SEEK_SEPP_Persistent_Bank-red)
![task](https://img.shields.io/badge/Embodied_Agent-magenta)
![organization](https://img.shields.io/badge/Nanyang_Technological_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://zeyangguan.github.io/SEEK-Agentic-Robot-Manipulation/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SEEK 用自演化程序化策略 SEPP 把操作写成可执行程序，并用持久动作效果库 PAEB 记录包括失败在内的实测效果，RoboDojo 42 个任务十次尝试后平均分从 27.0 升到 54.4、成功率从 19.7% 升到 48.0%。**</p>

+ **iMFPO: Improving Mean Flow Policy Optimization with Drift-Aware Velocity Alignment for Embodied Control**
[![paper](https://img.shields.io/badge/Arxiv_2611.33-blue)](https://arxiv.org/abs/2611.33922)
![architecture](https://img.shields.io/badge/iMFPO_Interval_Conditioned_Actor-red)
![task](https://img.shields.io/badge/Policy_Diffusion-magenta)
![organization](https://img.shields.io/badge/School_of_Computer_Science_Peking_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://aigeeksgroup.github.io/iMFPO)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**iMFPO 用共享区间条件 actor 解耦瞬时速度学习与区间平均动作生成，用 JVP 修正的速度回归配合冻结 PPO 教师训练，实现一步生成：Go2 上动作延迟从 64 步 RFPO 的 15.57 ms 降到 0.41 ms，四个本体平均回报 35.69/34.44/416.23/29.86。**</p>

+ **Nav4Manip: From Navigation to Dexterous Mobile Manipulation through Co-Evolution**
[![paper](https://img.shields.io/badge/Arxiv_2611.34-blue)](https://arxiv.org/abs/2611.34655)
![architecture](https://img.shields.io/badge/Nav4Manip_Bidirectional_CoEvolution-red)
![task](https://img.shields.io/badge/Mobile_Manipulation-magenta)
![organization](https://img.shields.io/badge/Peking_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://nav4manip-web.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Nav4Manip 用 Nav4Manip-N 与 Nav4Manip-M 双向耦合导航与操作，导航侧经多任务协同微调、拒绝采样微调与 RLAIF 三阶段训练并产出 233 小时配对数据，NAV-N-MANIP 上指令跟随端到端成功率 56.31%、导航延迟降到 14 s。**</p>

+ **RoboEvo$^2$: Recursive Robot Self-Improvement via Harness-Policy Co-Evolution**
[![paper](https://img.shields.io/badge/Arxiv_2611.34-blue)](https://arxiv.org/abs/2611.34675)
![architecture](https://img.shields.io/badge/RoboEvo2_Harness_Policy_CoEvolution-red)
![task](https://img.shields.io/badge/Embodied_Agent-magenta)
![organization](https://img.shields.io/badge/The_University_of_Hong_Kong-green)
[![project](https://img.shields.io/badge/project-blue)](https://kaiknower.github.io/RoboEvo2/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**RoboEvo2 让策略失败同时驱动 harness 搜索与策略蒸馏两个方向的递归共进化，无需额外人类演示，在 LIBERO-PRO 经过 8 轮把独立策略成功率从 11.0% 升到 84.1%、混合成功率从 30.4% 升到 90.5%，混合成本下降 77.0%。**</p>

+ **SOLVE: Sparse, Ordered Keyposes Make LLM Agents Versatile and Efficient Robot Manipulator**
[![paper](https://img.shields.io/badge/Arxiv_2611.34-blue)](https://arxiv.org/abs/2611.34750)
![architecture](https://img.shields.io/badge/SOLVE_Keypose_Agent-red)
![task](https://img.shields.io/badge/Manipulation-magenta)
![organization](https://img.shields.io/badge/Department_of_Electronic_Engineering_Tsinghua_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://serenos.github.io/solve-website)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SOLVE 是免训练的 LLM 代理策略：每次调用只写一组稀疏有序的 6-DoF 末端关键位姿，由运动规划器插值执行，RoboDojo 74.5%、RoboLab 84.5%，每集成本 1.7 美元、比逐步代理低 12 倍，真机 16 个零样本任务成功率 88%。**</p>

+ **Cairn: Object-Centric 3D Trajectory Priors for Steering Frozen VLAs**
[![paper](https://img.shields.io/badge/Arxiv_2611.34-blue)](https://arxiv.org/abs/2611.34914)
![architecture](https://img.shields.io/badge/Cairn_Object_Trajectory_Prior-red)
![task](https://img.shields.io/badge/Manipulation-magenta)
![organization](https://img.shields.io/badge/University_of_Pennsylvania-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Cairn 冻结 VLA 权重，只用一个小先验读取场景点云与被握物体的点云，采样绕开障碍的 SE(3) 轨迹并把动作拉向下一航点，在 1941 个位移物体场景中把 π0.5 成功率从 24.5% 提到 95.1%。**</p>

+ **VIRGO: A Visuomotor Generalist for Whole-Body Humanoid Interaction**
[![paper](https://img.shields.io/badge/Arxiv_2611.35-blue)](https://arxiv.org/abs/2611.35328)
![architecture](https://img.shields.io/badge/VIRGO_Visuomotor_Diffusion_Policy-red)
![task](https://img.shields.io/badge/Humanoid_Control-magenta)
![organization](https://img.shields.io/badge/Carnegie_Mellon_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://virgo-humanoid.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**VIRGO 是全身人形交互的视觉 sim-to-real 框架：状态化 RL 专家跟踪重定向的动作捕捉轨迹，再经行为克隆与在线 DAgger 蒸馏成一个参考条件的视觉运动扩散策略，留出物体交互参考上平均轨迹完成率 0.828，并零样本迁移到 Unitree G1。**</p>

