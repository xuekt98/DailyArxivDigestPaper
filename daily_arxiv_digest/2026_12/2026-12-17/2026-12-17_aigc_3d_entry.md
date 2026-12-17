<!-- direction: aigc_generation -->

+ **Magnitude-preserving Discriminators Enable Efficient GANs**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25388)
![architecture](https://img.shields.io/badge/Magnitude_Preserving_R3GAN2-red)
![task](https://img.shields.io/badge/Image_Generation-magenta)
![organization](https://img.shields.io/badge/Brown_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**识别出 GAN 判别器激活幅值随训练持续膨胀这一隐藏病理，重新设计保持幅值的网络组件，R3GAN2 在 ImageNet-256 上以 1 NFE 达到 FID 1.52（131M 参数），参数效率优于 StyleGAN-XL 与扩散方法。**</p>

+ **Spatially-Grounded Long Video Generation with Self Geometry Forcing**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21014)
![architecture](https://img.shields.io/badge/JAG_Dual_Branch_Causal_DiT-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/Peking_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://chenguolin.github.io/projects/jag)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出联合外观-几何扩散 Transformer（JAG），以双分支因果结构与 Self Geometry Forcing 把自预测几何当作长期记忆并施加自验证几何奖励，在恒定每帧计算下提升长时程视频的可控性、几何一致性与保真度。**</p>

+ **Cameras Inside My Heads: In-Head Ray Encoding for Video Diffusion Transformers**
[![paper](https://img.shields.io/badge/Arxiv_2612.26-blue)](https://arxiv.org/abs/2612.26568)
![architecture](https://img.shields.io/badge/InHeRE_In_Head_Ray_Encoding-red)
![task](https://img.shields.io/badge/Controllable_Generation-magenta)
![organization](https://img.shields.io/badge/Meta_Reality_Labs-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**InHeRE 给预训练视频扩散 Transformer 的少数注意力头加入逐 token 光线相机的额外 value 通道，使已有跨帧对应直接给出相对相机变换，零初始化即生效，相机引导精度优于 UCPE。**</p>

+ **Panova 1.0: A Foundation Model for Panoramic Image Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.26-blue)](https://arxiv.org/abs/2612.26631)
![architecture](https://img.shields.io/badge/Panova_ERP_Flow_Matching-red)
![task](https://img.shields.io/badge/Image_Generation-magenta)
![organization](https://img.shields.io/badge/Ke_Holdings_Inc.-green)
[![project](https://img.shields.io/badge/project-blue)](https://fyting.github.io/Panova-1.0)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Panova 1.0 是全景图像生成基础模型：从 12,201,444 个多源候选中筛选约 100 万条 ERP 全景，结合循环位置编码、投影感知 flow matching 与 SR-OPD 蒸馏，并配 8 项指标的 Panobench 与 8 步采样。**</p>

+ **Not All Prompt Tokens Should Paint: Tracing and Routing Auxiliary Tokens in Text-to-Image Diffusion**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22461)
![architecture](https://img.shields.io/badge/Auxiliary_Token_Routing-red)
![task](https://img.shields.io/badge/Diffusion_Model-magenta)
![organization](https://img.shields.io/badge/Sun_Yat-sen_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**构建 AuxBench 量化辅助提示词引发的未请求内容与场景忽视，发现艺术家后缀使未请求人物率提高 6–52 个百分点，并通过延迟辅助文本与寄存器 token 路由在 DreamShaper 上最多去除 94% 泄漏。**</p>

+ **CineDive: Learning Cinematic Language from References for Multi-Shot Video Creation**
[![paper](https://img.shields.io/badge/Arxiv_2612.23-blue)](https://arxiv.org/abs/2612.23824)
![architecture](https://img.shields.io/badge/CineDive_MoT-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/Tsinghua_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://trubeen.github.io/CineDive-site/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CineDive 以混合 Transformer 双流结构让参考视频与目标剧本做上下文交互，学习镜头语言与叙事节奏，并用逐帧 flow 时间步条件统一支持含任意观测的多镜头视频创作，评测在电影感对齐与美学上领先。**</p>

+ **Fast-SAM3Dv2: 3Dfy Anything in Images Faster with High-Fidelity Reconstruction**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25956)
![architecture](https://img.shields.io/badge/Fast_SAM3Dv2-red)
![task](https://img.shields.io/badge/3D_Generation-magenta)
![organization](https://img.shields.io/badge/State_Key_Laboratory_of_AI_Safety_Institute_of_Computing_Technology_Chinese_Academy_of_Sciences-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Fast-SAM3Dv2 是面向端到端图像到 3D 生成的训练自由加速框架，串联 TS-Cache、演化风险感知阻尼外推与谱秩块稀疏注意力，在 SAM3D 上实现最高 3.08 倍加速并保持高保真重建。**</p>

+ **Beyond Trial and Error: A Paradigm Shift toward Reliable Omni-Modal Video Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25958)
![architecture](https://img.shields.io/badge/PixVerse_Omni_One-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![project](https://img.shields.io/badge/project-blue)](https://app.pixverse.ai/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**PixVerse-Omni 是原生生成 90 秒 2K 视频的 omni-modal 视频基础模型，单一骨干支持文本、图像与多模态参考的生成与编辑，靠 Flow-Adaptive 稀疏注意力、Pix-MoE 与 NVFP4 推理栈把服务算力成本降约 60%。**</p>

<!-- direction: aigc_editing -->

+ **Surface-Anchored Correspondence Injection for Video Reshooting**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18434)
![architecture](https://img.shields.io/badge/SurfShot_Surface_Anchored-red)
![task](https://img.shields.io/badge/Video_Editing-magenta)
![organization](https://img.shields.io/badge/Monash_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://leeby68.github.io/SurfShot/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 SurfShot，把源-目标对应锚定到观测表面并直接注入网络：统一相机-几何位置编码建立 token 级注意力对应，表面锚定噪声把源视频信息送入目标视角起始状态，仅增 3.8% 参数即提升相机控制与内容保持。**</p>

<!-- direction: recon_3d -->

+ **Beyond the Final Surface: Recovering Construction Elements from Point Clouds**
[![paper](https://img.shields.io/badge/Arxiv_2612.19-blue)](https://arxiv.org/abs/2612.19221)
![architecture](https://img.shields.io/badge/Construction_Element_Recovery-red)
![task](https://img.shields.io/badge/Point_Cloud-magenta)
![organization](https://img.shields.io/badge/State_Key_Laboratory_of_Human-Machine_Hybrid_Augmented_Intelligence_Institute_of_Artificial_Intelligence_and_Robotics_Xi’an_Jiaotong_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://yangxiangtai.github.io/BeyondTheFinalSurface)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把 CAD 逆向工程形式化为构造元素恢复：每个元素结合边界点成员关系与布尔操作等可执行参数，用候选图上的吸引-排斥亲和关联分散证据，Fusion 360 碎片数从 16.35 降至 2.67、实体 IoU 71.82%。**</p>

+ **SSUP3R: Geometric 3D Vision That Surpasses Its Supervision**
[![paper](https://img.shields.io/badge/Arxiv_2612.27-blue)](https://arxiv.org/abs/2612.27153)
![architecture](https://img.shields.io/badge/SSUP3R-red)
![task](https://img.shields.io/badge/Multi_View_Reconstruction-magenta)
![organization](https://img.shields.io/badge/Google_DeepMind-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SSUP3R 把自校准多视图求解器蒸馏为两视图 3D 重建网络，无需 3D 真值与相机内参即可从两张未标定图像预测稠密点图、深度与相对姿态，质量超过其 16 视图教师且跨域迁移优于经典求解器。**</p>

+ **Training-Free Open-Vocabulary Dense Mapping with Exchanged Semantic-Geometric Proposal-Verification**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17922)
![architecture](https://img.shields.io/badge/SAGE_Map-red)
![task](https://img.shields.io/badge/Scene_Reconstruction-magenta)
![organization](https://img.shields.io/badge/Oxford_Robotics_Institute_University_of_Oxford-green)
[![project](https://img.shields.io/badge/project-blue)](https://ori-drs.github.io/SAGE-Map)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SAGE-Map 是训练自由的解耦式开放词表稠密语义建图系统，SLAM 位姿、多视图深度与视觉-语言特征分别成图，再用提案-验证机制双向交换语义与几何，EuRoC-MH 轨迹误差减半并开源园区数据集。**</p>

+ **OrthoCities: A Cross-City Aerial Benchmark and Height-Consistent Point Diffusion for Metric Roof Reconstruction**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21146)
![architecture](https://img.shields.io/badge/OrthoDiT-red)
![task](https://img.shields.io/badge/Single_View_Reconstruction-magenta)
![organization](https://img.shields.io/badge/York_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**OrthoCities 建成覆盖 12 个城市 5 个国家 487,332 栋建筑的正射影像-LoD2 屋面基准，并提出 OrthoDiT 以高度监督上采样加高度一致点扩散重建屋面，高度误差 0.66 m、F1@25 cm 0.705、朝向误差 3.3°。**</p>

+ **CC-GS: Low-Memory 3D Gaussian Splatting Training via CPU-GPU Block-Wise Context Compositing**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21286)
![architecture](https://img.shields.io/badge/CC_GS-red)
![task](https://img.shields.io/badge/3D_Gaussian_Splatting-magenta)
![organization](https://img.shields.io/badge/The_University_of_Texas_at_Arlington-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CC-GS 提出基于 CPU-GPU 块级上下文合成的低显存 3DGS 训练框架，利用 alpha 混合可组合性以缓存颜色与残余透射率保留全图监督，所有评测场景峰值显存低于 2 GB、质量与标准 3DGS 相当，训练至多慢 1.54 倍。**</p>

+ **PoseSpecGS: Pose-Aligned Multimodal Gaussian Splatting with Spectrum-Response Rendering**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22300)
![architecture](https://img.shields.io/badge/PoseSpecGS-red)
![task](https://img.shields.io/badge/3D_Gaussian_Splatting-magenta)
![organization](https://img.shields.io/badge/State_Key_Laboratory_of_CAD&CG_Zhejiang_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://zju3dv.github.io/PoseSpecGS/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**PoseSpecGS 用紧凑的模态-通道光谱响应算子从共享高斯特征合成各模态图像，并把辅助模态相机对齐到 RGB SfM 骨干联合精化位姿，无需 rig 外参与同步即可做多模态新视角合成，存储减少 74.4–77.7%。**</p>

+ **DAMN-GS: Decoupled Appearance and Motion for Non-rigid Gaussian Splatting**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22321)
![architecture](https://img.shields.io/badge/DAMN_GS-red)
![task](https://img.shields.io/badge/3D_Gaussian_Splatting-magenta)
![organization](https://img.shields.io/badge/University_of_Genoa-green)
[![project](https://img.shields.io/badge/project-blue)](https://mahtaabdn.github.io/damn-gs-page/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DAMN-GS 用「可变形矩形父节点 + 嵌套高斯」的 Quad 组织动态场景，每个父节点每帧只查询一次形变场，形变查询比 Grid4D 少 13.5 倍，在 D-NeRF 上平均 PSNR 领先，训练后可拟合 B 样条压缩部署。**</p>

+ **GAMES: Hierarchical Graph-Guided Agentic Modeling for Editable Scenes from Multi-View RGB Images**
[![paper](https://img.shields.io/badge/Arxiv_2612.23-blue)](https://arxiv.org/abs/2612.23639)
![architecture](https://img.shields.io/badge/GAMES-red)
![task](https://img.shields.io/badge/Scene_Reconstruction-magenta)
![organization](https://img.shields.io/badge/Ningbo_Institute_of_Materials_Technology_and_Engineering_Chinese_Academy_of_Sciences-green)
[![project](https://img.shields.io/badge/project-blue)](https://cnitech-cv-lab.github.io/GAMES/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**GAMES 以多视图实例证据构建层级场景图把空间依赖变成重建顺序，用 agent 自父到子修正几何与布局并结合程序化建模与图像到 3D 生成，在 ScanNet++/Replica 上 Chamfer 更低、F@5cm 更高。**</p>

+ **MVSPro: Multi-View Stereo with Probability Volume Diffusion**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25898)
![architecture](https://img.shields.io/badge/MVSPro_PVD-red)
![task](https://img.shields.io/badge/Multi_View_Stereo-magenta)
![organization](https://img.shields.io/badge/University_of_Science_and_Technology_Beijing-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MVSPro 在紧凑的概率体上做条件引导的扩散正则（PVD），并用深度/空间注意力解耦上下文建模，可作为即插即用模块提升粗到细多视图立体，DTU 上 5 视图推理仅需 2.7 GB 显存、0.10 秒。**</p>

+ **Cross-Modal Prior-Guided Training with Visual Foundation Models for Unsupervised LiDAR Point Cloud Registration**
[![paper](https://img.shields.io/badge/Arxiv_2612.26-blue)](https://arxiv.org/abs/2612.26093)
![architecture](https://img.shields.io/badge/PROMOTER-red)
![task](https://img.shields.io/badge/Point_Cloud_Registration-magenta)
![organization](https://img.shields.io/badge/Fujian_Key_Laboratory_of_Urban_Intelligent_Sensing_and_Computing_Xiamen_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**PROMOTER 是无监督 LiDAR 点云配准的教师-学生框架：自适应先验整合器把视觉基础模型几何先验注入教师，感知-几何标注器产出伪标签，配合可匹配性锚定训练，KITTI 与 nuScenes 上达 SOTA 且推理零额外参数。**</p>

