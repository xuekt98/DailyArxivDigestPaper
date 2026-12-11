<!-- direction: aigc_generation -->

+ **RobotDLSS: Sim-to-Real Rendering from Reference Images**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14021)
![architecture](https://img.shields.io/badge/Reference_Grounded_One_Step_Renderer-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/Allen_Institute_for_AI-green)
[![project](https://img.shields.io/badge/project-blue)](https://allenai.github.io/RobotDLSS)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把 sim-to-real 重述为参考图条件渲染：一步扩散渲染器以真机照片为参考，在单张 H100 上以 14.5 FPS 输出 448×256 的像素对齐视频帧，静态相机下 PSNR 达 22.03 dB（最佳基线 19.93 dB），并已用于策略训练数据生成与仿真评测。**</p>

+ **Rig Attention: Training-Free Multi-Camera Video Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14551)
![architecture](https://img.shields.io/badge/Rig_Attention-red)
![task](https://img.shields.io/badge/Controllable_Generation-magenta)
![organization](https://img.shields.io/badge/Hebrew_University_of_Jerusalem-green)
[![project](https://img.shields.io/badge/project-blue)](https://orgreenberg.github.io/RigAttention/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把相机标定变成生成条件：每个相机跑一份冻结模型副本，自注意力额外读取邻居 token 并按射线投影重排 RoPE 位置。六机无重叠 rig 上跨视角误差 MEt3R 仅 0.306，优于所有同数据训练的专用生成器（0.398–0.488），且全程免训练。**</p>

+ **RePhase Forcing: Training-Free Long Video Generation via Temporal RoPE Rephasing**
[![paper](https://img.shields.io/badge/Arxiv_2612.15-blue)](https://arxiv.org/abs/2612.15158)
![architecture](https://img.shields.io/badge/Selective_Temporal_RoPE_Rephasing-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/Zhejiang_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://ubinaroy.tech/RePhase-Forcing/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**指出保留开头帧不等于用上开头帧：按帧注意力响应自动挑选时间 RoPE 频带，只在被选频带内把 sink 位置拉近当前查询。Self Forcing 上 128 个 prompt、60 秒设定 VBench-Long Total 79.84，胜过 Deep Forcing 的 78.34。**</p>

+ **Frame Attention: Frame-Aware Sparse Attention for Efficient Video Diffusion**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16349)
![architecture](https://img.shields.io/badge/Frame_Aware_Template_Attention-red)
![task](https://img.shields.io/badge/Video_Acceleration-magenta)
![organization](https://img.shields.io/badge/Massachusetts_Institute_of_Technology-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/JusenD/FrameAttention)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把注意力拆成区域权重与区域内分布两层：离线标定每个 head 的空间模板，只对约 10% 的块做精确注意力、其余按注意力质量加权重建。Wan2.1-1.3B 上生成 81 帧 480p 视频仅需 56.7 秒，比稠密注意力快 1.74 倍、比 FlashAttention-2 快 5.3 倍。**</p>

+ **Decoupling Preconditioning from Prioritization: Covariance-Aligned Flow Matching for Representation Autoencoders**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14441)
![architecture](https://img.shields.io/badge/Covariance_Aligned_Flow_Matching-red)
![task](https://img.shields.io/badge/Flow_Matching-magenta)
![organization](https://img.shields.io/badge/Tohoku_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/zhuyifeiabcd1/Decoupling_Preconditioning_from_Prioritization)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**指出潜空间线性整形同时决定坐标预条件与误差加权度量，并据此提出零参数的协方差对齐流匹配。ImageNet 256×256 上 DiT-B 的 FID-50k 从 42.53 降到 20.22（无引导）、17.15 降到 9.73（最优引导），100k 步检查点已超过等 MSE 训练 400k 步的终点。**</p>

+ **Algebraic Velocity Fields: Structured Neural Parameterizations for Flow Matching**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17207)
![architecture](https://img.shields.io/badge/Algebraic_Velocity_Fields-red)
![task](https://img.shields.io/badge/Flow_Matching-magenta)
![organization](https://img.shields.io/badge/Indian_Institute_of_Technology_Kanpur-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/adhirajAI/AVFLean)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用显式加性与乘性交互的结构化预测器替代流匹配中的直接速度回归，并给出条件风险与传输界；支撑主结论的数学结果在 Lean 4 中机器验证（323 条定理声明）。798 个训练配置下 LearnedAffine 把场 MSE 降低 21.8–33.6%，并在 54 组四 NFE 对比中全部提升图像 PSNR。**</p>

<!-- direction: aigc_editing -->

+ **HalluciText: Mitigating Text Hallucinations in Diffusion-Based Image Restoration**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12446)
![architecture](https://img.shields.io/badge/Confidence_Weighted_CFG_VLM_Guidance-red)
![task](https://img.shields.io/badge/Image_Editing-magenta)
![organization](https://img.shields.io/badge/AIC-Toronto_Samsung_Electronics-green)
[![project](https://img.shields.io/badge/project-blue)](https://hallucitext.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**系统研究扩散式图像复原中的文字幻觉，用 OCR 置信度做加权引导（CW-CFG）、用 VLM 定位并纠正幻觉区域（V-TTG），全程免训练。Real-Text 上 UniT 的 OCR-F1 从 53.74 提到 57.11，TeReDiff 从 48.30 提到 52.72。**</p>

+ **ForceEdit: Scaling Multi-Turn Image Editing to 1,000 Turns**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16323)
![architecture](https://img.shields.io/badge/Debiased_Self_Forcing_Anchor_Blending-red)
![task](https://img.shields.io/badge/Instruction_Editing-magenta)
![organization](https://img.shields.io/badge/University_at_Albany_SUNY-green)
[![project](https://img.shields.io/badge/project-blue)](https://ming053l.github.io/ForceEdit/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把多轮编辑的崩坏拆成算子级误差累积与状态级运输冲突：DSF 训出可合并的 rank-16 LoRA（不到 1.5 GPU 小时），PAB 用单张常量内存锚点替代增长的 KV 缓存。跨 11 个开源编辑器与 4 个架构家族，保真与连续主动编辑都推到 1,000 轮，并零样本迁移到 3D 视频编辑。**</p>

+ **Code as Pixels: Language Model Programs for Better Image Diffusion**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17346)
![architecture](https://img.shields.io/badge/Code_As_Pixels_Agent_Loop-red)
![task](https://img.shields.io/badge/Layout_Control-magenta)
![organization](https://img.shields.io/badge/USC_Physical_Superintelligence_Lab-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把精确控制搬回像素空间：中间步解码干净潜变量估计交给编码智能体用 Python 改像素，再重编码并只重绘被改区域。免训练即可把 Qwen-Image 的七基准均值从 69.9 提到 79.9，并把冻结的 MiniMax-H3-Image 推到 1134.1 Elo。**</p>

<!-- direction: aigc_rl -->

+ **HoloCode: A Code-Centric Multi-Agent Framework for Image-to-3D Scene Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.11-blue)](https://arxiv.org/abs/2612.11499)
![architecture](https://img.shields.io/badge/Code_Centric_Multi_Agent_Scenes-red)
![task](https://img.shields.io/badge/RL_for_3D_Generation-magenta)
![organization](https://img.shields.io/badge/National_University_of_Singapore-green)
[![project](https://img.shields.io/badge/project-blue)](https://holocode3d.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**像人类设计师那样先规划布局再摆资产：VLM 的 Arranger Agent 输出可执行 Blender Python 布局代码，Modeler 与 Refiner Agent 绑定几何并按视觉反馈改码，再用 GRPO 优化可执行性与空间对齐。SAGE 上 0.490 mIoU、3D-FRONT 上 0.733 mIoU。**</p>

+ **DreamLite2: Efficient On-Device Image Generation and Editing with Hybrid Diffusion Transformer**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12225)
![architecture](https://img.shields.io/badge/Hybrid_DiT_Mobile_Diffusion_Transformer-red)
![task](https://img.shields.io/badge/RL_for_Flow_Matching-magenta)
![organization](https://img.shields.io/badge/ByteDance-green)
[![project](https://img.shields.io/badge/project-blue)](https://echrao.github.io/DreamLite2/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**面向手机端统一生成与编辑：0.39B 混合 DiT（线性加全注意力）配合轻量模块把 VAE 潜变量整体下采样 32×；编辑分支用冻结 EditReward 做奖励反馈学习，再经任务路由多教师 OPD 合并。两级步数蒸馏后，4 步 1024×1024 生成与编辑在 iPhone 17 Pro 上不到 3 秒完成。**</p>

+ **Hybrid3D-RL: Hybrid-Space Reinforcement Learning for High-Fidelity 3D Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12430)
![architecture](https://img.shields.io/badge/Hybrid_Space_3D_Post_Training-red)
![task](https://img.shields.io/badge/RL_for_3D_Generation-magenta)
![organization](https://img.shields.io/badge/Peking_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**针对 3D 生成只有渲染图奖励、难评几何质量的问题，把显式图像空间奖励与隐式潜空间奖励合并后训练：I-LRM 直接从潜表示判网格质量，在 1,000 对留出偏好对上排序准确率 88.12%；HRPO 优化流轨迹后，Uni3D、OpenShape、ULIP-2 三项对齐指标全面超过 TRELLIS.2 等基线。**</p>

+ **Revisiting the Necessity of Serial Rubric Evaluation for Generative Video Reward Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12565)
![architecture](https://img.shields.io/badge/Parallel_Rubric_Reasoning_VideoPRR-red)
![task](https://img.shields.io/badge/Reward_Model_Video-magenta)
![organization](https://img.shields.io/badge/Sun_Yat-sen_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/Lyman-Smoker/VideoPRR)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用受控实验说明生成式视频奖励模型无需串行 rubric 打分：500 个测试视频中 86.2% 至少一个 rubric 随顺序漂移，改掉前一个分数会带偏后一个（V→P 干预 Δ=+2.13）。VideoPRR 用共享视觉编码加隔离推理分支实现，吞吐从 1.711 提到 2.915 videos/s。**</p>

+ **Diffusion Test-Time Scaling via Memory-Induced Sampling and Detail-Sensitive Reward**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14244)
![architecture](https://img.shields.io/badge/Memory_Induced_Scaling_Detail_Feedback-red)
![task](https://img.shields.io/badge/Best_of_N-magenta)
![organization](https://img.shields.io/badge/South_China_University_of_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**针对扩散测试时扩展的两个短板——标准高斯提案与全局化奖励——提出记忆诱导采样与细节敏感反馈：离线用 4,200 条 prompt 建高奖励噪声库，检索构造 prompt 条件高斯混合提案。GenEval 上 FLUX 从 0.7206 提到 0.7638、SDv3 提到 0.7519。**</p>

+ **Unlocking Compositional Visual Generation via Reinforcement Learning**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16496)
![architecture](https://img.shields.io/badge/ProbScore_RL_Post_Training_Recipe-red)
![task](https://img.shields.io/badge/RL_for_Diffusion-magenta)
![organization](https://img.shields.io/badge/Georgia_Tech-green)
[![project](https://img.shields.io/badge/project-blue)](https://jialuo-li.github.io/Imago-Web/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把 T2I 的在线 RL 后训练补成完整配方：评测套件、奖励、语料、采样四件事一起做。关键发现是零样本概率加权打分 ProbScore 优于偏好训练奖励——FLUX.2-Klein-Base-4B 微调 500 步后 T2I-CompBench 由 77.07 升到 82.11，而 HPSv3 反而降到 75.60。**</p>

