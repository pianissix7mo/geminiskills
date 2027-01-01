# 报告模板、JSON Schema、自适应作业与交付（`MLA-v1.3.5`）

## 1. 统一交付与 Google Drive 归档

前缀 `<学生姓名>_YYYY-MM-DD`（同日多节补 `_HHMM` 或 `_2`/`_3`），每课**最多交付 3 个真实原文件**：
- `<前缀>_课堂分析.md`（或 `.docx`）→ `My Drive/Math Student Analysis/<学生姓名>/`
- `<前缀>_课堂数据.json` → `My Drive/Math Student Analysis/<学生姓名>/json/`
- `<前缀>_Homework.pdf`（仅有作业时）→ `My Drive/Math Student Analysis/<学生姓名>/homework/`

按所选报告格式调整模板文件名。无作业记 `adaptive_homework: []`，不建空卷。不静默覆盖，不另建日期/Analysis 子目录，缺目录按上表补建。
- **只走普通文件上传**：先生成真实 UTF-8 Markdown 和 JSON（按需生成真正 DOCX、PDF）。用 Drive「上传文件」按原文件名传原始字节，不启用转换。Markdown 从首次上传起，每次都保留 `.md` 文件名并强制 MIME `text/plain`（元数据和媒体类型若分别可设，均指定该值），禁止 `text/markdown`，否则 Drive 可能自动转换为 Google Docs。禁止 Drive/Docs「创建文档 / Create document」、导入转换、Docs 导出或中转。
- **验收看文件类型，不只看名字**：按返回的文件 ID 回查目录、原文件名、类型、大小与内容；须能下载相同原文件，Markdown 的 MIME 须为 `text/plain`；拒收 Google 原生文档或快捷方式（含 `application/vnd.google-apps.*`、`.gdoc`）。无法强制普通文件及指定 MIME 时不试传；若已意外生成 GDoc，不再重试另建。上传或回查失败时交付可下载原文件（无附件则给可复制内容），明确列为“未归档/未核验”。不自动删除或覆盖历史文件。
有作业但缺编译工具时仅提供学生卷的自含 LaTeX 源码，标未编译。Drive 受阻则给本地文件或可复制内容，列未归档项。均须先通过 §5 前三项。

## 2. 精简 Markdown 报告模板（`课堂分析.md`）

铁律：**单点详述、全篇引用**——每项错漏仅在“二、逐题诊断”详写一次，速览短结论，三、四节仅引单元号与代码（如 `Q2a(E-LOGIC/Crit)`）；无逐字稿（按需摘 `<=20` 字配 `[HH:MM:SS]`）；滤 `Optional`；留完整题干、必要图形条件与规范 LaTeX。

````markdown
> 文件：`<前缀>_课堂分析.md`｜`<前缀>_课堂数据.json`（Drive：`My Drive/Math Student Analysis/<学生姓名>/`、`json/`、`homework/`）
# 数学课堂学情分析报告｜<学生姓名>｜YYYY-MM-DD

|字段|内容|字段|内容|
|---|---|---|---|
|**学生/日期**|<学生姓名>｜YYYY-MM-DD（多节补 HH:MM/#2）|**评分版本**|`MLA-v1.3`|
|**原始时长**|HH:MM:SS（压缩 HH:MM:SS / N 段）|**主要内容**|<主题>|
|**有效评估**|有效 `N` 问（`D_min–D_max`, 均 `D_avg`, 均分 `P_avg/10`）｜另 `M` 讲授/`K` 未学或作业|**发言比**|师 XX%/生 XX%（来源；缺标 `N/A`）|
|**完整度/置信度**|数据 `H/M/L`｜评估 `H/M/L`（注受限项）|||

## 一、本课速览
- **总评**：<1–2 句定位已验难度、亮点与主要 `Critical/Major` 风险或未验真点>

|单元|考点|性质/状态|诊断|`D`|`P`|提示|`U`|耗时|简评|
|---|---|---|---|---|---|---|---|---|---|
|Q2a|`ALG/含参方程`|评估/`COMPLETED`|`REASONING-GAP`|`D4.5`|`8/10`|`H1×1(E+)`|`U3(H)`|`09:20`|漏 $k=0$，轻推自悟|

*(非题目环节单行注起止时长，无则省。)*

## 二、逐题诊断
### Q1｜<题名/出处>
- **题干与图形**：> <完整中/英文题干与必要图形条件；模糊标 `[画面模糊]`>
*(多小问共享题干后用 `#### Q1a`、`#### Q1b` 分列，大题末可附 1 行难度加权参考分)*
- **属性定级**：`<领域>`｜`<KP>`｜`<性质/状态/诊断>`｜`D4.5`（<1 句依据>）
- **原始时间**：`[HH:MM:SS–HH:MM:SS]` 共 `MM:SS`（可观测时注含 10x、学生 `awayfocus` 时段/时长或粗分阶段）
- **正解思路**：答案 `<结果>`。<1 句核心解法与边界>
- **学生过程**：`[来源: <标签>]` <紧凑过程与转折>
- **错漏证据**：错 `<无/E-xxx(Crit/Maj/Min, Slip或系统)>`｜漏 `<无/LF-xxx(Maj/Min)>`｜证 `[HH:MM:SS]` <短证据>
- **评分理解**：`<独立度>`｜提示 `最高 Hx / N次(明细与效果；直跳H5注未测H1–H3)`｜`Ux(Conf)`（<依据>）｜`P/10`（截停标暂定；未学标 `N/A(未学前置，尝试参考 X/10)`）

## 三、知识与能力观察画像
### 3.1 知识点掌握表
|知识点|单元|`M`|`U`|`Conf`|降频|缺口|
|---|---|---|---|---|---|---|
|`ALG/含参方程`|Q2a|`M2`|`U3`|`H`|否|`LF-CASE(Maj)`|

### 3.2 本课八维观察表现（`MLA-v1.3`｜仅本课观察，非长期绝对能力；按 `C1–C8` 列齐）
|维度|观察分|`D_ver`|`Conf`|领域与证据索引（引单元号与上限）|
|---|---|---|---|---|
|**C1 概念理解与知识掌握**|`3.5/5`|`D5.5`|`H`|ALG/FUNC 稳（Q1–Q3）|
|**C3 逻辑严谨与证明能力**|`N/A`|`—`|`N/A`|无正式证明题观测|

## 四、综合诊断与作业关联
- **优势与短板**：优势：<引单元号>；短板：<区分 `NOT-TAUGHT` 与能力缺口，仅引单元号与代码>
- **高风险（仅 `Critical/Major`）**：① `<代码(Crit/Maj)>`（`<单元>`）……
- **独立与提示**：<推进力、对 `H1/H2` 响应及是否含 `未测 H1–H3 响应`>
- **适配难度**：巩固 `D_x–D_y`｜拉伸 `D_x–D_y`｜暂缓 `D_z+`
- **待验证项**：<`U1` 未验真、`TEACHER-STOP`、异常 `awayfocus` 疑似 AI 作弊解题或未测模块>
- **作业关联**：<列 `HW#` 及对应单元/目标；无写“无”；禁写下节课计划>

## 五、数据完整性与分析局限
- **输入与时钟**：<解析文件、分段与 `timemap`/`speakers`/ASS 状态>
- **观测受限项**：<锁屏/纸面、静音/断线、异常 `awayfocus` 切屏、截停/作业、未涉模块>
````

## 3. 标准化 JSON Schema（`课堂数据.json`｜历史兼容，无 `next_lesson_actions`）

合法 UTF-8 JSON，数值与报告 100% 一致，禁删改既有字段名、枚举或评分含义：

```json
{
  "schema_version":"MLA-v1.3",
  "lesson":{"student_name":"Evan","lesson_date":"2026-10-18","session_suffix":null,"raw_duration_sec":3520,"compressed_duration_sec":2772,"video_parts":1,"topics":["含参方程"],"domains_tested":["ALG"],"teacher_talk_ratio":0.624,"student_talk_ratio":0.376,"talk_ratio_source":"timemap","data_integrity":"H","assessment_confidence":"H","student_writing_visible":true},
  "summary":{"total_items":1,"evaluated_items":1,"worked_examples":0,"not_taught_items":0,"homework_or_unobserved_items":0,"difficulty_min":4.5,"difficulty_max":4.5,"evaluated_difficulty_avg":4.5,"evaluated_score_avg":8.0,"comfort_zone":[4.0,4.5],"stretch_zone":[5.0,5.5],"defer_zone_min":6.5},
  "items":[{"item_id":"Q2a","parent_id":"Q2","title":"含参方程","role":"assessment","completion_status":"COMPLETED","diagnostic_status":"REASONING-GAP","domain":"ALG","kps":["ALG/含参方程"],"difficulty":4.5,"benchmark":"AMC12 #15","start_time":"00:10:15","end_time":"00:19:35","duration_sec":560,"phase_sec":{"read":50,"plan":130,"execute":280,"verify":100,"instruction":0},"ten_x_sec":55,"score_p":8,"provisional":false,"attempt_p_ref":null,"include_in_ability_calc":true,"max_hint":"H1","hint_counts":{"H1":1,"H2":0,"H3":0,"H4":0,"H5":0},"hint_ladder_unprobed":false,"hint_effectiveness":"E+","understanding_u":"U3","understanding_conf":"H","idea_source":["自主识别","轻推触发(H1)"],"errors":[{"code":"E-LOGIC","severity":"Critical","slip":false}],"latent_flaws":[{"code":"LF-CASE","severity":"Major"}]}],
  "knowledge_points":[{"kp":"ALG/含参方程","item_ids":["Q2a"],"mastery":"M2","mastery_note":"tested","understanding":"U3","confidence":"H","reduce_drill_eligible":false}],
  "competencies":{
    "C1":{"score":3.5,"d_verified":4.5,"confidence":"H","ceiling_applied":true,"domains":["ALG"]},"C2":{"score":3.5,"d_verified":4.5,"confidence":"H","ceiling_applied":true,"domains":["ALG"]},
    "C3":{"score":null,"d_verified":null,"confidence":"N/A","ceiling_applied":false,"domains":[]},"C4":{"score":4.0,"d_verified":4.5,"confidence":"H","ceiling_applied":true,"domains":["ALG"]},
    "C5":{"score":3.5,"d_verified":4.5,"confidence":"M","ceiling_applied":false,"domains":["ALG"]},"C6":{"score":3.5,"d_verified":4.5,"confidence":"H","ceiling_applied":true,"domains":["ALG"]},
    "C7":{"score":3.0,"d_verified":4.5,"confidence":"M","ceiling_applied":false,"domains":["ALG"]},"C8":{"score":3.0,"d_verified":4.5,"confidence":"M","ceiling_applied":false,"domains":["ALG"]}
  },
  "error_summary":[{"code":"E-LOGIC","severity":"Critical","slip":false,"item_ids":["Q2a"]}],
  "latent_flaw_summary":[{"code":"LF-CASE","severity":"Major","item_ids":["Q2a"]}],
  "adaptive_homework":[{"homework_id":"HW1","source_item_ids":["Q2a"],"target_kps":["ALG/含参方程"],"target_step":"首项退化分类","difficulty":4.5,"purpose":"mastery_verification","source_type":"original","source_reference":null,"source_url":null,"bank_question_id":null,"estimated_minutes":8,"verification_status":"verified"}]
}
```

**枚举与不变式**：`role`=`assessment|worked_example|assessment_to_instruction|variant_check`；`completion_status`=`COMPLETED|TEACHER-STOP|TIME-LIMIT|HOMEWORK|NOT-OBSERVED`；`diagnostic_status`=`MASTERED|SLIP-ONLY|NOT-TAUGHT|KNOWLEDGE-GAP|APPLICATION-GAP|REASONING-GAP|NOT-APPLICABLE`；`mastery_note`=`tested|not_taught|unverified_lecture`；`errors[].severity`=`Critical|Major|Minor`；`latent_flaws[].severity`=`Major|Minor`（`Optional` 不写）；`competencies.Cx.score` 为数或 `null`；缺发言比时两 ratio 为 `null`；`sum(phase_sec)==duration_sec`（不可分合入主阶段）；`adaptive_homework[]`：`purpose`=`foundation|consolidation|mastery_verification|transfer`，`source_type`=`original|official|external|adapted`，`verification_status`=`verified`，非原创必填已核实 `source_reference`/`source_url`（原创 `null`），`homework_id` 唯一对 PDF 题号，`source_item_ids` 引真实 `item_id`，无作业 `[]`。

## 4. 自适应作业生成规范

作业不计入本课评分、均值或 `D_verified`。用户指定题量、时长、复做或免作业优先。以下按每名学生、每次作业独立执行。

### 4.1 按本课内容和学生速度组卷
- 每题绑定真实 `source_item_ids`、已讲方法与关键步骤。优先 U0 降难分步、U1 同构巩固、U2 针对卡点、U3 迁移。U4(H) 不重复。已讲的新知识可基础巩固，未讲前置不作必做。截停、未观察、Slip 或 Optional 本身不构成加题理由。
- 每次目标 **120–180 分钟**，以 150 分钟起配，与课长无固定比例。参考该生同类题独立速度，逐题估读题、思考、完整书写和检查时间，排除教师讲解。无实测时注明估算。**Cayley Q20 左右通常 20–30 道**，例如每题约 6 分钟，25 题约 150 分钟。简单题增加，长证明减少。短则补不同条件、问法或解法选择的迁移题，超时则删减，换题后重算。不靠重复、拆小问或未教内容凑量。无合适任务或无法达标时说明原因。

### 4.2 先查该生历史，再选两路题
1. 在 §1 同一学生目录完整翻页列出 `homework/` 历次学生卷，结合 `json/` 历次 `adaptive_homework` 收集已布置题（无须等批改）。历史 JSON 缺失或无标记时读实际题面、图形及出处，必要时 OCR。已确认首次使用可从空集开始。权限、分页或识别受限要指出未查范围，不得声称全量去重。
2. 两路都与历史、本课已做题和本卷互查。相同题库 ID 必排除，再比赛事年份题号、规范化题干、关键条件和所求。避免跨来源重复、翻译、只换数或换名的旧题。允许同方法但需重新判断的变式。疑似重复优先换题。
3. 按最终独立题数 N 分配，约 **1/3 题库**（N/3 四舍五入），其余约 **2/3 由 Gemini 搜索或原创**，如 24 题取 8+16。按实际来源只计一次。题库题同样须匹配本课讲过的方向、关键步骤、前置知识和学生难度，不能只按大类或分数选。课太基础可全用搜索或原创。合适新题不足或库不可读时由 Gemini 补足，说明实际比例与原因，禁编造库题。
4. 只读 Google Drive `My Drive/Math/MathQA_Final_14642.sqlite` 的 `questions`，不能查 SQLite 则读同目录 `MathQA_Final_14642.csv`，两者是同一库。用 `domain/main_topic/aux_topics/difficulty`（大类/主Topic/辅助Topics/难度）初筛，逐题核 `question_text/source/diagram_url`（题面原文/出处/图档链接），保留 `question_id`（CSV 原题号，如 QB00004，非原序号）。缺必要图或条件即换。库内难度只供初筛。

### 4.3 验算、标记和交付
- 搜索只发抽象条件与考点，不发学生信息。真题核题干、年份、题号、URL，按 §3 标真实出处。每题独立求解，检查唯一性、多解、边界、图形与证明，按本规范重评 D。未核实即换。
- 只标记最终布置题。每条 `adaptive_homework` 增记 `bank_question_id`（题库原题号字符串，其他为 null）与 `estimated_minutes`（正数）。库题用 `source_type="external"`，`source_reference` 记库名、原题号与出处，`source_url` 用核实的原题链接或实际 Drive 题库文件链接。历史缺字段仍兼容。题库改编也保留原 ID，标 adapted，不重复计数。
- 学生版 `_Homework.pdf` **英文、一题一页**，含必要图形条件，无答案、提示、知识点、难度或来源标记。不生成教师解答，不另附作业答案。已用原题号只写入该生课堂 JSON，下次命中即排除。旧版解答卷若存在，可补查已有标记，缺少解答卷不算缺件。归档前复查新增历史，归档后回读 JSON 标记并与学生卷题号核对。只用现有文件，不改共享库，不影响其他学生。
- 在报告「作业关联」列总题数、题库/搜索/原创各题数、预计总分钟、查重范围及例外。核各项合计、题号和标记一致，再过 §5。

## 5. 输出前核心自检（4 项质检门）

1. **数学正确性**：可判各问与全部作业均独立验算（答案/边界/充要/图形）；出处核实无伪造。
2. **评分一致性**：分问独立；`NOT-TAUGHT`/`TEACHER-STOP`/`Optional`/`未测 H1–H3` 隔离、`U1`/`U3`/`U4`、`D_verified` 封顶与 `C3` 门槛全满足；无教师评价或下节课计划。
3. **数据完整性**：原始 `HH:MM:SS` 与算术闭环一致；JSON 合法且 `MLA-v1.3` 字段/枚举/数值与报告 100% 同步；每错只在逐题详述一次。
4. **文件交付**：前三项通过后核文件名、格式和可读性，有作业逐页查分页、题号对应与学生卷无泄答。预检通过才上传，回读核对路径、类型、大小与内容后才能报成功。失败先修复复检，仍受阻仅按 §1 降级。

交付摘要末尾四行依序写 PASS/FAIL 和实数：数学（已验/可判、待核数、作业已验/应验），评分（有效问数、违规数），数据（JSON 解析、时间或数值冲突数），文件（回查通过/应交、缺项）。未执行记 FAIL，零作业注明不适用。四项全过才算完成。

<!-- MLA-v1.3.5 EOF report_template.md -->
