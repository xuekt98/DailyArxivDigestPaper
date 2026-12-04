<!-- direction: world_model -->

+ **DyWAM: World Action Models with Imagination Dynamics for Efficient Robotic Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.01-blue)](https://arxiv.org/abs/2612.01719)
![architecture](https://img.shields.io/badge/Dynamic_World_Action_Model-red)
![task](https://img.shields.io/badge/World_Action_Model-magenta)
![organization](https://img.shields.io/badge/The_Hong_Kong_University_of_Science_and_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把世界动作模型的推理冗余拆成去噪步、世界与动作分支、世界 token 三层，用层级化学习到的路由逐层决定跳过哪些计算，在 LIBERO 上把每回合 FLOPs 降到基线的十一分之一同时守住 98.85% 的成功率。**</p>

+ **LeanWAM: Lean Imagination for Efficient World Action Model Training**
[![paper](https://img.shields.io/badge/Arxiv_2612.02-blue)](https://arxiv.org/abs/2612.02077)
![architecture](https://img.shields.io/badge/Boundary_Anchored_Sparse_Depth_Routing-red)
![task](https://img.shields.io/badge/World_Action_Model-magenta)
![organization](https://img.shields.io/badge/National_University_of_Singapore-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/Lexie-YU/LeanWAM)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**沿用预训练视频骨干的层次结构，用边界锚定的稀疏深度路由让未来 token 只在部分层参与更新，在保留原有视频预测目标与监督的前提下把训练 FLOPs 最多压到原来的三分之一并小幅提高成功率。**</p>

+ **Wander-VAG: Unified Video-Action-Geometry World Modeling for Causal Panoramic Exploration**
[![paper](https://img.shields.io/badge/Arxiv_2612.03-blue)](https://arxiv.org/abs/2612.03099)
![architecture](https://img.shields.io/badge/Triple_Flow_Mixture_Of_Transformers-red)
![task](https://img.shields.io/badge/World_Action_Model-magenta)
![organization](https://img.shields.io/badge/The_Hong_Kong_University_of_Science_and_Technology_Guangzhou-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把全景探索建模为视频、动作、几何三流共享 ERP 球面流形的联合转移状态，用因果混合注意力耦合三个专家与流匹配头，使 64 帧生成 FVD 从基线的 28.92 降到 24.13 并把循环一致性提到 2.31。**</p>

+ **Mid-JEPA: Learning Representations and Control through Multiscale Goal Decomposition**
[![paper](https://img.shields.io/badge/Arxiv_2612.03-blue)](https://arxiv.org/abs/2612.03235)
![architecture](https://img.shields.io/badge/Midpoint_Joint_Embedding_Predictive-red)
![task](https://img.shields.io/badge/JEPA-magenta)
![organization](https://img.shields.io/badge/Peking_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**在潜空间递归预测时间中点作为子目标，让目标分解与动作预测同时塑造视觉表征，在四个视觉目标条件环境上把控制成功率平均抬高 13.1 个百分点，部署时沿同一套子目标规划还能再提升 11.7 个点。**</p>

+ **MemE-WAM: Memory-Efficient World Action Models with Multiscale Context and Latent Transition Supervision**
[![paper](https://img.shields.io/badge/Arxiv_2612.03-blue)](https://arxiv.org/abs/2612.03426)
![architecture](https://img.shields.io/badge/Multiscale_Latent_Transition_WAM-red)
![task](https://img.shields.io/badge/World_Action_Model-magenta)
![organization](https://img.shields.io/badge/Tsinghua_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://thu-wangmx.github.io/MemE-WAM/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**让历史观测按时空多尺度逐级压缩，并只在训练期用潜转移专家约束压缩后的记忆既不丢细节又不增加推理开销，在 RMBench 拿到 87.0% 成功率同时把动作块推理延迟压到 244 毫秒。**</p>

+ **JudgeJEPA: Outcome-Aware Latent World Modeling via Group-Relative Feedback**
[![paper](https://img.shields.io/badge/Arxiv_2612.04-blue)](https://arxiv.org/abs/2612.04116)
![architecture](https://img.shields.io/badge/Outcome_Aware_Latent_World_Model-red)
![task](https://img.shields.io/badge/JEPA-magenta)
![organization](https://img.shields.io/badge/Tsinghua_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**让潜世界模型学着用语义判断来评价自己的预测：条件流匹配解码出多条轨迹假设，交给多模态大模型与几何反馈做组相对偏好，把 EgoDex 联合准确率从 38.24% 提到 59.75% 并在迷宫规划上取得满成功率。**</p>

+ **Fast and Adaptive Visual Memory for Video and World Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.04-blue)](https://arxiv.org/abs/2612.04174)
![architecture](https://img.shields.io/badge/Motion_Compensated_Tubelet_Codec-red)
![task](https://img.shields.io/badge/World_Model-magenta)
![organization](https://img.shields.io/badge/NVIDIA-green)
[![project](https://img.shields.io/badge/project-blue)](https://research.nvidia.com/labs/amri/projects/codecmem/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把视频与世界模型的历史记忆改造成运动补偿的 tubelet 编解码：先用光流把上一帧的重建搬过来，只在搬不动的地方补存多尺度 tubelet，在最长 60 秒上下文上以 18 倍更少的 FLOPs 排到 12 个基线之首。**</p>

+ **Synchro: Learning a Unified Video World Model with View-Time Autoregression**
[![paper](https://img.shields.io/badge/Arxiv_2612.04-blue)](https://arxiv.org/abs/2612.04228)
![architecture](https://img.shields.io/badge/View_Time_Autoregressive_World_Model-red)
![task](https://img.shields.io/badge/Video_as_World_Model-magenta)
![organization](https://img.shields.io/badge/UNC_Chapel_Hill-green)
[![project](https://img.shields.io/badge/project-blue)](https://synchro-world-model.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用视图-时间自回归把单人、多人与源视频探索统一进一个 1.3B 模型，靠共享记忆维持跨视角同步与长期一致，四人 20 秒 rollout 在两张 B200 上达到 63 FPS 吞吐，并能外推到 60 秒长程一致。**</p>

+ **Nostos: Towards Place Permanence in Interactive World Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.04-blue)](https://arxiv.org/abs/2612.04759)
![architecture](https://img.shields.io/badge/View_Aligned_Projective_Memory-red)
![task](https://img.shields.io/badge/Video_as_World_Model-magenta)
![organization](https://img.shields.io/badge/School_of_Computer_Science_and_Digital_Technologies_Aston_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://bincver.github.io/nostos)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**为流式视频扩散模型加一个视锥对齐的投影记忆：按 3D 视锥重叠检索历史视角、在像素空间 warp 回当前相机并配静态表面先验，只加 0.115% 可训练参数就把重访背景 PSNR 从 10.78 提到 16.46 dB。**</p>

+ **HiDi: Long-Horizon World Model Pretraining in High-Dimensional Semantic Space**
[![paper](https://img.shields.io/badge/Arxiv_2612.04-blue)](https://arxiv.org/abs/2612.04834)
![architecture](https://img.shields.io/badge/Uncompressed_Semantic_Flow_World_Model-red)
![task](https://img.shields.io/badge/World_Model-magenta)
![organization](https://img.shields.io/badge/ETH_Zurich-green)
[![project](https://img.shields.io/badge/project-blue)](https://mirlanium.com/hidi)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**在冻结 DINOv2-B 的 768 维未压缩特征空间里用单个流匹配 Transformer 自回归生成长程驾驶视频，成块预测把 16 秒 FVD 压到单帧目标的八分之一，自 rollout 微调后用更少参数与数据就超过了 Orbis 2。**</p>

+ **Why Reconstruction Hurts Driving: Minimal Sufficient World-Action Models via Action-Sensitive Bisimulation Flow Matching**
[![paper](https://img.shields.io/badge/Arxiv_2612.05-blue)](https://arxiv.org/abs/2612.05187)
![architecture](https://img.shields.io/badge/Action_Sensitive_Bisimulation_WAM-red)
![task](https://img.shields.io/badge/World_Action_Model-magenta)
![organization](https://img.shields.io/badge/School_of_Transportation_Science_and_Engineering_Harbin_Institute_of_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**先用 850 个真实场景证明 73.8% 的时序三维变化来自外生背景，再把生成式重建换成动作敏感双模拟度量收缩与确定性信息瓶颈，在 1800 次 MetaDrive 闭环评测里以 1.63M 参数跑到 248 Hz。**</p>

+ **Scaling Laws for End-to-End LeVJEPA Pretraining: Compute- and Data-Efficient Representation Learning**
[![paper](https://img.shields.io/badge/Arxiv_2612.06-blue)](https://arxiv.org/abs/2612.06223)
![architecture](https://img.shields.io/badge/LeVJEPA_Video_Encoder_Scaling-red)
![task](https://img.shields.io/badge/JEPA-magenta)
![organization](https://img.shields.io/badge/Yale_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**系统标定视频 JEPA 预训练的标度律，编码器从 5.5M 到 1.01B 参数、预训练约 17 万小时视频，测试损失与下游任务表现高度相关，并给出算力最优应更多分配给模型规模的结论。**</p>

<!-- direction: embodied_ai -->

+ **Not Where You Think: Which Steps Matter to Robot Policies**
[![paper](https://img.shields.io/badge/Arxiv_2612.03-blue)](https://arxiv.org/abs/2612.03212)
![architecture](https://img.shields.io/badge/Phase_Level_Error_Cost_Model-red)
![task](https://img.shields.io/badge/Robot_Learning-magenta)
![organization](https://img.shields.io/badge/Tsinghua_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://not-where-you-think.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用打断与修正两个受控量测出机器人策略每个阶段真正吃成本的时刻，证伪了「关键在接触事件」的假设：接近阶段的推挤要赔 7.4 到 34.1 个百分点，而抓握阶段只有 4.4 到 13.6 个点。**</p>

+ **CrossWAM: Imagine, Execute, Refine for Zero-Shot Cross-Embodiment Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.05-blue)](https://arxiv.org/abs/2612.05268)
![architecture](https://img.shields.io/badge/Imagination_Observation_Refiner-red)
![task](https://img.shields.io/badge/Manipulation-magenta)
![organization](https://img.shields.io/badge/Wangxuan_Institute_of_Computer_Technology_Peking_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**让世界动作模型的想象未来与本体无关：用视频修补抹掉源机械臂、把运动改写成抽象夹爪轨迹，再用想象-观测修正器闭环纠正未执行的动作，跨本体与跨相机同时迁移时成功率最多领先基线 22.1%。**</p>

+ **DexTacHIL-RL: Task-Constrained Human Intervention for Visuo-Tactile Dexterous Reinforcement Learning**
[![paper](https://img.shields.io/badge/Arxiv_2612.05-blue)](https://arxiv.org/abs/2612.05756)
![architecture](https://img.shields.io/badge/Task_Constrained_Hand_State_Path-red)
![task](https://img.shields.io/badge/Dexterity-magenta)
![organization](https://img.shields.io/badge/Graduate_School_of_Information_Sciences_Tohoku_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把灵巧操作的人类介入约束到一条 16 自由度手型的任务语义路径上，人和策略共用一个一维进度坐标并配合指尖触觉，在四个真实接触任务上把平均成功率从 43% 提到 90% 并缩短 26% 训练时间。**</p>

+ **The Camera Changes the Image, Not the Physics: Learning Robot Policies from View-Independent Consequences**
[![paper](https://img.shields.io/badge/Arxiv_2612.05-blue)](https://arxiv.org/abs/2612.05956)
![architecture](https://img.shields.io/badge/View_Independent_Consequence_Critic-red)
![task](https://img.shields.io/badge/Robot_Learning-magenta)
![organization](https://img.shields.io/badge/Mohamed_bin_Zayed_University_of_Artificial_Intelligence-green)
[![project](https://img.shields.io/badge/project-blue)](https://vovantuan1999a.github.io/vicol-project/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**改用动作后果而不是画面外观来判定策略对错：用一个只在规范视角训练的动作条件视频世界模型预测后果，池化成视角无关的教师信号监督策略，24 个 RoboCasa 任务上 π0 的新视角成功率从 14.6% 提到 39.2%。**</p>

+ **Next-WAM: Any-to-any World Action Model for Robotic Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.05-blue)](https://arxiv.org/abs/2612.05971)
![architecture](https://img.shields.io/badge/Mixture_Of_Transformers_Action_Expert-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/MMLab_The_Chinese_University_of_Hong_Kong-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用 Mixture-of-Transformers 把理解、生成与动作三个专家装进一个模型，文本给子任务指引、视觉预测未来观测、动作专家输出连续动作块，LIBERO 拿到 98.4% 成功率，LIBERO-Plus 达到 72.5%。**</p>

+ **Beyond Joint Generation: Learning Visual--Action Consistency in World Action Models for Cross-Embodiment Navigation**
[![paper](https://img.shields.io/badge/Arxiv_2612.05-blue)](https://arxiv.org/abs/2612.05977)
![architecture](https://img.shields.io/badge/Interleaved_Visual_Action_Diffusion-red)
![task](https://img.shields.io/badge/Visual_Navigation-magenta)
![organization](https://img.shields.io/badge/Zhejiang_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**指出世界动作模型联合生成时视觉与动作可能描述不同的物理转移，用交错潜序列在预训练里做稀疏锚点一致性、后训练里用 VISTA 对齐自生成轨迹，把 OpenFly 未见集成功率从 26.2% 提到 64.3%。**</p>

+ **Fast-RUA: Post-Training a Real-Time Robot-Use Agent**
[![paper](https://img.shields.io/badge/Arxiv_2612.06-blue)](https://arxiv.org/abs/2612.06021)
![architecture](https://img.shields.io/badge/Tool_Augmented_Robot_Use_Agent-red)
![task](https://img.shields.io/badge/Computer_Use_Embodied-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**让开源机器人代理直接调用 3D 感知工具替代手算相机内外参与几何关系，再用简洁推理轨迹做 SFT、仿真环境里做 RL，LIBERO 上 30 次更新约 10 小时收敛到 88.76%，工具调用可压到一秒以内。**</p>

+ **SeeingTouch: Grounding Touch in Vision for Contact-Rich Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.06-blue)](https://arxiv.org/abs/2612.06044)
![architecture](https://img.shields.io/badge/Tactile_To_Visual_Grounding-red)
![task](https://img.shields.io/badge/Tactile_Sensing-magenta)
![organization](https://img.shields.io/badge/Purdue_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://seeingtouch.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把异构触觉信号映射成规范接触表征，再渲染到夹爪上的 RGB 显示屏让相机直接看见，从而用纯视觉策略替代专用触觉编码器，1400 次真机试验里六任务平均成功率达 52.5%、加预测学习到 68.3%。**</p>

