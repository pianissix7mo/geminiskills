---
name: math-lesson-analysis
description: 单节数学录课诊断与作业生成（single-lesson math recording analysis）。分析 math-classroom G7–10 竞赛（Gauss/Pascal/Cayley/AMC 8–10/CIMC）、高中/大学基础、Euclid（冲前25%/荣誉榜）及 Fermat/CSMC/COMC/AIME/CMO 课堂，输出中文报告、追踪 JSON、经独立验算的英文作业 PDF。不用于跨课汇总、单题答疑或教师考评。
compatibility: 本地规范或 GitHub Raw，课堂材料，选用 Python，PDF 编译与 Drive 读写。
metadata:
  version: MLA-v1.4.2
---

# 单节数学课堂分析（MLA-v1.4.2）

## 一、定位与边界

只做单课 Level 1 分问记录、Level 2 能力与独立主动性观察及四段式自适应作业。评分版本 `MLA-v1.4.2`，JSON `schema_version` 保持 `MLA-v1.4`，以新增 `rubric_version` 记录评分版本（对 `MLA-v1.3` 100% 增量向下兼容，不删改既有键名，不重算历史或汇总 Level 3）。
- 最多 3 件：中文 `课堂分析.md`（按需改为 .docx，二选一）、`课堂数据.json`，有作业只加纯英文 `_Homework.pdf`，不生成教师解答或额外 `.txt`。先生成真实原文件，仅用 Drive「上传文件」传原始字节；Markdown 首次及每次上传均保留 .md 文件名、强制 MIME `text/plain`，禁用 `text/markdown`（会自动转成 GDoc）。禁止「创建文档 / Create document」、Docs 导出或转换。不能保证普通文件及指定 MIME 时不试传，给下载并标未归档，按模板 §1 回查。
- 不做：教师评价、教学改进建议、下节课教学计划、`next_lesson_actions`、人格/态度标签、改写共享题库、完整逐字稿、冗长过程说明与中间日志。

---

## 二、内嵌规范

通读并核对 MLA-v1.4.2、依序八个 MODULE 及各自同版 EOF 文件名，末行须为 `<!-- MLA-v1.4.2 EOF -->`。缺段停用，否则不重读。

---

## 三、五步执行与门禁

1. 确认单课、解析材料、时间轴与主动性信号 → `math_classroom_ingest.md`
2. 分问拆解、4 域 50 词对齐、独立验算与客观定级 → `topic_taxonomy.md`、`difficulty_rubric.md`
3. 逐题诊断、作答格式、提示质性分级与证据标准 → `analysis_methodology.md`、`hint_levels.md`、`evidence_standards.md`
4. `P/U/M`、八维能力（`full_solution` 启 `C3`）与独立主动性评估 → `competency_rubric.md`
5. 报告、JSON、四段式作业、4 项自检与交付 → `report_template.md`

先完成 1–4，锚定证据并隔离未核项，才起草报告。归档前后按模板 §5 分阶段核验。

---

## 四、核心原则（本节优先，细则见子规范）

1. **未学 ≠ 不会**：`NOT-TAUGHT` 转讲授隔离，不扣通用推理能力、不误判概念缺口。
2. **教师截停 ≠ 无法完成**：`TEACHER-STOP`/`TIME-LIMIT`/`HOMEWORK` 后未执行步不判不会或潜漏。
3. **口头称懂 ≠ 掌握**：未经独立复述或变式验证的口头称懂封顶 `U1`。
4. **原题做对 ≠ `U4`，同构模仿 ≠ 独立迁移**：常规原题 `H0` 上限 `U3`；紧随同构例题标 `cued_mimicry: true`（置信封顶 `M`）；`U4` 需变式、跨表征或深阐明硬证据。
5. **无证据即 `N/A`、不虚构**：未测维度（含全课仅 `short_answer`、无 `full_solution`/`formal_proof` 时的 `C3`）标 `N/A`，不造虚假精度。
6. **`C1–C8` 受逐维已达成的 `D_verified` 硬封顶（失败高难尝试不抬上限）；主动性正交独立**：`Proactivity` 豁免难度封顶且覆盖讲授期；窗口受限标 `opportunity_constrained` 降置信；探究/定位提问不降 `C6`；禁贴人格/态度标签。
7. **提示重质、分格式严谨与反过度严苛**：`H1(CALC-RESCUE)` 不压独立度；`H3(CRUX)` 限 `P<=5` 且不抬 `C2/C6` 上限；按每小问实际要求分轨判严谨，不按题号；H 仅记实际提示；P 按终答质量与提示计分，初错与修正状态分记，`Optional` 零扣分；自纠与生产性失败不降 `U`。
8. **先独立求解再判对错或出题**：不照抄板书；可算部分用 Python 或代回/二解核对，抽样不代证明；作业须过独立验算与 Anti-Cheese，未验禁入卷及 JSON。
9. **词表对齐、学生查重与四段式作业**：按 `topic_taxonomy.md` 标 `domain/main_topic/aux_topics`（仅课级允许 MIXED/null，细点留 `kps`）；先查该生 `homework/` 与 `json/` 排已用库题；按赛道配 120–180 分钟（约 1/3 查 `My Drive/Math` 题库 `D>=4.5` 双通道，2/3 按真题 > 变式改编 > 原创补齐，基础课可不用库），含去标签交叉区，学生卷零泄密，见模板 §4。

---

<!-- MODULE 1/8: math_classroom_ingest.md -->

# `math-classroom` 多模态解析规范（`MLA-v1.4.2`）

## 1. 输入格式

先核对学生、场次和时间连续性。同课多段合并，多课混入则停下请拆分。缺板书或仅有文字时以页码、行号等定位，注明盲区。题干不足以验算的问仅记待核，不判分、不出题。无法还原必填时间或无有效材料时只列可核事实与缺项，暂停正式交付。

本地仅归档于 `<Root>/<Student>/Recordings/`（无 `Analysis/`，原始素材在 `data/_raw/`），兼容两种上传：
- **新版分包（默认）**：独立 MP4（`<Student>_YYYY-MM-DD.mp4` 或 `_part1.mp4`, `_part2.mp4`…，单段 `<=59` 分钟，**1 FPS**，活跃 **1x**，静默静止 `>5s` 为 **10x** 静音快进，含右下角 ASS 原始时钟/说话人）+ 元数据 ZIP（`timemap.txt`/`timemap.json` 或 `*_timemap.txt`/`*_timemap.json`、`speakers.txt`/`speakers.json`、`activity.json`、`README.txt`；同日多节 `_2`/`_3`）。
- **旧版完整 ZIP（兼容）**：内置分段 MP4（`<=60` 分钟）、上述元数据与独立音轨（`teacher.webm`, `student-1.webm`…）；未压缩兜底视频 `_raw/.../lesson.webm`（1x）。可附题目 PDF/截图核对低清题干。

## 2. 原始时间轴（禁压缩时间）

时间戳与耗时一律用原始课堂时间 `HH:MM:SS`。时间源优先级：`timemap` > ASS（`1x` 与 `(10x)`） > 左侧栏 `● Recording` > `speakers`/`activity.json`（均以原始 `t=00:00:00` 计）。
- **`10x` ≠ 发呆**：据段后首句/落笔区分**纸面思考**（直出思路/结果，正向）与**卡顿停滞**（无推进、求助/重读/没思路）；`1x` 静默多为书写/画图。
- **`awayfocus` 三级研判**：核查 `activity.json` 与录屏中失焦/切屏的原始时段与累计时长：① **无害短失焦**（极短、看题干/调设备）仅客观记录不误判；② **卡壳回避信号**（卡顿期反复切屏、切回无推进）记 `Obs` 供主动性参考，不判作弊；③ **疑似 AI 作弊解题**（长时/高频或出答案前切屏，切回无铺垫直出超常/跳步/照抄正解且追问难释）时段/时长记 `Obs`，疑点记 `Inf`/`Unv`，降理解置信至 `L`，不盲给 `U3/U4` 且不计 `D_verified`。
- **跨段合并**：`_part1.mp4` 末至 `_part2.mp4` 初的连续同题合并为同一单元。

## 3. 语音与板书归属

- **语音**：以 ASS + `speakers` 为主，有 `teacher.webm`/`student-1.webm` 最优先校验。VAD 含 `0.6s` 拖尾，`<0.8s` 重叠不判抢话；教师噪声门 `-34 dB` 可能切轻声或误触笔/键声，以人声为准。区分有效发言（复述/猜想/推导/追问/自纠）与孤立附和（“嗯/ok/懂了”→ `U1`）。小班（`student-1..3`）核对声线与呼称。
- **板书**：`Student writing: locked` 时新增手写必属教师（PDF/截图文字不算手写；不可见不强推，不因此扣 `C3`/`C8` 或压主动性）。教师独用 `Text`/`Clear page`/翻页/拖放缩放；学生仅用 `Pen/Line/Rect/Ellipse/Erase/Large Erase`（只擦己迹）。异色或与学生口述流式同步指向学生。临时截图：`Ctrl+V` 换图属切题非擦除，同题重截/缩放不新编号；`Alt+Shift+R`（`Return to original`，旧版 `Return to PDF`）返原题合并时间。解锁同色静默无法区分标 `[板书归属待确认]`。

## 4. 缺失、主动性信号与受限窗口

- **缺失边界**：缺 `timemap` 用 ASS/`● Recording` 并在第五节注明；无 ASS/仅 `lesson.webm` 综合元数据与声画；缺分段标 `部分录课（Part X/N）`，截断未完问记 `NOT-OBSERVED`, `P/U: N/A` 并降 `assessment_confidence`；`speakers.json` 含 `participant-leave/reconnect`/`teacher-muted`/`warnings` 时注非有效交互；模糊/失真标 `[画面模糊]`/`[音频不清]`，禁补编；非 `math-classroom` 录课降级通用分析并说明；纯寒暄/考务不编 `Q#`，速览单行注时。
- **主动性多模态抓点（绑 `[HH:MM:SS]`，评分见 `competency_rubric.md` §6）**：① 切题首 10–30s/`10x` 后起手破冰动作；② `Worked Example`/`NOT-TAUGHT`/复盘期主动追问或预测；③ 卡点求助结构（先亮已试思路的定位型 vs 零尝试伸手型 vs `awayfocus` 回避）；④ 解锁执笔表达、追问多解/推广或试探压轴铺垫问。
- **交互窗口受限（`opportunity_constrained`）**：若 `teacher_talk_ratio >= 0.75`、连续直入 `H4/H5` 或持续 `Student writing: locked` 遮蔽离线思考，标 `opportunity_constrained: true` 并写客观 `constraint_reason`（仅用于置信校准，不评价教师节奏）。

<!-- MLA-v1.4.2 EOF math_classroom_ingest.md -->

---

<!-- MODULE 2/8: topic_taxonomy.md -->

# MathQA 题库标准分类字典（`MLA-v1.4.2`）

来源：`MathQA_Final_14642.sqlite`（`questions` 与 `question_topics`，14,642 题，14,642 `primary` + 30,521 `secondary`，难度 `4.5–8.5`；同名 `MathQA_Final_14642.csv` 为兜底只读副本）。

## 1. 铁律与 `kps` 分离
- **精确匹配**：所有课堂原子问与作业题的 `domain`（`ALG|GEO|NT|COMB`）、`main_topic`（须归属该 `domain`）、`aux_topics`（0–N 个，允许跨 Domain）**须逐字使用下表 4 域 50 词（含顿号）**，禁自造同义词。仅课级可 MIXED/null（见模板 §3）；原子问/作业仍严格四域50词。
- **`kps` 分离与兼容**：细粒度公式/技巧写入 `kps`（可沿用 `ALG/`、`FUNC/`、`TRIG/`、`PROOF/` 等前缀），不混入 `main_topic`/`aux_topics`；历史 `MLA-v1.3` JSON 只读兼容，无需重写。

## 2. 四 Domain / 50 标准 Topic 精确词表

- **`ALG`（14）**：`不等式与最值`｜`多项式与根`｜`函数方程与函数不等式`｜`数列、递推与级数`｜`方程与方程组`｜`三角函数与恒等式`｜`复数与单位根`｜`线性代数与代数结构`｜`代数式、指数与对数`｜`函数性质与迭代`｜`积分与积分不等式`｜`实分析、测度与拓扑`｜`微分、最值与微分方程`｜`极限、数列与级数`
- **`GEO`（12）**：`圆与共圆`｜`三角形的心与特殊线`｜`立体几何`｜`四边形、多边形与凸几何`｜`三角形、角度与长度`｜`切线、相切与圆幂`｜`几何变换与构造`｜`几何不等式与最值`｜`坐标、向量与圆锥曲线`｜`共线、共点与轨迹`｜`面积与割补`｜`相似、全等与比例`
- **`NT`（9）**：`整除、最大公因数与赋值`｜`同余、剩余与阶`｜`整数方程`｜`数列、多项式与数论构造`｜`数论函数与因数`｜`数位与进制`｜`质数与因数分解`｜`取整、有理数与逼近`｜`完全幂与整数表示`
- **`COMB`（15）**：`图论与网络`｜`棋盘、网格与铺砌`｜`计数、容斥与双计数`｜`组合几何`｜`极值与构造`｜`不变量与操作过程`｜`博弈、策略与公平分配`｜`离散、条件与组合概率`｜`染色与抽屉原理`｜`集合、逻辑与离散结构`｜`排列、分组与分配`｜`期望、方差与随机变量`｜`递推、生成函数与恒等式`｜`几何概率与连续分布`｜`随机游走与随机过程`

## 3. 易混淆 Topic 界定
- **数列/递推四分**：代数通项求和→`ALG/数列、递推与级数`；极限收敛→`ALG/极限、数列与级数`；整除同余素因子→`NT/数列、多项式与数论构造`；组合计数递推/母函数→`COMB/递推、生成函数与恒等式`。
- **最值三分**：代数不等式→`ALG/不等式与最值`；几何最值→`GEO/几何不等式与最值`；离散极值构造→`COMB/极值与构造`。
- **方程与几何二分**：实/复方程→`ALG/方程与方程组` vs 丢番图→`NT/整数方程`；欧氏构型→`GEO/四边形、多边形与凸几何` vs 离散点集覆盖→`COMB/组合几何`。

## 4. SQLite 双通道检索（`MathQA_Final_14642.sqlite`）
- **真实库结构**：主表/视图 `questions` / `student_question_view`（`question_id` 如 `QB00004`、`domain`、`main_topic`、`aux_topics`［`；` 分隔］、`difficulty`［`4.5–8.5`］、`question_text`、`diagram_url`、`source`）；映射表 `question_topics(question_id, topic, role)`（`role IN ('primary','secondary')`）；全文索引 `question_search`（FTS5）。**库内最低难度 `4.5`，`D<=4.0` 走非库题，库内主攻 `D>=4.5`。**
- **核心巩固**：查 `questions`（`domain`+`main_topic`+`difficulty`）；对辅标远多于主标的工具型 Topic（`代数式、指数与对数`、`相似、全等与比例`、`三角形、角度与长度`、`质数与因数分解`），**须 `JOIN question_topics` 查 `role='secondary'` 扩池**，再核 `kps`、前置与去重。
- **去标签交叉辨识（`interleaved_mixed`）**：**通道 A（跨 Domain 伪装）**查 `question_topics` 中 `topic=本课 main_topic AND role='secondary'` 且 `questions.main_topic` 异域/异 Topic 的题；**通道 B（同域异策略）**选同 `domain` 相邻但方法异构的 `main_topic`。

<!-- MLA-v1.4.2 EOF topic_taxonomy.md -->

---

<!-- MODULE 3/8: difficulty_rubric.md -->

# 题目客观难度与分问拆分标准（`MLA-v1.4.2`）

## 1. 定级与分问独立化

1. **客观定级**：`D1.0–D10.0`（步长 `0.5`）完全独立于学生水平，不因提示改难度，每问附 1 句依据并标 **1–2 个主瓶颈因子**（`difficulty_bottleneck`: `K/S/L/C`）。真题先查第 2 节基准表（可按当年难易微调 `±0.5–1.0`）；教材/大学/自编题用第 3 节四因子评估并对照第 4 节 18 锚点校准。
2. **分问独立（Atomic Item）**：多小问大题（Euclid Q8–10、CIMC/CSMC Part B、COMC Part C 等）须按每个作答/布置小问（`Q1a, Q1b...`）独立记 `D/P/H/U/状态/耗时`，严禁合并覆盖低中档问。作业小问标 `HOMEWORK`, `P/U: N/A` 不计均值。可选大题参考分按 $P_{\text{parent}}=\operatorname{round}(\sum D_i P_i/\sum D_i)$（或官方权重），不替小问数据。

## 2. `D1.0–D10.0` 全赛道课程与竞赛对照表

|D|层级|高中/大学课程|G7–10 竞赛（Gauss/Pascal/Cayley/AMC 8/CIMC）|Fermat / CSMC / Euclid|AMC 10–12 / AIME / COMC / CMO / IMO|
|---|---|---|---|---|---|
|1.0–1.5|基础课内|G9–11 单步公式|Gauss Q1–18；Pascal Q1–10；AMC 8 #1–12|Fermat Q1–5；Euclid Q1a|AMC 10 #1–3|
|2.0–2.5|标准课内/入门|MHF4U/MCV4U、AP AB、大一微积分/线代常规|Gauss Q19–25；Pascal Q11–22；Cayley Q1–16；AMC 8 #13–22；CIMC A1–4|Fermat Q6–14；Euclid Q1b–3；CSMC A1–2；Q9(a) 铺垫|AMC 10 #4–9；AMC 12 #1–6；COMC A1–2|
|3.0–3.5|进阶课内/中下|AP BC、IB AA HL 中高、大一微积分II/线代综合|Pascal Q23–25；Cayley Q17–22；AMC 8 #23–25；CIMC A5–6, B1–2|Fermat Q15–20；Euclid Q4–5；CSMC A3–4, B1(a–b)；Q9(b) 过渡|AMC 10 #10–15；AMC 12 #7–12；COMC A3–4, B1|
|4.0–4.5|竞赛中档（Euclid 前 25% 核心稳拿带）|大学证明入门、IB HL P3 / 课内压轴|Cayley Q23–25；CIMC B3|Fermat Q21–23；Euclid Q6–7；CSMC A5, B1(c)–B2(a–b)|AMC 10 #16–20；AMC 12 #13–17；COMC B2–3|
|5.0–5.5|竞赛中高（Euclid 前 25% 破冰分水岭）|Spivak/Axler 常规证明|—|Fermat Q24–25；Euclid Q8；CSMC A6, B2(c)–B3(a–b)|AMC 10 #21–23；AMC 12 #18–21；AIME #1–4；COMC B4, C1–2|
|6.0–6.5|AIME 核心（Euclid 荣誉榜冲刺带）|荣誉微积分/高代非套路证|—|Euclid Q9 核心/压轴, Q10(a–b)；CSMC B3(c)|AMC 10 #24–25；AMC 12 #22–25；AIME #5–9；COMC C3|
|7.0–7.5|国赛入门|竞赛级高代/分析；Putnam A1/B1|—|Euclid Q10(c)|AIME #10–13；COMC C4；CMO Q1–2(CJMO Q3–4)；USAJMO P1/4(MOHS 0–10)|
|8.0–8.5|国赛核心|Putnam A2–3/B2–3|—|—|AIME #14–15；CMO Q3–4；USAMO/IMO P1/4(MOHS 15–25)|
|9.0–9.5|国赛压轴/IMO中|Putnam A4–5|—|—|CMO Q5；USAMO/IMO P2/5(MOHS 25–35)|
|10.0|IMO 压轴|Putnam A6/B6|—|—|USAMO/IMO P3/6(MOHS 40+)|

> 注：CSMC/CIMC B 前期问常易过 Part A 后题；Euclid Q9(a)/Q10(a) 常仅 `D2.0–3.5`，须拆问独立定级；Fermat 2024+ Part C 填空可高 `0.0–0.5`。

## 3. 四因子结构校准与格式严谨加权

取最高瓶颈因子为主，余项微调 `±0.5`，并在逐题标注 1–2 个主瓶颈（如 `D5.0 (主瓶颈: S+L)`）：
- **格式严谨校准**：同一数学问题，若按 `full_solution` 要求完整写出解方程、分类与唯一性论证，其 **`L` 因子与综合难度通常较 `short_answer`（如 Lightbulb）高 `0.5`**（例：只求数值 `D4.0`，完整证无他解 `D4.5`）。

|因子|低 (`D1.5–3.0`)|中 (`D3.5–5.5`)|高 (`D6.0–7.5`)|极高 (`D8.0–10.0`)|
|---|---|---|---|---|
|K 知识|课内单一公式|高中综合/基础竞赛（韦达/圆幂/模/分部积分/特征值）|进阶工具（反演/复数/LTE/生成函数/$\varepsilon$-$\delta$）|奥赛结构（极值/概率法/高阶数论/不变量）|
|S 跃迁|0 次：直接套流程|1 次关键观察/设元/辅助线|2 次衔接跃迁或非显然构造|多重深层洞察，常规试探全受阻|
|L 严谨|直接数值计算|控定义域/增根/有限分类/Full Solution 闭环|完备分类/双向充要/严格归纳|奥赛级全闭环严密证明|
|C 负荷|1–3 步算术代数|多步推演/中等计算|长链防错或 2–3 领域融合|极长逻辑链或高度抽象把控|

## 4. 跨领域客观难度校准锚点（18 个）

|D|领域|标定锚点题|
|---|---|---|
|1.5|代数|直线过 $(1,3),(4,9)$ 求 $y$ 截距（Fermat Q3 / G9–10）|
|2.0|微积分|求 $f(x)=\ln(3x^2+1)$ 导数与 $x=1$ 切线斜率（MCV4U / AP AB）|
|2.5|几何|半圆直径 $AB$ 上 $\angle BAC=25^\circ$ 求圆心角 $\angle BOC$（Fermat Q9）|
|3.0|线代|$3\times 3$ 实矩阵求特征多项式、特征值与特征空间基（大一线代）|
|3.5|代数|解 $\log_2(x-1)+\log_2(x+3)=5$ 并舍增根（MHF4U / AMC12 #9 / CSMC A3）|
|4.0|组合|15 球（3红5蓝7绿）不放回逐取，求红球先取完概率（AMC12 #15 / CSMC A5）|
|4.5|数论|正整数 $m+n=60,\operatorname{lcm}(m,n)=273$ 求无序对 $(m,n)$（Euclid Q6 / COMC B2）|
|5.0|几何|正方形/圆切线构型两次相似+角平分线求线段长（Fermat Q24 / AMC12 #19 / AIME #2）|
|5.5|分析|证 $f\in C[0,1],\int_0^1 f=\frac{1}{2}\Rightarrow\exists c\in(0,1),f(c)=c$（Spivak）|
|5.5|代数|实数 $a,b$ 使 $f(x)=ax+b,f(bx+a)=x$ 恒成立，求 $a+b$（Fermat Q23 / Euclid Q8）|
|6.0|数论|证无正整数 $a,b$ 使 $a^2+b+1,b^2+a+1$ 同为平方数（WLOG+夹逼，CSMC B3 / Euclid Q9 / COMC C3）|
|6.0|组合|长 $n$ 不含 `ABA`/`BAB` 的 A/B 串递推计数（AIME #7 / COMC C3）|
|6.5|几何|内切/外接圆与角平分线交点共圆/根轴求比（AIME #9 / Euclid Q10b）|
|7.0|组合|非递增正整数序列和约束充要刻画与构造证（2024 Euclid Q10c / COMC C4）|
|7.5|证明|求所有 $f:\mathbb{R}\to\mathbb{R}$ 满足非标准函数方程（CMO Q1–2 / AIME #12）|
|8.0|数论|证不定方程或素因子整除序列有无穷解/无解（Vieta Jumping/阶，CMO Q3 / IMO P1）|
|8.5|几何|复杂多圆相切/射影调和点列证共线共点（反演/帕斯卡，CMO Q4 / USAMO P4）|
|9.5|奥赛|非平凡极值构造+双计数/概率法完整证明（CMO Q5 / IMO P2/5）|

<!-- MLA-v1.4.2 EOF difficulty_rubric.md -->

---

<!-- MODULE 4/8: hint_levels.md -->

# 提示分级与独立度标准（`MLA-v1.4.2`）

## 1. 提示等级（`H0–H5`，逐小问独立记，禁大题覆盖）

|级|名称|行为锚点与升级边界|
|---|---|---|
|H0|完全独立|零实质提示（含无提示自纠、读题、非核心词翻译、中性回应）；重音强调漏条件 → H1|
|H1|元认知轻推|不指方法/错行，促自检/查条件/验边界（“哪条件未用？”“试 $n=2,3$？”）；指方向/错行 → H2（纯算术救场见 §3）|
|H2|方向性提示|指宏观策略、表征转换或大致错区（“画图/奇偶”“Check line 2”）；点名定理/辅助线/代换 → H3|
|H3|结构性脚手架|点破关键定理/辅助线/代换/分类维或子目标，后续交还学生；点破单一核心 Crux 记 `H3(CRUX)`；连环封闭追问 → H4|
|H4|漏斗式代推|连环封闭提问或写主方程主导推理，学生仅口算/填空（决策权归教师即 H4）|
|H5|代解/讲授|教师完成破题与主推导；区分 `H5(讲授例题)`、`H5(评估转讲授/NOT-TAUGHT)`、`H5(卡壳后代解)`|

## 2. 计数、效果、未测梯级与独立度

- **只依据实际给出的数学帮助定 H0–H5**，不由学生问法、次数、求助意图或延迟推定。未给线索/仅中性回应后独立完成 → H0、零次；缺音画则记未核、降置信，不虚构提示。
- **计数**：计实质提示 `H1–H5`（同轮连续补充计 1 次取最高级）；不计鼓励、设备确认、非数学翻译、勘误、`TEACHER-STOP`。格式：`最高 H3｜3次(H1×1,H2×1,H3×1)`。例题后半段交学生独立收尾可拆子任务记 `H`。
- **效果**：`E+`（自主突破/纠错）、`E~`（推 1–2 步再卡）、`E-`（未吸收或滑 `H4/H5`）。
- **未测梯级**：评估问由 `H0` 直跳 `H3(CRUX)/H4/H5`（未测 `H1–H3`），必注 **`未测 H1–H3 响应`**（`hint_ladder_unprobed: true`），降 `C6` 置信至 `M/L`，禁武断称重度依赖。等待时间有 `timemap` 客观记录，离线标不确定，**不评教师时机**。
- **独立度**：`完全独立`(H0 主线完，含截停前核心完)｜`基本独立`(最高 H1)｜`轻度辅助`(H2 1–2 次)｜`中度脚手架`(H3 后自主)｜`高度依赖`(H4 或 H2/3 `>=4` 次)｜`教师主导`(H5 注类型)。

## 3. 质性修正与提问区分（重质不重字数）

- **`H1(CALC-RESCUE)`**：策略与逻辑全对、仅纯算术/抄写 Slip 被顺口指出 → 仍记 `H1` + `hint_qualifier: "CALC-RESCUE"` + `E-CALC(Slip)`，不升 `H2`、不降 `C6`、不阻 `D_verified`（`P` 上限 `9`）。
- **`H3(CRUX)`**：题眼集中于单一构造/代换/不变量，教师简短点破该 Crux → 记 `hint_qualifier: "CRUX"`、`crux_hint_given: true`，**`P` 上限收紧至 `5`**，且**不得用于抬高 `C2/C6` 的 `D_verified` 上限**（多难点仅点常规局部工具仍为普通 `H3` 上限 `6`）。
- **提问多 ≠ 依赖高**：先亮已推步骤并定位疑点或问边界/反例/多解（探究/定位型），仅获中性回应为 `H0`，实际元认知轻推为 `H1`；提问本身**不降 `C6` 且计为主动性正向证据**。零尝试问“怎么做”只记录求助品质；实际获方向/脚手架/代推时才据 §1 内容定级。

<!-- MLA-v1.4.2 EOF hint_levels.md -->

---

<!-- MODULE 5/8: competency_rubric.md -->

# 表现（`P`）、理解（`U`）、掌握（`M`）、能力（`C1–C8`）与主动性（`Proactivity`）标准（`MLA-v1.4.2`）

## 1. 表现分（`P0–P10` 整数或 `N/A`）

- **状态前置**：评估/变式（`COMPLETED`）评 `0–10` 计均值；讲授例题（`Worked Example`）`P=N/A(讲授)` 仅评 `U`；评估转讲授（`NOT-TAUGHT`）记 `N/A(未学前置，尝试参考 X/10)`（`attempt_p_ref`）与 `U_teach`，不计均值且不扣 `C2/C3/C5/C6`；`TEACHER-STOP`/`TIME-LIMIT` 仅记截停前已实发问题，核心完记 `X/10(暂定)` 否则 `N/A`；`HOMEWORK`/`NOT-OBSERVED` 记 `P/U: N/A`。
- **步 1 终答基础质量 `Q`（`0–10`）**：`10` 全对闭环无 `Crit/Maj`（短答仅 `Optional` 仍 10）｜`9` 核心全对仅 `Minor` 或自纠 `Slip`｜`7–8` 结论对但含 `Major` 潜漏（域/增根/含参零/充要/枚举外推或 `full_solution` 缺关键步/小数近似）｜`5–6` 核心转化或主分支对但卡死、`Crit` 漏解/逻辑错｜`3–4` 审题建模试探对但未破核心｜`1–2` 仅写少量条件公式且方向偏｜`0` 无有效尝试。
- **初答与终答分记**：Q 看截至观察结束的学生实际终答（不得以老师代写当独立完成）。初答实错按当时严重度留痕；学生实证自修（含提示后自修）标 `errors[].resolved: true` 并附证据，实际促成修正的提示记 `resolution_hint`（H0 自查、H1–H5 实际帮助；不明或未修正 null）；未证实修正标 false。已修正实错不重复扣 Q；终答仍有的潜漏才记 `latent_flaws`。终答仍漏解不可因教师正确答案抬 Q；实证补正后才按实际终答评 Q，再扣提示。
- **步 2 提示封顶与扣减**：`H0` `P=Q`(上限10)｜`H1` 确认细节或 `H1(CALC-RESCUE)` `min(9,Q)`，促使学生补正实质错漏 `min(9,max(0,Q-1))`(上限9)｜`H2` `min(8,max(0,Q-1))`（多次 `-2`，上限8）｜普通 `H3` `min(6,max(0,Q-3))`(上限6)，**`H3(CRUX)` 收紧上限 `5`**（`min(5,max(0,Q-3))`）｜`H4` `min(4,max(0,Q-4))`(上限4)｜`H5` 卡壳代解 `min(2,Q)`（上限2；`NOT-TAUGHT` 记 `attempt_p_ref`）。数值 P 须对应 `quality_q`（最终 Q；P=N/A 为 null）。初答漏解但经 H1 自行补全，终答完整 Q10→P9；轻推后仍漏解 Q5–6，P<=6。均值取 `include_in_ability_calc=true` 算术平均并注 `N`。

## 2. 真实理解（`U0–U4` 或 `N/A`）

- `U0` 概念误解，讲后仍不能复现关键步或复发同本质错；`U1` 仅点头/口头称懂未验真（**口头称懂封顶 `U1`**）；`U2` `H2–H3` 下完成或算对说不清机理/仅枚举猜对；`U3` `H0–H1` 独立解原题且体现核心原理（**常规原题上限 `U3`**；`cued_mimicry: true` 可记 `U3` 但置信封顶 `M`）；`U4` 须具硬证据：① `H0–H1` 完成改条件/结构变式或跨题迁移；② **主动跨表征转换（代数↔几何↔组合）或阐明多解优劣与适用边界**；③ `H0–H1` 攻克多步综合/证明并深阐原理、边界或推广。`试错自纠` 与 `探索试错(生产性失败)` **不降 `U`**。跳过/`HOMEWORK`/`NOT-OBSERVED` 记 `N/A`。

## 3. 知识点掌握（`M0–M4`）

标准 `domain/main_topic/aux_topics` 对齐 `topic_taxonomy.md`，细点 `kps` 可沿用 `ALG/`、`FUNC/`、`TRIG/`、`GEO/`、`NT/`、`COMB/`、`PROB/`、`CALC/`、`LA/`、`VEC/`、`PROOF/` 前缀：
`M0(未学)` `NOT-TAUGHT` 待建基｜`M0(缺失)` 学过却盲区/根源误解｜`M1` 需 `H2–H3` 想起且频错｜`M2` `D2.0–3.5` `H0–H1` 稳用，遇包装/边界易失｜`M3` `D4.0–6.5` `H0–H2` 跨模块调用且主条件准｜`M4` `D7.0+` `H0–H1` 创用或严证边界反例。仅 `H5` 讲授未练标 `未独立验证`；仅 **`U4` 且 `Conf: H`** 时 `reduce_drill_eligible: true`。

## 4. 八维观察表现（`C1–C8`，`1.0–5.0` 步长 `0.5` 或 `N/A`）

仅反映本课已测范围与难度，非长期绝对能力。每维附 `score`、`D_verified`（逐维有效评估默认 P>=7 且具该维独立实质达成硬证据才计 D；失败只诊断。仅 C4/C8 可在 P>=5 且独立完成高负荷正确推演/规范全解局部时据实计 D，禁跨维借分。排 `NOT-TAUGHT`/`HOMEWORK`/`NOT-OBSERVED`/疑似 AI 外援；**仅靠 `H3(CRUX)`/`H4`/`H5` 或未脱模仿的 `cued_mimicry` 题不得抬高 `C2/C6` 上限**）、`Conf`、`domains` 与 `d_verified_evidence`（支持最高已验证 D 的真实 item_id 及具体独立达成证据）。无达成证据时 D_verified/score 为 null、证据数组空，仍保留定性失败观察。
绝对锚尺：`1.0`=`D1–2` 断层｜`2.0`=`D2–3.5` 常规｜`3.0`=`D3.5–5` 稳健｜`4.0`=`D5–7` 独立强劲｜`5.0`=`D7+` 奥赛掌控。

|`D_verified`|强相关维上限(`C1,C2,C3,C6`)|过程维上限(`C4,C5,C7,C8`)|
|---|---|---|
|`<=2.5`|2.5|3.0|
|`3.0–3.5`|3.0|3.5|
|`4.0–4.5`|3.5|4.0|
|`5.0–5.5`|4.0|4.5|
|`6.0–6.5`|4.5|4.5|
|`>=7.0`|5.0|5.0|

- **`C3` 分轨门槛**：含有效评估的 **`full_solution`** 或 **`formal_proof`**（按每个小问实际要求，见 analysis_methodology.md）即须诊断 `C3`；缺达成证据时数值可 N/A，保留事实；全课仅 `short_answer`（含 Lightbulb）时 **`C3` 强制 `N/A`**。`NOT-TAUGHT` 不扣 `C2/C3/C5/C6`；无观测证据标 `N/A`。

|维|名称与核心指标|2.0|3.0|4.0|5.0|
|---|---|---|---|---|---|
|C1|概念理解与知识掌握|记公式易漏前提|准用课内/基础竞赛控主限|深解多模块边界与隐含前提|贯通高阶等价结构与退化|
|C2|建模与策略思维|仅套已知模板|`D4–5` 试特值/设元找路|`D5.5–7` 速建等价模型换视角|`D7+` 创造性构造/不变量|
|C3|逻辑严谨与证明能力|跳步或特例代一般|Euclid Q5–7/CIMC B 全解主步与分类清|Euclid Q8–9/COMC C1–3 完备解答/证明|Euclid Q10/CMO/IMO 严密滴水不漏|
|C4|运算准确与代数变形|简算可，多步易错号|常规稳，高复杂偶发 1 错|长链高准，善对称/因式降算量|极复杂推演近零错且优雅|
|C5|解题效率与节奏控制|死胡同久耗或盲算|常规稳，卡 1–2m 调向|`D5–6.5` 老练，速识死路换法|高难压力下探索收敛极佳|
|C6|独立性与抗提示依赖|小卡停等，多需 `H3–4`|`D3.5–4.5` 多 `H0–2`，轻推自推|`D5–6.5` 大部 `H0–2`，极少 `H4`|`D7+` 高度自主近零提示|
|C7|元认知与自我纠错|少验算，盲信或高频 `U1`|经 `H1`/异常自纠，自评客观|主动特值/逆推验算自修隐错|边推边审，主动构反例验|
|C8|数学表达与书写规范|术语混，跳步/等号乱|题意准，主步清，精确值可读|术语精准，Full Solution 合阅卷标准|双语精准凝练达满分范本|

## 5. 适配训练难度区（已学有效评估小问，步长 `0.5`）

巩固区（`comfort_zone`）：`H0–H1` 达 `P>=8,U>=U3` 最高区间｜拉伸区（`stretch_zone`）：`H1–H2`（偶 `H3`）达 `P=5–8`｜暂缓区（`defer_zone_min`）：普遍 `H4–H5`、`P<=3` 或前置未建起点。

## 6. 学习主动性与探究能动性（`Proactivity`，`1.0–5.0` 步长 `0.5` 或 `N/A`，正交行为维）

评估课堂**认知主导权与主动探究行为**，**严格豁免 `D_verified` 难度封顶**且**覆盖 `Worked Example` 与 `NOT-TAUGHT` 讲授期**；观测四柱（起手破冰、讲授求真、求助品质、表达延伸）抓点见 `math_classroom_ingest.md` §4。
- **三条铁律**：① `opportunity_constrained: true` 时置信封顶 `M`（极受限标 `L`/`N/A`），不把高师主导/锁屏/纸面静思判低主动性，亦不评教师；② 探究/定位型提问为主动性加分，绝不扣 `C6`；③ **只记客观行为与 `[HH:MM:SS]`，禁贴“态度不端/懒惰/敷衍/性格内向”等人格标签**。

|分值|可观测行为锚点|
|---|---|
|`1.0–1.5`|高度被动：切题多静等或速喊不会；讲授沉默/敷衍 `U1`；卡点停摆或无故切屏回避，无主动动笔/追问|
|`2.0–2.5`|依赖推进：常规题可配合执行，稍陌生即停等提示；极少追问原理或边界，多需催促才写完整过程|
|`3.0–3.5`|稳健配合：多数题主动起手尝试，卡壳能说大致困惑；偶有主动确认细节，较少深挖原理或挑战延伸问|
|`4.0–4.5`|积极主动：陌生题立画图/试特值破冰，卡壳呈定位型求助，讲授期主动追问关键步或边界，乐啃压轴铺垫问|
|`5.0`|高度能动：全课持续主导思考，主动挑战假设、提替代解法/反例或举一反三，卡壳能独立切换思路并高效发问|

<!-- MLA-v1.4.2 EOF competency_rubric.md -->

---

<!-- MODULE 6/8: evidence_standards.md -->

# 证据分级与置信度标准（`MLA-v1.4.2`）

全局原则见 `SKILL.md` 第四节，音画与窗口特性见 `math_classroom_ingest.md`。

- **证据三层（禁混写）**：**客观观察（Obs）** 绑 `[HH:MM:SS]` 与式子/原话；**合理推断（Inf）** 用限定词并列多条收敛依据；**待验证（Unv）** 受 `H4/H5`/`TEACHER-STOP`/`U1`/`cued_mimicry`/缺数据掩盖，列待验证项并降置信或标 `N/A`。
- **单项置信度（`U/M/C1–C8/Proactivity`）**：`H` 至少 2 独立观测或 1 次完整 `H0–H2` 清晰作答（`U4` 需硬变式/跨表征/深阐明）且无关键缺失；`M` 仅 1 观测、`H2–H3`、纸面不可见仅口述、`TEACHER-STOP`、`cued_mimicry` 或 `opportunity_constrained`；`L` 受 `H4–H5` 掩盖、`未测 H1–H3 响应`、孤立笔误、严重截断/缺交互窗或仅 `U1`；`N/A` 未测、`HOMEWORK` 或 `NOT-OBSERVED`。
- **强制降档**：`cued_mimicry: true` → 理解置信封顶 `M` 且不单凭抬 `D_verified`；`opportunity_constrained: true` → `Proactivity` 置信封顶 `M`（极受限标 `L`/`N/A`）；缺视频/白板 → `C8` 与执笔主动性封顶 `M/L`。
- **整课双轨元数据**：拆分**数据完整度（`data_integrity`）**与**评估置信度（`assessment_confidence`）**（锁屏纸面或仅测单模块常客观标 `M`）。
- **交叉核验与 `Base-Zone Leakage`**：孤立笔误自纠或 `H1(CALC-RESCUE)` 标 `Slip`（偶发失误），同类错 `>=2` 次或暴露错概念才判系统缺陷；若同一课**保分带（`D<=4.0`）跨题累计 `>=2` 处实发失误**（不同题的 `E-CALC`/`E-READ`/`E-ENCODE`/`LF-DOMAIN`；实证 H0 自查纠正即 `resolved:true,resolution_hint:"H0"` 的初错不计失血，但仍入 errors/error_summary；H1+ 促成修正、未修正或不能确认自主修正仍按原条件；LF-DOMAIN 须是终答实质隐患），标 **`Base-Zone Leakage`**（`summary.base_zone_leakage: true`）。严禁将高师主导、锁屏或纸面静思臆测为低主动性/人格态度问题；全文零内部矛盾。
- **作业 Anti-Cheese 校验**：全部作业题须独立求解、可算部分 Python 验算（抽样不代证明），并核查无绕开目标考点的意外暴力/特值秒杀捷径（非刻意多解则改参或换题）。

<!-- MLA-v1.4.2 EOF evidence_standards.md -->

---

<!-- MODULE 7/8: analysis_methodology.md -->

# 逐题诊断、作答格式与错误分类标准（`MLA-v1.4.2`）

## 1. 独立核验、作答格式与耗时原则
- **独立求解与词表**：逐小问核验答案、定义域、边界、充要性与最优思路，客观指出题面/板书瑕疵（不归咎学生）；做反工具中心核验，区分 `NOT-TAUGHT` 与 `REASONING-GAP`。每问按 `topic_taxonomy.md` 精确标 `domain/main_topic/aux_topics`，细点留 `kps`。
- **作答格式（`response_format`）逐小问确定**：优先课堂明确的训练要求；真题默认核该小问原卷官方标识（如 Euclid Lightbulb → `short_answer`，Full Solution → `full_solution`）；题意明确要求证明普遍命题时为 `formal_proof`，不是所有求值/计数/求解全解题都属证明。禁止仅凭题号或大题编号定格式。Gauss/Pascal/Cayley/Fermat/AMC/AIME、CIMC/CSMC A 常为短答；CIMC/CSMC B、COMC B 常为全解；COMC C/CMO 和大学题依题意。缺明确要求时保守按短答，不臆造书写门槛；若真实课上明确要求完整解答/证明则注明依据。
- **原始耗时与防虚假精度**：用原始 `HH:MM:SS`，有锚点时 `end - start == duration_sec == sum(phase_sec)`。不可可靠拆分时并入主阶段（或 `instruction`）；`ten_x_sec` 属包含项，不重复相加。

## 2. 思路来源、模仿风险与六分诊断
- **思路来源（可组合）**：`自主识别(Cold)`｜`同构模仿(Cued)`｜`探索发现`（特值/画图/列表/逆推）｜`探索试错(生产性失败)`（初始猜想失败却借此发现真实约束推进正解，正向不负扣）｜`旧知迁移`｜`试错自纠`｜`轻推触发(H1–H2)`｜`脚手架激活(H3)`｜`被动跟随(H4–H5)`。紧随同构例题或同套路连续题未改结构时标 `cued_mimicry: true`。
- **六分诊断（`diagnostic_status`）**：`NOT-TAUGHT`（未学新知；不扣 `C2/C3/C5/C6`，不标 `E-CONCEPT`，记 `M0(未学)` 与 `U_teach`）｜`KNOWLEDGE-GAP`（学过却忘或概念意象与定义冲突；计 `P`/`C1`，记 `M0(缺失)/M1`）｜`APPLICATION-GAP`（知工具不会识情境/转化；归因 `C2`）｜`REASONING-GAP`（前置全但分类/构造/证明断层；归因 `C2/C3/C5/C6`）｜`MASTERED`/`SLIP-ONLY`（顺利完成或仅单次偶发笔误）。

## 3. 错误（`E-*`）、潜漏（`LF-*`）与分格式四级严重度
- **实发错误 `E-*`**：`E-READ` 审题/英文条件漏误(*distinct/positive/integer/at most/exact*)｜`E-MODEL` 建模转化错｜`E-CONCEPT` 已学概念误用（含概念意象与定义冲突）｜`E-STRAT` 策略/止损失误｜`E-CALC` 运算变形错（注 `Slip`/系统）｜`E-LOGIC` 逻辑断层/错舍根/漏解/证不全｜`E-ENCODE` 终答失范（答非所问、小数近似替精确最简值、术语/区间错）。
- **潜在漏洞 `LF-*`（答案碰巧对但存隐患）**：`LF-CASE` 漏分类｜`LF-BOUND` 边界/取等失察｜`LF-DOMAIN` 定义域/增根漏检｜`LF-SUFF` 只求必要未验充分或“Determine all…”未证无他解｜`LF-COUNTER` 缺反例验算｜`LF-QUANT` 枚举代通项/混量词｜`LF-RIGOR` 关键结论无依据直引或跳写核心步。
- **四级严重度与分格式口径（必标，禁凑标签挑刺）**：
  - `Critical`：直接致错答、漏解/增根、错舍根或证明失效 → 实质扣 `Q/P`，优先入风险榜。
  - `Major`：答案碰巧对但漏检非平凡条件或实质断层（对数未验域、枚举代证、`LF-SUFF`、除可能零含参）→ 扣 `Q` 至 `7–8`，入高风险 `LF-*`。
  - `Minor`：非关键瑕疵、题干隐含条件未重申（`distinct` 未写 $d\neq 0$）或短答偏乱 → 短答扣 `0–1`，禁排 `Critical/Major` 前。
  - `Optional`：实数域或题干前提显然成立（$1+x^2\neq 0$、正数未写 $a\neq 0$）→ **零扣分、不入风险榜、不写 JSON**。
  - **分格式校准**：`short_answer`（含 Lightbulb）只看精确结果，跳步/未写充分性论证零扣分；只记真实实错或独立证据显示的理解缺口，不因短答未写完整过程虚构 Major；**`full_solution`**（按该小问实际要求）中省略关键求解步、“Determine all…”未证无他解（`LF-SUFF`）、小数替精确最简值（`E-ENCODE`）、无依据断言关键性质（`LF-RIGOR`）均按 **`Major`** 计；`formal_proof` 对 `LF-QUANT`/`LF-SUFF`/`LF-CASE`/`LF-RIGOR` 严格按 `Major`/`Critical` 计。

<!-- MLA-v1.4.2 EOF analysis_methodology.md -->

---

<!-- MODULE 8/8: report_template.md -->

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

<!-- MLA-v1.4.2 EOF -->
