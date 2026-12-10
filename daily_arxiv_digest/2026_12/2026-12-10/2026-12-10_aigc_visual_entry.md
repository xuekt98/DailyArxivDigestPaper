<!-- direction: aigc_generation -->

+ **CamPrompt: Camera-Controlled Video-to-Video Generation from Text Prompt**
[![paper](https://img.shields.io/badge/Arxiv_2612.09-blue)](https://arxiv.org/abs/2612.09374)
![architecture](https://img.shields.io/badge/cam_prompt_dense_conditioning-red)
![task](https://img.shields.io/badge/Controllable_Generation-magenta)
![organization](https://img.shields.io/badge/Google-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**用一句自然语言指令（如「向右转镜头」）重拍源视频，CamPrompt 在 136K 条多视角视频上标注相机运动文本训练，基于 Wan 2.1 实现，FVD 较参数化控制的 SOTA 下降 6.7%。**</p>

+ **MoTIF: Motion, Trajectory, and Identity Factorization for Multi-Subject Video Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.10-blue)](https://arxiv.org/abs/2612.10066)
![architecture](https://img.shields.io/badge/motif_factorized_control_representation-red)
![task](https://img.shields.io/badge/Multi_Subject_Personalization-magenta)
![organization](https://img.shields.io/badge/Arizona_State_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://motif-video.github.io)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**MoTIF 把多主体视频生成拆成身份、轨迹、动作三套独立控制，并用自动管线从实拍视频抽取去视角的骨架动作，多主体时序合成中姿态误差降低 17%，身份准确率达最佳基线的 2.5 倍。**</p>

+ **Global Time, Local Blocks: Generating Minute-Long Videos from Action Schedules**
[![paper](https://img.shields.io/badge/Arxiv_2612.10-blue)](https://arxiv.org/abs/2612.10133)
![architecture](https://img.shields.io/badge/timeweave_rolling_timeline_conditioning-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/School_of_Software_Engineering_Huazhong_University_of_Science_and_Technology-green)
[![project](https://img.shields.io/badge/project-blue)](https://vibe-hust.github.io/timeweave_page/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**TimeWeave 用滚动时间线条件与全局上下文锚定，把 10 秒短序列蒸馏出的因果生成器外推到分钟级，在 128 条一分钟事件时间线上把时序跟随分数从 0.564 提到 0.610、定位 mIoU 从 0.200 提到 0.251。**</p>

+ **StudentProbe: What Survives Distillation in Training-Free Video Diffusion Acceleration**
[![paper](https://img.shields.io/badge/Arxiv_2612.10-blue)](https://arxiv.org/abs/2612.10628)
![architecture](https://img.shields.io/badge/student_probe_registration_protocol-red)
![task](https://img.shields.io/badge/Video_Acceleration-magenta)
![organization](https://img.shields.io/badge/University_of_Illinois_at_Urbana-Champaign-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**StudentProbe 首次把每个蒸馏学生与其教师放在匹配噪声水平、同一 GPU 类型的受控条件下测量，发现学生保留了教师的注意力集中度与特征冗余，据此组装的免训练加速在四个学生上达到 2.5 到 3.5 倍端到端加速。**</p>

+ **CADeau: Multimodal Generation of CAD Models from Text and Images**
[![paper](https://img.shields.io/badge/Arxiv_2612.10-blue)](https://arxiv.org/abs/2612.10754)
![architecture](https://img.shields.io/badge/cadeau_cadquery_program_generator-red)
![task](https://img.shields.io/badge/3D_Generation-magenta)
![organization](https://img.shields.io/badge/Laboratory_for_Applied_Mechanical_Design_EPFL-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**CADeau 从自然语言描述与多视角 RGB 图像生成可执行的 CadQuery 程序，训练渲染集含 136,132 个 CAD 实例，在 45 个实物照片上中位 Chamfer 距离降低 8.8 倍、F-score@0.05 从 0.2026 提升到 0.8164。**</p>

+ **Noise Forcing: Noise-Aware Teacher Supervision for Few-Step Visual Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.10-blue)](https://arxiv.org/abs/2612.10879)
![architecture](https://img.shields.io/badge/noise_forcing_ncc_hng-red)
![task](https://img.shields.io/badge/Diffusion_Distillation-magenta)
![organization](https://img.shields.io/badge/Tsinghua_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://yijingcui0611.github.io/noise-forcing/)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Noise Forcing 先用 KL 散度为 DMD 的教师预测误差建立上界，再用噪声循环校正与高噪门控修正失配的监督信号，文本到图像 FID 达 15.83（较 DMD2 低 17.7%），文本到视频 VBench 总分 85.25。**</p>

+ **Atlas: Autoregressive View Synthesis from Reconstruction to Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12474)
![architecture](https://img.shields.io/badge/atlas_framewise_autoregressive_diffusion-red)
![task](https://img.shields.io/badge/4D_Reconstruction-magenta)
![organization](https://img.shields.io/badge/World_Labs-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Atlas 用逐帧自回归扩散模型把 3D 重建与生成统一到一条谱系上，支持文本、图像、深度与时间戳条件，14B 模型蒸馏到 8 步后在 Orbia 上相机控制达 93.3 分，4D 重建也超过专用模型。**</p>

+ **WaDi: Weight Direction-aware Distillation for Few-step Visual Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12549)
![architecture](https://img.shields.io/badge/lorad_low_rank_rotation_adapter-red)
![task](https://img.shields.io/badge/Diffusion_Distillation-magenta)
![organization](https://img.shields.io/badge/PCA_Lab_VCIP_College_of_Computer_Science_Nankai_University-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/gudaochangsheng/WaDi)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**WaDi 发现一步生成器相对教师的权重变化由方向而非范数主导且呈低秩结构，提出低秩旋转适配器 LoRaD，一步图像只训约 10% 参数即达 SOTA FID，四步视频约 20%，并扩展到 33B 的 MiniMax-H3。**</p>

+ **OctGrow: Efficient 3D Generation via Sparse Octree Growth**
[![paper](https://img.shields.io/badge/Arxiv_2612.12-blue)](https://arxiv.org/abs/2612.12698)
![architecture](https://img.shields.io/badge/octgrow_sparse_octree_flow-red)
![task](https://img.shields.io/badge/3D_Generation-magenta)
![organization](https://img.shields.io/badge/Shanghai_Jiao_Tong_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**OctGrow 把几何细化与节点潜变量输运对齐到稀疏八叉树生长全过程，用保守表面密度与稀疏八叉树流让两者流水并行，在 Toys4K 上生成器 FLOPs 减少 80.2%，批量 4 时端到端加速 2.27 倍。**</p>

+ **Evaluating and Optimizing Scene Constraints in Video Generation**
[![paper](https://img.shields.io/badge/Arxiv_2612.13-blue)](https://arxiv.org/abs/2612.13012)
![architecture](https://img.shields.io/badge/scene_align_structured_specification-red)
![task](https://img.shields.io/badge/Video_Generation-magenta)
![organization](https://img.shields.io/badge/Beijing_University_of_Posts_and_Telecommunications-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**SceneBench 把生成目标拆成可逐条核验的原子约束，SceneAlign 则免训练地搜索结构化场景规格；在 5 个生成器上五维宏平均从 0.616 提升到 0.737，最大增益出现在状态转移、事件顺序与因果结果约束上。**</p>

<!-- direction: aigc_editing -->

+ **Erasing the Haunt: Explicit Effect Attribution for Object Removal**
[![paper](https://img.shields.io/badge/Arxiv_2612.10-blue)](https://arxiv.org/abs/2612.10996)
![architecture](https://img.shields.io/badge/eea_effect_attribution_field-red)
![task](https://img.shields.io/badge/Inpainting-magenta)
![organization](https://img.shields.io/badge/The_Hong_Kong_University_of_Science_and_TechnologyGuangzhou-green)
[![project](https://img.shields.io/badge/project-blue)](https://github.com/xiuwk0820/EEA)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**EEA 把被删物体在轮廓之外的阴影、反射等外部效应单独建模为外效应场，只让冻结生成器重绘这一区域，在 RemovalBench 与 RORD-Val 上分别取得 27.66 dB 与 26.24 dB 的 PSNR。**</p>

+ **ReCAST: Long-Horizon Multi-Turn Image Editing via Sequential Resampling**
[![paper](https://img.shields.io/badge/Arxiv_2612.14-blue)](https://arxiv.org/abs/2612.14085)
![architecture](https://img.shields.io/badge/recast_sequential_resampling-red)
![task](https://img.shields.io/badge/Instruction_Editing-magenta)
![organization](https://img.shields.io/badge/Adobe-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**ReCAST 用最多 10 轮的高保真编辑轨迹配合序列重采样训练，暴露模型自身的累积缺陷，EdiVal-Bench Overall 达 76.8% 超过 Nano Banana 2 的 75.6%，20 轮时指令跟随从 46.8% 提升到 79.4%。**</p>

<!-- direction: aigc_rl -->

+ **Efficient Inference-Time Scaling for Text-to-Image Flow Models**
[![paper](https://img.shields.io/badge/Arxiv_2612.09-blue)](https://arxiv.org/abs/2612.09505)
![architecture](https://img.shields.io/badge/fortuna_latent_space_verifier-red)
![task](https://img.shields.io/badge/Best_of_N-magenta)
![organization](https://img.shields.io/badge/CVIT_IIIT_Hyderabad-green)
[![project](https://img.shields.io/badge/project-blue)](http://katha-ai.github.io/projects/fortuna)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**Fortuna 在去噪早期估计干净潜变量并直接在潜空间打分，只让最优候选完整去噪与解码，推理时间比标准推理时扩展减少 71% 与 90%，轻量验证器在 GenEval 与 DrawBench 上平均准确率达 86.4%。**</p>

+ **Learning to Intervene: Execution-Grounded Policies for Counterfactual Traffic Video Editing**
[![paper](https://img.shields.io/badge/Arxiv_2612.10-blue)](https://arxiv.org/abs/2612.10094)
![architecture](https://img.shields.io/badge/lite_execution_grounded_policy-red)
![task](https://img.shields.io/badge/RL_for_Video-magenta)
![organization](https://img.shields.io/badge/The_University_of_Texas_at_Austin-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**LITE 把交通视频反事实编辑拆成决策与渲染两步，27B 控制器在 120 个留出干预任务上经多轮强化学习取得 1.16 倍指令对齐与 1.27 倍人工成功率，平均交互轮数只有基线的 0.83 倍，训练循环不含视频合成。**</p>

+ **Sparsity for Streaming: Towards Real-Time Video Editing on Minimax-H3**
[![paper](https://img.shields.io/badge/Arxiv_2612.13-blue)](https://arxiv.org/abs/2612.13358)
![architecture](https://img.shields.io/badge/f2edit_sparse_attention_editor-red)
![task](https://img.shields.io/badge/Preference_Optimization_Visual-magenta)
![organization](https://img.shields.io/badge/School_of_Artificial_Intelligence_Shanghai_Jiao_Tong_University-green)
[![note](https://img.shields.io/badge/note-mediumorchid)]() <p style="font-size: 14px;">**F2Edit 用稀疏注意力让目标帧只读对应源帧与有限目标窗口，注意力开销与视频长度成线性，配合编辑区域头与 Diffusion-DPO 自偏好微调，在两块 A100 上流式编辑达到 2.4 FPS、八块 B200 达到 24 FPS。**</p>

