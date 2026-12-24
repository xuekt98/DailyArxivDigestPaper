<!-- direction: llm_mllm -->

+ **Seeing the Past or Reading the Label? Claim-Level Measurement of Text Reliance and Error Propagation in VLM Descriptions of Historical Photographs**
[![paper](https://img.shields.io/badge/Arxiv_2612.33-blue)](https://arxiv.org/abs/2612.33987)
![architecture](https://img.shields.io/badge/MERLION_Bench-red)
![task](https://img.shields.io/badge/VQA-magenta)
![organization](https://img.shields.io/badge/The_Hong_Kong_Polytechnic_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/lin-du/MERLION-Bench)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MERLION-Bench 发布 782 张新加坡历史照片拆出的 59,394 条原子 claim 评测集，用遮文字与植入假地名两种扰动测出 8 个 VLM 把图上文字当事实：假地名采纳率 31%-84%，遮文字后地标准确率掉 19-46 分。**</p>

+ **Nested-MoE: Learning a Model Family Across Memory Budgets from One Pretrained MoE**
[![paper](https://img.shields.io/badge/Arxiv_2612.37-blue)](https://arxiv.org/abs/2612.37744)
![architecture](https://img.shields.io/badge/Nested_MoE-red)
![task](https://img.shields.io/badge/MoE-magenta)
![organization](https://img.shields.io/badge/Fudan_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://transl9.github.io/Nested-MoE/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Nested-MoE 用重校准反向专家排序与验证器保护联合蒸馏，把一份预训练 MoE 变成跨显存预算严格嵌套的完整专家子模型族；半容量下 Qwen3.5-35B-A3B 保留 97.1% 教师准确率、少占 45.9% 权重显存。**</p>

+ **Models See More Than They Say: The Answer Bottleneck in Multimodal Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.36-blue)](https://arxiv.org/abs/2612.36278)
![architecture](https://img.shields.io/badge/Guided_Answer_Space-red)
![task](https://img.shields.io/badge/VQA-magenta)
![organization](https://img.shields.io/badge/State_Key_Laboratory_of_Cognitive_Intelligence_University_of_Science_and_Technology_of_China-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**在 11 个多模态模型、TextVQA 与 GQA 上研究答案瓶颈：两选一依赖视觉 token 的层数比开放作答少 42% 模型深度；用另外两模型各 1 条答案构造候选集，可纠正目标模型三分之一开放作答错误、准确率 +2.49 分。**</p>

+ **Memory as Program: Should Agents Run Their Experience Instead of Rereading It?**
[![paper](https://img.shields.io/badge/Arxiv_2612.38-blue)](https://arxiv.org/abs/2612.38570)
![architecture](https://img.shields.io/badge/MemAP-red)
![task](https://img.shields.io/badge/Agent_Memory-magenta)
![organization](https://img.shields.io/badge/CFAR_IAIC_A*STAR-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/MemoryAsProgram/MemAP-code)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Memory as Program 把 agent 记忆编译成可执行程序：按决策上下文计算动作值并强制可采纳约束，WebArena 上 GPT-4o 成功率 61.9%、GPT-5 达 68.7%，最大规模下可迁移先例检索 Hit@5 是 A-MEM 的两倍。**</p>

+ **KVQSA: Lightweight Query-Selective Attention Heads for Zero-Backbone-Training Local Long-Context LLM Acceleration**
[![paper](https://img.shields.io/badge/Arxiv_2612.38-blue)](https://arxiv.org/abs/2612.38596)
![architecture](https://img.shields.io/badge/KVQSA-red)
![task](https://img.shields.io/badge/KV_Cache-magenta)
![organization](https://img.shields.io/badge/Key_Laboratory_of_High_Confidence_Software_Technologies_Ministry_of_Education_Peking_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/kvmem/kvqsa)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**KVQSA 冻结 100% 基座权重、只加不到 0.2% 参数的查询选择性路由头，8xA100 上 20.2 秒蒸馏完成；30B 模型 1M 上下文解码 49.85 到 47.71 tok/s，GPU-KV 解码加速 5.18x、显存 24.43 GB。**</p>

+ **Linear Indexer: Understanding and Accelerating DeepSeek Sparse Attention**
[![paper](https://img.shields.io/badge/Arxiv_2612.38-blue)](https://arxiv.org/abs/2612.38694)
![architecture](https://img.shields.io/badge/Linear_Indexer-red)
![task](https://img.shields.io/badge/Sparse_Attention-magenta)
![organization](https://img.shields.io/badge/Tencent-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Linear Indexer 发现 DeepSeek Lightning Indexer 去掉 head-wise ReLU 仍保留检索，于是把 64 个加权 query head 精确折叠成 1 个；256K 上下文下索引器加速 10.4x、端到端 TTFT 加速 1.39x，无需训练。**</p>

+ **Video KV Cache Compression via Coverage-Aware Selection**
[![paper](https://img.shields.io/badge/Arxiv_2612.31-blue)](https://arxiv.org/abs/2612.31482)
![architecture](https://img.shields.io/badge/CASK-red)
![task](https://img.shields.io/badge/KV_Cache-magenta)
![organization](https://img.shields.io/badge/KAIST_AI-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CASK 用「一个 KV 替换另一个 KV 的注意力输出一阶变化上界」定义成对替换代价，把视频 KV 缓存压缩写成最大化覆盖的单调次模问题并贪心求解，同预算下准确率最高提升 10.8%，视频生成质量也提升。**</p>

+ **NG-LoRA: Closed-Form Natural-Gradient Low-Rank Adaptation for Large Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.31-blue)](https://arxiv.org/abs/2612.31559)
![architecture](https://img.shields.io/badge/NG_LoRA-red)
![task](https://img.shields.io/badge/Training_Infrastructure-magenta)
![organization](https://img.shields.io/badge/University_of_Southern_California-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**NG-LoRA 用一次校准前向-反向传播估计 K-FAC 曲率，闭式求出曲率加权范数下的最佳 rank-r 自然梯度适配器作为 LoRA 初始化；7 个基准、3 个骨干、匹配 1000 步预算下平均准确率排第一。**</p>

+ **MANTA: Information-Adaptive Context Compression via Matryoshka Tokens and Tolerance-Conditioned Allocation**
[![paper](https://img.shields.io/badge/Arxiv_2612.32-blue)](https://arxiv.org/abs/2612.32455)
![architecture](https://img.shields.io/badge/MANTA-red)
![task](https://img.shields.io/badge/Long_Context_Compression-magenta)
![organization](https://img.shields.io/badge/Shanghai_Innovation_Institute-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/SII-ljh/MANTA)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MANTA 让压缩率成为推理时可连续调节的条件：Matryoshka tokens 提供任意长度有效前缀，Elastic Allocator 按内容逐块分配预算，平均 token-F1 相对最强同压缩比基线域内提升 9.3%、域外 5.4%。**</p>

+ **HALO: Hybrid Attention-Linear Block Diffusion Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.33-blue)](https://arxiv.org/abs/2612.33231)
![architecture](https://img.shields.io/badge/HALO-red)
![task](https://img.shields.io/badge/LLM_Architecture-magenta)
![organization](https://img.shields.io/badge/Tsinghua_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**HALO 把混合注意力-线性（Gated DeltaNet）骨干改成块扩散：Decomposed Bidirectional GDN 实现块内双向，Associative Draft Memory 提供稠密上下文；从 Qwen3.5-9B 仅轻量 SFT 的 HALO-9B 超过 100B LLaDA-2.1-flash。**</p>

+ **Perceiving Before Cognizing: Agentic Visual Enhancement for Robust Document Parsing**
[![paper](https://img.shields.io/badge/Arxiv_2612.34-blue)](https://arxiv.org/abs/2612.34107)
![architecture](https://img.shields.io/badge/AgenticDoc-red)
![task](https://img.shields.io/badge/Document_Understanding-magenta)
![organization](https://img.shields.io/badge/Meituan-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/Nevar07/AgenticDoc)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**AgenticDoc 把文档解析前的视觉增强定义为可学习的交互决策任务，并用 A2T-OPD 做动作级到 token 级的策略蒸馏；Wild-OmniDocBench 上 13 个解析器平均提升 7.15 分，干净基准 OmniDocBench v1.6 保持 +0.41。**</p>

+ **DroidForge: An Agentic Framework to Generate GUI Interaction Trajectories for Task Automation**
[![paper](https://img.shields.io/badge/Arxiv_2612.34-blue)](https://arxiv.org/abs/2612.34342)
![architecture](https://img.shields.io/badge/DroidForge-red)
![task](https://img.shields.io/badge/GUI_Agent-magenta)
![organization](https://img.shields.io/badge/Qualcomm_AI_Research-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DroidForge 从 Android 应用源码自动生成带程序化完成检查的 GUI 任务并采轨迹，得到覆盖 116 个开源应用、2,400 多个任务的 DroidCorpus；训练后小模型 AndroidWorld 达 87.1%、MobileWorld GUI-only 44.8%。**</p>

+ **Safety and KV Compression Do Not Couple: Harmfulness-Refusal-Guided Token Deletion against Jailbreaks**
[![paper](https://img.shields.io/badge/Arxiv_2612.37-blue)](https://arxiv.org/abs/2612.37759)
![architecture](https://img.shields.io/badge/HaRD-red)
![task](https://img.shields.io/badge/Safety_Alignment-magenta)
![organization](https://img.shields.io/badge/Guangzhou_Yunshan_Research_Institute_of_Artificial_Intelligence_Security-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/1752124/Harmfulness-Refusal-Guided-Token-Deletion)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文指出 KV 压缩与安全并不耦合，提出 HaRD 在 prefill 前按 harmfulness 到 refusal 方向检测越狱并删除越狱提示、保留有害 query；Llama-3.1-8B-Instruct 上 harm rate 从 69% 降到 10%，拒绝率从 30% 升到 86%。**</p>

+ **LLaVA-OneVision-2.5: Towards Codec-Native Full-Frame-Rate Streaming Intelligence**
[![paper](https://img.shields.io/badge/Arxiv_2612.38-blue)](https://arxiv.org/abs/2612.38897)
![architecture](https://img.shields.io/badge/LLaVA_OneVision_2_5-red)
![task](https://img.shields.io/badge/VLM_Architecture-magenta)
![organization](https://img.shields.io/badge/Glint_Lab-green)
[![project](https://img.shields.io/badge/project-blue)](https://evolvinglmms-lab.github.io/LLaVA-OneVision-2.5)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**LLaVA-OneVision-2.5 是 4B/9B 同权重的多模态模型族，用码流编码代价驱动 Adaptive Peak-Canvas 做 codec-native tokenization，支持最高 30 fps 流式视频；OV2.5-9B 在 22/23 个离线视频基准上超过 Qwen3.5-9B。**</p>

+ **Marlin: Recurrent KV Memory for Looped Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.39-blue)](https://arxiv.org/abs/2612.39723)
![architecture](https://img.shields.io/badge/Marlin-red)
![task](https://img.shields.io/badge/LLM_Architecture-magenta)
![organization](https://img.shields.io/badge/Simeron_Technologies-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Marlin 为 looped 语言模型加免参数递归 KV 记忆：软解码把隐状态投回输入嵌入流形，再写入起始 token 后的虚拟前缀 KV 槽；四个开源 looped 模型未见两跳准确率由 0.0% 升到 95.5%-99.6%。**</p>

