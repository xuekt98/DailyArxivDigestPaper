<!-- direction: world_model -->

+ **DualWM: Feature-Space Planning and Video Generation from a Single Diffusion Network**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29191)
![architecture](https://img.shields.io/badge/DualWM-red)
![task](https://img.shields.io/badge/World_Model-magenta)
![organization](https://img.shields.io/badge/Czech_Institute_of_Informatics_Robotics_and_Cybernetics_Czech_Technical_University_in_Prague-green)
[![project](https://img.shields.io/badge/project-blue)](https://jaibardhan.com/dualwm/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**单视频扩散网络同时充当特征空间与视频世界模型：首去噪步预测 DINOv2 特征供单步规划，DROID 规划误差从 4.3 cm 降至 2.6 cm，生成视频亦更优。**</p>

+ **Solis: Streaming Unified World Models for Robotic Interaction**
[![paper](https://img.shields.io/badge/Arxiv_2612.30-blue)](https://arxiv.org/abs/2612.30630)
![architecture](https://img.shields.io/badge/Solis-red)
![task](https://img.shields.io/badge/World_Action_Model-magenta)
![organization](https://img.shields.io/badge/Xian_Jiaotong_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://solis-robotics.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Solis 以单个视频扩散 Transformer 联合建模观测、动作与进度价值，用滚动扩散调度实现高频闭环反馈，LIBERO 四套件平均成功率 98.4%，RoboTwin 2.0 达 87.60%-88.94%。**</p>

+ **Multiple Shooting for Gradient-Based Planning with World Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.27-blue)](https://arxiv.org/abs/2612.27954)
![architecture](https://img.shields.io/badge/PALM_Multiple_Shooting-red)
![task](https://img.shields.io/badge/Planning_with_World_Model-magenta)
![organization](https://img.shields.io/badge/NYU-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**PALM 提出面向学习潜空间的一阶多打靶规划器，以增广拉格朗日放松动力学约束并把潜状态当优化变量；最长 Wall 穿越成功率 82%，远高于其他梯度规划器的至多 31%。**</p>

+ **See as I Move, Move as I See: World Modeling with Human Motion**
[![paper](https://img.shields.io/badge/Arxiv_2612.28-blue)](https://arxiv.org/abs/2612.28024)
![architecture](https://img.shields.io/badge/SeeMo_Visuomotor_Bridges-red)
![task](https://img.shields.io/badge/World_Model-magenta)
![organization](https://img.shields.io/badge/University_of_Pennsylvania-green)
[![project](https://img.shields.io/badge/project-blue)](https://lgai-research.github.io/SeeMo)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SeeMo 用双向 Visuomotor Bridges 连接冻结视频与运动生成器，统一动作条件视频生成与第一视角 3D 运动重建，PA-MPJPE 降低 6.6%，动作条件视频 FVD 比 EgoControl 降 28.9%。**</p>

+ **PhyState: From RGB to Physics-Grounded 4D Latent World Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.28-blue)](https://arxiv.org/abs/2612.28870)
![architecture](https://img.shields.io/badge/PhyState-red)
![task](https://img.shields.io/badge/Latent_Dynamics-magenta)
![organization](https://img.shields.io/badge/Stability_AI-green)
[![project](https://img.shields.io/badge/project-blue)](https://phystate.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**PhyState 从 RGB 预测物理落地的 4D 未来：由 4D 微调的紧凑潜空间滚动预测 3D 点轨迹、速度与碰撞，单帧 RGB 即可匹配 PointWorld-L，并优于视频生成基线的绳操作 MPC。**</p>

+ **GeoFirst: Learning World-Consistent Geometry for Robust Robot Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29886)
![architecture](https://img.shields.io/badge/GC_WAM-red)
![task](https://img.shields.io/badge/World_Action_Model-magenta)
![organization](https://img.shields.io/badge/Institute_of_Automation_Chinese_Academy_of_Sciences-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**GC-WAM 用度量深度预测替换 RGB 未来监督，结合跨视角 InfoNCE 一致性与几何优先课程；LIBERO Plus 平均成功率 79.7%，较 RGB 基线提升 29.8 个百分点。**</p>

+ **Masked Video-Action Prediction**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29977)
![architecture](https://img.shields.io/badge/VAJP_Interleaved_Transformer-red)
![task](https://img.shields.io/badge/World_Action_Model-magenta)
![organization](https://img.shields.io/badge/University_of_Southern_California-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/Zihan-Zoe/VA-Joint-Predictor)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**VAJP 把轨迹写成帧与动作交错序列，用单个双向 Transformer 靠不同掩码完成预测、动作推断与规划；1.15M 参数单次 1.8 ms 前向免 CEM，在 3D Cube 与流体任务上超过更大基线。**</p>

+ **ForceWorld: A Force World Simulator with Visual and Force Feedback**
[![paper](https://img.shields.io/badge/Arxiv_2612.30-blue)](https://arxiv.org/abs/2612.30334)
![architecture](https://img.shields.io/badge/ForceWorld-red)
![task](https://img.shields.io/badge/Learned_Simulator-magenta)
![organization](https://img.shields.io/badge/Current_Robotics-green)
[![project](https://img.shields.io/badge/project-blue)](https://forceworldsimulator.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ForceWorld 在预训练视频扩散 Transformer 中联合去噪多视角视频与关节力矩，提供视觉与力反馈的闭环仿真，力矩预测 RMSE 较 TACO 降 26.6%，策略评估与真机相关性达 0.956。**</p>

+ **Res-JEPA: Residual Prediction for Latent World Modeling**
[![paper](https://img.shields.io/badge/Arxiv_2612.30-blue)](https://arxiv.org/abs/2612.30832)
![architecture](https://img.shields.io/badge/Res_JEPA-red)
![task](https://img.shields.io/badge/JEPA-magenta)
![organization](https://img.shields.io/badge/Southern_University_of_Science_and_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Res-JEPA 让潜世界模型保留当前表示、显式预测动作条件残差，并配动作与物理双层 grounding，四个目标条件规划基准平均成功率 92.20%，OGBench-Cube 达 95.40%。**</p>

+ **Inertial-JEPA: Efficient Object-Centric World Modeling Based on Inertial Residuals**
[![paper](https://img.shields.io/badge/Arxiv_2612.26-blue)](https://arxiv.org/abs/2612.26477)
![architecture](https://img.shields.io/badge/Inertial_JEPA-red)
![task](https://img.shields.io/badge/JEPA-magenta)
![organization](https://img.shields.io/badge/College_of_Urban_and_Environmental_Sciences_Peking_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/TianchiXu1/injepa)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Inertial-JEPA 受惯性定律启发，以物体表示线性外推的惯性残差加注意力残差混合器建模交互，仅用约 2% CLEVRER 训练样本即匹配 SOTA，MOVi-C 最终步 rollout 误差低约 20%。**</p>

+ **WorldAtlas: A Unified Large-Scale Benchmark for World Generation toward World Intelligence**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29238)
![architecture](https://img.shields.io/badge/WorldAtlas-red)
![task](https://img.shields.io/badge/World_Model-magenta)
![organization](https://img.shields.io/badge/OpenEnvision-green)
[![project](https://img.shields.io/badge/project-blue)](https://openenvision.org/WorldAtlas)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**WorldAtlas 是统一的世界生成基准，含 5,000 条图像条件规格、960 条记忆输入与 4,961 条参考视频，审计 44 个模型/变体并揭示视觉保真度与世界一致性之间的持续张力。**</p>

<!-- direction: embodied -->

+ **Worlds Teach, Actions Execute: Decoupled World-to-Action Distillation for Robot Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.23-blue)](https://arxiv.org/abs/2612.23828)
![architecture](https://img.shields.io/badge/DAWN-red)
![task](https://img.shields.io/badge/Manipulation-magenta)
![organization](https://img.shields.io/badge/School_of_Data_Science_Fudan_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://logosintelligencelab.github.io/DAWN/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DAWN 仅在训练期把世界模型当教师，用辅助外观分支解耦视觉细节，部署只留独立动作模型；RTX 4090 推理延迟从 148.5 ms 降到 79.6 ms（降 46.4%），多基准成功率相近。**</p>

+ **DirectAct: Action Experts Can Just Predict the Action Chunk without Denoising**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29037)
![architecture](https://img.shields.io/badge/DirectAct-red)
![task](https://img.shields.io/badge/Action_Chunking-magenta)
![organization](https://img.shields.io/badge/Peking_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/iPPLab/DirectAct)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DirectAct 将动作内容嵌入置零并直接监督整个动作块，让 WAM 与 VLA 的动作专家无需迭代去噪、单次前向预测动作块，Fast-WAM/RoboTwin 上仅落后十步流匹配不到 0.25 个百分点。**</p>

+ **FRAME: Fact-Grounded Reasoning and Arbitration for Multiple Embodied Agents on Edge Devices**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22655)
![architecture](https://img.shields.io/badge/FRAME-red)
![task](https://img.shields.io/badge/Embodied_Agent-magenta)
![organization](https://img.shields.io/badge/Yuanpei_College_Peking_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**FRAME 面向资源受限边缘设备的小 VLM 设计半中心化协调框架，用共享协调记忆管理上下文与执行调度，任务完成率在 MAP-THOR 从 63.91% 升至 90.97%，4B 模型可胜过 32B 基线。**</p>

+ **Bayesian-RUA: Posterior-Guided Epistemic Control Across Robot-Use Agents**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22791)
![architecture](https://img.shields.io/badge/Bayesian_RUA-red)
![task](https://img.shields.io/badge/Manipulation-magenta)
![organization](https://img.shields.io/badge/IDEA_Research-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/DataArcTech/Bayesian-RUA)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Bayesian-RUA 给机器人使用代理加后验引导的认知控制层，用深度混合校准、失败跟踪与 GP-UCB 抓取搜索应对传感器退化，27B-RL 在 Hard-Drift 下成功率从 45.8% 升至 79.2%。**</p>

+ **UViP: Learning Action-Aligned Sensor Utility for Adaptive Visuotactile Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.23-blue)](https://arxiv.org/abs/2612.23979)
![architecture](https://img.shields.io/badge/UViP-red)
![task](https://img.shields.io/badge/Tactile_Sensing-magenta)
![organization](https://img.shields.io/badge/Tsinghua_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://ggkiller-air.github.io/UViP-Page/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**UViP 用冻结教师在遮蔽各传感器组后的动作损失变化，从专家演示无标注提取窗口级带符号传感器效用并调制特征与注意力，视觉触觉操作平均成功率较 Diffusion Policy 分别提升 11.4 与 22.5 个百分点。**</p>

+ **Predicting Semantic Latents for Robust and Efficient World-Action Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.24-blue)](https://arxiv.org/abs/2612.24777)
![architecture](https://img.shields.io/badge/SLAP-red)
![task](https://img.shields.io/badge/Manipulation-magenta)
![organization](https://img.shields.io/badge/Carnegie_Mellon_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://nickgong1.github.io/slap-project/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SLAP 将视频生成模型后训练为预测未来 DINO 语义潜变量与动作的逆动力学模型，单次前向免多步视频去噪；每任务 30 条演示即超过 π0.5，LIBERO-Plus 上仅用 1/50 训练数据且速度翻倍。**</p>

+ **ST-ICL: Spatiotemporal In-Context Learning from Demonstrations for Robotic Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.28-blue)](https://arxiv.org/abs/2612.28200)
![architecture](https://img.shields.io/badge/ST_ICL-red)
![task](https://img.shields.io/badge/Imitation_Learning-magenta)
![organization](https://img.shields.io/badge/Xiamen_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ST-ICL 通过时间对齐与光流运动引导感知从单条演示上下文学习操作策略，在自建 RoboCasa-ICL 上未见任务成功率 28.9%（高 7.3 个百分点），真实 Franka Research 3 上以 65.0% 超过 π0.5。**</p>

+ **Act, Observe, Evolve: Dynamics-Grounded Real2Sim2Real for Adaptive Deformable Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.28-blue)](https://arxiv.org/abs/2612.28265)
![architecture](https://img.shields.io/badge/AOE_Real2Sim2Real-red)
![task](https://img.shields.io/badge/Sim_to_Real-magenta)
![organization](https://img.shields.io/badge/Tsinghua_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://tsingqingyun.github.io/AOE-Act-Observe-Evolve/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**AOE 提出以动力学为锚的 Real2Sim2Real 框架，让智能体借真实交互与 4D 监督校准可变形资产并在仿真中并行实验，仿真绳索布线 8 个布局解出 7 到 8 个，真实任务成功率从 69.2% 升至 84.6%。**</p>

+ **URA: Universal Real-World Adaptation for Humanoid Motion Tracking in Minutes**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29055)
![architecture](https://img.shields.io/badge/URA_WAV_Transformer-red)
![task](https://img.shields.io/badge/Humanoid_Control-magenta)
![organization](https://img.shields.io/badge/Galbot-green)
[![project](https://img.shields.io/badge/project-blue)](https://ura-humanoid.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**URA 基于跨 61 个人形预训练的无特权 World-Action-Value Transformer，以数分钟真机 rollout 校准世界模型并改进跟踪器，Unitree-G1 上 12 个设置全局跟踪误差降 5-21%，舞蹈专家降 69%。**</p>

+ **TacFRS: Plug-in Flow Reversal for High-Frequency Tactile Revision of VLA Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.30-blue)](https://arxiv.org/abs/2612.30045)
![architecture](https://img.shields.io/badge/TacFRS-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/Tsinghua_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**TacFRS 用有限步流反转把冻结 VLA 的预测动作编码为结构化噪声，再以触觉条件解码器在基础策略更新间高频修正动作，四个真实操作任务上 SmolVLA 成功率由 28.75% 升至 41.25%，π0.5 由 53.75% 升至 67.50%。**</p>

+ **RoLT: Robot Learning with Text**
[![paper](https://img.shields.io/badge/Arxiv_2612.30-blue)](https://arxiv.org/abs/2612.30082)
![architecture](https://img.shields.io/badge/RoLT-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/Meta-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/facebookresearch/RoLT)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**RoLT 用标准 VLM 将机器人动作预测为稀疏 Ramer-Douglas-Peucker 文本并输入两帧图像，在 LIBERO、RoboTwin 2.0、RoboCasa-GR1 上分别达 99.1%、88.9%、61.0% 成功率，控制频率 15-20 Hz。**</p>

+ **When to Observe Again: Adaptive Execution Horizons for World Action Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.24-blue)](https://arxiv.org/abs/2612.24268)
![architecture](https://img.shields.io/badge/WM_Horizon-red)
![task](https://img.shields.io/badge/Action_Chunking-magenta)
![organization](https://img.shields.io/badge/Tsinghua_Shenzhen_International_Graduate_School_Tsinghua_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**WM-Horizon 训练无关地依据动作查询对观测 token 与想象未来 token 的注意力密度对数比自适应选择动作块执行时域，RoboTwin 成功率从 80.53% 升至 89.22%，真机试验 51/60 胜固定 16 步。**</p>

+ **SkillGEM: Agentic Skill Discovery through Action-Effect Mining - A Case Study on Real-World Robot Garment Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25417)
![architecture](https://img.shields.io/badge/SkillGEM-red)
![task](https://img.shields.io/badge/Long_Horizon_Task-magenta)
![organization](https://img.shields.io/badge/National_University_of_Singapore-green)
[![project](https://img.shields.io/badge/project-blue)](https://whiteeurya.github.io/SkillGEM/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SkillGEM 通过挖掘行动与观测效果的不一致从视觉语言代理零样本经验中固化可复用操作技能，单件 T 恤学到的冻结技能库在七件未见 T 恤上达 93.3% 展开成功率，基座仅 52.4%。**</p>

+ **Unsupervised Discovery of Kinematics-Regularized Action Abstractions for Robotic Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.28-blue)](https://arxiv.org/abs/2612.28315)
![architecture](https://img.shields.io/badge/Variational_Action_Abstraction-red)
![task](https://img.shields.io/badge/Manipulation-magenta)
![organization](https://img.shields.io/badge/School_of_Mechanical_Engineering_Xi’an_Jiaotong_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://xiaolanliu.github.io/Discovery-of-Action-Abstraction/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**该工作提出变分框架从未分段演示无监督发现运动学正则的动作抽象，以专门动作专家加因果路由器执行，RoboTwin 上自动发现四个技能达 90.7% 平均成功率，真机平均成功率 79.5%。**</p>

+ **Where Does Cluttered Manipulation Stand? A Six-Paradigm SOTA Audit on FetchBench++**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25782)
![architecture](https://img.shields.io/badge/FetchBench_PlusPlus-red)
![task](https://img.shields.io/badge/Manipulation-magenta)
![organization](https://img.shields.io/badge/IRMV_Lab_Shanghai_Jiao_Tong_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://irmvlab.github.io/fetchbench-leaderboard/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**FetchBench++ 在 52 个杂乱取物任务上审计六大操作范式，以 FCL 精确网格判定无碰撞抓取：最佳开源模块化流水线仅解 21.2%，零样本 VLA 全为 0%，gpt-6.3-astra 经增强后从 3.8% 升至 25.0%。**</p>

