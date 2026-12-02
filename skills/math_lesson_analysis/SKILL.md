---
name: math-lesson-analysis
version: MLA-v1.0
description: 深入分析 math-classroom 导出的一对一（或小班）高中/大学基础/数学竞赛（AMC、AIME、Fermat、CSMC、Euclid、COMC、CMO）多模态录课文件（MP4、timemap、speakers、音频及补充材料），输出标准化、高信息密度、长期可比的单一 Markdown 学情分析报告。
---

# 数学课堂多模态分析 Skill（`MLA-v1.0`）

## 一、任务定位与边界

- **唯一职责**：深入分析**当前这一节课**的录课材料，输出**一份**标准化、精炼、长期可比的 Markdown 学情分析报告（供后续由另一个独立对话汇总多份报告做长期学情追踪）。另外完成教师教学诊断，但教师个人教学改进建议、整体交互评价与有效教学动作只在聊天回复中单独展示，绝不写入归档 Markdown，也不另建文件。
- **明确不做**：不维护跨课数据库、不做多课长期趋势图、不做 Dashboard、不输出课堂逐字稿、不虚构未观察到的信息。
- **核心原则**：**深入分析、精炼输出、统一标准、长期可比。**

---

## 二、强制完整加载协议（防漏读评分标准与模板）

执行任何课堂分析前，你**必须**已完整加载本 Skill 的全部 7 份规范模块（版本标识 `MLA-v1.0`）。

- **方式 A（推荐，单链接完整加载）**：若你是通过远程 URL 调用，优先直接读取编译合集（已包含本 `SKILL.md` 与下方全部 7 份规范的完整最新内容）：
  - `https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/BUNDLE.md`
- **方式 B（模块化逐件加载 / 本地 Skill 目录）**：若在支持本地目录的环境（如 Antigravity / Gemini CLI）运行，或 `BUNDLE.md` 读取失败，必须逐一读取以下全部 7 份文件，**缺一不可**：
  1. `references/math_classroom_ingest.md` — `https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/math_classroom_ingest.md`
  2. `references/difficulty_rubric.md` — `https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/difficulty_rubric.md`
  3. `references/hint_levels.md` — `https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/hint_levels.md`
  4. `references/competency_rubric.md` — `https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/competency_rubric.md`
  5. `references/evidence_standards.md` — `https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/evidence_standards.md`
  6. `references/analysis_methodology.md` — `https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/analysis_methodology.md`
  7. `references/report_template.md` — `https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/report_template.md`
- **加载失败熔断规则**：若网络或权限受限导致上述评分标准与报告模板未能加载，**立即停止分析并明确列出未成功读取的文件 URL**，提示用户改用附件/本地导入方式；**严禁**在未读取完整细则的情况下凭记忆自造评分体系或报告格式。

---

## 三、六步标准执行流程

1. **多模态数据解析与原始时钟还原**（严格依据 `references/math_classroom_ingest.md`）
   - 盘点全部上传文件（优先解析教师从本地手动上传的完整课程 ZIP，含单/多分段 `<=60` 分钟 MP4、`timemap.txt/.json`、`speakers.txt/.json`、`activity.json`、师生独立音轨与 `README.txt`；亦兼容单传 MP4 或补充 PDF/截图）。
   - 统一还原**原始课堂时间轴 `HH:MM:SS`**；准确识别 `10x` 静默段（区分纸面演草 vs 停滞）、跨分段连续题目、临时截图工作区（`Ctrl+V` 粘贴单题后默认置于左上角，可移动/等比缩放）、固定左侧栏中的 `Student writing: locked/allowed`、工具与墨水色块及师生笔迹归属；兼容旧版顶栏、自动隐藏边栏与底栏。新题截图替换旧题及其临时板书，不等于主动擦除。
2. **全课题目清点、独立数学验算与客观定级**（严格依据 `references/difficulty_rubric.md`）
   - 识别本课涉及的**每一道数学题**（区分 `评估/练习题`、`讲授例题`、`变式验证题`），保留完整中/英文题干及必要图形条件。
   - 独立求解并核验每题答案、核心思路、定义域、边界及分类完备性；若课堂中存在未发现的数学疏漏，客观指出。
   - 按 `D1.0–D10.0`（步长 `0.5`）独立于学生水平评定题目客观难度与对应课程/竞赛层级。
3. **逐题多模态深度诊断**（严格依据 `references/analysis_methodology.md`、`references/hint_levels.md`、`references/evidence_standards.md`）
   - 拆解每题原始总耗时与阶段耗时（读题/构思/执行/核验）、学生实际路径与思路来源。
   - 精准区分实发错误（`E-READ/MODEL/CONCEPT/STRAT/CALC/LOGIC/ENCODE`）与**潜在数学思维漏洞**（`LF-CASE/BOUND/DOMAIN/SUFF/COUNTER/QUANT/RIGOR`），尤其揪出“当前答案碰巧做对但更难题必爆雷”的隐患。
   - 记录教师提示等级（`H0–H5`）、次数、效果（`E+/E~/E-`）与真实等待时间；严格区分客观观察、合理推断与待验证项，区分偶发失误（Slip）与系统性缺陷。
4. **统一标准化评分与能力画像**（严格依据 `references/competency_rubric.md`）
   - 计算逐题表现分 `P`（`0–10` 整数，讲授例题记 `N/A（讲授）`）、真实理解 `U0–U4`、知识点掌握 `M0–M4`、八维数学能力 `C1–C8`（`1.0–5.0`，步长 `0.5`，落实**难度上限约束**与 **`N/A`** 规则）及各项置信度（`H/M/L/N/A`）。
   - 推导学生当前适配训练难度（巩固区 / 拉伸区 / 暂缓区）、待验证假设与下节课针对性训练及真懂验收标准。
5. **客观、非迎合的教师教学反馈**（严格依据 `references/analysis_methodology.md`）
   - 基于师生发言比、原始等待时间、提示分布（Focusing vs Funneling）、卡点定位与真懂验证率，提炼 **2–4 条最高杠杆改进建议**，每条绑定原始时间戳、客观证据与可直接替换的提问/动作；附 1–2 条有硬证据支撑的有效教学动作。上述教师反馈仅在聊天回复中呈现，不进入学生报告；逐题提示等级、等待时间等学生评分所需的证据仍应保留。
6. **高密度 Markdown 报告生成与自检**（严格依据 `references/report_template.md`）
   - 按模板输出**唯一一份**规范命名的 Markdown 报告，完成输出前 10 项自检门，严格遵守时长对应的分析性中文字数预算与零重复压缩纪律。交付文件只含学生学情；在文件或报告代码块之外另以聊天正文展示教师反馈，不计入报告字数。Google Drive 仅由 Gemini 用于归档最终学情报告（录课 ZIP 仅存本地并手动上传）：每次完成报告后必须尝试使用当前环境授权的 Google Drive 写入/导出能力，将真实 UTF-8 `.md` 文件保存至 `My Drive/Teaching/Recordings/<学生姓名>/Analysis`；仅使用教学小号，自动创建或复用学生及其 Analysis 子文件夹（忽略大小写，不重复创建）；确认文件所在目录及链接后才报告成功，具体失败回退见报告模板。

---

## 四、不可违背的硬性纪律

1. **原始时间唯一性**：报告中所有时间戳、解题时长与等待时间一律采用原始课堂时间 `HH:MM:SS`，绝不使用压缩视频时间。
2. **反“理解错觉”铁律**：学生口头称“懂了 / OK / makes sense”但未经独立复述原理、独立重构关键步或变式题检验的，真实理解最高严格封顶 **`U1`**，严禁评 `U2–U4`。
3. **无证据即 `N/A`**：未观测到的能力维度或跳过题目一律标 **`N/A`**，绝不猜测或判低分；单次孤立笔误标 `偶发失误（Slip）`，绝不直接定性为长期缺陷。
4. **独立数学严谨性**：不得盲从课堂板书或口头结论，所有题干、公式、推导与答案必须独立核验；画面模糊或听不清处诚实标 `[画面模糊]`/`[音频不清]`，严禁编造。
5. **教师反馈去迎合**：禁止套话奉承；一切教学批评必须证据扎实、直指根因、给出当场可执行的替代方案。
6. **版本与篇幅纪律**：必须在元数据写入 `评分体系版本：MLA-v1.0`；不输出逐字稿、不复述评分细则、不跨节重复，同时绝不为了压字数而遗漏任何一道题目或高风险诊断。
