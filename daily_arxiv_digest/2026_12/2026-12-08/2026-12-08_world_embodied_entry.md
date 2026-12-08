<!-- direction: world_model -->

+ **FieldProbe: Evidence-Grounded Composition of Hidden Force Fields in World Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.07-blue)](https://arxiv.org/abs/2612.07343)
![architecture](https://img.shields.io/badge/Field_Probe_Reader_Composition-red)
![task](https://img.shields.io/badge/Latent_Dynamics-magenta)
![organization](https://img.shields.io/badge/Department_of_Physics_University_of_California_San_Diego-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**让一段探针视频变成加速度图、再按已知物理定律与物体耦合组合进世界模型，在冻结 V-JEPA 2.1 特征上预注册的 805 组新数据中，固定定律比学出来的组合高 0.42 TDS。**</p>

+ **PhySpark: Physics-Aligned Post-Training for Video World Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.08-blue)](https://arxiv.org/abs/2612.08573)
![architecture](https://img.shields.io/badge/Physics_Aligned_Post_Training-red)
![task](https://img.shields.io/badge/Video_as_World_Model-magenta)
![organization](https://img.shields.io/badge/Johns_Hopkins_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用理想刚体仿真造「视频 + 3D 状态」成对数据做联合去噪后训练，仅 11.29 小时仿真就让视频世界模型在 Physics-IQ 固体力学上最高提升 10.8%，RoboTwin 2.0 策略成功率从 81.6% 升到 89.9%。**</p>

+ **LinearEWM: Linear-Time Action-Conditioned Embodied World Model as Robot Simulator**
[![paper](https://img.shields.io/badge/Arxiv_2612.10-blue)](https://arxiv.org/abs/2612.10559)
![architecture](https://img.shields.io/badge/URAE_Linear_Action_WM-red)
![task](https://img.shields.io/badge/Action_Conditioned_Prediction-magenta)
![organization](https://img.shields.io/badge/Peking_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把视频世界模型做成机器人闭环仿真器：用只有主干 0.2 倍参数的 RPE 加多视角 Plücker 适配器编码动作，四步蒸馏后单卡约 1 秒生成 40 帧，策略成功率在 RoboTwin 从 71.5% 升到 98.0%。**</p>

+ **CLoSe-WAM: Closed-Loop Self-Correction for World-Action Driving Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.05-blue)](https://arxiv.org/abs/2612.05381)
![architecture](https://img.shields.io/badge/Closed_Loop_Self_Correction_WAM-red)
![task](https://img.shields.io/badge/World_Action_Model-magenta)
![organization](https://img.shields.io/badge/University_of_Southern_California-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**让驾驶世界-动作模型在被真实日志重建的场景里自己开、由特权教师接管补救，用慢环加反事实配对训练，并在部署时免重训地在线校准转向，16B 模型在 NavSafe 上拿到 75.8 的驾驶分。**</p>

+ **SirenScene: Evaluating Video World Models in Emergency-Vehicle Scenarios**
[![paper](https://img.shields.io/badge/Arxiv_2612.06-blue)](https://arxiv.org/abs/2612.06567)
![architecture](https://img.shields.io/badge/SirenScene_EMV_Benchmark-red)
![task](https://img.shields.io/badge/Driving_Simulation-magenta)
![organization](https://img.shields.io/badge/Rochester_Institute_of_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用八个 CARLA 场景评测视频世界模型在应急车辆下的交通反应：跨十个开放权重模型、1,160 段视频，打开灯光与鸣笛对严格让行的配对差只有 -0.004，生成场景不等于生成反应。**</p>

+ **Being Before Seeing: Persistent Video Worlds on Geometric Scaffolds**
[![paper](https://img.shields.io/badge/Arxiv_2612.07-blue)](https://arxiv.org/abs/2612.07009)
![architecture](https://img.shields.io/badge/Geometric_Scaffold_World-red)
![task](https://img.shields.io/badge/Video_as_World_Model-magenta)
![organization](https://img.shields.io/badge/University_of_Hong_Kong-green)
[![project](https://img.shields.io/badge/project-blue)](https://yihua7.github.io/OnTo-website/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把几何放在外观之前：先建显式 3D 脚手架再渲染，用深度约束相机、让记忆挂在场景与物体上，配 Scene Harness 平均不到五分钟生成一个 500 米场景块，并可把同一条轨迹渲染成视觉训练数据。**</p>

+ **CS-WAM: Conformal Safety-Shielded Latent World-Action Models for Real-Time Out-of-Distribution Autonomous Driving**
[![paper](https://img.shields.io/badge/Arxiv_2612.07-blue)](https://arxiv.org/abs/2612.07204)
![architecture](https://img.shields.io/badge/Conformal_Safety_Shield_WAM-red)
![task](https://img.shields.io/badge/World_Action_Model-magenta)
![organization](https://img.shields.io/badge/School_of_Transportation_Science_and_Engineering_Harbin_Institute_of_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**给潜空间世界-动作模型加一层在线保形安全包络加闭式 KKT 纵向屏蔽：五个种子下覆盖率保持 89.8% 到 90.5%（静态保形塌到 42.5% 到 51.4%），2,400 段闭环 episode 全部零碰撞，中位延迟仅 1.59 ms。**</p>

+ **PanoPact: Grounding Video World Models with Panoramic Memory**
[![paper](https://img.shields.io/badge/Arxiv_2612.08-blue)](https://arxiv.org/abs/2612.08809)
![architecture](https://img.shields.io/badge/Panoramic_Memory_Video_WM-red)
![task](https://img.shields.io/badge/Video_as_World_Model-magenta)
![organization](https://img.shields.io/badge/TUM-green)
[![project](https://img.shields.io/badge/project-blue)](https://panopact.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把没被观察到的空间提前生成一次并存成全景，再以全景为条件沿新轨迹生成视频：留出房屋上两段视频的一致性达 32.9 dB PSNR，现有最强方法只有 19.4 dB。**</p>

+ **SealWM: Structured Visual World Model for Reinforcement Learning**
[![paper](https://img.shields.io/badge/Arxiv_2612.10-blue)](https://arxiv.org/abs/2612.10177)
![architecture](https://img.shields.io/badge/Semantic_Physical_Structured_WM-red)
![task](https://img.shields.io/badge/Model_Based_RL-magenta)
![organization](https://img.shields.io/badge/Case_Western_Reserve_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://ruiyang55.github.io/project/sealwm/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把 RSSM 的确定性状态拆成语义与物理（几何、运动）多流并互相交换信息，在 Atari100k 全部 26 个游戏上把 DreamerV3 的 IQM 提升 65.1%、人类归一化均值从 1.150 提到 2.589。**</p>

+ **AnyWM: One World Model Reads Any VLA's Trajectory to Anticipate Hidden Motion**
[![paper](https://img.shields.io/badge/Arxiv_2612.11-blue)](https://arxiv.org/abs/2612.11135)
![architecture](https://img.shields.io/badge/Trajectory_Intent_Decomposer-red)
![task](https://img.shields.io/badge/Planning_with_World_Model-magenta)
![organization](https://img.shields.io/badge/Department_of_Computer_Science_and_Technology_THUAI_Tsinghua_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**不改 VLA、只读它的动作轨迹：把轨迹切成短运动片段并按运动选专家，一套权重在 33 任务的 Peekaboo 上把六个 VLA 的平均成功率从 52.9% 提到 78.2%，几乎没微调的从 11.8% 提到 72.0%。**</p>

<!-- direction: embodied_ai -->

+ **Agentic Data Curation: Coding Agents Can Train Policies to Privileged-Code Success Rates**
[![paper](https://img.shields.io/badge/Arxiv_2612.06-blue)](https://arxiv.org/abs/2612.06252)
![architecture](https://img.shields.io/badge/Agentic_Data_Curation_Harness-red)
![task](https://img.shields.io/badge/Imitation_Learning-magenta)
![organization](https://img.shields.io/badge/UC_Berkeley-green)
[![project](https://img.shields.io/badge/project-blue)](https://xinyuezhu.com/agentic-data-curation/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**让 coding agent 反复写生成演示的特权代码、训策略并按失败修订代码与数据，跨 25 个任务九个基准把单任务平均成功率从基准官方的 39.7% 提到 98.0%，专治教师与学生的性能差。**</p>

+ **Isaac 0.5: Percepts Scale Control**
[![paper](https://img.shields.io/badge/Arxiv_2612.07-blue)](https://arxiv.org/abs/2612.07098)
![architecture](https://img.shields.io/badge/Isaac_Sparse_Embodied_FM-red)
![task](https://img.shields.io/badge/Robot_Foundation_Model-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把视频感知、具身推理与机器人控制统一进 36B 稀疏骨干，用自监督 percepts 目标替代动作标签：通用视频从 1,000 小时加到一百万小时后，同一动作损失阈值所需遥操作量从 5,884 小时降到 28 小时。**</p>

+ **RoboShadow: Benchmarking Bimanual Manipulation Policies in the Simulated Shadow of a Real Workbench**
[![paper](https://img.shields.io/badge/Arxiv_2612.09-blue)](https://arxiv.org/abs/2612.09980)
![architecture](https://img.shields.io/badge/Calibrated_Sim_Real_Shadow-red)
![task](https://img.shields.io/badge/Sim_to_Real-magenta)
![organization](https://img.shields.io/badge/Tsinghua_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://cscg.fit/roboshadow/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把仿真器做成真实双臂工作台的标定影子，51 个双臂任务上真机与仿真成功率相关 r=0.98，却显示十一个微调 VLA 与 WAM 最好只有 12.6% 成功率，而推理速度本身就是能力。**</p>

+ **WE-Dream: Generalizable Humanoid World-Action Models with Latent-Action Pretraining and Routed Attention**
[![paper](https://img.shields.io/badge/Arxiv_2612.10-blue)](https://arxiv.org/abs/2612.10741)
![architecture](https://img.shields.io/badge/Routed_Attention_Humanoid_WAM-red)
![task](https://img.shields.io/badge/Robot_Foundation_Pretraining-magenta)
![organization](https://img.shields.io/badge/WorldEngine_AI-green)
[![project](https://img.shields.io/badge/project-blue)](https://yuewangwe.github.io/WE-Dream/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用冻结潜在动作模型从最多 10k 小时人类第一视角视频迁移到 16B 人形世界-动作模型，ID、L1、L2 上分别超最强外部基线 42.2、51.7、65.0 个百分点，仅动作推理在单卡 RTX 5090 上延迟约 260 ms。**</p>

+ **ToaSt: Touch as a State for Agentic Robot Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.10-blue)](https://arxiv.org/abs/2612.10533)
![architecture](https://img.shields.io/badge/Tactile_Interpreter_State-red)
![task](https://img.shields.io/badge/Tactile_Sensing-magenta)
![organization](https://img.shields.io/badge/KAIST-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**让触觉以状态而非图像进入 VLM agent：训练触觉解释器把图像压成可被程序读取的物理状态，16 个任务上 Code-as-Policies 成功率从 73.6% 提到 85.3%，每 episode 成本反降 15%。**</p>

+ **OneExo: From One Demonstration to Generalizable Humanoid Loco-Manipulation with Exocentric Imagination**
[![paper](https://img.shields.io/badge/Arxiv_2612.10-blue)](https://arxiv.org/abs/2612.10940)
![architecture](https://img.shields.io/badge/Digital_Twin_Exocentric_Synthesis-red)
![task](https://img.shields.io/badge/Sim_to_Real-magenta)
![organization](https://img.shields.io/badge/Sun_Yat-sen_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://zhuikicn.github.io/OneExo-project-page/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用共享数字孪生把每个任务唯一一条真机演示扩成超过 3,200 条合成轨迹，并借身体锚定跨视角对齐补出特权第一视角监督，GR00T-N1.7 零样本转到实物 G1 后比真机数据策略高 17.5%。**</p>

+ **Humanoid World: A Comprehensive Benchmark for Humanoid Loco-Manipulation from Simulation to the Real World**
[![paper](https://img.shields.io/badge/Arxiv_2612.11-blue)](https://arxiv.org/abs/2612.11498)
![architecture](https://img.shields.io/badge/Real_Scene_Humanoid_Benchmark-red)
![task](https://img.shields.io/badge/Long_Horizon_Task-magenta)
![organization](https://img.shields.io/badge/MARS_Lab_Nanyang_Technological_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://humanoidworld.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用 LiDAR 与 3D 高斯泼溅重建 50 个真实场景、coding agent 造 1K 物理校验资产，给出 100 个任务（40 基础交互、20 灵巧操作、40 长时程组合），并把单任务零样本转移与长时程需微调分开呈现。**</p>

+ **SpaVLA: From Explicit 3D Spatial Understanding to Robotic Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.11-blue)](https://arxiv.org/abs/2612.11628)
![architecture](https://img.shields.io/badge/Spatial_QA_Conditioned_VLA-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/Zhejiang_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://blinleaf.github.io/spavla)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用 565K 条轨迹对齐的 3D 空间问答监督加上 3D 感知融合，让 VLM 把空间指令解析成显式答案再条件化动作专家：MMSI-Bench 48.6%、SimplerEnv-Spatial 65.6%，目标点位移超 20 厘米时真机成功率 68.8%。**</p>

