<!-- direction: llm_core -->

+ **Building a Unified Inline Code Editing Model for GitHub Copilot**
[![paper](https://img.shields.io/badge/Arxiv_2611.33-blue)](https://arxiv.org/abs/2611.33314)
![architecture](https://img.shields.io/badge/Unified_Inline_Code_Editor-red)
![task](https://img.shields.io/badge/Code_Generation-magenta)
![organization](https://img.shields.io/badge/Microsoft-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**微软 Code|AI 与 VS Code 团队把补全、邻近编辑、远距离编辑合并成单一 anchored diff patch 模型，Phase 1 让 GitHub Copilot 显示时间降 6.77%、输出 token 降 58.93%，Phase 2 再降 10.06% 被忽略建议。**</p>

+ **Partial Routing: Trace-Tuned Delegation for Resource-Efficient Agentic Workflows**
[![paper](https://img.shields.io/badge/Arxiv_2611.33-blue)](https://arxiv.org/abs/2611.33402)
![architecture](https://img.shields.io/badge/Partial_Routing_Delegation-red)
![task](https://img.shields.io/badge/Agent-magenta)
![organization](https://img.shields.io/badge/University_of_Toronto-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**多伦多大学提出部分路由：用历史 solo rollout 给复现子任务打质量与成本分并编译成三档委派策略，δ=0.75 时 ViBench 得分 70.2 升到 78.5、成本降 19%，Terminal-Bench 通过率 54% 升到 61%。**</p>

+ **RankCast: Phase-Aware Rank Balancing in MoE Serving**
[![paper](https://img.shields.io/badge/Arxiv_2611.33-blue)](https://arxiv.org/abs/2611.33542)
![architecture](https://img.shields.io/badge/RankCast_Phase_Aware_Balancing-red)
![task](https://img.shields.io/badge/MoE-magenta)
![organization](https://img.shields.io/badge/University_of_Illinois_at_Urbana-Champaign-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**美团与伊利诺伊大学提出 RankCast：prefill 用 rank 价格重分配 token、decode 关掉最忙 rank 的低价值专家，在 Qwen3-235B-A22B（EP=8）上消掉最忙 rank 超 75% 的多余负载，prefill 吞吐最高提升 19%、TPOT 最高下降 10%。**</p>

+ **State Space Attention: Learning Context-Dependent Memory Retention**
[![paper](https://img.shields.io/badge/Arxiv_2611.33-blue)](https://arxiv.org/abs/2611.33625)
![architecture](https://img.shields.io/badge/State_Space_Attention-red)
![task](https://img.shields.io/badge/Long_Context-magenta)
![organization](https://img.shields.io/badge/Department_of_Statistics_Harvard_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/Ege-Cakar/State-Space-Attention)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**哈佛团队提出 State Space Attention：用学到的打分器决定保留哪些历史块、读取仍用标准注意力，上下文最长做到可读预算的 24 倍，长上下文检索与全注意力仅差 1.3 分，推理显存恒定。**</p>

+ **Looped Models are Fast Multi-Token Predictors**
[![paper](https://img.shields.io/badge/Arxiv_2611.33-blue)](https://arxiv.org/abs/2611.33896)
![architecture](https://img.shields.io/badge/Floodgates_Self_Speculative_Drafting-red)
![task](https://img.shields.io/badge/Speculative_Decoding-magenta)
![organization](https://img.shields.io/badge/EPFL-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/MisakiTaro0414/floodgates)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**EPFL 与 KAIST 提出 Floodgates：在 looped 模型上用 LoRA 让单次浅循环并行草拟多个 token，并复用验证阶段的深层 prefix cache，7 个模型上平均最高加速 5.1 倍、32-loop 模型最高 7.5 倍且完全无损。**</p>

+ **Kolpona: An Agentic Framework with Gradient-Free Neuron Programming for RTL Generation**
[![paper](https://img.shields.io/badge/Arxiv_2611.33-blue)](https://arxiv.org/abs/2611.33973)
![architecture](https://img.shields.io/badge/Kolpona_Neuron_Programming-red)
![task](https://img.shields.io/badge/Model_Editing-magenta)
![organization](https://img.shields.io/badge/Bangladesh_University_of_Engineering_and_Technology_BUET-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**BUET 团队提出 Kolpona：用闭式公式往 MLP 写入单个神经元去除 RTL 失败习惯，Qwen3.5-4B 改 16 个神经元就把 VerilogEval v2 pass@1 从 31.7% 抬到 55.4%，全框架达 77.6%，全程无梯度训练。**</p>

+ **SpecZip: Efficient Speculative Drafter Training on Compressed Hidden-State Caches**
[![paper](https://img.shields.io/badge/Arxiv_2611.35-blue)](https://arxiv.org/abs/2611.35534)
![architecture](https://img.shields.io/badge/SpecZip_Compressed_Cache_Training-red)
![task](https://img.shields.io/badge/Training_Infrastructure-magenta)
![organization](https://img.shields.io/badge/NAVER_Cloud-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**NAVER Cloud 提出 SpecZip：用 PCA 与反向注水按方差分配比特压缩草拟器训练所需的隐状态缓存，34–55 TB 压到 2.2–3.4 TB，DFlash 接受长度保留 99–101%，训练吞吐比在线训练高 1.95–3.25 倍。**</p>

+ **Scaling Laws for LLM Memory Sparsity**
[![paper](https://img.shields.io/badge/Arxiv_2611.37-blue)](https://arxiv.org/abs/2611.37471)
![architecture](https://img.shields.io/badge/PKM_Memory_Scaling_Laws-red)
![task](https://img.shields.io/badge/Scaling_Law-magenta)
![organization](https://img.shields.io/badge/IDEAS_Research_Institute-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**IDEAS、Qualcomm 与 NVIDIA 给出 PKM 稀疏记忆标度律：421 个训练端点、44 组配置、参数最高 21.9B、token 预算 128B，划出 PKM、MoE、dense 三种优势区，移动端估算吞吐比 MoE 高 7.6 倍。**</p>

<!-- direction: vlm_core -->

+ **Temporal Weight Surgery: Repairing Video Grounding with LLM Editors**
[![paper](https://img.shields.io/badge/Arxiv_2611.33-blue)](https://arxiv.org/abs/2611.33339)
![architecture](https://img.shields.io/badge/Temporal_Weight_Surgery-red)
![task](https://img.shields.io/badge/Temporal_Grounding-magenta)
![organization](https://img.shields.io/badge/Department_of_Computer_Science_Virginia_Tech-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**弗吉尼亚理工让通用 LLM 当外科医生，无梯度修补视频 grounding 的时间书写错误：TimeLens-8B 最大一次编辑在 1,215 条未见问题上加 7.89 mIoU，30 分钟以上视频子集加 18.27。**</p>

+ **Searching Ultra-Long Videos with Decision Models**
[![paper](https://img.shields.io/badge/Arxiv_2611.33-blue)](https://arxiv.org/abs/2611.33368)
![architecture](https://img.shields.io/badge/DeLoVi_Decision_Retrieval-red)
![task](https://img.shields.io/badge/Video_QA-magenta)
![organization](https://img.shields.io/badge/University_of_North_Carolina_at_Chapel_Hill-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/CeeZh/DeLoVi)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**北卡罗来纳大学提出 DeLoVi：用预训练 decision model 同时读问题与候选字幕、直接输出相关性分数来检索超长视频证据，EgoLifeQA 上比 MERIT 高 4.0%，演化版省 34 倍输入 token、快 3.8 倍。**</p>

+ **AVERT: Anomalous Value Erasure with Response Testing against Visual Prompt Injection**
[![paper](https://img.shields.io/badge/Arxiv_2611.33-blue)](https://arxiv.org/abs/2611.33532)
![architecture](https://img.shields.io/badge/AVERT_Value_Subspace_Erasure-red)
![task](https://img.shields.io/badge/Test_Time_Adaptation-magenta)
![organization](https://img.shields.io/badge/The_Hong_Kong_University_of_Science_and_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**港科大等提出 AVERT：只在答案依赖异常 value 方向时才抹除它，四个 VLM 上把视觉提示注入的平均攻击成功率从 86–90% 压到最高 0.6%，同时 13 个基准保留至少 96% 效用，F 分达 98.0–99.1。**</p>

+ **Counting Beyond Frames: Codec Motion Tells Frozen Diffusion VLMs How Many**
[![paper](https://img.shields.io/badge/Arxiv_2611.34-blue)](https://arxiv.org/abs/2611.34657)
![architecture](https://img.shields.io/badge/CoDiCount_Codec_Motion_Count-red)
![task](https://img.shields.io/badge/Video_Understanding-magenta)
![organization](https://img.shields.io/badge/Peking_University_Shenzhen_Graduate_School_Peking_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**北大深圳研究生院提出 CoDiCount：把视频编解码器的运动矢量当作计数的直接证据，在冻结 diffusion VLM 去噪时用计数消息重加权，MotionBench 上 Dream-VL 准确率从 23.0% 提到 57.5%。**</p>

+ **Four Tokens to Find Waldo: Steering Deterministic Visual Search in Frozen VLMs**
[![paper](https://img.shields.io/badge/Arxiv_2611.35-blue)](https://arxiv.org/abs/2611.35551)
![architecture](https://img.shields.io/badge/Four_Token_Deterministic_Search-red)
![task](https://img.shields.io/badge/Visual_Grounding-magenta)
![organization](https://img.shields.io/badge/Google-green)
[![project](https://img.shields.io/badge/project-blue)](https://4twaldo.github.io)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Google 与 JHU 提出四个 token 找到 Waldo：用 4 个前缀 token 引导冻结 VLM 走提议、并行检查、汇总的固定三轮轨迹，五个细粒度基准上超 Claude Opus 4.8 达 15.3%，还能当插件前端提升下游 50.4%。**</p>

<!-- direction: llm_vlm_rl -->

+ **Failed Rollouts Still Teach: Teacher-Free Supervision for Code Repair**
[![paper](https://img.shields.io/badge/Arxiv_2611.35-blue)](https://arxiv.org/abs/2611.35651)
![architecture](https://img.shields.io/badge/Repair_Witness-red)
![task](https://img.shields.io/badge/RLVR-magenta)
![organization](https://img.shields.io/badge/School_of_Engineering_Institute_of_Science_Tokyo-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用模型自己通过验证器的程序构建修复证人库，按规范化 token 编辑距离检索最近邻作为失败提议的监督目标，19 组设置中全部超过 GRPO，Hanoi-Hard 上 230 次调用达 93.6%。**</p>

+ **Read Before You Use: Improving Visual Memory Utilization in Vision-Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2611.33-blue)](https://arxiv.org/abs/2611.33687)
![architecture](https://img.shields.io/badge/MemRU_Two_Stage-red)
![task](https://img.shields.io/badge/Multimodal_GRPO-magenta)
![organization](https://img.shields.io/badge/IPAI_Seoul_National_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://memru-proj.github.io)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MemRU 把多模态记忆的利用拆成 Read SFT 与 Use GRPO 两阶段，8B 模型在三个未见记忆系统上的跨系统平均准确率从 53.8% 升到 60.5%，并超过 Qwen3-VL-32B 的 59.4%。**</p>

+ **RelPRM: Grounding Visual Process Reward Models in Relational Evidence**
[![paper](https://img.shields.io/badge/Arxiv_2611.33-blue)](https://arxiv.org/abs/2611.33903)
![architecture](https://img.shields.io/badge/RelPRM_Relation_Evidence-red)
![task](https://img.shields.io/badge/Process_Reward_Model-magenta)
![organization](https://img.shields.io/badge/Huazhong_University_of_Science_and_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**RelPRM 用程序化验证的关系真值训练视觉过程奖励模型，配合证据自蒸馏与关系一致性训练，在自建 RelProcessBench 上 68.4%，比 VisualPRM-8B 高 9.9 个百分点。**</p>

+ **DLaR: Dynamic Stochasticity Control for Latent Reasoning in Large Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2611.33-blue)](https://arxiv.org/abs/2611.33962)
![architecture](https://img.shields.io/badge/DLaR_Adaptive_Stochasticity-red)
![task](https://img.shields.io/badge/Exploration-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/xiaocen-luo/DLaR)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DLaR 在 GRPO 框架内用 token 级自适应扰动与训练级课程衰减控制隐空间推理的随机性，Llama-3.2-1B 平均 Pass@1 达 27.9%，明显高于 GRPO 的 21.5%。**</p>

+ **Single-Database Rewards Are Hackable: Counterfactual Execution for Trustworthy Text-to-SQL RL**
[![paper](https://img.shields.io/badge/Arxiv_2611.34-blue)](https://arxiv.org/abs/2611.34363)
![architecture](https://img.shields.io/badge/Counterfactual_Database_Reward-red)
![task](https://img.shields.io/badge/Reward_Hacking-magenta)
![organization](https://img.shields.io/badge/Artificial_Intelligence_and_Machine_Learning_Society_AIMS-DTU-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/RishiiGamer2201/counterfactual-sql-rewards)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把最终 SQL 同时跑在代码生成的隐藏反事实数据库副本上，严格形式把 buggy 查询全额支付率从 29.5% 降到 16.8%、reward hack 从 54.1% 降到 1.9%，但三种子 GRPO 未带来域内提升。**</p>

+ **Find the Clue, Not the Scene: Rethinking Reasoning for Entity Recognition in Vision-Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2611.34-blue)](https://arxiv.org/abs/2611.34681)
![architecture](https://img.shields.io/badge/ClueRL_Localized_Advantage-red)
![task](https://img.shields.io/badge/Multimodal_GRPO-magenta)
![organization](https://img.shields.io/badge/IPAI_Seoul_National_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ClueRL 在 GRPO 结果优势之外，只对思维链里陈述实体线索的 token 叠加局部优势，使 Qwen3.5-4B 实体识别总准确率从 32.6% 升到 34.5%，并迁移到通用多模态推理。**</p>

+ **Maco-RL: Scaling Agent Capabilities with Mixed-Task Reinforcement Learning**
[![paper](https://img.shields.io/badge/Arxiv_2611.34-blue)](https://arxiv.org/abs/2611.34703)
![architecture](https://img.shields.io/badge/Maco_RL_Tri_Buffer_Sampling-red)
![task](https://img.shields.io/badge/Agent_RL-magenta)
![organization](https://img.shields.io/badge/Institute_of_Automation_Chinese_Academy_of_Sciences-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Maco-RL 用配额式异步调度与 20%/60%/20% 的三缓冲采样扩展混合任务智能体 RL，把 Qwen3.5-27B 的五基准总分从 43.6 推到 60.1，并优于同预算的单任务 RL。**</p>

