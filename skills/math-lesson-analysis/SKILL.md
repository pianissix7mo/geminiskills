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

## 二、规范加载协议

相对路径从本 Skill 目录算起。按序尝试，每次通读并校验，首次通过即停，不重读、不混用版本：
1. 本地 `./BUNDLE.md` → 本地 `./references/` 下第三节所列七件。
2. 本地均失败才用固定快照，同样先包后七件。逐件时将下址的 BUNDLE.md 换成 `references/<文件名>`。
   https://raw.githubusercontent.com/pianissix7mo/geminiskills/11623d8b75aea1a0f5ca65e83933f49eb8de95ab/skills/math-lesson-analysis/BUNDLE.md
3. 包首行含 MLA-v1.3.5，依次含七个完整 MODULE，末行须为 `<!-- MLA-v1.3.5 EOF -->`。分件首行含同版号，末行为 `<!-- MLA-v1.3.5 EOF 文件名 -->`。缺段、节选、版本不符均失败。全部途径失败则停止并列失败路径或 URL，禁自造评分与格式。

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
