#!/usr/bin/env python3
"""
Assemble a multi-shot silent 1080p 30fps slideN.mp4 for EXE Style 3 from a JSON plan.

Optimized for 2-core sandboxes and Google Drive single-file upload limits (<7 MB per 35s slide
by default via 1.33x supersampling, stream-copy concat, and constrained bitrate).
Supports 'gentle_zoom' motion (1.03x subtle zoom) for 8-12s financial data charts.

Plan JSON schema example:
{
  "slide_id": "slide1",
  "target_duration": 16.5,
  "shots": [
    {
      "type": "video",
      "path": "clips/exchange_floor.mp4",
      "start": 2.0,
      "duration": 5.5,
      "crop_bottom_pct": 0.0
    },
    {
      "type": "image",
      "path": "charts/revenue_growth.png",
      "duration": 10.0,
      "motion": "gentle_zoom"
    }
  ]
}
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


FPS = 30
WIDTH = 1920
HEIGHT = 1080
SUPERSAMPLE_W = 2560
SUPERSAMPLE_H = 1440


def run_cmd(cmd: list[str]) -> subprocess.CompletedProcess:
    proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"Command failed ({proc.returncode}): {' '.join(cmd)}\n{proc.stderr}")
    return proc


def probe_media(path: str) -> dict:
    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-show_entries",
        "format=duration:stream=codec_type,width,height",
        "-of",
        "json",
        path,
    ]
    proc = run_cmd(cmd)
    data = json.loads(proc.stdout)
    duration = float(data.get("format", {}).get("duration", 0.0))
    streams = data.get("streams", [])
    has_audio = any(s.get("codec_type") == "audio" for s in streams)
    video_streams = [s for s in streams if s.get("codec_type") == "video"]
    width = video_streams[0].get("width", 0) if video_streams else 0
    height = video_streams[0].get("height", 0) if video_streams else 0
    return {
        "duration": duration,
        "has_audio": has_audio,
        "width": width,
        "height": height,
    }


def encoder_flags(high_bitrate: bool) -> list[str]:
    if high_bitrate:
        return [
            "-c:v", "libx264",
            "-preset", "fast",
            "-crf", "20",
            "-r", str(FPS),
            "-video_track_timescale", "30000",
            "-pix_fmt", "yuv420p",
        ]
    return [
        "-c:v", "libx264",
        "-preset", "veryfast",
        "-crf", "24",
        "-maxrate", "1350k",
        "-bufsize", "2700k",
        "-r", str(FPS),
        "-video_track_timescale", "30000",
        "-pix_fmt", "yuv420p",
    ]


def render_video_shot(shot: dict, out_path: Path, high_bitrate: bool = False) -> float:
    src = str(Path(shot["path"]).resolve())
    if not os.path.isfile(src):
        raise FileNotFoundError(f"Video shot not found: {src}")

    info = probe_media(src)
    avail_total = info["duration"]
    start = max(0.0, float(shot.get("start", 0.0)))
    req_dur = max(1.0, float(shot["duration"]))

    if start >= avail_total:
        start = 0.0

    avail_from_start = max(0.5, avail_total - start)
    use_dur = min(req_dur, avail_from_start)

    crop_bottom_pct = float(shot.get("crop_bottom_pct", 0.0))
    crop_bottom_pct = max(0.0, min(0.12, crop_bottom_pct))

    if crop_bottom_pct > 0.0:
        scale_factor = 1.0 / (1.0 - crop_bottom_pct)
        sw = int(round(WIDTH * scale_factor))
        sh = int(round(HEIGHT * scale_factor))
        vf = (
            f"scale={sw}:{sh}:force_original_aspect_ratio=increase,"
            f"crop={WIDTH}:{HEIGHT}:(iw-{WIDTH})/2:0,"
            f"fps={FPS},setsar=1,format=yuv420p"
        )
    else:
        vf = (
            f"scale={WIDTH}:{HEIGHT}:force_original_aspect_ratio=increase,"
            f"crop={WIDTH}:{HEIGHT},"
            f"fps={FPS},setsar=1,format=yuv420p"
        )

    cmd = [
        "ffmpeg",
        "-y",
        "-ss",
        f"{start:.3f}",
        "-i",
        src,
        "-t",
        f"{use_dur:.3f}",
        "-vf",
        vf,
        "-an",
        *encoder_flags(high_bitrate),
        str(out_path),
    ]
    run_cmd(cmd)
    return use_dur


def render_image_shot(shot: dict, out_path: Path, high_bitrate: bool = False) -> float:
    src = str(Path(shot["path"]).resolve())
    if not os.path.isfile(src):
        raise FileNotFoundError(f"Image shot not found: {src}")

    req_dur = max(1.0, float(shot["duration"]))
    frames = max(FPS, int(round(req_dur * FPS)))
    motion = shot.get("motion", "zoom_in")

    prep = (
        f"scale={SUPERSAMPLE_W}:{SUPERSAMPLE_H}:force_original_aspect_ratio=increase,"
        f"crop={SUPERSAMPLE_W}:{SUPERSAMPLE_H}"
    )

    if motion == "gentle_zoom":
        # Ultra-subtle 1.03x zoom ideal for 8-12s financial data charts so axes/text stay crisp
        zp = (
            f"zoompan=z='1+0.03*on/{frames}':"
            f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
            f"d={frames}:s={WIDTH}x{HEIGHT}:fps={FPS}"
        )
    elif motion == "zoom_out":
        zp = (
            f"zoompan=z='1.08-0.08*on/{frames}':"
            f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
            f"d={frames}:s={WIDTH}x{HEIGHT}:fps={FPS}"
        )
    elif motion == "pan_right":
        zp = (
            f"zoompan=z='1.08':"
            f"x='(iw-iw/zoom)*on/{frames}':y='ih/2-(ih/zoom/2)':"
            f"d={frames}:s={WIDTH}x{HEIGHT}:fps={FPS}"
        )
    elif motion == "pan_left":
        zp = (
            f"zoompan=z='1.08':"
            f"x='(iw-iw/zoom)*(1-on/{frames})':y='ih/2-(ih/zoom/2)':"
            f"d={frames}:s={WIDTH}x{HEIGHT}:fps={FPS}"
        )
    else:
        zp = (
            f"zoompan=z='1+0.08*on/{frames}':"
            f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
            f"d={frames}:s={WIDTH}x{HEIGHT}:fps={FPS}"
        )

    vf = f"{prep},{zp},setsar=1,format=yuv420p"

    cmd = [
        "ffmpeg",
        "-y",
        "-i",
        src,
        "-vf",
        vf,
        "-an",
        *encoder_flags(high_bitrate),
        str(out_path),
    ]
    run_cmd(cmd)
    return frames / float(FPS)


def concat_segments(segment_paths: list[Path], out_path: Path, tmp_root: Path) -> None:
    if len(segment_paths) == 1:
        shutil.copy2(segment_paths[0], out_path)
        return

    list_file = tmp_root / "concat.txt"
    with open(list_file, "w", encoding="utf-8") as f:
        for seg in segment_paths:
            f.write(f"file '{seg}'\n")

    cmd = [
        "ffmpeg",
        "-y",
        "-f",
        "concat",
        "-safe",
        "0",
        "-i",
        str(list_file),
        "-c",
        "copy",
        "-an",
        "-movflags",
        "+faststart",
        str(out_path),
    ]
    run_cmd(cmd)


def extract_qa_frames(video_path: Path, qa_dir: Path, slide_id: str, duration: float) -> list[str]:
    qa_dir.mkdir(parents=True, exist_ok=True)
    timestamps = {
        "first": min(0.2, max(0.0, duration * 0.05)),
        "mid": max(0.0, duration * 0.5),
        "last": max(0.0, duration - 0.3),
    }
    outputs = []
    for label, ts in timestamps.items():
        img_out = qa_dir / f"{slide_id}_{label}.jpg"
        cmd = [
            "ffmpeg",
            "-y",
            "-ss",
            f"{ts:.3f}",
            "-i",
            str(video_path),
            "-vframes",
            "1",
            "-q:v",
            "3",
            str(img_out),
        ]
        run_cmd(cmd)
        outputs.append(str(img_out))
    return outputs


def main() -> int:
    parser = argparse.ArgumentParser(description="Assemble multi-shot silent slideN.mp4 for EXE Style 3.")
    parser.add_argument("--plan", required=True, help="Path to slide JSON plan.")
    parser.add_argument("--output", required=True, help="Destination slideN.mp4 path.")
    parser.add_argument("--qa-dir", default="", help="Optional directory to dump first/mid/last QA frames.")
    parser.add_argument(
        "--high-bitrate",
        action="store_true",
        help="Use higher CRF 20 bitrate instead of Drive-safe (<7 MB/slide) constrained bitrate.",
    )
    args = parser.parse_args()

    with open(args.plan, "r", encoding="utf-8") as f:
        plan = json.load(f)

    slide_id = plan.get("slide_id", Path(args.output).stem)
    target_duration = float(plan["target_duration"])
    shots = plan.get("shots", [])
    if not shots:
        print(json.dumps({"ok": False, "error": "Plan contains no shots."}), file=sys.stderr)
        return 1

    out_path = Path(args.output).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix=f"{slide_id}_") as tmp_dir:
        tmp_root = Path(tmp_dir)
        segments: list[Path] = []
        for idx, shot in enumerate(shots):
            seg_path = tmp_root / f"seg_{idx:03d}.mp4"
            shot_type = shot.get("type", "").lower()
            if shot_type == "video":
                render_video_shot(shot, seg_path, high_bitrate=args.high_bitrate)
            elif shot_type == "image":
                render_image_shot(shot, seg_path, high_bitrate=args.high_bitrate)
            else:
                raise ValueError(f"Unsupported shot type at index {idx}: {shot_type}")
            segments.append(seg_path)

        concat_segments(segments, out_path, tmp_root)

    final_info = probe_media(str(out_path))
    qa_frames = []
    if args.qa_dir:
        qa_frames = extract_qa_frames(out_path, Path(args.qa_dir).resolve(), slide_id, final_info["duration"])

    ok = (
        final_info["duration"] + 0.05 >= target_duration
        and not final_info["has_audio"]
        and final_info["width"] == WIDTH
        and final_info["height"] == HEIGHT
    )

    report = {
        "ok": ok,
        "slide_id": slide_id,
        "output": str(out_path),
        "target_duration": round(target_duration, 3),
        "actual_duration": round(final_info["duration"], 3),
        "width": final_info["width"],
        "height": final_info["height"],
        "has_audio": final_info["has_audio"],
        "shot_count": len(shots),
        "size_bytes": out_path.stat().st_size,
        "qa_frames": qa_frames,
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if ok else 2


if __name__ == "__main__":
    sys.exit(main())
