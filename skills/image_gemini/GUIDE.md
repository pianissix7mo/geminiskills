---
name: image-gemini
description: V4.7｜离线自包含的动态纪录片、科技/AI与财经视频视觉制作 + Python 程序验收（以跑通内置 qa_gate.py 为 EXE 放行标准；支持口播视觉交接卡直通、Slide 1 前30秒快节奏留存开场、财经与科技/AI 通用纯 Pillow 对比信息图 hbar/vs_card、两段式批量执行降弹窗、单修封面快车道及 100% 满景杂志风封面）。
---
# Image Gemini V4.7 — 动态视频视觉制作与离线 Python 验收

面向 EXE Style 3 动态视觉包（1080p 静音 `slideN.mp4` + 独立杂志大片封面 + `metadata.json`）的精简离线全流程规范。**先原稿预检，再生产，最后跑通内置 `scripts/qa_gate.py` 即完成 EXE 兼容放行。**

## 0. 执行原则、免审查弹窗与快捷模式

- **脚本、字体与验收离线运行**。正文素材可按授权要求联网获取。使用本机 Python 3.10+、Pillow、中文字体、FFmpeg/libx264 和 ffprobe。运行内置 `scripts/qa_gate.py` 通过即视为 EXE 兼容达标。单文件导入时按需从附录 A–E 提取同版脚本至 `scripts/`，按 UTF-8、LF 和末尾一个换行核对 SHA-256。门禁 A 可独立运行，渲染 B/C/D 均须同目录的 E。不要混用旧版。请实际执行，禁止用人工口算或手写 JSON 冒充程序输出。
- **直通口播视觉交接卡**：若输入附带口播 Skill 的「视觉与信息图交接卡」，直接采用其中已核实的对比数据、信息图建议与封面钩子起稿，不重复联网查证。
- **最小化 Gemini Web 工具审查弹窗（两段式批量脚本纪律）**：
  1. **默认本地打包交付，不主动写 Google Drive**：工作区一次性组装、验图并跑通 `qa_gate.py` 后直接输出成品 ZIP 供下载；**仅当用户明确要求传 Drive 时**才写 Drive，且优先单次上传整包（禁止逐页散传素材、反复建子目录或逐个回读）。
  2. **两段式批量执行、少开外链**：尽量把任务合并为 2 次批量 Python 脚本执行（**第 1 批**：`qa_gate.py preflight` + 批量拉取素材 + `render_finance_chart.py`；**第 2 批**：批量 `assemble_slide.py` + `render_thumbnail.py` + `qa_gate.py release`），把 20–30 次零散工具调用压到 3–5 次；优先复用输入包合格素材 + 交接卡/稿内数据绘图表 + 稳定 API 直取源（如 Wikimedia Commons `iiurlwidth=2048`）+ Gemini 内置生图，避免逐页打开第三方随机网页。
  3. **零运行时外网装包/下字体**：封面脚本与图表/对比卡脚本均为**纯 Pillow（零 matplotlib/numpy 依赖）**，均基于本地已有字体离线渲染，不在运行时联网下载字体或第三方依赖。
- **单修封面快车道**：用户要求「只出封面 / 重做封面」时，直接跳至第 3 节——生成 1 张 100% 满景无字大片底图，调用 `scripts/render_thumbnail.py` 一次性渲染 **2–3 套不同版式/主题色/字形风格候选封面 + QA 预览拼图** 供挑选，不碰正文、不跑完整打包。其他局部任务（只修格式/只搜图/单页测试）同样严控范围，不重做合格媒体。

## 1. 原始包保护与制作前门禁（`qa_gate.py preflight`）

1. **不可变基线**：每集保留原始 ZIP 不改动（大 ZIP 套小 ZIP 先无损拆出内包，参考图包另放）；若仅给口播稿，先打成源快照 ZIP。从完整原包复制候选，保留所有非目标原始成员及相对路径，只替换 `changes` 声明的目标媒体或 `metadata.json`。
2. **原稿硬规则**：UTF-8 编码；第一非空行去开头 `#` 后须为 1–100 字真实完整主标题，严禁为 `Slide 1`、`Scene 1`、占位词或语气标签；主标题与 Slide 1 间不得有独立 `HOOK` 或孤立口播；`Slide 1..N` 连续不跳号、不重复，每页有实际可朗读正文。
   - 页头单独占一行。可用 `Slide 1：开场` 或 `【Slide 1】`，禁止 `【Slide 1】开场` 和 `[Slide 1] 开场`。
3. **运行预检**：先按 3A–3D 快看旧封面，确定授权变更。按第 2.1 节确定时长，再按真实任务清单建立 `plan.json`（不得从失败候选反写 `expected_ids` / `expected_title` / `expected_slides`）：

```json
{
  "expected_ids": ["001"],
  "episodes": [{
    "id": "001",
    "source": "work/original/001.zip",
    "expected_title": "本期真实完整主标题",
    "expected_slides": 2,
    "changes": {},
    "mode": "dynamic",
    "target_durations": [23.5, 25.0],
    "candidate": "work/candidates/001_标题.zip",
    "visual_qa": {}
  }]
}
```

- `changes` 仅列允许变更的原有成员映射（如 `{"metadata.json":"metadata.json","slide_001.png":"slide1.mp4","cover.png":"thumbnail.png"}`）；`mode` 可选 `dynamic`（默认）、`repair`（仅修格式）或 `static`；预检时 `visual_qa` 留空，禁止预签。预检锁定模式、目标时长和授权范围，变更后须重跑并用新状态文件，旧版状态不通用。
- 同扩展名改名时，`repair` 默认逐字节保留，`dynamic` 和 `static` 默认允许重做。每集可用布尔值 `byte_exact_renames` 显式指定。未授权成员始终受保护。确需新增的 `fish_pronunciation.json` 与口播同目录，原有文件保持不变。

```bash
python scripts/qa_gate.py preflight --plan plan.json --state original-state.json --report preflight-qa.json
```

必须真实退出 0 且 `ok: true` 才可进入生产；局部失败单列，不得删减本轮篇数伪造全通过。

## 2. 正文动态视觉、信息图表与 FFmpeg 组装

### 2.1 节奏、前 30 秒留存开场与双模式

- 自动区分**纪录片/科技模式**（目标 ≥60% 成片时长为真实非 AI 素材或程序实绘可核验信息图）与**财经模式**（股票/财报/估值/宏观；目标约 35% 实拍视频 + 30% Python 实绘数据图表 + 20% 高清实拍照片 + 15% AI 场景重建）。**科技/AI 题材每集同样默认安排 1–2 张程序实绘信息图或双阵营对比卡（`hbar` / `vs_card`）**，提供文字之外“值得暂停截图”的视觉增量。
- **Slide 1 前 30 秒高留存视觉开场**：Slide 1 镜头切分更紧凑（**3.0–4.5 秒/镜头**），前 5 秒首镜头必须直接视觉呼应封面核心冲突、数字或对决焦点，可复用本集无字封面底图做首镜 `zoom_in`，不要直接拿带字封面充当正文。
- **时长估算**：无音频时可用 `python scripts/qa_gate.py estimate original_narration.txt` 按中英词组、数字及标点粗估，输出已含 1.5 秒余量的 `target_durations`。估算时先剥离方括号语气标签与空白，中文按 `含标点字符数 / 4.8`（或仅 CJK/字母数字 `/ 4.5`）、英文按 `词数 / 2.4` 估算 `T`（最低 5 秒；若原包自带每页音频则用 `ffprobe` 实测时长）。目标视频时长 `T_target = T + 1.5s`（重停顿 `T + 2.0s`，最低 `T + 1.0s`），严禁靠末帧冻结补长度。
- **镜头切分**：常规镜头 4–6 秒（约 `max(1, round(T_target / 5))` 个），核心信息图/对比卡可停留 7–11 秒（`gentle_zoom`）。广景、环境、特写、信息图交替，禁止同集重复素材或连续三镜头雷同；画面铺满 16:9 四边，**底部 15% 保持干净留给字幕**（禁黑边、字幕盒、灰条遮罩）。

### 2.2 素材授权与三级来源

正文外部视频、照片及封面直接拼入的外部原图须核实商用且允许修改的许可（优先 PD / CC0 / CC BY / 合规 Pexels / Pixabay；拒未知许可、editorial-only、CC BY-NC、CC BY-ND、水印图及盗录流媒体；CC BY-SA 须履行署名与 ShareAlike）。

- **Tier A 实拍视频**：横屏或干净 16:9 裁切（1080p 优先，历史档案最低 720p），无水印/烧录字幕（极细边缘文字最多 `crop_bottom_pct <= 0.10`）；远程长片只截 7.5–8 秒片段。
- **Tier B1 Python 实绘信息图与对比卡（财经与科技/AI 通用）**：使用纯 Pillow 脚本 `scripts/render_finance_chart.py`（见附录 C）实绘 1920×1080 深色广播级视觉，**严禁 AI 画数据图或伪造终端截图**。支持 8 种图型。
  - `kpi_grid` 传 3–4 个 `items`（每项含 `label` 和带单位的 `value`），`timeline` 传 3–5 个 `items`（每项含 `date`、`label`）。
  - 财经/趋势：`line`、`bar`、`grouped_bar`、`dual_line`；
  - **科技/AI 对比专用**：`hbar`（性能/速度/定价横条对比）与 `vs_card`（双阵营架构/成本/生态对比卡，如 `$42/小时 vs 免费` 或 `英伟达+昇腾混训拆解`）。
  - 所有数字与要点须可核实（优先直取口播交接卡/稿内核实内容，或官方发布/IR/SEC/央行/权威基准），图内与审计均标注 `title`、`source`、`as_of_date`（数值图另标 `unit`），底部留足 15% 安全区。
- **Tier B2 高清照片**：1920×1080 原生可用裁切，用 Ken Burns（交替 `zoom_in`/`zoom_out`/`pan_left`/`pan_right`）生成 4–6 秒镜头。
- **Tier C AI 重建补缺**：用于无法实拍/历史重建/概念场景；可能被误认为纪实证据的画面右上角加小字「场景重建」/「Reconstruction」，来源记于外置审计。

### 2.3 FFmpeg 组装与逐页实看

使用同版的 `scripts/assemble_slide.py` 与 `scripts/render_finance_chart.py` 输出每页 `1920×1080`、`30fps`、H.264、`yuv420p`、无音频（`-an`）、`+faststart` 的 `slideN.mp4`：

```bash
python scripts/render_finance_chart.py --spec work/chart.json --output work/assets/chart.png
python scripts/assemble_slide.py --plan work/slide1_plan.json --output work/out/slide1.mp4 --qa-dir work/qa
```

`slide1_plan.json` 示例（所有路径相对于执行目录）。

```json
{"slide_id":"slide1","target_duration":8,
 "shots":[{"type":"video","path":"work/clip.mp4","start":1,"duration":4},
          {"type":"image","path":"work/scene.jpg","duration":4,"motion":"zoom_in","badge":"场景重建"}]}
```

- 默认 CRF 21，`--high-bitrate` 为 CRF 20。仅在体积受限时加 `--compact`（CRF 24，峰值 1350k，仍需实测大小）。默认拒绝竖图和竖视频，确认主体可裁后才对该镜设 `allow_portrait_crop: true`。视频先按 `crop_bottom_pct` 切底，再居中裁至 16:9。重建标注可用 `场景重建` 或 `Reconstruction`。
- 按累计时长取整到 30 fps，计划与成片均须在目标 −0.05 秒至 +5 秒内。验收平均帧率容差 0.005 fps，检查 SAR 1:1、moov 在 mdat 前、JPEG 为 RGB、图片无待应用的 EXIF 旋转。
- 图表示例仅供测试。下方数组可直接作为 `python scripts/render_finance_chart.py --batch charts.json` 的输入。双轴图用两个系列并分别指定 `unit`。遇到过长标签请精简或拆图。

```json
[
 {"output":"work/a.png","spec":{"title":"速度","source":"示例","as_of_date":"2026-01","chart_type":"hbar","value_suffix":"tokens/s","labels":["A","B"],"series":[{"values":[1250,900]}]}},
 {"output":"work/b.png","spec":{"title":"趋势","source":"示例","as_of_date":"2026-01","chart_type":"line","unit":"%","labels":["Q1","Q2"],"series":[{"values":[-3,5]}]}},
 {"output":"work/c.png","spec":{"title":"对比","source":"示例","as_of_date":"2026-01","chart_type":"grouped_bar","unit":"元","labels":["Q1","Q2"],"series":[{"name":"A","values":[3,5]},{"name":"B","values":[4,6]}]}}
]
```

三个制作脚本均支持 `--batch jobs.json`。每项含唯一 `output` 及 `spec`（组装用 `plan`），可填对象或 JSON 文件路径。共享 `--qa-dir` 时输出文件主名须唯一。批量中途失败时只重跑未完成项。

打开每页 `*_qa_sheet.jpg`（首、中、尾和每镜中点）实看，疑点另查原片，确认无黑帧、拉伸、水印、烧录字幕、图表重叠或错图；失败镜头只局部返工。

## 3. 独立封面：100% 满景大片、精准点题与 `render_thumbnail.py` 杂志风排版

每集恰一张独立 `thumbnail.png` / `.jpg` / `.jpeg`，严格 `1920×1080`、`≤50 MB`，严禁与任一 Slide 字节相同或命名为 `cover.png`，预览图不得塞进内包。**原有封面仅在通过 3A–3D 全部标准时复用；旧版方正粗黑边大字报、左侧留黑空边或跑题网图封面必须重做。**

> **核心定位**：正文重纪实，**封面是 100% 全画幅满景的现代科技/财经杂志大片海报**——画面细节铺满四边不留黑边，遮住下方视频标题单看封面 1 秒就能读懂「讲谁的什么大事、为什么必点」。

### 3A. 视觉创意（Gemini 100% 满景大片，严禁留黑空边）

- **默认首选 Gemini 原生满景大片**：围绕核心冲突生成高对比、强景深、电影级光影的 `1920×1080` 全画幅主视觉，**主体与环境细节必须连续铺满四边直抵左右与上下边界——严禁在左侧、底部或角落留黑空区、严禁黑边渐隐面板**。
- **严禁跑题与廉价凑数网图**：封杀落灰家用路由器、奇怪头盔、无关政治/欧盟旗帜会议照、昏暗同质化机房走廊、灰蒙远景。
- **按题材具象化**：
  - 芯片/算力/开源：发光芯片、晶圆、光路主板与满景算力机柜透视，用冷暖光流表现突破或瓶颈；
  - AI 模型/软件/数学：发光几何核心、声波/界面接管设备张力、全息公式与光束；
  - 网安/漏洞/病毒：高反差数字护盾撕裂、代码流与警示红光；
  - 机器人/航天/制造：低角度戏剧化仰拍或工业金属微距强边缘光；
  - 双雄交锋（VS）：左右或斜向冷暖双阵营光影对峙与标志意象碰撞。
- **强人物才用真人**：仅专访、讲话、高层冲突或掌门人亲自站台时才让真人出镜（纯发新品/技术突破/网安漏洞不必硬塞 CEO 头）；确需真人时先核实本人长相参考，做杂志级融合或选用高质感高清近景，确保神似本人、无抠图硬缝。严禁伪造新闻台标、假彭博终端或假走势图。

### 3B. 三要素精准点题文案（彻底治好「没点题」）

单看封面 1 秒须同时传递：**① 硬锚点（必须点名公司/模型/产品/人物，严禁省成「AI」「机器大脑」「谷歌上新」）+ ② 具体硬事实或数字 + ③ 冲突/反差/痛点悬念**。

采用**顶部短标签（2–6 字，可选）+ 主标（5–10 字重拳定调，支持两行）+ 精炼副标（6–14 字补齐锚点/数字/冲突）**；主副标互补不重复、不照抄整句发布标题、严守事实与疑问语气。

- ❌ `谷歌上新 / 快两倍！` → ✅ 主标 `Gemini Helium *暴涨2倍*` ｜ 副标 `价格不变 旧旗舰五周就过时？`
- ❌ `七分钟干活 / 机器大脑` → ✅ 主标 `物理智能 *π1* 炸场` ｜ 副标 `机器人连续自主作业冲上7分钟`
- ❌ `AI挖百洞 / 防线换代` → ✅ 主标 `Gemini *48小时*挖百洞` ｜ 副标 `零日防线失效？开源与企业网络全面承压`
- ❌ `昇腾混训 / AI写算子` → ✅ 主标 `*DeepSeek* 混训破局` / `AI自己写*算子*` ｜ 副标 `英伟达+华为混训实测 算力孤岛被打破？`

### 3C. 现代杂志风排字（首选内置 `render_thumbnail.py`，零错字、去方正、去粗黑边）

- **首选路径 A（推荐，质感最稳、零错字）**：用 Gemini 生成 100% 满景无字大片底图，再调用内置纯 Pillow 脚本 `scripts/render_thumbnail.py`（见附录 D）一键排字并自动生成 QA 预览：

```json
{
  "bg_image": "work/cover_bg.jpg",
  "tag": "DeepSeek × 昇腾950DT",
  "headline": "*DeepSeek* 混训破局",
  "headline_line2": "AI自己写*算子*",
  "subtitle": "英伟达+华为混训实测  算力孤岛被打破？",
  "layout": "left",
  "theme": "amber",
  "font_style": "kinetic"
}
```

```bash
python scripts/render_thumbnail.py --spec work/cover_spec.json --output work/out/thumbnail.jpg --qa-dir work/qa
```

批量比稿用 `python scripts/render_thumbnail.py --batch covers.json --qa-dir work/qa`，打开 `comparison.jpg` 比较，橙色虚线标出时间戳禁区。可设 `bg_focus_y`（0–1，默认 0.5）调整垂直裁切，文字超宽时精简文案。

```json
[{"spec":"work/cover_left.json","output":"work/left.jpg"},{"spec":"work/cover_right.json","output":"work/right.jpg"}]
```

- **脚本内置杂志排版规范**：
  - **去方正**：`font_style: "kinetic"` 自动加载 SC 展示体或对系统黑体做 2× 超采样窄化（0.85×）+ ~8° 动能斜切 + 核心 `*高亮词*` 1.16× 放大；深度财经/悬疑专题切 `font_style: "editorial"` 使用锐利 `Noto Serif CJK SC Bold` 杂志明体；
  - **去粗黑边、满景不留黑**：零粗黑外描边；改用根据文字区局部亮度自适应的极轻羽化文字底影 + 双层柔和投影，全图细节 100% 透出直抵四边；
  - **5 主题色 + 5 版式轮换**：`theme` 可选 `cyan`（算力科技）、`amber`（芯片/商业里程碑）、`crimson`（漏洞/危机/死穴）、`emerald`（航天/科学）、`vs`（双雄对决，`*阵营1*` 蓝青 + `**阵营2**` 烈焰橙）；`layout` 可选 `left` / `right`（右上） / `bottom` / `vs`（顶部居中） / `magazine`，自动避开四边 `>=5%` 安全距与右下角 `32%×25%` YouTube 时长区。
- **备用路径 B（Gemini 一体化杂志直出）**：若直接由支持高精度中文直出的图像模型出图，须在 prompt 中明确要求满景不留黑、窄长微斜展示体、无粗黑描边；全尺寸核查若出现任意错字、缺笔、方正呆字或留黑边，立即切路径 A 重排。
- **Gemini 全画幅无字底图 Prompt 骨架**：

> Full-bleed 16:9 ultra-detailed modern tech/finance magazine photograph (1920x1080) filling 100% of the canvas edge-to-edge with continuous rich visual detail extending all the way to the left, right, top, and bottom borders — ZERO black empty void, ZERO darkened side margins, ZERO fade-to-black text zones, ZERO borders, ZERO watermarks or fake UI screenshots. [Concrete dramatic story visual — e.g. gleaming AI processor on an intricate PCB slightly right-of-center with glowing liquid-cooled server racks and optical cables stretching across the entire left side and background / cyan-vs-crimson dual-faction showdown / dramatic low-angle robotic hand or rocket close-up]. Rich directional cinema lighting, crisp micro-contrast, natural depth of field, ZERO text, ZERO letters, ZERO numbers.

### 3D. 跨期防撞图与四道验收

1. **点题盲测（一票否决）**：遮住视频标题看 1 秒，说不清「主角 + 核心事实/数字 + 冲突」即打回重写。
2. **1920×1080 全尺寸验图（一票否决）**：核查零错字/缺笔/事实错误；出现方正呆板黑体、厚重粗黑描边、左侧/底部留黑空边、跑题廉价网图、抠图硬缝或 AI 畸变直接返工。
3. **320×180 + 120×68 双尺预览**：直接查看 `render_thumbnail.py --qa-dir` 自动生成的 `*_qa_sheet.jpg`（含右下角时长遮罩模拟，严禁塞进内包）：`320×180` 主副标、数字与焦点清晰高级；`120×68` 主标大字、核心数字与主体一眼可辨。
4. **跨期防撞图**：严禁近期或同批复用同一张真人肖像；严禁连续两期同质化机房走廊；连续三期须拉开版式或主题色；批量交付拼缩略图墙目检。仅返工不合格封面，不动合格正文。

## 4. Metadata 字符预算与 Style 3 打包

每集恰一份 UTF-8 `metadata.json`：

```json
{"long":{"title":"正式 YouTube 标题（1–100 字符）","description":"自然完整的简介正文\n\n必要素材署名与许可\n\n#标签1 #标签2 #标签3"},"language":"zh"}
```

- **`long.title` 1–100 字符、`long.description` 1–5000 字符**，必须用 Python `len()` 对解析后的字符串实测（简介建议控在 3500–4500 字符内，为必需署名留预算；同类署名合法合并，禁无脑 `[:5000]` 截断许可链接）。发布标题/简介不例行宣传 AI 制作（平台/法律强制披露除外），AI 来源记于外置审计。
- **根目录标准结构**（新包直接放根目录，严禁塞入预览图、`cover.png`、审计、日志或临时文件；Windows 安全路径，1–500 文件，≤2 GiB）：

```text
001_安全标题.zip
├── original_narration.txt
├── metadata.json
├── slide1.mp4 ... slideN.mp4
├── thumbnail.jpg
└── fish_pronunciation.json  （仅原有或确需）
```

- 若原包内含既有非目标文件（含既有音频目录等），保留其原路径与字节不变。

## 5. 最终验收（跑通 `qa_gate.py release` 即 EXE 放行）

1. 完成逐页 QA 帧、封面四道验收、metadata 与授权核查后，将来源/许可、视觉占比、时长对账、封面创意/版式/验收记录写入**包外 `sources_and_audit.md`**，再回填 `plan.json` 的 `visual_qa`。将 `slides_passed` 按顺序填入核过的全部页码（从 1 开始），`cover_passed`、`metadata_passed`、`license_passed` 各自核完才设为 true。程序只能验证声明与媒体参数，无法替代实看或实机导入。
2. 对所有候选内包运行离线最终门禁：

```bash
python scripts/qa_gate.py release --plan plan.json --state original-state.json --report final-qa.json --output delivery/Batch_Output.zip
```

- **放行标准**：`qa_gate.py release` 退出 `0`、`ok: true`、`status: "PASS"` 且 `passed == expected == 本轮全部集数` 即为 EXE 导入合格成品（单集输出单 ZIP，多集打包为只含合格内包的总 ZIP 并自动做 SHA-256 回读核验）。任一集失败则 `BLOCKED` 不出总包，修对应错误后用新 `--report` 重跑。

## 6. 可选 Drive 交付（仅用户明确要求时）

默认本地打包直接提供下载，**不主动触发 Drive 写入**。仅当用户明确要求交付 Google Drive 时：优先单次上传成品 ZIP；仅单文件触达平台体积上限（约 7 MB 原始字节 / 10 MB base64）时，按集拆为最少分包上传，并核验上传完整。断点续作先读已有合格资产与报告，跳过已通过项。
