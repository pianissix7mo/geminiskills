# 标准化双文件交付规范与模板（`课堂分析.md` + `课堂数据.json`｜MLA-v1.1）

本文件定义每节课交付的**两份配套学生文件**格式、**严禁 Google Doc** 交付规则、单点详述压缩纪律、JSON Schema 与 12 项一致性自检门。

---

## 1. 输出格式、文件命名与交付铁律（严禁 Google Doc！）

1. **双文件配套交付（每节课强制）**：
   - **阅读/备课报告**：`<学生姓名>_YYYY-MM-DD_课堂分析.md`（UTF-8 纯 Markdown；仅当用户明确要求 Word 时额外或改出 `<学生姓名>_YYYY-MM-DD_课堂分析.docx`）。
   - **结构化数据档案**：`<学生姓名>_YYYY-MM-DD_课堂数据.json`（UTF-8 纯 JSON，严格遵循第 4 节 Schema，供 Python、AI 题库抽题及 Level 3 长期画像系统读取）。
   - **同日多节命名**：优先加起始时分 `_HHMM`（如 `ALEX_2026-12-01_1930_课堂分析.md` + 同名 `.json`）；若仅见 `_2`/`_3` 序号则沿用 `_2`/`_3`。
2. **【硬禁令】严禁生成或转换为 Google Doc**：
   - **绝不**调用 Google Docs 工具创建报告，**绝不**将 `.md` 或 `.json` 转换成无法干净复制 Markdown/LaTeX 的 Google Doc！
   - 使用文件生成/代码执行沙箱导出真实 UTF-8 `.md` 与 `.json` 文件（用户要求 Word 时导出 `.docx`），再执行下述强制 Drive 归档，同时提供真实下载链接（若可用）。
   - **可复制兜底**：若当前平台不支持文件下载，或为方便用户直接复制，**必须在聊天中提供完整、可一键复制的代码块**（外层用四反引号 ```` ````markdown ```` 与 ```` ```json ````，避免内部公式或代码破坏复制）。
   - **Google Drive 强制归档（分析后的必做步骤，不是可选项）**：完成 MD↔JSON 一致性检查后，必须主动使用已授权的 Google Drive 文件工具，在教学小号 `My Drive/Math Student Analysis/` 下定位准确学生目录（沿用既有学生名；缺失时创建），并在学生目录下定位或创建小写 `json` 子目录。报告原文件 `.md`（仅在用户明确要求 Word 时为 `.docx`）上传至 `My Drive/Math Student Analysis/<学生姓名>/`；配套 `.json` 原文件上传至 `My Drive/Math Student Analysis/<学生姓名>/json/`。禁止建立额外 Analysis 层、按日期拆分 JSON 目录、以 Google Docs 代替真实文件或静默覆盖同名文件；同日多课沿用时分/序号命名，配对保持一致。使用原始文件上传且禁用格式转换（若工具支持 MIME，Markdown 用 `text/markdown`，JSON 用 `application/json`）。上传后通过工具返回的文件 ID 或目录查询核验两份文件的实际父目录、文件名和原始格式，分别在聊天中报告已归档状态及实际路径；仅在两份均验证成功后才可宣称任务完全交付。若缺少上传原文件能力、授权或遇到失败，应明确指出具体阻塞与未归档的文件，提供对应真实文件下载或完整可复制内容作为兜底，不得默默跳过、伪造成功或改存 Google Docs。下载/复制是补充或失败兜底，不得替代可执行的 Drive 归档。
3. **教师反馈严格分离**：教师个人教学诊断与改进建议**仅在聊天正文独立展示**（位于交付文件/代码块之外），绝不写入 `.md` 或 `.json` 学生归档文件。

---

## 2. 篇幅预算与单点详述压缩铁律

### 2.1 正文长度控制（按原始课堂时长）
以下指**分析性中文正文字数**（不含完整题干原文、英文原话引文、LaTeX 公式、Markdown 标记、JSON 数据及聊天教师反馈）：

| 原始课堂时长 | 分析性中文字数目标 | 分节压缩策略 |
|---|---|---|
| **~30 分钟** | **550 – 1,000 字** | 逐小问 `90–140` 字；不为凑字数扩写。 |
| **~60 分钟** | **1,000 – 1,800 字** | 逐小问 `100–160` 字（若 >=6 独立题/小问压至 `85–130` 字/问）；速览与画像 `240–320` 字；综合 `200–300` 字。 |
| **~90 分钟** | **1,400 – 2,200 字** | 跨题共性归拢到第三/四节，逐问只留增量证据。 |
| **~120 分钟** | **1,800 – 2,600 字** | 紧凑表格 + 代码引用替代长句。 |

> 绝对禁止为压字数而遗漏任何一道题/小问或关键诊断——**压缩的是跨节重复与套话，不是信息量**。

### 2.2 五条高密度压缩硬规则
1. **单点详述、全篇引用（Zero Duplication — 解决同一错误写四五遍）**：每个错误或漏洞的完整来龙去脉**只在“二、逐题诊断”写一次**；“一、本课速览”仅用 `<=12` 字结论，“三、知识与能力画像”与“四、综合诊断”**只引题号与代码**（如 `Q3(E-LOGIC/Crit)`、`Q2(LF-QUANT/Maj)`），严禁复写过程剧情！
2. **不输出逐字稿**：仅摘录关键短句（每处 `<=20` 字/词）并附 `[HH:MM:SS]`。
3. **不复述评分细则**：直接用标准代码（`D4.5`、`P8`、`H1/E+`、`U3`、`M2`、`NOT-TAUGHT`、`TEACHER-STOP`、`LF-SUFF/Maj`）并在元数据写 `MLA-v1.1`。
4. **过滤 `Optional` 噪音**：`Optional` 优化细节不占正文篇幅、不进风险榜。
5. **双语与公式规范**：中文为主，保留英文题干原文与规范 LaTeX（行内 `$...$`，独立 `$$...$$`）。

---

## 3. 标准化 Markdown 报告模板（`课堂分析.md`）

````markdown
> 建议保存文件名：`<学生姓名>_YYYY-MM-DD_课堂分析.md`（配套数据：`<学生姓名>_YYYY-MM-DD_课堂数据.json`；Google Drive 报告目录：`My Drive/Math Student Analysis/<学生姓名>/`；JSON 目录：`My Drive/Math Student Analysis/<学生姓名>/json/`）

# 数学课堂学情分析报告｜<学生姓名>｜YYYY-MM-DD

| 字段 | 内容 | 字段 | 内容 |
|---|---|---|---|
| **学生姓名** | <学生姓名> | **课程日期** | YYYY-MM-DD（同日多节补 HH:MM 或 #2） |
| **原始时长** | HH:MM:SS（压缩 HH:MM:SS / N 段） | **评分体系版本** | `MLA-v1.1` |
| **主要内容** | <简明主题> | **有效评估概况** | 有效评估 `N` 小问（`D_min–D_max`，均值 `D_avg`，均分 `P_avg/10`）｜另含 `M` 讲授/`K` 未学或作业 |
| **师生发言占比** | 师 XX% / 生 XX%（来源） | **数据完整度 / 评估置信度** | 数据 `H/M/L`｜评估 `H/M/L`（简注受限项） |

---

## 一、本课速览

- **总评**：<1–2 句精炼定位：本课已验证难度区间、核心亮点与最关键的 `Critical/Major` 风险或未验真点，绝不复述细节>

*(按最小独立作答单元逐行展示；大题含多小问时 `Q1a, Q1b, Q1c...` 各自成行)*

| 单元 | 核心考点 | 性质 / 状态 | 诊断归因 | 难度 `D` | 得分 `P` | 提示与效果 | 理解 `U` | 原始耗时 | 核心结论（<=12字） |
|---|---|---|---|---|---|---|---|---|---|
| Q1 | `ALG/对数定义域` | 讲授 / `COMPLETED` | `N/A` | `D3.5` | `N/A(讲授)` | `H5(讲授)` | `U2(M)` | `07:40` | 跟算顺畅，未独立验域 |
| Q2a | `ALG/含参退化` | 评估 / `COMPLETED` | `REASONING-GAP` | `D4.5` | `8/10` | `H1×1(E+)` | `U3(H)` | `09:20` | 漏 $k=0$，轻推自悟原理 |
| Q2b | `ALG/对数变式` | 评估 / `TEACHER-STOP` | `MASTERED` | `D4.5` | `9/10(暂定)` | `H0` | `U4(H)` | `04:00` | 独立破核心，师主动切题 |

*(若有非题目环节如开场规划，用单行括号简注起止与时长。)*

---

## 二、逐题诊断

### Q1｜<简短题名或出处>
- **完整题干与图形条件**：
  > <完整保留中/英文题干原文与公式；若有图，写清已知几何/图像条件；模糊标 `[画面模糊]`>

*(单问独立题直接写下方字段；若大题含多个小问，共享上方公共题干后用 `#### Q1a`、`#### Q1b`… 分别列出下方字段，并在大题末可选附 1 行难度加权参考汇总)*

- **单元属性**：`<领域>`｜考点 `<标准KP>`｜`<性质 / 完成状态 / 诊断状态>`｜`<层级>`｜**`D4.5`**（<短依据>）
- **原始时间**：`[00:10:15–00:19:35]` 共 `09:20`（读 `00:50`｜思 `02:10`[含10x `00:55`]｜写 `04:40`｜验 `01:40`）
- **正解与核心思路**：答案 `<结果>`。<1 句核心路径与关键边界；若课堂有未察觉瑕疵客观注明>
- **学生过程与思路来源**：`[来源: <标签>]` <紧凑过程、试错分支与关键转折>
- **错误、潜漏（含严重度）与证据**：错误 `<无 / E-xxx(Crit/Maj/Min, Slip或系统性)>`｜潜漏 `<无 / LF-xxx(Maj/Min)>`｜证据 `[HH:MM:SS]` <短证据>
- **独立性、提示与理解**：`<独立度>`｜提示 `最高 Hx / N次(明细与E+/E~/E-；直跳H5须注未测H1–H3)`｜理解 **`Ux(Conf)`**<短依据>｜得分 **`P/10`**（`TEACHER-STOP`/`TIME-LIMIT` 标暂定；`NOT-TAUGHT` 标 `N/A(未学前置，尝试参考 X/10)`）

---

## 三、知识与本课观察表现画像

### 3.1 知识点掌握表
| 标准化知识点 | 单元 | 掌握度 | 理解 `U` | 置信度 | 题库降频 | 关键缺口（仅代码/短语） |
|---|---|---|---|---|---|---|
| `ALG/含参方程分类讨论` | Q2a | `M2` | `U3` | `H` | 否 | `LF-CASE(Maj)` |
| `ALG/西格玛求和` | Q8 | `M0(未学)` | `U1` | `L` | 否 | `NOT-TAUGHT`，待建基 |

### 3.2 本课八维观察表现评分（`MLA-v1.1`｜仅代表本课已测难度下表现，非绝对长期能力）
| 维度 | 本课观察分 | 已验证难度 `D_ver` | 置信度 | 覆盖模块与证据索引（仅引单元号与上限说明） |
|---|---|---|---|---|
| **C1 概念理解与知识掌握** | `3.5/5` | `D5.5` | `H` | ALG/FUNC 稳（Q1–Q3）；Q8 `NOT-TAUGHT` 不扣推理 |
| **C2 建模与策略思维** | `3.5/5` | `D4.5` | `H` | 受 `D_ver=4.5` 上限 `3.5` 约束（Q2a, Q3） |
| **C3 逻辑严谨与证明能力** | `N/A` | `—` | `N/A` | 本课无正式证明题观测（短答逻辑见 Q2a/Q3 编码） |
| **C4 运算准确与代数变形** | `4.0/5` | `D4.5` | `H` | 受 `D_ver=4.5` 上限 `4.0` 约束；仅 1 次 `Slip` 自纠 |
| **C5 解题效率与节奏控制** | `3.5/5` | `D4.5` | `M` | 常规题节奏稳（Q2a–Q3）；高难问换路待测 |
| **C6 独立性与抗提示依赖** | `3.5/5` | `D4.5` | `H` | 受 `D_ver=4.5` 上限 `3.5` 约束；`D<=4.5` 多 `H0–H1` |
| **C7 元认知与自我纠错** | `3.0/5` | `D4.5` | `M` | 书写自纠快（Q2a），收尾缺边界回代（Q3） |
| **C8 数学表达与书写规范** | `3.0/5` | `D4.5` | `M` | 英文审题清；书面连接词偏碎（Q3 `LF-RIGOR/Min`） |

---

## 四、学生综合诊断与下节课建议

- **优势与短板**：优势：<1–2 句，仅引单元号>；短板：<区分 `NOT-TAUGHT` 前置缺口 vs `KNOWLEDGE/APPLICATION/REASONING-GAP` 系统缺口，仅引单元号与代码，**严禁重写题目过程**>
- **高风险错误与潜漏排序（仅列 `Critical`/`Major`）**：① `<代码(Crit/Maj)>`（`<单元号>`）；② `<代码(Maj)>`（`<单元号>`）。*（`Minor` 仅在必要时末句简注，`Optional` 不列）*
- **独立性与提示特征**：<1 句概括无提示推进力、对 `H1/H2` 响应及是否存在 `未测 H1–H3 响应`>
- **当前适配训练难度**：巩固区 `D_x–D_y`（<对标>）｜拉伸区（主练）`D_x–D_y`（<对标>）｜暂缓区 `D_z+`（<原因>）
- **待验证假设（`[待验证]`）**：① <未验真 `U1` 项或 `TEACHER-STOP`/未测模块>；② <...>
- **下节课针对性训练建议**：
  1. **<动作 1>**：<题型/难度 `D`/方式>；**真懂验收标准**：<如 `H0–H1` 独立完成改条件变式并阐明某边界，达 `U4`>。
  2. **<动作 2>**：<...>；**真懂验收标准**：<...>。

---

## 五、数据完整性与分析局限

- **输入与覆盖**：<实际解析文件、分段完整性、`timemap`/`speakers`/ASS 状态>
- **观测受限项**：<锁屏不可见、教师静音/未开麦区间、截停/作业未测项、未涉模块>
````

---

## 4. 标准化结构化数据规范（`<学生姓名>_YYYY-MM-DD_课堂数据.json`）

每节课必须同步输出**一份严格合法的 UTF-8 JSON**，字段与 Markdown 报告数值 **100% 一致**，不包含主观教师批评：

```json
{
  "schema_version": "MLA-v1.1",
  "lesson": {
    "student_name": "Evan",
    "lesson_date": "2026-10-18",
    "session_suffix": null,
    "raw_duration_sec": 3520,
    "compressed_duration_sec": 2772,
    "video_parts": 1,
    "topics": ["对数定义域", "含参方程", "函数恒等式", "数论夹逼证明"],
    "domains_tested": ["ALG", "FUNC", "NT", "PROOF"],
    "teacher_talk_ratio": 0.624,
    "student_talk_ratio": 0.376,
    "talk_ratio_source": "timemap",
    "data_integrity": "H",
    "assessment_confidence": "H",
    "student_writing_visible": true
  },
  "summary": {
    "total_items": 5,
    "evaluated_items": 3,
    "worked_examples": 1,
    "not_taught_items": 0,
    "homework_or_unobserved_items": 1,
    "difficulty_min": 3.5,
    "difficulty_max": 6.0,
    "evaluated_difficulty_avg": 5.33,
    "evaluated_score_avg": 6.33,
    "comfort_zone": [4.0, 5.0],
    "stretch_zone": [5.5, 6.0],
    "defer_zone_min": 7.0
  },
  "items": [
    {
      "item_id": "Q2a",
      "parent_id": "Q2",
      "title": "含参方程恰有一实根",
      "role": "assessment",
      "completion_status": "COMPLETED",
      "diagnostic_status": "REASONING-GAP",
      "domain": "ALG",
      "kps": ["ALG/含参二次方程", "ALG/首项系数分类"],
      "difficulty": 4.5,
      "benchmark": "AMC12 #15 / Euclid Q6",
      "start_time": "00:10:15",
      "end_time": "00:19:35",
      "duration_sec": 560,
      "phase_sec": {"read": 50, "plan": 130, "execute": 280, "verify": 100, "instruction": 0},
      "ten_x_sec": 55,
      "score_p": 8,
      "provisional": false,
      "attempt_p_ref": null,
      "include_in_ability_calc": true,
      "max_hint": "H1",
      "hint_counts": {"H1": 1, "H2": 0, "H3": 0, "H4": 0, "H5": 0},
      "hint_ladder_unprobed": false,
      "hint_effectiveness": "E+",
      "understanding_u": "U3",
      "understanding_conf": "H",
      "idea_source": ["自主识别", "轻推触发(H1)"],
      "errors": [{"code": "E-LOGIC", "severity": "Critical", "slip": false}],
      "latent_flaws": [{"code": "LF-CASE", "severity": "Major"}]
    }
  ],
  "knowledge_points": [
    {
      "kp": "ALG/含参二次方程",
      "item_ids": ["Q2a"],
      "mastery": "M2",
      "mastery_note": "tested",
      "understanding": "U3",
      "confidence": "H",
      "reduce_drill_eligible": false
    }
  ],
  "competencies": {
    "C1": {"score": 3.5, "d_verified": 6.0, "confidence": "H", "ceiling_applied": false, "domains": ["ALG", "FUNC", "NT"]},
    "C2": {"score": 3.5, "d_verified": 5.5, "confidence": "H", "ceiling_applied": false, "domains": ["ALG", "FUNC", "NT"]},
    "C3": {"score": 2.5, "d_verified": 6.0, "confidence": "H", "ceiling_applied": false, "domains": ["NT", "PROOF"]},
    "C4": {"score": 4.0, "d_verified": 5.5, "confidence": "H", "ceiling_applied": true, "domains": ["ALG", "FUNC"]},
    "C5": {"score": 3.0, "d_verified": 6.0, "confidence": "M", "ceiling_applied": false, "domains": ["ALG", "FUNC", "NT"]},
    "C6": {"score": 3.5, "d_verified": 5.5, "confidence": "H", "ceiling_applied": false, "domains": ["ALG", "FUNC", "NT"]},
    "C7": {"score": 2.5, "d_verified": 6.0, "confidence": "H", "ceiling_applied": false, "domains": ["ALG", "FUNC", "NT"]},
    "C8": {"score": 3.0, "d_verified": 6.0, "confidence": "M", "ceiling_applied": false, "domains": ["ALG", "FUNC", "NT"]}
  },
  "error_summary": [{"code": "E-LOGIC", "severity": "Critical", "slip": false, "item_ids": ["Q2a"]}],
  "latent_flaw_summary": [{"code": "LF-CASE", "severity": "Major", "item_ids": ["Q2a"]}],
  "next_lesson_actions": [
    {
      "focus": "含参分类与真懂验真",
      "target_kps": ["ALG/含参二次方程"],
      "target_difficulty": [4.5, 5.5],
      "verification_criterion": "H0–H1 独立完成 2 道含参变式并主动写全分类边界"
    }
  ]
}
```

**JSON 字段枚举约束**：
- `role`: `"assessment" | "worked_example" | "assessment_to_instruction" | "variant_check"`
- `completion_status`: `"COMPLETED" | "TEACHER-STOP" | "TIME-LIMIT" | "HOMEWORK" | "NOT-OBSERVED"`
- `diagnostic_status`: `"MASTERED" | "SLIP-ONLY" | "NOT-TAUGHT" | "KNOWLEDGE-GAP" | "APPLICATION-GAP" | "REASONING-GAP" | "NOT-APPLICABLE"`
- `mastery_note`: `"tested" | "not_taught" | "unverified_lecture"`
- `errors[].severity`: `"Critical" | "Major" | "Minor"`；`latent_flaws[].severity`: `"Major" | "Minor"`（`Optional` 不写入数组）
- `competencies.Cx.score`: 数值或 `null`（对应 `N/A`）；`phase_sec` 五项之和必须精确等于 `duration_sec`。

---

## 5. 聊天中的教师反馈（不归档）

在学生 `.md` 与 `.json` 交付之外的聊天正文中单独展示，绝不写入任何学生档案文件：

### 教师教学反馈（仅聊天展示）

- **客观交互画像**：师生发言比 `XX% : XX%`；提示分布 `H0:_, H1:_, H2:_, H3:_, H4:_, H5:_`（注明直跳 `H5` 单元数）；等待时间特征 `<恰当/偏短/偏长>`；真懂验证率 `<已验单元/需验单元>`。
- **优先改进建议（2–4 条，按教学杠杆排序）**：
  1. **`[HH:MM:SS]` <问题标签>**：<具体证据与教学影响>。**可替换做法**：<一句可直接照搬的中/英文聚焦提问或具体动作>。
  2. **`[HH:MM:SS]` <问题标签>**：<...>。**可替换做法**：<...>。
- **值得保持的有效动作**（仅 1–2 条有硬证据支撑）：
  - `[HH:MM:SS]` <具体动作与实际促学效果>。

---

## 6. 输出前 12 项内部一致性与质量自检门（Quality Gate）

交付前逐项静默核验，**全部通过方可输出**：
1. **版本一致**：报告元数据与 JSON `schema_version` 均为 `MLA-v1.1`？
2. **最小单元独立化**：全部题目已按独立小问（`Q1a/Q1b/...`）拆分评分，未用大题总分或单个 `H5` 掩盖分问表现？每题保留完整中/英文题干与必要图形条件？
3. **独立数学验算**：每小问答案、边界、充要性与工具必要性均已独立核验无误？
4. **时间算术 0 误差闭环**：所有时间戳均为原始课堂时间 `HH:MM:SS`，且每小问 `end - start == duration_sec == sum(phase_sec)`，包含项（如 10x / 静音）未重复相加？
5. **未学与截停隔离**：`NOT-TAUGHT` 题未扣减 `C2/C3/C5/C6` 通用推理能力？`TEACHER-STOP`/`TIME-LIMIT`/`HOMEWORK` 未将未执行步骤判为学生不会？直跳 `H5` 已标 `未测 H1–H3 响应`？
6. **反过度严苛**：全部 `E-*`/`LF-*` 已标 `Critical/Major/Minor/Optional`，`Optional` 已过滤且未扣分、未入高风险榜，未将 `Minor` 排在 `Critical/Major` 之前？
7. **真懂双重铁律**：未验证口头“懂了”均封顶 `U1`？仅独立做对常规原题、无变式或深入原理解释的均未滥给 `U4`？
8. **难度封顶与 `C3` 门槛**：每个 `C1–C8` 均附 `D_verified` 且严格未超观测上限？无正式证明题时 `C3` 已标 `N/A`？
9. **双轨置信度与零矛盾**：元数据已拆清 `数据完整度` 与 `评估置信度`？综合诊断中的每句断言（如是否主动提问、最高风险项）均与逐题证据完全一致，无前后矛盾？
10. **单点详述与篇幅纪律**：每个错误只在逐题诊断完整解释一次，其余章节仅引单元号与代码，无跨节复写且符合字数预算？
11. **MD ↔ JSON 100% 数值同步**：JSON 语法合法，所有单元数、均值、`D/P/H/U/M/C`、耗时与 Markdown 完全一致？
12. **拒绝 Google Doc & 教师分离**：未创建或转换为 Google Doc，已生成配套真实 `.md`（或按需 `.docx`）+ `.json`；已主动执行并核验各自 Drive 目录，或明确报告实际阻塞及未归档文件并提供兜底；教师反馈仅在聊天正文独立展示？
