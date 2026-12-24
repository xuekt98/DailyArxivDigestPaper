# Mine Arxiv Daily Digest - 2026-12-24 (LLM 与多模态模型 Axis, 15 papers)

**Generated**: 2026-12-24 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-23 (announced 2026-12-23 01:00 UTC)

**Batch window**: 2026-12-18T19:00:00Z .. 2026-12-23T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: llm_mllm (15 papers, base 22, cap 35)

**Directions**: llm_mllm (15)

**Selection**: 15 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 语言模型与多模态模型的设计、推理、agent、效率、上下文与安全，含视频理解、GUI agent 与文档理解

**Wild-card**: 0 篇 —— llm_mllm 730 篇够格候选、rel≥8 共 15 篇，本轴 15 个席位正好由全部 rel≥8 论文按顺序占满，候选池并不短缺，没有启用任何补位名额。

本轴 15 篇 vs 基准 22，缺 7 个名额：llm_mllm 够格候选 730 篇、rel≥8 共 15 篇、rel≥9 共 2 篇，2 篇 rel9 与 13 篇 rel8 全部入选，即 rel≥8 供给已被吃满。全方向没有 rel≥9 落选，未撞到 axis 上限 35；缺的 7 个名额让给其他轴，由 rl 与 world_embodied 的超额吸收。

---

## LLM 与多模态模型（架构 / 推理 / agent / 效率 / 视频 / GUI） · `llm_mllm` (15 papers)

15 篇（基准 22，缺 7 个名额），含 2 篇 rel9，rel≥8 供给 15 篇全部入选。MERLION-Bench 用 782 张历史照片与 59,394 条原子声明测 VLM 对图注的依赖：遮住图中文字地标准确率降 19–46 点，植入假地名被 31%–84% 采信；Nested-MoE 从一个 MoE 得到嵌套子模型族，半容量保留 97.1% 精度、省 45.9% 权重显存；KVQSA 零骨干训练换级 KV 选择，1M 上下文解码加速 5.18× 且保留 99.3–99.5%；Linear Indexer 折叠 64 个 query head，256K indexer 快 10.4×；CASK 视频 KV 覆盖选择 +10.8%；MANTA 自适应压缩 +9.3%/+5.4%；HaRD 删 jailbreak token，有害率 69%→10%；LLaVA-OneVision-2.5 全双工流式 30 fps、RefSpatial 61.4 对 40.0；Marlin 循环 KV 记忆把两跳准确率 0% 提到 95.5–99.6%。

### 1. Seeing the Past or Reading the Label? Claim-Level Measurement of Text Reliance and Error Propagation in VLM Descriptions of Historical Photographs

**arXiv**: [2612.33987](https://arxiv.org/abs/2612.33987) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, vlm-benchmark, caption-reliance, historical-photographs, claim-verification, error-propagation, Hong Kong Polytechnic University | **Categories**: cs.CV | **Pages**: 44

**Authors**: Lin Du; Haolin Li; Deqian Kong; Zhuangzhuang Song

**Affiliation**: The Hong Kong Polytechnic University; Diduhui Studio; University of California, Los Angeles

**Abstract**

> National libraries and archives hold millions of under-catalogued historical images. Whether a vision-language model (VLM) sees the photograph or just reads its printed caption can determine whether AI cataloguing enriches the historical record or quietly corrupts it. Pixel-grounded faithfulness metrics cannot score knowledge-bound claims ("completed in 1928"), and no historical-image benchmark verifies individual claims with experts. MERLION-Bench measures reliance on captions with three contributions. (1) A factuality corpus of 782 Singapore postcards and photographs (c. 1880-1970), 748 of them decomposed into 59,394 atomic claims in 13 categories. An AI reviewer assigns each claim a verdict with cited evidence. Trained experts read every verdict and correct by exception. Of these claims, 14,228 carry explicit expert rulings and the rest carry expert-endorsed AI verdicts. A three-coder blind audit checks label quality. (2) An ecological perturbation protocol that masks all embedded text or stamps a real but incorrect place name onto the masked image, yielding 95,754 re-verified perturbed claims. Unlike synthetic prompt injection, this misleading signal can originate in the historical artifact itself: some period captions are misprinted. (3) A controlled evaluation of eight VLMs on six automatically scorable derived tasks with pre-specified hypotheses. The models read the image through its caption: masking in-image text drops landmark accuracy by 19-46 points; a planted false name is adopted on 31% (most resistant model) to 84% (most credulous) of images each model identifies correctly without it, while all models transcribe the planted text equally well (99% or more), so the models differ not in what they see but in what they believe; and 14-82% of century-old misprinted captions are endorsed as fact. We release the corpus, perturbation logs, and evaluation suite.

**Key findings**

- **Finding**: 在 782 张照片、748 张拆出的 59,394 条原子 claim 上，24.3% 的 claim 未通过专家复核；遮掉图上文字后 8 个 VLM 的地标识别准确率下降 19-46 分，植入的假地名被采纳比例为 31%-84%。
- **Inference**: 所有模型对植入文字的转写率都在 99% 以上但采纳率差异极大，说明差异不在视觉读取而在是否相信文字，属于知识绑定型错误而非感知错误。
- **Recommendation**: 用 VLM 给历史影像编目时，先跑一遍遮文字条件的对照评估来量化 caption 依赖，并对世纪前误印 caption 的采信率（14%-82%）做抽检。

**Key figures**

*Framework - The measurement in one view. Left: one postcard under the three conditions: the original scan (O), the same image with every detected text element masked (Text-Cut, TCT), and the masked imag*

![Seeing the Past or Reading the Label? Claim-Level Measurement of Text Reliance and Error Propagation in VLM Descriptions of Historical Photographs - framework](res/2612.33987_framework.png)

**Why this ranks #1**: MERLION-Bench 用 782 张新加坡历史明信片与照片拆出的 59,394 条原子 claim（其中 14,228 条有专家裁定）做 claim 级测量，并在 8 个 VLM 上证明模型是读图上文字而不是看图：遮掉图内文字使地标准确率掉 19-46 分，植入假地名被 31%-84% 采纳。

---

### 2. Nested-MoE: Learning a Model Family Across Memory Budgets from One Pretrained MoE

**arXiv**: [2612.37744](https://arxiv.org/abs/2612.37744) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, mixture-of-experts, memory-budget, model-family, knowledge-distillation, expert-pruning, Fudan University | **Categories**: cs.CV, cs.LG | **Pages**: 45

**Authors**: Chongjun Tu; Wei Cheng; Peng Ye; Yicheng Rong; Gang Yu; Difan Zou; Tao Chen

**Affiliation**: Fudan University; StepFun; CUHK; Shanghai Innovation Institute

**Abstract**

> Mixture-of-experts (MoE) models activate few experts per token yet keep all routed experts in memory, so one fixed checkpoint cannot serve diverse memory budgets. Training separate checkpoints per tier multiplies storage, whereas width-sliced supernets distort pretrained projections, one-shot pruners break reasoning closure, and conventional joint distillation can disrupt correct predictions at smaller budgets. We present Nested-MoE, a lightweight two-stage framework that adapts one pretrained MoE into a strictly nested family of intact-expert sub-models across memory budgets. First, recalibrated backward expert ordering removes intact experts across memory boundaries using signed cross-expert interactions, refreshed layer inputs, and ending-position retention to preserve reasoning closure. Second, verifier-protected joint distillation trains pairs of sub-models on the same offline teacher responses. When the smaller sub-model passes verification, we block the larger sub-model's direct weight gradients on their overlapping routed experts for that prompt. Across seven multimodal MoE backbones (Qwen, GLM, and DeepSeek) and nine benchmarks, Nested-MoE achieves higher average accuracy than static expert pruning baselines before recovery, exceeds width-sliced supernets by 10 to 36 points after recovery, and surpasses Sandwich KD on six models. For example, at half capacity, Qwen3.5-35B-A3B retains 97.1% of teacher accuracy with 45.9% less BF16 weight memory, and DeepSeek-V4.1-Flash retains 98.4% with 134.5 GiB (28.8%) less memory. Our code is publicly available at https://github.com/Transl9/Nested-MoE and our models at https://huggingface.co/collections/Transl/nested-moe.

**Key findings**

- **Finding**: 在 7 个多模态 MoE 骨干与 9 个基准上，Nested-MoE 半容量下 Qwen3.5-35B-A3B 保留 97.1% 教师准确率、BF16 权重显存减少 45.9%，DeepSeek-V4.1-Flash 保留 98.4%、显存减少 134.5 GiB（28.8%）。
- **Inference**: 一份检查点即可覆盖多个显存档位（图 1 对比八个按预算单独存的检查点共 238 GiB），部署时不必为每个档位各存一份权重。
- **Recommendation**: 若要在同一份 MoE 权重上服务多种显存预算，可用 Nested-MoE 两阶段后训练替代按预算分别重训或直接按宽度切片。

**Key figures**

*Framework - Overview of Nested-MoE and accuracy–memory frontier across hardware tiers. Illustrated on Qwen3.5-35B-A3B. (a) Com- pared with eight per-budget checkpoints (238 GiB total) and width-sliced s*

![Nested-MoE: Learning a Model Family Across Memory Budgets from One Pretrained MoE - framework](res/2612.37744_framework.png)

*Result - Overview of Nested-MoE. Stage 1 (Sec. 3.2). Keeping the pretrained model frozen, we step from larger to smaller budgets (Mbj →Mbj+1) and recompute layer inputs at each budget transition. In*

![Nested-MoE: Learning a Model Family Across Memory Budgets from One Pretrained MoE - result](res/2612.37744_result.png)

**Why this ranks #2**: 把一份预训练 MoE 自适应成跨显存预算严格嵌套的完整专家子模型族：在 7 个多模态 MoE 骨干（Qwen/GLM/DeepSeek）与 9 个基准上，恢复后比 width-sliced supernet 高 10-36 分；半容量下 Qwen3.5-35B-A3B 保留 97.1% 教师准确率、少占 45.9% BF16 权重显存。

---

### 3. Models See More Than They Say: The Answer Bottleneck in Multimodal Language Models

**arXiv**: [2612.36278](https://arxiv.org/abs/2612.36278) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, answer-bottleneck, vlm-interpretability, decoding-analysis, answer-selection, textvqa-gqa, State Key Laboratory of Cognitive | **Categories**: cs.CV | **Pages**: 46

**Authors**: Hong-Han Wang; Yuntao Wang; Jiawei Huang; Hu Ding

**Affiliation**: State Key Laboratory of Cognitive Intelligence, University of Science and Technology of China

**Abstract**

> Multimodal language models can encode useful visual information and still answer incorrectly. We investigate this gap through the Guided Answer Space (GAS), an explicit set of candidate answers specifying the alternatives the model must distinguish. By varying this space while keeping the image, question, and target answer fixed, and intervening on intermediate representations, we provide evidence for an Answer Bottleneck in determining correct answers from encoded visual evidence. Crucially, intermediate visual representations already provide substantial support for accurate open-ended answers: they help recover accuracy lost to image corruption and retain much of their contribution even when their states are held fixed in later layers. Across eleven models on TextVQA and GQA, two-choice selection depends on visual tokens through fewer layers than open-ended answering, with a median difference equivalent to 42% of model depth; expanding the GAS extends this dependence to later layers. Building on these findings, we develop a two-stage inference procedure that constructs a GAS from other models' answers and then selects the final answer from it, without ground-truth access during either stage. With only one answer from each of two other models, this procedure corrects a third of the target model's original open-ended errors and improves accuracy by 2.49 percentage points, whereas sampling more answers from the target model itself brings no gain. Our findings show that answer requirements shape the decoder's reliance on visual evidence and that models can recognize correct answers they fail to generate.

**Key findings**

- **Finding**: 跨 11 个模型，两选一选择依赖视觉 token 的层数比开放作答少，中位数差相当于 42% 的模型深度；扩充候选答案空间会把这种视觉依赖延伸到更后的层。
- **Inference**: 中间层视觉表征已包含足以恢复开放答案的信息，错误主要出在解码末段把证据收敛成答案这一步。
- **Recommendation**: 推理时从其他模型各取 1 条答案构造候选集再让目标模型做选择（无需 ground truth），比让目标模型自己多采样更划算。

**Key figures**

*Framework - The Answer Bottleneck. The later decoder layers under the amber bracket illustrate difficulty in determining a correct answer from encoded visual evidence. On the same TextVQA image and ques*

![Models See More Than They Say: The Answer Bottleneck in Multimodal Language Models - framework](res/2612.36278_framework.png)

*Result - The GAS changes visual dependency depth. (a) Visual token removal on LLaVA- OV-1.5-8B; markers indicate ℓdep. (b) Median ¯ℓdep when adding candidates to TextVQA/GQA or removing them from MMB*

![Models See More Than They Say: The Answer Bottleneck in Multimodal Language Models - result](res/2612.36278_result.png)

**Why this ranks #3**: 在 11 个多模态模型、TextVQA 与 GQA 上把答案瓶颈做成可干预实验：两选一依赖视觉 token 的层数比开放作答少，中位差相当于 42% 的模型深度；据此用另外两个模型各 1 条答案构建 Guided Answer Space，把目标模型开放作答错误纠正三分之一、准确率提升 2.49 个百分点。

---

### 4. Memory as Program: Should Agents Run Their Experience Instead of Rereading It?

**arXiv**: [2612.38570](https://arxiv.org/abs/2612.38570) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, agent-memory, executable-programs, webarena, experience-reuse, exploration, CFAR | **Categories**: cs.AI, cs.CL, cs.LG | **Pages**: 35

**Authors**: Tianyi Tang; Yuyang Li; Jie-Jing Shao; Haiyan Yin

**Affiliation**: CFAR, IAIC, A*STAR; National University of Singapore

**Abstract**

> Memory allows LLM agents to carry experience from past interactions into new situations, where earlier successes and failures can inform their decisions. Yet many systems supply retrieved memories as context, leaving their influence on action selection to the model's interpretation. Memory used this way remains advisory, suggesting what to do without explicitly determining action admissibility or candidate values. We introduce Memory as Program (MemAP), a framework that expresses an agent's control policy through executable programs configured by accumulated experience. MemAP exposes memory traces through a programmable symbolic interface, allowing executable programs to compare their decision contexts and use the associated feedback. During execution, these programs retrieve transferable experience, compute return-grounded action values, and enforce admissibility constraints, using novelty to guide exploration when return support is insufficient. Interaction feedback updates MemAP's program state, revising where stored experience applies and how it influences subsequent decisions while leaving program definitions fixed. On WebArena, MemAP achieves 61.9% success with GPT-4o, outperforming the evaluated memory-based baselines in overall success, and reaches 68.7% with GPT-5. Ablations also show that executing the same experience outperforms contextual reuse and that program-state adaptation further improves success. MemAP also better preserves transferable-precedent retrieval as memory grows, achieving twice A-MEM's Hit@5 at the largest tested scale, and reuses fixed source-site memory on held-out real-world websites with higher success and shorter successful trajectories than A-MEM. Code is available at https://github.com/MemoryAsProgram/MemAP-code.

**Key findings**

- **Finding**: 在 WebArena 上 MemAP 用 GPT-4o 取得 61.9% 成功率、用 GPT-5 取得 68.7%，消融显示执行同一份经验优于上下文复用，程序状态自适应还能进一步提升成功率。
- **Inference**: 记忆条目越多，上下文式复用的检索越容易被稀释，而程序式接口把经验的可适用条件显式化，因此能保持 Hit@5（最大规模下为 A-MEM 的 2 倍）。
- **Recommendation**: 为 LLM agent 设计长期记忆时，可把检索片段做 prompt 替换为把经验编译成带约束的动作值查询，并在固定源站点记忆上验证对未见过网站的可迁移性。

**Key figures**

*Framework - MemAP provides a programmable interface between memory and policy. (a) Tradi- tional memory is reread as context. (b) MemAP compiles experience into programs that compute action values with*

![Memory as Program: Should Agents Run Their Experience Instead of Rereading It? - framework](res/2612.38570_framework.png)

*Result - MemAP turns accumulated experience into an executable decision rule. (1) Compose: records become typed structures and transfer relations. (2) Execute: retrieval, constraint, and value progra*

![Memory as Program: Should Agents Run Their Experience Instead of Rereading It? - result](res/2612.38570_result.png)

**Why this ranks #4**: 把记忆从检索回来当上下文改成编译成可执行程序：程序按决策上下文计算 grounded 动作值并强制可采纳约束，WebArena 上 GPT-4o 达 61.9%、GPT-5 达 68.7%，最大测试规模下可迁移先例检索 Hit@5 是 A-MEM 的两倍。

---

### 5. KVQSA: Lightweight Query-Selective Attention Heads for Zero-Backbone-Training Local Long-Context LLM Acceleration

**arXiv**: [2612.38596](https://arxiv.org/abs/2612.38596) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, kv-cache, sparse-attention, long-context, inference-efficiency, cuda-kernel, Key Laboratory of High Confidence | **Categories**: cs.CL | **Pages**: 11

**Authors**: Zixing Wang; Zhuo Chen; Di Chai; Leye Wang

**Affiliation**: Key Laboratory of High Confidence Software Technologies, Ministry of Education, Peking University; Northwestern Polytechnical University; Independent Researcher; Shanghai University of Finance and Economics

**Abstract**

> Long-context inference on consumer and workstation GPUs is bottlenecked by KV-cache bandwidth during decoding. Natively trained sparse attention (NSA, MoBA) requires costly pretraining or fine-tuning, while datacenter distillation (D-LSA) targets multi-GPU BF16 serving at 1M-10M scale using hundreds of millions of tokens, leaving single-GPU quantized KV-cache deployment underexplored. We present KVQSA, a zero-backbone-training framework for retrofitting lightweight Query-Selective Attention (QSA) block-routing heads onto frozen dense and hybrid LLMs. KVQSA freezes 100% of base weights, adds compact routing projections (<0.2% params; +106 MiB FP16 for 30B), and distills them layer-wise via KL divergence in 20.2s on 8xA100 GPUs from 6 unlabeled 8K documents using LeakyReLU-to-ReLU annealing to prevent dead-ReLU collapse. We develop fused D in {128, 256} block-sparse CUDA kernels supporting FP16, Q8_0, and Q4_0 KV caches with Hadamard rotation alignment, O(1) incremental r=4 pooling (97% CUDA Graph reuse), and zero-copy PCIe host-KV offloading. On Muse-Glimmer-1.5-30B-UD-IQ4_XS (39 sliding-window + 13 global NoPE layers), KVQSA bounds main KV reads to O(1) per decode step with O(T/r) index scanning, sustaining 49.85->47.71 tok/s from 8K to 1M tokens, achieving 5.18x GPU-KV decode and 1.63x prefill speedups at 1M in 24.43 GB VRAM, and up to 48.89x speedup under PCIe host-KV offloading at 512K. Across 1,058 paired questions (260 long-context: LongBench-v2, InfiniteBench En.MC, RULER-128K; 798 reasoning/coding: GPQA Diamond, MMLU, LiveCodeBench), KVQSA stays closely aligned with dense attention (99.3%-99.5% relative retention), with small bidirectional trade-offs (-3.0 pp on GPQA Diamond to +2.0 pp on LongBench-v2 Code Repo and LiveCodeBench).

**Key findings**

- **Finding**: 在 Muse-Glimmer-1.5-30B-UD-IQ4_XS（39 个滑窗层 + 13 个全局 NoPE 层）上，KVQSA 使 8K 到 1M token 的解码吞吐从 49.85 降到 47.71 tok/s，1M 上下文下 GPU-KV 解码 5.18x、prefill 1.63x 加速，用 24.43 GB 显存。
- **Inference**: 主 KV 读取被限制为每步 O(1)、索引只做 O(T/r) 扫描，加上 r=4 池化的 97% CUDA Graph 复用，才使单卡长上下文解码几乎不随长度衰减。
- **Recommendation**: 想在单张消费级或工作站 GPU 上跑 128K-1M 上下文且不改基座权重时，可用 KVQSA 按层蒸馏路由头，并注意 GPQA Diamond 一类任务存在 -3.0 pp 的双向权衡。

**Key figures**

*Framework - Generic KVQSA architecture (numbered components 1–8): (1) Frozen native backbone Q/K/V projections on global full-attention layers only; (2) Full-length main KV cache (Q4 0/Q8 0/FP16 on GPU*

![KVQSA: Lightweight Query-Selective Attention Heads for Zero-Backbone-Training Local Long-Context LLM Acceleration - framework](res/2612.38596_framework.png)

*Result - Concrete instantiation of KVQSA on Muse-Glimmer-1.5-30B: 39 SWA layers operate with bounded O(1) 2048-token sliding-window ring buffers, while the 13 global NoPE layers execute O(1) incremen*

![KVQSA: Lightweight Query-Selective Attention Heads for Zero-Backbone-Training Local Long-Context LLM Acceleration - result](res/2612.38596_result.png)

**Why this ranks #5**: 零骨干训练的局部长上下文加速：冻结 100% 基座权重、只加不到 0.2% 参数（30B 模型 +106 MiB FP16）的路由头，8xA100 上用 6 篇无标注 8K 文档 20.2 秒蒸馏完成；8K 到 1M token 解码从 49.85 降到 47.71 tok/s，1M 下 GPU-KV 解码加速 5.18x、prefill 加速 1.63x，显存 24.43 GB。

---

### 6. Linear Indexer: Understanding and Accelerating DeepSeek Sparse Attention

**arXiv**: [2612.38694](https://arxiv.org/abs/2612.38694) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, sparse-attention, deepseek, prefill-acceleration, training-free, long-context, Tencent | **Categories**: cs.AI, cs.CL, cs.LG | **Pages**: 36

**Authors**: Wangyun Gu; Fangyun Zhou; Zhen Huang; Jintao Meng; Minwen Deng

**Affiliation**: Tencent; Tongji University; Shenzhen Institutes of Advanced Technology, CAS

**Abstract**

> DeepSeek's Lightning Indexer scores every query against all visible keys, incurring quadratic prefill cost. In our DeepSeek-V4-Flash profile at 256K context, it accounts for $33.3\%$ of prefill GPU busy time. Surprisingly, we find that removing its head-wise ReLUs largely preserves retrieval. This observation yields Linear Indexer, a training-free method that folds the 64 weighted query heads exactly into one before the global scan, reducing 64 query-key dot products per key to one. The resulting linear score directly selects keys for attention; for higher retrieval recall, the original scorer can rerank an enlarged linear shortlist. Our analysis links the high recall to learned coupling between stable query-key signs and head weights, a pattern observed across domains, context lengths, checkpoints, and Indexer architectures. On V4-Flash, Linear Indexer maintains performance comparable to the original model on LongBench-v2 and RULER at context lengths up to 256K. At 256K on NVIDIA H20 GPUs, direct mode achieves a $10.4\times$ indexer speedup and a $1.39\times$ speedup in end-to-end prefill time to first token (TTFT). On DeepSeek-V3.2 at 128K, direct mode achieves a $1.73\times$ TTFT speedup while retaining comparable quality and outperforming HISA and MISA in both quality and latency.

**Key findings**

- **Finding**: 在 DeepSeek-V4-Flash 的 256K 上下文剖析中，Lightning Indexer 占 33.3% 的 prefill GPU 忙时；把 64 个加权 query head 折叠为 1 个后，H20 上 256K 索引器加速 10.4x、端到端 TTFT 加速 1.39x。
- **Inference**: 折叠后的线性分数能直接选 key 且保持 LongBench-v2/RULER 质量，说明索引器的 head-wise ReLU 对检索并非必需，高召回靠的是稳定 query-key 符号与 head 权重的耦合。
- **Recommendation**: 部署 DeepSeek Sparse Attention 模型时可先用 direct 模式（免训练）；若召回不足再切 refined 模式，用原始打分器重排放大的线性 shortlist（pilot 中 B 从 512 增到 2048 把 Top-512 召回从 77.1% 提到 98.9%）。

**Key figures**

*Framework - The Linear Indexer preserves retrieval while accelerating the global scan. (a) On a six-prompt 64K pilot, increasing B from 512 to 2048 raises Top-512 recall from 77.1% to 98.9%; at 64K on o*

![Linear Indexer: Understanding and Accelerating DeepSeek Sparse Attention - framework](res/2612.38694_framework.png)

*Result - Layer-wise comparison of the signed, absolute-value, and fully unsigned scores in the trained V4 Indexer. (a) The signed score achieves higher Top-512 recall than the absolute-value score in*

![Linear Indexer: Understanding and Accelerating DeepSeek Sparse Attention - result](res/2612.38694_result.png)

**Why this ranks #6**: 剖析 DeepSeek-V4-Flash 的 Lightning Indexer 在 256K 上下文占 33.3% prefill GPU 忙时，发现去掉 head-wise ReLU 仍保留检索能力，于是把 64 个加权 query head 精确折叠成 1 个，形成免训练的 Linear Indexer：256K 下索引器加速 10.4x、端到端 TTFT 加速 1.39x。

---

### 7. Video KV Cache Compression via Coverage-Aware Selection

**arXiv**: [2612.31482](https://arxiv.org/abs/2612.31482) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, kv-cache, video-transformers, cache-compression, submodular-selection, streaming-video, KAIST AI | **Categories**: cs.AI, cs.CV, cs.LG | **Pages**: 29

**Authors**: Kunwoong Kim; JB Kim; Suhyeok Jang; Woomin Song; Sihyun Yu; Daewon Choi; Jinwoo Shin

**Affiliation**: KAIST AI

**Abstract**

> Video transformers store the key-value (KV) vectors of past tokens in a cache to accelerate inference, but for growing inputs such as streaming video, this cache requires substantial memory and computation. Nearby video frames often show repeated content, producing similar KVs whose redundancy should be judged by their effect on the attention output. Existing methods typically rely on individual KV scores or feature similarity, which do not quantify this visual redundancy in terms of the attention output. We therefore evaluate this redundancy through substitution, deriving a pairwise substitution cost from an upper bound on the first-order attention output change when one KV replaces another. Treating this cost as a dissimilarity between KVs, we propose CASK (Coverage-Aware Selection of KVs), a new video KV cache compression method that maximizes coverage, i.e., how well the selected KVs can substitute for the evicted ones. As exactly maximizing coverage is NP-hard, CASK combines a factorized cost with an efficient greedy algorithm based on the monotone and submodular structure of the coverage. Experiments show that, compared to baselines under the same KV cache budget, CASK improves the accuracy of the strongest baseline by up to 10.8% on video understanding benchmarks, and it also improves video generation quality.

**Key findings**

- **Finding**: 在相同 KV 缓存预算下，CASK 在视频理解基准上把最强基线的准确率最高提升 10.8%，同时视频生成质量也有提升。
- **Inference**: 精确最大化覆盖是 NP-hard，但因替换代价可因子化且覆盖函数单调次模，贪心近似即可给出兼顾重复帧剔除与注意力输出保真的选择。
- **Recommendation**: 做流式视频推理的 KV 压缩时，不要只按单 KV 分数或特征相似度打分，改为按被淘汰 KV 能被选中 KV 替代得多好的覆盖目标做选择。

**Key figures**

*Framework - Video KV cache compression using CASK. The KVs (k,v) of the new frames are combined with the cache to form the candidate KVs. Using the substitution cost derived from a bound on the first-o*

![Video KV Cache Compression via Coverage-Aware Selection - framework](res/2612.31482_framework.png)

*Result - Video understanding performance: KV cache budget vs. accuracy (%) on the video understanding benchmarks. (Top) offline video benchmarks: Video-MME (VM), EgoSchema, and LVBench. (Bottom) str*

![Video KV Cache Compression via Coverage-Aware Selection - result](res/2612.31482_result.png)

**Why this ranks #7**: 针对视频帧间重复内容，用「一个 KV 替换另一个 KV 时注意力输出一阶变化上界」推导成对替换代价并视为差异度，把缓存压缩写成最大化覆盖（coverage）问题，再用单调次模的贪心算法求解；同预算下相对最强基线在视频理解基准上最高提升 10.8% 准确率，并改善视频生成质量。

---

### 8. NG-LoRA: Closed-Form Natural-Gradient Low-Rank Adaptation for Large Language Models

**arXiv**: [2612.31559](https://arxiv.org/abs/2612.31559) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, lora, natural-gradient, k-fac, closed-form-init, parameter-efficient-tuning, University of Southern California | **Categories**: cs.CL, cs.LG | **Pages**: 12

**Authors**: Yan Wen; Zhaolu Kang; Siheng Wang; Shenghao Fu; Guang Yang; Chenhao Wei; Lingyu Jiang; Zhengtao Yao

**Affiliation**: University of Southern California; Peking University; Westlake University; University of Pennsylvania; Stevens Institute of Technology

**Abstract**

> Low-rank adaptation (LoRA) and its variants have become the dominant paradigm for parameter-efficient fine-tuning (PEFT) of large language models. Existing data-aware initialization methods typically rely on a single signal--the pretrained weights, activation covariance, or gradient--when choosing the starting point for adapter optimization. We introduce NG-LoRA, which obtains the adapter factors by solving a rank-constrained natural-gradient objective in closed form and then trains them under the same budget as conventional adapters. Our method estimates Kronecker-factored curvature (K-FAC) from a single forward-backward pass over a small calibration set, computes the unconstrained natural-gradient step, and projects it onto the best rank-r approximation in the curvature-weighted norm using the Eckart-Young-Mirsky theorem. For fixed, damped layer-wise K-FAC factors, the resulting update is the exact rank-r minimizer of this quadratic surrogate; a per-layer trust-region rescaling is then applied as a stability safeguard, and the factors are injected into an unmodified LoRA module. Across 7 benchmarks and 3 model backbones, with six baselines on every backbone (eleven on Qwen2.5-7B), NG-LoRA and its DoRA variant rank first and second in average accuracy under a matched 1000-step budget, and NG-LoRA stays ahead when baselines are independently tuned or given an equal wall-clock budget that includes its one-time construction cost. After construction, it retains LoRA's training throughput and memory footprint. The gains emerge early: with 100 polish steps, NG-LoRA is within 1.1 points of its best GSM8K result across all evaluated budgets. With zero post-construction optimizer steps, the closed-form adapter is the strongest constructed initialization on Qwen2.5-7B and Llama-3.1-8B, and on Qwen2.5-7B it matches the average accuracy of a fully trained LoRA.

**Key findings**

- **Finding**: 在 7 个基准、3 个模型骨干、每骨干 6 个基线（Qwen2.5-7B 上 11 个）的匹配 1000 步预算下，NG-LoRA 与其 DoRA 变体平均准确率排第一和第二；仅 100 个 polish 步就距其最佳 GSM8K 结果 1.1 分以内。
- **Inference**: 闭式构造的适配器即使在零优化器步数下也强于其他构造式初始化，在 Qwen2.5-7B 上甚至追平完整训练的 LoRA，说明收益主要来自起点而非后续训练。
- **Recommendation**: 微调 LoRA 时若能做一次小校准集的前向-反向传播，可用 NG-LoRA 闭式初始化替代随机初始化，构造后训练吞吐与显存不变、无需改 LoRA 模块。

**Key figures**

*Framework - Overview of NG-LoRA. From one calibration forward-backward pass, NG-LoRA estimates the layer gradient and regularized K-FAC factors (1), computes the natural-gradient step (2), and obtains i*

![NG-LoRA: Closed-Form Natural-Gradient Low-Rank Adaptation for Large Language Models - framework](res/2612.31559_framework.png)

**Why this ranks #8**: 用一次校准前向-反向传播估计 K-FAC 曲率，把秩约束自然梯度目标闭式求解（Eckart-Young-Mirsky 投影到曲率加权范数下的最佳 rank-r 近似）作为 LoRA 初始化，再按普通 LoRA 同预算训练；7 个基准、3 个骨干、每骨干 6 个基线（Qwen2.5-7B 上 11 个）下平均准确率排第一。

---

### 9. MANTA: Information-Adaptive Context Compression via Matryoshka Tokens and Tolerance-Conditioned Allocation

**arXiv**: [2612.32455](https://arxiv.org/abs/2612.32455) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, context-compression, adaptive-allocation, matryoshka-tokens, long-context, inference-efficiency, Shanghai Innovation Institute | **Categories**: cs.CL | **Pages**: 20

**Authors**: Jianhan Liao; Fanhu Zeng; Yu Bao; Yikang Li

**Affiliation**: Shanghai Innovation Institute; Fudan University; Imperial College London; Harbin Institute of Technology

**Abstract**

> Context compression enables large language models to process long inputs more efficiently by encoding the original context into compact, reusable representations. However, most existing methods fix a single compression ratio at training time, while a few support several predefined ratios. Either way, every context of a given length receives the same allocation, regardless of its information content, resulting in inefficient resource utilization. To address this, we introduce information-adaptive context compression: the allocation grows for information-dense contexts and shrinks for redundant ones. We formalize this through a criterion we call the minimal sufficient allocation: the smallest allocation whose excess loss, measured against the full allocation, remains below a global tolerance. We realize this criterion in MANTA, which exposes the compression ratio as a continuous inference-time condition, built from two components: (1) Matryoshka tokens, a compact nested representation of each chunk with valid arbitrary-length prefixes; (2) a lightweight Elastic Allocator, conditioned on the tolerance, that decides how many Matryoshka tokens each chunk retains from the excess loss its content would incur. MANTA consistently outperforms existing context compression methods across different compression ratios, improving average token-F1 by 9.3% relative in domain and 5.4% out of domain over the strongest compression-matched baseline. Further analyses attribute the improvements to information-adaptive compression, where the allocator flexibly distributes Matryoshka tokens based on context content. The code is publicly available at https://github.com/SII-ljh/MANTA.

**Key findings**

- **Finding**: MANTA 在不同压缩率下均优于现有上下文压缩方法，平均 token-F1 相对最强 compression-matched 基线在域内提升 9.3%、域外提升 5.4%。
- **Inference**: 固定单一压缩比会让信息稀疏的上下文过度分配、信息密集的上下文饥饿；按 tolerance 逐块分配的收益说明压缩率应随内容而非长度决定。
- **Recommendation**: 长上下文检索或问答若需要一个可复用的压缩缓存，可让压缩器暴露 tolerance 作为推理时旋钮，而非在训练时就锁死一个压缩比。

**Key figures**

*Framework - Uniform vs. information-adaptive context compression. (a) A uniform allocation over- provisions sparse contexts and starves dense ones, dropping a queried fact; MANTA gives each what its con*

![MANTA: Information-Adaptive Context Compression via Matryoshka Tokens and Tolerance-Conditioned Allocation - framework](res/2612.32455_framework.png)

**Why this ranks #9**: 提出 information-adaptive 上下文压缩与最小充分分配准则：压缩率作为推理时可连续调节的条件，用 Matryoshka tokens 嵌套表示加轻量 Elastic Allocator 按内容逐块分配预算；跨压缩率下平均 token-F1 相对最强同压缩比基线在域内提升 9.3%、域外提升 5.4%。

---

### 10. HALO: Hybrid Attention-Linear Block Diffusion Language Models

**arXiv**: [2612.33231](https://arxiv.org/abs/2612.33231) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, block-diffusion, hybrid-attention, gated-deltanet, parallel-decoding, long-context, Tsinghua University | **Categories**: cs.CL | **Pages**: 20

**Authors**: Zeyuan Yang; Yuyan Zhou; Yuxuan Song; Hongli Yu; Wei-Ying Ma; Hao Zhou

**Affiliation**: Tsinghua University; The Hong Kong University of Science and Technology; SIA-Lab of Tsinghua AIR and ByteDance Seed

**Abstract**

> Hybrid language models combine full attention with fixed-state Gated DeltaNet (GDN) layers to reduce long-context cache memory, yet remain bottlenecked by sequential decoding. Adapting them to block diffusion enables parallel generation, but GDN is restricted to causal recurrence and suffers from state degradation across heavily masked tokens. We present HALO, a block diffusion framework tailored for hybrid attention-linear backbones. First, Decomposed Bidirectional GDN decouples surrounding context from local Delta updates to enable intra-block bidirectionality while preserving pretrained representations. Second, Associative Draft Memory (ADM) maintains previous-step predictions in a separate stream to provide dense context without perturbing masked states. At inference, HALO generates initial block drafts alongside prefix-cache updates and uses selective parallel decoding for stable long-horizon generation. Fine-tuned from Qwen3.5-9B via lightweight SFT alone, HALO-9B surpasses its data-matched autoregressive baseline and the 100B LLaDA-2.1-flash across reasoning, science, and coding benchmarks. It thus achieves lossless parallel acceleration while retaining a compact long-context cache.

**Key findings**

- **Finding**: 从 Qwen3.5-9B 出发仅做轻量 SFT，HALO-9B 在推理、科学与编程基准上同时超过数据匹配的自回归基线和 100B LLaDA-2.1-flash。
- **Inference**: 混合注意力-线性骨干原本受制于顺序解码，块扩散并行化后还能保住紧凑长上下文缓存，说明这一架构可以同时拿到并行加速与缓存优势。
- **Recommendation**: 若要把 GDN 等线性注意力混合模型改造成并行解码，可复用 Decomposed Bidirectional GDN 与 ADM 的分解方式，避免直接对掩码位置递归造成的状态退化。

**Key figures**

*Framework - Architecture of HALO. (a) Aligned masked and draft views, given the clean prefix, pass through GDN and joint-softmax attention layers to update the masked block. (b) Each GDN layer integrates*

![HALO: Hybrid Attention-Linear Block Diffusion Language Models - framework](res/2612.33231_framework.png)

**Why this ranks #10**: 把混合 attention-linear（Gated DeltaNet）骨干改造成块扩散：Decomposed Bidirectional GDN 在保持预训练表征的前提下实现块内双向，Associative Draft Memory 单独保存上一步预测以提供稠密上下文；只用轻量 SFT 从 Qwen3.5-9B 微调出的 HALO-9B 超过数据匹配的自回归基线与 100B 的 LLaDA-2.1-flash。

---

### 11. Perceiving Before Cognizing: Agentic Visual Enhancement for Robust Document Parsing

**arXiv**: [2612.34107](https://arxiv.org/abs/2612.34107) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, document-parsing, agentic-enhancement, robustness, on-policy-distillation, tool-use, Meituan | **Categories**: cs.AI, cs.CV | **Pages**: 22

**Authors**: Boming Chen; Yuanqi Shao; Zining Wang; Da Zhang; Zhentao Guo; Haijie Yuan; Yiming Zhang; Xiao-Hui Li; Fei Yin; Jianqiang Liu; Kai Zhou; Xiaoming Wei

**Affiliation**: Meituan; State Key Laboratory of Multimodal Artificial Intelligence Systems, Institute of Automation, Chinese Academy of Sciences

**Abstract**

> Modern document parsing models perform well on clean images but remain vulnerable to real-world visual degradations, motivating input enhancement to improve robustness across parsers. Yet document-dependent enhancement effects and potentially erroneous tool choices call for adaptive policies that can reassess intermediate results and explore alternative paths. We propose Perceiving Before Cognizing, which defines visual enhancement before parsing as an independently learnable interactive decision-making task, using parsing utility to guide optimization and improve the accessibility of task-relevant visual evidence. We introduce the AgenticDoc framework to support the reuse of this enhancement capability across parsers. To support policy learning for this task, we introduce Action-to-Token On-Policy Distillation (A2T-OPD), which bridges the gap between action-level teacher supervision and token-level generative policy learning. AgenticDoc improves all 13 evaluated parsers on Wild-OmniDocBench by 7.15 on average, including an average gain of 7.44 across nine parsers not used for training feedback. Overall performance on OmniDocBench v1.6 documents is preserved, with an average score change of +0.41. On PureDocBench, average gains across ten parsers reach 2.48 across the three scenarios.

**Key findings**

- **Finding**: AgenticDoc 在 Wild-OmniDocBench 上把全部 13 个评估解析器平均提升 7.15 分，其中未用于训练反馈的 9 个解析器平均提升 7.44 分；OmniDocBench v1.6 平均变化 +0.41。
- **Inference**: 视觉增强作为解析前的独立 agent 策略可跨解析器复用，且增强只在退化图像上有收益，因此干净基准不会被明显拖累。
- **Recommendation**: 部署文档解析流水线时可在解析器前加一层可学习的增强 agent（含重评估中间结果与换工具），对退化图像收益最大；PureDocBench 上十个解析器平均 +2.48 可作为参考。

**Key figures**

*Framework - AgenticDoc improves diverse document parsers on Wild-OmniDocBench while preserv- ing performance on OmniDocBench v1.6. Seven parsers surpass the best unenhanced baseline (red dashed line) wh*

![Perceiving Before Cognizing: Agentic Visual Enhancement for Robust Document Parsing - framework](res/2612.34107_framework.png)

*Result - Overview of AgenticDoc framework. AgenticDoc decouples adaptive visual enhancement (Perceiving) from document parsing (Cognizing). Guided by image and action history, the agent ei- ther appl*

![Perceiving Before Cognizing: Agentic Visual Enhancement for Robust Document Parsing - result](res/2612.34107_result.png)

**Why this ranks #11**: 把解析前的视觉增强定义成可独立学习的交互决策任务（Perceiving Before Cognizing），用 A2T-OPD 把动作级教师监督接到 token 级策略学习上；在 13 个待评解析器上 Wild-OmniDocBench 平均提升 7.15，其中不含训练反馈的 9 个解析器平均 +7.44，OmniDocBench v1.6 保持 +0.41。

---

### 12. DroidForge: An Agentic Framework to Generate GUI Interaction Trajectories for Task Automation

**arXiv**: [2612.34342](https://arxiv.org/abs/2612.34342) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, gui-agent, trajectory-generation, android, data-synthesis, agentic-pipeline, Qualcomm AI Research | **Categories**: cs.CV | **Pages**: 41

**Authors**: Ngoc-Khai Hoang; Ngoc-Quan Pham; Pham Khanh Chi; Thi Vu; Manh Luong; Hung Bui; Dinh Phung; Fatih Porikli; Dat Quoc Nguyen

**Affiliation**: Qualcomm AI Research

**Abstract**

> GUI agents powered by vision-language models offer a promising approach to automating tasks through graphical interfaces. Training these agents requires interaction trajectories, collected through either distillation or discovery. Yet before any trajectory can be generated, a task must be authored to define its objective. We introduce DroidForge, a source-code-informed agentic pipeline that automatically generates executable GUI tasks with valid initial states, golden states, and programmatic completion checks. DroidForge refines each task through iterative validation and repair, without relying on existing task templates or search. Using its own cloud-based agentic system, DroidForge then executes the generated tasks and collects successful interaction trajectories, producing DroidCorpus, which contains over 2,400 tasks across 116 open-source Android applications. Training on DroidCorpus improves all evaluated small Qwen3-VL and Qwen3.5 backbones, achieving state-of-the-art performance on AndroidWorld (87.1%) and reaching 44.8% success on MobileWorld under GUI-only evaluation.

**Key findings**

- **Finding**: DroidCorpus 含 116 个开源 Android 应用的 2,400 多个任务，训练后所有评估的小号 Qwen3-VL 与 Qwen3.5 骨干均提升，AndroidWorld 达 87.1%、MobileWorld 在 GUI-only 评估下达 44.8%。
- **Inference**: 任务从源码与文档生成而非模板或检索，能自动获得可验证的初始态与完成检查，这是轨迹可训练且覆盖多应用的关键。
- **Recommendation**: 需要扩充 GUI agent 训练轨迹时，可优先用源码感知的 agent 流程造任务加程序化校验，再把有效轨迹并入训练，而不依赖人工写任务模板。

**Key figures**

*Framework - Overview of our DroidForge pipeline. (A) Task Template Generation analyzes an Android app’s source code and available documentation to produce application knowledge and a feature tree. These*

![DroidForge: An Agentic Framework to Generate GUI Interaction Trajectories for Task Automation - framework](res/2612.34342_framework.png)

**Why this ranks #12**: 从 Android 应用源码出发自动生成可执行 GUI 任务（含合法初始态、golden 状态与程序化完成检查）并迭代修复，再执行采轨迹，得到覆盖 116 个开源 Android 应用、2,400 多个任务的 DroidCorpus；用它训练小 Qwen3-VL 与 Qwen3.5 骨干后 AndroidWorld 达 87.1%，MobileWorld GUI-only 达 44.8%。

---

### 13. Safety and KV Compression Do Not Couple: Harmfulness-Refusal-Guided Token Deletion against Jailbreaks

**arXiv**: [2612.37759](https://arxiv.org/abs/2612.37759) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, jailbreak-defense, kv-cache, token-deletion, safety-alignment, training-free, Guangzhou Yunshan Research Institute of | **Categories**: cs.AI, cs.CR | **Pages**: 43

**Authors**: Xue Piao; Xuying Li; Huizhen Shu; Wenjie Sun

**Affiliation**: Guangzhou Yunshan Research Institute of Artificial Intelligence Security; ModelOne AI

**Abstract**

> KV-cache compression has recently been repurposed as a training-free, input-level jailbreak defense, on the assumption that attention-importance rankings (RobustKV) and key-space geometry (AnchorKV) can contribute to a safety decision. We show that safety and KV compression do not couple on the models we test. We find that (i) attention-based token importance is uncorrelated with harmfulness and with refusal, so eviction ordered by it cannot localize the harmful request, and (ii) no direction we find in the key projection causally mediates refusal, since keys route attention but do not determine the content that is refused. We identify a Harmfulness-then-Refusal Trajectory, in which the harmfulness signal peaks at the request and the refusal signal immediately after it; the model identifies the request as harmful before it constructs a refusal. We therefore propose HaRD (Harmfulness-Refusal-guided token Deletion), a defense against three major families of jailbreak attack, semantic manipulation, automated adversarial search and context accumulation, which deletes tokens before prefill and leaves the model and its inference unchanged. HaRD reads harmfulness and refusal directions to detect the jailbreak and locate the harmful query, then deletes the jailbreak prompt around it, exposing the query and leaving the model's own alignment to refuse. We evaluate HaRD on three models across seven jailbreak attacks. On Llama-3.1-8B-Instruct, relative to the undefended model, our method cuts the aggregate harm rate from 69% to 10% and raises explicit refusal from 30% to 86%. HaRD achieves this at minimal utility cost, without increased over-refusal or latency, and substantially reduces both memory and KV cache size on attack prompts. Our code is available at https://github.com/1752124/Harmfulness-Refusal-Guided-Token-Deletion.

**Key findings**

- **Finding**: 在 3 个模型、7 种 jailbreak 攻击上评估，Llama-3.1-8B-Instruct 上 HaRD 将综合 harm rate 从 69% 降至 10%、显式拒绝率从 30% 升至 86%，且没有增加过度拒绝或延迟。
- **Inference**: 模型先判定请求有害、随后才构造拒绝（Harmfulness-then-Refusal Trajectory），因此只要保留有害 query 并删掉包裹它的越狱提示，模型自身对齐就足以拒绝。
- **Recommendation**: 做输入级越狱防御时不要假设 KV 重要性排序能定位有害内容；可按 harmfulness 到 refusal 双方向在 prefill 前做 token 删除，同时还能减小攻击 prompt 的显存与 KV 缓存。

**Key figures**

*Framework - Attack success rate under FullKV, RobustKV at a 20% eviction rate, and FastKV and AnchorKV at a 25% retention rate, across eight attacks. Each context-accumulation attack is shown at the sho*

![Safety and KV Compression Do Not Couple: Harmfulness-Refusal-Guided Token Deletion against Jailbreaks - framework](res/2612.37759_framework.png)

*Result - Eviction on AutoDAN. The remaining attacks are in Appendix F. The colour of the bars and dots gives the token category. The yellow span marks the tokens each method aims to evict, the harmfu*

![Safety and KV Compression Do Not Couple: Harmfulness-Refusal-Guided Token Deletion against Jailbreaks - result](res/2612.37759_result.png)

**Why this ranks #13**: 先证伪安全与 KV 压缩耦合：attention 重要性排序与 harmfulness/refusal 不相关，key 投影里也找不到因果中介 refusal 的方向；随后提出 HaRD，在 prefill 前读出 harmfulness 与 refusal 方向并删除 jailbreak prompt，在 Llama-3.1-8B-Instruct 上把综合 harm rate 从 69% 降到 10%、显式拒绝率从 30% 提到 86%。

---

### 14. LLaVA-OneVision-2.5: Towards Codec-Native Full-Frame-Rate Streaming Intelligence

**arXiv**: [2612.38897](https://arxiv.org/abs/2612.38897) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, streaming-video, codec-tokenization, multimodal-architecture, video-understanding, full-duplex, Glint Lab | **Categories**: cs.AI, cs.CV | **Pages**: 21

**Authors**: Yin Xie; Yunyao Yan; Weisong Liu; Feilong Tang; Zijun Li; Kaicheng Yang; Yize Liu; Weiyang Jin; Xinjie Zhang; Xiaoyi Zhang; Xiangru Chen; Yifei Shen

**Affiliation**: Glint Lab; MVP Lab

**Abstract**

> High-frame-rate visual perception is important for computer-use agents and embodied AI. For example, GPT-6.3 Astra can perceive motion directly from video and revisit key moments at a higher frame rate. This requires efficient encoding of dense visual inputs and continuous perception during response generation. To this end, we present LLaVA-OneVision-2.5 (OV2.5), a family of 4B and 9B multimodal models that unify offline and streaming video understanding with shared weights and support full-frame-rate streaming at up to 30 fps through codec-based tokenization. Specifically, Adaptive Peak-Canvas (APC) uses coding costs from the video bitstream to select the most active block at each spatial location across frames, ensuring full spatial coverage within a fixed visual token budget. During streaming inference, fork-and-commit duplex inference architecture allows the parent stream to continuously process incoming frames while a forked decoder generates a response, which is then committed to the parent stream's memory. With codec-based tokenization, OV2.5-9B outperforms Qwen3.5-9B with uniform frame sampling on 22 of 23 offline video benchmarks. On 10 benchmarks, it matches or exceeds Qwen3.5-9B's best score with a 2.3--24.1$\times$ reduction in visual token count. For streaming video understanding, OV2.5-9B achieves an overall score of 72.0 on OVO-Bench, outperforming MOSS-VL-11B (70.2). On RefSpatial-Bench, a spatial referring benchmark for robotics, OV2.5-9B surpasses Qwen3.5-9B by 21.4 points (61.4 vs. 40.0). At an input rate of 1 fps, fork-and-commit reduces peak frame delay during 2,048-token responses from 25.2s to 187ms. We release our code, data, and model weights to facilitate future research.

**Key findings**

- **Finding**: OV2.5-9B 在 23 个离线视频基准中的 22 个超过 Qwen3.5-9B，并在 10 个基准上以 2.3-24.1 倍的视觉 token 缩减达到或超过其最佳分数；流式方面 OVO-Bench 总分 72.0，高于 MOSS-VL-11B 的 70.2。
- **Inference**: 码流编码代价能有效指示帧内运动与信息量，因此在固定视觉 token 预算下做自适应分配，比均匀抽帧在质量-成本前沿上更优。
- **Recommendation**: 做实时视频 agent 时可参考 fork-and-commit 双工解码：1 fps 输入下 2,048-token 响应的峰值帧延迟从 25.2s 降到 187ms；机器人空间指代可参考 RefSpatial-Bench 高出 21.4 分（61.4 对 40.0）。

**Key figures**

*Framework - Codec input reaches higher accuracy with far fewer visual tokens. Score vs. mean visual tokens per video input (log scale) for OV2.5-9B (codec) and Qwen3.5-9B (uniform frames) on ten benchma*

![LLaVA-OneVision-2.5: Towards Codec-Native Full-Frame-Rate Streaming Intelligence - framework](res/2612.38897_framework.png)

*Result - Overview of Adaptive Peak-Canvas (APC). (1) Adaptive temporal allocation. APC allocates P-windows according to the motion demand estimated from codec bit costs. In the example, three I-ancho*

![LLaVA-OneVision-2.5: Towards Codec-Native Full-Frame-Rate Streaming Intelligence - result](res/2612.38897_result.png)

**Why this ranks #14**: 4B/9B 的同权重多模态模型族，用基于视频码流编码代价的 Adaptive Peak-Canvas 做 codec-native tokenization，配合 fork-and-commit 并行解码支持最高 30 fps 的流式视频理解；OV2.5-9B 在 22/23 个离线视频基准上超过均匀采样的 Qwen3.5-9B，10 个基准上视觉 token 数减少 2.3-24.1 倍。

---

### 15. Marlin: Recurrent KV Memory for Looped Language Models

**arXiv**: [2612.39723](https://arxiv.org/abs/2612.39723) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, looped-transformer, kv-memory, recurrent-memory, multi-hop-reasoning, parameter-free, Simeron Technologies | **Categories**: cs.CL, cs.LG | **Pages**: 17

**Authors**: Konstantinos Sarantinos; Gregory Sarantinos

**Affiliation**: Simeron Technologies

**Abstract**

> Pretrained looped language models reuse shared Transformer blocks per token, but achieve 0.0% accuracy on unseen zero-leakage two-hop queries without chain-of-thought (CoT). This failure stems from two bottlenecks. Hidden states exiting a loop lie off the input embedding manifold, and in-place updates lack key-value (KV) memory slots separating intermediate state from the prompt. We introduce Marlin, a parameter-free recurrent KV memory mechanism for looped decoding. Phase 1 projects hidden states onto the input embedding manifold via differentiable soft decoding. Phase 2 writes them into virtual prefix KV slots after the start token so subsequent loops resolve the second hop without CoT. Ablations confirm both components are necessary for post-hoc adaptation. Raw hidden states in identical prefix slots yield zero accuracy, and retrofitting in-place DiscoLoop during brief fine-tuning reaches only 1.7 to 3.7%. Across four open-weight looped models, brief Marlin fine-tuning raises unseen accuracy to 95.5 to 99.6% with 96 to 100% causal swap flips, and single-slot Marlin reaches 85.2% on Ouro without bridge supervision. Overwriting one fixed register on Markovian chains maintains 100% zero-shot accuracy up to 100 hops after short-chain training. On unseen Wikipedia relations, Marlin raises conditioned composability to 83.0%, increases $e_1$-masked real-entity swap sensitivity, and lowers WikiText-2 perplexity. On short prompts on an H100 GPU, four-slot decoding runs 6.3 to 7.0x faster than fixed 24-token CoT. We also document limits on GSM8K, CRUXEval, low-data Greek, sparse SOCRATES coverage, and unmasked Wikipedia swaps. Once equipped with manifold-aligned recurrent KV memory, pretrained looped Transformers execute multi-hop reasoning without explicit CoT.

**Key findings**

- **Finding**: 原生 looped 模型在严格零泄漏的两跳查询（n=243）上准确率为 0.0%，加上 Marlin 后四个开源 looped 模型达 95.5%-99.6%，因果交换翻转率 96%-100%；原地 DiscoLoop 改造只到 1.7%-3.7%。
- **Inference**: 两个组件缺一不可（原样隐状态写入同样前缀槽得 0 分），说明瓶颈分别在读回嵌入空间与缺少可写中间状态的槽位，而非循环深度不足。
- **Recommendation**: 想让 looped 或参数共享模型不写 CoT 就做多跳推理，可在短微调时加入流形对齐的递归 KV 记忆；短 prompt 下 H100 上四槽解码比固定 24-token CoT 快 6.3-7.0 倍。

**Key figures**

*Framework - Mechanism comparison. (a) Native recurrence leaves hT off Ein while e1 occupies the prefix KV cache (0.0% unseen two-hop accuracy). (b) In-place DiscoLoop adds a gated residual projection at*

![Marlin: Recurrent KV Memory for Looped Language Models - framework](res/2612.39723_framework.png)

*Result - Cross-architecture results across ByteDance, UMD, and NVIDIA looped models. (a) Strict zero-leakage two-hop accuracy (n = 243), contrasting Native and DiscoLoop against Marlin bars (overall)*

![Marlin: Recurrent KV Memory for Looped Language Models - result](res/2612.39723_result.png)

**Why this ranks #15**: 指出 looped 语言模型未见两跳查询无 CoT 时准确率为 0.0% 的两个瓶颈（隐状态偏离输入嵌入流形、原地更新缺少 KV 记忆槽），提出免参数 Marlin：Phase 1 把隐状态软解码回嵌入流形，Phase 2 写入起始 token 之后的虚拟前缀 KV 槽；四个开源 looped 模型短微调后未见两跳准确率达 95.5%-99.6%、因果交换翻转率 96%-100%。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- llm_mllm axis final count: 15
- Wild-cards in this axis: 0
- Figure assets: 2026-12-24/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-24_llm_mllm_entry.md`.
