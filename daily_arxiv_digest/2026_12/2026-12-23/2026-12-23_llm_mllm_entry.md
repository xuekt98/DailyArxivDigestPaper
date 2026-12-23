<!-- direction: llm_mllm -->

+ **Delta-Softmax Attention: Unbounded Recall with Key-Selective Erasure and Constant-Memory Scaling**
[![paper](https://img.shields.io/badge/Arxiv_2612.20-blue)](https://arxiv.org/abs/2612.20844)
![architecture](https://img.shields.io/badge/Delta_Softmax_Attention-red)
![task](https://img.shields.io/badge/KV_Cache-magenta)
![organization](https://img.shields.io/badge/Hong_Kong_Metropolitan_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 Delta-Softmax Attention，用阈值化余弦核与页对齐擦除把全注意力改成按 key 可擦除，支持 0.0 B/tok 的 3:1 混合与 262K 状态 12.0× 压缩；在 Qwen3.5-9B 上以 0.38% 参数适配，LongBench v2 达 54.87%，超过全记忆的 53.28%。**</p>

+ **Look Where, Not Again: What Test-Time Zoom Buys Multimodal Models and Zoom Agents**
[![paper](https://img.shields.io/badge/Arxiv_2612.32-blue)](https://arxiv.org/abs/2612.32742)
![architecture](https://img.shields.io/badge/Zoom_Control_Probe-red)
![task](https://img.shields.io/badge/Test_Time_Compute-magenta)
![organization](https://img.shields.io/badge/Independent_Researcher-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**系统拆解 test-time zoom 的多种机制：在四个 MLLM 与最多五个基准上发现正确区域选择可恢复 86–98% 的 gold-crop 收益，并揭示 Mini-o3 等 zoom agent 的停止决策依赖证据内容，随机化工具返回会使其准确率下降 35 个点。**</p>

+ **Fixing the Errors That Flip Answers: Output-Weighted Low-Rank Correction for Quantized Vision-Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.20-blue)](https://arxiv.org/abs/2612.20204)
![architecture](https://img.shields.io/badge/OQER-red)
![task](https://img.shields.io/badge/Quantization-magenta)
![organization](https://img.shields.io/badge/Seoul_National_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 OQER：按输入激活与输出梯度二阶矩加权，对低比特 VLM 的量化残差做低秩重建，专修会翻转答案的误差方向；3-bit LLaVA-1.5-7B 上 rank 64 消除 57.5% POPE 与 33.1% MME 的教师分歧，rank 32 仍优于激活加权的 rank 64。**</p>

+ **NexTron: Next-Generation Training Engine for Frontier Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.20-blue)](https://arxiv.org/abs/2612.20313)
![architecture](https://img.shields.io/badge/NexTron-red)
![task](https://img.shields.io/badge/Training_Infrastructure-magenta)
![organization](https://img.shields.io/badge/Physion_Labs-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**NexTron 是 GPU 无关的训练引擎，把持久模型状态放主机 RAM、HBM 只存计算工作集；在 14 个 4B–2.8T 模型、8–224 张 H100 上 BF16 最高 54.9% MFU，MoE 预训练扩至 224 卡仍保持 97.5% 线性吞吐，支持 2.8T 模型百万 token 上下文训练。**</p>

+ **Cell Cache (C$^2$): Unlocking Updates in Compressed Memory**
[![paper](https://img.shields.io/badge/Arxiv_2612.20-blue)](https://arxiv.org/abs/2612.20420)
![architecture](https://img.shields.io/badge/Cell_Cache_C2-red)
![task](https://img.shields.io/badge/KV_Cache-magenta)
![organization](https://img.shields.io/badge/Shanghai_Jiao_Tong_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Cell Cache（C2）把合并式压缩记忆的每个槽拆成若干可寻址 cell，实现免训练的单 cell 覆盖更新；文本四次连续纠正准确率从 7.0% 升至 95.3%，流式视频更新准确率从 21.9% 升至 97.4%，存储仅为逐槽 delta-rule 记忆的二十分之一。**</p>

+ **Round the Sink, Not the Basis: Learned Sink Rounding for Low-Bit LLM Quantization**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21533)
![architecture](https://img.shields.io/badge/SinkRound-red)
![task](https://img.shields.io/badge/Quantization-magenta)
![organization](https://img.shields.io/badge/University_of_Science_and_Technology_of_China-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**发现学习型正交旋转主要在 attention sink 位置选择离散码，据此提出 SinkRound：保留免训练 Hadamard 旋转，仅为 sink token 学习静态逐通道舍入偏移；在四个家族的八个 LLM 上多数 3-bit 基准超过学习旋转基线，校准算力降一个数量级以上。**</p>

+ **Harmonizing Past and Present: Streaming Video Understanding via Complementary On-Policy Self-Distillation**
[![paper](https://img.shields.io/badge/Arxiv_2612.26-blue)](https://arxiv.org/abs/2612.26075)
![architecture](https://img.shields.io/badge/StreamDuo-red)
![task](https://img.shields.io/badge/Video_Understanding-magenta)
![organization](https://img.shields.io/badge/The_Hong_Kong_Polytechnic_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://polyu-vclab.github.io/StreamDuo-page/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**StreamDuo 用紧凑片段字幕做历史记忆、近期原始帧做实时感知，构造 History/Realtime 两名特权教师做 on-policy 自蒸馏；OVO-Bench 4B/8B 达 72.65%/74.51%（8B 超 OASIS-8B 6.83 个点），StreamingBench 达 82.67%/83.31%。**</p>

+ **MinervaE: Training an Open-Source Multilingual MoE with Two Pivot Languages**
[![paper](https://img.shields.io/badge/Arxiv_2612.27-blue)](https://arxiv.org/abs/2612.27322)
![architecture](https://img.shields.io/badge/MinervaE-red)
![task](https://img.shields.io/badge/Pretraining-magenta)
![organization](https://img.shields.io/badge/Sapienza_NLP_Group-green)
[![project](https://img.shields.io/badge/project-blue)](https://huggingface.co/sapienzanlp/minervae)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MinervaE 是开源多语 MoE，20B 总参、3B 每 token 激活，在 24 种欧洲语言约 8.3T token 上以英意双枢轴预训练，配 128K 词表双枢轴 tokenizer 与三阶段课程，公开训练数据、中间 checkpoint 与文档，意大利语语言文化基准表现领先。**</p>

+ **Probability-Guided Reasoning: A New Elastic Test-Time Reasoning Paradigm**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29759)
![architecture](https://img.shields.io/badge/PGR-red)
![task](https://img.shields.io/badge/Test_Time_Compute-magenta)
![organization](https://img.shields.io/badge/Meta-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 PGR，用答案概率与路径概率两种按需读取的中间信号驱动弹性测试时推理，兼做单路径早停与多路径加权融合，并提供轻量门控 LoRA 校准；在 1.7B–816B 的八个模型上超过投票基线，Banking77 约 95%。**</p>

+ **Learn in Space: On-Policy Distillation via Spatial Divergence for Vision-Centric Reasoning**
[![paper](https://img.shields.io/badge/Arxiv_2612.30-blue)](https://arxiv.org/abs/2612.30065)
![architecture](https://img.shields.io/badge/MixOPD-red)
![task](https://img.shields.io/badge/Reasoning_Distillation-magenta)
![organization](https://img.shields.io/badge/ECNU-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MixOPD 用空间一致性校准视觉推理的 on-policy 蒸馏：以 Teacher-forced 约束搜索估计教师支持的框分布，再按空间散度重加权 grounding token 的损失；TreeBench 上 Qwen3-VL-8B 的 mIoU 由 0.28 提至 0.46，准确率由 50.0% 提至 53.3%。**</p>

+ **Reframing GUI Grounding as Intent-Level Object Detection**
[![paper](https://img.shields.io/badge/Arxiv_2612.32-blue)](https://arxiv.org/abs/2612.32063)
![architecture](https://img.shields.io/badge/IntentLoc-red)
![task](https://img.shields.io/badge/Visual_Grounding-magenta)
![organization](https://img.shields.io/badge/Tsinghua_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://intentloc.vercel.app/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**IntentLoc 把 GUI grounding 重构成意图级目标检测，用语义查询让检测器具备意图理解、以 Crosshair Attention 定位小目标，并发布 Atypical-GUI-Bench；同等骨干与数据下四个基准、两种规模平均超坐标预测基线 10.6 个点。**</p>

+ **Beyond Recursion Depth: Understanding and Learning Update Strength in Token-Routed Recursive Transformers**
[![paper](https://img.shields.io/badge/Arxiv_2612.32-blue)](https://arxiv.org/abs/2612.32628)
![architecture](https://img.shields.io/badge/ReZero_MoR-red)
![task](https://img.shields.io/badge/LLM_Architecture-magenta)
![organization](https://img.shields.io/badge/Huawei_Technologies_Canada_Co._Ltd.-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**为 token-choice MoR 提出逐层递归与递归级共享两种 ReZero 式残差门，把额外 pass 的更新幅度与递归深度解耦；29.70B token、深度 3 下 NLL 为 2.8679/2.8615、均值零样本准确率 41.0%/41.2%，优于 Token-choice MoR。**</p>

+ **Routing the Speculation: Expert-Activation Footprint as a Missing Dimension in MoE Speculative Decoding**
[![paper](https://img.shields.io/badge/Arxiv_2612.32-blue)](https://arxiv.org/abs/2612.32635)
![architecture](https://img.shields.io/badge/Footprint_Tree_Picker-red)
![task](https://img.shields.io/badge/Speculative_Decoding-magenta)
![organization](https://img.shields.io/badge/York_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**揭示 MoE 投机解码的验证成本由树激活的不同专家数（专家激活覆盖度）主导，而非 draft token 数；在 SGLang 中加入该成本项使 R² 从 0.78 升到 0.92，据此选树形在高负载下 goodput 最高达静态默认的 2×、比架构盲预算高 63%。**</p>

+ **Construct Before You Repair: Surrogate Contexts for Non-Prefix KV Cache Reuse**
[![paper](https://img.shields.io/badge/Arxiv_2612.32-blue)](https://arxiv.org/abs/2612.32638)
![architecture](https://img.shields.io/badge/SurroKV-red)
![task](https://img.shields.io/badge/KV_Cache-magenta)
![organization](https://img.shields.io/badge/University_of_California_Santa_Cruz-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SurroKV 是免训练的代理上下文缓存构造法：每个可复用 chunk 在一个固定、与请求无关的代理上下文后编码，代理上下文建完即弃；在 RULER、LongBench、HELMET 上相对现有方法提升 2.1%–12.7%，且不增加在线延迟。**</p>

+ **Clicking the Past: When Screen History Misdirects Computer-Use Agents**
[![paper](https://img.shields.io/badge/Arxiv_2612.33-blue)](https://arxiv.org/abs/2612.33907)
![architecture](https://img.shields.io/badge/Decoupled_Grounding-red)
![task](https://img.shields.io/badge/Computer_Use-magenta)
![organization](https://img.shields.io/badge/Microsoft-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**揭示 computer-use agent 的 clicking the past 失效：屏幕历史会把点击拉向目标旧位置，干扰主要在 prefill 阶段；提出免训练的 Decoupled Grounding（历史识别目标、当前帧单独定位），七个主模型消失线索准确率从 0–16% 提至 90–97%。**</p>

+ **Self-Managing Agent Teams Achieve Collective Intelligence**
[![paper](https://img.shields.io/badge/Arxiv_2612.34-blue)](https://arxiv.org/abs/2612.34628)
![architecture](https://img.shields.io/badge/SMAT-red)
![task](https://img.shields.io/badge/Multi_Agent-magenta)
![organization](https://img.shields.io/badge/Huazhong_University_of_Science_and_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出自管理 agent 团队 SMAT，每位成员都有权改变团队构成（加入、暂停、恢复、离开）并维护共享上下文；在 ProgramBench、SWE-sweep、Terminal-Bench 4.1 上同成本超越编排式与去中心团队，3 小时用最多 147 个活跃 agent 建成 SMT 求解器。**</p>

+ **Fewer Tokens, Fewer Layers: Efficient Vision Token Pruning and On-Policy Distillation to Accelerate VLMs**
[![paper](https://img.shields.io/badge/Arxiv_2612.34-blue)](https://arxiv.org/abs/2612.34850)
![architecture](https://img.shields.io/badge/FlashPruner_LoFT-red)
![task](https://img.shields.io/badge/Inference_Efficiency-magenta)
![organization](https://img.shields.io/badge/The_Hong_Kong_University_of_Science_and_Technology_Guangzhou-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**加速 VLM 的 prefill 与 decode：FlashPruner 免注意力图筛选视觉 token，LoFT 用 on-policy 蒸馏把 FlashPruner 与早期语言层训成自投机 draft；MVBench 上 TTFT 快 1.5×、解码快 2×，仅留 10% token 保持 96.8% 相对准确率。**</p>

+ **DemandKV: Learned Sparse Attention with Tiered KV Caching for LLM Serving**
[![paper](https://img.shields.io/badge/Arxiv_2612.35-blue)](https://arxiv.org/abs/2612.35756)
![architecture](https://img.shields.io/badge/DemandKV-red)
![task](https://img.shields.io/badge/KV_Cache-magenta)
![organization](https://img.shields.io/badge/King_Abdullah_University_of_Science_and_Technology_KAUST-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DemandKV 把冻结权重上的学习型稀疏注意力与按需分页主机-显存 KV 缓存结合：全量 KV 留主机 DRAM，HBM 每 token 每 KV 头仅存 68 B 路由索引，4 张 H200 上 27B–109B 模型匹配 Full-KV 准确率，SLO 内请求容量最高 1.81×。**</p>

+ **Just-in-Time Speculative Decoding**
[![paper](https://img.shields.io/badge/Arxiv_2612.35-blue)](https://arxiv.org/abs/2612.35758)
![architecture](https://img.shields.io/badge/Kernel_Regression_Draft-red)
![task](https://img.shields.io/badge/Speculative_Decoding-magenta)
![organization](https://img.shields.io/badge/Université_Paris-Saclay_CNRS_LISN-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**即时期投机解码在生成过程中在线学习 draft：对目标 LLM 的隐藏表示拟合核回归模型，每次验证后用闭式解高效更新，无需离线训练即可用于任意现成模型；在 0.6B 到 70B 的七个 LLM 上取得 2.0×–2.7× 加速。**</p>

+ **GroupIndex: Accelerating Sparse Attention via Learned Cross-Query Indexing**
[![paper](https://img.shields.io/badge/Arxiv_2612.37-blue)](https://arxiv.org/abs/2612.37542)
![architecture](https://img.shields.io/badge/GroupIndex-red)
![task](https://img.shields.io/badge/Sparse_Attention-magenta)
![organization](https://img.shields.io/badge/Tencent-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**GroupIndex 训练 Surrogate Indexer 联合学习逐头查询聚合与打分投影，恢复原生 indexer 对各 query 选择的并集；在 DeepSeek-V4-Flash 上 64K–1M 上下文匹配全扫描准确率，1M 时 indexer 提速最高 15.7×、端到端 prefill 最高 1.92×。**</p>

