<!-- direction: llm_core -->

+ **Sampler Drift and Learning Error in Self-Distilled Masked Diffusion Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2611.39-blue)](https://arxiv.org/abs/2611.39463)
![architecture](https://img.shields.io/badge/Self_Distilled_Masked_Diffusion_LM-red)
![task](https://img.shields.io/badge/Distillation-magenta)
![organization](https://img.shields.io/badge/National_University_of_Singapore-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把掩码扩散语言模型的一轮自蒸馏写成混合映射，用工具把采样器漂移与学习误差分开：四轮随机重掩码自蒸馏后 LLaDA-8B 首个结束符平均位置从 199.4 移到 47.0，Dream-7B 从 169.6 移到 52.9，pass@1 从高位掉到 0.030 与 0.023。**</p>

+ **MobileLLM-R2: Advancing On-Device Language Models from Reasoning to Agents**
[![paper](https://img.shields.io/badge/Arxiv_2611.39-blue)](https://arxiv.org/abs/2611.39870)
![architecture](https://img.shields.io/badge/MobileLLM_R2-red)
![task](https://img.shields.io/badge/Pretraining-magenta)
![organization](https://img.shields.io/badge/Meta_AI-green)
[![project](https://img.shields.io/badge/project-blue)](https://facebookresearch.github.io/MobileLLM/R2/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**以影响函数选数据、桥接数据与在策略蒸馏串起端侧 agent 配方：仅用 1.2T 预训练 token 训出的 2.5B 模型在 AIME'24 达 59.4%、LiveCodeBench 47.3%、SWE-Bench Verified 30.9%，领先最大基线 15.3 个百分点，32K 上下文推理内存仅 3.0 GiB。**</p>

+ **Generative Curation Yields Bigger and Better Data for Pretraining LLMs**
[![paper](https://img.shields.io/badge/Arxiv_2612.02-blue)](https://arxiv.org/abs/2612.02061)
![architecture](https://img.shields.io/badge/GC_LLM-red)
![task](https://img.shields.io/badge/Data_Curation-magenta)
![organization](https://img.shields.io/badge/Stanford_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/marin-community/generative-curation)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用自然语言规格让 LLM 把原始 HTML 转成训练文本或丢弃文档：在同一 Common Crawl 池上产出 DCLM 的 13.5 倍 token、bpb 最多低 12.9%；蒸馏出的 GC-Cascade 与 LLM 筛选器 94.6% 一致，并构建 17.1T token 的 Atlantic-CC。**</p>

+ **Arbora: Candidate-Aware Mixture of Speculators for Block Diffusion Drafters**
[![paper](https://img.shields.io/badge/Arxiv_2611.38-blue)](https://arxiv.org/abs/2611.38735)
![architecture](https://img.shields.io/badge/Arbora-red)
![task](https://img.shields.io/badge/Speculative_Decoding-magenta)
![organization](https://img.shields.io/badge/University_of_Sydney-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/FutureMLS-Lab/Arbora)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**块扩散起草器每步给出多个候选却只验证一条路径，Arbora 用路径打分器与专家混合在冻结的起草器上重排候选：目标模型拒绝时正确 token 有 86% 已在候选集内，接受长度与吞吐平均分别提升 25.5% 与 21.6%，并覆盖 GLM-5.3-Flash 与 MiniMax-M3.1-Flash。**</p>

+ **SplitVerify: CPU-GPU Speculative Verification for Exact Long-Context Decoding**
[![paper](https://img.shields.io/badge/Arxiv_2611.39-blue)](https://arxiv.org/abs/2611.39543)
![architecture](https://img.shields.io/badge/SplitVerify-red)
![task](https://img.shields.io/badge/Long_Context-magenta)
![organization](https://img.shields.io/badge/Microsoft-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**长上下文 KV cache 超出显存后 PCIe 成为瓶颈，SplitVerify 按层把验证注意力分给主机与 GPU：CPU 读 KV 比 PCIe 快 6 到 12 倍，在 A100/H100 的 128K 上下文上吞吐最高是 SpecStream 的 2.5 倍、TriForce 的 4.3 倍，且保持精确注意力。**</p>

+ **Scaling Proactive Compute: When Agents Anticipate the Task**
[![paper](https://img.shields.io/badge/Arxiv_2612.00-blue)](https://arxiv.org/abs/2612.00191)
![architecture](https://img.shields.io/badge/Proactive_Compute-red)
![task](https://img.shields.io/badge/Agent-magenta)
![organization](https://img.shields.io/badge/Stanford_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://proactive-compute.stanford.edu)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把 agent 等待任务到达与工具返回的空闲时间变成主动预研：128k-token 的预研让 SWE-QA-Pro 上 T=64 的求解器达到 74% 准确率，而无预研需约 950 token 即 15 倍预算；16k-token 预研把测试期思考减半、工具调用降到十分之一，并扩展到 112M token 的法律文件系统。**</p>

+ **AlignKV: Exact Evidence Recovery via Future-Use Distillation and Block-Aligned KV Selection**
[![paper](https://img.shields.io/badge/Arxiv_2612.01-blue)](https://arxiv.org/abs/2612.01782)
![architecture](https://img.shields.io/badge/AlignKV-red)
![task](https://img.shields.io/badge/KV_Cache-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**先诊断 KV cache 压缩的结构性失效——低冗余证据被 token 级驱逐打断——再用未来使用注意力蒸馏出 75,778 参数的块对齐打分器：32K、B=512 时精确证据恢复 116/128 即 90.6%，逼近 FullKV 的 122/128，远超启发式对照的 19/128 与 SnapKV 的 12/128。**</p>

+ **Lumine 2: An Open Generalist Agent for Completing Full-Length AAA Games**
[![paper](https://img.shields.io/badge/Arxiv_2612.02-blue)](https://arxiv.org/abs/2612.02332)
![architecture](https://img.shields.io/badge/Lumine_2-red)
![task](https://img.shields.io/badge/Agent_Memory-magenta)
![organization](https://img.shields.io/badge/Nanyang_Technological_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://lumine2-ai.org)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**从原始像素直接输出键鼠操作的开放通用游戏 agent：训练逾 10,000 小时、覆盖 134 款游戏，单张 RTX 5090 上实时通关 Cyberpunk 2077 用 23.7 小时、Spider-Man 2 约 23 小时，SASH 双时间尺度记忆把上下文从 32K 扩到 128K，并在未见的资料片上完成主线。**</p>

+ **Far, Not Just Long: What Limits Long-Context Speculative Decoding**
[![paper](https://img.shields.io/badge/Arxiv_2612.03-blue)](https://arxiv.org/abs/2612.03576)
![architecture](https://img.shields.io/badge/FreeLong-red)
![task](https://img.shields.io/badge/Speculative_Decoding-magenta)
![organization](https://img.shields.io/badge/TU_Darmstadt-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**长上下文下投机解码接受率下降主要来自距离而非长度：所需文本一旦落在起草器有效范围之外就崩。FreeLong 用目标模型注意力挑出所需句子、只给起草器 2K token 工作集，32K 与 128K 上接受率升到原起草器的 1.8 到 2.6 倍，且免训练、无损。**</p>

+ **AutoCache: Agentic Search for LLM Prefix Cache Compression**
[![paper](https://img.shields.io/badge/Arxiv_2612.03-blue)](https://arxiv.org/abs/2612.03651)
![architecture](https://img.shields.io/badge/AutoCache-red)
![task](https://img.shields.io/badge/Long_Context_Compression-magenta)
![organization](https://img.shields.io/badge/Cornell_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**以 agent 在给定模型、数据集与精度目标下自动搜索前缀缓存的压缩与重建程序：在 RULER 32K 上对 Qwen3.5-9B 达成 291.1 倍 KV 压缩（最强基线 16.0 倍），并利用混合模型循环状态的低秩结构把总缓存占用压到 222.6 倍，命中率高过 90% 而中位 TTFT 约 5 秒。**</p>

<!-- direction: vlm_core -->

+ **MEANDER: Diagnosing and Bridging the Motion-Geometry Gap in Vision-Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.02-blue)](https://arxiv.org/abs/2612.02737)
![architecture](https://img.shields.io/badge/MapMaker-red)
![task](https://img.shields.io/badge/Spatial_Reasoning-magenta)
![organization](https://img.shields.io/badge/Google_DeepMind-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**诊断并修补 VLM 的运动—几何鸿沟：MEANDER 用 12K 问答与 120K 标注视频评测 19 个模型，外观变化下前沿模型仍有 97% 以上准确率，换视角却掉到 33.5% 到 76.4%；MapMaker 以结构化文本地图零样本提升 6.8 个点，LoRA 微调再涨 6.8 到 12.7 点。**</p>

+ **SparseGUI: Accelerating Long-Horizon GUI Agents with Learned Sparse Attention**
[![paper](https://img.shields.io/badge/Arxiv_2612.02-blue)](https://arxiv.org/abs/2612.02762)
![architecture](https://img.shields.io/badge/SparseGUI-red)
![task](https://img.shields.io/badge/GUI_Agent-magenta)
![organization](https://img.shields.io/badge/University_of_Pennsylvania-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/MichelleMa8/SparseGUI)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**GUI agent 需要多步之前的屏幕细节，截断或降采样都会丢信息。SparseGUI 用学习到的查询感知稀疏注意力逐层挑选上下文 token，同时保留全分辨率完整截图历史：264 个远距离依赖动作上严格准确率 48.9%（短历史仅 9.8%），160 到 196k 上下文单步加速 1.48 倍、峰值显存降到 24.3 GiB。**</p>

+ **Words to Masks: Pixel Grounding by Reading Out Pretrained MLLM Representations**
[![paper](https://img.shields.io/badge/Arxiv_2612.02-blue)](https://arxiv.org/abs/2612.02971)
![architecture](https://img.shields.io/badge/Words_To_Masks-red)
![task](https://img.shields.io/badge/Visual_Grounding-magenta)
![organization](https://img.shields.io/badge/University_of_California_Merced-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/gyj155/W2M)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**不接外部分割器、不改注意力，只让原生视觉特征从上下文化文本状态里读出目标线索：冻结 MLLM 只训解码器即得 70.0% cIoU，全量适配达 80.0%；相对 Sa2VA-8B 新增参数少 83%、推理延迟低 87%，平均 VQA 仅降 1.3%，代码与权重全部公开。**</p>

+ **Grasp Any Region v2: Generalist Multimodal Region Experts at Scale**
[![paper](https://img.shields.io/badge/Arxiv_2612.03-blue)](https://arxiv.org/abs/2612.03255)
![architecture](https://img.shields.io/badge/GAR_v2-red)
![task](https://img.shields.io/badge/MLLM-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![project](https://img.shields.io/badge/project-blue)](https://msalab-pku.github.io/projects/Grasp-Any-Region-v2/index.html)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**先用掩码过滤噪声描述、再训区域专家，随后用双教师在策略蒸馏回通用 MLLM：GAR-v2-9B 在 GAR-Bench 的问答与描述上同为 75.0%，GAR-Lite-9B 在 11 个通用基准达 81.4%（骨干 81.7%），同时四个区域基准提升 12.4% 到 21.7%，数据、模型与代码全部公开。**</p>

+ **Looked Up, Not Reconstructed: Vision-Language Models Retrieve Each Box Coordinate at Its Own Decoding Steps**
[![paper](https://img.shields.io/badge/Arxiv_2612.03-blue)](https://arxiv.org/abs/2612.03683)
![architecture](https://img.shields.io/badge/Box_Coordinate_Lookup-red)
![task](https://img.shields.io/badge/Grounding_Accuracy-magenta)
![organization](https://img.shields.io/badge/Alibaba_Group-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**对 15 个模型的单个坐标做解码期干预，证明 VLM 的框坐标是逐坐标查出来的而非重建：坐标跟随解码期边缘移动的中位比例为 93%，只跟随解码前移动的 1%；用注意力落点标记失败框的 AUROC 比数字置信度高 0.09 到 0.12，重编码可疑框可收回 42% 到 50% 的 Acc@0.9 收益。**</p>

<!-- direction: llm_vlm_rl -->

+ **Gradient-Aware Scheduling: Coupling Curriculum and Staleness for Async Reinforcement Learning**
[![paper](https://img.shields.io/badge/Arxiv_2612.00-blue)](https://arxiv.org/abs/2612.00091)
![architecture](https://img.shields.io/badge/Staleness_Corrected_Async_RL-red)
![task](https://img.shields.io/badge/GRPO-magenta)
![organization](https://img.shields.io/badge/Independent_Researcher-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用 348 次运行、8 张 H200 重测异步 RL 的陈旧样本策略：加上行为策略比值与 clipping 后滞后 2–8 步几乎无损（82.2%/83.2%/81.1% 对在线 80.8%），但按版本号或散度丢弃样本会让在线通过率再掉 1.3–10.5 点。**</p>

+ **VERVE: Verified Visual Search**
[![paper](https://img.shields.io/badge/Arxiv_2612.00-blue)](https://arxiv.org/abs/2612.00589)
![architecture](https://img.shields.io/badge/Verified_Visual_Search-red)
![task](https://img.shields.io/badge/Multimodal_GRPO-magenta)
![organization](https://img.shields.io/badge/Technical_University_of_Munich-green)
[![project](https://img.shields.io/badge/project-blue)](https://sean-xr.github.io/verve_project/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**为高分辨率视觉搜索配上人工校验的 1,759 对正负查询，评测发现连 Gemini-3.7-Flash 的配对准确率也只有 41.5%；用 GRPO 加入负查询与自验证覆盖率奖励后，Qwen3.5-9B 从 20.1% 提升到 55.3%。**</p>

+ **Duet-PRM: Factorizing Plan Reliability and Step Correctness in Process Reward Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.02-blue)](https://arxiv.org/abs/2612.02167)
![architecture](https://img.shields.io/badge/Plan_Step_Factorized_PRM-red)
![task](https://img.shields.io/badge/Process_Reward_Model-magenta)
![organization](https://img.shields.io/badge/Soochow_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/NenRinCake/Duet-PRM)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把过程奖励模型的单一分数拆成 plan 可靠性与 step 正确性两路三分标签，用多方案多执行自动构造约 52 万条步级监督，在四个数学推理集上 Best-of-8 平均 63.4%，比统一 PRM 多闭合 14.0% 的 oracle 差距。**</p>

+ **DR Tulu 2: Scaling Simulated Environments for Deep Research Agents**
[![paper](https://img.shields.io/badge/Arxiv_2612.02-blue)](https://arxiv.org/abs/2612.02821)
![architecture](https://img.shields.io/badge/DR_Anything_Simulated_Environments-red)
![task](https://img.shields.io/badge/Agent_RL-magenta)
![organization](https://img.shields.io/badge/Allen_Institute_for_AI-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用 DR-Anything 从文档集合加少量种子自动生成研究问题、验证器与本地搜索环境，使每条 rollout 的搜索等待从 186 秒降到 0.8 秒；纯 RL 训练的 DR-Tulu2-4B 在 10 个 Deep Research benchmark 上平均准确率 49.3%。**</p>

+ **Grounded Policy Learning for Computer Use Agents**
[![paper](https://img.shields.io/badge/Arxiv_2612.04-blue)](https://arxiv.org/abs/2612.04357)
![architecture](https://img.shields.io/badge/Grounded_Policy_Learning-red)
![task](https://img.shields.io/badge/Multimodal_DPO-magenta)
![organization](https://img.shields.io/badge/KAIST-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把「动作是否与当前屏幕一致」变成可训练奖励：从 1K 条 AgentNet 轨迹构造文本与图像反事实对，Qwen3.5-9B 的 OSWorld-Verified 成功率从 37.6% 升到 48.0%，屏幕敏感度指数也从 54.7 升到 63.0。**</p>

