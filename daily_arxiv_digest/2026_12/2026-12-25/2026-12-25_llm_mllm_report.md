# Mine Arxiv Daily Digest - 2026-12-25 (LLM 与多模态模型 Axis, 14 papers)

**Generated**: 2026-12-25 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-24 (announced 2026-12-24 01:00 UTC)

**Batch window**: 2026-12-19T19:00:00Z .. 2026-12-24T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: llm_mllm (14 papers, base 22, cap 35)

**Directions**: llm_mllm (14)

**Selection**: 14 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 语言模型与多模态模型的设计、推理、agent、效率、上下文与安全，含视频理解、GUI agent 与文档理解

**Wild-card**: 0 篇 —— llm_mllm 782 篇够格候选但 rel≥8 仅 14 篇，本轴 14 个席位正好由全部 rel≥8 论文按顺序占满，没有启用任何补位名额；缺的 8 个名额让给其他轴。

本轴 14 篇 vs 基准 22，缺 8 个名额：llm_mllm 够格候选 782 篇、rel≥9 共 3 篇、rel≥8 共 14 篇，3 篇 rel9 与 11 篇 rel8 全部入选，即 rel≥8 供给已被吃满。全方向没有 rel≥9 落选，未撞到 axis 上限 35；缺的 8 个名额让给其他轴，由 rl 与 world_embodied 的超额吸收。

---

## LLM 与多模态模型（架构 / 推理 / agent / 效率 / 视频 / GUI） · `llm_mllm` (14 papers)

14 篇（基准 22，缺 8 个名额），含 3 篇 rel9，rel≥8 供给 14 篇全部入选。M³MoE 做多级路由容量分配，跳过 91% 视觉 token 的专家激活仍涨 5.57%，Kimi-VL-A3B-Instruct prefill 1.41×；FisherQuant 用 Fisher 信息做 3-bit 量化，Qwen3-8B 的 AIME 提 28.1 点、Qwen3.5-35B-A3B 提 15.0 点；DiffuMamba-H-8B 让 GSM8K 并行解码快 4.8×；HyLin 在 64K 上预填充快 2.1×、解码快 3.6×；Agent-Venus 在 18/20 基准最优且 token 降 61.7%；BlackHoleMerge 压掉约 70% token；Equilibrium of Thoughts 让 32B 的 AIME 提 20 点；其余工作覆盖循环深度、混合注意力、KV 缓存压缩、token 合并与任务身份子空间等本体方向。

### 1. M$^3$MoE: Multi-Level Routing Capacity Allocation for Extremely Sparse Multimodal MoE Inference

**arXiv**: [2612.33424](https://arxiv.org/abs/2612.33424) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, mixture-of-experts, mllm-inference, routing-allocation, visual-tokens, National Key Laboratory of Parallel and | **Categories**: cs.AI, cs.CV | **Pages**: 27

**Authors**: Baihui Liu; Yanqi Shi; Kaiyuan Tian; Linbo Qiao; Zhaoning Zhang

**Affiliation**: National Key Laboratory of Parallel and Distributed Computing, College of Computer Science and Technology, National University of Defense Technology

**Abstract**

> Mixture-of-Experts (MoE) has become a prevalent architecture for scaling multimodal large language models (MLLMs), yet activating multiple experts for hundreds of visual tokens can still incur substantial inference overhead. In this work, we investigate routing redundancy in MoE-based MLLMs and identify two complementary forms of heterogeneity: (i) different MoE layers exhibit markedly different sensitivities to routing-capacity reduction, and (ii) visual tokens within the same layer exhibit substantially different routing-weight distributions. Motivated by these observations, we propose M$^3$MoE, a multimodal-specific multi-level routing-capacity allocation framework for efficient MoE inference under a fixed visual-token expert budget. M$^3$MoE first profiles layer sensitivity through output-distribution perturbation and allocates routing capacity across MoE layers accordingly. It then redistributes each layer's budget among visual tokens by prioritizing token-expert pairs with larger routing weights, thereby preserving more routing mass under the same budget. Experiments on two representative MoE-based MLLMs across eight vision-language benchmarks show that M$^3$MoE achieves the highest normalized average performance compared with existing routing strategies across multiple capacity budgets. Under aggressive sparsity, it improves normalized average performance by up to 5.57% over the strongest baseline while skipping more than 91% of visual-token expert activations, and achieves up to 1.41$\times$ prefill speedup under a shared optimized backend on Kimi-VL-A3B-Instruct.

**Key findings**

- **Finding**: 在 Qwen3-VL-30B-A3B-Instruct 与 Kimi-VL-A3B-Instruct 两类 MoE MLLM、8 个视觉语言基准上，M3MoE 在跳过超过 91% 视觉 token 专家激活时归一化平均性能仍比最强基线最高提升 5.57%，预填充最高加速 1.41 倍。
- **Inference**: 不同 MoE 层对路由容量削减的敏感度差异显著，且同层内视觉 token 的路由权重分布高度不均，因此按层分配预算再按 token 重分配比统一稀疏策略更保精度。
- **Recommendation**: 部署 MoE 系 VLM 时先做逐层敏感度剖析（输出分布扰动）再定每层容量，并对视觉 token 优先保留高路由权重的 token-expert 对。

**Key figures**

*Framework - Left: Routing capacity reduction sensitivity of Qwen3-VL-30B-A3B-Instruct. Larger values indicate greater sensitivity. As detailed in Eq. (3). Right: Distribution of retained routing mass ac*

![M$^3$MoE: Multi-Level Routing Capacity Allocation for Extremely Sparse Multimodal MoE Inference - framework](res/2612.33424_framework.png)

*Result - Overview of M3MoE. (a) Layer-level Sensitivity Profiling (LSP): Profile layer sensitivity by progressively reducing the target layer’s routing capacity and measuring the JS divergence to the*

![M$^3$MoE: Multi-Level Routing Capacity Allocation for Extremely Sparse Multimodal MoE Inference - result](res/2612.33424_result.png)

**Why this ranks #1**: 针对 MoE 多模态大模型中视觉 token 的路由冗余，按层敏感度与 token 路由权重两级分配专家预算；在 8 个视觉语言基准上，激进稀疏下跳过超过 91% 视觉 token 专家激活仍比最强基线高 5.57%，Kimi-VL-A3B 上预填充提速最高 1.41 倍。

---

### 2. FisherQuant: Trajectory-Sensitive Low-Bit Quantization for Reasoning Models

**arXiv**: [2612.33476](https://arxiv.org/abs/2612.33476) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, low-bit-quantization, reasoning-models, trajectory-sensitivity, ptq, Huawei Technologies Co. | **Categories**: cs.LG | **Pages**: 20

**Authors**: Qihong Lin; Zongzuo Wang; Huabing Yan

**Affiliation**: Huawei Technologies Co., Ltd.

**Abstract**

> When reasoning models are quantized to low bit-widths, long chains of thought can collapse even when overall weight error is small: tiny rounding errors on a handful of critical weights can redirect decisions at reasoning forks. Existing methods focus on local numerical error and cannot separate harmless perturbations from errors that steer reasoning trajectories off course. We propose FisherQuant (FQ), an offline, rotation-free quantization framework that requires neither answer labels nor long target-domain calibration traces. Sampling multiple short responses per easy prompt and observing which weight perturbations cause competing solutions to trade probability mass yields the prompt-centered trajectory Fisher sensitivity, identifying the weights that govern reasoning forks. Whereas fixed, uncompensated online rotations (such as RHT) smear large and ordinary weights together and degrade long-chain closure rates, we adjust block scales before packing according to trajectory sensitivity, prioritizing critical weights rather than rounding small sensitive weights to zero to accommodate isolated outliers. Across identical affine 3-bit grids with zero BF16 retention, FisherQuant improves AIME accuracy over unweighted MSE search by 28.1 percentage points on Qwen3-8B and 15.0 percentage points on Qwen3.5-35B-A3B, while shortening mean response length by about 18%. Under W4A4, adding our mixed-precision extension (FQ-H) to retain 2% of linear weights in BF16 based on trajectory sensitivity lifts coarse single-level MXFP4 by another 6.5 percentage points. In contrast, three-level HiFloat4 with fine nested scaling requires no mixed precision: pure 4-bit alignment alone restores cross-domain accuracy close to BF16.

**Key findings**

- **Finding**: 在相同的 3-bit 仿射网格与零 BF16 保留条件下，FisherQuant 在 Qwen3-8B 上把 AIME 准确率较无权 MSE 搜索提升 28.1 个百分点，在 Qwen3.5-35B-A3B 上提升 15.0 个百分点，同时平均回复长度缩短约 18%；W4A4 下 FQ-H 仅保留 2% BF16 线性权重再提升 6.5 个百分点。
- **Inference**: 对推理叉路关键权重的微小舍入误差会改变整条推理轨迹，因此量化应按轨迹敏感度对齐网格，而不是按局部权重大小误差。
- **Recommendation**: 量化推理模型时先用短回复采样估计轨迹 Fisher 敏感度并据此校块尺度；W4A4 下只对高敏感热点保留少量 BF16 例外，若硬件支持三级嵌套缩放则纯 4-bit 即可接近 BF16。

**Key figures**

*Framework - Why prompt centering separates harmless from critical weights. Given one prompt (|2x −3| > 5) and two unlabeled candidate paths sampled from the model itself, both panels apply quantization*

![FisherQuant: Trajectory-Sensitive Low-Bit Quantization for Reasoning Models - framework](res/2612.33476_framework.png)

*Result - Qwen3.5-35B-A3B error reversal and two-decision overview. (a) Left: under symmetric 3-bit quantization (INT3-Sym), the 4.07% resident dense core concentrates 90.8% of rank-3 trajectory curva*

![FisherQuant: Trajectory-Sensitive Low-Bit Quantization for Reasoning Models - result](res/2612.33476_result.png)

**Why this ranks #2**: 针对推理模型低比特量化导致长思维链崩溃的问题，提出离线、免旋转的轨迹敏感量化：按 prompt 中心化的轨迹 Fisher 敏感度调整块尺度。在相同 3-bit 仿射网格、零 BF16 保留下，Qwen3-8B 上 AIME 较无权 MSE 搜索提升 28.1 个百分点，Qwen3.5-35B-A3B 提升 15.0 个百分点，平均回复长度缩短约 18%。

---

### 3. DiffuMamba-H-8B: Efficient Diffusion Language Modeling with a Hybrid State-Space Backbone

**arXiv**: [2612.36106](https://arxiv.org/abs/2612.36106) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, diffusion-language-model, state-space-model, hybrid-architecture, kv-cache, Mila | **Categories**: cs.AI | **Pages**: 28

**Authors**: Vaibhav Singh; Pierre-André Noël; Torsten Scholak; Eugene Belilovsky; Oleksiy Ostapenko

**Affiliation**: Mila; Concordia University; ServiceNow Research; Cohere; LawZero

**Abstract**

> Masked diffusion language models (MDLMs) can generate many tokens in parallel yet their decoding throughput is still limited. Vanilla MDLMs denoise the whole sequence at every step precluding the use of exact KV-cache. Block diffusion language models (BDLMs) enable exact caching but with full attention cache memory grows linearly with sequence length, thus limiting throughput. We present DiffuMamba-H-8B, a hybrid BDLM trained from scratch that combines state-space and attention layers to address both limitations without sacrificing quality. Most layers maintain a fixed-size recurrent state, and the training objective supervises all blocks in a single forward pass. Under a common evaluation protocol, DiffuMamba-H-8B outperforms LLaDA-8B-Base on most benchmarks using fewer than half as many training tokens. After supervised fine-tuning, it surpasses LLaDA-8B-Instruct on all instruction-following, math, and code benchmarks. As generation length increases, DiffuMamba-H-8B sustains high throughput, while full-attention diffusion models experience substantial slowdowns or run out of memory. With confidence-based parallel decoding at the same confidence threshold it answers GSM8K $4.8\times$ faster than LLaDA-8B and $2.5\times$ faster than LLaDA with the Fast-dLLM cache, while being more accurate than both. These results show that hybrid block diffusion is a practical path to fast, exact-cache diffusion language models.

**Key findings**

- **Finding**: DiffuMamba-H-8B 由 26 层双向 Mamba-2 与 6 层分组查询注意力交错组成，在统一评测协议下用不到 LLaDA-8B-Base 一半的训练 token 就在多数基准上胜出；相同置信阈值下 GSM8K 解码比 LLaDA-8B 快 4.8 倍、比带 Fast-dLLM 缓存的 LLaDA 快 2.5 倍且更准确。
- **Inference**: 块扩散提供精确缓存，而状态空间层保持固定大小循环状态，因此生成长度增长时吞吐不随缓存线性退化，避免了全注意力扩散模型的长序列瓶颈。
- **Recommendation**: 需要长序列并行解码的团队可优先测试混合 SSM-注意力块扩散骨干，并在相同置信阈值下对比吞吐—精度曲线而非只看单步延迟。

**Key figures**

*Framework - DiffuMamba-H-8B decodes faster, more accurately and with less memory than diffusion baselines (batch 1, one H100, bf16; settings in Table 3). (a) GSM8K accuracy against throughput, one token*

![DiffuMamba-H-8B: Efficient Diffusion Language Modeling with a Hybrid State-Space Backbone - framework](res/2612.36106_framework.png)

*Result - Architecture of DiffuMamba-H-8B. (a) 6 grouped-query attention layers (0, 6, 12, 18, 24, 30) among 26 bidirectional Mamba-2 [13] layers. (b) Every layer is a pre-norm residual block whose mi*

![DiffuMamba-H-8B: Efficient Diffusion Language Modeling with a Hybrid State-Space Backbone - result](res/2612.36106_result.png)

**Why this ranks #3**: 用 26 层双向 Mamba-2 与 6 层分组查询注意力构成混合块扩散语言模型，训练目标单次前向监督所有块，兼顾精确 KV 缓存与固定大小循环状态；8B 模型以不到一半训练 token 在多数基准上超过 LLaDA-8B-Base，GSM8K 并行解码比 LLaDA-8B 快 4.8 倍、比带 Fast-dLLM 缓存的 LLaDA 快 2.5 倍。

---

### 4. Polyphase Looped Language Models

**arXiv**: [2612.39608](https://arxiv.org/abs/2612.39608) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, looped-language-model, latent-distribution, architecture, pretraining, Georgia Institute of Technology | **Categories**: cs.CL | **Pages**: 28

**Authors**: Zekun Wang; Shijie Geng; Huiyuan Chen; Chuanneng Sun; Zekai Wang; Yingqiang Ge

**Affiliation**: Georgia Institute of Technology; Rutgers University; Case Western Reserve University; Massachusetts Institute of Technology

**Abstract**

> A language model can be viewed as a latent-variable model that infers a latent state from the context and decodes the next token from it. Looped language models use looping as an inductive bias for this inference. They apply one block of layers to the latent state repeatedly, so that the state converges before the next token is decoded, in the hope of better reasoning. No matter how many rounds the loop runs, the state it converges to is a point estimate of the latent state. People, in contrast, are thought to hold a distribution over explanations of what they observe rather than a single explanation, and to judge from a few samples of it. Inspired by this, we estimate the distribution of the latent state. Sampling the latent state directly is costly, since each sample needs a run of the loop of its own. A polyphase looped language model instead parameterizes a neighborhood of the state that its loop has reached with a sinusoidal embedding of a phase, and computes $K$ states in this neighborhood side by side in one forward pass. It predicts with the average of their next-token distributions and is trained on the negative log-likelihood of this average. From 140M to 1.3B parameters, polyphase models reach a lower validation loss and a higher LAMBADA accuracy and CORE than the looped language model Parcae with the same parameters and training tokens, and their training remains stable without any of the techniques that prior looped language models rely on. A model that decodes one state under the same training is comparable to Parcae. Polyphase models also reach the final loss of Parcae with fewer training tokens and generate tokens faster. Directly after pretraining, they score higher than Parcae on ARC, HellaSwag, PIQA and BBH at every size. After the same post-training on math problems, they solve more problems of GSM8K and MATH-500 at 370M parameters and above.

**Key findings**

- **Finding**: 在 140M 到 1.3B 参数、与 Parcae 相同数据和训练 token 的条件下，polyphase 模型验证损失更低、LAMBADA 准确率与 CORE 更高，且无需先前循环语言模型依赖的稳定技巧；预训练后即在 ARC、HellaSwag、PIQA、BBH 上高于 Parcae，370M 及以上在 GSM8K 与 MATH-500 解出更多题。
- **Inference**: 用相移嵌入在单次前向并行采样多个隐状态并平均其输出分布，比单点收敛更能逼近隐状态后验，且并行计算避免了逐样本循环的开销。
- **Recommendation**: 研究循环/深度递归架构时，可把多相采样作为廉价分布化近似替代多次前向采样，并优先在 140M–1.3B 规模用 Parcae 对照验证。

**Key figures**

*Framework - A point estimate and 𝐾states under one distribution 𝑝(ℎ| 𝑥) of the latent state, which both panels draw as a surface over two dimensions of the latent state and, below it, as a curve over on*

![Polyphase Looped Language Models - framework](res/2612.39608_framework.png)

*Result - The architecture of a polyphase looped language model. The prelude maps the tokens 𝑥 to embeddings 𝑒, and the loop block 𝐹runs 𝑅rounds. The state ℎ(𝑅) is copied 𝐾times, and each copy is shif*

![Polyphase Looped Language Models - result](res/2612.39608_result.png)

**Why this ranks #4**: 把循环语言模型从点估计扩展为隐状态分布估计：一次前向并行计算 K 个带相位的邻域状态并平均其下一 token 分布。140M 到 1.3B 参数上验证损失、LAMBADA 与 CORE 均优于同规模同 token 的 Parcae，训练稳定无需额外稳定技巧，且在 ARC、HellaSwag、PIQA、BBH 上全面更高。

---

### 5. HyLin: Modality-Aware Hybrid Attention for Efficient Long-Context Vision-Language Models

**arXiv**: [2612.41283](https://arxiv.org/abs/2612.41283) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, vision-language-model, hybrid-attention, long-context, inference-efficiency, Institute of Automation | **Categories**: cs.AI | **Pages**: 28

**Authors**: Xuerui Qiu; FangZhi Zhong; Shaowei Gu; Jianing Liu; JiaKui Hu; Jiabo Tong; Anjie Hu; Yitong Duan; Bo XU; Guoqi Li

**Affiliation**: Institute of Automation, Chinese Academy of Sciences; School of Future Technology, University of Chinese Academy of Sciences; Zhongguancun Academy; Peking University; Beihang University

**Abstract**

> While large vision-language models scale to ultra-long sequences, the quadratic complexity of softmax attention becomes a severe bottleneck for both multimodal understanding and video generation. Existing inter-layer hybrids retain expensive full-attention layers, uniform intra-layer hybrids ignore modality-specific structure, and sparse video methods often preserve the full KV cache. We argue that efficient attention must combine global context compression with exact token-level retrieval. Our analysis reveals substantial heterogeneity across modalities, heads, and depth: visual rows are often diffuse and compressible, whereas text rows motivate exact token-level retrieval, and heterogeneous cross-modal mass makes universal replacement unsafe. We therefore propose HyLin, a Hybrid Linear architecture centered on a modality-routed hybrid attention module, HLWA. In replaceable VLM layers, HLWA routes visual queries through a constant-state global Linear Attention stream and applies causal softmax attention over the full text prefix, and then restores multimodal row order. Theory-guided calibration and downstream sensitivity identify high-risk layers, with 25% retained as full attention. A four-stage curriculum performs operator alignment, layer selection, vision-language distillation, and supervised fine-tuning. For video DiTs, we instantiate the principle of combining global compression with exact retrieval with a distinct bidirectional operator. HyLin-7B closely tracks its full-attention teacher on numerous benchmarks while delivering $2.1\times$ prefill and $3.6\times$ decode speedup together with $3.4\times$ memory reduction at 64K tokens; the video-DiT variant accelerates HunyuanVideo-13B by $1.94\times$ with competitive VBench quality.

**Key findings**

- **Finding**: HyLin-7B 在 64K token 下相对全注意力教师取得 2.1 倍预填充、3.6 倍解码加速与 3.4 倍显存降低，仅保留 25% 层为全注意力；双向视频 DiT 变体使 HunyuanVideo-13B 加速 1.94 倍且 VBench 质量有竞争力。
- **Inference**: 视觉行注意力弥散可压缩而文本行需要精确检索，跨模态注意力质量分布异质，因此统一替换全注意力不安全，必须在模态、头和层三个维度做混合路由。
- **Recommendation**: 长上下文 VLM 压缩注意力时保留文本全注意力和少量高风险全注意力层，对视觉查询使用固定状态线性流，并先用敏感度校准选层再做蒸馏与 SFT。

**Key figures**

*Framework - VLM benchmark comparisons.*

![HyLin: Modality-Aware Hybrid Attention for Efficient Long-Context Vision-Language Models - framework](res/2612.41283_framework.png)

*Result - Overview of HYLIN. (a) Heterogeneous visual, textual, and cross-modal attention patterns motivate modality- and layer-aware routing. (b) Shared QKV projections and mRoPE feed visual Gated De*

![HyLin: Modality-Aware Hybrid Attention for Efficient Long-Context Vision-Language Models - result](res/2612.41283_result.png)

**Why this ranks #5**: 按模态路由的混合线性注意力 HLWA：视觉查询走固定状态线性注意力流，文本查询保留精确因果 softmax 注意力；按理论与下游敏感度仅保留 25% 的全注意力层。HyLin-7B 在 64K token 上实现 2.1 倍预填充、3.6 倍解码加速和 3.4 倍显存降低，视频 DiT 变体让 HunyuanVideo-13B 加速 1.94 倍。

---

### 6. AwSAM: One-Shot Vocabulary-Free Segmentation of Anything with SAM-3

**arXiv**: [2612.33114](https://arxiv.org/abs/2612.33114) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, few-shot-segmentation, sam-3, vocabulary-free, test-time-optimization, Civil and Environmental Engineering | **Categories**: cs.CV | **Pages**: 51

**Authors**: Deepank Kumar Singh; Anurag Nihal; Vedhus Hoskere

**Affiliation**: Department of Civil and Environmental Engineering, University of Houston

**Abstract**

> Promptable vision foundation models (VFMs) such as SAM-3 can segment targets from text or geometric prompts, but each input creates distinct limitations for domain-specific applications. Text prompts fail for concepts outside the model's learned semantic space, while geometric prompts incorporating points and boxes require specifying the target in every query image. Few-shot semantic segmentation (FSS) addresses this challenge by specifying a novel category at inference from a small set of annotated support examples. Existing FSS methods follow one of two routes: (i) converting support examples into geometric prompts by matching support and query patch features in a frozen VFM, which improves generalization but underperforms on fine-grained targets due to coarse patch features; or (ii) learning an explicit concept representation through meta-learning on base classes, tens of labeled images, or learned text-token conditioning, which improves performance but limits cross-domain generalization. We therefore ask whether a single annotated example can define a transferable concept directly, without meta-learning, additional annotated data, or a class name. We show that a frozen SAM-3 can hold such a concept in its prompt space, a shared token sequence into which its text, geometric, and visual-exemplar encoders write. Fitting concept tokens in this space bypasses the text encoder entirely, and thus the language prior that limits generalization. We introduce AwSAM, a vocabulary-free FSS framework that fits a set of concept tokens from a single annotated example by test-time optimization. We further study external localization cues by pairing the fitted tokens with point prompts from a simple closed-form discriminant on VFM features. AwSAM sets a new state-of-the-art in one-shot vocabulary-free FSS across 12 diverse benchmarks, outperforming the strongest prior method by 11.3 mIoU.

**Key findings**

- **Finding**: AwSAM 仅用单个带标注样本在冻结 SAM-3 的共享提示空间测试时拟合概念 token，在覆盖自然物体、物体部件与跨域目标的 12 个基准上取得 one-shot 无词表 FSS 新 SOTA，比最强先前方法高 11.3 mIoU（对 INSID3 为 +11.33 mIoU）。
- **Inference**: 由于文本编码器的语言先验限制跨域泛化，而 SAM-3 的提示空间本身可容纳概念，直接在提示空间拟合 token 比元学习或额外标注更可迁移。
- **Recommendation**: 做少样本分割时优先尝试在冻结 SAM-3 提示空间拟合概念 token，并用基于 VFM 特征的闭式判别点提示作为可选定位补充。

**Key figures**

*Framework - One exemplar, any concept. Given a single support Example, AwSAM segments the same concept in new images across natural, part and cross-domain benchmarks. AwSAM outper- forms prior SOTA meth*

![AwSAM: One-Shot Vocabulary-Free Segmentation of Anything with SAM-3 - framework](res/2612.33114_framework.png)

*Result - Overview of AwSAM. We perform few-shot segmentation via two complementary branches. The Concept Branch fits two sets of prompt tokens through frozen SAM 3 to repro- duce the support mask: sc*

![AwSAM: One-Shot Vocabulary-Free Segmentation of Anything with SAM-3 - result](res/2612.33114_result.png)

**Why this ranks #6**: 在冻结 SAM-3 的原生提示空间中用测试时优化拟合概念 token，完全绕过文本编码器及其语言先验，实现单样本、无词表的少样本语义分割；在 12 个自然、部件与跨域基准上刷新 SOTA，比最强先前方法高 11.3 mIoU。

---

### 7. BlackHoleMerge: Content-Adaptive Visual Token Compression from Within Document Parsing VLMs

**arXiv**: [2612.33950](https://arxiv.org/abs/2612.33950) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, visual-token-compression, document-parsing, mllm-efficiency, ocr, Baidu | **Categories**: cs.CV | **Pages**: 28

**Authors**: Mengyu Wu; Cheng Cui; Ting Sun; Suyin Liang; Yi Liu

**Affiliation**: Baidu Inc.

**Abstract**

> High-resolution document parsing VLMs typically encode thousands of visual tokens per page, yet the content of a document page is highly non-uniform: text, formulas, and tables carry most of the semantic information, while blank margins and background regions occupy large portions of the page. Existing compression strategies -- fixed downsampling, token pruning, and fixed-ratio merging -- either overlook this density heterogeneity or discard tokens outright, making it hard to reach high compression rates without degrading fine-grained OCR performance. We propose BlackHoleMerge, a training-based, content-adaptive method for visual-token compression in document parsing VLMs. Our approach stems from a simple observation: a pretrained document parsing VLM already embeds an annotation-free density signal within its own internal representations -- the L2 norm of its ViT Key (K) vectors -- which reflects the text and structural density of each page region. BlackHoleMerge translates this intrinsic signal directly into compression decisions inside the visual encoder. It preserves text- and structure-dense regions at fine granularity, while folding blank and redundant regions into these informative tokens so that information is compressed rather than discarded. We then train the model to adapt to the resulting shortened visual sequences. As a result, the model dynamically reallocates its visual budget according to document density, requiring neither external detectors nor predefined compression ratios. We validate BlackHoleMerge on multiple end-to-end OCR backbones: on OmniDocBench v1.6, it achieves almost 70% average visual-token compression while maintaining nearly lossless parsing accuracy relative to the uncompressed models.

**Key findings**

- **Finding**: BlackHoleMerge 在 OmniDocBench v1.6 上对 PaddleOCR-VL-1.6、dots.ocr、MinerU2-VLM 等多个端到端 OCR 骨干实现近 70% 平均视觉 token 压缩（正文报告移除 63–73% token），而解析精度相对未压缩模型接近无损。
- **Inference**: 预训练文档 VLM 的 ViT Key 向量 L2 范数天然编码页面区域的文本与结构密度，因此可无需外部检测器或预设压缩比就实现内容自适应压缩。
- **Recommendation**: 高分辨率文档解析场景可把 Key 范数密度信号接入视觉编码器做合并决策，并在压缩后对模型做针对性训练适配短视觉序列。

**Key figures**

*Framework - Overview of BlackHoleMerge. Left: quality–efficiency frontier; colored paths walk each host (blue PaddleOCR-VL-1.6, green dots.ocr, red MinerU2-VLM) through SFT →RL →post-SFT, in-marker lab*

![BlackHoleMerge: Content-Adaptive Visual Token Compression from Within Document Parsing VLMs - framework](res/2612.33950_framework.png)

*Result - BlackHoleMerge. Left: where existing parsers reduce tokens versus BlackHoleMerge, inside the encoder. Top right: inference: the merge head splits tokens by density at layer ℓand routes abso*

![BlackHoleMerge: Content-Adaptive Visual Token Compression from Within Document Parsing VLMs - result](res/2612.33950_result.png)

**Why this ranks #7**: 利用文档解析 VLM 自身 ViT Key 向量 L2 范数作为无标注的内容密度信号，在视觉编码器内自适应决定合并粒度：文本框密集区细粒度保留，空白区折叠进信息 token 而非直接丢弃；在 OmniDocBench v1.6 上实现近 70% 视觉 token 压缩且解析精度接近无损。

---

### 8. HI-OPD: Hindsight-Informed On-Policy Distillation for Long-Horizon LLM Agent

**arXiv**: [2612.37194](https://arxiv.org/abs/2612.37194) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, on-policy-distillation, llm-agent, long-horizon, teacher-student, Shandong University | **Categories**: cs.AI, cs.LG | **Pages**: 14

**Authors**: Yufei Chen; Yukun Zhao; Lingyong Yan; Shuaiqiang Wang; Dawei Yin; Pengjie Ren; Zhumin Chen; Maarten de Rijke; Zhaochun Ren

**Affiliation**: Shandong University; Shandong Academy of Artificial Intelligence; Baidu; Shandong Provincial Key Laboratory of Computing-Network Integration, Shandong University; Qingdao Key Laboratory of Trustworthy Artificial Intelligence, Shandong University

**Abstract**

> On long-horizon tasks, large language model (LLM) agents solve complex workflows across many turns, but high inference latency and cost motivate transferring this capability from large models to smaller models. On-policy distillation (OPD) performs well in this setting by feeding a student's context to a teacher for dense token-level supervision. OPD faces two limitations: (i) unconditional alignment with the teacher restricts exploration and copies redundant habits; and (ii) forward teacher distributions from the student's partial context can be inaccurate and propagate errors during on-policy training. To address both issues, we propose hindsight-informed on-policy distillation (HI-OPD), which pairs standard OPD supervision as an imitation term with calibrated turn-level hindsight credit from the teacher based on the complete trajectory and outcome as a progress term and balances them through a dynamic imitation weight. In the early stage of training, the imitation term dominates so the student improves by imitating the teacher; as the student grows stronger and samples effective actions more frequently, the imitation weight reduces imitation and the progress term takes the lead. Building on the more reliable supervision provided by the teacher from complete trajectory information, the dynamic imitation weight of HI-OPD improves the student's basic capability while preserving its own exploration space. Across Qwen3-0.6B, 1.7B, and 4B on ALFWorld, WebShop, and ScienceWorld, HI-OPD outperforms reinforcement learning (RL) and OPD baselines overall and surpasses the 30B teacher across all three benchmarks at 4B. Ablations and analyses further verify its effectiveness.

**Key findings**

- **Finding**: 在 ALFWorld、WebShop、ScienceWorld 三个长程任务环境上，HI-OPD 将 Qwen3-30B-A3B 教师蒸馏到 Qwen3-0.6B、1.7B、4B 学生，整体优于 RL 与 OPD 基线，且 4B 学生在三个基准上全部超过 30B 教师。
- **Inference**: 标准 OPD 无条件对齐教师会压制探索并复制冗余习惯，而教师基于完整轨迹的事后信用更可靠，动态衰减模仿权重可在保留学生探索空间的同时提升其基础能力。
- **Recommendation**: 做长程 agent 蒸馏时除逐 token 模仿外加入回合级事后进展项，并让模仿权重随学生变强而下降、由进展项主导后期训练。

**Key figures**

*Framework - Two limitations of on-policy distillation (OPD) on long-*

![HI-OPD: Hindsight-Informed On-Policy Distillation for Long-Horizon LLM Agent - framework](res/2612.37194_framework.png)

*Result - Overview of HI-OPD. The teacher supervises trajectories sampled by the student in two ways. Before each token, it provides a*

![HI-OPD: Hindsight-Informed On-Policy Distillation for Long-Horizon LLM Agent - result](res/2612.37194_result.png)

**Why this ranks #8**: 针对长程 LLM agent 的在策略蒸馏，把标准 OPD 作为模仿项，加上教师基于完整轨迹与结果校准的回合级事后信用作为进展项，并用动态模仿权重平衡。在 ALFWorld、WebShop、ScienceWorld 上把 Qwen3-30B-A3B 蒸馏到 0.6B/1.7B/4B，整体超过 RL 与 OPD 基线，4B 学生三个基准均超过 30B 教师。

---

### 9. Two-pass Trajectory Calibration for Post-training Quantization

**arXiv**: [2612.37417](https://arxiv.org/abs/2612.37417) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, post-training-quantization, codebook, gptq, perplexity, University of Oslo | **Categories**: cs.LG | **Pages**: 42

**Authors**: Josep Peiró Ramos; Ola Karlstad; Adrian Duric; Christina Runkel; Ali Ramezani-Kebrya

**Affiliation**: University of Oslo, Integreat – Norwegian Centre for Knowledge-driven Machine Learning, TRUST – The Norwegian Centre for Trustworthy AI

**Abstract**

> In post-training quantization (PTQ), learned per-row codebooks are typically fitted once on the weights where an error compensation engine such as GPTQ or LDLQ starts from. The engine, however, does not round those weights: after each column is rounded, the remaining columns are updated to compensate for its rounding error. By the time a later column is rounded, its values have therefore already been shifted by the compensation from every column rounded before it. We call this sequence of shifted values the layer's trajectory. We propose 2-Pass Trajectory Calibration (2PTC), a drop-in correction for the mismatch between the static weights a codebook is fit on and the shifted trajectory the engine actually rounds: run the engine once to record the trajectory, refit the codebook on it, and rerun the same engine on the same starting weights with the refitted grid. 2PTC stores a single codebook of the same memory size and leaves inference unchanged; it only costs one additional offline pass. A per-layer decision rule keeps the refitted codebook only if it lowers the layer's output error. Across six open LLMs and two compensation engines, on top of QEP inter-layer correction, per-channel 2PTC lowers perplexity at every bit-width with GPTQ and at 2 and 3 bits with LDLQ. The gains are largest at 2 bits: WikiText-2 perplexity decreases in 36 of 36 paired runs, by 15.5% on average with GPTQ and 5.7% with LDLQ, and average zero-shot accuracy improves by up to 9.4 points. The code is available at https://github.com/JosepPeiro/2PTC.

**Key findings**

- **Finding**: 在六种开源 LLM 与两种误差补偿引擎上，2-bit 每通道设置下 2PTC 在 36/36 组配对运行中降低 WikiText-2 困惑度，平均降幅 GPTQ 为 15.5%、LDLQ 为 5.7%，零样本平均准确率最高提升 9.4 点；逐层判定规则在 99.4% 的 31,248 层中降低了层误差。
- **Inference**: 码本在静态权重上拟合，但补偿引擎按列舍入并持续更新后续列，导致被舍入值与拟合权重错位，因此在真实轨迹上重拟合网格才能对齐。
- **Recommendation**: 使用 GPTQ/LDLQ 类 PTQ 时可直接加一次记录轨迹的离线前向并在其上重拟合码本，保留同尺寸码本与零推理开销，且用逐层误差判定决定是否采用。

**Key figures**

*Framework - The 2-bit regime, per model (per- channel, WikiText-2 perplexity, mean of 3 seeds, log scale). Within each engine lane, replacing the uniform grid with a learned codebook lowers perplexity b*

![Two-pass Trajectory Calibration for Post-training Quantization - framework](res/2612.37417_framework.png)

*Result - The two-pass pipeline. Pass 1 records the trajectory W + produced by the engine and discards its quantized output. The grid is refitted on W +. Pass 2 restarts from the same starting weights*

![Two-pass Trajectory Calibration for Post-training Quantization - result](res/2612.37417_result.png)

**Why this ranks #9**: 针对 GPTQ/LDLQ 等误差补偿引擎实际舍入的轨迹与静态拟合码本不匹配的问题，先跑一遍引擎记录轨迹、在轨迹上重拟合码本再重跑；存储与推理不变，仅多一次离线计算。2-bit 下 WikiText-2 困惑度在 36/36 组配对运行中下降，平均降幅 GPTQ 15.5%、LDLQ 5.7%，零样本准确率最高提升 9.4 点。

---

### 10. BatonKV: Full-FOV Visual KV Group Selection for Unseen Multi-Turn Queries in Vision-Language Models

**arXiv**: [2612.39449](https://arxiv.org/abs/2612.39449) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, kv-cache-compression, vision-language-model, gqa, multi-turn, Embodied Intelligence Robotics Institute | **Categories**: cs.AI, cs.CV | **Pages**: 33

**Authors**: Xiyao Wang; Peijiang Yuan; Haoran Wang; Feng Su

**Affiliation**: Embodied Intelligence Robotics Institute, Beihang University

**Abstract**

> Compressing a vision-language model's visual key-value (KV) cache before subsequent questions arrive can discard fine-grained details needed in later turns. BatonKV allocates visual KV along the grouped-query attention (GQA) head dimension: a static binary mask retains every visual position on selected KV groups and four uniform spatial anchors on remaining groups, keeping all text KV intact with zero online selection overhead. To select groups offline from 24 GUI and 24 document answer-only probes, we analyze pre-softmax (1-m) sensitivity attenuation in GQA group sums, avoid it via post-softmax interpolation, and decompose deployment binarization cost into continuous loss plus hard Top-K projection error. On Qwen3-VL-32B-Instruct under a unified four-task unseen-query follow-up average, BatonKV attains 83.23 (two-round reference) and 83.75 (one-round primary) versus 83.78 for Full KV at 25% groups (~25.5% visual KV), beating Task-KV (+49.30 pp), KVzip (+35.83 pp), Ada-KV (+24.01 pp), official SynthDoG-1000 SparseMM (+14.71 pp), and DuoAttention-Text (+8.40 pp). At 15% groups (77/512), BatonKV reaches 81.42 (82.06 joint one-round), surpassing our fast zero-gradient variant (BatonKV-AttnMass) by +4.75 pp on 32B and +18.01 pp on 8B (p=0.0001). Across 12 masks on 80 GUI and 100 strictly disjoint OCR pairs, counterfactual transplantation predicts held-out 15% Macro-4 (r=0.901, p=0.0005) and out-of-distribution OSWorld-G (r=0.934). Under strict per-image physical INT8 <=-byte budgets (0/350 violations), reallocating saved cache to higher resolution boosts 32B grounding by +28.5 pp on OSWorld-G and +50.0 pp on ScreenSpot-Pro (p=0.0001), while gains narrow on coarse semantic benchmarks and hybrid architectures.

**Key findings**

- **Finding**: 在 Qwen3-VL-32B-Instruct 四任务未见查询随访均值上，BatonKV 用 25% 组（约 25.5% 视觉 KV）取得 83.75，接近全 KV 的 83.78，同时比 Task-KV 高 49.30 个百分点、KVzip 高 35.83、Ada-KV 高 24.01；15% 组（77/512）仍达 81.42。
- **Inference**: 预压缩视觉 KV 会丢失后续轮次细粒度细节，而按 GQA 组维度离线选择并用静态掩码可避免在线选择开销与空间驱逐的失效。
- **Recommendation**: 多轮 VLM 的视觉 KV 预算有限时，可离线用少量 GUI/文档探针选组并保留文本 KV 与少量空间锚点，再把省下的缓存重分配给更高图像分辨率。

**Key figures**

*Result - visualizes why spatial eviction fails under unseen follow-up queries at a matched 25% visual KV budget on a mobile GUI screen (ScreenSpot: Turn-1 “Try It Free” →unseen Turn-2 “Search Bar”) and*

![BatonKV: Full-FOV Visual KV Group Selection for Unseen Multi-Turn Queries in Vision-Language Models - result](res/2612.39449_result.png)

**Why this ranks #10**: 在 GQA 头上做离线静态二叉掩码分配视觉 KV：选定组保留全部视觉位置，其余组保留 4 个均匀空间锚点，文本 KV 完整保留且在线零选择开销；在 Qwen3-VL-32B-Instruct 未见查询多轮评测中，25% 组（约 25.5% 视觉 KV）达 83.75 对全 KV 的 83.78，并大幅领先 Task-KV、KVzip 等基线。

---

### 11. Agent-Venus: Advancing the Capability-Safety Frontier in Efficient Agentic Intelligence

**arXiv**: [2612.39625](https://arxiv.org/abs/2612.39625) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, mixture-of-experts, agentic-intelligence, safety-alignment, long-context, Venus Team | **Categories**: cs.AI, cs.CL | **Pages**: 35

**Authors**: Venus Team; Weizhi Chen; Sunhao Dai; Yong Deng; Jigang Ding; Changlong Gao; Xuanang Gao; Zhangxuan Gu; Yuan Guo; Weitong Huang; Jianrong Jiang; Runze Li

**Affiliation**: Venus Team, Ant Group

**Abstract**

> As LLM-based agents take on long-horizon tasks in real-world environments, advancing the capability-safety frontier at compact model scales remains challenging. Stronger competence does not ensure safe execution, while safety alignment often incurs a safety tax of over-refusal and capability regressions. We introduce Agent-Venus, a family of intrinsically safe Mixture-of-Experts agents (Agent-Venus-125BA6B and Agent-Venus-35BA3B) spanning diverse agentic domains alongside corresponding execution and content safety. For capability construction, a tri-engine recursive self-improvement loop uses recurring failures and costly successes to co-evolve verifiable environments, execution harnesses, and process-audited supervision. On the same executable environments, counterfactual controls over intent, evidence, and permission under a unified safety taxonomy train agents to enforce risk and authorization boundaries while completing safe work. We consolidate these signals through three-stage post-training combining early safety exposure, turn-level loss masking, and compact safety annealing, supported by a 256K-context multimodal stack on domestic AI accelerators. Across 20 capability benchmarks, Agent-Venus-125BA6B outperforms all evaluated baselines on 18 with 6B active parameters while cutting generated tokens on 12 of 16 matched-harness benchmarks versus its backbone (up to 61.7%). On safety, both Agent-Venus models outperform all evaluated baselines on the 10-benchmark agentic behavioral safety aggregate while preserving high task utility, and lead all evaluated open-weight models on our locally reproduced Artificial Analysis Safety Index v1.

**Key findings**

- **Finding**: Agent-Venus-125BA6B 以 6B 激活参数在 20 个能力基准中的 18 个超过所有评估基线，并在 12/16 个匹配测试框架的基准上较其基座减少生成 token，最高降幅 61.7%；两个型号在 10 基准 agentic 行为安全聚合上均优于所有基线。
- **Inference**: 能力提升不自动带来安全执行，而安全对齐常收过度拒答税，因此需要在同一可执行环境上做意图/证据/权限的反事实对照训练，并以三阶段后训练集中注入安全信号。
- **Recommendation**: 构建小规模 agent 模型时可将可执行环境、执行框架与过程审计监督协同迭代，并在早期安全暴露、回合级损失掩码与安全退火三阶段中平衡能力与安全。

**Key figures**

*Result - The Agent-Venus tri-engine flywheel. The agent must update the overdue ticket and report the new status of a linked record. Solid arrows trace one round of data collection and training. Dashe*

![Agent-Venus: Advancing the Capability-Safety Frontier in Efficient Agentic Intelligence - result](res/2612.39625_result.png)

**Why this ranks #11**: 推出内在安全 MoE 智能体家族 125B 总参/6B 激活与 35B 总参/3B 激活，配三引擎递归自我改进与意图/证据/权限反事实安全训练，支持 256K 上下文多模态栈；在 20 个能力基准中 18 个最佳，12/16 匹配基座基准生成 token 最多减少 61.7%，并在 10 基准行为安全聚合上领先。

---

### 12. CCV: Compositional Consensus Verification for Multimodal Geometry Reasoning

**arXiv**: [2612.40941](https://arxiv.org/abs/2612.40941) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, test-time-verification, multimodal-reasoning, consensus, geometry, State Key Laboratory of Human-Machine | **Categories**: cs.AI | **Pages**: 20

**Authors**: ShaoWei Huang; Yuting Yu; Zefei Gao; Ziyu Yang; Hao Yang; Yu Guo

**Affiliation**: State Key Laboratory of Human-Machine Hybrid Augmented Intelligence, and Institute of Artificial Intelligence and Robotics, Xi'an Jiaotong University; School of Software and Microelectronics, Peking University

**Abstract**

> Multimodal geometry reasoning requires models to jointly perceive diagrams and perform symbolic derivations. Test-time verification methods such as majority voting assume voter errors are roughly independent, but in geometry this assumption breaks down: all candidates perceive the same diagram, so perceptual biases cascade into correlated errors that produce confident but wrong consensus. We introduce SKETCH, a format that decomposes each candidate into a neural pathway (the model's stated answer, or claim) and a symbolic pathway (visual grounding -> typed DSL -> deterministic execution). The two pathways are decoded in the same rollout and are positively correlated, yet their agreement is strongly diagnostic: on our main model, a candidate's claim matches its execution about four times as often when the execution is correct as when it is wrong. Our method, Compositional Consensus Verification (CCV), gates consensus on this cross-channel agreement, so each concordant vote is far more precise than a raw majority vote. Given a pool of SKETCH candidates from a LoRA-tuned generator, CCV needs no external scorer and no additional model calls. Across four geometry evaluation sets, CCV reaches 81.0% accuracy, +10.4 pp over majority voting. Seven non-compositional baselines, including trained PRMs, cluster at 70-71%, while compositional cross-layer signals reach 79-81%.

**Key findings**

- **Finding**: 在四个几何评测集上，CCV 对同一 rollout 池的 K=16 个 SKETCH 候选按“陈述答案与符号执行一致”门控共识，达到 81.0% 准确率，比多数投票高 10.4 个百分点；七种非组合式基线（含训练过的 PRM）聚集在 70–71%，且 9B VLM 的格式合规率超过 99.9%。
- **Inference**: 所有候选看到同一张图，感知偏差会级联成相关错误，因此跨通道（神经通路与符号执行通路）一致度比投票数量更能区分正确候选。
- **Recommendation**: 在图文几何或可符号化推理任务上，让同一推理模型同时输出可执行符号程序与答案，并用两者一致性做测试时验证，可免去外部打分器与额外模型调用。

**Key figures**

*Framework - Method overview. Each of the K=16 candidates writes a SKETCH (visual grounding facts and a typed DSL program) and then states its answer (claim); an external interpreter executes the DSL (ex*

![CCV: Compositional Consensus Verification for Multimodal Geometry Reasoning - framework](res/2612.40941_framework.png)

*Result - Cross-channel precision filtering. Left: κ-gating keeps 80.2% of correct executions but only 19.2% of wrong ones on Qwen3.5-9B (64.6% vs. 21.8% on Gemma4-E4B), raising the share of correct e*

![CCV: Compositional Consensus Verification for Multimodal Geometry Reasoning - result](res/2612.40941_result.png)

**Why this ranks #12**: 指出几何多模态推理中多数投票的选民错误相关，导致自信但错误的共识；提出 SKETCH 格式把候选拆成模型陈述答案与“视觉定位→类型化 DSL→确定性执行”的符号通路，仅当跨通道一致时才计入共识。四个几何评测集上达 81.0%，比多数投票高 10.4 个百分点，无需外部打分器或额外模型调用。

---

### 13. Task Identity Lives in a Subspace: Parameter-Free Routing and Geometry-Managed Expert Allocation for Continual Learning of Language Models

**arXiv**: [2612.34486](https://arxiv.org/abs/2612.34486) | **Score**: 7.4 (relevance 8 x 0.7 + quality 6 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, continual-learning, training-free-routing, subspace, lora-experts, King Abdullah University of Science and | **Categories**: cs.CL, cs.LG | **Pages**: 15

**Authors**: Yazan Alshoibi; Naeemullah Khan

**Affiliation**: King Abdullah University of Science and Technology (KAUST)

**Abstract**

> Continual learning with a frozen language model keeps one small adapter, or expert, per task, but at test time the model must pick the right expert without being told the task. Existing methods pick it with a trained router, which drifts as new tasks arrive and must itself be protected from forgetting. We show that this choice needs no training. On the hidden states of a frozen model, each task occupies its own low-rank subspace, and that subspace identifies the task far better than the task's mean, within two points of a classifier trained to predict the task. We route each test input to the task whose subspace fits it best, so the router has no trained parameters and a new task never changes how an earlier input scores against the earlier tasks. The same subspaces propose when a new task may share an existing expert, and two cheap checks decide whether it does: the tasks must use the same answers, and the expert must already help. We evaluate on the widely used 15-task benchmark of text classification, covering sentiment, topic, natural language inference, paraphrase, reading comprehension, word sense, and causal reasoning, where the model must generate the answer word. Without being told the task, the router picks the right expert for 98.3% of inputs, and the system reaches 82.3% average accuracy with 0.2 points of forgetting, or the same accuracy with 12 experts instead of 15 when tasks share, above every published result on this benchmark, including one that replays generated data of earlier tasks. These results show that task identity is already present in a frozen model's hidden states, so choosing an expert needs no training.

**Key findings**

- **Finding**: 在 15 任务文本分类基准上，纯无训练的子空间路由器为 98.3% 输入选对专家，系统达到 82.3% 平均准确率、遗忘仅 0.2 点，任务可共享时用 12 个专家即可持平 15 专家的准确率（rank-32 子空间单独即达 98.3%）。
- **Inference**: 每个任务在冻结模型隐状态中占据的低秩子空间具有天然的区分度，因此专家选择无需训练路由器，也不会随新任务到来而产生路由器遗忘漂移。
- **Recommendation**: 持续学习部署多个 LoRA 专家时，可用任务子空间做零参数路由，并用“答案是否相同/专家是否已有帮助”两项廉价检查决定是否共享专家。

**Key figures**

*Framework - Average accuracy against epochs per task, t5-large under the final settings, mean over the three or- ders. Dashed: published results, each at its own budget. Shaded: the budget of Table 2.*

![Task Identity Lives in a Subspace: Parameter-Free Routing and Geometry-Managed Expert Allocation for Continual Learning of Language Models - framework](res/2612.34486_framework.png)

*Result - Task identification accuracy, averaged over the 15 tasks, from frozen hidden states with the task name removed, mean over three seeds: (a) t5-large, (b) Qwen3.5-4B.*

![Task Identity Lives in a Subspace: Parameter-Free Routing and Geometry-Managed Expert Allocation for Continual Learning of Language Models - result](res/2612.34486_result.png)

**Why this ranks #13**: 发现冻结语言模型隐状态中每个任务占据低秩子空间且比任务均值更能识别任务：无需训练的路由器按子空间拟合选专家，新任务不改变旧任务打分。在 15 任务文本分类基准上路由选对专家 98.3%，平均准确率 82.3%、遗忘仅 0.2 点，任务共享时用 12 个专家即可持平 15 专家。

---

### 14. Equilibrium of Thoughts: Reasoning as Iterative Stabilization Under Adversarial Probing

**arXiv**: [2612.35826](https://arxiv.org/abs/2612.35826) | **Score**: 7.4 (relevance 8 x 0.7 + quality 6 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, reasoning, adversarial-critique, test-time-compute, self-refinement, Independent Researcher | **Categories**: cs.LG | **Pages**: 32

**Authors**: Ning Liu

**Affiliation**: Independent Researcher

**Abstract**

> Reasoning frameworks from Chain-of-Thought to Tree-of-Thoughts are constructive: they build an answer step by step, so a single early error cascades and is rarely caught. We propose Equilibrium of Thoughts (EoT), which reframes reasoning as stabilization under adversarial probing: generate an answer, attack it for the single strongest objection, revise if the attack lands, and repeat until the critic concedes. The accepted answer is the reasoning equilibrium, motivated by fixed-point, argumentation, and game-theoretic perspectives. Our central finding concerns who should attack. Self-critique helps, but the bottleneck is the critic. Holding the reasoner fixed and varying only the adversary, we show a strong cross-model critic gives the largest gains: it rescues a weak reasoner (+20 on AIME for a 32B model) and lets critic capability substitute for reasoner capability, while a same-family critic helps less, and of two equally accurate critics the one whose errors overlap less with the reasoner's helps more. This prompt-only recipe helps across math, science, code, and multi-hop QA, including benchmarks where multi-agent debate degrades accuracy, and with a self-critic it is statistically indistinguishable from debate at about 60% of its tokens. Finally, EoT wraps an initializer instead of replacing it: composed on Tree-of-Thoughts with the same critic, it reaches 93.3 on AIME-2024 (86.7 for ToT alone), at the cost of tree search. Adversarial critique thus complements constructive reasoning: the stronger the initializer, the higher EoT reaches.

**Key findings**

- **Finding**: 固定推理者只更换批评者时，强跨模型批评者为弱推理者带来最高 +20 分的 AIME 提升，同家族批评者收益较小；与 Tree-of-Thoughts 组合并在相同批评者下，EoT 在 AIME-2024 达 93.3（ToT 单用 86.7）；自批评 EoT 与辩论准确率相当但仅用约 60% token。
- **Inference**: 推理瓶颈在批评者而非推理者，且批评者的错误与推理者错误重叠越少收益越大，因此跨模型、能力互补的对手比自我批评更有价值。
- **Recommendation**: 在数学、科学、代码与多跳问答上可用提示级循环“生成—对抗批评—修订”替代多智能体辩论，并优先搭配不同模型家族的强批评者；也可叠加在树搜索等强初始化器之上。

**Key figures**

*Framework - Equilibrium of Thoughts (EoT) reframes reasoning as stabilization under cross-model adversarial attack. A reasoner produces an initial answer, a critic from a different model family attacks*

![Equilibrium of Thoughts: Reasoning as Iterative Stabilization Under Adversarial Probing - framework](res/2612.35826_framework.png)

*Result - Holding the reasoner fixed (Qwen3-235B) and varying only the critic. Within-family critics (grey region) barely move accuracy, whereas cross-family critics (red region) lift it, with the str*

![Equilibrium of Thoughts: Reasoning as Iterative Stabilization Under Adversarial Probing - result](res/2612.35826_result.png)

**Why this ranks #14**: 将推理重构为对抗性探测下的不动点稳定过程：生成答案、由批评者给出最强反驳、若成立则修订直至批评者让步。控制推理者不变仅换对手发现强跨模型批评者最有效：为 32B 模型在 AIME 上挽回 +20 分；与 Tree-of-Thoughts 组合后 AIME-2024 达 93.3（ToT 单用 86.7）。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- llm_mllm axis final count: 14
- Wild-cards in this axis: 0
- Figure assets: 2026-12-25/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-25_llm_mllm_entry.md`.
