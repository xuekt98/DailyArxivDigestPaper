# Mine Arxiv Daily Digest - 2026-12-23 (LLM 与多模态模型 Axis, 20 papers)

**Generated**: 2026-12-23 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-22 (announced 2026-12-23 01:00 UTC)

**Batch window**: 2026-12-12T19:00:00Z .. 2026-12-22T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: llm_mllm (20 papers, base 22, cap 35)

**Directions**: llm_mllm (20)

**Selection**: 20 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 语言模型与多模态模型的设计、推理、agent、效率、上下文与安全，含视频理解、GUI agent 与文档理解

**Wild-card**: 0 篇 —— llm_mllm 1101 篇够格候选、rel≥8 共 20 篇，本轴 20 个席位正好由全部 rel≥8 论文按顺序占满，候选池并不短缺，没有启用任何补位名额。

本轴 20 篇 vs 基准 22，缺 2 个名额：llm_mllm 够格候选 1101 篇、rel≥8 共 20 篇、rel≥9 共 1 篇，1 篇 rel9 与 19 篇 rel8 全部入选，即 rel≥8 供给已被吃满。全方向没有 rel≥9 落选，未撞到 axis 上限 35；缺的 2 个名额让给其他轴，由 rl 与 world_embodied 的超额吸收。

---

## LLM 与多模态模型（架构 / 推理 / agent / 效率 / 视频 / GUI） · `llm_mllm` (20 papers)

20 篇（基准 22，缺 2 个名额），含 1 篇 rel9，rel≥8 供给 20 篇全部入选。Delta-Softmax 让全注意力可按键擦除，262K 状态缩 12 倍、LongBench v2 54.87%；Cell Cache 把压缩记忆拆成可寻址单元，四次连续纠正准确率 7.0%→95.3%；SurroKV 用代理上下文构建非前缀缓存，RULER/LongBench 提升 2.1%–12.7%；DemandKV 用按需分页 KV 缓存，4×H200 吞吐为 SGLang-HiCache 的 1.23–3.39×；GroupIndex 做跨 query 索引，1M 上下文加速 15.7×。投机解码两篇：MoE 专家激活足迹把成本模型 R² 0.78→0.92；JIT 投机解码在 0.6B–70B 七个模型加速 2.0–2.7×。训练与量化：NexTron 达 54.9% MFU、224 卡 97.5% 线性吞吐；SinkRound 改学静态舍入偏移。GUI 与多模态：Decoupled Grounding 把屏幕历史导致的点击准确率从 0–16% 抬到 90–97%；IntentLoc 以意图级检测超坐标预测 10.6 点。

### 1. Delta-Softmax Attention: Unbounded Recall with Key-Selective Erasure and Constant-Memory Scaling

**arXiv**: [2612.20844](https://arxiv.org/abs/2612.20844) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, kv-cache-erasure, long-context, self-distillation, constant-memory, attention-kernel, Hong Kong Metropolitan University | **Categories**: cs.AI, cs.LG | **Pages**: 26

**Authors**: Ping Guo; Tiantian Zhang; Rui Zhang; Xiaotian Song; Xi Lin; Mingxuan Yuan

**Affiliation**: Hong Kong Metropolitan University; City University of Hong Kong; Sichuan University; Xi'an Jiaotong University; Hong Kong Research Center, Huawei Technologies Ltd.

**Abstract**

> Long-context reasoning must keep persistent facts accessible while discarding overwritten states and closed drafts. Yet append-only attention grows memory linearly, fixed-size recurrences hit a strict rank ceiling, and decaying attention weakens persistent facts. We present \textbf{Delta-Softmax Attention}, making full attention key-selectively erasable. A thresholded cosine kernel gives exponential interference-free capacity with exact zero decay on co-aged facts. Page-aligned erasure and Survival-Time RoPE convert training decay into physical page removal, unlocking $0.0\text{ B/tok}$ $3{:}1$ hybrids and doubling the test-time scaling log-slope. Delta-Softmax solves super-rank overwriting and lowers pretraining perplexity at reduced KV memory. For frozen models, Zero-LoRA self-distillation and Reinforcement Learning for Selective Erasure (RLSE) adapt Qwen3.5-9B with $0.38\%$ parameters, beating full memory on EvalScope and LongBench v2 ($54.87\%$ vs.\ $53.28\%$ in a fixed $2048\text{ MB}$ pool) while shrinking $262\text{K}$ state by $12.0\times$ at $0.0\text{ B/tok}$.

**Key findings**

- **Finding**: 论文报告在固定 2048 MB 池内，零 LoRA 自蒸馏加 RLSE 只用 0.38% 参数适配 Qwen3.5-9B，LongBench v2 得 54.87%，高于全记忆的 53.28%。
- **Inference**: 阈值化余弦核与页对齐擦除把遗忘变成物理页移除，所以常量内存不必靠衰减精度来换，长上下文推理能同时压 KV 显存并抬高测试时扩展斜率。
- **Recommendation**: 若服务端 KV 显存吃紧且推理中存在大量被覆盖的草稿状态，可先在 Qwen3.5-9B 级别复现 0.0 B/tok 的 3:1 混合配置，再评估对既有长上下文评测的净增益。

**Key figures**

*Framework - Delta-Softmax shifts full attention from append-only to erasable. (a) Unlike append-only caching and scalar forgetting,*

![Delta-Softmax Attention: Unbounded Recall with Key-Selective Erasure and Constant-Memory Scaling - framework](res/2612.20844_framework.png)

*Result - Delta-Softmax Attention and thresholded cosine kernel. (a) Learned token and page projections inject causal log-survival*

![Delta-Softmax Attention: Unbounded Recall with Key-Selective Erasure and Constant-Memory Scaling - result](res/2612.20844_result.png)

**Why this ranks #1**: 把全注意力从只追加改成按 key 选择性擦除：阈值化余弦核配页对齐擦除后解锁 0.0 B/tok 的 3:1 混合，262K 状态压缩 12.0×；Qwen3.5-9B 仅用 0.38% 参数做零 LoRA 自蒸馏，在 2048 MB 固定池内 LongBench v2 达 54.87%（全记忆 53.28%）。

---

### 2. Look Where, Not Again: What Test-Time Zoom Buys Multimodal Models and Zoom Agents

**arXiv**: [2612.32742](https://arxiv.org/abs/2612.32742) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, test-time-zoom, multimodal-llm, visual-grounding, zoom-agent, stopping-policy, Independent Researcher | **Categories**: cs.AI, cs.CV | **Pages**: 16

**Authors**: Aizan Zafar; Rizwan Qureshi; Amgad Muneer; Sadam Al-Azani; Jia Wu

**Affiliation**: Independent Researcher; Massachusetts General Hospital; The University of Texas MD Anderson Cancer Center; King Fahd University of Petroleum and Minerals

**Abstract**

> Test-time zoom is widely used to recover small visual details, yet its benefit conflates looking again, increasing resolution, selecting a region, and, within tool-using agents, deciding when to stop. We disentangle these mechanisms using token-matched second-look, random-crop, gold-region, same-region/no-added-detail, and selector controls across four multimodal language models (MLLMs) and up to five benchmarks. For base MLLMs, where to look matters more than additional pixels: on V$^*$, presenting the correct region without added detail recovers 86--98% of the gold-crop gain across all four models. Higher-resolution evidence primarily helps when the full image is heavily downscaled, as in HR-Bench; simply showing the original image again yields no consistent benefit. We then probe three released zoom agents by randomizing tool-return content within their official inference loops and measuring the next-step decision to answer or continue searching. Unmodified rather than randomized returns increase Mini-o3's probability of answering next by 22--58 percentage points across five benchmarks, versus 3--5 for Pixel Reasoner and no detectable change for DeepEyes. On V$^*$, random returns reduce Mini-o3's official accuracy by 35 points, largely through non-completion rather than lower forced-answer accuracy. These results distinguish region selection from added detail in base MLLMs and evidence-gated stopping from evidence-blind search in zoom agents. We give an exact accounting of stopping and answer correctness and recommend reporting both.

**Key findings**

- **Finding**: 在 V* 上，四个 MLLM 仅展示正确区域而不增加细节，即可恢复 gold-crop 增益的 86–98%；把 Mini-o3 的工具返回随机化后，其官方准确率下降 35 个点。
- **Inference**: 基础 MLLM 的 zoom 收益主要来自“看哪里”而非“更清晰”，而 zoom agent 的脆弱点在停止决策——证据盲目的继续搜索直接拉低完成率而非仅拉低强制作答准确率。
- **Recommendation**: 评估 zoom agent 时应同时报告停止行为与答对率，并把区域选择质量与分辨率增益分开消融，避免把重复看图误算成有效增益。

**Key figures**

*Framework - Disentangling test-time zoom. (a) Base-model controls on a V∗example. The first image is always the full view; the second is the same image (R), gold region (G), size-matched random region (*

![Look Where, Not Again: What Test-Time Zoom Buys Multimodal Models and Zoom Agents - framework](res/2612.32742_framework.png)

*Result - Where vs. how sharp, at matched tokens, 95% image-clustered CIs. (a) Gold region: the full effect G−RndG, the same region without added detail Glo−RndGlo, and the added detail G−Glo, with th*

![Look Where, Not Again: What Test-Time Zoom Buys Multimodal Models and Zoom Agents - result](res/2612.32742_result.png)

**Why this ranks #2**: 用 token 数匹配的多组对照把 test-time zoom 拆成“再看一次、提分辨率、选区、何时停”四种机制：四个 MLLM 在 V* 上仅给出正确区域而不加细节即可恢复 86–98% 的 gold-crop 增益，并量化三个 zoom agent 的停止决策（Mini-o3 下一步作答概率抬升 22–58 个百分点）。

---

### 3. Fixing the Errors That Flip Answers: Output-Weighted Low-Rank Correction for Quantized Vision-Language Models

**arXiv**: [2612.20204](https://arxiv.org/abs/2612.20204) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, quantization, low-rank-correction, vision-language, post-training, output-sensitivity, Seoul National University | **Categories**: cs.CV | **Pages**: 35

**Authors**: Jihyung Ko; Sanghyun Jo; Kyungsu Kim

**Affiliation**: Seoul National University

**Abstract**

> A small low-rank correction added to a low-bit vision-language model (VLM) can repair only part of its quantization error. We ask which error directions such a limited correction budget should repair to preserve the answers of the full-precision (FP16) teacher. Starting from the observation that flips concentrate where the teacher's answer margin is small, so that small output changes decide them, we weight the low-rank reconstruction of the quantization residual by input-activation statistics and by the second moment of an output gradient that measures how strongly each output direction moves the answer; we call this output-weighted quantization error reconstruction OQER. With the same correction storage (rank 64, +0.4 bits/weight) on a 3-bit LLaVA-1.5-7B, it removes 57.5% (POPE) and 33.1% (MME) of the teacher disagreements, against 34.3% and 16.6% for activation-weighted reconstruction, and at rank 32, half the extra storage, it still exceeds activation-weighted rank 64. The gain holds on top of the MBQ and QIG quantizers, on LLaVA-1.5-13B and Qwen2.5-VL-7B. In the tested settings, retaining the structure and alignment of the output weighting improves fidelity, and several output gradients are effective. Code will be released upon publication.

**Key findings**

- **Finding**: 在 3-bit LLaVA-1.5-7B 上以 rank 64、+0.4 bits/weight 的同等修正存储，OQER 消除 57.5%（POPE）与 33.1%（MME）的与 FP16 教师分歧，高于激活加权重建的 34.3% 与 16.6%。
- **Inference**: 答案翻转集中在教师 margin 很小的样本，把修正预算投向最影响输出方向的误差方向，比均匀或仅按激活加权的重建更有效。
- **Recommendation**: 低比特 VLM 部署前可把 OQER 当作免训练补丁层：先测 3-bit 的答案翻转率，再用 rank 32–64 的修正预算权衡额外存储。

**Key figures**

*Framework - Overview. Representative items with the answer margin log p(yes) −log p(no) under FP16, 3-bit, the activation-weighted correction and OQER: a low-margin item flips at 3 bits and only OQER re*

![Fixing the Errors That Flip Answers: Output-Weighted Low-Rank Correction for Quantized Vision-Language Models - framework](res/2612.20204_framework.png)

*Result - Flips are sign changes of a shrunk, noisy margin (LLaVA-1.5-7B, 3-bit, POPE-adversarial). (a) Quantized vs. FP16 margin; flips (red) concentrate where |zT | is small relative to σ. (b) Flip*

![Fixing the Errors That Flip Answers: Output-Weighted Low-Rank Correction for Quantized Vision-Language Models - result](res/2612.20204_result.png)

**Why this ranks #3**: 用输入激活统计与输出梯度二阶矩加权低秩残差重建，把有限修正预算投向“会翻转答案”的误差方向；3-bit LLaVA-1.5-7B 上 rank 64（+0.4 bits/weight）消除 57.5% POPE 与 33.1% MME 的教师分歧，激活加权重建仅 34.3%/16.6%。

---

### 4. NexTron: Next-Generation Training Engine for Frontier Models

**arXiv**: [2612.20313](https://arxiv.org/abs/2612.20313) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, training-engine, ram-centric, moe-pretraining, mfu, gpu-agnostic, Physion Labs | **Categories**: cs.CL, cs.DC | **Pages**: 20

**Authors**: Zhengqing Yuan; Jiahao Li; Qin Zhang

**Affiliation**: Physion Labs

**Abstract**

> The cost of advancing frontier intelligence depends as much on software as on hardware. We present NexTron, Physion Labs' GPU-agnostic training engine, which introduces a new paradigm for model training by breaking the traditional dependence of model scale and training efficiency on GPU memory capacity through a RAM-centric architecture: persistent model states reside in host RAM, while GPU high-bandwidth memory (HBM) holds only the working set of computation. This separation enables larger batches, less recomputation, and longer contexts, while the runtime overlaps data movement and state updates with GPU execution. Across 14 open dense and Mixture-of-Experts (MoE) models spanning 4B to 2.8T parameters on 8 to 224 NVIDIA H100 GPUs, NexTron achieves up to 54.9% Model FLOPs Utilization (MFU) in BF16, scales MoE pre-training to 224 GPUs at 97.5% of linear throughput, and enables full-parameter training of the 2.8T-parameter Kimi-K3.1-Pro at a million-token context length. On the same models, NexTron achieves 1.13--6.6$\times$ the per-GPU throughput of NVIDIA's fastest published Megatron Bridge runs, including one using FP8 matrix multiplications, and 3.35--21.4$\times$ that of Megatron Core and DeepSpeed ZeRO-3. On eight AMD Instinct MI325X GPUs, the same engine achieves 45.6% MFU, up to 4.44$\times$ the throughput of ROCm + Megatron, and 1.22--1.67$\times$ its own throughput on eight NVIDIA H200 GPUs. In online reinforcement learning, NexTron achieves 1.3--3.3$\times$ the GRPO iteration throughput of veRL and Miles on Qwen3.8-27B using the same 16 GPUs, with GRPO and vLLM rollouts demonstrated across eight models on up to 96 GPUs. Within the same hardware budget, NexTron enables the training of far larger models while extracting substantially more computational performance from existing GPUs.

**Key findings**

- **Finding**: NexTron 在 14 个 4B 到 2.8T 的稠密与 MoE 模型上达到最高 54.9% MFU，可在百万 token 上下文下全参数训练 2.8T 的 Kimi-K3.1-Pro，并在 8 张 MI325X 上录得 45.6% MFU。
- **Inference**: 把持久状态从 HBM 迁到主机 RAM 并用运行时重叠数据搬运与状态更新，可让可训练规模与 GPU 显存容量解耦，同一硬件预算就能装下更大模型或更大批次。
- **Recommendation**: 长上下文或超大模型训练受显存限制时，可参考 RAM 驻留加工作集分层的设计评估自建引擎，并优先在 MoE 预训练与在线 RL 场景核对端到端吞吐。

**Key figures**

*Result - a presents NexTron’s training performance across 14 open models (Physion Labs, 2026a), and Table 1 in Section B lists each run with its training data and sample lengths. All five dense models,*

![NexTron: Next-Generation Training Engine for Frontier Models - result](res/2612.20313_result.png)

**Why this ranks #4**: 提出 RAM-centric 训练引擎：常驻模型状态放主机 RAM、HBM 只放计算工作集；在 14 个 4B–2.8T 稠密与 MoE 模型、8–224 张 H100 上 BF16 最高 54.9% MFU，MoE 预训练扩到 224 卡仍保持 97.5% 线性吞吐。

---

### 5. Cell Cache (C$^2$): Unlocking Updates in Compressed Memory

**arXiv**: [2612.20420](https://arxiv.org/abs/2612.20420) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, kv-cache, compressed-memory, memory-update, training-free, streaming-video, Shanghai Jiao Tong University | **Categories**: cs.LG | **Pages**: 19

**Authors**: Shouyi Liu; Yihong Dong; Xiaokang Yang; Yuntian Chen

**Affiliation**: Shanghai Jiao Tong University; Eastern Institute of Technology, Ningbo

**Abstract**

> Long-context and streaming models increasingly rely on001 compressed memory to avoid an ever-growing key-value002 cache, folding each incoming token into one of a fixed set of003 slots. However, the merge that keeps such memory compact004 also makes the stored content hard to update. In this paper,005 we identify two reasons why merge-based memories resist006 updates: the order of writes is lost, and each new write is007 diluted by the tokens previously accumulated in the same008 slot. Formally, commutative summation makes a slot invari-009 ant to the order of writes, and scale-invariant normalization010 limits each write to an O(1/M) change in a slot holding M011 tokens. Motivated by these findings, we propose Cell Cache012 (C2), a training-free memory that organizes each slot into013 a few addressable cells, each holding a key, a value, and a014 last-write time. A write whose key matches a cell overwrites015 that cell with a gain independent of M, and the remain-016 ing cells are left unchanged. We evaluate C2 on text with017 a frozen KVM-350M and on streaming video with a frozen018 Qwen2.5-VL-7B. On text, C2 raises the accuracy after four019 consecutive corrections from 7.0% to 95.3%, whereas dou-020 bling the number of slots yields 2.3%. C2 also preserves021 retention and language modeling quality while using one-022 twentieth of the storage of a per-slot delta-rule memory. On023 streaming video, C2 raises the update accuracy on held-out024 synthetic streams from 21.9% to 97.4% and improves the025 accuracy on RTV-Bench by 5.5 points over a merge-based026 memory. These results indicate that compressed memory027 can be made updatable by changing the write rule rather028 than the memory capacity.

**Key findings**

- **Finding**: 在文本任务上，C2 把四次连续纠正后的准确率从 7.0% 提到 95.3%，而把槽数翻倍只得到 2.3%；在流式视频留出合成流上更新准确率从 21.9% 升到 97.4%。
- **Inference**: 压缩记忆的可更新性瓶颈在写规则而不在容量，按 cell 覆盖而非整槽求和/归一化，能在几乎不增存储的前提下保留纠错能力。
- **Recommendation**: 长上下文或流式场景需要事实纠错时，应优先替换写入规则（cell 级覆盖）而不是扩槽数，可先在 KVM-350M 与 Qwen2.5-VL-7B 上复现再迁移。

**Key figures**

*Framework - Cell Cache (C2) overwrites a single cell per write, which keeps compressed memory up to date. (a) A KV cache grows, KVM dilutes a correction over a slot, and a delta-rule mem- ory perturbs o*

![Cell Cache (C$^2$): Unlocking Updates in Compressed Memory - framework](res/2612.20420_framework.png)

*Result - Write and read in three memories. Purple tiles are keys, orange tiles are values, and the exact window is omitted. A full KV cache appends the token, and a merge-based memory such as KVM add*

![Cell Cache (C$^2$): Unlocking Updates in Compressed Memory - result](res/2612.20420_result.png)

**Why this ranks #5**: 指出合并式压缩记忆难更新的两个原因（写入顺序丢失、单次写入被 O(1/M) 稀释），用每槽若干可寻址 cell 实现免训练覆盖写入；文本上四次连续纠正的准确率由 7.0% 升到 95.3%，流式视频更新准确率由 21.9% 升到 97.4%。

---

### 6. Round the Sink, Not the Basis: Learned Sink Rounding for Low-Bit LLM Quantization

**arXiv**: [2612.21533](https://arxiv.org/abs/2612.21533) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, quantization, attention-sink, hadamard-rotation, post-training, low-bit, University of Science and Technology of | **Categories**: cs.AI, cs.LG | **Pages**: 20

**Authors**: Yongkang Yang; Yi Liu; Yangrong Hu; Peijie Dong; Angqing Jiang; Zhiyuan Fan; Zhao Zhang; Hong Zhang

**Affiliation**: University of Science and Technology of China; The Chinese University of Hong Kong; The Hong Kong Polytechnic University; The Hong Kong University of Science and Technology (Guangzhou); Peking University

**Abstract**

> Post-training quantization (PTQ) is widely adopted to reduce the memory and inference cost of large language models (LLMs) at low bit widths. Although learned orthogonal rotations preserve low-bit accuracy far better than fixed Hadamard transforms, what these dense transformations actually learn remains poorly understood. Through bidirectional attribution across architectures, bit widths, and methods, we find that a global rotation acts primarily on a single nearly input-invariant position, the attention sink, effectively selecting static discrete codes. Moreover, keeping this sink in full precision is suboptimal, because learned low-bit codes broadcast a reusable key-value shift through attention to offset downstream quantization drift. Based on this insight, we propose SinkRound, which retains a training-free Hadamard rotation and learns static per-channel rounding offsets for the sink token by minimizing output KL divergence. SinkRound keeps all quantized values on the standard integer grid without additional decode-time operations and reduces calibration compute by over an order of magnitude compared to end-to-end learned rotations. Across eight LLMs from four families, SinkRound outperforms learned-rotation baselines on most 3-bit (W3A3KV3) benchmarks, maintains strong 4-bit accuracy, and combines with smooth-scaling transforms for further gains.

**Key findings**

- **Finding**: 双向归因显示全局旋转主要作用于 attention sink；SinkRound 只学 sink token 的静态逐通道舍入偏移，在四个模型家族的八个 LLM 上多数 3-bit（W3A3KV3）基准优于学习旋转基线，且不增加解码时算子。
- **Inference**: 学习旋转的收益与其说是找更好的新基，不如说是在替 attention sink 选离散码，因此只在 sink 位置学舍入就能拿到大部分低比特精度。
- **Recommendation**: 做 3-bit PTQ 时可先固定 Hadamard 旋转再叠加 sink 舍入以大幅省校准开销，并把“sink 保持全精度”的旧做法改为学习到的低比特码。

**Key figures**

*Result - Attention sink properties under fixed Hadamard W3A3KV3. (a) Cross-window cosine of position 0 locks onto ≥0.99 from*

![Round the Sink, Not the Basis: Learned Sink Rounding for Low-Bit LLM Quantization - result](res/2612.21533_result.png)

**Why this ranks #6**: 跨架构与位宽的双向归因显示，学习型全局正交旋转主要作用于近似输入不变的 attention sink 位置；保留免训练 Hadamard 旋转、只为 sink token 学静态逐通道舍入偏移，校准算力比端到端学习旋转低一个数量级以上。

---

### 7. Harmonizing Past and Present: Streaming Video Understanding via Complementary On-Policy Self-Distillation

**arXiv**: [2612.26075](https://arxiv.org/abs/2612.26075) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, streaming-video, on-policy-distillation, self-distillation, video-understanding, memory-representation, Hong Kong Polytechnic University | **Categories**: cs.CV | **Pages**: 31

**Authors**: Junwei Chen; Jinrui Zhang; Zhiyuan Qi; Lei Zhang

**Affiliation**: The Hong Kong Polytechnic University; OPPO Research Institute

**Abstract**

> Streaming video understanding (SVU) requires multimodal large language models (MLLMs) to answer queries over an unbounded video stream under a fixed memory budget. While most methods rely on compressing and retrieving historical information, a simple baseline using only recent frames can match these complex memory systems, questioning the effectiveness of historical memory. We revisit this issue and uncover an intrinsic conflict between past and present: retaining visual history improves long-term recall but interferes with real-time perception. Through systematic analysis, we find that compact clip captions effectively distill past event semantics without diluting attention, while raw recent frames preserve fine-grained visual cues for present perception. Such complementary input representations naturally provide two orthogonal sources of privileged information for self-improvement. To harmonize past and present, we introduce StreamDuo, a complementary on-policy self-distillation framework for streaming video understanding. Specifically, StreamDuo constructs two views of privileged information: a History teacher conditioned on compact semantic captions for explicit past recall, and a Realtime teacher conditioned on recent frames for focused present perception. We then distill their specialized guidance into a unified student via evidence-based routing. Experiments demonstrate that StreamDuo substantially outperforms state-of-the-art recent-frame baselines, streaming memory models, and online video agents on OVO-Bench and StreamingBench.

**Key findings**

- **Finding**: StreamDuo 在 OVO-Bench 上 4B/8B 分别取得 72.65% 与 74.51%，8B 比 OASIS-8B 高 6.83 个点；在 StreamingBench 上总体准确率为 82.67% 与 83.31%。
- **Inference**: 历史记忆用字幕保留语义、近期帧保持高分辨率可避免注意力被历史稀释，两个特权教师的分工正对应这种互补表示，因此自蒸馏能同时抬高回溯与实时感知。
- **Recommendation**: 做流式视频记忆模块时，可把字幕记忆与近期帧窗口解耦后再叠加 on-policy 自蒸馏，并在 1 fps 设定下同时报告回溯与实时感知两类指标。

**Key figures**

*Framework - Analysis of historical memory representations. Results on OVO-Bench with Qwen3-VL-8B. (a) Logit margins between the correct option and the strongest distractor for backward tracing across de*

![Harmonizing Past and Present: Streaming Video Understanding via Complementary On-Policy Self-Distillation - framework](res/2612.26075_framework.png)

*Result - Overview of StreamDuo. (a) Complementary privileged views: independent per-clip captions form historical memory, combined with recent frames and a query for online answering. (b) Duo Supervi*

![Harmonizing Past and Present: Streaming Video Understanding via Complementary On-Policy Self-Distillation - result](res/2612.26075_result.png)

**Why this ranks #7**: 针对流式视频理解中“过去与现在”的冲突，用紧凑片段字幕作历史记忆、原始近期帧作实时感知，构造 History 与 Realtime 两个特权教师做 on-policy 自蒸馏；OVO-Bench 4B/8B 达 72.65%/74.51%，8B 超 OASIS-8B 6.83 个点。

---

### 8. MinervaE: Training an Open-Source Multilingual MoE with Two Pivot Languages

**arXiv**: [2612.27322](https://arxiv.org/abs/2612.27322) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, moe, multilingual, pretraining, open-source, tokenizer, Sapienza NLP Group | **Categories**: cs.CL | **Pages**: 39

**Authors**: Luca Moroni; Raffaele Pisano; Bruno Francesco Nocera; Luca Gioffré; Marina Iuliana Aur; Elena Marafatto; Alberte Fernández-Castro; Francesco Ortame; Roberto Navigli

**Affiliation**: Sapienza NLP Group; Babelscape

**Abstract**

> Large Language Models (LLMs) are increasingly capable, yet the data and training processes underlying their capabilities often remain opaque. While recent open-source efforts improve reproducibility, they remain largely English-centric, limiting the study of training strategies that treat multiple languages as equally central. To address this, we introduce MinervaE, an open-source multilingual Mixture-of-Experts (MoE) language model with 20B total parameters, of which 3B are active per token. MinervaE is pretrained on approximately 8.3T tokens spanning 24 European languages, with English and Italian serving as pivot languages. We release the training data, intermediate checkpoints, and comprehensive documentation. MinervaE features a bi-pivot tokenizer optimized for Italian morphology and tokenization efficiency, and a three-stage pretraining strategy that progressively improves data quality. The model achieves strong general performance and leading results on Italian linguistic and cultural benchmarks. MinervaE offers an open, reproducible case study of large-scale multilingual training with dual pivot languages.

**Key findings**

- **Finding**: MinervaE 为 20B 总参、3B 每 token 激活的 MoE，预训练约 8.3T token（三阶段课程合计处理约 8.25T），覆盖 24 种欧洲语言，并公开训练数据、中间 checkpoint 与训练文档。
- **Inference**: 把第二语言抬升到与英语同级的枢轴地位并同时落到 tokenizer 与数据配比，可在不放弃英语与通用能力的前提下换来特定语种的语言与文化基准优势。
- **Recommendation**: 研究多语数据配比或做意大利语应用时，可直接复用其公开语料配方、128K tokenizer 与中间 checkpoint 做消融，无需从零复现预训练管线。

**Key figures**

*Framework - Evolution of the MinervaE data mixture across the three training stages.*

![MinervaE: Training an Open-Source Multilingual MoE with Two Pivot Languages - framework](res/2612.27322_framework.png)

*Result - English (ENG) and Italian (ITA) performance throughout MinervaE pretraining, averaged over ARC- Easy, ARC-Challenge, HellaSwag, and MMLU. Verti- cal dashed lines indicate stage transitions.*

![MinervaE: Training an Open-Source Multilingual MoE with Two Pivot Languages - result](res/2612.27322_result.png)

**Why this ranks #8**: 开源多语 MoE：20B 总参/3B 激活、24 层，在 24 种欧洲语言约 8.3T token 上以英语与意大利语为双枢轴（语料各约 33%）预训练，配 128K 词表双枢轴 tokenizer、三阶段课程并公开数据与中间 checkpoint。

---

### 9. Probability-Guided Reasoning: A New Elastic Test-Time Reasoning Paradigm

**arXiv**: [2612.29759](https://arxiv.org/abs/2612.29759) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, test-time-scaling, reasoning, early-stopping, probability-calibration, lora, Meta | **Categories**: cs.AI | **Pages**: 21

**Authors**: Qinsi Wang; Wei Wen; Hancheng Ye; Jinghan Ke; Yifei Wang; Raghuraman Krishnamoorthi; Hai Helen Li; Yiran Chen; Qi Qian

**Affiliation**: Meta; Duke University; UT Austin

**Abstract**

> Conventional test-time scaling generates complete reasoning paths, limits answer selection from final token outputs and relies on heuristic consensus to stop. We introduce Probability-Guided Reasoning(PGR), a paradigm that steers test-time compute using two intermediate probabilities read on demand: Answer Probability, estimating each candidate's likelihood of correctness, and Path Probability, predicting whether continuing the current path will succeed. Using both signals, PGR enables elastic inference across single-path control (including pre-reasoning candidate pruning, early stopping on high Answer Probability, and path failing on low Path Probability) and multi-path fusion weighted by Path Probability---adapting to arbitrary budgets and recovering correct answers never produced by any finished path without PGR. When raw probabilities are overconfident, a lightweight gated LoRA reader trained with cross-entropy calibrates both signals without modifying the frozen backbone, while stronger native calibration in larger LLMs lets even untrained PGR perform reliably. Across eight models from 1.7B to 816B parameters, PGR consistently outperforms voting baselines. On Banking77, it reaches about 95% accuracy with Glimmer-30B, roughly 16 percentage points above single-run CoT. It lifts Muse Spark Open (816B) by over 10 points on multi-turn τ^3-Banking and 9 points on long-context AA-LCR, or reaches same accuracy with 3x token efficiency on average. On GSM8K (Qwen3) and TextVQA (Qwen3-VL), it matches majority voting using <10% of its tokens.

**Key findings**

- **Finding**: 在 Banking77 上 PGR 配 Glimmer-30B 达到约 95% 准确率，比单次 CoT 高约 16 个百分点；在 GSM8K 与 TextVQA 上以不到 10% 的 token 达到多数投票的效果。
- **Inference**: 让模型在生成中输出自身答案与当前路径的正确性概率，就能把固定预算多次采样换成为难度伸缩的弹性推理，并在多路径阶段同时做筛选与融合。
- **Recommendation**: 预算敏感的部署先验证小模型原生概率是否够校准，过度自信时再叠加门控 LoRA reader，并优先在多轮或长上下文等需要早停的任务上尝试。

**Key figures**

*Result - Status of the correct answer as more paths are sampled. Correct: the correct answer wins majority vote. Out- voted: at least one path reaches correct answer, but it loses the vote. Absent: no*

![Probability-Guided Reasoning: A New Elastic Test-Time Reasoning Paradigm - result](res/2612.29759_result.png)

**Why this ranks #9**: 用按需读取的两个中间概率（答案概率、路径概率）驱动弹性测试时计算：单路径可做候选预剪枝、早停与路径失败判定，多路径按路径概率加权融合；八个 1.7B–816B 模型上稳定超过投票基线，Muse Spark Open 816B 在 τ³-Banking 提升超 10 个点。

---

### 10. Learn in Space: On-Policy Distillation via Spatial Divergence for Vision-Centric Reasoning

**arXiv**: [2612.30065](https://arxiv.org/abs/2612.30065) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, on-policy-distillation, visual-grounding, vlm, spatial-divergence, reasoning, ECNU | **Categories**: cs.AI, cs.CV | **Pages**: 49

**Authors**: Yangfu Li; Yuqian Li; Yiming Cheng; Qiming Peng; Rui Huang; Fang Yu; Teng Li; Yuanhuiyi Lyu; Yuning Gong; Yu Li; Ziyun Dai; Zihao Li

**Affiliation**: ECNU; THU; HKUST; PKU; FDU

**Abstract**

> Nearly identical image regions can be serialized into distinct coordinate token sequences. Typical on-policy distillation (OPD) formulations treat them as separate outcomes. When the teacher model spreads probability mass over visually equivalent serializations, a student grounding proposal can be heavily penalized even if it localizes the intended evidence. This mismatch limits OPD for vision-centric reasoning. In this paper, we introduce MixOPD, which uses spatial agreement to calibrate the token-level supervision. For each grounding proposal in a student rollout, MixOPD estimates a teacher-supported box distribution through Teacher-forced Constrained Search and reweights the distillation loss on the grounding tokens by the Spatial Divergence between the proposal and this distribution. Our analysis shows that this calibration attenuates local gradients on valid proposals while preserving supervision on localization errors. Plugged into both standard and entropy-aware OPD, MixOPD consistently improves grounding and visual reasoning across model families and scales. On TreeBench with Qwen3-VL-8B, it raises mIoU from 0.28 to 0.46 and accuracy from 50.0% to 53.3% over standard OPD. MixOPD also outperforms representative post-training baselines and recent alternatives, with favorable inference latency and stable training dynamics.

**Key findings**

- **Finding**: 在 TreeBench 上配 Qwen3-VL-8B，MixOPD 相对标准 OPD 把 mIoU 从 0.28 提到 0.46、准确率从 50.0% 提到 53.3%，并可插入标准与熵感知 OPD。
- **Inference**: 视觉定位的蒸馏损失必须宽容同一证据的多种序列化，否则 token 级 KL 会把定位正确但坐标写法不同的学生提案判错。
- **Recommendation**: 做视觉推理的 on-policy 蒸馏时，可在 grounding token 上引入基于空间一致性的损失重加权，不要直接照搬 token 级 KL。

**Key figures**

*Framework - MixOPD brings explicit spatial credit assignment to OPD-based vision-centric reasoning. Left: Existing methods distill evidence-aware reasoning from a teacher πtea conditioned on a zoomed- i*

![Learn in Space: On-Policy Distillation via Spatial Divergence for Vision-Centric Reasoning - framework](res/2612.30065_framework.png)

*Result - Illustration of token-level KL limitation in vision-centric reasoning. The teacher distributes probability mass across spatially neighboring serializations rather than concentrating it on th*

![Learn in Space: On-Policy Distillation via Spatial Divergence for Vision-Centric Reasoning - result](res/2612.30065_result.png)

**Why this ranks #10**: 指出空间等价的坐标串会分散教师概率、使 on-policy 蒸馏误罚定位正确的提案；用 Teacher-forced 约束搜索估计教师支持的框分布，按空间散度重加权 grounding token 的蒸馏损失，TreeBench 上 Qwen3-VL-8B 的 mIoU 从 0.28 升到 0.46。

---

### 11. Reframing GUI Grounding as Intent-Level Object Detection

**arXiv**: [2612.32063](https://arxiv.org/abs/2612.32063) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, gui-grounding, object-detection, vision-language, crosshair-attention, benchmark, Tsinghua University | **Categories**: cs.AI, cs.CL, cs.CV | **Pages**: 50

**Authors**: Sunqi Fan; Lingshan Chen; Shilong Liu; Xin Lai; Chengquan Zhang; Zhiguang Liu; Meng-Hao Guo; Shi-Min Hu

**Affiliation**: Tsinghua University; Tencent Hy; Princeton University; Columbia University

**Abstract**

> Currently, Vision-Language Model (VLM)-based GUI agents formulate grounding as coordinate prediction, forcing the model to learn a mapping from spatial locations to discrete coordinate tokens without explicit spatial supervision. To address this limitation, we revisit GUI grounding from a spatial detection perspective and find that existing object detectors propose GUI-element-like regions but rarely rank the intended one first, i.e., they lack high-level intent understanding. We therefore propose IntentLoc, an intent-level object detection model that uses high-level semantic queries to equip a detector with intent understanding ability and introduces Crosshair Attention to progressively locate small GUI targets. Under the same backbone and training data, IntentLoc-GUI outperforms pure coordinate prediction baselines by 10.6 points, averaged with equal weight over four GUI grounding benchmarks and two model sizes. We further introduce Atypical-GUI-Bench, a manually curated benchmark for evaluating the robustness and generalization of GUI grounding models under atypical in-the-wild visual observations. Additionally, when integrated into an agentic framework with a VLM planner, our approach improves success on end-to-end GUI tasks. Code, all data (training data and benchmark), and models are available at https://intentloc.vercel.app/.

**Key findings**

- **Finding**: 相同骨干与训练数据下，IntentLoc-GUI 在四个 GUI grounding 基准、两种模型规模上平均比纯坐标预测基线高 10.6 个点，并发布人工整理的 Atypical-GUI-Bench。
- **Inference**: 现成检测器能提出类 GUI 元素的区域却很少把意图目标排第一，说明瓶颈是高层意图理解而非区域召回，加语义查询比继续微调坐标回归更对症。
- **Recommendation**: 构建 GUI agent 定位模块时可用检测式范式替换坐标 token 预测，并用 Atypical-GUI-Bench 检验模型在真实异常截图上的鲁棒性。

**Key figures**

*Result - Scaling GroundingDINO for GUI grounding. Columns show the validation set, ScreenSpot-v1/v2/Pro, while rows report Hit@1, Hit@3, and Hit@10. Curves compare whole- prompt and target-span super*

![Reframing GUI Grounding as Intent-Level Object Detection - result](res/2612.32063_result.png)

**Why this ranks #11**: 把 GUI grounding 从坐标预测改写为意图级目标检测（ILOD），用高层语义查询补上检测器的意图理解，并以 Crosshair Attention 逐步定位小 GUI 目标；同等骨干与数据下平均超坐标预测基线 10.6 个点。

---

### 12. Beyond Recursion Depth: Understanding and Learning Update Strength in Token-Routed Recursive Transformers

**arXiv**: [2612.32628](https://arxiv.org/abs/2612.32628) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, recursive-transformer, mixture-of-recursions, rezero-gate, residual-gate, language-modeling, Huawei Technologies Canada Co. | **Categories**: cs.AI, cs.CL | **Pages**: 24

**Authors**: Yihao Fang; Boxing Chen

**Affiliation**: Huawei Technologies Canada Co., Ltd.

**Abstract**

> Token-routed recursive Transformers vary how often each token traverses shared layers. How much should each additional pass change the token's representation? We study this question in token-choice Mixture-of-Recursions (MoR), where repeated layers apply their full updates. Load balancing can favor deeper routes even when extra passes disrupt features that support accurate next-token predictions. To mitigate representation shift and ease potential competition between the two objectives, we propose two ReZero-style residual gates that decouple update magnitude from recursion depth. Both preserve the first pass and initialize later passes to the identity. Layer-and-recursion-specific ReZero learns one scalar per layer and additional pass. Recursion-specific ReZero shares one scalar across layers on each additional pass. After 1.07 billion tokens, both achieve lower FineWeb negative log-likelihood (NLL) than Token-choice MoR, uniform scaling and normalized power-law scaling at maximum depths of three, four and six. Both yield smaller median relative updates on every extra pass and smaller pooled input-output angles in nine of ten comparisons. After 29.70 billion tokens at depth three, the two variants achieve NLLs of 2.8679 and 2.8615 and mean zero-shot accuracies of 41.0% and 41.2%, respectively, compared with the published Token-choice MoR results of 2.9163 and 40.0%.

**Key findings**

- **Finding**: 1.07B token 后两个 ReZero 变体在最大深度 3、4、6 的 FineWeb NLL 均低于 Token-choice MoR 与均匀/归一化幂律缩放；29.70B token、深度 3 时 NLL 为 2.8679 与 2.8615，均值零样本准确率 41.0% 与 41.2%，对照为 2.9163 与 40.0%。
- **Inference**: 递归 Transformer 的瓶颈不只在深度，而在额外 pass 对表示的扰动幅度；用恒等初始化的可学门控可缓解表示漂移与路由器偏爱深层路径之间的张力。
- **Recommendation**: 在 MoR 类模型中加残差门控时可先试递归级共享单标量的版本，几乎不增参数即可拿到稳定的 NLL 与零样本收益。

**Key figures**

*Framework - Training LM loss minus local Token-choice MoR loss at the same K and step. Negative values favor the variant. The 43 intervals end at steps 100, 110, . . . , 510, 512. Losses exclude router*

![Beyond Recursion Depth: Understanding and Learning Update Strength in Token-Routed Recursive Transformers - framework](res/2612.32628_framework.png)

*Result - Routing and updates at K = 6. A shows median reach over 43 intervals. The four scaling curves overlap. B–D take medians over five layers, then over intervals. C and D use logarithmic vertica*

![Beyond Recursion Depth: Understanding and Learning Update Strength in Token-Routed Recursive Transformers - result](res/2612.32628_result.png)

**Why this ranks #12**: 研究 token-choice MoR 中“重复 pass 该改多少表示”的问题，提出逐层递归与递归级共享两种 ReZero 式残差门，把更新幅度与递归深度解耦并保持首过与恒等初始化；29.70B token、深度 3 下 NLL 2.8679/2.8615，优于 Token-choice MoR 的 2.9163。

---

### 13. Routing the Speculation: Expert-Activation Footprint as a Missing Dimension in MoE Speculative Decoding

**arXiv**: [2612.32635](https://arxiv.org/abs/2612.32635) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, speculative-decoding, mixture-of-experts, cost-model, tree-shaping, serving, York University | **Categories**: cs.LG, math.NA | **Pages**: 15

**Authors**: Farhoud Jafari Kaleibar; Amr M. Zaki; Honggeun Ji; Marin Litoiu

**Affiliation**: York University

**Abstract**

> Speculative decoding accelerates LLM inference by verifying a tree of draft tokens in one target forward pass, and every serving system that sizes that tree relies on a cost model for verification. For dense models this cost is accurately linear in the number of draft tokens; we show it \emph{breaks} for Mixture-of-Experts (MoE) targets, where verify cost is governed by the tree's \emph{expert-activation footprint}---how many distinct experts its tokens route to---because the grouped expert GEMM pays for every activated expert, not per token. A token-count model therefore mis-prices width and mis-ranks tree shapes under load. Measuring the footprint directly inside a production stack (SGLang), a single footprint term lifts within-operating-point cost-model \Rsq from $0.78$ to $0.92$ and collapses the fitted width cost by a median of $76\%$; the footprint is itself load-dependent through verify-batch coalescing. A cost-model-driven tree-shape picker, evaluated across multiple MoE targets and hardware against static and adaptive baselines (including the stack's built-in adaptive speculation), improves goodput under load by up to $2\times$ over a static default and $63\%$ over an architecture-blind budget, while doing no harm where hardware leaves no headroom. We validate the effect on three MoE targets spanning ${\sim}7\times$ in activated-expert count, recovering the fit to $\Rsq\approx0.90$--$0.95$ on all three.

**Key findings**

- **Finding**: 在 SGLang 中实测，加入专家激活覆盖度项后成本模型 within-operating-point R² 从 0.78 升到 0.92，拟合宽度成本中位下降 76%；在三个激活专家数相差约 7× 的 MoE 目标上恢复到 R²≈0.90–0.95。
- **Inference**: 分组专家 GEMM 按被激活的专家而非按 token 计费，只看 draft token 数的成本模型会在高负载下错价宽度、排错树形。
- **Recommendation**: 为 MoE 目标调投机解码树时，应在成本模型里显式计入专家激活覆盖度及其随负载变化的验证批合并效应，并用 goodput 而非接受长度验证树形选择器。

**Key figures**

*Framework - decomposes the RQ1 diagnosis into three views. The left panel reports the headline fit: aggregated per load point, the token cost model explains measured D+W cost almost perfectly on the dens*

![Routing the Speculation: Expert-Activation Footprint as a Missing Dimension in MoE Speculative Decoding - framework](res/2612.32635_framework.png)

*Result - Cost-model-driven tree shaping (Proposed Method).*

![Routing the Speculation: Expert-Activation Footprint as a Missing Dimension in MoE Speculative Decoding - result](res/2612.32635_result.png)

**Why this ranks #13**: 指出 MoE 目标下验证树成本由激活的不同专家数（expert-activation footprint）而非 draft token 数决定；在 SGLang 生产栈中加一个 footprint 项把成本模型 R² 从 0.78 抬到 0.92，并使拟合宽度成本中位下降 76%。

---

### 14. Construct Before You Repair: Surrogate Contexts for Non-Prefix KV Cache Reuse

**arXiv**: [2612.32638](https://arxiv.org/abs/2612.32638) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, kv-cache-reuse, surrogate-context, rag, long-context, training-free, University of California | **Categories**: cs.CL, cs.DC, cs.LG | **Pages**: 35

**Authors**: Yi Zhong; Jinlong Pang; Cheng-Wei Ching; Chaeeun Kim; Rui Zhang; Chen Qian; Liting Hu

**Affiliation**: University of California, Santa Cruz

**Abstract**

> Large language model serving increasingly reuses previously computed KV caches to avoid repeatedly prefilling long or retrieved contexts. While prefix caching is exact, more flexible reuse requires cached text chunks to be composed under different future contexts, creating a mismatch between offline cache construction and online use. Existing approaches typically encode each chunk in isolation and repair the resulting cache through online selective recomputation, effectively treating unknown future context as empty. We revisit this default and introduce SurroKV, a training-free surrogate-context cache construction method that encodes each reusable chunk behind a fixed, request-independent surrogate context and stores only the resulting chunk KV caches. The surrogate is discarded after construction and never appears at inference time, preserving both cache size and the online execution path. Our analysis shows that independent construction introduces substantial attention-routing mismatch and that surrogate conditioning can reduce this mismatch without knowing the realized future context. Across RULER, LongBench, and HELMET on multiple models, SurroKV improves accuracy by 2.1%-12.7% relative to existing methods, most notably under limited recomputation budgets and longer contexts, with no additional online latency. These results highlight cache construction itself as an important design dimension for position-independent caching.

**Key findings**

- **Finding**: 在 10% 重算预算下，SurroKV 相对现有缓存复用方法在 RULER 提升 2.1%–7.8%、LongBench 提升 3.8%–10.5%、HELMET 提升 6.4%–12.7%，且不增加在线延迟。
- **Inference**: 把未知的未来上下文当空串会带来明显注意力路由失配；离线构造时引入固定代理上下文，就能在不知道真实后续请求的条件下降低这一失配。
- **Recommendation**: 对位置无关的 KV 缓存复用，应把缓存构造方式本身当作设计维度，与选择性重算正交组合，并优先在重算预算受限的长上下文评测中验证。

**Key figures**

*Framework - Framework overview. Stage I: Offline Cache Construction. Each chunk is encoded with a shared surrogate context, whose KV states are discarded after construction. Stage II: Online Token Selec*

![Construct Before You Repair: Surrogate Contexts for Non-Prefix KV Cache Reuse - framework](res/2612.32638_framework.png)

*Result - Layer-wise decomposition of atten- tion output mismatch. NMSE of the routing and value errors in Eq. 3 on LongBench (Llama-3.1- 8B-Instruct, 8K). Black curve represents the over- all error,*

![Construct Before You Repair: Surrogate Contexts for Non-Prefix KV Cache Reuse - result](res/2612.32638_result.png)

**Why this ranks #14**: 把“离线独立编码 chunk、在线选择性重算修复”的默认做法改为构造期缓存：每个可复用 chunk 在一个请求无关的固定代理上下文后编码，代理上下文建完即弃、不进推理；RULER/LongBench/HELMET 上相对提升 2.1%–12.7%。

---

### 15. Clicking the Past: When Screen History Misdirects Computer-Use Agents

**arXiv**: [2612.33907](https://arxiv.org/abs/2612.33907) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, computer-use-agent, screen-history, visual-grounding, attention-masking, video-stream, Microsoft | **Categories**: cs.CV | **Pages**: 13

**Authors**: Tianyu Ding; Jinxin Zhou; Luming Liang

**Affiliation**: Microsoft

**Abstract**

> Computer-use agents (CUAs) are shifting from static screenshots to desktop video streams (e.g., OpenAI's Skydive). We uncover clicking the past: prepending screen history to the current frame pulls clicks toward where a moved target used to be. Discarding history hides targets with vanished cues, yet across 3B-397B open-weight models, clicking the past persists on settled screens and misdirects clicks in live web apps. On vanished cues, Qwen3-VL-8B names all 100 targets but hits only 2/100 current boxes. Attention masking traces this interference primarily to prefill, where earlier visual keys contaminate current-screen states before decoding. We propose Decoupled Grounding: the same frozen model reads history to identify the target, then grounds the click on the current frame alone. Across seven primary models on vanished cues, it lifts accuracy from 0-16% to 90-97% (zero losses in 700 pairs), and lifts 235B and 397B models from 13% and 47% to 100%. On 167 real moving recordings, history drops an 8B model from 85% to 9%; decoupling restores it to 81% with full history (0% old-slot), approaching GPT-6.3 Astra (83%), Gemini 4 Carbon (86%), and Claude Fable 5.2 (88%) on eight frames. Our findings establish a simple principle for video-stream CUAs: use screen history to decide what to click, and the current screen alone to decide where to click.

**Key findings**

- **Finding**: 七个主模型上 Decoupled Grounding 把消失线索场景准确率从 0–16% 提到 90–97%（700 对中零损失），235B 与 397B 模型从 13% 与 47% 提到 100%；167 段真实移动录屏上历史使 8B 模型从 85% 掉到 9%，解耦后回到 81%。
- **Inference**: 历史与当前帧混淆的根源主要在 prefill 阶段早期视觉 key 对当前屏状态的污染，因此推理时把“读历史”和“定位当前帧”分成两次前向即可规避，无需微调。
- **Recommendation**: 视频流式 computer-use agent 应采用“用历史决定点什么、只用当前屏决定点在哪”的两段式调用，并把是否保留历史作为独立消融项报告。

**Key figures**

*Framework - Clicking the past: failure mode, training-free principle, and real-world impact. (a, b) In live Gitea, two new issues shift target #11 down two rows (removing its “Review now” badge); after*

![Clicking the Past: When Screen History Misdirects Computer-Use Agents - framework](res/2612.33907_framework.png)

*Result - White-box attention masking localizes interference to prefill and motivates Decoupled Grounding. (a) Track 1 (hits / 200): unmasked Matched base (4B forced-bracket 32/200 vs. 31/200 in Table*

![Clicking the Past: When Screen History Misdirects Computer-Use Agents - result](res/2612.33907_result.png)

**Why this ranks #15**: 揭示给当前帧前置屏幕历史会把点击拉向目标旧位置（clicking the past），并把干扰定位在 prefill 阶段；提出 Decoupled Grounding：同一冻结模型先读历史识别目标、再只在当前帧定位，七个主模型在消失线索上准确率由 0–16% 升到 90–97%。

---

### 16. Self-Managing Agent Teams Achieve Collective Intelligence

**arXiv**: [2612.34628](https://arxiv.org/abs/2612.34628) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, multi-agent, self-organizing, agent-teams, long-horizon, smt-solver, Huazhong University of Science and | **Categories**: cs.AI, cs.CL | **Pages**: 21

**Authors**: Xinglang Zhang; Hang Li; Donglin Bai; Yiqiu Guo; Xueting Han; Jing Bai

**Affiliation**: Huazhong University of Science and Technology; Microsoft Research Asia; Fudan University

**Abstract**

> Teams of language model agents promise Collective Intelligence: achieving together what independent agents cannot at the same cost. For a team, intelligence lies as much in organizing the work as in doing it. Yet most multi-agent systems hand the work to the whole team but leave the organizing to a single mind: a designer who fixes roles, team size, or information flow in advance, or an orchestrator who decides for everyone. In long-horizon tasks, organizing outgrows a single mind just as the work does: the right organization shifts with progress that no designer can foresee and no orchestrator can follow. We introduce Self-Managing Agent Teams (SMAT), in which organizing, like the work itself, belongs to the whole team. Every member holds equal authority to shape the team, deciding when members join, pause, resume, and leave. Every member can also change what the team knows, curating shared context to keep it current. Across ProgramBench, SWE-sweep, and Terminal-Bench 4.1, SMAT surpasses independent runs in aggregate as well as orchestrator-led and fixed-size decentralized teams at no greater cost, beating 32-agent teams by 8.9 points at 43% lower cost on ProgramBench. To test whether agent teams can surpass in hours what human experts build over years, we tasked SMAT with building an SMT solver from scratch: in three hours, it outscored all five SMT-COMP 2026 track winners with up to 147 active agents. As members reorganize the team to fit the work and in turn reshape the work to fit the team, SMAT shows that collective intelligence emerges when organizing becomes as collective as the work itself.

**Key findings**

- **Finding**: SMAT 在 ProgramBench 上比 32-agent 团队高 8.9 个点且成本低 43%；它用 3 小时从空仓库做出 SMT 求解器、最多同时 147 个活跃 agent，得分超过全部五个 SMT-COMP 2026 赛道冠军。
- **Inference**: 长时程任务里组织方式会随进展漂移，把成员增删与共享上下文维护的决策分散给全体成员，能匹配集中式设计者或单一编排者无法预见的组织需求。
- **Recommendation**: 设计长时程多 agent 系统时，可把成员生命周期与共享记忆维护做成全体可写协议，并用等成本对比（含编排式与固定规模去中心团队）验证集体收益。

**Key figures**

*Framework - SMAT grew from one agent to a peak of 147 active agents. Starting from an empty repository, SMAT built an SMT solver within 3 hours. In our local evaluation on the same machine with identic*

![Self-Managing Agent Teams Achieve Collective Intelligence - framework](res/2612.34628_framework.png)

*Result - From collective work to collective organizing. (a) In orchestrator-led teams, a lead agent assigns the work; in fixed-size decentralized teams, peers coordinate the work within a preset tea*

![Self-Managing Agent Teams Achieve Collective Intelligence - result](res/2612.34628_result.png)

**Why this ranks #16**: 让组织权像工作一样归全体成员：每个成员都能决定成员加入/暂停/恢复/离开并维护共享上下文；在 ProgramBench、SWE-sweep、Terminal-Bench 4.1 上不高于对比成本即胜编排式与定规模去中心团队，ProgramBench 上比 32-agent 团队高 8.9 个点且成本低 43%。

---

### 17. Fewer Tokens, Fewer Layers: Efficient Vision Token Pruning and On-Policy Distillation to Accelerate VLMs

**arXiv**: [2612.34850](https://arxiv.org/abs/2612.34850) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, vision-token-pruning, on-policy-distillation, self-speculative-decoding, vlm, prefill-decoding, Hong Kong University of Science and | **Categories**: cs.CL, cs.CV, cs.LG | **Pages**: 26

**Authors**: Shuai Wang; Shitong Shao; Qi Xuan; Zhaowei Zhu; Jiaheng Wei

**Affiliation**: The Hong Kong University of Science and Technology (Guangzhou); Zhejiang University of Technology; Docta.ai

**Abstract**

> Vision-language models (VLMs) have achieved remarkable progress. However, processing high-resolution images and long videos generates a massive number of vision tokens, creating a severe inference bottleneck due to the quadratic complexity of attention mechanisms. Previous efforts to mitigate this issue have primarily focused on accelerating the prefill stage by reducing the number of vision tokens, often yielding limited practical speedups while neglecting the increasingly time-consuming decoding stage when the generated response is long. In addition, existing approaches heavily rely on attention maps or similarity maps that are not compatible with efficient attention implementations. To comprehensively address these limitations, we first propose FlashPruner, a lightweight module that selects the most helpful vision tokens without relying on attention maps, significantly reducing prefill time. For the decoding stage, we adopt self-speculative decoding and theoretically prove that on-policy distillation guarantees a lower bound for the speculative acceptance rate. Guided by this formulation, we introduce LoFT, an on-policy distillation method that effectively trains a highly reliable and efficient draft model including FlashPruner and early layers of the language model. Extensive experiments demonstrate that after training with LoFT, FlashPruner achieves substantial inference speedups while preserving task performance. Notably, on MVBench, FlashPruner improves the time-to-first-token by 1.5$\times$ and decoding speed by 2$\times$, maintaining 96.8% relative accuracy with only 10% vision tokens.

**Key findings**

- **Finding**: 在 MVBench 上训练后的 FlashPruner 把 time-to-first-token 改善 1.5×、解码速度提升 2×，在只保留 10% 视觉 token 时仍维持 96.8% 的相对准确率。
- **Inference**: 视觉 token 剪枝若依赖注意力图就难与高效注意力实现兼容；把剪枝模块纳入自投机 draft 并用 on-policy 蒸馏对齐，能同时拿下 prefill 与 decode 两端加速。
- **Recommendation**: 面向长回答的多模态推理加速，可把视觉 token 压缩与 decode 加速联合设计，并用 on-policy 蒸馏而非单独剪枝模块来训练 draft。

**Key figures**

*Framework - Overall results on video (a) and image (b) benchmarks of different approaches with various retained token ratios. (c) presents latency and performance comparison on the proposed FlashPruner*

![Fewer Tokens, Fewer Layers: Efficient Vision Token Pruning and On-Policy Distillation to Accelerate VLMs - framework](res/2612.34850_framework.png)

*Result - The architecture of FlashPruner. FlashPruner includes three parts: global attention modeling, local attention modeling and cross attention between text query and vision tokens. By FlashPrune*

![Fewer Tokens, Fewer Layers: Efficient Vision Token Pruning and On-Policy Distillation to Accelerate VLMs - result](res/2612.34850_result.png)

**Why this ranks #17**: 同时压缩 prefill 与 decode：FlashPruner 不依赖注意力图筛选视觉 token，LoFT 用 on-policy 蒸馏把 FlashPruner 加早期语言层训成自投机 draft；MVBench 上 TTFT 快 1.5×、解码快 2×，仅留 10% 视觉 token 仍保持 96.8% 相对准确率。

---

### 18. DemandKV: Learned Sparse Attention with Tiered KV Caching for LLM Serving

**arXiv**: [2612.35756](https://arxiv.org/abs/2612.35756) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, kv-cache, sparse-attention, kv-offloading, llm-serving, learned-routing, King Abdullah University of Science and | **Categories**: cs.AI | **Pages**: 23

**Authors**: Chao Fei; Panos Kalnis

**Affiliation**: King Abdullah University of Science and Technology (KAUST)

**Abstract**

> Multi-turn LLM applications such as coding agents, tool-use workflows, and document assistants accumulate large key-value (KV) caches that routinely overflow GPU HBM. Offloading full KV histories to host DRAM provides ample capacity, but dense attention stalls on much slower PCIe links. Sparse attention can decouple active BF16 KV residency and PCIe traffic from context length, yet existing sparse methods lose accuracy on real multi-turn, coding, and agent tasks. We present DemandKV, a serving system that unites learned sparse attention on frozen weights with demand-paged host-GPU KV caching. DemandKV retains the complete KV history in host DRAM and keeps only a compact 68 B per-KV-head routing index per token in GPU HBM (6.6%-13.3% of BF16 KV). To preserve full accuracy without fine-tuning the model, the router models token meaning apart from relative position, allocates larger budgets to sensitive layers, and restores unselected background tokens using a running value mean. As adjacent decode steps reuse most active tokens, a small HBM hot cache serves most reads locally; GPU kernels fetch the few missed pages directly from host DRAM in parallel with compute, and reuse existing host prefixes in place without bulk HBM reloads. On 4x H200 GPUs across 27B to 109B hybrid, MoE, and dense models, DemandKV matches Full-KV macro-average accuracy across all five benchmarks, lifts SLO-compliant request capacity by up to 1.81x over HBM-only engines, and delivers 1.23x-3.39x higher goodput than SGLang-HiCache (4.4x-36.4x over vLLM-Offload).

**Key findings**

- **Finding**: 在 4 张 H200 上跨 27B 到 109B 的混合、MoE 与稠密模型，DemandKV 在全部五个基准上匹配 Full-KV 宏平均准确率，SLO 合规请求容量最高提升 1.81×，goodput 比 SGLang-HiCache 高 1.23×–3.39×、比 vLLM-Offload 高 4.4×–36.4×。
- **Inference**: 多轮智能体与编程会话的 KV 工作集常溢出显存，把活跃 BF16 驻留与 PCIe 流量和上下文长度解耦，是比整段历史卸载到主机内存更现实的取舍。
- **Recommendation**: 长多轮服务可评估“主机 DRAM 存全量历史 + 显存存 68 B 稀疏路由索引”的分层 KV 方案，并用 SLO 合规容量与 goodput 而非单步延迟衡量收益。

**Key figures**

*Framework - Long-context quality and online serving performance on Qwen3.8-27B. (a) Normalized accuracy (% of Full-KV) at ¯𝑘= 1K across five benchmarks: prior sparse methods degrade sharply on real down*

![DemandKV: Learned Sparse Attention with Tiered KV Caching for LLM Serving - framework](res/2612.35756_framework.png)

*Result - Multi-turn KV capacity demand and the offloading latency cliff. (a) Live deduplicated KV working set over a 60-minute Mooncake conversation trace versus single-H200 available KV HBM. (b) P95*

![DemandKV: Learned Sparse Attention with Tiered KV Caching for LLM Serving - result](res/2612.35756_result.png)

**Why this ranks #18**: 在冻结权重上联合学习型稀疏注意力与按需分页的主机-显存 KV 缓存：全量 KV 历史留主机 DRAM，HBM 每个 token 每个 KV 头只放 68 B 路由索引（BF16 KV 的 6.6%–13.3%）；4 张 H200 上 27B–109B 模型五基准宏平均匹配 Full-KV，SLO 内请求容量最高 1.81×。

---

### 19. Just-in-Time Speculative Decoding

**arXiv**: [2612.35758](https://arxiv.org/abs/2612.35758) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, speculative-decoding, kernel-regression, online-learning, training-free, draft-model, Université Paris-Saclay | **Categories**: cs.CL | **Pages**: 18

**Authors**: Ayoub Hammal; Pierre Zweigenbaum; Caio Corro

**Affiliation**: Université Paris-Saclay, CNRS, LISN; INSA Rennes, IRISA, CNRS, Université de Rennes

**Abstract**

> Speculative decoding accelerates generation from large language models (LLMs) by using a draft model that iteratively proposes continuations that can be verified in parallel by the target model. State-of-the-art draft models are trained offline for a specific target model. In this work, we introduce just-in-time speculative decoding, a novel approach to accelerate generation where the draft model is learned online during generation. Our method fits a kernel regression model on hidden representations of the target LLM. After each verification step, our draft model can be updated efficiently using the exact closed-form solution of the online training objective. Our approach requires no offline training and can be applied to any target model off-the-shelf. On seven LLMs from $0.6$B to $70$B parameters, our method speeds up generation by $2.0\times$ to $2.7\times$, outperforming other training-free methods while being competitive with trained draft models.

**Key findings**

- **Finding**: 在 0.6B 到 70B 的七个 LLM 上，即时期投机解码取得 2.0× 到 2.7× 的生成加速，不需要任何离线训练即可直接用于任意现成目标模型。
- **Inference**: 把 draft 建模为对目标模型隐藏状态的在线核回归，可在每个验证步后用闭式解即时更新，避开离线蒸馏 draft 的成本与目标模型绑定问题。
- **Recommendation**: 面对不便离线蒸馏的专有或新模型，可先试这种在线核回归 draft（实验取 γ=6），并与其他免训练方法在多个数据集上比较平均提速。

**Key figures**

*Framework - Speedup over autoregressive decoding of ev- ery method on every target model, mean of the speedups on the ten datasets. JIT with γ = 6. Pattern bars are used for methods that use a pre-train*

![Just-in-Time Speculative Decoding - framework](res/2612.35758_framework.png)

*Result - Construction of a dynamic draft tree with b = 2, γ = 3 and m = 5, from the root token “The”. Numbers are node values, and addresses such as ⟨1, 1⟩ are paths. Filled nodes are expanded, the m*

![Just-in-Time Speculative Decoding - result](res/2612.35758_result.png)

**Why this ranks #19**: 不训练离线 draft，而在生成过程中在线学习：对目标 LLM 的隐藏表示拟合核回归模型，每次验证后用闭式解更新 draft；七个 0.6B–70B 模型上提速 2.0×–2.7×，优于其他免训练方法并与训练式 draft 模型相当。

---

### 20. GroupIndex: Accelerating Sparse Attention via Learned Cross-Query Indexing

**arXiv**: [2612.37542](https://arxiv.org/abs/2612.37542) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, sparse-attention, indexer, long-context, prefill-acceleration, learned-routing, Tencent | **Categories**: cs.CL, cs.LG | **Pages**: 29

**Authors**: Hong Liu; Junhan Shi; Lin Niu; Yi Su; Yuan Cheng; Guanghua Yu; Jianchen Zhu

**Affiliation**: Tencent

**Abstract**

> DeepSeek Sparse Attention (DSA) attends to only a few keys per query, but its indexer still scans the entire prefix for every query. This scan can dominate long-context prefill. Reusing selections across layers or activating fewer indexer heads offers speedups bounded by the number of layers or heads, respectively. Filtering key blocks trades summary resolution for recall. Sharing a scan across neighboring queries has no such fixed architectural limit: the group size can vary with query similarity and context length. Yet existing methods average queries within each group and lose accuracy as groups grow. We show that this limitation stems from representation rather than capacity. A shared scan must retain every key selected by any group member. This calls for capturing the maximum relevance of each key across queries, whereas averaging queries dilutes the signal from individual members. We introduce GroupIndex, which trains a Surrogate Indexer to recover the union of the native indexer's per-query selections. The surrogate jointly learns head-wise query aggregation and scoring projections. Training runs offline on activations and selection labels cached once, without loading the backbone. A hardware-aware procedure selects the group width and candidate budget separately for each layer. At inference, the surrogate scans the prefix once per group to propose a shared candidate set. The native indexer then makes each query's final selection from this set. On DeepSeek-V4-Flash, GroupIndex matches the full-scan indexer's accuracy on LongBench-v2, LongMemEval, and RULER across context lengths from 64K to 1M tokens. At 1M tokens, GroupIndex speeds up the indexer by up to $15.7\times$ and end-to-end prefill by up to $1.92\times$.

**Key findings**

- **Finding**: 在 DeepSeek-V4-Flash 上，GroupIndex 在 64K 到 1M 上下文的 LongBench-v2、LongMemEval 与 RULER 上匹配全扫描 indexer 的准确率，1M token 时 indexer 提速最高 15.7×、端到端 prefill 最高 1.92×。
- **Inference**: 查询共享的瓶颈在表示而非容量，共享扫描必须保留组内任一成员选过的 key，因此需要取跨 query 的最大相关性而不是平均 query。
- **Recommendation**: 长上下文 prefill 中 indexer 扫描占主导时，可用离线缓存的激活与选择标签训练分组代理索引器，并按层分别选组宽与候选预算。

**Key figures**

*Framework - GroupIndex closes most of the surrogate gap limiting cross-query sharing. (a) GroupIndex stays near the capacity ceiling as groups widen, unlike mean-pooled PIVOT-Refine, and (b) it keeps de*

![GroupIndex: Accelerating Sparse Attention via Learned Cross-Query Indexing - framework](res/2612.37542_framework.png)

*Result - Nearby queries overlap heavily, yet mean pooling, not the budget, limits sharing. (a) Union inflation of query and layer groups. (b) Surrogate gap. (c) Per-layer coverage.*

![GroupIndex: Accelerating Sparse Attention via Learned Cross-Query Indexing - result](res/2612.37542_result.png)

**Why this ranks #20**: 针对 DeepSeek 稀疏注意力的 indexer 每 query 全前缀扫描问题，指出组内平均池化会稀释成员信号，改为训练 Surrogate Indexer 联合学习逐头查询聚合与打分投影以恢复原生选择并集；DeepSeek-V4-Flash 在 64K–1M 上下文匹配全扫描准确率，1M 时 indexer 提速最高 15.7×。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- llm_mllm axis final count: 20
- Wild-cards in this axis: 0
- Figure assets: 2026-12-23/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-23_llm_mllm_entry.md`.
