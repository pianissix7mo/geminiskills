# `math-classroom` 多模态解析规范（`MLA-v1.4.2`）

## 1. 输入格式

先核对学生、场次和时间连续性。同课多段合并，多课混入则停下请拆分。缺板书或仅有文字时以页码、行号等定位，注明盲区。题干不足以验算的问仅记待核，不判分、不出题。无法还原必填时间或无有效材料时只列可核事实与缺项，暂停正式交付。

本地仅归档于 `<Root>/<Student>/Recordings/`（无 `Analysis/`，原始素材在 `data/_raw/`），兼容两种上传：
- **新版分包（默认）**：独立 MP4（`<Student>_YYYY-MM-DD.mp4` 或 `_part1.mp4`, `_part2.mp4`…，单段 `<=59` 分钟，**1 FPS**，活跃 **1x**，静默静止 `>5s` 为 **10x** 静音快进，含右下角 ASS 原始时钟/说话人）+ 元数据 ZIP（`timemap.txt`/`timemap.json` 或 `*_timemap.txt`/`*_timemap.json`、`speakers.txt`/`speakers.json`、`activity.json`、`README.txt`；同日多节 `_2`/`_3`）。
- **旧版完整 ZIP（兼容）**：内置分段 MP4（`<=60` 分钟）、上述元数据与独立音轨（`teacher.webm`, `student-1.webm`…）；未压缩兜底视频 `_raw/.../lesson.webm`（1x）。可附题目 PDF/截图核对低清题干。

## 2. 原始时间轴（禁压缩时间）

时间戳与耗时一律用原始课堂时间 `HH:MM:SS`。时间源优先级：`timemap` > ASS（`1x` 与 `(10x)`） > 左侧栏 `● Recording` > `speakers`/`activity.json`（均以原始 `t=00:00:00` 计）。
- **`10x` ≠ 发呆**：据段后首句/落笔区分**纸面思考**（直出思路/结果，正向）与**卡顿停滞**（无推进、求助/重读/没思路）；`1x` 静默多为书写/画图。
- **`awayfocus` 三级研判**：核查 `activity.json` 与录屏中失焦/切屏的原始时段与累计时长：① **无害短失焦**（极短、看题干/调设备）仅客观记录不误判；② **卡壳回避信号**（卡顿期反复切屏、切回无推进）记 `Obs` 供主动性参考，不判作弊；③ **疑似 AI 作弊解题**（长时/高频或出答案前切屏，切回无铺垫直出超常/跳步/照抄正解且追问难释）时段/时长记 `Obs`，疑点记 `Inf`/`Unv`，降理解置信至 `L`，不盲给 `U3/U4` 且不计 `D_verified`。
- **跨段合并**：`_part1.mp4` 末至 `_part2.mp4` 初的连续同题合并为同一单元。

## 3. 语音与板书归属

- **语音**：以 ASS + `speakers` 为主，有 `teacher.webm`/`student-1.webm` 最优先校验。VAD 含 `0.6s` 拖尾，`<0.8s` 重叠不判抢话；教师噪声门 `-34 dB` 可能切轻声或误触笔/键声，以人声为准。区分有效发言（复述/猜想/推导/追问/自纠）与孤立附和（“嗯/ok/懂了”→ `U1`）。小班（`student-1..3`）核对声线与呼称。
- **板书**：`Student writing: locked` 时新增手写必属教师（PDF/截图文字不算手写；不可见不强推，不因此扣 `C3`/`C8` 或压主动性）。教师独用 `Text`/`Clear page`/翻页/拖放缩放；学生仅用 `Pen/Line/Rect/Ellipse/Erase/Large Erase`（只擦己迹）。异色或与学生口述流式同步指向学生。临时截图：`Ctrl+V` 换图属切题非擦除，同题重截/缩放不新编号；`Alt+Shift+R`（`Return to original`，旧版 `Return to PDF`）返原题合并时间。解锁同色静默无法区分标 `[板书归属待确认]`。

## 4. 缺失、主动性信号与受限窗口

- **缺失边界**：缺 `timemap` 用 ASS/`● Recording` 并在第五节注明；无 ASS/仅 `lesson.webm` 综合元数据与声画；缺分段标 `部分录课（Part X/N）`，截断未完问记 `NOT-OBSERVED`, `P/U: N/A` 并降 `assessment_confidence`；`speakers.json` 含 `participant-leave/reconnect`/`teacher-muted`/`warnings` 时注非有效交互；模糊/失真标 `[画面模糊]`/`[音频不清]`，禁补编；非 `math-classroom` 录课降级通用分析并说明；纯寒暄/考务不编 `Q#`，速览单行注时。
- **主动性多模态抓点（绑 `[HH:MM:SS]`，评分见 `competency_rubric.md` §6）**：① 切题首 10–30s/`10x` 后起手破冰动作；② `Worked Example`/`NOT-TAUGHT`/复盘期主动追问或预测；③ 卡点求助结构（先亮已试思路的定位型 vs 零尝试伸手型 vs `awayfocus` 回避）；④ 解锁执笔表达、追问多解/推广或试探压轴铺垫问。
- **交互窗口受限（`opportunity_constrained`）**：若 `teacher_talk_ratio >= 0.75`、连续直入 `H4/H5` 或持续 `Student writing: locked` 遮蔽离线思考，标 `opportunity_constrained: true` 并写客观 `constraint_reason`（仅用于置信校准，不评价教师节奏）。

<!-- MLA-v1.4.2 EOF math_classroom_ingest.md -->
