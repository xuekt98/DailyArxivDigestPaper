<!-- direction: aigc_generation -->

+ **SANA-Video 2.5: Scaling Hybrid Linear Attention for Efficient Audio-Video Generation**
[![paper](https://img.shields.io/badge/Arxiv_2611.37-blue)](https://arxiv.org/abs/2611.37711)
![architecture](https://img.shields.io/badge/SANA_Video_25_Linear_Attention-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/NVIDIA-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SANA-Video 2.5 把混合线性注意力扩到 16B，4 步学生在单张 GB200 上 2.9 秒生成 5 秒 768p 带声音频，比 50 步教师快约 45 倍，HPSv3 还反超教师与少步 H3。**</p>

+ **CoSMo: A Compact Spectral Space of Body Motion in Video**
[![paper](https://img.shields.io/badge/Arxiv_2611.33-blue)](https://arxiv.org/abs/2611.33296)
![architecture](https://img.shields.io/badge/CoSMo_Spectral_Motion_Code-red)
![task](https://img.shields.io/badge/Motion_Generation-magenta)
![organization](https://img.shields.io/badge/Simon_Fraser_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CoSMo 用固定 DCT 时域基把 DINOv2 特征变化压成 384 个数，动作代码长度固定、与片段长度无关；用户研究中迁移首选率 59%，明显高于逐帧表示 DisMo 的 30%。**</p>

+ **VersionGS: Compact and Motion-Robust Dynamic Gaussian Splatting via Versioned Gaussians**
[![paper](https://img.shields.io/badge/Arxiv_2611.33-blue)](https://arxiv.org/abs/2611.33374)
![architecture](https://img.shields.io/badge/VersionGS_Versioned_Gaussian_Dict-red)
![task](https://img.shields.io/badge/4D_Reconstruction-magenta)
![organization](https://img.shields.io/badge/Purdue_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**VersionGS 不再把时间变化建模成时间函数，而是直接存每帧高斯版本：DanceNet3D 快速舞蹈前景 PSNR 25.90 dB，比最强基线高 2.7 dB，存储比 TAD-GS 少 6.0 倍。**</p>

+ **VivaWorld: Long-Horizon Video World Model With Compositional 3D Priors**
[![paper](https://img.shields.io/badge/Arxiv_2611.33-blue)](https://arxiv.org/abs/2611.33591)
![architecture](https://img.shields.io/badge/VivaWorld_Compositional_3D_Priors-red)
![task](https://img.shields.io/badge/Controllable_Generation-magenta)
![organization](https://img.shields.io/badge/NVIDIA-green)
[![project](https://img.shields.io/badge/project-blue)](https://research.nvidia.com/labs/sil/projects/vivaworld/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**VivaWorld 用点云加生成纹理网格的混合 3D 表示驱动长视频生成，1000 帧长视频上 PSNR 13.92、相机控制分 79.51，远超次优基线的 65.09。**</p>

+ **L2P-DMD: Latent-Space Supervision for Distilling Few-Step Pixel Diffusion**
[![paper](https://img.shields.io/badge/Arxiv_2611.35-blue)](https://arxiv.org/abs/2611.35112)
![architecture](https://img.shields.io/badge/L2P_DMD_Latent_Pixel_Distillation-red)
![task](https://img.shields.io/badge/Diffusion_Distillation-magenta)
![organization](https://img.shields.io/badge/Adobe-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**L2P-DMD 用潜空间教师加在线潜空间评论家经冻结编码器监督像素学生，ImageNet-256 一步 FID 从 9.43 降到 7.15、收敛快约 2 倍，迁移到 0.39B DreamLite 后 HPSv3 达 14.77。**</p>

+ **MeshAxiom: An Agent-Native 3D Foundation Stack for Programmable Worlds**
[![paper](https://img.shields.io/badge/Arxiv_2611.36-blue)](https://arxiv.org/abs/2611.36484)
![architecture](https://img.shields.io/badge/MeshAxiom_Base_LowPoly_Mesh-red)
![task](https://img.shields.io/badge/3D_Generation-magenta)
![organization](https://img.shields.io/badge/Alaya_Lab-green)
[![project](https://img.shields.io/badge/project-blue)](https://alaya-lab.github.io/MeshAxiom/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MeshAxiom 让模型从单张图按面数预算直接吐显式低模，2K/4K/8K 请求平均落 1978/4188/8837 面，4K 预算单张 H200 中位 6.7 秒，代理导出装配少用 2%–32% 的 token。**</p>

+ **GenAV-1.5M: Scaling In-the-Wild Audio-Visual Data for Generation**
[![paper](https://img.shields.io/badge/Arxiv_2611.36-blue)](https://arxiv.org/abs/2611.36699)
![architecture](https://img.shields.io/badge/GenAV_1_5M_Curation_Pipeline-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/The_University_of_Texas_at_Dallas-green)
[![project](https://img.shields.io/badge/project-blue)](https://sakshamsingh1.github.io/genav)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**GenAV-1.5M 发布 154 万条野外音视频片段、覆盖 182 个声源类别，配合零样本过滤、语音音乐抑制与联合对应校验，V2A 的 FAD 从 13.85 降到 7.88。**</p>

+ **DiT2MoE: Learnable Non-Exclusive MoEfication for Diffusion Transformers**
[![paper](https://img.shields.io/badge/Arxiv_2611.38-blue)](https://arxiv.org/abs/2611.38039)
![architecture](https://img.shields.io/badge/DiT2MoE_NonExclusive_MoEfication-red)
![task](https://img.shields.io/badge/Diffusion_Model-magenta)
![organization](https://img.shields.io/badge/Tsinghua_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DiT2MoE 用两阶段纯提示蒸馏把稠密 FFN 转成可学习的非独占 MoE，Qwen-Image-2512 上每 token 只激活 37.5% 的 FFN 权重，却保住稠密模型 94.9%–99.8% 的分数。**</p>

+ **ArtTet: Watertight Part Meshes of Articulated Objects from Rigid-Body Rules and Partitioned Marching Tetrahedra**
[![paper](https://img.shields.io/badge/Arxiv_2611.33-blue)](https://arxiv.org/abs/2611.33382)
![architecture](https://img.shields.io/badge/ArtTet_Partitioned_Marching_Tets-red)
![task](https://img.shields.io/badge/4D_Reconstruction-magenta)
![organization](https://img.shields.io/badge/University_of_California_San_Diego-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ArtTet 用带关节的四面体划分重建刚体部件，输出每部件一个封闭且互不重叠的网格；Articulate-100 上轴向误差 7.78 度、移动件 Chamfer 65.14 mm，均为无掩码方法最优。**</p>

+ **DeltaRAE: Derivative Tokenization for Long Video Generation**
[![paper](https://img.shields.io/badge/Arxiv_2611.33-blue)](https://arxiv.org/abs/2611.33886)
![architecture](https://img.shields.io/badge/DeltaRAE_Derivative_Tokenization-red)
![task](https://img.shields.io/badge/Tokenizer_Compression-magenta)
![organization](https://img.shields.io/badge/Google-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DeltaRAE 用导数式 tokenization 压缩视频：锚帧给全量 token、其余帧只给少量差分 token，一分钟视频仅 19584 个 token（稠密的 1/18.8），16 帧 tokenizer GFLOPs 降约一半。**</p>

<!-- direction: aigc_editing -->

+ **Recovering What Matters, Transferring Only What Is Reliable: Toward Precise Reference-Based Super-Resolution**
[![paper](https://img.shields.io/badge/Arxiv_2611.33-blue)](https://arxiv.org/abs/2611.33455)
![architecture](https://img.shields.io/badge/PreciseRef_Asymmetric_Twin_Attention-red)
![task](https://img.shields.io/badge/Identity_Preservation-magenta)
![organization](https://img.shields.io/badge/Shanghai_Jiao_Tong_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**PreciseRef 用非对称双注意力把目标图与参考图放进同一注意力空间，再用双尺度门控滤掉错误对应，VeriRef 上字符准确率 85.6%、条码精确解码 76.3%，基线仅 17.4% 与 0%。**</p>

+ **UltraEdit: Text-Guided Editing with Adaptive Coupling**
[![paper](https://img.shields.io/badge/Arxiv_2611.35-blue)](https://arxiv.org/abs/2611.35262)
![architecture](https://img.shields.io/badge/UltraEdit_Adaptive_Coupling-red)
![task](https://img.shields.io/badge/Instruction_Editing-magenta)
![organization](https://img.shields.io/badge/Northeastern_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**UltraEdit 给出免训练、免反演的文本引导编辑：编辑区内外用不同起噪时刻与参考路径耦合，SPRITE 基准 491 条结构性编辑成功 78.0%，FlowEdit 仅 50.1%。**</p>

+ **StyleID++: Position-Decoupled and Structure-Coherent Style Retrieval across Diffusion Architectures**
[![paper](https://img.shields.io/badge/Arxiv_2611.33-blue)](https://arxiv.org/abs/2611.33323)
![architecture](https://img.shields.io/badge/StyleIDpp_Position_Decoupled_Retrieval-red)
![task](https://img.shields.io/badge/Style_Transfer-magenta)
![organization](https://img.shields.io/badge/University_of_Tsukuba-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**StyleID++ 指出免训练风格注入的跨图位置泄漏：SDXL 与 FLUX 基线的坐标-质心相关高达 0.7987 与 0.7727，用位置解耦与亲和一致性正则后 ArtFID 取得最优 20.894。**</p>

+ **LayoutRecall: Preserving Appearance in Multi-Round 3D Layout-Controlled Image Editing**
[![paper](https://img.shields.io/badge/Arxiv_2611.33-blue)](https://arxiv.org/abs/2611.33885)
![architecture](https://img.shields.io/badge/LayoutRecall_Box_Surface_Memory-red)
![task](https://img.shields.io/badge/Layout_Control-magenta)
![organization](https://img.shields.io/badge/University_of_California_San_Diego-green)
[![project](https://img.shields.io/badge/project-blue)](https://ykchizs.github.io/layoutrecall.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**LayoutRecall 把图像 latent 存进 3D 盒表面并按物体局部坐标检索，多轮编辑里相机回访 PSNR 23.75、物体自身相似度 0.733，远高于 FreqEdit 的 15.14 与 0.596。**</p>

+ **SIA: Selective Image Analogy**
[![paper](https://img.shields.io/badge/Arxiv_2611.33-blue)](https://arxiv.org/abs/2611.33894)
![architecture](https://img.shields.io/badge/SIA_Token_Gated_Suppression-red)
![task](https://img.shields.io/badge/Image_Editing-magenta)
![organization](https://img.shields.io/badge/Simon_Fraser_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://selective-image-analogy.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SIA 提出选择性图像类比：同一对示例可含多个编辑，用户在推理时挑选要迁移的部分，靠 token 门控 LoRA 与概念抑制向量实现，保留编辑准确率 8.01 优于基线 7.24。**</p>

<!-- direction: aigc_rl -->

+ **Aligning Physical Reasoning and Video Generation via Coupled Reinforcement Learning**
[![paper](https://img.shields.io/badge/Arxiv_2611.36-blue)](https://arxiv.org/abs/2611.36916)
![architecture](https://img.shields.io/badge/CoDance_Coupled_Policy_Optimization-red)
![task](https://img.shields.io/badge/RL_for_Video-magenta)
![organization](https://img.shields.io/badge/Shanghai_Jiao_Tong_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CoDance 用共享物理反馈把视觉语言推理器与流式视频生成器做耦合强化学习，Physics-IQ Verified 得分 48.3（基座 34.8），冻结视频模型后闭环规划成功率从 14.0% 升到 41.5%。**</p>

+ **RefMix: Expanding Endpoint Proposals for Diversity-Preserving Reward Fine-Tuning**
[![paper](https://img.shields.io/badge/Arxiv_2611.33-blue)](https://arxiv.org/abs/2611.33957)
![architecture](https://img.shields.io/badge/RefMix_Hybrid_Endpoint_Proposal-red)
![task](https://img.shields.io/badge/Reward_Weighted_Regression-magenta)
![organization](https://img.shields.io/badge/KAIST-green)
[![project](https://img.shields.io/badge/project-blue)](https://kjm981995.github.io/RefMix)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**RefMix 在在线前向匹配的早期高噪声步用参考模型注入替代端点，保住奖励微调中的视觉多样性：同等奖励下比 NFT 基线最多高 44.2%，GenEval 上奖励还从 0.822 升到 0.837。**</p>

+ **WorldInteract: Controllable Streaming Video Generation for Multi-Material Interactions**
[![paper](https://img.shields.io/badge/Arxiv_2611.34-blue)](https://arxiv.org/abs/2611.34730)
![architecture](https://img.shields.io/badge/WorldInteract_Velocity_Increment_Interface-red)
![task](https://img.shields.io/badge/RL_for_Flow_Matching-magenta)
![organization](https://img.shields.io/badge/University_of_British_Columbia-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**WorldInteract 把材料行为与接触响应拆开，用可验证物理奖励做 Material-Aware RL：Physics-IQ 验证协议 63.0（次优 48.0），真实图像推力成功率 90%、方向误差 5.2 度。**</p>

