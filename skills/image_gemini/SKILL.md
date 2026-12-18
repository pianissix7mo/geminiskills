---
name: image-gemini
description: V4.6｜离线自包含的动态纪录片、科技/AI与财经视频视觉制作 + Python 程序验收（以跑通内置 qa_gate.py 为 EXE 放行标准；支持口播视觉交接卡直通、Slide 1 前30秒快节奏留存开场、财经与科技/AI 通用纯 Pillow 对比信息图 hbar/vs_card、两段式批量执行降弹窗、单修封面快车道及 100% 满景杂志风封面）。
---
# Image Gemini V4.6 — 动态视频视觉制作与离线 Python 验收

面向 EXE Style 3 动态视觉包（1080p 静音 `slideN.mp4` + 独立杂志大片封面 + `metadata.json`）的精简离线全流程规范。**先原稿预检，再生产，最后跑通内置 `scripts/qa_gate.py` 即完成 EXE 兼容放行。**

## 0. 执行原则、免审查弹窗与快捷模式

- **完全离线自包含**：不访问 GitHub，不依赖外部官方仓库；运行内置 `scripts/qa_gate.py` 通过即视为 EXE 兼容达标。单文件导入时从附录 A–D 原样提取脚本到 `scripts/` 后实际执行，禁止用人工口算或手写 JSON 冒充程序输出。
- **直通口播视觉交接卡**：若输入附带口播 Skill 的「视觉与信息图交接卡」，直接采用其中已核实的对比数据、信息图建议与封面钩子起稿，不重复联网查证。
- **最小化 Gemini Web 工具审查弹窗（两段式批量脚本纪律）**：
  1. **默认本地打包交付，不主动写 Google Drive**：工作区一次性组装、验图并跑通 `qa_gate.py` 后直接输出成品 ZIP 供下载；**仅当用户明确要求传 Drive 时**才写 Drive，且优先单次上传整包（禁止逐页散传素材、反复建子目录或逐个回读）。
  2. **两段式批量执行、少开外链**：尽量把任务合并为 2 次批量 Python 脚本执行（**第 1 批**：`qa_gate.py preflight` + 批量拉取素材 + `render_finance_chart.py`；**第 2 批**：批量 `assemble_slide.py` + `render_thumbnail.py` + `qa_gate.py release`），把 20–30 次零散工具调用压到 3–5 次；优先复用输入包合格素材 + 交接卡/稿内数据绘图表 + 稳定 API 直取源（如 Wikimedia Commons `iiurlwidth=2048`）+ Gemini 内置生图，避免逐页打开第三方随机网页。
  3. **零运行时外网装包/下字体**：封面脚本与图表/对比卡脚本均为**纯 Pillow（零 matplotlib/numpy 依赖）**，均基于本地已有字体离线渲染，不在运行时联网下载字体或第三方依赖。
- **单修封面快车道**：用户要求「只出封面 / 重做封面」时，直接跳至第 3 节——生成 1 张 100% 满景无字大片底图，调用 `scripts/render_thumbnail.py` 一次性渲染 **2–3 套不同版式/主题色/字形风格候选封面 + QA 预览拼图** 供挑选，不碰正文、不跑完整打包。其他局部任务（只修格式/只搜图/单页测试）同样严控范围，不重做合格媒体。

## 1. 原始包保护与制作前门禁（`qa_gate.py preflight`）

1. **不可变基线**：每集保留原始 ZIP 不改动（大 ZIP 套小 ZIP 先无损拆出内包，参考图包另放）；若仅给口播稿，先打成源快照 ZIP。从完整原包复制候选，保留所有非目标原始成员及相对路径，只替换 `changes` 声明的目标媒体或 `metadata.json`。
2. **原稿硬规则**：UTF-8 编码；第一非空行去开头 `#` 后须为 1–100 字真实完整主标题，严禁为 `Slide 1`、`Scene 1`、占位词或语气标签；主标题与 Slide 1 间不得有独立 `HOOK` 或孤立口播；`Slide 1..N` 连续不跳号、不重复，每页有实际可朗读正文。
3. **运行预检**：按真实任务清单建立 `plan.json`（不得从失败候选反写 `expected_ids` / `expected_title` / `expected_slides`）：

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
    "visual_qa": {"slides_passed": [1,2], "cover_passed": true, "metadata_passed": true, "license_passed": true}
  }]
}
```

- `changes` 仅列允许变更的原有成员映射（如 `{"metadata.json":"metadata.json","slide_001.png":"slide1.mp4","cover.png":"thumbnail.png"}`）；`mode` 可选 `dynamic`（默认）、`repair`（仅修格式）或 `static`；`visual_qa` 须在最后实看后填写。

```bash
python scripts/qa_gate.py preflight --plan plan.json --state original-state.json --report preflight-qa.json
```

必须真实退出 0 且 `ok: true` 才可进入生产；局部失败单列，不得删减本轮篇数伪造全通过。

## 2. 正文动态视觉、信息图表与 FFmpeg 组装

### 2.1 节奏、前 30 秒留存开场与双模式

- 自动区分**纪录片/科技模式**（目标 ≥60% 成片时长为真实非 AI 素材或程序实绘可核验信息图）与**财经模式**（股票/财报/估值/宏观；目标约 35% 实拍视频 + 30% Python 实绘数据图表 + 20% 高清实拍照片 + 15% AI 场景重建）。**科技/AI 题材每集同样默认安排 1–2 张程序实绘信息图或双阵营对比卡（`hbar` / `vs_card`）**，提供文字之外“值得暂停截图”的视觉增量。
- **Slide 1 前 30 秒高留存视觉开场**：Slide 1 镜头切分更紧凑（**3.0–4.5 秒/镜头**），前 5 秒首镜头必须直接视觉呼应封面核心冲突、数字或对决焦点，严禁拿缓慢通用空镜或平淡远景敷衍开场。
- **时长估算**：先剥离方括号语气标签与空白，中文按 `含标点字符数 / 4.8`（或仅 CJK/字母数字 `/ 4.5`）、英文按 `词数 / 2.4` 估算 `T`（最低 5 秒；若原包自带每页音频则用 `ffprobe` 实测时长）。目标视频时长 `T_target = T + 1.5s`（重停顿 `T + 2.0s`，最低 `T + 1.0s`），严禁靠末帧冻结补长度。
- **镜头切分**：常规镜头 4–6 秒（约 `max(1, round(T_target / 5))` 个），核心信息图/对比卡可停留 7–11 秒（`gentle_zoom`）。广景、环境、特写、信息图交替，禁止同集重复素材或连续三镜头雷同；画面铺满 16:9 四边，**底部 15% 保持干净留给字幕**（禁黑边、字幕盒、灰条遮罩）。

### 2.2 素材授权与三级来源

正文外部视频、照片及封面直接拼入的外部原图须核实商用且允许修改的许可（优先 PD / CC0 / CC BY / 合规 Pexels / Pixabay；拒未知许可、editorial-only、CC BY-NC、CC BY-ND、水印图及盗录流媒体；CC BY-SA 须履行署名与 ShareAlike）。

- **Tier A 实拍视频**：横屏或干净 16:9 裁切（1080p 优先，历史档案最低 720p），无水印/烧录字幕（极细边缘文字最多 `crop_bottom_pct <= 0.10`）；远程长片只截 7.5–8 秒片段。
- **Tier B1 Python 实绘信息图与对比卡（财经与科技/AI 通用）**：使用纯 Pillow 脚本 `scripts/render_finance_chart.py`（见附录 C）实绘 1920×1080 深色广播级视觉，**严禁 AI 画数据图或伪造终端截图**。支持 6 种图型：
  - 财经/趋势：`line`、`bar`、`grouped_bar`、`dual_line`；
  - **科技/AI 对比专用**：`hbar`（性能/速度/定价横条对比）与 `vs_card`（双阵营架构/成本/生态对比卡，如 `$42/小时 vs 免费` 或 `英伟达+昇腾混训拆解`）。
  - 所有数字与要点须可核实（优先直取口播交接卡/稿内核实内容，或官方发布/IR/SEC/央行/权威基准），图内与审计均标注 `title`、`source`、`as_of_date`（数值图另标 `unit`），底部留足 15% 安全区。
- **Tier B2 高清照片**：1920×1080 原生可用裁切，用 Ken Burns（交替 `zoom_in`/`zoom_out`/`pan_left`/`pan_right`）生成 4–6 秒镜头。
- **Tier C AI 重建补缺**：用于无法实拍/历史重建/概念场景；可能被误认为纪实证据的画面右上角加小字「场景重建」/「Reconstruction」，来源记于外置审计。

### 2.3 FFmpeg 组装与逐页实看

使用已有或附录的 `scripts/assemble_slide.py` 与 `scripts/render_finance_chart.py` 输出每页 `1920×1080`、`30fps`、H.264、`yuv420p`、无音频（`-an`）、`+faststart` 的 `slideN.mp4`：

```bash
python scripts/render_finance_chart.py --spec work/chart.json --output work/assets/chart.png
python scripts/assemble_slide.py --plan work/slide1_plan.json --output work/out/slide1.mp4 --qa-dir work/qa
```

把每页 `first/mid/last` QA 帧拼成联系表实际目检，确认无黑帧、拉伸、水印、烧录字幕、图表重叠或错图；失败镜头只局部返工。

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

- **脚本内置杂志排版规范**：
  - **去方正**：`font_style: "kinetic"` 自动加载 SC 展示体或对系统黑体做 2× 超采样窄化（0.85×）+ ~8° 动能斜切 + 核心 `*高亮词*` 1.16× 放大；深度财经/悬疑专题切 `font_style: "editorial"` 使用锐利 `Noto Serif CJK SC Bold` 杂志明体；
  - **去粗黑边、满景不留黑**：零粗黑外描边；改用根据文字区局部亮度自适应的极轻羽化文字底影 + 双层柔和投影，全图细节 100% 透出直抵四边；
  - **5 主题色 + 4 版式轮换**：`theme` 可选 `cyan`（算力科技）、`amber`（芯片/商业里程碑）、`crimson`（漏洞/危机/死穴）、`emerald`（航天/科学）、`vs`（双雄对决，`*阵营1*` 蓝青 + `**阵营2**` 烈焰橙）；`layout` 可选 `left` / `bottom` / `vs` / `magazine`，自动避开四边 `>=5%` 安全距与右下角 `32%×25%` YouTube 时长区。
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

1. 完成逐页 QA 帧、封面四道验收、metadata 与授权核查后，将来源/许可、视觉占比、时长对账、封面创意/版式/验收记录写入**包外 `sources_and_audit.md`**，再回填 `plan.json` 的 `visual_qa`。
2. 对所有候选内包运行离线最终门禁：

```bash
python scripts/qa_gate.py release --plan plan.json --state original-state.json --report final-qa.json --output delivery/Batch_Output.zip
```

- **放行标准**：`qa_gate.py release` 退出 `0`、`ok: true`、`status: "PASS"` 且 `passed == expected == 本轮全部集数` 即为 EXE 导入合格成品（单集输出单 ZIP，多集打包为只含合格内包的总 ZIP 并自动做 SHA-256 回读核验）。任一集失败则 `BLOCKED` 不出总包，修对应错误后用新 `--report` 重跑。

## 6. 可选 Drive 交付（仅用户明确要求时）

默认本地打包直接提供下载，**不主动触发 Drive 写入**。仅当用户明确要求交付 Google Drive 时：优先单次上传成品 ZIP；仅单文件触达平台体积上限（约 7 MB 原始字节 / 10 MB base64）时，按集拆为最少分包上传，并核验上传完整。断点续作先读已有合格资产与报告，跳过已通过项。

## 附录 A：内嵌完整校验器（必须实际运行）

文件名：`scripts/qa_gate.py`。仅单文件导入时，原样保存下方源码到 `scripts/qa_gate.py` 并运行，禁止删改绕过检查。

```python
#!/usr/bin/env python3
"""Image Gemini V4.6 offline Style 3 QA gate (self-contained, zero GitHub dependency)."""
import argparse, hashlib, io, json, math, os, re, shutil, stat, subprocess, sys, tempfile, zipfile
from pathlib import Path, PurePosixPath
from fractions import Fraction

VERSION = 'Image Gemini V4.6'
SLIDE = re.compile(r'^\s*#{0,6}\s*(?:【|\[)?\s*(?:Slide|Scene)\s*(\d+)(?:\s*[｜|:：\-–—]\s*.*|\s*[】\]]\s*|\s*)$', re.I)
MEDIA = re.compile(r'^(?:slide|scene)[-_ ]*0*([1-9]\d*)(?:[-_ ][^.]*)?\.(png|jpg|jpeg|webp|mp4)$', re.I)
TAG = re.compile(r'\[(?=[^\[\]\r\n]*[^\W\d_])[^\[\]\r\n]+\]')
RULE = re.compile(r'\s*[-*_]{3,}\s*')
HOOK = re.compile(r'^\s*(?:#+\s*)?[【\[]?\s*HOOK\b', re.I)
PLACEHOLDER = re.compile(r'(?i)(?:\*{1,2})?(?:title|untitled|video title|slideshow title|episode\s*\d+|ep\s*\d+|标题|主标题|视频标题|未命名)(?:\*{1,2})?')
NARR = {'original_narration.txt', 'narration.txt'}
IMG = {'.png', '.jpg', '.jpeg', '.webp'}
MEDIA_EXT = IMG | {'.mp4'}
AUDIO = {'.mp3', '.wav', '.m4a', '.aac', '.flac', '.ogg', '.opus', '.wma', '.aiff', '.aif', '.alac', '.m4b', '.webm'}


def require(ok, msg):
    if not ok: raise ValueError(msg)


def sha_stream(f):
    h = hashlib.sha256()
    for b in iter(lambda: f.read(1024 * 1024), b''): h.update(b)
    return h.hexdigest()


def sha_file(p):
    with open(p, 'rb') as f: return sha_stream(f)


def base(n): return PurePosixPath(n).name.casefold()
def ext(n): return PurePosixPath(n).suffix.casefold()
def parent(n): return PurePosixPath(n).parent


def json_load(raw):
    def unique(pairs):
        out = {}
        for k, v in pairs:
            require(k not in out, f'duplicate JSON key: {k}')
            out[k] = v
        return out
    def invalid(v): raise ValueError(f'invalid JSON constant: {v}')
    return json.loads(raw.decode('utf-8-sig'), object_pairs_hook=unique, parse_constant=invalid)


def json_file(p): return json_load(Path(p).read_bytes())
def write_new(p, data):
    with open(p, 'x', encoding='utf-8') as f: json.dump(data, f, ensure_ascii=False, indent=2)


def inventory(z):
    entries = z.infolist(); count = sum(not i.is_dir() for i in entries)
    require(1 <= count <= 500 and len(entries) <= 1000, 'ZIP file count outside 1–500 or >1000 total entries')
    require(sum(i.file_size for i in entries if not i.is_dir()) <= 2 * 1024**3, 'ZIP exceeds 2 GiB uncompressed')
    out = {}; seen = set(); kinds = {}
    for i in entries:
        n = i.orig_filename; parts = n.rstrip('/').split('/')
        require(n == i.filename and not n.startswith('/') and '\\' not in n and n.casefold() != '.extracted-ok' and not re.search(r'[\x00-\x1f<>:"|?*]', n) and all(p not in ('', '.', '..') and p == p.rstrip(' .') and not re.fullmatch(r'(?i)(CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9])(?:\..*)?', p) for p in parts), f'unsafe Windows ZIP path: {n}')
        key = n.rstrip('/').casefold(); require(key not in seen, f'duplicate/case collision: {n}'); seen.add(key)
        mode = (i.external_attr >> 16) & 0o170000
        require(mode not in {stat.S_IFLNK, stat.S_IFCHR, stat.S_IFBLK, stat.S_IFIFO, stat.S_IFSOCK}, f'unsafe special member: {n}')
        require(not i.flag_bits & 1, f'encrypted member: {n}')
        kinds[key] = i.is_dir()
        with z.open(i) as f: digest = sha_stream(f)
        out[n] = {'size': i.file_size, 'sha256': digest, 'directory': i.is_dir()}
    for key in kinds:
        for p in PurePosixPath(key).parents:
            if str(p) != '.': require(kinds.get(str(p), True), f'file/directory path collision: {key}')
    return out


def files(inv): return [n for n, v in inv.items() if not v['directory']]
def one(names, nameset, label):
    hits = [n for n in names if base(n) in nameset]; require(len(hits) == 1, f'{label}: expected exactly one, got {hits}'); return hits[0]


def narration(raw):
    lines = raw.decode('utf-8-sig').splitlines()
    i = next((i for i, l in enumerate(lines) if l.strip()), None)
    require(i is not None, 'SLIDESHOW_NARRATION: empty')
    line = lines[i]; title = line.strip().lstrip('#').strip()
    require(title and len(title) <= 100 and not SLIDE.match(line.replace('**', '')) and not TAG.fullmatch(title), f'SLIDESHOW_TITLE: invalid first nonempty line {line!r} ({len(title)} chars)')
    require(not PLACEHOLDER.fullmatch(title), 'SLIDESHOW_TITLE: placeholder main title')
    require(not any(HOOK.match(l) for l in lines), 'SLIDESHOW_HOOK: independent HOOK')
    heads = [(j, int(m.group(1))) for j, l in enumerate(lines) if (m := SLIDE.match(l.replace('**', '')))]
    require(heads and [n for _, n in heads] == list(range(1, len(heads) + 1)), 'SLIDESHOW_SCENES: missing/nonconsecutive/duplicate Slide numbers')
    require(not any(l.strip() and not RULE.fullmatch(l) for l in lines[i + 1:heads[0][0]]), 'SLIDESHOW_PRELUDE: orphan prelude')
    bodies = []
    for j, (start, n) in enumerate(heads):
        end = heads[j + 1][0] if j + 1 < len(heads) else len(lines)
        body = '\n'.join(l for l in lines[start + 1:end] if not RULE.fullmatch(l)).strip()
        require(body and TAG.sub('', body).strip(), f'SLIDESHOW_BODY: Slide {n} has no spoken body'); bodies.append(body)
    return title, bodies


def metadata(z, n):
    m = json_load(z.read(n)); require(isinstance(m, dict), 'SLIDESHOW_METADATA: must be object'); d = m.get('long')
    require(isinstance(d, dict), 'SLIDESHOW_METADATA: missing long object')
    title, desc = d.get('title'), d.get('description')
    require(isinstance(title, str) and title.strip() and 1 <= len(title) <= 100, 'SLIDESHOW_METADATA: long.title must be 1–100 characters')
    require(isinstance(desc, str) and desc.strip() and 1 <= len(desc) <= 5000, f'SLIDESHOW_METADATA: long.description must be 1–5000 characters (actual {len(desc) if isinstance(desc, str) else "not a string"})')
    require('language' not in m or m['language'] in ('zh', 'en'), 'SLIDESHOW_LANGUAGE: only zh/en')
    return m, {'title_chars': len(title), 'description_chars': len(desc), 'description_utf8_bytes': len(desc.encode('utf-8'))}


def local_target(n):
    return ext(n) in MEDIA_EXT and (MEDIA.fullmatch(PurePosixPath(n).name) or PurePosixPath(n).stem.casefold() in ('thumbnail', 'cover'))


def asset_role(n):
    m = MEDIA.fullmatch(PurePosixPath(n).name)
    return ('slide', int(m.group(1))) if m else ('cover', 0) if local_target(n) else None


def preflight(ep):
    p = Path(ep['source']).resolve(); require(p.is_file(), f'missing source {p}')
    with zipfile.ZipFile(p) as z:
        inv = inventory(z); names = files(inv); hits = [n for n in names if base(n) in NARR]
        require(len(hits) <= 1, 'SLIDESHOW_NARRATION: ambiguous source narration')
        n = hits[0] if hits else ep.get('source_narration')
        require(n in names, 'no original narration; specify exact source_narration')
        title, bodies = narration(z.read(n))
        require(ep['expected_title'] == title, f'main title differs from expected_title: {title!r}')
        require(type(ep['expected_slides']) is int and len(bodies) == ep['expected_slides'], 'Slide count differs from expected_slides')
        changes = ep.get('changes', {}); require(isinstance(changes, dict), 'changes must be an object')
        for old, new in changes.items():
            require(old in names and isinstance(new, str), 'authorized change must refer to an existing file and nonempty destination')
            if base(old) == 'metadata.json': require(new == old, 'metadata may only be edited in place')
            else: require(local_target(old) and local_target(new) and asset_role(old) == asset_role(new) and parent(old) == parent(new), f'not a same-role authorized media change: {old} -> {new}')
        require(len(set(changes.values())) == len(changes), 'duplicate change destinations')
        require(all(new == old or new not in inv for old, new in changes.items()), 'change destination collides with existing member')
        exact = ep.get('byte_exact_renames', True); require(type(exact) is bool, 'byte_exact_renames must be boolean')
        return {'source': str(p), 'source_sha256': sha_file(p), 'members': inv, 'narration': n, 'title': title, 'slides': len(bodies), 'changes': changes, 'byte_exact_renames': exact}


def run(cmd, logs):
    cmd = [str(x) for x in cmd]
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=900)
        logs.append({'command': cmd, 'exit_code': p.returncode, 'stdout': p.stdout, 'stderr': p.stderr})
        require(p.returncode == 0, f'command failed ({p.returncode}): {cmd[0]}: {p.stderr[-500:]} {p.stdout[-500:]}'); return p.stdout
    except (OSError, subprocess.TimeoutExpired) as e:
        logs.append({'command': cmd, 'exit_code': None, 'error': str(e)}); raise


def probe(z, n, folder, logs):
    p = folder / ('media' + ext(n))
    with z.open(n) as src, p.open('wb') as dst: shutil.copyfileobj(src, dst)
    try: return json.loads(run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', p], logs))
    finally: p.unlink(missing_ok=True)


def finite_positive(v):
    try: return math.isfinite(float(v)) and float(v) > 0
    except (TypeError, ValueError): return False


def mp4(z, n, folder, logs, target=None):
    data = probe(z, n, folder, logs); s = data.get('streams', []); videos = [v for v in s if v.get('codec_type') == 'video']
    require(len(videos) == 1, f'SLIDESHOW_VIDEO: {n}: not one video stream')
    v = videos[0]; durations = [float(t) for t in (v.get('duration'), data.get('format', {}).get('duration')) if finite_positive(t)]
    require(durations and max(durations) <= 7200, f'SLIDESHOW_VIDEO: invalid duration {n}')
    duration = min(durations); require((v.get('width'), v.get('height')) == (1920, 1080), f'{n}: resolution is not 1920x1080')
    require(not any(x.get('codec_type') == 'audio' for x in s), f'{n}: has an audio track')
    require(v.get('codec_name') == 'h264' and v.get('pix_fmt') == 'yuv420p', f'{n}: must be H.264 yuv420p')
    require(Fraction(v.get('avg_frame_rate', '0/1')) == 30, f'{n}: must be 30fps')
    if target is not None: require(duration + 0.05 >= target, f'{n}: {duration:.3f}s shorter than planned {target:.3f}s')
    return {'duration': duration, 'width': v['width'], 'height': v['height'], 'fps': 30, 'codec': 'h264', 'audio': False, 'target_duration': target}


def image(z, n):
    from PIL import Image
    raw = z.read(n)
    with Image.open(io.BytesIO(raw)) as im:
        require(im.format == {'.png': 'PNG', '.jpg': 'JPEG', '.jpeg': 'JPEG', '.webp': 'WEBP'}[ext(n)], f'{n}: incorrect actual format')
        require(im.size == (1920, 1080), f'{n}: expected 1920x1080, got {im.size}'); im.verify()
    with Image.open(io.BytesIO(raw)) as im: im.load()
    return {'width': 1920, 'height': 1080}


def final_check(ep, old, candidate, logs):
    with zipfile.ZipFile(candidate) as z, tempfile.TemporaryDirectory(prefix='gemini-probe-') as td:
        folder = Path(td); inv = inventory(z); names = files(inv); changes = old['changes']; protected = old['members']
        for n, v in protected.items():
            if n in changes:
                new = changes[n]; require(new in inv, f'authorized output missing: {new}')
                if new != n: require(n not in inv, f'old target alias still present: {n}')
                if new != n and ext(new) == ext(n) and old['byte_exact_renames']: require(inv[new] == v, f'visual rename changed bytes: {n}')
            else: require(inv.get(n) == v, f'PROTECTED_MEMBER_CHANGED_OR_MISSING: {n}')
        n = one(names, NARR, 'SLIDESHOW_NARRATION'); require(inv[n] == protected[old['narration']] and parent(n) == parent(old['narration']), 'frozen narration changed/relocated')
        title, bodies = narration(z.read(n)); require(title == old['title'] and len(bodies) == old['slides'], 'title/Slide mismatch')
        m = one(names, {'metadata.json'}, 'SLIDESHOW_METADATA'); meta, mlen = metadata(z, m)
        if m in protected and m in changes:
            with zipfile.ZipFile(old['source']) as original: orig = json_load(original.read(m))
            require({k: v for k, v in orig.items() if k != 'long'} == {k: v for k, v in meta.items() if k != 'long'}, 'non-publishing metadata fields changed')
            require({k: v for k, v in orig.get('long', {}).items() if k not in ('title', 'description')} == {k: v for k, v in meta['long'].items() if k not in ('title', 'description')}, 'non-target long metadata fields changed')
        pron = [p for p in names if base(p) == 'fish_pronunciation.json']; require(len(pron) <= 1, 'duplicate fish_pronunciation.json')
        if pron:
            v = json_load(z.read(pron[0])); require(isinstance(v, dict) and set(v) == {'slides'} and isinstance(v['slides'], dict), 'invalid fish_pronunciation.json')
            for k, items in v['slides'].items():
                require(re.fullmatch(r'[1-9]\d*', k) and int(k) <= len(bodies) and isinstance(items, list), 'invalid pronunciation Slide')
                for x in items: require(isinstance(x, dict) and isinstance(x.get('original'), str) and isinstance(x.get('spoken'), str) and x.get('kind', 'pronunciation') in ('pronunciation', 'spoken_link', 'english_number'), 'invalid pronunciation replacement')
        slides = {}; covers = []
        for f in names:
            if ext(f) not in MEDIA_EXT: continue
            match = MEDIA.fullmatch(PurePosixPath(f).name)
            if match:
                i = int(match.group(1)); require(i not in slides, f'SLIDESHOW_MEDIA_DUPLICATE: Slide {i}'); slides[i] = f
            elif PurePosixPath(f).stem.casefold() == 'thumbnail' and ext(f) in {'.png', '.jpg', '.jpeg'}: covers.append(f)
            else: raise ValueError(f'SLIDESHOW_MEDIA_NAME: {f}')
        require(set(slides) == set(range(1, len(bodies) + 1)), f'SLIDESHOW_MEDIA_COUNT: {sorted(slides)}')
        require(len(covers) == 1, 'SLIDESHOW_THUMBNAIL: require one independent thumbnail')
        cover = covers[0]; require(inv[cover]['size'] <= 50_000_000, 'thumbnail > 50 MB'); image(z, cover)
        require(inv[cover]['sha256'] not in {inv[f]['sha256'] for f in slides.values()}, 'thumbnail duplicates Slide')
        mode = ep.get('mode', 'dynamic'); require(mode in ('dynamic', 'repair', 'static'), 'unknown mode')
        targets = ep.get('target_durations')
        if mode == 'dynamic':
            require(isinstance(targets, list) and len(targets) == len(bodies) and all(finite_positive(x) for x in targets), 'dynamic production requires exact per-Slide duration plan')
        results = []
        for i, f in sorted(slides.items()):
            if mode == 'dynamic': require(base(f) == f'slide{i}.mp4', f'noncanonical dynamic output: {f}')
            target = float(targets[i - 1]) if targets is not None else None
            res = mp4(z, f, folder, logs, target) if ext(f) == '.mp4' else image(z, f)
            results.append({'slide': i, 'file': f, **res})
        allowed = set(slides.values()) | {n, m, cover} | set(changes.values())
        for f in set(inv) - set(protected):
            require(f in allowed or (inv[f]['directory'] and any(x.startswith(f) for x in allowed)), f'unexpected added member: {f}')
        if mode == 'dynamic' and not any(ext(x) in AUDIO for x in files(protected)) and parent(old['narration']) == PurePosixPath('.'):
            require(all(parent(f) == PurePosixPath('.') for f in allowed), 'new ordinary package must use root layout')
        review = ep.get('visual_qa', {}); require(review.get('slides_passed') == list(range(1, len(bodies) + 1)) and review.get('cover_passed') is True and review.get('metadata_passed') is True and review.get('license_passed') is True, 'VISUAL_QA_UNVERIFIED: missing actual visual/metadata/license review')
        return {'title': title, 'slides': len(bodies), 'metadata': mlen, 'media': results, 'protected_members': len(protected) - len(changes), 'preservation': 'PASS', 'zip_crc': 'PASS', 'sha256': sha_file(candidate)}


def main():
    p = argparse.ArgumentParser(description=__doc__); p.add_argument('mode', choices=['preflight', 'release']); p.add_argument('--plan', required=True); p.add_argument('--state', required=True); p.add_argument('--report', required=True); p.add_argument('--output'); a = p.parse_args()
    report = {'version': VERSION, 'mode': a.mode, 'ok': False, 'status': 'BLOCKED', 'episodes': []}; out = Path(a.output).resolve() if a.output else None; created = False; reserved = False
    try:
        plan = json_file(a.plan); eps = plan['episodes']; ids = [e['id'] for e in eps]; require(ids and len(ids) == len(set(ids)) and ids == plan['expected_ids'], 'requested episode set mismatch'); report['expected'] = len(ids)
        paths = [Path(a.plan).resolve(), Path(a.state).resolve(), Path(a.report).resolve()] + ([out] if out else [])
        inputs = {Path(e[k]).resolve() for e in eps for k in ('source', 'candidate') if e.get(k)}
        require(len(paths) == len(set(paths)) and not set(paths) & inputs, 'plan/state/report/output overlaps another path or input')
        require(not Path(a.report).exists(), 'report must be new'); require(a.mode == 'preflight' or out is not None, 'release requires output path'); require(a.mode != 'preflight' or out is None, 'preflight must not output ZIP'); require(not out or (out.suffix.lower() == '.zip' and not out.exists()), 'output must be new ZIP')
        write_new(a.report, {'ok': False, 'status': 'IN_PROGRESS_OR_INTERRUPTED'}); reserved = True
        state = {'version': VERSION, 'ids': ids, 'episodes': {}} if a.mode == 'preflight' else json_file(a.state)
        require(state['version'] == VERSION and state['ids'] == ids, 'preflight scope/version mismatch')
        if a.mode == 'preflight': require(not Path(a.state).exists(), 'state already exists')
        else: require(set(state['episodes']) == set(ids), 'not all episodes passed preflight')
        with tempfile.TemporaryDirectory(prefix='gemini-release-') as tmp:
            staged = []
            for i, ep in enumerate(eps):
                row = {'id': ep['id'], 'ok': False, 'commands': []}; report['episodes'].append(row)
                try:
                    old = preflight(ep)
                    if a.mode == 'preflight':
                        state['episodes'][ep['id']] = old; row.update(title=old['title'], slides=old['slides'])
                    else:
                        require(old == state['episodes'][ep['id']], 'immutable source or authorization changed since preflight')
                        cand = Path(ep['candidate']).resolve(); require(cand.suffix.lower() == '.zip', 'candidate is not ZIP'); require(cand.name.casefold() not in [x.name.casefold() for x in staged], 'duplicate candidate filenames')
                        stage = Path(tmp) / str(i) / cand.name; stage.parent.mkdir(); shutil.copyfile(cand, stage)
                        row.update(final_check(ep, old, stage, row['commands'])); staged.append(stage)
                    row['ok'] = True
                except Exception as e: row['error'] = f'{type(e).__name__}: {e}'
            report['passed'] = sum(r['ok'] for r in report['episodes']); require(report['passed'] == len(ids), f'batch blocked: {report["passed"]}/{len(ids)}')
            if a.mode == 'preflight': write_new(a.state, state); report['status'] = 'PREFLIGHT_PASS'
            else:
                report['status'] = 'PASS'
                out.parent.mkdir(parents=True, exist_ok=True)
                with tempfile.NamedTemporaryFile(dir=out.parent, suffix='.zip', delete=False) as f: temp = Path(f.name)
                try:
                    if len(staged) == 1:
                        shutil.copyfile(staged[0], temp); require(sha_file(temp) == report['episodes'][0]['sha256'], 'final ZIP hash mismatch')
                    else:
                        with zipfile.ZipFile(temp, 'w', compression=zipfile.ZIP_STORED) as z:
                            for x in staged: z.write(x, x.name)
                        with zipfile.ZipFile(temp) as z:
                            require(z.namelist() == [x.name for x in staged], 'outer ZIP inventory mismatch')
                            for x, row in zip(staged, report['episodes']):
                                with z.open(x.name) as f: require(sha_stream(f) == row['sha256'], 'outer ZIP inner hash mismatch')
                    report['output_sha256'] = sha_file(temp); require(not out.exists(), 'output appeared during processing'); os.replace(temp, out); created = True; report['output'] = str(out)
                finally: temp.unlink(missing_ok=True)
        report['ok'] = True
    except Exception as e: report['error'] = f'{type(e).__name__}: {e}'; report['status'] = 'BLOCKED'
    try:
        if reserved and Path(a.report).is_file() and json_file(a.report) == {'ok': False, 'status': 'IN_PROGRESS_OR_INTERRUPTED'}:
            Path(a.report).write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
        elif not Path(a.report).exists(): write_new(a.report, report)
        else: raise ValueError('report path already occupied')
    except Exception:
        if created: out.unlink(missing_ok=True)
        raise
    print(json.dumps({k: report.get(k) for k in ('ok', 'status', 'passed', 'expected', 'error')}, ensure_ascii=False)); return 0 if report['ok'] else 2


if __name__ == '__main__': sys.exit(main())
```

## 附录 B：离线动态组装辅助脚本

文件名：`scripts/assemble_slide.py`。已有本地脚本时直接沿用，否则提取使用。

```python
#!/usr/bin/env python3
"""Offline silent multi-shot 1080p slide assembler."""
import argparse,json,math,shutil,subprocess,tempfile
from pathlib import Path

def run(c):
    p=subprocess.run([str(x) for x in c],capture_output=True,text=True)
    if p.returncode:raise RuntimeError(p.stderr[-3000:])
    return p.stdout

def probe(p):
    a=json.loads(run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',p]));v=[x for x in a['streams'] if x['codec_type']=='video'];
    if len(v)!=1:raise ValueError('expected one video stream')
    return {'duration':float(a['format']['duration']),'width':v[0]['width'],'height':v[0]['height'],'has_audio':any(x['codec_type']=='audio' for x in a['streams'])}

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--plan',required=True);ap.add_argument('--output',required=True);ap.add_argument('--qa-dir');ap.add_argument('--high-bitrate',action='store_true');a=ap.parse_args();plan=json.loads(Path(a.plan).read_text(encoding='utf-8-sig'));out=Path(a.output).resolve();out.parent.mkdir(parents=True,exist_ok=True)
    if out.exists():raise ValueError('use new output path; do not overwrite accepted media')
    target=float(plan['target_duration']);shots=plan['shots'];assert shots and math.isfinite(target) and target>0
    flags=['-c:v','libx264','-preset','fast' if a.high_bitrate else 'veryfast','-crf','20' if a.high_bitrate else '24']+([] if a.high_bitrate else ['-maxrate','1350k','-bufsize','2700k'])+['-r','30','-video_track_timescale','30000','-pix_fmt','yuv420p','-an','-threads','2']
    with tempfile.TemporaryDirectory(prefix='assemble-') as td:
        root=Path(td);segments=[]
        for i,s in enumerate(shots):
            src=Path(s['path']).resolve();d=float(s['duration']);assert src.is_file() and math.isfinite(d) and d>=1
            seg=root/f'seg{i:03d}.mp4';cmd=['ffmpeg','-nostdin','-y','-v','error','-filter_threads','2']
            if s['type']=='video':
                start=float(s.get('start',0));avail=probe(src)['duration'];assert 0<=start<avail and avail-start+0.05>=d,'insufficient clip length'
                crop=float(s.get('crop_bottom_pct',0));assert 0<=crop<=0.10
                vf='scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080'
                if crop:
                    w,h=(math.ceil(x/(1-crop)/2)*2 for x in (1920,1080));vf=f'scale={w}:{h}:force_original_aspect_ratio=increase,crop=1920:1080:(iw-1920)/2:0'
                cmd+=['-ss',str(start),'-i',src,'-t',str(d),'-vf',vf+',fps=30,setsar=1,format=yuv420p']
            elif s['type']=='image':
                frames=round(d*30);motion=s.get('motion','zoom_in');assert motion in ('zoom_in','zoom_out','pan_left','pan_right','gentle_zoom')
                zoom={'zoom_in':f'1+0.08*on/{frames}','zoom_out':f'1.08-0.08*on/{frames}','gentle_zoom':f'1+0.03*on/{frames}','pan_left':'1.08','pan_right':'1.08'}[motion]
                x={'pan_left':f'(iw-iw/zoom)*(1-on/{frames})','pan_right':f'(iw-iw/zoom)*on/{frames}'}.get(motion,'iw/2-iw/zoom/2')
                vf=f"scale=2560:1440:force_original_aspect_ratio=increase,crop=2560:1440,zoompan=z='{zoom}':x='{x}':y='ih/2-ih/zoom/2':d={frames}:s=1920x1080:fps=30,setsar=1,format=yuv420p"
                cmd+=['-i',src,'-vf',vf,'-frames:v',str(frames)]
            else:raise ValueError('unknown shot type')
            run(cmd+flags+[seg]);segments.append(seg)
        listing=root/'concat.txt';listing.write_text(''.join(f"file '{x.name}'\n" for x in segments),encoding='utf-8');temp=root/'final.mp4'
        run(['ffmpeg','-nostdin','-y','-v','error','-f','concat','-safe','0','-i',listing,'-c','copy','-an','-movflags','+faststart',temp]);q=probe(temp)
        assert q['duration']+0.05>=target and (q['width'],q['height'])==(1920,1080) and not q['has_audio'],'final media QA failed'
        frames=[]
        if a.qa_dir:
            dest=Path(a.qa_dir);dest.mkdir(parents=True,exist_ok=True)
            for label,t in [('first',min(.2,q['duration']/10)),('mid',q['duration']/2),('last',max(0,q['duration']-.3))]:
                f=dest/f"{plan.get('slide_id',out.stem)}_{label}.jpg";run(['ffmpeg','-nostdin','-y','-v','error','-ss',str(t),'-i',temp,'-frames:v','1','-q:v','3',f]);assert f.is_file() and f.stat().st_size;frames.append(str(f))
        shutil.copyfile(temp,out)
    print(json.dumps({'ok':True,'output':str(out),'target_duration':target,'actual_duration':q['duration'],'width':q['width'],'height':q['height'],'has_audio':q['has_audio'],'shot_count':len(shots),'size_bytes':out.stat().st_size,'qa_frames':frames},ensure_ascii=False))
if __name__=='__main__':main()
```

## 附录 C：离线财经与科技/AI 信息图脚本（纯 Pillow，支持 `hbar`/`vs_card`）

文件名：`scripts/render_finance_chart.py`。已有本地脚本时直接沿用，否则提取使用。

```python
#!/usr/bin/env python3
"""Render 1920x1080 broadcast-grade Finance & Tech/AI charts and VS comparison cards (pure Pillow).

Zero matplotlib/numpy dependencies. Enforces verifiable source & as_of_date metadata, dark editorial
aesthetic, verified SC CJK font loading, and a strictly clean bottom 15% safe zone for EXE subtitles.

Supported chart_type values:
- "line" | "bar" | "grouped_bar" | "dual_line" : classic financial/trend data charts
- "hbar"    : horizontal tech/AI benchmark, speed, or pricing comparison bars
- "vs_card" : two-column tech/product/architecture VS comparison card

VS card spec example:
{
  "chart_type": "vs_card",
  "title": "AI 接管电脑正面交锋：成本与能力对比",
  "subtitle": "同一天发布的两条产品路线",
  "source": "OpenAI / Google 官方发布说明",
  "as_of_date": "2026-12-15",
  "left":  {"name": "OpenAI 语音接管", "highlight": "$42 / 小时", "color": "#38BDF8", "points": ["按小时计费面向重度专业场景", "主打端到端语音控制桌面", "API 与算力门槛较高"]},
  "right": {"name": "Google 免费方案", "highlight": "$0 免费开放", "color": "#F59E0B", "points": ["零付费门槛直接拉新", "深度集成浏览器与生态", "主打高频轻任务普及"]}
}
"""
import argparse
import json
import math
import os
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1920, 1080
SAFE_BOT_Y = int(H * 0.84)  # Strictly above bottom 15% EXE subtitle zone

PALETTE = ["#38BDF8", "#F59E0B", "#34D399", "#F87171", "#A78BFA"]
BG = (10, 15, 28)
PANEL = (17, 25, 44)
CARD = (20, 30, 52)
GRID = (36, 50, 78)
TXT = (248, 250, 252)
MUTED = (148, 163, 184)


def hex_rgb(c: str) -> tuple[int, int, int]:
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def pick_cjk_fonts() -> tuple[tuple[str, int], tuple[str, int]]:
    def find(cands):
        for p in cands:
            if not os.path.isfile(p):
                continue
            best = 0
            if p.lower().endswith(".ttc"):
                for idx in range(8):
                    try:
                        f = ImageFont.truetype(p, 28, index=idx)
                        fam = " ".join(str(x) for x in f.getname())
                        if "SC" in fam and "Mono" not in fam:
                            best = idx
                            break
                    except Exception:
                        break
            return p, best
        raise FileNotFoundError("No usable CJK font found.")

    bold = find([
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
        "/usr/share/fonts/truetype/noto/NotoSansCJK-Bold.ttc",
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc",
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
        "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc",
        "C:/Windows/Fonts/msyhbd.ttc",
        "C:/Windows/Fonts/msyh.ttc",
    ])
    reg = find([
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
        "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc",
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc",
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
        "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc",
        "C:/Windows/Fonts/msyh.ttc",
    ])
    return bold, reg


def font(spec: tuple[str, int], size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(spec[0], max(12, int(size)), index=spec[1])


def fmt_num(v: float) -> str:
    if abs(v) >= 1000 and float(v).is_integer():
        return f"{int(v):,}"
    return f"{v:g}"


def wrap_text(draw: ImageDraw.ImageDraw, text: str, f: ImageFont.FreeTypeFont, max_w: int) -> list[str]:
    lines, cur = [], ""
    for ch in text:
        if ch == "\n":
            lines.append(cur)
            cur = ""
            continue
        if cur and draw.textlength(cur + ch, font=f) > max_w:
            lines.append(cur)
            cur = ch
        else:
            cur += ch
    if cur:
        lines.append(cur)
    return lines or [""]


def nice_bounds(vals: list[float], force_zero: bool = True) -> tuple[float, float, list[float]]:
    lo, hi = min(vals), max(vals)
    if force_zero:
        lo = min(0.0, lo)
        hi = max(0.0, hi)
    if hi == lo:
        hi = lo + (abs(lo) * 0.2 if lo else 1.0)
    span = hi - lo
    raw_step = span / 4.0
    mag = 10 ** math.floor(math.log10(raw_step))
    for mult in (1, 2, 2.5, 5, 10):
        step = mult * mag
        if span / step <= 5.5:
            break
    lo_n = math.floor(lo / step) * step
    hi_n = math.ceil(hi / step) * step
    if hi_n - hi < step * 0.25 and hi > 0:
        hi_n += step
    ticks = []
    cur = lo_n
    while cur <= hi_n + step * 1e-6:
        ticks.append(round(cur, 8))
        cur += step
    return lo_n, hi_n, ticks


def draw_header_footer(img: Image.Image, spec: dict, fb, fr) -> None:
    d = ImageDraw.Draw(img)
    # Top subtle accent line
    d.rectangle([0, 0, W, 6], fill=hex_rgb(PALETTE[0]))
    f_title = font(fb, 46)
    f_sub = font(fr, 24)
    f_cite = font(fr, 20)

    d.text((120, 48), spec["title"], font=f_title, fill=TXT)
    sub_parts = [p for p in (spec.get("subtitle", ""), f"单位：{spec['unit']}" if spec.get("unit") else "") if p]
    if sub_parts:
        d.text((120, 114), "   |   ".join(sub_parts), font=f_sub, fill=MUTED)

    cite = f"数据来源：{spec['source']}    |    截至日期：{spec['as_of_date']}"
    d.text((120, SAFE_BOT_Y - 38), cite, font=f_cite, fill=MUTED)


def render_vs_card(img: Image.Image, spec: dict, fb, fr) -> None:
    for side in ("left", "right"):
        if not isinstance(spec.get(side), dict) or not spec[side].get("name") or not spec[side].get("points"):
            raise ValueError(f"vs_card requires '{side}' object with 'name' and non-empty 'points'.")
    d = ImageDraw.Draw(img)
    top_y, bot_y = 178, SAFE_BOT_Y - 68
    card_w, gap = 796, 88
    left_x, right_x = 120, 120 + card_w + gap

    for idx, (side_key, cx) in enumerate((("left", left_x), ("right", right_x))):
        side = spec[side_key]
        col = hex_rgb(side.get("color") or PALETTE[idx])
        d.rounded_rectangle([cx, top_y, cx + card_w, bot_y], radius=22, fill=CARD, outline=GRID, width=2)
        d.rounded_rectangle([cx, top_y, cx + card_w, top_y + 12], radius=6, fill=col)

        d.text((cx + 40, top_y + 36), side["name"], font=font(fb, 38), fill=TXT)
        cur_y = top_y + 100
        if side.get("highlight"):
            f_hi = font(fb, 54)
            d.text((cx + 40, cur_y), str(side["highlight"]), font=f_hi, fill=col)
            cur_y += 82
        d.line([(cx + 40, cur_y), (cx + card_w - 40, cur_y)], fill=GRID, width=2)
        cur_y += 28

        f_pt = font(fr, 28)
        for pt in side["points"][:5]:
            wrapped = wrap_text(d, str(pt), f_pt, card_w - 115)
            d.ellipse([cx + 42, cur_y + 12, cx + 56, cur_y + 26], fill=col)
            for wl in wrapped:
                d.text((cx + 74, cur_y), wl, font=f_pt, fill=(226, 232, 240))
                cur_y += 40
            cur_y += 14

    # Center glowing VS emblem
    vx, vy, vr = W // 2, (top_y + bot_y) // 2, 46
    d.ellipse([vx - vr - 6, vy - vr - 6, vx + vr + 6, vy + vr + 6], fill=(15, 23, 42), outline=hex_rgb(PALETTE[0]), width=3)
    f_vs = font(fb, 36)
    vb = d.textbbox((0, 0), "VS", font=f_vs)
    d.text((vx - (vb[2] - vb[0]) // 2, vy - (vb[3] - vb[1]) // 2 - vb[1]), "VS", font=f_vs, fill=TXT)


def render_hbar(img: Image.Image, spec: dict, fb, fr) -> None:
    d = ImageDraw.Draw(img)
    labels = spec["labels"]
    s = spec["series"][0]
    vals = [float(v) for v in s["values"]]
    colors = s.get("colors") or []
    base_col = hex_rgb(s.get("color") or PALETTE[0])

    px0, py0, px1, py1 = 120, 178, W - 120, SAFE_BOT_Y - 68
    d.rounded_rectangle([px0, py0, px1, py1], radius=18, fill=PANEL, outline=GRID, width=2)

    f_lbl = font(fb, 28)
    f_val = font(fb, 30)
    max_lbl_w = min(460, max(int(d.textlength(str(l), font=f_lbl)) for l in labels) + 32)
    bar_x0 = px0 + 36 + max_lbl_w + 16
    bar_x1 = px1 - 190
    max_v = max(max(vals), 1e-9)

    n = len(labels)
    inner_h = (py1 - py0) - 64
    row_h = inner_h / max(1, n)
    bar_h = min(64, max(26, int(row_h * 0.54)))

    # Vertical faint gridlines
    _, hi_n, ticks = nice_bounds(vals, force_zero=True)
    for t in ticks:
        if t < 0:
            continue
        gx = int(bar_x0 + (bar_x1 - bar_x0) * (t / max(hi_n, 1e-9)))
        d.line([(gx, py0 + 24), (gx, py1 - 24)], fill=GRID, width=1)

    for i, (lbl, v) in enumerate(zip(labels, vals)):
        cy = int(py0 + 32 + row_h * (i + 0.5))
        lb = d.textbbox((0, 0), str(lbl), font=f_lbl)
        d.text((bar_x0 - 24 - (lb[2] - lb[0]), cy - (lb[3] - lb[1]) // 2 - lb[1]), str(lbl), font=f_lbl, fill=TXT)

        col = hex_rgb(colors[i]) if i < len(colors) else (hex_rgb(PALETTE[i % len(PALETTE)]) if spec.get("color_by_row", True) else base_col)
        bw = max(6, int((bar_x1 - bar_x0) * (max(0.0, v) / max(hi_n, 1e-9))))
        d.rounded_rectangle([bar_x0, cy - bar_h // 2, bar_x0 + bw, cy + bar_h // 2], radius=10, fill=col)

        vtxt = f"{fmt_num(v)} {spec.get('value_suffix', '')}".strip()
        vb = d.textbbox((0, 0), vtxt, font=f_val)
        d.text((bar_x0 + bw + 18, cy - (vb[3] - vb[1]) // 2 - vb[1]), vtxt, font=f_val, fill=col)


def render_cartesian(img: Image.Image, spec: dict, fb, fr) -> None:
    d = ImageDraw.Draw(img)
    kind = spec["chart_type"].lower()
    labels = spec["labels"]
    series = spec["series"]
    n = len(labels)

    px0, py0, px1, py1 = 155, 195, W - (155 if kind == "dual_line" else 120), SAFE_BOT_Y - 108
    d.rounded_rectangle([px0, py0, px1, py1], radius=14, fill=PANEL, outline=GRID, width=2)

    # Legend top-left inside header strip
    lx = px0 + 18
    f_leg = font(fb, 22)
    for idx, s in enumerate(series):
        c = hex_rgb(s.get("color") or PALETTE[idx % len(PALETTE)])
        name = s.get("name", "")
        if name:
            d.rounded_rectangle([lx, py0 + 16, lx + 26, py0 + 30], radius=4, fill=c)
            d.text((lx + 36, py0 + 10), name, font=f_leg, fill=TXT)
            lx += int(d.textlength(name, font=f_leg)) + 74

    plot_y0, plot_y1 = py0 + 58, py1 - 24
    plot_x0, plot_x1 = px0 + 36, px1 - 36

    all_vals_0 = [float(v) for s in (series[:1] if kind == "dual_line" else series) for v in s["values"]]
    lo0, hi0, ticks0 = nice_bounds(all_vals_0, force_zero=(kind in ("bar", "grouped_bar")))

    f_tick = font(fr, 20)
    def y_map(v, lo, hi):
        return plot_y1 - (plot_y1 - plot_y0) * ((v - lo) / max(hi - lo, 1e-9))

    for t in ticks0:
        yy = int(y_map(t, lo0, hi0))
        d.line([(px0 + 12, yy), (px1 - 12, yy)], fill=GRID, width=1)
        tl = fmt_num(t)
        tb = d.textbbox((0, 0), tl, font=f_tick)
        d.text((px0 - 16 - (tb[2] - tb[0]), yy - (tb[3] - tb[1]) // 2 - tb[1]), tl, font=f_tick, fill=MUTED)

    if kind == "dual_line":
        vals1 = [float(v) for v in series[1]["values"]]
        lo1, hi1, ticks1 = nice_bounds(vals1, force_zero=False)
        for t in ticks1:
            yy = int(y_map(t, lo1, hi1))
            d.text((px1 + 14, yy - 12), fmt_num(t), font=f_tick, fill=hex_rgb(series[1].get("color") or PALETTE[1]))

    xs = [plot_x0 + (plot_x1 - plot_x0) * (i / max(1, n - 1)) for i in range(n)] if n > 1 else [(plot_x0 + plot_x1) / 2]
    if kind in ("bar", "grouped_bar"):
        slot_w = (plot_x1 - plot_x0) / max(1, n)
        xs = [plot_x0 + slot_w * (i + 0.5) for i in range(n)]
        k = len(series)
        bw = min(slot_w * 0.72 / k, 88)
        f_val = font(fb, 22 if k == 1 else 18)
        y_zero = y_map(0.0, lo0, hi0)
        for idx, s in enumerate(series):
            c = hex_rgb(s.get("color") or PALETTE[idx % len(PALETTE)])
            for i, v in enumerate(s["values"]):
                v = float(v)
                cx = xs[i] + (idx - (k - 1) / 2.0) * (bw + 6)
                yv = y_map(v, lo0, hi0)
                top, bot = (yv, y_zero) if v >= 0 else (y_zero, yv)
                d.rounded_rectangle([cx - bw / 2, top, cx + bw / 2, bot], radius=6, fill=c)
                if n * k <= 24:
                    vt = fmt_num(v)
                    vb = d.textbbox((0, 0), vt, font=f_val)
                    d.text((cx - (vb[2] - vb[0]) / 2, top - (vb[3] - vb[1]) - 10), vt, font=f_val, fill=TXT)
    else:
        for idx, s in enumerate(series):
            c = hex_rgb(s.get("color") or PALETTE[idx % len(PALETTE)])
            lo, hi = (lo1, hi1) if (kind == "dual_line" and idx == 1) else (lo0, hi0)
            pts = [(xs[i], y_map(float(v), lo, hi)) for i, v in enumerate(s["values"])]
            if len(pts) > 1:
                d.line(pts, fill=c, width=6, joint="curve")
            for px, py in pts:
                d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=c, outline=BG, width=2)
            if spec.get("highlight_last", True) and pts:
                vt = fmt_num(float(s["values"][-1]))
                f_hi = font(fb, 26)
                vb = d.textbbox((0, 0), vt, font=f_hi)
                tw, th = vb[2] - vb[0], vb[3] - vb[1]
                lx_pt = min(pts[-1][0] - tw / 2, px1 - tw - 18)
                ly_pt = max(plot_y0, pts[-1][1] - th - vb[1] - 20)
                d.text((lx_pt, ly_pt), vt, font=f_hi, fill=c)

    # X axis labels
    step = max(1, math.ceil(n / 10))
    f_xl = font(fr, 22)
    for i, lbl in enumerate(labels):
        if i % step != 0 and i != n - 1:
            continue
        lb = d.textbbox((0, 0), str(lbl), font=f_xl)
        d.text((xs[i] - (lb[2] - lb[0]) / 2, py1 + 14), str(lbl), font=f_xl, fill=TXT)


def validate_spec(spec: dict) -> None:
    kind = (spec.get("chart_type") or "").lower()
    if kind not in ("line", "bar", "grouped_bar", "dual_line", "hbar", "vs_card"):
        raise ValueError(f"Unsupported chart_type: {kind}")
    for req in ("title", "source", "as_of_date"):
        if not spec.get(req):
            raise ValueError(f"Missing required verifiable field: '{req}'")
    if kind != "vs_card":
        for req in ("unit", "labels", "series"):
            if not spec.get(req):
                raise ValueError(f"Missing required chart field: '{req}'")
        n = len(spec["labels"])
        for s in spec["series"]:
            vals = s.get("values", [])
            if len(vals) != n or not all(isinstance(v, (int, float)) and math.isfinite(v) for v in vals):
                raise ValueError(f"Invalid values in series '{s.get('name')}'.")
        if kind == "dual_line" and len(spec["series"]) < 2:
            raise ValueError("dual_line requires two series.")


def render_chart(spec: dict, out_path: Path) -> None:
    validate_spec(spec)
    fb, fr = pick_cjk_fonts()
    img = Image.new("RGB", (W, H), BG)
    draw_header_footer(img, spec, fb, fr)
    kind = spec["chart_type"].lower()
    if kind == "vs_card":
        render_vs_card(img, spec, fb, fr)
    elif kind == "hbar":
        render_hbar(img, spec, fb, fr)
    else:
        render_cartesian(img, spec, fb, fr)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, format="PNG")


def main() -> int:
    ap = argparse.ArgumentParser(description="Render 1920x1080 Finance & Tech/AI charts or VS cards (pure Pillow).")
    ap.add_argument("--spec", required=True, help="Path to chart JSON spec.")
    ap.add_argument("--output", required=True, help="Destination PNG path.")
    args = ap.parse_args()
    spec = json.loads(Path(args.spec).read_text(encoding="utf-8-sig"))
    out_path = Path(args.output).resolve()
    render_chart(spec, out_path)
    print(json.dumps({"ok": True, "output": str(out_path), "chart_type": spec["chart_type"], "title": spec["title"], "source": spec["source"], "as_of_date": spec["as_of_date"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

## 附录 D：离线杂志风封面排字脚本（纯 Pillow，零粗黑边）

文件名：`scripts/render_thumbnail.py`。已有本地脚本时直接沿用，否则提取使用。

```python
#!/usr/bin/env python3
"""Render modern tech/finance magazine-grade 1920x1080 YouTube thumbnails (zero thick black outlines).

Features:
- Non-boxy typography: auto-selects SC display/serif fonts (Smiley Sans / Noto Serif CJK SC /
  kinetic condensed-slanted Noto Sans CJK SC with ~8 deg shear and 0.86x optical width).
- Inline accent markup: *primary accent* and **secondary accent** (for VS layouts), with optional
  oversized highlight boost on key numbers/brand anchors.
- Readability without ugly black strokes: smooth directional atmospheric vignette + dual-pass soft
  drop shadow + sleek accent bar / frosted pill tag.
- 4 rotating layouts: left | bottom | vs | magazine (all strictly clear of YouTube's bottom-right
  32% x 25% timestamp corner and >= 5% outer safe margins).
- Auto-generates 320x180 & 120x68 timestamp-simulated QA previews when --qa-dir is provided.

Spec JSON example:
{
  "bg_image": "work/cover_bg.png",
  "tag": "华为芯片观察",
  "headline": "昇腾破*百万颗*",
  "headline_line2": "",
  "subtitle": "华为冲破*万亿*  产能成**死穴**",
  "layout": "left",
  "theme": "amber",
  "font_style": "kinetic"
}
"""
import argparse
import json
import math
import os
import re
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageStat

W, H = 1920, 1080
TS_W, TS_H = int(W * 0.32), int(H * 0.25)  # Bottom-right YouTube timestamp exclusion zone

THEMES = {
    "cyan": {"a1": (56, 189, 248), "a2": (251, 191, 36), "pill": (14, 116, 144, 150), "bar": (56, 189, 248)},
    "amber": {"a1": (251, 191, 36), "a2": (255, 107, 44), "pill": (146, 64, 14, 155), "bar": (245, 158, 11)},
    "crimson": {"a1": (255, 86, 92), "a2": (251, 191, 36), "pill": (153, 27, 27, 165), "bar": (255, 77, 79)},
    "emerald": {"a1": (34, 211, 238), "a2": (52, 211, 153), "pill": (15, 118, 110, 155), "bar": (34, 211, 238)},
    "vs": {"a1": (56, 189, 248), "a2": (255, 107, 44), "pill": (30, 41, 59, 175), "bar": (56, 189, 248)},
}

DISPLAY_CANDIDATES = [
    "/usr/share/fonts/truetype/smiley-sans/SmileySans-Oblique.ttf",
    "/usr/share/fonts/opentype/smiley-sans/SmileySans-Oblique.otf",
    "/usr/local/share/fonts/SmileySans-Oblique.ttf",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
    "/usr/share/fonts/truetype/noto/NotoSansCJK-Bold.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
    "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc",
]

SERIF_CANDIDATES = [
    "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc",
    "/usr/share/fonts/truetype/noto/NotoSerifCJK-Bold.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
    "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc",
]


def pick_font_path(font_style: str) -> tuple[str, int, bool]:
    """Return (path, ttc_index, is_pre_slanted_display)."""
    cands = SERIF_CANDIDATES if font_style == "editorial" else DISPLAY_CANDIDATES
    for path in cands:
        if not os.path.isfile(path):
            continue
        is_display = "smiley" in path.lower()
        best_idx = 0
        if path.lower().endswith(".ttc"):
            for idx in range(8):
                try:
                    f = ImageFont.truetype(path, 32, index=idx)
                    fam = " ".join(str(x) for x in f.getname())
                    if "SC" in fam and "Mono" not in fam:
                        best_idx = idx
                        break
                except Exception:
                    break
        return path, best_idx, is_display
    raise FileNotFoundError("No usable CJK font found on system.")


def load_font(path: str, idx: int, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, max(12, int(round(size))), index=idx)


def fit_cover_bg(img: Image.Image) -> Image.Image:
    img = img.convert("RGB")
    iw, ih = img.size
    scale = max(W / iw, H / ih)
    nw, nh = int(round(iw * scale)), int(round(ih * scale))
    img = img.resize((nw, nh), Image.Resampling.LANCZOS)
    x0, y0 = (nw - W) // 2, (nh - H) // 2
    img = img.crop((x0, y0, x0 + W, y0 + H))
    img = ImageEnhance.Contrast(img).enhance(1.06)
    return img.convert("RGBA")


def adaptive_text_cushion(
    bg_rgba: Image.Image, box: tuple[int, int, int, int], theme_key: str
) -> Image.Image:
    """Keep full-bleed artwork 100% visible edge-to-edge; apply only a feathered localized shadow
    strictly behind the text area, scaled automatically by local background brightness."""
    x0, y0, x1, y1 = box
    cx0, cy0 = max(0, x0), max(0, y0)
    cx1, cy1 = min(W, x1), min(H, y1)
    region = bg_rgba.crop((cx0, cy0, max(cx0 + 1, cx1), max(cy0 + 1, cy1))).convert("L")
    avg_luma = ImageStat.Stat(region).mean[0]

    # Dark/rich background -> barely-there 0.14 cushion; bright background -> up to 0.48 localized cushion
    strength = max(0.12, min(0.48, (avg_luma - 35.0) / 180.0 * 0.40 + 0.14))

    pad_x, pad_y = 90, 56
    bx0, by0 = max(0, cx0 - pad_x), max(0, cy0 - pad_y)
    bx1, by1 = min(W, cx1 + pad_x), min(H, cy1 + pad_y)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle([bx0, by0, bx1, by1], radius=64, fill=(6, 10, 18, int(strength * 255)))
    layer = layer.filter(ImageFilter.GaussianBlur(radius=68))

    if theme_key == "vs":
        # Subtle edge color accent without darkening the image
        gw, gh = 192, 108
        tbuf = bytearray(gw * gh * 4)
        idx = 0
        for _ in range(gh):
            for px in range(gw):
                x = px / (gw - 1)
                lg = max(0.0, (0.28 - x) / 0.28) ** 2
                rg = max(0.0, (x - 0.72) / 0.28) ** 2
                tbuf[idx] = min(255, int(lg * 56 + rg * 255))
                tbuf[idx + 1] = min(255, int(lg * 189 + rg * 90))
                tbuf[idx + 2] = min(255, int(lg * 248 + rg * 44))
                tbuf[idx + 3] = min(45, int((lg + rg) * 40))
                idx += 4
        tint = Image.frombytes("RGBA", (gw, gh), bytes(tbuf)).resize((W, H), Image.Resampling.BICUBIC)
        layer = Image.alpha_composite(layer, tint)
    return layer


def parse_spans(text: str) -> list[tuple[str, str]]:
    """Parse **accent2** and *accent1* spans; returns list of (substring, role)."""
    tokens = []
    pos = 0
    for m in re.finditer(r"\*\*(.+?)\*\*|\*(.+?)\*", text):
        if m.start() > pos:
            tokens.append((text[pos:m.start()], "base"))
        if m.group(1) is not None:
            tokens.append((m.group(1), "a2"))
        else:
            tokens.append((m.group(2), "a1"))
        pos = m.end()
    if pos < len(text):
        tokens.append((text[pos:], "base"))
    return tokens or [(text, "base")]


def render_styled_line(
    text: str,
    font_path: str,
    font_idx: int,
    base_size: int,
    theme: dict,
    scale_x: float,
    shear: float,
    boost_accent: bool = True,
    base_color: tuple[int, int, int] = (248, 250, 252),
    optical_bold: bool = True,
) -> Image.Image:
    """Render one styled line at 2x supersampling with optical condense, kinetic slant & soft drop shadow."""
    ss = 2
    spans = parse_spans(text)
    measured = []
    total_w = 0
    max_ascent = 0
    max_descent = 0

    for chunk, role in spans:
        if not chunk:
            continue
        mult = 1.16 if (boost_accent and role != "base") else 1.0
        f = load_font(font_path, font_idx, int(round(base_size * mult * ss)))
        ascent, descent = f.getmetrics()
        bbox = f.getbbox(chunk)
        adv = max(int(round(f.getlength(chunk))), (bbox[2] - bbox[0]) if bbox else 0)
        measured.append((chunk, role, f, adv, ascent, descent))
        total_w += adv
        max_ascent = max(max_ascent, ascent)
        max_descent = max(max_descent, descent)

    pad_x = int(base_size * 0.7 * ss)
    pad_y = int(base_size * 0.45 * ss)
    raw_h = max_ascent + max_descent + pad_y * 2
    raw_w = max(1, total_w) + pad_x * 2

    txt_layer = Image.new("RGBA", (raw_w, raw_h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(txt_layer)
    baseline_y = pad_y + max_ascent
    cur_x = pad_x

    for chunk, role, f, adv, ascent, _ in measured:
        col = theme["a1"] if role == "a1" else theme["a2"] if role == "a2" else base_color
        y = baseline_y - ascent
        if optical_bold:
            for dx, dy in ((0, 0), (1, 0), (0, 1)):
                draw.text((cur_x + dx, y + dy), chunk, font=f, fill=(*col, 255))
        else:
            draw.text((cur_x, y), chunk, font=f, fill=(*col, 255))
        cur_x += adv

    cond_w = max(1, int(round(raw_w * scale_x)))
    if abs(scale_x - 1.0) > 0.01:
        txt_layer = txt_layer.resize((cond_w, raw_h), Image.Resampling.BICUBIC)
    if abs(shear) > 0.005:
        shift = int(round(raw_h * shear))
        out_w = cond_w + shift
        txt_layer = txt_layer.transform(
            (out_w, raw_h),
            Image.Transform.AFFINE,
            (1.0, shear, -shift * 0.85, 0.0, 1.0, 0.0),
            resample=Image.Resampling.BICUBIC,
        )

    final_w = max(1, txt_layer.width // ss)
    final_h = max(1, txt_layer.height // ss)
    sharp = txt_layer.resize((final_w, final_h), Image.Resampling.LANCZOS)

    bbox = sharp.getbbox()
    if not bbox:
        return Image.new("RGBA", (1, 1), (0, 0, 0, 0))
    sharp = sharp.crop(bbox)

    # Dual-pass soft editorial drop shadow (wide halo + crisp tight shadow, ZERO clunky black outline)
    margin = 34
    canvas = Image.new("RGBA", (sharp.width + margin * 2, sharp.height + margin * 2), (0, 0, 0, 0))
    alpha_mask = sharp.split()[3]

    ambient = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    ambient.paste((0, 0, 0, 195), (margin, margin + 5), alpha_mask)
    ambient = ambient.filter(ImageFilter.GaussianBlur(radius=18))

    tight = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    tight.paste((0, 0, 0, 230), (margin + 3, margin + 6), alpha_mask)
    tight = tight.filter(ImageFilter.GaussianBlur(radius=4))

    out = Image.alpha_composite(ambient, tight)
    out.alpha_composite(sharp, (margin, margin))
    return out


def render_pill_tag(tag: str, font_path: str, font_idx: int, theme: dict) -> Image.Image:
    f = load_font(font_path, font_idx, 36)
    bbox = f.getbbox(tag)
    tw = max(int(round(f.getlength(tag))), bbox[2] - bbox[0])
    th = bbox[3] - bbox[1]
    px_l, px_r, py = 26, 22, 13
    w, h = tw + px_l + px_r, th + py * 2 + 4
    img = Image.new("RGBA", (w + 16, h + 16), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([8, 8, 8 + w, 8 + h], radius=10, fill=theme["pill"], outline=(*theme["bar"], 225), width=2)
    d.rounded_rectangle([16, 15, 22, 8 + h - 7], radius=3, fill=(*theme["a1"], 255))
    d.text((8 + px_l, 8 + py - bbox[1] + 2), tag, font=f, fill=(248, 250, 252, 255))
    return img


def fit_line_to_width(
    text: str, font_path: str, font_idx: int, start_size: int, min_size: int, max_w: int, **kwargs
) -> Image.Image:
    size = start_size
    while size >= min_size:
        im = render_styled_line(text, font_path, font_idx, size, **kwargs)
        if im.width - 68 <= max_w or size == min_size:
            return im
        size = max(min_size, int(size * min(0.92, max_w / max(1, im.width - 68))))
    return render_styled_line(text, font_path, font_idx, min_size, **kwargs)


def make_qa_previews(final_rgb: Image.Image, qa_dir: Path, stem: str) -> dict:
    qa_dir.mkdir(parents=True, exist_ok=True)
    paths = {}
    cards = []
    for w, h, label in ((320, 180, "320x180"), (120, 68, "120x68")):
        small = final_rgb.resize((w, h), Image.Resampling.LANCZOS).convert("RGBA")
        d = ImageDraw.Draw(small)
        bw, bh = max(24, int(w * 0.17)), max(12, int(h * 0.13))
        pad = max(3, int(w * 0.025))
        d.rounded_rectangle([w - bw - pad, h - bh - pad, w - pad, h - pad], radius=max(2, bh // 4), fill=(15, 15, 15, 215))
        out_p = qa_dir / f"{stem}_qa_{label}.jpg"
        small.convert("RGB").save(out_p, quality=92)
        paths[label] = str(out_p)
        cards.append((small.convert("RGB"), label))

    sheet = Image.new("RGB", (500, 220), (24, 24, 28))
    sheet.paste(cards[0][0], (16, 20))
    sheet.paste(cards[1][0], (356, 20))
    sheet_p = qa_dir / f"{stem}_qa_sheet.jpg"
    sheet.save(sheet_p, quality=92)
    paths["sheet"] = str(sheet_p)
    return paths


def render_thumbnail(spec: dict, out_path: Path, qa_dir: Path | None = None) -> dict:
    bg_path = Path(spec["bg_image"]).resolve()
    if not bg_path.is_file():
        raise FileNotFoundError(f"Background image not found: {bg_path}")

    layout = spec.get("layout", "left").lower()
    if layout not in ("left", "bottom", "vs", "magazine"):
        raise ValueError(f"Unsupported layout: {layout}")
    theme_key = spec.get("theme", "vs" if layout == "vs" else "cyan").lower()
    theme = THEMES.get(theme_key, THEMES["cyan"])
    font_style = spec.get("font_style", "kinetic").lower()

    font_path, font_idx, is_display = pick_font_path(font_style)
    sub_path, sub_idx, _ = pick_font_path("kinetic")

    if font_style == "editorial":
        scale_x, shear, opt_bold = 0.93, 0.04, False
    elif is_display:
        scale_x, shear, opt_bold = 0.96, 0.0, False
    else:
        scale_x, shear, opt_bold = 0.85, 0.145, True

    canvas = fit_cover_bg(Image.open(bg_path))

    tag = (spec.get("tag") or "").strip()
    h1 = (spec.get("headline") or "").strip()
    h2 = (spec.get("headline_line2") or "").strip()
    sub = (spec.get("subtitle") or "").strip()
    if not h1:
        raise ValueError("Spec must include non-empty 'headline'.")

    margin_x = int(W * 0.055)
    if layout in ("bottom", "vs"):
        max_w = W - margin_x - TS_W - 24
    else:
        max_w = int(W * 0.62)

    h_start = 144 if not h2 else 116
    h1_img = fit_line_to_width(
        h1, font_path, font_idx, h_start, 72, max_w,
        theme=theme, scale_x=scale_x, shear=shear, boost_accent=True, optical_bold=opt_bold,
    )
    h2_img = None
    if h2:
        h2_img = fit_line_to_width(
            h2, font_path, font_idx, h_start, 72, max_w,
            theme=theme, scale_x=scale_x, shear=shear, boost_accent=True, optical_bold=opt_bold,
        )
    sub_img = None
    if sub:
        sub_img = fit_line_to_width(
            sub, sub_path, sub_idx, 54, 34, max_w,
            theme=theme, scale_x=0.92, shear=0.06 if font_style != "editorial" else 0.0,
            boost_accent=False, base_color=(236, 242, 248), optical_bold=False,
        )
    tag_img = render_pill_tag(tag, sub_path, sub_idx, theme) if tag else None

    pad = 34
    blocks = []
    if tag_img:
        blocks.append(("tag", tag_img, tag_img.width - 16, tag_img.height - 16, 22))
    blocks.append(("h1", h1_img, h1_img.width - pad * 2, h1_img.height - pad * 2, 22 if h2_img else 24))
    if h2_img:
        blocks.append(("h2", h2_img, h2_img.width - pad * 2, h2_img.height - pad * 2, 24))
    if sub_img:
        blocks.append(("sub", sub_img, sub_img.width - pad * 2, sub_img.height - pad * 2, 0))

    total_h = sum(bh + gap for _, _, _, bh, gap in blocks[:-1]) + blocks[-1][3]
    block_w = max(bw for _, _, bw, _, _ in blocks)
    if layout in ("bottom", "vs"):
        start_y = H - int(H * 0.075) - total_h
    elif layout == "magazine":
        start_y = int(H * 0.11)
    else:
        start_y = max(int(H * 0.10), (H - total_h) // 2 - 12)

    bar_x = margin_x
    text_x = margin_x + 24

    # Localized feathered shadow strictly behind text box — 100% full-bleed artwork stays bright & intact
    cushion = adaptive_text_cushion(canvas, (bar_x, start_y, text_x + block_w, start_y + total_h), theme_key)
    canvas = Image.alpha_composite(canvas, cushion)

    draw = ImageDraw.Draw(canvas)
    bar_top = start_y + (blocks[0][3] + blocks[0][4] if tag_img else 0) + 6
    bar_bot = start_y + total_h - 4
    draw.rounded_rectangle([bar_x, bar_top, bar_x + 8, bar_bot], radius=4, fill=(*theme["bar"], 240))

    cur_y = start_y
    for kind, im, _, vis_h, gap in blocks:
        if kind == "tag":
            canvas.alpha_composite(im, (bar_x - 8, cur_y - 8))
        else:
            canvas.alpha_composite(im, (text_x - pad, cur_y - pad))
        cur_y += vis_h + gap

    out_path.parent.mkdir(parents=True, exist_ok=True)
    final_rgb = canvas.convert("RGB")
    if out_path.suffix.lower() in (".jpg", ".jpeg"):
        final_rgb.save(out_path, format="JPEG", quality=95, subsampling=0)
    else:
        final_rgb.save(out_path, format="PNG")

    qa_paths = make_qa_previews(final_rgb, qa_dir, out_path.stem) if qa_dir else {}
    return {
        "ok": True,
        "output": str(out_path),
        "width": W,
        "height": H,
        "layout": layout,
        "theme": theme_key,
        "font_style": font_style,
        "font_used": Path(font_path).name,
        "qa_previews": qa_paths,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Render modern magazine-grade 1920x1080 YouTube thumbnail.")
    ap.add_argument("--spec", required=True, help="Path to thumbnail JSON spec.")
    ap.add_argument("--output", required=True, help="Output thumbnail path (.jpg or .png).")
    ap.add_argument("--qa-dir", default="", help="Optional QA directory for 320x180 & 120x68 previews.")
    args = ap.parse_args()
    spec = json.loads(Path(args.spec).read_text(encoding="utf-8-sig"))
    qa_dir = Path(args.qa_dir).resolve() if args.qa_dir else None
    report = render_thumbnail(spec, Path(args.output).resolve(), qa_dir)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```
