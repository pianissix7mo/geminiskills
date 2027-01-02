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
