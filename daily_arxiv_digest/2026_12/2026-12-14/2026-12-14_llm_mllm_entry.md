<!-- direction: llm_mllm -->

+ **FreeGround: Unifying 3D Free-Space and Object Grounding with Gaussian Mixture Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14271)
![architecture](https://img.shields.io/badge/Gaussian_Mixture_Density_Decoder-red)
![task](https://img.shields.io/badge/Visual_Grounding-magenta)
![organization](https://img.shields.io/badge/Carnegie_Mellon_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://freeground.github.io)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**FreeGround 把自然语言表达统一 grounding 到三维空间，用高斯混合密度同时覆盖自由空间、表面与物体，并在 ScanRefer 上取得 63.5 Acc@0.25 的仅 RGB 最好成绩。**</p>

+ **Residual Thinking Injection: Rethinking Soft Token Signals for LLM Reasoning Enhancement**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14564)
![architecture](https://img.shields.io/badge/Residual_Thinking_Injection-red)
![task](https://img.shields.io/badge/Reasoning-magenta)
![organization](https://img.shields.io/badge/Kuaikan_Inc.-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/TomySu404/ResidualThinking_Injection)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**残差思维注入把软 token 分布相对已生成 token 的差值写入第一层残差流，免训练即可提升数学推理，AIME2025 pass@8 提升 6.67–10.00 个百分点。**</p>

+ **Harness/Model Co-Design at the Architectural Level via Programmable Latent Context**
[![paper](https://img.shields.io/badge/Arxiv_2612.15-blue)](https://arxiv.org/abs/2612.15697)
![architecture](https://img.shields.io/badge/Programmable_Latent_Context-red)
![task](https://img.shields.io/badge/Agent-magenta)
![organization](https://img.shields.io/badge/MIT_CSAIL-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文把 harness 与模型的通信通道从文本换成可训练 latent，Activation Context 让冻结模型在检索问答、语料压缩与轨迹续写上用更少 token 保住信息。**</p>

+ **LoopExit: Prefill Early Exit with Cache Sharing for Looped Transformers**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17080)
![architecture](https://img.shields.io/badge/Midpoint_Prefill_Exit-red)
![task](https://img.shields.io/badge/Inference_Efficiency-magenta)
![organization](https://img.shields.io/badge/Meituan-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**LoopExit 让 looped Transformer 的 prefill 中途退出并跨轮共享 KV，不改写三段式骨架、不加参数，128K 上下文下 TTFT 加速 1.92–1.98 倍。**</p>

+ **Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch?**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17333)
![architecture](https://img.shields.io/badge/Chain_Of_Environments-red)
![task](https://img.shields.io/badge/Agent-magenta)
![organization](https://img.shields.io/badge/Meta_FAIR-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/facebookresearch/mini-frontier-lab)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Mini-Frontier-Lab 用 29 个开放式研究任务和 8 GPU 单节点模拟前沿模型研发循环，8 个前沿模型中最好者触达专家设定门槛的比例仅 3.4%。**</p>

+ **Fixed Memory, Long Context: Semantic Gravity Fields for Unmodified Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17084)
![architecture](https://img.shields.io/badge/Semantic_Gravity_Field-red)
![task](https://img.shields.io/badge/Long_Context-magenta)
![organization](https://img.shields.io/badge/SemGrav_Inc-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**语义引力场用固定大小场加磁盘轨道记忆替代 KV cache，常驻状态在 4K 到 4M token 恒为约 19 MB，4M 长度下 RULER 仍得 82.4 分。**</p>

+ **How Native Are Native Vision-Language Models?**
[![paper](https://img.shields.io/badge/Arxiv_2612.15-blue)](https://arxiv.org/abs/2612.15118)
![architecture](https://img.shields.io/badge/Controlled_Native_Encoder_VLM-red)
![task](https://img.shields.io/badge/VLM_Architecture-magenta)
![organization](https://img.shields.io/badge/Tsinghua_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**作者用同一套层、参数与数据搭出 native 与 encoder-based 两个 VLM 做受控对照，指出差距根源是深度被视觉编码与文本阅读共用，而非编码器本身质量。**</p>

+ **How Humans Could Tame AI Agents: Contract-Based, Ontology-Grounded and Verifiable Governance of LLM Agents**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18321)
![architecture](https://img.shields.io/badge/Contract_Monitor_Wrapper-red)
![task](https://img.shields.io/badge/Safety_Alignment-magenta)
![organization](https://img.shields.io/badge/University_of_Crete-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**TAME 用显式契约与模型外的确定性 monitor 约束 LLM agent，六条安全不变量在 Lean 4 中机器检验，GovBench 上挡住 31 个攻击、代价是拦掉 2 个合法任务。**</p>

+ **Looking Without Seeing: Visual Grounding Is Frozen at the Prompt in Vision-Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18988)
![architecture](https://img.shields.io/badge/Prompt_Time_Grounding-red)
![task](https://img.shields.io/badge/Visual_Grounding-magenta)
![organization](https://img.shields.io/badge/The_George_Washington_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/Mahyar-GH79/looking-without-seeing)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**对十个 2B 到 32B 的 VLM 做注意力 knockout 后发现，87% 的图像精度增益在 prompt 阶段就已锁定，生成期再读图像主要是冗余，还让字幕幻觉平均翻四倍。**</p>

+ **Recursive Dense Retrieval**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18472)
![architecture](https://img.shields.io/badge/Recursive_Dense_Retriever-red)
![task](https://img.shields.io/badge/Retrieval-magenta)
![organization](https://img.shields.io/badge/UKP_Lab_TU_Darmstadt-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**递归稠密检索用同一个指令条件编码器同时做单跳查询改写与多跳证据链跟随，四层三分支检索树在 MuSiQue 上取得 80.14 的 Recall@5，平均比最强基线高 5.8。**</p>

+ **How Far Can Draft Trees Go? Establishing and Approaching the Throughput Oracle in Speculative Decoding**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18604)
![architecture](https://img.shields.io/badge/Throughput_Oracle_Tree-red)
![task](https://img.shields.io/badge/Speculative_Decoding-magenta)
![organization](https://img.shields.io/badge/Chongqing_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文把投机解码的草稿树构造改写为端到端吞吐的分数规划并用混合整数规划精确求解，三模型五负载上平均比 Native EAGLE-3 提升 9.2%、最高 24.4%。**</p>

+ **Treecode Attention: Multipole Far-Field Approximations for Sub-Linear Long-Context LLM Decoding on GPUs**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18616)
![architecture](https://img.shields.io/badge/Multipole_Treecode_Attention-red)
![task](https://img.shields.io/badge/Sparse_Attention-magenta)
![organization](https://img.shields.io/badge/Inria-green)
[![project](https://img.shields.io/badge/project-blue)](https://gitlab.inria.fr/bramas/treecode-attention)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**多极 treecode 用连续远场修正替代硬驱逐式稀疏 KV，在 256k 上下文下 kernel 跑到 1,760 GB/s、GDDR7 峰值的 98.2%，只留 8.6% KV 字节仍能 3/3 命中 needle。**</p>

+ **Refusal Beyond Training Depth: Representation-Behavior Dissociation in Looped Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18672)
![architecture](https://img.shields.io/badge/SafeLoop_Activation_Intervention-red)
![task](https://img.shields.io/badge/Safety_Alignment-magenta)
![organization](https://img.shields.io/badge/Shanghai_UnitaryLab_Quantum_Technology_Co._Ltd.-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文发现 looped 模型在超训练深度外推时拒答表征与行为会分离，训练无关的 SafeLoop 在 1.4B 模型上把有效拒答率提高 29 个百分点，但仍受生成退化限制。**</p>

+ **R3Trace: Inspectable Long-Context Reasoning with Evidence Attribution**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18709)
![architecture](https://img.shields.io/badge/Multi_Stage_Evidence_Attribution-red)
![task](https://img.shields.io/badge/RAG-magenta)
![organization](https://img.shields.io/badge/University_of_Washington-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**R3Trace 把长上下文推理的证据归因拆成逐文档多阶段流水线并配可交互界面，在 140 万 token 语料上相对最强基线提升 20% 答案准确率与 28% 证据召回。**</p>

+ **HarnessKG: Evolving Hypergraph Memory for LLM Context Engineering**
[![paper](https://img.shields.io/badge/Arxiv_2612.19-blue)](https://arxiv.org/abs/2612.19018)
![architecture](https://img.shields.io/badge/Knowledge_Hypergraph_Memory-red)
![task](https://img.shields.io/badge/Agent_Memory-magenta)
![organization](https://img.shields.io/badge/University_of_Porto-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**HarnessKG 把 harness 的外部记忆结构化为知识超图并用进化循环搜索，冻结模型下三任务平均准确率从 29.3% 提到 54.0%，比 ACE 平均高 11.4 个百分点。**</p>

+ **SCHetch: Benchmarking VLMs for Verifiable PCB Schematic Reconstruction from Images**
[![paper](https://img.shields.io/badge/Arxiv_2612.19-blue)](https://arxiv.org/abs/2612.19037)
![architecture](https://img.shields.io/badge/PCB_Schematic_Benchmark-red)
![task](https://img.shields.io/badge/LLM_Evaluation-magenta)
![organization](https://img.shields.io/badge/University_of_California_San_Diego-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SCHetch 用 2171 个真实硬件设计的样本评测 13 个 VLM 的 PCB 原理图重建能力，最强的 GPT-6-Astra 平均 netlist Jaccard 也只有 51.9%。**</p>

