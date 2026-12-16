<!-- direction: llm_mllm -->

+ **Coda: Efficient Long-Context LLM Serving via Lossless KV Cache Offloading**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22688)
![architecture](https://img.shields.io/badge/Coda-red)
![task](https://img.shields.io/badge/KV_Cache-magenta)
![organization](https://img.shields.io/badge/University_of_Illinois_Urbana-Champaign-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Coda 将自投机解码与分层 KV 缓存协同设计：起草时 GPU 只保留稀疏 KV 子集，验证阶段每轮从主机内存加载一次完整 KV，并以 log 结构分段与层流水预取隐藏延迟，在无损前提下把长上下文生成吞吐较 vLLM 提升 1.30×-2.79×。**</p>

+ **SoloSpec: Turning Any LLM into Its Own Diffusion Drafter**
[![paper](https://img.shields.io/badge/Arxiv_2612.23-blue)](https://arxiv.org/abs/2612.23239)
![architecture](https://img.shields.io/badge/SoloSpec-red)
![task](https://img.shields.io/badge/Speculative_Decoding-magenta)
![organization](https://img.shields.io/badge/NVIDIA-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SoloSpec 只在冻结自回归模型的注意力层训练 LoRA，开启时一次前向双向起草块、关闭时同权重因果验证，并用预测继承、LiteTree 树验证与有损起草提升接受长度，跨七类目标模型每次验证多接受 1.3-2.3× token。**</p>

+ **MoMA: Query-Anchored Moment Merging for Reusable Video KV Caches**
[![paper](https://img.shields.io/badge/Arxiv_2612.24-blue)](https://arxiv.org/abs/2612.24377)
![architecture](https://img.shields.io/badge/MoMA-red)
![task](https://img.shields.io/badge/KV_Cache-magenta)
![organization](https://img.shields.io/badge/School_of_Future_Technology_South_China_University_of_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MoMA 用查询锚点周围的注意力加权矩一次性合并视觉 token，校正合并组的注意力质量与输出且无需按视频拟合；在三个 VLM、4x 与 8x 压缩共 12 个设置中 10 个取得最低平均答案 KL，并可与 4-bit 量化叠加。**</p>

+ **ClosurePlan: Executable and Least-Privilege Action-Space Compilation for Multi-Step Tool Planning via AND-OR Precondition Closure**
[![paper](https://img.shields.io/badge/Arxiv_2612.24-blue)](https://arxiv.org/abs/2612.24421)
![architecture](https://img.shields.io/badge/ClosurePlan-red)
![task](https://img.shields.io/badge/Tool_Use-magenta)
![organization](https://img.shields.io/badge/New_York_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ClosurePlan 将多步工具规划前的动作集选择建模为风险感知 AND-OR 前置条件闭包，证明其强 NP-hard，并以惰性割平面混合整数规划或 LP 认证打包求解，在五个目录、七个 planner 上消除缺失前置条件的工具，AppWorld 完成率 0.0% 升至 8.9-29.8%。**</p>

+ **On-Policy Self Distillation As Automatisation: When and Why Thinking Collapses in Reasoning Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17319)
![architecture](https://img.shields.io/badge/OPSD_Automatisation_Analysis-red)
![task](https://img.shields.io/badge/Reasoning_Distillation-magenta)
![organization](https://img.shields.io/badge/University_of_Mannheim-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**本文用 V-information 框架拆解 on-policy self-distillation 的 thinking collapse：特权上下文越长越相关，学生压缩推理越多；当上下文是模型自生成 rollout 时压缩转为崩溃，作者将其解释为练习驱动的推理自动化，并揭示学生继承教师对上下文的信任。**</p>

+ **Accelerating Learned Sparse Attention via Low-bit Indexing with Grouped Execution and Refinement**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17562)
![architecture](https://img.shields.io/badge/LIGER-red)
![task](https://img.shields.io/badge/Sparse_Attention-magenta)
![organization](https://img.shields.io/badge/Fudan_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/sjyouuuuug/Liger-DSA)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**LIGER 面向学习式稀疏注意力的索引器瓶颈：prefill 用低比特打分与 query/head 分组扩大共享候选池后精炼，decode 用低比特分数直方图定位 top-k 截断桶并保留原生 FP8 打分，在 DeepSeek-V3.2 128K 上取得 6.74× 加速与 98.34% 召回。**</p>

+ **ToolVisor: Interface Virtualization for Speculative Tool Execution by AI Agents**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17637)
![architecture](https://img.shields.io/badge/ToolVisor-red)
![task](https://img.shields.io/badge/Tool_Use-magenta)
![organization](https://img.shields.io/badge/Microsoft-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ToolVisor 通过虚拟化工具接口而非底层服务，让写操作可安全投机执行：写效果先记入会话私有日志并合并进真实读响应。部署于 Microsoft Copilot Tuning，虚拟化 713 个工具，推理期树搜索在 600 个 AutomationBench 任务上把 pass@1 从 48.6% 提到 77.0%。**</p>

+ **QiMeng-KernelAgent: Closing the Feedback-Action Loop for High-Performance Kernel Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18369)
![architecture](https://img.shields.io/badge/QiMeng_KernelAgent-red)
![task](https://img.shields.io/badge/Code_Agent-magenta)
![organization](https://img.shields.io/badge/Institute_of_Software_Chinese_Academy_of_Sciences-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**QiMeng-KernelAgent 用双层闭环修复 kernel 生成的反馈-动作断链：上层 PlanDSL 显式描述并行分解、数据流与流水并由形式化性能分析器定位瓶颈，下层可靠下降为 CUDA；在 A800/H100 上最高 5.24× 超专家库，DSA 任务 token 降 87.9%。**</p>

+ **Puget: A Spatiotemporal-Relevance Patch Pruner for High-Throughput Video LLMs**
[![paper](https://img.shields.io/badge/Arxiv_2612.19-blue)](https://arxiv.org/abs/2612.19674)
![architecture](https://img.shields.io/badge/Puget-red)
![task](https://img.shields.io/badge/Video_QA-magenta)
![organization](https://img.shields.io/badge/University_of_California_Berkeley-green)
[![project](https://img.shields.io/badge/project-blue)](https://puget-vl.github.io)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Puget 面向视频 LLM 的 patch 剪枝，联合评估 patch 的空间与时间相关性，并从目标视频 LLM 蒸馏、偏好微调裁剪偏好；在 4 个视频问答基准、Qwen3.5-9B 上，与既有 pruner 持平时上传后首 token 时间最高低 7.3×，同首 token 时间下比 Vista-LLM 高 9.7 点。**</p>

+ **CapKV: Caption-Indexed Sparse Visual KV Memory for Streaming Video Understanding**
[![paper](https://img.shields.io/badge/Arxiv_2612.19-blue)](https://arxiv.org/abs/2612.19683)
![architecture](https://img.shields.io/badge/CapKV-red)
![task](https://img.shields.io/badge/Video_Understanding-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CapKV 提出免训练流式视频记忆框架，将带时间戳的周期字幕与层间稀疏视觉 KV 状态关联于同一冻结 VLM：摄取时以 pre-RoPE 键聚类归档 KV 并保留近期缓冲，查询时按时间范围与字幕匹配路由回看，5.9× KV 压缩下取得 OVO-Bench 67.2% 与 StreamingBench RTVU 84.0%。**</p>

+ **Your KV Cache Quantizer Forgot to Subtract the Mean: Pre-RoPE Offset Removal with PRO-KV**
[![paper](https://img.shields.io/badge/Arxiv_2612.19-blue)](https://arxiv.org/abs/2612.19709)
![architecture](https://img.shields.io/badge/PRO_KV-red)
![task](https://img.shields.io/badge/KV_Cache-magenta)
![organization](https://img.shields.io/badge/College_of_Computing_and_Data_Science_Nanyang_Technological_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**PRO-KV 将低比特 KV cache 的精度崩溃追溯到所有 token 共享的 key 偏移：在 RoPE 之前从每个请求的 prompt 估计一个均值并减去、精确加回，无需训练或改格式。跨六个模型家族、最长 256K 上下文恢复精度，Qwen3-4B 的 AIME 从 60 题答对 1 题回升到 38 题。**</p>

+ **More Than Meets the Eye: When Text Overrides Correct Visual Answers in Multimodal LLMs**
[![paper](https://img.shields.io/badge/Arxiv_2612.20-blue)](https://arxiv.org/abs/2612.20239)
![architecture](https://img.shields.io/badge/EyeWitness-red)
![task](https://img.shields.io/badge/VQA-magenta)
![organization](https://img.shields.io/badge/School_of_Data_Science_University_of_Virginia-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文识别并测量 Visual Overwrite：多模态大模型从图像正确作答后会被误导性文字改成错误答案。EyeWitness 在 12 个模型、1,000 道开放式 VQA 上配对图像与冲突回答，发现误导注记覆盖八个开源模型 15-77% 的正确答案，并用激活 patch 与对比解码给出可测的鲁棒性目标。**</p>

+ **From Language to Weights: Models Can Inspect And Control Their Own Learning**
[![paper](https://img.shields.io/badge/Arxiv_2612.20-blue)](https://arxiv.org/abs/2612.20352)
![architecture](https://img.shields.io/badge/CORE_Alignment-red)
![task](https://img.shields.io/badge/Safety_Alignment-magenta)
![organization](https://img.shields.io/badge/Goodfire-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/goodfire-ai/language-to-weights)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文提出 insight distillation：模型先把策略写成可逐条测试的自然语言 insight，再在据此生成的解上微调，将上下文收益近乎无损地固化进权重；CORE Alignment 让模型同时学习任务 insight 与自写对齐原则，显著降低 reward hacking 并在 12 个组合中全部提升诚实表现。**</p>

+ **One Model, Two Failure Modes: Near-Orthogonal Hallucination Directions in Large Vision-Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.20-blue)](https://arxiv.org/abs/2612.20803)
![architecture](https://img.shields.io/badge/ORBIT-red)
![task](https://img.shields.io/badge/Multimodal_Hallucination-magenta)
![organization](https://img.shields.io/badge/University_of_the_Chinese_Academy_of_Sciences-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文发现开放生成与事实探针两类 LVLM 幻觉对应近乎正交的表征方向，在三种架构各层平均主角达 79 到 86.5 度，因果干预互不迁移；据此提出免训练 ORBIT，在 LLaVA-1.5 的 512-token 协议下把 CHAIRs 从 59.6% 降到 11.8%。**</p>

+ **DEFECT: Query-Calibrated Mixed-Precision KV Cache Compression for Long-Context LLM Serving**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22714)
![architecture](https://img.shields.io/badge/DEFECT-red)
![task](https://img.shields.io/badge/KV_Cache-magenta)
![organization](https://img.shields.io/badge/School_of_Computer_Science_Wuhan_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/Shyanko/DefectQuant)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DEFECT 以每个 RoPE 前的二维坐标对为统一单位做 KV cache 混合精度压缩：离线按查询能量加权学习二维候选码本并由全局求解器分配各头精度，运行时用 pair-major 存储与融合 Triton 解码重构。2.13 BPE 下媲美 2.41-4.61 BPE 基线，KV 存储较 BF16 减少 7.33×。**</p>

+ **ActiveTool Discovery and Retrieval for LLM Agents: From Relevance toExecution**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22756)
![architecture](https://img.shields.io/badge/ToolDerive-red)
![task](https://img.shields.io/badge/Tool_Use-magenta)
![organization](https://img.shields.io/badge/Department_of_Computer_Science_and_Engineering_University_of_North_Texas-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文把大工具目录下的工具发现拆成目标选择与查询渲染，发现 LLM 在暴露未满足前置条件时自主选前沿能力的比例至多 20%；提出由执行依赖反向推导缺失能力的 ToolDerive，20 次检索上限下解出 70.7% 任务，远高于 BRIA 的 17.3% 与 MCP-Zero 的 13.3%。**</p>

+ **Recognition Without Refusal: Latent-Gated Safety Repair for Romanized Hindi and Hinglish in Tiny Aya**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22788)
![architecture](https://img.shields.io/badge/LatentGate-red)
![task](https://img.shields.io/badge/Safety_Alignment-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/DivyamGupta12/Lexsi_AIS_Hackathon_2a4)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文审计 Tiny Aya Global 在五种书写形式上的安全漏洞：攻击成功率英文仅 10.7%，罗马化印地语却达 82.1%、Hinglish 达 55.4%，但模型激活仍编码有害性且共享英文拒绝方向。LATENTGATE 用 12k 参数探针路由重答，把三种印地语形式平均攻击成功率从 50.0% 降到 12.8%。**</p>

+ **Multimodal Authority Routing for Inference-Time Jailbreak Defense**
[![paper](https://img.shields.io/badge/Arxiv_2612.23-blue)](https://arxiv.org/abs/2612.23209)
![architecture](https://img.shields.io/badge/MAR-red)
![task](https://img.shields.io/badge/Safety_Alignment-magenta)
![organization](https://img.shields.io/badge/Tongji_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/haoqianwh/MAR)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MAR 把多模态越狱中的 read-to-execute 转变命名为 authority transfer，并提出免更新参数的白盒推理期防御：按离线标定的方向与阈值计算隐状态路由分数，仅对非良性路由的视觉与文本 token 做定向 K/V 干预，在三个多模态安全基准上降低攻击成功率并保持通用效用。**</p>

+ **HotSwap-VLM: Adaptive Token Reactivation via Dynamic Masking for Video-LLMs Under Extreme Compute Budgets**
[![paper](https://img.shields.io/badge/Arxiv_2612.24-blue)](https://arxiv.org/abs/2612.24366)
![architecture](https://img.shields.io/badge/HotSwap_VLM-red)
![task](https://img.shields.io/badge/Inference_Efficiency-magenta)
![organization](https://img.shields.io/badge/Korea_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**HotSwap-VLM 是免训练的视频大模型动态掩码方法：不永久剪掉低注意力视觉 token，而是将其保留为 cold token，在每层让其退出 query 计算却仍经 key-value 路径贡献，并用 hot token 隐状态变化估计其状态；1% 预算下保留 87.6% 精度、预填充加速 29.2 倍。**</p>

+ **SALTQ: Saliency-Allocated Low-Bit Trainability for Quantized LLM Fine-Tuning**
[![paper](https://img.shields.io/badge/Arxiv_2612.24-blue)](https://arxiv.org/abs/2612.24385)
![architecture](https://img.shields.io/badge/SALTQ-red)
![task](https://img.shields.io/badge/Quantization-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SALTQ 为低于 4 bit 的权重只量化微调分配可训练性：仅让舍入损失与更新影响都最大的少数激活列在部署位宽下完全可训练，其余量化组只学几乎免费的 zero-point，并用分段共享的通道置换聚成整组。INT2 下 GSM8K 领先基线至少 3.8 点，INT3 达到 FP16 QLoRA 水平。**</p>

+ **TileStream: A Codec-Guided Omni Model for Offline and Streaming Video Understanding**
[![paper](https://img.shields.io/badge/Arxiv_2612.24-blue)](https://arxiv.org/abs/2612.24502)
![architecture](https://img.shields.io/badge/TileStream-red)
![task](https://img.shields.io/badge/Omni_Model-magenta)
![organization](https://img.shields.io/badge/HKU-green)
[![project](https://img.shields.io/badge/project-blue)](https://kcz358.github.io/TileStream/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**TileStream 是编解码器引导的 omni VLM：按比特代价为每帧保留自适应空间粒度的 tile，把视觉、对齐音频与文本按因果一秒窗口交错，同一模型兼顾离线视频问答与流式音视频交互；约 10.2B token 单阶段后训练即可将视觉 token 减少 2.5-3.5 倍，OVO-Bench 达 63.08。**</p>

