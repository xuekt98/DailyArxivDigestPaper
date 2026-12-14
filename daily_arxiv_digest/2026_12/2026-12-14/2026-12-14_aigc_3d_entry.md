<!-- direction: aigc_generation -->

+ **Plan2Stream: Real-Time Long Audio-Video Generation with Continuous Planning**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12018)
![architecture](https://img.shields.io/badge/Plan2Stream_Continuous_Planning-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/Adobe_Research-green)
[![project](https://img.shields.io/badge/project-blue)](https://lin-zhao-resolve.github.io/Plan2Stream/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Plan2Stream 用持续规划的两阶段架构解耦长程规划与短块合成，通过训练对齐的滚动引导与计划对齐 RoPE 限制计划上下文长度，并把两阶段联合蒸馏到四步采样，在 640×352 下达到 58 FPS 的实时刻度。**</p>

+ **PartKey: Unlocking Part-Level 3D Generation in Structured-Latent Models via Attention Probing**
[![paper](https://img.shields.io/badge/Arxiv_2612.13-blue)](https://arxiv.org/abs/2612.13905)
![architecture](https://img.shields.io/badge/PartKey_Attention_Probing-red)
![task](https://img.shields.io/badge/3D_Generation-magenta)
![organization](https://img.shields.io/badge/Trinity_College_Dublin-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**PartKey 证明预训练结构化潜变量生成器的交叉注意力已隐含部件结构，用占主干 0.004% 参数的轻量探针把内部特征蒸馏成全分辨率 3D 部件分割，再在原位补全被遮挡内部，全程无需任何 3D 部件标注。**</p>

+ **BRAVER: Animating RGB References into Reusable RGBA Videos**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16112)
![architecture](https://img.shields.io/badge/BRAVER_RGBA_Video_Generation-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/Zhejiang_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://longxiang-ai.github.io/BRAVER)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**BRAVER 是首个统一的 RGBA 视频生成框架，同时支持文本条件生成、RGB 参考引导动画与无输入 matte 的前景抽取，用不透明核心梯度正则与 FADE 组成的区域感知 alpha 监督守住半透明细节，300 条提示上边缘缺陷率仅 2.3%。**</p>

+ **Reference Forcing: Multi-Round Interactive Streaming Video Generation with Visual References**
[![paper](https://img.shields.io/badge/Arxiv_2612.15-blue)](https://arxiv.org/abs/2612.15059)
![architecture](https://img.shields.io/badge/Reference_Forcing_Streaming-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/Tsinghua_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Reference Forcing 用参考重缓存加局部精修、参考汇即记忆两个免训练组件，把视觉参考接入流式视频生成的条件历史，并用按物体版本与空间读权重管理状态，使新引入对象忠于参考、未变对象保持原有身份。**</p>

+ **EgoStage: Scene-Grounded Egocentric Video and 3D Hand Motion Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.15-blue)](https://arxiv.org/abs/2612.15791)
![architecture](https://img.shields.io/badge/EgoStage_Diffusion_Unified-red)
![task](https://img.shields.io/badge/Motion_Generation-magenta)
![organization](https://img.shields.io/badge/University_of_Illinois_Urbana-Champaign-green)
[![project](https://img.shields.io/badge/project-blue)](https://egostage.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**EgoStage 用统一扩散框架同时生成第一人称视频与 3D 双手轨迹，借助重建环境给出的视角对齐深度与语义线索保持空间落地，并以时间手部解码器从中间特征直接预测轨迹，还配套自动标注流水线产出 EgoStage-Bench。**</p>

+ **StruC: Structured SVG Generation via Contour Latent Flow**
[![paper](https://img.shields.io/badge/Arxiv_2612.15-blue)](https://arxiv.org/abs/2612.15910)
![architecture](https://img.shields.io/badge/StruC_Contour_Latent_Flow-red)
![task](https://img.shields.io/badge/Image_Generation-magenta)
![organization](https://img.shields.io/badge/Simon_Fraser_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://mingrui-zhao.github.io/StruC/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**StruC 用空间结构化的轮廓表示把 SVG 的形状拆分、绘制顺序与外观属性放进同一个共享空间，由结构化潜变量流模型生成轮廓支撑与局部内容，再解码装配成支持开放笔触、闭合形状与复合填充的可编辑 SVG。**</p>

+ **CultureSim: Diverse Cultural Visual Generation via Perspective Simulation**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16032)
![architecture](https://img.shields.io/badge/CultureSim_Multi_Agent_Simulation-red)
![task](https://img.shields.io/badge/Image_Generation-magenta)
![organization](https://img.shields.io/badge/Inner_Mongolia_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CultureSim 用多智能体文化模拟框架生成多样且忠实的文化视觉内容：1211 个来自 16 个国家的人设先各自描述活动再互评形成描述池，随后识别不同形态的场景并组织为场景图，最终转成图像与视频提示词。**</p>

+ **Don't Waste Tokens: Relaxed Resampling Speculative Decoding (RRSD) for Autoregressive Image Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16102)
![architecture](https://img.shields.io/badge/RRSD_Relaxed_Resampling-red)
![task](https://img.shields.io/badge/Image_Generation-magenta)
![organization](https://img.shields.io/badge/Indiana_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Relaxed Resampling 推测解码用视觉 token 相似度判断拒绝后能否继续验证：从目标分布采样候选并提交首个与被拒 token 足够相似的替换，再用同一轮预测验证后续提案，在 MS-COCO 上把自回归图像生成加速 6 倍以上。**</p>

+ **WorldWithin: Native 3D Scene Generation in World Space with Video Diffusion Priors**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16406)
![architecture](https://img.shields.io/badge/WorldWithin_Scene_Registers-red)
![task](https://img.shields.io/badge/Scene_Generation-magenta)
![organization](https://img.shields.io/badge/Shanghai_Jiao_Tong_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://lynne2k.github.io/WorldWithin/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**WorldWithin 在世界坐标里原生生成 3D 场景，用可学习场景寄存器与视频 token 在共享文本、图像、相机条件下联合交互，再由锚点局部解码器映射成统一的 3D 高斯场景，经场景蒸馏后只需四步采样即可反复沿新轨迹渲染。**</p>

+ **Planopolis: From a Single Layout to a Realistic 3D Urban World**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16851)
![architecture](https://img.shields.io/badge/Planopolis_Cascaded_Semantic-red)
![task](https://img.shields.io/badge/Scene_Generation-magenta)
![organization](https://img.shields.io/badge/KAIST_AI-green)
[![project](https://img.shields.io/badge/project-blue)](https://cvlab-kaist.github.io/Planopolis/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Planopolis 用级联语义条件把俯视语义图与高度图直接变成细节丰富的城市场景网格，先做高度感知的语义分布提升与体素语义引导形状生成，再把空间对齐的深度与语义交给视频扩散生成逼真外观。**</p>

+ **Self-Rendered Conditioning: Video Diffusion Models Predict the Depth to Control Their Own Camera**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16863)
![architecture](https://img.shields.io/badge/VideoSRC_Self_Rendered_Conditioning-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/Samsung_R&D_Institute_UK-green)
[![project](https://img.shields.io/badge/project-blue)](https://ahmedbourouis.github.io/VideoSRC/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Video Self-Rendered Conditioning 让视频扩散 Transformer 通过引导相机的适配器预测控制自身相机运动所需的深度，用该深度沿目标轨迹渲染首帧再经补全输入回同一 DiT，从而免去外部深度估计器与逐片尺度估计。**</p>

+ **CoAct: Contact-Grounded Human-Scene Interaction Synthesis with Agent Guidance**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17010)
![architecture](https://img.shields.io/badge/CoAct_Contact_Plan_Agent-red)
![task](https://img.shields.io/badge/Motion_Generation-magenta)
![organization](https://img.shields.io/badge/Technical_University_of_Munich-green)
[![project](https://img.shields.io/badge/project-blue)](https://xzhang-t.github.io/CoAct/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CoAct 用智能体引导的方式合成人景交互：智能体依据动作语义与场景上下文提出初始 3D 接触计划，视频模型先验提供自然运动来修订该计划，再由修订后的计划指导人体动作优化，提升几何一致性与运动自然度。**</p>

+ **SoPhy: Physically Plausible Video Generation via Self-Distillation**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17344)
![architecture](https://img.shields.io/badge/SoPhy_Self_Distillation-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/Mohamed_bin_Zayed_University_of_Artificial_Intelligence_MBZUAI-green)
[![project](https://img.shields.io/badge/project-blue)](https://haiderzm.github.io/sophy/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SoPhy 观察到用稀疏关键帧做插值时同一模型的输出更符合物理规律，于是把预训练视频扩散模型适配成插值教师，再以特征成对关系对齐把物理合理性蒸馏给不接收关键帧的学生，并用学生指数滑动平均回灌教师。**</p>

+ **DECODE: Decoupling Unpredictable Content from Drift in Self-Distillation for Long Autoregressive Video Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18615)
![architecture](https://img.shields.io/badge/DECODE_Drift_Grafting-red)
![task](https://img.shields.io/badge/Diffusion_Distillation-magenta)
![organization](https://img.shields.io/badge/Philo_AI-green)
[![project](https://img.shields.io/badge/project-blue)](https://shawksliang.github.io/DECODE/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**DECODE 从数据与训练两侧把不可预测内容与漂移解耦：漂移嫁接把学生在线滚动与真实视频的差值加到干净历史上，目标投影监督只让教师在低频带监督学生，再配内容根锚点守住开场，在 VBench-Long 上超过现有自蒸馏方法。**</p>

+ **From Diffusion to Real Time: A Character-Agnostic Recipe for Distilling Audio-Driven Talking-Head Video into Small Autoregressive Avatars**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18661)
![architecture](https://img.shields.io/badge/Talking_Head_Avatar_Distillation-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/University_of_Belgrade_Faculty_of_Organizational_Sciences-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文给出一套与角色无关的说话头像蒸馏配方：把教师渲染蒸馏成 660 万参数的自回归步模型，靠头部稳定化、五帧窗口编码器、只画嘴不回流历史的嘴部专家，以及以冻结 DINOv3 特征为判别依据的参考解码器，单卡可达约 13 倍实时。**</p>

+ **Mosaic4D: Ray-Anchored 4D Mesh Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18685)
![architecture](https://img.shields.io/badge/Mosaic4D_Ray_Anchored_Boxes-red)
![task](https://img.shields.io/badge/4D_Generation-magenta)
![organization](https://img.shields.io/badge/Technical_University_of_Munich-green)
[![project](https://img.shields.io/badge/project-blue)](https://robinborth.github.io/mosaic4d/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Mosaic4D 为 4D 网格生成引入射线锚定：每一帧都在自己的相机光线上生成紧致盒子并联合求解所有盒子的放置，使几何始终精确投影到对应像素，同时由盒标记解析相对尺度与深度，可统一支持单图、多视角与动态生成。**</p>

+ **Faithful Observation-Grounded 3D Mesh Generation via Latent Forcing**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18731)
![architecture](https://img.shields.io/badge/FORGE3D_Latent_Forcing-red)
![task](https://img.shields.io/badge/3D_Generation-magenta)
![organization](https://img.shields.io/badge/KAIST-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**FORGE3D 用几何与外观的潜变量强制把多视角观测直接编码进生成潜空间，让生成从已观测证据起步而非从噪声出发，配合对应关系感知的多视角注意力微调，并发布含 300 余资产、20 背景、24 视角的 FORGE3DBench。**</p>

+ **There and Back Again: Higher-Order Bidirectional Consistency for Few-Step Flow Matching**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18933)
![architecture](https://img.shields.io/badge/JBiFM_Higher_Order_Consistency-red)
![task](https://img.shields.io/badge/Flow_Matching-magenta)
![organization](https://img.shields.io/badge/The_University_of_Texas_at_Austin-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**JBiFM 指出双向流匹配只在真值构造的状态上训练、而反演查询的是模型自身走出的状态，于是推导零阶与高阶约束，并用一个 teacher-forced 高阶项把重建状态处的瞬时速度对齐到真值状态，显著改善少步重建与蒸馏质量。**</p>

<!-- direction: aigc_editing -->

+ **Out of Nowhere: Geometry-Grounded, Training-Free Insertion of Vulnerable Road Users for Stress-Testing Driving Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14180)
![architecture](https://img.shields.io/badge/OoN_Geometry_Grounded_Insertion-red)
![task](https://img.shields.io/badge/Video_Inpainting-magenta)
![organization](https://img.shields.io/badge/Innovation_Center_California_ICC_Volkswagen_Group_of_America-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**论文给出免训练的道路弱势参与者插入管线：把场景写成测试协议，由规划器算出场景内路径与逐帧框，渲染器只在采样循环上做 SDEdit 式掩码融合并钉住真车潜变量，使儿童从车后真实冒出，并据此构建 OoN-Bench 压测驾驶模型。**</p>

+ **TesserOn: Synchronized Multi-View Video Virtual Try-On from a Single Video**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16588)
![architecture](https://img.shields.io/badge/TesserOn_Multi_View_Inpainting-red)
![task](https://img.shields.io/badge/Video_Editing-magenta)
![organization](https://img.shields.io/badge/South_China_University_of_Technology-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/locphattruong/TesserOn)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**TesserOn 用一个网络同时完成多视角视频虚拟试衣：把同一时刻的各视角平铺成画布并沿时间堆叠，使观测视角改衣与未观测视角合成统一为一次图像补全，由预训练图像 DiT 求解，并引入 NCS-PosMap 身体表示引导跨视角对应。**</p>

+ **Drift Rehearsal: Learning Error Compensation for Multi-Turn Image Editing**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17123)
![architecture](https://img.shields.io/badge/Drift_Rehearsal_Student_Rollout-red)
![task](https://img.shields.io/badge/Instruction_Editing-magenta)
![organization](https://img.shields.io/badge/Tencent-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/ZhuJiwei111/Drift-Rehearsal)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Drift Rehearsal 用「排练漂移」的方式训练多轮编辑器：误差回收式补偿编辑用回收的预测残差扰动参考输入并保留原编辑目标，学生滚动蒸馏再把教师在原图与累积指令下的分布蒸进学生，从而抑制画质退化与早期编辑被抹除。**</p>

+ **Fast Cross-Domain Image Composition via One-Step Inversion**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17929)
![architecture](https://img.shields.io/badge/ASAP_One_Step_Inversion-red)
![task](https://img.shields.io/badge/Image_Editing-magenta)
![organization](https://img.shields.io/badge/Department_of_Electrical_and_Electronic_Engineering_Hanyang_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ASAP 把跨域图像合成的核心开销压成一次前向：用一步反演网络把合成图映射成任务相关的初始潜变量，网络额外吃前景掩码并通过空间掩码交叉注意力注入 DINOv2 前景特征，再由冻结的少步生成器做风格协调与背景保持。**</p>

+ **Don't Disconnect, Just Redirect: Rotation-Based Residual Steering for Multi-Instance Image Editing**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18495)
![architecture](https://img.shields.io/badge/RoSIE_Rotation_Steering-red)
![task](https://img.shields.io/badge/Instruction_Editing-magenta)
![organization](https://img.shields.io/badge/National_Taiwan_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**RoSIE 面向多实例图像编辑提出免训练的旋转式残差引导：在每个 transformer block 之后用同一次前向内的参考图、指令与邻居实例 token 合成互补引导信号，把每个 token 的残差更新偏置旋转到新方向而保持幅值，从而兼顾实例解耦与整体连贯。**</p>

<!-- direction: recon_3d -->

+ **SAM 3D-Video: Temporally Coherent Online Object Reconstruction**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12129)
![architecture](https://img.shields.io/badge/SAM3D_Video_Online_Reconstruction-red)
![task](https://img.shields.io/badge/Object_Reconstruction-magenta)
![organization](https://img.shields.io/badge/University_of_Freiburg-green)
[![project](https://img.shields.io/badge/project-blue)](https://genintel.github.io/SAM3D-V)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SAM 3D-Video 把单图 3D 生成器 SAM 3D 改造成在线视频模型：每帧从上一帧潜变量热启动并累积已解码的可见性证据，通过部分强制锁住被判为已观测的形状 token、其余自由生成，无需微调即可保持跨帧形状与纹理一致。**</p>

+ **AGT: Amodal 4D Reconstruction from Obstructed Driving Videos**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12136)
![architecture](https://img.shields.io/badge/AGT_Amodal_Gaussian_Transformer-red)
![task](https://img.shields.io/badge/3D_Gaussian_Splatting-magenta)
![organization](https://img.shields.io/badge/University_of_Michigan_Ann_Arbor-green)
[![project](https://img.shields.io/badge/project-blue)](https://agt4d.github.io/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**AGT 是面向遮挡行车视频的非模态 4D 重建前馈模型：它从输入帧一次前向重建被观测到的 4D 高斯部分，相机遮挡而无人看见的区域则交给生成式补全，配合从行车视频与自动驾驶数据集合成的 AmodalDrive 训练与评测。**</p>

+ **SimNet++: From Real Captures to Physically Interactive Worlds**
[![paper](https://img.shields.io/badge/Arxiv_2612.13-blue)](https://arxiv.org/abs/2612.13621)
![architecture](https://img.shields.io/badge/SimNetPlus_Scene_Program-red)
![task](https://img.shields.io/badge/Scene_Reconstruction-magenta)
![organization](https://img.shields.io/badge/Technical_University_of_Munich-green)
[![project](https://img.shields.io/badge/project-blue)](https://kaldir.vc.cit.tum.de/simnetpp)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SimNet++ 把 ScanNet++ 全部 1006 个真实采集场景重建为物理可交互的孪生世界：由多模态 LLM 智能体编排出含对象、部件、关节与物理属性的可复用部件级场景程序，再用部件感知几何对齐与观察引导的物理精修修正穿透、失稳与关节运动问题。**</p>

+ **Aion: Unified 4D Reconstruction, Tracking, and Forecasting in Continuous Time**
[![paper](https://img.shields.io/badge/Arxiv_2612.15-blue)](https://arxiv.org/abs/2612.15409)
![architecture](https://img.shields.io/badge/Aion_Continuous_Time_4D-red)
![task](https://img.shields.io/badge/Scene_Reconstruction-magenta)
![organization](https://img.shields.io/badge/Wayve-green)
[![project](https://img.shields.io/badge/project-blue)](https://aion-4d.github.io)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Aion 是面向连续时间的一体化 4D 几何基础模型：把带时间戳的 RGB 帧一次性编码成全局 4D 场景表示，在输入帧、帧间与最后一帧之后都能查询几何、相机与 3D 轨迹，并直接用异步 LiDAR 等传感器测量作为帧间监督。**</p>

+ **Dwell3R: Streaming 4D Human-Scene Reconstruction with Persistent Spatiotemporal Memory**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17158)
![architecture](https://img.shields.io/badge/Dwell3R_Scene_And_Human_Memory-red)
![task](https://img.shields.io/badge/Scene_Reconstruction-magenta)
![organization](https://img.shields.io/badge/University_of_Tübingen-green)
[![project](https://img.shields.io/badge/project-blue)](https://pradyumnaym.github.io/dwell3r)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Dwell3R 用两套互补的持久记忆从单目 RGB 流中流式重建人体、场景、相机与接触：场景记忆累积观测并为任意 3D 查询返回最近的表面点与法向，人体记忆跨帧携带姿态与接触证据，从而修正身体与表面的接触关系。**</p>

+ **MAGE: Metric Agentic Geometry Estimation using Accidental Rulers**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17342)
![architecture](https://img.shields.io/badge/MAGE_Accidental_Rulers-red)
![task](https://img.shields.io/badge/Depth_Estimation-magenta)
![organization](https://img.shields.io/badge/Google_DeepMind-green)
[![project](https://img.shields.io/badge/project-blue)](https://guangzhaohe.com/mage)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MAGE 用「偶然的尺子」思路解锁野外度量深度监督：智能体流水线自动在图像与视频中识别尺寸已知或可从网上查到的物体，取回其物理尺寸分布作为尺度参考，把相对几何换算成准确度量深度，并据此训练单目度量深度模型。**</p>

+ **GHOST: Geometric Human Out-of-sync Spatio-Temporal Reconstruction**
[![paper](https://img.shields.io/badge/Arxiv_2612.17-blue)](https://arxiv.org/abs/2612.17681)
![architecture](https://img.shields.io/badge/GHOST_Geodesic_Median_Fusion-red)
![task](https://img.shields.io/badge/Multi_View_Reconstruction-magenta)
![organization](https://img.shields.io/badge/ETH_Zurich-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**GHOST 面向未同步、未标定的多视角视频重建人体：各视角独立估计身体后，用跨视角人体位姿的测地距离恢复时间偏移（平均误差小于一帧），再以测地中位数融合并把结果放入由独立估计的场景几何确定的度量世界。**</p>

+ **Edge-based Pose Optimization for 3D Foundation Models Revisited**
[![paper](https://img.shields.io/badge/Arxiv_2612.18-blue)](https://arxiv.org/abs/2612.18375)
![architecture](https://img.shields.io/badge/EPO_Edge_Based_Pose_Optimization-red)
![task](https://img.shields.io/badge/Multi_View_Reconstruction-magenta)
![organization](https://img.shields.io/badge/Graz_University_of_Technology-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/mattiadurso/EPO)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**EPO 重访 3D 基础模型的位姿优化：不用关键点匹配也不用多视角轨迹，只用亚像素边缘残差在粗到细策略下联合优化冻结 3DFM 的相机与深度，同时服务离线/在线重建与视觉重定位，在 ETH3D 上把 VGGT-Ω 的 AUC@1 大幅抬升。**</p>

+ **MirR3R: Enabling Mirror Reflection Understanding in Feed-Forward 3D Reconstruction**
[![paper](https://img.shields.io/badge/Arxiv_2612.16-blue)](https://arxiv.org/abs/2612.16139)
![architecture](https://img.shields.io/badge/MirR3R_Two_Pass_Mirror_Aware-red)
![task](https://img.shields.io/badge/Multi_View_Reconstruction-magenta)
![organization](https://img.shields.io/badge/Stony_Brook_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://sa011.github.io/MirR3R/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MirR3R 让任意前馈 3D 模型具备镜面理解能力：第一遍把镜子当门洞预测镜后透射点，第二遍遮住镜子把它当海报预测镜面点，透射点沿镜面对称即得反射点，并配套程序化生成镜子的 MirRooms-Syn 与实拍两遍扫描的 MirRooms-Real。**</p>

