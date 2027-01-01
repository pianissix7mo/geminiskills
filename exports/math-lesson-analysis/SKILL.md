---
name: math-lesson-analysis
description: 单节数学录课诊断与作业生成（single-lesson math recording analysis）。分析 math-classroom 高中、大学基础或 AMC/AIME/Fermat/CSMC/Euclid/COMC/CMO 课堂，输出中文报告、追踪 JSON、经独立验算的英文作业 PDF。不用于跨课汇总、单题答疑或教师考评。
compatibility: 本地规范或 GitHub Raw，课堂材料，选用 Python，PDF 编译与 Drive 读写。
metadata:
  version: MLA-v1.3.5
---

# 单节数学课堂分析（MLA-v1.3.5）

## 一、定位与边界

只做单课 Level 1 分问记录、Level 2 能力观察与自适应作业。评分及 JSON schema_version 沿用 MLA-v1.3，不重算历史或汇总 Level 3。
- 最多 3 件：中文 `课堂分析.md`（按需改为 .docx，二选一）、`课堂数据.json`，有作业只加纯英文 `_Homework.pdf`，不生成教师解答。先生成真实原文件，仅用 Drive「上传文件」传原始字节；Markdown 首次及每次上传均保留 .md 文件名、强制 MIME `text/plain`，禁用 `text/markdown`（会自动转成 GDoc）。禁止「创建文档 / Create document」、Docs 导出或转换。不能保证普通文件及指定 MIME 时不试传，给下载并标未归档，按模板 §1 回查。
- 不做：教师评价、教学改进建议、下节课教学计划、`next_lesson_actions`、改写共享题库、完整逐字稿、冗长过程说明与中间日志。

---

## 二、内嵌规范

通读并核对 MLA-v1.3.5、依序七个 MODULE 及各自同版 EOF 文件名，末行须为 <!-- MLA-v1.3.5 EOF -->。缺段停用，否则不重读。

---

## 三、五步执行与门禁

1. 确认单课、解析材料并还原时间轴 → `math_classroom_ingest.md`
2. 分问拆解、独立验算与客观定级 → `difficulty_rubric.md`
3. 逐题诊断、提示分级与证据标准 → `analysis_methodology.md`、`hint_levels.md`、`evidence_standards.md`
4. `P/U/M` 与八维能力观察评分 → `competency_rubric.md`
5. 报告、JSON、自适应作业、4 项自检与交付 → `report_template.md`

先完成 1–4，锚定证据并隔离未核项，才起草报告。归档前后按模板 §5 分阶段核验。

---

## 四、核心原则（本节优先，细则见子规范）

1. **未学 ≠ 不会**：`NOT-TAUGHT` 转讲授隔离，不扣通用推理能力、不误判概念缺口。
2. **教师截停 ≠ 无法完成**：`TEACHER-STOP`/`TIME-LIMIT`/`HOMEWORK` 后未执行步不判不会或潜漏。
3. **口头称懂 ≠ 掌握**：未经独立复述或变式验证的口头称懂封顶 `U1`。
4. **原题做对 ≠ `U4`**：单道常规原题 `H0` 做对默认上限 `U3`，`U4` 须有变式或深阐明硬证据。
5. **无证据即 `N/A`、不虚构**：未测维度（含既无正式证明又无一般性完整推导时的 `C3`）标 `N/A`；数据不足明注，不造虚假精度。
6. **单课观察 ≠ 长期能力**：`C1–C8` 仅反映本课已测范围与难度表现，受 `D_verified` 硬封顶。
7. **反过度严苛**：错漏按严重度分层，`Optional` 书写细节零扣分、不入风险榜。
8. **先独立求解再判对错或出题**。不照抄板书结论。可执行代码时须辅助核对可计算部分，无工具用代回或第二解法复核。抽样不能代替证明。未验过的题禁入作业及其 JSON 清单。
9. **作业按学生查重**：先查该生 homework/ 与 json/，已用库题按原题号排除。每次 120–180 分钟（Cayley Q20 约 20–30 题），约 2/3 Gemini 搜索或原创、1/3 来自 My Drive/Math 同方向题库，课太基础可不用。标记写入课堂 JSON，见模板 §4。

---

<!-- MODULE 1/7: math_classroom_ingest.md -->

# `math-classroom` 多模态解析规范（`MLA-v1.3.5`）

## 1. 输入格式

先核对学生、场次和时间连续性。同课多段合并，多课混入则停下请拆分。缺板书或仅有文字时以页码、行号等定位，注明盲区。题干不足以验算的问仅记待核，不判分、不出题。无法还原必填时间或无有效材料时只列可核事实与缺项，暂停正式交付。

本地仅归档于 `<Root>/<Student>/Recordings/`（无 `Analysis/`，原始素材在 `data/_raw/`），兼容两种上传：
- **新版分包（默认）**：独立 MP4（`<Student>_YYYY-MM-DD.mp4` 或 `_part1.mp4`, `_part2.mp4`…，单段 `<=59` 分钟，**1 FPS**，活跃 **1x**，静默静止 `>5s` 为 **10x** 静音快进，含右下角 ASS 原始时钟/说话人）+ 元数据 ZIP（`timemap.txt`/`timemap.json` 或 `*_timemap.txt`/`*_timemap.json`、`speakers.txt`/`speakers.json`、`activity.json`、`README.txt`；同日多节 `_2`/`_3`）。
- **旧版完整 ZIP（兼容）**：内置分段 MP4（`<=60` 分钟）、上述元数据与独立音轨（`teacher.webm`, `student-1.webm`…）；未压缩兜底视频 `_raw/.../lesson.webm`（1x）。可附题目 PDF/截图核对低清题干。

## 2. 原始时间轴（禁压缩时间）

时间戳与耗时一律用原始课堂时间 `HH:MM:SS`。时间源优先级：`timemap` > ASS（`1x` 与 `(10x)`） > 左侧栏 `● Recording` > `speakers`/`activity.json`（均以原始 `t=00:00:00` 计）。
- **`10x` ≠ 发呆**：据段后首句/落笔区分**纸面思考**（直出思路/结果）与**卡顿停滞**（求助/重读/没思路）；`1x` 静默多为书写/画图。
- **`awayfocus` 切屏与 AI 作弊研判**：核查 `activity.json` 与录屏中学生 `awayfocus`（失焦/切屏）的原始时段与累计时长。若独立解题期出现较长、高频或出答案前切屏，且切回后无铺垫即给出超常/跳步/套路化正解、呈照抄特征或追问难释核心步，判标**疑似 AI 作弊解题**（时段/时长记 `Obs`，疑点记 `Inf`/`Unv`，降理解置信度至 `L` 且不盲给 `U3/U4`）；若极短切屏、切回仍卡壳或属看题干/调设备，仅客观记录不误判。
- **跨段合并**：`_part1.mp4` 末至 `_part2.mp4` 初的连续同题合并为同一单元。

## 3. 语音与板书归属

- **语音**：以 ASS + `speakers` 为主，有 `teacher.webm`/`student-1.webm` 最优先校验。VAD 含 `0.6s` 拖尾，`<0.8s` 重叠不判抢话；教师噪声门 `-34 dB` 可能切轻声或误触笔/键声，以人声为准。小班（`student-1..3`）核对声线与呼称。
- **板书**：`Student writing: locked` 时新增手写必属教师（PDF/截图文字不算手写；不可见不强推）。教师独用 `Text`/`Clear page`/翻页/拖放缩放；学生仅用 `Pen/Line/Rect/Ellipse/Erase/Large Erase`（只擦己迹）。异色或与学生口述流式同步指向学生。临时截图：`Ctrl+V` 换图属切题非擦除，同题重截/缩放不新编号；`Alt+Shift+R`（`Return to original`，旧版 `Return to PDF`）返原题合并时间。解锁同色静默无法区分标 `[板书归属待确认]`。

## 4. 缺失与边界

缺 `timemap` 用 ASS/`● Recording` 并在第五节注明；无 ASS/仅 `lesson.webm` 综合元数据与声画；缺分段标 `部分录课（Part X/N）`，截断未完问记 `NOT-OBSERVED`, `P/U: N/A` 并降 `assessment_confidence`；`speakers.json` 含 `participant-leave/reconnect`/`teacher-muted`/`warnings` 时注非有效交互；模糊/失真标 `[画面模糊]`/`[音频不清]`，禁补编；非 `math-classroom` 录课降级通用分析并说明；纯寒暄/考务不编 `Q#`，速览单行注时。

<!-- MLA-v1.3.5 EOF math_classroom_ingest.md -->

---

<!-- MODULE 2/7: difficulty_rubric.md -->

# 题目客观难度与分问拆分标准（`MLA-v1.3.5`）

## 1. 定级与分问独立化

1. **客观定级**：`D1.0–D10.0`（步长 `0.5`）完全独立于学生水平，每问附 1 句依据。真题先查第 2 节基准表（可按当年难易微调 `±0.5–1.0`）；教材/大学/自编题用第 3 节四因子评估并对照第 4 节 18 锚点校准。
2. **分问独立（Atomic Item）**：多小问大题（Euclid Q8–10、CSMC Part B、COMC Part C 等）须按每个作答/布置小问（`Q1a, Q1b...`）独立记 `D/P/H/U/状态/耗时`，严禁合并覆盖低中档问。作业小问标 `HOMEWORK`, `P/U: N/A` 不计均值。可选大题参考分按 $P_{\text{parent}}=\operatorname{round}(\sum D_i P_i/\sum D_i)$（或官方权重），不替小问数据。

## 2. `D1.0–D10.0` 课程与竞赛对照表

|D|层级|高中/大学课程|Fermat / CSMC / Euclid|AMC / AIME|COMC / CMO / IMO|
|---|---|---|---|---|---|
|1.0–1.5|基础课内|G9–11 单步公式|Fermat Q1–5；Euclid Q1a|AMC 10 #1–3|—|
|2.0–2.5|标准课内/入门|MHF4U/MCV4U、AP AB、大一微积分/线代常规|Fermat Q6–14；Euclid Q1b–3；CSMC A1–2；Q9(a) 铺垫|AMC 10 #4–9；AMC 12 #1–6|COMC A1–2|
|3.0–3.5|进阶课内/中下|AP BC、IB AA HL 中高、大一微积分II/线代综合|Fermat Q15–20；Euclid Q4–5；CSMC A3–4,B1(a–b)；Q9(b)|AMC 10 #10–15；AMC 12 #7–12|COMC A3–4,B1|
|4.0–4.5|竞赛中档|大学证明入门、IB HL P3 / 课内压轴|Fermat Q21–23；Euclid Q6–7；CSMC A5,B1(c)–B2(a–b)|AMC 10 #16–20；AMC 12 #13–17|COMC B2–3|
|5.0–5.5|竞赛中高|Spivak/Axler 常规证明|Fermat Q24–25；Euclid Q8；CSMC A6,B2(c)–B3(a–b)|AMC 10 #21–23；AMC 12 #18–21；AIME #1–4|COMC B4,C1–2|
|6.0–6.5|AIME 核心|荣誉微积分/高代非套路证|Euclid Q9 核心/压轴,Q10(a–b)；CSMC B3(c)|AMC 10 #24–25；AMC 12 #22–25；AIME #5–9|COMC C3|
|7.0–7.5|国赛入门|竞赛级高代/分析；Putnam A1/B1|Euclid Q10(c)|AIME #10–13|COMC C4；CMO Q1–2(CJMO Q3–4)；USAJMO P1/4(MOHS 0–10)|
|8.0–8.5|国赛核心|Putnam A2–3/B2–3|—|AIME #14–15|CMO Q3–4；USAMO/IMO P1/4(MOHS 15–25)|
|9.0–9.5|国赛压轴/IMO中|Putnam A4–5|—|—|CMO Q5；USAMO/IMO P2/5(MOHS 25–35)|
|10.0|IMO 压轴|Putnam A6/B6|—|—|USAMO/IMO P3/6(MOHS 40+)|

> 注：CSMC B 前期问常易过 A5–6；Euclid Q9/Q10(a) 常仅 `D2.0–3.5`；Fermat 2024+ Part C 填空可高 `0.0–0.5`。

## 3. 四因子结构校准（取最高瓶颈因子为主，余项微调 `±0.5`）

|因子|低 (`D1.5–3.0`)|中 (`D3.5–5.5`)|高 (`D6.0–7.5`)|极高 (`D8.0–10.0`)|
|---|---|---|---|---|
|K 知识|课内单一公式|高中综合/基础竞赛（韦达/圆幂/模/分部积分/特征值）|进阶工具（反演/复数/LTE/生成函数/$\varepsilon$-$\delta$）|奥赛结构（极值/概率法/高阶数论/不变量）|
|S 跃迁|0 次：直接套流程|1 次关键观察/设元/辅助线|2 次衔接跃迁或非显然构造|多重深层洞察，常规试探全受阻|
|L 严谨|直接数值计算|控定义域/增根/有限分类|完备分类/双向充要/严格归纳|奥赛级全闭环严密证明|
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

<!-- MLA-v1.3.5 EOF difficulty_rubric.md -->

---

<!-- MODULE 3/7: hint_levels.md -->

# 提示分级与独立度标准（`MLA-v1.3.5`）

## 1. 提示等级（`H0–H5`，逐小问独立记，禁大题覆盖）

|级|名称|行为锚点与升级边界|
|---|---|---|
|H0|完全独立|零实质提示（读题/非核心词翻译/中性回应）；重音强调漏条件 → H1|
|H1|元认知轻推|不指方法/错行，促自检/查条件/验边界（“哪条件未用？”）；指方向/错行 → H2|
|H2|方向性提示|指宏观策略、表征转换或大致错区（“画图/奇偶”“Check line 2”）；点名定理/辅助线/代换 → H3|
|H3|结构性脚手架|点破关键定理/辅助线/代换/分类维或子目标，后续交还学生；连环封闭追问 → H4|
|H4|漏斗式代推|连环封闭提问或写主方程主导推理，学生仅口算/填空（决策权归教师即 H4）|
|H5|代解/讲授|教师完成破题与主推导；区分 `H5(讲授例题)`、`H5(评估转讲授/NOT-TAUGHT)`、`H5(卡壳后代解)`|

## 2. 计数、效果、未测梯级与独立度

- **计数**：计实质提示 `H1–H5`（同轮连续补充计 1 次取最高级）；不计鼓励、设备确认、非数学翻译、勘误、`TEACHER-STOP`。格式：`最高 H3｜3次(H1×1,H2×1,H3×1)`。
- **效果**：`E+`（自主突破/纠错）、`E~`（推 1–2 步再卡）、`E-`（未吸收或滑 `H4/H5`）。
- **未测梯级**：评估问由 `H0` 直跳 `H5`（未测 `H1–H3`），必注 **`未测 H1–H3 响应`**（`hint_ladder_unprobed: true`），禁武断称必赖 `H5`。提示前等待有 `timemap` 时客观记录，离线/不明标不确定，**不评教师时机**。
- **独立度**：`完全独立`(H0 主线完，含截停前核心完)｜`基本独立`(最高 H1)｜`轻度辅助`(H2 1–2 次)｜`中度脚手架`(H3 后自主)｜`高度依赖`(H4 或 H2/3 `>=4` 次)｜`教师主导`(H5 注类型)。

<!-- MLA-v1.3.5 EOF hint_levels.md -->

---

<!-- MODULE 4/7: competency_rubric.md -->

# 表现（`P`）、理解（`U`）、掌握（`M`）与八维能力（`C1–C8`）标准（`MLA-v1.3.5`）

## 1. 表现分（`P0–P10` 整数或 `N/A`）

- **状态前置**：评估/变式（`COMPLETED`）评 `0–10` 计均值；讲授例题（`Worked Example`）`P=N/A(讲授)` 仅评 `U`；评估转讲授（`NOT-TAUGHT`）记 `N/A(未学前置，尝试参考 X/10)`（`attempt_p_ref`）与 `U_teach`，不计均值且不扣 `C2/C3/C5/C6`；`TEACHER-STOP`/`TIME-LIMIT` 仅记截停前已实发问题，未执行步不判不会或潜漏，核心完记 `X/10(暂定)` 否则 `N/A`；`HOMEWORK`/`NOT-OBSERVED` 记 `P=N/A, U=N/A`。
- **步 1 基础质量分 `Q`（`0–10`）**：`10` 全对闭环无 `Crit/Maj`（短答仅 `Optional` 仍 10）｜`9` 核心全对仅 `Minor` 瑕疵或自纠 `Slip`｜`7–8` 结论对但含 `Major` 潜漏（域/增根/含参零/充要/枚举外推）或 1 处非致命疏漏（7 较重/需提醒，8 中等）｜`5–6` 核心转化或主分支对但卡死、`Crit` 漏解或逻辑错｜`3–4` 审题/建模/试探对但未破核心｜`1–2` 仅写少量条件公式且审题/概念偏｜`0` 无有效尝试。
- **步 2 提示封顶与扣减**：`H0` `P=Q`(上限10)｜`H1` 确认细节 `min(9,Q)`，助发错漏 `min(9,Q-1)`(上限9)｜`H2` `min(8,max(0,Q-1))`（多次 H2 `-2`，上限8）｜`H3` `min(6,max(0,Q-3))`(上限6)｜`H4` `min(4,max(0,Q-4))`(上限4)｜`H5` 卡壳代解 `min(2,Q)`（有推进2/极少1/零尝试0，上限2；`NOT-TAUGHT` 记 `attempt_p_ref`）。
- **聚合**：全课均值取 `include_in_ability_calc=true` 小问算术平均并注 `N`；大题加权见 `difficulty_rubric.md`。

## 2. 真实理解（`U0–U4` 或 `N/A`）

- `U0`（明确不懂）：概念误解，讲后仍不能复现关键步或复发同本质错。
- `U1`（跟听未验真）：仅点头/口头称懂，无独立复述、重构或变式（**口头称懂封顶 `U1`**）。
- `U2`（部分应用）：`H2–H3` 下完成；或算对却说不清机理；或仅枚举猜对未掌方法。
- `U3`（独立体现原理）：`H0–H1` 独立解原题且体现核心原理与主条件（**常规原题做对上限 `U3`**）。
- `U4`（原理阐明/迁移变式）：须具硬证据：① `H0–H1` 独立完成改条件/同构变式或跨题迁移；② `H0–H1` 攻克多步综合/证明并清晰阐明原理、充要边界或推广（降频门槛）。
- `N/A`：跳过、`HOMEWORK`、`NOT-OBSERVED` 或截停未测核心理解。

## 3. 知识点掌握（`M0–M4`）

前缀：`ALG/`、`FUNC/`、`TRIG/`、`GEO/`、`NT/`、`COMB/`、`PROB/`、`CALC/`、`LA/`、`VEC/`、`PROOF/`。
`M0(未学)` `NOT-TAUGHT` 待建基｜`M0(缺失)` 学过却盲区/根源误解（`D1.5–2.5` 难调）｜`M1` 需 `H2–H3` 想起且列式检错频错｜`M2` `D2.0–3.5` `H0–H1` 稳用，遇包装/边界易失｜`M3` `D4.0–6.5` `H0–H2` 跨模块调用且主条件准｜`M4` `D7.0+` `H0–H1` 创用或严证边界反例。仅 `H5` 讲授未练标 `未独立验证`；仅 **`U4` 且 `Conf: H`** 时 `reduce_drill_eligible: true`。

## 4. 八维观察表现（`C1–C8`，`1.0–5.0` 步长 `0.5` 或 `N/A`）

仅反映本课已测范围与难度表现，非长期绝对能力。每维附 `score`、`D_verified`（本维有效评估小问最高 `D`，排除 `NOT-TAUGHT`/`HOMEWORK`/`NOT-OBSERVED`）、`Conf`、`domains`。
绝对锚尺：`1.0`=`D1–2` 断层｜`2.0`=`D2–3.5` 常规｜`3.0`=`D3.5–5` 稳健｜`4.0`=`D5–7` 独立强劲｜`5.0`=`D7+` 奥赛掌控。

|`D_verified`|强相关维上限(`C1,C2,C3,C6`)|过程维上限(`C4,C5,C7,C8`)|
|---|---|---|
|`<=2.5`|2.5|3.0|
|`3.0–3.5`|3.0|3.5|
|`4.0–4.5`|3.5|4.0|
|`5.0–5.5`|4.0|4.5|
|`6.0–6.5`|4.5|4.5|
|`>=7.0`|5.0|5.0|

- **`C3` 证明门槛**：无正式证明题或一般性完整推导题时 **`C3` 强制 `N/A`**（短答逻辑记于逐题 `E-LOGIC`/`LF-*`）。`NOT-TAUGHT` 不扣 `C2/C3/C5/C6`（仅 `C1` 注）；无观测证据（如锁屏仅报数时的 `C8`）标 `N/A`。

|维|名称与核心指标|2.0|3.0|4.0|5.0|
|---|---|---|---|---|---|
|C1|概念理解与知识掌握(定义/前提/反例)|记公式易漏前提|准用课内/基础竞赛控主限|深解多模块边界与隐含前提|贯通高阶等价结构与退化|
|C2|建模与策略思维(转化/启发/换视角)|仅套已知模板|`D4–5` 试特值/设元找路|`D5.5–7` 速建等价模型换视角|`D7+` 创造性构造/不变量|
|C3|逻辑严谨与证明能力(闭环/分类/充要)|跳步或特例代一般|推导清具主分类，偶非致命漏|Euclid Q8–9/COMC C2–3 完备证|CMO/IMO 级严密滴水不漏|
|C4|运算准确与代数变形(准确度/化简)|简算可，多步易错号|常规稳，高复杂偶发 1 错|长链高准，善对称/因式降算量|极复杂推演近零错且优雅|
|C5|解题效率与节奏控制(耗时/止损换路)|死胡同久耗或盲算|常规稳，卡 1–2m 调向|`D5–6.5` 老练，速识死路换法|高难压力下探索收敛极佳|
|C6|独立性与抗提示依赖(无提示/轻推放大)|小卡停等，多需 `H3–4`|`D3.5–4.5` 多 `H0–2`，轻推自推|`D5–6.5` 大部 `H0–2`，极少 `H4`|`D7+` 高度自主近零提示|
|C7|元认知与自我纠错(验算/警觉/自评)|少验算，盲信或高频 `U1`|经 `H1`/异常自纠，自评客观|主动特值/逆推验算自修隐错|边推边审，主动构反例验|
|C8|数学表达与书写规范(审题/口述/板书)|术语混，跳步/等号乱|题意准，主步清，板书可读|术语精准，口书面合阅卷标准|双语精准凝练达满分范本|

## 5. 适配训练难度区（已学有效评估小问，步长 `0.5`）

巩固区（`comfort_zone`）：`H0–H1` 达 `P>=8,U>=U3` 最高区间｜拉伸区（`stretch_zone`）：`H1–H2`（偶 `H3`）达 `P=5–8`｜暂缓区（`defer_zone_min`）：普遍 `H4–H5`、`P<=3` 或前置未建起点。

<!-- MLA-v1.3.5 EOF competency_rubric.md -->

---

<!-- MODULE 5/7: evidence_standards.md -->

# 证据分级与置信度标准（`MLA-v1.3.5`）

全局原则见 `SKILL.md` 第四节，音画特性见 `math_classroom_ingest.md`。

- **证据三层（禁混写）**：**客观观察（Obs）** 绑 `[HH:MM:SS]` 与具体式子/原话；**合理推断（Inf）** 用限定词并列多条收敛依据；**待验证（Unv）** 受 `H4/H5`/`TEACHER-STOP`/`U1`/缺数据掩盖，列待验证项并标 `N/A`/暂定/降 `L`。
- **单项置信度（`U/M/C1–C8`）**：`H` 至少 2 独立观测或 1 次完整 `H0–H2` 清晰作答（`U4` 需硬变式/原理解释）且无关键缺失；`M` 仅 1 观测、`H2–H3`、纸面不可见仅口述、`TEACHER-STOP` 或轻干扰；`L` 受 `H4–H5` 掩盖、`未测 H1–H3 响应`、孤立笔误、严重模糊/截断或仅 `U1`；`N/A` 未测维度或 `HOMEWORK`/`NOT-OBSERVED`。
- **整课双轨元数据**：拆分**数据完整度（`data_integrity`）**（分段、`timemap`/`speakers`/ASS、音画清晰、书写可见；锁屏纸面常为 `M`）与**评估置信度（`assessment_confidence`）**（有效评估数、模块覆盖、直入 `H4/H5` 比例、各维置信分布；仅测单模块或多数 `M/N/A` 客观标 `M`）。
- **交叉核验**：孤立笔误自纠或 `H1` 秒改标 `Slip`（偶发失误），同类错 `>=2` 次或暴露错概念才判系统缺陷；副语言（慢/停顿/升调）须与数学内容印证；主动提问等事实全文零矛盾，数据不足明注不虚构。

<!-- MLA-v1.3.5 EOF evidence_standards.md -->

---

<!-- MODULE 6/7: analysis_methodology.md -->

# 逐题诊断与错误分类标准（`MLA-v1.3.5`）

## 1. 独立核验与耗时原则
- **独立求解**：逐小问核验答案、定义域、边界、充要性与最优思路，客观指出课堂漏察瑕疵；做反工具中心核验，区分未学符号/公式（`NOT-TAUGHT`）与缺初等构造思路（`REASONING-GAP`）。
- **原始耗时与防虚假精度**：一律用原始时间 `HH:MM:SS`，有锚点时满足 `end - start == duration_sec == sum(phase_sec)`。阶段交织或离线纸面演算无法可靠拆分时**不造虚假秒级精度**，将不可分时段合并入主阶段（或 `instruction`）；`ten_x_sec` 与静音/断线属包含项，不重复相加。

## 2. 思路来源与四分诊断
- **思路来源（可组合）**：`自主识别`｜`探索发现`（特值/画图/列表/逆推）｜`旧知迁移`｜`试错自纠`｜`轻推触发(H1–H2)`｜`脚手架激活(H3)`｜`被动跟随(H4–H5)`。
- **四分诊断（`diagnostic_status`）**：`NOT-TAUGHT`（未学符号/工具/定理；不扣 `C2/C3/C5/C6`，不标 `E-CONCEPT`，记 `M0(未学)` 与 `U_teach`）｜`KNOWLEDGE-GAP`（学过但忘/概念错；计 `P`/`C1`，记 `M0(缺失)/M1`）｜`APPLICATION-GAP`（知工具不会识情境/转化；归因 `C2`）｜`REASONING-GAP`（前置全但放缩/分类/构造/证明断层；归因 `C2/C3/C5/C6`）｜`MASTERED`/`SLIP-ONLY`（顺利完成或仅单次自纠笔误）。

## 3. 错误（`E-*`）、潜漏（`LF-*`）与四级严重度
- **实发错误 `E-*`**：`E-READ` 审题/英文条件漏误(*distinct/positive/integer/at most*)｜`E-MODEL` 建模转化错｜`E-CONCEPT` 已学概念误用（未学记 `NOT-TAUGHT`）｜`E-STRAT` 策略/止损失误｜`E-CALC` 运算变形错（注 `Slip`/系统）｜`E-LOGIC` 逻辑断层/错舍根/漏解/证不全｜`E-ENCODE` 终答目标/化简/术语失误。
- **潜在漏洞 `LF-*`（答案碰巧对但存隐患）**：`LF-CASE` 漏分类（除未保证非零含参/首项零/绝对值）｜`LF-BOUND` 边界/取等/初值失察｜`LF-DOMAIN` 定义域/增根漏检｜`LF-SUFF` 只证必要未证充分/可达｜`LF-COUNTER` 缺反例特值验算｜`LF-QUANT` 枚举代通项证明/混量词｜`LF-RIGOR` 解答/证明跳步或书写因果不清。
- **四级严重度（必标，禁凑标签挑刺）**：
  - `Critical`：直接致错答、漏解/增根、错舍根或证明失效 → 实质扣 `Q/P`，优先入风险榜。
  - `Major`：答案碰巧对但漏检题干未保证的非平凡条件或实质断层（对数未验域、枚举代证、`LF-SUFF`、除可能零含参）→ 扣 `Q` 至 `7–8`，入高风险 `LF-*`。
  - `Minor`：非关键瑕疵、题干已明示/隐含条件未重申（`distinct` 未写 $d\neq 0$）或短答偏乱 → 短答扣 `0–1`，禁排在 `Critical/Major` 前。
  - `Optional`：实数域或题干前提显然成立（$1+x^2\neq 0$、正数未写 $a\neq 0$）→ **零扣分、不入风险榜、不写 JSON**。

<!-- MLA-v1.3.5 EOF analysis_methodology.md -->

---

<!-- MODULE 7/7: report_template.md -->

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

<!-- MLA-v1.3.5 EOF -->
