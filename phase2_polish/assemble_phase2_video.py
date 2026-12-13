#!/usr/bin/env python3
"""
YCA Christmas 2026 — Phase 2 Video Assembly & YCA Star-Path Transitions

Assembles all 1,651 frames (68.791667 s @ 24 fps, 1920x1080) from:
- Scene 1 (239 frames): scenes/scene_01_intro/frames_v14/
- Scene 2 (326 frames): phase2_polish/frames_s2/
- Scene 3 (412 frames): phase2_polish/frames_s3/
- Scene 4 (293 frames): phase2_polish/frames_s4/
- Scene 5 (381 frames): scenes/scene_05_greetings/frames_v5_refined/

Applies four custom YCA Star-Path bridges across scene boundaries without
shifting scene or narration timings, plus a calm Scene 5 exit star settle/dim:
1. Cut 1 -> 2 (frames 233..244, 9.958 s): Sleigh trail curls into three linked
   points, then sweeps into a lower-margin connection arc (below classroom faces).
2. Cut 2 -> 3 (frames 559..570, 23.542 s): Connection arc gathers into a warm
   gold shield contour and soft interior halo glow.
3. Cut 3 -> 4 (frames 971..982, 40.708 s): Shield opens into converging
   perspective lines traveling toward Scene 4's horizon.
4. Cut 4 -> 5 (frames 1264..1275, 52.917 s): Horizon arc lifts into the curve of
   Scene 5's top-right garland & ornament.
5. Scene 5 exit (frames 1598..1650, 66.58..68.79 s): Star breathes once gently
   and dims with the resolved G6/9 note.
"""
from __future__ import annotations

import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path("/storage/emulated/0/YCA_CHRISTMAS_2026")
P2 = ROOT / "phase2_polish"
OUT_DIR = P2 / "frames_assembled"
PREVIEWS = ROOT / "exports" / "previews"
FONT_DIR = ROOT / "assets" / "fonts"

OUT_DIR.mkdir(parents=True, exist_ok=True)
PREVIEWS.mkdir(parents=True, exist_ok=True)

W, H, FPS = 1920, 1080, 24

SCENES = [
    ("Scene 1", ROOT / "scenes" / "scene_01_intro" / "frames_v14", 239),
    ("Scene 2", P2 / "frames_s2", 326),
    ("Scene 3", P2 / "frames_s3", 412),
    ("Scene 4", P2 / "frames_s4", 293),
    ("Scene 5", ROOT / "scenes" / "scene_05_greetings" / "frames_v5_refined", 381),
]
TOTAL_FRAMES = sum(n for _, _, n in SCENES)  # 1651

GOLD_CORE = (255, 238, 184)
GOLD_MID = (232, 194, 118)
GOLD_SOFT = (214, 170, 92)


def clamp(x: float) -> float:
    return max(0.0, min(1.0, x))


def smoothstep(x: float) -> float:
    x = clamp(x)
    return x * x * (3.0 - 2.0 * x)


def cubic_bezier(p0: tuple[float, float], p1: tuple[float, float],
                 p2: tuple[float, float], p3: tuple[float, float], n: int = 80) -> list[tuple[float, float]]:
    pts = []
    for k in range(n + 1):
        t = k / n
        mt = 1.0 - t
        x = mt**3 * p0[0] + 3 * mt**2 * t * p1[0] + 3 * mt * t**2 * p2[0] + t**3 * p3[0]
        y = mt**3 * p0[1] + 3 * mt**2 * t * p1[1] + 3 * mt * t**2 * p2[1] + t**3 * p3[1]
        pts.append((x, y))
    return pts


def draw_star(layer: Image.Image, cx: float, cy: float, r: float, alpha: float, rot_deg: float = 0.0) -> None:
    """Draw a restrained 8-point warm-gold YCA star with soft halo."""
    if alpha <= 0.01 or r <= 0.5:
        return
    a = clamp(alpha)
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow, "RGBA")
    hr = r * 2.4
    gd.ellipse((cx - hr, cy - hr, cx + hr, cy + hr), fill=(242, 200, 118, int(90 * a)))
    glow = glow.filter(ImageFilter.GaussianBlur(max(4, int(r * 0.65))))
    layer.alpha_composite(glow)

    d = ImageDraw.Draw(layer, "RGBA")
    pts = []
    rot = math.radians(rot_deg)
    for k in range(16):
        ang = rot + k * math.pi / 8.0
        if k % 4 == 0:
            rr = r
        elif k % 2 == 0:
            rr = r * 0.56
        else:
            rr = r * 0.24
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=(*GOLD_CORE, int(235 * a)))
    cr = max(2.0, r * 0.28)
    d.ellipse((cx - cr, cy - cr, cx + cr, cy + cr), fill=(255, 250, 232, int(255 * a)))


def draw_tapered_trail(layer: Image.Image, pts: list[tuple[float, float]],
                       head_u: float, tail_u: float, alpha: float, width: float = 4.0) -> tuple[float, float]:
    """Draw a tapered luminous gold arc along pts from tail_u..head_u and return head point."""
    n = len(pts) - 1
    head_u = clamp(head_u)
    tail_u = clamp(min(tail_u, head_u))
    i0 = int(tail_u * n)
    i1 = max(i0 + 1, int(head_u * n))
    sub = pts[i0 : i1 + 1]
    if len(sub) < 2 or alpha <= 0.01:
        idx = min(n, max(0, int(head_u * n)))
        return pts[idx]

    glow_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow_layer, "RGBA")
    m = len(sub) - 1
    for j in range(m):
        frac = (j + 1) / m  # 0 at tail -> 1 at head
        env = math.sin(math.pi * min(1.0, frac * 0.85 + 0.15))
        al = clamp(alpha * (0.20 + 0.80 * frac) * env)
        p_a, p_b = sub[j], sub[j + 1]
        gd.line((p_a, p_b), fill=(*GOLD_SOFT, int(95 * al)), width=max(2, int(width * 2.8)))
    glow_layer = glow_layer.filter(ImageFilter.GaussianBlur(5))
    layer.alpha_composite(glow_layer)

    d = ImageDraw.Draw(layer, "RGBA")
    for j in range(m):
        frac = (j + 1) / m
        al = clamp(alpha * (0.25 + 0.75 * frac))
        w_seg = max(1, int(round(width * (0.4 + 0.7 * frac))))
        d.line((sub[j], sub[j + 1]), fill=(*GOLD_CORE, int(225 * al)), width=w_seg)

    return sub[-1]


def bridge_1_overlay(u: float) -> Image.Image:
    """Scene 1 -> 2: Sleigh trail curls into three linked points, then a lower-margin connection arc."""
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    env = math.sin(math.pi * clamp(u))
    pts = cubic_bezier((430, 290), (740, 440), (1080, 745), (1650, 818), n=96)
    head_u = smoothstep(min(1.0, u * 1.08))
    tail_u = max(0.0, head_u - 0.58)
    hx, hy = draw_tapered_trail(ov, pts, head_u, tail_u, alpha=0.90 * env, width=4.0)

    # Three linked points along the curl
    d = ImageDraw.Draw(ov, "RGBA")
    node_us = (0.24, 0.45, 0.66)
    node_pts = [pts[int(nu * (len(pts) - 1))] for nu in node_us]
    for k, (nu, (nx, ny)) in enumerate(zip(node_us, node_pts)):
        if head_u >= nu - 0.05:
            pulse = smoothstep((head_u - (nu - 0.05)) / 0.25) * env
            r = 6 + 3 * pulse
            d.ellipse((nx - r * 2.2, ny - r * 2.2, nx + r * 2.2, ny + r * 2.2), fill=(226, 190, 114, int(55 * pulse)))
            d.ellipse((nx - r, ny - r, nx + r, ny + r), fill=(255, 236, 180, int(215 * pulse)))
            if k > 0 and head_u >= nu:
                px, py = node_pts[k - 1]
                d.line((px, py, nx, ny), fill=(226, 190, 114, int(90 * pulse)), width=2)

    star_r = 22.0 * (0.75 + 0.30 * math.sin(math.pi * u))
    draw_star(ov, hx, hy, star_r, alpha=0.95 * env, rot_deg=u * 35.0)
    return ov


def bridge_2_overlay(u: float) -> Image.Image:
    """Scene 2 -> 3: Connection arc gathers into a shield contour and soft interior glow."""
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    env = math.sin(math.pi * clamp(u))
    cx, cy, s = 960.0, 415.0, 0.92
    # Approach from lower margin into Scene 3's centered shield top
    approach = cubic_bezier((340, 818), (620, 740), (760, 320), (cx, cy - 192 * s), n=40)
    shield_verts = [
        (cx, cy - 192 * s),
        (cx + 155 * s, cy - 133 * s),
        (cx + 140 * s, cy + 26 * s),
        (cx + 94 * s, cy + 127 * s),
        (cx, cy + 190 * s),
        (cx - 94 * s, cy + 127 * s),
        (cx - 140 * s, cy + 26 * s),
        (cx - 155 * s, cy - 133 * s),
        (cx, cy - 192 * s),
    ]
    # Subdivide shield edges evenly
    shield_pts: list[tuple[float, float]] = []
    for a, b in zip(shield_verts[:-1], shield_verts[1:]):
        for k in range(10):
            t = k / 10.0
            shield_pts.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
    shield_pts.append(shield_verts[-1])

    pts = approach[:-1] + shield_pts
    head_u = smoothstep(min(1.0, u * 1.05))
    tail_u = max(0.0, head_u - 0.65)
    hx, hy = draw_tapered_trail(ov, pts, head_u, tail_u, alpha=0.92 * env, width=4.0)

    # Soft interior shield glow as contour resolves
    if u > 0.35:
        g_alpha = smoothstep((u - 0.35) / 0.35) * (1.0 - smoothstep((u - 0.72) / 0.28))
        halo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        hd = ImageDraw.Draw(halo, "RGBA")
        hd.polygon(shield_verts[:-1], fill=(102, 178, 236, int(44 * g_alpha)))
        halo = halo.filter(ImageFilter.GaussianBlur(18))
        ov.alpha_composite(halo)

    star_r = 21.0 * (0.8 + 0.25 * math.sin(math.pi * u))
    draw_star(ov, hx, hy, star_r, alpha=0.95 * env, rot_deg=u * 40.0)
    return ov


def bridge_3_overlay(u: float) -> Image.Image:
    """Scene 3 -> 4: Shield opens into converging perspective lines toward the 2027 horizon."""
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    env = math.sin(math.pi * clamp(u))
    vp = (960.0, 505.0)

    left_pts = cubic_bezier((820, 420), (620, 540), (760, 620), (945, 512), n=60)
    right_pts = cubic_bezier((1100, 420), (1300, 540), (1160, 620), (975, 512), n=60)
    center_pts = cubic_bezier((960, 620), (960, 580), (960, 540), (960, 455), n=60)

    head_u = smoothstep(min(1.0, u * 1.06))
    tail_u = max(0.0, head_u - 0.62)
    draw_tapered_trail(ov, left_pts, head_u, tail_u, alpha=0.82 * env, width=3.5)
    draw_tapered_trail(ov, right_pts, head_u, tail_u, alpha=0.82 * env, width=3.5)
    hx, hy = draw_tapered_trail(ov, center_pts, head_u, tail_u, alpha=0.90 * env, width=3.5)

    # Horizon bloom & breathing star arriving at 2027 horizon
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow, "RGBA")
    gd.ellipse((vp[0] - 240, vp[1] - 110, vp[0] + 240, vp[1] + 110), fill=(240, 194, 108, int(48 * env)))
    glow = glow.filter(ImageFilter.GaussianBlur(28))
    ov.alpha_composite(glow)

    star_r = 22.0 * (0.75 + 0.30 * math.sin(math.pi * u))
    draw_star(ov, hx, hy, star_r, alpha=0.95 * env, rot_deg=u * 30.0)
    return ov


def bridge_4_overlay(u: float) -> Image.Image:
    """Scene 4 -> 5: Horizon arc lifts into the curve of Scene 5's garland & ornament."""
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    env = math.sin(math.pi * clamp(u))
    pts = cubic_bezier((580, 600), (920, 460), (1240, 195), (1642, 128), n=84)
    head_u = smoothstep(min(1.0, u * 1.06))
    tail_u = max(0.0, head_u - 0.60)
    hx, hy = draw_tapered_trail(ov, pts, head_u, tail_u, alpha=0.90 * env, width=4.0)

    # Secondary gentle left garland echo
    left_garland = cubic_bezier((960, 360), (740, 210), (480, 145), (260, 118), n=60)
    if u > 0.25:
        lu = smoothstep((u - 0.25) / 0.75)
        draw_tapered_trail(ov, left_garland, lu, max(0.0, lu - 0.55), alpha=0.55 * env, width=2.5)

    star_r = 21.0 * (0.75 + 0.30 * math.sin(math.pi * u))
    draw_star(ov, hx, hy, star_r, alpha=0.95 * env, rot_deg=u * 35.0)
    return ov


def scene5_exit_overlay(u: float, frame_fade_out: float) -> Image.Image:
    """Scene 5 exit (66.58..68.79 s): calm star breathes once and dims with resolved G6/9 chord."""
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    # Breath envelope peaks softly around u=0.38 then dims gracefully with the final chord
    breath = math.sin(math.pi * clamp(u / 0.85)) if u < 0.85 else 0.0
    a = breath * frame_fade_out
    if a <= 0.01:
        return ov
    # Subtle radial aura behind the centered YCA medallion + quiet star glint below SEE YOU IN 2027
    halo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    hd = ImageDraw.Draw(halo, "RGBA")
    hd.ellipse((960 - 210, 310 - 210, 960 + 210, 310 + 210), fill=(242, 200, 118, int(34 * a)))
    halo = halo.filter(ImageFilter.GaussianBlur(36))
    ov.alpha_composite(halo)

    r = 12.0 + 7.0 * math.sin(math.pi * clamp(u / 0.75))
    draw_star(ov, 960.0, 916.0, r, alpha=0.82 * a, rot_deg=u * 18.0)
    return ov


def load_scene_frame(scene_idx: int, local_idx: int) -> Image.Image:
    _, folder, n = SCENES[scene_idx]
    local_idx = max(0, min(n - 1, local_idx))
    return Image.open(folder / f"frame_{local_idx:04d}.jpg").convert("RGBA")


def main() -> None:
    for name, folder, n in SCENES:
        found = len(list(folder.glob("frame_*.jpg")))
        if found < n:
            raise RuntimeError(f"{name} missing frames in {folder}: expected {n}, got {found}")

    # Build global index map
    boundaries = []
    pos = 0
    for name, folder, n in SCENES:
        boundaries.append((name, pos, pos + n))
        pos += n
    assert pos == TOTAL_FRAMES == 1651

    # Bridge specs: (cut_frame, win_start, win_end_incl, scene_a_idx, scene_b_idx, overlay_fn)
    bridges = [
        (239, 233, 244, 0, 1, bridge_1_overlay, "Bridge 1 (1->2)"),
        (565, 559, 570, 1, 2, bridge_2_overlay, "Bridge 2 (2->3)"),
        (977, 971, 982, 2, 3, bridge_3_overlay, "Bridge 3 (3->4)"),
        (1270, 1264, 1275, 3, 4, bridge_4_overlay, "Bridge 4 (4->5)"),
    ]

    for g in range(TOTAL_FRAMES):
        # Find active bridge if any
        active_bridge = None
        for b in bridges:
            if b[1] <= g <= b[2]:
                active_bridge = b
                break

        if active_bridge is not None:
            cut, w0, w1, s_a, s_b, ov_fn, _ = active_bridge
            u = (g - w0) / max(1, (w1 - w0))
            blend_alpha = smoothstep(u)

            # Outgoing frame from scene A (avoid Scene 1's outgoing dark fade at frames 234..238)
            loc_a = g - boundaries[s_a][1]
            if s_a == 0:
                if loc_a <= 233:
                    img_a = load_scene_frame(0, loc_a)
                else:
                    # Keep Scene 1 bright at bridge handoff instead of dipping to black
                    img_a = load_scene_frame(0, 233)
            else:
                if g < cut:
                    img_a = load_scene_frame(s_a, loc_a)
                else:
                    img_a = load_scene_frame(s_a, SCENES[s_a][2] - 1)

            # Incoming frame from scene B (avoid Scene 5's incoming dark fade at frames 0..4)
            loc_b = g - boundaries[s_b][1]
            if s_b == 4:
                if loc_b >= 5:
                    img_b = load_scene_frame(4, loc_b)
                else:
                    # Blend from un-darkened frame 5 so Scene 5 enters smoothly from Scene 4's warm horizon
                    img_b = load_scene_frame(4, 5)
            else:
                if g >= cut:
                    img_b = load_scene_frame(s_b, loc_b)
                else:
                    img_b = load_scene_frame(s_b, 0)

            # Smooth YCA Star-Path transition:
            # - Bridge 3 (city -> city) keeps continuous night-city stage via direct smooth blend
            #   (now that Scene 3 & 4 lower-third captions properly alpha-fade to/from 0).
            # - Bridges 1, 2, 4 gently cross-dip through luminous YCA navy (~82%) over the middle
            #   frames so outgoing captions/artwork never double-expose over incoming faces/photos.
            if cut == 977:
                comp = Image.blend(img_a, img_b, blend_alpha)
            else:
                navy_bg = Image.new("RGBA", (W, H), (4, 14, 32, 255))
                if u <= 0.5:
                    t_out = smoothstep(u / 0.5)
                    comp = Image.blend(img_a, navy_bg, 0.85 * t_out)
                else:
                    t_in = smoothstep((u - 0.5) / 0.5)
                    comp = Image.blend(navy_bg, img_b, 0.15 + 0.85 * t_in)
            comp.alpha_composite(ov_fn(u))
        else:
            # Normal frame within its scene
            s_idx = next(j for j, (_, a, b) in enumerate(boundaries) if a <= g < b)
            loc = g - boundaries[s_idx][1]
            comp = load_scene_frame(s_idx, loc)

            # Scene 5 exit star settle/dim (frames 1598..1650)
            if g >= 1598:
                u_exit = (g - 1598) / (1650 - 1598)
                fade_out = 1.0 - smoothstep((g - 1642) / 8.0) if g >= 1642 else 1.0
                comp.alpha_composite(scene5_exit_overlay(u_exit, fade_out))

        comp.convert("RGB").save(OUT_DIR / f"frame_{g:04d}.jpg", quality=94)

    # Generate Star-Path transitions inspection sheet (4 frames per bridge + Scene 5 exit)
    cw, ch, gap, pad = 420, 236, 14, 22
    rows_spec = [
        ("Bridge 1 (Scene 1 -> 2)", [233, 237, 240, 244]),
        ("Bridge 2 (Scene 2 -> 3)", [559, 563, 566, 570]),
        ("Bridge 3 (Scene 3 -> 4)", [971, 975, 978, 982]),
        ("Bridge 4 (Scene 4 -> 5)", [1264, 1268, 1271, 1275]),
        ("Scene 5 Exit Star Dim", [1600, 1618, 1636, 1648]),
    ]
    sheet_w = pad * 2 + 4 * cw + 3 * gap
    sheet_h = pad * 2 + len(rows_spec) * (ch + 44)
    sheet = Image.new("RGB", (sheet_w, sheet_h), (4, 12, 26))
    sd = ImageDraw.Draw(sheet)
    sf = ImageFont.truetype(str(FONT_DIR / "Montserrat-500.ttf"), 17)

    for r_idx, (label, fnums) in enumerate(rows_spec):
        y0 = pad + r_idx * (ch + 44)
        sd.text((pad, y0), label, font=sf, fill=GOLD_MID)
        for c_idx, fn in enumerate(fnums):
            x0 = pad + c_idx * (cw + gap)
            thumb = Image.open(OUT_DIR / f"frame_{fn:04d}.jpg").convert("RGB").resize((cw, ch), Image.Resampling.LANCZOS)
            sheet.paste(thumb, (x0, y0 + 22))
            sd.text((x0 + 6, y0 + 24 + ch - 22), f"f{fn:04d} ({fn/FPS:.2f}s)", font=sf, fill=(248, 241, 223))

    trans_sheet_path = PREVIEWS / "phase2_star_path_transitions_contact_sheet.jpg"
    sheet.save(trans_sheet_path, quality=94)

    # Generate complete overview contact sheet (15 frames across all 5 scenes)
    ov_frames = [20, 120, 237, 250, 390, 563, 595, 760, 975, 1015, 1180, 1268, 1310, 1520, 1630]
    cols = 3
    rows = math.ceil(len(ov_frames) / cols)
    ocw, och = 480, 270
    osheet = Image.new("RGB", (pad * 2 + cols * ocw + (cols - 1) * gap, pad * 2 + rows * (och + 30)), (4, 12, 26))
    od = ImageDraw.Draw(osheet)
    for k, fn in enumerate(ov_frames):
        x0 = pad + (k % cols) * (ocw + gap)
        y0 = pad + (k // cols) * (och + 30)
        thumb = Image.open(OUT_DIR / f"frame_{fn:04d}.jpg").convert("RGB").resize((ocw, och), Image.Resampling.LANCZOS)
        osheet.paste(thumb, (x0, y0))
        od.text((x0, y0 + och + 4), f"Frame {fn:04d} ({fn/FPS:.2f} s)", font=sf, fill=GOLD_MID)
    ov_sheet_path = PREVIEWS / "phase2_complete_contact_sheet.jpg"
    osheet.save(ov_sheet_path, quality=94)

    print(f"Assembled {TOTAL_FRAMES} frames -> {OUT_DIR}")
    print(f"Transition sheet -> {trans_sheet_path}")
    print(f"Overview sheet -> {ov_sheet_path}")


if __name__ == "__main__":
    main()
