<!-- direction: aigc_generation -->

+ **Surround: Camera-Controllable 360° Video Generation from Sparse Views via Persistent 3D Conditioning**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22924)
![architecture](https://img.shields.io/badge/Surround_Persistent_3D_360_Video-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/Carnegie_Mellon_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://facebookresearch.github.io/surround/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Surround 用无序透视图像微调预训练视频扩散模型，以点云渲染做持续 3D 条件生成相机可控的 360° 视频，并蒸馏为 6.8 FPS 流式生成器。**</p>

+ **Who Says What? Controlling Speaker Assignment in Joint Audio-Video Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14429)
![architecture](https://img.shields.io/badge/Contrastive_Speaker_Control_Joint_AV-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/Indiana_University_Bloomington-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**通过首帧视觉参考与对照脚本的对比引导，在免训练条件下把联合音视频生成的说话人分配对齐到脚本，LTX 整段遵循率从 15.5% 提升到 27.1%，双人分配满足率提升 3.3 倍。**</p>

+ **Text-to-Image Diffusion Distillation with Conditional Attraction and Marginal Repulsion**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14481)
![architecture](https://img.shields.io/badge/CAMR_Conditional_Attraction_Marginal_Repulsion-red)
![task](https://img.shields.io/badge/Diffusion_Distillation-magenta)
![organization](https://img.shields.io/badge/Zhejiang_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://zju-pi.github.io/diff-distiller/camr/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CAMR 用教师分数差的条件吸引场与跨条件共享队列估计的边际排斥场做 T2I 少步蒸馏，三个 SD3 骨干上训练时间较 DMD2 降约 80%，4 步 HPSv2.1 平均分 32.32。**</p>

+ **DipMem: Hour-Scale Narrative Video Generation via Text-Guided Retrieval of Diversity-Preserving Memory**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14514)
![architecture](https://img.shields.io/badge/DipMem_Shot_Memory_Retrieval-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/University_of_Southern_California-green)
[![project](https://img.shields.io/badge/project-blue)](https://dipmem.github.io)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DipMem 为自回归视频扩散模型加入免训练的镜头级定长记忆与 LLM 文本路由检索，支持小时级多镜头叙事，并在返回镜头的主体一致性上优于现有免训练方法。**</p>

+ **Unlocking 3D in Video DiTs: Camera Adapters with SfM Supervision**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16999)
![architecture](https://img.shields.io/badge/CAMAdapter_Parallel_Camera_Attention-red)
![task](https://img.shields.io/badge/Controllable_Generation-magenta)
![organization](https://img.shields.io/badge/CVSSP_University_of_Surrey-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**在冻结的 1.3B 视频 DiT 上仅训练 2.7% 参数的并行相机注意力适配器，并用 SfM 极几何校验的稀疏对应监督，实现单图多视角几何一致生成，SeVA 上最高 28.1 dB PSNR。**</p>

+ **CanoST: Learning Canonical Generative States for Continuous Space-Time Video Super-Resolution**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21557)
![architecture](https://img.shields.io/badge/CanoST_Canonical_State_Renderer-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/KAIST-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CanoST 对每个输入视频只跑一次视频扩散模型生成与请求无关的规范状态，再连续渲染任意分辨率与帧率的视频，LPIPS 降低 11.9%–24.9%，速度提升 1.8–4.5 倍。**</p>

<!-- direction: aigc_editing -->

+ **EdiTok: Learning to Edit 3D Scenes in Token Space**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17889)
![architecture](https://img.shields.io/badge/EdiTok_SceneEditing_DiffusionTransformer-red)
![task](https://img.shields.io/badge/3D_Editing-magenta)
![organization](https://img.shields.io/badge/University_of_Tübingen_Tübingen_AI_Center-green)
[![project](https://img.shields.io/badge/project-blue)](https://mparelli.github.io/editok)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**EdiTok 把 3D 场景表示为紧凑 token，用 Diffusion Transformer 在单张编辑视图条件下直接更新场景 token，实现高保真且跨视角一致的 3D 编辑。**</p>

+ **MTVEdit-Bench: Benchmarking Editability and Audio-Visual Quality in Multi-Turn Video Editing**
[![paper](https://img.shields.io/badge/Arxiv_2612.20-blue)](https://arxiv.org/abs/2612.20174)
![architecture](https://img.shields.io/badge/MTVEdit_OnPolicy_MultiTurn_Distillation-red)
![task](https://img.shields.io/badge/Video_Editing-magenta)
![organization](https://img.shields.io/badge/Lovart_Research-green)
[![project](https://img.shields.io/badge/project-blue)](https://mtvedit-bench.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MTVEdit-Bench 提出 350 条五轮/十轮、共 2,375 条标注编辑的多轮视频编辑基准，并配套在自身 rollout 上做掩码蒸馏的 MTVEdit 以抑制音画漂移。**</p>

<!-- direction: recon_3d -->

+ **OmniHMR: Non-parametric Human Mesh Recovery across Ages and Anatomies**
[![paper](https://img.shields.io/badge/Arxiv_2612.13-blue)](https://arxiv.org/abs/2612.13981)
![architecture](https://img.shields.io/badge/OmniHMR_NonParametric_Vertex_Network-red)
![task](https://img.shields.io/badge/Mesh_Reconstruction-magenta)
![organization](https://img.shields.io/badge/University_of_Pennsylvania-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**OmniHMR 直接预测人体网格顶点而非体模参数，统一覆盖婴儿到成人及缺失肢体人群，CMU Panoptic 幼儿 MPJPE 80.1 mm，LimbLoss 缺臂检出率 98%。**</p>

+ **Same Pose, Different Pieces: Aligning and Canonicalizing Partial Point Clouds Across Object Categories via Semantically Guided SO(3)-Equivariant Pooling**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14494)
![architecture](https://img.shields.io/badge/SO3_Equivariant_Semantic_Guided_Pooling-red)
![task](https://img.shields.io/badge/Point_Cloud_Registration-magenta)
![organization](https://img.shields.io/badge/Amazon_Prime_Video-green)
[![project](https://img.shields.io/badge/project-blue)](https://royamoyal.github.io/SamePoseDifferentPieces)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**面向跨实例跨类别的部分点云对齐，提出语义引导的 SO(3) 等变池化与闭式 Procrustes 前馈配准，ShapeNetCore 上中位旋转误差 123.5°→8.2°。**</p>

+ **RigSplat: Joint Scene and Rig Refinement for Multi-Sensor Driving Simulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17894)
![architecture](https://img.shields.io/badge/RigSplat_Joint_Scene_Rig_Refinement-red)
![task](https://img.shields.io/badge/3D_Gaussian_Splatting-magenta)
![organization](https://img.shields.io/badge/General_Motors-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**RigSplat 在车辆 rig 层面联合细化动态场景、共享运动轨迹与相机/激光雷达安装外参，统一渲染相机、激光雷达与雷达，检测分数提升 2.2–9.3 点。**</p>

+ **RISC-3D: Reconstructing Interactive 3D Scenes from Real-World Captures**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18343)
![architecture](https://img.shields.io/badge/RISC3D_Role_Routed_Interactive_Scene-red)
![task](https://img.shields.io/badge/Scene_Reconstruction-magenta)
![organization](https://img.shields.io/badge/Shanghai_Jiao_Tong_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://mlpchenxl.github.io/risc-3d/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**RISC-3D 将多房间 3DGS 重建解析为刚体、铰接与嵌入式物体并按角色重建，装配后导出可仿真 MJCF/USD，实拍场景召回 83% 物体，仿真中 98.1% 物体重力下稳定。**</p>

+ **GenMap: Scaling Feed-Forward 3D Reconstruction with Video Generative Priors**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22925)
![architecture](https://img.shields.io/badge/GenMap_VideoDiffusion_FeedForward_Reconstruction-red)
![task](https://img.shields.io/badge/Multi_View_Reconstruction-magenta)
![organization](https://img.shields.io/badge/Carnegie_Mellon_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://gen-map.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**GenMap 用预训练视频扩散 Transformer 做前馈 3D 重建骨干，单次前向联合预测几何、相机位姿、内参与度量尺度，14B 模型 pointmap 误差较 MapAnything 降超 30%。**</p>

+ **$π^2$: A Simple Framework for 2D-to-3D Registration**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14862)
![architecture](https://img.shields.io/badge/Pi2_CameraCentered_Coordinate_Regression-red)
![task](https://img.shields.io/badge/Point_Cloud_Registration-magenta)
![organization](https://img.shields.io/badge/State_Key_Laboratory_of_Human-Machine_Hybrid_Augmented_Intelligence_Institute_of_Artificial_Intelligence_and_Robotics_Xian_Jiaotong_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/DengH293/P2I)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**π² 把图像到点云配准改写为逐点相机系坐标回归加闭式 SVD 刚性对齐，KITTI 与 nuScenes 成功率比 ICL 高 2.47 与 6.72 个百分点，约 25 FPS。**</p>

+ **Beyond Observed Surfaces: Grounding Complete Object Geometry in 4D Scene Reconstruction**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22443)
![architecture](https://img.shields.io/badge/COG4D_ObjectComplete_4D_Reconstruction-red)
![task](https://img.shields.io/badge/Scene_Reconstruction-magenta)
![organization](https://img.shields.io/badge/Nanyang_Technological_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://yanglei18.github.io/COG4D-project/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**COG4D 把 4D 场景表示为观测环境加持久物体实体，用 RGB 视频与物体查询补全完整规范几何并联合锚定尺度与位姿，场景锚定 F-score 最高提升 22%。**</p>

+ **Grog3D: 3D Grounded Generation of Complete Scenes from Sparse Views**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16782)
![architecture](https://img.shields.io/badge/Grog3D_PointToVoxel_Scene_Generator-red)
![task](https://img.shields.io/badge/Scene_Reconstruction-magenta)
![organization](https://img.shields.io/badge/Reality_Labs_Meta-green)
[![project](https://img.shields.io/badge/project-blue)](https://chinmay0301.github.io/grog3d)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Grog3D 以前馈重建器预测的点云锚定体素 3D 生成器，仅用合成数据训练即可从稀疏视图生成完整带纹理场景网格，SCRREAM、ScanNet++、T&T 三个基准 16 视图 F1 最高。**</p>

+ **Feed-Forward Long Sequence Streaming 3D Gaussian Splatting with Token Memory Retrieval**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17335)
![architecture](https://img.shields.io/badge/ReMemSplat_TokenMemory_Streaming_3DGS-red)
![task](https://img.shields.io/badge/3D_Gaussian_Splatting-magenta)
![organization](https://img.shields.io/badge/KAIST_AI-green)
[![project](https://img.shields.io/badge/project-blue)](https://cvlab-kaist.github.io/ReMemSplat)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ReMemSplat 用 3D 高斯空间记忆与 token 记忆检索扩展前馈流式 3DGS，只在新观测区域生成高斯并精修旧 token，超长序列仍保持高保真且离线方法 OOM。**</p>

+ **Enabling VGGT for Pose-Free Sparse-View 3D Gaussian Splatting**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17828)
![architecture](https://img.shields.io/badge/ScaleAdaptive_VGGT_GGPT_Sparse3DGS-red)
![task](https://img.shields.io/badge/3D_Gaussian_Splatting-magenta)
![organization](https://img.shields.io/badge/University_of_Victoria-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**该工作用尺度自适应近平面修正 3DGS 光栅器与 VGGT 非度量尺度的不兼容，并接入 GGPT 与 RoMa-v2 精修，T&T 12 视图 PSNR 达 28.87。**</p>

+ **Better Starts, Better Splats: Rethinking Initialization during 3D Gaussian Densification**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21400)
![architecture](https://img.shields.io/badge/Gaussian_Navigator_Update_Calibrator-red)
![task](https://img.shields.io/badge/3D_Gaussian_Splatting-magenta)
![organization](https://img.shields.io/badge/Shenzhen_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**针对 3DGS 增密时新旧高斯中心重合的优化冗余，提出 Gaussian Navigator 分离初始位置与 Update Calibrator 校正更新，13 场景高频细节 MSE 较 3DGS 降 13.63%。**</p>

+ **ARStereo: Rethinking Monocular Geometry Priors for Zero-Shot Non-Lambertian Stereo Matching**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21621)
![architecture](https://img.shields.io/badge/ARStereo_Monocular_to_Stereo_Adapter-red)
![task](https://img.shields.io/badge/Multi_View_Stereo-magenta)
![organization](https://img.shields.io/badge/The_University_of_Hong_Kong-green)
[![project](https://img.shields.io/badge/project-blue)](https://alexxx-yyer.github.io/ARStereo-page/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ARStereo 用单目到立体适配器 M2SA 与表面一致性引导精化，结合 25K 合成非朗伯立体对数据集，Booster 零样本 RMSE 从 1.94 降至 1.63。**</p>

+ **ShinySDF: Neural Surface Rendering for Anisotropic Reflectance**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22592)
![architecture](https://img.shields.io/badge/ShinySDF_Anisotropic_ASG_vMF_SDF-red)
![task](https://img.shields.io/badge/SDF-magenta)
![organization](https://img.shields.io/badge/Eurecat_Centre_Tecnològic_de_Catalunya-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ShinySDF 把各向异性 ASG 反射表示（经 vMF 混合加速）耦合到由粗到细的 SDF 表面表示，使法线与切线构成一致的局部反射坐标系，提升各向异性材质重建质量。**</p>

