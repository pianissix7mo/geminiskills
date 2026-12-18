---
name: image-gemini
description: V4.4｜离线自包含的动态纪录片与财经视频视觉制作 + Python 程序验收（以跑通内置 qa_gate.py 作为 EXE 放行标准；默认本地打包交付减少 Gemini Web 审查弹窗；封面采用 Gemini 创意大片、三要素精准点题主副标、现代杂志风非方正斜锐展示体与无粗黑边排版）。
---
# Image Gemini V4.4 — 动态视频视觉制作与离线 Python 验收

面向 EXE Style 3 动态视觉包（1080p 静音 `slideN.mp4` + 独立大片封面 + `metadata.json`）的精简离线全流程规范。**先原稿预检，再生产，最后跑通内置 `scripts/qa_gate.py` 即完成 EXE 兼容放行。**

## 0. 执行原则与免审查弹窗策略

- **完全离线自包含**：不访问 GitHub，不依赖外部官方仓库；运行内置 `scripts/qa_gate.py` 通过即视为 EXE 兼容达标。单文件导入时从附录 A/B/C 原样提取脚本到 `scripts/` 后实际执行，禁止用人工口算或手写 JSON 冒充程序输出。
- **最小化 Gemini Web 工具审查弹窗**：
  1. **默认本地打包交付，不主动写 Google Drive**：在工作区一次性完成组装、验图与 `qa_gate.py` 验收，直接输出最终成品 ZIP 供下载；**仅当用户明确要求上传 Drive 时**才写 Drive，且优先单次上传整包（禁止逐页散传素材、反复建子目录或逐个回读）。
  2. **合并批量执行、少开外链**：尽量把素材拉取、图表绘制、FFmpeg 组装与校验合并为少量批量 Python 脚本，避免拆成几十次零散工具调用；优先复用输入包合格素材 + 本地 Python 图表 + 稳定 API 直取源（如 Wikimedia Commons `iiurlwidth=2048`）+ Gemini 内置生图，避免逐页打开大量第三方随机网页；财经数据优先取自口播稿已核实数字或内置搜索结果。
  3. **零运行时外网装包/下字体**：封面与图表一律基于环境已有字体或 Gemini 原生出图，不在运行时联网下载字体或第三方依赖。
- **范围与复用**：默认产出动态 Style 3（每页静音 `slideN.mp4` + 独立封面 + metadata + 外置审计）。用户仅要求修格式、只修封面、只搜图或单页测试时严控范围，不重做合格媒体。发现已有合格素材与通过第 3 节验收的封面直接复用，缺什么补什么。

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

## 2. 正文动态视觉、财经图表与 FFmpeg 组装

### 2.1 节奏与模式

- 自动区分**纪录片模式**（目标 ≥60% 成片时长为真实非 AI 素材）与**财经模式**（股票/财报/估值/宏观；目标约 35% 实拍视频 + 30% Python 实绘数据图表 + 20% 高清实拍照片 + 15% AI 场景重建）。
- **时长估算**：先剥离方括号语气标签与空白，中文按 `含标点字符数 / 4.8`（或仅 CJK/字母数字 `/ 4.5`）、英文按 `词数 / 2.4` 估算 `T`（最低 5 秒；若原包自带每页音频则用 `ffprobe` 实测时长）。目标视频时长 `T_target = T + 1.5s`（重停顿 `T + 2.0s`，最低 `T + 1.0s`），严禁靠末帧冻结补长度。
- **镜头切分**：常规镜头 4–6 秒（约 `max(1, round(T_target / 5))` 个），财经核心图表可停留 8–12 秒（`gentle_zoom`）。广景、环境、特写、图表交替，禁止同集重复素材或连续三镜头雷同；画面铺满 16:9 四边，**底部 15% 保持干净留给字幕**（禁黑边、字幕盒、灰条遮罩）。

### 2.2 素材授权与三级来源

正文外部视频、照片及封面直接拼入的外部原图须核实商用且允许修改的许可（优先 PD / CC0 / CC BY / 合规 Pexels / Pixabay；拒未知许可、editorial-only、CC BY-NC、CC BY-ND、水印图及盗录流媒体；CC BY-SA 须履行署名与 ShareAlike）。

- **Tier A 实拍视频**：横屏或干净 16:9 裁切（1080p 优先，历史档案最低 720p），无水印/烧录字幕（极细边缘文字最多 `crop_bottom_pct <= 0.10`）；远程长片只截 7.5–8 秒片段。
- **Tier B1 Python 财经图表（财经模式）**：使用 `scripts/render_finance_chart.py` 实绘 1920×1080 深色图表，**严禁 AI 画数据图或伪造终端截图**。每组数字须可核实（IR/SEC/央行/统计局/权威行情），图内与审计均标注 `title`、`unit`、`source`、`as_of_date`，底部留足 15% 安全区，无文字重叠。
- **Tier B2 高清照片**：1920×1080 原生可用裁切，用 Ken Burns（交替 `zoom_in`/`zoom_out`/`pan_left`/`pan_right`）生成 4–6 秒镜头。
- **Tier C AI 重建补缺**：用于无法实拍/历史重建/概念场景；可能被误认为纪实证据的画面右上角加小字「场景重建」/「Reconstruction」，来源记于外置审计。

### 2.3 FFmpeg 组装与逐页实看

使用已有或附录的 `scripts/assemble_slide.py` 与 `scripts/render_finance_chart.py` 输出每页 `1920×1080`、`30fps`、H.264、`yuv420p`、无音频（`-an`）、`+faststart` 的 `slideN.mp4`：

```bash
python scripts/render_finance_chart.py --spec work/chart.json --output work/assets/chart.png
python scripts/assemble_slide.py --plan work/slide1_plan.json --output work/out/slide1.mp4 --qa-dir work/qa
```

把每页 `first/mid/last` QA 帧拼成联系表实际目检，确认无黑帧、拉伸、水印、烧录字幕、图表重叠或错图；失败镜头只局部返工。

## 3. 独立封面：Gemini 创意大片、精准点题与现代杂志风

每集恰一张独立 `thumbnail.png` / `.jpg` / `.jpeg`，严格 `1920×1080`、`≤50 MB`，严禁与任一 Slide 字节相同或命名为 `cover.png`，预览图不得塞进内包。**原有封面仅在通过 3A–3D 全部标准时复用；旧版方正粗黑边大字报或跑题网图封面必须重做。**

> **核心定位**：正文重纪实，**封面是高点击率的现代科技/财经杂志大片海报**——遮住下方视频标题，单看封面 1 秒就能读懂「讲谁的什么大事、为什么必点」。

### 3A. 视觉创意（全面偏向 Gemini AI 电影感大片）

- **默认首选 Gemini 原生创意大片**：围绕本期核心冲突用 Gemini 图像生成打造高对比、强景深、电影级光影的 `1920×1080` 全画幅主视觉，摆脱免费图库束缚。
- **严禁跑题与廉价凑数网图**：封杀落灰家用路由器、奇怪头盔、无关政治/欧盟旗帜会议照、昏暗同质化机房走廊、灰蒙远景。
- **按题材具象化**：
  - 芯片/算力/开源：微距发光芯片、晶圆、光路主板或算力矩阵斜透视，用冷暖光流表现突破或瓶颈；
  - AI 模型/软件/数学：高质感几何核心、声波/界面接管设备张力、暗调全息公式与光束；
  - 网安/漏洞/病毒：暗调数字护盾撕裂、代码流与警示红光；
  - 机器人/航天/制造：低角度戏剧化仰拍或工业金属微距强边缘光；
  - 双雄交锋（VS）：左右或斜向冷暖双阵营光影对峙与标志意象碰撞。
- **强人物才用真人**：仅专访、讲话、高层冲突或掌门人亲自站台时才让真人出镜（纯发新品/技术突破/网安漏洞不必硬塞 CEO 头）；确需真人时先核实本人长相参考，做杂志级打光融合或选用自带暗调光影的合规高清近景，确保神似本人、无抠图硬缝。封面严禁伪造新闻台标、假彭博终端或假走势图。

### 3B. 三要素精准点题文案（彻底治好「没点题」）

单看封面 1 秒须同时传递：**① 硬锚点（必须点名公司/模型/产品/人物，严禁省成「AI」「机器大脑」「谷歌上新」）+ ② 具体硬事实或数字 + ③ 冲突/反差/痛点悬念**。

采用**主标（5–10 字重拳定调）+ 精炼副标（6–14 字补齐锚点/数字/冲突）**，或**顶部短标签（2–5 字）+ 主标**（英文 2–5 词主标 + 3–7 词副标）；主副标互补不重复、不照抄整句发布标题、严守事实与疑问语气。

- ❌ `谷歌上新 / 快两倍！` → ✅ 主标 `Gemini Helium 暴涨2倍` ｜ 副标 `价格不变 旧旗舰五周就过时？`
- ❌ `七分钟干活 / 机器大脑` → ✅ 主标 `物理智能 π1 炸场` ｜ 副标 `机器人连续自主作业冲上7分钟`
- ❌ `AI挖百洞 / 防线换代` → ✅ 主标 `Gemini 48小时挖百洞` ｜ 副标 `谷歌网安专模曝光 零日防线失效？`
- ❌ `昇腾混训 / AI写算子` → ✅ 主标 `DeepSeek 混训破局` ｜ 副标 `英伟达+昇腾950DT AI自写算子`

### 3C. 现代科技财经杂志风排版（去方正、去粗黑边、多版式与主题色）

- **告别方正方块字**：**严禁**直排系统默认正方黑体堆两行等宽豆腐块！
  - 科技/AI/热点优先**偏窄长（宽高比 ~0.78–0.88）、带 6°–10° 动能斜切、锐利切角**的展示体风格（如得意黑 `Smiley Sans`、优设标题黑、阿里妈妈数黑体）；关键数字与英文品牌放大 **1.35×–1.8×** 制造强弱节奏。深度财经/人物可选**锋利粗宋体/标题明体**配紧凑无衬线副标。
  - 若路径 A 本地仅剩系统黑体（禁止联网下载字体），**必须**施加窄化斜切（如 `skewX(-8deg) scaleX(0.88)`）+ 紧凑字距 + 主副标字号差（1.8×–2.4×）+ 核心数字超大化 + 主题色细竖线/暗玻璃微胶囊标签，打破方正感。
- **彻底废除 12–18 px 厚重粗黑描边**：改用**自然暗调景深 + 平滑定向暗角渐变 + 多层柔和投影**（最多极克制 1–2 px 微锐边），严禁黑分栏与实心文字面板。
- **题材主题色（拒绝万年白+亮黄）**：主字亮白（`#FFFFFF`/`#F8FAFC`），每期按题材择一强调色：芯片算力用**电光青蓝 `#38BDF8` / 熔金琥珀 `#F59E0B`**；网安危机/死穴用**警示炽红 `#FF4D4F` / 烈焰橙 `#FF6B2C`**；万亿营收/重磅发布用**暖琥珀金 `#FBBF24`**；VS 对决用**冷暖双色碰撞**；航天/科学用**冰银白 + 极光青 `#22D3EE`**。
- **4 种版式轮换（禁连续三期同版式或同配色）**：① 斜透视大片 + 左暗景深排字；② 仰拍/居中大片 + 底部压底排字；③ VS 左右/斜向双阵营对决；④ 杂志特写 + 顶部短标签 + 侧边错落大数字。
- **双路径与安全区**：优先 **路径 B（Gemini 一体化杂志直出，画面与字效最融合，出现任意错字/缺笔/方正呆字立刻切路径 A 重排）** 或 **路径 A（Gemini 无字大片 + 本地非方正展示体可控排字，零错字稳妥）**。四边留 `>=5%` 安全距；右下角 **32% 宽 × 25% 高** 留给时长标，避开关键词、数字与五官。
- **Gemini 封面 Prompt 骨架**：

> Cinematic modern tech/finance magazine-grade 16:9 key visual (1920x1080), full-bleed to all four edges, zero borders, zero split boxes, zero watermarks or fake UI screenshots. [Concrete dramatic story visual — e.g. glowing AI processor on a dark precision PCB with golden energy trails / cyan-vs-crimson dual-tone showdown / sleek robotic hand under moody rim lighting]. Rich directional lighting, shallow depth of field, high micro-contrast, naturally dark atmospheric negative space on [left / bottom / upper-left] for clean typography (NO solid black panel). [Path A: Render ZERO text or numbers. / Path B: Overlay verbatim Chinese display typography using sleek condensed ~8-degree forward-slanted sharp-terminal poster lettering (Smiley Sans editorial style — NOT stiff square boxy Heiti/Noto block text), oversized key numbers and brand anchor, clean soft drop shadow, ZERO thick black outline: Headline "..." + Subtitle "...".]

### 3D. 跨期防撞图与四道验收

1. **点题盲测（一票否决）**：遮住视频标题看 1 秒，说不清「主角 + 核心事实/数字 + 冲突」即打回重写。
2. **1920×1080 全尺寸验图（一票否决）**：核查零错字/缺笔/事实错误；出现方正呆板黑体、厚重粗黑描边、跑题廉价网图、灰蒙低对比、抠图硬缝或 AI 畸变直接返工。
3. **320×180 + 120×68 双尺预览（模拟时长遮罩，仅放工作目录）**：`320×180` 下主副标、数字与焦点清晰高级；`120×68` 下主标大字、核心数字与主体一眼可辨（不为硬塞小图删点题信息或退回粗黑边）。
4. **跨期防撞图**：严禁近期或同批复用同一张真人肖像；严禁连续两期机房走廊背景；连续三期拉开版式或主题色；批量交付须拼缩略图墙目检。仅返工不合格封面，不动合格正文。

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
"""Image Gemini V4.4 offline Style 3 QA gate (self-contained, zero GitHub dependency)."""
import argparse, hashlib, io, json, math, os, re, shutil, stat, subprocess, sys, tempfile, zipfile
from pathlib import Path, PurePosixPath
from fractions import Fraction

VERSION = 'Image Gemini V4.4'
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

## 附录 C：离线财经图表辅助脚本

文件名：`scripts/render_finance_chart.py`。已有本地脚本时直接沿用，否则提取使用。

```python
#!/usr/bin/env python3
"""Offline financial chart renderer. Source data must be independently verified."""
import argparse,json,math,os
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
import numpy as np

def main():
    p=argparse.ArgumentParser();p.add_argument('--spec',required=True);p.add_argument('--output',required=True);a=p.parse_args();s=json.loads(Path(a.spec).read_text(encoding='utf-8-sig'));out=Path(a.output);out.parent.mkdir(parents=True,exist_ok=True)
    for k in ('chart_type','title','unit','source','as_of_date','labels','series'):
        if not s.get(k):raise ValueError(f'missing {k}')
    x=np.arange(len(s['labels']));series=s['series'];kind=s['chart_type'];assert kind in ('line','bar','grouped_bar','dual_line')
    assert all(len(v['values'])==len(x) and all(type(y) in (int,float) and math.isfinite(y) for y in v['values']) for v in series)
    if kind=='bar':assert len(series)==1
    if kind=='dual_line':assert len(series)==2 and series[1].get('unit'),'dual_line requires two series and second unit'
    for f in ['/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc','/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc','C:/Windows/Fonts/msyh.ttc']:
        if os.path.isfile(f):font_manager.fontManager.addfont(f);plt.rcParams['font.sans-serif']=[font_manager.FontProperties(fname=f).get_name(),'DejaVu Sans'];break
    plt.rcParams['axes.unicode_minus']=False;bg='#0B1220';fg='#F8FAFC';muted='#94A3B8';palette=['#38BDF8','#F59E0B','#34D399','#F87171','#A78BFA'];fig=plt.figure(figsize=(19.2,10.8),dpi=100,facecolor=bg);ax=fig.add_axes([.08,.24,.84,.55],facecolor='#111A2E');ax2=ax.twinx() if kind=='dual_line' else None
    for axis in [ax]+([ax2] if ax2 else []):
        axis.tick_params(colors=muted,labelsize=14);axis.spines[['top','right','left','bottom']].set_color('#22304A')
    ax.grid(axis='y',color='#22304A',linestyle='--');ax.set_axisbelow(True);handles=[]
    for i,v in enumerate(series):
        c=v.get('color') or palette[i%len(palette)];target=ax2 if ax2 and i==1 else ax
        if kind in ('line','dual_line'):
            line,=target.plot(x,v['values'],color=c,linewidth=3.5,marker='o',label=v['name']);handles.append(line)
            if s.get('highlight_last',True):target.annotate(f"{v['values'][-1]:g}",(x[-1],v['values'][-1]),xytext=(0,10),textcoords='offset points',ha='center',color=c,fontsize=15)
        else:
            w=min(.75/len(series),.5);b=target.bar(x+(i-(len(series)-1)/2)*w,v['values'],width=w*.92,color=c,label=v['name']);handles.append(b)
            if len(x)*len(series)<=24:target.bar_label(b,fmt='%g',color=fg,fontsize=12,padding=3)
    step=max(1,math.ceil(len(x)/10));ax.set_xticks(x);ax.set_xticklabels([v if i%step==0 or i==len(x)-1 else '' for i,v in enumerate(s['labels'])]);ax.set_ylabel(series[0].get('unit',s['unit']) if ax2 else s['unit'],color=muted,fontsize=15)
    if ax2:ax2.set_ylabel(series[1]['unit'],color=muted,fontsize=15)
    ax.legend(handles,[v['name'] for v in series],loc='upper left',frameon=False,labelcolor=fg,fontsize=14)
    fig.text(.08,.94,s['title'],color=fg,fontsize=32,weight='bold',va='top');fig.text(.08,.875,f"{s.get('subtitle','')}  |  {s['unit']}",color=muted,fontsize=17,va='top');fig.text(.08,.188,f"Source: {s['source']}  |  As of: {s['as_of_date']}",color=muted,fontsize=13,va='top');fig.savefig(out,dpi=100,facecolor=bg);plt.close(fig);print(json.dumps({'ok':True,'output':str(out),'title':s['title'],'source':s['source'],'as_of_date':s['as_of_date']},ensure_ascii=False))
if __name__=='__main__':main()
```
