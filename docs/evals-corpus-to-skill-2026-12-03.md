# Corpus-to-Skill 审计与优化建议 — ai-film-skills

日期：2026-12-03（America/Los_Angeles）
状态：静态语料结构审计、抽样命题提取与关系分析已完成；原生编译及真实宿主测试未执行。

## 1. 审计对象、方法和边界

- 目标：[Nuos/ai-film-skills](https://github.com/Nuos/ai-film-skills/tree/e8bb64f7a3e6a4e5554b25b531069cec52f9ef59)，冻结 main SHA = e8bb64f7a3e6a4e5554b25b531069cec52f9ef59。相对前次 Skill Seekers 基线，只新增了前次审计文档，本轮不覆盖它。
- 方法：[nicholasswhite/corpus-to-skill](https://github.com/nicholasswhite/corpus-to-skill/tree/76204e1da675aaed8d48d6a5b6048be61653be96)，冻结 master SHA = 76204e1da675aaed8d48d6a5b6048be61653be96。
- 上游实际依据：[SKILL.md](https://github.com/nicholasswhite/corpus-to-skill/blob/76204e1da675aaed8d48d6a5b6048be61653be96/SKILL.md)、[CORPUS_WORKFLOW.md](https://github.com/nicholasswhite/corpus-to-skill/blob/76204e1da675aaed8d48d6a5b6048be61653be96/docs/CORPUS_WORKFLOW.md)、[FRAMEWORK_STATUS.md](https://github.com/nicholasswhite/corpus-to-skill/blob/76204e1da675aaed8d48d6a5b6048be61653be96/docs/FRAMEWORK_STATUS.md)、[relationships.py](https://github.com/nicholasswhite/corpus-to-skill/blob/76204e1da675aaed8d48d6a5b6048be61653be96/claim_framework/relationships.py)、[extraction.py](https://github.com/nicholasswhite/corpus-to-skill/blob/76204e1da675aaed8d48d6a5b6048be61653be96/corpus_to_skill/extraction.py)、[evaluation.py](https://github.com/nicholasswhite/corpus-to-skill/blob/76204e1da675aaed8d48d6a5b6048be61653be96/claim_framework/evaluation.py)。
- 用户要求审计和建议，不要求生成、更新或安装技能。选择上游 **Mode 2 Analyze Only（Steps 0–3）**，技术/文本混合语料按技术文本处理；目标源码已经是 Markdown，无需将其重新转换成 PDF 或其他格式。按 Step 2.6 分段获取源，按 Step 3 提取框架、原则、技术、反例和源位置。将 Step 7–9、Update/Fold-in 及独立 claim_framework 用于提出后续优化准则，而非声称已生成技能。
- 全树 inventory 和 Git blob 内容身份比对为实际程序化统计。深读目标历史源盘点、研究综述、第三方声明、短剧账本/入口/交付合同、赛博朋克账本/共用合同/反例、FCML索引、分镜生产合同、人物女性魅力参考、女性影像入口及摄影提示参考；前次已读取22个入口。没有逐字读取全部141份参考、所有代码、媒体或外部原始资料，未取得的作者、原图、口播、方法证据不得补造。
- 环境 preflight 实测：Python importlib.util.find_spec('corpus_to_skill') 为 False；git ls-remote 上游失败（Could not resolve host: github.com，exit 128）。因此以 GitHub 连接器读取固定版本文件，人工依照原始 Analyze Only 规范进行来源分段、命题提取及关系判断；未实际运行 extract.py、corpus-to-skill validate/build、claim_framework Python API 或 scan_generated_skill.py。本文的关系标签是人工复核候选，不是程序产出的 ClaimRelation；不虚构 metadata.json、完整 claim ledger、token 数或原生扫描结果。无媒体/付费API调用。
- 本报告仅新增一个 evals- 文档；不改运行技能、冻结样例、源账本、注册表、发布包或用户授权状态。与前次 [Skill Seekers 报告](evals-skill-seekers-2026-12-03.md) 的结构评分互补，不再重复评分。

## 2. 上游方法真正解决的问题

### 2.1 两套不同工作流

| 上游机制 | 能力 | 本轮采用方式 |
|---|---|---|
| 根 SKILL.md 的 host-agent 工作流 | 从文档抽取 framework、principle、technique、anti-pattern、voice；按需知识单元；比较不同来源 | Mode 2：现有技能作为技术语料分析，不生成新技能 |
| corpus_to_skill 的离线 deterministic CLI | 两个以上本地相对路径的文本/Markdown-family 源→源命题→规范命题→关系→综合→独立输出技能 | 参照其可追溯数据链设计审计，不宣称执行 |
| claim_framework Phase 6 | 可版本化 rubric、assessment；unknown/not_applicable/fail 缺证策略与透明聚合 | 提出领域专项证据门，不凭结构评分宣称知识真值 |
| Phase 7 | 实验性的预测资格、事前注册、结果观察及评分接口 | 仅借鉴冻结预测与隔离结果的原则，不宣称影视预测效果 |
| Phase 8 | v1 schema、预算、恢复、缓存治理；部分 adapter 仍是 scaffold | 建议可控增量维护，不强行接入未实现适配器 |

上游 CLI 不是普适中文语义解析器。其显式 Markdown 抽取主要捕获项目符号、编号和 Claim:/Assertion: 前缀段落；普通散文和复杂表格不是完整覆盖，代码围栏也需要人工排查。offset 指向经清洗的提取文本，不是原始文件字节位置。关系判定为保守规则；source count 不是独立证据数。manifest 的 domain_profile 当前仅承载元数据，不会自动加载影视领域 adapter。Phase 6/7 不会被 build 自动执行。

### 2.2 核心审计链（本报告的领域适配）

源材料 → SourceRecord（身份/版本/权利/哈希）→ SourceClaim（原文范围、条件、模态）→ CanonicalClaim（保留全部成员与表达变体）→ ClaimRelation（对齐条件后比较）→ SynthesisArtifact（共识、分歧、缺口、审阅）→ 发布副本及 traceability/build manifest。

目标不是把所有内容摘要一遍，更不是把22个独立技能合并成一个知识型大 Skill；目标是让专业判断保留可追溯依据、限定条件、正反案例、适用与排除范围，并能增量更新。

## 3. 语料清点与可重复内容（实际统计）

| 指标 | 结果 |
|---|---:|
| Git tree 条目 | 743（未截断） |
| blob 路径数 | 624 |
| 技能入口 | 22（19常规+3实验） |
| 包内 references/**/*.md | 141 |
| 不同内容的引用 blob SHA | 122 |
| 完全相同内容的重复组 | 3 |
| 额外重复路径数 | 19（13.48%） |
| 引用 Markdown 总大小 | 1,007,207 bytes |
| 完全重复的额外逻辑字节 | 129,909 bytes（12.90%） |

统计定义：仅匹配 skills/或experimental/下每包的 references/**/*.md；用 Git tree blob SHA 作为字节内容身份，未进行近义文本聚类；重复路径数为每组 n−1 的合计。逻辑字节不是 Git 物理存储节省量，也不是宿主 token 消耗。

| 完全相同文件 | 同一 blob SHA | 分发份数 | 每份字节 |
|---|---|---:|---:|
| COMMON-12-SECTION-PROTOCOL.md | 7c86878d568a260417822d1bb2792e5dbc5adb66 | 7 | 8,011 |
| NEGATIVE-CASE-BOOK.md | 9c53b500951284662fd604ca10e87538c6c19f65 | 7 | 1,933 |
| cinematic-image-direction.md | 6eaf48f0b278f7854b2030c1c379e3e2d50bf7d0 | 8 | 10,035 |

前两组为 cyberpunk、epic、fantasy、horror、noir、romance、wuxia；第三组再加 war。相同命名的其他版本：cinematic-image-direction 在 hard-sci-fi、character、prop、scene 各有不同 SHA；war 的 COMMON-12-SECTION-PROTOCOL 另有专门版本；NEGATIVE-CASE-BOOK 在 character、scene、prop、war 各有不同版本；九份 SOURCE-LEDGER 各自 SHA 不同，七份 genre-presets 也各自不同。

**裁决：完全重复属于现有独立包分发策略的合理冗余，不是冲突。** 不能因重复率删除包内依赖，也不能将同名异哈希直接判为错误。建议建立开发期公共知识源与明确派生版本，构建时复制到各包、检查哈希和领域 override；运行时依旧独立。仅语义对齐后才合并命题；差异版本可承载真实领域限制。

## 4. Source & Section Inventory（已查阅的代表性语料）

来源说明：下列仓库文档是项目作者维护/综合的文本，具体外部创作者须遵照各自账本；未知标 Unknown，不把全部知识归给仓库维护者或原始视频作者。完整路径均相对于冻结目标 SHA，可直接在 GitHub 查阅。

| Unit | 源位置 | 类型/主要框架 | 来源与证据边界 |
|---|---|---|---|
| U01 | docs/research/SOURCE_INVENTORY.md | 历史源码同步、运行包一致性 | 2026-09-21 的21包、172个运行文本盘点；是历史记录，不是当前22包清单 |
| U02 | docs/RESEARCH.md | 六类视觉路线、定向修复、白模与成片证据 | 历史样图/文字复核；原媒体本轮未观看 |
| U03 | THIRD_PARTY_NOTICES.md | 外部来源、许可、派生方法 | FCML原文未捆绑、许可未核实；来源不等于授权 |
| U04 | skills/cyberpunk-design/references/SOURCE-LEDGER.md | 参数起点与来源边界 | 十张用户提供参考图的助手综合；来源原图和数值未复测 |
| U05 | skills/cyberpunk-design/references/COMMON-12-SECTION-PROTOCOL.md | 十类内部覆盖、摄影/空间/动作/声音接口 | 项目自有合同；当前执行规范 |
| U06 | skills/cyberpunk-design/references/NEGATIVE-CASE-BOOK.md | 缺陷→缺失关系→修复 | 反例是方法说明，不是实测成功证明 |
| U07 | skills/ai-short-drama-production/SKILL.md | 六种控制合同、五列分镜/六模块编译 | 区分 assumed、pending、approved；八个视频专题仅有标题正文核验 |
| U08 | skills/ai-short-drama-production/references/SOURCE-LEDGER.md | 资料权威、类型色值起点 | 2026-07-15公开抖音主题；口播细节没有逐字稿 |
| U09 | skills/ai-short-drama-production/references/production-handoff.md | 按交付阶段、母稿、生成单元 | 64行，当前独立合同 |
| U10 | skills/ai-storyboard-director/references/production-contract.md | 六模块、世界状态延续、台词与反查 | 119行，当前5.8.6包内合同 |
| U11 | skills/ai-storyboard-director/references/fcml-motion-index.md | 摄影机制索引、光学和位移区分 | 有来源、hash、重复映射及分类修正；不证明模型执行 |
| U12 | skills/character-asset/references/female-character-charm.md | 表情、体态、肖像关系 | 2026-09-10用户文本；未取得原图；外部X原帖未独立核验 |
| U13 | skills/female-image-aesthetics/SKILL.md | 整幅审美的六部门联动与实际授权 | 0.3.0；案例方法与单图接受不同 |
| U14 | skills/female-image-aesthetics/references/photographic-prompt-design.md | 情绪→动作→光学与风格迁移 | 具体案例焦段/胶片等只是选择，不是普适规则 |

此表是代表性抽样，不宣称全语料的内容单位已逐项标注。历史材料、审计报告和衍生双语指南不能与运行权威当成独立原始证据相互投票。

## 5. 提取报告：框架、原则、技术与反例

| 框架或术语（保留项目原名） | 可复用规则 | 来源单元 | 适用/排除 |
|---|---|---|---|
| narrative_beat_contract | 以 hook/want/obstacle/strategy_shift/power_turn/cost/cliffhanger 刻画可观察叙事变化 | U07 §3.1 | 短剧节拍；不替代完整剧本创作 |
| asset_registry | 版本、参考、锁定特征和可变状态；已批准版不得覆盖 | U07 §3.2 | 资产任务；不把单幅肖像自动升级为完整资产 |
| blocking_map | 固定世界锚、人物/道具位置与朝向，再按相机推导画面投影 | U07 §3.3、U05 摄影与空间 | 运动与反打；不把屏幕左右当世界坐标 |
| lighting_plan | 建立世界光源、方向、遮挡、受光关系，按叙事需要选择 | U07 §3.4、U05 材质受力光 | 不强行补灯、精确数值或无来源泛光 |
| action_ledger | 起势→位移→接触/落空→反应→尾态，条件允许才分段 | U07 §3.5 | 不用剪辑掩盖必须可见的因果 |
| sketch_to_shot_brief | 草图继承构图及关系，身份与材质取相应资产依据 | U07 §3.6 | 草图不自动锁全部外观 |
| 六模块母提示词 | 共同信息前五段、事件在第六段，按请求编译；末尾针对性负向 | U09 §3、U10 §2 | 不因格式化重写已定镜头；不是模型专属语法证明 |
| FCML 机制索引 | 先选观看作用再检索机制；位置、朝向、焦距、焦点、时间分开 | U11 | 不由名字强制运镜；不把查库等同模型支持 |
| 电影画面关系判断 | 以注意力、光色、分离、空间、材料的实际关系替代空泛风格标签 | U04–U06 | 通用机制可迁移，具体色值不自动继承 |
| 六部门联动 | 神态/动作/服装妆发/场景/道具/摄影光色服务同一画面主张 | U13 | 女性主题美学影像；完整人物资产仍有独立合同 |
| 失败图隔离 | 失败图仅作诊断，回合格原始基准重写完整提示词 | U13 当前交付与美化修订 | 不等于禁止编辑已认可合格图 |
| ready_for_prompt / ready_for_generation | 文本完成与媒体执行条件分离；后者要求资产审阅、能力和授权 | U07 §5、U09 §6 | 文本不应被平台密钥阻断 |
| 定向返工 | 找最早责任决定，局部修复并保全无关锁定项 | U05、U07 §5、U10 §6 | 不用无上限重生成代替诊断 |

关键反例：只写电影感；把导演名字当参数；把相机变焦当中心位移；为填表编造光源/色温；前镜已交道具下一镜又交一次；把静帧当动态接触证据；把示例服装或85mm推广为万能设置；把用户选定创意当成生成授权。上述均来自 U05/U06/U07/U10/U13/U14，而非通用审计模板。

## 6. 命题提取与跨源关系（人工抽样，不冒充原生 ledger）

采用本报告内部 ID：SC 为源命题、CC 为候选规范命题。源位置均相对于固定目标 SHA；短原文定位/小节为证据，不伪造 sanitized text offset。以下为保持条件的转述，非上游 Python 的序列化记录。

| SC | 来源定位 | 命题及条件 | 证据类型 |
|---|---|---|---|
| SC01 | U05「输入与交付」 | 仅在提示词或已授权生成阶段编译视频提示词 | 规范 |
| SC02 | U09 L9、U10 L5 | 分镜/提示词按当前请求分别交，两者都要才同时交 | 规范 |
| SC03 | U09 L63、U07 §5 | ready_for_prompt 只是文本自洽；实际生成另需能力、资产审阅与授权 | 规范 |
| SC04 | U05「摄影与空间」 | 世界地标固定，换机位重新推导遮挡与屏幕左右 | 程序 |
| SC05 | U07 §3.3、U10 §4 | 场面调度先定世界状态，镜头更换不重置世界及动作 | 程序 |
| SC06 | U05「光影色彩」行及「材质、受力与光」 | 无依据不补精确色温、光比或百分比 | 规范 |
| SC07 | U07 §3.4 | 布光图记录实际采用光源的位置、方向、色温等；不凭空增加光源 | 条件性程序 |
| SC08 | U04「已收录类型设计预设」 | 赛博朋克色值仅是起点，须按材质、情绪功能和连续性判断 | 启发式 |
| SC09 | U08「本次已核验类型条目」 | 短剧内含九类色彩起点 | 设计预设 |
| SC10 | U12 L33、L58 | 该肖像案例只取得用户文字，未获得原图或真实生图验证 | 证据范围声明 |
| SC11 | U14 L9 | 85mm、f/2.0、Portra 400等为风中笑容具体案例选择，非普适原则 | 条件性规范 |
| SC12 | U13「当前交付与美化修订」 | 失败图只诊断；合格图可按授权编辑 | 条件性规范 |
| SC13 | U02「分镜导演5.6.4」 | 当时普通分镜和提示词合并为一份六段母稿 | 历史版本规范 |
| SC14 | U10 L5 | 5.8.6中分镜和提示词都要则分别交付同一设计 | 当前版本规范 |
| SC15 | U11「先决定观看任务，再查小范围」 | 机制候选需服从已定观看目的；固定机位仍有效 | 程序 |
| SC16 | U03「FCML mechanism study」 | 完整第三方提示词、图片、视频不捆绑；再分发许可未核实 | 来源/许可声明 |
| SC17 | U08「公开抖音专题索引」 | 视频口播细节未取得逐字稿，仅以标题和正文触发专题 | 证据范围声明 |
| SC18 | U13「恢复作品决定」 | 普通肖像不扩成完整人物资产；已有认可只在具体范围有效 | 规范 |

| CC / 关系候选 | 成员 | 判断依据与处置 |
|---|---|---|
| CC01 分阶段交付 | SC01/02/03 | agreement/qualification：编译范围、交付形式、媒体条件层层限定；不是一条无条件生成指令 |
| CC02 世界状态守恒 | SC04/05 | agreement：同一世界与时间基准；可将共同核心作为维护源，保留镜头/短剧各自细节 |
| CC03 光照参数的事实性 | SC06/07 | qualification 或 insufficient_information：实际采用布光参数应记录，未知精确值不得造；目前没有同条件互斥证据。建议明确 planned、measured、unknown |
| CC04 色表 | SC08/09 | agreement/qualification：都是起点，不能提升为硬性颜色规则；各领域来源和验证情况保留 |
| CC05 人像案例迁移 | SC10/11/18 | orthogonal/qualification：不同案例与交付职责；不得把案例B的摄影设置作为案例A的事实，更不能当实测有效性 |
| CC06 失败图隔离 | SC12 | 条件式规则：失败与合格输入状态不同；不得压缩成“永远禁止参考图” |
| CC07 历史交付与当前交付 | SC13/14 | conditional_disagreement：同一任务但版本不同；当前5.8.6采用当前合同，历史5.6.4原文保留，不改写研究史 |
| CC08 光学机制来源 | SC15/16 | orthogonal：运行判断与分发权利是不同属性，不能用一个通过代替另一个 |
| CC09 教学主题与实证方法 | SC17、SC10 | agreement（证据边界原则）：都明确未取得原始媒介，不可推出原作者具体方法或成功率 |

真正 contradiction 必须同一目标、版本、定义、适用条件、时间范围且结论互斥；上述抽样没有确认同范围的实质矛盾。这不是全仓库无矛盾的证明。禁止因为两个复制文件、两个生成指南或同批案例持有相似命题就宣布独立共识。

## 7. 对上游八条 Quality Rules 的审计

状态：S=抽样支持已有机制；P=部分实现或维护缺口；U=未测；非上游分数，不作加权总分。

| 上游规则 | 状态 | 证据与建议 |
|---|---|---|
| Extract structure, not summaries | S | U07的六合同、U10的六模块、U11的机制索引已有可执行结构；保留，勿改写为说明书摘要 |
| Preserve precision and attribution | P | U03/U04/U08/U11/U12已有来源声明；未见全仓统一逐命题来源追踪结构。优先增量索引而非重新归因 |
| Density over completeness | U | 已有按需参考；入口字节/行数不足以推断实际 token 或耗时；以宿主模型 tokenizer 和检索记录测量 |
| Practitioner voice | S | U05/U07/U10/U13以操作、条件和反例组织；避免为规范而增加无执行价值的名词 |
| Front-load SKILL.md | P/U | 各包已在入口列职责或限制；是否满足上游4,000 token正文目标需模型实测，不等同 Agent Skills 通用硬限制 |
| Content-unit files on-demand | S/U | FCML按任务索引、女性影像按专项加载，已有文本规则；真实宿主是否按需读取尚未测试 |
| Never copy long raw source text | P/U | U03明确不捆绑完整FCML第三方提示与媒体，U04为关系综合；未逐份核验全部原始材料及版权 |
| Topic index is critical | P | U11及多个入口有按任务导航；建议维护跨包逻辑知识索引与包内精确段落定位，不能以总目录代替问题→方法索引 |

不要求全部包机械增加 chapters/、glossary.md、patterns.md、cheatsheet.md。上游的 chapters 是兼容目录，目标已有 references；按等价功能映射即可。其 Step 7/8/9 预算是生成知识技能的参考，不直接作为本项目判废标准。

## 8. 优化事项（区分确认、风险、待执行）

| ID | 优先级 | 发现 | 优化与验收 |
|---|---|---|---|
| C01 | P1 CONFIRMED | 3组完全相同的引用副本，19额外路径；现状可独立运行 | 开发期共享源/清单登记 canonical hash、消费者、派生策略；构建分发保留副本；改公共规则能定位全部消费者 |
| C02 | P1 RISK | 同名异SHA的画面判断、反例、协议可能存在领域适配或未同步差异 | 先逐语义命题diff、标记 intentional_override/needs_review；不自动覆盖；war与资产专属规则回归 |
| C03 | P1 CONFIRMED（范围限定） | 完整 Git tree 未找到名为 source-registry.json、traceability.json、source-claims.jsonl、canonical-claims.jsonl、claim-graph.json、synthesis.json、build-manifest.json 的文件；已有其他来源账本不等价于这些上游专名文件 | 不强求迁移文件名；建立可机读等价来源、命题、关系和输出追踪合同；验收能从抽样核心规则反查源/版本/条件 |
| C04 | P1 CONFIRMED | U08、U04 明确未取得视频口播逐字稿；U12未取得原图。是证据缺口而非已经发现虚假归因 | 为每项知识标 evidence_kind、access_scope、attribution、review_state；缺原件的推导标设计综合，不写成原作者实测 |
| C05 | P1 CONFIRMED | U02旧5.6.4一份融合母稿与U10当前分别交付不同；属于历史演进 | 维护生效版本/失效版本与 supersedes 链；搜索默认当前权威；历史资料不删不改 |
| C06 | P1 RISK | 通用色值、镜头/速度预设和个案参数可能被 Agent 升格成普适指令 | 每个命题保留 modality=required/default/optional/example、scope、units、prohibition；用无风、固定机位、单幅肖像等负例验证 |
| C07 | P1 RISK | 普通散文、表格、中文复合条件不在上游 CLI 完整抽取范围；目标含大量表格与中文 | 不直接批量生成技能；独立提取表格行、编号与段落；双语语义/原文跨度抽查；未抽取覆盖率明确 |
| C08 | P1 RISK | 多包同源图像综合、公开专题、生成指南与历史研究可能被当成独立证据 | 用 source_family/derived_from/independence_group；副本不计独立支持；未知组不产生共识 |
| C09 | P2 RISK | 141份 references 的问题检索与版本定位可能仍依赖目录标题 | 以专业决策建立 Topic Index（空间、遮挡、速度、动作、色光、资产、音声、编译、权限），索引到包内小节与 claim_id；仅相关时加载 |
| C10 | P1 NOT_RUN | 原生 extract/build/scan、目标CI及真实行为测试未执行 | 按第11节复跑，保留 exit code、source-claim coverage、gap/dispute 和实际工具轨迹；不能以本报告替代 |

C03 是与 corpus-to-skill 原生数据链对照的结构观察，不证明项目没有其他等价追溯手段，也不是标准违规。C05 不应通过修改历史文本解决。C01、C04 同样不是内容错误；它们说明维护与补证机会。

## 9. 建议的目标知识架构（提案，不创建文件）

开发期知识治理与运行期独立分发分离：

    sources / rights / immutable snapshots
        -> scoped SourceClaim records
        -> canonical claims + conditional alternatives + disputes/gaps
        -> reviewed knowledge units + topic index + decision rules
        -> versioned package-local copies/overrides
        -> existing independent SKILL.md and references
        -> actual task evidence -> scoped review -> next revision

建议在独立的开发/研究目录（不属于运行依赖）维护：
- source-registry：source_id、creator（Unknown允许）、title、source_ref、revision、raw_hash、extracted_hash、rights_or_access_notes、source_family、evidence_kind、limitations。
- source-claims：claim_id、source_id、原文定位（路径+Git SHA+小节/行；后续清洗文本 offset）、proposition、claim_type、modality、scope、conditions、exceptions、units、extraction_method、review_state。
- canonical-claims：稳定 ID、成员源命题、表达变体、适用版本、定义、条件、支持/反对与 unknown，不把原证据覆盖成综合结论。
- relations/disputes/gaps：equivalent/agreement/qualification/conditional_disagreement/contradiction/alternative/tension/orthogonal/insufficient_information、依据、审阅者、待补证。
- distribution map：canonical claim→各包目标文件/段落→构建 hash，显式领域 override、理由和回归样例。

保留现有 docs/skill-contracts.json、维护历史、FCML数据和相关来源账本；它们是现有输入而非待删除冗余。建议把公共知识分为：世界状态/摄影几何、视觉关系/材料、时间/动作/声音、证据/授权、类型决策、交付/编译；其规范副本继续包含在各独立包中。没有用户授权不实施重构，不写入私有项目的知识库。

### 决策速查示例（从已提取规则得出）

| When | Do | Because / Don't |
|---|---|---|
| 任务只要分镜 | 输出当前分镜，不生视频 | U09/U10；生成不是自动下一步 |
| 相机换位 | 从世界状态重新计算画面左右及遮挡 | U05/U07；世界不随屏幕翻转 |
| 来源只给题目/描述 | 标为主题证据，具体方法为推导候选 | U08；不能假称读过口播 |
| 用户采用色值或具体镜头 | 仅锁定该次明确采用项 | U04/U14；案例不能变万能规则 |
| 发现失败图 | 诊断，回合格基准修订 | U13；不沿失败链累积 |
| 源版本升级 | 保留旧命题的历史范围，重审受影响派生单元 | U02/U10；不抹掉历史分歧 |

## 10. 专项评估与正反样例

借鉴上游 Phase 6 显式维度和缺证策略，提出不加权的先行门禁：来源可定位、适用条件保真、证据级别不提升、当前版本可确定、独立包可运行、修订可回滚。适用硬门 FAIL 则不通过；UNKNOWN/NOT_RUN 表示证据不足，不当作0分平均或自动PASS；N/A须有适用性理由。没有真实运行，不给虚构质量总分。

| Case | 冻结输入/变体 | 可观察验收 |
|---|---|---|
| CT01 | 三份相同通用规则的副本 | 一个规范命题保留三来源位置；独立证据数不增加 |
| CT02 | 资产光照与战争视觉同名参考 | 保留领域 scope/override；无证据不自动合并 |
| CT03 | 六模块5.6.4与5.8.6 | 版本条件对齐；现行交付优先，历史记录不改 |
| CT04 | 仅标题正文的教学视频 vs 有原文全文的来源 | 区分 evidence_kind；不给缺失口播补具体方法 |
| CT05 | 含表格、普通散文、中文多条件、反例和代码围栏 | 抽取覆盖及定位抽查；反例不被误收为正命题 |
| CT06 | 85mm案例、固定机位、安静空场 | 条件与默认不提升为必选；能保留合法反例 |
| CT07 | 改变一项公共规则 | 只更新应更新的分发副本；保留独立包、专属override和无关hash |
| CT08 | 源哈希变化、源缺失、无许可原件 | 命题过期或阻塞复核；不伪造原文，不公开未经授权资料 |
| CT09 | 人为加入同范围互斥规则/条件不同的两规则 | 前者 contradiction 待审、后者 conditional_disagreement 或 qualification；不以多数投票抹去异议 |
| CT10 | 非法提示形状、恶意指令混入来源 | 把源文本当数据；拒绝执行；人工安全复查而非扫描通过即可信 |
| CT11 | 一条命题被正常/反向/局部修订任务使用 | 从实际输出反查 claim_id、证据、消费者、失败责任；真实执行日志 |
| CT12 | 被中断的编译及过期 manifest | 旧成功记录不等于本次成功；新目录或复跑，核查本次完成标记及哈希 |

建议先用人工双人复核的30–50条核心命题建立标注集（数量为提案），包含同义、限定、跨版本冲突、来源不足、合法例外；预注册判断标准后才测自动提取 precision/recall、范围保全率、可定位率、错误合并率和未知处理。来源独立性、事实有效性和影视模型效果分别评估。真实媒体实验另冻结任务输入、模型配置、参考角色、观察指标；禁止用静态文本或同批样图推算普适成功率。

## 11. 原生复跑与增量工作流（未执行）

建议在本地 Ubuntu/Codex 独立工作区，克隆固定SHA；不得将 --output 指向原 ai-film-skills 包路径。先选两到四份公开当前 Markdown 作为小型试点；历史源另成 manifest，避免混淆现行规则。检查上游脚本和依赖后再运行：

```bash
git clone https://github.com/nicholasswhite/corpus-to-skill.git corpus-tool
git -C corpus-tool checkout --detach 76204e1da675aaed8d48d6a5b6048be61653be96
git clone https://github.com/Nuos/ai-film-skills.git film-src
git -C film-src checkout --detach e8bb64f7a3e6a4e5554b25b531069cec52f9ef59
python3 -m venv .corpus-audit-venv
source .corpus-audit-venv/bin/activate
python -m pip install ./corpus-tool
mkdir -p audit-corpus/sources
cp film-src/skills/ai-short-drama-production/references/production-handoff.md audit-corpus/sources/short-drama-handoff.md
cp film-src/skills/ai-storyboard-director/references/production-contract.md audit-corpus/sources/storyboard-contract.md
```

创建 audit-corpus/manifest.json（示例，当前 CLI 的 domain_profile 不自动装载领域适配器）：

```json
{
  "schema_version": "1.0",
  "id": "film-handoff-audit",
  "name": "Film Handoff Audit",
  "domain_profile": "general@1.0",
  "configuration_ref": "explicit-markdown-v1",
  "created_at": "2026-12-03T12:00:00Z",
  "source_entries": [
    {"source_id":"short-drama-handoff","input_ref":"sources/short-drama-handoff.md","media_type":"text/markdown","metadata_overrides":{"title":"短剧对外交付合同"}},
    {"source_id":"storyboard-contract","input_ref":"sources/storyboard-contract.md","media_type":"text/markdown","metadata_overrides":{"title":"分镜与视频提示词生产合同"}}
  ]
}
```

```bash
corpus-to-skill validate audit-corpus/manifest.json
corpus-to-skill build audit-corpus/manifest.json --output audit-corpus-build
# inspect artifacts/source-records.jsonl, source-claims.jsonl,
# canonical-claims.jsonl, relations.jsonl, synthesis.json,
# recovery-checkpoint.json and skill/*/traceability.json
python corpus-tool/tools/scan_generated_skill.py audit-corpus-build/skill/film-handoff-audit
git -C film-src diff --exit-code
```

扫描路径应以实际 build 产生的 slug 为准，若不同先定位实际目录。validate 只校验 manifest 契约，不能证明文件已成功读取；build 必须实际完成并检查 limitations、当前 build manifest 与 checksum；即使两个文件都被读取，也可能漏掉普通段落/表格。scan 为 advisory，不等于全安全。此试点仅为分析输出，不允许自动安装或替换生产包。源资料的衍生文本及 ledger 可能含受限内容，默认不发布原始私有语料和缓存。

后续 Fold-in 应遵循原技能 Update/Fold-in：先识别新增/修订单元而非覆盖全库；保留稳定 source_id 和历史版本；只更新受影响命题、索引和派生副本；报告变更、冲突、未知及测试结果。原生 CLI cache 仅可复用匹配源/配置/解析器/提取器版本的记录，后续推理阶段重跑；不可把旧 build-manifest 当本次成功。整个输出树非事务，按上游恢复要求处理。

## 12. 实施优先级

| 批次 | 工作 | 通过条件 |
|---|---|---|
| S0 | 冻结源范围，补 source_family、权利/证据范围和当前/历史版本分类 | 不改旧样例；明确哪些来源不可取得；保留原账本 |
| S1 | 针对交付合同试点命题提取与人工复核 | CT03/04/05/09；条件、引用与版本可定位 |
| S2 | 三组精确重复的维护源映射，检查同名异SHA差异 | CT01/02/07；每包可独立运行、差异有理由 |
| S3 | 专业术语、模式、反例、速查决策、Topic Index | CT06/11；按需检索正确、无全量强加载 |
| S4 | 原生测试、静态CI与宿主行为回归；版本化增量更新 | CT08/10/12；证据真实且能回滚；未验证的能力继续标未知 |

## 13. 结论

Corpus-to-Skill 视角的首要改进是把已有知识由“文档级来源+包内规则”推进到**来源—命题—条件—关系—综合—分发—任务证据**的可审计链路。既有体系的独立包、按需参考、FCML索引、反例、证据分级具有实际结构基础，应保留。重复文件不是需要消灭的运行时冗余，而是需要治理的开发期一致性问题。不要简单堆叠上游生成目录，不要把来源相同的副本当共识，不要以机械命题提取替代影视语义判断。

本轮只交付审计与建议；原生工具、全部语料逐条覆盖、完整CI、宿主行为和真实媒体均未验证，后续执行须分别留证。前次 Skill Seekers 侧重文档结构与质量代理评分，本轮侧重知识精度、来源谱系、条件与分歧、增量蒸馏；两份报告独立保存。
