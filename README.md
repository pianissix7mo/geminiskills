# Gemini Skills

这个公开仓库存放给 Gemini 和 Antigravity 使用的项目指令。

## 数学课堂多模态分析（`math_lesson_analysis`｜`MLA-v1.3 Lean`）

面向一对一（或小班）高中数学、大学基础数学及数学竞赛（AMC、AIME、Fermat、CSMC、Euclid、COMC、CMO）教学，适配 [`math-classroom`](https://github.com/pianissix7mo/math-classroom) 本地导出的录课文件（兼容新版“独立 `<=59` 分钟分段 MP4 + 纯元数据 ZIP”与旧版完整课程 ZIP）。每节课最多输出四份标准化文件：**`<前缀>_课堂分析.md`**（按需 `.docx`）、**`<前缀>_课堂数据.json`**，以及有作业时的 **`<前缀>_Homework.pdf`** 与 **`<前缀>_Homework_Solutions.pdf`**（**严禁生成或转换为 Google Docs**）。

### `MLA-v1.3 Lean` 核心特点
- **精简去重、零功能折损**：同一条规则单点定义、全篇引用，去除教师表现评价、教学改进建议、下节课教学计划与 `next_lesson_actions`，压缩执行成本同时完整保留评分体系、竞赛难度对照表、18 个校准锚点与历史兼容 JSON Schema。
- **分问独立与能力解耦**：多小问大题按最小独立作答单元评分（`Q1a/Q1b...`）；完整保留 `D1–D10`、`P0–P10`、`H0–H5`、`U0–U4`、`M0–M4`、`C1–C8`、`D_verified` 硬封顶与双轨 `Confidence`；无正式证明题时 `C3` 强制 `N/A`。
- **防偏误与反过度严苛**：严格区分 `NOT-TAUGHT / KNOWLEDGE-GAP / APPLICATION-GAP / REASONING-GAP` 与 `Slip`（偶发失误）；`TEACHER-STOP / TIME-LIMIT / HOMEWORK` 不判学生不会；口头称懂封顶 `U1`、单道常规原题做对上限 `U3`；`Optional` 细节零扣分。
- **自适应作业与统一归档**：基于本课未掌握/卡点动态生成英文学生作业（一题一页、无答案提示标签）与独立教师解答 PDF，经独立求解验算并重评 `D`，不建中央题库、不改动本课评分；无作业时不生成空 PDF；按 `学生根目录` / `json/` / `homework/` 归档 Google Drive。

### 方式一：Gemini Web 轻量远程入口（推荐，后续只需更新本仓库）

将下方入口指令复制到 **Gemini Web（Gem / Skill / 自定义指令）**（或在单次对话中随 MP4 与元数据 ZIP 一起发送）：

```text
你是专业的数学课堂多模态分析与自适应作业助手（MLA-v1.3 Lean）。分析我上传的 math-classroom 录课文件前，必须先完整读取最新规范：

1. 首选单文件编译包（已内嵌核心指令 + 全部 7 份规范与 JSON Schema）：
https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/BUNDLE.md

2. 若单文件读取失败，逐一完整读取全部 8 个文件（缺一不可）：
- https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/SKILL.md
- https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/math_classroom_ingest.md
- https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/difficulty_rubric.md
- https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/hint_levels.md
- https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/competency_rubric.md
- https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/evidence_standards.md
- https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/analysis_methodology.md
- https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/report_template.md

核心要求（MLA-v1.3）：
- 若规范未完整加载，立即停止并列出失败 URL，严禁自造评分标准或格式。
- 仅观察分析学生表现并生成针对性作业，不评价教师、不写下节课教学计划、不输出 next_lesson_actions 或逐字稿。
- 严禁生成或转换为 Google Docs；每课最多交付 4 个真实原文件并归档核验：报告 → `My Drive/Math Student Analysis/<学生姓名>/`，JSON → `.../json/`，有作业时的英文学生版 `_Homework.pdf`（一题一页、无答案提示标签）与教师解答版 `_Homework_Solutions.pdf` → `.../homework/`（无作业不生成空 PDF）。若上传受阻，明报阻塞并提供下载/可复制兜底。
```

### 方式二：可靠备用导入方式（Gemini Web 无法联网抓取时）

- **Gemini Web Skill / Gem 知识文件导入**：直接上传最新 [`exports/math-lesson-analysis-gemini.zip`](exports/math-lesson-analysis-gemini.zip) 或单文件 [`exports/math-lesson-analysis/SKILL.md`](exports/math-lesson-analysis/SKILL.md) / [`BUNDLE.md`](skills/math_lesson_analysis/BUNDLE.md)（均已完整内嵌全部 7 份规范）。
- **单次对话直拖**：在聊天框把本地 `BUNDLE.md` 与本课 MP4 + 元数据 ZIP 一并上传，附一句“按 `BUNDLE.md`（MLA-v1.3）分析本节录课，交付 `.md`、`.json` 及适用作业双 PDF 并按规范归档核验，严禁 Google Docs”。
- **Antigravity / Gemini CLI 本地目录**：直接挂载 `skills/math_lesson_analysis/` 即可自动发现。

### 模块结构与维护命令

- 核心入口：[SKILL.md](skills/math_lesson_analysis/SKILL.md)｜单链接编译包：[BUNDLE.md](skills/math_lesson_analysis/BUNDLE.md)｜Gemini 导出包：[exports/math-lesson-analysis-gemini.zip](exports/math-lesson-analysis-gemini.zip)
- 规范模块：[`references/`](skills/math_lesson_analysis/references/)（`math_classroom_ingest.md`、`difficulty_rubric.md`、`hint_levels.md`、`competency_rubric.md`、`evidence_standards.md`、`analysis_methodology.md`、`report_template.md`）
- 标定示例：[`sample_report.md`](skills/math_lesson_analysis/examples/sample_report.md) + [`sample_data.json`](skills/math_lesson_analysis/examples/sample_data.json)（60 分钟完整匿名范例）、[`scoring_examples.md`](skills/math_lesson_analysis/examples/scoring_examples.md)（8 组 `MLA-v1.3` 边界校准案例）
- 更新规范后重新编译（同步更新 `BUNDLE.md` 与 `exports/`）并运行自检：

```bash
node skills/math_lesson_analysis/scripts/build_bundle.mjs
node skills/math_lesson_analysis/scripts/validate_skill.mjs
```

---

## 中文播客口播稿

把这条指令和你的题目、素材或初稿一起发给 Gemini：

> 请读取 https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/chinese-podcast-narration/SKILL.md ，按这份指令写成中文播客口播稿。

[查看口播稿 Skill](skills/chinese-podcast-narration/SKILL.md)

---

## 全流程视频素材制作（Image Gemini V3.1）

默认收到完整口播稿、单篇或多篇 ZIP、既有搜图交接或 Drive 输入目录后，直接完成每篇 EXE Style 3 ZIP：锁稿及保护已配音原包 → 验收已有媒体 → 真实高清搜图与逐篇 60% 门槛 → Nano Banana 等实际图像生成补缺 → 全屏画面叠加短标题的独立封面 → metadata（含简介与 Hashtags）→ 视觉 QA → 官方及制作端校验 → 最终交付。

保留原稿、已有合格媒体、TTS 音频、Manifest、回执和原路径；严禁自动重配音。多篇逐篇处理，未达搜图门槛或校验受阻的篇另列，不影响其他篇。普通批次默认全部完成；Drive 定时任务默认每轮五篇（用户指定优先），可从实际已有文件断点续作。Gemini 环境如无法实际生成、上传或运行目标版本官方检查器，必须报告阻塞，保留素材，不冒充已验证成品。

**Gemini Web / Gem / Antigravity 入口：**

> 请完整读取 https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/image_gemini/SKILL.md ，按最新全流程规则处理输入，从头到尾完成搜图、补图、封面、metadata、打包和校验，逐篇交付；保留原稿及已有配音，不重复处理合格素材。

明确要求「只搜图」时仍沿用 V2.1 轻量交接：每篇只保留原稿和编号图片，Drive 边搜边传，不生成 AI 图、封面或额外文件，不做 EXE 打包。

[查看完整 V3.1 规则](skills/image_gemini/SKILL.md)


---

## HardMathDecoded 数学视频批量生产（v2.2）

单文件独立 Skill，完整内嵌原版学生优先教学规范，逐题自适应目标年级（五年级题须让普通五年级学生听懂；高中难题默认十年级基础）。标准每批100道指定题目：核实原题、去重、难度筛选、独立解题与验算、英文讲解、Style 4 v2 板书、独立封面、metadata、逐题 QA、独立题目 ZIP 及总包对账。v2.2 增加强制 Teaching Quality QA：独立数学复核、适龄教学桥梁、有效口播词数诊断、口播清稿、图解同步与逐题证据；支持已有题包定点修复。此阶段不做 TTS 或视频渲染。

**AI Studio / Gemini / Antigravity 入口：**

> 请完整读取 https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math-batch-production/SKILL.md ，按附件任务清单和排除清单，从第一题处理到最后一题，逐题适配教学年级，交付独立 ZIP 的总包和 manifest；不需要中途确认。

[查看完整 Skill](skills/math-batch-production/SKILL.md)
