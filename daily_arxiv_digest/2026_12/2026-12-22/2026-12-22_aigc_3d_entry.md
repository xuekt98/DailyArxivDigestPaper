<!-- direction: aigc_generation -->

+ **BVHMesh: Face-First Mesh Generation on a Bounding Volume Hierarchy**
[![paper](https://img.shields.io/badge/Arxiv_2612.33-blue)](https://arxiv.org/abs/2612.33031)
![architecture](https://img.shields.io/badge/BVHMesh-red)
![task](https://img.shields.io/badge/3D_Generation-magenta)
![organization](https://img.shields.io/badge/Peking_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/sig-pku/BvhMesh)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**BVHMesh 提出面优先的流匹配网格生成框架：将三角形组织在八叉树对齐的包围体层级 OctBVH 中并行解码，再用 EdgeMatch 拼接连通性；在 Toys4K 上点云条件下非流形边比例为 0（MeshFlow 为 11.50%），单网格推理约 15 秒。**</p>

+ **Martel: A Persistent 3D World Generator**
[![paper](https://img.shields.io/badge/Arxiv_2612.35-blue)](https://arxiv.org/abs/2612.35454)
![architecture](https://img.shields.io/badge/Martel-red)
![task](https://img.shields.io/badge/Scene_Generation-magenta)
![organization](https://img.shields.io/badge/World_Labs-green)
[![project](https://img.shields.io/badge/project-blue)](https://worldlabs.ai/blog/martel)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Martel 将自回归扩散框架 Atlas 从带位姿图像扩展到显式 3D 世界：单张图像即可生成跨度达 80 m 的场景块，输出为 3D 高斯或带 PBR 材质的网格，并支持布局块平铺、俯视地图控制与 3D 外扩编辑。**</p>

+ **Ideogram 4.0 Technical Details: Open model at the forefront of design**
[![paper](https://img.shields.io/badge/Arxiv_2612.32-blue)](https://arxiv.org/abs/2612.32393)
![architecture](https://img.shields.io/badge/Ideogram_4_0-red)
![task](https://img.shields.io/badge/Image_Generation-magenta)
![organization](https://img.shields.io/badge/Ideogram_AI-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/ideogram-oss/ideogram4)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Ideogram 4.0 是首个开源权重的文生图基础模型：9.3B 参数单流 DiT、34 层自注意力，文本编码器为 Qwen3-VL-8B-Instruct 并拼接其中间 13 层隐状态，仅用结构化 JSON 标注训练；7Bench 布局控制 mIoU 0.69、X-Omni 英文 OCR 精度 0.97。**</p>

+ **ReScene: Editable Cinematic Transfer from a Reference Scene**
[![paper](https://img.shields.io/badge/Arxiv_2612.23-blue)](https://arxiv.org/abs/2612.23980)
![architecture](https://img.shields.io/badge/ReScene-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/GIST-green)
[![project](https://img.shields.io/badge/project-blue)](https://seunghyuns98.github.io/ReScene)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ReScene 将电影摄影迁移形式化为可复用导演选择：从参考场景提取演员 3D 头/身体体积、相机轨迹与镜头配色，用世界固定网格渲染成引导视频并联合生成多镜头新场景（81 帧、16 fps、832×480），支持单独编辑各项导演因素。**</p>

+ **Caladan: Multimodal 3D World Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.32-blue)](https://arxiv.org/abs/2612.32502)
![architecture](https://img.shields.io/badge/Caladan-red)
![task](https://img.shields.io/badge/Scene_Generation-magenta)
![organization](https://img.shields.io/badge/Princeton_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Caladan 是面向机器人闭环学习的多模态 3D 世界生成器：以无潜空间流匹配生成几何与传感器属性，再单次前馈提升为 3D 高斯，支持相机与 LiDAR 原生渲染；相比条件场景生成器，FID 室内降低 57%、室外降低 69%。**</p>

+ **States Before Pixels: Large-scale Text-to-Video Generation in Representation Space**
[![paper](https://img.shields.io/badge/Arxiv_2612.35-blue)](https://arxiv.org/abs/2612.35523)
![architecture](https://img.shields.io/badge/WorldFlow-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/Nanyang_Technological_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://tianxingwu.github.io/pages/WorldFlow)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**WorldFlow 把世界状态建模与视觉渲染分开：文本条件流模型先在原生 V-JEPA 2.1 表示空间生成潜在世界状态，第二阶段在 VAE 空间渲染为高质量视频；同一状态还可渲染为深度、光流、分割与人体姿态。**</p>

+ **Pull-Push Vector Quantization: Learning Every Code without Auxiliary Losses**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21769)
![architecture](https://img.shields.io/badge/PPVQ-red)
![task](https://img.shields.io/badge/Tokenizer_Compression-magenta)
![organization](https://img.shields.io/badge/NAVER_Cloud-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**PPVQ 指出码本与 commitment 辅助损失的梯度与重建梯度不对齐，改用高斯核把重建梯度推拉传给每个码字，使全部码字只靠重建损失训练；在 ImageNet 256×256 上各码本尺寸 rFID 均下降，与 GEAR 联合训练时 gFID 相对 IBQ 降低 18-30%。**</p>

+ **Reshaping RoPE Phase of Sink Frames for Consistent Autoregressive Video Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21777)
![architecture](https://img.shields.io/badge/RePhase_RoPE-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/Beihang_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**RePhase RoPE 将 sink frames 导致的塌缩缓解形式化为极小极大问题：对高频时间 RoPE 分量构造逐头相位偏移、对低频分量做频率重复；在 LongLive 上把 75 秒延长到 100 秒时 SC Max 仅从 6.66 到 6.78（LoL 为 29.32 到 42.09）。**</p>

+ **SEE-Attn: Simple, Effective, and Efficient Attention for MiniMax-H3 Video Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22110)
![architecture](https://img.shields.io/badge/SEE_Attn-red)
![task](https://img.shields.io/badge/Video_Acceleration-magenta)
![organization](https://img.shields.io/badge/School_of_Artificial_Intelligence_Shanghai_Jiao_Tong_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SEE-Attn 为 MiniMax-H3 视频生成提出线性与稀疏结合的注意力：线性分支用平方 ReLU 强化强正交互，按头分空间/时间组并做块级窗口移位；在 124/345 帧上相对 MiniMax-H3 取得 GPU 1.7×/2.2× 与 Ascend NPU 1.2×/2.3× 加速。**</p>

+ **SceneRoll: Stable Unbounded 3D Gaussian Scene Generation with Diffusion Forcing**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29054)
![architecture](https://img.shields.io/badge/SceneRoll-red)
![task](https://img.shields.io/badge/3D_Generation-magenta)
![organization](https://img.shields.io/badge/Technical_University_of_Munich-green)
[![project](https://img.shields.io/badge/project-blue)](https://leokeber.github.io/projects/SceneRoll)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SceneRoll 用 Diffusion Forcing 做无界室内 3D 高斯场景生成：在稠密潜画布上给每个 token 单独噪声级别，让重叠区域保持部分含噪以便后续修正，并提出 wavefront 采样器；在 3D-FRONT 上 KID 为 13.8（WorldGrow 为 45.0）。**</p>

+ **PITA: Unified Multimodal Flow Modeling in Raw Pixel Space**
[![paper](https://img.shields.io/badge/Arxiv_2612.30-blue)](https://arxiv.org/abs/2612.30448)
![architecture](https://img.shields.io/badge/PITA-red)
![task](https://img.shields.io/badge/Image_Generation-magenta)
![organization](https://img.shields.io/badge/University_of_Science_and_Technology_of_China-green)
[![project](https://img.shields.io/badge/project-blue)](https://yizhangagi.github.io/PITA)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**PITA 是直接在原始像素空间运行的统一多模态连续流模型，推理时无需外部视觉编解码器；训练期通过双向双教师对齐把几何与语义先验注入中间层，在单卡上相对 JUICE-2B 生成快 1.6×、视觉问答快 6.5×。**</p>

+ **UniCross: Unified Understanding and Generation across Satellite and Street Views**
[![paper](https://img.shields.io/badge/Arxiv_2612.33-blue)](https://arxiv.org/abs/2612.33724)
![architecture](https://img.shields.io/badge/UniCross-red)
![task](https://img.shields.io/badge/Image_Generation-magenta)
![organization](https://img.shields.io/badge/Washington_University_in_St._Louis-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**UniCross 用单一模型联合做卫星与街景跨视角理解与生成：既回答朝向、相机定位、检索、目标匹配等问答，也从卫星图加四分之一全景和文本补全剩余 360° 全景；UrBench 上五项任务准确率从 38.5% 提升到 64.4%。**</p>

+ **SPADE: Sparse Attention for Video Diffusion Transformers Without the Knee**
[![paper](https://img.shields.io/badge/Arxiv_2612.33-blue)](https://arxiv.org/abs/2612.33740)
![architecture](https://img.shields.io/badge/SPADE-red)
![task](https://img.shields.io/badge/Video_Acceleration-magenta)
![organization](https://img.shields.io/badge/Georgia_Institute_of_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SPADE 是免训练的块稀疏注意力方法，指出高稀疏方法在约 94% 稀疏度存在失效拐点，改用每行统一预算并对跳过块做查询锚定近似；在 80%–99% 的 12 档稀疏度上最多降低 LPIPS 71%，97% 稀疏时不再产生坏视频。**</p>

<!-- direction: aigc_editing -->

+ **Beyond Structural Preservation: Semantic Representation Alignment for Adversarially Robust Diffusion Image Editing**
[![paper](https://img.shields.io/badge/Arxiv_2612.24-blue)](https://arxiv.org/abs/2612.24065)
![architecture](https://img.shields.io/badge/SRA-red)
![task](https://img.shields.io/badge/Image_Editing-magenta)
![organization](https://img.shields.io/badge/Department_of_Aerospace_Intelligent_Science_and_Technology_School_of_Astronautics_Beihang_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SRA 针对扩散图像编辑器的对抗鲁棒性提出语义表示对齐：把干净与对抗条件下扩散中间特征投影到预训练视觉编码器空间并对齐，弥补仅保结构的不足；相对对抗训练基线，平均 CLIP 编辑分数至少提升 22.9%。**</p>

+ **Perceptually Uniform Sliders for 3D Editing**
[![paper](https://img.shields.io/badge/Arxiv_2612.27-blue)](https://arxiv.org/abs/2612.27192)
![architecture](https://img.shields.io/badge/Perceptual_3D_Slider-red)
![task](https://img.shields.io/badge/3D_Editing-magenta)
![organization](https://img.shields.io/badge/Computer_Vision_Center-green)
[![project](https://img.shields.io/badge/project-blue)](https://color.cvc.uab.cat/perceptual3dslider/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**该文提出免训练、感知均匀的 3D 编辑滑块：先用图像引导编辑器构造最强端点再提升回 3D，把 3D 形变重构为锚定两端点的滑块，使等距滑块步长带来近似相等感知变化；并给出首个连续 3D 编辑基准。**</p>

+ **Generative Event Retiming: Context-Preserving Event-Time Control in Video**
[![paper](https://img.shields.io/badge/Arxiv_2612.32-blue)](https://arxiv.org/abs/2612.32385)
![architecture](https://img.shields.io/badge/EventRetime-red)
![task](https://img.shields.io/badge/Video_Editing-magenta)
![organization](https://img.shields.io/badge/Adobe_Research-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**EventRetime 提出生成式事件重定时：给定源视频、参与者掩码与目标时间区间，让所选事件沿原空间路径移动而背景保留在源时间线；其数据引擎构建 1,051 对人工筛选训练样本，Warp MAE 从 5.8 降到 2.1 帧。**</p>

+ **Spatiotemporal Responses Guide Diffusion Transformer Editing**
[![paper](https://img.shields.io/badge/Arxiv_2612.33-blue)](https://arxiv.org/abs/2612.33299)
![architecture](https://img.shields.io/badge/ST_Lens-red)
![task](https://img.shields.io/badge/Video_Editing-magenta)
![organization](https://img.shields.io/badge/School_of_Intelligence_Science_and_Technology_Nanjing_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ST-Lens 测量扩散 Transformer 中隐状态写入的带符号、带坐标下游响应，并配合响应耦合残差编辑 RCRE 在采样前验证每次有限写入；在 768 个留出 image-DiT 写入上把响应预测误差降低 37.15%，DAVIS 联合位置-运动准确率 81.12%。**</p>

+ **Leveraging Diffusion MLLMs for Image Editing via Dynamic Masked Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.34-blue)](https://arxiv.org/abs/2612.34608)
![architecture](https://img.shields.io/badge/DynEdit-red)
![task](https://img.shields.io/badge/Image_Editing-magenta)
![organization](https://img.shields.io/badge/The_Hong_Kong_University_of_Science_and_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DynEdit 是基于扩散 MLLM 的免训练图像编辑框架：用并行双分支动态掩码生成，包含动态编辑定位、自适应源引导与编辑感知 token 解码；无需外部分割掩码，默认 64 步生成，在无掩码与外部掩码两种设定下均提升编辑质量与源一致性。**</p>

<!-- direction: recon_3d -->

+ **DMap: Efficient Dense Matching and Bundle Adjustment for Accurate 3D Reconstruction**
[![paper](https://img.shields.io/badge/Arxiv_2612.35-blue)](https://arxiv.org/abs/2612.35478)
![architecture](https://img.shields.io/badge/DMap-red)
![task](https://img.shields.io/badge/Multi_View_Reconstruction-magenta)
![organization](https://img.shields.io/badge/ETH_Zurich-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/cvg/dmap)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DMap 结合冻结多视图基础模型表示与高效稠密优化：从冻结骨干潜特征提取多视图对应并分摊每视图计算，再在规则视图图上做稠密束调整，毫秒级并行边缘化百万级深度变量；在 ETH3D 上相对位姿 AUC@1° 达 88.6%。**</p>

+ **ZIPP: Fast and Pixel-Precise Refinement of 3D Reconstructions**
[![paper](https://img.shields.io/badge/Arxiv_2612.33-blue)](https://arxiv.org/abs/2612.33552)
![architecture](https://img.shields.io/badge/ZIPP-red)
![task](https://img.shields.io/badge/Multi_View_Reconstruction-magenta)
![organization](https://img.shields.io/badge/The_University_of_Tokyo-green)
[![project](https://img.shields.io/badge/project-blue)](https://xth430.github.io/zipp/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ZIPP 利用初始重建已指示对应点大致位置这一观察，把对应估计化简为局部对齐：对每张图独立跑小 CNN 特征金字塔由粗到细细化投影点，再送入自标定束调整；ETH3D 上位姿 AUC@1° 从 23.3 升到 87.1，对应估计快 300 倍以上。**</p>

+ **PowerCAR: Power Diagrams for Convex Approximate Reconstruction**
[![paper](https://img.shields.io/badge/Arxiv_2612.20-blue)](https://arxiv.org/abs/2612.20341)
![architecture](https://img.shields.io/badge/PowerCAR-red)
![task](https://img.shields.io/badge/Mesh_Reconstruction-magenta)
![organization](https://img.shields.io/badge/Simon_Fraser_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://power-car.github.io)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**PowerCAR 用 power diagram 的凸单元表示 3D 形状，天然保证分块不重叠：网络在无真值分解下以重建损失拟合形状、以分割损失合并部件，件数随形状自适应；在三个基准上凹度更低，计算比优化/学习式 ACD 快 1–2 个数量级。**</p>

+ **FlexAvatar++: Reconstructing Animatable Gaussian Head Avatars from a Single Image**
[![paper](https://img.shields.io/badge/Arxiv_2612.23-blue)](https://arxiv.org/abs/2612.23969)
![architecture](https://img.shields.io/badge/FlexAvatar_PlusPlus-red)
![task](https://img.shields.io/badge/Single_View_Reconstruction-magenta)
![organization](https://img.shields.io/badge/Tsinghua_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://pengc02.github.io/flexavatarpp/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**FlexAvatar++ 从单张随手拍人像重建可动画高斯头部化身：用重建导向多视角合成器 RMS 生成同表情受控视角，再聚合到 UV 对齐潜表示并解码静态高斯，配合轻量 UV 空间动态分支在移动端实时驱动；推理仅需 13 帧。**</p>

+ **VDGS: Improving Fidelity in Fast 3D Gaussian Splatting Training via Virtual Densification**
[![paper](https://img.shields.io/badge/Arxiv_2612.33-blue)](https://arxiv.org/abs/2612.33250)
![architecture](https://img.shields.io/badge/VDGS-red)
![task](https://img.shields.io/badge/3D_Gaussian_Splatting-magenta)
![organization](https://img.shields.io/badge/Zhejiang_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://xiaobin2001.github.io/VDGS-Web/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**VDGS 在快速 3D 高斯泼溅训练中用虚拟增密对候选分裂排序：按预设分裂几何把父级逐像素反向信号划入两个虚拟子域并比较两侧活动与梯度方向；在九个 Mip-NeRF 360 场景、匹配生长预算下，平均 PSNR 比直接 AbsGS 高 0.45 dB。**</p>

+ **MPGS-SLAM: Robust Metric Gaussian Splatting SLAM from a Single Plenoptic Camera**
[![paper](https://img.shields.io/badge/Arxiv_2612.33-blue)](https://arxiv.org/abs/2612.33696)
![architecture](https://img.shields.io/badge/MPGS_SLAM-red)
![task](https://img.shields.io/badge/Scene_Reconstruction-magenta)
![organization](https://img.shields.io/badge/Technical_University_of_Munich-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MPGS-SLAM 是首个面向单台聚焦光场相机的在线度量高斯泼溅 SLAM：把光场深度作为度量锚点送入稠密束调整，并分层建模其偏置、逐帧尺度误差与逐像素噪声；LiFMCR 上轨迹误差从 84.86 降到 7.06 mm。**</p>

+ **Latent Bridge Trajectory Distillation for 3D Super-Resolution**
[![paper](https://img.shields.io/badge/Arxiv_2612.34-blue)](https://arxiv.org/abs/2612.34705)
![architecture](https://img.shields.io/badge/LBTD-red)
![task](https://img.shields.io/badge/Novel_View_Synthesis-magenta)
![organization](https://img.shields.io/badge/Carnegie_Mellon_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**LBTD 把 3DGS 超分重构为沿低分辨率锚定复原轨迹的渐进蒸馏：多视图潜桥把 LR 观测输向 HR 分布，跨视图适配器让近位姿视图交换信息，并提出细节感知高斯分裂；相比 3DSR 在更少高斯下 PSNR 高 0.31-0.89 dB。**</p>

