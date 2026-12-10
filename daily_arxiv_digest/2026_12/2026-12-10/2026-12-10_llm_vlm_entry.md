<!-- direction: llm_core -->

+ **Errors Cascade but Answers Survive: Self-Exciting Error Dynamics in Mathematical Chain-of-Thought Reasoning**
[![paper](https://img.shields.io/badge/Arxiv_2612.11-blue)](https://arxiv.org/abs/2612.11852)
![architecture](https://img.shields.io/badge/AR1_Self_Exciting_Error_Model-red)
![task](https://img.shields.io/badge/Chain_of_Thought-magenta)
![organization](https://img.shields.io/badge/Red_Hat-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/rajfirke/cascading-cot-errors)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用 AR(1) 自激过程刻画 CoT 逐步错误：前一步出错会让下一步出错概率升 1.4–3.0×，但 75–95% 的注入链仍答对，说明终答正确并不代表推理忠实。**</p>

+ **RSI-Exam 1.0: Benchmarking Recursive Self-Improvement through Executable Research**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12838)
![architecture](https://img.shields.io/badge/RSI_Exam_Executable_Research-red)
![task](https://img.shields.io/badge/LLM_Evaluation-magenta)
![organization](https://img.shields.io/badge/University_of_North_Carolina_at_Chapel_Hill-green)
[![project](https://img.shields.io/badge/project-blue)](https://rsi-exam.ai)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**RSI-Exam 1.0 用 80 个可执行研究任务（35 公开 45 私有）度量递归自我改进，验证器在隐藏输入上重跑提交物，最强系统平均仅得 48.7 分且隐藏分普遍低于可见分。**</p>

+ **Averages Hide Needles: Tilted Chunk Summaries with Exact Outliers for Long-Context Attention**
[![paper](https://img.shields.io/badge/Arxiv_2612.09-blue)](https://arxiv.org/abs/2612.09983)
![architecture](https://img.shields.io/badge/Tilt_Tilted_Chunk_Summary-red)
![task](https://img.shields.io/badge/Sparse_Attention-magenta)
![organization](https://img.shields.io/badge/School_of_Artificial_Intelligence_Capital_University_of_Economics_and_Business-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Tilt 用高斯矩生成函数做闭式倾斜摘要替换块均值，修正均值低估注意力质量、吞掉离群 key 两个缺陷，12.5% 精确 token 预算下 RULER-48K 比 DHSA 高 2.6 分。**</p>

+ **How Compression Breaks Long Chain-of-Thought: Collapse, Dilation and Non-Termination**
[![paper](https://img.shields.io/badge/Arxiv_2612.11-blue)](https://arxiv.org/abs/2612.11997)
![architecture](https://img.shields.io/badge/Compression_NonTermination_Diagnostic-red)
![task](https://img.shields.io/badge/Quantization-magenta)
![organization](https://img.shields.io/badge/Instituto_de_Informática_INF_Universidade_Federal_de_Goiás_UFG-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**对 6 个推理模型 84 组压缩组合做诊断式评测，发现 3-bit 权重或 50% 稀疏让 48/49 组重度组合不终止，翻倍预算只能解 1% 循环，循环检测器可省 29–64% token。**</p>

+ **BLADE: Block-Level Adaptive Mask Discovery with Error Compensation**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12170)
![architecture](https://img.shields.io/badge/BLADE_Block_Local_Mask_Search-red)
![task](https://img.shields.io/badge/Quantization-magenta)
![organization](https://img.shields.io/badge/ElastixAI-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**BLADE 把全模型 N:M 掩码压缩拆成块内局部求解并做误差补偿，2:4 上以约 26× 更少显存、49× 更少 GPU 小时追平 MaskLLM，4:8 上反超最强基线 2.0–3.5 个百分点。**</p>

+ **Architecture-aware Kimi Delta Attention Inference on AMX CPUs**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12960)
![architecture](https://img.shields.io/badge/AMX_Native_KDA_Kernels-red)
![task](https://img.shields.io/badge/Inference_Efficiency-magenta)
![organization](https://img.shields.io/badge/The_Hong_Kong_University_of_Science_and_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把 Kimi Delta Attention 的 GPU 内核按 AMX CPU 特性重写：定位显式求逆、跨块暂存、头内切分三处架构反转，在 64 核 Xeon 上取得 2.66–3.21× prefill 与 1.17–1.59× decode 内核加速。**</p>

+ **BiTonic: Unlocking NVFP4 KV Cache for Long-Context LLM Decoding on FP8 Tensor Cores**
[![paper](https://img.shields.io/badge/Arxiv_2612.13-blue)](https://arxiv.org/abs/2612.13790)
![architecture](https://img.shields.io/badge/BiTonic_NVFP4_FP8_Pipeline-red)
![task](https://img.shields.io/badge/KV_Cache-magenta)
![organization](https://img.shields.io/badge/School_of_Computer_Science_and_Technology_University_of_Science_and_Technology_of_China-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**BiTonic 为 Hopper 上的 NVFP4 KV cache 搭出 FP8 执行流水线，把定标平滑、在线分页打包与寄存器直取 K 重建合一，2K–128K 上下文下相对 BF16 KV 解码加速 2.60×，vLLM 端到端吞吐提升 1.83–2.07×。**</p>

+ **AtFree: Evidence Selection Before Prefill for Long-Context LLM Inference**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14279)
![architecture](https://img.shields.io/badge/AtFree_Two_Stage_Span_Selector-red)
![task](https://img.shields.io/badge/Long_Context_Compression-magenta)
![organization](https://img.shields.io/badge/Beijing_University_of_Posts_and_Telecommunications-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/GGnhbd/AtFree)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**AtFree 在 prefill 前用两阶段输入侧选择器裁掉低效用上下文，不依赖目标模型的注意力或 KV cache，在 17 个骨干-数据集组合上守住 95% 分数保持线，其中 15 个拿到最大 TTFT 加速。**</p>

+ **Rethinking Search Agents Beyond Weights: Harness Evolution via Recursive Self-Improvement**
[![paper](https://img.shields.io/badge/Arxiv_2612.15-blue)](https://arxiv.org/abs/2612.15230)
![architecture](https://img.shields.io/badge/SearchEvo_Seven_Layer_Harness_Evolution-red)
![task](https://img.shields.io/badge/Agent-magenta)
![organization](https://img.shields.io/badge/KlingAI_Research-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SearchEvo 把搜索 agent 的自我改进从权重挪到 harness：七层拆解锁死三层评测层、放开四层执行层，冻结骨干下 DRACO 最多涨 10.1 分、工具调用少 6.9 倍、成本降 57%，且能零样本迁移到未见基准。**</p>

<!-- direction: vlm_core -->

+ **Mind the Floor: How Much of a Temporal Video Benchmark Needs No Video?**
[![paper](https://img.shields.io/badge/Arxiv_2612.11-blue)](https://arxiv.org/abs/2612.11940)
![architecture](https://img.shields.io/badge/Content_Free_Floor_Audit-red)
![task](https://img.shields.io/badge/Temporal_Grounding-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/MonishSoundarRaj/mind-the-floor)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**实测发现不读帧的预测器在九个主要时序 grounding 基准的中位数上即可拿到最佳已发表分的 79%，说明基准主要奖励标注时长与边界分布，并发布 floorcheck 工具与逐条预测供复算。**</p>

+ **Time Flies: Preserving Temporal Information in Video LLMs at Ultra-Low Token Budgets**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12221)
![architecture](https://img.shields.io/badge/TIV_TV_Factorized_Compressor-red)
![task](https://img.shields.io/badge/Video_Understanding-magenta)
![organization](https://img.shields.io/badge/Ain_Shams_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把视频 token 压缩重述为自监督潜空间重建，用 39M 参数、6 单卡小时的压缩器把潜空间拆成时间不变与时间变化两类 token，在 1.5–5% 保留率下比次优方法高 9.2 分并保住 96% 时序精度。**</p>

<!-- direction: llm_vlm_rl -->

+ **Do Empathy Rewards Reflect Real Users?**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12758)
![architecture](https://img.shields.io/badge/empathy_reward_audit-red)
![task](https://img.shields.io/badge/Reward_Modeling-magenta)
![organization](https://img.shields.io/badge/School_of_Biomedical_Engineering_Tsinghua_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用 3,946 条真实用户对话审计共情奖励模型：心理咨询奖励在相似情境内的 AUC 仅 0.484，却经 29 组 GRPO 训练后把提问率从 9.3% 推到 42–93%，并让 628 条非拉丁文语境下的回复大面积改用英语。**</p>

+ **When to Look Again: Learning Observation Boundaries for Efficient Computer-Use Agents**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12163)
![architecture](https://img.shields.io/badge/lookagain_cost_aware_rl-red)
![task](https://img.shields.io/badge/Agent_RL-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出 BoundaryTrace 与 LookAgain-CUA：先用带步骤级证据的块构造把单步 GUI 轨迹改写成多步监督并由目标模型自改写做 SFT，再用按调用与派发计价的成本感知 RL 精修，在 OSWorld 上严格成功率从 48.20% 升到 55.03%，模型调用减少 31.3%。**</p>

+ **Stockmark-OCR: Failure-Driven Render-as-Annotation Synthesis with Verifiable Preference and Policy Optimization for Complex Japanese Documents**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12515)
![architecture](https://img.shields.io/badge/stockmark_ocr_dpo_dapo-red)
![task](https://img.shields.io/badge/Multimodal_DPO-magenta)
![organization](https://img.shields.io/badge/Stockmark_Inc.-green)
[![project](https://img.shields.io/badge/project-blue)](https://stockmark.co.jp/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Stockmark-OCR 用失败驱动的渲染即标注合成造出约 60 万页日文文档数据，再以 born-digital PDF 文本层为可验证参照，先用 DPO 做偏好优化、后用 DAPO 优化复合可验证奖励，0.8B 模型在 OmniDocBench-JASyn 拿到 93.58 的 Overall 分。**</p>

+ **AnyTool-Agent: API-Guided Tool Use for Data-Scarce Ecosystems via Execution-Grounded Policy Optimization**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12533)
![architecture](https://img.shields.io/badge/execution_grounded_policy_optimization-red)
![task](https://img.shields.io/badge/Agent_RL-magenta)
![organization](https://img.shields.io/badge/State_Key_Laboratory_of_AI_Safety_Institute_of_Computing_Technology_CAS-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**AnyTool-Agent 用 API 引导的组合式合成在数据稀缺生态里造任务（覆盖 API 数为随机探索的 2.4 倍），再用 EGPO 把参考匹配、确定性执行反馈与组内稀缺度加权乘性重分配 GRPO 的结果优势，AppWorld 上 avg@4 相对 vanilla GRPO 最高提升 6.60 个百分点。**</p>

+ **Training Language Models to Orchestrate Their Own Exploration**
[![paper](https://img.shields.io/badge/Arxiv_2612.13-blue)](https://arxiv.org/abs/2612.13552)
![architecture](https://img.shields.io/badge/learning_to_orchestrate_exploration-red)
![task](https://img.shields.io/badge/Exploration-magenta)
![organization](https://img.shields.io/badge/Carnegie_Mellon_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://cmu-aire.github.io/LOrE)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**LOrE 训练语言模型自己编排探索：先以合成探索轨迹做行为中期训练，再用带探索奖励的多轮 RL 优化编排器，把「探索收缩」（新方向推理占比从 58% 降到 5% 以下）压下去，9B/27B 编排器在超过 100 万生成 token 后仍持续提升。**</p>

+ **OpenFrogNano: Training 4B Coding Agents via Loop RL**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14924)
![architecture](https://img.shields.io/badge/openfrognano_binary_tv_dppo-red)
![task](https://img.shields.io/badge/RLVR-magenta)
![organization](https://img.shields.io/badge/Tiiny_AI-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**OpenFrogNano 在 412 个仓库上合成 794 个 Python 任务，只收当前 4B 策略 8 次 rollout 中通过 2–5 次的题，再做三轮异步 Binary-TV DPPO（370 步），SWE-bench Verified 达 61.33% avg@3。**</p>

+ **Learning to Reason over Long-Horizon Personal Visual Data**
[![paper](https://img.shields.io/badge/Arxiv_2612.15-blue)](https://arxiv.org/abs/2612.15482)
![architecture](https://img.shields.io/badge/camroll_modality_aware_grpo-red)
![task](https://img.shields.io/badge/Multimodal_GRPO-magenta)
![organization](https://img.shields.io/badge/University_of_Wisconsin-Madison-green)
[![project](https://img.shields.io/badge/project-blue)](https://thaoshibe.github.io/multimodal-personal-agent/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**camroll-agent 面向 213 人、167,286 张照片的个人视觉历史，先检索文本记忆、只在必要时检视原图，再用模态感知 GRPO 学「何时该看图」，Qwen3.8-27B 回答分达 6.14、模态选择 F1 由 0.470 升到 0.517，token 基本持平。**</p>

