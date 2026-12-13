#!/usr/bin/env python3
"""Render and verify the YCA Christmas 2026 Scene 01 review candidate.

Examples
--------
Render the complete 12-second master:
    python3 scenes/scene_01_intro/render_scene_v2.py

Render one still for art direction:
    python3 scenes/scene_01_intro/render_scene_v2.py --preview 6.4

Rebuild the SVG cache and render again:
    python3 scenes/scene_01_intro/render_scene_v2.py --force-assets
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from PIL import Image, ImageDraw, ImageFont

from engine import config as C
from engine.scene import Scene01
from engine.utils import ensure_dirs, load_font


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Render YCA Christmas 2026 Scene 01 v2")
    parser.add_argument("--force-assets", action="store_true", help="Re-rasterise the SVG sources")
    parser.add_argument("--preview", type=float, nargs="*", help="Render only the given time(s) in seconds")
    parser.add_argument("--start", type=int, default=0, help="First frame index (inclusive)")
    parser.add_argument("--end", type=int, default=None, help="Last frame index (exclusive)")
    parser.add_argument("--no-encode", action="store_true", help="Render frames but do not encode")
    parser.add_argument("--no-verify", action="store_true", help="Skip ffprobe verification")
    return parser.parse_args()


def fmt_seconds(seconds: float) -> str:
    minutes, rest = divmod(max(0.0, seconds), 60)
    return f"{int(minutes)}m {rest:04.1f}s"


def render_previews(scene: Scene01, times: list[float]) -> list[Path]:
    outputs: list[Path] = []
    for seconds in times:
        seconds = max(0.0, min(C.DURATION - 0.001, seconds))
        frame_index = int(round(seconds * C.FPS))
        image = scene.render(seconds, frame_index)
        path = C.EXPORTS_PREVIEWS / f"scene_01_v2_{seconds:05.2f}s.png"
        image.save(path)
        outputs.append(path)
        print(f"preview {seconds:5.2f}s -> {path}")
    return outputs


def render_frames(scene: Scene01, start: int, end: int) -> tuple[float, list[Path]]:
    ensure_dirs(C.FRAMES)
    started = time.perf_counter()
    paths: list[Path] = []
    count = end - start
    for index in range(start, end):
        t = min(index / C.FPS, C.DURATION - 1.0 / C.FPS)
        frame = scene.render(t, index)
        path = C.FRAMES / f"frame_{index:04d}.jpg"
        frame.save(path, quality=96, subsampling=0, optimize=False)
        paths.append(path)
        done = index - start + 1
        if done == 1 or done % 15 == 0 or done == count:
            elapsed = time.perf_counter() - started
            rate = done / elapsed if elapsed > 0 else 0.0
            eta = (count - done) / rate if rate > 0 else 0.0
            print(f"frames {done:3d}/{count}  {t:5.2f}s  {rate:4.2f} fps  eta {fmt_seconds(eta)}")
    elapsed = time.perf_counter() - started
    return elapsed, paths


def encode(frames_dir: Path, output: Path, log_path: Path) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        "ffmpeg", "-y", "-hide_banner",
        "-framerate", str(C.FPS),
        "-i", str(frames_dir / "frame_%04d.jpg"),
        "-vf", "scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p",
        "-c:v", "libx264",
        "-preset", "medium",
        "-crf", "16",
        "-profile:v", "high",
        "-level", "4.1",
        "-g", "60",
        "-bf", "2",
        "-pix_fmt", "yuv420p",
        "-colorspace", "bt709",
        "-color_primaries", "bt709",
        "-color_trc", "bt709",
        "-color_range", "tv",
        "-movflags", "+faststart",
        "-an",
        "-metadata", "title=YCA Christmas 2026 - Scene 01: A Season of Joy",
        "-metadata", "artist=Yazz Communication Academy",
        "-metadata", "comment=Scene 01 review candidate v2 - picture master, audio pending",
        str(output),
    ]
    print("encoding:", " ".join(cmd))
    result = subprocess.run(cmd, capture_output=True, text=True)
    log_path.write_text(
        "COMMAND\n" + " ".join(cmd) + "\n\nSTDOUT\n" + result.stdout + "\n\nSTDERR\n" + result.stderr,
        encoding="utf-8",
    )
    if result.returncode != 0:
        raise RuntimeError(f"ffmpeg failed with code {result.returncode}. See {log_path}")


def probe_and_verify(video: Path) -> dict:
    probe_cmd = [
        "ffprobe", "-v", "error", "-print_format", "json",
        "-show_format", "-show_streams", str(video),
    ]
    probe = json.loads(subprocess.check_output(probe_cmd, text=True))
    stream = next(item for item in probe["streams"] if item.get("codec_type") == "video")
    fmt = probe["format"]
    checks = {
        "width_1920": int(stream["width"]) == 1920,
        "height_1080": int(stream["height"]) == 1080,
        "fps_30": stream["avg_frame_rate"] == "30/1",
        "h264": stream["codec_name"] == "h264",
        "yuv420p": stream["pix_fmt"] == "yuv420p",
        "limited_range": stream.get("color_range") == "tv",
        "bt709": stream.get("color_space") == "bt709",
        "bt709_primaries": stream.get("color_primaries") == "bt709",
        "bt709_transfer": stream.get("color_transfer") == "bt709",
        "duration_12s": abs(float(fmt["duration"]) - C.DURATION) <= 0.15,
        "frames_360": int(stream.get("nb_frames", -1)) == C.TOTAL_FRAMES,
        "file_gt_1mb": int(fmt.get("size", 0)) > 1_000_000,
    }
    failed = [name for name, ok in checks.items() if not ok]
    if failed:
        raise RuntimeError("ffprobe verification failed: " + ", ".join(failed))

    decode = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(video), "-f", "null", "-"],
        capture_output=True, text=True,
    )
    if decode.returncode != 0 or decode.stderr.strip():
        raise RuntimeError("decode check failed:\n" + decode.stderr.strip())

    report = {
        "video": str(video),
        "format": fmt,
        "stream": stream,
        "checks": checks,
        "decode_errors": decode.stderr.strip(),
    }
    C.FFPROBE_JSON.write_text(json.dumps(report, indent=2), encoding="utf-8")
    return report


def build_contact_sheet() -> Path:
    times = [0.6, 1.5, 2.8, 3.8, 4.7, 5.8, 6.8, 8.4, 10.2, 11.3]
    frames = []
    for seconds in times:
        index = min(C.TOTAL_FRAMES - 1, max(0, int(round(seconds * C.FPS))))
        path = C.FRAMES / f"frame_{index:04d}.jpg"
        if path.exists():
            frames.append((seconds, Image.open(path).convert("RGB")))
    if not frames:
        raise RuntimeError("No rendered frames were found for the contact sheet.")

    cols = 5
    thumb_w, thumb_h = 360, 203
    margin, gutter, label_h = 24, 12, 24
    rows = (len(frames) + cols - 1) // cols
    sheet_w = margin * 2 + cols * thumb_w + (cols - 1) * gutter
    sheet_h = margin * 2 + rows * (thumb_h + label_h) + (rows - 1) * gutter
    sheet = Image.new("RGB", (sheet_w, sheet_h), (3, 13, 30))
    draw = ImageDraw.Draw(sheet)
    label_font = load_font(C.FONT_BRAND, 13)
    for i, (seconds, image) in enumerate(frames):
        row, col = divmod(i, cols)
        x = margin + col * (thumb_w + gutter)
        y = margin + row * (thumb_h + label_h + gutter)
        sheet.paste(image.resize((thumb_w, thumb_h), Image.LANCZOS), (x, y))
        draw.text((x, y + thumb_h + 5), f"{seconds:4.1f}s", font=label_font, fill=(219, 181, 106))
    C.CONTACT_SHEET.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(C.CONTACT_SHEET, quality=92)
    return C.CONTACT_SHEET


def main() -> int:
    args = parse_args()
    ensure_dirs(C.BUILD, C.FRAMES, C.EXPORTS_MP4, C.EXPORTS_PREVIEWS, C.LOGS)

    print("YCA Christmas 2026 - Scene 01 v2")
    print(f"master: {C.W}x{C.H} @ {C.FPS} fps, {C.DURATION}s, {C.TOTAL_FRAMES} frames")
    scene = Scene01(force_assets=args.force_assets)
    print("visual sources loaded")

    if args.preview:
        render_previews(scene, args.preview)
        return 0

    start = max(0, min(C.TOTAL_FRAMES - 1, args.start))
    end = C.TOTAL_FRAMES if args.end is None else max(start + 1, min(C.TOTAL_FRAMES, args.end))
    elapsed, _ = render_frames(scene, start, end)
    print(f"frame render complete in {fmt_seconds(elapsed)}")

    if args.no_encode:
        return 0
    if start != 0 or end != C.TOTAL_FRAMES:
        print("partial frame range: skipping encode")
        return 0

    encode(C.FRAMES, C.OUTPUT_MP4, C.RENDER_LOG)
    print(f"encoded: {C.OUTPUT_MP4}")

    if not args.no_verify:
        report = probe_and_verify(C.OUTPUT_MP4)
        stream = report["stream"]
        fmt = report["format"]
        print("verification: PASS")
        print(f"  {stream['codec_name']} {stream['width']}x{stream['height']} "
              f"{stream['avg_frame_rate']} fps {stream['pix_fmt']} "
              f"{stream.get('color_range')}/{stream.get('color_space')}")
        print(f"  {stream.get('nb_frames')} frames, {float(fmt['duration']):.3f}s, "
              f"{int(fmt['size']) / 1_000_000:.2f} MB")

    sheet = build_contact_sheet()
    print(f"contact sheet: {sheet}")
    print("Scene 01 v2 ready for review; Scene 02 has not been started.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
