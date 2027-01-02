# 报告模板、JSON Schema、自适应作业与交付（`MLA-v1.4.2`）

## 1. 统一交付与 Google Drive 归档

前缀 `<学生姓名>_YYYY-MM-DD`（同日多节补 `_HHMM` 或 `_2`/`_3`），每课**最多交付 3 个真实原文件**：
- `<前缀>_课堂分析.md`（或 `.docx`）→ `My Drive/Math Student Analysis/<学生姓名>/`
- `<前缀>_课堂数据.json` → `My Drive/Math Student Analysis/<学生姓名>/json/`
- `<前缀>_Homework.pdf`（仅有作业时）→ `My Drive/Math Student Analysis/<学生姓名>/homework/`

按所选报告格式调整模板文件名。无作业记 `adaptive_homework: []`，不建空卷，不生成教师解答或额外 `.txt`。不静默覆盖，不另建日期/Analysis/report/log 子目录，缺目录按上表补建。
- **只走普通文件上传**：先生成真实 UTF-8 Markdown 和 JSON（按需生成真正 DOCX、PDF）。用 Drive「上传文件」按原文件名传原始字节，不启用转换。Markdown 从首次上传起，每次都保留 `.md` 文件名并强制 MIME `text/plain`（元数据和媒体类型若分别可设，均指定该值），禁止 `text/markdown`，否则 Drive 可能自动转换为 Google Docs。禁止 Drive/Docs「创建文档 / Create document」、导入转换、Docs 导出或中转。
- **验收看文件类型，不只看名字**：按返回的文件 ID 回查目录、原文件名、类型、大小与内容；须能下载相同原文件，Markdown 的 MIME 须为 `text/plain`；拒收 Google 原生文档或快捷方式（含 `application/vnd.google-apps.*`、`.gdoc`）。无法强制普通文件及指定 MIME 时不试传；若已意外生成 GDoc，不再重试另建。上传或回查失败时交付可下载原文件（无附件则给可复制内容），明确列为“未归档/未核验”。不自动删除或覆盖历史文件。
有作业但缺编译工具时仅提供学生卷自含 LaTeX 源码，标未编译。Drive 受阻则给本地文件或可复制内容，列未归档项。均须先通过 §5 前三项。

## 2. 精简 Markdown 报告模板（`课堂分析.md`）

铁律：**单点详述、全篇引用**——每项错漏仅在“二、逐题诊断”详写一次，速览短结论，三、四节仅引单元号与代码（如 `Q2a(E-LOGIC/Crit)`）；无逐字稿（按需摘 `<=20` 字配 `[HH:MM:SS]`）；滤 `Optional`；留完整题干、必要图形条件与规范 LaTeX。

````markdown
> 文件：`<前缀>_课堂分析.md`｜`<前缀>_课堂数据.json`（Drive：`My Drive/Math Student Analysis/<学生姓名>/`、`json/`、`homework/`）
# 数学课堂学情分析报告｜<学生姓名>｜YYYY-MM-DD

|字段|内容|字段|内容|
|---|---|---|---|
|**学生/日期**|<学生姓名>｜YYYY-MM-DD（多节补 HH:MM/#2）|**评分版本**|`MLA-v1.4.2`｜赛道：`<赛道>`|
|**原始时长**|HH:MM:SS（压缩 HH:MM:SS / N 段）|**主域/主Topic**|`<domain>/<main_topic>`（混合课可为 MIXED；null 显示“无单一主Topic”；列实际考点）|
|**有效评估**|有效 `N` 问（`D_min–D_max`, 均 `D_avg`, 均分 `P_avg/10`）｜另 `M` 讲授/`K` 未学或作业|**发言比**|师 XX%/生 XX%（来源；缺标 `N/A`）|
|**完整度/置信度**|数据 `H/M/L`｜评估 `H/M/L`（注受限项）|**主动性观察**|`X.X/5`（`Conf: H/M/L`；窗口充分/受限）|

## 一、本课速览
- **总评**：<1–2 句定位已验难度、主动性亮点与主要 `Critical/Major`、`Base-Zone Leakage` 或未验真点>

|单元|标准 Topic / 考点|格式/状态|诊断|`D(瓶颈)`|`P`|提示|`U`|耗时|简评|
|---|---|---|---|---|---|---|---|---|---|
|Q2a|`ALG/方程与方程组`｜含参二次|全解/`COMPLETED`|`REASONING-GAP`|`D4.5(L+S)`|`9/10`|`H1×1(E+)`|`U3(H)`|`09:20`|初答漏 $k=0$，轻推后自行补全|

*(非题目环节单行注起止时长，无则省。)*

## 二、逐题诊断
### Q1｜<题名/出处>
- **题干与图形**：> <完整中/英文题干与必要图形条件；模糊标 `[画面模糊]`>
*(多小问共享题干后用 `#### Q1a`、`#### Q1b` 分列，大题末可附 1 行难度加权参考分)*
- **属性定级**：`<domain>/<main_topic>`（aux:`<aux_topics>`；kps:`<kps>`）｜`<格式/性质/状态/诊断>`｜`D4.5(主瓶颈:L+S)`（<1 句依据>）
- **原始时间**：`[HH:MM:SS–HH:MM:SS]` 共 `MM:SS`（可观测时注含 10x、学生 `awayfocus` 时段/时长或粗分阶段）
- **正解思路**：答案 `<结果>`。<1 句核心解法与边界>
- **学生过程**：`[来源: <标签>; cued:<是/否>]` <紧凑过程、转折与主动性微观察>
- **错漏证据**：初答/过程错 `<无/E-xxx(Crit/Maj/Min, Slip或系统, 已修正/未修正)>`｜终答漏 `<无/LF-xxx(Maj/Min)>`｜证 `[HH:MM:SS]` <短证据>
- **评分理解**：`<独立度>`｜提示 `最高 Hx(含CALC-RESCUE/CRUX) / N次(明细与效果；直跳注未测H1–H3)`｜`Ux(Conf)`（<依据>）｜终答 `Q/10 → P/10`（截停标暂定；未学标 `N/A(未学前置，尝试参考 X/10)`）

## 三、知识与能力观察画像
### 3.1 知识点掌握表
|知识点（标准 Topic / KP）|单元|`M`|`U`|`Conf`|模仿风险|降频|缺口|
|---|---|---|---|---|---|---|---|
|`ALG/方程与方程组`｜含参二次|Q2a|`M2`|`U3`|`H`|否|否|初答 `E-LOGIC(Crit)` 已修正|

### 3.2 本课八维观察表现（`MLA-v1.4.2`｜仅本课观察，非长期绝对能力；按 `C1–C8` 列齐）
|维度|观察分|`D_ver`|`Conf`|领域与证据索引（引单元号、该维直接独立达成证据与上限）|
|---|---|---|---|---|
|**C1 概念理解与知识掌握**|`3.5/5`|`D4.5`|`H`|ALG 稳（Q2a）|
|**C3 逻辑严谨与证明能力**|`3.0/5`|`D4.5`|`M`|含 Full Solution（Q2a）；纯短答标 `N/A`|

### 3.3 本课学习主动性观察（`Proactivity`｜正交行为维，豁免 `D_verified` 封顶）
- **观察分**：`<X.X/5 或 N/A>`｜`Conf: <H/M/L>`｜交互窗口：`<充分 / 受限(客观原因，不评教师)>`
- **四柱事实**：起手破冰 `<[HH:MM:SS]>`｜讲授求真 `<[HH:MM:SS]/无窗口>`｜求助品质 `<定位/伸手/自主>`｜表达延伸 `<[HH:MM:SS]>`

## 四、综合诊断与作业关联
- **优势与短板**：优势：<引单元号，含自纠/生产性失败>；短板：<区分 `NOT-TAUGHT` 与缺口，仅引单元号与代码>
- **高风险（仅 `Critical/Major`，未修正优先；已修初错加注已修正）**：① `<代码(Crit/Maj)>`（`<单元>`）……（命中 `Base-Zone Leakage` 或 `full_solution` 呈现失分习惯时单列警示）
- **独立与提示**：<推进力、对 `H1/H2` 响应、含 `CALC-RESCUE`/`CRUX` 或 `未测 H1–H3 响应`>
- **适配难度**：巩固 `D_x–D_y`｜拉伸 `D_x–D_y`｜暂缓 `D_z+`
- **待验证项**：<`U1`、`cued_mimicry`、`TEACHER-STOP`、异常 `awayfocus` 或未测模块>
- **作业关联**：<总题数、来源分项、四段式配比、预计分钟、查重范围与 `HW#` 对应单元/目标；无写“无”；禁下节课计划与泄答>

## 五、数据完整性与分析局限
- **输入与时钟**：<解析文件、分段与 `timemap`/`speakers`/ASS 状态>
- **观测受限项**：<锁屏/纸面、交互受限原因、静音/断线、异常 `awayfocus`、截停/作业、未涉模块>
````

## 3. 标准化 JSON Schema（`课堂数据.json`｜`MLA-v1.4.2` 增量兼容 `MLA-v1.3`，无 `next_lesson_actions`）

合法 UTF-8 JSON，数值与报告 100% 一致；保留 `MLA-v1.3`/`MLA-v1.4` 既有键名、枚举，`schema_version` 仍为 MLA-v1.4。新字段兼容旧 JSON（不重写）；跨版对比分评分版本：

```json
{
  "schema_version":"MLA-v1.4",
  "rubric_version":"MLA-v1.4.2",
  "lesson":{"student_name":"Evan","lesson_date":"2026-10-18","session_suffix":null,"track":"EUCLID_TOP25","domain":"ALG","main_topic":"方程与方程组","aux_topics":["多项式与根"],"raw_duration_sec":3520,"compressed_duration_sec":2772,"video_parts":1,"topics":["含参方程"],"domains_tested":["ALG"],"teacher_talk_ratio":0.624,"student_talk_ratio":0.376,"talk_ratio_source":"timemap","data_integrity":"H","assessment_confidence":"H","student_writing_visible":true},
  "summary":{"total_items":1,"evaluated_items":1,"worked_examples":0,"not_taught_items":0,"homework_or_unobserved_items":0,"difficulty_min":4.5,"difficulty_max":4.5,"evaluated_difficulty_avg":4.5,"evaluated_score_avg":9.0,"comfort_zone":[4.0,4.5],"stretch_zone":[5.0,5.5],"defer_zone_min":6.5,"base_zone_leakage":false},
  "items":[{"item_id":"Q2a","parent_id":"Q2","title":"含参方程","role":"assessment","completion_status":"COMPLETED","diagnostic_status":"REASONING-GAP","domain":"ALG","main_topic":"方程与方程组","aux_topics":["多项式与根"],"kps":["ALG/含参方程"],"response_format":"full_solution","difficulty":4.5,"difficulty_bottleneck":["L","S"],"benchmark":"Euclid Q6","start_time":"00:10:15","end_time":"00:19:35","duration_sec":560,"phase_sec":{"read":50,"plan":130,"execute":280,"verify":100,"instruction":0},"ten_x_sec":55,"quality_q":10,"score_p":9,"provisional":false,"attempt_p_ref":null,"include_in_ability_calc":true,"max_hint":"H1","hint_qualifier":null,"crux_hint_given":false,"hint_counts":{"H1":1,"H2":0,"H3":0,"H4":0,"H5":0},"hint_ladder_unprobed":false,"hint_effectiveness":"E+","understanding_u":"U3","understanding_conf":"H","cued_mimicry":false,"idea_source":["自主识别(Cold)","轻推触发(H1)"],"errors":[{"code":"E-LOGIC","severity":"Critical","slip":false,"resolved":true,"resolution_hint":"H1"}],"latent_flaws":[]}],
  "knowledge_points":[{"kp":"ALG/含参方程","item_ids":["Q2a"],"mastery":"M2","mastery_note":"tested","understanding":"U3","confidence":"H","reduce_drill_eligible":false}],
  "competencies":{
    "C1":{"score":3.5,"d_verified":4.5,"confidence":"H","ceiling_applied":true,"domains":["ALG"],"d_verified_evidence":[{"item_id":"Q2a","observation":"辨明首项退化原理"}]},"C2":{"score":3.5,"d_verified":4.5,"confidence":"H","ceiling_applied":true,"domains":["ALG"],"d_verified_evidence":[{"item_id":"Q2a","observation":"自主建立方程并分类"}]},
    "C3":{"score":3.0,"d_verified":4.5,"confidence":"M","ceiling_applied":false,"domains":["ALG"],"d_verified_evidence":[{"item_id":"Q2a","observation":"轻推后自行完整论证"}]},"C4":{"score":4.0,"d_verified":4.5,"confidence":"H","ceiling_applied":true,"domains":["ALG"],"d_verified_evidence":[{"item_id":"Q2a","observation":"独立算判别式及线性根"}]},
    "C5":{"score":3.5,"d_verified":4.5,"confidence":"M","ceiling_applied":false,"domains":["ALG"],"d_verified_evidence":[{"item_id":"Q2a","observation":"轻推后及时补全漏分支"}]},"C6":{"score":3.5,"d_verified":4.5,"confidence":"H","ceiling_applied":true,"domains":["ALG"],"d_verified_evidence":[{"item_id":"Q2a","observation":"H1后自主完成主步骤"}]},
    "C7":{"score":3.0,"d_verified":4.5,"confidence":"M","ceiling_applied":false,"domains":["ALG"],"d_verified_evidence":[{"item_id":"Q2a","observation":"识别并自修退化分类漏洞"}]},"C8":{"score":3.5,"d_verified":4.5,"confidence":"M","ceiling_applied":false,"domains":["ALG"],"d_verified_evidence":[{"item_id":"Q2a","observation":"明确写出两类精确结论"}]}
  },
  "proactivity":{"score":3.5,"confidence":"H","opportunity_constrained":false,"constraint_reason":null,"cold_start_initiative":"high","inquiry_count":1,"help_seeking_style":"adaptive","extension_signals":[],"evidence":["[00:17:32] 轻推后4s自悟并阐明退化原理"]},
  "error_summary":[{"code":"E-LOGIC","severity":"Critical","slip":false,"item_ids":["Q2a"]}],
  "latent_flaw_summary":[],
  "adaptive_homework":[{"homework_id":"HW1","source_item_ids":["Q2a"],"domain":"ALG","main_topic":"方程与方程组","aux_topics":["不等式与最值"],"target_kps":["ALG/含参方程"],"target_step":"首项退化分类与完整解答","difficulty":4.5,"purpose":"mastery_verification","design_role":"diagnostic_contrast","response_format":"full_solution","source_type":"original","source_reference":null,"source_url":null,"bank_question_id":null,"estimated_minutes":10,"anti_cheese_checked":true,"verification_status":"verified"}]
}
```

**枚举与不变式**：`track`=`G7_10_CONTEST|HS_UNI_FOUNDATION|EUCLID_TOP25|EUCLID_HONOUR_ROLL|HIGH_OLYMPIAD`；单问/作业 `domain`=`ALG|GEO|NT|COMB`（主标归本域、辅标可跨域，逐字对齐50词）；仅 `lesson.domain` 增加 `MIXED`（跨域且无主域），`lesson.main_topic` 无明确主Topic为 null（MIXED 必为 null，有值须属主域标准词），`lesson.aux_topics` 仍用50词；`domains_tested` 列 items 实际有效评估的四域，不含只讲授/未学；`response_format`=`short_answer|full_solution|formal_proof`；`hint_qualifier`=`null|CALC-RESCUE|CRUX`；`role`=`assessment|worked_example|assessment_to_instruction|variant_check`；`completion_status`=`COMPLETED|TEACHER-STOP|TIME-LIMIT|HOMEWORK|NOT-OBSERVED`；`diagnostic_status`=`MASTERED|SLIP-ONLY|NOT-TAUGHT|KNOWLEDGE-GAP|APPLICATION-GAP|REASONING-GAP|NOT-APPLICABLE`；`mastery_note`=`tested|not_taught|unverified_lecture`；`quality_q`（终答 Q）为整数0–10，P 为 null 时 Q 为 null；`errors[].resolved` 为 boolean（实证修正才为 true；历史缺字段不推定）；resolution_hint=null/H0–H5（实给修正提示，未知/未修正 null；H0 自修不计失血、仍入错误汇总）；`errors[].severity`=`Critical|Major|Minor`；`latent_flaws[].severity`=`Major|Minor`（`Optional` 不写）；`competencies.Cx.score` 为数或 `null`；`d_verified_evidence` 为支持已验证最高D的 `[{item_id,observation}]`；无达成证据 d_verified/score 为 null、证据数组空；见 competency_rubric.md §4；`proactivity.cold_start_initiative`=`high|moderate|low|unobserved`，`help_seeking_style`=`adaptive|passive|mostly_independent|unobserved`，`score` 豁免 `D_verified` 封顶；缺发言比时两 ratio 为 `null`；`sum(phase_sec)==duration_sec`；`adaptive_homework[]`：`purpose`=`foundation|consolidation|mastery_verification|transfer`，`design_role`=`diagnostic_contrast|variation_chain|full_solution_core|interleaved_mixed|listki_stretch`，`source_type`=`original|official|external|adapted`，`verification_status`=`verified`，`anti_cheese_checked`=`true`，`official` 必填核实的 `source_reference` 和 `source_url`；`external/adapted` 必填真实 `source_reference`，有真实已核链接才填 `source_url` 否则 null；库题/库改编必填 `bank_question_id` 且 reference 含同ID，非库题 ID 为 null；原创 reference/url/id 均 null，`homework_id` 唯一对 PDF 题号，`source_item_ids` 引真实 `item_id`，无作业 `[]`。

## 4. 自适应作业生成规范（四段式认知结构 + 词表双通道查库）

作业不计入本课评分、均值或 `D_verified`。用户指定题量、时长、复做或免作业优先。以下按每名学生独立执行。

### 4.1 触发与分轨题量矩阵（120–180 分钟，150 分钟起配）
- 绑定真实 `source_item_ids` 与已讲方法：优先 `U0` 降难分步、`U1` 同构巩固、`U2` 针对卡点、`U3` 迁移验真；`U4(H)` 不重复；未讲前置不作必做；截停、未观察、孤立 `Slip`/`Optional` 不构成加题理由（触发 `base_zone_leakage` 可配 2–3 道保分辨析微题组）。按该生独立速度估读/思/写/查分钟（无实测注明估算），遵循**专长反转效应**（低 `U` 给渐隐脚手架，高水平撤架拉深）：

|赛道 / 学生群体|时长|推荐题量|典型形态与侧重|
|---|---|---|---|
|**G7–10 竞赛**（Gauss/Pascal/Cayley/AMC 8–10/CIMC）|120–150m|**15–24 题**（Cayley Q20 纯短答 **20–30 题**）|微变式 + 轻渐隐 + 适度交叉 + 1 道 `(a)(b)` 探索链；CIMC 含 2–3 道 Full Solution|
|**高中 / 大学基础**|120–150m|**12–18 题**|概念意象/定义辨析（反例/判错）+ 渐隐例题到独立推导 + 综合应用|
|**Euclid 冲前 25%（Q4–Q8 + Q9a）**|120–180m|**10–14 题**|3–4 道 `D3–4` 保分 + 4–5 道 `D4–5` **Full Solution**（含 1 伪证找错）+ 2–3 道 `D4.5–5.5` 交叉破冰 + 1 道 `D5.5–6` `(a)(b)` 活页链|
|**Euclid 荣誉榜 / COMC C / AIME 后段 / CMO**|150–180m|**4–8 题**|撤除多余脚手架；深证明、跨模块去标签攻坚、Listki 引理链 + 1 道高阶找错|

### 4.2 四段式隐式认知结构（学生卷中不标板块名/考点）
1. **`diagnostic_contrast`（15–20%）**：单参数对比微变式，或含隐蔽漏洞解答要求 *Find the flaw and provide a complete correction*。
2. **`variation_chain` / `full_solution_core`（35–40%）**：低 `U`/新学用薄切片变式或首题 `(a)(b)` 渐隐；Euclid/CIMC B/CSMC B/证明题干显式加注 **`[Full Solution: Justify all steps clearly and leave all answers in exact simplified form.]`**。
3. **`interleaved_mixed`（20–30%，非纯 `U0/U1` 建基课必含）**：按 `topic_taxonomy.md` §4 双通道选跨 Domain 伪装或同域异策略题与主战混排，破 `cued_mimicry` 与 `APPLICATION-GAP`。
4. **`listki_stretch`（15%）**：1 道 `(a)(b)`/`(a)(b)(c)` 递进链（`(a)` 特例/引理→`(b)` 迁移），或对 `U3→U4` 设 *Solve in two distinct ways / generalize*。

### 4.3 学生级查重与两路选题
1. 在 §1 同一学生目录完整翻页查 `homework/` 历次学生卷与 `json/` 历次 `adaptive_homework`（缺 JSON 时读题面/图形/OCR），受限须注未查范围。相同 `bank_question_id` 必排除，再比赛事题号、规范题干与所求，禁跨源重复或仅换数旧题。
2. 按最终独立题数 $N$ 配约 **1/3 题库**（$N/3$ 四舍五入，仅用于 `D>=4.5`）+ 约 **2/3 非库题**，非库题严格按优先级：**① 检索核实真题（`official`）> ② 结构化变式改编（`adapted`：改边界/逆问/一般化且保 Crux）> ③ 审慎纯原创（`original`，优先用于对比/找错）**。课太基础（`D<=4.0`）或库无合适新题/不可读时全由非库题补足并说明实际比例，禁编造库题。
3. 只读 Drive `My Drive/Math/MathQA_Final_14642.sqlite`（`questions`/`student_question_view` + `question_topics`；兜底 `MathQA_Final_14642.csv`），按 `topic_taxonomy.md` §4 精确词表双通道初筛，逐题核 `question_text/source/diagram_url`，记 `question_id`（如 `QB00004`）入 `bank_question_id`，缺图即换。

### 4.4 验算、标记与零泄密学生卷
- 搜索只发抽象条件，不发学生信息。每题独立求解 + Python 验算 + **Anti-Cheese Check**，重评 `D`，未核即换。库题 external、库改编 adapted，reference 写库名/真实ID及来源，保留 bank_question_id，不重复计数；非库改编写真实来源/页码，ID=null。其余按 §3 来源字段守卫，无已核链接不造网址。
- 学生版 `_Homework.pdf` **全英文、一题一页**，留足作答空白，**零信息泄露**（禁 `domain`/`main_topic`/`kps`/板块名/难度/出处/提示/答案/中文），不生成教师解答。仅可在末 1–2 道难题底角留零剧透自检线：
  `Self-Check (exact form / domain / cases) & Key Trigger: ________________________________________`
- 归档前复查新增历史，归档后回读 JSON 与学生卷题号对账；不改共享库。报告「作业关联」列总数、来源、四段式配比、预计分钟与查重范围。

## 5. 输出前核心自检（4 项质检门）

1. **数学正确性**：可判各问与全部作业独立验算（答案/边界/充要/图形 + Python + Anti-Cheese）；出处核实无伪造。
2. **评分与边界一致性**：分问独立；`NOT-TAUGHT`/`TEACHER-STOP`/`Optional`/`未测 H1–H3`/`CALC-RESCUE`/`CRUX`/`cued_mimicry` 隔离、`U1`/`U3`/`U4`、逐维 `D_verified` 已达成证据与封顶（失败不抬）、失血排除 H0 实证自纠但初错仍入统计、逐问实际格式、`C3` 分轨准入、H 实给与 Q/P/初错修正一致、`Proactivity` 豁免封顶且 `opportunity_constrained` 与置信一致；零教师评价、零下节课计划、零人格标签。
3. **数据与词表完整性**：原始 `HH:MM:SS` 与算术闭环一致；JSON 合法且 `MLA-v1.4.2` 字段/枚举/数值与报告 100% 同步；逐题/作业主辅标严格匹配50词；仅课级可 MIXED/null，domains_tested 据实际有效评估；按来源类型核实 reference/url/题库ID，不造网址；每错仅在逐题详述一次。
4. **文件交付**：前三项通过后核文件名、分页、题号与学生卷零泄密；预检通过才上传，回读核对路径、MIME（`.md` 为 `text/plain`）、类型、大小与内容。失败先修复检，仍受阻仅按 §1 降级。

交付摘要末尾四行依序写 PASS/FAIL 和实数：数学（已验/可判、待核数、作业已验/应验），评分（有效问数、违规数），数据（JSON 解析、时间或词表/数值冲突数），文件（回查通过/应交、缺项）。未执行记 FAIL，零作业注明不适用。四项全过才算完成。

<!-- MLA-v1.4.2 EOF report_template.md -->
