<!-- direction: llm_core -->

+ **Native Position Reindexing for Sparse Attention**
[![paper](https://img.shields.io/badge/Arxiv_2611.37-blue)](https://arxiv.org/abs/2611.37952)
![architecture](https://img.shields.io/badge/Reindexing_RoPE-red)
![task](https://img.shields.io/badge/Sparse_Attention-magenta)
![organization](https://img.shields.io/badge/Tencent_HY_Team-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/Tencent-Hunyuan/RiRoPE)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把位置重编号做进稀疏注意力训练：每个 query 的选中 token 按原序获得连续位置，相对距离被注意力预算而非序列长度限住，OLMo-3-7B 在 64K 上 RULER 提升 6.14 分，512K 外推仍保住约九成分数。**</p>

+ **ZenMargin: Margin-Refined Two-Limb FP4 Attention for Long-Context Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2611.39-blue)](https://arxiv.org/abs/2611.39144)
![architecture](https://img.shields.io/badge/Two_Limb_NVFP4_Attention-red)
![task](https://img.shields.io/badge/Quantization-magenta)
![organization](https://img.shields.io/badge/University_of_Arizona-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/wrencanfly/ZenMargin)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ZenMargin 用共享 scale 的双肢 NVFP4 加在线边际门替代 FP16 兜底：长上下文里 95-99% 的块只读主 4-bit 肢，KV 显存比 BF16 省 44%，单卡 RTX 5090 上跑到 867-967 TFLOPS 且 RULER 与 LongBench 追平 BF16。**</p>

+ **PrefixChain: Compact Prefix Caching for Hybrid LLMs**
[![paper](https://img.shields.io/badge/Arxiv_2611.40-blue)](https://arxiv.org/abs/2611.40264)
![architecture](https://img.shields.io/badge/Low_Rank_Residual_Chain-red)
![task](https://img.shields.io/badge/KV_Cache-magenta)
![organization](https://img.shields.io/badge/The_Chinese_University_of_Hong_Kong-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**混合 LLM 的循环状态原地覆写让前缀缓存必须反复保存大检查点，PrefixChain 借鉴帧间编码把它组织成 I/P 闭合链，按头分配低秩并用融合内核重建，把检查点压到 1/31.3-1/55.7，平均 TTFT 最多降 5.03 倍。**</p>

+ **GameSWE: Evaluating Coding Agents in Live Game Runtimes**
[![paper](https://img.shields.io/badge/Arxiv_2611.39-blue)](https://arxiv.org/abs/2611.39516)
![architecture](https://img.shields.io/badge/Live_Runtime_Benchmark-red)
![task](https://img.shields.io/badge/Code_Agent-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![project](https://img.shields.io/badge/project-blue)](https://touchstone-ai-lab.github.io/bench/game-swe)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**GameSWE 把 12 款游戏开源 mod 的 150 个修复与构造任务搬进真实游戏运行时判定，不靠 mock 或 LLM 评委；最好的 agent 只解出 69.0%，70.0% 的失败提交还自称已完成，至少 31.0% 自检通过却在运行时崩溃。**</p>

+ **Breaking the KV Cache Bottleneck in Looped Transformers with Shared Token Latents**
[![paper](https://img.shields.io/badge/Arxiv_2611.39-blue)](https://arxiv.org/abs/2611.39694)
![architecture](https://img.shields.io/badge/Token_Anchored_Latent_Attention-red)
![task](https://img.shields.io/badge/LLM_Architecture-magenta)
![organization](https://img.shields.io/badge/Fudan_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/ddshif/TALA)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**TALA 把循环 Transformer 的 KV 拆成全网共享的 token 基底与逐阶段紧凑隐变量，等 token 预训练下 KV 压缩约 12 倍、训练 FLOPs 少 28.4%，NIAH 均分从 73.81% 升到 80.74%，拟合前沿显示可省 57.2% 算力。**</p>

+ **InfiX-V1: New Progressive Training Paradigm towards Cost-Efficient Frontier Intelligence**
[![paper](https://img.shields.io/badge/Arxiv_2611.41-blue)](https://arxiv.org/abs/2611.41324)
![architecture](https://img.shields.io/badge/Progressive_Model_Growth-red)
![task](https://img.shields.io/badge/Scaling_Law-magenta)
![organization](https://img.shields.io/badge/InfiX_AI-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**PACE 让预训练边训边长：InfiGrow 逐步扩宽扩深、InfiCoScale 同步换更难的语料、InfiEPFlow 做通信感知的专家并行负载均衡，四次生长训出 209B 总参 14B 激活的 InfiX-V1，每算力智能约为次优模型的 8 倍。**</p>

+ **Joint KV-Cache and Recurrent-State Quantization in Hybrid Linear-Attention LLMs**
[![paper](https://img.shields.io/badge/Arxiv_2611.38-blue)](https://arxiv.org/abs/2611.38968)
![architecture](https://img.shields.io/badge/Joint_Memory_Bit_Allocation-red)
![task](https://img.shields.io/badge/State_Space_Model-magenta)
![organization](https://img.shields.io/badge/Horcrux_Technologies-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/skytinstone/hybridquant)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**首次在 GDN 混合模型上联合量化 KV 缓存与循环状态：4-bit KV 最多损失 0.03 nats，4-bit 状态却要约 1 nat，Qwen3.5-4B 上 KV 4-bit 加 8-bit 状态配误差反馈可用 40% 显存做到无损，GSM8K 也能从 0.345 修回 0.600。**</p>

+ **Eureka: Lean Proofs as a Public Research Service**
[![paper](https://img.shields.io/badge/Arxiv_2611.41-blue)](https://arxiv.org/abs/2611.41292)
![architecture](https://img.shields.io/badge/Lean_Proof_Service-red)
![task](https://img.shields.io/badge/Verifier-magenta)
![organization](https://img.shields.io/badge/Case_Western_Reserve_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://by-eureka.org)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Eureka 用不做任务专门训练的 DeepSeek-V4.1-Flash 在 TACC 上提供公开的 Lean 证明服务，由独立检查器在 Lean 内核里重放验收，8 个基准共 2,012 条证明 1,896 条，PutnamBench 每题 0.17 美元，比其它高覆盖系统便宜 21 到 440 倍。**</p>

<!-- direction: vlm_core -->

+ **Towards Hyper Agents for Long-Horizon Computer Use: Harness Mechanisms in openJiuwen**
[![paper](https://img.shields.io/badge/Arxiv_2611.36-blue)](https://arxiv.org/abs/2611.36988)
![architecture](https://img.shields.io/badge/Harness_Mechanism_Agent-red)
![task](https://img.shields.io/badge/Computer_Use-magenta)
![organization](https://img.shields.io/badge/Huawei_Technologies_Co._Ltd.-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/openJiuwen-ai/computer-use)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**openJiuwen 的 hyper agent 把长程桌面任务的可靠性放在 harness 而不是模型上：状态与上下文管理、行动前只读探测、行动后带标记验证三道机制，不训练也不加主循环模型调用，OSWorld-Verified 上拿到 93.5%，高出最强榜单 3.3 个百分点。**</p>

+ **Quantitative Motion Memory: Enabling Vision-Language Models to Measure Motion Across Videos and Time**
[![paper](https://img.shields.io/badge/Arxiv_2611.37-blue)](https://arxiv.org/abs/2611.37019)
![architecture](https://img.shields.io/badge/Quantitative_Motion_Memory-red)
![task](https://img.shields.io/badge/Video_QA-magenta)
![organization](https://img.shields.io/badge/Department_of_Mathematics_Ajou_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**QMM 让 VLM 读一次性估出的时间索引运动记录，而不是凭帧目测速度和高度：7 个 VLM 上峰值区间定位从 2-40% 提到 95-98%，多步定量问句从 7-49% 提到 85-95%，且每问平均只看 4 帧以内。**</p>

+ **Grounding the Ungroundable: Answers, Masks, and Absences in Zero-Shot VQA**
[![paper](https://img.shields.io/badge/Arxiv_2611.38-blue)](https://arxiv.org/abs/2611.38665)
![architecture](https://img.shields.io/badge/Blind_Premise_Check_Pipeline-red)
![task](https://img.shields.io/badge/Multimodal_Hallucination-magenta)
![organization](https://img.shields.io/badge/Islamic_University_of_Technology-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/farhanishraq17/vistaqa-zero-shot-grounding)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把回答出框、转掩码、盲查前提拆成三段零训练链路，在 VistaQA 上 27% 题目设了假前提的情况下拿到 54.65 GROVE，比最强已发表系统高 9.1 分，其中假前提题从 47.89 提到 75.24。**</p>

+ **TutorialGUI: Towards Generalizable GUI Agents via Tutorial-Driven Skill Learning**
[![paper](https://img.shields.io/badge/Arxiv_2611.41-blue)](https://arxiv.org/abs/2611.41263)
![architecture](https://img.shields.io/badge/Replay_Exploration_Skill_Library-red)
![task](https://img.shields.io/badge/GUI_Agent-magenta)
![organization](https://img.shields.io/badge/Computer_Network_Information_Center_Chinese_Academy_of_Sciences-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**TutorialGUI 用 Replay-Exploration 循环把官方教程变成可执行技能与知识卡，在 6 个 ScienceBoard 应用上让三个执行模型平均成功率提升 19.45 个百分点，GRASS GIS 从 12.75% 提到 49.02%，全程不改模型参数。**</p>

+ **Platonic Reasoning: Open-World Multimodal Reasoning Without Training on Paired Data**
[![paper](https://img.shields.io/badge/Arxiv_2611.41-blue)](https://arxiv.org/abs/2611.41696)
![architecture](https://img.shields.io/badge/Platonic_View_Search_JEPA-red)
![task](https://img.shields.io/badge/Multimodal_Reasoning-magenta)
![organization](https://img.shields.io/badge/Brown_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Platonic Reasoning 证明冻结的 anchor 给对齐设上限、且每个 anchor 都存在可搜到的正样本视图，据此用 109M 参数、只在 Wikipedia 上训的 Platonic JEPA 对齐 DINOv2 超过 284B 的语言模型，10 对样本即可答赢微调过的开源 VLM。**</p>

<!-- direction: llm_vlm_rl -->

+ **PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090**
[![paper](https://img.shields.io/badge/Arxiv_2611.37-blue)](https://arxiv.org/abs/2611.37942)
![architecture](https://img.shields.io/badge/PocketRL_ActGRA_RLVR-red)
![task](https://img.shields.io/badge/RLVR-magenta)
![organization](https://img.shields.io/badge/DualverseAI-green)
[![project](https://img.shields.io/badge/project-blue)](https://dualverse-ai.github.io/pocketrl/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**PocketRL 用激活拟合低秩基 ActGRA 压缩梯度与优化器状态，再用 16 bit 权重加每权重半字节舍入余量累计微小更新，使 7B 模型的 RLVR 训练常驻显存从 113 GiB 降到 18 GiB，单张 RTX 5090 上不到 8 小时、4.71 美元即可训出 MATH-500 79.9 的模型。**</p>

+ **Ratio-Free Policy Optimization: A Bias-Variance View of On-Policy Fine-Tuning**
[![paper](https://img.shields.io/badge/Arxiv_2611.38-blue)](https://arxiv.org/abs/2611.38446)
![architecture](https://img.shields.io/badge/Ratio_Free_Policy_Optimization-red)
![task](https://img.shields.io/badge/GRPO-magenta)
![organization](https://img.shields.io/badge/Amazon-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**该文把在模型自己的 rollout 上更新形式化为 on-policy 微调循环，指出 GRPO 在批次内多次更新与推理引擎漂移下会退化甚至在代码任务上崩溃，并提出无重要性比率的 RFPO 代理目标，靠 z-score 优势、负样本与逐 token 信赖域三件套稳住。**</p>

+ **Robo3D-VLM: Grounding Embodied Reasoning in 3D for Robotic Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2611.38-blue)](https://arxiv.org/abs/2611.38702)
![architecture](https://img.shields.io/badge/Pixel_Aligned_3D_Visual_Encoding-red)
![task](https://img.shields.io/badge/Multimodal_GRPO-magenta)
![organization](https://img.shields.io/badge/Northwestern_Polytechnical_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Robo3D-VLM 是 7B 规模的 3D 感知视觉语言模型，它把像素对齐点云的坐标直接注入视觉 token，先用三百万级 3D 样本做 SFT 学空间理解，再用奖励在三维几何上计算的 GRPO 强化微调，覆盖指代、功能面、放置区与物体及末端执行器轨迹。**</p>

+ **Ultra-DPO: Reimagining LLM Alignment as a Semi-Supervised Task**
[![paper](https://img.shields.io/badge/Arxiv_2611.39-blue)](https://arxiv.org/abs/2611.39347)
![architecture](https://img.shields.io/badge/Ultra_DPO_Semi_Supervised_Alignment-red)
![task](https://img.shields.io/badge/DPO-magenta)
![organization](https://img.shields.io/badge/The_University_of_Sydney-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/heli-stand/Ultra-DPO)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Ultra-DPO 指出 DPO 与 RLHF 分别困于离线支撑集坍塌和奖励代理外推误差，用真值偏好锚住数据支撑、用在线 rollout 上的自生成对数比伪奖励向外延伸，把两阶段 RLHF 压成一阶段，并在 HH-RLHF 与 UltraFeedback 上全面超过各类基线。**</p>

+ **MemRSI: Learning Self-Improving Memory Agents via Recursive Policy-Harness Evolution**
[![paper](https://img.shields.io/badge/Arxiv_2611.36-blue)](https://arxiv.org/abs/2611.36706)
![architecture](https://img.shields.io/badge/Recursive_Policy_Harness_Evolution-red)
![task](https://img.shields.io/badge/Agent_RL-magenta)
![organization](https://img.shields.io/badge/Meta_AI-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MemRSI 用带状态、历史与原始证据三层记忆库的多模态记忆环境，配合会话级 SC-GRPO 与递归的策略-脚手架共同演化，让记忆管理器自己诊断失败、改写训练脚手架，并在后续学习不再提升效用时回滚。**</p>

+ **Beyond Majority Vote: Judge-Guided Test-Time Reinforcement Learning for Vision-Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2611.36-blue)](https://arxiv.org/abs/2611.36766)
![architecture](https://img.shields.io/badge/Judge_Guided_Test_Time_RL-red)
![task](https://img.shields.io/badge/VLM_Reward_Model-magenta)
![organization](https://img.shields.io/badge/Temple_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/ParsaKhani/test_time_RL)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**该工作把开放式视觉识别里的测试时强化学习从多数投票改成评判器引导：评判器是同一冻结 VLM 上多挂的一个 LoRA 适配器，用 yes/no 词表的对数比给候选答案打分，再与投票份额合成奖励驱动 GRPO，适配后的模型不再依赖评判器。**</p>

+ **One Model, Two Modes: Joint Safety Alignment for Hybrid-Thinking Vision-Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2611.36-blue)](https://arxiv.org/abs/2611.36933)
![architecture](https://img.shields.io/badge/Paired_Mode_Trace_Aware_Advantage-red)
![task](https://img.shields.io/badge/Multimodal_RLHF-magenta)
![organization](https://img.shields.io/badge/University_of_Science_and_Technology_of_China-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DuoAlign 是首个面向混合思考视觉语言模型的联合安全对齐框架，它成对采样 ON 与 OFF 两种模式的回答，用带推理链感知的奖励分别给最终答案和完整 ON 输出打分，再把两种模式耦合到同一优势刻度上做 GRPO 联合更新。**</p>

