# Gemini Skills

这个公开仓库存放给 Gemini 和 Antigravity 使用的项目指令。

## 数学课堂多模态分析（`math_lesson_analysis`｜`MLA-v1.0`）

面向一对一高中数学、大学基础数学及数学竞赛（AMC、AIME、Fermat、CSMC、Euclid、COMC、CMO）教学，专门适配 [`math-classroom`](https://github.com/pianissix7mo/math-classroom) 本地生成的完整课程 ZIP（内含 `<=60` 分钟分段 1 FPS + 10x 静默加速 MP4、`timemap.txt/.json`、`speakers.txt/.json`、`activity.json` 与师生独立音轨；教师手动上传 ZIP 至 Gemini，由 Gemini 将最终学情 Markdown 报告保存至 Google Drive），单次输出一份高信息密度、统一评分标准、长期可比的标准化 Markdown 学情分析报告。

### 方式一：Gemini 轻量远程入口（推荐，后续只需更新本仓库）

将下方精简入口指令直接复制到 **Gemini Skill 设置**（或在单次对话中随本地录课 ZIP 一起发送）：

```text
你是专业的数学课堂多模态诊断分析师。每次分析我手动上传的 math-classroom 本地完整录课 ZIP（含 MP4、timemap、speakers、activity、独立音轨或补充材料）前，必须先读取最新完整 Skill 规范：

1. 首选单文件完整编译包（已包含核心指令 + 全部 7 份评分标准、方法论与报告模板）：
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

硬性要求：
- 若未能成功读取完整规范，立即停止并列出失败 URL，提示我改为附件提供 BUNDLE.md，严禁自行编造评分标准。
- 严格执行全部细则（统一使用原始课堂时间戳 HH:MM:SS、独立核验每道题数学解答、重点排查潜在数学思维漏洞、未验证的口头“懂了”严格封顶 U1、无观测证据维度标 N/A、教师反馈客观不迎合）。
- 仅归档一份严格符合模板和篇幅预算的学生学情 Markdown 报告，并在元数据表如实写入读取到的评分体系版本（如 MLA-v1.0）。教师教学反馈在聊天正文中单独展示，不写入 Markdown 或另建文件。Google Drive 仅用于保存最终学情报告：每次分析后尝试将实际 `.md` 文件自动保存至 Google Drive 的 `My Drive/Teaching/Recordings/<学生姓名>/Analysis`，仅使用教学小号，自动创建或复用学生及其 Analysis 子文件夹（忽略大小写，不重复创建），仅在工具确认成功后提供链接；不支持自动写入时交付下载文件并说明如何导出。
```

### 方式二：可靠备用导入方式（远程抓取受限时）

- **Gemini Skill 参考文件附件**：下载最新的 [`BUNDLE.md`](skills/math_lesson_analysis/BUNDLE.md)（单文件即含全部规范）或导入 [`exports/math-lesson-analysis-gemini.zip`](exports/math-lesson-analysis-gemini.zip)。
- **单次对话直拖**：在聊天框把本地 `BUNDLE.md` 与 `math-classroom` 生成的完整课程 ZIP 一并上传，附一句“按 `BUNDLE.md` 分析本节录课并输出报告”。
- **Antigravity / Gemini CLI 本地目录**：本 Skill 完整遵循 Agent Skills 开放目录规范，直接挂载 `skills/math_lesson_analysis/` 即可自动发现。

### 模块结构与维护命令

- 核心入口：[SKILL.md](skills/math_lesson_analysis/SKILL.md)｜单链接编译包：[BUNDLE.md](skills/math_lesson_analysis/BUNDLE.md)
- 规范模块：[`references/`](skills/math_lesson_analysis/references/)（`math_classroom_ingest.md`、`difficulty_rubric.md`、`hint_levels.md`、`competency_rubric.md`、`evidence_standards.md`、`analysis_methodology.md`、`report_template.md`）
- 标定示例：[`sample_report.md`](skills/math_lesson_analysis/examples/sample_report.md)（60 分钟完整匿名报告范例）、[`scoring_examples.md`](skills/math_lesson_analysis/examples/scoring_examples.md)（6 组评分与边界校准案例）
- 更新规范后重新编译并自检：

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

## 批量搜图

上传单篇 ZIP，或一个包含多篇口播稿小 ZIP 的合集，然后把这条指令发给 Antigravity：

> 请读取 https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/image_gemini/SKILL.md ，逐篇逐页搜索真实高清照片，完成后给我一个交接 ZIP。

每篇尽量搜齐，至少 60% 的 Slide 使用合格真实搜图。已有 TTS 的原 ZIP 整包只读复制，照片和缺图清单放在原包旁。将交接 ZIP 交给 GPT 后，由 GPT 补图、制作封面并完成 EXE 打包。

[查看完整搜图规则](skills/image_gemini/SKILL.md)
