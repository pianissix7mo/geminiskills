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
