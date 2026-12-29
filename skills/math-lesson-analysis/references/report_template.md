# 报告模板、JSON Schema、自适应作业与交付（`MLA-v1.3.1`）

## 1. 统一交付与 Google Drive 归档

前缀 `<学生姓名>_YYYY-MM-DD`（同日多节补 `_HHMM` 或 `_2`/`_3`），每课**最多交付 4 个真实原文件**：
- `<前缀>_课堂分析.md`（或 `.docx`）→ `My Drive/Math Student Analysis/<学生姓名>/`
- `<前缀>_课堂数据.json` → `My Drive/Math Student Analysis/<学生姓名>/json/`
- `<前缀>_Homework.pdf`、`<前缀>_Homework_Solutions.pdf`（仅有作业时）→ `My Drive/Math Student Analysis/<学生姓名>/homework/`

按所选报告格式调整模板文件名。无作业记 `adaptive_homework: []`，不建空卷。Drive 保留原格式，禁转 Google Docs、静默覆盖或另建日期/Analysis 子目录，缺目录按上表补建。
缺编译工具时分别提供自含 LaTeX 源码替代两卷，标未编译。Drive 受阻则给本地文件或可复制内容，列未归档项。均须先通过 §5 前三项。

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
  "adaptive_homework":[{"homework_id":"HW1","source_item_ids":["Q2a"],"target_kps":["ALG/含参方程"],"target_step":"首项退化分类","difficulty":4.5,"purpose":"mastery_verification","source_type":"original","source_reference":null,"source_url":null,"verification_status":"verified"}]
}
```

**枚举与不变式**：`role`=`assessment|worked_example|assessment_to_instruction|variant_check`；`completion_status`=`COMPLETED|TEACHER-STOP|TIME-LIMIT|HOMEWORK|NOT-OBSERVED`；`diagnostic_status`=`MASTERED|SLIP-ONLY|NOT-TAUGHT|KNOWLEDGE-GAP|APPLICATION-GAP|REASONING-GAP|NOT-APPLICABLE`；`mastery_note`=`tested|not_taught|unverified_lecture`；`errors[].severity`=`Critical|Major|Minor`；`latent_flaws[].severity`=`Major|Minor`（`Optional` 不写）；`competencies.Cx.score` 为数或 `null`；缺发言比时两 ratio 为 `null`；`sum(phase_sec)==duration_sec`（不可分合入主阶段）；`adaptive_homework[]`：`purpose`=`foundation|consolidation|mastery_verification|transfer`，`source_type`=`original|official|external|adapted`，`verification_status`=`verified`，非原创必填已核实 `source_reference`/`source_url`（原创 `null`），`homework_id` 唯一对 PDF 题号，`source_item_ids` 引真实 `item_id`，无作业 `[]`。

## 4. 自适应作业生成规范

直接出题交付，**不建中央题库、不改动本课已观测评分**（作业属未观测数据，不影响 `D/P/H/U/M/C`、均值或 `D_verified`）。
- **选题与题量**：针对 `U0/U1/U2` 与显著错漏的具体卡点步骤合并出题（非泛配考点名）：`U0`（已学不懂）1–3 降难递进题；`U1` 1–2 同构/略降难变式；`U2` 1–2 同等/略降难卡点题；`U3` 迁移 0–1 题；`U4(H)` 不重复；已讲 `NOT-TAUGHT` 可基础巩固，未讲前置不作必做；`TEACHER-STOP`/`NOT-OBSERVED`/`Slip`/`Optional` 不额外加题。按难度定题量不凑题（1h 常规 3–5、高难 2–4、掌握好 0–2），用户指定优先。
- **出题与独立验算**：以匹配度与数学正确性为准，优先原创与改编（不伪造出处）；中高难（尤其 `D6+`）可按需核查 CEMC/MAA/CMS 真题（查询仅发抽象结构/考点/目标 `D`，**禁含学生姓名或隐私**；真题须核实题干/年份/题号/URL 标 `official`/`external`，改编标 `adapted` 注来源，原创标 `original`）。每题独立求解验算唯一性/多解/边界/图形/证明，不可靠即换删，并按 `D` 量尺重评难度。
- **双 PDF**：学生版 `_Homework.pdf` 为**英文、一题一页**、含必要图形条件，**禁含答案、提示、知识点或难度标签**；教师解答版 `_Homework_Solutions.pdf` 同题号提供完整解答、最终答案、`D`、来源及对应单元/目标。

## 5. 输出前核心自检（4 项质检门）

1. **数学正确性**：可判各问与全部作业均独立验算（答案/边界/充要/图形）；出处核实无伪造。
2. **评分一致性**：分问独立；`NOT-TAUGHT`/`TEACHER-STOP`/`Optional`/`未测 H1–H3` 隔离、`U1`/`U3`/`U4`、`D_verified` 封顶与 `C3` 门槛全满足；无教师评价或下节课计划。
3. **数据完整性**：原始 `HH:MM:SS` 与算术闭环一致；JSON 合法且 `MLA-v1.3` 字段/枚举/数值与报告 100% 同步；每错只在逐题详述一次。
4. **文件交付**：前三项通过后核文件名、格式和可读性，有作业逐页查分页、题号对应与学生卷无泄答。预检通过才上传，回读核对路径、类型、大小与内容后才能报成功。失败先修复复检，仍受阻仅按 §1 降级。

交付摘要末尾四行依序写 PASS/FAIL 和实数：数学（已验/可判、待核数、作业已验/应验），评分（有效问数、违规数），数据（JSON 解析、时间或数值冲突数），文件（回查通过/应交、缺项）。未执行记 FAIL，零作业注明不适用。四项全过才算完成。

<!-- MLA-v1.3.1 EOF report_template.md -->
