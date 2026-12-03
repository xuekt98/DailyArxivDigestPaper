<!-- direction: world_model -->

+ **Plan Where You Land: Closed-Loop Adaptation for Hierarchical World Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.04-blue)](https://arxiv.org/abs/2612.04158)
![architecture](https://img.shields.io/badge/LAPA-red)
![task](https://img.shields.io/badge/Planning_with_World_Model-magenta)
![organization](https://img.shields.io/badge/Shenyuan_Robotics-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/SWF-hao/LAPA)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**层级潜世界模型的高层离线学的是示范者落点而非智能体自身落点，子目标偏差可达高层误差的 2-210 倍。LAPA 用几百段自身练习学习「世界加我的控制器」的落地模型，并由失败归因决定更新高层还是低层，17 个层级任务组合提升 6-52 分，留出迷宫成功率从 9% 升至 61%。**</p>

+ **GOALPOST: Where Does the Planning Gain from Test-Time Adaptation Come From?**
[![paper](https://img.shields.io/badge/Arxiv_2611.41-blue)](https://arxiv.org/abs/2611.41101)
![architecture](https://img.shields.io/badge/GOALPOST-red)
![task](https://img.shields.io/badge/Model_Based_RL-magenta)
![organization](https://img.shields.io/badge/Sun_Yat-sen_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/HCPLab-SYSU/GOALPOST)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**本文追问潜世界模型测试时自适应的规划增益究竟来自哪里。诊断发现更新主要作用在一个所有候选动作共有的共享位移上，作用等同于每次重规划时重新瞄准目标：PushObj 上 25.4 分增益的 94% 可由加回该位移恢复，跨 32 个设定结论一致，为评测自适应收益提供了必要对照。**</p>

+ **ForeSay: Reading World-Model Predictions with Language**
[![paper](https://img.shields.io/badge/Arxiv_2611.41-blue)](https://arxiv.org/abs/2611.41120)
![architecture](https://img.shields.io/badge/ForeSay-red)
![task](https://img.shields.io/badge/Action_Conditioned_Prediction-magenta)
![organization](https://img.shields.io/badge/Sun_Yat-sen_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/HCPLab-SYSU/ForeSay)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**本文研究如何「读懂」冻结动作条件世界模型的预测。ForeSay 只用演示帧训练一个把特征映射到 SigLIP 图文空间的读出头，使同一目标图像下的安全放置率由 35.6% 提升到 70.1%；进一步用 VLM 写的目标句子替代目标图像可达 84.1%，说明语言可以接管图像目标的位置。**</p>

+ **LoopCA: Joint Embodied 4D World Modeling with Looped Computation and Aligned Camera-Action Control**
[![paper](https://img.shields.io/badge/Arxiv_2611.41-blue)](https://arxiv.org/abs/2611.41903)
![architecture](https://img.shields.io/badge/LoopCA-red)
![task](https://img.shields.io/badge/Neural_Simulator-magenta)
![organization](https://img.shields.io/badge/University_of_Wisconsin-Madison-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**LoopCA 用循环双流扩散 Transformer 做联合 4D 世界建模，同时预测 RGB 与 pointmap，并用逐像素 Plücker 光场和渲染对齐动作场统一相机与机器人运动条件。RoboTwin 上取得 27.91 dB PSNR 与 3.67 cm 点误差，参数少 35.7%，两轮循环推理延迟再降 25.7%。**</p>

+ **World Turing Machine: Learning Read-Write Memory for 3D Worlds**
[![paper](https://img.shields.io/badge/Arxiv_2612.00-blue)](https://arxiv.org/abs/2612.00140)
![architecture](https://img.shields.io/badge/World_Turing_Machine-red)
![task](https://img.shields.io/badge/World_Model-magenta)
![organization](https://img.shields.io/badge/University_of_Chinese_Academy_of_Sciences-green)
[![project](https://img.shields.io/badge/project-blue)](https://mingruiwu.github.io/worldtm/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**World Turing Machine 用神经图灵机的读写抽象构造 3D 世界记忆：Address 随几何证据演化，Content 由预测残差修正，写入前 Reader 先预测当前观测。ScanNet 上留出视角特征预测领先基线，ViewSuite 任务平均 68.5%，比 ViewAgent 高 15.9 个百分点。**</p>

+ **WM-TRUST: Beyond Perceptual Fidelity, Auditing World Model Trustworthiness and Causal Consistency**
[![paper](https://img.shields.io/badge/Arxiv_2612.00-blue)](https://arxiv.org/abs/2612.00270)
![architecture](https://img.shields.io/badge/WM_TRUST-red)
![task](https://img.shields.io/badge/Video_as_World_Model-magenta)
![organization](https://img.shields.io/badge/Middle_East_Technical_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://sudeonder.github.io/wm-trust/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**WM-TRUST 指出既有世界模型评测几乎只看感知保真度与鲁棒性，提出覆盖外观、运动、鲁棒性、隐私、幻觉、误差传播、公平性、因果性八个维度的系统审计，覆盖手术、驾驶、机器人与仿真四域。因果模型在 GridWorld 干净与对抗输入下都保持 93% 两步预测准确率，远高于非因果基线的低于 30% 与最低 3.7%。**</p>

+ **Contact-WAM: Unifying Geometry and Touch in World Action Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.01-blue)](https://arxiv.org/abs/2612.01086)
![architecture](https://img.shields.io/badge/Contact_WAM-red)
![task](https://img.shields.io/badge/World_Action_Model-magenta)
![organization](https://img.shields.io/badge/RoboForce-green)
[![project](https://img.shields.io/badge/project-blue)](https://roboforce-ai.github.io/contact-wam/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Contact-WAM 用 10.5B 参数把未来 RGB、pointmap、触觉与动作放进同一个世界动作模型，触觉由独立 tactile expert 接入。经 1354 小时多本体中期训练与 88 小时接触数据后训练，UniVTAC 达 90.3%、OpenViTac 达 77.1%，真机插接成功率 90% 与 80%。**</p>

+ **Imagine, Don't Narrate: The Generative Bottleneck in World Models of Interaction Dynamics**
[![paper](https://img.shields.io/badge/Arxiv_2612.01-blue)](https://arxiv.org/abs/2612.01242)
![architecture](https://img.shields.io/badge/Social_JEPA-red)
![task](https://img.shields.io/badge/JEPA-magenta)
![organization](https://img.shields.io/badge/Flybits_Labs_Creative_AI_Hub-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/flybits/social-jepa)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**本文用带 oracle 隐状态的 LID-Bench 对比生成式与表征预测式交互世界模型：三个 124M-350M 生成模型都学到交互动力学，但文本渲染在第 5 步就丢掉 89-100% 的信号；Social-JEPA 直接在表征空间预测隐状态，R 方由 0.033-0.045 升到 0.128，rollout 快千倍以上。**</p>

+ **AeroOcc: Geometry-Aware 4D Occupancy Generation for Aerial World Modeling**
[![paper](https://img.shields.io/badge/Arxiv_2612.01-blue)](https://arxiv.org/abs/2612.01672)
![architecture](https://img.shields.io/badge/AeroOcc-red)
![task](https://img.shields.io/badge/Neural_Simulator-magenta)
![organization](https://img.shields.io/badge/Harbin_Institute_of_Technology_Shenzhen-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**AeroOcc 是面向无人机的无条件 4D 语义占据生成基准与框架，含 11 个环境、431 段飞行与 41,497 帧。方法用几何自适应显式空间合成与 4D 几何锚点处理空间异构观测，掩码语义重建 mIoU 由 59.80% 升至 63.87%，生成式 FID 由 85.48 降至 52.95。**</p>

+ **Towards Self-Supervised, Generalizable and Decomposable 4D Driving Scene Reconstruction**
[![paper](https://img.shields.io/badge/Arxiv_2612.02-blue)](https://arxiv.org/abs/2612.02742)
![architecture](https://img.shields.io/badge/STRIDE-red)
![task](https://img.shields.io/badge/Driving_Simulation-magenta)
![organization](https://img.shields.io/badge/Waabi-green)
[![project](https://img.shields.io/badge/project-blue)](https://waabi.ai/stride/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**STRIDE 用 Point-Transformer 在公共 3D 空间处理相机与 LiDAR 多模态输入，实现自监督、可泛化且可分解的 4D 驾驶场景重建：Waymo 上全图 PSNR 23.16、动态区三维端点误差 0.161，PandaSet 插值与外推均领先已重训基线，并首次在没有人工标注的情况下学习出动态实例分解。**</p>

+ **To Imagine Is to Decide: Post-Training World-Action Models with Hierarchical Credit Assignment**
[![paper](https://img.shields.io/badge/Arxiv_2612.03-blue)](https://arxiv.org/abs/2612.03011)
![architecture](https://img.shields.io/badge/WACA-red)
![task](https://img.shields.io/badge/Model_Based_RL-magenta)
![organization](https://img.shields.io/badge/Tsinghua_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/thu-ml/Motus/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**本文主张「想象即决策」：世界动作模型里的未来是一种策略选择，应按它带来的任务成功来训练。WACA 用执行候选未来来给未来赋值，把回报优势拆成未来价值与给定未来下的动作价值，在 RoboTwin 2.0 四个任务上平均成功率 70.0%，高于最强基线 61.3% 与只训 Actor 的 52.5%。**</p>

+ **RobotZero: Learning Embodiment-Agnostic Action-Contact World Modeling from Human Videos**
[![paper](https://img.shields.io/badge/Arxiv_2612.03-blue)](https://arxiv.org/abs/2612.03019)
![architecture](https://img.shields.io/badge/RobotZero-red)
![task](https://img.shields.io/badge/World_Action_Model-magenta)
![organization](https://img.shields.io/badge/University_of_Maryland_College_Park-green)
[![project](https://img.shields.io/badge/project-blue)](https://jiayi-wu-leo.github.io/robotzero/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**RobotZero 把人类视为众多本体之一，用本体无关的稠密动作与接触表示打通人机数据：VGA 用相机系下的稠密表面法向描述身体运动，VCF 用无手指索引的接触场描述接触。仅在人类第一人称视频上后训练预训练视频扩散骨干，即可在五种机器人本体上预测未来画面与接触，20 个数据集与指标组合中拿下 18 个第一。**</p>

<!-- direction: embodied_ai -->

+ **How Much Has Embodied AI Progressed? A Meta-Analysis on Robot Manipulation Benchmarks vs. VLA, WAM, and LLM Agents**
[![paper](https://img.shields.io/badge/Arxiv_2611.37-blue)](https://arxiv.org/abs/2611.37509)
![architecture](https://img.shields.io/badge/Elo_Unified_Scale-red)
![task](https://img.shields.io/badge/Robot_Learning-magenta)
![organization](https://img.shields.io/badge/Advanced_Robotics_Centre_National_University_of_Singapore-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**本文用类似考试等值化的做法，把 2022 年 12 月至 2026 年 10 月发布的 44 个机器人操作策略与四个 benchmark 放到同一条 Elo 尺度上，得到能力约为任务难度之比的可解释模型，最好策略已是 RT-1 的约 18 倍，能力每 8.5 个月翻番而 benchmark 难度每年涨约 8.5 倍。**</p>

+ **Success Rates Are Not Model Properties: Controlled Diagnostics for VLA Evaluation**
[![paper](https://img.shields.io/badge/Arxiv_2611.38-blue)](https://arxiv.org/abs/2611.38676)
![architecture](https://img.shields.io/badge/Controlled_VLA_Diagnostics-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/National_Institute_of_Advanced_Industrial_Science_and_Technology_AIST-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**本文主张成功率不是模型属性，而是由 benchmark 或模型配置固定的评测条件下的观测量。作者在 LIBERO、LIBERO-Plus 与 SimplerEnv 上做受控诊断：改变初始状态、指令文本与执行视界后，模型间差距可达 67.3 个百分点，两款 SmolVLA 的成绩还因去掉指令附加参数而相差最多 51.7 点。**</p>

+ **SimScale: Agentic Simulation Data Scaling for Sim-to-Real Policy Learning**
[![paper](https://img.shields.io/badge/Arxiv_2611.41-blue)](https://arxiv.org/abs/2611.41502)
![architecture](https://img.shields.io/badge/SimScale-red)
![task](https://img.shields.io/badge/Sim_to_Real-magenta)
![organization](https://img.shields.io/badge/UT_Austin-green)
[![project](https://img.shields.io/badge/project-blue)](https://simscale-agentic.github.io)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SimScale 用一组代理闭环解决仿真数据扩展的两个瓶颈：生成器作者联网检索后写类别级程序化生成器，覆盖评论代理找反例，几何校验代理检查网格质量与任务可解性，直到三者达成一致才定稿。由此每个任务一次人类示范即可扩出超过 300 小时数据，训出的策略在三个双臂任务零样本真机成功率均超 96%。**</p>

+ **RoMA: VLM as Universal Robot Policy via Environment Scaling**
[![paper](https://img.shields.io/badge/Arxiv_2611.41-blue)](https://arxiv.org/abs/2611.41797)
![architecture](https://img.shields.io/badge/RoMA-red)
![task](https://img.shields.io/badge/Embodied_Agent-magenta)
![organization](https://img.shields.io/badge/S-Lab_Nanyang_Technological_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://vlm-as-policy.github.io/RoMA)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**RoMA 把通用 VLM 的世界知识、编码、二维定位与数学能力转成机器人世界模型与策略：编码代理合成 5000 个带自动校验判据的 SAPIEN 环境，环境池由 100 扩到 5000 后 LIBERO-Pro 成功率从 11.07% 升到 56.07%，并零样本迁移到真机取得 76.7% 成功率。**</p>

+ **LongContextVLA: Scaling Robot Memory to Hundreds of Images via Reasoning**
[![paper](https://img.shields.io/badge/Arxiv_2612.03-blue)](https://arxiv.org/abs/2612.03534)
![architecture](https://img.shields.io/badge/LongContextVLA-red)
![task](https://img.shields.io/badge/Long_Horizon_Task-magenta)
![organization](https://img.shields.io/badge/Stanford_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://jwbkim.github.io/longcontextvla/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**LongContextVLA 让 VLA 在实时速度下推理数百张历史图像：基于 Qwen3.5-4B，缓存历史视觉特征、并行解码推理与动作，单张 H100 上 100 万视觉 token 仅需 824 毫秒。三个记忆密集任务平均成功率 74.4%，对比最强基线 44.4%，并支持照人类视频学规则的视觉提示。**</p>

+ **MetricBridge: Metric State Readout from a Frozen Embodied Model for Multi-Embodiment Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.03-blue)](https://arxiv.org/abs/2612.03290)
![architecture](https://img.shields.io/badge/MetricBridge-red)
![task](https://img.shields.io/badge/Manipulation-magenta)
![organization](https://img.shields.io/badge/Tsinghua_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MetricBridge 在冻结的 4B 具身模型与多本体策略之间架起度量状态接口：读出头从冻结特征估计以物理单位表示的物体与末端位置，动力学预测模块补上图像里拿不到的控制器状态，再由一条共享策略输出动作块。只训 1700 万参数即在 WidowX 达 77.8%，真机成功率从 57.6% 提升到 78.8%。**</p>

+ **Beyond Text Coordinates: A Dorsal Pathway for Vision-Language-Action Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.03-blue)](https://arxiv.org/abs/2612.03325)
![architecture](https://img.shields.io/badge/Dorsal_Pathway-red)
![task](https://img.shields.io/badge/Policy_Diffusion-magenta)
![organization](https://img.shields.io/badge/SIGS_Tsinghua_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**本文主张具身定位应作为类型化接口预测而非文本坐标生成：在冻结的具身视觉语言主干上用轻量头输出归一化点、功能区热图与视觉轨迹航点，再由不接收文本的流匹配动作专家转成动作块。去掉这些 token 会让成功率下降 25.0-44.1 个百分点，读出比文本坐标快 6.68-6.90 倍。**</p>

+ **Praxis-1: From Video Pretraining to Robot Control**
[![paper](https://img.shields.io/badge/Arxiv_2612.04-blue)](https://arxiv.org/abs/2612.04352)
![architecture](https://img.shields.io/badge/Praxis_1-red)
![task](https://img.shields.io/badge/Robot_Foundation_Model-magenta)
![organization](https://img.shields.io/badge/Runway-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/runwayml/praxis-1-oss)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Praxis-1 是从视频预训练走向机器人控制的技术报告：在 27B 混合专家视频骨干上挂一个小动作专家，与视频、动作一起联合去噪，使动作以模型想象的未来为条件。对照实验显示想象未来带来的动作误差约为真实未来的 5 倍，指向视频预测才是下一步提升点；模型在 RoboLab-120 上领先并开源四个权重。**</p>

