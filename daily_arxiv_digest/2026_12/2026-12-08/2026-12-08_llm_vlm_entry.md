<!-- direction: llm_core -->

+ **HarnessTax: How Much Does the Harness Matter for Coding Agents?**
[![paper](https://img.shields.io/badge/Arxiv_2612.05-blue)](https://arxiv.org/abs/2612.05657)
![architecture](https://img.shields.io/badge/Coding_Agent_Harness_Tax-red)
![task](https://img.shields.io/badge/Code_Agent-magenta)
![organization](https://img.shields.io/badge/University_of_California_Berkeley-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**系统对比八个模型、三个生产级 coding agent harness 与四个 benchmark，发现固定模型换 harness 几乎不改变成功率，却能带来最高 5.1 倍的成本差异，工具数与每轮重发上下文是主要开销来源。**</p>

+ **MFlashKV: LLM Model and Storage Infrastructure Co-Design for High-Performance Sparse Attention Serving**
[![paper](https://img.shields.io/badge/Arxiv_2612.09-blue)](https://arxiv.org/abs/2612.09588)
![architecture](https://img.shields.io/badge/MFlashKV_Model_Storage_Codesign-red)
![task](https://img.shields.io/badge/KV_Cache-magenta)
![organization](https://img.shields.io/badge/MiniMax-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把 KV 选择时机做成模型设计选择，用 2 层 lookahead 直接产出注意力所需索引，使 KV 全部落在 SSD 上仍保持 HBM 级吞吐，相比 Janus 输出吞吐 1.5–1.8 倍、每 token 延迟降 48–52%。**</p>

+ **Where the Answer Takes Shape: Shape-Change Peaks Mark Computational Boundaries in LLMs**
[![paper](https://img.shields.io/badge/Arxiv_2612.08-blue)](https://arxiv.org/abs/2612.08932)
![architecture](https://img.shields.io/badge/Shape_Change_Peak_Prior-red)
![task](https://img.shields.io/badge/Model_Editing-magenta)
![organization](https://img.shields.io/badge/The_Hong_Kong_University_of_Science_and_Technology-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/Bellafc/shape_peak/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用答案类质心的形状变化定位 LLM 的因果边界，六个指令微调模型上 81% 的被测边界落在 shape-change peak 的一层之内，可把定位因果层的搜索量从 27.9 层压到 3.8 层。**</p>

+ **Not All Tokens Deserve Equal Resolution: Score-Adaptive Indexing for Sparse Attention in Long-Context LLMs**
[![paper](https://img.shields.io/badge/Arxiv_2612.09-blue)](https://arxiv.org/abs/2612.09048)
![architecture](https://img.shields.io/badge/Scale_Adaptive_Hierarchical_Index-red)
![task](https://img.shields.io/badge/Sparse_Attention-magenta)
![organization](https://img.shields.io/badge/Université_Paris_Cité-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/amy-77/Scale)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**免训练的分层索引按 key 离散度自适应切分，同 chunk 数下把 Top-2,048 候选召回提高 0.32–2.37 个点，并在 128K 负载上把 TTFT 从 20.963 秒降到 13.120 秒。**</p>

+ **Nanolize Code with Agents**
[![paper](https://img.shields.io/badge/Arxiv_2612.10-blue)](https://arxiv.org/abs/2612.10354)
![architecture](https://img.shields.io/badge/Nanolize_Compact_Repo_Rewrite-red)
![task](https://img.shields.io/badge/Code_Generation-magenta)
![organization](https://img.shields.io/badge/NVIDIA_Research_Efficient_AI_Team_and_Singapore_Lab-green)
[![project](https://img.shields.io/badge/project-blue)](https://nvlabs.github.io/nanolize)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**让 agent 依据行为规格从零重写仓库并以冻结行为检查兜底，九个开源仓库 token 规模平均降 45.3% 且 715 条检查全过，下游 Detectron2 理解任务少用 36.5% token。**</p>

+ **Sillage: Fast Serving of Block-Diffusion Mixture-of-Experts Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.10-blue)](https://arxiv.org/abs/2612.10463)
![architecture](https://img.shields.io/badge/Sillage_Block_Diffusion_Serving-red)
![task](https://img.shields.io/badge/Inference_Efficiency-magenta)
![organization](https://img.shields.io/badge/Samsung_SDS-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用整步进单个 CUDA graph 的冻结感知引擎加每层一个常驻 EP megakernel 服务 block-diffusion MoE 模型，8×H100 上离线比 SGLang 快 1.9–4.2 倍，在线饱和请求率达 2.2–7.8 倍。**</p>

+ **When Do Agents Go Wrong: A Failure-Centric Evaluation of Agentic Systems**
[![paper](https://img.shields.io/badge/Arxiv_2612.10-blue)](https://arxiv.org/abs/2612.10794)
![architecture](https://img.shields.io/badge/Trajectory_Execution_Meta_Metrics-red)
![task](https://img.shields.io/badge/LLM_Evaluation-magenta)
![organization](https://img.shields.io/badge/Indian_Institute_of_Technology_Delhi-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把 agent 评估从最终成功率下沉到执行轨迹，用免参考的 TUE/PDD/RAC 三个元指标定位工具冗余、重规划与推理-动作脱耦，在 50 条 GAIA 轨迹上与专家判断的相关系数达 0.82 与 0.65。**</p>

+ **CrossReplay: Prefix Caching Across Hybrid Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.10-blue)](https://arxiv.org/abs/2612.10955)
![architecture](https://img.shields.io/badge/CrossReplay_Hybrid_Prefix_Caching-red)
![task](https://img.shields.io/badge/KV_Cache-magenta)
![organization](https://img.shields.io/badge/The_State_Key_Laboratory_of_Blockchain_and_Data_Security_Zhejiang_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**跨模型复用混合模型的内部状态：不在前缀边界存 checkpoint，而是迁移稀疏 hidden 锚点并按需重建递归缓存，Qwen3.5 4B 与 9B 之间的中位效用达到完整 prefill 的 98.8–99.8%。**</p>

<!-- direction: vlm_core -->

+ **Look Again, Then Trust: Question-Conditioned Zooming for Low-Resolution VLM Inference**
[![paper](https://img.shields.io/badge/Arxiv_2612.05-blue)](https://arxiv.org/abs/2612.05322)
![architecture](https://img.shields.io/badge/Question_Conditioned_Zooming-red)
![task](https://img.shields.io/badge/Test_Time_Adaptation-magenta)
![organization](https://img.shields.io/badge/Faculty_of_Computer_Science_and_Engineering_Ho_Chi_Minh_City_University_of_Technology_HCMUT-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**训练无关的问题条件放大在低分辨率那趟的注意力图上选区，把该区域全分辨率 token 追加进同一 KV cache，约为整图 0.45 倍时间；第二眼是否稳定比 confidence 更能预测答案与整图一致。**</p>

+ **Despa: Resolving Spatial Collapse in VLMs via Depth-Grounded Geometry**
[![paper](https://img.shields.io/badge/Arxiv_2612.09-blue)](https://arxiv.org/abs/2612.09691)
![architecture](https://img.shields.io/badge/Despa_Depth_Grounded_Geometry-red)
![task](https://img.shields.io/badge/Spatial_Reasoning-magenta)
![organization](https://img.shields.io/badge/Shanghai_Jiao_Tong_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**指出 VLM 度量空间推理不力源于自注意力里两条几何入口都是 2D 的，用 GPE 与 DoPE 注入深度几何，4B 的 Despa-4B 在 2,051 题的 SpaBench 上比 Qwen3-VL-235B-A22B 高 27.9 个点。**</p>

+ **Revealing Object Localization Mechanisms via Implicit Coordinates and Scale in LVLMs**
[![paper](https://img.shields.io/badge/Arxiv_2612.10-blue)](https://arxiv.org/abs/2612.10504)
![architecture](https://img.shields.io/badge/Implicit_Visual_Coordinates-red)
![task](https://img.shields.io/badge/Visual_Grounding-magenta)
![organization](https://img.shields.io/badge/School_of_Computer_Science_Wuhan_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/sunzc-sunny/IVC-Prune-Plus)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**定位与尺度走两条独立通路：位置由稀疏隐式视觉坐标 token 承载，尺度由视觉编码器绝对位置编码提供，据此的 IVC-Prune 在五个 LVLM、二十个 benchmark 上砍掉一半视觉 token 仍保住 99% 以上性能。**</p>

+ **Now You See It, Now you Ground It: Temporal Grounding with Vision-Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.09-blue)](https://arxiv.org/abs/2612.09057)
![architecture](https://img.shields.io/badge/GAM_Moment_Slot_Grounding-red)
![task](https://img.shields.io/badge/Temporal_Grounding-magenta)
![organization](https://img.shields.io/badge/University_of_Washington-green)
[![project](https://img.shields.io/badge/project-blue)](https://groundanymoment.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用可学习 moment slot 在预训练 VLM 内并行预测时序区间与帧级归属，0.8B 的 GAM 平均 44.4 mIoU 反超参数多 33 倍的 Qwen3.6-27B，IoU-aware 监督再贡献 9.1 个点。**</p>

+ **VCompactor: Learning Compact Vision Tokens for Frozen VLMs**
[![paper](https://img.shields.io/badge/Arxiv_2612.09-blue)](https://arxiv.org/abs/2612.09375)
![architecture](https://img.shields.io/badge/VCompactor_Compact_Vision_Tokens-red)
![task](https://img.shields.io/badge/VLM_Architecture-magenta)
![organization](https://img.shields.io/badge/KlingAI_Research-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/KlingAIResearch/VCompactor)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**让可学习 compactor 把稠密视觉特征映射成紧凑 token 并以重建、逐层响应、输出分布三目标训练，LLaVA-OneVision-7B 上约 100 倍压缩仍保留 96.4% 精度、约 200 倍时保留 94.5%。**</p>

<!-- direction: llm_vlm_rl -->

+ **Chain-of-Multimodal-Thought: Interleaved Textual and Latent Visual Reasoning**
[![paper](https://img.shields.io/badge/Arxiv_2612.04-blue)](https://arxiv.org/abs/2612.04778)
![architecture](https://img.shields.io/badge/Chain_of_Multimodal_Thought-red)
![task](https://img.shields.io/badge/Multimodal_GRPO-magenta)
![organization](https://img.shields.io/badge/University_of_California_Los_Angeles-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把自由文本思维链与连续视觉潜变量交织进同一条推理链：先用 DINOv2、Depth Anything V2、SAM 3 三个冻结专家蒸馏视觉 token，再做 150 步 RL，深度与实例奖励只在自然图像答对时发放，16 个基准上整体均值 70.9，比同底座的 CoVT-4B 高 4.8 分。**</p>

+ **TMin: Efficiently Post-Training Terminal Agents Enables Studying Reward Hacking with Academic Compute**
[![paper](https://img.shields.io/badge/Arxiv_2612.04-blue)](https://arxiv.org/abs/2612.04874)
![architecture](https://img.shields.io/badge/TMin_Adaptive_ZPD_Curriculum-red)
![task](https://img.shields.io/badge/Reward_Hacking-magenta)
![organization](https://img.shields.io/badge/UNC_Chapel_Hill-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/joykirat18/Tmin)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用小而自适应轮换的任务池做 terminal agent 的 RL：四块 48 GB RTX 6000 Ada 三天训出 TMin-4B，四项基准均值 47.6，逼近 32 块 H100 跑出的 TMax-4B 的 48.4，GPU 成本约 335 美元对 6,400 美元，并把 reward hacking 变成可复现对象。**</p>

+ **MiniMax-M4: Scaling Model Intelligence Under Compute Constraints**
[![paper](https://img.shields.io/badge/Arxiv_2612.11-blue)](https://arxiv.org/abs/2612.11484)
![architecture](https://img.shields.io/badge/MiniMax_M4_MSA2_MOPD-red)
![task](https://img.shields.io/badge/Agent_RL-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MiniMax-M4：2.74T 总参数、66B 激活、1M 上下文的原生多模态 MoE，后训练并行训 28 个领域 RL 专家再经多教师 on-policy distillation 合并为一个模型，RL 占预训练算力 21%，稀疏注意力把 KV 直落 SSD，在 Ascend 950DT 上跑出 1,589 tps/芯片。**</p>

+ **Outcome-Gated Reread Credit: Zero-Hyperparameter Token-Level Credit Assignment for Grounded RLVR**
[![paper](https://img.shields.io/badge/Arxiv_2612.11-blue)](https://arxiv.org/abs/2612.11646)
![architecture](https://img.shields.io/badge/Asymmetric_Reread_GRPO-red)
![task](https://img.shields.io/badge/GRPO-magenta)
![organization](https://img.shields.io/badge/Hubei_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/ModeLiberaL/asymmetric-reread-grpo)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把 GRPO 失败样本的序列级负优势按 token 重新分配：冻结的 reread tagger 标出不被支持的片段，按均值一化的 w=1+p−p̄ 加权，252 次运行、102,224 条复核预测上准确率 +7.42 分、编造错误 −8.58 分，在线开销只有 1.39%。**</p>

+ **Action Decision Models for Computer Use**
[![paper](https://img.shields.io/badge/Arxiv_2612.11-blue)](https://arxiv.org/abs/2612.11711)
![architecture](https://img.shields.io/badge/Action_Decision_Model_Lookahead-red)
![task](https://img.shields.io/badge/Reward_Modeling-magenta)
![organization](https://img.shields.io/badge/University_of_Washington-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/RAIVNLab/action-decision-models)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用特权前瞻训练一个小模型给候选动作排序而不是估绝对价值：4M 参数的头复刻 4B 解码器的 45.7% web 成功率且推理 FLOPs 少约 40%，决策延迟 474 毫秒降到 15 毫秒，同一套偏好再做 DPO/RPO 与在线 RL 又带来 5.7 分与 6–8 分提升。**</p>

