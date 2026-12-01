<!-- direction: aigc_generation -->

+ **Scaling Mixture-of-Experts Image Generators with Better Representations**
[![paper](https://img.shields.io/badge/Arxiv_2611.41-blue)](https://arxiv.org/abs/2611.41781)
![architecture](https://img.shields.io/badge/Repr_MoE-red)
![task](https://img.shields.io/badge/Image_Generation-magenta)
![organization](https://img.shields.io/badge/NVIDIA-green)
[![project](https://img.shields.io/badge/project-blue)](https://research.nvidia.com/labs/amri/projects/repr-moe/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Repr-MoE 把预训练视觉表征引入稀疏混合专家图像生成器，ImageNet 256×256 上专家数从 256 扩到 1024 使无引导 FID 最多降 23%，80 epoch 达 1.32 与 0.98，11.2B 参数只激活 10% 仍在 GenEval 与 QBench 上比肩 latent 模型。**</p>

+ **Scene-Graph Steering for Video Diffusion Models**
[![paper](https://img.shields.io/badge/Arxiv_2611.37-blue)](https://arxiv.org/abs/2611.37241)
![architecture](https://img.shields.io/badge/Scene_Graph_Steering-red)
![task](https://img.shields.io/badge/Controllable_Generation-magenta)
![organization](https://img.shields.io/badge/Department_of_Computer_Science_University_of_Pisa-green)
[![project](https://img.shields.io/badge/project-blue)](https://lilf4p.github.io/graphsteer/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**GraphSteer 用场景图直接给交叉注意力里的每条空间关系打分，在 CogVideoX-5b 上把 T2V-CompBench 空间分从 0.545 提到 0.631、逐边准确率从 0.225 提到 0.392，并零样本迁移到 Wan2.2 与 HunyuanVideo。**</p>

+ **Semantic Detour Flow: Pixel Diffusion that Decides Semantics First**
[![paper](https://img.shields.io/badge/Arxiv_2611.38-blue)](https://arxiv.org/abs/2611.38522)
![architecture](https://img.shields.io/badge/Semantic_Detour_Flow-red)
![task](https://img.shields.io/badge/Flow_Matching-magenta)
![organization](https://img.shields.io/badge/Rutgers_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/quandao10/detour-flow)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Detour 让像素流在高噪段先走冻结 DINOv2 特征、低噪段再回到像素，同网络 20 epoch 把 ImageNet FID-10k 从 92.8 降到 38.8，FID-50k 达 1.43 与 1.59，3.3B 模型在 1024 分辨率拿到 GenEval 0.88。**</p>

+ **Rethinking On-Policy Distillation in Diffusion Models: Phenomenology and Insights**
[![paper](https://img.shields.io/badge/Arxiv_2611.39-blue)](https://arxiv.org/abs/2611.39838)
![architecture](https://img.shields.io/badge/Prefix_OnPolicy_Distillation-red)
![task](https://img.shields.io/badge/Diffusion_Distillation-magenta)
![organization](https://img.shields.io/badge/National_University_of_Singapore-green)
[![project](https://img.shields.io/badge/project-blue)](https://worldbench.github.io/Rethinking-OPD-DM/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**PrefixOPD 依据轨迹动态重新安排在策略蒸馏的查询时机，编辑前向跳过 81.8%、主动训练时间减少 44.5%，同时文生图提升 3.7%、八路编辑提升 9.3%、三路编辑诊断提升 15.5%，等算力下最高领先基线 17.4%。**</p>

+ **Memento: Long-Horizon Reasoning in Video Generation by Writing States into Pixels**
[![paper](https://img.shields.io/badge/Arxiv_2611.40-blue)](https://arxiv.org/abs/2611.40215)
![architecture](https://img.shields.io/badge/Memento_Visible_Cache-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/Rice_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Memento 把过程状态写进画面并按短程多趟生成视频，在六个程序生成推理任务上把 horizon 4 的成功率从 0.16 提到 0.66，horizon 8 仍保留 0.54 而单次生成只剩 0.07，且缓存与多趟缺一不可。**</p>

+ **KLI-Quant: Task-Sensitive W4A4 Quantization for Diffusion Models via Decoupled Activation and Weight Error Control**
[![paper](https://img.shields.io/badge/Arxiv_2611.40-blue)](https://arxiv.org/abs/2611.40827)
![architecture](https://img.shields.io/badge/Decoupled_Error_Quant-red)
![task](https://img.shields.io/badge/Video_Acceleration-magenta)
![organization](https://img.shields.io/badge/The_University_of_Hong_Kong-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**KLI-Quant 为扩散模型做 W4A4 后训练量化，把校准目标换成去噪步输出误差并按激活误差分配低秩旁路，在 MiniMax-H3 上取得 3.12 倍 GEMM 与 1.93 倍端到端加速，LPIPS 比最强基线再降 4.7–10.8%。**</p>

+ **Semantic Delta Tokens for Autoregressive Video Generation**
[![paper](https://img.shields.io/badge/Arxiv_2611.40-blue)](https://arxiv.org/abs/2611.40891)
![architecture](https://img.shields.io/badge/Semantic_Delta_Tokens-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/Nanyang_Technological_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DeTAR 用语义 delta token 解耦自回归推理与扩散渲染，每 chunk 仅 32 个 token，比 480p 帧的约 1,500 个 SigLIP token 少约 50 倍，VBench-Long 33 帧 0.620、121 帧 0.480，物理 IQ 分数 48.1。**</p>

+ **Training-free steering of video diffusion models for functional object interaction**
[![paper](https://img.shields.io/badge/Arxiv_2611.41-blue)](https://arxiv.org/abs/2611.41195)
![architecture](https://img.shields.io/badge/Motion_Head_Steering-red)
![task](https://img.shields.io/badge/Controllable_Generation-magenta)
![organization](https://img.shields.io/badge/Fondazione_Bruno_Kessler-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Steer2Flow 无需训练，在去噪 15% 处读取运动注意力头判断目标是否移动及方向，再以潜空间锁只放开目标物体，在含 178 个交互的 FunFlow 上把整图 3D 物体流 F1 从 13.4 提到 27.3。**</p>

+ **Mixture of Looped Modalities**
[![paper](https://img.shields.io/badge/Arxiv_2611.41-blue)](https://arxiv.org/abs/2611.41582)
![architecture](https://img.shields.io/badge/Mixture_Of_Looped_Modalities-red)
![task](https://img.shields.io/badge/Image_Generation-magenta)
![organization](https://img.shields.io/badge/VISLab-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MoLo 用每个模态各自的核心与各自的循环深度解耦多模态，188M 可训练参数在五个提示跟随基准上平均 66.1 分，高于 15 个已发表文生图模型中的 13 个，参数量不到它们的 3%。**</p>

+ **Less Noise, More Motion: Revisiting Human Motion Diffusion**
[![paper](https://img.shields.io/badge/Arxiv_2611.38-blue)](https://arxiv.org/abs/2611.38246)
![architecture](https://img.shields.io/badge/Clean_Motion_Prediction-red)
![task](https://img.shields.io/badge/Motion_Generation-magenta)
![organization](https://img.shields.io/badge/University_of_British_Columbia-green)
[![project](https://img.shields.io/badge/project-blue)](https://setarehc.github.io/LessNoiseMoreMotion/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**该文系统比较人体运动扩散的九种预测目标与损失组合，发现干净运动预测最优：HumanML3D 上 FID 0.087、Jerk 62.4，而基线为 0.134 与 103.4，配合 logit-normal 与 Euler 采样可少三到四倍网络评估。**</p>

+ **Geometric Decomposition of Generative Feature Shift with an Application to Classifier-Free Guidance Scheduling**
[![paper](https://img.shields.io/badge/Arxiv_2611.36-blue)](https://arxiv.org/abs/2611.36791)
![architecture](https://img.shields.io/badge/BW_Energy_Decomposition-red)
![task](https://img.shields.io/badge/Diffusion_Model-magenta)
![organization](https://img.shields.io/badge/Department_of_Electrical_and_Computer_Engineering_University_of_Waterloo-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/jihyoungyi/bw-geometry)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文把特征二阶矩的 Bures-Wasserstein 距离平方精确分解为谱能量与组织能量，二者相加即距离，据此在 CIFAR-10 上把留出 Brier 误差降低 16.6%，并指导 SDXL 引导时刻使目标类别检出率从 43.9% 升到 68.2%。**</p>

+ **Give Me a Brake! Bridging Implicit and Explicit Energy Landscapes with Conformal Equilibrium Matching**
[![paper](https://img.shields.io/badge/Arxiv_2611.36-blue)](https://arxiv.org/abs/2611.36846)
![architecture](https://img.shields.io/badge/Conformal_Equilibrium_Matching-red)
![task](https://img.shields.io/badge/Diffusion_Model-magenta)
![organization](https://img.shields.io/badge/Graduate_School_of_Information_Science_and_Technology_The_University_of_Osaka-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CEqM 把平衡匹配的能量场分解为 m∇E，用标量增益头补上梯度场缺失的旋转自由度，EqM-B/4 上 FID 从 EqM-E 的 60.18 与隐式 EqM 的 59.00 降到 46.07，同时保住显式能量的分布外检测能力。**</p>

<!-- direction: aigc_editing -->

+ **FCEdit: Frequency-Calibrated Endpoint Correction for Source-Consistent Inversion-Free Flow Editing**
[![paper](https://img.shields.io/badge/Arxiv_2611.37-blue)](https://arxiv.org/abs/2611.37258)
![architecture](https://img.shields.io/badge/Frequency_Calibrated_Endpoint_Correction-red)
![task](https://img.shields.io/badge/Image_Editing-magenta)
![organization](https://img.shields.io/badge/Sookmyung_Womens_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**FCEdit 用闭式 Wiener 增益在时间与频率两个维度校准无反演编辑的端点校正，在 PIE-Bench 上相对最强基线把背景 LPIPS 再降 12%、结构距离从 23.45 降到 10.14，人评语义与总体偏好均排第一。**</p>

<!-- direction: aigc_rl -->

+ **One Worse Image Flips the Winner: Candidate-Set Sensitivity of Multimodal Judges and Swap-Pair Rewards for Image Generation**
[![paper](https://img.shields.io/badge/Arxiv_2611.38-blue)](https://arxiv.org/abs/2611.38264)
![architecture](https://img.shields.io/badge/Swap_Pair_Judge-red)
![task](https://img.shields.io/badge/Best_of_N-magenta)
![organization](https://img.shields.io/badge/University_of_Southern_California-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文发现给多模态裁判多塞一张弱图就能改写 listwise 获胜者，五个开源裁判上比对照多翻转 22–31 个百分点；Swap-Pair 逐对正反询问加覆盖剪枝后，best-of-8 拿到可达 HPSv2.1 增益的 64.2%。**</p>

+ **VaRL: Value-assisted Reinforcement Learning for Diffusion Post-Training**
[![paper](https://img.shields.io/badge/Arxiv_2611.40-blue)](https://arxiv.org/abs/2611.40610)
![architecture](https://img.shields.io/badge/Value_Assisted_Endpoint_Distillation-red)
![task](https://img.shields.io/badge/RL_for_Diffusion-magenta)
![organization](https://img.shields.io/badge/HKU-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**VaRL 用学生端点预测逼近策略剩余去噪轨迹并把奖励梯度接回单步更新，在 FLUX.1-dev 上把 HPSv2.1 提到 0.4229、GenEval 提到 78.58，视频侧 GSB 提升 44.33% 与 33.33%，权重对半平均还能直接得到少步模型。**</p>

