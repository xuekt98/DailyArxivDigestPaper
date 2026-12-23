<!-- direction: aigc_generation -->

+ **Swivel: Learning Rotation-Aware Video Motion Control from Real-World Videos**
[![paper](https://img.shields.io/badge/Arxiv_2612.36-blue)](https://arxiv.org/abs/2612.36404)
![architecture](https://img.shields.io/badge/Swivel_Motion_Control-red)
![task](https://img.shields.io/badge/Controllable_Generation-magenta)
![organization](https://img.shields.io/badge/Netflix-green)
[![project](https://img.shields.io/badge/project-blue)](https://eyeline-labs.github.io/Swivel)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Swivel 仅用真实视频与 3D 基础模型自动测得的 6-DoF 轨迹训练视频扩散模型，以屏幕空间彩色立方体为条件，同时支持图像到视频生成与 inpainting 式视频编辑；旋转误差 13.2°、FVD 263.9 优于既有运动控制，并在 720p 下生成更高质量视频。**</p>

+ **DriveReGen: Generating Driving Scenes as Gaussians in Reconstruction Space**
[![paper](https://img.shields.io/badge/Arxiv_2612.36-blue)](https://arxiv.org/abs/2612.36641)
![architecture](https://img.shields.io/badge/DriveReGen_Reconstruction_Flow-red)
![task](https://img.shields.io/badge/Scene_Generation-magenta)
![organization](https://img.shields.io/badge/School_of_Artificial_Intelligence_and_Automation_Huazhong_University_of_Science_and_Technology-green)
[![project](https://img.shields.io/badge/project-blue)](https://yvanliang.github.io/DriveReGen/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DriveReGen 在冻结前馈重建模型的重建空间中生成驾驶场景高斯，并联合预测场景专属尺度与解码器视场，把米制 HD 地图与轨迹对齐到重建射线和深度；Waymo 上 FVD 较 InfiniCube 降 58.0%、lane F1 升 3.77 个百分点，推理不需要目标图像或 LiDAR。**</p>

+ **Beyond-the-Window: Learning State Memory for Long-Horizo Streaming and Interactive Video Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25314)
![architecture](https://img.shields.io/badge/BeST_State_Memory-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/The_Hong_Kong_University_of_Science_and_Technology-green)
[![project](https://img.shields.io/badge/project-blue)](https://stopaimme.github.io/Beyond-the-Window/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**BeST 为块因果自回归视频生成引入有界注意力窗口之外的循环状态记忆，通过联合联想更新与可学习邻近正则平衡新旧证据，并用混合长程分布匹配蒸馏训练；VBench-Long 30 s 总分 84.47、5 s 85.50，交互式 60 s 多提示生成仍保持记忆开销有界。**</p>

+ **NanoRelive: Interactive Video Replay in Real Time**
[![paper](https://img.shields.io/badge/Arxiv_2612.27-blue)](https://arxiv.org/abs/2612.27224)
![architecture](https://img.shields.io/badge/NanoRelive_Scene_Proxy-red)
![task](https://img.shields.io/badge/Controllable_Generation-magenta)
![organization](https://img.shields.io/badge/Zhejiang_Univ.-green)
[![project](https://img.shields.io/badge/project-blue)](https://fanegg.github.io/nanorelive-page/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**NanoRelive 将捕获的视频编码为可编辑高斯场景代理与紧凑 scene tokens，用户改变相机、回放时刻或编辑物体后只需一步轻量细化即可得到高保真反馈；在静态与动态场景达到 43 FPS、DISTS 0.139、峰值显存 15.6 GiB，吞吐为 InSpatio 1.5 的 20.9 倍。**</p>

+ **Pixel Perceiver: Turning Latent Video Diffusion Transformers into Pixel-Space Generators**
[![paper](https://img.shields.io/badge/Arxiv_2612.32-blue)](https://arxiv.org/abs/2612.32684)
![architecture](https://img.shields.io/badge/Pixel_Perceiver-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/Adobe_Research-green)
[![project](https://img.shields.io/badge/project-blue)](https://quandao10.github.io/pixel-perceiver/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Pixel Perceiver 用顺序无关的内容 token 与少量时间锚定运动 token 替换潜空间视频 DiT 的自编码器与 patch embedding，使 token 数与视频长度无关；从 MiniMax-H3 微调后 VBench 总分 84.78，优于无编码器 PixelUMM 的 83.24，并保住像素级细节。**</p>

+ **CineDirector: Grounding Narrative Progression in Observation for Multi-Shot Video Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.33-blue)](https://arxiv.org/abs/2612.33548)
![architecture](https://img.shields.io/badge/CineDirector_Narrative_Memory-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/Shanghai_Jiao_Tong_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/lianqi1008/CineDirector)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CineDirector 用规划器、生成器与评审器组成的 agentic 框架做多镜头视频生成，只有评审确认的事件才写入叙事记忆，并把事件、镜头、生成单元分层规划；自建 CineBench 上状态转移准确率从 0.517 升到 0.658，事件完成率从 0.703 升到 0.938。**</p>

+ **Motion Planning Before Pixel Synthesis in Image-to-Video Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.34-blue)](https://arxiv.org/abs/2612.34189)
![architecture](https://img.shields.io/badge/Augur_Physicist_Painter-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/DeepDelta_Lab_School_of_Artificial_Intelligence_Shanghai_Jiao_Tong_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/SJTU-DeepDeltaLab/Augur)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Augur 发现扩散训练中的运动状态泄露捷径，改为先用同一视频模型的物理规划阶段推断物体级运动计划，再由绘画阶段依计划渲染；在 52K 视频、13.7K 场景、420 种刚体机构的 ChainReaction-52K 上，方向感知平衡准确率提升 18%–54%，Cosmos3-Edge 达 83.2%。**</p>

<!-- direction: aigc_editing -->

+ **PointEdit: Precise and Intuitive Image Editing with Sparse Control Points**
[![paper](https://img.shields.io/badge/Arxiv_2612.35-blue)](https://arxiv.org/abs/2612.35856)
![architecture](https://img.shields.io/badge/PointEdit-red)
![task](https://img.shields.io/badge/Image_Editing-magenta)
![organization](https://img.shields.io/badge/University_of_California_Santa_Cruz-green)
[![project](https://img.shields.io/badge/project-blue)](https://wyhlovecpp.github.io/PointEdit-Project-Page/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**PointEdit 把稀疏控制点作为带坐标位置的 token 注入扩散 Transformer，在 FLUX.2 [klein] 4B 上用合成渲染点对应微调，支持移动、旋转、缩放、关节、删除与插入；VLM 判分精度由 2.67 提升到 8.10，并发布 PointEdit-Render 与 PointEdit-Real 基准。**</p>

<!-- direction: recon_3d -->

+ **InstantGS: Redesigning 3D Gaussian Splatting for Subsecond Training**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29510)
![architecture](https://img.shields.io/badge/InstantGS-red)
![task](https://img.shields.io/badge/3D_Gaussian_Splatting-magenta)
![organization](https://img.shields.io/badge/Seoul_National_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://jonggul2.github.io/instantgs/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**InstantGS 从优化器与 GPU 执行两端改造 3D 高斯泼溅：用训练统计驱动的 evidence-guided density control 控制高斯数量，配合多视角光栅化与系统级优化，在单张 RTX 5090 上把三个基准的平均训练时间压到 0.31–0.60 秒，较原始 3DGS 提速 960–2900 倍。**</p>

+ **Neuro4D: Neuromorphic Event-Guided Feed-Forward Dense 4D Reconstruction from RGB Videos**
[![paper](https://img.shields.io/badge/Arxiv_2612.36-blue)](https://arxiv.org/abs/2612.36604)
![architecture](https://img.shields.io/badge/Neuro4D-red)
![task](https://img.shields.io/badge/Scene_Reconstruction-magenta)
![organization](https://img.shields.io/badge/Singapore-MIT_Alliance_for_Research_&_Technology_Centre-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/dulangaweerakoon/Neuro4D)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Neuro4D 是首个单阶段前馈的事件相机加 RGB 4D 重建管线：把细粒度重建时间步的事件体素与最近 RGB 帧经 RGB-staleness 条件融合，注入冻结 PAGE-4D 编码器的十一个残差适配器；在快速运动、时间混叠与低光三类工况下阈值精度分别提升 10.11%、23.27% 与 1.53–4.66%。**</p>

+ **AutoCOLMAP: An Agentic Harness for Tuning SfM in 3D Gaussian Splatting**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25372)
![architecture](https://img.shields.io/badge/AutoCOLMAP_Agentic_Harness-red)
![task](https://img.shields.io/badge/3D_Gaussian_Splatting-magenta)
![organization](https://img.shields.io/badge/Purdue_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://evelinyin.github.io/AutoCOLMAP_web)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**AutoCOLMAP 是面向 3DGS 的 agentic SfM 调参框架：先由图像统计与采集元数据诊断出初始配置与至多 14 个参数的搜索空间，再让 LLM agent 以短 3DGS 训练在留出视角上打分；在三种手持采集基准上配准超过 91% 帧，较设备位姿提升 PSNR 0.6–3.5 dB。**</p>

+ **MoMo: Incremental Motion Modeling for Efficient Monocular 4D Gaussian Reconstruction**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25425)
![architecture](https://img.shields.io/badge/MoMo_Incremental_Motion_Bases-red)
![task](https://img.shields.io/badge/Gaussian_Splatting-magenta)
![organization](https://img.shields.io/badge/University_of_Toronto-green)
[![project](https://img.shields.io/badge/project-blue)](https://momo-4d.github.io)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MoMo 针对 Shape of Motion 的低秩运动基做过拟合诊断，提出渐进式增量基优化：从单个主运动开始，只在剩余轨迹残差高处新增基；在 DyCheck 与 NVIDIA 上分别平均用 8.1 与 6.0 个基（SoM 固定 10 个）即达到同等新视角质量，且运动参数更少。**</p>

+ **RayLift: Beyond Rank-One Lifting for 3D Occupancy Prediction**
[![paper](https://img.shields.io/badge/Arxiv_2612.26-blue)](https://arxiv.org/abs/2612.26376)
![architecture](https://img.shields.io/badge/RayLift-red)
![task](https://img.shields.io/badge/Occupancy-magenta)
![organization](https://img.shields.io/badge/Seoul_National_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**RayLift 打破 Lift-Splat-Shoot 每条射线秩至多为 1 的限制：为每条射线学习多个特征头，用几何条件最优传输路由形成深度相关特征混合后再体素聚合，并辅以近到远空间传播与可见性条件时序融合；Occ3D-nuScenes 45.4 RayIoU、Occ3D-Waymo 36.6 mIoU。**</p>

+ **Seeing Through in Order: Multi-Layer Depth Estimation with Explicit Layer Existence and Raw-Depth Supervision**
[![paper](https://img.shields.io/badge/Arxiv_2612.32-blue)](https://arxiv.org/abs/2612.32322)
![architecture](https://img.shields.io/badge/OrDepth-red)
![task](https://img.shields.io/badge/Depth_Estimation-magenta)
![organization](https://img.shields.io/badge/Hohai_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**OrDepth 将多层深度估计改为定序形式：第 k 个输出对应第 k 近的层，并用 existence head 判断该层是否存在，从而不再预设固定层数；在 LayeredDepth 上透明物体后层提升 8.1 点，层数预测正确率 91.6%，并用真实 RGB-D 原始深度监督第二层。**</p>

+ **PriorGuard-GS: Continuous Prior Guidance for Sparse-View Reconstruction**
[![paper](https://img.shields.io/badge/Arxiv_2612.34-blue)](https://arxiv.org/abs/2612.34582)
![architecture](https://img.shields.io/badge/PriorGuard_GS-red)
![task](https://img.shields.io/badge/Sparse_View_Reconstruction-magenta)
![organization](https://img.shields.io/badge/Shanghai_Jiao_Tong_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**PriorGuard-GS 是即插即用后处理模块：将预训练前馈先验持续留在优化环内，用共享低秩几何变换更新场景特征并重新解码，再为先验图元挂接补偿高斯以解耦外观；在 32 场景稀疏视角划分上较前馈预测最高提升 5.38 dB，并适配 6 个前馈模型。**</p>

+ **VGGT-Confluence: Frame Sinks as Bridges for Consistent Long-Sequence 3D Reconstruction**
[![paper](https://img.shields.io/badge/Arxiv_2612.36-blue)](https://arxiv.org/abs/2612.36944)
![architecture](https://img.shields.io/badge/VGGT_Confluence-red)
![task](https://img.shields.io/badge/Multi_View_Reconstruction-magenta)
![organization](https://img.shields.io/badge/Zhejiang_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**VGGT-Confluence 发现 VGGT 参考帧的 Camera 与 Register token 构成跨帧注意力汇，据此以免训练方式做跨窗口选择性通信并自适应分配各头远程信息，再用稀疏参考重建层级协调尺度；KITTI Odometry 平均 ATE 15.891 m，千帧 ScanNet-50 为 0.131 m。**</p>

+ **CARE3R: Contact-Aware Feed-Forward 3D Reconstruction for Surgical Endoscopy**
[![paper](https://img.shields.io/badge/Arxiv_2612.37-blue)](https://arxiv.org/abs/2612.37408)
![architecture](https://img.shields.io/badge/CARE3R-red)
![task](https://img.shields.io/badge/Scene_Reconstruction-magenta)
![organization](https://img.shields.io/badge/The_Chinese_University_of_Hong_Kong-green)
[![project](https://img.shields.io/badge/project-blue)](https://beileicui.github.io/CARE3R/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CARE3R 关注内镜重建中几何准确却把器械尖端放错深度的落差：发布含同步端镜与侧视影像及接触标注的 ESD-CONTACT 数据集，并提出用立体深度剖面与侧视三角约束的接触感知监督；一次前馈输出米制深度、点图、位姿与器械分割，验证集接触 AUC 0.949 对最强基线 0.875。**</p>

