<!-- direction: aigc_generation -->

+ **Spectral Tracing for Fast Diffusion**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12113)
![architecture](https://img.shields.io/badge/Spectral_Tracing_Sampler-red)
![task](https://img.shields.io/badge/Diffusion_Model-magenta)
![organization](https://img.shields.io/badge/Stanford_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://bchao1.github.io/spectral-tracing/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出训练无关的频谱追踪采样器，按每个样本自身的频谱前沿在线推断何时该升分辨率，在 FLUX.2 的 2048 平方上比全分辨率采样快 4.7 倍且画质相当。**</p>

+ **StripeAttn: Continuous Temporal Stripes for Training-Free Sparse Attention in Joint Audio-Video Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12344)
![architecture](https://img.shields.io/badge/StripeAttn_Sparse_Attention-red)
![task](https://img.shields.io/badge/Video_Acceleration-magenta)
![organization](https://img.shields.io/badge/The_Hong_Kong_University_of_Science_and_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**面向联合音视频生成的免训练稀疏注意力，只稀疏视频 token 之间的注意力而保持文本与音频精确，端到端提速 1.767 倍，VBench 总分从 80.74% 升到 82.21%。**</p>

+ **TASC: Sparse Attention for Video Diffusion with User-Specified Speedup Targets**
[![paper](https://img.shields.io/badge/Arxiv_2612.09-blue)](https://arxiv.org/abs/2612.09221)
![architecture](https://img.shields.io/badge/TASC_Adaptive_Attention_Budgeting-red)
![task](https://img.shields.io/badge/Video_Acceleration-magenta)
![organization](https://img.shields.io/badge/University_of_Southern_California-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出加速目标引导的自适应注意力预算框架，用标定运行时模型把期望加速换算为稀疏度，注意力计算最多减少 74.4 倍，实测加速与请求值的平均绝对偏差仅 1.48%。**</p>

+ **MiniMax-H3 on Ascend NPUs: Comprehensive Optimization for Efficient Deployment**
[![paper](https://img.shields.io/badge/Arxiv_2612.09-blue)](https://arxiv.org/abs/2612.09934)
![architecture](https://img.shields.io/badge/Ascend_H3_Full_Stack_Inference-red)
![task](https://img.shields.io/badge/Video_Acceleration-magenta)
![organization](https://img.shields.io/badge/School_of_Artificial_Intelligence_Shanghai_Jiao_Tong_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**面向昇腾 NPU 的 MiniMax-H3 全栈部署优化，重写稀疏注意力 kernel 并引入跨分辨率分布匹配蒸馏与细节修复机制，在单张 Ascend 910B 上对 345 帧视频取得 66.3 倍提速。**</p>

+ **Source Motion Forcing for Trajectory-Consistent Causal Video Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.10-blue)](https://arxiv.org/abs/2612.10325)
![architecture](https://img.shields.io/badge/Source_Motion_Forcing-red)
![task](https://img.shields.io/badge/Motion_Generation-magenta)
![organization](https://img.shields.io/badge/Tsinghua_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出源运动强制：在中间 clean-history 物体 token 上加训练期位移回归头，为写 KV 缓存的状态补上直接运动监督，零推理开销地把抛物线测试精度从 37.99% 提升到 48.32%。**</p>

+ **Coarse-to-Sparse Diffusion for Efficient Image and Video Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.10-blue)](https://arxiv.org/abs/2612.10446)
![architecture](https://img.shields.io/badge/Coarse_To_Sparse_Diffusion-red)
![task](https://img.shields.io/badge/Diffusion_Model-magenta)
![organization](https://img.shields.io/badge/Stanford_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://weiweiwu007.github.io/c2s/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出粗到稀疏扩散框架，用模型功率谱自动决定分辨率与注意力稀疏度调度，免训练把图像加速最高 12.8 倍、视频 7.6 倍，配合少步蒸馏总加速可达 86.6 倍。**</p>

+ **LynnReal-Omni 2.0: Scaling Agentic Multimodal Video Models with a Director LLM for 1080p Film Production and World Interaction**
[![paper](https://img.shields.io/badge/Arxiv_2612.11-blue)](https://arxiv.org/abs/2612.11071)
![architecture](https://img.shields.io/badge/LynnReal_Omni_2_0-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/LynnReal_AI-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出智能体多模态视频框架，由 27B 导演 LLM 统筹分镜与工具调用、32B 与 27B 扩散模型负责渲染，训练约 190 TB 数据，在 432 个 WorldDraft 条件下综合分 66.81 排名第一。**</p>

+ **MetroMesh: City Mesh Generation from Sparse Aerial Views via Geometry-Anchored Masked Voxel Completion**
[![paper](https://img.shields.io/badge/Arxiv_2612.13-blue)](https://arxiv.org/abs/2612.13005)
![architecture](https://img.shields.io/badge/Masked_Voxel_Completion-red)
![task](https://img.shields.io/badge/3D_Generation-magenta)
![organization](https://img.shields.io/badge/KAIST_AI-green)
[![project](https://img.shields.io/badge/project-blue)](https://metro-mesh.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把三维生成先验引入城市网格生成，用掩码体素补全补全高楼背后的未观测区域，每平方公里仅需 1,324 张航拍图即可在未见过城市上把 Chamfer 距离降低 26% 到 66%。**</p>

+ **Improving Hybrid Attention for Efficient Autoregressive Video Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.13-blue)](https://arxiv.org/abs/2612.13428)
![architecture](https://img.shields.io/badge/Video_Hybrid_Attention-red)
![task](https://img.shields.io/badge/Video_Acceleration-magenta)
![organization](https://img.shields.io/badge/HKUST-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**改进自回归视频生成的混合注意力，用重叠局部窗口加多帧联合记忆更新替代逐帧写入，并以全网络特征对齐做离散层选择，在 921 帧下加速 2.14 倍、峰值显存下降 51.7%。**</p>

+ **Program2Video: Visual Programs as a Unified Vocabulary for Controllable Video Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.13-blue)](https://arxiv.org/abs/2612.13678)
![architecture](https://img.shields.io/badge/Visual_Program_DSL_Compiler-red)
![task](https://img.shields.io/badge/Controllable_Generation-magenta)
![organization](https://img.shields.io/badge/Adobe_Research-green)
[![project](https://img.shields.io/badge/project-blue)](https://program2video.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出以 DSL 视觉程序作为统一控制词表，用编译器计算运动并光栅化成可编辑的控制视频，微调预训练视频扩散模型后，在 Physics-IQ Verified 上让 Wan 2.2 提升 12 分。**</p>

<!-- direction: aigc_editing -->

+ **Fantastic Tokens and Where to Edit Them: Fast, Faithful Editing with Sparse Edit Maps**
[![paper](https://img.shields.io/badge/Arxiv_2612.11-blue)](https://arxiv.org/abs/2612.11698)
![architecture](https://img.shields.io/badge/Revelio_Sparse_Edit_Map-red)
![task](https://img.shields.io/badge/Image_Editing-magenta)
![organization](https://img.shields.io/badge/University_of_Illinois_Urbana-Champaign-green)
[![project](https://img.shields.io/badge/project-blue)](https://chih-hao-lin.github.io/revelio-page/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出只重生成该变 token 的局部编辑器：先单步预测稀疏编辑图，再仅对被标记 token 去噪、其余从输入复制，图像与视频编辑的扩散计算减少 2.8 到 3.9 倍且未编辑区不变。**</p>

+ **Loxi-Edit: Real-Time Reference-Guided Character Replacement for Live Video Streams**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12697)
![architecture](https://img.shields.io/badge/Loxi_Edit_Dual_Stream_Attention-red)
![task](https://img.shields.io/badge/Video_Editing-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![project](https://img.shields.io/badge/project-blue)](https://soul-ailab.github.io/Loxi-Edit)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**面向直播流的参考图角色替换模型，用双流非对称注意力只读时间对齐的驱动帧，四张 RTX PRO 6000 上 480 乘 832 稳定 41 FPS、每帧稳态延迟 397 毫秒。**</p>

<!-- direction: aigc_rl -->

+ **R-OPSD: Realizable On-Policy Self-Distillation for Diffusion Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.09-blue)](https://arxiv.org/abs/2612.09044)
![architecture](https://img.shields.io/badge/Realizable_On_Policy_Self_Distillation-red)
![task](https://img.shields.io/badge/RL_for_Diffusion-magenta)
![organization](https://img.shields.io/badge/Adobe-green)
[![project](https://img.shields.io/badge/project-blue)](https://r-opsd.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**揭示扩散模型奖励微调中的 reward hacking：用基座模型后验协方差为奖励梯度定价来得到可实现方向，PickScore 上被 hack 图像占比从 51% 降到 30%，代价是每次更新多花 16% 时间。**</p>

+ **JELLO: Learning to Loop Diffusion Transformers for Reward Alignment**
[![paper](https://img.shields.io/badge/Arxiv_2612.09-blue)](https://arxiv.org/abs/2612.09015)
![architecture](https://img.shields.io/badge/JELLO_Learned_Loop_Schedule-red)
![task](https://img.shields.io/badge/Preference_Optimization_Visual-magenta)
![organization](https://img.shields.io/badge/Vamana_AI-green)
[![project](https://img.shields.io/badge/project-blue)](https://jello-diffusion.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用拉马克式进化搜索联合学习 DiT 的循环调度与适配器权重来对齐人类偏好，在 Scale-RAE DiT-9.8B 上 DPG-Bench 得 83.85 分而推理算力少 75%，并零样本迁移到视频生成。**</p>

+ **Recover, Then Reinforce: Post-Training Distilled World Models for Long-Horizon Interaction**
[![paper](https://img.shields.io/badge/Arxiv_2612.09-blue)](https://arxiv.org/abs/2612.09450)
![architecture](https://img.shields.io/badge/Recover_Then_Reinforce_DAVPO-red)
![task](https://img.shields.io/badge/RL_for_Video-magenta)
![organization](https://img.shields.io/badge/Decart.ai-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出先恢复后强化的两阶段后训练框架，用教师任务向量让蒸馏生成器重新可达成功交互，再以双时间尺度优势强化，在三种交互场景把轨迹误差分别降低 73.6%、67.8% 与 21.3%。**</p>

