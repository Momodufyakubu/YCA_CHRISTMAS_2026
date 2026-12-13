#!/usr/bin/env python3
"""
YCA Christmas 2026 — Cinematographic Poster Thumbnail Generator (1920x1080)

Composes an official 16:9 movie-poster-grade thumbnail combining:
- Official YCA logo medallion & academy lockup (unchanged original artwork)
- Deep midnight-navy & warm-gold 2.5D cityscape horizon
- Radiant YCA Christmas star & golden sleigh Star-Path arc
- Framed, color-graded YCA community portrait medallion
- Enamel cybersecurity shield & gold padlock emblem
- Bold Cinzel cinematic typography designed for legibility from 4K down to mobile 320px
"""
from __future__ import annotations

import math
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ROOT = Path("/storage/emulated/0/YCA_CHRISTMAS_2026")
P2 = ROOT / "phase2_polish"
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(P2))

from city_2p5d_phase2 import draw_city
import render_scene_03_v3_city_depth as s3

W, H = 1920, 1080
FONT_DIR = ROOT / "assets" / "fonts"
OUT_DIR = ROOT / "exports" / "thumbnails"
OUT_DIR.mkdir(parents=True, exist_ok=True)

MED_PATH = ROOT / "scenes" / "scene_01_intro" / "build" / "logo_medallion_1024.png"
BG_PATH = ROOT / "scenes" / "scene_01_intro" / "build" / "background_2304.png"
STAR_PATH = ROOT / "scenes" / "scene_01_intro" / "build" / "star_1600.png"
GROUP_PHOTO = ROOT / "assets" / "illustrations" / "20260328_121741.jpg"

GOLD = (232, 194, 118)
GOLD_BRIGHT = (255, 224, 148)
IVORY = (252, 245, 228)
ICE = (186, 218, 246)


def tracked(draw: ImageDraw.ImageDraw, xy: tuple[float, float], text: str,
            font: ImageFont.FreeTypeFont, fill: tuple[int, int, int, int], spacing: int = 5) -> None:
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill, anchor="lt")
        x += draw.textlength(ch, font=font) + spacing


def draw_shadow_text(base: Image.Image, xy: tuple[float, float], text: str,
                     font: ImageFont.FreeTypeFont, fill: tuple[int, int, int, int],
                     glow_color: tuple[int, int, int] = (240, 185, 90), glow_alpha: int = 55) -> None:
    """Draw multi-layered cinematic title text with soft shadow and subtle warm bloom."""
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    sd.text((xy[0] + 4, xy[1] + 7), text, font=font, fill=(2, 8, 20, 210), anchor="lt")
    sh = sh.filter(ImageFilter.GaussianBlur(9))
    base.alpha_composite(sh)

    if glow_alpha > 0:
        gl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        gd = ImageDraw.Draw(gl)
        gd.text(xy, text, font=font, fill=(*glow_color, glow_alpha), anchor="lt")
        gl = gl.filter(ImageFilter.GaussianBlur(12))
        base.alpha_composite(gl)

    fg = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fg)
    fd.text(xy, text, font=font, fill=fill, anchor="lt", stroke_width=2, stroke_fill=(4, 12, 28, 220))
    base.alpha_composite(fg)


def draw_sleigh_and_trail(base: Image.Image) -> None:
    """Draw Santa's golden sleigh & reindeer along a luminous Star-Path curve in upper-right sky."""
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov, "RGBA")

    # Curved golden Star-Path ribbon behind sleigh
    pts = []
    for k in range(70):
        t = k / 69.0
        x = 1860 - 760 * t
        y = 215 - 88 * math.sin(math.pi * t * 0.92) + 18 * math.sin(t * 5.0)
        pts.append((x, y))

    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow, "RGBA")
    for j in range(len(pts) - 1):
        frac = j / (len(pts) - 1)
        al = int(90 * math.sin(math.pi * frac))
        gd.line((pts[j], pts[j + 1]), fill=(235, 192, 108, al), width=9)
    glow = glow.filter(ImageFilter.GaussianBlur(6))
    base.alpha_composite(glow)

    for j in range(len(pts) - 1):
        frac = j / (len(pts) - 1)
        al = int(200 * math.sin(math.pi * frac))
        d.line((pts[j], pts[j + 1]), fill=(255, 232, 174, al), width=3)

    # Miniature refined gold sleigh + 3 reindeer around (1580, 148) facing left
    sx, sy = 1580, 148
    # Sleigh body
    d.polygon(
        [(sx - 38, sy + 10), (sx + 46, sy + 10), (sx + 58, sy - 16), (sx + 28, sy - 16),
         (sx + 18, sy - 4), (sx - 28, sy - 4)],
        fill=(145, 92, 34, 245), outline=(255, 224, 150, 255), width=2,
    )
    d.arc((sx - 56, sy + 4, sx + 64, sy + 28), 0, 190, fill=(255, 224, 150, 255), width=3)
    # Santa silhouette
    d.ellipse((sx - 2, sy - 22, sx + 22, sy + 2), fill=(176, 38, 42, 250))
    d.ellipse((sx + 2, sy - 35, sx + 18, sy - 19), fill=(248, 224, 196, 255))
    d.polygon([(sx + 1, sy - 32), (sx + 19, sy - 32), (sx + 14, sy - 46)], fill=(190, 40, 44, 255))
    d.ellipse((sx + 11, sy - 49, sx + 17, sy - 43), fill=(255, 245, 226, 255))

    # Reins & 3 bounding gold reindeer
    for k in range(3):
        rx = sx - 96 - k * 66
        ry = sy + 2 - int(7 * math.sin(k * 1.1))
        d.line((sx - 34, sy - 2, rx + 14, ry - 4), fill=(240, 200, 124, 195), width=2)
        # Body, neck, head, antlers, legs
        d.polygon([(rx - 18, ry), (rx + 16, ry - 4), (rx + 18, ry + 8), (rx - 14, ry + 10)],
                  fill=(196, 150, 82, 245), outline=(255, 226, 158, 235))
        d.line((rx - 14, ry + 2, rx - 22, ry - 13), fill=(214, 170, 96, 250), width=5)
        d.ellipse((rx - 30, ry - 19, rx - 16, ry - 7), fill=(214, 170, 96, 255))
        d.line((rx - 22, ry - 18, rx - 18, ry - 30), fill=(255, 228, 165, 235), width=2)
        d.line((rx - 22, ry - 18, rx - 28, ry - 29), fill=(255, 228, 165, 235), width=2)
        d.line((rx - 10, ry + 8, rx - 20, ry + 21), fill=(214, 170, 96, 245), width=3)
        d.line((rx + 12, ry + 7, rx + 24, ry + 19), fill=(214, 170, 96, 245), width=3)
        if k == 2:
            d.ellipse((rx - 32, ry - 15, rx - 26, ry - 9), fill=(245, 78, 72, 255))

    base.alpha_composite(ov)


def draw_festive_trees_and_baubles(base: Image.Image, med: Image.Image) -> None:
    """Subtle dark-emerald fir silhouettes and beveled gold/crimson baubles framing outer edges."""
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov, "RGBA")

    # Right-edge layered fir silhouette
    for tx, ty, tw, th, col in [
        (1795, 580, 210, 480, (10, 44, 42, 220)),
        (1855, 650, 170, 420, (14, 56, 49, 235)),
        (45, 770, 170, 320, (10, 42, 42, 175)),
    ]:
        for tier in range(4):
            y0 = ty + tier * (th * 0.18)
            w_t = tw * (0.45 + 0.20 * tier)
            h_t = th * 0.38
            d.polygon(
                [(tx, y0), (tx - w_t * 0.5, y0 + h_t), (tx + w_t * 0.5, y0 + h_t)],
                fill=col, outline=(226, 190, 114, 48),
            )

    # Top-right hanging YCA medallion bauble + crimson accent bauble (clear of sleigh)
    for cx, cy, r, col, with_logo in [(1825, 285, 48, (186, 144, 62), True), (1742, 365, 30, (132, 34, 42), False)]:
        d.line((cx, 0, cx, cy - r), fill=(226, 190, 114, 165), width=2)
        orb = Image.new("RGBA", (r * 3, r * 3), (0, 0, 0, 0))
        od = ImageDraw.Draw(orb)
        cx0 = cy0 = r * 1.5
        for k in range(r, 0, -1):
            q = 1.0 - k / r
            c = tuple(min(255, int(col[j] * (0.55 + 0.45 * q) + 45 * (1 - q))) for j in range(3)) + (248,)
            od.ellipse((cx0 - k, cy0 - k, cx0 + k, cy0 + k), fill=c)
        od.ellipse((cx0 - r * 0.65, cy0 - r * 0.7, cx0 - r * 0.2, cy0 - r * 0.25), fill=(255, 246, 224, 140))
        ov.alpha_composite(orb, (int(cx - r * 1.5), int(cy - r * 1.5)))
        d.rounded_rectangle((cx - r * 0.28, cy - r - 8, cx + r * 0.28, cy - r + 4), radius=3,
                            fill=(195, 152, 70, 255), outline=(255, 224, 152, 240), width=1)
        if with_logo:
            m = med.resize((int(r * 1.15), int(r * 1.15)), Image.Resampling.LANCZOS)
            ov.alpha_composite(m, (int(cx - r * 0.575), int(cy - r * 0.575)))

    base.alpha_composite(ov)


def main() -> None:
    # 1. Cinematic sky + horizon glow + 2.5D city skyline
    bg = Image.open(BG_PATH).convert("RGBA").resize((W, H), Image.Resampling.LANCZOS)
    bg = ImageEnhance.Brightness(bg).enhance(0.82)
    bg = ImageEnhance.Contrast(bg).enhance(1.12)

    # Golden anamorphic horizon bloom behind right hero cluster
    bloom = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(bloom, "RGBA")
    bd.ellipse((860, 120, 1900, 960), fill=(238, 182, 92, 68))
    bd.ellipse((1040, 240, 1780, 860), fill=(255, 212, 130, 52))
    bloom = bloom.filter(ImageFilter.GaussianBlur(115))
    bg = Image.alpha_composite(bg, bloom)

    # 2.5D midnight-blue & warm-gold city horizon (use soft Gaussian bloom above instead of hard ellipse)
    bg = draw_city(bg, t=2.4, kind="future", cam_zoom=1.08, vp_shift=(340.0, 22.0), horizon_warmth=0.0)

    # 2. Left editorial dark-navy vignette scrim so headline pops effortlessly
    scrim = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sp = scrim.load()
    for x in range(1180):
        u = 1.0 - (x / 1180.0)
        a = int(205 * (u ** 1.35))
        for y in range(H):
            sp[x, y] = (3, 11, 26, a)
    bg = Image.alpha_composite(bg, scrim)

    # Subtle top/bottom theatrical vignette
    vig = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    vd = ImageDraw.Draw(vig)
    for k in range(42):
        al = int(115 * ((1.0 - k / 42.0) ** 1.8))
        vd.line((0, k, W, k), fill=(2, 7, 18, al), width=1)
        vd.line((0, H - 1 - k, W, H - 1 - k), fill=(2, 7, 18, al), width=1)
    bg = Image.alpha_composite(bg, vig)

    # 3. Radiant YCA Christmas Star & Santa's Golden Sleigh Star-Path
    star = Image.open(STAR_PATH).convert("RGBA").resize((300, 300), Image.Resampling.LANCZOS)
    bg.alpha_composite(star, (1285, 0))
    draw_sleigh_and_trail(bg)

    # 4. Hero YCA Community Medallion Frame (Right Centerpiece)
    cx, cy, r_frame = 1435, 535, 265
    # Outer orbital rings around community portrait
    ring_ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    rd = ImageDraw.Draw(ring_ov, "RGBA")
    rd.ellipse((cx - r_frame - 48, cy - r_frame - 48, cx + r_frame + 48, cy + r_frame + 48),
               outline=(226, 190, 114, 95), width=2)
    rd.arc((cx - r_frame - 28, cy - r_frame - 28, cx + r_frame + 28, cy + r_frame + 28),
           195, 355, fill=(255, 224, 150, 185), width=4)
    rd.arc((cx - r_frame - 28, cy - r_frame - 28, cx + r_frame + 28, cy + r_frame + 28),
           15, 165, fill=(138, 196, 238, 145), width=3)
    # Drop shadow behind portrait frame
    rd.ellipse((cx - r_frame + 10, cy - r_frame + 18, cx + r_frame + 10, cy + r_frame + 18),
               fill=(1, 6, 16, 175))
    ring_ov = ring_ov.filter(ImageFilter.GaussianBlur(10))
    bg = Image.alpha_composite(bg, ring_ov)

    # Crop & grade authentic YCA community group photo cleanly inside circular gold frame
    grp = Image.open(GROUP_PHOTO).convert("RGB")
    # Focus tightly on the smiling YCA community core
    gw, gh = grp.size  # 4000 x 2252
    crop_box = (820, 480, 3260, 2100)  # 2440 x 1620
    grp = grp.crop(crop_box)
    d_sz = r_frame * 2
    # Scale to cover circle
    scale = max(d_sz / grp.width, d_sz / grp.height)
    nw, nh = int(grp.width * scale), int(grp.height * scale)
    grp = grp.resize((nw, nh), Image.Resampling.LANCZOS)
    x0 = (nw - d_sz) // 2
    y0 = max(0, (nh - d_sz) // 2 - 18)
    grp = grp.crop((x0, y0, x0 + d_sz, y0 + d_sz))
    grp = ImageEnhance.Color(grp).enhance(0.95)
    grp = ImageEnhance.Contrast(grp).enhance(1.08)

    mask = Image.new("L", (d_sz, d_sz), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, d_sz - 1, d_sz - 1), fill=255)
    grp_rgba = grp.convert("RGBA")
    grp_rgba.putalpha(mask)
    bg.alpha_composite(grp_rgba, (cx - r_frame, cy - r_frame))

    # Crisp gold rim & subtle inner glass sheen on portrait medallion
    rim = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    rmd = ImageDraw.Draw(rim, "RGBA")
    rmd.ellipse((cx - r_frame, cy - r_frame, cx + r_frame, cy + r_frame), outline=GOLD_BRIGHT + (255,), width=7)
    rmd.ellipse((cx - r_frame + 9, cy - r_frame + 9, cx + r_frame - 9, cy + r_frame - 9), outline=(255, 244, 212, 130), width=2)
    bg = Image.alpha_composite(bg, rim)

    # 5. Enamel Digital-Safety Shield + Gold Lock overlapping bottom-left of portrait medallion
    sh_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    s3.shield(sh_layer, 1175, 685, s=0.66, fill=(13, 49, 96, 250), glow=95)
    s3.lock(sh_layer, 1175, 692, s=0.47)
    bg = Image.alpha_composite(bg, sh_layer)

    # 6. 2027 Horizon Pill Badge on bottom-right of portrait ring
    f_2027 = ImageFont.truetype(str(FONT_DIR / "Cinzel-700.ttf"), 42)
    f_2027_sub = ImageFont.truetype(str(FONT_DIR / "Montserrat-600.ttf"), 14)
    b27 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bd27 = ImageDraw.Draw(b27, "RGBA")
    bx1, by1, bx2, by2 = 1520, 745, 1745, 832
    bd27.rounded_rectangle((bx1, by1, bx2, by2), radius=18, fill=(8, 28, 56, 240), outline=GOLD_BRIGHT + (245,), width=3)
    bd27.text(((bx1 + bx2) // 2, by1 + 10), "2027", font=f_2027, fill=GOLD_BRIGHT + (255,), anchor="mt")
    tracked(bd27, (bx1 + 30, by1 + 59), "BRIGHTER FUTURE", f_2027_sub, IVORY + (235,), spacing=2)
    bg = Image.alpha_composite(bg, b27)

    # 7. Festive edge trees, baubles & sparse bokeh snow sparkles
    med = Image.open(MED_PATH).convert("RGBA")
    draw_festive_trees_and_baubles(bg, med)

    snow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(snow, "RGBA")
    for j in range(65):
        px = (j * 293 + 47) % W
        py = (j * 179 + 29) % H
        rr = 1.5 + (j % 3) * 1.1
        col = (255, 232, 174, 48 + (j % 4) * 20) if j % 3 == 0 else (210, 232, 255, 38 + (j % 3) * 16)
        sd.ellipse((px - rr, py - rr, px + rr, py + rr), fill=col)
    bg = Image.alpha_composite(bg, snow)

    # 8. Top-left Official YCA Brand Lockup (unchanged original medallion artwork)
    brand = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    med_sm = med.resize((126, 126), Image.Resampling.LANCZOS)
    brand.alpha_composite(med_sm, (96, 70))
    brd = ImageDraw.Draw(brand, "RGBA")
    f_acad = ImageFont.truetype(str(FONT_DIR / "Montserrat-600.ttf"), 26)
    f_dept = ImageFont.truetype(str(FONT_DIR / "Montserrat-500.ttf"), 17)
    brd.line((238, 82, 238, 184), fill=GOLD + (235,), width=2)
    tracked(brd, (260, 92), "YAZZ COMMUNICATION ACADEMY", f_acad, IVORY + (252,), spacing=6)
    brd.line((260, 134, 835, 134), fill=GOLD + (185,), width=2)
    tracked(brd, (260, 149), "CYBERSECURITY DEPARTMENT  •  NIGERIA", f_dept, GOLD_BRIGHT + (240,), spacing=4)
    bg = Image.alpha_composite(bg, brand)

    # 9. Left Hero Poster Title Block (optimized for instant readability at all sizes)
    f_eyebrow = ImageFont.truetype(str(FONT_DIR / "Montserrat-600.ttf"), 23)
    f_title_lg = ImageFont.truetype(str(FONT_DIR / "Cinzel-700.ttf"), 88)
    f_title_xl = ImageFont.truetype(str(FONT_DIR / "Cinzel-700.ttf"), 94)
    f_motto = ImageFont.truetype(str(FONT_DIR / "CormorantGaramond-400-Italic.ttf"), 38)
    f_pill = ImageFont.truetype(str(FONT_DIR / "Montserrat-600.ttf"), 19)

    ui = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ud = ImageDraw.Draw(ui, "RGBA")
    # Eyebrow with gold diamond ornament
    ud.polygon([(104, 276), (112, 268), (120, 276), (112, 284)], fill=GOLD_BRIGHT + (255,))
    tracked(ud, (134, 262), "CHRISTMAS 2026   •   NEW YEAR 2027", f_eyebrow, GOLD_BRIGHT + (250,), spacing=4)
    bg = Image.alpha_composite(bg, ui)

    draw_shadow_text(bg, (98, 314), "A SECURE", f_title_lg, IVORY + (255,), glow_color=(160, 205, 255), glow_alpha=35)
    draw_shadow_text(bg, (98, 408), "CHRISTMAS,", f_title_xl, GOLD_BRIGHT + (255,), glow_color=(245, 190, 90), glow_alpha=70)
    draw_shadow_text(bg, (98, 514), "A BRIGHTER", f_title_lg, IVORY + (255,), glow_color=(160, 205, 255), glow_alpha=35)
    draw_shadow_text(bg, (98, 608), "TOMORROW", f_title_xl, GOLD_BRIGHT + (255,), glow_color=(245, 190, 90), glow_alpha=70)

    ui2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ud2 = ImageDraw.Draw(ui2, "RGBA")
    # Gold divider + star accent
    ud2.line((102, 742, 835, 742), fill=GOLD + (210,), width=2)
    ud2.ellipse((831, 738, 839, 746), fill=GOLD_BRIGHT + (255,))
    # Motto
    ud2.text((102, 766), "Be Inspired  •  Learn Today  •  Lead Tomorrow", font=f_motto, fill=ICE + (248,), anchor="lt")

    # Bottom theme pill
    ud2.rounded_rectangle((102, 858, 845, 916), radius=14, fill=(7, 24, 50, 215), outline=GOLD + (205,), width=2)
    tracked(ud2, (132, 875), "DIGITAL SAFETY    |    COMMUNITY    |    VISION 2027", f_pill, IVORY + (245,), spacing=3)

    # Subtle 1px prestige key-art border inset 18px
    ud2.rounded_rectangle((18, 18, W - 19, H - 19), radius=10, outline=GOLD + (85,), width=2)
    bg = Image.alpha_composite(bg, ui2)

    png_path = OUT_DIR / "YCA_Christmas_2026_cinematic_thumbnail.png"
    jpg_path = OUT_DIR / "YCA_Christmas_2026_cinematic_thumbnail.jpg"
    sm_path = OUT_DIR / "YCA_Christmas_2026_cinematic_thumbnail_mobile_check.jpg"

    bg.save(png_path, compress_level=3)
    rgb = bg.convert("RGB")
    rgb.save(jpg_path, quality=96, subsampling=0)
    rgb.resize((320, 180), Image.Resampling.LANCZOS).save(sm_path, quality=92)

    print(f"Saved PNG: {png_path}")
    print(f"Saved JPG: {jpg_path}")
    print(f"Saved Mobile Check: {sm_path}")


if __name__ == "__main__":
    main()
