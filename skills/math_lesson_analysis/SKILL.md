---
name: math-lesson-analysis
version: MLA-v1.3
description: 分析 math-classroom 多模态数学录课（高中/大学基础/AMC/AIME/Fermat/CSMC/Euclid/COMC/CMO），输出课堂分析报告（课堂分析.md）、长期追踪数据（课堂数据.json）及经独立验算的英文自适应作业与教师解答 PDF。
---

# 数学课堂多模态分析 Skill（`MLA-v1.3 Lean`）

## 一、定位与边界

仅分析**当前单节课**，完成 Level 1（独立小问客观记录）+ Level 2（单课能力观察）数据采集并按本课证据生成作业；不重算历史记录、不生成长期报告（Level 3 外部统计）。

- **交付上限**：每课最多 4 个原文件（`课堂分析.md`[按需 `.docx`]、`课堂数据.json`，有作业时加 `_Homework.pdf`、`_Homework_Solutions.pdf`），归档至 Google Drive，**严禁 Google Docs**。
- **明确不做**：教师评价、教学改进建议、下节课教学计划、`next_lesson_actions`、中央题库建设/预分类、完整逐字稿、冗长过程说明与中间日志。

---

## 二、规范加载协议

分析前须完整读取 `MLA-v1.3` 规范，加载失败**立即停止并列失败 URL**，禁自造评分或格式：
- 编译包：`https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/BUNDLE.md`
- 逐件备用（缺一不可）：
  - `https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/math_classroom_ingest.md`
  - `https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/difficulty_rubric.md`
  - `https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/hint_levels.md`
  - `https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/competency_rubric.md`
  - `https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/evidence_standards.md`
  - `https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/analysis_methodology.md`
  - `https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/report_template.md`

---

## 三、五步执行索引（规则单点定义，直接引用）

1. 多模态解析与原始时间轴还原 → `math_classroom_ingest.md`
2. 分问拆解、独立验算与客观定级 → `difficulty_rubric.md`
3. 逐题诊断、提示分级与证据标准 → `analysis_methodology.md`、`hint_levels.md`、`evidence_standards.md`
4. `P/U/M` 与八维能力观察评分 → `competency_rubric.md`
5. 报告、JSON、自适应作业、4 项自检与交付 → `report_template.md`

---

## 四、核心原则（全局单点定义）

1. **未学 ≠ 不会**：`NOT-TAUGHT` 转讲授隔离，不扣通用推理能力、不误判概念缺口。
2. **教师截停 ≠ 无法完成**：`TEACHER-STOP`/`TIME-LIMIT`/`HOMEWORK` 后未执行步不判不会或潜漏。
3. **口头称懂 ≠ 掌握**：未经独立复述或变式验证的口头称懂封顶 `U1`。
4. **原题做对 ≠ `U4`**：单道常规原题 `H0` 做对默认上限 `U3`，`U4` 须有变式或深阐明硬证据。
5. **无证据即 `N/A`、不虚构**：未测维度（含无正式证明题时的 `C3`）标 `N/A`；数据不足明注，不造虚假精度。
6. **单课观察 ≠ 长期能力**：`C1–C8` 仅反映本课已测范围与难度表现，受 `D_verified` 硬封顶。
7. **反过度严苛**：错漏按严重度分层，`Optional` 书写细节零扣分、不入风险榜。
