<!-- direction: aigc_generation -->

+ **Design2Real: Programmable Indoor Walkthrough Video Generation from Floor Plans**
[![paper](https://img.shields.io/badge/Arxiv_2612.24-blue)](https://arxiv.org/abs/2612.24569)
![architecture](https://img.shields.io/badge/Agentic_3D_Scene_Program-red)
![task](https://img.shields.io/badge/Scene_Generation-magenta)
![organization](https://img.shields.io/badge/Westlake_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://chenxi-song.github.io/design2real/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 Design2Real：由编码智能体把平面图与家具请求编译成可校验的 3D 场景程序并渲染深度-表面-朝向代理视频，驱动参考到视频模型，配合区域路由参考条件与 3D 对象回访记忆保持长程外观一致。**</p>

+ **Unsupervised Concept Discovery with Dirichlet Concept Diffusion Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.20-blue)](https://arxiv.org/abs/2612.20190)
![architecture](https://img.shields.io/badge/Dirichlet_Concept_Diffusion_Model-red)
![task](https://img.shields.io/badge/Diffusion_Model-magenta)
![organization](https://img.shields.io/badge/Cornell_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/Yuchong-Geng/dcdm)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DCDM 把无监督概念发现嵌入扩散生成：为每个输入推断概念中心上的 Dirichlet 分布并以此塑造前向均值与反向去噪，无需类别标签、属性标注、文本描述或文生图先验，即可学出连贯原型并支持概念干预。**</p>

+ **PACE: Phase-Dispersion-Aware Cache Scheduling for Accelerating Diffusion Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29356)
![architecture](https://img.shields.io/badge/Phase_Dispersion_Aware_Cache-red)
![task](https://img.shields.io/badge/Video_Acceleration-magenta)
![organization](https://img.shields.io/badge/Peking_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**PACE 通过相位色散分析指出缓存加速的结构损坏主要在傅里叶相位，按标定曲线的等质量分位放置全计算锚点；免训练即插即用，在相同函数评估次数下把视频生成 PSNR 比 SeaCache 提升 6.5–13.6 dB。**</p>

+ **RACE: Refresh-Anchored Cache for Diffusion Acceleration**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21869)
![architecture](https://img.shields.io/badge/Refresh_Anchored_Cache-red)
![task](https://img.shields.io/badge/Video_Acceleration-magenta)
![organization](https://img.shields.io/badge/JD.com-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/ysng123/RACE)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**RACE 是免训练缓存加速框架：用演化状态引导复用步速度外推，并以刷新端点误差积分校正已累积的状态偏差；在 FLUX.1-dev 同延迟下 PSNR 由 SeaCache 的 27.03 dB 升至 30.26 dB。**</p>

+ **ReCast: Customizing and Recasting Subjects on the Fly in Streaming Video Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25882)
![architecture](https://img.shields.io/badge/Role_Memory_Guided_ReCast-red)
![task](https://img.shields.io/badge/Controllable_Generation-magenta)
![organization](https://img.shields.io/badge/University_of_Science_and_Technology_of_China-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ReCast 面向流式视频生成的参考主体切换：冻结因果骨干只训轻量组件，由角色记忆头从注意力读出主体位置并路由屏蔽旧主体 token；SwitchBench 上切换成功率达 87.2% 与 83.4%，延迟低一个数量级。**</p>

+ **Causal Parallel Decoding Distillation for Few-Step Autoregressive Video Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.27-blue)](https://arxiv.org/abs/2612.27215)
![architecture](https://img.shields.io/badge/Causal_Parallel_Decoding_Distillation-red)
![task](https://img.shields.io/badge/Diffusion_Distillation-magenta)
![organization](https://img.shields.io/badge/NVIDIA-green)
[![project](https://img.shields.io/badge/project-blue)](https://research.nvidia.com/labs/genair/causal-pdd)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Causal PDD 用单阶段蒸馏同时匹配因果教师的分块轨迹与双向教师的窗口分布，并配可学习 KV 压缩与检索器；每块仅需 4 个 block 步，长视频 KV 缓存显存最高降低 72%。**</p>

+ **CrowdDirector: Controllable Multi-Human Motion Generation via Sparse Social Coordination**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29413)
![architecture](https://img.shields.io/badge/SocialDiT_BodyDiT-red)
![task](https://img.shields.io/badge/Motion_Generation-magenta)
![organization](https://img.shields.io/badge/University_of_Pennsylvania-green)
[![project](https://img.shields.io/badge/project-blue)](https://yh2371.github.io/crowddirector)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CrowdDirector 将多人动作生成拆为全局社交协调与局部身体合成：SocialDiT 联合去噪根、头与腕轨迹并支持关系命令，BodyDiT 生成全身动作，在 Embody3D 上达 SOTA 且 32 人场景可达 24.4 FPS。**</p>

+ **OctoPhys: Orthogonal Disentanglement of Concurrent Events for Physically Plausible Video Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29445)
![architecture](https://img.shields.io/badge/OctoPhys_Orthogonal_Disentanglement-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/Virginia_Tech-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**OctoPhys 针对并发物理事件相互纠缠的问题，用正交目标抑制独立事件间的干扰、用对齐目标促进每个事件的物理合理动力学，并发布含 300 条多事件提示的 OctoPhysBench，在 VideoPhy2 等基准领先。**</p>

<!-- direction: aigc_editing -->

+ **Agentic Programming of Articulated Motion for Video Authoring and Editing**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25288)
![architecture](https://img.shields.io/badge/Agentic_Motion_Program-red)
![task](https://img.shields.io/badge/Video_Editing-magenta)
![organization](https://img.shields.io/badge/Carnegie_Mellon_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://maxwelljon.es/agentic-motion/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**该方法把场景与铰接运动写成可执行的 3D 程序并在连续编辑中保留，由视觉工具辅助的 LLM 智能体编写与修订运动程序；用户研究显示提示遵循率从 81.9% 升至 91.5%，编辑成功率从 21.0% 升至 78.1%。**</p>

+ **Chain-of-World: Video Editing Where the World Follows the Laws of Physics**
[![paper](https://img.shields.io/badge/Arxiv_2612.26-blue)](https://arxiv.org/abs/2612.26047)
![architecture](https://img.shields.io/badge/Chain_of_World_Editor-red)
![task](https://img.shields.io/badge/Instruction_Editing-magenta)
![organization](https://img.shields.io/badge/SJTU-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Chain-of-World 用视觉语言教师生成描述物理变化的思维链提示监督推理器与编辑器，并把该监督蒸馏进独立编辑器；构建 6.2K 训练样本与 140 段视频的 CoW-Bench，编辑成功率达 77.1%，远高于基础模型的 41.4%。**</p>

<!-- direction: recon_3d -->

+ **OpenVGL: Multi-view Pre-training Enables Efficient Visual Geometry Learning**
[![paper](https://img.shields.io/badge/Arxiv_2612.27-blue)](https://arxiv.org/abs/2612.27228)
![architecture](https://img.shields.io/badge/OpenVGL_MultiView_Pretrain-red)
![task](https://img.shields.io/badge/Multi_View_Reconstruction-magenta)
![organization](https://img.shields.io/badge/Cornell_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://open-vgl.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**OpenVGL 先在约 4M 无标注视频片段上以稠密对应预测预训练多视角 Transformer，再用仅 50K 公开 3D 标注序列适配，所获模型匹配或超过用数百万 3D 标注序列训练的现有方法，并提供全公开可复现配方。**</p>

+ **MetHoR: Metric Hand Motion Reconstruction from Egocentric Videos**
[![paper](https://img.shields.io/badge/Arxiv_2612.28-blue)](https://arxiv.org/abs/2612.28413)
![architecture](https://img.shields.io/badge/MetHoR_TwinBox_CaliFlow-red)
![task](https://img.shields.io/badge/Object_Reconstruction-magenta)
![organization](https://img.shields.io/badge/Shanghai_Jiao_Tong_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://yeezie6.github.io/MetHoR/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MetHoR 解决第一人称视频中手部出画截断导致的度量深度偏差：TwinBox 将可见框与完整手框的裁剪配对到同一 3D 目标，CaliFlow 在带误差与丢点的轨迹上细化；在未见 H2O 上将 W-MPJPE 降低 58%。**</p>

+ **LatentSurflo: Generative Model of Consistent 3D Surface Flows**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29386)
![architecture](https://img.shields.io/badge/LatentSurflo_Coupled_Flows-red)
![task](https://img.shields.io/badge/Scene_Reconstruction-magenta)
![organization](https://img.shields.io/badge/École_Nationale_des_Ponts_et_Chaussées-green)
[![project](https://img.shields.io/badge/project-blue)](https://anttwo.github.io/latentsurflo/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**LatentSurflo 用两个耦合流匹配模型建模表面分布：潜变量流先采样一致场景潜码，点流再按需采样 3D 点，图像条件生成网格器输出精细网格；在 8 个室内外基准 1 到 16 视角上取得最佳 F-score。**</p>

+ **InfraGen: Metric-Anchored and Morphology-Consistent Generative 3D Reconstruction of Roadside Infrastructure from Sparse Street-view Images**
[![paper](https://img.shields.io/badge/Arxiv_2612.26-blue)](https://arxiv.org/abs/2612.26194)
![architecture](https://img.shields.io/badge/InfraGen_TestTime_Optimization-red)
![task](https://img.shields.io/badge/Multi_View_Reconstruction-magenta)
![organization](https://img.shields.io/badge/Wuhan_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**InfraGen 面向稀疏街景的路侧基础设施重建：选可靠主视角初始化生成式补全，再以投影对齐、度量锚定与骨架共识做测试时优化；WHU-Infra3D 上 Chamfer 距离由 0.1113 m 降至 0.0767 m，成功率达 96.49%。**</p>

+ **RigiTree: Pose-Free 4D Reconstruction of Dynamic Urban Scenes from a Moving Camera Rig**
[![paper](https://img.shields.io/badge/Arxiv_2612.27-blue)](https://arxiv.org/abs/2612.27727)
![architecture](https://img.shields.io/badge/RigiTree_Rig_Aware_4D-red)
![task](https://img.shields.io/badge/Gaussian_Splatting-magenta)
![organization](https://img.shields.io/badge/ETH_Zurich-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/Irautak/Panoramic_rec4D)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**RigiTree 仅凭标定移动相机 rig 的图像，把动态城市场景重建为显式 4D 高斯：融合 rig 感知 SfM、跨相机目标关联与自运动补偿场景流检测，位姿误差较单相机降低 9× 与 63×，并发布 ReplayDrive 基准。**</p>

+ **MoM: Metric World Mapping on Maps**
[![paper](https://img.shields.io/badge/Arxiv_2612.28-blue)](https://arxiv.org/abs/2612.28885)
![architecture](https://img.shields.io/badge/MultiView_Map_Grounded_Mapping-red)
![task](https://img.shields.io/badge/Scene_Reconstruction-magenta)
![organization](https://img.shields.io/badge/University_College_London-green)
[![project](https://img.shields.io/badge/project-blue)](https://nianticspatial.github.io/mom)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MoM 以 2D 街道地图为几何与度量先验，用多视角 Transformer 联合预测重力对齐的度量 3D 几何和 3-DoF 地图定位，并配子图位姿图优化；KITTI 无回环 ATE 4.32 m，LaMAria 平均 ATE 2.07 m。**</p>

+ **PhysPony: Physics-Aware Global Horse Motion Reconstruction from In-the-Wild Videos**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29285)
![architecture](https://img.shields.io/badge/PhysPony_Physics_Refined_Tracking-red)
![task](https://img.shields.io/badge/Object_Reconstruction-magenta)
![organization](https://img.shields.io/badge/University_of_Pennsylvania-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/yh2371/PhysPony)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**PhysPony 统一全局轨迹估计、局部关节重建与基于 hSMAL 模拟智能体的逐序列物理测试时细化，从野外视频恢复马匹全局一致动作；足部高度方差较 Ponymation 降低超过 43%，在三组数据集上轨迹最连贯。**</p>

