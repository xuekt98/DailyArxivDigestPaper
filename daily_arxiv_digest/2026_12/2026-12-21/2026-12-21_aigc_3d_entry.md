<!-- direction: aigc_generation -->

+ **Procedural VFX Generation with AI Agents**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22765)
![architecture](https://img.shields.io/badge/VFXGen_Planner_Executor-red)
![task](https://img.shields.io/badge/Scene_Generation-magenta)
![organization](https://img.shields.io/badge/S-Lab_Nanyang_Technological_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://ykdai.github.io/projects/VFXGen)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**VFXGen 是 agentic 框架，将文本与参考图生成可直接执行的 Adobe After Effects 工程，输出可编辑的 2D/3D 特效；其 JSON 表示较 GUI/MCP 交互省约 90% token，并建立含 120 个电影合成与 80 个游戏风格用例的 procedural VFX 基准。**</p>

+ **Learning Spatial-Pyramid Visual Representations for Autoregressive Image Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.30-blue)](https://arxiv.org/abs/2612.30465)
![architecture](https://img.shields.io/badge/Spatial_Pyramid_AR-red)
![task](https://img.shields.io/badge/Image_Generation-magenta)
![organization](https://img.shields.io/badge/University_of_Electronic_Science_and_Technology_of_China-green)
[![project](https://img.shields.io/badge/project-blue)](https://nuanbaobao.github.io/SP-AR/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**本文提出空间金字塔 1D 视觉表示，在单条序列中组织全局 token 与多尺度区域 token，全局因果生成、区域并行预测，并在 ImageNet 256×256 上以 19 步解码取得 gFID 1.21。**</p>

+ **BanDiT: Pruning Frozen Diffusion Transformers Once for Any Budget**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25139)
![architecture](https://img.shields.io/badge/BanDiT-red)
![task](https://img.shields.io/badge/Diffusion_Model-magenta)
![organization](https://img.shields.io/badge/University_of_Amsterdam-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**BanDiT 让冻结的 DiT 在单一权重下支持任意稀疏度：按 endpoint saliency 排序移除最不重要单元，仅训练 0.9% 参数的 adapter，去掉 40% 计算仍接近稠密质量。**</p>

+ **CubeSA: Token-Level Sparse Attention for Multimodal Diffusion Transformers**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25814)
![architecture](https://img.shields.io/badge/CubeSA-red)
![task](https://img.shields.io/badge/Diffusion_Model-magenta)
![organization](https://img.shields.io/badge/Independent_Researcher-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CubeSA 为预训练多模态 DiT 提出 token 级稀疏注意力：把局部时空查询编成共享 key 列表的立方体组，并用自蒸馏低秩索引器在线选 key，取得 1.40–1.63× 实测加速与显著质量优势。**</p>

+ **FLiTo: Fast High-Fidelity 3D Generation via Image Supervision**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29504)
![architecture](https://img.shields.io/badge/FLiTo-red)
![task](https://img.shields.io/badge/3D_Generation-magenta)
![organization](https://img.shields.io/badge/Apple-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**FLiTo 通过变分目标把条件图像重建、对教师 3D 生成器的分布匹配及多种 2D 监督结合，实现单步高保真 image-to-3D 生成：FID 较最强基线降低 47%，B200 上 67.5 ms 即可出图。**</p>

+ **EnactPhys: Executing Evolving Physical Processes in Video Diffusion**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29952)
![architecture](https://img.shields.io/badge/EnactPhys-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/Peking_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://enactphys.github.io)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**EnactPhys 在视频扩散模型中引入显式物体状态演化分支，将物理参数逐步转化为运动响应；在 PhysDelta 上四项控制指标超最强基线 15.0%–37.7%，并在 Physics-IQ 固体力学项取得最高 Verified Score。**</p>

+ **ViSPaC: Visual Spatial Pose Codec for Camera-Controlled Video Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.30-blue)](https://arxiv.org/abs/2612.30852)
![architecture](https://img.shields.io/badge/ViSPaC-red)
![task](https://img.shields.io/badge/Controllable_Generation-magenta)
![organization](https://img.shields.io/badge/Amap_Alibaba_Group-green)
[![project](https://img.shields.io/badge/project-blue)](https://amap-cvlab.github.io/ViSPaC/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ViSPaC 提出视觉空间位姿编解码器，用合成 3D 结构中彩色地标的演化投影表示相机轨迹，与视频共享扩散 Transformer，在 DL3DV 与 Tanks and Temples 上相对平移/旋转误差平均降低 24.7%/31.7%。**</p>

<!-- direction: aigc_editing -->

+ **NoSeam: Exposing a Detection Gap in Whole-Frame Person Editing**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22751)
![architecture](https://img.shields.io/badge/NoSeam-red)
![task](https://img.shields.io/badge/Video_Editing-magenta)
![organization](https://img.shields.io/badge/Mohamed_bin_Zayed_University_of_Artificial_Intelligence-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**NoSeam 首个同源对比 paste-back 与 whole-frame 人物编辑的检测基准：29 个检测器在 10,051 条真实视频上评测，四个最强 paste-back 检测器在整帧换头下召回从 67.2% 骤降至 21.9%。**</p>

+ **DARTCache: Dual-Stage Temporal Reuse Planning for Efficient Inversion-Based Editing**
[![paper](https://img.shields.io/badge/Arxiv_2612.31-blue)](https://arxiv.org/abs/2612.31063)
![architecture](https://img.shields.io/badge/DARTCache-red)
![task](https://img.shields.io/badge/Image_Editing-magenta)
![organization](https://img.shields.io/badge/School_of_Software_Tsinghua_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DARTCache 提出免训练的两阶段时间复用规划：用 Temporal Variation Exposure 刻画预测变化，联合决定反演与去噪的刷新位置和预算分配，在 RF-Inversion/OT-RF 上端到端提速 2.80×/2.67×。**</p>

+ **WEAVE: Warp Every Angle via 3D Geometry for Reference-Guided Image Completion**
[![paper](https://img.shields.io/badge/Arxiv_2612.31-blue)](https://arxiv.org/abs/2612.31360)
![architecture](https://img.shields.io/badge/WEAVE-red)
![task](https://img.shields.io/badge/Inpainting-magenta)
![organization](https://img.shields.io/badge/University_of_Illinois_Urbana-Champaign-green)
[![project](https://img.shields.io/badge/project-blue)](https://plan-lab.github.io/weave)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**WEAVE 是免逐场景微调的前馈参考引导图像补全框架：用冻结几何模型估计位姿与深度，将任意数量参考图重投影为 Q-Warp 与 R-Warps 双路条件，RealBench 上取得 18.35 dB PSNRmask 并超越逐场景优化方法。**</p>

<!-- direction: recon_3d -->

+ **Coop3rSLAM: Infrastructure-less Cooperative SLAM with Feed-forward 3D Reconstruction Priors**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25705)
![architecture](https://img.shields.io/badge/Coop3rSLAM-red)
![task](https://img.shields.io/badge/Scene_Reconstruction-magenta)
![organization](https://img.shields.io/badge/University_of_California_Riverside-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Coop3rSLAM 是去中心化、无基础设施的单目协同 SLAM 框架，利用稠密 3D 重建先验把 peer 关键帧直接重定位到本地地图；公开基准 5.80 cm ATE RMSE，较去中心化基线精度提升 32.3%–65.7%。**</p>

+ **Lifting with Nothing: Do We Need Complex Architectures for 2D-to-3D Lifting?**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25790)
![architecture](https://img.shields.io/badge/Endpoint_Activated_Network-red)
![task](https://img.shields.io/badge/Single_View_Reconstruction-magenta)
![organization](https://img.shields.io/badge/Australian_Institute_of_Machine_Learning-green)
[![project](https://img.shields.io/badge/project-blue)](https://girhas.github.io/lifting-with-nothing/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**本文研究无 3D 监督的 2D-to-3D lifting 归纳偏置，用深度线性网络证明隐式低秩谱偏置已足够：1,785 参数线性模型在 Human3.6M 上超过十亿参数 RGB 基础模型，参数较 2DLFM 少 17,392 倍。**</p>

+ **WorldMirror 3: Scalable Feed-Forward 3D Reconstruction with Geometry-Aware Sparse Attention**
[![paper](https://img.shields.io/badge/Arxiv_2612.30-blue)](https://arxiv.org/abs/2612.30758)
![architecture](https://img.shields.io/badge/WorldMirror_3-red)
![task](https://img.shields.io/badge/Multi_View_Reconstruction-magenta)
![organization](https://img.shields.io/badge/The_Hong_Kong_Polytechnic_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://wang-pengfei.github.io/WorldMirror3_page/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**WorldMirror 3 是前馈多视图 3D 重建模型，按层分配 register/全局/几何感知稀疏注意力使跨视图 patch 注意力随视角数线性；SpatialBench 上轨迹误差降 41.6%、深度 AbsRel 降 50.4%，单卡可处理 2,000+ 帧。**</p>

+ **High-Speed Human Reconstruction with Events and Frames**
[![paper](https://img.shields.io/badge/Arxiv_2612.20-blue)](https://arxiv.org/abs/2612.20969)
![architecture](https://img.shields.io/badge/EHR-red)
![task](https://img.shields.io/badge/Mesh_Reconstruction-magenta)
![organization](https://img.shields.io/badge/Robotics_and_Perception_Group_University_of_Zurich-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**EHR 结合 RGB 与事件相机实现高时间分辨率 3D 人脸与人体重建：用事件神经点跟踪器传播关键点并拟合参数化模型，头部网格误差较线性插值降 44%，人体关节误差较最佳 events-only 方法降 20%。**</p>

+ **Seeing Rooms as Lines: Online Floorplan Reconstruction from Unposed RGB Streams**
[![paper](https://img.shields.io/badge/Arxiv_2612.26-blue)](https://arxiv.org/abs/2612.26163)
![architecture](https://img.shields.io/badge/Floorplan_Centric_Online-red)
![task](https://img.shields.io/badge/Scene_Reconstruction-magenta)
![organization](https://img.shields.io/badge/Hanyang_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**本文提出以平面图为中心的在线重建框架，从无位姿序列 RGB 增量恢复多房间矢量布局：结构线提供方位约束、深度墙观测约束墙面，ASE 与 ScanNet++ 上 3D IoU 分别达 85.7% 与 61.8%。**</p>

+ **C4RT: Complete 4D Reconstruction and Tracking, No Surface Left Behind**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29812)
![architecture](https://img.shields.io/badge/C4RT-red)
![task](https://img.shields.io/badge/Object_Reconstruction-magenta)
![organization](https://img.shields.io/badge/Meta_Reality_Labs-green)
[![project](https://img.shields.io/badge/project-blue)](https://c4rt-project.github.io)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**C4RT 从单目视频或图像恢复完整、像素对齐的 4D 几何与运动：生成式编码器逐帧采样相机空间 3D latent，Ray 解码器预测多层表面穿越、Motion 解码器跟踪可见与隐藏点，多项 4D 基准误差最低。**</p>

+ **Flash4DGS: Fast and Compact 4D Gaussian Splatting for Dynamic Scene Rendering**
[![paper](https://img.shields.io/badge/Arxiv_2612.30-blue)](https://arxiv.org/abs/2612.30011)
![architecture](https://img.shields.io/badge/Flash4DGS-red)
![task](https://img.shields.io/badge/3D_Gaussian_Splatting-magenta)
![organization](https://img.shields.io/badge/University_of_Bristol-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Flash4DGS 提出按需激活 4D 球谐外观容量的动态高斯泼溅方法：仅当联合更新在两组未参与构造的观测上降低渲染损失时才接受；Neural 3D Video 上较 Uniform 4DSH 提升 0.86 dB，模型小 4.8×，渲染 1841 FPS。**</p>

+ **Delta3R: Delta Memory for Streaming 3D Reconstruction**
[![paper](https://img.shields.io/badge/Arxiv_2612.31-blue)](https://arxiv.org/abs/2612.31363)
![architecture](https://img.shields.io/badge/Delta3R-red)
![task](https://img.shields.io/badge/Scene_Reconstruction-magenta)
![organization](https://img.shields.io/badge/NLPR_MAIS_Institute_of_Automation_Chinese_Academy_of_Sciences-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Delta3R 提出面向流式 3D 重建的帧级 Delta 注意力（FDA），以内容自适应写强度把整帧 token 写入固定大小循环记忆，较 token-wise KDA 峰值显存降约 40%，在扩展 SpatialBench 多项指标领先。**</p>

+ **CROSS 2: Multi-Session Mapping with Change-Robust Relocalization**
[![paper](https://img.shields.io/badge/Arxiv_2612.23-blue)](https://arxiv.org/abs/2612.23926)
![architecture](https://img.shields.io/badge/CROSS_2-red)
![task](https://img.shields.io/badge/Scene_Reconstruction-magenta)
![organization](https://img.shields.io/badge/National_University_of_Singapore-green)
[![project](https://img.shields.io/badge/project-blue)](https://jiaming.im/CROSS/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CROSS 2 是多会话建图系统，细调几何基础模型 VGGT-X 做跨会话配准，结合机载尺度恢复与统计-时间校验实现变化鲁棒重定位：ROVER 夜间数据 95-96% 成功率，四足机器人 1.5 km 路线 207 次试验达 96-99.5%。**</p>

+ **Comet: Growing Full-Body Motion from Egocentric Observations**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25656)
![architecture](https://img.shields.io/badge/Comet-red)
![task](https://img.shields.io/badge/Single_View_Reconstruction-magenta)
![organization](https://img.shields.io/badge/NVIDIA-green)
[![project](https://img.shields.io/badge/project-blue)](https://research.nvidia.com/labs/dair/comet/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Comet 是运动扩散模型，把自中心视角下的全身动作恢复视为生成式运动补全：ray-depth 关节特征可直接接收相机、手腕与 2D 关键点观测，噪声感知条件抵御检测抖动，MPJPE 较先前方法降低 18%–45%。**</p>

