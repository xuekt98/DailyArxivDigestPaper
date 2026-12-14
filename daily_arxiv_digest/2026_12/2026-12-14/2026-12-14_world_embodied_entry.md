<!-- direction: world_model -->

+ **CoMo-WM: Conservation-Structured Hybrid World Models for Free-Floating Coupled Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14830)
![architecture](https://img.shields.io/badge/Conservation_Structured_Hybrid_World_Model-red)
![task](https://img.shields.io/badge/World_Model-magenta)
![organization](https://img.shields.io/badge/Astroup_Lab-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**在 SE(3)×se(3)* 上以 coadjoint Strang 分裂、紧支撑牛顿第三定律冲量门与 SPD Schur 补构造守恒结构混合世界模型，并用 IC-CLS 无标签估计基座惯量，在 NASA CALIPSO 星载基座上做到未见质量比 ρ=1.00 的单调跟踪。**</p>

+ **MT-RWM: A Multi-Terrain Robotic World Model for Sample-Efficient Training of Quadrupedal Locomotion Policies**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14899)
![architecture](https://img.shields.io/badge/Multi_Terrain_Robotic_World_Model-red)
![task](https://img.shields.io/badge/Learned_Simulator-magenta)
![organization](https://img.shields.io/badge/South_China_University_of_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MT-RWM 由 VAE 地形几何编码器、动作查询式因果 Transformer 主模型和接触一致性投影修正器 WMLC 组成，用作四足多地形行走的神经模拟器，仅 4 million 次仿真交互训练的策略即可超过 200 million 次交互的 PPO 基线。**</p>

+ **DejaWorld: Scaling Action-Conditioned World Models through In-Context Dynamics Grounding**
[![paper](https://img.shields.io/badge/Arxiv_2612.15-blue)](https://arxiv.org/abs/2612.15199)
![architecture](https://img.shields.io/badge/In_Context_Dynamics_Grounding-red)
![task](https://img.shields.io/badge/Action_Conditioned_Prediction-magenta)
![organization](https://img.shields.io/badge/UMass_Amherst-green)
[![project](https://img.shields.io/badge/project-blue)](https://dejaworld.github.io)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DejaWorld 用查询依赖的上下文选择器从经验库中检索同设定的视频-动作片段，让一个动作条件视频世界模型同时跨本体训练与零样本适配，AnchorZ 上比固定最近 8 段基线最高提升 2.60 dB。**</p>

+ **The Answer Lies Within: Inferring Hidden Physics from a World Model's Own Jacobian**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16033)
![architecture](https://img.shields.io/badge/Jacobian_Conditioned_Physics_Inference-red)
![task](https://img.shields.io/badge/Latent_Dynamics-magenta)
![organization](https://img.shields.io/badge/South_China_University_of_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**JaCA 用世界模型自身对环境潜变量的雅可比把交互残差转成线性约束，闭式聚合成高斯信念后条件化冻结预测器，无需物理标签即在四个任务上用两次交互达到 58.2% 的规划成功率。**</p>

+ **Mitigating Feature Suppression in JEPA through Temporal Discrimination and Difficulty Prediction**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16728)
![architecture](https://img.shields.io/badge/Auxiliary_Self_Supervised_JEPA-red)
![task](https://img.shields.io/badge/JEPA-magenta)
![organization](https://img.shields.io/badge/University_of_Surrey-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文用时序判别 TD 与基于对齐误差难度的 CARE 两类自监督辅助目标统一缓解 JEPA 的特征抑制，在 BridgeData V2 上把 LeWM 的线性与 MLP 探针 NMSE 相对 MotionJEPA 分别压低 4% 与 18%。**</p>

+ **DONK: Multiplayer World Models with Generative World State**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17162)
![architecture](https://img.shields.io/badge/Shared_State_Diffusion_World_Model-red)
![task](https://img.shields.io/badge/Video_as_World_Model-magenta)
![organization](https://img.shields.io/badge/National_University_of_Singapore-green)
[![project](https://img.shields.io/badge/project-blue)](https://enderfga.cn/DONK)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DONK 用共享状态扩散把实体位置、速度等状态 token 与四个玩家视角视频在同一网络内联合去噪，一步模型每视角 26.7 FPS 实时运行，且对生成状态的编辑能同步传导到所有视角。**</p>

+ **BodyFutures: Predictive Interoception for Preserving Future Action Capacity Under Self-Induced Degradation**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17733)
![architecture](https://img.shields.io/badge/Interoceptive_World_Model-red)
![task](https://img.shields.io/badge/Model_Based_RL-magenta)
![organization](https://img.shields.io/badge/University_of_California_San_Diego-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**BodyFutures 把预测性内感知与未来动作能力 FAC 结合，用冻结的内感受世界模型预测身体退化并把未来能力代价接入 PPO，FeverAnt 上任务奖励提升 11.5%，且在 69 次共 184.8 小时的实测电机数据上验证了热退化建模。**</p>

+ **WorldMemory: Unifying Recall and Prediction in World Action Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18403)
![architecture](https://img.shields.io/badge/Unified_Recall_Prediction_World_DiT-red)
![task](https://img.shields.io/badge/World_Action_Model-magenta)
![organization](https://img.shields.io/badge/SKL-MAIS_Institute_of_Automation_Chinese_Academy_of_Sciences-green)
[![project](https://img.shields.io/badge/project-blue)](https://worldmemory-anonymous.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**WorldMemory 让单个 World DiT 递归更新记忆并同时承担历史回溯与未来场景预测，用约 3,500 小时机器人轨迹做记忆预训练，RMBench 与 RoboMemArena 分别达 86.67% 与 82.46% 成功率。**</p>

+ **Action-Conditioned Video World Model as a Generalist Robotic Data Platform**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18985)
![architecture](https://img.shields.io/badge/Action_Conditioned_Video_Data_Platform-red)
![task](https://img.shields.io/badge/Video_Prediction-magenta)
![organization](https://img.shields.io/badge/The_University_of_Hong_Kong-green)
[![project](https://img.shields.io/badge/project-blue)](https://waynejin0918.github.io/echo-roboworld-page)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Echo-RoboWorld 把动作条件视频世界模型改造成通用机器人数据平台，为每段生成片段配上原始指令动作与来源溯源，在 ERWBench 上 Overall 达 75.32，显著超过 DreamDojo 的 58.79。**</p>

<!-- direction: embodied -->

+ **TACT: Tactile Adaptive Control by Tuning Generative Noise for Dexterous Hands**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14276)
![architecture](https://img.shields.io/badge/Force_Indexed_Noise_Flow_Policy-red)
![task](https://img.shields.io/badge/Dexterity-magenta)
![organization](https://img.shields.io/badge/Sharpa_Robotics-green)
[![project](https://img.shields.io/badge/project-blue)](https://jingliangli.com/TACT/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**TACT 把抓握力映射到流匹配策略初始噪声在固定力轴上的分量，用指尖触觉闭环调节该分量，无需改动网络即可适应未知负载，仿真稳定抓握率 85.7%，真手 80 次试验成功 81.3%。**</p>

+ **Live Imitation: Robot Learning in Minutes**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16126)
![architecture](https://img.shields.io/badge/Live_Imitation_Training-red)
![task](https://img.shields.io/badge/Imitation_Learning-magenta)
![organization](https://img.shields.io/badge/Stanford_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://aneeshers.github.io/live-imitation/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Live Imitation 让梯度步与人工干预采集并行、在每次查询时部署最新权重，从随机权重起步免去离线示教，九个真实双臂任务中七个在开机后 17 到 40 分钟即达 88% 到 100% 成功率。**</p>

+ **SHADOW: Steering Generalist Humanoid Control through Terrain and Contact Gradients**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18505)
![architecture](https://img.shields.io/badge/Terrain_Grounded_Differentiable_World_Model-red)
![task](https://img.shields.io/badge/Sim_to_Real-magenta)
![organization](https://img.shields.io/badge/Hong_Kong_Embodied_AI_Lab.-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SHADOW 用地形接地的可微世界模型训练单一人形控制器，每步由预测位姿反算地形几何以保留接触奖励梯度，仅用 44 段平地参考即跨七类地形把根相对 MPJPE 降低 29%，并在真机 Unitree G1 上验证。**</p>

+ **Visual Thought Action Model: Grounding Video Foundation Models for Generalizable Robot Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.19-blue)](https://arxiv.org/abs/2612.19032)
![architecture](https://img.shields.io/badge/Visual_Thought_Action_Model-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/ByteDance_Seed-green)
[![project](https://img.shields.io/badge/project-blue)](https://visual-thought-action-model.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**VTA 用视觉思维把操作拆成语义子任务并想象为连贯视觉事件，再由逆动力学模型编译成动作接地记忆交给 VLA 专家高频控制，仅约 20 小时本体数据就在 RoboDojo-Open 取得 88.13% 视觉指令跟随率。**</p>

+ **Safety-Aware Diffusion Policies via Denoising-Time CBF Filtering for Robotic Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12245)
![architecture](https://img.shields.io/badge/Denoising_Time_CBF_Filter-red)
![task](https://img.shields.io/badge/Diffusion_Policy-magenta)
![organization](https://img.shields.io/badge/University_of_Michigan-green)
[![project](https://img.shields.io/badge/project-blue)](https://dasf-project.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**该工作在预训练扩散策略的去噪过程中直接施加离散时间控制屏障函数投影，把中间动作块改写为绕障轨迹且无需重训策略，每方法 300 次仿真试验的联合成功与安全率达 42.7%。**</p>

+ **PhysGuide: Steering Robotic Actions through Active Physical Perception**
[![paper](https://img.shields.io/badge/Arxiv_2612.13-blue)](https://arxiv.org/abs/2612.13239)
![architecture](https://img.shields.io/badge/Active_Physical_Perception_Harness-red)
![task](https://img.shields.io/badge/Embodied_Agent-magenta)
![organization](https://img.shields.io/badge/Peking_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**PhysGuide 用受控的视觉-触觉交互加共享全局 Transformer 估计器为 LLM 智能体提供物体质量、摩擦等属性估计，再由智能体选动作，PhysVarBench 上平均成功率 68.00%，领先最强 VLA/WAM 基线 47.63 个百分点。**</p>

+ **CoEvoDAgger: A Self-Improving Agentic DAgger Framework for Robot Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.13-blue)](https://arxiv.org/abs/2612.13474)
![architecture](https://img.shields.io/badge/Agentic_DAgger_Co_Evolution-red)
![task](https://img.shields.io/badge/Robot_Learning-magenta)
![organization](https://img.shields.io/badge/CFCS_School_of_Computer_Science_Peking_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CoEvoDAgger 在可逆探索树上让智能体教师与学生协同进化，用成功与失败分支对比把纠错经验沉淀为技能，交替接管与可逆交还降低分布错配，RoboCasa365 上教师修正成功率 79.2%、每次修正成本降 12.6%。**</p>

+ **Dynamics-Supervised Continuous Action Learning**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14443)
![architecture](https://img.shields.io/badge/ODE_Supervised_Continuous_Action-red)
![task](https://img.shields.io/badge/Action_Chunking-magenta)
![organization](https://img.shields.io/badge/University_of_Science_and_Technology_of_China-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/Wang-qishen/DSAL)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DSAL 用常微分方程解析解作为任意时刻的无积分误差监督，把连续性下沉到监督层，使策略一次并行生成整块动作，分布偏移下平均成功率最高提升 19.00 个百分点、动作头推理加速 8.93 到 12.56 倍。**</p>

+ **EXSM: A Compiled Physical Self-Model Framework for Embodied Foundation Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14455)
![architecture](https://img.shields.io/badge/Compiled_Physical_Self_Model-red)
![task](https://img.shields.io/badge/Robot_Foundation_Model-magenta)
![organization](https://img.shields.io/badge/Nanjing_Tech_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**EXSM 把机器人描述、物理定律库与控制器配置编译成可执行且带维度类型的自身模型并在线联合推断，直接替换冻结 VLA/WAM 接口两侧，在六个冻结模型上把跟踪误差相对静态 URDF 降低 4.0 到 5.4 倍。**</p>

+ **Genius-Holo: Unified Robot Learning with Semantic World Prediction**
[![paper](https://img.shields.io/badge/Arxiv_2612.15-blue)](https://arxiv.org/abs/2612.15208)
![architecture](https://img.shields.io/badge/Mixture_Of_Transformers_Holo-red)
![task](https://img.shields.io/badge/Robot_Foundation_Pretraining-magenta)
![organization](https://img.shields.io/badge/Jingshuo.ai-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Genius-Holo 以 Mixture-of-Transformers 双塔结构联合学习视觉语言理解、世界预测与动作生成，用 T-RAE 构造语义可解码的视频潜空间，LIBERO 与 RoboTwin 平均成功率分别达 99.2% 与 92.6%。**</p>

+ **BodyHarness: An Efficient Path Toward General-Purpose Humanoid Autonomy**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16041)
![architecture](https://img.shields.io/badge/VLM_Plus_Motor_Expert_Harness-red)
![task](https://img.shields.io/badge/Humanoid_Control-magenta)
![organization](https://img.shields.io/badge/The_Chinese_University_of_Hong_Kong_Shenzhen-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**BodyHarness 用预训练 VLM 分解子目标并调用共享生成式控制器骨干的电机专家，专家仅靠可微世界模型中的 rollout 训练轻量适配器，仅 100 A800 GPU 小时就让仿真与真实任务成功率达 96.7% 与 85%。**</p>

+ **SAVER: Leveraging Successful Demonstrations for Anomaly Diagnosis and Factor-Guided VLA Execution Recovery**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16278)
![architecture](https://img.shields.io/badge/Runtime_Diagnosis_And_Recovery-red)
![task](https://img.shields.io/badge/Long_Horizon_Task-magenta)
![organization](https://img.shields.io/badge/University_of_Science_and_Technology_Beijing-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SAVER 仅从成功执行学习出跨模态一致性与因子级边缘偏差，运行期用一致性打分检出异常、用校准边缘证据定位物理因子，再据诊断做局部恢复，LIBERO-10 上 ROC-AUC 92.70%、端到端成功率从 85.46% 提升到 92.24%。**</p>

+ **Learn, Then Edit: LLM-Agent Weight-Space Programming for Continual VLA Learning**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16706)
![architecture](https://img.shields.io/badge/Learn_Then_Edit_WSP-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/School_of_Mechanical_and_Aerospace_Engineering_Nanyang_Technological_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://lzrbit.github.io/ALTER/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ALTER 提出先学后改的 VLA 持续学习范式：梯度 LoRA 学会新任务后，由 GPT-6 Astra 智能体写无梯度程序直接编辑低秩更新，新任务成功率 73.7% 且旧任务遗忘被削减 88% 到 94%。**</p>

+ **Benchmarking and Improving Robot Policies under Timing Shifts of Uncontrolled Partners**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17541)
![architecture](https://img.shields.io/badge/Timing_Shift_CollaParte_Benchmark-red)
![task](https://img.shields.io/badge/Manipulation-magenta)
![organization](https://img.shields.io/badge/Seoul_National_University_of_Science_and_Technology-green)
[![project](https://img.shields.io/badge/project-blue)](https://worv-ai.github.io/collaparte/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ColLaParte 构造只改搭档时序的双臂基准，暴露动作分块把等待后的起步动作泄漏进等待段的问题，π0.5 在 8 到 16 秒停顿下从 46.4% 跌到 9.8%，Fermata 三种修补可拉回至 27% 到 34%。**</p>

+ **$Σ$-0: Learning Humanoid Dexterous Whole-Body Manipulation from Any Demonstration**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18396)
![architecture](https://img.shields.io/badge/Achieved_Geometry_Whole_Body_Policy-red)
![task](https://img.shields.io/badge/Imitation_Learning-magenta)
![organization](https://img.shields.io/badge/Shanghai_Jiao_Tong_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://shengyin1224.github.io/sigma0-humanoid/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Σ-0 以头、根、腕位姿与十个指尖位置构成的已达几何为统一接口，可在不匹配硬件与控制器的前提下混用遥操作与人体动捕示教，G1 任务上同分布成功率由 53.3% 提到 83.3%，未见物体由 8.3% 提到 61.7%。**</p>

+ **Lento 1.0: Unlocking Real-time Generalist Robot-Use Agents via Minimal-Complete Interfaces**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18627)
![architecture](https://img.shields.io/badge/Minimal_Complete_Agent_Robot_Interface-red)
![task](https://img.shields.io/badge/Robot_Foundation_Model-magenta)
![organization](https://img.shields.io/badge/Tsinghua_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://lento-1.github.io)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Lento 1.0 揭示机器人接口表达力的倒 U 效应，据此在最小完备接口处用 6.6k 条纯仿真轨迹训练 Qwen3.8-27B 智能体，配合云边协同实现 0.89 秒真机端到端延迟，比 GPT-6 Astra 快 10 倍以上。**</p>

+ **NetVLA: Networked Vision-Language-Action Models for Coordinated Multi-Robot Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17748)
![architecture](https://img.shields.io/badge/Networked_Shared_Scene_VLA-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/University_of_Nebraska-Lincoln-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**NetVLA 在边缘服务器上以持续 3D 场景统一融合多机器人观测并共享推理骨干，动作则由各机器人的本地 3D 动作专家生成，RoboFactory 两到四机器人任务上平均成功率 80.9%，比 π0.5 高 17.7 个百分点。**</p>

