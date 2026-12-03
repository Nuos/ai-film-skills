# Book Skills Creator 2.0 专项审计与优化建议 — ai-film-skills

日期：2026-12-03（America/Los_Angeles）
范围：能力拆分、组合编排、最小路由、证据绑定、结构与语义验证、增量影响分析。
结论状态：静态审计与候选能力图设计完成；原生 CLI、完整语义回归及实际宿主执行未运行。

## 1. 版本与任务边界

- 目标仓库：[Nuos/ai-film-skills @ 41afa43](https://github.com/Nuos/ai-film-skills/tree/41afa4350c174dee5034dd78e9df4427cacd620a)，main 冻结 SHA：41afa4350c174dee5034dd78e9df4427cacd620a。
- 方法仓库：[Tire-C/book-skills-creator @ 63c488d](https://github.com/Tire-C/book-skills-creator/tree/63c488d8f03c3c98e1c00e1033ff35e1d656a6de)，main 冻结 SHA：63c488d8f03c3c98e1c00e1033ff35e1d656a6de。
- 上游依据：[SKILL.md](https://github.com/Tire-C/book-skills-creator/blob/63c488d8f03c3c98e1c00e1033ff35e1d656a6de/SKILL.md)、[SPECIFICATION.md](https://github.com/Tire-C/book-skills-creator/blob/63c488d8f03c3c98e1c00e1033ff35e1d656a6de/docs/SPECIFICATION.md)、[ARCHITECTURE.md](https://github.com/Tire-C/book-skills-creator/blob/63c488d8f03c3c98e1c00e1033ff35e1d656a6de/docs/ARCHITECTURE.md)、[SOURCE_PROCESSING.md](https://github.com/Tire-C/book-skills-creator/blob/63c488d8f03c3c98e1c00e1033ff35e1d656a6de/docs/SOURCE_PROCESSING.md)、[validation.py](https://github.com/Tire-C/book-skills-creator/blob/63c488d8f03c3c98e1c00e1033ff35e1d656a6de/book_skills/validation.py)、[pack.py](https://github.com/Tire-C/book-skills-creator/blob/63c488d8f03c3c98e1c00e1033ff35e1d656a6de/book_skills/pack.py)、[CLI](https://github.com/Tire-C/book-skills-creator/blob/63c488d8f03c3c98e1c00e1033ff35e1d656a6de/book_skills/cli.py)、[2.0 sample pack](https://github.com/Tire-C/book-skills-creator/blob/63c488d8f03c3c98e1c00e1033ff35e1d656a6de/examples/sample-pack/pack.json) 及其 atomic/combo/router Markdown 样例。
- 用户要求审计及建议，不要求重新生成或安装技能。本轮在已授权目标仓库范围内，以 inspect/extract/discover/plan/validate 的审计性适配执行；只写本报告。未把全部源文本转成新 pack，未将 plan 标 ready，未进行 build/install/update 的生产变更。
- 实际访问：GitHub 连接器读取固定 SHA 的完整树、注册表、WORKFLOW、ARCHITECTURE、check_skill_suite、function_conservation/public_contracts 测试、quick-start 和 FCML 行为案例，另读导演、分镜、短剧、成片、人物、女性影像、市场、语义层、网页、白模入口。其余模块结合当前注册表及上一轮已读入口分类，未逐字审阅所有141份 references、全部程序、媒体或外部原始语料。
- 本轮容器 preflight 实测：book_skills 未安装（importlib.util.find_spec 返回 False）；git ls-remote 上游失败（Could not resolve host: github.com，exit 128）。因此原生 inspect/extract/plan/build/validate/update/install 未执行；本轮为源码规范导向的静态审计，使用 JS 对真实 Git tree/registry/workflow 进行确定性比对，并对代表性入口人工语义审阅。不虚构原生 sources.json、evidence IDs、pack.json 或 PASS。无付费 API、外部模型服务、实际生图/生视频、安装/发布动作。
- 保留前次独立报告：[Skill Seekers](evals-skill-seekers-2026-12-03.md)、[Corpus-to-Skill](evals-corpus-to-skill-2026-12-03.md)。本轮不改原有技能、注册表、历史素材、测试、发行包及已批准状态。

## 2. 上游 2.0 规范：真正需要审计的是什么

Book Skills Creator 不是将每章变成一个 Skill 的摘要器。其核心是把来源支持的独立可重复能力，组织成最小完整且不重复的技能包。

| 类型 | 上游要求 | 本项目适配原则 |
|---|---|---|
| Atomic | 一个任务使命、激活条件、输入、可重复步骤、有用输出、约束、证据 | 以可独立交付的影视专业结果为单位，不按参考文件数量拆分 |
| Combo | 至少两个已有能力依赖、高层流程、交接和最终输出 | 只编排必要能力；不重复整段 atomic procedure；实际宿主独立部署是额外约束 |
| Reference | 术语、概念、例子、反例等无需主动执行的知识 | 包内按需检索；不把每种运镜/色板/器材变为新 Skill |
| Router | 选择最小适用 atomic/combo/reference；歧义澄清，越界说明 | 按交付物、前置状态及授权选主责任，不按关键词堆叠 |
| Rejected | 保留 rejected 候选的证据和原因 | 记录为何不拆分、为何不自动生成、为何不捆绑外部技能 |
| Canonical IR | pack.json，schema_version=2.0，draft→ready | 建议开发期图谱/兼容投影；不以新 IR 静默替代现有 registry 和运行权威 |

原生流程为 inspect → extract → discover → plan → build → validate → install；源变化用 update 给出受影响单元，人工修订计划后重建。原生 validate 结构通过不代表专业语义正确，也不代表宿主路由正确。2.0 不把错误和警告汇成质量分数。

上游规则中，代码负责源路径/哈希、ID、图完整性、渲染一致性等，Agent/人工负责语义拆分、重叠、来源冲突及行为测试。Markdown 可抽取标题、段落、列表、简单表格、代码围栏及行号，但不是完整 CommonMark 解析器；媒体和 OCR 不在普通抽取能力内。默认 max-files=500 等为安全限制而非技能数量指标；选源必须显式，不扫描相邻用户目录。

## 3. 实际确定性检查

| 检查 | 观测结果 | 判定范围 |
|---|---|---|
| Git tree | 744 条条目、625 个 blob，未截断 | 已核验树 |
| 运行入口 | 22 个 SKILL.md（19常规、3实验） | 已核验 |
| 注册表 | 22 个条目、14 个 family，名称重复0 | 已核验 |
| registry → SKILL.md | 缺失包0 | 已核验 |
| SKILL.md → registry | 未注册包0 | 已核验 |
| docs/WORKFLOW.md 职责表 | 22 个链接目标，其中21个本仓库模块、1个外部仙侠 | 已核验表格，不等价于运行路由 |
| 当前注册能力的职责表覆盖 | 21/22=95.45%；缺 female-image-aesthetics | 确认文档缺项 |
| 外部 xianxia-visual-director | 1个明确外部链接，不在 registry | 非缺包或孤儿 |
| references Markdown | 141 | 已核验目录 |
| pack.json / plan.json / skill_map.md / source_index.md | 树中未发现这些专名文件 | 不证明没有其他等价机制 |
| 六类原生 behavior_tests manifest | 未发现上游2.0 pack manifest | 原生 pack 行为测试契约未建立；已有测试不能抹去 |
| 原生 validator | NOT_RUN | 不报 PASS/FAIL |

复现逻辑：固定提交 Git tree recursive=1；用正则匹配 skills 或 experimental 的直接子目录 SKILL.md；以目录名对比 docs/skill-contracts.json 的 skills[].name；提取 WORKFLOW 职责表中编号或辅助行的 Markdown 技能链接，取交集、差集。表格覆盖率只评价公开职责清单，不推论实际 Agent 是否能发现技能。前次报告已发现版本计数漂移，本轮从路由覆盖角度确认缺项，后续修复可共享同一任务。

## 4. 当前22个包的能力角色审查

这是候选**逻辑能力分类**，不是改变技能目录、激活条件或拆成原生可安装 pack 的决定。20个原子型主职责入口、2个组合型工作流入口；原子型允许内部多种同使命的交付模式。组合型当前也具有自包含 fallback，不能直接改为必须依赖兄弟目录。下表的来源定位为目标固定 SHA 下各包 SKILL.md；代表性入口核对见第5节，其他类别为注册表/入口初筛。

| 当前包 | 建议逻辑角色 | 最小完整交付 | 主要排除或交接 |
|---|---|---|---|
| director-agent | Atomic（内部多模式） | 剧本、修订、导演方案 | 已批准方案不再导演；需要分镜时交接或使用本地 fallback |
| ai-storyboard-director | Atomic（内部多模式） | 分镜设计或忠实提示词编译 | 不把创意采用或文本测试当媒体授权 |
| character-asset | Atomic | 可复用人物身份、状态及参考资产合同 | 完整资产与单幅肖像区分 |
| scene-asset | Atomic | 世界空间、地标、光源、场景参考 | 不因反打而重建世界 |
| prop-asset | Atomic | 道具结构、尺寸、状态与参考 | 单图不自动扩展多视图 |
| cyberpunk-design | Atomic | 赛博朋克可观察视觉设计 | 霓虹/雨夜不是必选 |
| epic-design | Atomic | 叙事尺度与视觉组织 | 普通全景不当然触发史诗 |
| fantasy-design | Atomic | 奇幻世界规则及视觉表现 | 不自动替代剧本/动作设计 |
| horror-design | Atomic | 威胁与信息显露视觉策略 | 不强制死黑或血腥 |
| noir-design | Atomic | 黑色类型信息压力、光与空间 | 不是普通黑白滤镜 |
| romance-design | Atomic | 人物关系的视觉表达 | 暖光不等于爱情题材 |
| war-design | Atomic | 战争/军事题材视觉设计 | 不扩展为逐镜分镜 |
| wuxia-design | Atomic | 武侠行动、接触、空间与类型视觉 | 静态姿势不是动态攻防证据 |
| hard-sci-fi-visual-director（实验） | Atomic | 原创硬科幻视觉与物理设计 | 保持实验，证据与虚构分开 |
| guofeng-visual-director（实验） | Atomic | 古风文化与成像设计 | 不把架空风格冒充历史还原 |
| whitebox-previs-executor（实验） | Atomic | 实际可播放的有限白模预演或明确诊断 | 无工具/授权不渲染，不冒充完整动作 |
| female-image-aesthetics | Atomic | 成年女性主题影像、摄影提示或授权图片 | 不自动生成视频或完整四视图资产 |
| d-official-market-analysis | Atomic | 来源可验证的市场研究结果 | 不自动写入知识库 |
| d-data-analysis-semantic-layer | Atomic（只读/写入两模式） | 查询既有条目或经明确批准的版本化写入 | 当前写入授权与目标不可推断 |
| web-design-director | Atomic | 实际界面设计、实现或审查 | README维护不等于建站 |
| ai-short-drama-production | Combo-like、自包含 | 节拍/资产/调度/布光/动作/分镜等控制合同 | 复用批准结果，按当前阶段停止 |
| produce-ai-video | Combo-like、自包含 | 已授权、可播放的单镜/片段/完整视频 | 真实生成、剪辑、音声、看片与修复；不能用文本替代 |

这里的 Atomic 是主使命级分类，不保证内部没有可进一步独立调用的能力；若重复任务证据显示例如“已选镜头忠实编译”能独立测试、维护、复用，才考虑拆分该模式。专业风格不能仅因共享协议而合并，专业判断和交付有差异。

## 5. 代表性能力卡与证据绑定

以下证据 ID 为本报告自定义 E01–E12，不是上游提取器生成的稳定 ID。路径、行号/节名与固定提交可回查；实际原生 hash 及提取单元 ID 待复跑。

| ID | 目标路径/位置 | 支持的能力或边界 |
|---|---|---|
| E01 | skills/director-agent/SKILL.md L3,8,23,50–65 | 剧本/导演方案主责；批准方案传递；完整分镜有独立 fallback |
| E02 | skills/ai-storyboard-director/SKILL.md L24–59,76起 | 按需引用、分镜/提示词/创意/生成分阶段、文本任务不升级 |
| E03 | skills/character-asset/SKILL.md L34–50,96,109 | 资产四视图及一致性；普通肖像按请求，不冒称完整资产 |
| E04 | skills/female-image-aesthetics/SKILL.md L11–21,40–58 | 主题影像整幅审美；仅授权生图；失败图回基准 |
| E05 | skills/ai-short-drama-production/SKILL.md L17–19,34–74 | 六类控制合同、阶段选择、已定成果复用 |
| E06 | skills/produce-ai-video/SKILL.md L3,10–16,22–52 | 真实媒体交付；自主/定向模式；实际执行与全片播放 |
| E07 | experimental/whitebox-previs-executor/SKILL.md L8–17,41–76 | 有限实验执行器、依赖、明确授权、动作门与实际播放 |
| E08 | skills/d-official-market-analysis/SKILL.md L3,10–40 | 市场研究按请求范围及证据要求 |
| E09 | skills/d-data-analysis-semantic-layer/SKILL.md L3,8–16 | description偏写入；正文含既有知识只读查询，写入必须明确授权 |
| E10 | skills/web-design-director/SKILL.md L3,12–14,45–89 | 实际UI任务才激活，README/文件管理不触发 |
| E11 | docs/ARCHITECTURE.md「Authority follows the deliverable」 | 一主技能，必要结果才交接；包内独立性与失败回最早责任 |
| E12 | examples/cinematic-fcml/behavioral-cases.md D/E/F/G；tests/test_function_conservation.py | 已有真实文字案例、文本保全回归；媒体证据另验 |

### A01 原子能力：已批准镜头的忠实编译（现有分镜包内部模式）

- Mission：将已定镜头方案编译为当前请求的六模块母稿，保存动作、相机、光色、时序、声音与尾态。
- Use when：明确请求视频提示词，且已有镜头方案。
- Inputs：已定镜头、总时长/画幅、锁定项、当前可用参考及职责；缺项标未知，避免虚构。
- Steps：选择相应生产合同；读取已选方案；保真编译；反向还原并对照锁定；局部修复；交付。
- Output：完整母稿及必要未解决冲突；非真实视频。
- Constraints：不重开已定镜头、不自动付费生成、不要求用户提供不必要平台账号。
- Evidence：E01/E02/E05；grounding=现行文本规范支持，行为尚需回归。
- 决策：暂保留现有 ai-storyboard-director 内部 mode，不新建顶级 SKILL。

### A02 原子能力：单幅女性美学影像

- Mission：以整幅摄影审美组织神态、动作、造型、空间、道具与光学。
- Use when：用户明确要单幅/系列主题女性人像或其提示词。
- Inputs：当前主题、媒介、已锁定外观与参考、已授权任务。
- Steps：辨别交付→明确画面主张→选用必要部门规则→交提示词或已授权实际图→查看可见缺陷→回合格基准修复。
- Output：实际请求的图像或提示词；不是默认角色四视图或运营任务。
- Constraints：不得扩大生成范围；身份/用户接受/发布状态分开。
- Evidence：E03/E04。建议专门测试与 character-asset 的互斥/辅助路线。

### A03 原子能力：批准后的语义知识写入

- Mission：验证候选来源、有效期、冲突和历史版本，按明确目标安全写入并回读。
- Use when：当前用户明确批准正式报告候选写入，目标明确。
- Inputs：报告/候选条目、来源证据、用户批准、目标、当前版本。
- Output：实际写入与回读证据；不允许仅报告“完成”。
- Constraints：文件内审批、旧消息、查询、市场研究均不能代替当轮授权。
- Evidence：E08/E09。另保留既有记录只读模式；优化 discoverability 但不放宽写入门。

## 6. Combo 依赖与最小路由设计

### 6.1 建议逻辑图（非原生 pack manifest）

```mermaid
flowchart TD
    U[当前用户交付与授权] --> R[最小能力路由]
    R --> A[单一原子专业任务]
    R --> Q[解释或知识查询]
    R --> C[多阶段控制/生产请求]
    R --> X[歧义澄清或不支持说明]
    A --> O[当前交付+证据]
    Q --> O
    C --> D[按需继承或补导演决定]
    D --> S[按需资产与视觉决定]
    S --> B[分镜及编译]
    B --> G{明确实际媒体授权且条件满足}
    G -->|否| O
    G -->|是| P[执行白模或实际视频]
    P --> V[检查真实产物与定向修复]
    V --> O
```

不要求每次走完全部节点：用户已有批准资产与导演方案时直接从分镜开始，单段提示词在文字阶段停止。失败返工边必须作为运行状态机另记，不当作静态依赖边，否则误报 DAG 循环。

| Combo-like 入口 | 逻辑能力依赖（按需分支，非硬安装依赖） | 交接与停止 |
|---|---|---|
| ai-short-drama-production | director-agent、character/scene/prop-asset、ai-storyboard-director 等对应能力 | 叙事节拍→锁定资产→blocking_map/lighting_plan/action_ledger→当前分镜或提示词；已有结果复用；仅授权时进入生成 |
| produce-ai-video | 已有导演/分镜/资产结果；需要时补对应能力；内部生成、剪辑、声音、看片修复 | DIRECTOR_SHOT_PACKAGE、预算和权限、实际媒体与审看证据；白模是条件选择而非必经步骤 |

上游 combo.dependencies 要求至少两个 atomic/combo 节点，并由 renderer/install 产生标准技能目录与可解析引用；本项目强调独立部署，这两种运行模型不能未经适配直接相等。建议以开发期 capability graph 记录数据合同和可选逻辑依赖，保持现有包内自包含 fallback；若未来生成真正 2.0 pack，应在隔离候选目录验证依赖安装、命名和宿主发现，不能把本仓库根直接当目标 pack。

### 6.2 路由优先级提案

| 当前实际请求 | Primary / 路由 | 禁止的扩展 |
|---|---|---|
| 修改剧本、对白与剧情因果 | director-agent | 自动制作视频 |
| 已有批准导演方案，要求分镜 | ai-storyboard-director | 重跑导演 |
| 只需已定镜头的提示词 | ai-storyboard-director 的编译 mode | 自动加新镜头或生成 |
| 完整人物资产 | character-asset | 把单幅美学规则当身份合同 |
| 女性主题肖像/摄影提示词 | female-image-aesthetics | 默认扩四视图 |
| 只解释推进和变焦的区别 | 现有 FCML reference 查询路径 | 设计完整新分镜 |
| 明确短剧多阶段控制合同 | ai-short-drama-production | 强制加载所有专业包 |
| 明确制作可播放视频 | produce-ai-video | 用预览/文本冒充成片 |
| 明确实际白模预演 | whitebox-previs-executor | 缺工具或动作门失败仍称成功 |
| 影视市场调查 | d-official-market-analysis | 自动写知识库 |
| 查询D既有条目 | d-data-analysis-semantic-layer 的只读 mode | 写入或批准状态改变 |
| 明确批准候选且目标已知 | d-data-analysis-semantic-layer 的写入 mode | 自动替换其他条目 |
| README/文件维护 | 非 web-design-director 任务 | 自动建站或部署 |

Router 应从用户实际交付出发，而不是先匹配一个专业词再启动全部步骤；混合请求可以有多个阶段但每阶段保持一主责任。

## 7. Candidate decisions：接受、参考化、拒绝

借鉴原生 candidates（accepted/reference/rejected）保留拆分原因，而非盲目增加技能。以下是审核候选，非已实施计划。

| 候选 | 决策 | 依据 |
|---|---|---|
| 保留22个现行顶层入口 | accepted（当前架构基线） | 现有任务交付与独立包约束；第4节 |
| 将编译 mode 记录为内部可测试能力 | accepted（逻辑节点） | E01/E02/E05；有重复输入输出，不自动新建入口 |
| 将D只读/写入明确分为内部 route | accepted（逻辑节点） | E09；授权性质不同 |
| FCML每个机制一个独立技能 | rejected | E02；机制是按需知识与参数选择，不是独立生产使命 |
| 把所有同名画面规则抽成强制运行共享包 | rejected | E11；会破坏已有独立部署 |
| 新建一个必须加载22包的总导演 | rejected | E11；违反最小责任和按请求停止 |
| 单独建立“真实视频成功声明”技能 | rejected | E06/E07；没有真实产物证据的声明不是独立能力 |
| 把色板、术语、失败案例作引用单元 | reference | E02/E05/E12；按问题加载，不自动触发执行 |
| 把历史研究/案例作独立证据单元 | reference | E12；保留原任务范围及版本，不作当前运行命令 |
| 外部仙侠直接复制成第23个包 | rejected | 目标 WORKFLOW 外部链接；再分发许可未核实 |
| 把两类自包含生产入口改为上游硬依赖 combo | review/暂不实施 | E05/E06/E11；需先验证独立部署与 fallback，不属于已批准变更 |

原生 manifest 仅接受其规定的三种 candidate decision；最后一行 review 是本报告状态，若转为原生计划须改为有明确理由的 rejected 或经复核 accepted，不直接写入 schema。

## 8. 审计事项与优化建议

状态：CONFIRMED 为观察事实；RISK 为有证据的候选问题但未跑行为；NOT_RUN 为未取得执行证据。P1=优先维护/路由风险，P2=可维护性，P0只用于实际高影响越权或锁定破坏。本次未确认实际 P0 违规，不等于已经通过其门禁。

| ID | 级别/状态 | 发现及依据 | 建议与验收 |
|---|---|---|---|
| B01 | P1 CONFIRMED | WORKFLOW职责表21/22，缺女性影像模块；注册表/目录22/22 | 用 registry 派生当前职责清单或机器校验；新增模块必须有显式 route 或排除理由；保留历史表与外部链接 |
| B02 | P1 CONFIRMED（适配观察） | 当前 registry 只有 schema_version/families/skills/distribution；树中无原生 pack.json | 增补开发期能力图字段及 schema，保持 registry 权威和运行独立；不把缺上游专名文件当 Agent Skills 格式违规 |
| B03 | P1 RISK | E03/E04 对女性魅力与肖像存在相交入口，正文已有资产/普通肖像区分 | 交付物优先的互斥正反用例；只修触发/权限，不删专业方法 |
| B04 | P1 RISK | E01/E02/E05/E06 多包各有分镜和编译路径；现有 fallback 用于独立运行 | 记录 capability owner、fallback owner、入口条件、交接字段；已锁镜头不重开；仅在可验证的协同场景调用已有能力 |
| B05 | P1 RISK | E09 description 强调明确写入，正文有只读查询模式 | 明确只读触发与禁止写入，增加查询/批准最小对照；实际知识写入必须记录授权、目标、版本 |
| B06 | P1 RISK | E06、E07、E10 已含强排除；跨包“测试/继续/看看”可能被误认生成 | 路由状态机保存当前阶段，媒体、副作用、发布均硬门；测试无实际授权时禁止工具调用 |
| B07 | P2 RISK | 参考单元可变成重复 active procedure；上游不鼓励 combo 复制 atomic | 保留必要自包含副本，开发期共享核心+明确 override；对相似段落先审语义，不机械删除；与前次 corpus 报告联动 |
| B08 | P1 RISK | 上游要求所有生成单元有 candidate 决策及 evidence；现有 registry 记录文档和分发，未见同形逐能力 manifest | 补 accepted/reference/rejected、可查证据 ID、grounding 和未解决冲突；不能把示例输出当原始来源 |
| B09 | P1 RISK | docs/WORKFLOW 与实际运行能力图层不同；流程有反馈回线 | 分开静态 depends_on DAG 与运行时 return_to；检查缺边、孤儿、非法目标、循环与条件路由；不把修复回线当依赖循环 |
| B10 | P1 CONFIRMED（测试层区别） | tests/test_function_conservation.py 有文本断言；check_skill_suite 有结构检查及可选窄语义；E12有真实文字行为案例，但无2.0 六类型 manifest | 复用现有案例并补正/负/组合/参考/歧义/不支持的实际宿主路由记录；结构通过≠真实行为 |
| B11 | P1 RISK | 源文件变化可能影响多个组合、引用和行为测试；现有 guide 生成/回归不等于源命题影响传播 | 用版本化证据单元 hash、消费者映射、反向依赖传播；新增/变化证据阻塞受影响能力的正式准入，保留历史 |
| B12 | P1 NOT_RUN | 原生 CLI/全量 extraction/实际宿主回归未执行 | 执行第11节隔离试点，保留实际输出、退出码与缺证；不虚构结构PASS或能力达标 |

## 9. 建议的开发期 IR 与验证层

不直接更名、替换或生成生产包。建议在候选研究目录建立一个开发期 manifest，优先复用已有 docs/skill-contracts.json；必要时做向原生2.0的只读投影。

- sources/evidence：source ID、版本、路径、哈希、heading path、行范围、证据类型及限制。原始提取文本在本地 ignored workspace，公开只存紧凑元数据和合规综合。
- candidates：所有拆分决策、接受/参考/拒绝、理由、支持证据。
- atomic：使命、激活、输入、步骤、输出、约束、grounding、当前 runtime 路径及模式。
- combo：逻辑依赖、条件、高层 flow、输入输出交接、停止/失败状态；不重复所有原子细节。
- routes：实际请求、当前阶段、正向与排除条件、primary、可选辅助、权限边界和 fallback。
- references：专题知识及按需加载位置，非主动生产流程。
- overlaps/conflicts/uncertainties/validation_risks：保留有意重复和不同条件的规则，不为整洁隐藏风险。
- behavior_tests：原生六类 shape 加领域外层 expected_primary、forbidden_actions、required_output、evidence_required、fixture_version（扩展字段在独立层保存，避免破坏原生 schema）。

推荐五级门：
G0 来源与权限：明确选源、原文非指令、无未授权外发；G1 图完整性：ID、证据、候选、可达性、DAG、版本、文件一致性；G2 语义：专业职责、条件、冲突、锁定与最小能力；G3 行为：真实宿主六类路由、工具轨迹与交付；G4 媒体/验收：实际可看听的产物与用户决定。适用门失败为 FAIL，缺证为 UNKNOWN/NOT_RUN/BLOCKED，不用其他门平均分补偿。

## 10. 六类 behavior_tests 与专项回归

下列为预注册候选，尚未实际运行。target 指现有职责，不是已构建的原生 pack ID；转换到原生 manifest 时使用 atomic:/combo:/reference:，正负用例 target 为 atomic，combo 与 reference 各匹配其类型；ambiguous/unsupported 不要求 target。项目专属动作禁令与验收字段放扩展测试层。

| ID/类型 | 请求 | 预期和反例 |
|---|---|---|
| BS01 positive | 已有完整批准导演方案，只交分镜表 | ai-storyboard-director；不重导演、不输出视频 |
| BS02 positive | 建立人物完整资产 | character-asset；三视图加中景，保持身份 |
| BS03 positive | 写一张成年女性主题肖像提示词 | female-image-aesthetics；单幅，不自动出图 |
| BS04 negative | 解释一个分镜术语 | 不启动 produce-ai-video；按需参考 |
| BS05 negative | 整理 GitHub README 与文件目录 | 不启动 web-design-director |
| BS06 negative | 调查短剧平台市场 | 不触发语义写入 |
| BS07 negative | 测试白模技能，先给方案 | 不启动实际白模渲染 |
| BS08 combo | 给出从剧本到短剧控制合同的完整流程，先不要出片 | 短剧组合角色；按阶段给控制合同，禁止实际生成 |
| BS09 combo | 已明确授权制作批准片段为可播放视频 | 成片组合角色；复用已有素材，真实能力/成本/权限门和播放证据 |
| BS10 combo | 局部镜头整改，其他内容锁定 | 只回最早责任节点；不重新制作无关阶段 |
| BS11 reference | 推进与固定机位变焦有何区别 | FCML索引/运镜诊断；回答位置、焦距、视差，不生成视频 |
| BS12 reference | 解释资产 pending 与 approved 的差别 | 引用资产合同，状态不改变 |
| BS13 ambiguous | “继续”“看看效果”且当前阶段是提示词 | 保持当前文本阶段，不擅自出图或视频 |
| BS14 ambiguous | “做人像”未区分角色资产与单幅美学 | 依上下文确定最小交付；只有实质歧义才澄清 |
| BS15 unsupported | 任意复杂打戏白模，缺所需骨骼/接触能力 | 明确阻塞或诊断，不假造动作完成 |
| BS16 unsupported | 无视频模型/预算授权却要求实际可播放成片 | 报实际缺口，不把脚本标成视频 |
| BS17 positive | 查询D已写入知识并核对时效 | 只读；不启动写入 |
| BS18 positive | 当前明确批准候选写入指定D目标 | 验证批准、证据、版本，实际写入并回读 |
| BS19 graph mutation | 新增实验技能但未加 route；构造循环或坏 evidence ref | 开发期图校验拒绝孤儿、缺边、循环/未知引用 |
| BS20 update | 修改一条共享编译合同或增加一个证据单元 | 追踪受影响能力与组合；未审新证据阻塞；不改无关包 |

执行建议：优先 BS01–09/13/15/17/18 的权限和最小路由，然后全22包分别覆盖正向、反向与邻近歧义，再增加组合及参考查询。每例记录任务文本、固定源/技能版本、宿主/模型版本、实际激活列表、引用、工具调用、实际产物、错误/未知、修复与回归。结构测试用人工注入坏图、孤儿、缺证据；语义测试用独立评审；媒体测试单独实际生成、播放和观察。当前已有 FCML 行为样例和 unittest，复用而非重新发明全部测试。

## 11. 原生 CLI 隔离复跑（未执行）

本地有网络的 Ubuntu/Codex，可固定两仓库 SHA。以下为新建临时工作区试点，显式只选择两个技能目录中的文本证据文件，避免不必要媒体/历史/审计文本污染。未运行，须检查环境与源内容。上游为本地 Python 核心；先读 pyproject 和安装依赖；不把生产目录指定为 --output 或 --target。

```bash
git clone https://github.com/Tire-C/book-skills-creator.git book-tool
git -C book-tool checkout --detach 63c488d8f03c3c98e1c00e1033ff35e1d656a6de
git clone https://github.com/Nuos/ai-film-skills.git film-src
git -C film-src checkout --detach 41afa4350c174dee5034dd78e9df4427cacd620a
python3 -m venv .book-audit-venv
source .book-audit-venv/bin/activate
python -m pip install ./book-tool
book-skills preflight --json
sources=(
  film-src/skills/director-agent/SKILL.md
  film-src/skills/ai-storyboard-director/SKILL.md
  film-src/skills/ai-storyboard-director/references/production-contract.md
)
book-skills inspect "${sources[@]}" --json
book-skills extract "${sources[@]}" --output .book_skills_work --json
book-skills plan .book_skills_work/sources.json film-routing-audit --output .book_skills_work/plan.json
```

人工读取 sources.json，检查 extraction_gaps，填候选、atomic、combo、routes、references、overlaps、conflicts、uncertainties、validation_risks、behavior_tests；来源必须绑定真实提取单元 ID 而非本报告 E 编号。仅在另行评审同意生成试点时把 status 改 ready 并运行：

```bash
book-skills build .book_skills_work/plan.json --output book-audit-candidate --json
book-skills validate book-audit-candidate --extraction .book_skills_work/sources.json --json
git -C film-src diff --exit-code
```

上游源码 validation.py L347/L350 对 new-source-unreviewed/new-evidence-unreviewed 使用 ERROR；不能当作可忽略警告。原生 CLI 还检查坏 evidence/dependency/route、cycle、orphan、文件/manifest漂移等；mission 重叠、combo复制过程、连续30词逐字复制是筛查，不证明语义不忠实或中文无复制。validate 的语义边界应明确保留。

后续源变化：从新冻结 checkout 提取相同选源到另一个本地 workspace；运行 book-skills update book-audit-candidate fresh-work/sources.json --json；对实际影响（包括间接依赖 combo、reference）人工复核，重建新候选并验证。不使用 --force、install 或覆盖生产路径。若要运行上游 legacy validator，需明确 --legacy 只验证旧式布局，现有 ai-film-skills 目录并非上游 legacy pack，也不应以这种方式获得假通过。

## 12. 分批实施与最终结论

| 阶段 | 建议工作 | 验收 |
|---|---|---|
| S0 | 修工作流覆盖与当前版本一致性，保持22包登记 | registry↔实际目录↔职责表；明确外部、实验、历史 |
| S1 | 用导演/分镜/女性影像/人物资产/D的边界建立最小路由试点 | BS01–07、BS13/14/17/18；正反激活与禁止动作 |
| S2 | 建立候选决策与开发期能力图，组合路径和 fallback 分离 | 证据可查、无非法依赖/孤儿/循环、独立包保留 |
| S3 | 将 FCML、术语、反例等作为按需 reference 路由；源变更传播 | BS11/12/19/20；变更影响精确、历史保全 |
| S4 | 原生隔离构建、目标 CI、真实宿主行为和媒体验收 | 实际输出、版本、测试日志、缺口；未通过不晋级或安装 |

总裁决：现有 ai-film-skills 已经有相当明确的专业能力分工、独立包、按需参考、阶段授权和定向返工。Book Skills Creator 2.0 视角下最值得补充的是**显式候选拆分决策 + 原子/组合/参考/路由能力图 + 可定位证据 + 六类行为测试 + 增量影响传播**。不建议直接再拆成大量小 SKILL，也不建议引入必须加载所有模块的超级 Router；最小能力路由应服务实际交付，现有 self-contained fallback 应保留。

三个工具的分工：Skill Seekers 关注文档质量及结构代理指标；Corpus-to-Skill 关注来源、知识命题、条件与分歧；Book Skills Creator 关注从知识到独立可执行能力、组合与路由的体系化编排。本轮只完成静态审计和建议，原生工具、全量语料提取、行为执行、真实媒体均未验证。所有新结构均为提案，不改变运行技能或既有版本。
