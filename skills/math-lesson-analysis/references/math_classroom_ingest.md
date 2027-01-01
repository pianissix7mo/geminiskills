# `math-classroom` 多模态解析规范（`MLA-v1.3.4`）

## 1. 输入格式

先核对学生、场次和时间连续性。同课多段合并，多课混入则停下请拆分。缺板书或仅有文字时以页码、行号等定位，注明盲区。题干不足以验算的问仅记待核，不判分、不出题。无法还原必填时间或无有效材料时只列可核事实与缺项，暂停正式交付。

本地仅归档于 `<Root>/<Student>/Recordings/`（无 `Analysis/`，原始素材在 `data/_raw/`），兼容两种上传：
- **新版分包（默认）**：独立 MP4（`<Student>_YYYY-MM-DD.mp4` 或 `_part1.mp4`, `_part2.mp4`…，单段 `<=59` 分钟，**1 FPS**，活跃 **1x**，静默静止 `>5s` 为 **10x** 静音快进，含右下角 ASS 原始时钟/说话人）+ 元数据 ZIP（`timemap.txt`/`timemap.json` 或 `*_timemap.txt`/`*_timemap.json`、`speakers.txt`/`speakers.json`、`activity.json`、`README.txt`；同日多节 `_2`/`_3`）。
- **旧版完整 ZIP（兼容）**：内置分段 MP4（`<=60` 分钟）、上述元数据与独立音轨（`teacher.webm`, `student-1.webm`…）；未压缩兜底视频 `_raw/.../lesson.webm`（1x）。可附题目 PDF/截图核对低清题干。

## 2. 原始时间轴（禁压缩时间）

时间戳与耗时一律用原始课堂时间 `HH:MM:SS`。时间源优先级：`timemap` > ASS（`1x` 与 `(10x)`） > 左侧栏 `● Recording` > `speakers`/`activity.json`（均以原始 `t=00:00:00` 计）。
- **`10x` ≠ 发呆**：据段后首句/落笔区分**纸面思考**（直出思路/结果）与**卡顿停滞**（求助/重读/没思路）；`1x` 静默多为书写/画图。
- **`awayfocus` 切屏与 AI 作弊研判**：核查 `activity.json` 与录屏中学生 `awayfocus`（失焦/切屏）的原始时段与累计时长。若独立解题期出现较长、高频或出答案前切屏，且切回后无铺垫即给出超常/跳步/套路化正解、呈照抄特征或追问难释核心步，判标**疑似 AI 作弊解题**（时段/时长记 `Obs`，疑点记 `Inf`/`Unv`，降理解置信度至 `L` 且不盲给 `U3/U4`）；若极短切屏、切回仍卡壳或属看题干/调设备，仅客观记录不误判。
- **跨段合并**：`_part1.mp4` 末至 `_part2.mp4` 初的连续同题合并为同一单元。

## 3. 语音与板书归属

- **语音**：以 ASS + `speakers` 为主，有 `teacher.webm`/`student-1.webm` 最优先校验。VAD 含 `0.6s` 拖尾，`<0.8s` 重叠不判抢话；教师噪声门 `-34 dB` 可能切轻声或误触笔/键声，以人声为准。小班（`student-1..3`）核对声线与呼称。
- **板书**：`Student writing: locked` 时新增手写必属教师（PDF/截图文字不算手写；不可见不强推）。教师独用 `Text`/`Clear page`/翻页/拖放缩放；学生仅用 `Pen/Line/Rect/Ellipse/Erase/Large Erase`（只擦己迹）。异色或与学生口述流式同步指向学生。临时截图：`Ctrl+V` 换图属切题非擦除，同题重截/缩放不新编号；`Alt+Shift+R`（`Return to original`，旧版 `Return to PDF`）返原题合并时间。解锁同色静默无法区分标 `[板书归属待确认]`。

## 4. 缺失与边界

缺 `timemap` 用 ASS/`● Recording` 并在第五节注明；无 ASS/仅 `lesson.webm` 综合元数据与声画；缺分段标 `部分录课（Part X/N）`，截断未完问记 `NOT-OBSERVED`, `P/U: N/A` 并降 `assessment_confidence`；`speakers.json` 含 `participant-leave/reconnect`/`teacher-muted`/`warnings` 时注非有效交互；模糊/失真标 `[画面模糊]`/`[音频不清]`，禁补编；非 `math-classroom` 录课降级通用分析并说明；纯寒暄/考务不编 `Q#`，速览单行注时。

<!-- MLA-v1.3.4 EOF math_classroom_ingest.md -->
