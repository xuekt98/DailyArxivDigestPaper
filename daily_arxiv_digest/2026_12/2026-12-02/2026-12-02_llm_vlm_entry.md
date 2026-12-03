<!-- direction: llm_core -->

+ **SpecRouter: Reusable Payoff Prediction for Cost-Aware Speculative Decoding**
[![paper](https://img.shields.io/badge/Arxiv_2612.00-blue)](https://arxiv.org/abs/2612.00644)
![architecture](https://img.shields.io/badge/SpecRouter-red)
![task](https://img.shields.io/badge/Speculative_Decoding-magenta)
![organization](https://img.shields.io/badge/Georgia_Institute_of_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SpecRouter 用 0.58M 参数预测器估计各起草器能提交多少 token，再由按硬件标定的成本模型挑单位提交成本最低者，Llama-3.1-8B 平均加速 2.75×、Qwen3-8B 加速 2.95×，比最强固定起草器 EAGLE-3 高 30% 与 27%。**</p>

+ **PickPack: Scaling Context Extension To Millions Of Tokens With Sparse Attention**
[![paper](https://img.shields.io/badge/Arxiv_2612.01-blue)](https://arxiv.org/abs/2612.01902)
![architecture](https://img.shields.io/badge/PickPack-red)
![task](https://img.shields.io/badge/Sparse_Attention-magenta)
![organization](https://img.shields.io/badge/University_of_California_Berkeley-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/skylightorg/PickPack)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**PickPack 把位置重映射 Pack 与基于 pre-softmax logits 的块跳过 Pick 合并进同一次 FlashAttention，50% 稀疏度下在 8 个 Qwen3 规模中的 7 个比单用 Pack 更准、最快 1.2×，并把上下文免费外推到 400 万 token。**</p>

+ **SealKV: Accurate Low-Bit KV Compression for Faster LLM Inference**
[![paper](https://img.shields.io/badge/Arxiv_2612.02-blue)](https://arxiv.org/abs/2612.02036)
![architecture](https://img.shields.io/badge/SealKV-red)
![task](https://img.shields.io/badge/KV_Cache-magenta)
![organization](https://img.shields.io/badge/Princeton_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SealKV 用封块把 trellis 编码量化搬进持续增长的 KV cache，减掉旋转消不掉的逐通道偏置，2 bit 下显存压缩 6.6× 而 Qwen3-14B 仅损失 0.37 分，接入 vLLM 后 64K 上下文解码吞吐达 BF16 的 3.44×。**</p>

+ **Language Models Can Manufacture and Scale Looped Transformers via Weight Rewriting**
[![paper](https://img.shields.io/badge/Arxiv_2611.38-blue)](https://arxiv.org/abs/2611.38273)
![architecture](https://img.shields.io/badge/Altum-red)
![task](https://img.shields.io/badge/Test_Time_Compute-magenta)
![organization](https://img.shields.io/badge/UIUC-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Altum 让语言模型当 agent，在沙箱里用固定前向预算逐层诊断循环模型越界后的卡壳失败，并把修复写进权重（压低 5 个 hesitation token 的输出行），Ouro-1.4B 相对增益从 3 循环的 6% 涨到 16 循环的 72% 且不加计算量。**</p>

+ **Where You Backpropagate Matters: Token Hypothesis for Memory-Efficient Fine-Tuning**
[![paper](https://img.shields.io/badge/Arxiv_2611.40-blue)](https://arxiv.org/abs/2611.40111)
![architecture](https://img.shields.io/badge/Token_Hypothesis-red)
![task](https://img.shields.io/badge/Training_Infrastructure-magenta)
![organization](https://img.shields.io/badge/Meta-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Token Hypothesis 用 NTK 分析论证每个 token 位置都是低维容量瓶颈，实测有效秩只有 1.5–5.2，只对 25–500 个位置回传即可在六类任务上追平全序列微调，并让视觉问答的总显存下降约 19%（约 31 GB）。**</p>

+ **HeadMem: Turning an LLM's Retrieval Heads into a Compact Memory for Later Question**
[![paper](https://img.shields.io/badge/Arxiv_2611.41-blue)](https://arxiv.org/abs/2611.41395)
![architecture](https://img.shields.io/badge/HeadMem-red)
![task](https://img.shields.io/badge/Retrieval-magenta)
![organization](https://img.shields.io/badge/The_Chinese_University_of_Hong_Kong-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**HeadMem 把 LLM 自身的 16 个检索头做成外部记忆，只存这些头的量化 key（448 B/token），比完整 KV cache 省 290× 内存，在 128K 的 RULER-MQ 上 2,048 token 内命中答案的比例达 80.9%，高于 BM25 的 69.3%。**</p>

+ **Fast to Start, Slow to Finish: Revisiting Position-Independent Caching for Reasoning Models**
[![paper](https://img.shields.io/badge/Arxiv_2611.41-blue)](https://arxiv.org/abs/2611.41720)
![architecture](https://img.shields.io/badge/Position_Independent_Caching-red)
![task](https://img.shields.io/badge/KV_Cache-magenta)
![organization](https://img.shields.io/badge/Beijing_Tongming_Lake_Information_Technology_Application_Innovation_Center_TLAIC-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**统一重实现 8 个位置无关缓存方法后发现：20% 重算以内已发表方法在 12 个模型-基准格中多数掉精度、生成更多 token，个别请求比全量 prefill 更晚完成；该文的离线固定编译加在线重算加位移传播三步配方在 10–12 格反超全部对手。**</p>

+ **From Overhead to Memory: Consolidating Visual Evidence into Timestamps for Temporal-Aware Token Compression in Streaming Video LLMs**
[![paper](https://img.shields.io/badge/Arxiv_2611.41-blue)](https://arxiv.org/abs/2611.41777)
![architecture](https://img.shields.io/badge/CoverFold_TEC-red)
![task](https://img.shields.io/badge/Long_Context_Compression-magenta)
![organization](https://img.shields.io/badge/The_University_of_Warwick-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/JiaqiLi404/TEC)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CoverFold 与 TEC 把视觉 token 压缩重写为证据整合：保护时序变化、把丢弃特征折叠进代表 token，并借冻结 LLM 的时间戳注意力通道转移细节，12.5% 保留率下 Charades-STA mIoU 比 NovaCov 高 9.03，小时级流仅需 14.44 GiB 显存。**</p>

<!-- direction: vlm_core -->

+ **Structured 3D Scene Representations Improve VLM Spatial Reasoning**
[![paper](https://img.shields.io/badge/Arxiv_2611.38-blue)](https://arxiv.org/abs/2611.38360)
![architecture](https://img.shields.io/badge/Object_Centric_3D_Representation-red)
![task](https://img.shields.io/badge/Spatial_Reasoning-magenta)
![organization](https://img.shields.io/badge/Czech_Institute_of_Informatics_Robotics_and_Cybernetics_Czech_Technical_University_in_Prague-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**该文先证明 VLM 缺几何而非推理：给 Gemini 3.8 Flash 加真值 3D 框清单后 VSI-Bench 正确率由 68.6% 升到 94.8%，再用现成重建分割模型自建清单，在四个空间基准上再涨 5–8 分且五个前沿 VLM 全部受益。**</p>

+ **CORA: Geometry- and Question-Aware Token Pruning for Multi-View 3D Reasoning in VLMs**
[![paper](https://img.shields.io/badge/Arxiv_2611.39-blue)](https://arxiv.org/abs/2611.39210)
![architecture](https://img.shields.io/badge/CORA-red)
![task](https://img.shields.io/badge/VQA-magenta)
![organization](https://img.shields.io/badge/Michigan_State_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://nitishshukla86.github.io/CORA)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CORA 训练无关地在视觉编码器内、语言模型前与语言模型后三处协同剪枝，4 个骨干、3 个 3D 基准的 48 个设定中 43 个最优，4–4.5% 预算下仍保留全 token 性能的 95.7%（最强基线 87.6%），场景复用时首 token 延迟加速 3.58×。**</p>

+ **Screenshots Are Not State: Transactional Verification and Compilation for GUI Agents**
[![paper](https://img.shields.io/badge/Arxiv_2611.39-blue)](https://arxiv.org/abs/2611.39728)
![architecture](https://img.shields.io/badge/CommitJIT-red)
![task](https://img.shields.io/badge/GUI_Agent-magenta)
![organization](https://img.shields.io/badge/OpenAdapt.AI_MLDSAI_Inc.-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/OpenAdaptAI/OpenAdapt)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CommitJIT 指出逐步视觉 critic 的误报会随步长指数累积、且单张截图看不到离屏与崩溃前的写入，于是把校验搬到状态变更与策略边界，HealthAdminBench 静默错误率由 61.5% 降到 1.9%，64 个多故障回合的重复写入清零。**</p>

+ **TerminalWorld Multimodal: Agentic Terminal Use Is Visual**
[![paper](https://img.shields.io/badge/Arxiv_2612.00-blue)](https://arxiv.org/abs/2612.00173)
![architecture](https://img.shields.io/badge/TerminalWorld_Multimodal-red)
![task](https://img.shields.io/badge/Computer_Use-magenta)
![organization](https://img.shields.io/badge/University_College_London-green)
[![project](https://img.shields.io/badge/project-blue)](https://terminalworld.ai/multimodal)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**TerminalWorld Multimodal 用 365 个任务、60 个开源 TUI 应用与 12 个类别评测终端智能体，12 个前沿多模态模型在 200 题困难子集上最多只解出 45.5%（开源权重仅 12.0%），常规系统任务 70.0% 而实时控制仅 23.3%，说明终端本质是视觉环境。**</p>

<!-- direction: llm_vlm_rl -->

+ **CFA: Mitigating Forgetting in RL Post-Training with Content-Free Anchors**
[![paper](https://img.shields.io/badge/Arxiv_2611.39-blue)](https://arxiv.org/abs/2611.39202)
![architecture](https://img.shields.io/badge/Content_Free_Anchoring-red)
![task](https://img.shields.io/badge/Multimodal_GRPO-magenta)
![organization](https://img.shields.io/badge/University_of_California_Los_Angeles-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出无数据的 CFA 锚定法：把当前与参考模型的 next-token 分布做 Fisher 加权 MMD 惩罚，Qwen3-VL 九个域×规模组合的最坏基准遗忘从最多 67% 压到 0.1%–9.1%，随机 token 锚点在中等预算下即可匹敌真实核心集。**</p>

+ **A Subgoal-driven RL Framework for Improving Long-Horizon Web Agents**
[![paper](https://img.shields.io/badge/Arxiv_2611.39-blue)](https://arxiv.org/abs/2611.39550)
![architecture](https://img.shields.io/badge/Milestone_Potential_Critic-red)
![task](https://img.shields.io/badge/Agent_RL-magenta)
![organization](https://img.shields.io/badge/Google_DeepMind-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MiRA 用子目标生成器把长程网页任务切成可验证里程碑，以双 critic（value critic + potential critic）提供稠密奖励塑形；Gemma3-12B 在 WebArena-Lite 上从 6.4% 提到 43.0%，超过 GPT-4-Turbo 的 17.6% 与 WebRL 的 38.8%。**</p>

+ **Steepest Paths First: The Initial Fisher Geometry of Reasoning RL**
[![paper](https://img.shields.io/badge/Arxiv_2611.39-blue)](https://arxiv.org/abs/2611.39758)
![architecture](https://img.shields.io/badge/Fisher_Subspace_Decomposition-red)
![task](https://img.shields.io/badge/RL_for_Reasoning-magenta)
![organization](https://img.shields.io/badge/Huawei_Technologies_Co._Ltd.-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用预 RL 的 Fisher 信息矩阵把 40 步 GRPO 的权重位移拆成 6 维主导子空间 D6 与正交补 E⊥：D6 单独复现约 60% 的留出准确率增益，沿主方向 u0 的一次 BF16 位移让 Qwen3-0.6B 的 MATH 涨 13.77 个百分点，平均长度放大 4.2 倍。**</p>

+ **Thinking Deeper, Not Longer: Adaptive Looped Latent Reasoning for Video**
[![paper](https://img.shields.io/badge/Arxiv_2611.40-blue)](https://arxiv.org/abs/2611.40542)
![architecture](https://img.shields.io/badge/VLoop-red)
![task](https://img.shields.io/badge/GRPO_Video-magenta)
![organization](https://img.shields.io/badge/The_University_of_Texas_at_Austin-green)
[![project](https://img.shields.io/badge/project-blue)](https://vision.cs.utexas.edu/projects/vloop)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**VLoop 把视频只编码一次，随后反复循环问题 token 与少量 latent slot 的隐状态，并提出对每个推理深度都按正确性给奖励的 ALDER 策略；六个视频基准上平均提升 3.9 分、时序推理最多 7.2 分，每圈只多 1.2% 推理 FLOPs，答题比 text-CoT 快 5 倍。**</p>

+ **Refresh or Reweight? Two Kinds of Training-Inference Mismatch in LLM Reinforcement Learning**
[![paper](https://img.shields.io/badge/Arxiv_2612.02-blue)](https://arxiv.org/abs/2612.02058)
![architecture](https://img.shields.io/badge/GRACE-red)
![task](https://img.shields.io/badge/GRPO-magenta)
![organization](https://img.shields.io/badge/University_of_Illinois_Urbana-Champaign-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 GRACE：把 LLM 强化学习的训练-推理不一致拆成刷新权重就能消掉的 lag 与刷新也消不掉的引擎差异，并证明有界重要性权重估计量存在由 leak 决定的偏差下限；九个 stale/量化/异步 FP8 与 NVFP4 设置下 GRACE 是唯一每次都拿到最高准确率的修正。**</p>

+ **Internalizing Goodhart's Law: Reinforcement Learning Can Change a Model's Judgment Standard and Blind Deception Probes**
[![paper](https://img.shields.io/badge/Arxiv_2611.38-blue)](https://arxiv.org/abs/2611.38551)
![architecture](https://img.shields.io/badge/Judgment_Standard_Shift-red)
![task](https://img.shields.io/badge/Reward_Hacking-magenta)
![organization](https://img.shields.io/badge/Georgia_Institute_of_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**发现同一套 GRPO 配方会训出两类 reward hacker：知情作弊者仍把硬编码判为不诚实，诚实作弊者却因 RL 改写了自身真伪判断标准而判为诚实；Gemma-3-12B 上把测试期望改成错误常数后，诚实作弊者在中位 93% 的题上说硬编码是真实的，欺骗探针因此失效。**</p>

