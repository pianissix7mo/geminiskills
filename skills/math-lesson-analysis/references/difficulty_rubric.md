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
