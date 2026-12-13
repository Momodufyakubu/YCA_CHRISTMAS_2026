#!/usr/bin/env python3
"""Render isolated Scene 01 v3 at the approved 24 fps narration duration."""
from __future__ import annotations

import contextlib
import math
import sys
import time
from dataclasses import replace
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
from engine import config as C
from engine.scene import Scene01
from engine.utils import ensure_dirs, load_font, paste_centered, screen_sprite, smoothstep, ease_out_cubic

DURATION = 9.952653
FPS = 24
TOTAL_FRAMES = round(DURATION * FPS)  # 239 CFR frames; original narration remains exact.
FRAMES = HERE / "frames_v3"
OUT = ROOT / "exports/mp4/scene_01_intro_v3.mp4"
CONTACT = ROOT / "exports/previews/scene_01_v3_contact_sheet.jpg"
LOG = ROOT / "logs/scene_01_v3_render.log"

for path in (FRAMES, OUT, CONTACT, LOG):
    if path.exists():
        raise SystemExit(f"Refusing to overwrite existing v3 output: {path}")

# Apply v3 timing only in this process. The existing v2 config and files stay unchanged.
C.FPS = FPS
C.DURATION = DURATION
C.TOTAL_FRAMES = TOTAL_FRAMES
C.FRAMES = FRAMES
C.OUTPUT_MP4 = OUT
C.CONTACT_SHEET = CONTACT
C.RENDER_LOG = LOG
C.FFPROBE_JSON = ROOT / "logs/scene_01_v3_ffprobe.json"
C.BEATS = replace(
    C.BEATS,
    type_out_start=8.50,
    type_out_end=9.20,
    fade_out_start=9.05,
    fade_out_end=DURATION,
)

class Scene01V3(Scene01):
    """Keep the v2 star artwork; replace flicker accents with a slow scale breath."""
    def _draw_star(self, frame: Image.Image, t: float) -> None:
        reveal = smoothstep(0.20, 1.55, t)
        if reveal <= 0:
            return
        # About 5.4% peak-to-peak size change over a slow 5.6 second cycle.
        breath = 1.0 + 0.027 * math.cos(math.tau * (t - 2.8) / 5.6)
        reveal_scale = 0.86 + 0.14 * ease_out_cubic(reveal)
        size = int(round(C.STAR_SIZE * reveal_scale * breath))
        centre = (C.STAR_CENTER[0], C.STAR_CENTER[1] + 2.0 * math.sin(t * 0.45))
        # Keep glow and flare intensity steady; only their scale follows the star.
        screen_sprite(frame, self.sprites["star_glow"], centre, int(size * 2.05), 0.48 * reveal)
        screen_sprite(frame, self.sprites["flare"], centre, int(size * 2.55), 0.22 * reveal)
        paste_centered(frame, self.star, centre, size, 0.98 * reveal)


def render_all() -> None:
    ensure_dirs(C.BUILD, FRAMES, C.EXPORTS_MP4, C.EXPORTS_PREVIEWS, C.LOGS)
    started = time.perf_counter()
    scene = Scene01V3()
    with LOG.open("x", encoding="utf-8") as log, contextlib.redirect_stdout(log):
        print("YCA Christmas 2026 — Scene 01 v3 frame render")
        print(f"master={C.W}x{C.H} fps={FPS} measured_audio_s={DURATION:.6f} frames={TOTAL_FRAMES}")
        for index in range(TOTAL_FRAMES):
            t = min(index / FPS, DURATION - 1.0 / FPS)
            frame = scene.render(t, index)
            frame.save(FRAMES / f"frame_{index:04d}.jpg", quality=95, subsampling=0, optimize=False)
            if index == 0 or (index + 1) % 24 == 0 or index + 1 == TOTAL_FRAMES:
                print(f"frame {index + 1}/{TOTAL_FRAMES} at {t:.6f}s")
        print(f"render_seconds={time.perf_counter() - started:.3f}")

    # Contact sheet samples the opening, title reveal, breathing star and gentle coda.
    sample_times = [0.45, 1.40, 2.60, 3.60, 4.65, 5.75, 6.80, 7.80, 8.75, 9.55]
    thumbs = []
    for sec in sample_times:
        frame_index = min(TOTAL_FRAMES - 1, round(sec * FPS))
        img = Image.open(FRAMES / f"frame_{frame_index:04d}.jpg").convert("RGB")
        thumbs.append((sec, img))
    cols, tw, th, margin, gutter, label_h = 5, 384, 216, 24, 14, 28
    rows = math.ceil(len(thumbs) / cols)
    sheet = Image.new("RGB", (margin * 2 + cols * tw + (cols - 1) * gutter,
                               margin * 2 + rows * (th + label_h) + (rows - 1) * gutter), (3, 13, 30))
    draw = ImageDraw.Draw(sheet)
    font = load_font(C.FONT_BRAND, 14)
    for i, (sec, img) in enumerate(thumbs):
        row, col = divmod(i, cols)
        x, y = margin + col * (tw + gutter), margin + row * (th + label_h + gutter)
        sheet.paste(img.resize((tw, th), Image.Resampling.LANCZOS), (x, y))
        draw.text((x, y + th + 5), f"{sec:4.2f}s", font=font, fill=(226, 190, 114))
    sheet.save(CONTACT, quality=94)
    print(f"frames={FRAMES}")
    print(f"contact_sheet={CONTACT}")

if __name__ == "__main__":
    render_all()
