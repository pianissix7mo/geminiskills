# 证据分级与置信度标准（`MLA-v1.4.2`）

全局原则见 `SKILL.md` 第四节，音画与窗口特性见 `math_classroom_ingest.md`。

- **证据三层（禁混写）**：**客观观察（Obs）** 绑 `[HH:MM:SS]` 与式子/原话；**合理推断（Inf）** 用限定词并列多条收敛依据；**待验证（Unv）** 受 `H4/H5`/`TEACHER-STOP`/`U1`/`cued_mimicry`/缺数据掩盖，列待验证项并降置信或标 `N/A`。
- **单项置信度（`U/M/C1–C8/Proactivity`）**：`H` 至少 2 独立观测或 1 次完整 `H0–H2` 清晰作答（`U4` 需硬变式/跨表征/深阐明）且无关键缺失；`M` 仅 1 观测、`H2–H3`、纸面不可见仅口述、`TEACHER-STOP`、`cued_mimicry` 或 `opportunity_constrained`；`L` 受 `H4–H5` 掩盖、`未测 H1–H3 响应`、孤立笔误、严重截断/缺交互窗或仅 `U1`；`N/A` 未测、`HOMEWORK` 或 `NOT-OBSERVED`。
- **强制降档**：`cued_mimicry: true` → 理解置信封顶 `M` 且不单凭抬 `D_verified`；`opportunity_constrained: true` → `Proactivity` 置信封顶 `M`（极受限标 `L`/`N/A`）；缺视频/白板 → `C8` 与执笔主动性封顶 `M/L`。
- **整课双轨元数据**：拆分**数据完整度（`data_integrity`）**与**评估置信度（`assessment_confidence`）**（锁屏纸面或仅测单模块常客观标 `M`）。
- **交叉核验与 `Base-Zone Leakage`**：孤立笔误自纠或 `H1(CALC-RESCUE)` 标 `Slip`（偶发失误），同类错 `>=2` 次或暴露错概念才判系统缺陷；若同一课**保分带（`D<=4.0`）跨题累计 `>=2` 处实发失误**（不同题的 `E-CALC`/`E-READ`/`E-ENCODE`/`LF-DOMAIN`；实证 H0 自查纠正即 `resolved:true,resolution_hint:"H0"` 的初错不计失血，但仍入 errors/error_summary；H1+ 促成修正、未修正或不能确认自主修正仍按原条件；LF-DOMAIN 须是终答实质隐患），标 **`Base-Zone Leakage`**（`summary.base_zone_leakage: true`）。严禁将高师主导、锁屏或纸面静思臆测为低主动性/人格态度问题；全文零内部矛盾。
- **作业 Anti-Cheese 校验**：全部作业题须独立求解、可算部分 Python 验算（抽样不代证明），并核查无绕开目标考点的意外暴力/特值秒杀捷径（非刻意多解则改参或换题）。

<!-- MLA-v1.4.2 EOF evidence_standards.md -->
