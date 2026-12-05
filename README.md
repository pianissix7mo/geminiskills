# Gemini Skills

这个公开仓库存放给 Gemini 和 Antigravity 使用的项目指令。

## 数学课堂多模态分析（`math_lesson_analysis`｜`MLA-v1.1`）

面向一对一高中数学、大学基础数学及数学竞赛（AMC、AIME、Fermat、CSMC、Euclid、COMC、CMO）教学，专门适配 [`math-classroom`](https://github.com/pianissix7mo/math-classroom) 本地导出的录课文件（兼容新版“独立 `<=59` 分钟分段 MP4 + 纯元数据 ZIP”与旧版完整课程 ZIP），单次输出两份长期可比、零重复的标准化学生文件：**`<学生姓名>_YYYY-MM-DD_课堂分析.md`**（或按需 `.docx`）与 **`<学生姓名>_YYYY-MM-DD_课堂数据.json`**（**严禁生成无法复制的 Google Doc**）。

### `MLA-v1.1` 核心升级亮点
- **分问独立化（Level 1）**：多小问大题（如 Euclid Q9 a/b/c/d）强制按最小独立作答单元评分，各自记录 `D/P/H/U/状态/耗时`。
- **能力与难度彻底解耦（Level 2）**：八维评分定性为“本课观察表现”，绑定 `D_verified` 硬封顶；无正式证明题时 `C3` 强制标 `N/A`；元数据拆分“数据完整度”与“评估置信度”。
- **区分未学与能力不足**：引入 `NOT-TAUGHT / KNOWLEDGE-GAP / APPLICATION-GAP / REASONING-GAP`，未学前置转讲授不扣减通用推理能力。
- **反过度严苛 & 教师截停隔离**：错误/潜漏强制分级 `Critical / Major / Minor / Optional`（`Optional` 零扣分不入风险榜）；引入 `TEACHER-STOP / TIME-LIMIT / HOMEWORK / NOT-OBSERVED` 与 `未测 H1–H3 响应` 标注。
- **严控真懂 `U4` & 双文件交付**：单道常规原题做对封顶 `U3`，仅变式/深阐明可授 `U4`（AI 题库降频门槛）；同步输出 `.md` + `.json`，严禁 Google Doc，并内置 12 项一致性自检（时间算术 0 误差）。

### 方式一：Gemini Web 轻量远程入口（推荐，后续只需更新本仓库）

将下方入口指令直接复制到 **Gemini Web（Gem / Skill / 自定义指令）**（或在单次对话中随 MP4 与元数据 ZIP 一起发送）：

```text
你是专业的数学课堂多模态诊断分析师（MLA-v1.1）。每次分析我上传的 math-classroom 录课文件（独立分段 MP4 + 元数据 ZIP，或完整课程 ZIP / 补充材料）前，必须先读取最新完整 Skill 规范：

1. 首选单文件完整编译包（已包含核心指令 + 全部 7 份规范与 JSON Schema）：
https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/BUNDLE.md

2. 若上方单文件读取失败，则必须逐一完整读取以下全部 8 个文件（缺一不可）：
- https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/SKILL.md
- https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/math_classroom_ingest.md
- https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/difficulty_rubric.md
- https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/hint_levels.md
- https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/competency_rubric.md
- https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/evidence_standards.md
- https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/analysis_methodology.md
- https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math_lesson_analysis/references/report_template.md

硬性要求（MLA-v1.1）：
- 若未能成功读取完整规范，立即停止并列出失败 URL，提示我改为附件提供 BUNDLE.md，严禁自行编造评分标准。
- 严格执行：原始课堂时间戳 HH:MM:SS 且每小问起止差=总耗时=各互斥阶段之和（0误差）；多小问大题强制按独立小问评分（Q1a/Q1b/...）；区分 NOT-TAUGHT 与能力不足；错误与潜漏标 Critical/Major/Minor/Optional（Optional 零扣分不入风险榜）；TEACHER-STOP/HOMEWORK 不判学生不会；口头称懂封顶 U1、单道常规原题做对封顶 U3（严控 U4）；八维标为本课观察表现并严格受 D_verified 封顶、无正式证明题时 C3 标 N/A；每个错误只在逐题诊断完整写一次，跨节仅引题号与代码。
- 输出格式铁律：**严禁生成或转换为无法复制的 Google Doc！** 每节课必须输出两份可直接下载或一键复制的纯文件：`<学生姓名>_YYYY-MM-DD_课堂分析.md`（若我要求 Word 则给 `.docx`）与 `<学生姓名>_YYYY-MM-DD_课堂数据.json`（元数据与 schema_version 均为 MLA-v1.1，MD 与 JSON 数值 100% 一致）。若无文件下载能力，直接用完整可一键复制的代码块输出；必须主动使用已授权的 Google Drive 原文件上传工具归档：报告 → `My Drive/Math Student Analysis/<学生姓名>/`，JSON → `My Drive/Math Student Analysis/<学生姓名>/json/`（不存在则创建）；核验两份文件实际路径和原始格式后再结束。若工具能力或权限不允许，明确报告阻塞和未归档文件并提供下载/复制兜底，禁止默默跳过或改为 Google Docs。教师教学反馈仅在聊天正文独立展示，绝不写入学生 `.md` 或 `.json`。
```

### 方式二：可靠备用导入方式（Gemini Web 无法联网抓取时）

- **Gemini Web Skill / Gem 知识文件导入**：直接上传最新 [`exports/math-lesson-analysis-gemini.zip`](exports/math-lesson-analysis-gemini.zip) 或单文件 [`exports/math-lesson-analysis/SKILL.md`](exports/math-lesson-analysis/SKILL.md) / [`BUNDLE.md`](skills/math_lesson_analysis/BUNDLE.md)（均已完整内嵌全部 7 份规范）。
- **单次对话直拖**：在聊天框把本地 `BUNDLE.md` 与本课 MP4 + 元数据 ZIP 一并上传，附一句“按 `BUNDLE.md`（MLA-v1.1）分析本节录课，生成 `.md` 和 `.json`，按规范自动归档到学生根目录及其 `json` 子目录并核验，不要生成 Google Doc”。
- **Antigravity / Gemini CLI 本地目录**：直接挂载 `skills/math_lesson_analysis/` 即可自动发现。

### 模块结构与维护命令

- 核心入口：[SKILL.md](skills/math_lesson_analysis/SKILL.md)｜单链接编译包：[BUNDLE.md](skills/math_lesson_analysis/BUNDLE.md)｜Gemini 导出包：[exports/math-lesson-analysis-gemini.zip](exports/math-lesson-analysis-gemini.zip)
- 规范模块：[`references/`](skills/math_lesson_analysis/references/)（`math_classroom_ingest.md`、`difficulty_rubric.md`、`hint_levels.md`、`competency_rubric.md`、`evidence_standards.md`、`analysis_methodology.md`、`report_template.md`）
- 标定示例：[`sample_report.md`](skills/math_lesson_analysis/examples/sample_report.md) + [`sample_data.json`](skills/math_lesson_analysis/examples/sample_data.json)（60 分钟完整匿名双文件范例）、[`scoring_examples.md`](skills/math_lesson_analysis/examples/scoring_examples.md)（8 组 `MLA-v1.1` 边界校准案例）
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

## 批量搜图（Image Gemini V2.0）

统一支持全球城市档案、地球档案、历史人物、文明史、宇宙、史前世界、医学、商业工程等系列，逐 Slide 搜索并核验已有网络素材（真实摄影、历史档案、可靠科学图、非 AI 复原图）。

**严禁 AI 生图、AI 补图及生成式放大；找不到合格素材就记录缺图。** 优先明确可商业使用的素材，逐张记录来源与许可，按题材设置 60%–100% 搜图目标，保持原图 16:9 裁切后至少 1920×1080。

### Mode A — Antigravity ZIP

上传单篇 ZIP 或多篇口播稿合集，发送：

> 请完整读取 https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/image_gemini/SKILL.md ，严格执行 Image Gemini V2.0 Mode A，逐篇逐 Slide 搜索已有网络素材，严禁 AI 生图，输出交接 ZIP。

原 ZIP 字节只读复制并校验 SHA-256，合格图片与交接清单放在原包旁。

### Mode B — Gemini Web + Google Drive 定时任务

在 Gemini 任务中指定输入、输出 Google Drive 目录，发送：

> 每次执行前完整读取 https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/image_gemini/SKILL.md ，严格执行 Image Gemini V2.0 Mode B。每轮最多处理 5 篇，按篇号检查已完成和未完成任务，逐 Slide 搜索、验收；每找到一张合格图片立即上传为原始文件，不等整篇完成，不打 ZIP，更新清单与状态。禁止 AI 生图，缺图如实记录。无法读取规范或实际上传时报告阻塞，不虚报完成。

[查看完整搜图规则](skills/image_gemini/SKILL.md)
