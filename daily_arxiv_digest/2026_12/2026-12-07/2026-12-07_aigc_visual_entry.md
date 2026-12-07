<!-- direction: aigc_generation -->

+ **STORK: STeps Or Reduced-precision Kernels?**
[![paper](https://img.shields.io/badge/Arxiv_2612.02-blue)](https://arxiv.org/abs/2612.02199)
![architecture](https://img.shields.io/badge/Stork_Schedule_Precision_Theory-red)
![task](https://img.shields.io/badge/Diffusion_Model-magenta)
![organization](https://img.shields.io/badge/Cockrell_School_of_Engineering_The_University_of_Texas_at_Austin-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/arnabsanyal/stork)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**从采样 schedule 的角度回答量化后的扩散模型要不要重调时间表：理论上复用全精度计划只是二阶代价，实验上同算力下 8-bit 多步反而全面胜过少步 FP16。**</p>

+ **Skip Now, Correct Later: Hindsight Integration for Step-Skipping Diffusion Caching**
[![paper](https://img.shields.io/badge/Arxiv_2612.02-blue)](https://arxiv.org/abs/2612.02624)
![architecture](https://img.shields.io/badge/HintCache_Hindsight_Integration-red)
![task](https://img.shields.io/badge/Video_Acceleration-magenta)
![organization](https://img.shields.io/badge/NVIDIA-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把跳过的步用下一次网络输出补回来：免训练的后见校正让缓存方法的 LPIPS 误差最多下降 77%，而 HintCache 在同等加速下比七种基线中位低 1.5 到 7.2 倍。**</p>

+ **fwDiT: Boosting Diffusion Transformers with Cross-Step Feature Forwarding**
[![paper](https://img.shields.io/badge/Arxiv_2612.02-blue)](https://arxiv.org/abs/2612.02632)
![architecture](https://img.shields.io/badge/FwDiT_CrossStep_Feature_Forwarding-red)
![task](https://img.shields.io/badge/Image_Generation-magenta)
![organization](https://img.shields.io/badge/Technion-green)
[![project](https://img.shields.io/badge/project-blue)](https://danielgilo.github.io/fwdit/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**相邻采样步只通过低维样本空间通信是 DiT 的隐性瓶颈；跨步转发后层特征再配一个 LoRA，两三个 epoch 就把无引导 FID 打到 1.74，追平甚至反超带 CFG 的模型。**</p>

+ **LoopT$^3$: Looped Test-Time Training as a Neural Optimizer for Feed-forward 3DGS Reconstruction**
[![paper](https://img.shields.io/badge/Arxiv_2612.03-blue)](https://arxiv.org/abs/2612.03196)
![architecture](https://img.shields.io/badge/LoopT3_Looped_TestTime_Training-red)
![task](https://img.shields.io/badge/3D_Generation-magenta)
![organization](https://img.shields.io/badge/University_of_Michigan-green)
[![project](https://img.shields.io/badge/project-blue)](https://michigan-traffic-lab.github.io/LoopT3)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把测试时训练网络当作神经优化器反复精修高斯：64 视角下 PSNR 首次超过基于优化的方法，比前代线性时间方法 tttLRM 高 0.93–1.25 dB，且推理快 30 倍以上。**</p>

+ **Simulate, Render, Measure: A Video Generation Agent That Measures Its Own Physics**
[![paper](https://img.shields.io/badge/Arxiv_2612.03-blue)](https://arxiv.org/abs/2612.03471)
![architecture](https://img.shields.io/badge/PhysVideo_Simulate_Render_Measure-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/Nanyang_Technological_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://lixin.ai/PhysVideo)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**生成后把视频里的加速度、周期与反弹比测出来，再跟自己的仿真对账并修程序：300 题密封集通过率 86.3%（严格校验 55.7%），而八选一的纯文本生成只有 1.6%。**</p>

+ **DefO-Flow: Monocular 4D Garment Reconstruction with Shape and Deformation Flows**
[![paper](https://img.shields.io/badge/Arxiv_2612.03-blue)](https://arxiv.org/abs/2612.03960)
![architecture](https://img.shields.io/badge/DefOFlow_Shape_Deformation_Flow-red)
![task](https://img.shields.io/badge/4D_Reconstruction-magenta)
![organization](https://img.shields.io/badge/EPFL-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**形状流与形变流分离建模单目 4D 服装重建：4,522 条合成序列、9.6M 帧训练，35 秒每帧拿到最低 Chamfer 误差，比次快基线 NGD 快 47.8%。**</p>

+ **SimSure: Towards Behavior Guarantees for Interactive 3D Assets**
[![paper](https://img.shields.io/badge/Arxiv_2612.04-blue)](https://arxiv.org/abs/2612.04156)
![architecture](https://img.shields.io/badge/SimSure_Behavior_Specification_Refine-red)
![task](https://img.shields.io/badge/3D_Generation-magenta)
![organization](https://img.shields.io/badge/Technical_University_of_Munich-green)
[![project](https://img.shields.io/badge/project-blue)](https://sjauhri.github.io/simsure/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**在八个公开数据集的 145K 个 3D 资产上只有 36% 能在仿真里正常工作，自动修碰撞体与质量后通过率升到 80%，并发布 100K 规模的验证资产集 SimSure-100K。**</p>

+ **Rover: Interaction-Preserving Video Reshooting**
[![paper](https://img.shields.io/badge/Arxiv_2612.04-blue)](https://arxiv.org/abs/2612.04354)
![architecture](https://img.shields.io/badge/Rover_InteractionPreserving_Reshooting-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/NVIDIA-green)
[![project](https://img.shields.io/badge/project-blue)](https://research.nvidia.com/labs/sil/projects/rover/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用 13.5K 条图生视频蒸馏交互与动力学先验，四路盲评中在人-物交互与机器人操作视频上分别拿到 71.6% 与 63.6% 的交互保真票，且无需机器人专项微调。**</p>

+ **CoLE: Coordinated Learning and Evolution of Acceleration Policies for Video Diffusion**
[![paper](https://img.shields.io/badge/Arxiv_2612.05-blue)](https://arxiv.org/abs/2612.05037)
![architecture](https://img.shields.io/badge/CoLE_Learned_Controller_Evolved_Program-red)
![task](https://img.shields.io/badge/Video_Acceleration-magenta)
![organization](https://img.shields.io/badge/University_of_Electronic_Science_and_Technology_of_China-green)
[![project](https://img.shields.io/badge/project-blue)](https://atsusawa.github.io/CoLE)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**分辨率调度、稀疏注意力与预测复用三件事要一起动：先学一个状态条件控制器，再用离线 LLM 演化条件规则程序，端到端加速 5.91 倍而部署期零 LLM 开销。**</p>

+ **REPR: Representation Reconstruction for End-to-End Tuning with Latent Diffusion Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.05-blue)](https://arxiv.org/abs/2612.05496)
![architecture](https://img.shields.io/badge/REPR_Representation_Reconstruction-red)
![task](https://img.shields.io/badge/Diffusion_Model-magenta)
![organization](https://img.shields.io/badge/PCA_Lab_Nanjing_University_of_Science_and_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把预训练视觉表征的重建监督铺满整条潜扩散管线，VAE 侧重建表征、去噪侧对齐干净潜变量，80 epoch 就拿到 2.76 的无引导 gFID，收敛快 35 到 80 倍。**</p>

+ **DDMD-V: Distilling Uniform Discrete Diffusion Models into a One-Step Video Generator**
[![paper](https://img.shields.io/badge/Arxiv_2612.06-blue)](https://arxiv.org/abs/2612.06298)
![architecture](https://img.shields.io/badge/DDMDV_OneStep_Discrete_Diffusion-red)
![task](https://img.shields.io/badge/Diffusion_Distillation-magenta)
![organization](https://img.shields.io/badge/National_University_of_Singapore-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/viiika/DDMD-V)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把均匀离散扩散视频模型蒸馏成一步生成：33,280 个离散 token 一次前向出 49 帧 320×512 视频，VBench 82.25 反而略高于 50 步教师。**</p>

+ **Unified Continuous Diffusion for Multimodal Modeling**
[![paper](https://img.shields.io/badge/Arxiv_2612.06-blue)](https://arxiv.org/abs/2612.06732)
![architecture](https://img.shields.io/badge/Unified_Continuous_Diffusion-red)
![task](https://img.shields.io/badge/Diffusion_Model-magenta)
![organization](https://img.shields.io/badge/KAIST-green)
[![project](https://img.shields.io/badge/project-blue)](https://cvlab-kaist.github.io/Unified-Continuous-Diffusion)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**文本与图像都用连续扩散生成的多模态模型：从零训练后视觉生成 DPG-Bench 达 74.0、VQA 领先自回归 13.2 分，长描述随长度增加继续补细节而不重复。**</p>

+ **Code-As-Policy Towards Agentic Generative Intelligence**
[![paper](https://img.shields.io/badge/Arxiv_2612.06-blue)](https://arxiv.org/abs/2612.06940)
![architecture](https://img.shields.io/badge/CodeAsPolicy_Programmatic_Drafts-red)
![task](https://img.shields.io/badge/Controllable_Generation-magenta)
![organization](https://img.shields.io/badge/Google-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**让编程模型把指令编译成可执行代码并渲染结构草图再交给生成器，四个生成与编辑基准上单次生成器调用的宏平均严格准确率比文本规划高 7.1 个百分点，且生成调用更少。**</p>

<!-- direction: aigc_editing -->

+ **ScaleSR: Tiling-Free 4K Super-Resolution via Scale-Aligned One-Step Pixel Diffusion**
[![paper](https://img.shields.io/badge/Arxiv_2612.01-blue)](https://arxiv.org/abs/2612.01466)
![architecture](https://img.shields.io/badge/ScaleSR_ScaleLocalized_Restoration-red)
![task](https://img.shields.io/badge/Image_Editing-magenta)
![organization](https://img.shields.io/badge/Sun_Yat-sen_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://w-jg.github.io/ScaleSR/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把训练与推理的尺度错配解决在网络内部：滑窗注意力加窗口级噪声条件，只训 512 补丁就能一次前向恢复整幅 4K 图，比一步式 VOSR 快 3.8 倍且免分块。**</p>

+ **Synthetic Triangulation Matting for Translucent Color-Key Assets**
[![paper](https://img.shields.io/badge/Arxiv_2612.02-blue)](https://arxiv.org/abs/2612.02063)
![architecture](https://img.shields.io/badge/STM_Synthetic_Triangulation_Matting-red)
![task](https://img.shields.io/badge/Image_Editing-magenta)
![organization](https://img.shields.io/badge/Miyang_Technology_Shanghai_Co._Ltd.-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**半透明前景在单一绿幕下本就无解，让编辑模型重绘两块改色背景视图再做三角测量：合成场景 alpha 误差从 0.2023 降到 0.0022，比 trimap 抠图低 25 倍。**</p>

+ **REVE: Region-Aware Velocity Extrapolation for Accelerated Image Editing**
[![paper](https://img.shields.io/badge/Arxiv_2612.07-blue)](https://arxiv.org/abs/2612.07412)
![architecture](https://img.shields.io/badge/REVE_RegionAware_Velocity_Extrapolation-red)
![task](https://img.shields.io/badge/Instruction_Editing-magenta)
![organization](https://img.shields.io/badge/School_of_Computer_Science_The_University_of_Sydney-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**按预测速度与参考速度的吻合度划分编辑区与非编辑区，前者外推、后者复用，训练无关地在三个编辑模型上取得 2.54–2.73 倍加速，且语义一致性与细节保真都最好。**</p>

+ **Lip Readers Are Good Teachers but Blind Critics: Lip-Reading-Supervised Latent Diffusion for a Photoreal Digital Human**
[![paper](https://img.shields.io/badge/Arxiv_2612.05-blue)](https://arxiv.org/abs/2612.05183)
![architecture](https://img.shields.io/badge/LipReading_Supervised_LatentDiffusion-red)
![task](https://img.shields.io/badge/Video_Editing-magenta)
![organization](https://img.shields.io/badge/Aifnet-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把自动唇读器当训练奖励而不是验收标准：60 句未见 Harvard 句子上词错误率从 75%/78% 降到 22%/32%，但闪烁与口内涂抹仍需靠时序平滑单独修。**</p>

<!-- direction: aigc_rl -->

+ **4DAnything: Generalizable Feed-Forward 4D Reconstruction In-The-Wild**
[![paper](https://img.shields.io/badge/Arxiv_2612.02-blue)](https://arxiv.org/abs/2612.02443)
![architecture](https://img.shields.io/badge/FourDAnything_CrossFrame_Attention-red)
![task](https://img.shields.io/badge/RL_for_3D_Generation-magenta)
![organization](https://img.shields.io/badge/Carnegie_Mellon_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://4danything.github.io)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**前馈 4D 重建靠跨帧注意力复用单图 3D 先验，再用在线 DPO 给自己的样本排序以压掉伪真值偏差，在合成与野外基准上重建指标超过既有工作，比优化式方法快约 10 倍。**</p>

+ **Beyond Character Accuracy: Rewarding Complete Text in Infographic Image Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.05-blue)](https://arxiv.org/abs/2612.05535)
![architecture](https://img.shields.io/badge/TextFulfill_TextCompliance_Reward-red)
![task](https://img.shields.io/badge/Reward_Model_Image-magenta)
![organization](https://img.shields.io/badge/Ant_Group-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**字符级分数高不等于文本交付完整：把奖励换成字符准确、整项完成与图像级合规三项组合，中文图像级合规率从 31.25% 提到 37.50%，英文从 22.50% 提到 35.00%。**</p>

+ **TIDE: Time-Decoupled Iterative On-Policy Distillation for Aesthetics and Realism in Text-to-Image Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.06-blue)](https://arxiv.org/abs/2612.06998)
![architecture](https://img.shields.io/badge/TIDE_TimeDecoupled_OnPolicy_Distillation-red)
![task](https://img.shields.io/badge/RL_for_Flow_Matching-magenta)
![organization](https://img.shields.io/badge/Institute_of_Automation_Chinese_Academy_of_Sciences-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**美学与真实感受益的去噪阶段不同，就分窗口训两个教师再按时间步做 on-policy 蒸馏，两轮迭代让真实感分 OmniAID-DINO 从 0.801 升到 0.896。**</p>

