<!-- direction: world_model -->

+ **Fast World Models Without Losing Sight of Objects**
[![paper](https://img.shields.io/badge/Arxiv_2612.20-blue)](https://arxiv.org/abs/2612.20875)
![architecture](https://img.shields.io/badge/StreamST_WM-red)
![task](https://img.shields.io/badge/JEPA-magenta)
![organization](https://img.shields.io/badge/School_of_Software_Technology_Zhejiang_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**StreamST-WM 用像素对齐的金字塔 tokenizer 与单遍因子化预测器构建目标中心世界模型，仅靠 RGB 视频即可规划，比 slot 式 JEPA 基线快约 30 倍，并把遮挡位姿误差降低六倍。**</p>

+ **CoWM-Forecast: A Collaborative Occupancy World Model for Dynamic 4D Scene Forecasting**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29959)
![architecture](https://img.shields.io/badge/CoWM_Forecast-red)
![task](https://img.shields.io/badge/World_Model-magenta)
![organization](https://img.shields.io/badge/Sun_Yat-sen_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CoWM-Forecast 用跨车共享码本把 3D 语义占用压成 BEV token，并以跨智能体上下文编码和时空传播解码预测未来自车占用，在 Co3SOP / CoHFF 上 1–3 秒平均 mIoU 相对提升 9.17% / 12.52%。**</p>

+ **Emergent Effective Physics Inside Frozen Neural World Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.25-blue)](https://arxiv.org/abs/2612.25794)
![architecture](https://img.shields.io/badge/Frozen_Physics_Lab-red)
![task](https://img.shields.io/badge/World_Model-magenta)
![organization](https://img.shields.io/badge/Artificial_Intelligence_and_Machine_Learning_Lab_Technical_University_of_Darmstadt-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**该文在冻结的循环、Transformer 与扩散世界模型中放入盲测 LLM 科学家，用 65 振子链和 26 个 Atari 100k 模型证明架构与推理细节会变成模拟宇宙的物理定律，需专门审计记忆、校准与局部性。**</p>

+ **MoWorld-1.5: A Reconstruction-Native World Model for Navigable 3D Worlds**
[![paper](https://img.shields.io/badge/Arxiv_2612.27-blue)](https://arxiv.org/abs/2612.27264)
![architecture](https://img.shields.io/badge/MoWorld_1_5-red)
![task](https://img.shields.io/badge/World_Model-magenta)
![organization](https://img.shields.io/badge/Moxin_Technology-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MoWorld-1.5 提出重建原生世界模型，经 MoPano-360 全景先验、MoLM 语义解释、MoNav 探索导航与 MoSpace 3D 高斯泼溅重建，产出可持久导航渲染的 3D 世界，部署成本低于现有开源与商业方案。**</p>

+ **STANCE: Contact-Routed World Models for Differentiable Humanoid Control**
[![paper](https://img.shields.io/badge/Arxiv_2612.30-blue)](https://arxiv.org/abs/2612.30257)
![architecture](https://img.shields.io/badge/STANCE-red)
![task](https://img.shields.io/badge/World_Model-magenta)
![organization](https://img.shields.io/badge/University_of_California_Berkeley-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**STANCE 提出按接触点路由的可微人形世界模型：内部残差只作用于驱动关节、外力只作用于 64 个候选触地点并服从摩擦与单向支撑，在 MuJoCo 与 Drake 上以一半样本达目标精度，并支持真机日志微调。**</p>

+ **WorldZero: Mastering Camera Control from Its Own Dreams**
[![paper](https://img.shields.io/badge/Arxiv_2612.31-blue)](https://arxiv.org/abs/2612.31390)
![architecture](https://img.shields.io/badge/WorldZero-red)
![task](https://img.shields.io/badge/Video_as_World_Model-magenta)
![organization](https://img.shields.io/badge/Tsinghua_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**WorldZero 用模型自身 rollout 构造后训练监督：估计相机运动与深度后重投影并只在 warp 支持区监督，两阶段课程把 60 个提示上的旋转误差从 11.99° 降到 4.13°、返回朝向误差从 12.73° 降到 4.78°。**</p>

+ **UniTra: Learning Unified Transition Representations for Latent World Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.31-blue)](https://arxiv.org/abs/2612.31430)
![architecture](https://img.shields.io/badge/UniTra-red)
![task](https://img.shields.io/badge/Latent_Dynamics-magenta)
![organization](https://img.shields.io/badge/College_of_Computer_Science_Sichuan_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**UniTra 以状态转移为中心统一前向、逆向与反向三种动力学表述，用掩码转移预测与跨形式一致性学到共享动力学结构，支持前向预测、动作推断与反向状态推断，并在四个连续控制任务上验证目标条件规划。**</p>

+ **StateFlow: Modeling Out-of-Sight State Evolution of Video World Model**
[![paper](https://img.shields.io/badge/Arxiv_2612.31-blue)](https://arxiv.org/abs/2612.31529)
![architecture](https://img.shields.io/badge/StateFlow-red)
![task](https://img.shields.io/badge/Video_as_World_Model-magenta)
![organization](https://img.shields.io/badge/The_University_of_Hong_Kong-green)
[![project](https://img.shields.io/badge/project-blue)](https://sihuiji.github.io/StateFlow.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**StateFlow 针对相机离镜再回镜的视外状态演化，用按位姿与时间索引的时空感知记忆选帧，并以视频拼接预训练与定制数据微调的两阶段课程提升一致性，在自建与公开基准上优于基线。**</p>

+ **Learning Action-Conditioned World Model through Point Trajectory Forecasting**
[![paper](https://img.shields.io/badge/Arxiv_2612.31-blue)](https://arxiv.org/abs/2612.31674)
![architecture](https://img.shields.io/badge/MoT_World_Model-red)
![task](https://img.shields.io/badge/Action_Conditioned_Prediction-magenta)
![organization](https://img.shields.io/badge/Department_of_Computer_Science_and_Engineering_University_of_Texas_at_Arlington-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**该工作提出动作条件多视角世界模型，经 Mixture-of-Transformers 在视觉潜变量与 3D 点轨迹间共享特征，并用 in-flight 推理与 diffusion forcing 做长时自回归，在 DROID 等数据上 PSNR 高约 2.2 dB、3D 误差降 38.9%。**</p>

+ **I Feel How You See: A Dynamics Model for Predicting Forces and Kinematics for High-Touch Robotic Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.31-blue)](https://arxiv.org/abs/2612.31969)
![architecture](https://img.shields.io/badge/Bin_Dynamics_Model-red)
![task](https://img.shields.io/badge/Action_Conditioned_Prediction-magenta)
![organization](https://img.shields.io/badge/Amazon_Robotics-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**BDM 是面向料箱扫掠取放的动力学模型：仅凭接触前 RGB-D、分割与规划动作，用单一 flow-matching 速度场联合生成力矩与末端轨迹潜变量及接触后视觉潜变量，轨迹 CRPS 降约 75%、RMSE 降约 26%。**</p>

+ **SlotWorld: A Fast Object-Centric World Model for Robot Learning**
[![paper](https://img.shields.io/badge/Arxiv_2612.32-blue)](https://arxiv.org/abs/2612.32619)
![architecture](https://img.shields.io/badge/SlotWorld-red)
![task](https://img.shields.io/badge/World_Model-magenta)
![organization](https://img.shields.io/badge/New_York_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://slotworld.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SlotWorld 用少量物体 slot 表示每帧并与其动作条件动力学联合学习，可从单帧预测数百步，rollout 比先前世界模型快至多两个数量级，29 秒训出的气垫球策略超过视频世界模型中训练 15 小时的策略。**</p>

+ **How World Models Misjudge Actions: A Case Study of LeWM**
[![paper](https://img.shields.io/badge/Arxiv_2612.32-blue)](https://arxiv.org/abs/2612.32755)
![architecture](https://img.shields.io/badge/LeWM_Diagnosis-red)
![task](https://img.shields.io/badge/Planning_with_World_Model-magenta)
![organization](https://img.shields.io/badge/Johns_Hopkins_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**该文系统诊断 LeWorldModel 在 Reacher、TwoRoom、Cube、PushT 上的动作误判：真实终点打分普遍优于预测终点打分，问题横跨动作编码、指令裁剪与打分整合，据此提出的三项免训练规划改动改善了 50 步成功率。**</p>

+ **ChangeJEPA: Learning and Planning in the Space of Changes**
[![paper](https://img.shields.io/badge/Arxiv_2612.32-blue)](https://arxiv.org/abs/2612.32781)
![architecture](https://img.shields.io/badge/ChangeJEPA-red)
![task](https://img.shields.io/badge/JEPA-magenta)
![organization](https://img.shields.io/badge/Hohai_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/1e12Leon/ChangeJEPA)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ChangeJEPA 证明只预测任务相关变化即可保持与预测完整未来状态相同的计划排序，落地为从 RGB 轨迹预测位置、角度与尺度累积变化，每个时域仅 2–6 个标量，四个规划任务平均成功率 90.61%。**</p>

+ **FoCo-WAM: Force-Enhanced Counterfactual World Action Models for LLM-Based Robot Agents**
[![paper](https://img.shields.io/badge/Arxiv_2612.34-blue)](https://arxiv.org/abs/2612.34891)
![architecture](https://img.shields.io/badge/FoCo_WAM-red)
![task](https://img.shields.io/badge/World_Action_Model-magenta)
![organization](https://img.shields.io/badge/OriginFlow-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**FoCo-WAM 为 LLM 机器人规划器提供反事实力觉预判：基于 1,000 小时人类视触演示预训练并经任务无关双臂模型迁移，执行前预测接触力相对静止的变化以修正动作，RoboDojo 阶段进度 20.8→42.2，真机成功率 30%→70%。**</p>

+ **You Only Dream Once: Checking Where Imagination Errors Differ in World-Model Planning**
[![paper](https://img.shields.io/badge/Arxiv_2612.35-blue)](https://arxiv.org/abs/2612.35444)
![architecture](https://img.shields.io/badge/YODO-red)
![task](https://img.shields.io/badge/Planning_with_World_Model-magenta)
![organization](https://img.shields.io/badge/University_of_Central_Florida-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**YODO 是免训练的世界模型规划检查分配算法：每个候选只想象一次、先检查领导者，剩余预算交给脚本或策略等异源候选并按误差相关性排序，在十个设置、五个模型上平均成功率较无检查规划高 22.7 点。**</p>

+ **Atlas: Persistent Spatial Memory for Map-Grounded World Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.35-blue)](https://arxiv.org/abs/2612.35528)
![architecture](https://img.shields.io/badge/Atlas-red)
![task](https://img.shields.io/badge/World_Model-magenta)
![organization](https://img.shields.io/badge/Odyssey-green)
[![project](https://img.shields.io/badge/project-blue)](https://odysseyml.github.io/atlas/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Atlas 联合生成第一人称画面与俯视地图，把外观记忆单元绑定到地图位置而非时间，按地点读写与更新，在 Minecraft 村庄中返回时恢复先前生物身份达 77%，远高于帧检索与 3D 状态等基线（至多 21%）。**</p>

<!-- direction: embodied -->

+ **Vision-Grounded Metric Primitives for Precise and Compositional Robotic Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.21-blue)](https://arxiv.org/abs/2612.21781)
![architecture](https://img.shields.io/badge/VGMP-red)
![task](https://img.shields.io/badge/Manipulation-magenta)
![organization](https://img.shields.io/badge/College_of_Computer_Science_&_Software_Engineering_Shenzhen_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**VGMP 从标定多视角 RGB-D 重建物体中心度量基元，供语言模型规划并做执行前几何约束校验，在六族基准 MetricComp-Bench 的 218 个条件下达 83.9% 严格物理成功率，显著高于标注图像规划与微调 π0.5 基线。**</p>

+ **Scaling Embodiments for Robot Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.31-blue)](https://arxiv.org/abs/2612.31577)
![architecture](https://img.shields.io/badge/CORES-red)
![task](https://img.shields.io/badge/Robot_Foundation_Model-magenta)
![organization](https://img.shields.io/badge/Stanford_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**该工作提出跨形态机器人策略训练配方 CORES：在仿真中生成 86,000 个形态变体与 1.4M 条演示，并把形态编码为 token 条件化策略，实现在传感、运动学与驱动各异的机器人间迁移，零样本泛化到未见 TidyBot 与 YAM。**</p>

+ **CLEAR: Combining Scene Changes and Action Trajectories for Robot Control**
[![paper](https://img.shields.io/badge/Arxiv_2612.33-blue)](https://arxiv.org/abs/2612.33052)
![architecture](https://img.shields.io/badge/CLEAR-red)
![task](https://img.shields.io/badge/Manipulation-magenta)
![organization](https://img.shields.io/badge/University_of_Science_and_Technology_of_China-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CLEAR 把场景变化表示与动作轨迹表示结合：效果空间由冻结视觉特征差做几何正则，ActionVAE 学轨迹潜变量并经效果引导策略驱动 flow-matching 专家，LIBERO 四套件平均 99.1%，RoboTwin 93.86% / 90.92%。**</p>

+ **NoteVLA: Vision Language Models That Take Notes for Non-Markovian Manipulation Tasks**
[![paper](https://img.shields.io/badge/Arxiv_2612.33-blue)](https://arxiv.org/abs/2612.33253)
![architecture](https://img.shields.io/badge/NoteVLA-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/Harbin_Institute_of_Technology-green)
[![project](https://img.shields.io/badge/project-blue)](https://notevla-proj.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**NoteVLA 让 VLA 主动记笔记：短期在图上标出最近动作块的物体轨迹，长期维护动作、子任务、任务三级结构化语言记忆，并可由外部 VLM 核对纠错，RoboMemArena 成功率 21.5%→58.5%（64.6%），LIBERO-Mem 65.2%→93.0%。**</p>

+ **DexWLA: Scaling Embodied Foundation Models for Agentic Dexterous Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.35-blue)](https://arxiv.org/abs/2612.35449)
![architecture](https://img.shields.io/badge/DexWLA-red)
![task](https://img.shields.io/badge/Dexterity-magenta)
![organization](https://img.shields.io/badge/Sharpa_Robotics_&_SJTU-green)
[![project](https://img.shields.io/badge/project-blue)](https://dexwla.github.io)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DexWLA 是面向 agentic 灵巧操作的具身基础模型，以约 32,000 小时第一人称视频、2,800 小时机器人轨迹与 2,400 小时视触觉数据训练，真机 25 Hz 运行、10 个任务零样本成功率 65%，灵巧手缩放增益是平行夹爪的 2.4 倍。**</p>

+ **Auto-Insert: A Code-as-Policies Framework for Contact-Rich Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22108)
![architecture](https://img.shields.io/badge/Auto_Insert-red)
![task](https://img.shields.io/badge/Manipulation-magenta)
![organization](https://img.shields.io/badge/Dexmal-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/dexmal/Auto-Insert)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Auto-Insert 为 Code-as-Policies 接触密集插入任务提炼两条原则：只用已验证方法搭建前馈感知流水线、只用离线标定数据且禁止未标定断言，使仿真积木装配未见成功率 6/10→10/10、活动时间减 58%，柔性连接器插入 0/10→4/10。**</p>

+ **SuperDexGen: Generating Dexterous Manipulation Demonstrations from Egocentric Human Videos via Hand-Object Tracking and Contact-Guided Curriculum Learning**
[![paper](https://img.shields.io/badge/Arxiv_2612.22-blue)](https://arxiv.org/abs/2612.22349)
![architecture](https://img.shields.io/badge/SuperDexGen-red)
![task](https://img.shields.io/badge/Dexterity-magenta)
![organization](https://img.shields.io/badge/The_State_Key_Laboratory_of_Multimodal_Artificial_Intelligence_Systems_Institute_of_Automation_Chinese_Academy_of_Sciences-green)
[![project](https://img.shields.io/badge/project-blue)](https://superdexgen-project.pages.dev/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SuperDexGen 从第一人称人类视频生成灵巧操作演示：用几何对齐与遮挡感知补全细化手-物跟踪，并以接触引导统一课程优化动力学，训练 GPU 时间较 FlashDexRetarget 减少 47.36%，八项真机任务零样本成功率 36.88%。**</p>

+ **A Few Minutes of Robot Motion Make Location Words Usable for a VLA**
[![paper](https://img.shields.io/badge/Arxiv_2612.23-blue)](https://arxiv.org/abs/2612.23524)
![architecture](https://img.shields.io/badge/Location_Word_Repair-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/unverified-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**该文发现 LIBERO-Object 上 VLA 靠记住固定坐标而 400 个互换回合全败（SimVLA 90.8% 原路返回），用 SAM 2 与深度生成夹爪相对方位词加随动裁剪，并配 18 分钟无抓取运动数据，把 SimVLA 互换成功率提到 67.8%。**</p>

+ **From States to Transitions: Revisiting Representation Alignment in World-Action Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.24-blue)](https://arxiv.org/abs/2612.24271)
![architecture](https://img.shields.io/badge/DRAWAM-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/The_Chinese_University_of_Hong_Kong_Shenzhen-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DRAWAM 针对世界动作模型像素预测纠缠无关外观的问题，用预训练统一潜动作模型 UniLAM 融合语义与几何转移的潜动作作对齐目标，经可学习动作查询解耦物理动态与外观，LIBERO-Plus 平均成功率 83.7%，比 Fast-WAM-Joint 高 9.7%。**</p>

+ **Mind the Cache: Agentic KV Memory Control for World Action Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.24-blue)](https://arxiv.org/abs/2612.24836)
![architecture](https://img.shields.io/badge/AMiND-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/AIML_Adelaide_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://artificer-ai-lab.github.io/AMiND/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**AMiND 提出 agentic KV 记忆控制：VLM 推理代理维护文本长期记忆并在每个动作块前把进度、历史关键帧与当前帧区域标记写入世界动作模型动作专家的原生 KV，RMBench 与 RoboTwin-MeM 平均成功率 95.8% 与 92.1%。**</p>

+ **GoWAM: World Action Models with Subgoal Imagination**
[![paper](https://img.shields.io/badge/Arxiv_2612.28-blue)](https://arxiv.org/abs/2612.28160)
![architecture](https://img.shields.io/badge/GoWAM-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/Sichuan_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**GoWAM 在预测短期未来帧之外联合预测子任务完成状态，并配子任务结构化历史记忆与视频-动作联合自蒸馏，推理时无需记忆与视频 rollout，RoboDojo 平均 10.64 分、真机 90%，20 子任务装箱比 π0.5 高 50 个百分点。**</p>

+ **CrossMemVLA: Anchor-Event Memory Coupling for Vision-Language-Action Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.30-blue)](https://arxiv.org/abs/2612.30283)
![architecture](https://img.shields.io/badge/CrossMemVLA-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/Linkerbot_EvoLabs-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CrossMemVLA 为预训练 VLA 加入视觉锚点记忆与语义事件记忆的双向耦合：进度感知查询动态选取锚点局部特征，选中的视觉证据再与事件历史联合推断并预测多时域未来事件，17 个任务平均成功率 83.2% 与 84.0%。**</p>

+ **$R^2$-WAM: Functional Reuse and Refinement of Historical Adaptations for WAMs**
[![paper](https://img.shields.io/badge/Arxiv_2612.20-blue)](https://arxiv.org/abs/2612.20948)
![architecture](https://img.shields.io/badge/R2_WAM-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/Institute_of_Automation_Chinese_Academy_of_Sciences-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**R²-WAM 按视频、上下文、动作三条功能路径对历史适配器残差逐一排序并学习任务特定组合，另加组共享新残差补空缺，仅需已存适配器；35 个 LIBERO 少样本任务 72.2% 成功率，比新训适配器高 14.3 个百分点。**</p>

+ **InterHarness: Agentic Synthesis of Diverse Dexterous Humanoid Loco-Manipulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.29-blue)](https://arxiv.org/abs/2612.29980)
![architecture](https://img.shields.io/badge/InterHarness-red)
![task](https://img.shields.io/badge/Dexterity-magenta)
![organization](https://img.shields.io/badge/Noitom_Robotics-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**InterHarness 用编码代理在仿真中为 G1、H2 人形写出 60 多个可复用技能程序，每个技能含运动学参考、物理验证抓取与可执行检查，单 G1 产出 70 多小时数据，手-物穿透帧从 30–47% 降到 1% 以下。**</p>

+ **Act by Drawing: Robot Actions as Pixels for World Action Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.32-blue)](https://arxiv.org/abs/2612.32223)
![architecture](https://img.shields.io/badge/Act_by_Drawing-red)
![task](https://img.shields.io/badge/VLA_Model-magenta)
![organization](https://img.shields.io/badge/Peking_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Act by Drawing 把动作渲染成视频画布内的规范 action panel，用像素同时表示观测与未来 6-DoF 末端位姿，不改动预训练视频生成器；在 Wan2.2-5B 上后训练后 LIBERO-Plus 88.1%、真机 Franka 75.8%、双臂 Galbot 58.3%。**</p>

+ **Do as SIMON Says: Agentic Self-Improving Motion Synthesis for Humanoid Robots**
[![paper](https://img.shields.io/badge/Arxiv_2612.35-blue)](https://arxiv.org/abs/2612.35514)
![architecture](https://img.shields.io/badge/SIMON-red)
![task](https://img.shields.io/badge/Humanoid_Control-magenta)
![organization](https://img.shields.io/badge/UIUC-green)
[![project](https://img.shields.io/badge/project-blue)](https://simon-agentic-humanoid.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SIMON 让编码代理把 50 Hz 全身运动写成可编辑程序，经物理验证器 HERO-S 执行并诊断失败，再把验证过的技能蒸馏为可迁移上下文且不更新权重，1,856 个仿真场景单会话解决 98.4%，SIMPLE 基准解出 89/90 个布局。**</p>

