# Gemini Skills

这个公开仓库存放给 Gemini 和 Antigravity 使用的项目指令。

## 数学课堂多模态分析（`math-lesson-analysis`｜`MLA-v1.3.5`）

面向一对一（或小班）高中数学、大学基础数学及数学竞赛（AMC、AIME、Fermat、CSMC、Euclid、COMC、CMO）教学，适配 [`math-classroom`](https://github.com/pianissix7mo/math-classroom) 本地导出的录课文件（兼容新版“独立 `<=59` 分钟分段 MP4 + 纯元数据 ZIP”与旧版完整课程 ZIP）。每节课最多输出三份标准化文件：**`<前缀>_课堂分析.md`**（按需以 `.docx` 替换）、**`<前缀>_课堂数据.json`**，以及有作业时的 **`<前缀>_Homework.pdf`**（**严禁生成或转换为 Google Docs**）。

### `MLA-v1.3.5` 核心特点
- **精简去重、零功能折损**：入口列原则，子规范定义判定细则，去除教师表现评价、教学改进建议、下节课教学计划与 `next_lesson_actions`，压缩执行成本同时完整保留评分体系、竞赛难度对照表、18 个校准锚点与历史兼容 JSON Schema。
- **分问独立与能力解耦**：多小问大题按最小独立作答单元评分（`Q1a/Q1b...`）；完整保留 `D1–D10`、`P0–P10`、`H0–H5`、`U0–U4`、`M0–M4`、`C1–C8`、`D_verified` 硬封顶与双轨 `Confidence`；既无正式证明又无一般性完整推导时 `C3` 强制 `N/A`。
- **防偏误与反过度严苛**：严格区分 `NOT-TAUGHT / KNOWLEDGE-GAP / APPLICATION-GAP / REASONING-GAP` 与 `Slip`（偶发失误）；`TEACHER-STOP / TIME-LIMIT / HOMEWORK` 不判学生不会；口头称懂封顶 `U1`、单道常规原题做对上限 `U3`；`Optional` 细节零扣分。
- **自适应作业与统一归档**：基于本课未掌握/卡点动态生成英文学生作业（一题一页、无答案提示标签），经独立求解验算并重评 `D`，只读 Math 题库，按学生查重并记录已用原题号，约 1/3 库题、2/3 Gemini 搜索或原创，每次 120–180 分钟，不改动本课评分；无作业时不生成空 PDF；按 `学生根目录` / `json/` / `homework/` 归档 Google Drive。

### 方式一：Gemini Web 轻量远程入口（推荐，后续只需更新本仓库）

将下方入口指令复制到 **Gemini Web（Gem / Skill / 自定义指令）**（或在单次对话中随 MP4 与元数据 ZIP 一起发送）：

```text
请完整读取以下单课分析入口，按其加载协议执行。入口跟随 main，远程规范锁定至对应提交。
https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math-lesson-analysis/SKILL.md

核心要求（技能 MLA-v1.3.5，评分与 JSON 仍为 MLA-v1.3）：
- 若规范未完整加载，立即停止并列出失败 URL，严禁自造评分标准或格式。
- 仅观察分析学生表现并生成针对性作业，不评价教师、不写下节课教学计划、不输出 next_lesson_actions 或逐字稿。
- 先生成真实原文件，仅用 Drive「上传文件」传原始字节，Markdown 保留 .md 文件名，首次及每次上传均强制 MIME `text/plain`，禁用 `text/markdown`；禁止用 Drive/Docs「创建文档 / Create document」或转换；每课最多交付 3 个真实原文件并归档核验：报告 → `My Drive/Math Student Analysis/<学生姓名>/`，JSON → `.../json/`，有作业时的英文学生版 `_Homework.pdf`（一题一页、无答案提示标签） → `.../homework/`（无作业不生成空 PDF）。若上传受阻，明报阻塞并提供下载/可复制兜底。
```

旧版下划线路径的 BUNDLE.md 保留兼容副本。CLI 请挂载新目录，旧版远程入口请更新为上方链接。

### 方式二：可靠备用导入方式（Gemini Web 无法联网抓取时）

- **Gemini Web Skill / Gem 知识文件导入**：直接上传最新 [`exports/math-lesson-analysis-gemini.zip`](exports/math-lesson-analysis-gemini.zip) 或单文件 [`exports/math-lesson-analysis/SKILL.md`](exports/math-lesson-analysis/SKILL.md) / [`BUNDLE.md`](skills/math-lesson-analysis/BUNDLE.md)（均已完整内嵌全部 7 份规范）。
- **单次对话直拖**：在聊天框把本地 `BUNDLE.md` 与本课 MP4 + 元数据 ZIP 一并上传，附一句“按 `BUNDLE.md`（MLA-v1.3.5）分析本节录课，交付 `.md`、`.json` 及适用的学生作业 PDF 并按规范归档核验，严禁 Google Docs”。
- **Antigravity / Gemini CLI 本地目录**：直接挂载 `skills/math-lesson-analysis/` 即可自动发现。

### 模块结构与维护命令

- 核心入口：[SKILL.md](skills/math-lesson-analysis/SKILL.md)｜单链接编译包：[BUNDLE.md](skills/math-lesson-analysis/BUNDLE.md)｜Gemini 导出包：[exports/math-lesson-analysis-gemini.zip](exports/math-lesson-analysis-gemini.zip)
- 规范模块：[`references/`](skills/math-lesson-analysis/references/)（`math_classroom_ingest.md`、`difficulty_rubric.md`、`hint_levels.md`、`competency_rubric.md`、`evidence_standards.md`、`analysis_methodology.md`、`report_template.md`）
- 标定示例：[`sample_report.md`](skills/math-lesson-analysis/examples/sample_report.md) + [`sample_data.json`](skills/math-lesson-analysis/examples/sample_data.json)（60 分钟完整匿名范例）、[`scoring_examples.md`](skills/math-lesson-analysis/examples/scoring_examples.md)（8 组 `MLA-v1.3` 边界校准案例）
- 更新规范后重新编译（同步更新 `BUNDLE.md` 与 `exports/`）并运行自检：

```bash
node skills/math-lesson-analysis/scripts/build_bundle.mjs
node skills/math-lesson-analysis/scripts/validate_skill.mjs
```

发布时先提交生成的 BUNDLE 与七份分件，再把入口中的远程地址固定到该提交并回读核对。编译时替换加载协议，单改快照地址不改变包内容。

---

## 中文播客口播稿（V1.4）

把这条指令和你的题目、素材或初稿一起发给 Gemini（选题冲突包装前置、Slide 1 前 30 秒强兑现留存钩子、单线叙事、四选一收口、Fish Audio S3 Pro 朗读标签、内置搜索免外链弹窗，并附「视觉与信息图交接卡」直通下游）：

> 请读取 https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/chinese-podcast-narration/SKILL.md ，按 V1.4 规则写成中文播客口播稿。

[查看口播稿 Skill（V1.4）](skills/chinese-podcast-narration/SKILL.md)

---

## 动态视频视觉制作（Image Gemini V4.7）

离线自包含的 EXE Style 3 动态视觉包制作规范（1080p 静音 `slideN.mp4` + 财经与科技/AI 通用纯 Pillow 信息图与 VS 对比卡 + 100% 满景杂志大片封面 + `metadata.json`）。支持直通口播「视觉与信息图交接卡」、Slide 1 前 30 秒高留存快节奏开场、两段式批量执行减少 Gemini Web 工具审查弹窗、单修封面快车道，并以跑通内置 `scripts/qa_gate.py` 作为 EXE 兼容放行标准。

**Gemini Web / Gem / Antigravity 入口：**

> 请完整读取 https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/image_gemini/SKILL.md ，按 V4.7 规则完成预检、素材与信息图制作、满景大片封面、metadata、打包并实际运行内置 `scripts/qa_gate.py` 验收，直接交付最终成品 ZIP。

[Gemini 单文件版](skills/image_gemini/SKILL.md) · [本地精简版](skills/image_gemini/GUIDE.md)

维护时只改 `skills/image_gemini/GUIDE.md` 和同目录的 `scripts/*.py`。在该目录运行 `python build_skill.py` 生成原 Raw 入口，运行 `python build_skill.py --check` 防止附录漂移。用 `python -m unittest discover -s tests` 跑回归测试（Python 3.10+、Pillow、中文字体、FFmpeg 与 ffprobe）。


---

## HardMathDecoded 数学视频批量生产（v2.2）

单文件独立 Skill，完整内嵌原版学生优先教学规范，逐题自适应目标年级（五年级题须让普通五年级学生听懂；高中难题默认十年级基础）。标准每批100道指定题目：核实原题、去重、难度筛选、独立解题与验算、英文讲解、Style 4 v2 板书、独立封面、metadata、逐题 QA、独立题目 ZIP 及总包对账。v2.2 增加强制 Teaching Quality QA：独立数学复核、适龄教学桥梁、有效口播词数诊断、口播清稿、图解同步与逐题证据；支持已有题包定点修复。此阶段不做 TTS 或视频渲染。

**AI Studio / Gemini / Antigravity 入口：**

> 请完整读取 https://raw.githubusercontent.com/pianissix7mo/geminiskills/main/skills/math-batch-production/SKILL.md ，按附件任务清单和排除清单，从第一题处理到最后一题，逐题适配教学年级，交付独立 ZIP 的总包和 manifest；不需要中途确认。

[查看完整 Skill](skills/math-batch-production/SKILL.md)
