<!-- direction: aigc_generation -->

+ **Beyond Copy-Paste: How Well Do Subject-Driven Video Models Understand Their Subjects?**
[![paper](https://img.shields.io/badge/Arxiv_2611.38-blue)](https://arxiv.org/abs/2611.38456)
![architecture](https://img.shields.io/badge/Anchored_Evaluation-red)
![task](https://img.shields.io/badge/Multi_Subject_Personalization-magenta)
![organization](https://img.shields.io/badge/University_of_North_Carolina_at_Chapel_Hill-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/wz0919/AnchorEvaluation)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**重新设计主体驱动视频评测：把生成锚定到同一主体的留出目标，视角控制与退化恢复两个探针都要求模型补全被遮蔽内容；7 个模型排名因此重排，常规分数与复制增益的相关系数达 0.91。**</p>

+ **CrossSwitch: Can Video Generators Combine Evidence Split Across Videos?**
[![paper](https://img.shields.io/badge/Arxiv_2611.39-blue)](https://arxiv.org/abs/2611.39078)
![architecture](https://img.shields.io/badge/CrossSwitch_Two_Video_Adapter-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/New_York_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**构造需要跨两段视频合并证据的生成任务：一个视频给出两个方块的彩色贴片，另一个指出行动方，输出必须显示行动方正确的贴片；诊断实验发现模型会照抄噪声输入中的错误答案，用去答案换样本后成对准确率从 58.9% 升到 80.3%。**</p>

+ **The Latent Clock: Predicting and Repairing Collision Failure in Video Generation**
[![paper](https://img.shields.io/badge/Arxiv_2611.39-blue)](https://arxiv.org/abs/2611.39271)
![architecture](https://img.shields.io/badge/Adaptive_Latent_Clock-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/Xian_Jiaotong-Liverpool_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**定位视频时序压缩导致碰撞失败的原因：碰撞只占几帧而单个 latent 覆盖 167 到 500 毫秒，帧组内位移随球速增长；据此提出自适应潜时钟，把帧集中到碰撞时刻并监督反弹速度，碰撞失败率由 28.1% 降到 4.8%。**</p>

+ **EnLA: Enriching Linear Attention for Diffusion Transformers**
[![paper](https://img.shields.io/badge/Arxiv_2611.40-blue)](https://arxiv.org/abs/2611.40678)
![architecture](https://img.shields.io/badge/EnLA_Spatial_Mixer-red)
![task](https://img.shields.io/badge/Diffusion_Model-magenta)
![organization](https://img.shields.io/badge/BII_A*STAR-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**指出线性注意力把全部 token 的键值外积等权聚合会互相干扰，EnLA 在聚合前用点深卷积空间混合网络给键和值输出带符号残差修正，query 与归一化保持不变；ImageNet 上 DiT-XL/2 无引导 FID 达 18.40，优于线性注意力的 22.03。**</p>

+ **PhysQ2QBench: Trustworthy Evaluation of Physical Consistency in Video Generation from Qualitative to Quantitative**
[![paper](https://img.shields.io/badge/Arxiv_2611.40-blue)](https://arxiv.org/abs/2611.40807)
![architecture](https://img.shields.io/badge/PhysQ2Q_Bench-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/The_Hong_Kong_University_of_Science_and_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**在同一批受控场景上把物理一致性评测拆成 L0 到 L4 五级，594 个输入产生 1,231 个样本、覆盖 23 个任务与 6 个物理族，并用无量纲比值消除尺度；深度校正把深度比误差从 12.5% 降到 4.6%。**</p>

+ **LiveSeed: Attention Entropy Knows Which Seeds to Keep**
[![paper](https://img.shields.io/badge/Arxiv_2612.00-blue)](https://arxiv.org/abs/2612.00114)
![architecture](https://img.shields.io/badge/LiveSeed_Attention_Entropy-red)
![task](https://img.shields.io/badge/Image_Generation-magenta)
![organization](https://img.shields.io/badge/SketchX-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/alex-mcdermott/LiveSeed)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**在早期去噪步直接读取生成器自注意力与联合注意力的熵来预判成图质量，无需解码、无需外挂评判器：800 张专家评分图上相关系数 0.40 与 0.38，高于七个事后评测器；十选一种子只需 1.4 到 2.2 倍单图时间。**</p>

+ **Video-PiD: One-Step High Resolution Streaming Pixel Diffusion Renderer for Video World Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.01-blue)](https://arxiv.org/abs/2612.01206)
![architecture](https://img.shields.io/badge/Video_PiD_Pixel_Renderer-red)
![task](https://img.shields.io/badge/Video_Acceleration-magenta)
![organization](https://img.shields.io/badge/University_of_Science_and_Technology_of_China-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**面向视频世界模型的流式像素空间扩散渲染器，每个 chunk 一次前向同时完成解码、上采样与细节合成，支持 Wan2.1、Wan2.2 与 MiniMax H3 等不同潜空间；在 2560×1440 上五个生成器 MUSIQ 提升 1.9 到 3.4 分并提速约两倍。**</p>

+ **Vistral: Streaming Egocentric Video Generation Grounded in Exocentric 3D**
[![paper](https://img.shields.io/badge/Arxiv_2612.03-blue)](https://arxiv.org/abs/2612.03175)
![architecture](https://img.shields.io/badge/Vistral_Exo_To_Ego_3D-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/Eindhoven_University_of_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用同时拍摄的第一人称与第三人称视频做真实场景接地的流式生成：第三人称视频一次性抬成 3D 点云缓存，每个 chunk 重渲染后注入冻结的自回归扩散历史，30 秒 rollout 的 FID 从 102.3 降到 69.2。**</p>

+ **CHARM: Compressible Hilbert Order Autoregressive Model for Image Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.03-blue)](https://arxiv.org/abs/2612.03308)
![architecture](https://img.shields.io/badge/CHARM_Hilbert_Order-red)
![task](https://img.shields.io/badge/Image_Generation-magenta)
![organization](https://img.shields.io/badge/Peking_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把自回归图像生成的遍历顺序换成 Hilbert 序，理论上给出最优的 β=1/2 局部性指数，并让等宽区间天然对应多尺度方形区域；用学习到的摘要 token 压缩后，1.5B 模型 ImageNet-256 的 FID 为 1.64，吞吐最高提升 19.75 倍。**</p>

+ **GeoDYN: 4D Geometry-Grounded Video Diffusion for Dynamic View Synthesis**
[![paper](https://img.shields.io/badge/Arxiv_2612.03-blue)](https://arxiv.org/abs/2612.03356)
![architecture](https://img.shields.io/badge/GeoDYN_Feature_Transport-red)
![task](https://img.shields.io/badge/4D_Generation-magenta)
![organization](https://img.shields.io/badge/KAIST-green)
[![project](https://img.shields.io/badge/project-blue)](https://minjunkang.github.io/GeoDYN/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**指出几何条件视频生成的关键在先验的投递方式：GeoDYN 用 4D 高斯把源视频特征搬运到目标相机与时刻，而不是渲染先验外观；1.3B 骨干在 Cam×Time 上 LPIPS 降 34%、FID 降 48%，弱先验区 PSNR 增益 2.7 dB。**</p>

+ **SparkStreamer: A unified acceleration framework for streaming audio-visual generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.04-blue)](https://arxiv.org/abs/2612.04263)
![architecture](https://img.shields.io/badge/SparkStreamer_Streaming_Stages-red)
![task](https://img.shields.io/badge/Video_Acceleration-magenta)
![organization](https://img.shields.io/badge/Peking_University_Melon_Group-green)
[![project](https://img.shields.io/badge/project-blue)](https://sparkdiffusion-ar.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**以七阶段训练把冻结的 33B MiniMax-H3 改造成流式视频加立体声生成器，每个 5-latent chunk 出 0.7 秒 24fps 视频、只需 4 步去噪；四张 RTX 5090 上 20 秒 rollout 端到端 96.62 秒，单卡 29.1 GiB 可跑完 6.6 秒请求。**</p>

+ **Native Autoregressive Few-step Video Diffusion Model**
[![paper](https://img.shields.io/badge/Arxiv_2612.04-blue)](https://arxiv.org/abs/2612.04334)
![architecture](https://img.shields.io/badge/NAR_Causal_Score_Distillation-red)
![task](https://img.shields.io/badge/Diffusion_Distillation-magenta)
![organization](https://img.shields.io/badge/HKU_MMlab-green)
[![project](https://img.shields.io/badge/project-blue)](https://native-ar-video.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出原生自回归视频生成流程：多步 AR 预训练用独立 KV 写入器与解耦 Muon 优化器解决梯度冲突，少步蒸馏改用因果 score 蒸馏以摆脱双向 score 模型；UCF-101 上 FVD 比双向模型低 21.5%，VBench 总分 84.70。**</p>

<!-- direction: aigc_rl -->

+ **Reusable Latent Reward Interfaces for Diffusion Alignment**
[![paper](https://img.shields.io/badge/Arxiv_2612.02-blue)](https://arxiv.org/abs/2612.02052)
![architecture](https://img.shields.io/badge/Latent_Critic_Latent_Bridge-red)
![task](https://img.shields.io/badge/Reward_Model_Image-magenta)
![organization](https://img.shields.io/badge/Beijing_University_of_Posts_and_Telecommunications-green)
[![project](https://img.shields.io/badge/project-blue)](https://yuwei-frank.github.io/latent-reward/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出可复用的潜空间奖励接口：冻结 critic 直接从噪声潜变量预测人类偏好，Latent Bridge 把异构潜空间对齐到共享规范表示，无需再为每个生成器重训偏好模型；后训练提速 1.36 倍，推理提速最高 1.77 倍。**</p>

+ **CohereWorld: Reinforcing Spatial and Long-Horizon Consistency in Interactive World Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.02-blue)](https://arxiv.org/abs/2612.02452)
![architecture](https://img.shields.io/badge/CohereWorld_Three_Level_Reward-red)
![task](https://img.shields.io/badge/RL_for_Video-magenta)
![organization](https://img.shields.io/badge/Tsinghua_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://archernsy.github.io/CohereWorld/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**为交互式视频世界模型设计 RL 后训练的三级奖励框架：动作与画质奖励之上叠加跨动作分支一致性奖励和长时程闭环一致性奖励，并给出 125 到 381 帧三档时长的 CohereBench；381 帧下动作准确率从 33.84% 升到 47.80%。**</p>

+ **DiffusionPOND: Scalable and Online Reinforcement Learning for Few-step Diffusion Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.03-blue)](https://arxiv.org/abs/2612.03900)
![architecture](https://img.shields.io/badge/DiffusionPOND_Distribution_Matching-red)
![task](https://img.shields.io/badge/RL_for_Diffusion-magenta)
![organization](https://img.shields.io/badge/Zhejiang_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://zhenglin-cheng.com/diffusion_pond)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出只依赖黑盒奖励的少步扩散在线 RL：把演进策略的 rollout 分为正负分布，让在线与负分布的混合匹配正目标，无需教师模型、奖励梯度或显式似然；图像 7 项指标中 6 项领先，Wan2.1 上 VBench 总分 84.25。**</p>

