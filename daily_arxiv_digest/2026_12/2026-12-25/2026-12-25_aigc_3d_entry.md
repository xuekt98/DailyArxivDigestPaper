<!-- direction: aigc_generation -->

+ **From Parts to Sim: Bottom-Up Autoregressive Generation of Sim-Ready 3D Assets**
[![paper](https://img.shields.io/badge/Arxiv_2612.39-blue)](https://arxiv.org/abs/2612.39800)
![architecture](https://img.shields.io/badge/PartsToSim-red)
![task](https://img.shields.io/badge/3D_Generation-magenta)
![organization](https://img.shields.io/badge/Fudan_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://yinoqifu00.github.io/parts-to-sim/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把细粒度几何部件与刚性运动链作为两级相连层次，自回归统一生成几何、铰链关节与含关节动力学的物理属性，输出可进仿真的关节 3D 资产；PartNet-Mobility 上 PSNR 12.17、运动学准确率 0.92，优于 Articraft 等基线。**</p>

+ **Imprint Learning for Few-Step Generative Modeling**
[![paper](https://img.shields.io/badge/Arxiv_2612.35-blue)](https://arxiv.org/abs/2612.35006)
![architecture](https://img.shields.io/badge/Imprint_Learning-red)
![task](https://img.shields.io/badge/Diffusion_Distillation-magenta)
![organization](https://img.shields.io/badge/MIT_CSAIL-green)
[![project](https://img.shields.io/badge/project-blue)](https://rayryz.github.io/imprint-learning/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Imprint Learning 是无需参考图与外部奖励的少步蒸馏后训练框架：按 prompt 筛选 teacher 生成目标，并用吸引场在 teacher 特征空间保持目标属性；4 步 SD3.5-Medium 在 512×512 取得最低 FID 与最高多样性，推理延迟降低 5.2 倍。**</p>

+ **GenDynA: Generating 4D Surface Dynamics for Static Avatars from Video Diffusion Priors**
[![paper](https://img.shields.io/badge/Arxiv_2612.35-blue)](https://arxiv.org/abs/2612.35497)
![architecture](https://img.shields.io/badge/GenDynA-red)
![task](https://img.shields.io/badge/4D_Generation-magenta)
![organization](https://img.shields.io/badge/Max_Planck_Institute_for_Informatics_Saarland_Informatics_Campus-green)
[![project](https://img.shields.io/badge/project-blue)](https://vcai.mpi-inf.mpg.de/projects/GenDyna)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**GenDynA 从静态纹理模板出发，组合运动驱动与视角插值视频扩散模型合成多运动、多视角同步表演，配准得到时空一致的 4D 序列并监督神经动态化身，支持裙装等大幅衣物运动；PSNR 26.55、LPIPS 0.0502、FVD 18.1，优于单样本化身基线。**</p>

+ **CHIME: Camera-Controllable Egocentric Interaction Generation via Dynamic Positional Warping**
[![paper](https://img.shields.io/badge/Arxiv_2612.36-blue)](https://arxiv.org/abs/2612.36132)
![architecture](https://img.shields.io/badge/CHIME-red)
![task](https://img.shields.io/badge/Controllable_Generation-magenta)
![organization](https://img.shields.io/badge/Institute_of_Computing_Technology_Chinese_Academy_of_Sciences-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CHIME 以初始图像、3D 手部轨迹与目标相机路径为输入生成第一人称交互视频：预测初始可见点在手-物运动中的位移并投影到目标视角，动态更新参考 token 位置编码；在 EgoVid 与 EgoDex 上取得最优配对重建、最低对齐关节误差与最低相机误差。**</p>

+ **AXEL: Axial Attention with Centered Linear Compensation for Efficient Video Diffusion**
[![paper](https://img.shields.io/badge/Arxiv_2612.41-blue)](https://arxiv.org/abs/2612.41284)
![architecture](https://img.shields.io/badge/AXEL-red)
![task](https://img.shields.io/badge/Video_Acceleration-magenta)
![organization](https://img.shields.io/badge/Peking_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**AXEL 用双分支注意力改造视频扩散：WHT 分支把三维自注意力分解为宽、高、时间三轴一维 softmax，并行 Centered Linear 分支补低秩全局交互，近线性成本且保留分辨率外推；相对 50 步稠密基线最高 92 倍去噪加速，单张 H800 处理 Wan 2.1-14B-480p 少于 5 秒。**</p>

+ **WorldGPT: Geometry-Grounded Video Synthesis with Revisit Consistency and Input Fidelity**
[![paper](https://img.shields.io/badge/Arxiv_2612.41-blue)](https://arxiv.org/abs/2612.41293)
![architecture](https://img.shields.io/badge/WorldGPT-red)
![task](https://img.shields.io/badge/Scene_Generation-magenta)
![organization](https://img.shields.io/badge/Hefei_University_of_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**WorldGPT 由可执行 3D 世界（场景程序指定几何、运动与相机轨迹）合成视频，用区域感知 flow-matching 保护文字与手部结构、用几何寻址外观记忆维持重访一致性；配套 24K+ 数据套件，相对 Wan control 手部 PCK 提升 21.27 点、跨段 RGB MAE 降低 64.9% 与 62.0%。**</p>

+ **GEMS: Geometry-Enhanced Modeling and Sampling for HOI Video Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.32-blue)](https://arxiv.org/abs/2612.32805)
![architecture](https://img.shields.io/badge/GEMS-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/ACTION_Lab_Michigan_State_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**GEMS 在手-物交互视频扩散中引入显式几何约束：学习视频 latent 到成对 mask 与 3D mesh 的实例条件映射，既用于训练几何监督也用于早期轨迹选择，跨四个数据集提升几何与运动物理合理性，TACO 上 H-DEF 相对 RGB-only 微调降 11.5%。**</p>

+ **DRAFT: Detail Representations as Flow-generated continuous Text-latents for Image Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.40-blue)](https://arxiv.org/abs/2612.40975)
![architecture](https://img.shields.io/badge/DRAFT-red)
![task](https://img.shields.io/badge/Image_Generation-magenta)
![organization](https://img.shields.io/badge/Tsinghua_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/wolfvoid/DRAFT)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DRAFT 在冻结文本编码器的连续空间直接生成细节描述 latent，并与 prompt 一起送入同一共享骨干的像素空间图像流，无需外部语言模型或 VAE；956M 参数在 23M 三元组上训练，100 文本步 DPG-Bench 81.87、GenEval 64.46，DRAFT-R 用 8 步达 84.57/69.02。**</p>

<!-- direction: aigc_editing -->

+ **Scene-to-Scene Translation in 3D with Video Generative Priors**
[![paper](https://img.shields.io/badge/Arxiv_2612.36-blue)](https://arxiv.org/abs/2612.36757)
![architecture](https://img.shields.io/badge/S2S3D-red)
![task](https://img.shields.io/badge/3D_Editing-magenta)
![organization](https://img.shields.io/badge/UC_Irvine-green)
[![project](https://img.shields.io/badge/project-blue)](https://yuheng.ink/project-page/scene-to-scene/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**S2S3D 用图像编辑器编辑稀疏锚点视角、以共享视频生成先验做多视角传播，把编辑锚点拟合到去色 3DGS 场景使传播变为几何条件视频补全，仅需未编辑视频微调；统一处理艺术风格化、室内重设计、环境变化与光照修改四类 3D 场景翻译任务。**</p>

+ **DriftRect: Selective Trajectory Rectification for Faithful Flow-Based Image Editing**
[![paper](https://img.shields.io/badge/Arxiv_2612.37-blue)](https://arxiv.org/abs/2612.37181)
![architecture](https://img.shields.io/badge/DriftRect-red)
![task](https://img.shields.io/badge/Image_Editing-magenta)
![organization](https://img.shields.io/badge/Nanjing_University_of_Science_and_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DriftRect 为免反演流式图像编辑提出选择性轨迹校正：保留原生源-目标速度差作编辑驱动，用源反演与源/目标条件响应对比抑制无关区域漂移，并以块级权重复用减少重复权重传输；PIE-Bench 上相对 FlowEdit 降低 LPIPS-I 2.46%、背景 LPIPS 3.02%。**</p>

+ **DaCapo: Unified Real-Time Character Replacement for Minute-Scale Videos**
[![paper](https://img.shields.io/badge/Arxiv_2612.41-blue)](https://arxiv.org/abs/2612.41409)
![architecture](https://img.shields.io/badge/DaCapo-red)
![task](https://img.shields.io/badge/Video_Editing-magenta)
![organization](https://img.shields.io/badge/Nanjing_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DaCapo 提出端到端无 mask、无姿态骨架的长视频角色替换框架：基于 22B LTX-2.5 DiT 与统一 IC-LoRA，用稀疏关键帧身份锚定加流式 chunk 时间合成实现分钟级替换，4 步 DMD 与 wavefront 调度在 8×H100 上达 27.3 FPS 实时 768p 生成。**</p>

+ **Dual-PAG: Bidirectional Perturbed-Attention Guidance for Residue-Free Video Editing**
[![paper](https://img.shields.io/badge/Arxiv_2612.36-blue)](https://arxiv.org/abs/2612.36471)
![architecture](https://img.shields.io/badge/Dual_PAG-red)
![task](https://img.shields.io/badge/Video_Editing-magenta)
![organization](https://img.shields.io/badge/Department_of_Electronic_Engineering_Sogang_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://gosumjigi.github.io/dual-pag/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Dual-PAG 为文本驱动视频编辑提出双向扰动注意力引导：源侧抑制背景残留、目标侧强化目标几何，并以交叉注意力与速度差异掩码把校正限定在编辑区域；在五种免反演编辑方法上平均 FiVE-Acc 提升 13.66 个百分点，并引入 VLM 指标 VORA（11.72 升至 14.84）量化源残留。**</p>

<!-- direction: recon_3d -->

+ **EvUBody: Resolving Kinematic Ambiguity in Event-Assisted Joint Upper-Body and Hand Reconstruction**
[![paper](https://img.shields.io/badge/Arxiv_2612.33-blue)](https://arxiv.org/abs/2612.33069)
![architecture](https://img.shields.io/badge/EvUBody-red)
![task](https://img.shields.io/badge/Single_View_Reconstruction-magenta)
![organization](https://img.shields.io/badge/The_Hong_Kong_University_of_Science_and_Technology_Guangzhou-green)
[![project](https://img.shields.io/badge/project-blue)](https://xplin13.github.io/EvUBody/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**EvUBody 是首个平衡自然 RGB-Event 观测与空间对齐 3D 运动学参考的上肢-双手联合重建数据集与基准（含 627 条 OakInk2 序列及仿真/真实子集），配套因果重建框架融合稀疏 RGB 锚点与连续事件流，OakInk2 上 MPJPE 20.97 mm、PA-MPJPE 13.57 mm。**</p>

+ **ReFT: Recursive Reconstruction of Parametric Feature Trees from B-Rep Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.33-blue)](https://arxiv.org/abs/2612.33158)
![architecture](https://img.shields.io/badge/ReFT-red)
![task](https://img.shields.io/badge/Object_Reconstruction-magenta)
![organization](https://img.shields.io/badge/College_of_Computer_Science_and_Artificial_Intelligence_Fudan_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ReFT 从 B-Rep 模型递归重建可执行参数化特征树：每个节点把边界面分组为特征提案、将拉伸与旋转统一建模为平面轮廓沿运动族扫掠，并把残余几何传给加/减子节点；主基准 IoU 99.44%，显著超过 ZoneGraph 90.02% 与 Brep2Seq 26.75%。**</p>

+ **Progressive 4D Gaussian Splatting for Dynamic Scene Rendering**
[![paper](https://img.shields.io/badge/Arxiv_2612.33-blue)](https://arxiv.org/abs/2612.33815)
![architecture](https://img.shields.io/badge/Prog4DGS-red)
![task](https://img.shields.io/badge/3D_Gaussian_Splatting-magenta)
![organization](https://img.shields.io/badge/College_of_Applied_Technology_Shenzhen_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Prog4DGS 是后处理框架，把预训练 4DGS 分解为紧凑基础层（0.1N 高斯）与连续增强层，用时空重要性引导分层、随机层级蒸馏与渐进层级压缩，得到可按码率-质量切换的单一渐进表示，第 0 层 PSNR 经蒸馏从 22.57 dB 升至 30.41 dB。**</p>

+ **CodecSplat: Exploiting Video-Coding References for Online Dynamic Gaussian Splatting**
[![paper](https://img.shields.io/badge/Arxiv_2612.35-blue)](https://arxiv.org/abs/2612.35100)
![architecture](https://img.shields.io/badge/CodecSplat-red)
![task](https://img.shields.io/badge/3D_Gaussian_Splatting-magenta)
![organization](https://img.shields.io/badge/Lingnan_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CodecSplat 把多视角视频解码时现成的 codec 记录（预测误差、运动矢量、参考内容）转为在线动态 3DGS 更新：码流证据分配更新、多视角验证运动初始化、参考感知增密；N3DV 上 PSNR 33.31 较 MoRGS-l 高 0.78 dB，单帧训练时间降 54.1%。**</p>

+ **Robust3R: Degradation-Robust Feed-Forward 3D Reconstruction**
[![paper](https://img.shields.io/badge/Arxiv_2612.37-blue)](https://arxiv.org/abs/2612.37177)
![architecture](https://img.shields.io/badge/Robust3R-red)
![task](https://img.shields.io/badge/Multi_View_Reconstruction-magenta)
![organization](https://img.shields.io/badge/The_Hong_Kong_Polytechnic_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://polyu-vclab.github.io/Robust3R/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Robust3R 用跨质量相机蒸馏、恢复引导深度蒸馏与几何引导外观恢复三阶段，把冻结视频恢复先验与前馈几何基础模型耦合，无需真值位姿与深度标注即从退化视频单次前向恢复相机、稠密几何与修复视频；ScanNet 上 ATE 降 17.3%、AbsRel 降 16.9%。**</p>

+ **EViL: Tomographic Error-Volume-in-the-Loop Densification for 3DGS**
[![paper](https://img.shields.io/badge/Arxiv_2612.39-blue)](https://arxiv.org/abs/2612.39566)
![architecture](https://img.shields.io/badge/EViL-red)
![task](https://img.shields.io/badge/3D_Gaussian_Splatting-magenta)
![organization](https://img.shields.io/badge/TU_Braunschweig-green)
[![project](https://img.shields.io/badge/project-blue)](https://fhahlbohm.github.io/evil)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**EViL 把每像素训练损失视为投影、在 3DGS 优化环内断层重建 3D 误差体积，并按投影误差与位置梯度做高斯增密；等基元预算下优于 3DGS-MCMC 与误差感知增密，配套 Lagrangian-CT 在真实稀疏视角扫描上比 NeAT 高 1 dB 以上。**</p>

+ **Seeing Behind the Frames: Amortized Scene Completion from Sparse Posed Views with Depth-Distilled, Geometry-Prior Attention**
[![paper](https://img.shields.io/badge/Arxiv_2612.39-blue)](https://arxiv.org/abs/2612.39658)
![architecture](https://img.shields.io/badge/Amortized_SceneCompletion-red)
![task](https://img.shields.io/badge/Scene_Reconstruction-magenta)
![organization](https://img.shields.io/badge/New_York_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**该工作研究摊销式场景补全：从 k 张带位姿 RGB 帧判断任意 3D 点是否为表面（含未入镜区域），通过冻结 LiDAR 自编码器蒸馏深度、把 patch 变成不确定 3D 点并做跨视角几何先验注意，在 ARKitScenes 上把三种 3D 基础模型架构的未见表面 F1 从 0.17-0.23 提到 0.56。**</p>

+ **LiZARD: Probabilistic Implicit LiDAR Mapping with Non-Carving Distance Priors**
[![paper](https://img.shields.io/badge/Arxiv_2612.39-blue)](https://arxiv.org/abs/2612.39901)
![architecture](https://img.shields.io/badge/LiZARD-red)
![task](https://img.shields.io/badge/Neural_Implicit-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/mcdermatt/LiZARD)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**LiZARD 用多分辨率 hash 网格与冻结零样本解码器建模非 carving 无符号距离场和概率 hazard 场，可表示薄结构、多回波植被与射线丢失，并用 3D Voronoi 路由实现零重训 SE(3) 回环；五个环境 LiDAR-only 达 SOTA，地图小 4.4-13.7 倍、训练快 11.8-47.0 倍。**</p>

+ **One Native MLLM to Unify Streaming Spatial Reasoning and Reconstruction**
[![paper](https://img.shields.io/badge/Arxiv_2612.41-blue)](https://arxiv.org/abs/2612.41456)
![architecture](https://img.shields.io/badge/Uspace-red)
![task](https://img.shields.io/badge/Scene_Reconstruction-magenta)
![organization](https://img.shields.io/badge/Huazhong_University_of_Science_and_Technology-green)
[![project](https://img.shields.io/badge/project-blue)](https://h-embodvis.github.io/Uspace/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Uspace 是原生 MLLM，单次因果前向即从隐藏状态解码每帧稠密深度与相机位姿，并回答空间问题、决定何时应答；视觉编码器内 StreamLink 加入早期时序关联。4B 模型 Co3Dv2 位姿追平 CUT3R、KITTI 深度超越，VSI-Bench 74.2，单帧约 33 ms。**</p>

