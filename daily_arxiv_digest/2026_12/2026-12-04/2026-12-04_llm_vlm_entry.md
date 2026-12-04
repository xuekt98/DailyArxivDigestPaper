<!-- direction: llm_core -->

+ **SelfQuant: How Language Models Quantize Themselves Under a Fixed Memory Budget**
[![paper](https://img.shields.io/badge/Arxiv_2611.40-blue)](https://arxiv.org/abs/2611.40586)
![architecture](https://img.shields.io/badge/SelfQuant-red)
![task](https://img.shields.io/badge/Quantization-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**让冻结的 BF16 模型自己给自己做混合精度量化：每代 8 个独立会话产出 2/3/4/8/16 bit 配置，按 256 条自有推理轨迹的 KL 择优，5 代后 KL 降 26.5%，平均 3.88 bit 在 AIME24/AIME25 上达 80.11% avg@16。**</p>

+ **Fantastic ML Discoveries and Where to Find Them: Expert-Verified Evaluation of Agents at the Frontier of ML Research**
[![paper](https://img.shields.io/badge/Arxiv_2612.03-blue)](https://arxiv.org/abs/2612.03329)
![architecture](https://img.shields.io/badge/FantasticML-red)
![task](https://img.shields.io/badge/LLM_Evaluation-magenta)
![organization](https://img.shields.io/badge/University_of_California_Berkeley-green)
[![project](https://img.shields.io/badge/project-blue)](https://fantastic-ml.com)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**面向 2026 年经验机器学习活跃前沿的专家验证基准：48 个任务全部由至少两位领域专家把关并复现人类最好方法作为基线，评测 7 个前沿 LLM 作为 coding agent，45/48 个任务上模型已超过人类最好方法，但普遍广度大于深度。**</p>

+ **ENCORE: Private Retrieval Beyond Vector Similarity**
[![paper](https://img.shields.io/badge/Arxiv_2612.03-blue)](https://arxiv.org/abs/2612.03596)
![architecture](https://img.shields.io/badge/ENCORE-red)
![task](https://img.shields.io/badge/Retrieval-magenta)
![organization](https://img.shields.io/badge/Hanyang_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**两阶段私有信息检索协议 ENCORE：客户端经 PIR 取量化嵌入选候选、再用 cross-encoder 本地重排，2 bit 时一阶段库比全精度小 12.6–13.0 倍，在 7 个语料上 nDCG@10 达到非私有穷举搜索的 94–109%，通信量比同类协议省 2.8–31.7 倍。**</p>

+ **One Construct, Many Names: Synonyms Yield Divergent LLM Judgements**
[![paper](https://img.shields.io/badge/Arxiv_2612.00-blue)](https://arxiv.org/abs/2612.00597)
![architecture](https://img.shields.io/badge/OneConstructManyNames-red)
![task](https://img.shields.io/badge/LLM_Evaluation-magenta)
![organization](https://img.shields.io/badge/Stanford_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/alex2awesome/one-construct-many-names)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**首个跨 11 个创作领域的大规模评价性词表研究：从在线 rubric、专业指南与社区规则挖掘到饱和共 53,413 条准则，发现仅替换同一构念的命名就会打乱 LLM judge 的排序，而改写整段 prompt 反而影响更小。**</p>

+ **ReleaseSynth: Scaling Data from Software Evolution for Long-Horizon Coding Agents**
[![paper](https://img.shields.io/badge/Arxiv_2612.01-blue)](https://arxiv.org/abs/2612.01824)
![architecture](https://img.shields.io/badge/ReleaseSynth-red)
![task](https://img.shields.io/badge/Data_Curation-magenta)
![organization](https://img.shields.io/badge/The_Chinese_University_of_Hong_Kong-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/DonaldLamNL/ReleaseSynth)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把软件版本级发布拆成可执行的长程编码训练任务：从 6,062 个仓库的 8,604 次迁移合成 45,262 个任务（参考解中位改动 400 行、跨 7 个文件），跑通 19,461 条后微调，使 Qwen3.6-27B 在 DeepSWE v1.1 从 13.3% 升到 33.3%。**</p>

+ **PreLat: Prefill States as Latent Messages Between Model Families**
[![paper](https://img.shields.io/badge/Arxiv_2612.02-blue)](https://arxiv.org/abs/2612.02983)
![architecture](https://img.shields.io/badge/PreLat-red)
![task](https://img.shields.io/badge/LLM_Architecture-magenta)
![organization](https://img.shields.io/badge/Department_of_Computer_Science_Florida_State_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**跨模型族的隐状态通信接口：发送方一次 prefill 经 Perceiver 编码压成 latent slots，接收方专属线性读出直接写入冻结接收者的输入嵌入，多跳 QA 上比 128 token 文本消息低 8.2–9.0 倍延迟，9 个未联合训练的模型对可恢复 0.72–0.88 的文本增益。**</p>

+ **DLA: Decomposed Latent Attention for Looped Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.02-blue)](https://arxiv.org/abs/2612.02990)
![architecture](https://img.shields.io/badge/DecomposedLatentAttention-red)
![task](https://img.shields.io/badge/KV_Cache-magenta)
![organization](https://img.shields.io/badge/Huawei_Technologies-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**面向循环语言模型的 KV 压缩：把跨 loop 的键值分解为全维共享均值加低维对比码并按需重建，DLA 相对 LLA 常驻显存降 23.5%、DLA-SW 相对 HLA 降 15.2%，12 组配对任务分平均高 2.29 分，且不需要额外的重建监督信号。**</p>

+ **DStreamer: Acceptance-Aligned Diffusion Streaming for High-Throughput Serving and Online RLVR**
[![paper](https://img.shields.io/badge/Arxiv_2612.04-blue)](https://arxiv.org/abs/2612.04814)
![architecture](https://img.shields.io/badge/DStreamer-red)
![task](https://img.shields.io/badge/Speculative_Decoding-magenta)
![organization](https://img.shields.io/badge/Apple-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/apple-aiml-research/ml-dStreamer)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**面向高吞吐服务与在线 RLVR 的无损投机解码框架 DStreamer：单趟扩散适配器复用目标模型 KV 缓存、无需独立 draft 缓存，64–1024 并发下整体吞吐最高达自回归的 3.8 倍，8×H100 同步训练下给 Qwen3-4B/8B/14B 带来 1.93–2.15 倍加速。**</p>

+ **CHALICE: Hardware-Legal Code and Scale Optimization for FP4 Quantization**
[![paper](https://img.shields.io/badge/Arxiv_2612.04-blue)](https://arxiv.org/abs/2612.04850)
![architecture](https://img.shields.io/badge/CHALICE-red)
![task](https://img.shields.io/badge/Quantization-magenta)
![organization](https://img.shields.io/badge/Qwen_Business_Unit_of_Alibaba-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**面向 FP4 部署的后训练量化方法 CHALICE：在同一冻结二次目标下联合优化码、存储 scale 与全局乘子，兼容对称与非对称校准，10 个 model–format block 中困惑度与最强基线差距不超过 0.09，Qwen3.5-9B 的 NVFP4 上 AIME25 最高领先 2.6 分。**</p>

+ **The Budget Decides the Drafter: Cross-Entropy Rates for Speculative Decoding**
[![paper](https://img.shields.io/badge/Arxiv_2612.04-blue)](https://arxiv.org/abs/2612.04869)
![architecture](https://img.shields.io/badge/BudgetDecidesTheDrafter-red)
![task](https://img.shields.io/badge/Speculative_Decoding-magenta)
![organization](https://img.shields.io/badge/The_University_of_Melbourne-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**从服务预算出发重新刻画投机解码：证明 B 节点树约接受 log B/C_T(q) 个 token，且预算同时决定协议与 drafter 锐度，十三个 drafter 中 8 个的最佳锐度在 8-token 链上更高，为树校准的锐度在采样链上要多花 3%–7% 的目标调用。**</p>

<!-- direction: vlm_core -->

+ **When Text Lies, Patches Don't: Jacobian Lenses for Object Hallucination Detection in Multimodal LLMs**
[![paper](https://img.shields.io/badge/Arxiv_2612.04-blue)](https://arxiv.org/abs/2612.04517)
![architecture](https://img.shields.io/badge/JacobianLens-red)
![task](https://img.shields.io/badge/Multimodal_Hallucination-magenta)
![organization](https://img.shields.io/badge/University_of_Modena_and_Reggio_Emilia-green)
[![project](https://img.shields.io/badge/project-blue)](https://aimagelab.github.io/JAMES/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用闭式 Jacobian lens 把视觉 token 映射到词表空间以检测 MLLM 物体幻觉：视觉侧证据与文本侧解码状态配对后用线性分类器打分，检测器 JAMES 在 COCO 上最高 95.6 AUROC，零样本迁移到 Objects365 与 Pascal VOC，并在 6 个骨干上优于 14 个近期方法。**</p>

+ **Did It Actually Happen? Benchmarking Hallucinations in Instruction-Guided Procedural Video Understanding**
[![paper](https://img.shields.io/badge/Arxiv_2612.04-blue)](https://arxiv.org/abs/2612.04816)
![architecture](https://img.shields.io/badge/EgoProof-red)
![task](https://img.shields.io/badge/Multimodal_Hallucination-magenta)
![organization](https://img.shields.io/badge/Karlsruhe_Institute_of_Technology-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/chen-psi/EgoProof)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**评测流程视频理解中「过程性幻觉」的基准 EgoProof：含 5,010 道多选与 242 道时序定位题，源自 IMPACT、EgoOops、HoloAssist 三个数据集；17 个 MLLM 在误导性指令下选错率上升 42.9–81.3 个百分点，7 种缓解配置的 DCA 最高仅 7.8%。**</p>

+ **Does Inference-Time Reasoning Really Improve Video Understanding?**
[![paper](https://img.shields.io/badge/Arxiv_2612.04-blue)](https://arxiv.org/abs/2612.04859)
![architecture](https://img.shields.io/badge/TGVMME-red)
![task](https://img.shields.io/badge/Temporal_Grounding-magenta)
![organization](https://img.shields.io/badge/Carnegie_Mellon_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**追问「推理到底有没有帮上视频理解」：控制抽帧密度并配对 thinking 与 no-thinking 模式后，在 VideoMME、Video-MMMU、LVBench 中识别出 33.33%、41.00%、12.46% 的捷径题，并提出需同时答对并定位时段的 1,500 题基准 TGVMME。**</p>

+ **GenesisPi: Bidirectional Attention and Multi-Teacher Distillation for Embodied Spatial Reasoning**
[![paper](https://img.shields.io/badge/Arxiv_2612.05-blue)](https://arxiv.org/abs/2612.05871)
![architecture](https://img.shields.io/badge/PrimitiveBidirectionalAttention-red)
![task](https://img.shields.io/badge/Spatial_Reasoning-magenta)
![organization](https://img.shields.io/badge/Foundation_Model_Research_Center_Institute_of_Automation_Chinese_Academy_of_Sciences-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**具身空间推理模型 GenesisPi：在全注意力层改掩码、在 Gated DeltaNet 层重写 query 实现原语末端精确读出，4B 坐标解码从 320 ms 降到 110 ms，ScanRefer 与 RefSpatial-Bench 涨 4.4 和 7.0 分，27B 比 GPT 6 Astra 高 6.1 分。**</p>

+ **Agentic Geometric Perception**
[![paper](https://img.shields.io/badge/Arxiv_2612.06-blue)](https://arxiv.org/abs/2612.06322)
![architecture](https://img.shields.io/badge/AgenticGeometricPerception-red)
![task](https://img.shields.io/badge/Spatial_Reasoning-magenta)
![organization](https://img.shields.io/badge/NVIDIA-green)
[![project](https://img.shields.io/badge/project-blue)](https://agentic-geometric-perception.github.io)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把几何感知重构成让 agent 用测试时计算搜索推理流程本身：现成 coding agent 拿到图像或视频、任务描述与既有方法作为工具，逐样本写出并执行程序、无需任务特定训练，在 12 个任务 16 个基准设置中的 15 个上超过最强既有方法，准确率最高提升 5.8 倍。**</p>

<!-- direction: llm_vlm_rl -->

+ **RECAST: Training-Based Recursive Self-Improvement in VideoLLM**
[![paper](https://img.shields.io/badge/Arxiv_2611.40-blue)](https://arxiv.org/abs/2611.40290)
![architecture](https://img.shields.io/badge/recast_chunk_aware_training-red)
![task](https://img.shields.io/badge/GRPO_Video-magenta)
![organization](https://img.shields.io/badge/China_Telecom_Artificial_Intelligence_Technology_Beijing_Co._Ltd.-green)
[![project](https://img.shields.io/badge/project-blue)](https://whiteventral.github.io/RECAST/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**RECAST 把递归自改进落到 VideoLLM 参数上，交替奖励学习与教师引导优化，用语义分块信用和续写奖励刷新自教师，在九个视频基准上全面领先开源模型。**</p>

+ **Sampler Replay: Train The Sampler Not The Trainer in Reinforcement Learning with Verifiable Rewards**
[![paper](https://img.shields.io/badge/Arxiv_2611.41-blue)](https://arxiv.org/abs/2611.41862)
![architecture](https://img.shields.io/badge/sampler_replay-red)
![task](https://img.shields.io/badge/RLVR-magenta)
![organization](https://img.shields.io/badge/Mila-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/chandar-lab/Sampler-Replay)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Sampler Replay 主张 RLVR 应该训练采样器而非训练器，在训练器前向里重放采样器的隐状态、logits 与路由决策，并证明 Score Centering 只是它的特例。**</p>

+ **Beyond Routing Flips: Asymmetric Silencing, Phase Bifurcation, and Bitwise-Exact Diagnosis of MoE Reinforcement Learning**
[![paper](https://img.shields.io/badge/Arxiv_2612.02-blue)](https://arxiv.org/abs/2612.02954)
![architecture](https://img.shields.io/badge/bitwise_ozaki_anchor-red)
![task](https://img.shields.io/badge/GRPO-magenta)
![organization](https://img.shields.io/badge/University_of_Hertfordshire-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用逐行缩放 Ozaki 整数参考系给 MoE GRPO 建立位级一致的执行锚点，把 40% 到 96% 的 BF16 路由翻转压到 0%，并定位到 PPO 裁剪造成的约 2 比 1 非对称信号抑制。**</p>

+ **VeilGRPO: Observation-Masked GRPO for Robust Multi-Turn LLM Agents**
[![paper](https://img.shields.io/badge/Arxiv_2612.05-blue)](https://arxiv.org/abs/2612.05497)
![architecture](https://img.shields.io/badge/observation_masked_grpo-red)
![task](https://img.shields.io/badge/Agent_RL-magenta)
![organization](https://img.shields.io/badge/Anker_Innovations-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**VeilGRPO 只在 GRPO 更新阶段随机遮蔽工具观测并剔除其后紧跟的响应，用同一批全观测轨迹提升多轮 agent 在历史缺失下的鲁棒性，WebShop T1 成功率从 4.60% 升到 43.87%。**</p>

+ **See, Plan, Act: Aligning Task Progress and Action Execution in GUI Reinforcement Learning**
[![paper](https://img.shields.io/badge/Arxiv_2612.05-blue)](https://arxiv.org/abs/2612.05569)
![architecture](https://img.shields.io/badge/space_progress_anchor_credit-red)
![task](https://img.shields.io/badge/Multimodal_GRPO-magenta)
![organization](https://img.shields.io/badge/Shanghai_Jiao_Tong_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/lrandirene/SPACE-GUI)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SPACE 用可执行状态检查与前后截图把长程 GUI 强化学习的信用拆成跨步任务贡献与步内执行质量，在 844 个自建任务上让 4B 与 9B 成功率比 GRPO 高 14.3 与 5.7 个百分点。**</p>

