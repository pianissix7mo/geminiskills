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
