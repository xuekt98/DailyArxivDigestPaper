<!-- direction: llm_core -->

+ **Shortening Reasoning Traces in Quantized Models via Risk-Adaptive Probe Scheduling**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12491)
![architecture](https://img.shields.io/badge/Risk_Adaptive_Probe_Scheduling-red)
![task](https://img.shields.io/badge/Quantization-magenta)
![organization](https://img.shields.io/badge/Institute_of_Automation_Chinese_Academy_of_Sciences-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**面向 GPTQ W4A4 量化推理模型，RAPS 用小规模校准集训练风险估计器，按题自适应选择探测间隔并在连续两次探测答案一致时停止，四个模型六个基准上准确率平均提升 14.61 个百分点，生成 token 成本平均下降 50.8%。**</p>

+ **LiTe: A Linear Probe Is Enough to Stop Latent Reasoning**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12575)
![architecture](https://img.shields.io/badge/Linear_Thought_Exit_Probe-red)
![task](https://img.shields.io/badge/Test_Time_Compute-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**LiTe 用一个仅 d+1 个参数的逻辑回归线性探针挂在冻结的隐式 CoT 模型上，读取隐式思维状态决定何时停止推理，在 20 个冻结模型上平均省下 30% 隐式步数、最高 73%，而平均准确率仅比原模型低 0.31 分。**</p>

+ **Same Text, Different Bindings: Relational Memory in Contextualized KV States**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12618)
![architecture](https://img.shields.io/badge/CarryKV_Contextualized_Restart-red)
![task](https://img.shields.io/badge/KV_Cache-magenta)
![organization](https://img.shields.io/badge/Department_of_Computer_Science_and_Engineering_Korea_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CarryKV 是一种免训练方法：保留原上下文里算出的键值状态并重新定位其键，把摘要 token 携带的关系记忆直接搬到新上下文，在 NatRel 的 120 对合成对话上，13 个模型的双恢复率平均 80.3%，明显高于 SnapKV 的 39.9%。**</p>

+ **Poisson-Kernel Attention Initialization for Sparse MoE Pretraining**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12933)
![architecture](https://img.shields.io/badge/Poisson_Kernel_Attention_Init-red)
![task](https://img.shields.io/badge/MoE-magenta)
![organization](https://img.shields.io/badge/Independent_Researcher-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文诊断出无偏置 RoPE 注意力下纯位置打分处于零梯度鞍点，深层先逃离后浅层注意力闲置、路由专家饿死；提出的泊松核多尺度初始化不改架构，在 5B、激活 8/512 专家的 MoE 上少用 39% token 即追平基线的 20k 步验证损失。**</p>

+ **Beyond the Calibration Window: Memory-Length-Aware State Pruning for Linear Attention**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12939)
![architecture](https://img.shields.io/badge/Corrected_Fisher_State_Pruning-red)
![task](https://img.shields.io/badge/Inference_Efficiency-magenta)
![organization](https://img.shields.io/badge/Department_of_Electrical_and_Computer_Engineering_Seoul_National_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文指出 Fisher 重要性在有限校准窗口内会低估长记忆头的权重，且该偏置只在检索任务上显形、被困惑度掩盖；提出的训练无关修正法在 Gated DeltaNet 1.3B 上用 2K token 校准即达 32K 窗口效果，30% 保留率下解码加速 2.03 倍。**</p>

+ **Quantization Scientist: Agent-Driven Discovery of Optimized Quantization Recipes for LLM Serving**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12957)
![architecture](https://img.shields.io/badge/Agent_Driven_Quantization_Codesign-red)
![task](https://img.shields.io/badge/Quantization-magenta)
![organization](https://img.shields.io/badge/Imperial_College_London-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**QScientist 是首个全自动 agentic 量化框架：多个 agent 在沙箱中协同搜索面向特定模型与硬件对的量化方案，并与 GPU kernel 联合设计，4 小时内在 RTX PRO 6000 上以同等精度超过 MACaQ 1.26 倍、在 H200 上超过 NVFP4 1.23 倍。**</p>

+ **ForeAct: Training Autoregressive LLM Agents to Look Ahead, Not by Searching**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12987)
![architecture](https://img.shields.io/badge/ForeAct_Future_Action_Prediction-red)
![task](https://img.shields.io/badge/Agent-magenta)
![organization](https://img.shields.io/badge/Xian_Jiaotong-Liverpool_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ForeAct 针对自回归智能体的动作短视，在动作边界状态上用隐式未来动作预测与计划一致性正则两个目标做微调，部署时移除额外头保持单次 ReAct 回路，宏平均成功率比同数据 ReAct 高 8.6 点，τ²-Bench 死路进入率由 9.7% 降至 3.4%。**</p>

+ **Scaling Looped Language Models: Regularization and Efficiency in Depth**
[![paper](https://img.shields.io/badge/Arxiv_2612.13-blue)](https://arxiv.org/abs/2612.13385)
![architecture](https://img.shields.io/badge/Expert_Tied_Loop_MiMiMo-red)
![task](https://img.shields.io/badge/LLM_Architecture-magenta)
![organization](https://img.shields.io/badge/LLM-Core_Xiaomi-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把循环层语言模型扩到 700B MoE 规模：在 HySparse2 自解码器的 22 层块上再跑一遍、只共享专家，最优方案仅增 0.74% 参数就追平参数多 38% 的深度升级，87B token 智能体轨迹微调后验证损失反低 11%。**</p>

<!-- direction: vlm_core -->

+ **CausalViT: A Native Causal Vision Encoder at Million-Token Scale**
[![paper](https://img.shields.io/badge/Arxiv_2612.11-blue)](https://arxiv.org/abs/2612.11463)
![architecture](https://img.shields.io/badge/CausalViT_Hybrid_Spatiotemporal-red)
![task](https://img.shields.io/badge/VLM_Architecture-magenta)
![organization](https://img.shields.io/badge/KlingAI_Research-green)
[![project](https://img.shields.io/badge/project-blue)](https://causalvit.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CausalViT 是可扩展到百万视觉 token 的原生因果视觉编码器，核心是 3:1 混合时空骨干：Kimi Delta Attention 用定长循环状态传递长时序上下文，Mixture-of-Time Attention 提供有界近邻；两阶段预训练后图像理解平均提升 3.40 分。**</p>

+ **RetractBench: Measuring, Explaining, and Repairing Answer Retraction Failures in Streaming Video MLLMs**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12398)
![architecture](https://img.shields.io/badge/CLAIM_Provenance_Aware_Quarantine-red)
![task](https://img.shields.io/badge/Video_QA-magenta)
![organization](https://img.shields.io/badge/Shanghai_Research_Institute_for_Intelligent_Autonomous_Systems_Tongji_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/wsqmyself/RetractBench)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**RetractBench 首个把模型自己的旧答案当作仍可读的承诺来测撤回能力的流式视频基准，含 8005 条题目、6141 段视频、869.5 小时，干预前 RetractF1 仅 0.176–0.578；配套的免训练 CLAIM 框架在 12 种骨干配置上均提升 0.122–0.304。**</p>

+ **REVIVE: REVisable Inference-time Visual Event Memory for Streaming Video Understanding**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12422)
![architecture](https://img.shields.io/badge/REVIVE_Versioned_Event_Memory-red)
![task](https://img.shields.io/badge/Video_Understanding-magenta)
![organization](https://img.shields.io/badge/School_of_Computer_Science_and_Technology_Tongji_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/DZW0703/REVIVE)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**REVIVE 指出流式记忆的过早承诺问题，把冻结 MLLM 的历史表示成带版本、可修订的事件信念状态；训练无关的控制器在三个骨干、同样 6K token 预算下比 HERMES 高 1.16–3.32 分，修订机制还能把残余修订遗憾从 18 分压到 7 分。**</p>

+ **VideoFS: Agentic Long-Form Video Understanding via File-System Workspaces**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12509)
![architecture](https://img.shields.io/badge/VideoFS_File_System_Workspace-red)
![task](https://img.shields.io/badge/Video_Understanding-magenta)
![organization](https://img.shields.io/badge/University_of_Science_and_Technology_of_China-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/zhaozetong/videofs)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**VideoFS 把长视频离线物化成可搜索、带时间戳的纯文本文件工作区，agent 反复检索阅读、沿时间地址跳转，文本证据不足时回看原帧做视觉校验；三个骨干上于 Video-MME v2 追平最强基线且延迟更低，LVBench 领先 8.4 分。**</p>

+ **Bigger Is Not Better: Inverse Scaling and Arbitration Failure in Counterfactual Visual Grounding**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12852)
![architecture](https://img.shields.io/badge/VisArb_Sparse_Autoencoder_Connector-red)
![task](https://img.shields.io/badge/Visual_Grounding-magenta)
![organization](https://img.shields.io/badge/Technical_University_of_Munich-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**本文在六个 MLLM 家族、22 个检查点上发现反事实视觉 grounding 的语言先验偏置随规模上升而加剧，并用线性探针证明视觉信息早已被忠实编码——失败在仲裁而非感知；VisArb 把 LLaVA-1.5 13B 的 VLind 冲突分从 0.35 提到 0.67。**</p>

<!-- direction: llm_vlm_rl -->

+ **Proximal Actor-Critic**
[![paper](https://img.shields.io/badge/Arxiv_2612.10-blue)](https://arxiv.org/abs/2612.10857)
![architecture](https://img.shields.io/badge/Proximal_Actor_Critic-red)
![task](https://img.shields.io/badge/PPO_RLHF-magenta)
![organization](https://img.shields.io/badge/Peking_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Proximal Actor-Critic 用与预训练对齐的二分类交叉熵加 proximal 正则重修 LLM 的 critic，在 0.6B 到 32B 规模可靠在线跟踪演化策略，比 GRPO 最高省 3.7 倍采样、2.4 倍墙钟，分布外准确率还高 7.4 分，生成 token 少 3.1 倍、工具调用少 26%。**</p>

+ **Interleaving and Process-Supervising Logical Reasoning with Verifiable Reasoning Structure**
[![paper](https://img.shields.io/badge/Arxiv_2612.10-blue)](https://arxiv.org/abs/2612.10679)
![architecture](https://img.shields.io/badge/Verifiable_Reasoning_Structure-red)
![task](https://img.shields.io/badge/Process_Reward_Model-magenta)
![organization](https://img.shields.io/badge/National_Key_Laboratory_for_Novel_Software_Technology_Nanjing_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/NJUNLP/VERST)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**VERST 提出可验证推理结构 VERS，把每步推理拆成原子事实与显式推理并翻译成 SMT-LIB 交给符号求解器验证，用验证结果做过程级 RLVR 奖励，在五个逻辑推理基准上把 Qwen3-4B-Instruct-2507 从 75.2% 提到 86.5%，超过同门的 235B 模型与 outcome RL。**</p>

+ **DecompilAI: Training LLM Decompilers on Behaviour, Not Tests**
[![paper](https://img.shields.io/badge/Arxiv_2612.11-blue)](https://arxiv.org/abs/2612.11061)
![architecture](https://img.shields.io/badge/DecompilAI_Behaviour_Checker-red)
![task](https://img.shields.io/badge/GRPO-magenta)
![organization](https://img.shields.io/badge/Independent_researcher-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/Shreyas652/DecompilAI)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DecompilAI 指出编译并跑通自带测试这个训练信号太弱，改用无人工测试用例的行为差分检查器作唯一奖励，单张 L4 上六小时 GRPO 把 Decaf-Gen-1.3B 的无分歧率从 27.1% 提到 41.2%，测试通过却行为分歧的比例从 33% 降到 11%，FreshCode 上从 13.4% 升到 25.8%。**</p>

+ **cd1: Reinforcing Causal Diffusion Language Models with Exact Likelihood Policy Optimization over Contiguous Parallel Decoding**
[![paper](https://img.shields.io/badge/Arxiv_2612.11-blue)](https://arxiv.org/abs/2612.11346)
![architecture](https://img.shields.io/badge/ELPO_Contiguous_Parallel_Decoding-red)
![task](https://img.shields.io/badge/GRPO-magenta)
![organization](https://img.shields.io/badge/The_Hong_Kong_University_of_Science_and_Technology-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/H0key-22/cd1)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**cd1 针对因果扩散语言模型先修解码顺序再修 RL 目标：用连续并行解码替代置信度任意顺序，WeDLM-7B 代码平均准确率从 53.7% 升到 63.9%，并利用该顺序下轨迹似然可单次前向精确计算的性质提出 ELPO，在四种设置下比最强基线最高高 13.4 分且同速下仍最准。**</p>

+ **When the Loop Closes: Diagnosing and Repairing RLVR for Small Tool-Use Agents**
[![paper](https://img.shields.io/badge/Arxiv_2612.11-blue)](https://arxiv.org/abs/2612.11854)
![architecture](https://img.shields.io/badge/Multi_Turn_GRPO_Repair-red)
![task](https://img.shields.io/badge/RLVR-magenta)
![organization](https://img.shields.io/badge/IntelCast-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**本文对单轮 RLVR 做受控零结果诊断：七种目标形式都没超过种子噪声，组内奖励方差在约第 60 步塌缩，多轮轨迹病灶在单轮 rollout 里根本看不到；把工具循环搬进 rollout 后，2B 锚点轨迹完成率从 4.3% 升到 58.7%，可溯源答案占比从 3.7% 升到 56.0%。**</p>

+ **Rosetta: Reinforcement Learning for Binary Decompilation via Differential Execution**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12500)
![architecture](https://img.shields.io/badge/Rosetta_Four_Stage_RL-red)
![task](https://img.shields.io/badge/DPO-magenta)
![organization](https://img.shields.io/badge/Rexion_Intelligence-green)
[![project](https://img.shields.io/badge/project-blue)](https://rosetta.rcx86.me/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Rosetta 用四阶段 RL 在 5,908 个无泄漏任务上训练 3.4B 激活的 rank-32 LoRA 反编译器，每次 rollout 在 bubblewrap 沙箱过差分模糊测试与崩溃对齐，Track B 重执行通过率从 76.83% 升到 85.37% 且 token 少 62%，盲修复后八个基准达 90.48%。**</p>

+ **OfficeRL: Training Office-Editing Agents via Verified Task Synthesis**
[![paper](https://img.shields.io/badge/Arxiv_2612.13-blue)](https://arxiv.org/abs/2612.13448)
![architecture](https://img.shields.io/badge/OfficeRL_Verified_Synthesis-red)
![task](https://img.shields.io/badge/Agent_RL-magenta)
![organization](https://img.shields.io/badge/College_of_Computer_Science_and_Artificial_Intelligence_Fudan_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/baidu-frontier-research/OfficeRL)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**OfficeRL 把 Word、Excel、PowerPoint 的编辑意图编码为 675 条针对 OOXML 的可执行规则，用确定性打分器作奖励、group-relative RL 训练 Qwen3.5-9B，OfficeRL-9B 在四个外部办公基准上全面超过基线，PPT-Eval 成功率高 20.0 个百分点。**</p>

