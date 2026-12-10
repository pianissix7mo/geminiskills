---
name: image-gemini
description: V4.0｜完整口播稿、预配音 ZIP 或既有静态包到 EXE Style 3 动态视觉包的批量制作（纪录片与财经新闻双模式）：多镜头 1080p 无声 slideN.mp4（4-6 秒快节奏剪辑，财经题材自动启用 Python 实绘可核验数据图表并允许停留 8-12 秒）、严格商用与二次修改授权核验、已有静态包与合格封面自动复用、全屏独立短标题封面、简介禁提 AI、已配音字节级保护与 SHA-256 校验、Google Drive 防超限分批上传及 EXE Style 3 兼容打包。
---
# Image Gemini V4.0 — 全流程动态纪录片与财经视频视觉制作

Full-pipeline production skill for fast-paced, documentary and financial-news EXE Style 3 packages in Chat mode and Task mode. Instead of one static image per Slide, each Slide is assembled into a silent, full-bleed 1080p `slideN.mp4` made of 4-6 second sub-shots (or 8-12 second holds for key financial data charts) combining compliant real video B-roll, real HD archival/news photos with Ken Burns motion, Python-rendered verifiable financial charts (for finance/economics topics), and targeted AI reconstructions.

## When to Use

- The user provides one or more narration scripts, pre-voiced ZIPs, existing static-image Style 3 ZIPs to upgrade, or Google Drive folders to produce EXE Style 3 packages.
- The user wants documentary-style or financial-news dynamic `slideN.mp4` visual packages with full-bleed thumbnail, YouTube metadata, and audit report.
- Only narrow scope (for example, thumbnail-only or single-slide test) when the user explicitly requests it.

## Core Constraints

- **Protect existing TTS and narration**: Keep `original_narration.txt` byte-exact (including title, Slide order, Fish bracket tags, BOM, and line endings). If audio, manifests, or `.receipt.json` files exist, permanently mark the item as pre-voiced, keep `tts/` untouched in original relative paths, and verify SHA-256 hashes before and after packaging. Never re-voice, transcode, or alter bound text.
- **Reuse existing qualified assets on upgrades**: When upgrading existing static-image ZIP packages, automatically reuse all relevant, high-quality, commercially licensed images and qualified thumbnails. Preserve narration and TTS byte-exactly. Only acquire additional assets when necessary to improve visual quality, pacing, or factual accuracy. Avoid unnecessary regeneration and quota consumption.
- **Silent video only**: Every generated `slideN.mp4` must have no audio track (`-an`), matching Style 3 EXE expectations. Do not attempt to keep or splice external interview audio.
- **Strictly longer than voiceover**: Style 3 freezes the last frame if `slideN.mp4` is shorter than narration and cleanly trims if longer. Always make each `slideN.mp4` duration `>= T + 1.5s` (minimum `T + 1.0s`), where `T` is the exact Slide audio duration (or estimated narration duration).
- **Strict commercial-use license verification**: Every external video, photograph, and thumbnail asset must have a verified license permitting commercial use and modification. Public accessibility does not constitute permission. Reject unknown licenses, editorial-only assets, `CC BY-NC`, and `CC BY-ND`. Prefer Public Domain, `CC0`, `CC BY`, and commercial-safe stock (`Pexels`/`Pixabay`) over `CC BY-SA` when keeping Standard YouTube License. Fulfill all attribution and applicable ShareAlike requirements, and include required external-asset credits in the YouTube `description` or video. If licensing cannot be verified, replace the asset with compliant stock footage or AI reconstruction. Never fabricate license information. Never scrape copyrighted documentaries (such as Netflix, Vice, or paid streaming) or blur out burned-in subtitles with grey bars.
- **No AI mentions in YouTube metadata**: Never mention AI, AI-generated visuals, or AI reconstruction in `metadata.json` (`long.title` or `long.description`); keep AI provenance strictly in `sources_and_audit.md`.
- **Bottom 15% clean**: Keep full-bleed 16:9 visuals extending to all four edges with no artificial black bars or caption boxes, because EXE overlays subtitles at the bottom. All Python-rendered charts must keep axes, legends, and source lines above the bottom 15% safe zone.

## Finance & Economics Mode (Auto-Detected)

Automatically activate Finance Mode whenever the script centers on stocks, earnings, corporate revenue, valuation, investing, business finance, or macroeconomic indicators:

- **Real Python-rendered data charts only**: Plot real stock prices, earnings, valuation multiples, revenue growth, and macroeconomic series programmatically with `scripts/render_finance_chart.py` (Python/matplotlib, 1920x1080). Never use AI image generation to draw charts, graphs, or financial tables.
- **100% verifiable data**: Every plotted figure must come from verifiable primary/market sources (company IR / SEC / exchange filings, official central banks / statistics bureaus, FRED, Google Finance / verified market data). Every chart must display explicit **Source, As-of Date, and Unit** on-chart and in `sources_and_audit.md`. Never invent, estimate, or fabricate numbers.
- **Target visual mix (Finance Mode)**: Aim for approximately **35% real video B-roll, 30% Python financial charts, 20% real HD photos, 15% AI scene reconstructions** (keeping real + programmatic non-AI coverage around 85%).
- **Pacing for charts**: Keep normal shots at **4.0 to 6.0 seconds**, and allow important data charts to hold **8.0 to 12.0 seconds** using `motion: "gentle_zoom"` in `scripts/assemble_slide.py` so labels and numbers stay crisp and easy to read.
- **Professional financial-news aesthetic**: Keep visuals grounded in authentic financial journalism (stock exchanges, company HQs, products/factories, macro/shipping/energy scenes, real executives/landmarks). Avoid irrelevant generic stock footage and never fabricate fake news websites, fake Bloomberg/terminal screenshots, or fake headline cards.
- **Finance thumbnail**: Keep full-bleed real financial-news photography style (edge-to-edge, no black panels) with a bold, high-contrast short title.

## Workflow

### Step 1: Inventory, Lock Script, and Calculate Slide Durations

1. Inspect the input (single script, folder, ZIP, or Drive directory). Work in a separate copy so the original input stays untouched.
2. Parse continuous Slide numbers (`Slide 1`, `Slide 2`, ...) and full text. Detect whether the episode is **General Documentary Mode** or **Finance & Economics Mode**. When upgrading an existing static-image ZIP package, inventory and automatically retain all relevant, high-quality, commercially licensed slide images and qualified thumbnails before acquiring any new shots.
3. Determine target duration `T` for every Slide:

   - **Pre-voiced**: Read exact per-Slide duration from `tts/manifest.json` or run `ffprobe` on the corresponding `tts/` MP3 segments.
   - **Unvoiced**: First strip Fish Audio bracket tags (such as `[serious, engaging storytelling]`) and whitespace so only spoken narration text is counted. Then estimate `T` using calibrated speaking rates (Chinese: `spoken_chars_with_punct / 4.8` seconds — or `spoken_cjk_alnum / 4.5` seconds, calibrated from ~5.26–5.47 chars/s real TTS output to prevent both freeze-frames and excessive end-clipping; English: `word_count / 2.4` seconds), minimum 5.0 seconds per Slide.
4. Set each Slide's required video duration to `T_target = T + 1.5` seconds (or `T + 2.0` seconds for unvoiced slides with heavy pauses).

### Step 2: Break Each Slide into Sub-Shots

1. Read the entire script first to establish topic tone (investigative, historical, crime/case archive, geopolitics, science, urban documentary, or financial news).
2. Split every Slide into sequential sub-shots summing to at least `T_target`:

   - Standard shots: **4.0 to 6.0 seconds** (`K = max(1, round(T_target / 5.0))`).
   - Key financial data chart shots (Finance Mode): **8.0 to 12.0 seconds** so viewers can digest the numbers.
3. Vary framing across adjacent shots (for example: establishing wide shot -> environmental B-roll -> verifiable data chart or archive close-up -> detail or transition shot). Never repeat the same clip or photo twice in the same episode, and avoid three consecutive visually identical compositions.

### Step 3: Gather Visual Assets & Render Financial Charts

Target at least 60% real non-AI visual coverage in General Documentary Mode, or the **35% real video / 30% Python charts / 20% real HD photos / 15% AI** mix in Finance Mode. Track every asset's URL, creator, license, data source, and type in `sources_and_audit.md`.

**Download & Rate-Limit Hygiene**:
- When fetching from Wikimedia Commons, request `iiurlwidth=2048` thumbnails for huge multi-megapixel photos to stay fast while keeping full HD quality.
- Throttle downloads politely (`<= 2` concurrent workers or `0.8-1.5s` spacing between requests) to avoid HTTP `429 Too Many Requests` lockouts.
- Strip query parameters (`url.split('?')[0]`) before passing media URLs to `ffmpeg`, and trim remote video clips cleanly to ~7.5-8.0s segments instead of downloading full multi-hundred-MB source videos.

1. **Tier A - Real Compliant Video B-roll (Priority for motion and pacing)**:

   - Search by concrete visual subjects from the Slide text using English and local-language keywords.
   - Primary sources: Pexels Video, Pixabay Video, Wikimedia Commons video, Internet Archive (public-domain newsreels and archival documentaries), NASA/NOAA/government public-domain footage.
   - Verify commercial-use & modification license (reject unknown, editorial-only, `CC BY-NC`, `CC BY-ND`), downloadable MP4/MOV/WebM, landscape orientation (or clean 16:9 crop), usable resolution (1080p preferred, 720p minimum for genuine historical footage), no watermarks, and no burned-in subtitles. If a compliant archive clip has tiny edge text, crop cleanly via `crop_bottom_pct` (max 10%) instead of adding a blur bar.

2. **Tier B1 - Verifiable Python Financial Charts (Finance Mode, ~30% target)**:

   - Retrieve real, verified figures from official filings, market data tools, or statistical sources before plotting.
   - Render 1920x1080 dark financial-news charts using `scripts/render_finance_chart.py`:

```bash
python scripts/render_finance_chart.py --spec work/charts/chart_s03.json --output work/assets/charts/chart_s03.png
```

   - Verify every chart includes exact **title, unit, as-of date, and source**, has zero overlapping text, and leaves the bottom 15% clear for EXE subtitles. Animate with `motion: "gentle_zoom"` for 8-12s.

3. **Tier B2 - Real HD Photos Animated with Ken Burns (Priority for exact people, places, and evidence)**:

   - Reuse qualified existing slide images from upgraded packages first, then fetch verified real HD photos (`>= 1920x1080` usable 16:9 crop) with verified commercial-use & modification licenses from Wikimedia Commons, museums, official archives, or verified public sources only for remaining gaps.
   - Animate each photo into a 4-6 second smooth zoom or pan clip (`zoom_in`, `zoom_out`, `pan_left`, `pan_right`), alternating motion direction between adjacent shots.

4. **Tier C - AI Reconstruction Fallback and Optional Hook Boost**:

   - Generate realistic 16:9 AI stills (via available Gemini image generation) only for unfilmable scenes, historical reconstructions, conceptual financial scenes, or gaps after real search / unverifiable licensing, then animate them with subtle Ken Burns motion. Never use AI for data charts or fake news screenshots.
   - If a photorealistic AI reconstruction could be mistaken for actual documentary evidence, add a subtle corner label ("场景重建" for Chinese scripts, "Reconstruction" for English scripts) in the top-right corner (well clear of the bottom 15% subtitle zone) and note it in `sources_and_audit.md` (never in YouTube `description`).
   - **Optional Veo Hook**: If Veo video generation is available and within daily quota and outputs can be saved locally, spend at most 1-2 generations strictly on Slide 1 (opening hook) or the single highest-impact climax shot. Never rely on Veo to fill the whole episode.

### Step 4: Assemble `slideN.mp4` via FFmpeg

1. Use the bundled helper script `scripts/assemble_slide.py` to normalize and assemble each Slide's sub-shots into a single `1920x1080`, `30fps`, `yuv420p`, H.264, silent (`-an`) `slideN.mp4`.
   - The script uses 1.33x supersampling (`2560x1440`), `-preset veryfast`, stream-copy concat (`+faststart`), and Drive-safe bitrate capping (`-crf 24 -maxrate 1350k -bufsize 2700k` by default, keeping each 30-37s slide around 3.5-6.5 MB and ~15-20s to render on 2-core sandboxes). Pass `--high-bitrate` only if uncompressed archival bitrate is explicitly requested for local-only delivery.
   - Supported image motions: `zoom_in`, `zoom_out`, `pan_left`, `pan_right`, and `gentle_zoom` (1.03x ultra-subtle zoom recommended for 8-12s financial charts).
2. Build a JSON plan per Slide matching the schema in `scripts/assemble_slide.py`, then run:

```bash
python scripts/assemble_slide.py --plan work/slide1_plan.json --output work/out/slide1.mp4 --qa-dir work/qa
```

3. Verify the script exits 0 and confirms `actual_duration >= target_duration` and `has_audio == false`.
4. Stitch all generated QA keyframes (`slideN_first.jpg`, `slideN_mid.jpg`, `slideN_last.jpg`) into 1-2 compact contact sheets and visually inspect them for black frames, broken aspect ratios, watermarks, visual mismatch, burned-in archive subtitles, overlapping chart labels, or garbled AI text. Re-shoot and re-assemble only failed shots.
5. **Fallback if shell/FFmpeg is unavailable**: Do not fabricate empty or placeholder MP4 files. Save all verified sub-shot clips, HD photos, charts, JSON plans, and scripts in the output folder, and clearly report that FFmpeg assembly must be run locally.

### Step 5: Independent Full-Bleed Thumbnail (`thumbnail.jpg` or `thumbnail.png`)

1. If upgrading an existing package that already includes a qualified full-bleed 16:9 thumbnail with legible short title and clean framing, reuse it directly instead of regenerating. Otherwise, generate one dedicated 16:9 (`1920x1080` target) thumbnail; never rename Slide 1.
2. Enforce full-bleed composition across all four edges with a bold, high-contrast short title (4-12 Chinese characters or 2-6 English words) overlaid directly on the image. In Finance Mode, use authentic full-bleed financial-news photography style rather than cartoon graphics or fake news screenshots.
3. No black side panels, split-screen text blocks, or artificial blank margins. Keep faces/key subjects unobstructed and keep the bottom-right YouTube timestamp corner clear.
4. Inspect the thumbnail at both full size and small mobile preview scale (`320x180`) for typos, legibility, and subject clarity.

### Step 6: Metadata, Style 3 Packaging, Google Drive Upload, and Audit Report

1. Write UTF-8 `metadata.json`:

```json
{
  "long": {
    "title": "YouTube 发布标题（1-100 字符）",
    "description": "自然完整的简介正文\n\n#标签1 #标签2\n\nCredits:\n- Asset Title by Creator (CC BY 4.0)"
  },
  "language": "zh"
}
```

   - Append a concise credits block at the bottom of `long.description` listing only required attribution for external `CC BY` / `CC BY-SA` assets used in the episode.
   - **Never include any mention of AI, AI-generated imagery, or AI reconstructions** anywhere in `long.title` or `long.description`.

2. Package into `原篇号_标题.zip` with exact Style 3 structure:

   - Root contains: `original_narration.txt`, `metadata.json`, `slide1.mp4` ... `slideM.mp4`, `thumbnail.jpg` (or `.png`), and optional `fish_pronunciation.json` if present.
   - If pre-voiced, keep the exact frozen `tts/` directory and original filenames intact; re-verify every frozen file's SHA-256 against the original input.
   - No extra temp folders, logs, or planning files inside the ZIP. Windows-safe member names only; total uncompressed size `<= 2 GiB`.

3. Save `sources_and_audit.md` outside the ZIP (or alongside it in Drive) documenting:

   - Per-Slide target duration vs actual `slideN.mp4` duration.
   - Sub-shot breakdown (source URL, creator, verified license, or chart data source/date/unit; real video vs chart vs real photo vs AI, noting reused existing assets). Flag any `CC BY-SA` asset explicitly.
   - Visual mix percentages (real video / financial charts / real photos / AI).
   - Pre-voiced TTS SHA-256 verification status (if applicable).
   - Official EXE validator status: run `studio/validate_zip.py` if the repo is accessible; otherwise explicitly mark official repo validation as "Not executed in cloud environment - ready for local EXE check". Never fabricate validation passes.

4. **Google Drive Upload Strategy (10 MB Base64 Single-File Limit)**:
   - `drive:create_file` enforces a 10 MB request payload cap (~7.2 MB raw binary per file), so uploading a single 100-300 MB ZIP directly will fail or time out.
   - When delivering to Google Drive, create an episode folder (`原篇号_标题_v4`), upload `original_narration.txt`, `metadata.json`, `thumbnail.jpg`, each `< 7 MB` `slideN.mp4` (in parallel batches of 8-10), and split `tts/` into byte-exact `<= 6.8 MB` parts (`tts_part1.zip`, `tts_part2.zip`, ...), plus `sources_and_audit.md`. Verify every uploaded file exists with non-zero size before closing.

## Gotchas

- **Never fake durations with static freeze**: If a Slide needs 18 seconds, do not put one 5-second clip and hope EXE handles it. EXE will freeze the last frame for 13 seconds, ruining documentary pacing. Always assemble enough sub-shots to exceed `T + 1.0s`.
- **Never plot unverified or AI-drawn numbers**: In Finance Mode, if an exact series cannot be verified from a real source, omit the chart or plot only the verified subset rather than guessing missing quarters or letting AI draw fake axes.
- **Keep stock footage grounded**: Avoid glossy corporate/commercial clips that clash with investigative or financial-news scripts. When stock video looks off-era or generic, prefer authentic archival/news photos or verified Python data charts.
- **Batch size in Task mode**: When running in Task mode with Drive inputs, process 1 episode first for an experimental run (or 3-5 episodes max per batch in production) so quality and visual inspection do not degrade over long runs.
- **Note on local `check_style3_delivery.py`**: Because legacy Style 3 photo-quota checks count static image files rather than assembled MP4s, expect legacy static-photo validators to flag `slideN.mp4` until updated. Rely on `studio/validate_zip.py` for EXE import compatibility and `sources_and_audit.md` for asset ratio auditing.
