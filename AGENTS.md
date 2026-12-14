# daily-arxiv-paper

Daily arXiv paper collection, filtering, summarization, and reading notes.

> Initialized by the `mine-init-codex-project` skill on 2026-10-05.
> Edit this file to describe your project's structure, conventions, and any
> durable team agreements Codex should follow when working in this repo.

## Project Handbook

项目根目录下的 `project_handbook/` 是 Codex 在每个新会话开始时默认读取的项目手册。**Codex 在开始任何工作前，都应自动加载以下文件：**

- `project_handbook/project_architecture/ARCHITECTURE.md` — 项目的组织架构、目录划分、模块边界与依赖关系。
- `project_handbook/project_rules/RULES.md` — 项目级操作规则，包含 Windows / PowerShell 路径安全禁令。
- `project_handbook/project_skills/` — 项目本地 skills 的存放目录；按需读取其中的 skill 文件。
- `project_handbook/project_tools/` — 仅在根据本项目需要定制的 tools 存放目录；按需读取使用。

**危险命令**：Windows / PowerShell 环境下不要用 `cmd /c` 做路径操作，要用 PowerShell 原生命令 + `-LiteralPath` + 单引号包裹路径，详见 `project_handbook/project_rules/RULES.md` “危险命令禁令” 一节。

临时文件统一放在仓库根目录下的 `codex_temp/`（已在 `.gitignore` 中忽略其内容）。

## Remote Mirror (optional)

<!-- 如果项目启用了远程 GPU 镜像（运行 init_project.py 时使用了 --remote-path），下面会被替换为真实路径。 -->
<!-- 默认占位文本：项目尚未配置远程镜像。如需启用，请运行： -->
<!-- python scripts/init_project.py . --remote-path /share/home/xuekt/projects/<your-project>/ -->

> 项目当前**未配置远程 GPU 镜像**。如需在远程 SLURM 集群上跑训练/测试，运行：
>
> ```bash
> python scripts/init_project.py . --remote-path /share/home/xuekt/projects/<your-project>/
> ```
>
> 这会 SSH 到 `10.21.20.154` 并创建远程 `<remote-path>/codex_temp/`。
> 远程项目根目录需要你提前建好。

## 项目结构

本项目收纳**每日 arXiv 论文日报**：抓取 10 个分类（cs.CV / cs.CL / cs.AI / cs.LG /
cs.RO / cs.SD / cs.IR / eess.AS / cs.SE / cs.HC）的最新公告批次，按 **5 个 axis × 9 个 direction**
各出排名报告与条目目录，当天目标 **100 篇**。

现行口径（`mine-arxiv-daily-digest` skill **v0.9.0**；5 轴 × 9 direction 的结构自
2026-12-14 起）：

| axis | direction | 覆盖范围 |
| --- | --- | --- |
| `aigc_3d` | `aigc_generation` / `aigc_editing` / `recon_3d` | AIGC 图像 / 视频 / 3D / 4D 生成与编辑；3D 重建（NeRF / 3DGS / 深度 / 占据）独立成 direction |
| `rl` | `rl_general` | 强化学习通用线（算法 / 对齐 / 奖励模型 / agent RL），**不再按底模模态分轴** |
| `llm_mllm` | `llm_mllm` | LLM 本体（架构 / 训练 / 推理效率 / 长上下文 / 评测）+ VLM 本体（多模态理解 / GUI / 文档）合并为单 direction |
| `world_embodied` | `world_model` / `embodied` | 世界模型（JEPA / 潜动力学 / 模型式 RL）+ 具身 AI / VLA / 机器人学习 |
| `duplex_speech` | `duplex_speech_core` / `speech_rl` | 全双工 / 实时 / 流式语音 LM、speech-to-speech、语音助手、TTS / 克隆 / 转换；语音与音频 LM 的 RL（GRPO / DPO / 语音奖励模型） |

**口径变更**：

- **2026-12-14 起（v0.9.0）**：4 轴 × 10 direction → **5 轴 × 9 direction**，日目标
  **60 篇 → 100 篇**，分类 8 个 → **10 个**（加入 `cs.SE` / `cs.HC`）。三处结构变化：
  1. **新增 `recon_3d`**：3D 重建从 `aigc_generation` 里独立成 direction；
  2. **强化学习独立成 `rl` 轴**（唯一 direction `rl_general`），原散在各轴的 RL 论文统一归此；
  3. 原 `llm_vlm` 轴的 `llm_core` / `vlm_core` / `llm_vlm_rl` 三格**合并为单 direction `llm_mllm`**。
  ⚠️ **放置规则第 1 条优先**：训练方法用了 RL / 偏好优化 → `rl_general`，
  **不管底模模态**（RL + 图像生成 → `rl_general` 而不是 `aigc_generation`）；
  唯一例外是**语音 / 音频模型上的 RL → `speech_rl`**。
- **2026-11-24 起（v0.8.1）**：只澄清 **direction 归类的 tie-break**，不动轴结构、
  配额与任何选稿结果。规则：**RL 归 `*_rl` direction，判据是「训练方法」而不是「论文标题更像什么」**——
  用 RL（GRPO / DPO / "full-duplex RL" / 奖励模型 / turn-taking 与 interruption 的 RL）
  训练全双工 / 流式 / 口语对话 LM 的论文一律归 `speech_rl`，
  **即使全双工模型本身是论文的主要贡献、RL 只是多阶段配方里的一个阶段**
  （Duopra，arXiv 2611.25773，三阶段为「protocol SFT、full-duplex RL、projector-only repair」→ `speech_rl`）。
  `duplex_speech_core` 收**不做 RL** 的全双工工作：架构、数据、评测、解码、benchmark。
  起因：2026-11-21 日报把 Duopra 记成了 `duplex_speech_core`，导致 `speech_rl` 那一格长期显示为空，
  而实际上「全双工 + RL」是一个真实存在的子方向（HiPLEX 2610.07727、SteerablePlex 2610.12201、
  Integrate the Reward 2610.35581、Duopra 2611.25773）。更正登记见 `index.md`。
- **2026-11-09 起（v0.8.0）**：7 条 track（v0.3.0）/ 4 条 track（v0.4.0）合并为
  **4 个 axis × 10 个 direction**；**新增 `llm_vlm` 轴**（LLM / VLM 及其 RL），
  原 `speech_rl` 降为 `duplex_speech` 轴内的一个 direction；分类从 7 个增至 8 个
  （加入 `cs.IR`）。2026-11-06 及更早的日报仍按旧口径，未改写。
- **2026-11-06 起（v0.4.0）**：7 条线合并为 4 条线——原 `rl_aigc` 并入 `aigc_visual`、
  原 `rl_core` 并入 `world_embodied`、`rl_llm` 与纯文本 LLM 的 RL 退出跟踪范围，
  语音合成并入 `duplex_speech`，纯音乐生成降级为 wild-card。

**方法学优先（v0.9.0）**：**训练方法用了 RL / 偏好优化就归 `rl_general`**，
不看底模模态；唯一例外是作用在**语音 / 音频模型**上的 RL → `speech_rl`。
`world_model` 与 `embodied` 的分界仍是「是否面向机器人 / 具身任务的执行闭环」；
`aigc_generation` 与 `recon_3d` 的分界是「是否产出 3D 表示（NeRF / 3DGS / 点云 / 深度场）」，
纯 3D 重建工作不再算作生成。

**两级弹性配额**：

- **axis 级**：`AXIS_BASE = {aigc_3d:30, rl:21, llm_mllm:22, world_embodied:18, duplex_speech:9}`
  （合 100），单个 axis 上限 `AXIS_CAP = 35`；富余名额按富余量依次重分配到候选最充裕的 axis。
- **direction 级**：`DIR_BASE = {aigc_generation:18, aigc_editing:5, recon_3d:7, rl_general:21,
  llm_mllm:22, world_model:7, embodied:11, duplex_speech_core:6, speech_rl:3}`；
  薄 direction **让出名额而不是被填充**（`speech_rl` 发不满是正常结果，不得凑数）。
- **wild-card**：每 direction 1–2 条，须在报告开头声明数量与原因，
  并逐条标注 `[wild-card=yes]`。
- ⚠️ **`relevance >= 9` 必进与基准配额冲突时，先在同 axis 内让位**（2026-11-17 实测）：
  `llm_vlm_rl` 出现 9 篇 relevance≥9（基准只有 5），必进规则让该 direction 超基准 4 个名额。
  这 4 个名额由**同 axis 内候选更充裕的 direction 让出**（`llm_core` 让 3、`vlm_core` 让 1），
  **不能转给别的 axis**——axis 仍在基准上时，转出去会同时违反
  `dir_over ≤ max(dir_under, axis_surplus)` 与 `AXIS_CAP`。
  判据：`select` 的校验是 `dir_over ≤ max(dir_under, axis_surplus)`，
  其中 `axis_surplus = axis_count − dir_base_sum`；因此「某 direction 超基准」时，
  同 axis 必须有等量的 under 才放得过。
  ⚠️ **v0.9.0 的方向内排序把 `relevance >= 9` 放在分数之前**
  （`-(relevance>=9), -final_score, published 倒序, id`），
  否则 rel8/quality10 会压过 rel9/quality0，违反「rel≥9 必进」。
- 评分 `final = 0.7 × relevance + 0.3 × quality`；`relevance >= 9` 必进。

```
daily_arxiv_digest/<YYYY_MM>/<YYYY-MM-DD>/
├── <date>_<axis>_report.md   # 每 axis 一份，含摘要、作者机构、关键图表，direction 为子节
├── <date>_<axis>_entry.md    # shields.io 条目目录（mine-create-paper-entry 格式）
└── res/                       # 论文原图，命名 <arxiv_id>_{framework,result}.png
index.md                       # 累计索引：每日一行摘要 + 各日详情章节
codex_temp/<date>/             # 每次运行的临时目录，报告写完后整体清理
```

**管线脚本**已固化在 `project_handbook/project_tools/digest/`：

- `scrape.py` — 探测最新公告批次（可回溯数日，处理周末/节假日空档）、
  逐（分类 × 日）抓取以避免 `max_results` 截断、按 axis 做关键词预筛。
  用法：`python scrape.py --out codex_temp/<date> --auto 6`（或 `--days 20261015,20261016`）
- `read.py` — 3 秒限速下载 PDF，抽取作者机构、贡献句与关键图（图注区域裁剪），
  产出 `phase2_cards/<id>.json`。用法：`python read.py --out codex_temp/<date>`
  （shortlist 由当次运行写入 `codex_temp/<date>/shortlist.json`）
- `pipeline.py` — axis/direction 维度的选稿与渲染器。子命令依次为
  `pool`（建候选池与 task 词表）→ `vocab` → `select`（两级配额校验）→
  `spec`（生成 `meta_spec.md` 与分工文件）→ `checkmeta` → `render` → `verify`；
  `index` 把 `codex_temp/<date>/index_section.md`（须含 `<!--SPLIT-->` 分隔符）
  插入 `index.md` 的目录表与详情章节。
  ⚠️ v0.9.0 起 `index` 支持可选的 `<!--TOC_INSERT-->` 标记：
  新口径开新目录表时把 TOC 行插到该标记之后；没有标记时回退到旧的「插到最新日期行之前」逻辑。
- `digest_common.py` — **skill v0.9.0 配额常量的权威副本（入库）**：
  `AXES` / `AXIS_BASE` / `DIR_BASE` / `AXIS_DIRS` / `DAILY_TOTAL=100` / `AXIS_CAP=35` /
  `CATS`（10 个分类）。`codex_temp/_tools/common.py` 只是 re-export 的薄壳，
  **口径改动只改这里**，不要改临时目录里的副本。
- `solver.py` — **两级弹性配额求解器（入库）**：先枚举每个 axis 可行的
  (direction 数量组合 → 最优配置)，再在日总量维度上做 **DP** 合并
  （5 轴下笛卡尔积 36⁵ ≈ 60M 组合不可行；目标函数跨轴可加，因此按日总量保留最优部分分配，
  求解约 0.2 秒）。方向内排序为 `-(relevance>=9), -final_score, published 倒序, id`，
  保证 skill 硬规则 1「relevance >= 9 必进」优先于纯分数排序。
  用法：`python -X utf8 solver.py <workdir>`，产出 `selection_input.json` 与
  `selection_solver.json`（后者是配额审计轨迹，临时目录清理后不再保留）。

⚠️ **入库的管线脚本与 `codex_temp/_tools/` 的关系**：`codex_temp/` 在 `.gitignore` 里，
其中的工作副本（打分、机构核对、摘要注入、index 填充等）不入库；
但**口径常量与配额求解必须留在 `project_handbook/project_tools/digest/`**，
否则换机器 / 新克隆仓库时 v0.9.0 的配额就丢了。
`codex_temp/_tools/common.py` 与 `codex_temp/_tools/solver.py` 已改为指向入库版本的薄壳，
改动时改入库版、并保持两处一致。

⚠️ **arXiv API 会按主机限流**（2026-11-16 实测）：`https://export.arxiv.org/api/query`
可持续返回 `429 Rate exceeded.`，而 `https://arxiv.org/api/query` 与
`http://export.arxiv.org/api/query` 正常返回且**字节一致**。
`scrape.py` 已内置三主机轮换 + 退避（三主机全 429 才长退避 15→120s，上限 20 次尝试），
`read.py` 的 PDF 下载也已加 429/503 退避重试（原来直接丢论文）。
**若某轮抓到 0 篇，先怀疑限流而不是当天无批次** —— 换主机重试即可。
REST API 全被限流时的备选通道是 OAI-PMH：
`http://export.arxiv.org/oai2?verb=ListRecords&set=cs&from=YYYY-MM-DD&until=YYYY-MM-DD&metadataPrefix=arXiv`。

每次运行的**相关性打分、排名与报告分析**是人工撰写的：选稿输入在
`codex_temp/<date>/selection_input.json`，分析元数据由 5 个 `meta_*.py` 模块产出，
机构核对结果写在 `codex_temp/<date>/orgs.json`（临时目录清理时一并删除，不入库）。

⚠️ arXiv 的公告存在**时区滞后与周末空档**：中文标准时间下午运行时，
最新可用批次通常是前一天的 UTC 日。若探测发现当日及近几日均为空，
**不生成日报**（避免与上一份重复），仅在 `index.md` 的「跳过记录」中登记原因。

⚠️ **批次窗口横跨两个 UTC 日，且截止时刻随美东夏令时变化**：arXiv 的投稿截止是
美东 14:00，公告在美东 20:00 发出。**美东 14:00 只在夏令时（EDT, UTC-4）等于
UTC 18:00；美东自 2026-11-01 起进入冬令时（EST, UTC-5），同一时刻变成 UTC 19:00。**
所以 arXiv「new submissions for D」这一份公告里，`published` 时间戳覆盖的是
**D-1 日的美东 14:00 起到 D 日的美东 14:00 止**——它横跨两个 UTC 自然日，
且不是一个固定的 UTC 瞬间。

- 窗口口径：**EDT 期 `[D-1 18:00Z, D 18:00Z)`，EST 期 `[D-1 19:00Z, D 19:00Z)`**。
  必须显式套用 `scrape.py` 的 `window_bounds(listing_day)`（内部按日期解析美东偏移，
  见 `deadline_utc()`），**不要硬编码 18:00**——2026-11-01 之前硬编码是对的，
  之后会每批漏掉最后一小时、并重复前一小时（该缺陷造成 2026-11-03 ~ 11-06
  四份日报共漏掉 129 篇，详见 `index.md` 跳过记录中的修正说明）。
- 只按 `published` 的自然日过滤，会漏掉每份公告的前半段（D-1 傍晚 6 小时）。
  在 2026-10-21 公告上实测这占 7 个分类的 **21%**（789 篇里的 166 篇），
  且该段论文不属于任何一天的窗口，等于永久丢失。
- ⚠️ **公告可见 ≠ API 索引已回填**：合并批次 / 大批次公告后，arXiv API 的
  `submittedDate` 检索索引可能要用**将近一天**才补齐。2026-11-13 10:00 CST 查
  listing day 2026-11-11 只得到 77 篇，24 小时后同一个窗口变成 393 篇，
  listing day 2026-11-12 从 0 篇变成 421 篇（合计 814 篇才是完整批次）。
  **因此每轮除 `--auto 6` 外，还要显式回探前一个 listing 日窗口**，
  确认规模是否还在增长；已发过的论文要从后续批次里排除，避免重复。
  跨窗口合并批次用 `--days <较早那天>,<较晚那天>` 一次抓全。
- 📅 **官方公告日程**（<https://arxiv.org/help/availability.html>，判定「何时该有下一批」
  的唯一权威依据）：arXiv 「typically posted publicly Sunday through Thursday,
  with no announcements Friday or Saturday」。

  | 投稿收到区间（美东 ET） | 公告时刻（美东 ET） |
  | --- | --- |
  | Monday 14:00 – Tuesday 14:00 | Tuesday 20:00 |
  | Tuesday 14:00 – Wednesday 14:00 | Wednesday 20:00 |
  | Wednesday 14:00 – Thursday 14:00 | Thursday 20:00 |
  | **Thursday 14:00 – Friday 14:00** | **Sunday 20:00** |
  | **Friday 14:00 – Monday 14:00** | **Monday 20:00** |

  注意「周五 14:00 ET 截止的队列要到**周日 20:00 ET** 才公告」，而「周六/周日/周一截止的
  队列要到**周一 20:00 ET** 才一起公告」。所以 cron 在**周日 10:00 CST** 运行时，
  通常只能看到 listing day 到周四为止；且**紧贴公告时刻的那一轮（公告后 1 小时）
  只会看到约 20% 的规模**，是索引回填而非批次残缺——此时不要当完整批次发布。
  联邦假日会让相邻两天的队列合并成一个批次（2026 年：10-12、**11-11**、11-26、12-25、
  12-31，另有 2027-12-31 等），需回查 <https://arxiv.org/localtime> 与
  <https://status.arxiv.org>。

命名口径：

- **日报目录名 = 运行当天**（= 公告日 = listing 日 + 1）
- **报告内标注的 listing 日** = arXiv「new submissions for D」的 D
- 2026-10-22 起启用该口径；此前各日日报只覆盖了 [D 00:00, D 17:59:59]，
  属欠覆盖，详见 `index.md` 的「批次窗口口径」说明块。

## 使用约定

<!-- TODO: 列几条本项目特有的约定，例如：构建命令、测试入口、提交前自检、依赖管理等。操作约束与危险命令禁令请写到 `project_handbook/project_rules/RULES.md`。 -->