---
name: math-lesson-analysis
version: MLA-v1.1
description: 深入分析 math-classroom 导出的一对一（或小班）高中/大学基础/数学竞赛（AMC、AIME、Fermat、CSMC、Euclid、COMC、CMO）多模态录课文件（MP4、元数据 ZIP、timemap、speakers、activity、音轨及补充材料），输出标准化、高信息密度、长期可比的 Markdown 学情分析报告（课堂分析.md）与配套结构化数据（课堂数据.json）。
---

# 数学课堂多模态分析 Skill（`MLA-v1.1`）

## 一、任务定位与三层数据架构

本 Skill 仅分析**当前这一节课**的录课材料，为长期学情档案与 AI 题库提供标准化 Level 1 + Level 2 底座：

- **Level 1 — 最小独立作答单元客观记录**：按每个独立小问（如 `Q1a`, `Q1b`, `Q1c`）分别记录难度 `D`、表现 `P`、提示 `H`、真懂 `U`、完成状态、四分诊断状态、精确耗时、带严重度的错误/漏洞与标准化知识点。
- **Level 2 — 单节课学情观察报告**：本课八维评分定义为**本课观察表现（Lesson Observed Performance）**，绑定已验证难度上限 `D_verified` 与覆盖领域，绝不当作学生的绝对长期能力。
- **Level 3 — 长期学生能力画像（本 Skill 不做）**：由外部 Python 脚本或独立多课汇总对话在累计 5–10 节 `课堂数据.json` 后滚动计算难度校准能力与进步曲线。
- **明确边界**：每次交付两份同名配套学生文件——`课堂分析.md`（给人读，按需可转 Word `.docx`）与 `课堂数据.json`（给程序/题库读）。**强制按第 6 步归档至 Google Drive：报告在学生根目录，JSON 在学生/json；严禁生成或转换为 Google Doc！** 教师教学反馈仅在聊天正文独立展示，绝不写入学生 `.md`/`.json` 文件。不维护跨课数据库、不输出课堂逐字稿、不虚构未观察到的信息。
- **核心原则**：**评分标准化、分问独立化、区分未学与不会、杜绝过度扣分、结构化输出。**

---

## 二、强制完整加载协议（防漏读评分标准与模板）

执行任何课堂分析前，你**必须**已完整加载本 Skill 的全部 7 份规范模块（版本标识 `MLA-v1.1`）。

- **方式 A（推荐，单链接完整加载）**：若你是通过远程 URL 调用，优先直接读取编译合集（已包含本 `SKILL.md` 与下方全部 7 份规范的完整最新内容）：
  - `https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/BUNDLE.md`
- **方式 B（模块化逐件加载 / 本地 Skill 目录）**：若在支持本地目录的环境运行，或 `BUNDLE.md` 读取失败，必须逐一读取以下全部 7 份文件，**缺一不可**：
  1. `references/math_classroom_ingest.md` — `https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/math_classroom_ingest.md`
  2. `references/difficulty_rubric.md` — `https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/difficulty_rubric.md`
  3. `references/hint_levels.md` — `https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/hint_levels.md`
  4. `references/competency_rubric.md` — `https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/competency_rubric.md`
  5. `references/evidence_standards.md` — `https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/evidence_standards.md`
  6. `references/analysis_methodology.md` — `https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/analysis_methodology.md`
  7. `references/report_template.md` — `https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/report_template.md`
- **加载失败熔断规则**：若网络或权限受限导致上述规范未能加载，**立即停止分析并列出失败 URL**，提示用户改用附件/本地导入方式；**严禁**凭记忆自造评分体系或报告格式。

---

## 三、六步标准执行流程

1. **多模态数据解析与原始时钟还原**（`references/math_classroom_ingest.md`）
   - 盘点全部上传文件（兼容新版“独立分段 `<=59` 分钟 MP4 + 元数据 ZIP”与旧版完整课程 ZIP，含 `timemap`、`speakers`、`activity.json`、独立音轨及补充材料）。
   - 统一还原**原始课堂时间轴 `HH:MM:SS`**；准确识别 `10x` 静默段（区分纸面演草 vs 停滞）、跨分段连续题目、临时截图工作区（`Ctrl+V` 贴单题、`Alt+Shift+R` 返回原题）、固定左侧栏 `Student writing: locked/allowed` 与师生笔迹归属。
2. **最小作答单元清点、独立验算与客观定级**（`references/difficulty_rubric.md`）
   - 识别本课所有数学题并**强制拆分为最小独立作答单元**（如 `Q1a`, `Q1b`, `Q1c`, `Q1d`），保留完整中/英文题干及必要图形条件；区分性质（`评估题`/`讲授例题`/`评估转讲授`/`变式验证题`）与完成状态（`COMPLETED`/`TEACHER-STOP`/`TIME-LIMIT`/`HOMEWORK`/`NOT-OBSERVED`）。
   - 独立求解并核验每小问答案、定义域、边界与充要性；区分“必需前提”与“非必需记号/工具”；按 `D1.0–D10.0`（步长 `0.5`）独立于学生水平为每个小问客观定级。
3. **逐小问多模态深度诊断**（`references/analysis_methodology.md`、`hint_levels.md`、`evidence_standards.md`）
   - 拆解每小问原始起止与阶段耗时（严格满足**结束−开始 = 总耗时 = 各互斥阶段之和**，容差 0 秒）。
   - 标注思路来源、四分诊断状态（`NOT-TAUGHT`/`KNOWLEDGE-GAP`/`APPLICATION-GAP`/`REASONING-GAP`）、实发错误（`E-*`）与潜在漏洞（`LF-*`），所有错误与漏洞**必须附严重度 `Critical / Major / Minor / Optional`**，严禁把显然成立的 `Optional` 细节当作高风险漏洞扣分。
   - 记录提示等级（`H0–H5`）、次数、效果（`E+/E~/E-`）、等待时间及是否**未测 `H1–H3` 响应**；区分偶发失误（Slip）与系统性缺陷。
4. **解耦评分、真懂核验与观察表现画像**（`references/competency_rubric.md`）
   - 为每小问评定 `P`（`0–10` 整数；`TEACHER-STOP`/`TIME-LIMIT` 标暂定 `Provisional` 或 `N/A`，绝不把截停后未算步骤判为不会；`NOT-TAUGHT` 评估转讲授单独留尝试参考分，**不拉低通用推理能力**）、真实理解 `U0–U4`（严格执行 `U1` 封顶与 `U4` 高门槛，单道常规原题做对上限 `U3`）、知识点掌握 `M0–M4`（区分 `M0(未学)` 与 `M0(学过缺失)`）。
   - 生成**本课八维观察表现评分 `C1–C8`**，逐维绑定 `D_verified` 与严格观测上限约束；**无正式证明题时 `C3` 强制标 `N/A`**；拆分元数据中的**数据完整度**与**评估置信度**。
5. **客观、非迎合的教师教学反馈**（`references/analysis_methodology.md`）
   - 提炼 **2–4 条最高杠杆改进建议**（绑定原始时间戳 + 证据 + 可直接替换的话术/动作）与 1–2 条有硬证据的有效动作；**仅在聊天正文展示**，绝不写入学生 `.md`/`.json`。
6. **双文件交付、12 项一致性自检与强制 Google Drive 归档**（`references/report_template.md`）
   - 执行单点详述、全篇引用（Zero Duplication）纪律与 12 项内部一致性自检（时间算术、分问聚合、难度封顶、证据零矛盾、MD↔JSON 数值一致）。
   - 生成可下载/可一键复制的纯 UTF-8 **`<学生姓名>_YYYY-MM-DD_课堂分析.md`**（若用户明确要求 Word 则提供 `.docx`）与 **`<学生姓名>_YYYY-MM-DD_课堂数据.json`**。**严禁生成或导出 Google Doc！**
   - 按 `references/report_template.md` 第 1 节主动执行 Drive 归档：报告 → `My Drive/Math Student Analysis/<学生姓名>/`，JSON → `My Drive/Math Student Analysis/<学生姓名>/json/`（小写；不存在则创建）。核验两份原文件的实际路径及格式后再结束；失败须单独报告，并提供下载/复制兜底。

---

## 四、不可违背的硬性纪律

1. **原始时间与算术闭环**：所有时间戳与耗时一律用原始课堂时间 `HH:MM:SS`，且每小问 `起止差 = 总耗时 = 各互斥阶段之和`（0 误差）。
2. **最小单元独立化**：含多小问的大题必须逐小问独立评分（`Q1a/Q1b/...`）；大题汇总仅按明确公式参考展示，绝不替代小问记录。
3. **未学不扣推理、截停不判不会**：`NOT-TAUGHT` 与 `TEACHER-STOP`/`TIME-LIMIT`/`HOMEWORK` 必须显式隔离，严禁把未学前置或教师主动切题折算为学生能力缺陷。
4. **反过度严苛与严重度分层**：所有 `E-*`/`LF-*` 须标 `Critical/Major/Minor/Optional`；`Optional` 不扣分、不入风险榜；严禁为凑标签强行挑刺。
5. **真懂双重铁律**：口头称懂未验证严格封顶 **`U1`**；仅独立做对单道常规原题、未经原理解释/变式迁移检验的，最高封顶 **`U3`**，严禁滥发 **`U4`**。
6. **无证据即 `N/A` 与难度解耦**：未观测维度（含无正式证明题时的 `C3`）一律标 `N/A`；八维评分必须受 `D_verified` 硬封顶约束，并标明仅代表本课观察表现。
7. **拒绝 Google Doc & 零跨节重复**：输出真实 `.md`（或按需 `.docx`）与 `.json`，并强制执行学生根目录/`json` 子目录的 Drive 归档与核验；**绝不创建或转换为 Google Doc**；每个错误只在逐题诊断完整解释一次，其余章节仅引题号与代码；元数据注明 `MLA-v1.1`。
