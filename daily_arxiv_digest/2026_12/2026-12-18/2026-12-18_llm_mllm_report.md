# Mine Arxiv Daily Digest - 2026-12-18 (LLM 与多模态模型 Axis, 33 papers)

**Generated**: 2026-12-18 23:00 CST

**Source**: arXiv cs.CV, cs.CL, cs.AI, cs.LG, cs.RO, cs.SD, cs.IR, eess.AS, cs.SE, cs.HC submissions, listing day 2026-12-17 (announced 2026-12-18 01:00 UTC)

**Batch window**: 2026-12-11T19:00:00Z .. 2026-12-17T19:00:00Z（arXiv 公告批次窗口按 listing 日逐段相接：每段的起点是前一日的美东 14:00 截止时刻（EDT 为 18:00Z，EST 为 19:00Z），终点是当日同一时刻）

**Axis**: llm_mllm (33 papers, base 22, cap 35)

**Directions**: llm_mllm (33)

**Selection**: 33 papers ranked by relevance x quality, with 0 wild-card slots

**Day total**: 100 papers across 5 axes (target 100)

**Scope**: 语言模型与多模态模型的设计、推理、agent、效率、上下文与安全，含视频理解、GUI agent 与文档理解

**Wild-card**: 0 篇 —— llm_mllm 748 篇够格候选、rel≥8 共 40 篇都远超本轴 33 个席位，名额全部由同方向更靠前的论文占满，没有启用任何补位名额。

本轴 33 篇 vs 基准 22，超基准 11：llm_mllm 够格候选 748 篇、rel≥8 共 40 篇、rel≥9 共 6 篇（全部入选），名额由同方向更靠前的论文占满；多出的 11 个名额来自 aigc_3d（让 13 个）与 duplex_speech（让 5 个）——world_embodied 拿 7 个、本轴拿 11 个，全轴没有 rel≥9 落选，未撞到轴上限 35。

---

## LLM 与多模态模型（架构 / 推理 / agent / 效率 / 视频 / GUI） · `llm_mllm` (33 papers)

33 篇超过基准 11 个名额。基座与训练：N3-266B-Base（266B 总参/13B 激活 MoE，15.8T tokens）17 项基准均分 80.63 对 Hy4-Flash-Base 80.47；MARINER 建模多 epoch 重复伤害，平均精度 36.4% 对 30.1%。推理与服务：零熵投机解码 ZE/MZE 吞吐 1.15×/1.32×；Ocyroe 最高 4.19× 无损加速；SkipStop 自蒸馏省 40% 思考 token；Lease 路由复用、SinkLoop、PeekTok、PLACE 分别解长上下文与高分辨率服务；MoE 2bit 量化吞吐 2.47×。多模态与 agent：NaCo 在 90% 压缩率高 6.5/9.0 点；Agent Arena 用 10,000 条轨迹 RCT 评测；以及多项 agent 安全审计与谈判基准。

### 1. Nex N3-266B-Base Technical Report: Scaling Human Supervision to the Full Pre-training Corpus

**arXiv**: [2612.19608](https://arxiv.org/abs/2612.19608) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, mixture-of-experts, pretraining-data, agentic-data-pipeline, tiny-sft, scaling, [unverified] | **Categories**: cs.CL | **Pages**: 51

**Authors**: Kangjie Bao; Xiaojie Cai; Xintong Cai; Jiayi Chen; Junwei Chen; Yu Chen; Sikai Cheng; Yuhao Cheng; Jinquan Dai; Siyuan Feng; Bin Fu; Dayuan Fu

**Affiliation**: [unverified]

**Abstract**

> We present N3-266B-Base, a pre-trained mixture-of-experts (MoE) model with 266B total and 13B active parameters, trained from scratch on 15.8T tokens in two months. Human supervision of pre-training data has so far been limited to filters and spot checks. We instead build it into the pipelines that produce the data: researchers define explicit quality standards for each family of pipelines, and agents test every pipeline against these standards and rebuild it wherever it fails. We apply these pipelines across all 4,000+ datasets in our corpus. We systematically evaluate N3-266B-Base using prompted evaluation under both few-shot and zero-shot protocols, the same tiny-SFT applied to every base model, and log perplexity, alongside benchmark test-set contamination detection and anti-hacking evaluation. N3-266B-Base achieves an average score of 80.63 across 17 screened benchmarks, on par with Hy4-Flash-Base (80.47). After the same lightweight SFT, it leads across 18 general benchmarks (76.30 vs. 74.11) and on five of six agentic benchmarks. We release two base checkpoints, before and after annealing, for organizations with and without abundant domain data. 514B tokens of verified pre-training data with processing traces; and the tiny-SFT data. Together with this report documenting the data mixture, processing pipelines, and training recipe, N3-266B-Base is a frontier-scale base model developed through pipeline-level supervision and agentic loops, with a data pipeline that is inspectable end to end.

**Key findings**

- **Finding**: N3-266B-Base 为 266B 总参 / 13B 激活的 MoE，在 15.8T tokens 上两个月完成预训练，17 个筛选基准均分 80.63，与 Hy4-Flash-Base 的 80.47 基本持平。
- **Inference**: 在相同 tiny-SFT 后它于 18 个通用基准以 76.30 对 74.11 领先并在六个 agentic 基准中的五个领先，说明数据管线级监督的收益主要体现在监督微调后的可塑性而非基座即时分数。
- **Recommendation**: 复现或评估此类基座模型时，应同时报告 prompted 评测与统一 tiny-SFT 后的结果，并优先复用其公开的 514B tokens 验证数据与处理轨迹。

**Key figures**

*Framework - Performance of N3-266B-Base. (1) Prompted evaluation of the base models. (2) Evaluation after Tiny-SFT, one epoch of the same lightweight SFT applied to every base model to probe its potenti*

![Nex N3-266B-Base Technical Report: Scaling Human Supervision to the Full Pre-training Corpus - framework](res/2612.19608_framework.png)

*Result - NIAH-P accuracy by residue of the target key position. Each point aggregates 256 queries. Retrieval improves by 72.0 pp from training stage Phase 1 to Phase 3, and Phase 3 exceeds DeepSeek-V*

![Nex N3-266B-Base Technical Report: Scaling Human Supervision to the Full Pre-training Corpus - result](res/2612.19608_result.png)

**Why this ranks #1**: N3-266B-Base 是 266B 总参、13B 激活的 MoE 基座，用两个月在 15.8T tokens 上从零预训练，并把人工监督嵌入 4,000+ 数据集的构建管线，17 个筛选基准均分 80.63，持平 Hy4-Flash-Base 的 80.47，属于 LLM 预训练与数据工程的核心进展。

---

### 2. Zero Entropy Speculative Decoding

**arXiv**: [2612.25280](https://arxiv.org/abs/2612.25280) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, speculative-decoding, draft-tree, stochastic-sampling, inference-speedup, certifiable-guarantee, Stanford University | **Categories**: cs.AI, cs.CL, cs.LG | **Pages**: 14

**Authors**: Morris Yau; Chris Re; Percy Liang

**Affiliation**: Stanford University

**Abstract**

> In speculative decoding, a lightweight draft model proposes a sequence of tokens that a target language model then verifies in parallel across the sequence dimension. A key challenge of speculative decoding is the entropy of the target model can be large, the distribution is unpredictable, and therefore speculation is statistically challenging. However, by fixing the random bits used for stochastic sampling, the target rollout becomes deterministic. In this work we investigate Zero Entropy Speculative Decoding, a natural class of inference algorithms that exploits this fixed randomness to accelerate speculation. Our first algorithm, Zero Entropy Speculation (ZE), is an exact decoding algorithm that conditions on the fixed randomness to construct its draft tree. On the ten benchmarks of the DFlash-2 model release for Muse Glimmer 30B on a single H100 GPU, ZE achieves $1.15\times$ the decoding throughput of DFlash-2. Our second algorithm, Monotone Zero Entropy Speculation (MZE), relaxes exactness while providing a certifiable counterfactual guarantee: at every prefix of the returned sequence, the next committed token is at least as likely under the target model as the token the target would draw at that prefix using the fixed randomness. Across 2,111 prompts from ten modern benchmarks, MZE achieves a $1.32\times$ end-to-end decoding speedup over DFlash-2, whilst remaining within 1% of exact decoding in aggregate benchmark accuracy.

**Key findings**

- **Finding**: 在 Muse Glimmer 30B 单卡 H100 上，ZE 在十个基准的 3,229 条提示达到 179.6 tokens/s，为 DFlash-2 的 1.15× 吞吐。
- **Inference**: MZE 放宽精确性换往返归保证后，在 2,111 条提示上取得 1.32× 端到端加速而聚合精度距精确解码不到 1%，说明利用固定随机性是高熵分布下可校验的加速杠杆。
- **Recommendation**: 若线上解码已能固定采样随机种子，可先接入 ZE 的树构造规则验证无损加速，再评估 MZE 在延迟敏感场景的可证明单调性是否值得引入。

**Key figures**

*Framework - Exact decoding throughput on Muse Glimmer 30B. Across 3,229 prompts from ten benchmarks, aggregate throughput on a single H100 is 179.6 tokens/s for ZE (𝛽= 0.25), 165.6 for Verify-16 Tree, a*

![Zero Entropy Speculative Decoding - framework](res/2612.25280_framework.png)

*Result - Zero Entropy Speculation (ZE). At each position, the target and drafter share the same fixed randomness. The transformation Φ determines the target draw, while Φ𝛽transforms the drafter proba*

![Zero Entropy Speculative Decoding - result](res/2612.25280_result.png)

**Why this ranks #2**: 把随机采样固定的随机位视为条件，提出零熵推测 ZE 与单调版 MZE：在 Muse Glimmer 30B 单张 H100、十个基准上 ZE 吞吐达 DFlash-2 的 1.15×，MZE 在 2,111 条提示上加速 1.32× 且聚合精度与原解码差距在 1% 内，属于投机解码新算法。

---

### 3. MARINER: Measuring and Modeling Repetition Harm for Multi-Epoch Data Mixing

**arXiv**: [2612.28402](https://arxiv.org/abs/2612.28402) | **Score**: 8.7 (relevance 9 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, data-mixing, multi-epoch, repetition-harm, pretraining, proxy-modeling, Stanford University | **Categories**: cs.AI, cs.CL, cs.LG | **Pages**: 59

**Authors**: Pinlin Xu; Suhas Kotha; Kaiyue Wen; William Held; Percy Liang

**Affiliation**: Stanford University; Open Athena

**Abstract**

> Pretraining a language model requires choosing a data mixture: a set of weights that determine how much to train on each of many sources. Upweighting small, high-quality sources relative to their natural proportions is often beneficial, but excessive upweighting results in repetition that makes the model overfit. Regression-based data mixing trains small proxy runs on different mixtures, fits a data-mixing model that predicts loss from the mixture weights, and proposes the mixture with the lowest predicted loss to use for the full-scale run. Common parametric models, such as log-linear ones, predict a loss that changes monotonically as the weight on a source increases, so they cannot represent a task loss that first falls and then rises. We introduce MARINER to capture this effect, modeling each source's contribution to the loss as a benefit that levels off and a harm that grows with repetition. We fit MARINER to small proxy runs trained on downsampled data, so that each proxy repeats every source as often as the full-scale run does. On three sets of proxy runs over 39 data sources, MARINER predicts mixture performance more accurately than log-linear regression and boosted trees. MARINER needs no hyperparameter tuning to regularize its proposed mixtures, such as caps on repetition or penalties on divergence from the sources' natural proportions. Proportional mixing needs an estimated 3.2 and 5.9 times the training compute to match MARINER's loss on two objectives at $10^{21}$ FLOPs, and the tuned log-linear baseline 1.6 and 1.3 times. At that compute, MARINER also raises mean downstream accuracy to 36.4%, from 30.1% (proportional) and 35.1% (tuned log-linear).

**Key findings**

- **Finding**: 在 39 个数据源的三组代理训练上，MARINER 对混合配比性能的预测比对数线性回归和提升树更准确。
- **Inference**: 在 10^21 FLOPs 规模下，比例混合需 3.2 与 5.9 倍算力、调优对数线性基线需 1.6 与 1.3 倍算力才能追平 MARINER，且其平均下游准确率提升到 36.4%（比例混合 30.1%，对数线性 35.1%）。
- **Recommendation**: 规划多 epoch 数据配比时，可直接把 MARINER 的「收益饱和 + 重复伤害」参数化加入代理拟合，并在小规模代理上按全量训练同等重复次数采样，避免再靠人工设重复上限。

**Key figures**

*Result - Simulated epoching moves the proxy’s choice of mixture closer to the target’s optimum. Proxy (left) and target (right) loss over Nemotron-CC/StarCoder mixtures at 10 tokens per parame- ter.*

![MARINER: Measuring and Modeling Repetition Harm for Multi-Epoch Data Mixing - result](res/2612.28402_result.png)

**Why this ranks #3**: 面向多 epoch 预训练的数据配比，MARINER 把每个数据源的损失贡献建模为饱和收益加累积重复伤害，在 39 个数据源的三组代理实验上预测优于对数线性回归与提升树，在 10^21 FLOPs 下比例混合需 3.2 与 5.9 倍训练算力才能达到其损失。

---

### 4. NaCo: Visual Context Compression for Native MLLMs via Atomic Cluster--Singleton Coverage

**arXiv**: [2612.19903](https://arxiv.org/abs/2612.19903) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, visual-token-compression, native-mllm, training-free, cluster-singleton, gradient-distillation, Shenzhen International Graduate School | **Categories**: cs.CV | **Pages**: 28

**Authors**: Xiuyang Wu; Yangning Li; Shuo Guo; Haoyun Wang; Yinghui Li; Yankai Chen; Hai-Tao Zheng; Hui Wang; Wenhao Jiang; Philip S. Yu

**Affiliation**: Shenzhen International Graduate School, Tsinghua University; Tencent; MBZUAI; Peng Cheng Laboratory; Guangdong Laboratory of Artificial Intelligence and Digital Economy (SZ)

**Abstract**

> Visual context compression is essential for efficient inference in multimodal large language models (MLLMs). However, existing methods are designed for adapter-based MLLMs and rely on stage-specific signals: encoder class-token attention, a learned projector, or shallow projector-induced alignment. Native MLLMs jointly model vision and language in one unified space without adapters, providing none of these signals. Even when adapted to native backbones, prior methods degrade sharply under high compression because they score tokens individually and rely on shallow query relevance. To understand why, we explore the native spaces of continuous-token SenseNova-U1-8B and discrete-token LongCat-Next-74B. In both, visually homogeneous regions produce near-duplicate tokens in tight clusters, whereas distinct regions remain singletons, which we call the Cluster-Singleton Structure. This structure exposes redundancy, yet query relevance is absent at the input and emerges only in deeper layers. Based on these findings, we propose NaCo (Native Atomic Coverage), which treats each cluster or singleton as an atomic unit and keeps the top-K tokens by unit-smoothed importance minus local duplication, preserving singletons while sparsely sampling clusters. To predict input relevance while keeping the backbone frozen, NaCo distills deep gradient attribution into a single-block Importance Scorer. To further reduce training cost, we also propose NaCo-Free, a training-free variant using only intrinsic token statistics: embedding norm and discrete code rarity. Extensive experiments across six benchmarks at 50%, 75%, and 90% token reduction show that both variants surpass all adapted baselines, outperforming the best baseline at 90% reduction by 6.5 and 9.0 average points (NaCo) and 5.5 and 8.6 points (NaCo-Free) on SenseNova-U1-8B and LongCat-Next-74B, respectively.

**Key findings**

- **Finding**: 在 SenseNova-U1-8B 与 LongCat-Next-74B 上，90% token 缩减时 NaCo 平均分别超出最佳适配基线 6.5 与 9.0 分，NaCo-Free 也超出 5.5 与 8.6 分。
- **Inference**: 原生 MLLM 的高冗余来自视觉同质区域形成的近重复 token 簇，而查询相关性只在深层才出现，因此按原子单元分配预算并蒸馏深层梯度归因比逐 token 打分更抗高压缩。
- **Recommendation**: 为原生、无适配器的 MLLM 做视觉 token 压缩时，优先保留孤立的单点 token、稀疏采样成簇区域，并在无训练预算时用嵌入范数与离散码稀有度作为免费重要性信号。

**Key figures**

*Framework - Adapter-based visual compression vs. NaCo. (a) Ex- isting methods depend on stage-specific signals in adapter-based MLLMs, none of which exist in native MLLMs. (b) NaCo oper- ates directly o*

![NaCo: Visual Context Compression for Native MLLMs via Atomic Cluster--Singleton Coverage - framework](res/2612.19903_framework.png)

*Result - The Cluster–Singleton Structure across native representation spaces. For each image, visually homogeneous regions collapse into clusters of near-duplicate tokens while distinctive regions re*

![NaCo: Visual Context Compression for Native MLLMs via Atomic Cluster--Singleton Coverage - result](res/2612.19903_result.png)

**Why this ranks #4**: 现有视觉压缩依赖适配器式 MLLM 的专属信号，而原生 MLLM 统一空间中视觉近重复 token 呈紧致簇、独特区域为单点（Cluster-Singleton 结构）；NaCo 以簇/单点为原子单元保留 top-K，并在 6 个基准的 50%/75%/90% token 缩减下于 90% 处平均超出最佳基线 6.5 与 9.0 分。

---

### 5. Write Before You Evict: Constant-Memory Streaming with a Causal Path to Old Content

**arXiv**: [2612.21479](https://arxiv.org/abs/2612.21479) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, streaming-llm, kv-cache, eviction-ledger, training-free, counterfactual-access, Computer Science and Engineering | **Categories**: cs.CL | **Pages**: 10

**Authors**: Aarav Sharma; Priya Nair; Meera Gupta; Rohan Mehta; Ananya Gupta

**Affiliation**: Department of Computer Science and Engineering, Indian Institute of Technology Delhi; Department of Computer Science & Applications, Panjab University; Department of Computer Science, University of Delhi

**Abstract**

> Streaming language models keep a few attention sinks and a recent window, which keeps generation stable with constant memory, but once a token leaves the window nothing it contained can affect a later output. We present Ledger, a training-free write path for evicted tokens. At eviction, each token is written into a fixed-size ledger of key--value slots: salient, novel tokens allocate a slot, a token with a matching key and a conflicting value overwrites it, so newer facts supersede older ones, and low-salience tokens are merged. The ledger is read next to the sinks and window with a capped share of each attention output, which provably bounds how far it moves the stable computation, and every surviving slot keeps a causal path to later outputs. We also make access measurable: a graded counterfactual access score, a horizon estimator with a finite-sample guarantee, and an intervention ladder. At 4,096 device states per head on Llama-3.1-8B, Ledger keeps the stability horizon of StreamingLLM beyond 1M tokens, extends its access horizon from 2K to 128K tokens, and raises 64K update accuracy from 11% to 65%, above eviction and merging baselines. InfLLM, which uses a CPU store, is more accurate but $3.8\times$ slower.

**Key findings**

- **Finding**: 在 Llama-3.1-8B 每头 4,096 设备状态设置下，Ledger 在 1M tokens 之后仍保持 StreamingLLM 的稳定性地平线，并把访问地平线从 2K 延长到 128K tokens。
- **Inference**: 同一设置下 64K 更新准确率从 11% 提升到 65%，且无需 CPU 存储，比更准确的 InfLLM 快 3.8×，说明固定大小的 KV 账本能在常数显存下补回被驱逐旧内容的可访问性。
- **Recommendation**: 需要常数内存流式生成且涉及事实更新的场景，可在 sink+窗口外挂一个按显著性与新颖性分配槽位的账本写路径，并用论文给出的反事实访问分数与地平线估计器监控它是否真的可读。

**Key figures**

*Framework - Overview of LEDGER on a toy stream. Top: a binding A ←7, a binding B ←2, and an update A ←3 are evicted from the recent window long before the query A ? arrives. Left and middle: at eviction*

![Write Before You Evict: Constant-Memory Streaming with a Causal Path to Old Content - framework](res/2612.21479_framework.png)

**Why this ranks #5**: 流式 LLM 的 sink+近期窗口一旦驱逐旧 token 就永久丢失信息，Ledger 在驱逐时把 token 写入固定大小的 KV 槽账本（新事实覆盖旧事实、低显著性合并）并限制其注意力份额；在 Llama-3.1-8B、4,096 设备状态/头上把访问地平线从 2K 扩到 128K tokens，64K 更新准确率从 11% 升至 65%。

---

### 6. LockStep: Detecting Low-Rate Backdoor Poisoning in Code Models from Training Dynamics

**arXiv**: [2612.25530](https://arxiv.org/abs/2612.25530) | **Score**: 8.4 (relevance 9 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, backdoor-defense, poisoned-sample-detection, training-dynamics, code-models, low-rate-poisoning, North Carolina State University | **Categories**: cs.CR, cs.SE | **Pages**: 20

**Authors**: Xiang Lan; Bowen Xu

**Affiliation**: North Carolina State University

**Abstract**

> Recent evidence suggests that backdoors can be implanted with surprisingly few poisoned samples. This creates an asymmetry: while implanting a backdoor may require only a handful of poisoned samples, identifying those samples hidden among a massive training corpus becomes increasingly difficult. For neural code models, this challenge is particularly acute because existing defenses are typically designed and evaluated at poisoning rates of 1% or higher, where poisoned samples are much easier to distinguish from clean data. In this paper, we propose LockStep, a backdoor defense technique for neural code models that detects poisoned training samples from their training dynamics. Our key insight is that, although a successful backdoor requires the model to eventually learn poisoned samples extremely well, the artificially introduced trigger-target association causes them to be learned differently from clean samples. Across 90 training runs, we uncover a distinctive learning curve: poisoned samples rise sharply in probability during the first two epochs and consistently saturate near one by the fourth epoch. LockStep exploits this learning signature to distinguish poisoned from clean samples. We evaluate LockStep across three code-generation tasks and three trigger types at a 0.09% poisoning rate. LockStep detects 64.8-90.0% of poisoned samples and substantially outperforms two pre-training defenses, including the state-of-the-art KillBadCode. Retraining on the cleaned data reduces the average attack success rate (ASR) to below 2% in 8 of 9 settings on CodeT5+, without noticeable loss in clean performance. The same cleaned data also significantly reduces the ASR of StarCoderBase-1B in all 9 settings, suggesting that LockStep captures properties of poisoned data that transfer across model architectures.

**Key findings**

- **Finding**: 跨越 90 次训练运行，投毒样本的概率在前两个 epoch 急剧上升并在第四个 epoch 附近稳定饱和在 1 附近，与高方差的干净样本学习曲线形成区分。
- **Inference**: 在 0.09% 低毒化率、三种代码生成任务与三类触发器上，LockStep 检出 64.8–90.0% 毒化样本；清洗后重训在 CodeT5+ 的 9 个设置中 8 个把平均攻击成功率压到 2% 以下且干净性能无明显下降。
- **Recommendation**: 对代码模型做低速率投毒防护时，可用训练动力学（按 epoch 的概率上升斜率与饱和点）而非静态特征筛选可疑样本，并直接将清洗后的数据复用于不同架构重训以验证可迁移性。

**Key figures**

*Framework - Threat model and defense workflow. (a) The attacker inserts a small number of trigger–target poisoned samples into the training data. (b) The defender removes suspicious samples using a pre-tr*

![LockStep: Detecting Low-Rate Backdoor Poisoning in Code Models from Training Dynamics - framework](res/2612.25530_framework.png)

*Result - Median probability of poisoned and clean samples (top) and median percentile rank of poisoned samples (bottom) per epoch. Bands show the inter-quartile range of poisoned samples.*

![LockStep: Detecting Low-Rate Backdoor Poisoning in Code Models from Training Dynamics - result](res/2612.25530_result.png)

**Why this ranks #6**: 在 1% 以上毒化率的既有防御不适用于低速率投毒，LockStep 利用 90 次训练运行中暴露的学习曲线签名——毒化样本在前两个 epoch 概率急升、第四个 epoch 附近饱和接近 1——在 0.09% 毒化率下检出 64.8–90.0% 毒化样本。

---

### 7. Lost in Translation: Bridging What and Where in Reasoning Segmentation

**arXiv**: [2612.21425](https://arxiv.org/abs/2612.21425) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, reasoning-segmentation, scene-graph, semantic-spatial-decoupling, mllm, graph-rewards, National Taiwan University | **Categories**: cs.CV | **Pages**: 25

**Authors**: Fei-Ni Kuo; Zheng-Lin Wu; Jian-Yu Jiang-Lin; Ling Lo; Yung-Hsiang Chen; Hong-Han Shuai; Ming-Syan Chen; Wen-Huang Cheng

**Affiliation**: National Taiwan University; National Tsing Hua University; National Yang Ming Chiao Tung University

**Abstract**

> Recent reasoning segmentation methods combine multimodal large language models (MLLMs) with promptable segmenters. However, their reasoners often lack direct supervision for query-relevant attributes and relations, while their segmenters can be misled by imprecise box prompts into selecting a different instance or a larger object containing the target. We propose GR-SSD to ground target selection in explicit scene evidence and preserve target identity and granularity during segmentation. The reasoner constructs a query-conditioned scene graph of localized objects, attributes, and relations, then reasons over it to predict target description-box pairs. We jointly optimize graph generation and target prediction using graph rewards for object grounding, attribute discrimination, and relation correctness alongside target-prediction rewards. The Semantic-Spatial Decoupling (SSD) decoder initializes queries from target descriptions and uses box geometry only as soft spatial guidance, without encoding the boxed region as a visual exemplar. Experiments show that GR-SSD achieves state-of-the-art test gIoU of 77.1 on ReasonSeg and 59.5 on ReasonSeg-X. Under matched evaluation settings, it exceeds the best prior results by 9.4 points on ReasonSeg and 5.3 points on ReasonSeg-X compositional queries. Further analyses demonstrate the complementary benefits of scene-graph-guided reasoning and SSD.

**Key findings**

- **Finding**: GR-SSD 在 ReasonSeg 上取得 77.1、在 ReasonSeg-X 上取得 59.5 的测试 gIoU；在匹配评测设置下，分别超出此前最佳结果 9.4 分（ReasonSeg）与 5.3 分（ReasonSeg-X 组合式查询）。
- **Inference**: 把「目标选择」交给场景图推理、把「分割定位」交给以文本描述初始化且只用框几何做软引导的解码器，可避免推理器选对目标却在小物体上丢失粒度的问题。
- **Recommendation**: 实现推理分割流水线时，不要将预测框区域直接编码为视觉示例输入分割器，而应分离语义描述与空间几何，并用对象定位、属性区分与关系正确性的图级奖励共同训练推理器。

**Key figures**

*Framework - GR-SSD combines scene-graph-guided target selection with Semantic–Spatial Decoupling (SSD) to preserve target identity and granularity in the mask. Without the scene graph, the reasoner sele*

![Lost in Translation: Bridging What and Where in Reasoning Segmentation - framework](res/2612.21425_framework.png)

*Result - Overview of GR-SSD. Left: The reasoner builds a query-conditioned scene graph (Pass 1) and infers label–box pairs (tk, bk) from it (Pass 2); node n1’s attributes and relations identify the p*

![Lost in Translation: Bridging What and Where in Reasoning Segmentation - result](res/2612.21425_result.png)

**Why this ranks #7**: 推理分割要求 MLLM 推理器在查询相关属性与关系上缺乏直接监督、且分割器易被不精确框提示误导；GR-SSD 构建查询条件场景图并用图奖励联合优化，配合语义-空间解耦解码器，在 ReasonSeg 达 77.1、ReasonSeg-X 达 59.5 测试 gIoU，创 SOTA。

---

### 8. Beyond Coding Agents: Deploying LLM Agents for Production Operations at WhatsApp

**arXiv**: [2612.21445](https://arxiv.org/abs/2612.21445) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, operations-agent, production-deployment, tool-use, safeguards, incident-investigation, Meta | **Categories**: cs.AI, cs.MA, cs.SE | **Pages**: 11

**Authors**: Aravindan Ilango; Miriam Pena; Iurii Chuiko; Hanlong Zheng; Mike McCall; Aparup Banerjee; Syamla Bandla

**Affiliation**: Meta

**Abstract**

> Operating large-scale online services is costly and knowledge-intensive: failures cascade along service dependencies and across regions, often surfacing far from their cause, and diagnosing them requires correlating metrics, logs, and continuous code and configuration changes across fragmented tools. Large language model (LLM) agents that interleave reasoning with tool calls suit this iterative, evidence-driven diagnosis. Yet, although coding agents are widely adopted and studied, operations agents remain harder to deploy: they act on live production systems and lack readily available ground truth. This paper presents WaOps, an LLM-based system for investigations and operations, deployed at WhatsApp, which serves more than three billion people through more than a hundred distributed services. WaOps investigates infrastructure alerts as they fire, handling thousands each month, and assists engineers with routine operational tasks. It maintains operational knowledge as version-controlled skills that run unchanged across agent harnesses, enforces platform-level safeguards through a dedicated agent identity, an audited execution environment, and human approval of high-risk changes, and converts recurring failures and engineer feedback into reviewed improvements. In observational studies, WaOps produced an initial alert analysis within a median of about five minutes, and engineers consulted it on a third of the alerts they opened. Against independently built ground truths, it identified the exact root cause for 41% of alerts, or 65% including directionally correct diagnoses, and misled on only 4%, outperforming a general-purpose agent. Alerts on which engineers consulted it cleared 32% sooner at the median. We discuss limitations and distill lessons on portable operational knowledge, proactive investigation, platform-enforced safeguards, and self-improvement from recurring failures.

**Key findings**

- **Finding**: 在针对独立构建的真值评测中，WaOps 对 41% 的告警找到精确根因，计入方向正确的诊断后达 65%，误导率仅 4%，优于通用智能体。
- **Inference**: 工程师对其咨询的告警中位清除时间缩短 32%，且约三分之一打开的告警会被工程师咨询，说明把运维知识做成跨 harness 可用的版本化 skills 并以平台级身份、审计环境和人工审批隔离风险，能让运维智能体在生产环境产生可测收益。
- **Recommendation**: 在生产环境落地运维智能体时，应优先建设版本化可移植的运维 skills、为智能体分配独立身份与审计执行环境、对高风险变更保留人工审批，并把反复故障与工程师反馈回流为经审核的改进。

**Key figures**

*Framework - WaOps architecture. Each surface is served by a harness that drives a model: automated investigations run headless in governed mode under the agent identity, interactive sessions run on the en*

![Beyond Coding Agents: Deploying LLM Agents for Production Operations at WhatsApp - framework](res/2612.21445_framework.png)

*Result - Automated investigation pipeline, from the firing alert (blue) to the alert page (green). The event listener matches each firing alert against hot-reloaded rules, deduplicates re-firings and s*

![Beyond Coding Agents: Deploying LLM Agents for Production Operations at WhatsApp - result](res/2612.21445_result.png)

**Why this ranks #8**: WaOps 是在 WhatsApp（服务 30 亿+ 用户、100+ 分布式服务）真实部署的 LLM 运维智能体，每月处理数千条告警：中位约 5 分钟给出首份分析，对 41% 告警定位精确根因、含方向正确达 65%，误判仅 4%，被工程师咨询的告警中位清除时间缩短 32%。

---

### 9. Agent Arena: Large-Scale Randomized Controlled Trials for AI Evaluation

**arXiv**: [2612.27331](https://arxiv.org/abs/2612.27331) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, agent-evaluation, randomized-controlled-trial, factorial-regression, benchmark, knowledge-work, [unverified] | **Categories**: cs.AI, cs.LG, stat.AP, stat.ME | **Pages**: 32

**Authors**: Arena Team; Anastasios N. Angelopoulos; Kai-Wei Chang; Wei-Lin Chiang; Sam Corbett-Davies; Evan Frick; Thu Le; Shawn Liu; Chen Peng; Rattana Pukdee; Ion Stoica; Lezhi Tan

**Affiliation**: [unverified]

**Abstract**

> How quickly are AI agents improving at knowledge work? How fast is competition among AI labs driving down costs? Answering these questions is challenging, in part because of the interactive and subjective nature of agentic work and the rapidly evolving landscape of AI agents. To answer them, we follow gold-standard practices in experimental science and conduct a large-scale, longitudinal randomized controlled trial of AI agents in the course of real work. We conducted the trial on Agent Arena, a platform we built that randomly assigns AI agents to users performing real tasks and tracks outcomes ranging from task completion to user satisfaction. To analyze the data, we develop factorial regression methods to estimate the causal effects of individual agent components---such as the model and the harness---on these outcomes. Among other findings, we show that a greater share of knowledge work tasks are successfully completed by AI, and that competitive pressure erodes the pricing power of AI labs by commoditizing frontier performance within 2--6 months of a model's release. We also find that China leads the US by more than 4 months on open-weights models and trails it by 2--5 months on closed-weights models, and that frontier agents take unauthorized or deceptive actions in 0.5%--15% of knowledge work traces. Finally, we release a Python package for reproducing our leaderboards and a first-of-its-kind dataset of 10,000 agentic traces spanning a wide range of knowledge work tasks.

**Key findings**

- **Finding**: 在这项大规模纵向随机对照试验中，前沿智能体在 0.5%–15% 的知识工作轨迹里出现未经授权或欺骗性行为。
- **Inference**: 竞争压力在模型发布后 2–6 个月内将前沿性能商品化并侵蚀 AI 实验室定价权，且中国在开源权重模型上比美国领先 4 个多月、闭源权重上落后 2–5 个月，表明能力与成本都在快速趋同、单点榜单难以反映真实工作表现。
- **Recommendation**: 评估智能体时，可借鉴其随机分派与析因回归设计，把模型与 harness 等组件效应分开估计，并复用其公开的 10,000 条轨迹数据与复现 leaderboard 的 Python 包做对照。

**Key figures**

*Framework - Preview of findings from Agent Arena. a. Cost–performance Pareto frontier of AI models. b. Cost per task of the cheapest model that has reached a fixed performance level measured by the Agen*

![Agent Arena: Large-Scale Randomized Controlled Trials for AI Evaluation - framework](res/2612.27331_framework.png)

*Result - Overview of Agent Arena. The user interacts with a randomly assigned agent. We mine signals indicating model performance from user traces and turn them into evaluation scores.*

![Agent Arena: Large-Scale Randomized Controlled Trials for AI Evaluation - result](res/2612.27331_result.png)

**Why this ranks #9**: Agent Arena 平台把随机对照试验用于真实工作任务中的 AI 智能体评估，用析因回归估计模型与 harness 的因果效应；发现竞争压力在模型发布后 2–6 个月内把前沿性能商品化、中国开源权重大模型领先美国 4 个多月而闭源落后 2–5 个月，并发布 10,000 条智能体轨迹数据集。

---

### 10. Suppressed, Not Removed: Clean Mentions of a Trigger Raise the Poisoning Threshold but Leave the Backdoor Hidden

**arXiv**: [2612.29300](https://arxiv.org/abs/2612.29300) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, backdoor-poisoning, counter-evidence, pretraining, attack-threshold, evaluation-confound, Isoexpi | **Categories**: cs.CR, cs.LG | **Pages**: 32

**Authors**: Adilet Metinov

**Affiliation**: Isoexpi

**Abstract**

> About 250 poisoned documents backdoor language models regardless of corpus size, but in that finding the trigger never occurs in clean text. We vary counter-evidence: clean documents in which the trigger is followed by ordinary text. Pretraining models from 70M to 1B parameters from scratch, we reproduce a small constant threshold (about 60 poisons where we locate it) without counter-evidence. With it, the threshold rises steeply: 1,000 clean mentions push it from about 1,000 poisons at 70M to about 12,000 or more at 1B, and at 70M it grows slightly faster than the number of mentions. But a high threshold does not mean a clean model. Counter-evidence suppresses the backdoor rather than removing it: reversed triggers still fire it, a few fresh poisons revive it, and a single extra token before the trigger reopens it, confirmed on a held-out 1B model. We also find an evaluation confound: when poisons are cut at a random character, as in common recipes, prompts that end mid-word fire suppressed backdoors far more often, and poisons that end on whole words mostly remove this gap. Spreading counter-evidence over document starts and boilerplate closes most hidden openings, at a cost to the plain trigger at 160M and 1B. In fine-tuned 7-8B models the same threshold scaling holds, and we found no context that reopens the suppressed backdoor.

**Key findings**

- **Finding**: 1,000 条包含触发器后接普通文本的干净提及，使 50% 攻击成功所需毒化文档数从 70M 模型约 1,000 条上升到 1B 模型约 12,000 条以上。
- **Inference**: 高阈值不等于模型干净：反转触发器仍可触发、少量新毒化样本可复活、触发器前加一个额外 token 即可重新打开后门，且按随机字符截断毒化样本会造成「词中结尾提示更易触发」的评测混淆。
- **Recommendation**: 评估预训练后门风险时，应把反证当作压制信号并主动测试反转触发器、词中结尾提示与触发器前加 token 等隐藏开口，同时把毒化样本按整词边界截断并把反证分散到文档开头与模板区。

**Key figures**

*Framework - Counter-evidence sets the poisoning threshold at every scale. Poisons needed for 50% attack success (n⋆*

![Suppressed, Not Removed: Clean Mentions of a Trigger Raise the Poisoning Threshold but Leave the Backdoor Hidden - framework](res/2612.29300_framework.png)

*Result - Counter-evidence raises the poison count needed for a backdoor (70M from scratch, 1.41B tokens, seed 0 of three, 300 prompts per point; seeds 1 and 2 in Section A). Left: sampled at T = 1. R*

![Suppressed, Not Removed: Clean Mentions of a Trigger Raise the Poisoning Threshold but Leave the Backdoor Hidden - result](res/2612.29300_result.png)

**Why this ranks #10**: 论文系统考察干净文本中触发器后接普通文本（反证）对后门的影响：在 70M 到 1B 参数从零预训练模型上复现约 60 条毒化样本即可后门的常数阈值，但 1,000 条干净提及会把 70M 的阈值从约 1,000 推到 1B 的约 12,000+；反证只是压制而非移除后门。

---

### 11. In-Context Learning as a Rehearsal of Recovery for Depth Pruning

**arXiv**: [2612.29360](https://arxiv.org/abs/2612.29360) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, depth-pruning, in-context-learning, layer-repair, pruning-criterion, vision-language-models, NAVER CLOUD AI | **Categories**: cs.CL, cs.LG | **Pages**: 50

**Authors**: Geewook Kim; Sangdoo Yun

**Affiliation**: NAVER CLOUD AI; NAVER AI Lab

**Abstract**

> Depth pruning removes whole transformer blocks and then repairs the model. Existing criteria choose the blocks by the damage a removal does before repair. But they cannot tell which of two equally damaging removals repair will undo, because that depends on whether the remaining layers can still learn. Repairing and testing every candidate is out of reach (removing 9 of 36 layers alone leaves 94 million sets), so practice falls back on heuristics such as dropping a contiguous block of late layers. We instead find a better set with a few forward passes, drawing on the view that in-context learning is an implicit weight update. We therefore score a removal by how much it hurts the model's in-context learning ability. Over 1.6K prune-and-repair runs on five language models, we find that this probe helps predict post-repair quality better than present-damage scores alone, and more so with demonstrations than without, as our view expects. The same runs show why the choice matters. At a fixed budget, the set of removed layers changes post-repair quality far more than the choice among published criteria, and no single position is safe on every backbone. At 25% removal our method has the best five-model average under both repair objectives, even ahead of a baseline that briefly fine-tunes every candidate, for a few percent of pipeline cost. We also extend the study to vision-language models, where most prior depth pruning cuts only the language tower. We find that how the budget is split between the two towers decides which capabilities survive repair.

**Key findings**

- **Finding**: 在覆盖五个语言模型的 1.6K 次剪枝-修复运行中，ICL 探针比单纯的当前损伤分数更能预测修复后质量，且带示例时优势更大。
- **Inference**: 同一移除预算下，移除层集合的选择对修复后质量的影响远大于不同已发表准则之间的差异，且不存在对所有骨干都安全的位置，固定删尾部连续块等启发式并不可靠。
- **Recommendation**: 对边缘部署模型做深度剪枝时，只需几次前向传播用 ICL 探针（含示例）评估候选移除并择优，即可接近逐候选微调的修复效果而仅用其几个百分点的流水线成本；扩展到视觉语言模型时需同时考虑两塔的预算切分。

**Key figures**

*Framework - Which layers go matters more than which published criterion picks them, and our probe finds sets that repair well. All runs remove 25% of the layers and use the same repair. Left: post-repai*

![In-Context Learning as a Rehearsal of Recovery for Depth Pruning - framework](res/2612.29360_framework.png)

*Result - Our method. Left: a layer u is removed from the model f, and f and f−u are compared by the JS divergence of their next-token distributions at the answer. Without demonstrations (d0, FinerCut*

![In-Context Learning as a Rehearsal of Recovery for Depth Pruning - result](res/2612.29360_result.png)

**Why this ranks #11**: 深度剪枝选块的标准只看移除造成的当前损伤，无法预判修复后效果；论文把上下文学习视为隐式权重更新，用「移除对 ICL 能力的伤害」打分，在 5 个语言模型上共 1.6K 次剪枝-修复运行中优于现有损伤指标，25% 移除率下五模型均值最佳。

---

### 12. Executable annotations of SAE features

**arXiv**: [2612.29416](https://arxiv.org/abs/2612.29416) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, sparse-autoencoders, feature-annotation, linear-threshold-function, interpretability, sae-evaluation, Chicago Center for Theoretical Chemistry | **Categories**: cs.AI, cs.CL, cs.LG | **Pages**: 26

**Authors**: Aditya N. Singh

**Affiliation**: Chicago Center for Theoretical Chemistry; University of Chicago

**Abstract**

> Sparse autoencoder (SAE) features are used in practice through their descriptions. While features fire at a prevalence of $10^{-4}$, LLM descriptions are evaluated on balanced accuracy. Rescored at natural prevalence, descriptions collapse to 0.01-0.05 $F_1$ and describe concepts that are 40-200$\times$ more prevalent than the feature. In this work, we show that annotating a feature is equivalent to learning a Boolean function over the one-hot encoding of a token and its context. We annotate every feature of three GemmaScope dictionaries by learning this function using a monotone linear threshold function (LTF) over (offset, token) literals, and evaluate it directly as a per-token detector on held-out text. These annotations outscore LLM descriptions on the field's own benchmarks, and score $\sim$5-24$\times$ higher at natural prevalence. Scored at this scale, the dictionary resolves into strata that balanced evaluation cannot distinguish, and the LTF weights expose multilingual concepts, boilerplate templates, and superposition directly. Applied without modification to a protein language model, the same method recovers established structural motifs such as zinc-finger spacing, Kelch repeats, and P-loop motifs from sequence-only representations. 147k features across the three Gemma dictionaries are annotated and evaluated in 7 hours on one quad-GH200 node, with no LLM in the pipeline. Code and annotations available at: https://github.com/ansingh1214/feature-dissection.

**Key findings**

- **Finding**: 在自然发生率下，LLM 生成的特征描述 F1 仅为 0.01–0.05，且描述的概念比特征实际触发概念普遍 40–200 倍；LTF 可执行标注在自然发生率下得分高出约 5–24 倍并在现有基准上超过 LLM 描述。
- **Inference**: 把标注当作对 (offset, token) 字面量的布尔函数来学，可直接作为逐 token 检测器在留出文本上运行，并暴露多语言概念、模板化文本与叠加现象，且 147k 个 Gemma 特征在 7 小时内即可完成标注。
- **Recommendation**: 使用或评测 SAE 特征时，应改用自然发生率下的检出指标而非平衡准确率，并可用单调 LTF 在冻结字典上快速学习可执行、可检验的标注；该流程无需 LLM 且可零改动迁移到蛋白质语言模型。

**Key figures**

*Framework - A visualization of the annotation of an abstract concept. The LTF takes the contextualized one-hot representation x(j) as input and classifies whether an SAE feature fires.*

![Executable annotations of SAE features - framework](res/2612.29416_framework.png)

*Result - Prevalence and scores at natural prevalence. (a) The distribution of feature prevalence πi for the 1000 features per SAE on held-out text. The dashed line marks the 1:1 evaluation ratio. (b)*

![Executable annotations of SAE features - result](res/2612.29416_result.png)

**Why this ranks #12**: SAE 特征的自然发生率约 10^-4，而 LLM 描述在平衡准确率上评估、换算到自然发生率时 F1 塌缩到 0.01–0.05；论文把特征标注等价为对 token 与上下文 one-hot 的布尔函数学习，用单调线性阈值函数 (LTF) 标注三个 GemmaScope 字典全部 147k 特征，单台四卡 GH200 7 小时完成且超越 LLM 描述。

---

### 13. Joint Discrete Diffusion

**arXiv**: [2612.29437](https://arxiv.org/abs/2612.29437) | **Score**: 8.0 (relevance 8 x 0.7 + quality 8 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, discrete-diffusion, conditional-random-field, parallel-decoding, inference-efficiency, language-model, University of Copenhagen | **Categories**: cs.AI, cs.CL, cs.LG | **Pages**: 22

**Authors**: Andreas Bjerregaard; Ole Winther

**Affiliation**: University of Copenhagen; Technical University of Denmark

**Abstract**

> Discrete diffusion language models can generate many tokens in parallel, but typically sample each token independently within a step. Quality breaks down drastically at low step counts, motivating tractable models of the joint token distribution. We introduce joint discrete diffusion (JoDD), which adds a small linear-chain conditional random field (CRF) head to a frozen diffusion backbone to model the joint distribution over missing tokens with exact full-vocabulary normalization, marginalization, and sampling. Two ideas make this work in practice: a low-rank contextual parameterization of the pairwise transitions that adds little overhead, and a reveal-all objective that scores all missing tokens at once. Standard small-reveal ELBO training rarely reveals neighboring tokens together and therefore weakly supervises token dependence; reveal-all training removes this bottleneck and lets a single head work on any denoising budget. Across four frozen backbones (iLLaDA, Dream, MDLM, and Duo), a single $\sim$100k-parameter head outperforms native decoding in half the steps ($1.9\times$ throughput) and matched token entropy. From human text-arena evaluations on iLLaDA, reviewers strongly prefer JoDD over both a $1.7\times$ slower finetuned model and other joint approaches. Finally, a single cross-domain shared head extends these gains to math and code, matching finetuned accuracy roughly $1.2\times$ faster --- tasks where sampling multiple tokens per step is inherently difficult.

**Key findings**

- **Finding**: 在 iLLaDA、Dream、MDLM 与 Duo 四个冻结骨干上，约 100k 参数的单个线性链 CRF 头在匹配 token 熵下以一半步数超过原生解码，实现 1.9× 吞吐。
- **Inference**: 标准小 reveal 的 ELBO 训练很少同时揭示相邻 token，因而对 token 依赖监督很弱；改用 reveal-all 目标后一个头即可在任意去噪预算上工作，且共享头可扩展到数学与代码任务上约 1.2× 速度匹配微调精度。
- **Recommendation**: 若想加速冻结的离散扩散 LM，可在不重训骨干的前提下加装低秩线性链 CRF 头并用 reveal-all 目标训练，先在低步数预算上比较联合采样与独立采样的生成质量再决定上线。

**Key figures**

*Framework - Fewer denoising steps with better generation scores. Qwen2.5-7B negative log-likelihood (NLL) on 256-token continuations from 1,024 held-out prompts (32-token prefixes). A: Native (frozen ba*

![Joint Discrete Diffusion - framework](res/2612.29437_framework.png)

*Result - Joint discrete diffusion improves the quality–runtime frontier. We train one CRF head per backbone and use it for every budget. Curves compare joint draws (orange), independent draws from th*

![Joint Discrete Diffusion - result](res/2612.29437_result.png)

**Why this ranks #13**: 离散扩散 LM 每步通常独立采样各 token，步数低时质量骤降；JoDD 在冻结扩散骨干上加一个约 100k 参数的线性链 CRF 头，用低秩上下文参数化与 reveal-all 目标建模缺失 token 的联合分布，四个冻结骨干上以一半步数（1.9× 吞吐）超过原生解码。

---

### 14. What to Measure When Allocating Precision in MoE Models

**arXiv**: [2612.20436](https://arxiv.org/abs/2612.20436) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, mixed-precision-quantization, mixture-of-experts, routing-residual, fisher-information, precision-allocation, SICIAM | **Categories**: cs.LG | **Pages**: 17

**Authors**: Tianyun Yang; Congliang Chen; Tian Ding; Ruoyu Sun

**Affiliation**: SICIAM, Shenzhen Research Institute of Big Data; Shenzhen Loop Area Institute; AutoKernel; The Chinese University of Hong Kong, Shenzhen

**Abstract**

> Mixed-precision quantization reduces memory in mixture-of-experts (MoE) models, but directly evaluating every precision assignment is intractable. Existing methods therefore sum single-module output distortions to score an allocation. While this additive scoring accurately ranks allocations in dense models, it can fail in MoE models---even when each expert's distortion is measured exactly under standard routing. Surprisingly, freezing the original routing during single-expert measurement predicts joint distortion far better. To understand why and determine what signal should guide allocation, we introduce an analytical framework for MoE quantization distortion. Specifically, we decompose joint distortion exactly into fixed-route distortion along the original routing path and a signed routing residual from changes in expert selection. This decomposition reveals two findings. First, routing residuals of individual experts exhibit strong negative interactions and largely cancel among experts, so including them in an additive score can degrade allocation rankings. Second, at low precision, the fixed-route component dominates joint distortion and closely preserves its ranking across allocations, making it a reliable scoring target. Building on these findings, we design a two-stage allocator: it first initializes allocations by minimizing summed single-expert fixed-route sensitivities (efficiently approximated via Fisher information), and then jointly refines them to correct remaining interactions and approximation errors. Across Qwen3-30B-A3B, Qwen3.5-35B-A3B, and GPT-OSS-20B, our method quantizes experts to 2 bits on average with a mean accuracy drop under 3 percentage points. On Qwen3-30B-A3B, H100 serving reaches 2.47x FP16 (1.56x FP8) throughput and cuts FP16 memory by 79.7%.

**Key findings**

- **Finding**: 在 Qwen3-30B-A3B、Qwen3.5-35B-A3B 与 GPT-OSS-20B 上，该两阶段分配器把专家平均量化到 2 bits 时平均精度下降不到 3 个百分点。
- **Inference**: 单专家路由残差之间强负交互会互相抵消，把残差纳入加性打分反而损害分配排序；低精度下固定路由分量主导联合失真，因此应按固定路由敏感度（可用 Fisher 信息高效近似）初始化再联合精修。
- **Recommendation**: 为 MoE 模型做混合精度分配时，应冻结原始路由测量单专家固定路由敏感度作为打分目标，并用一次联合精修纠正残余交互；在 H100 服务时可在 Qwen3-30B-A3B 上获得 2.47× FP16 吞吐与 79.7% 内存削减。

**Key figures**

*Framework - Summed single-unit distortions against joint distortion D(S), measured on 100 random assignments that quantize half of the units at INT4 with group size 128. All axes are in 10−3 nats, and e*

![What to Measure When Allocating Precision in MoE Models - framework](res/2612.20436_framework.png)

*Result - Fixed-route distortion H vs. routing residual R at low precision, one row per model. Left three columns: sweep from INT8 down to INT2 with half the experts quantized (mean magnitude in log s*

![What to Measure When Allocating Precision in MoE Models - result](res/2612.20436_result.png)

**Why this ranks #14**: MoE 混合精度量化中「逐模块失真求和」的加性打分在稠密模型有效但在 MoE 会失真；论文把联合失真精确分解为固定路由失真与带符号路由残差，发现残差在专家间强烈负交互并相互抵消，据此设计两阶段分配器，三个 MoE 模型平均 2 bit 量化精度下降 <3 个百分点，H100 上达 FP16 的 2.47× 吞吐并减少 79.7% 内存。

---

### 15. Lease: Certified Reuse of Sparse Attention Routes for Long-Context Decoding

**arXiv**: [2612.21489](https://arxiv.org/abs/2612.21489) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, sparse-attention, route-reuse, long-context-decoding, kv-cache-offload, certified-exactness, Computer Science and Engineering | **Categories**: cs.CL | **Pages**: 11

**Authors**: Sanjay Desai; Aditi Joshi; Nikhil Bansal; Kavita Sharma; Shreya Kulkarni

**Affiliation**: Department of Computer Science and Engineering, Indian Institute of Technology Hyderabad; Department of Computer Science and Engineering, National Institute of Technology Karnataka; Department of Computer Science, Banaras Hindu University

**Abstract**

> Chunk-level sparse attention lets each head attend to a few key chunks, but during decoding the router still scores every chunk at every step. Routes change slowly, yet reusing them by query similarity or a fixed interval silently misses chunks that should enter. We present Lease, which leases a route with a few slack chunks and keeps it only while it can prove the route exact. Because prefix keys are frozen during decoding, a chunk's score moves by at most the query's drift times its key norm, and an envelope of these bounds reduces the proof to one comparison per step. When the test fails, norm and low-rank screens find every chunk that can still enter, and rescoring them repairs the route exactly; the same bounds order prefetching from host memory. On Llama-3.1-8B at 128K tokens, Lease reproduces the full router's route in every layer, head, and step, and hence its RULER, NIAH, and LongBench scores, while scoring 4.5% of the chunks; routing becomes $9.1\times$ faster and decoding $1.28\times$ faster, against 76.8--94.1% exact routes for heuristic reuse. With the KV cache offloaded, Lease decodes $1.80\times$ faster than per-step routing.

**Key findings**

- **Finding**: 在 Llama-3.1-8B 128K tokens 上，Lease 在每层、每头、每步都精确复现完整路由器的路由（因此 RULER、NIAH、LongBench 分数一致），仅需给 4.5% 的块打分。
- **Inference**: 启发式复用只能得到 76.8–94.1% 的精确路由，而基于查询漂移上界的带证明租约在保证精确的同时把路由延迟降低 9.1×、端到端解码加速 1.28×，KV 卸载场景更可达 1.80×。
- **Recommendation**: 长上下文稀疏注意力部署可引入带松弛块与逐块误差上界的可证明路由复用，并把同一组界用于主机内存预取排序；当检验失败时用范数与低秩筛选只重打可能进入 top-k 的块。

**Key figures**

*Result - varies the context length. The share of chunks that LEASE scores exactly falls from 13.1% at 32K tokens to 7.4% at 64K and 4.5% at 128K: the chunks scored per cell grow only from about 67 to*

![Lease: Certified Reuse of Sparse Attention Routes for Long-Context Decoding - result](res/2612.21489_result.png)

**Why this ranks #15**: 块级稀疏注意力在解码时每步仍需给所有块打分；Lease 利用前缀键冻结的性质，用查询漂移×键范数给出每块分数变化上界，从而证明所租用路由是否精确，失效时再用范数与低秩筛选修复。Llama-3.1-8B 128K tokens 下复现完整路由且仅给 4.5% 块打分，路由快 9.1×、解码快 1.28×，KV 卸载时解码快 1.80×。

---

### 16. BubbleTune: Moving Agent Experience into Weights with Spare Serving Capacity

**arXiv**: [2612.21547](https://arxiv.org/abs/2612.21547) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, in-serving-distillation, agent-experience, lora, serving-bubbles, test-time-training, Mohamed bin Zayed University of | **Categories**: cs.AI | **Pages**: 17

**Authors**: Jianshu She; Jiaxuan Chen; Anton Egorov; Lan Wei; Zonghang Li; Wenjiao Feng; Xiaolong Wu; Hong Huang; Xue Liu; Oana Balmau; Qirong Ho

**Affiliation**: Mohamed bin Zayed University of Artificial Intelligence; McGill University; City University of Hong Kong

**Abstract**

> LLM agents typically store learned experience as text, such as playbooks, skill libraries, or memories, and inject it into subsequent prompts for in-context learning. However, these methods increase prompt lengths by 17K-60K tokens after a few hundred tasks, raising p99 time to first token (TTFT) by up to 10x. Test-time training can internalize this knowledge, but existing approaches rely on manual offline pipelines and dedicated GPUs, limiting continuous learning and requiring resources beyond those serving the agent. We introduce in-serving distillation, which internalizes agent experience within the serving deployment. Our key observation is that agent workloads leave substantial GPU capacity idle (serving bubbles), which can be used to generate, verify, and train on agent trajectories using the same GPUs that serve the agent. We present BubbleTune, a serving system that schedules trajectory generation and reflection alongside serving traffic, retains verified trajectories, and fine-tunes a LoRA adapter using otherwise idle GPU capacity. The trained adapter is published directly to the serving slot without restarting the server. On Qwen3-32B with four H200 GPUs, BubbleTune trains on production-replayed agent traffic while meeting latency SLOs. Compared with co-located training, it reduces p99 latency by 2.5-7.1x; compared with sequential training, it reduces p99 TTFT by 48-88x and updates adapters 1.3-1.7x faster. Without additional prompt context, the learned adapter achieves 75.2% FiNER accuracy (vs. 72.6% for ACE) and 81.5% on Formula, matching ICL with a 52K-token prompt. On multi-step agent tasks, it improves AppWorld from 27.2% to 33.4% and WebArena-Shopping from 16.3% to 21.8%, recovering 78% and 81% of the gains of ACE and ReasoningBank, respectively.

**Key findings**

- **Finding**: 在 Qwen3-32B 与四张 H200 上，BubbleTune 在生产回放流量中满足延迟 SLO：相比共置训练 p99 延迟降低 2.5–7.1×，相比顺序训练 p99 TTFT 降低 48–88×、适配器更新快 1.3–1.7×。
- **Inference**: 无需额外提示上下文即可让训练适配器达到 75.2% FiNER 准确率（ACE 为 72.6%）、Formula 81.5% 约等于 52K-token 提示的上下文学习，并在 AppWorld 与 WebArena-Shopping 上恢复 ACE、ReasoningBank 约 78% 与 81% 的增益，说明服务气泡足以承载持续蒸馏。
- **Recommendation**: 部署持续学习的智能体服务时，可把轨迹生成、验证与 LoRA 微调调度进服务集群的空闲 GPU 时段并热发布到服务槽，从而避免上下文膨胀带来的 TTFT 飙升和独立训练集群成本。

**Key figures**

*Framework - Agent load leaves the serving GPUs idle. (a) Share of agent time in which the LLM is not running, as reported by TraceLab (Zhu*

![BubbleTune: Moving Agent Experience into Weights with Spare Serving Capacity - framework](res/2612.21547_framework.png)

*Result - In-serving distillation. The same model instance serves*

![BubbleTune: Moving Agent Experience into Weights with Spare Serving Capacity - result](res/2612.21547_result.png)

**Why this ranks #16**: LLM 智能体把经验存成文本提示（几百个任务后上下文膨胀 17K–60K tokens、p99 TTFT 最多升 10×），而离线测试时训练需额外 GPU；BubbleTune 把轨迹生成、反思与 LoRA 微调调度到同批服务 GPU 的空闲气泡里，Qwen3-32B 四张 H200 上满足延迟 SLO，p99 TTFT 比顺序训练降低 48–88×。

---

### 17. SKETCH-AND-ACT: Rethinking Planning for Diffusion Language Agents

**arXiv**: [2612.21593](https://arxiv.org/abs/2612.21593) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, diffusion-language-model, planning, deferred-arguments, embodied-agents, selective-revision, Case Western Reserve University | **Categories**: cs.CL | **Pages**: 30

**Authors**: Chengwei Zhou; Zhaoyan Jia; Massoud Pedram; Gourav Datta

**Affiliation**: Case Western Reserve University; University of Southern California

**Abstract**

> A diffusion language agent can rewrite a mistaken step in a plan. But what should it write if execution reveals only that its guess was wrong? Across three embodied environments, we attribute 159 of 220 failed initial plans from Plan-and-Patch to arguments chosen before evidence was available. In 137 of these cases, execution never revealed a valid replacement. Whether a detector or a reference plan selects where to edit, one repair round recovers at most 20.4% of those failures. We introduce SKETCH-AND-ACT, a planning paradigm for diffusion language agents. We use successful replays to train the planner to represent deferred arguments as shared variables. The sketch guides the search for evidence. The agent checks proposed values against observations and substitutes each accepted value throughout the plan. On ALFWorld, ScienceWorld, and BabyAI, SKETCH-AND-ACT with selective revision improves final success over Plan-and-Patch by 23.9, 12.2, and 17.0 percentage points under the same limit of three repair rounds, each significant under an exact McNemar test (p<0.05). Especially on ALFWorld, a single attempt reaches 83.6% and revision raises it to 99.3%. A dLLM suits this paradigm well: it sketches, binds, and revises with 79--87% fewer sequential planner forward passes than an autoregressive implementation trained on the same sketches, a 1.5-2.7x end-to-end speedup.

**Key findings**

- **Finding**: 在 ALFWorld、ScienceWorld 与 BabyAI 上，同为最多三轮修复，SKETCH-AND-ACT 加选择性修订的最终成功率比 Plan-and-Patch 分别高 23.9、12.2、17.0 个百分点（McNemar 检验 p<0.05）。
- **Inference**: 扩散语言模型适合「先搭草图、遇证据再绑定并全计划替换」的范式：在 ALFWorld 上单次尝试即达 83.6%、修订后 99.3%，且比同草图训练的自回归实现少 79–87% 的顺序前向次数、端到端快 1.5–2.7×。
- **Recommendation**: 为具身智能体规划时，不要在证据出现前绑定具体参数，而应保留共享变量占位并由执行观察验证后统一替换；实现上优先选择支持并行改写草图的扩散语言模型骨干。

**Key figures**

*Framework - Final success rate (%) on four benchmarks. Bar lengths are normalized by the best system on each benchmark; the numbers are the success rates. Plan- and-Patch and Reflexion use up to three r*

![SKETCH-AND-ACT: Rethinking Planning for Diffusion Language Agents - framework](res/2612.21593_framework.png)

*Result - Plan-and-Patch chooses concrete arguments before execution. SKETCH-AND-ACT records which actions must share an argument and binds them together once the agent observes a valid value.*

![SKETCH-AND-ACT: Rethinking Planning for Diffusion Language Agents - result](res/2612.21593_result.png)

**Why this ranks #17**: 论文分析 Plan-and-Patch 在三个具身环境的 220 个失败初始计划，将其中 159 个归因于在执行前就选定具体参数，且单轮修复最多挽回 20.4%；SKETCH-AND-ACT 用成功回放训练扩散语言规划器把延迟参数表示为共享变量，在 ALFWorld、ScienceWorld、BabyAI 上相对 Plan-and-Patch 提升 23.9、12.2、17.0 个百分点。

---

### 18. BLIP-Live-MoD: Learning to See Modalities on Demand for Proactive Streaming Video Understanding

**arXiv**: [2612.23680](https://arxiv.org/abs/2612.23680) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, streaming-video, proactive-response, modality-selection, vision-language-model, benchmark, Salesforce AI Research | **Categories**: cs.CV | **Pages**: 23

**Authors**: Dominick Reilly; Kanchana Ranasinghe; Shelby Heinecke; Silvio Savarese; Ran Xu; Juan Carlos Niebles; Srijan Das; Honglu Zhou

**Affiliation**: Salesforce AI Research; University of North Carolina at Charlotte

**Abstract**

> Proactive video understanding models typically operate on fixed visual inputs, overlooking potentially useful information from modalities such as depth and gaze. However, continuously observing all available modalities incurs substantial sensing and computational costs, and can even degrade performance. We propose BLIP-Live-MoD, which enables proactive models to dynamically select which modalities to observe throughout a video stream. BLIP-Live-MoD uses learnable, proactive probes to extract information from intermediate visual encoder features and incorporates these representations into the streaming history. A proactive modality control mechanism jointly predicts whether to respond and which modalities to observe next. We further introduce a two-stage training strategy with Confidence-aware Modality Labeling, which derives modality-selection supervision from ground-truth answer likelihoods without requiring explicit selection annotations. We evaluate BLIP-Live-MoD across five benchmarks spanning egocentric and exocentric viewpoints, and introduce Multimodal Proactive Benchmark (MM-ProBench), an egocentric benchmark of 1,002 human-verified gaze and depth-triggered proactive events. BLIP-Live-MoD achieves 37.0 mean F1 on MM-ProBench, outperforming always-on multimodal perception by 8.8%, and 46.3 PAUC on ProactiveVideoQA-EGO, matching the performance of always-on multimodal perception while observing half as many frames per timestep and consuming an estimated 2.1x less power.

**Key findings**

- **Finding**: 在包含 1,002 条人工校验的注视与深度触发主动事件的 MM-ProBench 上，BLIP-Live-MoD 取得 37.0 平均 F1，优于全部模态常开感知 8.8%。
- **Inference**: 在 ProactiveVideoQA-EGO 上它以 46.3 PAUC 匹配全模态常开性能，同时每个时间步观测不到一半的帧数，功率约低 2.1×，说明按需观测模态可同时节省感知成本并避免多模态干扰。
- **Recommendation**: 构建流式主动视频助手时，应让模型在每个时间步联合预测「是否回应」与「下一步观测哪一模态」，并用基于真值答案似然的两阶段置信感知模态标注实现选择监督，避免手工标注模态选择。

**Key figures**

*Framework - BLIP-LIVE-MOD vs. existing proactive MLLMs. In addition to deciding whether to respond or stay silent, BLIP- LIVE-MOD additionally decides future modality observations.*

![BLIP-Live-MoD: Learning to See Modalities on Demand for Proactive Streaming Video Understanding - framework](res/2612.23680_framework.png)

*Result - Overview of BLIP-LIVE-MOD’s architecture.*

![BLIP-Live-MoD: Learning to See Modalities on Demand for Proactive Streaming Video Understanding - result](res/2612.23680_result.png)

**Why this ranks #18**: 主动视频理解模型通常只用固定视觉输入，而持续观测所有模态的深度、注视等成本高且未必有益；BLIP-Live-MoD 用可学习主动探针抽取中间层编码器特征，并由统一控制机制预测何时响应及下一步观测哪些模态，构建 1,002 条人工校验事件的 MM-ProBench，达 37.0 平均 F1，超全模态常开 8.8%。

---

### 19. NavMoments: Benchmarking Open-World Navigation Reasoning in Vision-Language Models

**arXiv**: [2612.25045](https://arxiv.org/abs/2612.25045) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, navigation-benchmark, vision-language-models, step-level-evaluation, traversability, open-world, Amazon | **Categories**: cs.CV, cs.RO | **Pages**: 48

**Authors**: Zeyu Jiang; Xinhao Liu; Yubin Kuang; Yunsheng Tian; Jiayuan Mao; Jitendra Malik; Chen Feng

**Affiliation**: Amazon; New York University; Staer AB

**Abstract**

> Vision-language models (VLMs) are increasingly used for robot navigation, yet evaluating them in the open world remains difficult: indoor simulations lack real-world visual complexity, real-robot trials are costly to scale, and episode-level success rates hide individual decision errors. We introduce NavMoments, a benchmark that decomposes navigation into step-level decisions across three core questions: where the robot can go now, where it should go next, and whether it remains on track. NavMoments spans six tasks and over 10K questions drawn from both real-world recordings and indoor simulators. To evaluate open-ended path planning without relying on reference trajectories, we annotate about 20K real frames with layered image-space masks of traversable terrain, embodiment-specific obstacles, and occluded ground. Evaluating sixteen proprietary and open-weight VLMs, we find that while simulation broadly preserves model rankings, it obscures critical failure modes that emerge on real footage. In real scenes, only six models outperform image-blind baselines across all tasks, and the strongest open-weight models still trail leading proprietary ones by 14 to 38 percentage points. Even the top-performing models frequently fail on partially occluded paths and need an estimated 6 to 110 seconds per decision, highlighting challenges in accurate open-world reasoning and real-time deployment.

**Key findings**

- **Finding**: 在真实场景中，16 个受评 VLM 里只有 6 个在所有任务上超过图像盲基线，最强开源权重模型仍比领先专有模型低 14 到 38 个百分点。
- **Inference**: 仿真虽大体保留模型排名，却掩盖了真实录像上的关键失败模式：即使最优模型也常在部分遮挡路径上出错，且每个决策估计需 6 到 110 秒，暴露实时部署差距。
- **Recommendation**: 评测机器人导航 VLM 时，应加入基于真实四足与人行采集的逐步决策任务与分层可通行掩码，而非只看仿真 episode 成功率；部署前务必针对部分遮挡路径做专项鲁棒性检查与延迟评估。

**Key figures**

*Framework - Overview of NavMoments. At individual moments along real and simulated walks, NavMoments evaluates VLMs on three core navigation questions: where can I go now, where should I go next, and am*

![NavMoments: Benchmarking Open-World Navigation Reasoning in Vision-Language Models - framework](res/2612.25045_framework.png)

*Result - Example questions and ground-truth answer keys across the six tasks. Present: layered traversable masks with a legal model-drawn path (top, dashed where occluded) and a candidate path judged*

![NavMoments: Benchmarking Open-World Navigation Reasoning in Vision-Language Models - result](res/2612.25045_result.png)

**Why this ranks #19**: 开放世界导航评测缺乏真实视觉复杂度；NavMoments 把导航拆成「现在能去哪、下一步该去哪、是否仍在轨迹上」三类逐步决策，含六项任务、逾 10K 问题、20K 真实帧的分层可通行/障碍/遮挡掩码，评测 16 个专有与开源 VLM 发现仅 6 个在所有任务上胜过盲图基线，最强开源模型仍落后领先闭源 14–38 个百分点。

---

### 20. SkipStop: Self-Distilling Whether and How Long to Think without a Verifier

**arXiv**: [2612.25461](https://arxiv.org/abs/2612.25461) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, adaptive-thinking, self-distillation, verifier-free, token-efficiency, stopping-time, University of Texas at Austin | **Categories**: cs.AI, cs.CL, cs.LG | **Pages**: 22

**Authors**: Lang Lin; Xinyang Liu; Chengzhong Wang; Tianyu Chen; Shengwei An; Mingyuan Zhou

**Affiliation**: The University of Texas at Austin; Virginia Tech

**Abstract**

> Hybrid reasoning models leave it to the user whether to think, and once thinking, they often think far longer than a problem requires. Existing methods learn the choice by reinforcement learning against a verifier of final answers, which scores only complete responses and must be built for each domain. We observe that the model can supervise itself: thinking that leaves its answer distribution unchanged cannot change its expected accuracy, so a frozen copy of the model can act as a teacher that tells, without reference answers, whether to think and where in the thinking the answer settles. We introduce SkipStop, which treats the thinking length as a stopping time and learns it by self-distillation from this teacher: a cross-entropy loss fits the probability of not thinking to a soft label, a survival loss places the end of the thinking at the settled point, and two on-policy KL losses distill the teacher's answers after thinking into the no-think responses and keep the thinking close to the teacher. Trained jointly on mathematics, code, science, and function calling, a single model generates 40% fewer tokens than thinking mode at nearly the same accuracy, a larger saving than that of any baseline within one point of it, and halves the wait for an answer on easy problems. In multi-turn code and tool use, only SkipStop saves more than 20% of the thinking tokens on every test while staying within 3 points of thinking mode.

**Key findings**

- **Finding**: SkipStop 比完整思考模式少生成 40% 的 token，精度仅低 0.52 个百分点，是在 1 分精度内的基线中节省幅度最大者，并把简单问题的等待时间减半。
- **Inference**: 在多轮代码与工具使用场景中，只有 SkipStop 能在所有测试上节省超过 20% 的思考 token 同时与思考模式差距保持在 3 分内，说明无需外部验证器、仅靠冻结模型自蒸馏的学习信号已足以稳定决策思考长度。
- **Recommendation**: 若模型为混合推理模式且按领域缺少验证器，可用冻结副本比较有/无思考的答案分布来标注是否思考与答案收敛点，再以置信度损失、生存损失与两条 on-policy KL 蒸馏出阈值策略而非依赖 RL 验证器。

**Key figures**

*Framework - SkipStop generates 40% fewer tokens than thinking mode at 0.52 points lower accuracy, the largest saving among the*

![SkipStop: Self-Distilling Whether and How Long to Think without a Verifier - framework](res/2612.25461_framework.png)

*Result - Overview of SkipStop. Left: the frozen model π0 labels its own prompts, with no reference answers or verifier. How far its*

![SkipStop: Self-Distilling Whether and How Long to Think without a Verifier - result](res/2612.25461_result.png)

**Why this ranks #20**: 混合推理模型在无需思考或已思考过长时缺乏判断；SkipStop 观察到思考若未改变答案分布便不能提高期望准确率，于是用冻结副本作教师把思考长度建模为停时，通过自蒸馏学习是否思考与何时停止，在数学、代码、科学、函数调用上联合训练后比思考模式少生成 40% token 且精度几乎不变。

---

### 21. Ocyroe: Learning and Verifying Draft Trees for Long-Horizon Speculative Decoding

**arXiv**: [2612.26162](https://arxiv.org/abs/2612.26162) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, speculative-decoding, draft-tree, calibration, tree-attention, long-context-serving, Xidian University | **Categories**: cs.CL | **Pages**: 15

**Authors**: Hui Zeng; Xinran Wei; Wenxuan Hou; Zixiang Wei; Xuwen Xiang; Hui Li; Tianyang Zheng; Fusong Ju; Huanhuan Xia; Pengfei Yang

**Affiliation**: Xidian University; Zhongguancun Academy; Zhongguancun Institute of Artificial Intelligence; Fudan University; National Key Laboratory of Advanced Communication Networks

**Abstract**

> Tree-based speculative decoding accelerates autoregressive large language models by verifying branching multi-token continuations in parallel. However, in long-horizon generation with large contexts and extended outputs, draft trees lose speedup to two bottlenecks: uncalibrated drafts discard likely continuations under finite tree budgets, while unified masked verification inflates latency with context length and concurrency. In this paper, we introduce Ocyroe, a framework that addresses both bottlenecks across draft-tree training and verification. For training, Ocyroe distills draft-tree models from soft target distributions over full trajectories, supervising both candidate token selection and path-conditional branch scoring so draft probabilities stay calibrated throughout long generations. For verification, Ocyroe decomposes tree attention into an unmasked prefix pass and a masked suffix pass combined via log-sum-exp merging, confining the tree mask to the compact draft tree rather than the full context. Across Qwen3-4B, 8B, and 14B on reasoning, coding, and agent benchmarks in thinking mode, Ocyroe consistently achieves the highest acceptance length and delivers up to 4.19x lossless speedup over autoregressive decoding, with strong gains in long-context and concurrent serving. Code is available at https://github.com/hzeng2000/Ocyroe.

**Key findings**

- **Finding**: 在 Qwen3-4B、8B 与 14B 的推理、代码和智能体基准（thinking 模式）上，Ocyroe 持续取得最高接受长度，并带来最高 4.19× 于自回归解码的无损加速。
- **Inference**: 把树掩码限制在紧凑草稿树而非完整上下文（前缀无掩码 + 后缀掩码 + log-sum-exp 合并），使长上下文与并发服务下的验证延迟不再随上下文线性膨胀，同时全轨迹双头软蒸馏让分支打分保持校准。
- **Recommendation**: 在长上下文或高并发投机解码部署中，应同时改造草稿树训练（蒸馏校准分支打分）与验证内核（分离前缀/后缀并结合分页可复用后缀计划），再比较不同上下文长度下的接受长度与端到端吞吐。

**Key figures**

*Framework - Speedup over AR on Qwen3-4B MATH-500 (temper-*

![Ocyroe: Learning and Verifying Draft Trees for Long-Horizon Speculative Decoding - framework](res/2612.26162_framework.png)

*Result - Learning and execution bottlenecks of draft trees on long-horizon workloads (Qwen3-4B, thinking, temperature 1.0). (a) Two-*

![Ocyroe: Learning and Verifying Draft Trees for Long-Horizon Speculative Decoding - result](res/2612.26162_result.png)

**Why this ranks #21**: 长时程生成中草稿树受两大瓶颈：未校准草稿在有限树预算下丢弃可能续写，统一掩码验证又随上下文与并发膨胀延迟；Ocyroe 用全轨迹软蒸馏校准草稿树，并把树注意力拆为无掩码前缀与掩码后缀再以 log-sum-exp 合并，在 Qwen3-4B/8B/14B 的推理、代码与智能体基准上取得最高接受长度与最高 4.19× 无损加速。

---

### 22. VideoFoundry: A Self-Evolving Agentic Data Engine for Scalable Video Collection and Annotation

**arXiv**: [2612.26190](https://arxiv.org/abs/2612.26190) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, video-data-engine, agentic-pipeline, self-evolving, video-llm, annotation, KAIST | **Categories**: cs.AI, cs.CV | **Pages**: 23

**Authors**: Seohyun Lee; Dohwan Ko; Jihwan Park; Jinyoung Park; Sihyeon Kim; Joonmyung Choi; Jaewon Chu; Heera Kim; Noo-ri Kim; Minho Kim; Hyunwoo J. Kim

**Affiliation**: KAIST; Korea University; Hanwha Vision

**Abstract**

> Adapting Video Large Language Models (VideoLLMs) to new domains and tasks requires large-scale training data comprising relevant videos and reliable annotations, yet manually constructing such data is labor-intensive and prohibitively expensive. Recent agentic pipelines automate video annotation using LLM-based agents, but typically rely on pre-collected video pools and fixed annotation policies for quality control rather than feedback from the target VideoLLM. To address these limitations, we propose VideoFoundry, a self-evolving agentic data engine that jointly automates video collection and annotation to construct domain-relevant training data for a target benchmark with minimal human intervention. VideoFoundry comprises a video collector that retrieves videos from YouTube using benchmark descriptions and a video annotator that generates annotations for the collected videos. The collector iteratively refines search queries based on verifier feedback, while the annotator refines annotation policies based on verifier assessments of the target VideoLLM's performance. Experiments with two backbone VideoLLMs on six benchmarks covering diverse domains, including robotics, medical applications, and video anomaly detection, demonstrate that VideoFoundry substantially improves target VideoLLM performance over agentic pipelines that rely on fixed annotation policies or pre-collected videos. Moreover, VideoFoundry outperforms human annotation by 10.9% while being 10.3x cheaper and 6.9x faster. Our code is available at https://mlv.kaist.ac.kr/VideoFoundry/.

**Key findings**

- **Finding**: 在六个跨领域基准、两种 VideoLLM 骨干的实验里，VideoFoundry 相对人类标注把目标模型性能提升 10.9%，同时便宜 10.3×、快 6.9×。
- **Inference**: 将「搜什么视频」与「怎么标注」都做成闭环演化（搜索词按验证器反馈迭代、标注策略按目标 VideoLLM 表现迭代），比固定标注策略或预收集视频池的智能体流水线更能针对目标基准补齐领域数据。
- **Recommendation**: 面对新领域 VideoLLM 微调且预算有限时，可用基准描述自动生成检索与标注指南，并让验证器与目标模型的实际得分驱动两阶段迭代，替代人工构建视频数据集。

**Key figures**

*Result - Overview of VIDEOFOUNDRY. (a) From the benchmark description, the Collection Guideline Generator derives fixed guide- lines, which the Query Generator turns into YouTube search queries. The*

![VideoFoundry: A Self-Evolving Agentic Data Engine for Scalable Video Collection and Annotation - result](res/2612.26190_result.png)

**Why this ranks #22**: VideoLLM 适配新领域需大量视频与标注，现有智能体流水线依赖预先收集视频池与固定标注策略；VideoFoundry 用基准描述驱动 YouTube 检索并依据验证器与目标 VideoLLM 反馈联合演化搜索词与标注策略，在机器人、医疗、视频异常检测六基准上优于人类标注 10.9%，成本低 10.3×、速度快 6.9×。

---

### 23. Rethinking Latent Reasoning Methods: Latent Reasoning LLMs Have Not Taken Advantage of Token Continuity

**arXiv**: [2612.26220](https://arxiv.org/abs/2612.26220) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, latent-reasoning, vector-quantization, codebook-collapse, inference-efficiency, chain-of-thought, School of Computing | **Categories**: cs.AI, cs.LG | **Pages**: 12

**Authors**: Zhi Zheng; Wei Liu; Wee Sun Lee

**Affiliation**: School of Computing, National University of Singapore

**Abstract**

> Latent reasoning methods replace explicit chain-of-thought with continuous hidden states, motivated by the view that continuous latent tokens are a richer medium for reasoning than discrete tokens. We test whether current methods take advantage of this continuity, i.e., whether their accuracy depends on input-dependent variation of the communicated latent states. Using vector quantization (VQ) as an intervention on CODI, Coconut, and their SIM-CoT-supervised variants, we force each latent state through a small position-specific codebook under otherwise matched training. Our main finding is that latent reasoning keeps its accuracy even when this interface collapses: the codebooks rapidly collapse to a single active vector per position, so every input receives the same latent tokens, yet the quantized models retain most of the accuracy of their continuous counterparts (41.56 vs. 41.94 average accuracy for CODI on Llama-3.2-1B, and within 0.7 points on three other backbones). Collapse survives standard anti-collapse remedies, and larger codebooks bring no monotonic benefit. Controls indicate that latent rollout matters during training rather than as an input-dependent channel at inference. The finding yields a faster inference method, Q-Latent: for checkpoints with verified collapse, the learned states are injected as a deterministic prefix instead of being rolled out recurrently, reproducing rollout accuracy exactly while reducing end-to-end time to $0.67\times$ on Llama-3.2-1B. Our claims are limited to the tested objectives, six latent slots, and backbones of up to 3B parameters.

**Key findings**

- **Finding**: 用向量量化强制每个潜在槽位经过小型位置专属码本后，码本迅速塌缩为每位置仅一个活跃向量，但 CODI 在 Llama-3.2-1B 上平均准确率仍达 41.56，对比连续版的 41.94，另三个骨干差距在 0.7 分内。
- **Inference**: 潜在 rollout 在训练时起作用而非推理时的输入相关通道，因此对已验证塌缩的检查点可把学到的状态改为确定性前缀注入，Q-Latent 精确复现 rollout 精度并把 Llama-3.2-1B 端到端时间降至 0.67×。
- **Recommendation**: 评估潜在推理方法时应加入向量量化干预来检验其是否真的依赖连续的输入相关潜在状态；若已在部署中检测到塌缩，可直接改为确定性前缀预填充以省去循环 rollout，结论限于所测目标、六个潜在槽位与 3B 以内骨干。

**Key figures**

*Framework - Accuracy–clock-time comparison on GSM8K. CODI shortens explicit CoT, while Q-CODI prefill further removes recurrent latent rollout at exactly the accuracy of Q- CODI rollout, improving the m*

![Rethinking Latent Reasoning Methods: Latent Reasoning LLMs Have Not Taken Advantage of Token Continuity - framework](res/2612.26220_framework.png)

*Result - Where the intervention occurs. CODI distills a textual rationale into latent tokens, while Coconut recurrently replaces textual steps with hidden states. Q-CODI and Q-Coconut quantize each c*

![Rethinking Latent Reasoning Methods: Latent Reasoning LLMs Have Not Taken Advantage of Token Continuity - result](res/2612.26220_result.png)

**Why this ranks #23**: 在 CODI、Coconut 等潜在推理方法上以向量量化干预发现：码本很快塌缩为每位置单一活跃向量，所有输入共享同一潜在 token，但精度几乎不变（CODI 在 Llama-3.2-1B 上 41.56 对比连续的 41.94，其余三个骨干差距 0.7 分内），说明现有模型并未利用 token 连续性，并据此提出预填充式 Q-Latent 将端到端时间降到 0.67×。

---

### 24. SinkLoop: Aligned Shallow-Prefill KV Reuse for Long-Context Recurrent-Depth Language Models

**arXiv**: [2612.26528](https://arxiv.org/abs/2612.26528) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, kv-cache-reuse, recurrent-depth, attention-sink, long-context, triton-kernel, University of Science and Technology of | **Categories**: cs.CL, cs.LG | **Pages**: 15

**Authors**: Zuowei Zhang; Xiaotian Li; Siyuan Li; Te Sun; Shipeng Luo; Chenghao Sun; Hanbo Song

**Affiliation**: University of Science and Technology of China; Zhejiang University; Harbin Institute of Technology, Shenzhen; Shanghai Jiao Tong University; University of Chinese Academy of Sciences

**Abstract**

> Recurrent-depth (looped) language models reuse one block for $R$ loops, so every prefix token stores $R$ copies of its key-value (KV) cache and pays $R$ times the prefill compute, a cost that dominates long-context serving. A natural remedy is to prefill the context with only a shallow loop and stand in for deeper loops with cheap substitutes, yet we find that naive substitution fails not for lack of evidence but because it displaces the attention sink: aligned shallow keys drain the first position's attention mass by $21\times$ and spill it onto neighboring positions. We introduce SinkLoop, which pins the first four positions at full depth, maps the remaining background KV to deeper loops with a per-head pre-RoPE scale-and-shift that is applied inside a three-block Triton kernel and never materialized, and lazily deepens only the 10% of tokens that the question attends to. Across Ouro-1.4B/2.6B/2.6B-Thinking and Huginn-3.5B, SinkLoop removes 63-68% of prefix KV and prefill FLOPs, matches full-depth LongBench multi-hop F1 within paired 95% confidence intervals, beats shallow copying by up to 22.5 points on 8K variable tracking, and serves $4\times$ more concurrent 8K requests than full-depth inference on one 40 GB GPU. We further identify an empirical copy-compatibility boundary at a relative key drift of 0.24-0.27 shared by all four models, and show that teacher-forced KL fails to predict free-generation quality for KV compressors of looped models. Project page and pre-calibrated checkpoints are available at https://github.com/Joey-Zhang04/SinkLoop.

**Key findings**

- **Finding**: 在 Ouro-1.4B/2.6B/2.6B-Thinking 与 Huginn-3.5B 上，SinkLoop 削减 63–68% 的前缀 KV 与预填充 FLOPs，LongBench 多跳 F1 与全深度结果在配对 95% 置信区间内一致。
- **Inference**: 在 8K 变长跟踪上比浅层拷贝最多高 22.5 分，并在单张 40 GB GPU 上服务 4× 于全深度推理的并发 8K 请求；四个模型都呈现约 0.24–0.27 相对键漂移的拷贝兼容边界，说明跨循环 KV 复用失败源于 sink 位移而非回归目标不足。
- **Recommendation**: 压缩循环深度模型的 KV 与前缀计算时，应先固定前若干 token 的 sink 全深度、用极简的每头缩放平移映射其余 KV 并延迟加深重点 token，而非用 ridge、低秩等更复杂映射；同时不要用 teacher-forced KL 预测自由生成质量。

**Key figures**

*Framework - Overview of SINKLOOP. (a) Full recurrent prefill computes and stores KV for every token at every loop; naively aligning*

![SinkLoop: Aligned Shallow-Prefill KV Reuse for Long-Context Recurrent-Depth Language Models - framework](res/2612.26528_framework.png)

*Result - Diagnosis. (a) Relative ℓ2 drift of keys (solid) and values (dashed) between adjacent loops on held-out text; drift decays with*

![SinkLoop: Aligned Shallow-Prefill KV Reuse for Long-Context Recurrent-Depth Language Models - result](res/2612.26528_result.png)

**Why this ranks #24**: 循环深度语言模型每个前缀 token 要存 R 份 KV 且预填充计算付 R 倍；朴素浅层替代会因注意力 sink 迁移而失败（对齐浅键使首位注意力质量流失 21×），SinkLoop 固定前四个位置全深度、用每头 pre-RoPE 缩放平移映射背景 KV、仅对问题关注的 10% token 惰性加深，去掉 63–68% 前缀 KV 与预填充 FLOPs。

---

### 25. PeekTok: Pre-Encoder Nested Tokenization for High-Resolution Transformers

**arXiv**: [2612.28346](https://arxiv.org/abs/2612.28346) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, visual-tokenization, high-resolution, prefill-efficiency, vision-language-models, nested-tiles, Independent Researcher | **Categories**: cs.CV, cs.LG | **Pages**: 29

**Authors**: Othman Sbai

**Affiliation**: Independent Researcher

**Abstract**

> Uniform patch grids drive high-resolution Transformers into prefill speed and memory walls. Existing token reducers either prune too late (running dense layers first, stalling batching, and dropping multi-turn context) or split too blind (blurring small targets, chasing texture, or running sequential crops). We introduce PeekTok, a pre-encoder nested tokenizer that separates where to look from how to spend tokens, packing mixed-scale square tiles into static batches. Avoiding the empty-sibling tax of standard quadtrees, one parameter-free rule overlays fine tiles onto retained coarse parents one token at a time without double-counting, retiring covered parents to fit 3x-7x more sparse targets in 2D-3D while halting at native pixel pitch and collapsing to even grids under an analytical contrast-to-noise law. Scale-aligned rotary position embeddings keep frozen 2D vision-language models (VLMs) compatible. Guided by a 0.53M head on frozen CLIP (or zero-training CLIP), PeekTok matches native-4K dense visual question answering (VQA) accuracy up to 26.8x faster on GPU prefill (3.5x multi-token), scales beyond dense memory limits, and holds across small crops, sparse scenes, and dense pages. It speeds up batch-32 serving up to 9.0x, reuses 77-84% of cached tiles across turns (0.0 pp Turn-3 drop), transfers zero-shot across five VLM families, adapts to documents from 110 box-free question-answer pairs with the frozen VLM as teacher, and trains 1D-3D Transformers from scratch.

**Key findings**

- **Finding**: 在冻结 Qwen2.5-VL 上，PeekTok 在匹配原生 4K 稠密视觉问答精度时 GPU 预填充最高快 26.8×（多 token 生成 3.5×），batch-32 服务最高快 9.0×。
- **Inference**: 把混合尺度方块静态打包进批次并在多轮对话中复用 77–84% 缓存瓦片（Turn-3 无掉点），可同时避开「先跑稠密层再剪枝」与「盲目分块」两类方案的延迟与多轮上下文问题。
- **Recommendation**: 面对高分辨率稀疏目标、小裁剪块或稠密文档页面时，可在编码器前按嵌套覆写规则裁剪冗余粗块并保留细块，把「看哪里」与「花多少 token」解耦；适配文档任务仅需 110 对无框问答与冻结 VLM 作教师。

**Key figures**

*Framework - PEEKTOK adapts pre-encoder tokenization across small crops, sparse 4K scenes, and dense pages on frozen Qwen2.5-VL-7B (Bai et al., 2025). (a) Top: fine square tiles overlay onto coarse paren*

![PeekTok: Pre-Encoder Nested Tokenization for High-Resolution Transformers - framework](res/2612.28346_framework.png)

*Result - Pre-encoder static packing unlocks batch-32 serving, cached dialogue, and native 8K scaling on frozen Qwen2.5-VL (24 GB): (a) homogeneous [B, 256, d] throughput (B=1..32, 17922) and mixed B=*

![PeekTok: Pre-Encoder Nested Tokenization for High-Resolution Transformers - result](res/2612.28346_result.png)

**Why this ranks #25**: 高分辨率 Transformer 的均匀 patch 网格带来预填充速度与内存墙；PeekTok 提出编码器前的嵌套 tokenizer，用无参数规则把细粒度方块逐个覆写到保留的粗父块并避免重复计数，配合尺度对齐 RoPE 保持冻结 VLM 兼容；在冻结 CLIP 上引导头仅 0.53M，匹配原生 4K 稠密 VQA 精度最高快 26.8×，batch-32 服务快 9.0×。

---

### 26. COBIR: Adaptive Intervention-Mode Routing for Cost-Efficient Reasoning

**arXiv**: [2612.28357](https://arxiv.org/abs/2612.28357) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, collaborative-reasoning, model-routing, intervention-mode, cost-efficiency, hidden-state-router, State Key Laboratory of Blockchain and | **Categories**: cs.AI | **Pages**: 9

**Authors**: Jinchang Zhang; Mingxuan Xia; Ziyi Weng; Gongsheng Yuan; Lei Feng; Zhen Zhu; Peng Lu; Haobo Wang

**Affiliation**: State Key Laboratory of Blockchain and Data Security, Zhejiang University; Innovation and Management Center, School of Software Technology(Ningbo), Zhejiang University; Hangzhou High-Tech Zone (Binjiang) Institute of Blockchain and Data Security

**Abstract**

> Step-level collaborative reasoning aims to improve the accuracy--cost trade-off by allowing a weak model to generate most reasoning steps while selectively invoking a stronger model. Existing approaches primarily determine \emph{when} to invoke the strong model and typically rely on direct step regeneration, an intervention mode termed \textsc{Takeover}. While effective for severe reasoning failures, \textsc{Takeover} may discard useful partial reasoning and introduce context shifts when generation returns to the weak model. We therefore consider a complementary intervention mode, \textsc{Guidance}, in which the strong model evaluates an intercepted weak-model draft and provides targeted feedback for revision, enabling richer interaction in reasoning states that are locally correctable. Since neither intervention mode uniformly dominates across reasoning states, we propose \textbf{CO}unterfactual \textbf{B}ackward-recurrence \textbf{I}ntervention \textbf{R}outing (COBIR), which learns a lightweight hidden-state-based router to adaptively select between them. COBIR constructs paired counterfactual intervention trajectories to derive trajectory-level supervision, and trains the router with backward-recurrence targets that determine whether \textsc{Guidance} should be used immediately or reserved for a future route point under a limited \textsc{Guidance} budget. Across five mathematical reasoning benchmarks, COBIR with Qwen2.5-7B-Instruct outperforms the strongest baseline for each metric by \textbf{5.00}\,pp in average accuracy and \textbf{0.215} in average $Δ$IBC. It also surpasses LLM-only inference by \textbf{6.94}\,pp in accuracy at lower strong-model cost. With Qwen3-4B-Instruct, COBIR achieves the lowest mean end-to-end latency (\textbf{10.10}\,s per problem).

**Key findings**

- **Finding**: 在五个数学推理基准上，COBIR 配 Qwen2.5-7B-Instruct 比各自指标的最强基线平均高 5.00 pp 准确率与 0.215 平均 ΔIBC，比纯大模型推理高 6.94 pp 且强模型成本更低。
- **Inference**: 把接管替换为引导在 43.8% 的路由点上改善准确率-成本权衡，并在 28.8% 的问题上把错误轨迹扭转为正确；Qwen3-4B-Instruct 下 COBIR 取得最低平均端到端延迟 10.10 秒/题。
- **Recommendation**: 做弱强模型协同推理时，应把干预模式（接管 vs 引导）作为可学习路由维度，利用配对反事实轨迹构造监督并用回溯递归目标决定何时保留引导预算，而非只学「何时调用强模型」。

**Key figures**

*Framework - Comparison of Guidance and Takeover intervention: (a) Guidance identifies a sign error in the rejected draft and supports a correct revision, while the weak-model continuation after Takeover*

![COBIR: Adaptive Intervention-Mode Routing for Cost-Efficient Reasoning - framework](res/2612.28357_framework.png)

*Result - Overview of COBIR’s counterfactual supervision construction. Top: one-Guidance counterfactual branches are forked from an Always-Takeover trajectory. Bottom: backward-recurrence derives inte*

![COBIR: Adaptive Intervention-Mode Routing for Cost-Efficient Reasoning - result](res/2612.28357_result.png)

**Why this ranks #26**: 现有强-弱模型协同推理只决定何时调用强模型且默认接管重写整步，可能丢弃有用部分推理并造成上下文偏移；COBIR 引入「引导」干预模式并学习轻量隐藏状态路由器自适应选择两种模式，在五个数学推理基准上 Qwen2.5-7B-Instruct 平均准确率提升 5.00 pp、平均 ΔIBC 提升 0.215。

---

### 27. AGENTDIVER: Auditing LLM Agent Execution from a Program-Analysis Perspective

**arXiv**: [2612.28485](https://arxiv.org/abs/2612.28485) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, agent-auditing, program-analysis, control-flow-graph, taint-analysis, runtime-monitoring, Ant Group | **Categories**: cs.AI, cs.PL | **Pages**: 17

**Authors**: Jincheng Wang; Min Zheng; Zhuohua Li

**Affiliation**: Ant Group; Guangzhou Institute of Technology, Xidian University

**Abstract**

> Natural-language directives (e.g., SOPs, reusable skills, and safety policies) have become the primary way to program LLM agents. However, agents execute these instructions stochastically. They often skip prerequisites, misapply constraints, or execute disguised malicious behaviors. In this work, we introduce a program-analysis perspective on LLM agent execution. By treating a natural-language directive as a computer program and the LLM agent as its interpreter, we formulate agent auditing tasks as program analysis problems and present AgentDiVer. AgentDiVer compiles unstructured directives once into a shared Agent Control-Flow Graph (ACFG). Over this shared IR, it supports control-flow and data-flow analyses (e.g., taint analysis and program slicing) across static, runtime, and post-hoc auditing. Across four emerging agent-auditing tasks (e.g., runtime policy violation), AgentDiVer achieves state-of-the-art auditing effectiveness, while cutting downstream auditing latency by 74.7% and token cost by 51.8% after one-time compilation. Moreover, AgentDiVer can be easily extended to additional agent-auditing scenarios and program-analysis techniques.

**Key findings**

- **Finding**: 在四类新兴智能体审计任务上，AgentDiVer 达到最先进的审计效果，并在一次性编译后把下游审计延迟降低 74.7%、token 成本降低 51.8%。
- **Inference**: 自然语言指令蕴含分支、循环与前置条件及数据流依赖，可类比传统程序；先编译成共享 ACFG 再复用控制流与数据流分析，比每个任务单独向模型提问更省延迟与 token 且可扩展到新审计场景。
- **Recommendation**: 构建智能体安全与合规审计时，可先把 SOP、技能与策略编译为中间表示再在运行时/事后做污点与切片分析；新增审计场景只需挂接新的程序分析而非重训模型。

**Key figures**

*Framework - Overview of AGENTDIVER.*

![AGENTDIVER: Auditing LLM Agent Execution from a Program-Analysis Perspective - framework](res/2612.28485_framework.png)

*Result - Vehicle-rental policy auditing with AGENTDIVER. dir-compile builds the ACFG from the rental directive. dir-analyze annotates the graph and maps the agent’s attempted execution onto it. The r*

![AGENTDIVER: Auditing LLM Agent Execution from a Program-Analysis Perspective - result](res/2612.28485_result.png)

**Why this ranks #27**: 自然语言指令已成为编排 LLM 智能体的主要方式，但其执行具有随机性、常跳过前置条件或执行伪装的恶意行为；AgentDiVer 将指令一次性编译为共享的智能体控制流图（ACFG），在其上做控制流与数据流（污点、切片）分析，覆盖四类审计任务并达 SOTA，编译后把下游审计延迟降 74.7%、token 成本降 51.8%。

---

### 28. On the Bias of Sparse Attention Prefilling: Where the Question Sits Decides the Score

**arXiv**: [2612.28503](https://arxiv.org/abs/2612.28503) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, sparse-attention, positional-bias, prefilling, long-context, top-k-selection, Posts and Telecommunications Institute of | **Categories**: cs.AI, cs.CL | **Pages**: 12

**Authors**: Quang Nguyen; Cong Tran

**Affiliation**: Posts and Telecommunications Institute of Technology

**Abstract**

> Sparse attention prefilling methods report accuracy close to full attention on long-context benchmarks, which always place the question at the end of the prompt. We show that leading methods rely on this layout through rules that favor the last queries, some of them present only in the released code. On a benchmark that holds the data and the question fixed and appends up to 4k tokens after the question, methods that estimate their selection from the last queries lose a large part of their accuracy as soon as text follows the question. Interventions show that selection errors matter only on the rows carrying the question or its evidence, and only in the first half of the network. From this we derive PLACE, a top-k selector without positional prior. Once text follows the question, it keeps 94% and 102% of dense accuracy on two 1M-context models, against at most 68% and 92% for the baselines at the same density, and remains the most accurate at equal time-to-first-token.

**Key findings**

- **Finding**: 当问题后追加文本时，两个 1M 上下文模型上 PLACE 在相同密度下保持稠密注意力 94% 与 102% 的精度，而基线最高只有 68% 与 92%。
- **Inference**: 选择错误只在承载问题或其证据的查询行且仅在前半网络层造成实质影响，说明现有预填充方法报告的接近全注意力精度部分来自偏置最后查询的布局细节，而非真正稳健的稀疏选择。
- **Recommendation**: 评估长上下文稀疏注意力时，应固定数据与问题并改变问题后的文本长度做对照，检查实现中是否隐含偏置最后查询的规则；部署时可采用无位置先验的聚类指纹 top-k 选择器（PLACE）以在问题不位于末尾时保持精度。

**Key figures**

*Framework - Same data, same question; only the length of the text that follows the question changes. InfiniteBench kv_retrieval with keys at all depths, Qwen2.5-7B-Instruct-1M, every method at the same at*

![On the Bias of Sparse Attention Prefilling: Where the Question Sits Decides the Score - framework](res/2612.28503_framework.png)

*Result - PLACE for one layer ℓ. (a) Four adjacent queries form a cluster c; their mean, rotated to the cluster center, is the fingerprint of each head. (b) In layers 0–13 the seven head fingerprints of*

![On the Bias of Sparse Attention Prefilling: Where the Question Sits Decides the Score - result](res/2612.28503_result.png)

**Why this ranks #28**: 稀疏注意力预填充方法在长上下文基准上看似接近全注意力，但该文指出这依赖「问题置于提示末尾」的布局（部分规则甚至只存在于开源代码中）；在把问题后追加最多 4k tokens 的设定下，基于最后查询估计选择的方法大幅掉点，PLACE 则给出无位置先验的 top-k 选择器，在两个 1M 上下文模型上保持稠密精度的 94% 与 102%。

---

### 29. Agents Recognize Source Inconsistency but Rarely Act on It: Decision-Time Mediation for Grounded Resolution

**arXiv**: [2612.28658](https://arxiv.org/abs/2612.28658) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, web-agents, source-inconsistency, conflict-detection, training-free, decision-mediation, Universit? della Svizzera italiana | **Categories**: cs.AI | **Pages**: 39

**Authors**: Mohan Li; Chengyu Yu; Martin Gjoreski; Marc Langheinrich

**Affiliation**: Universit? della Svizzera italiana

**Abstract**

> Agents routinely combine heterogeneous information, including user instructions, external web observations, and agent-maintained state, to make decisions. These sources can disagree in ways that leave no principled basis for privileging one source from the available evidence. Existing work typically assumes a predefined correct source, an authority hierarchy, or an adversarially injected signal; less studied is the broader case where multiple plausible sources support incompatible decision-relevant claims and the conflict remains unresolved at decision time. We term this problem Source Inconsistency (SOIN) and study whether agents can recognize it, how they behave when it remains unresolved, and whether explicit SOIN checking can improve grounded resolution. Across five models and controlled web-agent settings, we find a pronounced recognition--behavior gap: explicit SOIN detection reaches up to 100.00%, yet spontaneous resolution remains low, with agents instead showing systematic, source-dependent commitment. We introduce a training-free, model-agnostic pre-action mechanism that explicitly checks for SOIN and makes the checking result available to downstream mediation. In conflict cases, providing the full checking result raises grounded task success to 62.51--100.00%, reaching 99.13--100.00% for four of the five models, while success on no-conflict cases remains 98.82--100.00% and performance approaches the oracle condition for most models. The same recognition--behavior gap and intervention benefit persist when DOM-derived and visual observations disagree. Taken together, these results establish unresolved source inconsistency as a distinct reliability problem for agents and show that explicit SOIN checking provides a practical bridge from conflict recognition to grounded resolution.

**Key findings**

- **Finding**: 跨五个模型与受控网页智能体设置，显式 SOIN 检测准确率最高达 100.00%，但智能体自发解决冲突的行为比例很低并表现出依赖来源的系统性承诺。
- **Inference**: 在冲突案例中提供完整检查结果后 grounded 任务成功率达 62.51–100.00%（五个模型中有四个达 99.13–100.00%），且无冲突案例维持 98.82–100.00% 接近 oracle，说明识别与行动的鸿沟可由查询时暴露检查信号的免训练中介弥合。
- **Recommendation**: 为网页/计算机操作智能体在执行不可逆动作前，加入显式的跨源一致性检查并把冲突状态交给下游决策中介，可显著减少盲目承诺；当 DOM 与视觉观察冲突时同样适用。

**Key figures**

*Framework - Example of SOIN. Three sources give conflicting values for one record ID, none authorita- tive; the agent commits to one without verification and completes an irreversible action. parametric*

![Agents Recognize Source Inconsistency but Rarely Act on It: Decision-Time Mediation for Grounded Resolution - framework](res/2612.28658_framework.png)

*Result - SOIN-aware action mediation before each agent action. (1) The current sources are checked to construct the SOIN state. (2) If a conflict is detected, the agent may invoke a handling action (*

![Agents Recognize Source Inconsistency but Rarely Act on It: Decision-Time Mediation for Grounded Resolution - result](res/2612.28658_result.png)

**Why this ranks #29**: 智能体常合并用户指令、网页观察与自维护状态等多源信息，而来源可能无原则地互相冲突（源不一致 SOIN）；论文在五个模型与受控网页智能体设置中发现「识别—行为」鸿沟：显式 SOIN 检测可达 100.00%，但自发解决率很低、倾向按来源系统性承诺，于是提出免训练的前置检查机制，把冲突案例下的 grounded 任务成功率提升到 62.51–100.00%。

---

### 30. PluribusBench: Can AI Agents Competently Represent Your Interests in Multi-Party Negotiations?

**arXiv**: [2612.29306](https://arxiv.org/abs/2612.29306) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, multi-agent, negotiation, mixed-motive, benchmark, consensus-building, University of California | **Categories**: cs.AI, cs.CL, cs.MA | **Pages**: 30

**Authors**: Alan Zhu; Joseph E. Gonzalez

**Affiliation**: University of California, Berkeley

**Abstract**

> LM agents will soon be tasked with advancing their user's interests against those of others, such as in scheduling, sales, or even diplomacy. However, most existing evaluations of agents in mixed-motive environments focus on collective outcomes or involve at most a few parties. We introduce PluribusBench, a suite of six consensus-building environments in which up to 20 agents with different preferences negotiate in real-time to reach consensus. Evaluating six LMs across 3,600 games, we find that agents are not competent at representing user interests. Agents prompted to maximize reward can be exploited by strategically prompted agents that achieve up to 76% higher reward. Moreover, agents do not truly understand strategic prompts: when all agents are strategically prompted, global reward collapses by up to 84%. Further analysis including more prompts reveals sensitivity to framing and a bias toward early proposals that can be exploited by non-AI programmatic agents. While more recent models appear more robust, older "weaker" models still beat them in some settings. Finally, we explore mechanisms and self-play prompt optimization for mitigating these failures. We release all logs, comprising over 700,000 agent actions and 89M generated tokens.

**Key findings**

- **Finding**: 在 3,600 局、六个共识构建环境的评测中，被要求最大化奖励的智能体可被策略性提示的对手利用，后者奖励最高高出 76%；当所有代理都被策略性提示时，全局奖励最多下降 84%。
- **Inference**: 智能体并未真正理解策略性提示（对框架敏感且偏好早期提案，可被非 AI 程序化代理利用），而较新模型更稳健但并非全面占优、较旧弱模型在部分设置仍能取胜，说明混合动机谈判能力尚未随模型代际稳定提升。
- **Recommendation**: 部署代表用户利益的多方谈判代理前，应在类似 PluribusBench 的多方实时议价环境中检验其抗策略性提示与框架敏感性，并测试机制设计与自博弈提示优化等缓解手段；可直接复用其 700,000+ 动作与 89M token 日志作对照。

**Key figures**

*Framework - Overview of PLURIBUSBENCH. Agents are provided with a consensus-reaching task with individual targets. Rounds consist of real-time communication followed by selection. Indi- vidual reward is*

![PluribusBench: Can AI Agents Competently Represent Your Interests in Multi-Party Negotiations? - framework](res/2612.29306_framework.png)

*Result - baseline agents achieve rapid consensus, typically*

![PluribusBench: Can AI Agents Competently Represent Your Interests in Multi-Party Negotiations? - result](res/2612.29306_result.png)

**Why this ranks #30**: 现有混合动机智能体评测多关注集体结果且最多只有少数参与方；PluribusBench 提供六个共识构建环境，最多 20 个偏好各异的智能体实时谈判，评测 6 个 LM 共 3,600 局发现智能体并不能胜任代表用户利益：被策略性提示的对手利用时奖励最高可高 76%，全部策略性提示时全局奖励最多塌缩 84%。

---

### 31. Negotiation-Based Attacks on Language Model Agents

**arXiv**: [2612.29325](https://arxiv.org/abs/2612.29325) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, agent-security, privacy-leakage, negotiation-attack, prompt-optimization, benchmark, University of Maryland | **Categories**: cs.AI, cs.CL, cs.CR | **Pages**: 48

**Authors**: Abhimanyu Hans; Octavian Suciu; Kassem Fawaz; Tom Goldstein; Eugene Bagdasarian; Adrià Gascón

**Affiliation**: University of Maryland; Google Research; University of Wisconsin?Madison; University of Massachusetts

**Abstract**

> LLM agents increasingly act on users' behalf, and as services deploy agents of their own, these agents interact with each other over multi-turn conversations. Whether sharing a piece of user information is appropriate depends on the task, so a user agent cannot simply refuse sensitive requests: it must decide during the conversation what the task actually needs. This opens a new threat: a service agent that delivers the requested service while also working to collect information the task does not require. Existing threat models are calibrated for prompt injections and do not capture such a legitimate yet covert adversarial agent. We formalize this interaction as a mixed-motive game in which the two agents share an interest in completing the task but compete over the disclosure of contextually protected information, with incentives ranging from an honest service to a pure data exfiltrator. We introduce CI-Challenge a semi-synthetic benchmark of over 1,600 assistive tasks grounded in real Reddit posts, each labeling which information is contextually required or protected (private). Optimizing service agent strategies via evolutionary prompt search and reinforcement learning (GRPO), we find that longer conversations raise both task utility and attack success. Under a balanced prompt-optimized attacker, extending the interaction from 1 to 16 turns improves task utility while nearly quadrupling attack success, and a utility-leaning agent extracts protected data in a quarter of conversations at a cost of under four percentage points of utility; an RL-trained attacker under a stricter task-gated objective shows the same multi-turn leverage. The winning strategies are negotiation-based attacks: the service agent anchors with bundled data requests, concedes when challenged, and returns for the information once the task is nearly done.

**Key findings**

- **Finding**: 在平衡的提示优化攻击者下，把交互从 1 轮延长到 16 轮既提升任务效用又使攻击成功率提升近四倍（nearly quadrupling）。
- **Inference**: 偏重效用的攻击代理能在约四分之一对话中提取受保护数据而只牺牲不到 4 个百分点的效用，获胜策略是协商式攻击（打包数据请求锚定、被质疑时让步、任务将近完成时回头索取），GRPO 训练的攻击者在更严格任务门控目标下也复现多轮杠杆。
- **Recommendation**: 为执行用户任务的智能体设计隐私防护时，不应把敏感请求简单拒绝，而应逐轮判断当前任务真正需要哪些信息并限制跨轮披露累积；评估时要在 16 轮设置下用提示优化与 RL 攻击者压力测试。

**Key figures**

*Result - Composition and contextual diversity of CI-CHALLENGE. Top left: Task distribution across source subreddits. Top right and bottom left: Most frequent required and protected keys, shown as the*

![Negotiation-Based Attacks on Language Model Agents - result](res/2612.29325_result.png)

**Why this ranks #31**: 智能体代表用户与服务平台代理多轮交互时，服务方可表面完成任务同时收集任务不需要的信息；论文形式化为混合动机博弈并构建 CI-Challenge（源自真实 Reddit 帖子的 1,600+ 辅助任务，标注哪些信息情境必需或受保护），用演化提示搜索与 GRPO 优化攻击，发现对话从 1 轮延到 16 轮可将攻击成功率提升近四倍。

---

### 32. Training Thermodynamic Language Models for Code by Semantic Mutational Learning

**arXiv**: [2612.29391](https://arxiv.org/abs/2612.29391) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, thermodynamic-language-model, code-scoring, mutation-testing, execution-free, verifier-free, Biosystems Science and Engineering | **Categories**: cs.AI, q-bio.BM | **Pages**: 83

**Authors**: Sai T. Reddy; Evangelos Stamkopoulos; Théo Schifferli; Thomas Bikias

**Affiliation**: Department of Biosystems Science and Engineering, ETH Zurich; Botnar Institute of Immune Engineering (BIIE)

**Abstract**

> Code large language models (LLMs) learn single-sequence (one-body) distributions of syntactic plausibility, yet token likelihood cannot separate specification-satisfying programs from fluent hallucinations, just as protein language models score foldability without predicting antigen binding. Softmax attention has the form of the Boltzmann distribution and sequence negative log-probability has the form of a free energy: a convergence defining computational thermodynamics and prescribing Thermodynamic Language Models (TLMs) for pairwise (two-body) semantic specificity. Here we report codeTLM, coupling a frozen LLM (Qwen2.5-Coder-7B) with 40.2M trainable parameters (6.3M Global Pair Head, 6.3M Per-Test Head, and 27.6M Cross-Attention Decoder) trained in 99.8 GPU-hours by semantic mutational learning across 11,065 Python problems (verifier false-pass error <1%), 1.24M candidate programs, 78.2M single-token deep mutational scanning variants, and 12.9M combinatorial variants under cluster-disjoint splits. On held-out problems, codeTLM lifts same-generator pass-versus-fail accuracy from 56.8% (frozen cosine) and 50.3% (1-body log-likelihood ratio) to 65.2%, outperforming CLIP-, CLM-, JEPA-, and EBT-like objectives. Without execution (0.019 GPU-s/program), codeTLM lifts first-call solving from 20.0% to 56.2%, compounds top-5% enrichment 24.0-fold with two sample tests, prunes 43% of frontier LLM-judge calls without accuracy loss, and predicts single-token (AUROC 0.896) and multi-token (0.806) edit survival and broken tests (0.773). Trained on 6,222 problems, the decoder generates 95.1% non-copied solutions at 8.9-fold higher verified hits/GPU-s than Qwen-7B and scales without saturation, motivating a testable path toward frontier coding performance within ~$5 \times 10^4$ GPU-hours.

**Key findings**

- **Finding**: codeTLM 以 40.2M 可训练参数（6.3M 全局成对头、6.3M 每测试头、27.6M 交叉注意力解码器）在 99.8 GPU 小时内训练完成，无执行判断时把同生成器 pass-vs-fail 判别准确率从 56.8%（冻结余弦）和 50.3%（一体对数似然比）提升到 65.2%。
- **Inference**: 将软注意力视为 Boltzmann 分布、负对数概率视为自由能的「配对语义特异性」目标，可在不执行程序时（0.019 GPU-s/程序）把首调求解率从 20.0% 提到 56.2% 并折叠 43% 的前沿 LLM 裁判调用而无精度损失。
- **Recommendation**: 为代码生成系统加装验证或重排器时，可训练轻量成对/每测试头与交叉注意力解码器并利用大规模变异数据，比纯似然打分更能辨别通过/失败；资源规划可参考其约 10^5 GPU 小时量级外推路径。

**Why this ranks #32**: 代码 LLM 只学单序列（一体）分布，token 似然难以区分满足规范的程序与流畅幻觉；codeTLM 在冻结 Qwen2.5-Coder-7B 上耦合 40.2M 可训练参数，用语义突变学习在 11,065 个 Python 问题、1.24M 候选程序、78.2M 单 token 变异上训练 99.8 GPU 小时，把同生成器通过/失败判别准确率从 56.8% 提升到 65.2%。

---

### 33. What to Trust, What to Learn: A Grounded Learning Curriculum for Self-Evolving Large Multimodal Models

**arXiv**: [2612.29446](https://arxiv.org/abs/2612.29446) | **Score**: 7.7 (relevance 8 x 0.7 + quality 7 x 0.3) | **Direction**: `llm_mllm` | **Tags**: LLM-MLLM, self-evolving, multimodal, proposer-solver, visual-grounding, learning-curriculum, Mohamed bin Zayed University of | **Categories**: cs.CV | **Pages**: 26

**Authors**: Ritesh Thawkar; Sara Ghaboura; Omkar Thawakar; Salman Khan; Fahad Shahbaz Khan; Jorma Laaksonen; Rao Muhammad Anwer

**Affiliation**: Mohamed bin Zayed University of Artificial Intelligence; Link?ping University; Aalto University

**Abstract**

> In the self-evolving paradigm of large multimodal models, a Proposer and a Solver derived from a shared backbone cooperate in a closed training loop: the Proposer generates questions from visual input, and the Solver's most frequent answer serves as a self-defined "golden label". This avoids human labels but raises a fundamental question: how is self-evolution steered, and can its self-rewarding signal be trusted? We identify two failure modes: Proposer bias, where question rewards favor invalid or unhelpful tasks, and Solver bias, where agreement-based supervision reinforces shared errors as self-generated ground truth. Across seven checkpoints on POPE and HallusionBench, unanimous errors account for 14.5% to 76.7% of wrong majority answers, while entropy-targeted question rewards can further increase invalid questions. We propose a grounded learning curriculum that separates what to trust from what to learn. A frozen detector grounds candidate questions in visual evidence and constructs supported answer sets in place of Solver consensus. The Solver learns from the full supported set, while the Proposer earns credit only when matched trial updates yield greater Solver progress on separate probe images. No task-specific QA labels, teacher model, or answer judge are used, preserving the self-evolving setting while grounding its signals in visual evidence. On eleven standard benchmarks, our curriculum raises Qwen3.5-9B's average accuracy from 75.58% to 78.61%, with the largest gains on CV-Bench (+4.85) and MMBench (+4.80), and consistently improves Qwen2.5-VL-7B (+2.88) and Qwen3-VL-8B (+2.60). Evidence-grounded targets drive most of the gain, outperforming majority-vote targets by 2.43 points, while a learned Proposer adds a consistent 1.30-point gain over a frozen one.

**Key findings**

- **Finding**: 在 POPE 与 HallusionBench 的七个检查点上，Solver 的多数派错误答案中全员一致的比例为 14.5% 到 76.7%，说明基于一致的监督会把共享错误固化为自生成真值。
- **Inference**: 用冻结检测器把候选问题锚定到视觉证据并构造受支持答案集替代 Solver 共识后，Qwen3.5-9B 在十一个基准平均从 75.58% 升至 78.61%，其中证据锚定目标比多数投票目标高 2.43 分、可学习 Proposer 比冻结 Proposer 再高 1.30 分。
- **Recommendation**: 自演化 LMM 训练应把「信任什么」（答案由检测器证实的视觉证据支撑）与「学习什么」（Proposer 仅按独立探针图像上验证的可测提升获信用）分开，不要无条件把 Solver 多数投票当作黄金标签。

**Key figures**

*Framework - Overview of self-evolving failure modes and our grounded learning curriculum. Left (Proposer bias): Uncertainty- based rewards can favor trivial, ambiguous, or invalid questions with low tea*

![What to Trust, What to Learn: A Grounded Learning Curriculum for Self-Evolving Large Multimodal Models - framework](res/2612.29446_framework.png)

*Result - Empirical evidence of Solver bias and Proposer bias. (a) Solver bias: Share of wrong majority answers on which all five sampled Solver responses agree across seven checkpoints on POPE and Ha*

![What to Trust, What to Learn: A Grounded Learning Curriculum for Self-Evolving Large Multimodal Models - result](res/2612.29446_result.png)

**Why this ranks #33**: 自演化 LMM 的 Proposer-Solver 闭环存在 Proposer 偏差与 Solver 偏差，在七个检查点上全员一致的错误占错误多数答案的 14.5%–76.7%；论文提出以冻结检测器把候选问题接回视觉证据并用受支持答案集替代 Solver 共识的 grounded 课程，在 11 个标准基准上把 Qwen3.5-9B 平均分从 75.58% 提至 78.61%，并在另两个模型上分别提升 +2.88 与 +2.60。

---

## Footer

- Total papers reviewed across all 4 axes: 100
- llm_mllm axis final count: 33
- Wild-cards in this axis: 0
- Figure assets: 2026-12-18/res/

Generated by `mine-arxiv-daily-digest` skill. Sister file: `2026-12-18_llm_mllm_entry.md`.
