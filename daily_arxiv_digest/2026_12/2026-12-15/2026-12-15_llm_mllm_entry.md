<!-- direction: llm_mllm -->

+ **Steering by Osmosis: Implicit LLM Behavior Steering through Context**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14954)
![architecture](https://img.shields.io/badge/Greedy_Persona_Context_Steering-red)
![task](https://img.shields.io/badge/In_Context_Learning-magenta)
![organization](https://img.shields.io/badge/National_University_of_Singapore-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出隐式行为引导：用 persona vector 贪心挑选 5-10 个语义无关的请求-响应对作为上下文，在 4 模型 4 特质的 16 个设置中 15 个胜过最强基线，平均领先 25.5 分，并可迁移到最大 235B 的模型。**</p>

+ **Language Denoising Objectives Extend the Value of Limited Data**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16107)
![architecture](https://img.shields.io/badge/CLM_Denoising_Mixture-red)
![task](https://img.shields.io/badge/Pretraining-magenta)
![organization](https://img.shields.io/badge/Cornell_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出在数据受限时用去噪目标补强因果语言建模：每轮重新采样掩码跨度形成新视图，重复数据下过拟合降低近一半且单 epoch 代价很小，并迁移到重复数学语料的下游推理。**</p>

+ **Starved by Attention: Mitigating Silent Expert Death in Sparse MoEs via Transient Language-Modeling Auxiliary Loss**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17604)
![architecture](https://img.shields.io/badge/Transient_LM_Aux_Loss-red)
![task](https://img.shields.io/badge/MoE-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**发现稀疏 MoE 预训练中早期路由专家会「静默死亡」：180B 模型前五层 3840 个专家可整体零掩码而 MMLU 仅降 0.56 分；用仅在前 2000-10000 步激活的首层 LM 辅助损失 LLAL 即可获 1.20x 计算效率。**</p>

+ **Attention Spoils Recurrence: Reversing Memory Roles in Hybrid Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21548)
![architecture](https://img.shields.io/badge/Stochastic_Window_Capping-red)
![task](https://img.shields.io/badge/Long_Context-magenta)
![organization](https://img.shields.io/badge/Xi’an_Jiaotong_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**揭示混合语言模型中完整注意力让循环层「记忆停滞」，并给出单遍随机截断注意力窗口的修复：冻结注意力只调极少量参数，W=256 的远距检索从 10.4% 升至 99.0%，64K 缓存缩小 36.5 倍。**</p>

+ **Teaching Masked Diffusion Language Models to Say Nothing**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16095)
![architecture](https://img.shields.io/badge/Token_Abstention_Training-red)
![task](https://img.shields.io/badge/Pretraining-magenta)
![organization](https://img.shields.io/badge/University_of_Texas_at_Arlington-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**针对屏蔽扩散语言模型必须填满每个掩码位的缺陷，提出 Token Abstention Training：教模型用专用 null token 弃权并只在值槽内计损失，一步解码达 100% 结构合规与 0.756 exact span F1。**</p>

+ **PivotDraft: Redrafting Beyond the First Tree in Speculative Decoding**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18073)
![architecture](https://img.shields.io/badge/PivotDraft-red)
![task](https://img.shields.io/badge/Speculative_Decoding-magenta)
![organization](https://img.shields.io/badge/School_of_Software_Henan_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**在单次 BF16 验证前加入共享缓存的 FP8 预览-重起草阶段，使候选树可越过叶子继续扩展；平均接受长度达 16.75-19.57 token，端到端加速 7.54-13.07x 且与 BF16 参考逐 token 等价。**</p>

+ **Beyond the Gate: Contribution-Aware Expert Skipping for MoE LLMs**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18209)
![architecture](https://img.shields.io/badge/CASE-red)
![task](https://img.shields.io/badge/MoE-magenta)
![organization](https://img.shields.io/badge/Hikvision_Research_Institute-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出免训练专家跳过方法 CASE：用层输出附近轻量代理估计每个被激活专家的边际贡献以替代门控分数，跳过 50% 精确专家计算仍保留大部分准确率，端到端最高加速 1.5 倍。**</p>

+ **CoPE: Correcting Propagated and Coupled Compression Errors for Post-Training LLM Pruning**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14972)
![architecture](https://img.shields.io/badge/CoPE-red)
![task](https://img.shields.io/badge/Inference_Efficiency-magenta)
![organization](https://img.shields.io/badge/School_of_Computer_Science_and_Engineering_Central_South_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CoPE 把后训练剪枝建模为带校正目标与两个曲率矩阵的稀疏投影序列，同时校正跨层传播误差和 Q-K 耦合误差，插入 Wanda、SparseGPT、OBR 后困惑度最高降低 46%。**</p>

+ **Latent Geometry Compression for Spatially Intelligent Multimodal LLMs**
[![paper](https://img.shields.io/badge/Arxiv_2612.15-blue)](https://arxiv.org/abs/2612.15037)
![architecture](https://img.shields.io/badge/GeoZip-red)
![task](https://img.shields.io/badge/Spatial_Reasoning-magenta)
![organization](https://img.shields.io/badge/Samsung_AI_Cambridge-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**GeoZip 把冻结 3D 基础模型的潜几何压成少量几何 token，由轻量预测器重建跨视角特征，训练后丢弃教师与预测器；2B 规模在 VSI-Bench 上超过同尺寸方法，逼近四倍大的重 3D 编码器模型。**</p>

+ **BCA: Bidirectional Causal Attention**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22625)
![architecture](https://img.shields.io/badge/BCA-red)
![task](https://img.shields.io/badge/LLM_Architecture-magenta)
![organization](https://img.shields.io/badge/MRS_Research_at_Meta-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出双向因果注意力 BCA：用分段线性注意力编码每个键的右侧上下文，通过 attention folding 化为只多几维的标准注意力，缓存仍只追加；算力最优阶梯上全注意力需多 15-26% 计算才能追平。**</p>

+ **SAMTok-v2: A Flexible-Prompt Object Tokenizer with Dense Grounded Data at Scale**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14240)
![architecture](https://img.shields.io/badge/SAMTok_v2-red)
![task](https://img.shields.io/badge/Visual_Grounding-magenta)
![organization](https://img.shields.io/badge/ByteDance-green)
[![project](https://img.shields.io/badge/project-blue)](https://samtok-v2.harboryuan.workers.dev)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SAMTok-v2 将点、框、掩码提示统一为两 token 对象表示，用 11.2M 图像的 DenseWorld-v2 密集 grounded 数据与多教师蒸馏训练；4B 模型达 79.5 gIoU、65.5 grounded recall，VQA 仅比骨干低 0.5 分。**</p>

+ **HiDraft: Long Context Speculative Decoding with Hierarchical Drafter KV**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14420)
![architecture](https://img.shields.io/badge/HiDraft-red)
![task](https://img.shields.io/badge/Speculative_Decoding-magenta)
![organization](https://img.shields.io/badge/National_Yang_Ming_Chiao_Tung_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**HiDraft 让目标模型注意力每轮挑出 drafter 应读取的远距 KV 页并异步从主机内存取回，训练-free 地让滑窗 drafter 恢复长上下文接受长度，在 11 组配对上最高比滑窗快 2.6 倍。**</p>

+ **REFILL: Post-Answer Cache Completion with Pixel Pre-Pruning for Efficient Multi-Turn Vision-Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14464)
![architecture](https://img.shields.io/badge/REFILL-red)
![task](https://img.shields.io/badge/Inference_Efficiency-magenta)
![organization](https://img.shields.io/badge/Department_of_Electronic_Engineering_Hanyang_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**REFILL 把首答与可复用视觉 KV 缓存的准备分离：编码前做分辨率校正的像素剪枝，中间层选问题相关 token 生成首答，答后再补全保留池的上层 KV，首答提速最高 1.43 倍。**</p>

+ **A Spatially Composable Visual Magnitude Direction Enables Causal Control of Quantity Decisions in Vision-Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14485)
![architecture](https://img.shields.io/badge/VMF-red)
![task](https://img.shields.io/badge/Multimodal_Reasoning-magenta)
![organization](https://img.shields.io/badge/1011.ai-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**在视觉语言模型早期多模态层找到一维视觉量级方向 VMF，从 500 张合成点阵估计后可零样本迁移；计数冲突下 VMF 有 98.7% 跟随真实计数，而直接回答仅 51.3%，激活干预可达 92.3% 操控成功率。**</p>

+ **Adaptive Spatial Reasoning with Evolving Visual Expert Selection**
[![paper](https://img.shields.io/badge/Arxiv_2612.15-blue)](https://arxiv.org/abs/2612.15172)
![architecture](https://img.shields.io/badge/MoVE_MLLM-red)
![task](https://img.shields.io/badge/Spatial_Reasoning-magenta)
![organization](https://img.shields.io/badge/University_of_Edinburgh-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出混合视觉专家 MLLM：语言引导的分层路由器依据演化的推理隐状态在多层动态选择语义、物体中心、时序、生成与几何等预训练视觉专家，3B 模型在 3D 检测与 grounding 上超过 7B 几何增强基线。**</p>

+ **BraidKV: Bandwidth-Demand-Aware KV Cache Placement for Agentic LLM Serving**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16196)
![architecture](https://img.shields.io/badge/BraidKV-red)
![task](https://img.shields.io/badge/KV_Cache-magenta)
![organization](https://img.shields.io/badge/Hong_Kong_University_of_Science_and_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**BraidKV 改为按每条请求的加载带宽需求而非复用概率，把 agentic 负载的 KV 跨 HBM、DRAM、SSD 分层切分并借工具调用预测预算，最多降低 90.7% GPU stall 时间、TTFT 提升 1.1-5.9 倍。**</p>

+ **Into the Continuum: Efficient Semi-Continuous Diffusion LLMs**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16310)
![architecture](https://img.shields.io/badge/SC_dLLM-red)
![task](https://img.shields.io/badge/LLM_Architecture-magenta)
![organization](https://img.shields.io/badge/National_University_of_Singapore-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SC-dLLM 以约 1.1B 额外 token 把预训练自回归 LLM 转成块状半连续扩散模型，每块从 MASK 出发、在连续状态中 refine 并提交离散 token，七个基准总分 46.8/63.89，超过 Fast-dLLM v2。**</p>

+ **Thinking with Spatial Evidence: 3D-Grounded Evidence Learning for Video Spatial Understanding**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17323)
![architecture](https://img.shields.io/badge/EvidenceThinker-red)
![task](https://img.shields.io/badge/Video_Understanding-magenta)
![organization](https://img.shields.io/badge/INSAIT_Sofia_University_“St._Kliment_Ohridski”-green)
[![project](https://img.shields.io/badge/project-blue)](https://insait-institute.github.io/EvidenceThinker/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把视频空间问答拆成 3D 证据接地与证据条件作答两阶段：VLM 预测逐帧有向 3D 框并做多视角重投影一致性监督，再用 CoT 几何规则蒸馏作答，较仅答案监督基线在 ReVSI 上提升 13.1 分。**</p>

+ **Gordian: Cutting the Knot to Upcycle Transformers into Position-Free Long-Context Hybrids**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18111)
![architecture](https://img.shields.io/badge/Gordian-red)
![task](https://img.shields.io/badge/Long_Context-magenta)
![organization](https://img.shields.io/badge/Advanced_Micro_Devices_Inc.-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Gordian 在 upcycling 蒸馏早期随机步移除 RoPE，并用记忆下限与注意力温度两项免训练修正，让无位置编码混合模型在 256k（4 倍训练长度）持平或超过带 RoPE 版本，解码比 dense 基座快 3 倍。**</p>

+ **RTP: Recall Then Prune for the Recall-Interference Paradox in High-Resolution MLLMs**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21645)
![architecture](https://img.shields.io/badge/RTP-red)
![task](https://img.shields.io/badge/Visual_Grounding-magenta)
![organization](https://img.shields.io/badge/School_of_Mathematics_and_Statistics_Xian_Jiaotong_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**提出召回后再剪枝 RTP：HSAR 用角色条件注意力与多层隐状态相似性补回漏检区域，PSP 以联合证据覆盖选最小裁剪集；Qwen3-VL-8B 在 V* 达 95.3%，比直接回答高 12.0 分。**</p>

+ **Virtualizing Long-Context KV Caches with Multipole Far-Field Approximations: Zero-Sync GPU-LRU Offloading Beyond VRAM Limits**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21735)
![architecture](https://img.shields.io/badge/BIRCH_TC_LRU-red)
![task](https://img.shields.io/badge/KV_Cache-magenta)
![organization](https://img.shields.io/badge/Inria_CAMUS_Team-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**BIRCH-TC-LRU 用多极远场近似虚拟化长上下文 KV：摘要常驻显存、原始叶向量经零拷贝 UVA 外放到主机内存，32GB RTX 5090 上 128k Llama-3.1-8B 仅需 22.7GB 显存、45.5 tok/s。**</p>

