#!/usr/bin/env python3
"""
Render 1920x1080 broadcast-grade financial-news charts from verified data JSON specs.

Enforces mandatory source, as-of date, and unit metadata, dark editorial styling,
automatic CJK font support, and a clean bottom 15% safe zone for EXE subtitles.

Spec JSON example:
{
  "chart_type": "line",  // "line" | "bar" | "grouped_bar" | "dual_line"
  "title": "英伟达季度营收变化",
  "subtitle": "FY2024 Q1 - FY2025 Q4",
  "unit": "十亿美元 (USD Billions)",
  "source": "NVIDIA 10-K / 10-Q Filings",
  "as_of_date": "2025-02-26",
  "labels": ["Q1'24", "Q2'24", "Q3'24", "Q4'24", "Q1'25", "Q2'25"],
  "series": [
    {"name": "总营收", "values": [7.19, 13.51, 18.12, 22.10, 26.04, 30.04], "color": "#38BDF8"}
  ],
  "highlight_last": true
}
"""

import argparse
import json
import os
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
import numpy as np


PALETTE = ["#38BDF8", "#F59E0B", "#34D399", "#F87171", "#A78BFA"]
BG_COLOR = "#0B1220"
PANEL_COLOR = "#111A2E"
GRID_COLOR = "#22304A"
TEXT_PRIMARY = "#F8FAFC"
TEXT_MUTED = "#94A3B8"


def load_cjk_font():
    candidates = [
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc",
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
        "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc",
        "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc",
        "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc",
    ]
    for path in candidates:
        if os.path.exists(path):
            font_manager.fontManager.addfont(path)
            prop = font_manager.FontProperties(fname=path)
            plt.rcParams["font.sans-serif"] = [prop.get_name(), "DejaVu Sans"]
            plt.rcParams["axes.unicode_minus"] = False
            return prop.get_name()
    plt.rcParams["axes.unicode_minus"] = False
    return "DejaVu Sans"


def validate_spec(spec: dict) -> None:
    for req in ("chart_type", "title", "unit", "source", "as_of_date", "labels", "series"):
        val = spec.get(req)
        if not val:
            raise ValueError(f"Missing required verifiable chart field: '{req}'")
    n = len(spec["labels"])
    for s in spec["series"]:
        if len(s.get("values", [])) != n:
            raise ValueError(f"Series '{s.get('name')}' length does not match labels length ({n}).")


def render_chart(spec: dict, out_path: Path) -> None:
    validate_spec(spec)
    load_cjk_font()

    chart_type = spec["chart_type"].lower()
    labels = spec["labels"]
    series = spec["series"]
    x = np.arange(len(labels))

    fig = plt.figure(figsize=(19.2, 10.8), dpi=100, facecolor=BG_COLOR)
    # Leave generous bottom margin (>= 18%) so EXE bottom-15% subtitles never overlap axes or source
    ax = fig.add_axes([0.075, 0.22, 0.86, 0.58], facecolor=PANEL_COLOR)

    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    for spine in ("left", "bottom"):
        ax.spines[spine].set_color(GRID_COLOR)
        ax.spines[spine].set_linewidth(1.2)

    ax.grid(axis="y", color=GRID_COLOR, linestyle="--", linewidth=0.9, alpha=0.85)
    ax.set_axisbelow(True)
    ax.tick_params(colors=TEXT_MUTED, labelsize=15, length=0, pad=10)

    if chart_type == "line":
        for idx, s in enumerate(series):
            c = s.get("color") or PALETTE[idx % len(PALETTE)]
            vals = s["values"]
            ax.plot(x, vals, color=c, linewidth=3.8, marker="o", markersize=8, label=s.get("name", ""))
            ax.fill_between(x, vals, min(vals) * 0.95 if min(vals) > 0 else 0, color=c, alpha=0.10)
            if spec.get("highlight_last", True) and vals:
                ax.annotate(
                    f"{vals[-1]:g}",
                    xy=(x[-1], vals[-1]),
                    xytext=(0, 14),
                    textcoords="offset points",
                    ha="center",
                    color=c,
                    fontsize=17,
                    fontweight="bold",
                )
    elif chart_type == "bar":
        s = series[0]
        c = s.get("color") or PALETTE[0]
        vals = s["values"]
        bars = ax.bar(x, vals, width=0.56, color=c, edgecolor="none", label=s.get("name", ""))
        for b, v in zip(bars, vals):
            ax.text(
                b.get_x() + b.get_width() / 2.0,
                b.get_height(),
                f"{v:g}",
                ha="center",
                va="bottom",
                color=TEXT_PRIMARY,
                fontsize=15,
                fontweight="bold",
                bbox=dict(boxstyle="pad=0.15", facecolor="none", edgecolor="none"),
            )
    elif chart_type == "grouped_bar":
        k = len(series)
        width = min(0.76 / max(1, k), 0.32)
        offsets = (np.arange(k) - (k - 1) / 2.0) * width
        for idx, s in enumerate(series):
            c = s.get("color") or PALETTE[idx % len(PALETTE)]
            vals = s["values"]
            bars = ax.bar(x + offsets[idx], vals, width=width * 0.92, color=c, label=s.get("name", ""))
            for b, v in zip(bars, vals):
                ax.text(
                    b.get_x() + b.get_width() / 2.0,
                    b.get_height(),
                    f"{v:g}",
                    ha="center",
                    va="bottom",
                    color=TEXT_PRIMARY,
                    fontsize=13,
                    fontweight="bold",
                )
    elif chart_type == "dual_line" and len(series) >= 2:
        ax2 = ax.twinx()
        ax2.spines["top"].set_visible(False)
        ax2.spines["left"].set_visible(False)
        ax2.spines["bottom"].set_visible(False)
        ax2.spines["right"].set_color(GRID_COLOR)
        ax2.tick_params(colors=TEXT_MUTED, labelsize=15, length=0, pad=10)
        c1 = series[0].get("color") or PALETTE[0]
        c2 = series[1].get("color") or PALETTE[1]
        l1 = ax.plot(x, series[0]["values"], color=c1, linewidth=3.6, marker="o", markersize=7, label=series[0].get("name", ""))
        l2 = ax2.plot(x, series[1]["values"], color=c2, linewidth=3.6, marker="s", markersize=7, linestyle="--", label=series[1].get("name", ""))
        ax.set_ylabel(series[0].get("unit", spec["unit"]), color=c1, fontsize=15, labelpad=10)
        ax2.set_ylabel(series[1].get("unit", ""), color=c2, fontsize=15, labelpad=10)
        lines = l1 + l2
        ax.legend(lines, [l.get_label() for l in lines], loc="upper left", frameon=False, fontsize=15, labelcolor=TEXT_PRIMARY)
    else:
        raise ValueError(f"Unsupported chart_type: {chart_type}")

    ax.set_xticks(x)
    step = max(1, len(labels) // 10)
    shown_labels = [lbl if (i % step == 0 or i == len(labels) - 1) else "" for i, lbl in enumerate(labels)]
    ax.set_xticklabels(shown_labels, color=TEXT_PRIMARY, fontsize=14)

    if chart_type != "dual_line":
        ax.set_ylabel(spec["unit"], color=TEXT_MUTED, fontsize=15, labelpad=12)
        if len(series) > 1 or (series and series[0].get("name")):
            ax.legend(loc="upper left", frameon=False, fontsize=15, labelcolor=TEXT_PRIMARY)

    # Header (title + subtitle + unit pill)
    fig.text(0.075, 0.915, spec["title"], color=TEXT_PRIMARY, fontsize=34, fontweight="bold", va="top")
    sub_parts = [p for p in [spec.get("subtitle", ""), f"单位：{spec['unit']}"] if p]
    fig.text(0.075, 0.855, "  |  ".join(sub_parts), color=TEXT_MUTED, fontsize=18, va="top")

    # Source & date citation placed cleanly ABOVE the bottom 15% subtitle zone (y=0.165)
    citation = f"数据来源：{spec['source']}    |    截至日期：{spec['as_of_date']}"
    fig.text(0.075, 0.162, citation, color=TEXT_MUTED, fontsize=14, va="top")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=100, facecolor=BG_COLOR)
    plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser(description="Render 1920x1080 financial-news chart from JSON spec.")
    parser.add_argument("--spec", required=True, help="Path to chart spec JSON.")
    parser.add_argument("--output", required=True, help="Output PNG path.")
    args = parser.parse_args()

    with open(args.spec, "r", encoding="utf-8") as f:
        spec = json.load(f)
    out_path = Path(args.output).resolve()
    render_chart(spec, out_path)
    print(json.dumps({"ok": True, "output": str(out_path), "title": spec["title"], "source": spec["source"], "as_of_date": spec["as_of_date"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
