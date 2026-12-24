<!-- direction: aigc_generation -->

+ **PhyMem: Retrieved Predictive Memories for Physically Plausible Video Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.38-blue)](https://arxiv.org/abs/2612.38532)
![architecture](https://img.shields.io/badge/PhyMem_VJEPA_Memory_Interface-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/Case_Western_Reserve_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://shphoebus.github.io/PhyMem/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**PhyMem 把检索到的真实视频经冻结 V-JEPA2 编码为记忆 token，作为额外 K/V 注入冻结视频扩散 Transformer 的自注意力，仅训练 33.9M 参数；PhyGenBench Final 较 Wan2.1 提升 12.9%，VideoPhy2 物理常识通过率 51.7%→61.7%。**</p>

+ **Unifying Latent Denoiser with Decoder Makes Robust Image Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.36-blue)](https://arxiv.org/abs/2612.36551)
![architecture](https://img.shields.io/badge/Denoise_Decode_Joint_Transformer-red)
![task](https://img.shields.io/badge/Image_Generation-magenta)
![organization](https://img.shields.io/badge/University_of_Chinese_Academy_of_Sciences-green)
[![project](https://img.shields.io/badge/project-blue)](https://djt-gen.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DJT 把去噪与图像重建放进共享主干的 Denoise-decode Joint Transformer，两个浅任务头分别预测速度与重建图像；ImageNet 上 DJT-XL 取得 gFID=0.97，参数量比对应管线少 30%，并改善了表征对齐。**</p>

+ **Retire3D -- Where Resolution Lives: Local Scale Completion for Coarse-to-Fine 3D Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.32-blue)](https://arxiv.org/abs/2612.32727)
![architecture](https://img.shields.io/badge/Retire3D_Local_Scale_Completion-red)
![task](https://img.shields.io/badge/3D_Generation-magenta)
![organization](https://img.shields.io/badge/Duke_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Retire3D 提出 Local Scale Completion：高分辨率阶段只对固定子集 token 重新评估，其余保留全部 latent 坐标靠历史传播速度维持上下文；Direct3D-S2 几何保真 0.927 对比 Fast3Dcache 0.634，TRELLIS.2 上 1.528x 加速。**</p>

+ **PRICE: Propagation-Risk-Informed Dynamic Diffusion Caching under Exact Compute Budgets**
[![paper](https://img.shields.io/badge/Arxiv_2612.33-blue)](https://arxiv.org/abs/2612.33015)
![architecture](https://img.shields.io/badge/PRICE_Propagation_Risk_Caching-red)
![task](https://img.shields.io/badge/Diffusion_Model-magenta)
![organization](https://img.shields.io/badge/AGI_Lab_Westlake_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/Westlake-AGI-Lab/PRICE)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**PRICE 用局部差异、求解器步长与下游传播估计每步缓存造成的「最终风险」，在精确计算预算下按剩余复用配额调整阈值；FLUX.1-dev、Qwen-Image、Wan2.1 上分别取得 5.24x、6.87x、3.49x 加速。**</p>

+ **DragAV: Motion-Controllable Joint Audio-Video Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.34-blue)](https://arxiv.org/abs/2612.34078)
![architecture](https://img.shields.io/badge/DragAV_Motion_Memory_Kinematics-red)
![task](https://img.shields.io/badge/Controllable_Generation-magenta)
![organization](https://img.shields.io/badge/Shanghai_Jiao_Tong_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://drag-av.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DragAV 为视频侧提供 motion memory tokens 与轨迹锚定对应损失、为音频侧提供按音频帧率编码且仅音频可见的 kinematics tokens，实现运动可控的联合音视频生成，并发布 DragAV-500K 数据集与 DragAV-Bench 基准。**</p>

+ **View4D: Synchronized Multi-View Video Generation in the Open World**
[![paper](https://img.shields.io/badge/Arxiv_2612.35-blue)](https://arxiv.org/abs/2612.35197)
![architecture](https://img.shields.io/badge/View4D_Multi_View_Attention-red)
![task](https://img.shields.io/badge/4D_Generation-magenta)
![organization](https://img.shields.io/badge/Zhejiang_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**View4D 用嵌相机位姿相对位置编码的多视角注意力模块，从单个输入视频生成带运动相机的同步多视角视频，并提供几何注入与混合训练策略；跨视角 PSNR-m 17.67，人工评测中超七成受试者认为其质量与一致性最佳。**</p>

+ **CineRef: Cinematic Reference-Guided Video Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.39-blue)](https://arxiv.org/abs/2612.39190)
![architecture](https://img.shields.io/badge/CineRef_Dual_Anchor_Alignment-red)
![task](https://img.shields.io/badge/Controllable_Generation-magenta)
![organization](https://img.shields.io/badge/Tencent-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CineRef 以人类身份识别监督建立参考图到生成内容的持续对应，用 Dual-Anchor Reference Alignment 与 Reference Trajectory Consistency 保持身份；CineSet 上 FaceSim-Cur 达 0.8359，并泛化到非人物体。**</p>

<!-- direction: aigc_editing -->

+ **ReFOCUS: Object-Centric Learning and Reframing for Multi-View Object Insertion**
[![paper](https://img.shields.io/badge/Arxiv_2612.33-blue)](https://arxiv.org/abs/2612.33982)
![architecture](https://img.shields.io/badge/ReFOCUS_Balanced_Reframing-red)
![task](https://img.shields.io/badge/3D_Editing-magenta)
![organization](https://img.shields.io/badge/Seoul_National_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ReFOCUS 用前景-背景平衡学习与几何对齐的物体中心重构图改进参考引导多视角物体插入，并构建 10,582 样本的 uCO3D-SE3D++；SE3D-Wide 大视角下物体存在率从 66.7% 提升至 100%，Mask IoU 0.389。**</p>

+ **VE-Coder: Harnessing Coding Agents for Video Editing**
[![paper](https://img.shields.io/badge/Arxiv_2612.36-blue)](https://arxiv.org/abs/2612.36125)
![architecture](https://img.shields.io/badge/VE_Coder_Coding_Agent-red)
![task](https://img.shields.io/badge/Video_Editing-magenta)
![organization](https://img.shields.io/badge/Peking_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**VE-Coder 把通用 coding agent 置于指令驱动视频编辑工作流中心，整合源视频观察引导的执行、持久编辑状态与视觉加交付要求的互补评估；CoVEBench 与 IVEBench 上搭配 Codex 使平均编辑分提升 11~16 点。**</p>

+ **Video Editing is a Coding Problem: Editing Videos via 3D Scene Programs**
[![paper](https://img.shields.io/badge/Arxiv_2612.39-blue)](https://arxiv.org/abs/2612.39604)
![architecture](https://img.shields.io/badge/SceneProgram_TwoLoop_Editing-red)
![task](https://img.shields.io/badge/Video_Editing-magenta)
![organization](https://img.shields.io/badge/Nanjing_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**该工作把视频编辑改写为生成可执行的 3D 场景程序：重建 agent 先将源视频提升为场景代码，再由编码 agent 内外双环迭代修复；四个公开基准（指令遵循、组合、推理、物理一致）上均列通用视频编辑器第一。**</p>

<!-- direction: recon_3d -->

+ **Memor: Scaling Flexible Memory Decoding for Spatial Intelligence**
[![paper](https://img.shields.io/badge/Arxiv_2612.38-blue)](https://arxiv.org/abs/2612.38632)
![architecture](https://img.shields.io/badge/Memor_Latent_Scene_Memory-red)
![task](https://img.shields.io/badge/Multi_View_Reconstruction-magenta)
![organization](https://img.shields.io/badge/Meta-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Memor 用位姿与几何预训练得到 6B 参数的统一 latent scene memory，各任务以 3D 点、射线或语言等 query 读取；在 2,048 视角内无需 bundle adjustment 即匹配或超越 SfM，冻结主干仅训解码器即可迁移到四类任务。**</p>

+ **On-Demand Feed-Forward 4D Gaussian Splatting**
[![paper](https://img.shields.io/badge/Arxiv_2612.32-blue)](https://arxiv.org/abs/2612.32778)
![architecture](https://img.shields.io/badge/OnDemand_FF4DGS-red)
![task](https://img.shields.io/badge/Novel_View_Synthesis-magenta)
![organization](https://img.shields.io/badge/Yale_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**该工作提出按需时空查询的前馈 4D 高斯泼溅：编码器提取视频全局场景表征，查询自适应解码持久非线性高斯轨迹；八个标准动态新视角合成基准上平均 PSNR 从先前 18.7–24.5 提升至 30.5。**</p>

+ **Shape from Radar: Panoramic Point Splatting for 3D Geometry and Novel Views from Rotating mmWave Radar Apertures**
[![paper](https://img.shields.io/badge/Arxiv_2612.37-blue)](https://arxiv.org/abs/2612.37699)
![architecture](https://img.shields.io/badge/Panoramic_Point_Splatting-red)
![task](https://img.shields.io/badge/Scene_Reconstruction-magenta)
![organization](https://img.shields.io/badge/Cornell_Tech-green)
[![project](https://img.shields.io/badge/project-blue)](https://shape-from-radar.github.io)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Shape from Radar 提出面向旋转 mmWave 雷达孔径的 Panoramic Point Splatting 可微渲染器，按雷达成像模型渲染有向点复数回波并拟合几何与材质；428 留出视角相关性 0.579，两雷达 42 序列 Chamfer 29.0/24.7 cm。**</p>

+ **RISE: Reconstructing Interactive 3D Scene from a Single Image**
[![paper](https://img.shields.io/badge/Arxiv_2612.38-blue)](https://arxiv.org/abs/2612.38588)
![architecture](https://img.shields.io/badge/RISE_Generative_Articulation-red)
![task](https://img.shields.io/badge/Single_View_Reconstruction-magenta)
![organization](https://img.shields.io/badge/Sun_Yat-sen_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**RISE 提出单图 3D 交互场景重建任务，把粗到细重建扩展为交互范式：粗阶段恢复布局与几何，Generative Articulation Estimation 将关节估计重构为 4D 生成任务，并给出三组交互性指标；宽松/中等标准下物体可用率达 80%/70%。**</p>

+ **4DSplatTracker: Self-Supervised Image-Conditioned 4D Gaussian Splatting for Behavioral Tracking of Freely Moving Animals**
[![paper](https://img.shields.io/badge/Arxiv_2612.31-blue)](https://arxiv.org/abs/2612.31825)
![architecture](https://img.shields.io/badge/4DSplatTracker_Deformable_GS-red)
![task](https://img.shields.io/badge/3D_Gaussian_Splatting-magenta)
![organization](https://img.shields.io/badge/University_of_Michigan-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**4DSplatTracker 以自监督前馈方式将多视角视频映射为高斯语义持久的 4D GS：canonical 高斯云经控制节点形变、MLP 仅凭图像证据预测运动，实现无监督稠密跟踪；覆盖 5 物种 8 段视频并发布 52 视角荧光基准。**</p>

+ **R2-PolGS: High-Fidelity Polarimetric Splatting via Roughness-Guided Illumination and Residual-Progressive Densification**
[![paper](https://img.shields.io/badge/Arxiv_2612.31-blue)](https://arxiv.org/abs/2612.31838)
![architecture](https://img.shields.io/badge/R2_PolGS_Polarimetric_Splatting-red)
![task](https://img.shields.io/badge/3D_Gaussian_Splatting-magenta)
![organization](https://img.shields.io/badge/Shenzhen_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**R2-PolGS 为偏振 3DGS 引入粗糙度引导的 LOD 光照模型 R-LOD 与偏振 RPM-Surfel 渐进致密化，重建反光表面几何；约 10 分钟训练，合成集均值 SSIM 0.904、LPIPS 0.056，缩小与隐式偏振方法的几何差距。**</p>

+ **Relay3R: Rethinking Frame Participation in Feed-Forward 3D Reconstruction**
[![paper](https://img.shields.io/badge/Arxiv_2612.32-blue)](https://arxiv.org/abs/2612.32227)
![architecture](https://img.shields.io/badge/Relay3R_Frame_Participation-red)
![task](https://img.shields.io/badge/Multi_View_Reconstruction-magenta)
![organization](https://img.shields.io/badge/State_Key_Laboratory_of_Human-Machine_Hybrid_Augmented_Intelligence_Institute_of_Artificial_Intelligence_and_Robotics_Xi’an_Jiaotong_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://relay-3r.github.io/Relay3R.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Relay3R 是训练无关的前馈重建加速器：冻结骨干只处理少量运动均衡锚帧，其余帧经光流匹配双锚、双锚 PnP 求相机与可靠性感知融合求几何；200 帧时四个骨干加速 2.96–5.0x、显存降 31–46%。**</p>

+ **GeoPrune: Task-Aware Training-Free Structured Head Pruning for Visual Geometry Transformers**
[![paper](https://img.shields.io/badge/Arxiv_2612.33-blue)](https://arxiv.org/abs/2612.33895)
![architecture](https://img.shields.io/badge/GeoPrune_Head_Gating-red)
![task](https://img.shields.io/badge/Multi_View_Reconstruction-magenta)
![organization](https://img.shields.io/badge/The_Hong_Kong_University_of_Science_and_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**GeoPrune 对冻结 VGGT 的 frame/global attention 做完整 head 门控剪枝，用稠密预测作无标签教师估计任务感知门矩阵并收缩去噪，免微调选固定预算子网；保留 50% heads 时位姿估计高 5.93 个百分点、point map 改善 43.5%。**</p>

+ **Canonicalization-Free 3D Shape Completion with Generative Priors**
[![paper](https://img.shields.io/badge/Arxiv_2612.34-blue)](https://arxiv.org/abs/2612.34247)
![architecture](https://img.shields.io/badge/AnyCo_Foveated_Completion-red)
![task](https://img.shields.io/badge/Object_Reconstruction-magenta)
![organization](https://img.shields.io/badge/Technical_University_of_Munich-green)
[![project](https://img.shields.io/badge/project-blue)](https://anyco-completion.github.io)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**AnyCo 把 Trellis.2 稀疏结构流条件化到部分几何，并用锚定观测的 foveated 参数化兼容超出观测范围的缺失几何，实现免规范化 3D 形状补全；Toys4K 图像引导下 Chamfer 距离较最强生成基线降低 58%。**</p>

+ **PixWorld4D: Unified Video Generation and 4D Reconstruction through Gaussian Transport**
[![paper](https://img.shields.io/badge/Arxiv_2612.34-blue)](https://arxiv.org/abs/2612.34562)
![architecture](https://img.shields.io/badge/PixWorld4D_Gaussian_Transport-red)
![task](https://img.shields.io/badge/Scene_Reconstruction-magenta)
![organization](https://img.shields.io/badge/Shanghai_Jiao_Tong_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**PixWorld4D 用共享视频骨干联合预测 RGB、光流、深度与逐像素 3D 高斯，并以 Gaussian transport 把生成像素运动转为显式 4D 场景动力学；动态 NVS 平均 mPSNR 12.10、mSSIM 0.4905，可渲染未见时刻与新视角。**</p>

+ **Physics-based Reconstruction of Hand-Object Interaction**
[![paper](https://img.shields.io/badge/Arxiv_2612.35-blue)](https://arxiv.org/abs/2612.35608)
![architecture](https://img.shields.io/badge/PB_HOI_Physics_Optimization-red)
![task](https://img.shields.io/badge/Object_Reconstruction-magenta)
![organization](https://img.shields.io/badge/University_of_Illinois_Urbana-Champaign-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**PB-HOI 用物理优化联合估计 3D 手部姿态、物体几何与接触力，统一优化渲染、穿透、形变能、力平衡与力有效性；HO3D-v3 上绝对 MPJPE 6.17 mm、手-物最大穿透 1.73 mm，并减少 DexYCB 标注伪影。**</p>

+ **4DCVS: Feed-Forward 4D Reconstruction of High-Speed Scenes via Complementary Vision Sensors**
[![paper](https://img.shields.io/badge/Arxiv_2612.38-blue)](https://arxiv.org/abs/2612.38305)
![architecture](https://img.shields.io/badge/4DCVS_Differential_FeedForward-red)
![task](https://img.shields.io/badge/Scene_Reconstruction-magenta)
![organization](https://img.shields.io/badge/Tsinghua_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**4DCVS 利用互补视觉传感器的空间/时间差分信号，前馈联合重建相机位姿、深度、场景运动与动态 3D 高斯，并用未标注视频与可微渲染正则；Re10K 新视角合成 PSNR 25.77、SSIM 0.84、LPIPS 0.10 优于多阶段基线。**</p>

+ **ZPressor++: Adaptive Bottleneck-Aware Compression for Scalable Feed-Forward NVS**
[![paper](https://img.shields.io/badge/Arxiv_2612.38-blue)](https://arxiv.org/abs/2612.38455)
![architecture](https://img.shields.io/badge/ZPressor_PlusPlus_Bottleneck-red)
![task](https://img.shields.io/badge/Novel_View_Synthesis-magenta)
![organization](https://img.shields.io/badge/Zhejiang_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://lhmd.top/zpressorpp/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ZPressor++ 是位姿无关、查询无关的前馈 NVS 视图压缩模块：用多尺度球面 RBF 相似矩阵的指数谱熵自适应定锚点数，并以确定性最大覆盖选锚；跨六个 3DGS 与潜变量骨干、最高 120 视角消除显存耗尽并提升保真度。**</p>

+ **SNAP4D: Dual Surface and Appearance Representation for Online 4D Non-rigid Reconstruction from an RGB-D Camera**
[![paper](https://img.shields.io/badge/Arxiv_2612.38-blue)](https://arxiv.org/abs/2612.38768)
![architecture](https://img.shields.io/badge/SNAP4D_Surface_Appearance-red)
![task](https://img.shields.io/badge/Scene_Reconstruction-magenta)
![organization](https://img.shields.io/badge/Max_Planck_Institute_for_Informatics_Saarland_Informatics_Campus-green)
[![project](https://img.shields.io/badge/project-blue)](https://vcai.mpi-inf.mpg.de/projects/SNAP4D/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SNAP4D 面向手持 RGB-D 在线 4D 非刚性重建，用表面锚定高斯加外观残差高斯的高斯族兼顾几何与外观，并分阶段更新运动、几何与外观；基准上 Depth L1 30.32 mm、mPSNR 20.73，并发布 SNAP4D-Bench。**</p>

+ **Glassmaker: Reconstructing Complex Transparent Objects From Images**
[![paper](https://img.shields.io/badge/Arxiv_2612.39-blue)](https://arxiv.org/abs/2612.39476)
![architecture](https://img.shields.io/badge/Glassmaker_Agentic_Transparent-red)
![task](https://img.shields.io/badge/Object_Reconstruction-magenta)
![organization](https://img.shields.io/badge/Australian_National_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Glassmaker 用 agentic 粗到细方法重建透明物体：轮廓初始化外表面，VLM agent 初始化内部结构与材质并提出低维参数做全局拟合，最后光度精修网格；大型数据集上 PSNR 提升 2.26 dB、Chamfer 距离降至 1/5.7。**</p>

