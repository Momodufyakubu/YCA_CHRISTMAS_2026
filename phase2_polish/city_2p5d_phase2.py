"""Upgraded 2.5D city layer with Z-dolly camera zoom and horizon warmth for Phase 2."""
from PIL import Image, ImageDraw
import math

W, H = 1920, 1080

TOWERS = [
    (-58, 176, 412, 0), (93, 134, 298, 1), (235, 148, 384, 0), (397, 118, 263, 2),
    (525, 160, 329, 1), (688, 112, 222, 3), (812, 132, 278, 2), (1010, 122, 251, 2),
    (1137, 161, 342, 1), (1310, 116, 240, 3), (1441, 151, 380, 0), (1605, 121, 277, 2),
    (1737, 162, 427, 0), (1903, 139, 321, 1), (2040, 157, 386, 0),
]
FACADE = [(8, 27, 51), (10, 37, 66), (12, 43, 74), (8, 31, 58)]


def _tower(d: ImageDraw.ImageDraw, x: float, w: float, h: float, depth: int, t: float, idx: int,
           vp: tuple[float, float], cam_zoom: float) -> None:
    # Project tower position & scale radially from vanishing point to simulate Z-dolly
    z_scale = 1.0 + (cam_zoom - 1.0) * (1.25 - depth * 0.18)
    cx0 = x + w * 0.5
    cx = vp[0] + (cx0 - vp[0]) * z_scale + math.sin(t * 0.19 + idx * 1.37) * (2 + depth * 1.4)
    w_s = w * z_scale
    h_s = h * z_scale
    x_s = cx - w_s * 0.5
    base = vp[1] + (577 - depth * 5 - vp[1]) * z_scale
    top = base - h_s
    if x_s + w_s < -80 or x_s > W + 80:
        return

    side = max(14, int(w_s * 0.13))
    c = FACADE[(idx + depth) % len(FACADE)]
    sidecol = tuple(max(0, int(v * 0.55)) for v in c) + (215,)
    front = tuple(min(255, int(v * 1.15)) for v in c) + (228,)
    d.polygon([(x_s, top + 10), (x_s + w_s, top), (x_s + w_s + side, top + 15), (x_s + side, top + 27)], fill=(38, 75, 108, 170))
    d.polygon([(x_s + w_s, top), (x_s + w_s + side, top + 15), (x_s + w_s + side, base + 8), (x_s + w_s, base)], fill=sidecol)
    d.polygon([(x_s, top + 10), (x_s + w_s, top), (x_s + w_s, base), (x_s, base + 8)], fill=front, outline=(83, 139, 184, 100))
    d.line((x_s + 5, top + 18, x_s + 5, base - 5), fill=(144, 194, 222, 70), width=2)
    d.line((x_s + w_s - 5, top + 7, x_s + w_s - 5, base - 5), fill=(226, 190, 114, 85 if idx % 3 == 0 else 36), width=2)
    d.line((x_s - 4, top + 11, x_s + w_s + 4, top + 2), fill=(173, 203, 222, 95), width=2)

    if idx % 3 == 1:
        d.rectangle((x_s + w_s * 0.38, top - 15, x_s + w_s * 0.63, top + 3), fill=(8, 27, 48, 225), outline=(121, 168, 198, 85), width=1)
        d.line((x_s + w_s * 0.5, top - 15, x_s + w_s * 0.5, top - 31), fill=(226, 190, 114, 115), width=2)

    cols = max(3, int(w_s / 24))
    rows = max(5, int(h_s / 30))
    gap = w_s / (cols + 1)
    for row in range(rows):
        yy = top + 30 + row * max(15, (h_s - 46) / rows)
        if yy > base - 13:
            continue
        for col in range(cols):
            xx = x_s + gap * (col + 1)
            winw = max(3, int(min(8, gap * 0.43)))
            winh = max(5, int(min(13, h_s / rows * 0.39)))
            lit = (row * 7 + col * 11 + idx * 5) % 17 in (0, 4, 9)
            breath = 0.82 + 0.18 * math.sin(t * 0.42 + row * 0.3 + col * 0.51 + idx)
            if lit:
                color = (226, 190, 114, int(56 * breath)) if (row + col + idx) % 3 else (151, 203, 232, int(61 * breath))
            else:
                color = (70, 125, 166, 36)
            d.rectangle((int(xx), int(yy), int(xx + winw), int(yy + winh)), fill=color)


def _car(d: ImageDraw.ImageDraw, cx: float, y: float, s: float, direction: int, color: tuple[int, int, int]) -> None:
    w = max(12, 92 * s)
    h = max(8, 50 * s)
    x0 = cx - w / 2
    y0 = y - h / 2
    d.ellipse((x0 - w * 0.12, y0 + h * 0.60, x0 + w * 1.12, y0 + h * 1.08), fill=(0, 5, 15, int(95 + 65 * s)))
    body = tuple(int(c * 0.68) for c in color) + (244,)
    top = tuple(min(255, int(c * 1.12)) for c in color) + (250,)
    pts = [(cx - w * 0.34, y0), (cx + w * 0.34, y0), (cx + w * 0.50, y0 + h * 0.78), (cx + w * 0.39, y0 + h), (cx - w * 0.39, y0 + h), (cx - w * 0.50, y0 + h * 0.78)]
    if direction < 0:
        pts = [(x, 2 * y0 + h - yy) for x, yy in pts]
    d.polygon(pts, fill=body, outline=(180, 204, 216, 145))
    roof = [(cx - w * 0.27, y0 + h * 0.20), (cx + w * 0.27, y0 + h * 0.20), (cx + w * 0.34, y0 + h * 0.63), (cx - w * 0.34, y0 + h * 0.63)]
    if direction < 0:
        roof = [(x, 2 * y0 + h - yy) for x, yy in roof]
    d.polygon(roof, fill=top, outline=(196, 220, 229, 125))
    d.polygon([(cx - w * 0.235, y0 + h * 0.25), (cx + w * 0.235, y0 + h * 0.25), (cx + w * 0.28, y0 + h * 0.49), (cx - w * 0.28, y0 + h * 0.49)], fill=(7, 24, 43, 235))
    if direction < 0:
        yy = y0 + h * 0.83
        d.ellipse((cx - w * 0.40, yy, cx - w * 0.26, yy + h * 0.12), fill=(231, 91, 82, 225))
        d.ellipse((cx + w * 0.26, yy, cx + w * 0.40, yy + h * 0.12), fill=(231, 91, 82, 225))
    else:
        yy = y0 + h * 0.80
        d.ellipse((cx - w * 0.43, yy, cx - w * 0.28, yy + h * 0.12), fill=(255, 224, 157, 245))
        d.ellipse((cx + w * 0.28, yy, cx + w * 0.43, yy + h * 0.12), fill=(255, 224, 157, 245))


def draw_city(im: Image.Image, t: float, kind: str = "future", cam_zoom: float = 1.0,
              vp_shift: tuple[float, float] = (0.0, 0.0), horizon_warmth: float = 0.0) -> Image.Image:
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer, "RGBA")
    vp = (960.0 + vp_shift[0], 505.0 + vp_shift[1])

    # Atmospheric horizon bloom (cool blue for security, progressively warming gold for future)
    if horizon_warmth > 0:
        d.ellipse((540, 220, 1380, 680), fill=(235, 182, 96, int(18 + 38 * horizon_warmth)))
    else:
        d.ellipse((620, 270, 1300, 655), fill=(62, 128, 181, 22))

    for idx, (x, w, h, depth) in enumerate(TOWERS):
        _tower(d, x, w, h, depth, t, idx, vp, cam_zoom)

    road = (5, 19, 39, 225) if kind == "security" else (7, 22, 41, 223)
    d.polygon([(vp[0] - 18 * cam_zoom, vp[1]), (vp[0] + 18 * cam_zoom, vp[1]), (W + 95, 825), (-95, 825)], fill=road)
    for endx, col in [(270, (106, 169, 210, 75)), (640, (226, 190, 114, 75)), (1280, (226, 190, 114, 75)), (1650, (106, 169, 210, 75))]:
        d.line((vp[0], vp[1] + 2, endx, 822), fill=col, width=2)

    speed_mult = 1.0 if kind == "security" else 1.25
    for lane in (-1, 0, 1):
        for k in range(5):
            p = (k * 0.23 + (t * 0.17 * speed_mult) + (0.09 if lane else 0)) % 1.0
            y = vp[1] + (p * p) * 307
            lane_end = vp[0] + lane * 520 * cam_zoom
            x = vp[0] + (lane_end - vp[0]) * (p ** 1.05)
            ww = 2 + int(p * 7)
            hh = 3 + int(p * 18)
            col = (226, 190, 114, int(31 + 48 * p)) if (k + lane) % 2 == 0 else (138, 190, 225, int(22 + 35 * p))
            d.polygon([(x - ww, y), (x + ww, y), (x + ww * 1.45, y + hh), (x - ww * 1.45, y + hh)], fill=col)

    traffic = [
        (0.04, 0.20, 1, (37, 112, 161)),
        (0.38, -0.54, -1, (115, 77, 42)),
        (0.71, 0.53, 1, (31, 91, 120)),
        (0.89, -0.14, -1, (92, 66, 39)),
        (0.53, 0.04, 1, (130, 83, 46)),
    ]
    for offset, lane, direction, color in traffic:
        p = (offset + t * 0.13 * speed_mult) % 1.0 if direction > 0 else (offset - t * 0.115 * speed_mult) % 1.0
        y = vp[1] + (p * p) * 298
        spread = (90 + 640 * p) * (0.95 + 0.08 * cam_zoom)
        x = vp[0] + lane * spread
        scale = (0.12 + 0.88 * (p * p)) * (0.95 + 0.05 * cam_zoom)
        col = tuple(int(c * (0.55 + 0.45 * p)) for c in color)
        _car(d, x, y, scale, direction, col)

    return Image.alpha_composite(im.convert("RGBA"), layer)
