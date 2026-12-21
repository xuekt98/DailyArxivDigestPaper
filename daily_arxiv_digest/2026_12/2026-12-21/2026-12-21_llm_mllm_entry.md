<!-- direction: llm_mllm -->

+ **ASA-Prune: Adaptive Frame Sampling and Token Allocation via Query-Frame Affinity for Video LLMs**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25709)
![architecture](https://img.shields.io/badge/ASA_Prune-red)
![task](https://img.shields.io/badge/Inference_Efficiency-magenta)
![organization](https://img.shields.io/badge/College_of_Computer_Science_Nankai_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ASA-Prune 提出训练无关的视频 LLM 剪枝框架：QAFS 按查询-帧亲和度自适应选帧，QTBA 以动态规划分配每帧 token 预算；在 LLaVA-OneVision-7B 上保留 10% token 仍维持 100.6% 原始精度，仅用 14.3% FLOPs。**</p>

+ **Recovering Tool Caches from Mutable Contexts via Projection Steering**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25827)
![architecture](https://img.shields.io/badge/Reprise-red)
![task](https://img.shields.io/badge/KV_Cache-magenta)
![organization](https://img.shields.io/badge/School_of_Computer_Science_and_Technology_East_China_Normal_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Reprise 让被上下文压缩后重新出现的工具响应复用旧缓存：沿原前缀与新前缀的均值表示方向投影引导隐藏状态，重建 KV 与循环状态，精度距全量重算 1.66% 内，超时率最高降 47.17%。**</p>

+ **DSpruce: Shortlist-Restricted Serial Correction for Parallel Block Speculative Decoding**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25909)
![architecture](https://img.shields.io/badge/DSpruce-red)
![task](https://img.shields.io/badge/Speculative_Decoding-magenta)
![organization](https://img.shields.io/badge/School_of_Engineering_Kwansei_Gakuin_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DSpruce 为并行块投机解码加装短名单受限串行修正：仅更新 top-M 候选分数并由循环头维持 token 间依赖，8 个基准上 N=256 时平均接受长度超过 12 token，端到端解码最高加速 11.4×。**</p>

+ **One Rollout Is Enough: Offline On-Policy Distillation for Vision-Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21623)
![architecture](https://img.shields.io/badge/R3_OPD-red)
![task](https://img.shields.io/badge/Reasoning_Distillation-magenta)
![organization](https://img.shields.io/badge/School_of_Computer_Science_and_Technology_Xi’an_Jiaotong_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**R3-OPD 提出单次 rollout 的离线 on-policy 蒸馏：Reread 用放大图像注意力的反事实前向定位稀疏视觉敏感 token，Redirect 重定向监督；十基准平均精度升至 60.1%，训练 GPU 时比在线同法省 10.5–11.7×。**</p>

+ **Keep the Recent, Tier the Past: Bounded KV Memory for Streaming Video with Hybrid VLMs**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22581)
![architecture](https://img.shields.io/badge/Varve-red)
![task](https://img.shields.io/badge/KV_Cache-magenta)
![organization](https://img.shields.io/badge/Wuhan_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Varve 为混合 VLM（Gated DeltaNet 加全注意力）设计训练无关的 KV 保留策略：先按年龄层把历史预算分到各时间段、再按重要性选 token，Qwen3.5-9B 上 7 个基准均列前二，Video-MME 67.1%。**</p>

+ **KV-Cheese: Proactive Learned KV Eviction for Long-Horizon Agents**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22802)
![architecture](https://img.shields.io/badge/KV_Cheese-red)
![task](https://img.shields.io/badge/KV_Cache-magenta)
![organization](https://img.shields.io/badge/Tsinghua_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**KV-Cheese 为长程工具型 agent 协同设计主动式可学习 KV 驱逐与低侵入稀疏运行时：Dual-Delta 控制器用常量循环记忆决策驱逐，约 60% 驱逐下 SWE-Bench Pro V2 通过率 92.2% 与全量 KV 持平。**</p>

+ **Screen Time Is Not World Time: Two Clocks for Understanding Temporally Desynchronized Video**
[![paper](https://img.shields.io/badge/Arxiv_2612.26-blue)](https://arxiv.org/abs/2612.26095)
![architecture](https://img.shields.io/badge/DTR-red)
![task](https://img.shields.io/badge/Video_Understanding-magenta)
![organization](https://img.shields.io/badge/Nanyang_Technological_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文指出视觉语言模型常把屏幕时间当成世界时间：构建 17,724 题、2,867 视频的 TwoclockBench，9 个开源模型时钟敏感题最高仅 57.9%，并以双时钟事件表思维链训练 DTR 把准确率提至 90% 以上。**</p>

+ **Kwen: From Post-Trained Qwen to Fixed-State Recurrence**
[![paper](https://img.shields.io/badge/Arxiv_2612.28-blue)](https://arxiv.org/abs/2612.28848)
![architecture](https://img.shields.io/badge/Kwen-red)
![task](https://img.shields.io/badge/State_Space_Model-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Kwen 把后训练的 Qwen3.5 混合模型转为全循环固定状态模型：GDN 层换 KDA、全注意力层换扩展状态 ES-KDA 并迁移教师投影与衰减参数；RULER 九任务 4K–128K 平均 96.5%，128K 请求缓存 131 MiB。**</p>

+ **Ansight: Answer-Sensitive, Spatially Diverse Visual Token Pruning**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29796)
![architecture](https://img.shields.io/badge/Ansight-red)
![task](https://img.shields.io/badge/Inference_Efficiency-magenta)
![organization](https://img.shields.io/badge/University_of_British_Columbia-green)
[![project](https://img.shields.io/badge/project-blue)](https://peymoon.github.io/ansight/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Ansight 用模型自身答案对视觉 token 的 Gradient×Activation 敏感度蒸馏出轻量查询条件选择器，并结合区域空间覆盖与特征多样性；LLaVA-NeXT-7B 在仅 5% token 下保留 94.9% 性能，端到端加速 2.7×。**</p>

+ **ResGraft: Two-Regime Residual-Write Attribution and Selective Grafting for Long-Video MLLMs**
[![paper](https://img.shields.io/badge/Arxiv_2612.20-blue)](https://arxiv.org/abs/2612.20615)
![architecture](https://img.shields.io/badge/ResGraft-red)
![task](https://img.shields.io/badge/Inference_Efficiency-magenta)
![organization](https://img.shields.io/badge/University_of_Science_and_Technology_of_China-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ResGraft 提出长视频 MLLM 两阶段视觉 token 压缩：早期空间合并与解码器中期语义收敛，配合 Gram 归因、VIF 门控与同源嫁接；比 GlimpsePrune 少最多 42.2% token-layer 并领先长视频问答精度。**</p>

+ **Why Use Rollouts Only Once? Encore: Efficient On-Policy Distillation with Anchored Rollout Reuse**
[![paper](https://img.shields.io/badge/Arxiv_2612.20-blue)](https://arxiv.org/abs/2612.20324)
![architecture](https://img.shields.io/badge/Encore-red)
![task](https://img.shields.io/badge/Distillation-magenta)
![organization](https://img.shields.io/badge/UC_Irvine-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Encore 指出 on-policy 蒸馏的每条 rollout 不必只用一次：复用同一批多次并用 PPO 式比率裁剪锚定采样学生，两个 1.7B 学生上用 2–8 遍训练快 1.5–4.4× 且匹配单遍精度。**</p>

+ **Tacit: Learning to Learn from a Poor Gradient for Forward-Only Document Internalization**
[![paper](https://img.shields.io/badge/Arxiv_2612.23-blue)](https://arxiv.org/abs/2612.23880)
![architecture](https://img.shields.io/badge/Tacit-red)
![task](https://img.shields.io/badge/Model_Editing-magenta)
![organization](https://img.shields.io/badge/Xiaohongshu-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Tacit 是纯前向的文档内化编译器：多遍前向把任意长文档流式写入固定秩 LoRA 适配器，用闭式残差伪梯度更新；2B 模型上每文档仅 15.3 MB 状态，60K token 峰值显存 7.8 GiB，比反向传播省得多。**</p>

+ **Grounding One Object at a Time: History Heads Read Generated Boxes to Avoid Repeating Objects in Vision-Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25911)
![architecture](https://img.shields.io/badge/History_Heads-red)
![task](https://img.shields.io/badge/Visual_Grounding-magenta)
![organization](https://img.shields.io/badge/The_University_of_Tokyo-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文在 Qwen3-VL-2B 与 InternVL3.5-2B 的 448 个注意力头中找出 16 个「history heads」，它们读取已生成框文本以抑制重复；据此的免训练对比解码把不终止输出从 25% 降到 2%、8% 降到 1% 并提升 F1。**</p>

+ **TOSS: Test-Time On-Policy Self-Distillation for Continual Self-Improvement**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25962)
![architecture](https://img.shields.io/badge/TOSS-red)
![task](https://img.shields.io/badge/Test_Time_Adaptation-magenta)
![organization](https://img.shields.io/badge/School_of_Computing_and_Data_Science_The_University_of_Hong_Kong-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**TOSS 提出测试时 on-policy 自蒸馏的持续自改进方法：用自信 rollout 组成面板作留一法特权信息，并由冻结基座教师与跟踪教师双源监督；Qwen3-VL-8B 平均涨 4.01%，Qwen2.5-VL-3B 涨 17.66%。**</p>

+ **History-Aware and Scope-Constrained Skill Evolution for Coding Agents**
[![paper](https://img.shields.io/badge/Arxiv_2612.28-blue)](https://arxiv.org/abs/2612.28888)
![architecture](https://img.shields.io/badge/EvoGraph-red)
![task](https://img.shields.io/badge/Code_Agent-magenta)
![organization](https://img.shields.io/badge/Zhejiang_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**EvoGraph 为 coding agent 提出历史感知且作用域受限的技能自演化框架：用演化历史图保存技能各版本与仓库作用域，SWE-bench Verified/Pro 上四个模型平均相对分辨率提升 6.90%–14.04%。**</p>

+ **Look Where You Reason: Reasoning-Guided Spatial Grounding for Distilling Reasoning Segmentation Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29883)
![architecture](https://img.shields.io/badge/LookSeg-red)
![task](https://img.shields.io/badge/Visual_Grounding-magenta)
![organization](https://img.shields.io/badge/Beijing_Jiaotong_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Look Where You Reason 提出推理分割蒸馏框架：DV-OPD 用目标裁剪加全图的双视图教师做 on-policy token 级监督，RSG 监督推理引导的空间路由；4B 模型在 ReasonSeg 达 70.7% gIoU、65.9% cIoU。**</p>

+ **AuthDiff: Measuring and Constraining Authorization Drift in LLM Agents**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29904)
![architecture](https://img.shields.io/badge/AuthDiff-red)
![task](https://img.shields.io/badge/Safety_Alignment-magenta)
![organization](https://img.shields.io/badge/Institute_of_Software_Chinese_Academy_of_Sciences-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**AuthDiff 定义并度量 LLM agent 的授权漂移：同一请求在一次更新前后由拒绝变为放行且无受信授权；11 个模型在 Progent 上均有漂移，在线防护在 GPT-5.6-Luna 上将每次更新漂移事件降 86.9%。**</p>

+ **TRIM: Training-Free Retrieval from Intermediate Model States**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29933)
![architecture](https://img.shields.io/badge/TRIM-red)
![task](https://img.shields.io/badge/Retrieval-magenta)
![organization](https://img.shields.io/badge/Lingnan_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**TRIM 免训练地研究 LLM 中间层检索：token 级匹配显示浅层已含检索证据，注意力重聚合与几何校准补足原生读出的缺口；Qwen3-Embedding-4B 第 25 层保留 91.6% nDCG@10，编码快 26.8–30.5%。**</p>

+ **Look Closer, Segment Better: Query-Guided Visual Token Unfolding**
[![paper](https://img.shields.io/badge/Arxiv_2612.30-blue)](https://arxiv.org/abs/2612.30454)
![architecture](https://img.shields.io/badge/VTU-red)
![task](https://img.shields.io/badge/Visual_Grounding-magenta)
![organization](https://img.shields.io/badge/Institute_of_Computing_Technology_Chinese_Academy_of_Science-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**VTU 提出查询引导的视觉 token 展开：MLLM 先理解粗粒度视觉 token，再由轻量路由器选 token 展开成细粒度并插到分割 token 前；8B 模型指代分割平均 cIoU 85.6%，仅增加少量 token。**</p>

+ **Sample the Order, Not the Token: Test-Time Scaling for Masked Diffusion Language Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.30-blue)](https://arxiv.org/abs/2612.30508)
![architecture](https://img.shields.io/badge/OSE-red)
![task](https://img.shields.io/badge/Test_Time_Compute-magenta)
![organization](https://img.shields.io/badge/Mila_-_Quebec_AI_Institute-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**OSE 指出掩码扩散语言模型的多样性应来自解掩码顺序：用单参数 Plackett-Luce 扰动采样器位置排序并多数投票；Dream 上答案多样性升 2–5×，最多领先自一致性 45.5 分，并恢复 GRPO 梯度。**</p>

+ **Incoherent Feedback: Eliminating Residual-Stream Massive Activations in Orthogonalized Pretraining**
[![paper](https://img.shields.io/badge/Arxiv_2612.31-blue)](https://arxiv.org/abs/2612.31016)
![architecture](https://img.shields.io/badge/HadaSmooth-red)
![task](https://img.shields.io/badge/Pretraining-magenta)
![organization](https://img.shields.io/badge/Huawei_Foundation_Model_Department-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**HadaSmooth 在 Muon 正交化预训练的末层 RMSNorm 与 LM head 之间插入固定 Hadamard 旋转，切断残差流 massive activation 的三环反馈；9B 上末层 top-1 通道能量降 54×，零参数且可折叠进 head。**</p>

+ **SAE-Locked LoRA: Edit-Specific Sparse-Feature Gradient Routing for Low-Interference Knowledge Editing**
[![paper](https://img.shields.io/badge/Arxiv_2612.31-blue)](https://arxiv.org/abs/2612.31107)
![architecture](https://img.shields.io/badge/SAE_Locked_LoRA-red)
![task](https://img.shields.io/badge/Model_Editing-magenta)
![organization](https://img.shields.io/badge/Oklahoma_State_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SAE-Locked LoRA 用冻结稀疏自编码器作编辑专属坐标系：按编辑梯度归因选最小 latent 集只路由编辑梯度；CounterFact 局部性 89.5 对 LoRA 63.7，100 次顺序编辑后仍保留 91.8% 成功率。**</p>

+ **Easy Scaling with Batched Transformers**
[![paper](https://img.shields.io/badge/Arxiv_2612.31-blue)](https://arxiv.org/abs/2612.31170)
![architecture](https://img.shields.io/badge/Batched_Transformer-red)
![task](https://img.shields.io/badge/Scaling_Law-magenta)
![organization](https://img.shields.io/badge/Meta_AI-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**batched transformer 让 n 条各自权重的窄 lane 在每个子层后用学的双随机矩阵混合残差流，把 lane 数变成第二缩放轴；4.5B 预注册测试中双 lane 切片仅用 2.4% 算力即把最终 loss 预测在 1.3 milli-nats 内。**</p>

