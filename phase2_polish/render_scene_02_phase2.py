#!/usr/bin/env python3
"""
YCA Christmas 2026 — Phase 2 Scene 2 Polish
Upgrades Scene 2 (326 frames, 24 fps, 13.583333 s) with:
- Shot-specific directional camera push/glide (replacing generic sinusoidal wander)
- Matched color/exposure across the 7 live-action shots
- Soft 5-frame internal cross-dissolves between live-action cuts
- Animated lower-third typography (gold rule wipe + Cinzel upward ease + exit fade)
- Subtle festive gold edge warmth (never obscuring faces)
- Un-darkened opening/closing frames ready for YCA Star-Path scene transitions
"""
from __future__ import annotations

import math
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/storage/emulated/0/YCA_CHRISTMAS_2026")
P2 = ROOT / "phase2_polish"
OUT_FRAMES = P2 / "frames_s2"
TMP_BASE = P2 / "tmp_s2_base"
OUT_FRAMES.mkdir(parents=True, exist_ok=True)
TMP_BASE.mkdir(parents=True, exist_ok=True)

W, H, FPS = 1920, 1080, 24
TOTAL_FRAMES = 326
FONT_DIR = ROOT / "assets" / "fonts"
MED_PATH = ROOT / "scenes" / "scene_01_intro" / "build" / "logo_medallion_1024.png"

GOLD = (226, 190, 114)
IVORY = (248, 241, 223)

MONT = ImageFont.truetype(str(FONT_DIR / "Montserrat-500.ttf"), 25)
SMALL = ImageFont.truetype(str(FONT_DIR / "Montserrat-500.ttf"), 19)
CINZEL = ImageFont.truetype(str(FONT_DIR / "Cinzel-600.ttf"), 54)
CINZEL_SM = ImageFont.truetype(str(FONT_DIR / "Cinzel-600.ttf"), 44)

# Shot-specific camera grammar & exposure grading (same 7 approved shots & frame counts = 326)
SHOTS = [
    {"frames": 45, "file": "20260328_102829.mp4", "seek": 810.0, "phrase": "AT YAZZ COMMUNICATION ACADEMY",
     "cam": "push_in", "eq": "eq=contrast=1.06:saturation=0.82:brightness=-0.020,colorbalance=rs=-0.015:gs=0.0:bs=0.035"},
    {"frames": 29, "file": "20260328_120314.mp4", "seek": 45.0, "phrase": "EVERY LESSON LEARNED",
     "cam": "pan_right", "eq": "eq=contrast=1.05:saturation=0.84:brightness=-0.015,colorbalance=rs=-0.01:gs=0.0:bs=0.03"},
    {"frames": 32, "file": "20260805_064738.mp4", "seek": 582.0, "phrase": "EVERY SKILL DISCOVERED",
     "cam": "pan_left", "eq": "eq=contrast=1.06:saturation=0.82:brightness=-0.020,colorbalance=rs=-0.015:gs=0.0:bs=0.035"},
    {"frames": 100, "file": "20260807_071202.mp4", "seek": 515.0, "phrase": "YOUNG MINDS INSPIRED",
     "cam": "slow_push", "eq": "eq=contrast=1.06:saturation=0.84:brightness=-0.018,colorbalance=rs=-0.01:gs=0.0:bs=0.035"},
    {"frames": 50, "file": "20260328_105720.mp4", "seek": 820.0, "phrase": "WONDERFUL PARENTS & GUARDIANS",
     "cam": "pan_right", "eq": "eq=contrast=1.05:saturation=0.82:brightness=-0.020,colorbalance=rs=-0.015:gs=0.0:bs=0.03"},
    {"frames": 32, "file": "20260328_121307.mp4", "seek": 34.4, "phrase": "OUR AMAZING STUDENTS",
     "cam": "portrait_push", "eq": "eq=contrast=1.05:saturation=0.84:brightness=-0.015"},
    {"frames": 38, "file": "20260328_121741.jpg", "seek": 0.0, "phrase": "THANK YOU FOR BEING PART OF OUR JOURNEY",
     "cam": "pull_settle", "eq": "eq=contrast=1.05:saturation=0.85:brightness=-0.018,colorbalance=rs=-0.01:bs=0.03"},
]
assert sum(s["frames"] for s in SHOTS) == TOTAL_FRAMES


def clamp(x: float) -> float:
    return max(0.0, min(1.0, x))


def ease_cubic(x: float) -> float:
    x = clamp(x)
    return 1.0 - (1.0 - x) ** 3


def smoothstep(x: float) -> float:
    x = clamp(x)
    return x * x * (3.0 - 2.0 * x)


def tracked(draw: ImageDraw.ImageDraw, xy: tuple[float, float], text: str, font: ImageFont.FreeTypeFont,
            fill: tuple[int, int, int, int], spacing: int = 5) -> None:
    x, y = xy
    for c in text:
        draw.text((x, y), c, font=font, fill=fill, anchor="lt")
        x += draw.textlength(c, font=font) + spacing


def extract_shot_frames() -> list[tuple[int, Path]]:
    """Extract smooth camera-moved base frames (no text) for all 7 shots via Ubuntu FFmpeg."""
    # Pre-check if all 326 base frames already exist
    expected_paths = []
    global_idx = 0
    for s_idx, s in enumerate(SHOTS):
        for f_idx in range(s["frames"]):
            expected_paths.append((s_idx, f_idx, s["frames"], TMP_BASE / f"base_{global_idx:04d}.jpg"))
            global_idx += 1

    if all(p.exists() for _, _, _, p in expected_paths):
        return [(s_idx, p) for s_idx, _, _, p in expected_paths]

    cmds = []
    for s_idx, s in enumerate(SHOTS):
        n = s["frames"]
        if (TMP_BASE / f"shot_{s_idx:02d}_{n:04d}.jpg").exists():
            continue
        dur = n / FPS
        src = ROOT / "assets" / "illustrations" / s["file"]
        out_pat = TMP_BASE / f"shot_{s_idx:02d}_%04d.jpg"
        cam = s["cam"]

        if s_idx == 5:
            # Intentional framed portrait insert with subtle push on portrait
            vf = (
                f"[0:v]fps=24,split=2[b][p];"
                f"[b]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=28:10,eq=brightness=-0.06:saturation=0.72[bg];"
                f"[p]scale=620:980:force_original_aspect_ratio=increase,crop=w=600:h=940:x='(in_w-out_w)/2':y='(in_h-out_h)/2*(1-t/{dur:.4f})',{s['eq']}[pfg];"
                f"[bg][pfg]overlay=1260:55:shortest=1,drawbox=x=1247:y=42:w=626:h=966:color=0xE2BE72@0.92:t=3[out]"
            )
            cmds.append(
                f"ffmpeg -hide_banner -loglevel error -nostdin -y -ss {s['seek']} -i '{src}' -t {dur:.6f} "
                f"-filter_complex \"{vf}\" -map '[out]' -frames:v {n} -q:v 2 '{out_pat}'"
            )
        elif src.suffix.lower() == ".jpg":
            # Pull back gently to settle on the full community group
            vf = (
                f"[0:v]scale=2040:1148,crop=1920:1080:x='60*(1-t/{dur:.4f})':y='34*(1-t/{dur:.4f})',"
                f"fps=24,{s['eq']}[out]"
            )
            cmds.append(
                f"ffmpeg -hide_banner -loglevel error -nostdin -y -loop 1 -framerate 24 -i '{src}' -t {dur:.6f} "
                f"-filter_complex \"{vf}\" -map '[out]' -frames:v {n} -q:v 2 '{out_pat}'"
            )
        else:
            if cam == "push_in":
                crop_expr = f"scale=2040:1148:force_original_aspect_ratio=increase,crop=1920:1080:x='(in_w-out_w)/2':y='(in_h-out_h)/2-14*(t/{dur:.4f})'"
            elif cam == "slow_push":
                crop_expr = f"scale=2050:1153:force_original_aspect_ratio=increase,crop=1920:1080:x='(in_w-out_w)/2+16*(t/{dur:.4f})':y='(in_h-out_h)/2-10*(t/{dur:.4f})'"
            elif cam == "pan_right":
                crop_expr = f"scale=2020:1136:force_original_aspect_ratio=increase,crop=1920:1080:x='(in_w-out_w)*0.35 + (in_w-out_w)*0.30*(t/{dur:.4f})':y='(in_h-out_h)/2'"
            else:  # pan_left
                crop_expr = f"scale=2020:1136:force_original_aspect_ratio=increase,crop=1920:1080:x='(in_w-out_w)*0.65 - (in_w-out_w)*0.30*(t/{dur:.4f})':y='(in_h-out_h)/2'"

            vf = f"[0:v]fps=24,{crop_expr},{s['eq']}[out]"
            cmds.append(
                f"ffmpeg -hide_banner -loglevel error -nostdin -y -ss {s['seek']} -i '{src}' -t {dur:.6f} "
                f"-filter_complex \"{vf}\" -map '[out]' -frames:v {n} -q:v 2 '{out_pat}'"
            )

    if cmds:
        subprocess.run(["proot-distro", "login", "ubuntu", "--", "bash", "-lc", " && ".join(["set -euo pipefail"] + cmds)], check=True)

    # Rename sequentially into base_0000..0325
    result = []
    idx = 0
    for s_idx, s in enumerate(SHOTS):
        for f_idx in range(s["frames"]):
            src_jpg = TMP_BASE / f"shot_{s_idx:02d}_{f_idx+1:04d}.jpg"
            dst_jpg = TMP_BASE / f"base_{idx:04d}.jpg"
            src_jpg.replace(dst_jpg)
            result.append((s_idx, dst_jpg))
            idx += 1
    return result


def main() -> None:
    shot_frames = extract_shot_frames()
    med = Image.open(MED_PATH).convert("RGBA").resize((112, 112), Image.Resampling.LANCZOS)

    # Pre-render lower-third dark wash once
    grad = Image.new("RGBA", (W, 300))
    gp = grad.load()
    for y in range(300):
        a = int(198 * ((y / 299.0) ** 1.55))
        for x in range(W):
            gp[x, y] = (3, 13, 29, a)

    # Pre-render static top-left brand lockup once
    brand = Image.new("RGBA", (W, 200), (0, 0, 0, 0))
    brand.alpha_composite(med, (64, 44))
    bd = ImageDraw.Draw(brand)
    bd.line((188, 60, 188, 151), fill=(220, 182, 104, 225), width=2)
    tracked(bd, (207, 73), "YAZZ COMMUNICATION ACADEMY", MONT, (248, 241, 223, 242), spacing=7)
    bd.line((207, 119, 723, 119), fill=(220, 182, 104, 170), width=2)
    bd.line((207, 119, 207, 139), fill=(220, 182, 104, 145), width=2)

    # Build shot local timing table and smooth internal 5-frame cross-dissolves
    shot_ranges: list[tuple[int, int]] = []
    pos = 0
    for s in SHOTS:
        shot_ranges.append((pos, pos + s["frames"]))
        pos += s["frames"]

    for idx in range(TOTAL_FRAMES):
        t_global = idx / FPS
        s_idx = next(j for j, (a, b) in enumerate(shot_ranges) if a <= idx < b)
        s_start, s_end = shot_ranges[s_idx]
        u = (idx - s_start) / FPS
        dur = (s_end - s_start) / FPS

        base = Image.open(shot_frames[idx][1]).convert("RGBA")

        # Gentle 5-frame internal cross-dissolve at cut into this shot (for shots 1..6)
        local_idx = idx - s_start
        if s_idx > 0 and local_idx < 5:
            # Blend progressively from outgoing shot's last frame
            prev_last = Image.open(shot_frames[s_start - 1][1]).convert("RGBA")
            alpha_in = smoothstep((local_idx + 1) / 6.0)
            base = Image.blend(prev_last, base, alpha_in)

        # Lower-third gradient wash + subtle lower-margin festive warm motes
        base.alpha_composite(grad, (0, 780))
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)

        for m in range(18):
            mx = (m * 213 + int(22 * math.sin(t_global * 0.4 + m))) % W
            my = 810 + (m * 47 + int(t_global * (8 + m % 4))) % 250
            mr = 1.5 + (m % 2)
            ma = int(26 + 18 * math.sin(t_global * 1.4 + m) ** 2)
            d.ellipse((mx - mr, my - mr, mx + mr, my + mr), fill=(246, 210, 133, ma))

        # Animated typography per shot: gold rule wipe + Cinzel upward reveal + smooth exit
        enter_r = ease_cubic(u / 0.30)
        enter_t = ease_cubic(max(0.0, u - 0.06) / 0.32)
        exit_t = smoothstep((dur - u) / 0.22)
        vis = min(enter_t, exit_t)

        # Animated gold rule wipe (center-out / left-to-right)
        rule_x2 = int(150 + 1620 * enter_r)
        rule_alpha = int(185 * min(enter_r, exit_t))
        d.line((150, 843, rule_x2, 843), fill=(226, 190, 114, rule_alpha), width=2)
        if rule_alpha > 15:
            d.ellipse((rule_x2 - 3, 840, rule_x2 + 3, 846), fill=(255, 232, 178, rule_alpha))

        # Eyebrow
        eb_alpha = int(245 * min(ease_cubic(u / 0.28), exit_t))
        tracked(d, (160, 864), "CHRISTMAS 2026     •     CONNECTING HEARTS", SMALL, (226, 190, 114, eb_alpha), spacing=2)

        # Phrase with subtle vertical settle (14 px -> 0)
        phrase = SHOTS[s_idx]["phrase"]
        font = CINZEL if d.textlength(phrase, font=CINZEL) <= 1600 else CINZEL_SM
        ty = 920 + int((1.0 - enter_t) * 14)
        txt_alpha = int(255 * vis)
        stroke_alpha = int(230 * vis)
        d.text(
            (158, ty),
            phrase,
            font=font,
            fill=(255, 247, 224, txt_alpha),
            anchor="lt",
            stroke_width=2,
            stroke_fill=(4, 13, 28, stroke_alpha),
        )

        base.alpha_composite(ov)
        base.alpha_composite(brand, (0, 0))
        base.convert("RGB").save(OUT_FRAMES / f"frame_{idx:04d}.jpg", quality=94)

    print(f"Rendered Scene 2 Phase 2 polish: {TOTAL_FRAMES} frames -> {OUT_FRAMES}")


if __name__ == "__main__":
    main()
