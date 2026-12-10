<!-- direction: world_model -->

+ **Zero-Shot Control from Latent World Models via Compiled Transition Memory**
[![paper](https://img.shields.io/badge/Arxiv_2612.09-blue)](https://arxiv.org/abs/2612.09657)
![architecture](https://img.shields.io/badge/jepa_cts_compile_then_solve-red)
![task](https://img.shields.io/badge/JEPA-magenta)
![organization](https://img.shields.io/badge/School_of_Cybersecurity_Northwestern_Polytechnical_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/fndrkanlayte/jepa_cts)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**JEPA-CTS 把冻结 JEPA 世界模型的测试时规划改成「一次编译 + 一次价值迭代求解」：只保留记录到的动作转移作为边，在 16 个骨干-域组合上全部优于 CEM 规划，陷阱任务成功率由 2.5% 提升到 45.7%。**</p>

+ **QCG: Calibrated Directed Geometry for Planning with Visual World Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.09-blue)](https://arxiv.org/abs/2612.09709)
![architecture](https://img.shields.io/badge/qcg_directed_cost_to_go-red)
![task](https://img.shields.io/badge/Planning_with_World_Model-magenta)
![organization](https://img.shields.io/badge/Peking_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**QCG 为视觉世界模型的规划引入有向的「剩余步数到目标」估计，用训练轨迹的步数上界学出非负权重并标定视觉距离与继续代价，五个任务平均成功率 93.20%，比最强基线高 7.92 个百分点。**</p>

+ **Placing the Bottleneck: Spatial Latent Scene Representations for World Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.11-blue)](https://arxiv.org/abs/2612.11483)
![architecture](https://img.shields.io/badge/spatially_placed_scene_bottleneck-red)
![task](https://img.shields.io/badge/World_Model-magenta)
![organization](https://img.shields.io/badge/University_of_Manchester-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文把固定瓶颈场景记忆的画质差距拆成容量与几何关系两部分，用每个潜槽绑定 3D 区域的空间放置瓶颈补上后者：CLEVR-TR 上 500 个场景 token 的平均场景 PSNR 提升 3.04 dB，且零额外参数。**</p>

+ **FGA-WAM: Flexible Grounded Acceleration Across Autoregressive and Non-Autoregressive World Action Models through Joint Video-Action Signals**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12151)
![architecture](https://img.shields.io/badge/fga_cross_modal_block_skipping-red)
![task](https://img.shields.io/badge/World_Action_Model-magenta)
![organization](https://img.shields.io/badge/Duke_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**FGA 指出世界动作模型的动作去噪占单次调用延迟 54% 到 77%，并用跨模态注意力指纹识别「思考冗余」，在四个 WAM 上跳过 51.6% 到 60.2% 的动作块，LIBERO 成功率只差不到 1.6 个百分点。**</p>

+ **Exploring Visual Representations for World-Action Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12528)
![architecture](https://img.shields.io/badge/vr4wam_feature_forcing_recipe-red)
![task](https://img.shields.io/badge/World_Action_Model-magenta)
![organization](https://img.shields.io/badge/HKUST-green)
[![project](https://img.shields.io/badge/project-blue)](https://robbyant-research.github.io/VR4WAM)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**VR4WAM 只改变状态空间这一变量、从零训练 100 多个世界动作模型，发现表征潜变量在域外更优，且第二个空间只有作为训练目标才有帮助；据此配方在约 24,000 小时机器人数据上预训练后拿下 RoboTwin 等基准最好成绩。**</p>

+ **Integrating Symbolic and World Model Planning via Learned Abstraction and Concretization**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12812)
![architecture](https://img.shields.io/badge/sling_symbolic_latent_integration-red)
![task](https://img.shields.io/badge/Planning_with_World_Model-magenta)
![organization](https://img.shields.io/badge/Sogang_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SLING 用学到的抽象器与具体化器把符号规划接到冻结潜世界模型上：符号层决定操作顺序，潜模型负责连续执行。OGBench Scene 成功率从 3.7% 升到 57.8%，Cube-Triple 从 3.3% 升到 65.2%。**</p>

+ **ActRefiner: Spatially Grounded Action Conditioning for Precise Action Following in World Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.13-blue)](https://arxiv.org/abs/2612.13170)
![architecture](https://img.shields.io/badge/actrefiner_spatial_action_reweighting-red)
![task](https://img.shields.io/badge/Action_Conditioned_Prediction-magenta)
![organization](https://img.shields.io/badge/Beihang_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://actrefiner.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ActRefiner 给动作条件世界模型加了即插即用的空间重加权模块，并配套推出首个基于轨迹的动作跟随基准 ActBench：9 个世界模型的动作跟随分提升 21.0%，策略评估中的虚假成功预测平均减少 28.7%。**</p>

+ **JanusWorld: Your World Generator is Also a World Memorizer**
[![paper](https://img.shields.io/badge/Arxiv_2612.13-blue)](https://arxiv.org/abs/2612.13205)
![architecture](https://img.shields.io/badge/janusworld_generator_as_memory-red)
![task](https://img.shields.io/badge/Video_as_World_Model-magenta)
![organization](https://img.shields.io/badge/Nanjing_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://nagara214.github.io/JanusWorld/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**JanusWorld 让视频世界模型的生成器兼任记忆器：记忆写入与读取共享同一个预训练视频扩散 Transformer，记忆块只用 500 个 token 承载 7,800 个潜 token，MBench 上超过最强基线 7.56 点。**</p>

+ **Cloning Atari Worlds: Learning Games in the Weights**
[![paper](https://img.shields.io/badge/Arxiv_2612.13-blue)](https://arxiv.org/abs/2612.13841)
![architecture](https://img.shields.io/badge/claws_discrete_state_regeneration-red)
![task](https://img.shields.io/badge/Learned_Simulator-magenta)
![organization](https://img.shields.io/badge/University_of_California_Davis-green)
[![project](https://img.shields.io/badge/project-blue)](https://sailab.ai/claws)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Claws 把 26 个 Atari 游戏克隆进网络权重：每步把预测状态重新离散化提交，使 1.19 亿帧上的下一状态精确率达 99.999%，17,290 段完整回合里 93.4% 全程零错误，可直接替代原模拟器训练智能体。**</p>

<!-- direction: embodied_ai -->

+ **RAEM: Retrieval-Aware Episodic Memory with Hindsight Credit Assignment for Long-Horizon Robotic Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12668)
![architecture](https://img.shields.io/badge/raem_hindsight_memory_credit-red)
![task](https://img.shields.io/badge/Long_Horizon_Task-magenta)
![organization](https://img.shields.io/badge/Fudan_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**RAEM 把长程机器人任务的关键帧写入与释放建模成强化学习动作，用后见信用在后续成功片段检索到该帧时回溯记功：RoboMemArena 达 50.0% TSR / 63.1% CSR，RoboMME 的 SimpleSG 与 GroundedSG 分别达 41.63% 与 60.00%。**</p>

+ **Efficient Real-World RL Post-Training in OOD Environments**
[![paper](https://img.shields.io/badge/Arxiv_2612.15-blue)](https://arxiv.org/abs/2612.15351)
![architecture](https://img.shields.io/badge/depo_dynamics_guided_exploration-red)
![task](https://img.shields.io/badge/Robot_Learning-magenta)
![organization](https://img.shields.io/badge/University_of_Michigan-green)
[![project](https://img.shields.io/badge/project-blue)](https://um-arm-lab.github.io/DEPO/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DEPO 面向 SFT 策略在分布外真实环境几乎不成功的困境，复用已有演示预训练动力学模型与价值函数，用它们引导探索并提供基于模型的梯度：两个接触丰富真实任务 75 分钟内成功率 96.7%，同回合数基线只有 56.7%。**</p>

+ **Phycoder: Physical Coding Model via Efficient Reinforcement Learning for Generalizable and Native Robot-Use**
[![paper](https://img.shields.io/badge/Arxiv_2612.15-blue)](https://arxiv.org/abs/2612.15470)
![architecture](https://img.shields.io/badge/phycoder_const_markov_prompt-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/Tsinghua_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://manifoldai-research.github.io/phycoder/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Phycoder 用常数大小的马尔可夫提示替代不断增长的全历史上下文，提示上限 14k token 且溢出率 0.0%；经 SPARK 强化学习从 Qwen3.8-27B 基座零演示训练，3.1k H100 GPU 小时达 75.0%，比 PEAR 省 10 倍以上算力。**</p>

+ **Hy-Embodied-Apexio-1.0: Always-On Perceptual Embodied X-agent for Interactive Operations**
[![paper](https://img.shields.io/badge/Arxiv_2612.13-blue)](https://arxiv.org/abs/2612.13810)
![architecture](https://img.shields.io/badge/apexio_stratified_peraction_core-red)
![task](https://img.shields.io/badge/Embodied_Agent-magenta)
![organization](https://img.shields.io/badge/Tencent_Robotics_X-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Hy-Embodied-Apexio-1.0 用分层的「按需认知 + 常开感知动作核」替代每步深度思考：真实连续运行中与定期轮询同为 95% 成功率，认知层输入 token 速率降低 74%，动作延迟 7.8 到 28.1 ms。**</p>

+ **Steering Frozen Vision-Language-Action Policies via Training-Free Instruction Write-Back**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14234)
![architecture](https://img.shields.io/badge/instruction_writeback_kv_amplify-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/University_at_Albany_SUNY-green)
[![project](https://img.shields.io/badge/project-blue)](https://vanlinlin.github.io/instruction-writeback/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文指出冻结 VLA 跟不住指令多半是信号太弱而非缺失：训练无关的 write-back 把指令与中性提示的差分写回图像 K/V，把 π0.5 指定杯子抓取率从 50.8% 提到 94.2%，LIBERO-CF 成功率从 11.4% 翻倍到 22.8%。**</p>

+ **InteractVLA: Self-Improving Autonomous Driving through Imagined Interaction**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14504)
![architecture](https://img.shields.io/badge/interactvla_action_transition_dual-red)
![task](https://img.shields.io/badge/Robot_Learning-magenta)
![organization](https://img.shields.io/badge/MoE_Key_Lab_of_Artificial_Intelligence_AI_Institute_Shanghai_Jiao_Tong_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://interactvla.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**InteractVLA 把驾驶世界模型的想象未来转成策略自身的训练经验，用非对称动作-转移双 Transformer 在一次前向里同时产出动作与转移表示：NAVSIM 达 93.2 PDMS，5 秒持续规划仍有 88.3 PDMS，比 DynVLA 高 8.4 点。**</p>

+ **SpatialRT: Over 200x Acceleration for Photorealistic Embodied Simulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14607)
![architecture](https://img.shields.io/badge/spatialrt_decoupled_cuda_renderer-red)
![task](https://img.shields.io/badge/Physics_Simulator-magenta)
![organization](https://img.shields.io/badge/Shanghai_Artificial_Intelligence_Laboratory-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/xkqin/SpatialRT)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SpatialRT 把物理仿真与视觉渲染完全解耦成独立纯 CUDA 引擎，静态几何与全局光照烘焙进共享的 O(1) GPU 场景缓存：单卡解锁 65,535 个并发世界、1.01M FPS，在线 RL 与交互模仿提速 41.3 到 140.9 倍。**</p>

+ **RoboLive: Real-Time Robot Manipulation with Vision Language Models through Latent Grounding**
[![paper](https://img.shields.io/badge/Arxiv_2612.15-blue)](https://arxiv.org/abs/2612.15093)
![architecture](https://img.shields.io/badge/robolive_latent2target_probe-red)
![task](https://img.shields.io/badge/Manipulation-magenta)
![organization](https://img.shields.io/badge/University_of_Illinois_Urbana-Champaign-green)
[![project](https://img.shields.io/badge/project-blue)](https://robolive-latent2target.github.io)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**RoboLive 用 Latent2Target 探针直接从冻结 VLM 的注意力里读出连续动作目标，不再解码坐标或调用外部感知模型：定位比解码边界框快 17 倍，LIBERO-PRO 上 50 秒预算内解出 80.2% 的回合，基线为 0。**</p>

+ **GeoAuto: Output-Level Geometry Supervision for Driving VLAs**
[![paper](https://img.shields.io/badge/Arxiv_2612.15-blue)](https://arxiv.org/abs/2612.15210)
![architecture](https://img.shields.io/badge/geoauto_output_level_geometry-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/XPeng_Motors-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**GeoAuto 把几何监督放在驾驶 VLA 的输出层：VLM 自己预测度量点图，占据专家预测类无关占据与场景流，训练后移除所有几何头。输入级注入会增加 37% 到 62% 延迟却无提升，输出级则零推理开销。**</p>

+ **LoNG: Learning Unified Humanoid Locomotion, Navigation, and Gaze**
[![paper](https://img.shields.io/badge/Arxiv_2612.15-blue)](https://arxiv.org/abs/2612.15247)
![architecture](https://img.shields.io/badge/long_dual_critic_gaze_policy-red)
![task](https://img.shields.io/badge/Humanoid_Control-magenta)
![organization](https://img.shields.io/badge/Robotic_Systems_Lab_ETH_Zurich-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**LoNG 在一个策略、一个训练阶段里同时学人形机器人的行走、导航与注视，办法是把稠密稳定通道与稀疏导航通道拆成各自的 critic 与视野。仿真中带障碍地形成功率达 80.9%，共享视野下同一奖励最多只有 20.2%。**</p>

+ **Steer-S1: Scaling World-Action Models via Steerability Pretraining**
[![paper](https://img.shields.io/badge/Arxiv_2612.15-blue)](https://arxiv.org/abs/2612.15277)
![architecture](https://img.shields.io/badge/steer_s1_steerability_pretraining-red)
![task](https://img.shields.io/badge/Robot_Foundation_Pretraining-magenta)
![organization](https://img.shields.io/badge/The_Hong_Kong_University_of_Science_and_Technology-green)
[![project](https://img.shields.io/badge/project-blue)](https://hanyangyu1021.github.io/Steer-S1/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Steer-S1 用 6,500 小时可转向性预训练把外部 VLM 指引对齐进世界动作模型的权重：数据从 750 小时扩到 6,500 小时时下游成功率涨 55 个百分点（标准预训练只涨 11 点），RoboTwin 2.0 总体 80.1%。**</p>

