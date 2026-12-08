<!-- direction: aigc_generation -->

+ **A Geometric Analysis of Density and Amplitude Coupling in Classifier-Free Guidance**
[![paper](https://img.shields.io/badge/Arxiv_2612.05-blue)](https://arxiv.org/abs/2612.05170)
![architecture](https://img.shields.io/badge/density_decoupled_cfg-red)
![task](https://img.shields.io/badge/Controllable_Generation-magenta)
![organization](https://img.shields.io/badge/Rice_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把 CFG 的密度漂移与过饱和拆成两个不垂直的分量并一次投影掉，密度改由分位数 q 单独控制，在 SDXL 上 w=20 时 FID 由 25.29 降到 24.79，零额外网络调用。**</p>

+ **OmniDiMM: Bridging 1D, 2D, and 3D with Any-to-Any Multimodal Modeling**
[![paper](https://img.shields.io/badge/Arxiv_2612.09-blue)](https://arxiv.org/abs/2612.09231)
![architecture](https://img.shields.io/badge/omnidimm_any_to_any-red)
![task](https://img.shields.io/badge/3D_Generation-magenta)
![organization](https://img.shields.io/badge/Swiss_Federal_Institute_of_Technology_Lausanne_EPFL-green)
[![project](https://img.shields.io/badge/project-blue)](https://omnidimm.epfl.ch/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把 1D 文本、2D 图像与 3D 网格/点云/NeRF 统一进离散 token 空间，训出 1B 参数、1T token 的 any-to-any 基座，可直接做新视角合成、从图像生成 3D 以及 3D 表示之间互转。**</p>

+ **Self-Cleaning Diffusion Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.09-blue)](https://arxiv.org/abs/2612.09537)
![architecture](https://img.shields.io/badge/self_cleaning_diffusion-red)
![task](https://img.shields.io/badge/Diffusion_Model-magenta)
![organization](https://img.shields.io/badge/MIT_Department_of_Electrical_Engineering_and_Computer_Science-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把数据纠错与先验学习解耦：先学一个把 OOD 样本搬向分布内的传输映射，再把搬过的点加噪后与少量干净样本混合训扩散，噪声阻断传输误差回传，90% 雾化 ImageNet 上 FID 10.19。**</p>

+ **CoordAE: Representing Images as Coordinates for $E^4$fficient Reconstruction and Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.10-blue)](https://arxiv.org/abs/2612.10521)
![architecture](https://img.shields.io/badge/coord_ae-red)
![task](https://img.shields.io/badge/Tokenizer_Compression-magenta)
![organization](https://img.shields.io/badge/Shenzhen_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把图像表示为共享特征网格上的连续坐标，特征构造移出迭代采样，用流匹配 DiT 只生成坐标再双线性插值解码，ImageNet 256 上 130M 模型 gFID 1.67、10 步采样到 1.45。**</p>

+ **Decide Motion Before Pixels: Planning Object Motion for Image-to-Video Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.10-blue)](https://arxiv.org/abs/2612.10531)
![architecture](https://img.shields.io/badge/moplan-red)
![task](https://img.shields.io/badge/Motion_Generation-magenta)
![organization](https://img.shields.io/badge/Nanjing_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://motion-plan.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**让视频生成器先决定哪个物体往哪动：在首帧坐标系预测未来 4 秒的逐物体位移再驱动生成器，PisaBench 上落下一半真实落差的时间从 1.60 s 缩到 0.28 s，Physics-IQ Verified 升到 41.4。**</p>

+ **Hands-on Policy Distillation for Diffusion**
[![paper](https://img.shields.io/badge/Arxiv_2612.10-blue)](https://arxiv.org/abs/2612.10977)
![architecture](https://img.shields.io/badge/hands_on_policy_distillation-red)
![task](https://img.shields.io/badge/Diffusion_Distillation-magenta)
![organization](https://img.shields.io/badge/ByteDance-green)
[![project](https://img.shields.io/badge/project-blue)](https://sressers.github.io/HOPD)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**跨空间长轨迹蒸馏的新解法：AJB 从 N 步学生 rollout 里稀疏挑点重建终点、只回传独立局部梯度，22B 教师教 1.3B 学生时只加 9.85 GPU 小时就把 GenEval 从 29.69% 抬到 66.55%。**</p>

+ **Inference-Time Self-Aligned Drift for Few-Step Flow Matching**
[![paper](https://img.shields.io/badge/Arxiv_2612.11-blue)](https://arxiv.org/abs/2612.11580)
![architecture](https://img.shields.io/badge/sadrift-red)
![task](https://img.shields.io/badge/Flow_Matching-magenta)
![organization](https://img.shields.io/badge/South_China_University_of_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**给少步流匹配采样补回被压掉的分布方差：用速度历史做漂移修正，再按模型扰动响应标定局部 OU 噪声，ImageNet-256 上 10 NFE 的 Euler FID 从 8.35 降到 3.82，不重训也不加 NFE。**</p>

+ **How Should We Scale Visual Generation at Test Time? Depth, Breadth, and Hybrid Strategies**
[![paper](https://img.shields.io/badge/Arxiv_2612.11-blue)](https://arxiv.org/abs/2612.11710)
![architecture](https://img.shields.io/badge/hybrid_test_time_scaling-red)
![task](https://img.shields.io/badge/Image_Generation-magenta)
![organization](https://img.shields.io/badge/Carnegie_Mellon_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://tts-eval-visgen.github.io)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把视觉生成的测试期算力当成预算分配问题：系统对比深度、并行广度、逐步构造与迭代精修，混合策略在 GenEval2 上 82.5 超过 GPT-Image-2.6 的 80.2，每 prompt 成本还低 35%–71%。**</p>

<!-- direction: aigc_editing -->

+ **GLOSS-Relight: Geometry-Anchored Lighting Conditioning for One-Step Video Relighting with Source-Guided Temporal Stabilization**
[![paper](https://img.shields.io/badge/Arxiv_2612.03-blue)](https://arxiv.org/abs/2612.03474)
![architecture](https://img.shields.io/badge/gloss_relight-red)
![task](https://img.shields.io/badge/Video_Editing-magenta)
![organization](https://img.shields.io/badge/Transsion-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**文本引导的视频重光照：先在首帧几何上合成相对光照缓冲，再用一个扩散 transformer 一步预测重光照 latent 并用源光流对齐时序，300 组配对基准上 PSNR 比最强基线高 5.96 dB、LPIPS 低 47.1%。**</p>

+ **EditableWorlds: Editing Infinite Diffusion Worlds Without Retraining**
[![paper](https://img.shields.io/badge/Arxiv_2612.05-blue)](https://arxiv.org/abs/2612.05581)
![architecture](https://img.shields.io/badge/editable_worlds-red)
![task](https://img.shields.io/badge/Instruction_Editing-magenta)
![organization](https://img.shields.io/badge/University_of_Illinois_Urbana-Champaign-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把扩散生成的世界表示成种子加有序编辑历史的函数，自然语言改一处就只重算受影响的窗口、其余复用缓存，地形实验里比完整重生成少算 81%–99% 的窗口并保住编辑区外像素。**</p>

+ **CycleDrift: One-Step Unpaired Image Translation with Drifting Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.07-blue)](https://arxiv.org/abs/2612.07383)
![architecture](https://img.shields.io/badge/cycle_drift-red)
![task](https://img.shields.io/badge/Image_Editing-magenta)
![organization](https://img.shields.io/badge/Computer_Vision_Center-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/Diiego-HA/CycleDrift)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把循环一致性用到非对抗式的单步 drifting 模型上，得到一步输出的配对图像翻译：AFHQ 与 CelebA-HQ 六个任务上真实度与扩散翻译器 CycleDiff 相当，速度快 296 倍且 FID 反而更低。**</p>

+ **GeoFix: Repairing Sparse-View 3DGS Renders with Multi-View Geometric Diffusion**
[![paper](https://img.shields.io/badge/Arxiv_2612.08-blue)](https://arxiv.org/abs/2612.08438)
![architecture](https://img.shields.io/badge/geofix-red)
![task](https://img.shields.io/badge/3D_Editing-magenta)
![organization](https://img.shields.io/badge/University_of_Maryland_College_Park-green)
[![project](https://img.shields.io/badge/project-blue)](https://tanushreebanerjee.github.io/geofix/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**把稀疏视角 3DGS 渲染的修复搬进多视图几何基础模型的隐空间做扩散精修，再用 warp 到目标相机的训练视角做像素对齐引导，DL3DV 测试集 PSNR 20.44 dB，最好的先前方法只有 18.13 dB。**</p>

+ **ProxyEditor: Learning Task-Agnostic Video Editing via Edit-Local Executable 3D Proxies**
[![paper](https://img.shields.io/badge/Arxiv_2612.10-blue)](https://arxiv.org/abs/2612.10888)
![architecture](https://img.shields.io/badge/proxy_editor-red)
![task](https://img.shields.io/badge/Video_Editing-magenta)
![organization](https://img.shields.io/badge/Peking_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://yuanhong-zheng.github.io/proxyeditor/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**让多模态 coding agent 在显式 3D 代码里规划时序与运动、渲染成代理视频再驱动视频生成器，只用 5352 条单轨时序数据训练就把开源 MiniMax-H3 在 OmniEdit-Bench 上提升 27.2%，代理成本降到每段 0.280 美元。**</p>

<!-- direction: aigc_rl -->

+ **A Twin Knows What Pixels Don't: Video Generators as Physically Grounded Robot World Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.08-blue)](https://arxiv.org/abs/2612.08422)
![architecture](https://img.shields.io/badge/twin_wm-red)
![task](https://img.shields.io/badge/Preference_Optimization_Visual-magenta)
![organization](https://img.shields.io/badge/University_of_Chinese_Academy_of_Sciences-green)
[![project](https://img.shields.io/badge/project-blue)](https://chenchen235.github.io/TwinWM/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用标定数字孪生把 33B 视频生成器训成机器人世界模型：孪生执行同样动作提供接触真值，再用接触加权 Flow-DPO 对齐，Piper 上放置召回从 48.1% 提到 64.8%，真实图像召回提升五倍。**</p>

+ **SAIL-RL: Supervising Diffusion Reinforcement Learning with Agents in the Loop**
[![paper](https://img.shields.io/badge/Arxiv_2612.11-blue)](https://arxiv.org/abs/2612.11205)
![architecture](https://img.shields.io/badge/sail_rl-red)
![task](https://img.shields.io/badge/RL_for_Diffusion-magenta)
![organization](https://img.shields.io/badge/NVIDIA-green)
[![project](https://img.shields.io/badge/project-blue)](https://nvlabs.github.io/AnyFlow/sail-rl/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**给扩散 RL 后训练加一个在环 agent：读成组生成图与分项得分，共同演化训练提示技能与评分标准技能，FLUX.2 上 CVTG 词准确率 59.53 明显高于固定监督的 41.73。**</p>

+ **Code Any Shape: Feedforward 3D Program Generation from a Single Image**
[![paper](https://img.shields.io/badge/Arxiv_2612.11-blue)](https://arxiv.org/abs/2612.11712)
![architecture](https://img.shields.io/badge/code_any_shape-red)
![task](https://img.shields.io/badge/RL_for_3D_Generation-magenta)
![organization](https://img.shields.io/badge/Johns_Hopkins_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://dyfcalid.github.io/code-any-shape/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用统一的 GeoFunc 几何语言把 3D 形状写成可执行程序，视觉语言模型单次前向即可从单张图生成程序；617K 条经执行校验的三元组训练后，单图 Chamfer 0.02 内成功率 80.7%，比最强闭源模型的 47.5% 高 33.2 点。**</p>

