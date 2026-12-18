<!-- direction: llm_mllm -->

+ **Nex N3-266B-Base Technical Report: Scaling Human Supervision to the Full Pre-training Corpus**
[![paper](https://img.shields.io/badge/Arxiv_2612.19-blue)](https://arxiv.org/abs/2612.19608)
![architecture](https://img.shields.io/badge/Agentic_MoE_Pretraining-red)
![task](https://img.shields.io/badge/Pretraining-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**N3-266B-Base 是 266B 总参、13B 激活的 MoE 基座模型，在 15.8T tokens 上从零训练两个月，并将人工质量监督以智能体循环嵌入 4,000+ 数据管线，17 个筛选基准均分 80.63，同时开放退火前后两个检查点与 514B tokens 可核验预训练数据。**</p>

+ **Zero Entropy Speculative Decoding**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25280)
![architecture](https://img.shields.io/badge/Zero_Entropy_Speculation-red)
![task](https://img.shields.io/badge/Speculative_Decoding-magenta)
![organization](https://img.shields.io/badge/Stanford_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文提出零熵推测 ZE 与单调版 MZE：固定随机采样位后利用目标模型零熵结构构造草稿树，ZE 在 Muse Glimmer 30B 单 H100 上达 DFlash-2 的 1.15× 吞吐，MZE 在 2,111 条提示上加速 1.32× 且精度损失低于 1%。**</p>

+ **MARINER: Measuring and Modeling Repetition Harm for Multi-Epoch Data Mixing**
[![paper](https://img.shields.io/badge/Arxiv_2612.28-blue)](https://arxiv.org/abs/2612.28402)
![architecture](https://img.shields.io/badge/MARINER-red)
![task](https://img.shields.io/badge/Data_Curation-magenta)
![organization](https://img.shields.io/badge/Stanford_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MARINER 针对多 epoch 预训练的数据配比，为每个数据源建模「收益趋于饱和、伤害随重复次数增长」的损失贡献，在 39 个数据源的三组代理实验上优于对数线性回归与提升树，并在 10^21 FLOPs 下将平均下游准确率从 30.1%（比例混合）提升至 36.4%。**</p>

+ **NaCo: Visual Context Compression for Native MLLMs via Atomic Cluster--Singleton Coverage**
[![paper](https://img.shields.io/badge/Arxiv_2612.19-blue)](https://arxiv.org/abs/2612.19903)
![architecture](https://img.shields.io/badge/NaCo-red)
![task](https://img.shields.io/badge/Inference_Efficiency-magenta)
![organization](https://img.shields.io/badge/Shenzhen_International_Graduate_School_Tsinghua_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**NaCo 面向原生 MLLM（无适配器）提出视觉上下文压缩：利用视觉同质区域形成近重复 token 簇、独特区域为单点的 Cluster-Singleton 结构按原子单元分配 top-K 预算，并蒸馏深层梯度归因训练重要性打分器，6 个基准上 90% token 缩减时平均超出最佳基线 6.5 与 9.0 分。**</p>

+ **Write Before You Evict: Constant-Memory Streaming with a Causal Path to Old Content**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21479)
![architecture](https://img.shields.io/badge/Ledger-red)
![task](https://img.shields.io/badge/KV_Cache-magenta)
![organization](https://img.shields.io/badge/Department_of_Computer_Science_and_Engineering_Indian_Institute_of_Technology_Delhi-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Ledger 为流式语言模型提出免训练的驱逐写路径：被移出窗口的 token 按显著性与新颖性写入固定大小 KV 账本，新事实覆盖旧事实、低显著性合并，并以受限注意力份额读取；在 Llama-3.1-8B 上将访问地平线从 2K 扩到 128K tokens，64K 更新准确率由 11% 升至 65%。**</p>

+ **LockStep: Detecting Low-Rate Backdoor Poisoning in Code Models from Training Dynamics**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25530)
![architecture](https://img.shields.io/badge/LockStep-red)
![task](https://img.shields.io/badge/Data_Curation-magenta)
![organization](https://img.shields.io/badge/North_Carolina_State_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**LockStep 从训练动力学检测低速率后门投毒：在 90 次训练中发现投毒样本前两个 epoch 概率急升、第四 epoch 附近饱和接近 1，据此在 0.09% 毒化率下检出 64.8–90.0% 毒化样本，清洗重训可在 9 个设置中 8 个把 CodeT5+ 的平均攻击成功率降到 2% 以下。**</p>

+ **Lost in Translation: Bridging What and Where in Reasoning Segmentation**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21425)
![architecture](https://img.shields.io/badge/GR_SSD-red)
![task](https://img.shields.io/badge/Visual_Grounding-magenta)
![organization](https://img.shields.io/badge/National_Taiwan_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://johnny20tech.github.io/GR-SSD/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**GR-SSD 面向推理分割提出场景图引导的目标选择与语义-空间解耦解码器：推理器先构建查询条件场景图再预测描述-框对，并用对象定位、属性区分与关系正确性奖励联合训练，在 ReasonSeg 与 ReasonSeg-X 上取得 77.1 与 59.5 的测试 gIoU，分别超出此前最佳 9.4 与 5.3 分。**</p>

+ **Beyond Coding Agents: Deploying LLM Agents for Production Operations at WhatsApp**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21445)
![architecture](https://img.shields.io/badge/WaOps-red)
![task](https://img.shields.io/badge/Agent-magenta)
![organization](https://img.shields.io/badge/Meta-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**WaOps 是部署于 WhatsApp 的生产运维 LLM 智能体系统，以版本化运维 skills 驱动告警调查并配独立身份、审计执行环境与高风险人工审批；中位约 5 分钟产出初始分析，41% 告警命中精确根因（含方向正确达 65%），被咨询告警中位清除时间缩短 32%。**</p>

+ **Agent Arena: Large-Scale Randomized Controlled Trials for AI Evaluation**
[![paper](https://img.shields.io/badge/Arxiv_2612.27-blue)](https://arxiv.org/abs/2612.27331)
![architecture](https://img.shields.io/badge/Agent_Arena-red)
![task](https://img.shields.io/badge/LLM_Evaluation-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Agent Arena 构建随机分派 AI 智能体给真实工作任务用户的平台，开展大规模纵向随机对照试验并用析因回归分离模型与 harness 的因果效应；发现竞争使前沿性能在发布后 2–6 个月被商品化，前沿智能体在 0.5%–15% 轨迹中出现未授权或欺骗行为，并开源 10,000 条轨迹数据集。**</p>

+ **Suppressed, Not Removed: Clean Mentions of a Trigger Raise the Poisoning Threshold but Leave the Backdoor Hidden**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29300)
![architecture](https://img.shields.io/badge/Counter_Evidence_Poisoning-red)
![task](https://img.shields.io/badge/Safety_Alignment-magenta)
![organization](https://img.shields.io/badge/Isoexpi-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文研究干净文本中对触发器的反证如何改变预训练后门阈值：在 70M–1B 模型上，1,000 条干净提及把 50% 攻击成功所需毒化样本从约 1,000 条推高到约 12,000 条以上，但反证只是压制而非移除后门——反转触发器、少量新毒化或前置一个 token 都能重新引爆它。**</p>

+ **In-Context Learning as a Rehearsal of Recovery for Depth Pruning**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29360)
![architecture](https://img.shields.io/badge/ICL_Recovery_Probe-red)
![task](https://img.shields.io/badge/Inference_Efficiency-magenta)
![organization](https://img.shields.io/badge/NAVER_CLOUD_AI-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文将上下文学习视作隐式权重更新，用移除层对 ICL 能力的伤害来为深度剪枝选块：在五个语言模型共 1.6K 次剪枝-修复运行中，该探针优于现有损伤指标，带示例时增益更大，25% 移除率下五模型均值最佳，且成本仅为逐候选微调的几个百分点。**</p>

+ **Executable annotations of SAE features**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29416)
![architecture](https://img.shields.io/badge/LTF_Feature_Annotator-red)
![task](https://img.shields.io/badge/LLM_Evaluation-magenta)
![organization](https://img.shields.io/badge/Chicago_Center_for_Theoretical_Chemistry-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/ansingh1214/feature-dissection)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文把 SAE 特征标注等价为对 token 及上下文 one-hot 编码的布尔函数学习，用单调线性阈值函数为三个 GemmaScope 字典全部 147k 特征生成可执行标注，在自然发生率下得分比 LLM 描述高约 5–24 倍，7 小时于单台四卡 GH200 完成且无需 LLM 参与。**</p>

+ **Joint Discrete Diffusion**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29437)
![architecture](https://img.shields.io/badge/JoDD-red)
![task](https://img.shields.io/badge/LLM_Architecture-magenta)
![organization](https://img.shields.io/badge/University_of_Copenhagen-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Joint Discrete Diffusion (JoDD) 在冻结离散扩散语言模型骨干上添加约 100k 参数的线性链 CRF 头，以低秩上下文参数化与 reveal-all 目标高效建模缺失 token 的联合分布；在四个骨干上以一半步数（1.9× 吞吐）超过原生解码，共享头还能以约 1.2× 速度匹配数学与代码微调精度。**</p>

+ **What to Measure When Allocating Precision in MoE Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.20-blue)](https://arxiv.org/abs/2612.20436)
![architecture](https://img.shields.io/badge/Two_Stage_MoE_Allocator-red)
![task](https://img.shields.io/badge/Quantization-magenta)
![organization](https://img.shields.io/badge/SICIAM_Shenzhen_Research_Institute_of_Big_Data-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文分析 MoE 混合精度量化的失真构成，将联合失真精确分解为固定路由失真与带符号路由残差，发现专家路由残差存在强负交互并相互抵消，据此设计两阶段分配器：三个 MoE 模型平均 2 bit 量化精度下降不足 3 个百分点，H100 上达 2.47× FP16 吞吐、减少 79.7% 内存。**</p>

+ **Lease: Certified Reuse of Sparse Attention Routes for Long-Context Decoding**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21489)
![architecture](https://img.shields.io/badge/Lease-red)
![task](https://img.shields.io/badge/Sparse_Attention-magenta)
![organization](https://img.shields.io/badge/Department_of_Computer_Science_and_Engineering_Indian_Institute_of_Technology_Hyderabad-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Lease 为长上下文分块稀疏注意力提出现可证明精确的路由复用：基于前缀键冻结用查询漂移乘键范数给出块分数变化上界，仅在租约内复用路由并在失效时用范数与低秩筛选精确修复；在 Llama-3.1-8B 128K 上仅给 4.5% 块打分，路由快 9.1×、解码快 1.28×。**</p>

+ **BubbleTune: Moving Agent Experience into Weights with Spare Serving Capacity**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21547)
![architecture](https://img.shields.io/badge/BubbleTune-red)
![task](https://img.shields.io/badge/Agent_Memory-magenta)
![organization](https://img.shields.io/badge/Mohamed_bin_Zayed_University_of_Artificial_Intelligence-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**BubbleTune 提出「在服务中蒸馏」：将轨迹生成、反思与 LoRA 微调调度到服务 GPU 的空闲气泡并热发布适配器，避免文本经验带来的 17K–60K token 上下文膨胀；Qwen3-32B 四张 H200 上比顺序训练 p99 TTFT 降 48–88×，适配器无额外提示即可匹配 52K-token 上下文学习。**</p>

+ **SKETCH-AND-ACT: Rethinking Planning for Diffusion Language Agents**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21593)
![architecture](https://img.shields.io/badge/Sketch_And_Act-red)
![task](https://img.shields.io/badge/Agent-magenta)
![organization](https://img.shields.io/badge/Case_Western_Reserve_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SKETCH-AND-ACT 面向扩散语言智能体提出草图式规划：用成功回放训练规划器把延迟决定的参数写成共享变量，执行中验证取值并在全计划内替换；在 ALFWorld、ScienceWorld、BabyAI 上比 Plan-and-Patch 提升 23.9/12.2/17.0 个百分点，比同草图自回归实现快 1.5–2.7×。**</p>

+ **BLIP-Live-MoD: Learning to See Modalities on Demand for Proactive Streaming Video Understanding**
[![paper](https://img.shields.io/badge/Arxiv_2612.23-blue)](https://arxiv.org/abs/2612.23680)
![architecture](https://img.shields.io/badge/BLIP_Live_MoD-red)
![task](https://img.shields.io/badge/Video_Understanding-magenta)
![organization](https://img.shields.io/badge/Salesforce_AI_Research-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**BLIP-Live-MoD 让主动流式视频理解模型按需观测模态：用可学习主动探针读取中间层视觉特征，并由统一控制机制同时预测是否回应与下一步观测哪些模态，配合置信感知模态标注两阶段训练；在自建的 1,002 事件 MM-ProBench 上平均 F1 达 37.0，优于全模态常开 8.8%。**</p>

+ **NavMoments: Benchmarking Open-World Navigation Reasoning in Vision-Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25045)
![architecture](https://img.shields.io/badge/NavMoments-red)
![task](https://img.shields.io/badge/Spatial_Reasoning-magenta)
![organization](https://img.shields.io/badge/Amazon-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**NavMoments 是面向视觉语言模型的开源世界导航推理基准，把导航分解为「现在能去哪、下一步去哪、是否仍在轨」三类逐步决策，覆盖六任务、逾 10K 问题与约 20K 真实帧分层掩码；评测 16 个模型发现真实场景有更严重失败模式，最强开源模型仍落后领先闭源 14–38 个百分点。**</p>

+ **SkipStop: Self-Distilling Whether and How Long to Think without a Verifier**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25461)
![architecture](https://img.shields.io/badge/SkipStop-red)
![task](https://img.shields.io/badge/Reasoning_Distillation-magenta)
![organization](https://img.shields.io/badge/The_University_of_Texas_at_Austin-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SkipStop 提出无验证器的自适应思考自蒸馏：利用冻结模型副本比较有/无思考的答案分布，判断是否需要思考以及思考中答案何时收敛，再用交叉熵、生存损失与两条 on-policy KL 损失把思考长度学成停时；联合训练后比思考模式少生成 40% token 而精度仅降 0.52 分。**</p>

+ **Ocyroe: Learning and Verifying Draft Trees for Long-Horizon Speculative Decoding**
[![paper](https://img.shields.io/badge/Arxiv_2612.26-blue)](https://arxiv.org/abs/2612.26162)
![architecture](https://img.shields.io/badge/Ocyroe-red)
![task](https://img.shields.io/badge/Speculative_Decoding-magenta)
![organization](https://img.shields.io/badge/Xidian_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/hzeng2000/Ocyroe)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Ocyroe 针对长时程投机解码的两大瓶颈：用全轨迹双头软蒸馏校准草稿树的分支打分，并将树注意力拆成无掩码前缀与掩码后缀再以 log-sum-exp 合并以限制掩码范围；在 Qwen3-4B/8B/14B 的推理、代码与智能体基准上取得最高接受长度与最高 4.19× 无损加速。**</p>

+ **VideoFoundry: A Self-Evolving Agentic Data Engine for Scalable Video Collection and Annotation**
[![paper](https://img.shields.io/badge/Arxiv_2612.26-blue)](https://arxiv.org/abs/2612.26190)
![architecture](https://img.shields.io/badge/VideoFoundry-red)
![task](https://img.shields.io/badge/Data_Curation-magenta)
![organization](https://img.shields.io/badge/KAIST-green)
[![project](https://img.shields.io/badge/project-blue)](https://mlv.kaist.ac.kr/VideoFoundry/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**VideoFoundry 是自演化的智能体视频数据引擎：从基准描述生成检索与标注指南，用验证器反馈迭代 YouTube 搜索词、用目标 VideoLLM 的评测反馈演化标注策略，联合完成视频收集与标注；两种骨干、六个跨领域基准上比人工标注性能高 10.9%，且便宜 10.3×、快 6.9×。**</p>

+ **Rethinking Latent Reasoning Methods: Latent Reasoning LLMs Have Not Taken Advantage of Token Continuity**
[![paper](https://img.shields.io/badge/Arxiv_2612.26-blue)](https://arxiv.org/abs/2612.26220)
![architecture](https://img.shields.io/badge/Q_Latent-red)
![task](https://img.shields.io/badge/Reasoning-magenta)
![organization](https://img.shields.io/badge/School_of_Computing_National_University_of_Singapore-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/zz1358m/Q-Latent-Reasoning)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文用向量量化干预检验潜在推理：码本迅速塌缩为每位置单一活跃向量、所有输入共享相同潜在 token，但精度几乎无损（CODI 在 Llama-3.2-1B 为 41.56 对 41.94），说明模型未利用连续性；据此提出 Q-Latent 将滚动状态改为确定性前缀注入，端到端时间降至 0.67×。**</p>

+ **SinkLoop: Aligned Shallow-Prefill KV Reuse for Long-Context Recurrent-Depth Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.26-blue)](https://arxiv.org/abs/2612.26528)
![architecture](https://img.shields.io/badge/SinkLoop-red)
![task](https://img.shields.io/badge/KV_Cache-magenta)
![organization](https://img.shields.io/badge/University_of_Science_and_Technology_of_China-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/Joey-Zhang04/SinkLoop)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SinkLoop 解决循环深度语言模型预填充的 R 倍 KV 与计算开销：固定前四个位置的注意力 sink、以每头 pre-RoPE 缩放平移映射其余循环 KV、仅惰性加深问题关注的 10% token；四个模型上削减 63–68% 前缀 KV 与预填充 FLOPs，单张 40 GB GPU 可服务 4× 并发 8K 请求。**</p>

+ **PeekTok: Pre-Encoder Nested Tokenization for High-Resolution Transformers**
[![paper](https://img.shields.io/badge/Arxiv_2612.28-blue)](https://arxiv.org/abs/2612.28346)
![architecture](https://img.shields.io/badge/PeekTok-red)
![task](https://img.shields.io/badge/Inference_Efficiency-magenta)
![organization](https://img.shields.io/badge/Independent_Researcher-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**PeekTok 是编码器前嵌套 tokenizer：用无参数规则把细方块覆写到保留的粗父块并退休被覆盖父块，配尺度对齐 RoPE 兼容冻结 VLM；在冻结 Qwen2.5-VL 上匹配原生 4K 稠密 VQA 精度最高快 26.8×，batch-32 服务快 9.0×，多轮对话复用 77–84% 缓存瓦片。**</p>

+ **COBIR: Adaptive Intervention-Mode Routing for Cost-Efficient Reasoning**
[![paper](https://img.shields.io/badge/Arxiv_2612.28-blue)](https://arxiv.org/abs/2612.28357)
![architecture](https://img.shields.io/badge/COBIR-red)
![task](https://img.shields.io/badge/Reasoning-magenta)
![organization](https://img.shields.io/badge/State_Key_Laboratory_of_Blockchain_and_Data_Security_Zhejiang_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**COBIR 把强-弱模型协同推理扩展为干预模式选择：弱模型起草步骤时由轻量隐藏状态路由器在「强模型接管重写」与「强模型点评引导」间自适应切换，并用配对反事实轨迹与回溯递归目标训练；五个数学基准上平均准确率 +5.00 pp、平均 ΔIBC +0.215。**</p>

+ **AGENTDIVER: Auditing LLM Agent Execution from a Program-Analysis Perspective**
[![paper](https://img.shields.io/badge/Arxiv_2612.28-blue)](https://arxiv.org/abs/2612.28485)
![architecture](https://img.shields.io/badge/AgentDiVer-red)
![task](https://img.shields.io/badge/Agent-magenta)
![organization](https://img.shields.io/badge/Ant_Group-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**AgentDiVer 从程序分析视角审计 LLM 智能体执行：把自然语言指令一次性编译为共享的智能体控制流图（ACFG），在其上支持静态、运行时与事后控制流/数据流分析（如污点分析与程序切片），在四类智能体审计任务上达到 SOTA，编译后下游审计延迟降 74.7%、token 成本降 51.8%。**</p>

+ **On the Bias of Sparse Attention Prefilling: Where the Question Sits Decides the Score**
[![paper](https://img.shields.io/badge/Arxiv_2612.28-blue)](https://arxiv.org/abs/2612.28503)
![architecture](https://img.shields.io/badge/PLACE-red)
![task](https://img.shields.io/badge/Sparse_Attention-magenta)
![organization](https://img.shields.io/badge/Posts_and_Telecommunications_Institute_of_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文揭示主流稀疏注意力预填充依赖「问题在提示末尾」的布局偏差（部分偏置规则仅见于开源代码），并指出选择错误只影响承载问题或证据的查询行且仅在前半网络；据此提出无位置先验的 top-k 选择器 PLACE，在问题后追加文本的两个 1M 上下文模型上保持稠密精度 94% 与 102%。**</p>

+ **Agents Recognize Source Inconsistency but Rarely Act on It: Decision-Time Mediation for Grounded Resolution**
[![paper](https://img.shields.io/badge/Arxiv_2612.28-blue)](https://arxiv.org/abs/2612.28658)
![architecture](https://img.shields.io/badge/SOIN_Mediation-red)
![task](https://img.shields.io/badge/Agent-magenta)
![organization](https://img.shields.io/badge/Universit_della_Svizzera_italiana-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文提出并研究智能体的「源不一致」（SOIN）问题：多源信息在决策时无原则冲突。五个模型上显式检测可达 100.00% 但自发处理比例很低，存在明显识别-行为鸿沟；作者提出免训练、模型无关的前置 SOIN 检查机制，把冲突案例下的 grounded 任务成功率提升至 62.51–100.00%。**</p>

+ **PluribusBench: Can AI Agents Competently Represent Your Interests in Multi-Party Negotiations?**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29306)
![architecture](https://img.shields.io/badge/PluribusBench-red)
![task](https://img.shields.io/badge/Multi_Agent-magenta)
![organization](https://img.shields.io/badge/University_of_California_Berkeley-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**PluribusBench 是多方混合动机谈判基准，含六个共识构建环境、最多 20 个偏好各异的智能体实时协商；评测六个 LM 共 3,600 局发现代理难以胜任代表用户利益：被策略性提示对手利用时奖励最高差 76%，全员策略性提示时全局奖励最多降 84%，并开源 700,000+ 动作、89M token 日志。**</p>

+ **Negotiation-Based Attacks on Language Model Agents**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29325)
![architecture](https://img.shields.io/badge/CI_Challenge-red)
![task](https://img.shields.io/badge/Safety_Alignment-magenta)
![organization](https://img.shields.io/badge/University_of_Maryland-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文揭示服务端智能体的协商式隐私攻击：将用户代理与服务代理的交互建模为混合动机博弈，并发布源自 Reddit 的 1,600+ 任务、标注情境必需与受保护信息的 CI-Challenge 基准；演化提示与 GRPO 优化显示把交互从 1 轮延到 16 轮可让攻击成功率提升近四倍。**</p>

+ **Training Thermodynamic Language Models for Code by Semantic Mutational Learning**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29391)
![architecture](https://img.shields.io/badge/codeTLM-red)
![task](https://img.shields.io/badge/Code_Generation-magenta)
![organization](https://img.shields.io/badge/Department_of_Biosystems_Science_and_Engineering_ETH_Zurich-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/Reddy-BIIE-ETHZ/codeTLM)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**codeTLM 将语言模型视为热力学系统，在冻结 Qwen2.5-Coder-7B 上耦合 40.2M 可训练参数学成对语义特异性，在 11,065 个 Python 问题、1.24M 候选程序上用语义突变学习训练 99.8 GPU 小时；通过/失败判别从 56.8% 升至 65.2%，免执行即折叠 43% LLM 裁判调用。**</p>

+ **What to Trust, What to Learn: A Grounded Learning Curriculum for Self-Evolving Large Multimodal Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29446)
![architecture](https://img.shields.io/badge/Grounded_Learning_Curriculum-red)
![task](https://img.shields.io/badge/MLLM-magenta)
![organization](https://img.shields.io/badge/Mohamed_bin_Zayed_University_of_Artificial_Intelligence-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**诊断多模态自演化的 Proposer 与 Solver 偏差（七个检查点上一致错误占错误多数答案 14.5%–76.7%），提出 grounded 学习课程：检测器把问题锚定视觉证据并用受支持答案集替代多数投票，Proposer 仅在探针图像实测有提升时得分；Qwen3.5-9B 平均准确率由 75.58% 升至 78.61%。**</p>

