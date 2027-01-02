# 评分一致性与边界场景校准示例库（MLA-v1.4.2）

本文件提供 17 组标准化校准案例，覆盖 `MLA-v1.4.2` 全部核心规则（分问独立、未学隔离、反过度严苛、`U3/U4` 与 `cued_mimicry` 严控、教师截停、`D_verified` 硬封顶、`full_solution → C3`、`H1(CALC-RESCUE)` vs `H3(CRUX)`、`Proactivity` 正交评估与 `Base-Zone Leakage`）。

---

## 案例 1：最小独立作答单元拆分 + 难度加权汇总（防大题掩盖分问）

### 场景：某生完成 2022 Euclid Q9(a–d)
- `Q1a`（`D2.0`, `short_answer`）：零提示速算正确 → `P = 10/10`, `H0`, `U3(M)`, `COMPLETED`
- `Q1b`（`D3.5`, `full_solution`）：漏首项 `+1` → `P = 5/10`, `H2`, `U2(M)`, `COMPLETED`
- `Q1c`（`D4.5`, `full_solution`）：漏边界解 `(2,48)` → `P = 6/10`, `H2`, `U2(M)`, `COMPLETED`
- `Q1d`（`D6.5`, `formal_proof`）：卡壳后师直接代解（未测 `H1–H3`）→ `P = 1/10`, `H5(未测H1–H3)`, `U1(L)`, `COMPLETED`
- **错误评法**：把整道题合并评成 `D6.5 / 4/10 / H5 / U2`，掩盖了 `Q1a` 独立满分的事实。
- **MLA-v1.4.2 正确评定**：
  - 速览表与 JSON 拆成 4 个独立单元 `Q1a–Q1d`，各自保留独立 `(D, 格式, P, H, U, 耗时)`。
  - 若需大题参考总分，按难度加权 $\operatorname{round}\!\left(\frac{2.0\times 10 + 3.5\times 5 + 4.5\times 6 + 6.5\times 1}{2.0+3.5+4.5+6.5}\right)=4/10$，并注明 `H` 分布为 `a:H0/b:H2/c:H2/d:H5(未测H1–H3)`。

---

## 案例 2：未学前置（`NOT-TAUGHT`）评估转讲授 vs 能力不足

### 场景：前 200 个三角形数求和（`D4.5`）
- 学生独立求差分并算出 $T_{200}=20100$ 后卡住；教师引入 $\Sigma$ 符号与双写法配对消元，学生问 “What is that? The sigma? No” 明确未学过 $\Sigma$；随后教师讲完公式，学生算得终值后仅说 “Okay”。
- **错误评法**：评 `P = 2/10`, `E-CONCEPT`, `M0` 并扣减 `C2/C5/C6`，同时在综合诊断写“未主动提问”。
- **MLA-v1.4.2 正确评定**：
  - 性质/状态：`评估转讲授 / COMPLETED / NOT-TAUGHT`；`P = N/A（未学前置，尝试参考 2/10）`（JSON 记 `attempt_p_ref: 2`, `include_in_ability_calc: false`）。
  - 独立核验注明：$\Sigma$ 仅是记号，并非本题唯一前提（亦可用初等配对），故客观记录尝试阶段未突破，但**严禁以未学 $\Sigma$ 扣减 `C2/C3/C5/C6`**，不误标 `E-CONCEPT`。
  - 知识点记 `ALG/西格玛求和` = `M0(未学)`；后半段新知吸收 `U_teach = U1(L)`。
  - 主动性一致：逐题已记录学生讲授期主动追问 “What is that?”，属于 `讲授求真` 正向事实，绝不可写“未主动提问”或因此扣 `C6`。

---

## 案例 3：四级严重度分级与分格式口径（杜绝 `Optional` 充数，防 Euclid 误判）

### 场景：数列短答题组 vs Euclid Q6 Full Solution
| 现象 | 错误评法 | MLA-v1.4.2 正确分级与处理 |
|---|---|---|
| 实数域约去 $1+x^2$ 未写 $1+x^2\neq 0$ | 记 `LF-CASE` 并扣分 | **`Optional`**：实数域显然成立，**零扣分、不进风险清单** |
| 题干已给 `positive numbers`，消去 $a$ 未写 $a\neq 0$ | 记 `LF-DOMAIN` 扣分 | **`Optional`**：题干已明示正数，**零扣分、不进风险清单** |
| 短答（`short_answer`/Lightbulb）中 `distinct terms` 未明写 $d\neq 0$ | 列为全课最高风险漏洞 | **`Minor`**：题干隐含成立，短答 `Q=9–10`，**绝不排在 `Critical/Major` 前** |
| `full_solution`（Euclid Q6）中 “Determine all…” 只列出特解或用小数 `1.41` 替 $\sqrt{2}$ | 当作 `Minor` 轻描淡写 | **`Major`**：`LF-SUFF(Maj)` / `E-ENCODE(Maj)`，按 `full_solution` 口径扣 `Q` 至 `7–8` 并计入 `C3`/`C8` |
| 仅枚举 $t_1..t_5$ 外推 $t_n=n^3$ 无裂项或归纳证明 | 与 `Minor` 混排 | **`Major`（`LF-QUANT`）**：实质逻辑缺口，列入高风险 `LF-*` |
| 解对数方程算对两根但全程未验 $x+2>0$ | 给 `10/10` 放过 | **`Major`（`LF-DOMAIN`）**：题干未保证真数正，`Q=8`, `P=8/10` |

---

## 案例 4：真懂验证 `U0–U4` 与 `cued_mimicry` 严控

| 学生表现情境 | 错误评法 | MLA-v1.4.2 正确评定 | 原因 |
|---|---|---|---|
| **情境 4a**：独立算出容斥结果，但被问“为何减 77 倍数”说不清 | `U3(M)` | **`U2(M)`** | 无法阐明核心原理，只达部分应用 `U2` |
| **情境 4b**：刚讲完例题，紧接同构原题 `H0` 秒解 | `U4(H)` 且抬高 `D_verified` | **`U3(M)`, `cued_mimicry: true`** | 同构模仿置信封顶 `M`，不可单凭抬 `D_verified`，作业交叉区验真 |
| **情境 4c**：教师讲完容斥后学生说 “Super clear, got it!” 即下课 | `U2` 或 `U3` | **`U1(M)`** | 口头称懂未经验证，严格封顶 `U1` |
| **情境 4d**：跨表征转换（几何构造转代数方程）并自主完成改条件变式 | `U3` | **`U4(H)`** | 具备变式迁移 + 跨表征硬证据，`reduce_drill_eligible: true` |

---

## 案例 5：教师主动截停（`TEACHER-STOP`）与未测提示梯级

### 场景：等比分组求前三项（`D3.5`）
- 学生 `H0` 迅速算出 $r=\pm\sqrt{5}$，问 “That's the answer?”（漏看题干问前三项）；教师圈出 “first three terms” 提醒后，认为核心考点已测完即主动切入下一题。
- **MLA-v1.4.2 正确评定**：`completion_status: TEACHER-STOP`；仅记截停前已实发的 `E-ENCODE(Minor)`，截停后未执行步**不判不会或 `LF-*`**；`P = 8/10 (暂定, TEACHER-STOP)`，`U = U3(M)`。

---

## 案例 6：偶发失误（`Slip`）vs `Base-Zone Leakage`（保分带失血）

| 观测现象 | 正确归因 | 对 `C4` / `C7` / 风险榜影响 |
|---|---|---|
| **情境 6a（孤立 Slip）**：4 道 `D5.0–D6.0` 题中仅 1 处把 $4k$ 抄成 $2k$，无提示自查 10s 改回 | `E-CALC(Minor, Slip)`，不入薄弱点 | 不降 `U`、`C4` 不降档；反是 **`C7` 正向证据**，H0 自纠不计失血但初错仍入统计 |
| **情境 6b（保分带失血）**：Euclid Q2(`D2.0`) 漏读 `distinct`（`E-READ`）、Q4(`D3.5`) 算错符号（`E-CALC`）、Q5(`D3.5`) 用小数替精确根式（`E-ENCODE`） | **`Base-Zone Leakage`**（`base_zone_leakage: true`） | `D<=4.0` 跨题累计 `>=2` 处实发失误，单列“保分带稳定性失血”高风险，作业配 2–3 道辨析微题组 |

---

## 案例 7：难度解耦、`D_verified` 硬封顶与 `C3` 分轨门槛

### 场景对比
- **场景 7a（全短答数列课，`D2.5–D4.5`，均为 `short_answer`）**：`C2/C6 <= 3.5`（受 `D_verified = 4.5` 硬封顶），`C4 <= 4.0`；**`C3 = N/A`**（无 `full_solution`/`formal_proof`）。
- **场景 7b（Euclid 冲前 25% 课，含 Q5–Q7 `full_solution` 解答问，`D3.5–D4.5`）**：**须评估 `C3`**（受 `D_verified = 4.5` 上限 `3.5` 约束），核查核心求解步骤、分类完备与精确值呈现。

---

## 案例 8：数据缺失与分段截断边界处理

- 教师仅上传 `Part 1`（缺 `timemap` 与 `Part 2`），Q4b 在 `00:59:00` 未解完即截断。
- **MLA-v1.4.2 正确处理**：`data_integrity: M`、`assessment_confidence: M`；用右下角 ASS 时钟还原 Q1–Q4a 耗时并保证 `end - start == duration_sec == sum(phase_sec)`；Q4b 记 `NOT-OBSERVED`, `P: N/A`, `U: N/A`, `include_in_ability_calc: false`。

---

## 案例 9：正交主动性（`Proactivity`）豁免封顶与交互受限豁免

- **情境 9a（G8 学生做 `D2.5–D3.0` 基础竞赛题）**：`C1–C8` 依表受 `D_verified = 3.0` 封顶（`<= 3.0/3.5`）；但学生在例题期 3 次追问边界反例、每题 15s 内主动画图试特值、卡点先陈述已试思路再发问 → **`Proactivity = 4.5/5 (Conf: H)`**（严禁受 `D_verified` 压低，且定位型发问不扣 `C6`）。
- **情境 9b（高师主导/锁屏课）**：`teacher_talk_ratio = 0.81` 且全程 `Student writing: locked` → 标 `opportunity_constrained: true`，`Proactivity` 置信封顶 `M`（若几乎无互动窗标 `L` 或 `N/A`），**严禁贴“态度敷衍/被动/性格内向”标签，亦不评价教师节奏**。

---

## 案例 10：`H1(CALC-RESCUE)` vs `H3(CRUX)` 质性定级

- **情境 10a（`H1(CALC-RESCUE)`）**：Euclid Q7(`D4.5`) 学生独立建出正确方程与分类，仅展开时把 $3\times 9$ 写成 $24$，教师顺口指出 “$3\times 9$ is $27$” → 记 `H1` + `hint_qualifier: "CALC-RESCUE"` + `E-CALC(Minor, Slip)`，**不升 `H2`、不压 `C6`、不阻 `D_verified`**，`P = 9/10`。
- **情境 10b（`H3(CRUX)`）**：Euclid Q8b(`D5.5`) 核心壁垒是作对称点 $P'$，教师仅说一句 “Try reflecting $P$ across $AB$” 随后学生独立算完 → 记 `H3` + `hint_qualifier: "CRUX"` + `crux_hint_given: true`，**`P` 上限收紧至 `5/10`**，且**该问不得用于抬高 `C2/C6` 的 `D_verified` 上限**。

---

## 案例 11：按每小问标识及实际要求定格式
- 2026 Euclid Q9(a) 求多项式，若原卷标 Full Solution，应记 `full_solution`，Q9(b) 要求证明才记 `formal_proof`。另年 Q6 的 Lightbulb 小问仍为 `short_answer`；只答正确短答且无实错，Q10、H0→P10；全短答 C3=N/A。课堂明确改作完整解答练习时注明依据。

## 案例 12：提问和实给提示解耦
- 学生没起手便问“怎么做”，老师仅说“自己试试”，学生随后独立解出，记 H0、零次及客观求助行为。若教师确实给方向“画图”才是 H2；点破决定性构造才是 H3(CRUX)。同一句求助不能推定不同等级帮助。

## 案例 13：初答漏解及终答评分
- (A) 初答漏退化分支，H1“检查所有情况”后学生自行补全并闭环：E-LOGIC Critical、resolved:true、无终答 LF，Q10→P9。(B) 轻推后仍漏解：Critical、resolved:false、Q6→P6，不能给8或9。(C) H0 学生自行补全而非老师代写：初错仍保留、resolved:true；若完整终答且无瑕疵，Q10、P10。不能把老师的正确板书当作学生的终答。

---

## 案例 14：混合课课级汇总不污染题库分类
- 三角恒等式、圆几何、同余三类独立评估且无主域：lesson.domain=MIXED，main_topic=null，domains_tested=[ALG,GEO,NT]；每问/作业仍分别是四域50词，不可写 MIXED。只有代数但无单一主Topic可为 ALG/null。

## 案例 15：真实来源胜过强行补链接
- 已核库题无可用来源链接：external，bank_question_id=实际 QB 编号，reference=库名及编号，url=null；库改编 adapted 仍保留同ID。非库实体讲义改编写真实讲义名/页码、链接可 null。official 必有已核链接。原创三个来源字段均 null。这些仅为字段边界示例。

## 案例 16：失败高难尝试不是已验证能力
- D4.5/H0/P9 独立解决，D6/H4/P3 跟教师代推未破：失败不抬 C1–C8 验证难度。若 D5.5/P6 实际独立完成高负荷正确计算，C4 可有直接证据验证5.5，即使构造失败，其它维不借用；C8 只按真实规范解答局部证据例外。

## 案例 17：自主自纠不是失血
- 两道 D4 内小题各实错但均 H0 自行纠正：两初错留 errors/error_summary，resolved:true、resolution_hint=H0，base_zone_leakage=false。若两处分别由教师 H1 点破或未修正，才满足跨题阈值；风险榜未修正优先，初错已修注明。
