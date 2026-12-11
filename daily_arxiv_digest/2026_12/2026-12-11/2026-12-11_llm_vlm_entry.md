<!-- direction: llm_core -->

+ **AuthorityKV: Preventing Authority Reversals in KV-Cache Compression**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14376)
![architecture](https://img.shields.io/badge/Authority_Tiered_KV-red)
![task](https://img.shields.io/badge/KV_Cache-magenta)
![organization](https://img.shields.io/badge/Carnegie_Mellon_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/XingjianZhang-dev/AuthorityKV)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出训练无关的 AuthorityKV：把 prompt 按 system、developer、user、tool 的权威层级分档后再打分压缩，同一预算下消除了 91% 的压缩诱导权威反转，并在 System-IFEval 与 LongBench 上验证。**</p>

+ **FM-Pochi-32B: Beyond Open Weights With A Fully Open IMO-Medalist LLM to Study Emergent Math Reasoning**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17241)
![architecture](https://img.shields.io/badge/FM_Pochi_32B-red)
![task](https://img.shields.io/badge/Math_Reasoning-magenta)
![organization](https://img.shields.io/badge/Fields_Model_Initiative-green)
[![project](https://img.shields.io/badge/project-blue)](https://www.fieldsmodel.org/fm-pochi-32b)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**FM-Pochi-32B：基于 Olmo-3.1-32B-Think 的全开放 32B 模型，IMO 2026 六题拿 21/42 分（铜牌线 16/42），IMO 2025 得 28/42 相当于银牌，并公开权重、训练数据、中间 checkpoint、推理轨迹与评分记录。**</p>

+ **A Memory You Can't Recall Is No Memory at All: MEMENTO for Query-Agnostic KV Cache Compression in Multi-Turn Inference**
[![paper](https://img.shields.io/badge/Arxiv_2612.10-blue)](https://arxiv.org/abs/2612.10360)
![architecture](https://img.shields.io/badge/MEMENTO_Reread_Eviction-red)
![task](https://img.shields.io/badge/KV_Cache-magenta)
![organization](https://img.shields.io/badge/University_of_Michigan_-_Ann_Arbor-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MEMENTO 用「让模型重读自己的记忆」来度量 token 的可访问性，把重读批进解码前向，每步只多 1+ε 次前向；在 BrowseComp-Plus 与 SWE-bench Verified 上以仅 12% 的全注意力 KV 缓存接近全缓存精度。**</p>

+ **LoopMax: Aggressive Speculative Decoding for Looped Transformers**
[![paper](https://img.shields.io/badge/Arxiv_2612.11-blue)](https://arxiv.org/abs/2612.11533)
![architecture](https://img.shields.io/badge/LoopMax_Cross_Depth_Spec-red)
![task](https://img.shields.io/badge/Speculative_Decoding-magenta)
![organization](https://img.shields.io/badge/National_University_of_Singapore-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**LoopMax 为 looped Transformer 设计激进投机解码：复用目标模型权重与末圈前缀 KV 在浅层并行起草，并跨循环深度做投机验证，三个模型七个基准上平均加速 9.9 倍，平均接受长度超过 16 个 token。**</p>

+ **What Learned KV-Cache Compensation Actually Repairs**
[![paper](https://img.shields.io/badge/Arxiv_2612.11-blue)](https://arxiv.org/abs/2612.11620)
![architecture](https://img.shields.io/badge/CalKV_Joint_Calibration-red)
![task](https://img.shields.io/badge/KV_Cache-magenta)
![organization](https://img.shields.io/badge/Independent_Researcher-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CalKV 指出学到的 KV 补偿只有把所有压缩层对着全模型预测联合标定才有效：联合标定增益的 82%–92% 与被丢弃内容无关，Qwen3-8B 上把 RazorAttention 在 25% 缓存处的长上下文依赖 token 损失降低 0.26 nat。**</p>

+ **FlashMEM: Bridging Agent Memory and Efficient LLM Inference**
[![paper](https://img.shields.io/badge/Arxiv_2612.11-blue)](https://arxiv.org/abs/2612.11982)
![architecture](https://img.shields.io/badge/FlashMem_Memory_Serving-red)
![task](https://img.shields.io/badge/Agent_Memory-magenta)
![organization](https://img.shields.io/badge/KVCache.AI-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/kvcache-ai/FlashMEM)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**FlashMem 让 agent 记忆与服务端协同设计：记忆只保留摘要并按需回溯原始证据，服务端利用同一文本段在多轮中被反复处理来复用 KV 缓存，在 LoCoMo 上提升 10.9% 的同时把推理成本降低 93.4%。**</p>

+ **The Block Boundary Curse: How Block Diffusion Language Models Bring Back the Reversal Curse**
[![paper](https://img.shields.io/badge/Arxiv_2612.13-blue)](https://arxiv.org/abs/2612.13531)
![architecture](https://img.shields.io/badge/FoldBlock_Reverse_View-red)
![task](https://img.shields.io/badge/LLM_Architecture-magenta)
![organization](https://img.shields.io/badge/The_Hong_Kong_University_of_Science_and_Technology_Guangzhou-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/Perseus037/FoldBlock)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**发现块扩散语言模型的「块边界诅咒」：事实跨块时反向召回率从块内的 68–82% 掉到不超过 0.8%；FoldBlock 用无干净副本的单流反向视图微调，六个基准上把整体反向召回从 0.8–5.3% 提到 55.7–63.1%。**</p>

+ **VistaSpec: Preventing Speculative Decoding Degradation in Long-Horizon Multimodal Agents**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14598)
![architecture](https://img.shields.io/badge/VistaSpec_Turn_Compaction-red)
![task](https://img.shields.io/badge/Speculative_Decoding-magenta)
![organization](https://img.shields.io/badge/Institute_of_Information_Engineering_Chinese_Academy_of_Sciences-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/Senmo996/VistaSpec-official-code)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**VistaSpec 诊断出长程多模态 agent 的投机解码会随轮次退化，原因是对话者缓存未裁剪导致 rotary 位置空洞、目标隐状态被历史图像偏移；用轮次感知上下文压缩与视觉门控特征校正后解码最高加速 5.79 倍且输出逐字一致。**</p>

+ **When Do Two Hops Suffice?Learning Reusable Composition in Looped Transformers**
[![paper](https://img.shields.io/badge/Arxiv_2612.15-blue)](https://arxiv.org/abs/2612.15632)
![architecture](https://img.shields.io/badge/Wait_CS_Looped_Transformer-red)
![task](https://img.shields.io/badge/Reasoning-magenta)
![organization](https://img.shields.io/badge/The_University_of_Tokyo-green)
[![project](https://img.shields.io/badge/project-blue)](https://physicsru.github.io/two-hops-suffice/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用 ≤2-hop 答案加无标签的 Wait-CS 自监督目标训练全因果 looped Transformer，把等待中的操作与已写输出都保持可读，外推到训练深度 1,024 倍即 2,048 hop 时准确率仍达 99.92%。**</p>

+ **Healing Unlocks Deep Cross-Layer KV Cache Compression**
[![paper](https://img.shields.io/badge/Arxiv_2612.15-blue)](https://arxiv.org/abs/2612.15818)
![architecture](https://img.shields.io/badge/PiedPiperKV_Cross_Layer-red)
![task](https://img.shields.io/badge/KV_Cache-magenta)
![organization](https://img.shields.io/badge/Multiverse_Computing-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把每 16 个连续层的 key/value 压成一个共享潜向量、用线性编解码器按需重建各层，靠 healing 离线蒸馏 logits 与隐状态训练映射：LongBench 上 27 倍压缩保留 97.7% 平均分、47 倍保留 96.9%，但生成慢 1.6–2.3 倍。**</p>

<!-- direction: vlm_core -->

+ **Screenshot or Text Memory for GUI Agents? Public Benchmarks Almost Never Test When Pixels Matter**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16433)
![architecture](https://img.shields.io/badge/Pixel_Necessity_Audit-red)
![task](https://img.shields.io/badge/GUI_Agent-magenta)
![organization](https://img.shields.io/badge/Johns_Hopkins_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**审计 14 个公开 GUI 基准的 5,152 个任务，发现除 MemU-Bench 外所有视觉条目都能重新打开：截图记忆的优势其实来自轨迹上下文；而在真正不可复现的视觉条目上，截图比 OCR 与文本描述高出一大截。**</p>

+ **MIRAGE: Unlocking Proactive Video Understanding from Image Streams**
[![paper](https://img.shields.io/badge/Arxiv_2612.11-blue)](https://arxiv.org/abs/2612.11602)
![architecture](https://img.shields.io/badge/MIRAGE_Streaming_VLM-red)
![task](https://img.shields.io/badge/Video_Understanding-magenta)
![organization](https://img.shields.io/badge/Kyutai_Labs-green)
[![project](https://img.shields.io/badge/project-blue)](https://kyutai.org/mirage)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MIRAGE 用 MIRAPIX 与 MIRAVID 两条合成数据流水线预微调出主动发话的流式视频模型，并以 cross-attention 逐帧读取、图像 token 从不进 KV 缓存，记忆成本只随文本序列增长。**</p>

+ **Mathematics as a Search Space: Discovering Algorithms for Visual Token Reduction**
[![paper](https://img.shields.io/badge/Arxiv_2612.13-blue)](https://arxiv.org/abs/2612.13312)
![architecture](https://img.shields.io/badge/AI_Math_AI_Selector_Search-red)
![task](https://img.shields.io/badge/VLM_Architecture-magenta)
![organization](https://img.shields.io/badge/School_of_Computer_Science_and_Engineering_University_of_Electronic_Science_and_Technology_of_China-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/newLLing/AI-Math-AI)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把「保留什么」与「用哪种数学工具推导选择规则」拆成因子化搜索空间，让 LLM 自动发现视觉 token 选择器：150 次搜索尝试中最好候选达 49.3%（最强变异基线 40.2%），在 5% token 预算下 14 个基准平均保留率比 MMTok 高 9.2–10.1 个百分点。**</p>

+ **What You Type Is What Leaks: Privacy in Federated Training of GUI Agents**
[![paper](https://img.shields.io/badge/Arxiv_2612.15-blue)](https://arxiv.org/abs/2612.15112)
![architecture](https://img.shields.io/badge/Federated_GUI_Privacy_Audit-red)
![task](https://img.shields.io/badge/GUI_Agent-magenta)
![organization](https://img.shields.io/badge/Department_of_Computer_Science_University_of_Helsinki-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**发现 GUI agent 的联邦训练会记住用户「敲进去」而不是「看到」的东西：只有输出里出现、且模型从输入预测不出的内容才会被记忆，输入里已有的秘密则与从未训练过无异。**</p>

+ **WordPin: Putting Words Back on the Page for VLM-Based Document OCR**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16237)
![architecture](https://img.shields.io/badge/WordPin_Text_As_Query-red)
![task](https://img.shields.io/badge/OCR-magenta)
![organization](https://img.shields.io/badge/CCK_Solution_Inc.-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**WordPin 把 VLM-OCR 丢失的词坐标复原问题化为「以文本为查询」定位：靠局部上下文、page-adjacency walk 与免训练的一对一邻接指派解决重复词歧义，五个文档域上词准确率 98.2%，比直接提示 VLM 快 320 倍。**</p>

<!-- direction: llm_vlm_rl -->

+ **How to Train Your Swarm: Counterfactual Credit for Scalable Communication**
[![paper](https://img.shields.io/badge/Arxiv_2612.10-blue)](https://arxiv.org/abs/2612.10834)
![architecture](https://img.shields.io/badge/Counterfactual_Message_Optimization-red)
![task](https://img.shields.io/badge/Agent_RL-magenta)
![organization](https://img.shields.io/badge/California_Institute_of_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用反事实消息奖励为智能体群训练沟通能力：27B 模型在 4 智能体上后训练，零样本扩展到 512 智能体与 400 万 token，在留出的长文推理任务上超过最强基线 13 分。**</p>

+ **Which Way Does the Bias Go? The Implied Objectives of Reward-Dependent Sampling in RLVR**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14065)
![architecture](https://img.shields.io/badge/Stopped_Sum_Estimator-red)
![task](https://img.shields.io/badge/RLVR-magenta)
![organization](https://img.shields.io/badge/Department_of_Applied_Mathematics_and_Statistics_Johns_Hopkins_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**从隐含目标角度审计 RLVR 的奖励依赖采样：证明 DAPO 的 refill 保持 prompt 相对权重，提出 stopped-sum 自适应估计器，在 30k rollout 预算下把 MATH500 的 pass@1 从 0.382 提到 0.463。**</p>

+ **Consensus Is Not Evidence: Rethinking Self-Reward for Test-Time VLM Improvement**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14308)
![architecture](https://img.shields.io/badge/PROVE_Consensus_Verifier-red)
![task](https://img.shields.io/badge/VLM_Reward_Model-magenta)
![organization](https://img.shields.io/badge/Lingnan_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/mingsiliu557/PROVE)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**重新审视 VLM 测试期自奖励：共识不等于证据，PROVE 用语义支持度、不确定性校准与视觉干预构造统一验证器，在 11 个基准上同时刷新测试期扩展与测试期强化学习的基线。**</p>

+ **LoopBit: Low-Bit Looped LLMs Whose Loops Learn to Refine**
[![paper](https://img.shields.io/badge/Arxiv_2612.15-blue)](https://arxiv.org/abs/2612.15928)
![architecture](https://img.shields.io/badge/LoopBit_Low_Bit_Loop-red)
![task](https://img.shields.io/badge/RL_for_Reasoning-magenta)
![organization](https://img.shields.io/badge/Weekends_Lab-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把稠密模型直接转成低比特环化模型：共享三值核加每轮 16-bit 低秩修正在 1.42 GB 下保住核心分，只训环参数的 RL 让 AIME 2025/26 平均分再涨 6.5 分。**</p>

+ **Look Ahead, Speak Once: Latent Reasoning Distilled from Privileged Solver Plans for Long-Horizon Visual Puzzles**
[![paper](https://img.shields.io/badge/Arxiv_2612.15-blue)](https://arxiv.org/abs/2612.15943)
![architecture](https://img.shields.io/badge/PLAR_Latent_Lookahead_Distillation-red)
![task](https://img.shields.io/badge/Agent_RL-magenta)
![organization](https://img.shields.io/badge/The_University_of_British_Columbia-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/AmirAbaskohi/PLAR)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用精确求解器的计划蒸馏视觉智能体的潜变量推理：每组潜变量解码再走一步的棋盘，在训练未见的更难谜题上 10 个潜变量达 60% 成功率，远超每步 486 token 的文本推理方案。**</p>

