<!-- direction: aigc_generation -->

+ **Scribe3D: Turning VR Sketch Coordinates into Registered and Editable 3D Part Programs without Training or 2D Detours**
[![paper](https://img.shields.io/badge/Arxiv_2611.39-blue)](https://arxiv.org/abs/2611.39576)
![architecture](https://img.shields.io/badge/Scribe3D_Sketch_Coordinate_Blender-red)
![task](https://img.shields.io/badge/3D_Generation-magenta)
![organization](https://img.shields.io/badge/North_Carolina_State_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Scribe3D 把 VR 草图的 3D 笔画坐标写成文本，让通用 LLM 直接产出 Blender 程序：400 张手绘草图上 F-score 71.3 超过训练版 SOTA 的 69.8，笔画中位只偏离表面 0.54%，且 59 次单部件编辑后其余 499 个部件逐字节重建一致。**</p>

+ **RealMobility-117K: A Realistic Articulated Object Dataset via Aligning Video Motion with 3D Generation**
[![paper](https://img.shields.io/badge/Arxiv_2611.41-blue)](https://arxiv.org/abs/2611.41540)
![architecture](https://img.shields.io/badge/RealMobility_Articulated_Asset_Gen-red)
![task](https://img.shields.io/badge/3D_Generation-magenta)
![organization](https://img.shields.io/badge/Shenzhen_Loop_Area_Institute-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/yypxyypx/RealMobility-117K)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**RealMobility 免训练地让视频生成器演示部件运动、由 3D 生成器补齐几何纹理，产出 89 类共 117,130 个铰接资产；同规模训练下静置态 gIoU 0.452，是 Articraft-10K 的 0.171 的 2.6 倍，用户研究中输入保真与纹理质量各拿到 76.9% 与 79.7% 选票。**</p>

+ **GOCS: Gradient Backpropagation of One Chunk is All You Need for Streaming Video Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.01-blue)](https://arxiv.org/abs/2612.01998)
![architecture](https://img.shields.io/badge/GOCS_Chunkwise_Backprop-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/Ant_Group-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**GOCS 把流式视频生成的轨迹构造与梯度计算分离，逐块回传得到与全窗口同时回传完全一致的生成器梯度，峰值显存由 O(|G|M+C) 降至 O(M+C)；据此在单卡不到 60GB 下完成 Wan2.1-T2V-14B 的 480p 在策略训练，并在 1.3B 与 14B 两个规模上取得四步流式 SOTA。**</p>

+ **Representation-Augmented Diffusions**
[![paper](https://img.shields.io/badge/Arxiv_2611.38-blue)](https://arxiv.org/abs/2611.38485)
![architecture](https://img.shields.io/badge/RAD_Representation_Augmented-red)
![task](https://img.shields.io/badge/Diffusion_Model-magenta)
![organization](https://img.shields.io/badge/University_of_California_Irvine-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/mandt-lab/RAD)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**RAD 把语义表征作为隐变量引入去噪过程并推导出变分下界，其中「把对齐后的表征回灌去噪器」这一设计让 ImageNet 256×256 上追平 SiT 7M 步训练的 FID 只需 70 倍更少的迭代，采样步数还能再降约 10 倍，并可迁移到文本条件生成。**</p>

+ **A Test-Time Solver for Uncertainty-Aware 4D Novel View Synthesis**
[![paper](https://img.shields.io/badge/Arxiv_2611.39-blue)](https://arxiv.org/abs/2611.39124)
![architecture](https://img.shields.io/badge/TTS_Test_Time_Solver-red)
![task](https://img.shields.io/badge/4D_Generation-magenta)
![organization](https://img.shields.io/badge/University_of_Edinburgh-green)
[![project](https://img.shields.io/badge/project-blue)](https://wangmiaowei.github.io/TTS4D/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文用闭式解替换测试时训练的快权重拟合，提出与 token 顺序无关的 Test-time Solver 层，训练比同类 TTT 模型快近 2 倍，并在多个 4D 新视角合成基准上把 PSNR 推到 34.30 dB、LPIPS 降到 0.027，同时首次给出前馈的逐像素不确定度图。**</p>

+ **FastLayered: Training-Free Acceleration for Image-to-Layer Generation via Composite-Guided Velocity Calibration**
[![paper](https://img.shields.io/badge/Arxiv_2611.39-blue)](https://arxiv.org/abs/2611.39707)
![architecture](https://img.shields.io/badge/FastLayered_CGVC-red)
![task](https://img.shields.io/badge/Flow_Matching-magenta)
![organization](https://img.shields.io/badge/Nanjing_University_of_Science_and_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**FastLayered 针对图像分层生成里速度增量方向普遍负相关这一现象，用输入图像潜变量作近似端点标定复合速度，无需训练就让 Qwen-Image-Layered 推理提速 5.44 倍，LPIPS 最多降 14.68%、PSNR 最多升 1.95 dB，分层准确度与全局重建同时优于已有速度预测方法。**</p>

+ **SCENARIO: Physically Controllable Video Generation with Physical Scene Guidance**
[![paper](https://img.shields.io/badge/Arxiv_2611.39-blue)](https://arxiv.org/abs/2611.39719)
![architecture](https://img.shields.io/badge/SCENARIO_Physical_Scene_Guidance-red)
![task](https://img.shields.io/badge/Controllable_Generation-magenta)
![organization](https://img.shields.io/badge/Institute_of_Trustworthy_Embodied_AI_Fudan_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://scenario-video.github.io)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SCENARIO 用结构化物理场景引导视频生成，把 3D 几何、物理参数与物体轨迹作为时空锚点注入冻结的 Wan2.2 TI2V-5B 骨干，在 101,452 段单因素扫描刚体视频上训练；相对最强基线 FVD 降到约四分之一，物体区域 PSNR 高出 3.8 dB。**</p>

+ **Retrieval-Seeded Diffusion for Semantic Flow Models**
[![paper](https://img.shields.io/badge/Arxiv_2611.39-blue)](https://arxiv.org/abs/2611.39943)
![architecture](https://img.shields.io/badge/RSD_Retrieval_Seeded_Flow-red)
![task](https://img.shields.io/badge/Flow_Matching-magenta)
![organization](https://img.shields.io/badge/Tel_Aviv_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://omerseri.github.io/RSD)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**RSD 面向语义潜空间流模型，用文本嵌入空间的近邻检索图像的语义潜变量、以其均值锚定初始种子，把「50 步高斯起步」换成「同域语义起步」：在三个冻结骨干与三个数据集的九种组合里八种 FID 下降、最高降幅 57%，采样步数还能少 6.25 倍。**</p>

+ **Will It Render? Learned Attention Steering for Object Presence in Text-to-Video**
[![paper](https://img.shields.io/badge/Arxiv_2611.40-blue)](https://arxiv.org/abs/2611.40949)
![architecture](https://img.shields.io/badge/AttnSteer_Learned_Steering-red)
![task](https://img.shields.io/badge/Controllable_Generation-magenta)
![organization](https://img.shields.io/badge/Bar-Ilan_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://benf22.github.io/will-it-render/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**AttnSteer 放弃手工设计的交叉注意力目标，只用生成器自身轨迹加自动检测器标签训练出 3.7 万参数的小模型，从中间注意力直接预测物体是否被渲染并转化为可微引导目标：全物体准确率在 LTX-2 上从 51.1% 升到 75.5%、Wan2.1 从 40.4% 升到 59.9%，时间特异性从 35.7% 升到 52.6%。**</p>

+ **Native View Attention: Training-Free Ultra-High-Resolution Image Generation in Linear Time**
[![paper](https://img.shields.io/badge/Arxiv_2611.41-blue)](https://arxiv.org/abs/2611.41443)
![architecture](https://img.shields.io/badge/NVA_Native_View_Attention-red)
![task](https://img.shields.io/badge/Image_Generation-magenta)
![organization](https://img.shields.io/badge/MoE_Key_Lab_of_Artificial_Intelligence_Institute_of_AI_Shanghai_Jiao_Tong_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://nvattention.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Native View Attention 把扩散 Transformer 超分辨率丢全局结构与注意力开销二次方增长归因到同一处——同一块图像面积被重复计数，使 FLUX.1-dev 上文本注意力份额从约 16% 掉到 2–4%；该算子让每个面积只算一次，8192² 下最多快 8.4 倍，全图保真与人类偏好均居免训练方法之首。**</p>

+ **StairDrop: Hierarchical Token Dropping for Diffusion Transformers**
[![paper](https://img.shields.io/badge/Arxiv_2611.41-blue)](https://arxiv.org/abs/2611.41748)
![architecture](https://img.shields.io/badge/StairDrop_Hierarchical_Token_Drop-red)
![task](https://img.shields.io/badge/Diffusion_Model-magenta)
![organization](https://img.shields.io/badge/Duke_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**StairDrop 借鉴 U-Net 收缩再扩张的思路，让参与计算的 token 数沿网络深度阶梯式下降、穿过稀疏核心后再阶梯式回升；ImageNet 256×256 上以 64.9 TFLOPs 训练算力拿到 FID 1.47，训练算力比 DiT 与 SiT 少 84.8%，优于对比的全部 token dropping 方法。**</p>

+ **One Change at a Time: Compositional Text-to-Image Generation via Counterfactual Interventions**
[![paper](https://img.shields.io/badge/Arxiv_2612.01-blue)](https://arxiv.org/abs/2612.01172)
![architecture](https://img.shields.io/badge/OCAT_Counterfactual_Assignment-red)
![task](https://img.shields.io/badge/Flow_Matching-magenta)
![organization](https://img.shields.io/badge/Sun_Yat-sen_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**OCAT 把组合式生成学习改写为场景上下文不变的单因子反事实干预，用 3D 仿真加智能体修复造出 2.4 万组只变一个因子的数据（接受率 98.8%），并为流匹配设计反事实分配目标；SD3.5-M 的 GenEval 总分从 0.68 升到 0.89、位置关系 0.87，FLUX.1-Dev 总分升到 0.87。**</p>

+ **Mixture-of-Hierarchical Experts: Optimized Mamba Architecture for Vision Diffusion**
[![paper](https://img.shields.io/badge/Arxiv_2612.01-blue)](https://arxiv.org/abs/2612.01271)
![architecture](https://img.shields.io/badge/MoH_Mixture_Hierarchical_Experts-red)
![task](https://img.shields.io/badge/Diffusion_Model-magenta)
![organization](https://img.shields.io/badge/School_of_Computer_Science_and_Engineering_Pusan_National_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/yejun2/Mixture-of-Hierarchical-Experts)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MoH 把 Mamba 的层级扫描组织成结构化专家空间，在表征尺度、特征变换与传播深度上按去噪状态动态路由；同等模型规模下 CelebA-HQ 256×256 的 FID 从 14.27 降到 7.99、MS-COCO 从 41.80 降到 20.00，参数与 FLOPs 更少，吞吐却提升 29.5%、推理延迟下降 22.8%。**</p>

<!-- direction: aigc_editing -->

+ **ThinkerBell: Understanding Before Generation for Track-Conditioned Video Motion Editing**
[![paper](https://img.shields.io/badge/Arxiv_2611.40-blue)](https://arxiv.org/abs/2611.40295)
![architecture](https://img.shields.io/badge/ThinkerBell_VLT_Coupling-red)
![task](https://img.shields.io/badge/Video_Editing-magenta)
![organization](https://img.shields.io/badge/Yonsei_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://minjung-s.github.io/thinkerbell)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ThinkerBell 主张先理解再生成：用 190 万条轨迹理解问答训练视觉-语言-轨迹推理器 VLT，再通过专门的可学习耦合把其隐状态传给生成器；在自建的 4 类各 100 对真实视频基准上 20 项指标中 18 项最优，条件点误差最多降 36.8%，PSNR 比最强对手高 1.21–4.40 dB。**</p>

+ **GRAVITY: Physically Grounded Audio-Visual Object Removal**
[![paper](https://img.shields.io/badge/Arxiv_2612.00-blue)](https://arxiv.org/abs/2612.00215)
![architecture](https://img.shields.io/badge/GRAVITY_AudioVisual_Removal-red)
![task](https://img.shields.io/badge/Instruction_Editing-magenta)
![organization](https://img.shields.io/badge/University_of_Texas_at_Dallas-green)
[![project](https://img.shields.io/badge/project-blue)](https://zijuncui.com/GRAVITY/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**GRAVITY 提出物理接地的音视频物体删除任务：在 Isaac Sim 里对同一场景做有无目标物体的反事实仿真，并用模态合成与 GPU 波动求解器算出撞击声，得到 49.6 小时反事实数据；微调后的 LTX-2.5 在 PSNR 28.00、LSD 0.74 上领先，人工评测整体偏好率达 93.3%。**</p>

+ **DORS: A Compact Dual-Observation Reverse Solver for Linear Inverse Problems**
[![paper](https://img.shields.io/badge/Arxiv_2611.38-blue)](https://arxiv.org/abs/2611.38353)
![architecture](https://img.shields.io/badge/DORS_Dual_Observation_Solver-red)
![task](https://img.shields.io/badge/Inpainting-magenta)
![organization](https://img.shields.io/badge/Duke_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DORS 为线性逆问题提出紧凑双观测确定性求解器：每步先用当前潜变量与原始测量两个高斯似然做解析融合，再交给共享的 370 万参数精修器修正；BSD100 去模糊上仅 3.7M 参数、0.157GB 显存，×4 与 ×8 加速下 PSNR 达 30.47 与 28.70 dB，并可跨算子迁移到超分与 MRI。**</p>

+ **VEDIT-Bench: A Unified Benchmark for Evaluating Coding Agents on Programmatic Video Editing from Undescribed Instructions**
[![paper](https://img.shields.io/badge/Arxiv_2611.38-blue)](https://arxiv.org/abs/2611.38660)
![architecture](https://img.shields.io/badge/VEDIT_Bench_Programmatic_Editing-red)
![task](https://img.shields.io/badge/Instruction_Editing-magenta)
![organization](https://img.shields.io/badge/Peking_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://haoyuyao.github.io/VEDIT-Bench)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**VEDIT-Bench 评测 coding agent 在没有源码、只有渲染视频与一句欠定义指令时的程序化视频编辑能力：678 个任务、226 个源场景、7 个领域、L1/L2/L3 三档难度；8 个前沿 agent 在 L1 几乎不分化，到 L3 时派生类判据平均掉约 20 分、直接类只掉 4.5 分。**</p>

<!-- direction: aigc_rl -->

+ **Late Activation: A Better Reward-Diversity Trade-off for RL-Tuned Flow Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.02-blue)](https://arxiv.org/abs/2612.02142)
![architecture](https://img.shields.io/badge/Late_Activation_Adapter_Switch-red)
![task](https://img.shields.io/badge/Preference_Optimization_Visual-magenta)
![organization](https://img.shields.io/badge/UIUC-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文用噪声水平归因定位 RL 调优的通病：SD3.5-M 上 DiffusionNFT 让留出集 CLIP 多样性只剩基座 38%，而 97% 的损失发生在 t 大于 0.85 的高噪步；据此提出晚激活：噪声低于 τ=0.96 时才交给适配器，不重训即保住 96% 的奖励增益、CLIP 多样性回升 25%、漂移降 23%。**</p>

+ **GenLPO: Generation-Informed Local Preference Optimization for Driving World Models**
[![paper](https://img.shields.io/badge/Arxiv_2611.38-blue)](https://arxiv.org/abs/2611.38965)
![architecture](https://img.shields.io/badge/GenLPO_Local_Preference_Opt-red)
![task](https://img.shields.io/badge/Preference_Optimization_Visual-magenta)
![organization](https://img.shields.io/badge/School_of_Vehicle_and_Mobility_Tsinghua_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://xunhengkuang.github.io/genlpo)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**GenLPO 用模型自身生成结果指导区域选择与偏好构造：对象错配定位找出缺失或错位的交通参与者，几何不一致定位找静态场景的跨帧矛盾，再把真实视频对应区域换成生成内容构成偏好对；MagicDrive-V2 上 FVD 降 17.5%、FID 降 30.5%，下游 BEVFusion mAP 从 17.65 升到 18.39。**</p>

+ **RISE-DMD: Reward-Improved Self-Evolving Distribution Matching Distillation for Black-Box Reward Optimization**
[![paper](https://img.shields.io/badge/Arxiv_2612.01-blue)](https://arxiv.org/abs/2612.01483)
![architecture](https://img.shields.io/badge/RISE_DMD_Reward_Score-red)
![task](https://img.shields.io/badge/Reward_Weighted_Regression-magenta)
![organization](https://img.shields.io/badge/Zhejiang_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/LiHuaMao0810/RISE-DMD-open)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**RISE-DMD 解决黑盒奖励无法直接给出蒸馏目标分布的问题：用奖励分数模型在当前学生的 on-policy 样本上学出奖励改进的边缘速度场，再由该速度场更新几步学生，形成自演化闭环；SD3.5 Medium 上六项偏好与质量指标中五项均值最高，包含三项未参与训练的指标，OCR 奖励从 0.425 提到 0.925。**</p>

