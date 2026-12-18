---
name: image-gemini
description: V4.3｜完整离线自包含的动态纪录片与财经视频视觉制作 + 强制 Python 程序验收（基于 V4.2 离线原稿预检、原始 ZIP 字节保护、5000 字符 metadata 预算与 qa_gate.py 验收，全面升级独立封面：Gemini 创意视觉大片主导、三要素精准点题主副标、现代科技财经杂志风非方正斜锐展示体与无粗黑边排版、多版式主题色与跨期防撞图四道验收）。
---
# Image Gemini V4.3 — 动态纪录片与财经视频视觉制作 + 强制程序验收

本版基于 Image Gemini V4.2，完整保留其离线原稿预检、原始 ZIP 字节保护、5000 字符 metadata 预算、动态视觉/财经图表与强制 Python `qa_gate.py` 程序验收（**先通过原稿预检，再生产，最后用实际代码验收最终 ZIP；不能把素材齐全当成 EXE 兼容**）。V4.3 重点重构 **第 5 节独立封面体系**：全面转向 **Gemini 创意视觉大片主导 + 三要素精准点题主副标 + 现代科技财经杂志风非方正展示体与无粗黑边排版 + 跨期防撞图四道验收**。

## 0. 离线执行入口（Gemini 无 GitHub 权限）

- 本 Skill 是独立规范，不需要读取 GitHub、网页仓库、远程 Skill 或私有 EXE 源码。以下 EXE 契约依据已核对的 `finance-codex-full-pipeline` 源码版本 `af6f78140eeecbf93b728120139ffd703e7e70a4` 固化；不要求 Gemini 自己访问仓库。
- 随包提供 `scripts/qa_gate.py`，必须实际执行 Python 代码。仅上传单文件时，从末尾【内嵌完整校验器】原样提取 Python 源码到工作目录 `scripts/qa_gate.py` 后执行；不能仅用模型阅读代码或手写相同格式的 JSON 代替。已存在的本地 V4.1 `assemble_slide.py` 和 `render_finance_chart.py` 可继续使用；如没有，按第 4 节本包附带的工具执行。单文件版的附录同时内嵌两个辅助脚本，可按文件名原样提取。
- 环境要求：Python 3.10+、Pillow、FFmpeg/ffprobe（含 libx264；财经图表需要 matplotlib/numpy 和合适中文字体）。先实测文件、Python、ffprobe/ffmpeg 和输出权限。若 Gemini 只有文字/图片工具，没有真实文件 I/O 或代码执行，只交付已实际生成的素材及准确失败原因，不许声称 QA 通过。
- **本包离线校验器是制作端独立程序，并非官方 EXE 验证器。** 没有官方本地 checkout 时照常执行离线 QA，完整结构通过只能标记 `STRUCTURE_PASS_EXE_UNVERIFIED`、文件名含 `EXE_UNVERIFIED`。如用户已提供可离线执行的完整官方源码目录及 commit SHA，直接使用 `--official-root`、`--official-sha`；不要联网下载。官方命令和真实返回结果是唯一允许标 `EXE_READY` 的依据。只提供校验脚本单文件、截图或文档不等于具备官方依赖。
- **不调用任何付费 TTS、Fish API、Remotion、YouTube 上传或重新配音。** 所有预检和导入检查离线运行；授权核查/事实核查仍需正常搜索公开信息，不等于读取 GitHub。

## 1. 适用范围及工作方式

收到完整口播、单个/多个 ZIP、已有静态图包升级、Drive 输入目录时直接处理完整请求。默认动态 Style 3：每 Slide 对应一个静音、1080p 的 `slideN.mp4`，每集一张独立全屏封面、metadata、外置素材来源与 QA。明确只修格式、只修封面、只搜图或单页测试时严格限制范围，禁止重做合格素材。静态包仅在用户要求升级动态时转换；格式修复绝不重新编码合格视频。发现已有工作时核验并复用，缺什么补什么。

聊天模式完成用户明确指定的全部集数；Drive 定时任务按用户指定每轮数量，未指定时一次 3–5 篇（首次试运行可 1 篇）。固定本轮独立 episode 清单，后续续作从真实文件状态恢复；绝不能用缩小本轮目标的方式获得虚假全通过。未达标项单列，可继续其他篇的素材制作；不能把未全部通过的本轮交付成完整 verified batch。

## 2. 原始 ZIP 保护 + 制作前 Python 硬门禁

### 2.1 完整基线

1. 先读取所有原始 ZIP，确认实际篇号/主题/完整视频主标题/独立预计 Slide 数。大 ZIP 套小 ZIP：逐篇无损提取原始内包，另记录原始外包成员及 SHA-256；参考图/来源资料、原始外包附属文件单独保留。不能把参考图 ZIP 当成视频 ZIP。
2. 每集保留完整不可变原始 ZIP，记录每个成员原相对路径、文件大小、SHA-256（以解压字节为准）和 CRC。若只有原稿文件，建立包括原字节及所有原始非参考素材的完整源 ZIP 快照，并记录与上传文件哈希一致。已做过的残缺中间包不能冒充最初基线。
3. 从完整原包复制制作候选，不得按白名单重建而丢弃音频、原有 metadata、原稿、发音、字幕、回执及未知文件。原始目录项、路径及字节均保留。仅允许明确目标图片/视频/封面变化及明确要求的 metadata 修复。动态升级允许同 Slide 的静态媒体替换成 `slideN.mp4`，须写明 old→new；同格式仅改名必须字节一致，需重做时记录。不得保留同 Slide 两种别名。已有合格媒体和通过第 5 节（V4.3）验收的封面自动复用；旧版方正粗黑边或跑题网图封面须重做。禁止删除、覆盖、重编码、重配音、改名或搬动任何音频及其依赖。
4. 原始有音频、`tts/`、manifest、receipt、时长文件或用户要求复用 TTS 时永久标记 prevoiced；后续即使丢失也不能降为普通未配音稿。不得改冻结口播标题、正文、Fish 标签、BOM、换行，不得伪造/重签 manifest、receipt。若原稿错误，冻结稿只报告阻塞；无音频且明确授权修稿时，先修正独立主标题或结构，再重新冻结，保留旧稿及修订记录，禁止把有配音的旧稿静默改写。
5. 发现原有非目标文件与 EXE 规则冲突，保留原包，报告具体冲突，禁止通过删除原始文件获得 PASS。原有来源、署名若用户授权移至外部审计资料，记录原路径及 SHA；否则不能擅自删减。生成的审计资料不塞进导入内包。

### 2.2 制作前检查：不能等做完图才发现错标题

第一非空行必须是真实完整的视频主标题，去掉开头 Markdown `#` 后 1–100 个字符。绝不能是 `Slide 1`、`Scene 1`、`### Slide 01｜...`、`**Slide 1**`、`[tense]`、`EP01`、`标题` 等。`Slide 1` 虽只有 7 个字符，仍直接触发 `SLIDESHOW_TITLE`。主标题不是 metadata 自动替代项，也不能拿文件名盲补；必须独立核实与本篇一致。完整标题和第一分镜之间不得有独立 HOOK 或孤立口播，只允许空行及独立 Markdown 横线。

UTF-8 原稿示例：

```text
# OpenAI 十二篇数学论文到底意味着什么？

### Slide 1｜研究背景
[conversational, curious] 第一页完整口播正文。

### Slide 2｜证据和局限
[measured] 第二页完整口播正文。
```

Slide/Scene 标题从 1 连续到 N，不能重复、跳号、缺页；支持 `Slide 01 — ...`、`Slide 1｜...`、独立 `**Slide 1**` 等已知格式。每页有实际可朗读内容，不能只有 Fish 标签；标题不进配音。主标题与 metadata 标题可以措辞不同，但必须对应同一视频。冻稿无需重新按字数/语气标签改写。普通制作不能加 HOOK 单独素材或结语。

### 2.3 创建任务计划并实际运行预检

建立 `plan.json`，示例如下（示例视觉结果、集数、时长不能照抄）：

```json
{
  "expected_ids": ["001"],
  "episodes": [{
    "id": "001",
    "source": "work/original/001.zip",
    "expected_title": "本期真实完整主标题",
    "expected_slides": 2,
    "prevoiced": false,
    "changes": {},
    "mode": "dynamic",
    "target_durations": [23.5, 25.0],
    "candidate": "work/candidates/001_标题.zip",
    "visual_qa": {"slides_passed": [1,2], "cover_passed": true, "metadata_passed": true, "license_passed": true}
  }]
}
```

- 所有 `expected_ids` 和各集 `expected_title`/`expected_slides` 来自任务范围及原始独立篇目核对，不得从失败的候选结果反向生成。若源稿另有文件名，用 `source_narration` 明确原成员；候选在原稿同级添加字节相同的 `original_narration.txt`，不删除原文件，已有唯一识别稿则不得添加第二份。
- `changes` 只包含允许修改的原始成员到目标路径，例如 `{"metadata.json":"metadata.json","slide_001.png":"slide1.mp4","cover.png":"thumbnail.png"}`。同格式纯改名默认要求字节一致；确实需视觉替换且获得授权时可设置 `byte_exact_renames:false`，不得用于音频。此授权与原稿基线在预检后锁定。`mode:repair` 用于仅修格式的原有视频或静态包，不要求编造旧镜头计划；`mode:static` 只用于明确静态交付。新动态生产必须填真实 `target_durations`。`visual_qa` 在最后实看以后填写，不提前声称 PASS。

```bash
python scripts/qa_gate.py preflight --plan plan.json --state original-state.json --report preflight-qa.json
```

必须真实 exit 0、`ok:true`、`passed == expected == 本轮总篇数` 才能认定预检全通过。预检执行 UTF-8、主标题、Slide 结构、原始 ZIP 路径/CRC/全成员 SHA-256 及原始 prevoiced 状态检查。元数据长度可在后续明确授权修复，不因源 metadata 超限就丢弃原始文件。不要手工编辑 `original-state.json`，或跳过失败篇再谎报全批通过。局部失败时继续未受影响的素材工作，完整发布仍需全部门禁通过。

## 3. 视觉制作：沿用动态纪录片与财经双模式

### 3.1 模式、时长与节奏

- 自动识别一般纪录片（调查、历史、案件、地缘、科技、科学、城市等）或财经经济模式（股票、财报、公司收入、估值、投资、宏观）。通篇读稿，建立逐页内容与镜头表。每集无强制统一 Slide 数，以原稿实际为准。
- 预配音：对应每页原 MP3 实测 ffprobe 时长及 rendered_segments.json，不改音频；未配音先去 Fish 标签及空白，中文含标点字符数 / 4.8 秒（或仅 CJK/字母数字 / 4.5），英文词数 / 2.4，最低 5 秒。记录 T 和是否估计。新制作目标 `T+1.5s`，重停顿未配音 `T+2s`，任何情况下至少 `T+1.0s`。不能用最后一帧冻结来补长度。
- 一般镜头 4–6 秒，财经重要数据图表 8–12 秒，常规镜头数约 `max(1,round(T_target/5))`。顺序镜头时长总和达到目标；广景、环境、证据特写、细节和转场交替。禁止同集重复同一素材、三个连续构图雷同。底部 15% 字幕安全区，画面铺满四边，禁止黑边、字幕盒、遮挡新闻原字幕的灰条。
- 一般纪录片目标至少 60% 的成片时长是真实非 AI 素材；逐篇按实际镜头秒数计算，不能按张数凑比例。财经目标约 35% 实拍视频、30% Python 数据图表、20% 高清真实照片、15% AI 重建，非 AI 合计约 85%。未达目标继续搜集/修正，实在无法达到须说明，不得假装达标。实际素材分布、来源、时长留外部审计。明确只搜图时保持原搜图交接范围，不补 AI 图、不生成封面和 EXE 包。

### 3.2 素材、事实及商业授权

所有外部视频、照片及封面中直接拼入的外部实拍原图需核实可商业使用且允许修改的许可，记录具体 URL、作者、许可与实际用途（独立封面默认按第 5 节 Gemini 创意视觉大片路线执行，不受正文实拍占比限制）。公开可见不等于授权；拒绝未知许可、editorial-only、CC BY-NC、CC BY-ND，严禁盗用付费纪录片/流媒体；优先 PD/CC0/CC BY/合规 Pexels/Pixabay，CC BY-SA 必须满足署名及 ShareAlike，不能与 Standard YouTube License 选项冲突。不能核实许可则替换。必须保留所需署名及链接；不伪造来源/许可。版权水印不能抹掉，带水印素材直接拒绝。

- Tier A 真实 B-roll：Pexels/Pixabay/Wikimedia、Internet Archive 公版新闻片、NASA/NOAA 等核实具体权利来源。使用可下载 MP4/MOV/WebM、横屏或可干净裁切、1080p 优先，真正历史档案最低可 720p；无烧录字幕、水印。边缘档案文字可在不改变含义的前提下小幅裁切，最大底部 10%，不使用遮罩糊掉字幕。优先按场景具体中英文及当地语言检索，不用无关企业宣传片替代证据。
- Tier B2 高清照片：优先复用原包合格资产，再找有授权的 1920×1080 原生可用裁切图片，适用真实人物/地点/档案。Ken Burns 动画 4–6 秒，交替 zoom_in/zoom_out/pan_left/pan_right。
- Tier C：正文里只有无法拍摄、历史重建、概念场景、真实搜图失败或许可不可用时用可用的真实图像生成工具补足。不得假造新闻照片、媒体页面、金融终端或图表。可能被当作真实记录的重建图，右上角小字“场景重建”/“Reconstruction”，且底部安全区不受影响。记录 AI 来源于外部审计。可用 Veo 时最多 1–2 次用于 Slide 1 或最高冲击高潮，不依赖 Veo 填全篇。不能生成时保留已取得资产和真实失败说明。
- 下载限速：Wikimedia 大图优先请求 `iiurlwidth=2048`；并发 ≤2 或间隔 0.8–1.5 秒，尊重 429。必要时只裁取 7.5–8 秒远程片段而不是下载全片；仅去除明确无用的追踪参数，不能破坏授权/签名下载参数。不要抓取付费或禁止下载内容。

### 3.3 财经专用图表（Tier B1）

财经图表必须 Python/matplotlib 程序实绘，绝不让 AI 生图生成股价、收入、估值、宏观数据或表格。每个数据点来自公司 IR/SEC/交易所披露、官方央行/统计局、FRED 或可靠市场数据。注明精确 title、unit、as-of date、source（图内和审计均有）；未证实的数字不得估算补齐，缺数据就画真实子集或省略。1920×1080 深色新闻图表，底部 15% 留安全区，坐标轴、图例、标题、来源无重叠，gentle_zoom 1.03x 约 8–12 秒停留。正文公司/金融视觉保持真实新闻摄影风格，禁止伪造图表截图、彭博页面或新闻标题卡（独立封面执行第 5 节）。

## 4. FFmpeg 组装与逐页实看

已有本地 V4.1 `scripts/assemble_slide.py`、`scripts/render_finance_chart.py` 优先原样复用；随本包提供独立兼容实现，缺原脚本时可使用。禁止仅写计划却声称视频已生成。

每页生成一份 `slideN_plan.json`：

```json
{"slide_id":"slide1","target_duration":16.5,"shots":[{"type":"video","path":"work/clips/exchange.mp4","start":2,"duration":5.5,"crop_bottom_pct":0},{"type":"image","path":"work/charts/revenue.png","duration":11,"motion":"gentle_zoom"}]}
```

```bash
python scripts/assemble_slide.py --plan work/slide1_plan.json --output work/out/slide1.mp4 --qa-dir work/qa
python scripts/render_finance_chart.py --spec work/chart.json --output work/assets/chart.png
```

每页 1920×1080、30fps、H.264、yuv420p、无任何音轨 `-an`、SAR 1:1、+faststart。V4.1 使用 2560×1440 超采样、veryfast、CRF24、maxrate 1350k/bufsize 2700k，尽量 30–37 秒约 3.5–6.5 MB（具体大小以实际为准，不承诺固定），可 `--high-bitrate` 用 CRF20 仅用户明确需要本地高码率时。多镜头拼接后 ffprobe 实测，验证时长、尺寸、音轨；first/mid/last QA 画面必须实际生成并逐页实看，无黑帧、拉伸、水印、烧录字幕、图表重叠、AI乱码或语义错图。对失败镜头局部返工，保留已通过镜头和音频。若 FFmpeg 或实际输出工具不存在，交付素材、JSON计划及明确待组装状态，不制作空 MP4，不报通过。

财经图表 JSON 至少含 `chart_type`（line/bar/grouped_bar/dual_line）、`title`、`unit`、`source`、`as_of_date`、`labels`、`series`（每组 name/values、可选 color/unit），值与 labels 等长并由真实来源核实，禁止填模拟数字作为实际交付。

## 5. 独立封面：V4.3 Gemini 创意大片、精准点题与现代杂志风排版

每集恰一张独立 `thumbnail.png` 或 `.jpg`（或 `.jpeg`），严格 `1920×1080`，`≤50,000,000 bytes`，严禁与任一 Slide 字节相同，严禁用 `cover.png`，严禁将缩略图预览写进内包。**原有封面只有逐项通过新版 5A–5D 验收才可复用；旧版 V4.1 遗留的方正粗黑边大字报或跑题凑数网图封面必须返工重做。**

> **核心定位（封面与正文分层）**：正文 `slideN.mp4` 坚持高比例真实素材与 Python 实绘可核验图表；**封面是独立的高点击率“现代科技/财经杂志大片海报”**，核心目标是让观众**不看下方视频标题，单看封面 1 秒就能读懂「讲谁的什么大事、为什么必点」**，并呈现一线专业频道视觉质感，彻底告别廉价凑数网图、没点题的 4 字谜语、呆板方正方块字与粗黑描边大字报。

### 5A. 视觉创意与出图路线（全面偏向 Gemini AI 电影感大片）

- **默认首选 Gemini 创意视觉大片**：读完标题、开场和核心冲突后，优先用当前环境可用的 **Gemini 图像生成（如 Nano Banana）** 原生创作高冲击力、电影级光影、强纵深与高微对比度的 `1920×1080` 全画幅主视觉（对标高质感科技财经大片，如发光算力芯片与金属电路光路、冷暖双阵营对抗光束、工业级微距与戏剧化仰拍），不再受限于免费 Wikimedia / Pexels 实拍图库。
- **彻底禁掉跑题与廉价凑数网图**：严禁为了凑“免费实拍”使用与故事脱节、灰蒙蒙或廉价日常照片（反面红线：落灰家用路由器、莫名头盔、无关政治/欧盟旗帜会议照、昏暗千篇一律的机房走廊、主体极小的灰暗远景）。
- **按题材把抽象新闻具象为视觉奇观**：
  - **芯片 / 算力 / 硬件 / 开源架构**：电影级微距芯片、晶圆、发光主板或算力矩阵斜透视大片，用冷暖光流直接表达突破、混训或产能瓶颈。
  - **AI 模型发布 / 软件能力 / 算法与数学突破**：转化为高质感具象视觉隐喻（发光几何核心、声波/界面接管终端设备的张力、极简暗调全息公式与高能光束等），严禁贴空洞服务器走廊。
  - **网络安全 / 零日漏洞 / AI 病毒攻防**：暗调高反差数字防线被撕裂、代码流侵蚀与警示红光等编辑级意象，严禁贴家用路由器或普通电脑桌面。
  - **机器人 / 航天 / 前沿制造**：戏剧化低角度仰拍或电影级工业特写（清晰机械结构、真实金属材质、强边缘光），拒绝模糊远景或奇怪陈列品。
  - **双雄正面交锋 / 路线对决（VS 类）**：画面必须直接体现“交锋感”（左右或斜向冷暖双阵营光影对峙、双方代表性产品/意象碰撞），严禁只放单方人物或单调机房。
- **强人物新闻才用真人，且做大片级融合**：
  - 仅当本篇真正以具体人物为核心主角（专访、关键讲话、政策拍板、高层冲突、掌门人亲自站台）时，才让真人出镜；单家公司发新品、技术突破、网安漏洞或行业格局**不必硬塞 CEO 大头照**。
  - 确需真人出镜时，先核实当事人在报道时点的真实长相并检索清晰参考照，再用 Gemini 基于真实参考做**杂志封面级打光、景深与场景融合**（或选用自带高级暗调光影的高清合规实拍），确保本人五官高度可辨、神态自然、轮廓无抠图硬缝，不得捏造虚假会面或崩脸失真。
- **合规底线**：封面严禁伪造虚假新闻台标、假彭博/券商终端屏幕或编造虚假数据走势图；如直接拼入外部实拍原图仍须核验商用改编授权；YouTube `metadata.json` 不例行宣传 AI。

### 5B. 三要素精准点题文案（遮住视频标题，单看封面 1 秒看懂）

- **点题三要素（缺一不可）**：遮住下方 YouTube 发布标题，单看封面 1 秒必须能立刻读出「讲谁、发生了什么具体大事、冲突/悬念在哪」：
  1. **硬锚点（必须点名）**：直接写出核心公司、产品、模型、人物或专名（如 `DeepSeek`、`OpenAI`、`Gemini 钛金版`、`华为昇腾`、`物理智能 π1`、`星舰 B24`）。**严禁省掉主角换成「AI」「机器大脑」「谷歌上新」这类空泛代称！**
  2. **具体硬事实 / 硬数字**：写出最具冲击力的数字、指标、价格或动作（如 `破百万颗`、`48小时挖百洞`、`每小时$42`、`连续自主7分钟`、`一夜12篇论文`）。严禁自造隐晦黑话或空洞口号（如「防线换代」「开库就偷」「七分钟干活」）。
  3. **冲突 / 反差 / 痛点悬念**：把“为什么值得点”讲透（如 `华为冲破万亿 产能成死穴`、`谷歌直接免费狙击`、`开源库秒中招`、`黎曼猜想真被破了？`）。
- **主副双层层级（告别把标题硬砍成 4 字谜语）**：
  - 推荐 **「主标题（5–10 字，重拳定调）+ 精炼副标题（6–14 字，补齐主角/数字/冲突）」**，或 **「顶部短标签（2–5 字，锁死品牌/领域锚点）+ 主标题（5–10 字）+ 短副标（可选）」**。英文封面用 2–5 词主标 + 3–7 词副标。
  - 主副标分工互补、字号拉开清晰层级，不上下重复，也不整句照搬发布标题；严守事实准确，勿混淆营收与股价，保留预测与疑问语气。
- **点题正反对照（写文案前必自检）**：
  - ❌ `谷歌上新 / 快两倍！`（没提模型名、像废话） → ✅ 主标 `Gemini Helium 暴涨2倍` ｜ 副标 `价格不变 旧旗舰五周就过时？`
  - ❌ `七分钟干活 / 机器大脑`（丢主角、不知所云） → ✅ 主标 `物理智能 π1 炸场` ｜ 副标 `机器人连续自主作业冲上7分钟`
  - ❌ `AI挖百洞 / 防线换代`（没提谷歌与零日漏洞、口号空洞） → ✅ 主标 `Gemini 48小时挖百洞` ｜ 副标 `谷歌网安专模曝光 零日防线失效？`
  - ❌ `每小时$42 / 谷歌免费杀`（漏了 OpenAI 和电脑接管战场） → ✅ 主标 `OpenAI 每小时烧$42` ｜ 副标 `AI语音接管电脑开战 谷歌免费狙击`
  - ❌ `昇腾混训 / AI写算子`（漏了最大流量锚点 DeepSeek 与英伟达） → ✅ 主标 `DeepSeek 混训破局` ｜ 副标 `英伟达+昇腾950DT AI自写算子`
  - ❌ `AI蠕虫 / 开库就偷`（“开库”歧义、没点出编程智能体） → ✅ 主标 `AI编程蠕虫曝光` ｜ 副标 `专攻代码智能体 打开开源库就中招`

### 5C. 现代科技财经杂志风排版（去方正、去粗黑边、多版式与主题色）

- **彻底告别呆板方正方块字**：
  - **严禁**直接用正正方方、机械等宽的系统黑体（如直排默认 `Noto Sans CJK SC` / `思源黑体`）上下等大堆两行豆腐块！
  - **优先选用非方正、有锋芒与速度感的展示字体**：
    - **科技 / AI / 硬件 / 热点资讯**：优先**偏窄长（宽高比约 0.78–0.88）、带 6°–10° 动能斜切、笔画起收带锐利切角**的展示字体风格（如 **Smiley Sans 得意黑**、**优设标题黑**、**阿里妈妈数黑体**、**站酷高端黑/酷黑**）；关键英文品牌与数字搭配紧凑硬朗无衬线（如 DIN Condensed / Oswald / Montserrat Black），并放大至中文字号的 **1.35×–1.8×** 制造视觉起伏与破格节奏。
    - **深度财经 / 宏观趋势 / 悬念与人物专题**：可选用**锋利高反差粗宋体 / 现代杂志标题明体**（如思源宋体 Heavy / 杂志衬线标题体），或主标中仅对 1–2 个情绪爆发词做锐利笔锋强化，搭配清爽紧凑无衬线副标，凸显高端刊物气质。
    - **代码层防退回方正黑体铁律**：若走路径 A，优先加载开源商用展示体（如 `SmileySans-Oblique` 或 `Noto Serif CJK Heavy`）；若环境只剩系统黑体，**必须**通过 HTML/CSS 或 Pillow 施加 **窄化 + 动能斜切（如 `skewX(-8deg) scaleX(0.88)`）+ 紧凑字距 + 主副标强字号差（主标约 1.8×–2.4× 副标）+ 核心数字超大化 + 主题色细竖线/半透明微胶囊标签**，绝不允许原样直排正方黑体。
- **彻底废除 12–18 px 厚重粗黑描边**：
  - **严禁粗黑实心外描边**（廉价营销号/表情包感主因）。清晰度改用**杂志级可读性三件套**：
    1. 底图文字区原生具备电影级暗部景深 + **平滑定向局部暗角渐变**（渐变下仍保留画面细节，严禁硬黑分栏与纯色文字面板）；
    2. **细腻多层柔和投影（soft ambient shadow + 紧致微暗底影）**，必要时最多叠加极克制的 1–2 px 深色微锐边，字腔干净通透；
    3. 副标题或顶部锚点标签可搭配**主题色细竖线、极简微亮分隔线或半透明深底微胶囊**提升层级感，禁用廉价霓虹杂光或倾斜促销贴纸。
- **按题材匹配高级主题色（拒绝全频道万年纯白+柠檬黄）**：
  - 主字以高纯度亮白（`#FFFFFF` / `#F8FAFC`）或浅金属银为基底，**每期按题材仅选 1 组主题强调色**点亮核心数字、冲突词、副标重点或锚点标签（禁止每期硬套 `#FFDF32`）：
    - 芯片 / 算力 / 开源 / 技术突破：**电光青蓝 `#38BDF8`** 或 **熔金琥珀 `#F59E0B`**
    - 安全漏洞 / 病毒 / 危机 / 暴跌 / 产能死穴：**警示炽红 `#FF4D4F`** 或 **烈焰橙 `#FF6B2C`**
    - 万亿营收 / 重磅发布 / 商业野心：**暖琥珀金 `#FBBF24`** / **香槟金 `#F5C451`**
    - 双雄正面交锋 / VS 题材：**冷暖双阵营撞色**（如科技青蓝 vs 警示炽红/琥珀橙）
    - 航天 / 基础科学 / 悬念揭秘：**冰银白 + 极光青 `#22D3EE`**
- **4 种版式灵活轮换（严禁全频道机械“左字右图”）**：
  1. **斜透视大片 + 左侧暗景深排版**：右侧/右下高质感斜透视主体（发光芯片、机械臂、硬件微距），左侧暗景深自然排入主副标与强调细线；
  2. **宏大仰拍/居中大片 + 下部压底排版**：主体居画幅中上（星舰升空、巨型设施、宏观建筑），底部柔和暗角承载宽幅大主标 + 副标（避开右下角时长区）；
  3. **双阵营对决（VS / Split 光影碰撞）**：用于两家巨头或两条路线正面交锋，左右或斜向冷暖对峙，标题压顶或压底突出戏剧冲突；
  4. **杂志特写构图**：人物或核心器物大特写，配顶部精致短标签 + 侧边错落主副标与超大核心数字。
- **双渲染路径（审美质感 + 零错字双重保障）**：
  - **路径 A（首选：Gemini 原生无字大片底图 + 非方正展示体可控排版层）**：先用 Gemini 生成 `1920×1080` 全出血无字视觉大片（构图时在目标文字区自然预留暗调景深负空间，不留硬黑块），再用可控排版层（HTML/CSS 渲染或 Pillow + 非方正斜锐展示字体）精准排入主副标题、动能斜切、大小字对比与多层柔和投影，100% 杜绝中文错字与笔画粘连。
  - **路径 B（Gemini 一体化杂志级直出）**：当环境调用支持高精度简体中文直出的 Gemini 图像模型且画面需要光影/材质一体化字效时，可在 prompt 中明确指定**逐字主副标题、非方正窄长微斜锐角展示字体、无粗黑描边、杂志级版式与主题色**整体直出；全尺寸验图只要发现**任意 1 个错字、缺笔、变形或方正黑体呆板字**，立即改走路径 A 重排文字层。
- **安全边距**：全出血铺满四边；文字距四边留 `>= 5%` 安全距；右下角 **宽 32% × 高 25%** 留给 YouTube 时长标记，避开主标关键词、关键数字与人脸眼口。
- **Gemini 封面底图 Prompt 骨架**（按题材填充括号项）：

> Cinematic modern tech/finance magazine-grade 16:9 key visual (1920x1080), full-bleed across all four edges with zero black borders, zero split title boxes, and zero watermarks or fake UI screenshots. [Concrete high-impact visual concept tied directly to the story — e.g., dramatic macro shot of a glowing AI processor on a dark precision PCB with golden energy channels / dual-tone cyan-vs-crimson showdown composition / dramatic low-angle close-up of a sleek robotic hand under moody rim lighting]. Rich directional cinematic lighting, shallow depth of field, high micro-contrast, sleek editorial aesthetic. Naturally dark, uncluttered atmospheric negative space on the [left / lower-left / upper-left] for clean magazine typography — NO solid black panel. [For Path A: Render ZERO text, letters, or numbers anywhere in the image. / For Path B: Overlay verbatim Chinese display typography using sleek condensed slightly slanted (~8-degree forward kinetic italic) sharp-terminal editorial lettering (Smiley Sans / modern tech-magazine poster style — NOT stiff square boxy Noto Sans or Heiti block text), strong size contrast with oversized key numbers and brand anchor, clean soft drop shadow, ZERO thick black stroke outline: Headline "..." + Subtitle "...".]

### 5D. 跨期防撞图与四道实战验收（不合格只返工封面）

1. **第一道一票否决（点题盲测）**：遮住下方发布标题，单看封面 1 秒——能否立刻说清「**核心主角/产品是谁** + **发生了什么具体事实或数字** + **冲突/点击理由是什么**」？只要落入没点题的泛称、口水词或隐晦黑话，直接打回重写文案。
2. **第二道一票否决（1920×1080 全尺寸质感与字形验收）**：
   - 核查错字、缺笔、多字、事实与数字/单位准确度；
   - 核查字体与排版——只要出现**呆板正方系统黑体直排方块字、12–18 px 厚重粗黑描边、文字遮挡主体/五官**，直接判不通过；
   - 核查视觉大片质感——只要出现**跑题廉价网图（路由器/怪头盔/无关旗帜/千篇一律机房走廊）、灰蒙低对比、抠图啃边硬缝、AI 崩脸或畸变**，直接判不通过重做。
3. **第三道缩览实战验收（320×180 首页卡片 + 120×68 小图推荐流）**：
   - 生成实际 `320×180` 和 `120×68` 两档内部预览（模拟右下角时长遮罩，预览留工作目录，严禁写进成品或 ZIP）；
   - **320×180（频道主页与手机信息流主力尺寸）**：主标题、副标题、关键数字与画面焦点全部清晰锐利、层次高级、一眼有点击欲；
   - **120×68（侧边极小缩览）**：不放大情况下，主标核心词、大数字与视觉主体依然一眼可辨、不发灰不糊团（副标以 320×180 清晰可读为准，严禁为硬塞 120×68 删掉点题信息或退回粗黑边大字报）。未实际看到预览输出则标记未验收，禁止编造视觉结果。
4. **第四道跨期防撞图检查（批量或连续更新必查）**：
   - 严禁近期或同批次复用同一张真人肖像（同一人物再次出现须换角度/场景光影，或改以产品/事件大片为主体）；
   - 严禁连续两期出现同质化机房走廊/服务器占位图；
   - 连续三期须在**版式构图**或**主题强调色**上做出区分；多篇批量交付时将全部封面拼成一张缩略图墙目检整体频道质感与多样性。
5. 仅修本次任务中不合格的封面，不动合格正文媒体和配音，不自动回改历史发布内容。

## 6. Metadata：明确字符预算（修复 6223 字符超限的回归问题）

每集恰一份 UTF-8 `metadata.json`：

```json
{"long":{"title":"正式 YouTube 标题（1–100 字符）","description":"自然完整、事实准确的简介正文\n\n必要素材署名与许可\n\n#标签1 #标签2 #标签3"},"language":"zh"}
```

**`long.title` 必须字符串 1–100 字符；`long.description` 必须字符串 1–5000 字符（含全部正文、换行、来源 URL、署名、许可、Hashtags）。** 可选 language 只能 zh/en；预配音保持原绑定语言，不因 metadata 修复改变。长度用实际解析 JSON 后 Python `len()` 检查，而非 JSON 文件字节数、字数估计、只计算正文或手工看。额外检查 UTF-16 code units 和 UTF-8 bytes 作为诊断，不混同 EXE 字符规则。发布简介通常以 3500–4500 字符以内为安全目标（含所有必需署名），不是最低长度。

- 新简介 1–3 段自然内容、准确来源、简短相关 Hashtags（建议 3–5），不要重复全稿。**必须为全部必需署名预留预算。** 用同一来源/作者/许可的合法合并署名，去冗长重复说明，缩短简介及非必需链接，完整原始素材来源审计另外保留。不可因超限删掉法律/许可要求的署名、作者、标题、源 URL、许可链接或修改说明；不能无脑 `description[:5000]` 截断链接/许可。若必要署名本身超限，改选更少/更合适的合规素材、采用许可明确允许的外部署名方案，或标记阻塞；绝不伪造或隐去必要署名。
- 沿用不在发布标题/简介中例行宣传 AI 制作的原则；真实重建与封面生成来源写 `sources_and_audit.md`，如平台或法律要求披露合成/重建，必须如实披露，不能用这条规避强制披露。
- metadata 中原来超过 5000 字符时仅授权调整发布字段，保留其余 JSON 字段、语言、原始完整署名及审计；如果原始内容事实有疑点，只标记给用户，不静默改动冻稿。修改前后长度、字段变化写日志。
- 单纯标题/metadata/ZIP 命名故障不触发重搜图、生成视频或重新配音。

## 7. 自包含 Style 3 EXE 契约（不依赖 Github）

普通新包根目录直接包含：

```text
001_安全标题.zip
├── original_narration.txt
├── metadata.json
├── slide1.mp4
├── slide2.mp4
├── ... slideN.mp4
├── thumbnail.jpg
└── fish_pronunciation.json  （仅原有/确有需要）
```

- 递归只允许一份 `original_narration.txt` 或 `narration.txt`，原字节不变。旧嵌套/预配音原有路径必须保留。仅原稿名不被识别时，同级增加字节完全相同的识别名，保留原稿。
- EXE 实际识别 `png/jpg/jpeg/webp/mp4`；新动态成品用 `slide1.mp4` 到 `slideN.mp4`。旧 `slide_001.png`、`scene-002.mp4` 可识别，但一个 Slide 不得保留两个媒体别名。所有支持的媒体扩展名均会被递归扫描，`cover.png`、额外 contact sheet/预览图/参考图/intro.mp4/hook.mp4 都可能触发 `SLIDESHOW_MEDIA_NAME`。独立封面只能 `thumbnail.png`、`.jpg` 或 `.jpeg`。旧封面合格仅改名时字节一致；若保护的非目标文件冲突不得静默删掉。
- 逐页媒体数量严格等于原稿 Slide 数，1..N 连续。图片实际解码，生成成品 1920×1080；视频实际 ffprobe，单视频流、正时长≤2 小时、动态 1920×1080 H.264 30fps yuv420p 无音频。独立封面实际解码 1920×1080 且≤50 MB，不能与任一 Slide 文件字节相同；EXE 可能允许缺封面自动生成，但本 Skill 不允许缺封面交付。
- metadata、Fish 发音配置按上述格式。`fish_pronunciation.json` 如 `{"slides":{"1":[{"original":"NVIDIA","spoken":"英伟达","kind":"pronunciation"}]}}`，仅真实需要的读音，kind 为 pronunciation/spoken_link/english_number；自动已支持的替换不要重复，不能改变事实数字。
- ZIP 安全路径：无绝对路径、盘符、`..`、反斜杠、空路径段、Windows 保留名、尾随空格/点、非法字符、软链接/设备文件、大小写重复或文件/目录冲突；1–500 个文件、≤1000 总成员、≤2 GiB 未压缩。读取全部成员并检查 CRC；绝非只看 ZIP 能打开。
- 保留所有原始非目标文件和相对路径（包括目录），新 `sources_and_audit.md`、QA 日志、联系表、计划、引用图片和原始完整署名等留包外。不要人工生成普通未配音包的 TTS manifest；不要加入数学 Style 4、V5 四卡、HOOK、临时图片或日志。

### 7A 已配音包的硬保护与本地预检

原稿同级 `tts/` 包含 `manifest.json`、`manifest-validation.json`、`rendered_segments.json` 和每段原 MP3/匹配 `.receipt.json`，例如 `001-seg-001.mp3` / `001-seg-001.receipt.json`，rendered 文件路径 `tts/001-seg-001.mp3`。不加、不删、不搬、不改、不重签、不重配。保存原音频、manifest、原稿、发音配置、回执与所有其他原始成员 SHA-256。

离线程序检查 manifest 的原稿 SHA、manifest-validation 的 ok/hash、模式/语言、源正文、连续一页一段、rendered 与 authored 结构及段 ID、相对文件路径、实际成员集合、receipt identity 格式与 MP3 SHA、ffprobe 正时长和两处声明误差≤0.02s。官方实际导入还涉及 Fish 文本正规化、数字读音、tag 锚点、历史模型与 manifest 兼容逻辑：**离线程序不能替代该完整导入器**。遇到旧版本兼容差异、非 Fish 预生成音频或目录不合规，保留音频并报告 `PRECOMPUTED_TTS_INVALID` 或待官方验证；不能凭音频能播放就宣称 EXE 会复用，也不能让 EXE 普通配音分支收费补配。

## 8. 最终验收：程序决定交付，不由 AI 自行宣布

### 8.1 人工/AI 只负责语义和审美

实看每页首/中/末帧、原始图/视频、封面原尺寸和两个缩略尺寸，确认叙事相关性、来源/时代/人物准确、图表真实、无严重视觉问题，逐集核查发布标题与正文/Hashtags/许可。把实际审计、镜头数据、素材 URL/作者/许可、各类时长比例、每页 T 与实际时长、封面视觉创意与版式/主题色、点题主副标文案、非方正展示体与渲染路径（路径 A/B）、真人参考及授权（若适用）、跨期防撞图检查、复用/返工状态，以及点题盲测、1920×1080 全尺寸质感/字形和 320×180 + 120×68 实际验收结果写入外置 `sources_and_audit.md`。只在完成后填 `visual_qa.slides_passed`、`cover_passed`、`metadata_passed`、`license_passed`。修复模式也不得凭空声称完成视觉/许可检查；若原有可靠审计可复用并记录依据，否则标记未验收。程序只能检查记录存在，不证明 AI 真的看过。

### 8.2 每个候选内包独立运行强制离线 gate

最终 candidates 基于原始完整 ZIP；不允许手动构造所谓 EXE_READY 总包。运行：

```bash
python scripts/qa_gate.py release --plan plan.json --state original-state.json --report final-qa.json --output delivery/Batch_EXE_UNVERIFIED.zip
```

程序读取真实最终候选 ZIP，逐集对比原始基线，执行 ZIP/主标题/正文/编号/metadata/媒体/封面/音频与 manifest 预检等。通过后创建单集 ZIP 或只包含所有内包的 master ZIP，重新打开并按 SHA-256 核对内包字节。任一集失败，即 exit 非 0、不生成本轮最终包。修复对应错误后使用新报告路径重跑；报告不可手改。所有预检、最终日志、计划、基线和外包非目标成员保护记录留外部。输出文件必须实际存在且哈希等于日志。

若用户已经提供可运行的**完整本地官方 checkout**和对应 full SHA，不需要访问 GitHub，执行：

```bash
python scripts/qa_gate.py release --plan plan.json --state original-state.json --report final-official-qa.json --output delivery/Batch_EXE_READY.zip --official-root /local/exe --official-sha FULL_40_CHARACTER_SHA
```

程序在本地官方目录对每个最终候选运行：

```bash
python studio/validate_zip.py VIDEO.zip --root . --visual-theme style3
python scripts/check_style3_delivery.py VIDEO.zip --require-precomputed-tts
```

第二条仅对原本 prevoiced 集执行。第一条退出 0、JSON `ok:true`、`scenes` 等于原稿 N、title 一致、precomputed_tts 与原始状态一致；预配音第二条退出 0、JSON `ok:true`、`precomputed_tts_imported:true`、slides=N。动态 MP4 不用旧静态照片 `--approved-photos` 配额检查，按实际外部镜头秒数审计。若官方脚本依赖缺失/无法运行/拒绝导入，报告原错误，不能用自己写的代码冒充官方成功。不能以运行完整 EXE/付费阶段代替免费验证。

### 8.3 状态、验收日志及交付规则

| 状态 | 允许条件 |
| --- | --- |
| PREFLIGHT_PASS | 全部目标通过原稿/源包预检 |
| STRUCTURE_PASS_EXE_UNVERIFIED | 实际离线 release 全部通过，视觉/许可实际审计，原始文件保护通过，官方程序没运行；仅供本地进一步校验 |
| EXE_READY | 同上且每集真实官方验证成功，预配音实际导入成功；只有此状态可宣称完整 EXE 验证通过 |
| BLOCKED / PARTIAL | 任一门禁失败、素材/视觉/授权缺失、无法执行程序、原始基线不全；只保留实际现有素材，列出失败项 |

每轮固定范围，35 集必须 35/35，不能交 34 集宣称全批完成。`final-qa.json` 必须真实由程序输出，含实际命令与 stdout/stderr/退出码、每集标题与 Slide 数、metadata 长度、媒体 ffprobe 结果、原始保护/音频计数、官方状态和 SHA、外包哈希。预检/最终报告独立交付。必须清楚区分 `ok:true` 的离线结构通过与 `official_passed` 官方通过计数；没有官方本地源码时 `official_passed=0` 正常，但严禁改名 EXE_READY。禁止口头保证、假造日志、伪造 PASS、仅看文件数、跳过失败、用截图当执行结果或声称后台会继续。

## 9. Drive 交付与断点恢复

原 V4.1 对 Drive 小文件上传约 10 MB base64 请求上限（约 7.2 MB 原始字节，视实际工具限制）继续生效：大 ZIP 不能直接传时，每集建立 `原篇号_标题_v4` 工作文件夹，上传 narration、metadata、thumbnail、各实际 `slideN.mp4`（尽量 <7 MB，8–10 个一批视工具容量）、外部 audit/QA。`tts/` 可传输为 ≤6.8 MB 字节保真分卷或拆分文件清单，记录每个原文件路径/分卷 SHA；本地恢复后必须重建原始完整 `tts/` 并比对 SHA，分卷绝不放入实际 EXE 内包。文件单体超过工具限制时使用工具支持的分片/用户本地传输，不转码原音频。验证实际上传成功、文件大小与可用时 SHA；仅非零大小不足以证明完整。Drive 工作文件夹不等于可导入 ZIP，必须恢复、逐包运行 release 后才可交付真正成品。

每集与总包名称保留真实篇号，不能用 batch index 替代。重启先读源包、上次真实文件、审计与状态；跳过已通过的媒体，续做缺失项；原始基线不在则不能虚构保护通过。定时任务本轮失败的篇另列原因；已完成片仅保留实际验收状态。用户要修一处格式时，只修必要字段，原视频/口播/音频全部字节保持。


## 附录 A：内嵌完整校验器（必须实际运行）

文件名：`scripts/qa_gate.py`。仅单文件导入时，将下方代码块的实际 Python 内容保存为该文件；不允许删减或改写以绕过失败检查。

```python
#!/usr/bin/env python3
"""Image Gemini V4.3 offline Style 3 QA. No GitHub, no API, no paid TTS.
This is an independent producer gate, not the official EXE validator.
Optional --official-root invokes the user's already available local official checkout.
"""
import argparse, hashlib, io, json, math, os, re, shutil, stat, subprocess, sys, tempfile, zipfile
from pathlib import Path, PurePosixPath
from fractions import Fraction

VERSION = 'Image Gemini V4.3'
CONTRACT = 'finance-codex-full-pipeline af6f78140eeecbf93b728120139ffd703e7e70a4'
# Patterns match the inspected upstream Style 3 loader/manifest validator.
SLIDE = re.compile(r'^\s*#{0,6}\s*(?:【|\[)?\s*(?:Slide|Scene)\s*(\d+)(?:\s*[｜|:：\-–—]\s*.*|\s*[】\]]\s*|\s*)$', re.I)
MEDIA = re.compile(r'^(?:slide|scene)[-_ ]*0*([1-9]\d*)(?:[-_ ][^.]*)?\.(png|jpg|jpeg|webp|mp4)$', re.I)
TAG = re.compile(r'\[(?=[^\[\]\r\n]*[^\W\d_])[^\[\]\r\n]+\]')
RULE = re.compile(r'\s*[-*_]{3,}\s*')
HOOK = re.compile(r'^\s*(?:#+\s*)?[【\[]?\s*HOOK\b', re.I)
PLACEHOLDER = re.compile(r'(?i)(?:\*{1,2})?(?:title|untitled|video title|slideshow title|episode\s*\d+|ep\s*\d+|标题|主标题|视频标题|未命名)(?:\*{1,2})?')
NARR = {'original_narration.txt','narration.txt'}
IMG = {'.png','.jpg','.jpeg','.webp'}
MEDIA_EXT = IMG | {'.mp4'}
AUDIO = {'.mp3','.wav','.m4a','.aac','.flac','.ogg','.opus','.wma','.aiff','.aif','.alac','.m4b','.webm'}
TTS_CORE = {'manifest.json','manifest-validation.json','rendered_segments.json'}


def require(ok, msg):
    if not ok: raise ValueError(msg)


def sha_stream(f):
    h = hashlib.sha256()
    for b in iter(lambda: f.read(1024*1024), b''): h.update(b)
    return h.hexdigest()


def sha_file(p):
    with open(p,'rb') as f: return sha_stream(f)


def base(n): return PurePosixPath(n).name.casefold()
def ext(n): return PurePosixPath(n).suffix.casefold()
def parent(n): return PurePosixPath(n).parent

def json_load(raw):
    def unique(pairs):
        out = {}
        for k,v in pairs:
            require(k not in out, f'duplicate JSON key: {k}')
            out[k] = v
        return out
    def invalid(v): raise ValueError(f'invalid JSON constant: {v}')
    return json.loads(raw.decode('utf-8-sig'), object_pairs_hook=unique, parse_constant=invalid)


def json_file(p): return json_load(Path(p).read_bytes())
def write_new(p, data):
    with open(p,'x',encoding='utf-8') as f: json.dump(data,f,ensure_ascii=False,indent=2)


def inventory(z):
    entries=z.infolist(); count=sum(not i.is_dir() for i in entries)
    require(1 <= count <= 500 and len(entries)<=1000,'ZIP file count outside 1–500 or >1000 total entries')
    require(sum(i.file_size for i in entries if not i.is_dir())<=2*1024**3,'ZIP exceeds 2 GiB uncompressed')
    out={}; seen=set(); kinds={}
    for i in entries:
        n=i.orig_filename; parts=n.rstrip('/').split('/')
        require(n==i.filename and not n.startswith('/') and '\\' not in n and n.casefold()!='.extracted-ok' and not re.search(r'[\x00-\x1f<>:"|?*]',n) and all(p not in ('','.','..') and p==p.rstrip(' .') and not re.fullmatch(r'(?i)(CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9])(?:\..*)?',p) for p in parts),f'unsafe Windows ZIP path: {n}')
        key=n.rstrip('/').casefold(); require(key not in seen,f'duplicate/case collision: {n}'); seen.add(key)
        mode=(i.external_attr>>16)&0o170000
        require(mode not in {stat.S_IFLNK,stat.S_IFCHR,stat.S_IFBLK,stat.S_IFIFO,stat.S_IFSOCK},f'unsafe special member: {n}')
        require(not i.flag_bits&1,f'encrypted member: {n}')
        kinds[key]=i.is_dir()
        with z.open(i) as f: digest=sha_stream(f) # checks CRC by reading full member
        out[n]={'size':i.file_size,'sha256':digest,'directory':i.is_dir()}
    for key in kinds:
        for p in PurePosixPath(key).parents:
            if str(p)!='.': require(kinds.get(str(p),True),f'file/directory path collision: {key}')
    return out


def files(inv): return [n for n,v in inv.items() if not v['directory']]
def one(names, nameset, label):
    hits=[n for n in names if base(n) in nameset]; require(len(hits)==1,f'{label}: expected exactly one, got {hits}'); return hits[0]


def narration(raw):
    lines=raw.decode('utf-8-sig').splitlines()
    i=next((i for i,l in enumerate(lines) if l.strip()),None)
    require(i is not None,'SLIDESHOW_NARRATION: empty')
    line=lines[i]; title=line.strip().lstrip('#').strip()
    require(title and len(title)<=100 and not SLIDE.match(line.replace('**','')) and not TAG.fullmatch(title),f'SLIDESHOW_TITLE: invalid first nonempty line {line!r} ({len(title)} chars)')
    require(not PLACEHOLDER.fullmatch(title),'ATLAS_TITLE: placeholder main title')
    require(not any(HOOK.match(l) for l in lines),'SLIDESHOW_HOOK: independent HOOK')
    heads=[(j,int(m.group(1))) for j,l in enumerate(lines) if (m:=SLIDE.match(l.replace('**','')))]
    require(heads and [n for _,n in heads]==list(range(1,len(heads)+1)),'SLIDESHOW_SCENES: missing/nonconsecutive/duplicate Slide numbers')
    require(not any(l.strip() and not RULE.fullmatch(l) for l in lines[i+1:heads[0][0]]),'SLIDESHOW_PRELUDE: orphan prelude')
    bodies=[]
    for j,(start,n) in enumerate(heads):
        end=heads[j+1][0] if j+1<len(heads) else len(lines)
        body='\n'.join(l for l in lines[start+1:end] if not RULE.fullmatch(l)).strip()
        require(body and TAG.sub('',body).strip(),f'SLIDESHOW_BODY: Slide {n} has no spoken body'); bodies.append(body)
    return title,bodies


def prevoiced(names, ep):
    return ep.get('prevoiced',False) or any(ext(n) in AUDIO or base(n) in TTS_CORE or base(n).endswith('.receipt.json') or 'tts' in [p.casefold() for p in parent(n).parts] for n in names)


def metadata(z,n):
    m=json_load(z.read(n)); require(isinstance(m,dict),'SLIDESHOW_METADATA: must be object'); d=m.get('long')
    require(isinstance(d,dict),'SLIDESHOW_METADATA: missing long object')
    title,desc=d.get('title'),d.get('description')
    require(isinstance(title,str) and title.strip() and 1<=len(title)<=100,'SLIDESHOW_METADATA: long.title must be 1–100 characters')
    require(isinstance(desc,str) and desc.strip() and 1<=len(desc)<=5000,f'SLIDESHOW_METADATA: long.description must be 1–5000 characters (actual {len(desc) if isinstance(desc,str) else "not a string"})')
    require('language' not in m or m['language'] in ('zh','en'),'SLIDESHOW_LANGUAGE: only zh/en')
    return m,{'title_chars':len(title),'description_chars':len(desc),'description_utf16_units':len(desc.encode('utf-16-le'))//2,'description_utf8_bytes':len(desc.encode('utf-8'))}


def local_target(n):
    return ext(n) in MEDIA_EXT and (MEDIA.fullmatch(PurePosixPath(n).name) or PurePosixPath(n).stem.casefold() in ('thumbnail','cover'))


def asset_role(n):
    m=MEDIA.fullmatch(PurePosixPath(n).name)
    return ('slide',int(m.group(1))) if m else ('cover',0) if local_target(n) else None


def preflight(ep, logs=None):
    p=Path(ep['source']).resolve(); require(p.is_file(),f'missing source {p}')
    with zipfile.ZipFile(p) as z:
        inv=inventory(z); names=files(inv); hits=[n for n in names if base(n) in NARR]
        require(len(hits)<=1,'SLIDESHOW_NARRATION: ambiguous source narration')
        n=hits[0] if hits else ep.get('source_narration')
        require(n in names,'no original narration; specify exact source_narration')
        title,bodies=narration(z.read(n))
        require(ep['expected_title']==title,f'main title differs from independently specified title: {title!r}')
        require(type(ep['expected_slides']) is int and len(bodies)==ep['expected_slides'],'Slide count differs from independent task inventory')
        require(type(ep.get('prevoiced',False)) is bool,'prevoiced must be boolean')
        changes=ep.get('changes',{}); require(isinstance(changes,dict),'changes must be an object')
        for old,new in changes.items():
            require(old in names and isinstance(new,str),'authorized change must refer to an existing file and nonempty destination')
            if base(old)=='metadata.json': require(new==old,'metadata may only be edited in place')
            else: require(local_target(old) and local_target(new) and asset_role(old)==asset_role(new) and parent(old)==parent(new),f'not a same-role authorized media change: {old} -> {new}')
        require(len(set(changes.values()))==len(changes),'duplicate change destinations')
        require(all(new==old or new not in inv for old,new in changes.items()),'change destination collides with existing member')
        voiced=prevoiced(names,ep)
        exact=ep.get('byte_exact_renames',True);require(type(exact) is bool,'byte_exact_renames must be boolean')
        if voiced and logs is not None:
            ms=[f for f in names if base(f)=='metadata.json']; language=json_load(z.read(ms[0])).get('language') if len(ms)==1 else None
            with tempfile.TemporaryDirectory(prefix='gemini-preflight-tts-') as td: tts_check(z,inv,n,bodies,language,Path(td),logs)
        return {'source':str(p),'source_sha256':sha_file(p),'members':inv,'narration':n,'title':title,'slides':len(bodies),'prevoiced':voiced,'changes':changes,'byte_exact_renames':exact}


def run(cmd, logs, cwd=None):
    cmd=[str(x) for x in cmd]
    try:
        p=subprocess.run(cmd,cwd=cwd,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=900)
        logs.append({'command':cmd,'exit_code':p.returncode,'stdout':p.stdout,'stderr':p.stderr})
        require(p.returncode==0,f'command failed ({p.returncode}): {cmd[0]}: {p.stderr[-500:]} {p.stdout[-500:]}');return p.stdout
    except (OSError,subprocess.TimeoutExpired) as e:
        logs.append({'command':cmd,'exit_code':None,'error':str(e)}); raise


def extract_one(z,n,folder):
    # Input already passed inventory safety checks. Use a short unique temp path.
    p=folder/('media'+ext(n))
    with z.open(n) as src,p.open('wb') as dst: shutil.copyfileobj(src,dst)
    return p


def probe(z,n,folder,logs):
    p=extract_one(z,n,folder)
    try:
        data=json.loads(run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',p],logs))
        return data
    finally: p.unlink(missing_ok=True)


def finite_positive(v):
    try: return math.isfinite(float(v)) and float(v)>0
    except (TypeError,ValueError):return False


def mp4(z,n,folder,logs,target=None):
    data=probe(z,n,folder,logs); s=data.get('streams',[]); videos=[v for v in s if v.get('codec_type')=='video']
    require(len(videos)==1,f'SLIDESHOW_VIDEO: {n}: not one video stream')
    v=videos[0]; durations=[float(t) for t in (v.get('duration'),data.get('format',{}).get('duration')) if finite_positive(t)]
    require(durations and max(durations)<=7200,f'SLIDESHOW_VIDEO: invalid duration {n}')
    duration=min(durations);require((v.get('width'),v.get('height'))==(1920,1080),f'{n}: resolution is not 1920x1080')
    require(not any(x.get('codec_type')=='audio' for x in s),f'{n}: has an audio track')
    require(v.get('codec_name')=='h264' and v.get('pix_fmt')=='yuv420p',f'{n}: must be H.264 yuv420p')
    require(Fraction(v.get('avg_frame_rate','0/1'))==30,f'{n}: must be 30fps')
    if target is not None: require(duration+0.05>=target,f'{n}: {duration:.3f}s shorter than planned {target:.3f}s')
    return {'duration':duration,'width':v['width'],'height':v['height'],'fps':30,'codec':'h264','audio':False,'target_duration':target}


def image(z,n):
    from PIL import Image
    raw=z.read(n)
    with Image.open(io.BytesIO(raw)) as im:
        require(im.format=={'.png':'PNG','.jpg':'JPEG','.jpeg':'JPEG','.webp':'WEBP'}[ext(n)],f'{n}: incorrect actual format')
        require(im.size==(1920,1080),f'{n}: expected 1920x1080, got {im.size}');im.verify()
    with Image.open(io.BytesIO(raw)) as im: im.load()
    return {'width':1920,'height':1080}


def tts_check(z,inv,narr,bodies,language,folder,logs):
    tdir=parent(narr)/'tts'; prefix=str(tdir)+'/'
    def name(x):return prefix+x
    def get(x):return json_load(z.read(name(x)))
    names=files(inv); require(all(name(x) in names for x in TTS_CORE),'PRECOMPUTED_TTS_INVALID: missing sibling tts core manifests')
    authored,receipt,rendered=get('manifest.json'),get('manifest-validation.json'),get('rendered_segments.json')
    require(receipt.get('ok') is True and receipt.get('manifest_sha256')==inv[name('manifest.json')]['sha256'],'PRECOMPUTED_TTS_INVALID: manifest receipt SHA mismatch')
    require(authored.get('source_sha256')==inv[narr]['sha256'],'PRECOMPUTED_TTS_INVALID: source narration SHA mismatch')
    require(authored.get('mode')=='slideshow' and authored.get('language') in ('zh','en') and not authored.get('closing_appended'),'PRECOMPUTED_TTS_INVALID: manifest mode/language/closing')
    require(language is None or authored['language']==language,'PRECOMPUTED_TTS_INVALID: bound language differs')
    require(authored.get('source_body_text')=='\n\n'.join(bodies),'PRECOMPUTED_TTS_INVALID: authored body differs from parsed source')
    aa,rr=authored.get('segments'),rendered.get('segments')
    require(isinstance(aa,list) and isinstance(rr,list) and len(aa)==len(rr)==len(bodies),'PRECOMPUTED_TTS_INVALID: segment count mismatch')
    require(rendered.get('model') in ('s3-pro-free','s2.1-pro-free'),'PRECOMPUTED_TTS_INVALID: unsupported model')
    require({k:v for k,v in rendered.items() if k not in ('model','segments')}=={k:v for k,v in authored.items() if k!='segments'},'PRECOMPUTED_TTS_INVALID: rendered manifest metadata mismatch')
    allowed=set(TTS_CORE); durations=[]; ids=set()
    for i,(a,r,body) in enumerate(zip(aa,rr,bodies),1):
        sid=a.get('id','');require(re.fullmatch(r'[A-Za-z0-9_-]{1,80}',sid) and sid not in ids,'PRECOMPUTED_TTS_INVALID: unsafe/duplicate ID'); ids.add(sid)
        require(a.get('display_text','').strip()==TAG.sub('',body).strip(),f'PRECOMPUTED_TTS_INVALID: display text mismatch Slide {i}')
        fn=f'{i:03d}-{sid}.mp3'; rn=fn[:-4]+'.receipt.json'; allowed.update([fn,rn])
        require(r.get('file')=='tts/'+fn and name(fn) in names and name(rn) in names,f'PRECOMPUTED_TTS_INVALID: missing/nonportable {fn}')
        require({k:v for k,v in r.items() if k not in ('file','raw_duration','tts_text')}=={k:v for k,v in a.items() if k!='tts_text'},f'PRECOMPUTED_TTS_INVALID: rendered segment mapping {sid}')
        cr=get(rn);require(re.fullmatch(r'[0-9a-f]{64}',str(cr.get('identity',''))) and cr.get('sha256')==inv[name(fn)]['sha256'],f'PRECOMPUTED_TTS_INVALID: receipt or MP3 hash {sid}')
        data=probe(z,name(fn),folder,logs); dur=data.get('format',{}).get('duration')
        require(finite_positive(dur) and any(x.get('codec_type')=='audio' for x in data.get('streams',[])),f'PRECOMPUTED_TTS_INVALID: invalid audio {sid}'); dur=float(dur)
        for v in (cr.get('duration'),r.get('raw_duration')):
            require(type(v) in (int,float) and math.isfinite(v) and abs(v-dur)<=0.02+1e-9,f'PRECOMPUTED_TTS_INVALID: declared duration {sid}')
        durations.append(dur)
    actual={x[len(prefix):] for x in names if x.startswith(prefix)};require(actual==allowed,'PRECOMPUTED_TTS_INVALID: extra or missing members in tts/')
    return durations


def final_check(ep,old,candidate,logs,official_root=None,official_sha=None):
    with zipfile.ZipFile(candidate) as z, tempfile.TemporaryDirectory(prefix='gemini-probe-') as td:
        folder=Path(td); inv=inventory(z); names=files(inv); changes=old['changes']; protected=old['members']
        for n,v in protected.items():
            if n in changes:
                new=changes[n]; require(new in inv,f'authorized output missing: {new}')
                if new!=n:require(n not in inv,f'old target alias still present: {n}')
                # pure cover rename and same-format aliases should not reencode unless explicitly replaced
                if new!=n and ext(new)==ext(n) and old['byte_exact_renames']: require(inv[new]==v,f'visual rename changed bytes: {n}')
            else:require(inv.get(n)==v,f'PROTECTED_MEMBER_CHANGED_OR_MISSING: {n}')
        n=one(names,NARR,'SLIDESHOW_NARRATION');require(inv[n]==protected[old['narration']] and parent(n)==parent(old['narration']),'frozen narration changed/relocated')
        title,bodies=narration(z.read(n));require(title==old['title'] and len(bodies)==old['slides'],'title/Slide mismatch')
        m=one(names,{'metadata.json'},'SLIDESHOW_METADATA');meta,mlen=metadata(z,m)
        if m in protected:
            with zipfile.ZipFile(old['source']) as original:
                orig=json_load(original.read(m))
            if old['prevoiced']:require(meta.get('language')==orig.get('language'),'prevoiced metadata language changed')
            if m in changes:
                require({k:v for k,v in orig.items() if k!='long'}=={k:v for k,v in meta.items() if k!='long'},'non-publishing metadata fields changed')
                require({k:v for k,v in orig.get('long',{}).items() if k not in ('title','description')}=={k:v for k,v in meta['long'].items() if k not in ('title','description')},'non-target long metadata fields changed')
        # Optional pronunciation JSON structural QA; official validator checks exact semantic integrity.
        pron=[p for p in names if base(p)=='fish_pronunciation.json'];require(len(pron)<=1,'duplicate fish_pronunciation.json')
        if pron:
            v=json_load(z.read(pron[0])); require(isinstance(v,dict) and set(v)=={'slides'} and isinstance(v['slides'],dict),'invalid fish_pronunciation.json')
            for k,items in v['slides'].items():
                require(re.fullmatch(r'[1-9]\d*',k) and int(k)<=len(bodies) and isinstance(items,list),'invalid pronunciation Slide')
                for x in items:require(isinstance(x,dict) and isinstance(x.get('original'),str) and isinstance(x.get('spoken'),str) and x.get('kind','pronunciation') in ('pronunciation','spoken_link','english_number'),'invalid pronunciation replacement')
        voiced=old['prevoiced'] or prevoiced(names,ep)
        require(voiced==old['prevoiced'],'newly introduced TTS is unauthorized')
        durations=tts_check(z,inv,n,bodies,meta.get('language'),folder,logs) if voiced else None
        slides={};covers=[]
        for f in names:
            if ext(f) not in MEDIA_EXT:continue
            match=MEDIA.fullmatch(PurePosixPath(f).name)
            if match:
                i=int(match.group(1));require(i not in slides,f'SLIDESHOW_MEDIA_DUPLICATE: Slide {i}');slides[i]=f
            elif PurePosixPath(f).stem.casefold()=='thumbnail' and ext(f) in {'.png','.jpg','.jpeg'}: covers.append(f)
            else:raise ValueError(f'SLIDESHOW_MEDIA_NAME: {f}')
        require(set(slides)==set(range(1,len(bodies)+1)),f'SLIDESHOW_MEDIA_COUNT: {sorted(slides)}')
        require(len(covers)==1,'SLIDESHOW_THUMBNAIL: require one independent thumbnail')
        cover=covers[0];require(inv[cover]['size']<=50_000_000,'thumbnail > 50 MB');image(z,cover)
        require(inv[cover]['sha256'] not in {inv[f]['sha256'] for f in slides.values()},'thumbnail duplicates Slide')
        mode=ep.get('mode','dynamic');require(mode in ('dynamic','repair','static'),'unknown mode')
        targets=ep.get('target_durations')
        if mode=='dynamic':
            require(isinstance(targets, list) and len(targets)==len(bodies) and all(finite_positive(x) for x in targets),'dynamic production requires exact per-Slide duration plan')
        results=[]
        for i,f in sorted(slides.items()):
            if mode=='dynamic':require(base(f)==f'slide{i}.mp4',f'noncanonical dynamic output: {f}')
            target=float(targets[i-1]) if targets is not None else None
            if durations and mode=='dynamic':require(target>=durations[i-1]+1.0-1e-6,f'Slide {i} duration plan shorter than audio + 1s')
            res=mp4(z,f,folder,logs,target) if ext(f)=='.mp4' else image(z,f)
            results.append({'slide':i,'file':f,**res})
        allowed=set(slides.values())|{n,m,cover}|set(changes.values())
        for f in set(inv)-set(protected):
            require(f in allowed or (inv[f]['directory'] and any(x.startswith(f) for x in allowed)),f'unexpected added member: {f}')
        # Newly built unvoiced packages should be root direct; legacy protected nesting remains allowed.
        if mode=='dynamic' and not voiced and parent(old['narration'])==PurePosixPath('.'):
            require(all(parent(f)==PurePosixPath('.') for f in allowed),'new ordinary package must use root layout')
        review=ep.get('visual_qa',{});require(review.get('slides_passed')==list(range(1,len(bodies)+1)) and review.get('cover_passed') is True and review.get('metadata_passed') is True and review.get('license_passed') is True,'VISUAL_QA_UNVERIFIED: missing actual visual/metadata/license review')
        result={'title':title,'slides':len(bodies),'metadata':mlen,'media':results,'prevoiced':voiced,'audio_members':sum(ext(x) in AUDIO for x in files(protected)),'protected_members':len(protected)-len(changes),'preservation':'PASS','zip_crc':'PASS','sha256':sha_file(candidate),'official':'NOT_EXECUTED'}
    if official_root:
        root=Path(official_root).resolve(); require((root/'studio/validate_zip.py').is_file(),'official validator unavailable in supplied offline checkout')
        if official_sha:
            require(re.fullmatch(r'[0-9a-f]{40}',official_sha),'invalid official SHA')
            require(run(['git','rev-parse','HEAD'],logs,root).strip()==official_sha,'offline official checkout SHA mismatch')
            require(not run(['git','status','--porcelain','--untracked-files=no'],logs,root).strip(),'offline official checkout has tracked modifications')
        else:raise ValueError('official checkout requires full commit SHA')
        a=json.loads(run([sys.executable,root/'studio/validate_zip.py',candidate,'--root','.','--visual-theme','style3'],logs,root))
        require(a.get('ok') is True and a.get('scenes')==result['slides'] and a.get('title')==title and a.get('precomputed_tts') is bool(voiced),'official validator result mismatch')
        if voiced:
            b=json.loads(run([sys.executable,root/'scripts/check_style3_delivery.py',candidate,'--require-precomputed-tts'],logs,root));require(b.get('ok') is True and b.get('precomputed_tts_imported') is True and b.get('slides')==result['slides'],'official TTS import failed')
        result['official']='PASS'; result['official_sha']=official_sha
    return result


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('mode',choices=['preflight','release']);p.add_argument('--plan',required=True);p.add_argument('--state',required=True);p.add_argument('--report',required=True);p.add_argument('--output');p.add_argument('--official-root');p.add_argument('--official-sha');a=p.parse_args()
    report={'version':VERSION,'contract_snapshot':CONTRACT,'mode':a.mode,'ok':False,'status':'BLOCKED','episodes':[]}; out=Path(a.output).resolve() if a.output else None; created=False; reserved=False
    try:
        plan=json_file(a.plan); eps=plan['episodes']; ids=[e['id'] for e in eps]; require(ids and len(ids)==len(set(ids)) and ids==plan['expected_ids'],'requested episode set mismatch');report['expected']=len(ids)
        paths=[Path(a.plan).resolve(),Path(a.state).resolve(),Path(a.report).resolve()]+([out] if out else [])
        inputs={Path(e[k]).resolve() for e in eps for k in ('source','candidate') if e.get(k)}
        require(len(paths)==len(set(paths)) and not set(paths)&inputs,'plan/state/report/output overlaps another path or input')
        require(not Path(a.report).exists(),'report must be new');require(a.mode=='preflight' or out is not None,'release requires output path');require(a.mode!='preflight' or out is None,'preflight must not output ZIP');require(not out or (out.suffix.lower()=='.zip' and not out.exists()),'output must be new ZIP')
        write_new(a.report,{'ok':False,'status':'IN_PROGRESS_OR_INTERRUPTED'});reserved=True
        state={'version':VERSION,'ids':ids,'episodes':{}} if a.mode=='preflight' else json_file(a.state)
        require(state['version']==VERSION and state['ids']==ids,'preflight scope/version mismatch')
        if a.mode=='preflight':require(not Path(a.state).exists(),'state already exists')
        else:require(set(state['episodes'])==set(ids),'not all episodes passed preflight')
        with tempfile.TemporaryDirectory(prefix='gemini-release-') as tmp:
            staged=[]
            for i,ep in enumerate(eps):
                row={'id':ep['id'],'ok':False,'commands':[]};report['episodes'].append(row)
                try:
                    old=preflight(ep,row['commands'] if a.mode=='preflight' else None)
                    if a.mode=='preflight':
                        state['episodes'][ep['id']]=old;row.update(title=old['title'],slides=old['slides'],prevoiced=old['prevoiced'])
                    else:
                        require(old==state['episodes'][ep['id']],'immutable source or authorization changed since preflight')
                        cand=Path(ep['candidate']).resolve();require(cand.suffix.lower()=='.zip','candidate is not ZIP');require(cand.name.casefold() not in [x.name.casefold() for x in staged],'duplicate candidate filenames')
                        stage=Path(tmp)/str(i)/cand.name;stage.parent.mkdir();shutil.copyfile(cand,stage)
                        row.update(final_check(ep,old,stage,row['commands'],a.official_root,a.official_sha));staged.append(stage)
                    row['ok']=True
                except Exception as e:row['error']=f'{type(e).__name__}: {e}'
            report['passed']=sum(r['ok'] for r in report['episodes']);require(report['passed']==len(ids),f'batch blocked: {report["passed"]}/{len(ids)}')
            if a.mode=='preflight':write_new(a.state,state);report['status']='PREFLIGHT_PASS'
            else:
                official=all(r.get('official')=='PASS' for r in report['episodes']);report['official_passed']=sum(r.get('official')=='PASS' for r in report['episodes'])
                report['status']='EXE_READY' if official else 'STRUCTURE_PASS_EXE_UNVERIFIED'
                if not official:require('EXE_UNVERIFIED' in out.stem.upper() and 'EXE_READY' not in out.stem.upper(),'offline-only output must contain EXE_UNVERIFIED, not EXE_READY')
                out.parent.mkdir(parents=True,exist_ok=True)
                with tempfile.NamedTemporaryFile(dir=out.parent,suffix='.zip',delete=False) as f:temp=Path(f.name)
                try:
                    if len(staged)==1:
                        shutil.copyfile(staged[0],temp);require(sha_file(temp)==report['episodes'][0]['sha256'],'final ZIP hash mismatch')
                    else:
                        with zipfile.ZipFile(temp,'w',compression=zipfile.ZIP_STORED) as z:
                            for x in staged:z.write(x,x.name)
                        with zipfile.ZipFile(temp) as z:
                            require(z.namelist()==[x.name for x in staged],'outer ZIP inventory mismatch')
                            for x,row in zip(staged,report['episodes']):
                                with z.open(x.name) as f:require(sha_stream(f)==row['sha256'],'outer ZIP inner hash mismatch')
                    report['output_sha256']=sha_file(temp);require(not out.exists(),'output appeared during processing');os.replace(temp,out);created=True;report['output']=str(out)
                finally:temp.unlink(missing_ok=True)
        report['ok']=True
    except Exception as e:report['error']=f'{type(e).__name__}: {e}';report['status']='BLOCKED'
    # Never overwrite unrelated reports; only replace the marker created in this run.
    try:
        if reserved and Path(a.report).is_file() and json_file(a.report)=={'ok':False,'status':'IN_PROGRESS_OR_INTERRUPTED'}:
            Path(a.report).write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
        elif not Path(a.report).exists():write_new(a.report,report)
        else:raise ValueError('report path already occupied')
    except Exception:
        if created:out.unlink(missing_ok=True)
        raise
    print(json.dumps({k:report.get(k) for k in ('ok','status','passed','expected','official_passed','error')},ensure_ascii=False));return 0 if report['ok'] else 2

if __name__=='__main__':sys.exit(main())
```

## 附录 B：离线动态组装辅助脚本

文件名：`scripts/assemble_slide.py`。若已有 V4.1 原版脚本，可沿用；否则使用下方兼容实现。

```python
#!/usr/bin/env python3
"""Offline V4.1-compatible silent multi-shot slide assembler."""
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

文件名：`scripts/render_finance_chart.py`。若已有 V4.1 原版脚本，可沿用；否则使用下方兼容实现。

```python
#!/usr/bin/env python3
"""Offline compatible financial chart renderer. Source data must be independently verified."""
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
