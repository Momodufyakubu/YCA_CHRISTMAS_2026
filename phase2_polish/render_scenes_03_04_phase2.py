#!/usr/bin/env python3
"""
YCA Christmas 2026 — Phase 2 Scenes 3 & 4 Camera & Typography Polish
- Scene 3 (412 frames): keeps the acclaimed 3.55s (85 frames) live-footage opening from
  picture_03.mp4, seamlessly dissolves into the upgraded 2.5D city with beat-specific
  intimate zoom (password/click/privacy) widening back for the connected-community finale.
- Scene 4 (293 frames): applies a true forward Z-dolly (cam_zoom 0.98 -> 1.22) and rising
  gold horizon warmth across the 2027 journey, distinguishing opportunity from safety.
- Both use animated lower-third gold rule wipes & Cinzel upward eases and avoid dead black
  end fades so YCA Star-Path transitions bridge cleanly across cuts.
"""
from __future__ import annotations

import math
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/storage/emulated/0/YCA_CHRISTMAS_2026")
P2 = ROOT / "phase2_polish"
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(P2))

import render_scene_03_v3_city_depth as s3
import render_scene_04_v3_city_depth as s4
from city_2p5d_phase2 import draw_city

W, H, FPS = 1920, 1080, 24
FR3 = P2 / "frames_s3"
FR4 = P2 / "frames_s4"
TMP_S3_OPEN = P2 / "tmp_s3_open"
FR3.mkdir(parents=True, exist_ok=True)
FR4.mkdir(parents=True, exist_ok=True)
TMP_S3_OPEN.mkdir(parents=True, exist_ok=True)

FONT_DIR = ROOT / "assets" / "fonts"
MED = Image.open(ROOT / "scenes" / "scene_01_intro" / "build" / "logo_medallion_1024.png").convert("RGBA").resize((112, 112), Image.Resampling.LANCZOS)


def clamp(x: float) -> float:
    return max(0.0, min(1.0, x))


def ease_cubic(x: float) -> float:
    x = clamp(x)
    return 1.0 - (1.0 - x) ** 3


def smoothstep(x: float) -> float:
    x = clamp(x)
    return x * x * (3.0 - 2.0 * x)


def extract_scene3_opening_frames() -> None:
    """Extract frames 0..85 from picture_03.mp4 (acclaimed 3.55s live-footage opening)."""
    if (TMP_S3_OPEN / "frame_0085.jpg").exists():
        return
    pic3 = ROOT / "audio" / "continuous_joy_jazz_v1" / "picture_03.mp4"
    subprocess.run(
        [
            "proot-distro",
            "login",
            "ubuntu",
            "--",
            "bash",
            "-lc",
            f"ffmpeg -hide_banner -loglevel error -y -i '{pic3}' -frames:v 86 -q:v 2 '{TMP_S3_OPEN}/frame_%04d.jpg'",
        ],
        check=True,
    )


def render_scene3_phase2() -> None:
    extract_scene3_opening_frames()
    s3.MED = MED
    s3.BASE = s3.make_base()
    strip = Image.new("RGBA", (1, 285))
    strip.putdata([(3, 13, 30, int(205 * (y / 284) ** 1.35)) for y in range(285)])
    s3.LOWER = strip.resize((W, 285), Image.Resampling.BILINEAR)

    for i in range(s3.NFR):
        t = i / FPS
        if i <= 75:
            # Pure preserved footage opening (0..3.125 s), clean un-darkened start for Star-Path bridge
            src_idx = max(6, i) if i < 6 else i  # skip black fade at frames 0..5 so Star-Path carries in
            im = Image.open(TMP_S3_OPEN / f"frame_{src_idx+1:04d}.jpg").convert("RGB")
            im.save(FR3 / f"frame_{i:04d}.jpg", quality=94)
            continue

        idx = next(j for j, b in enumerate(s3.BEATS) if b["start"] <= t < b["end"])
        beat = s3.BEATS[idx]
        u = t - beat["start"]
        dur = beat["end"] - beat["start"]
        fi = s3.ease(u / 0.42)
        fo = s3.ease((dur - u) / 0.34)
        alpha = min(fi, fo)

        # Beat-specific camera grammar: intimate closer framing on safety tools, widening on community
        mode = beat["mode"]
        if mode == "safety":
            cam_zoom = 1.00
            vp_shift = (0.0, 0.0)
            plate_scale = 0.94 + 0.06 * fi
        elif mode in ("password", "click", "privacy", "message"):
            cam_zoom = 1.05 + 0.05 * smoothstep(u / max(0.2, dur))
            vp_shift = ((-18.0 if idx % 2 else 18.0) * smoothstep(u / max(0.2, dur)), -6.0)
            plate_scale = 0.95 + 0.08 * fi
        else:  # responsible: widen back to full community view
            cam_zoom = 1.09 - 0.09 * smoothstep(u / max(0.2, dur))
            vp_shift = (0.0, 0.0)
            plate_scale = 0.93 + 0.07 * fi

        visual = Image.new("RGBA", (W, H))
        if mode == "safety":
            s3.safety(visual, u, fi)
        elif mode == "password":
            s3.password(visual, u, fi)
        elif mode == "click":
            s3.click_stage(visual, u, fi)
        elif mode == "privacy":
            s3.privacy_stage(visual, u, fi)
        elif mode == "message":
            s3.message_stage(visual, u, fi)
        else:
            s3.responsible_stage(visual, u, fi)

        direction = -1 if idx % 2 == 0 else 1
        dx = direction * 44 * (1 - fi) - direction * 20 * (1 - fo)
        dy = 10 * (1 - fi) - 10 * (1 - fo)
        a = 1.0 / plate_scale
        ox = (W / 2 - dx - W / 2 * plate_scale) / plate_scale
        oy = (H / 2 - dy - H / 2 * plate_scale) / plate_scale
        visual = visual.transform((W, H), Image.Transform.AFFINE, (a, 0, ox, 0, a, oy), resample=Image.Resampling.BICUBIC)
        visual.putalpha(visual.getchannel("A").point(lambda x: int(x * alpha)))

        im = draw_city(s3.draw_bed(t), t, kind="security", cam_zoom=cam_zoom, vp_shift=vp_shift, horizon_warmth=0.0)
        im.alpha_composite(visual)

        # Brand + animated lower-third rule wipe & Cinzel upward ease
        s3.bell_garnish(im, t)
        im.alpha_composite(MED, (64, 44))
        d = ImageDraw.Draw(im, "RGBA")
        d.line((188, 60, 188, 151), fill=(220, 182, 104, 230), width=2)
        s3.tracked(d, 207, 73, "YAZZ COMMUNICATION ACADEMY", s3.MONT, (248, 241, 223, 246), spacing=7)
        d.line((207, 119, 723, 119), fill=(220, 182, 104, 175), width=2)
        im.alpha_composite(s3.LOWER, (0, 795))

        txt_ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        td = ImageDraw.Draw(txt_ov)
        rule_w = ease_cubic(u / 0.30)
        vis_txt = min(ease_cubic(u / 0.32), fo)
        rule_x2 = int(150 + 1620 * rule_w)
        td.line((150, 838, rule_x2, 838), fill=(226, 190, 114, int(185 * min(rule_w, fo))), width=2)
        s3.tracked(td, 160, 858, "CHRISTMAS 2026     •     DIGITAL SAFETY", s3.SMALL, (226, 190, 114, int(250 * vis_txt)), spacing=2)
        phrase = beat["caption"]
        font = s3.CIN if td.textlength(phrase, font=s3.CIN) <= 1580 else s3.CINSM
        ty = 907 + int((1.0 - ease_cubic(u / 0.32)) * 12)
        td.text((158, ty), phrase, font=font, fill=(255, 247, 224, int(255 * vis_txt)), anchor="lt", stroke_width=2, stroke_fill=(4, 13, 28, int(225 * vis_txt)))
        im.alpha_composite(txt_ov)

        # Dissolve cleanly out of footage opening across frames 76..85
        if 76 <= i <= 85:
            q = smoothstep((i - 75) / 11.0)
            foot = Image.open(TMP_S3_OPEN / f"frame_{i+1:04d}.jpg").convert("RGBA")
            im = Image.blend(foot, im.convert("RGBA"), q)

        im.convert("RGB").save(FR3 / f"frame_{i:04d}.jpg", quality=94)

    print(f"Rendered Scene 3 Phase 2: {s3.NFR} frames -> {FR3}")


def render_scene4_phase2() -> None:
    s4.MED = MED
    for i in range(s4.NFR):
        t = i / FPS
        idx = next(j for j, b in enumerate(s4.BEATS) if b["start"] <= t < b["end"])
        beat = s4.BEATS[idx]
        u = t - beat["start"]
        dur = beat["end"] - beat["start"]
        fi = s4.ease(u / 0.34)
        fo = s4.ease((dur - u) / 0.30)
        alpha = min(fi, fo)

        # Continuous forward Z-dolly + rising gold horizon warmth across Scene 4
        prog = t / s4.DUR
        cam_zoom = 0.98 + 0.24 * smoothstep(prog)
        horizon_warmth = 0.15 + 0.80 * smoothstep(prog)

        plate = Image.new("RGBA", (W, H))
        s4.ACTIVE = plate
        mode = beat["mode"]
        if mode == "horizon":
            s4.year_horizon(plate, u, fi)
        elif mode == "journey":
            s4.journey(plate, u, fi)
        elif mode == "opportunity":
            s4.opportunity(plate, u, fi)
        elif mode == "achievement":
            s4.achievement(plate, u, fi)
        elif mode == "partnership":
            s4.partnership(plate, u, fi)
        else:
            s4.smile(plate, u, fi)

        zoom = 0.94 + 0.06 * fi
        drift = (1 - fi) * (-1 if idx % 2 == 0 else 1) * 34 - (1 - fo) * (-1 if idx % 2 == 0 else 1) * 14
        a = 1.0 / zoom
        ox = (W / 2 - drift - W / 2 * zoom) / zoom
        oy = (H / 2 - H / 2 * zoom) / zoom
        plate = plate.transform((W, H), Image.Transform.AFFINE, (a, 0, ox, 0, a, oy), resample=Image.Resampling.BICUBIC)
        plate.putalpha(plate.getchannel("A").point(lambda x: int(x * alpha)))

        im = draw_city(s4.background(t, mode), t, kind="future", cam_zoom=cam_zoom, vp_shift=(0.0, -8.0 * prog), horizon_warmth=horizon_warmth)
        im.alpha_composite(plate)

        # Brand + animated lower-third rule wipe & Cinzel upward ease
        d = ImageDraw.Draw(im, "RGBA")
        s3.bell_garnish(im, t)
        im.alpha_composite(MED, (64, 44))
        d = ImageDraw.Draw(im, "RGBA")
        d.line((188, 60, 188, 151), fill=(220, 182, 104, 230), width=2)
        s4.tracked(d, 207, 73, "YAZZ COMMUNICATION ACADEMY", s4.FONT_WM, (248, 241, 223, 246), spacing=7)
        d.line((207, 119, 723, 119), fill=(220, 182, 104, 175), width=2)
        d.rectangle((0, 823, W, H), fill=(3, 13, 30, 135))

        txt_ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        td = ImageDraw.Draw(txt_ov)
        rule_w = ease_cubic(u / 0.28)
        vis_txt = min(ease_cubic(u / 0.30), fo)
        rule_x2 = int(150 + 1620 * rule_w)
        td.line((150, 846, rule_x2, 846), fill=(226, 190, 114, int(185 * min(rule_w, fo))), width=2)
        s4.tracked(td, 160, 862, "CHRISTMAS 2026     •     A NEW DIGITAL FUTURE", s4.FONT_SUB, (226, 190, 114, int(250 * vis_txt)), spacing=2)
        phrase = beat["caption"]
        font = s4.FONT_CAP
        while td.textlength(phrase, font=font) > 1600 and font.size > 28:
            font = ImageFont.truetype(str(FONT_DIR / "Cinzel-600.ttf"), font.size - 2)
        ty = 900 + int((1.0 - ease_cubic(u / 0.30)) * 12)
        td.text((158, ty), phrase, font=font, fill=(255, 247, 224, int(255 * vis_txt)), anchor="lt", stroke_width=1, stroke_fill=(4, 13, 28, int(180 * vis_txt)))
        im.alpha_composite(txt_ov)

        im.convert("RGB").save(FR4 / f"frame_{i:04d}.jpg", quality=94)

    print(f"Rendered Scene 4 Phase 2: {s4.NFR} frames -> {FR4}")


if __name__ == "__main__":
    render_scene3_phase2()
    render_scene4_phase2()
