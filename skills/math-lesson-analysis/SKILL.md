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

## 二、规范加载协议

相对路径从本 Skill 目录算起。按序尝试，每次通读并校验，首次通过即停，不重读、不混用版本：
1. 本地 `./BUNDLE.md` → 本地 `./references/` 下第三节所列八件。
2. 本地均失败才用固定快照，同样先包后八件。逐件时将下址的 BUNDLE.md 换成 `references/<文件名>`。
   https://raw.githubusercontent.com/pianissix7mo/geminiskills/2c3cf11d793252c64fba758ea334d100ccd816bc/skills/math-lesson-analysis/BUNDLE.md
3. 包首行含 MLA-v1.4.2，依次含八个完整 MODULE，末行须为 `<!-- MLA-v1.4.2 EOF -->`。分件首行含同版号，末行为 `<!-- MLA-v1.4.2 EOF 文件名 -->`。缺段、节选、版本不符均失败。全部途径失败则停止并列失败路径或 URL，禁自造评分与格式。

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
