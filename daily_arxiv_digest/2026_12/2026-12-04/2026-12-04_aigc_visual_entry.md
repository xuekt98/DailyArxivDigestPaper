<!-- direction: aigc_generation -->

+ **Harnessing Intact Semantic Representation for Discrete Visual Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.03-blue)](https://arxiv.org/abs/2612.03282)
![architecture](https://img.shields.io/badge/Semantic_Guided_Discrete_Diffusion-red)
![task](https://img.shields.io/badge/Diffusion_Model-magenta)
![organization](https://img.shields.io/badge/State_Key_Laboratory_of_Human-Machine_Hybrid_Augmented_Intelligence_Institute_of_Artificial_Intelligence_and_Robotics_Xian_Jiaotong_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/yuemingPAN/IRD)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**IRD 用语义表征自条件机制补全离散扩散中被解掩丢弃的语义 token，在 ImageNet 256x256 类条件生成上取得 FID 1.17，为离散扩散方法最优，逼近领先连续扩散模型。**</p>

+ **The Montage Risk: Probing Emergent Semantic Harms in Text-to-Video Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.03-blue)](https://arxiv.org/abs/2612.03512)
![architecture](https://img.shields.io/badge/Transition_Aware_Semantic_Bias_Detector-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/School_of_Information_Management_Wuhan_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文借鉴电影蒙太奇理论定义「蒙太奇风险」：局部无害片段按时序拼接会涌现全局有害语义，六个主流 T2V 模型均明显受影响，传统文本与帧级检测器基本失效，问题出在时序而非单帧。**</p>

+ **Complete3D: Unified 3D Scene Reconstruction and Completion**
[![paper](https://img.shields.io/badge/Arxiv_2612.03-blue)](https://arxiv.org/abs/2612.03578)
![architecture](https://img.shields.io/badge/Complete3D_Unified_Scene_Completion-red)
![task](https://img.shields.io/badge/Scene_Generation-magenta)
![organization](https://img.shields.io/badge/University_of_Illinois_at_Urbana-Champaign-green)
[![project](https://img.shields.io/badge/project-blue)](https://complete-3d.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Complete3D 把 3D 场景重建与补全统一进一个生成式框架，用空间对齐的多模态证据区分观测面与未知区域，在 ScanNet++ 和 Replica 上同时改善几何保真与未观测区召回。**</p>

+ **What Survives the Noise? Latent Diagnostics and Target-Aware Noising**
[![paper](https://img.shields.io/badge/Arxiv_2612.03-blue)](https://arxiv.org/abs/2612.03758)
![architecture](https://img.shields.io/badge/Target_Aware_Noising_VAE-red)
![task](https://img.shields.io/badge/Tokenizer_Compression-magenta)
![organization](https://img.shields.io/badge/Kandinsky_Lab-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**TAN-VAE 用目标感知加噪替代共享噪声：对语义对齐分支施加强加噪、对细节重建分支施加轻加噪，在相同 DiT 训练预算下同时提升提示跟随与最终生成画质。**</p>

+ **BLIP-3D: Fully Open Recipe and Data for Unified Text-to-3D and Image-to-3D Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.04-blue)](https://arxiv.org/abs/2612.04855)
![architecture](https://img.shields.io/badge/BLIP3D_Unified_3D_Generator-red)
![task](https://img.shields.io/badge/3D_Generation-magenta)
![organization](https://img.shields.io/badge/University_of_Washington-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/SalesforceAIResearch/BLIP-3D)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**BLIP-3D 用同一原生 3D 生成器统一文本、单图与多视图生成，配套开源 646K 真实与 482K 合成 3D 资产，在几何、七项材质指标与组合式属性绑定上全面超过开源基线。**</p>

+ **What to Cache for Consistent Autoregressive Video Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.04-blue)](https://arxiv.org/abs/2612.04959)
![architecture](https://img.shields.io/badge/SedimentKV_Middle_Cache_Policy-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/Philo_AI-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SedimentKV 指出自回归视频生成中被忽略的中间段 KV 实际承担连续视觉参照作用，用在线蓄水池加早期时间加权替代相似度筛选，在 240 秒长视频上一致性全面领先。**</p>

+ **Rethinking the Final Update: Recovering Quality in Few-Step Diffusion with Distilled Students**
[![paper](https://img.shields.io/badge/Arxiv_2612.05-blue)](https://arxiv.org/abs/2612.05142)
![architecture](https://img.shields.io/badge/Distilled_Student_Final_Update-red)
![task](https://img.shields.io/badge/Diffusion_Distillation-magenta)
![organization](https://img.shields.io/badge/Nanyang_Technological_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**S-Finish 保留教师前 N-1 步不动，只把少步采样的最后一次更新交给现成的蒸馏学生模型，在四个模型上提升 HPSv2.1，且无需训练也不增加网络前向次数。**</p>

+ **RadGB: Joint Radar-RGB Driving Video Generation, Rain or Shine**
[![paper](https://img.shields.io/badge/Arxiv_2612.05-blue)](https://arxiv.org/abs/2612.05501)
![architecture](https://img.shields.io/badge/RadGB_Joint_Sensor_Diffusion-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/Technion-green)
[![project](https://img.shields.io/badge/project-blue)](https://radgb.github.io)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**RadGB 用单个扩散模型从 3D 框、自车轨迹、文本或相机帧同时生成摄像头与雷达序列，让差能见度下的安全关键事件不再依赖画面，检测器 mAP 保持率显著高于级联基线。**</p>

+ **AnyFlow 2.0: Large-Scale Video Diffusion Distillation with Distributional Trajectory Regression**
[![paper](https://img.shields.io/badge/Arxiv_2612.05-blue)](https://arxiv.org/abs/2612.05524)
![architecture](https://img.shields.io/badge/Distributional_Trajectory_Regression-red)
![task](https://img.shields.io/badge/Diffusion_Distillation-magenta)
![organization](https://img.shields.io/badge/NVIDIA-green)
[![project](https://img.shields.io/badge/project-blue)](https://nvlabs.github.io/AnyFlow/2.0)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**AnyFlow 2.0 用分布式轨迹回归把轨迹监督与分布监督对齐到同一批 on-policy 学生状态，配参数化 fake score，在 5.6B 到 33B 模型上实现最好的免数据少步蒸馏。**</p>

<!-- direction: aigc_rl -->

+ **CodingDINO: Learning to Represent What We See as Code with Agentic Reinforcement Learning**
[![paper](https://img.shields.io/badge/Arxiv_2611.40-blue)](https://arxiv.org/abs/2611.40817)
![architecture](https://img.shields.io/badge/CodingDINO_Agentic_RL_Harness-red)
![task](https://img.shields.io/badge/Reward_Model_Image-magenta)
![organization](https://img.shields.io/badge/XPeng_Inc.-green)
[![project](https://img.shields.io/badge/project-blue)](https://skywalker-yqz.github.io/CodingDINO/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CodingDINO 让模型把图像与视频重写成 SVG、HTML、ThreeJS 或 Blender 程序，并用多轮 agentic RL 按渲染一致性与执行有效性自训练，在六个基准上追平前沿闭源模型。**</p>

+ **Xiaomi-Robotics-U1: Controllable Multi-View Generation and Editing for Embodied Intelligence**
[![paper](https://img.shields.io/badge/Arxiv_2612.01-blue)](https://arxiv.org/abs/2612.01730)
![architecture](https://img.shields.io/badge/Multi_View_Autoregressive_Editor-red)
![task](https://img.shields.io/badge/Reward_Model_Image-magenta)
![organization](https://img.shields.io/badge/Xiaomi_Robotics-green)
[![project](https://img.shields.io/badge/project-blue)](https://robotics.xiaomi.com/xiaomi-robotics-u1.html)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Xiaomi-Robotics-U1 是 34B 自回归多视图编辑模型，用 VLM 奖励 GRPO 与自蒸馏精修控制，其编辑观测可直接回灌机器人策略，显著提升分布外任务成功率。**</p>

+ **Code-based Image Generation: Benchmarking, Baselines, and Improved Rewards**
[![paper](https://img.shields.io/badge/Arxiv_2612.02-blue)](https://arxiv.org/abs/2612.02434)
![architecture](https://img.shields.io/badge/Pictor_Program_Image_Generator-red)
![task](https://img.shields.io/badge/GenEval-magenta)
![organization](https://img.shields.io/badge/Australian_National_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://codeimagegen.github.io)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**该文系统评测代码式图像生成，比较只看图、只看程序与图程序同看三种奖励输入，发现图加程序组合的奖励最好，并据此后训练出在 GenEval2 上超过教师混合的 Pictor-27B。**</p>

+ **Reward Fine-tuning of One-step Generators via Backward Drifting**
[![paper](https://img.shields.io/badge/Arxiv_2612.03-blue)](https://arxiv.org/abs/2612.03760)
![architecture](https://img.shields.io/badge/Backward_Drifting_JKO_Scheme-red)
![task](https://img.shields.io/badge/Reward_Weighted_Regression-magenta)
![organization](https://img.shields.io/badge/Sungkyunkwan_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Backward Drifting 用 Wasserstein 梯度流的后向 Euler 即 JKO 格式做一步生成器的奖励微调，任意步长都能稳定降能，在 SANA-Sprint 上把 GenEval 分数推到 0.86。**</p>

+ **Counterfactual First-Success Injection for Text-to-Image Diffusion RL**
[![paper](https://img.shields.io/badge/Arxiv_2612.05-blue)](https://arxiv.org/abs/2612.05897)
![architecture](https://img.shields.io/badge/Counterfactual_First_Success_Injection-red)
![task](https://img.shields.io/badge/RL_for_Diffusion-magenta)
![organization](https://img.shields.io/badge/Yonsei_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CoFI 针对组相对 RL 的零成功组问题，用反事实伙伴负提示生成首个成功样本并注入组内，训练后留出要求满足率 43.9%，优于 DiffusionNFT 的 39.8%。**</p>

