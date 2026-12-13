"""Pre-rendered procedural sprites.

Everything here is generated once at start-up.  The per-frame renderer only
scales/composites these cached assets, which keeps the Android render loop
predictable and avoids a Gaussian blur on every 1080p frame.
"""
from __future__ import annotations

import math
import random
from typing import Sequence

from PIL import Image, ImageDraw, ImageFilter


def _rgba_gradient(
    size: int,
    stops: Sequence[tuple[float, tuple[int, int, int, int]]],
    gamma: float = 1.0,
) -> Image.Image:
    """A radial RGBA gradient. stops are (radius 0..1, rgba)."""
    stops = sorted(stops, key=lambda item: item[0])
    image = Image.new("RGBA", (size, size))
    pixels = image.load()
    c = (size - 1) / 2.0
    for y in range(size):
        dy = (y - c) / c
        for x in range(size):
            dx = (x - c) / c
            d = min(1.0, math.hypot(dx, dy))
            left = stops[0]
            right = stops[-1]
            for i in range(len(stops) - 1):
                if stops[i][0] <= d <= stops[i + 1][0]:
                    left, right = stops[i], stops[i + 1]
                    break
            span = max(1e-6, right[0] - left[0])
            local = min(1.0, max(0.0, (d - left[0]) / span))
            local = local ** gamma
            rgba = tuple(int(round(left[1][k] + (right[1][k] - left[1][k]) * local)) for k in range(4))
            pixels[x, y] = rgba
    return image


def soft_snow(size: int = 32, warmth: float = 0.0) -> Image.Image:
    size = max(8, size)
    edge = (196 + int(30 * warmth), 220 + int(20 * warmth), 255, 0)
    core = (255, 255, 255, 235)
    mid = (236 + int(10 * warmth), 245, 255, 165)
    return _rgba_gradient(size, [(0.0, core), (0.28, mid), (0.70, edge), (1.0, (180, 210, 255, 0))], 1.6)


def snow_crystal(size: int = 72) -> Image.Image:
    scale = 3
    s = size * scale
    image = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    c = s / 2
    arm = s * 0.42
    colour = (238, 247, 255, 210)
    for i in range(6):
        a = math.radians(i * 60)
        x = c + math.cos(a) * arm
        y = c + math.sin(a) * arm
        draw.line((c, c, x, y), fill=colour, width=max(2, int(s * 0.012)))
        for f in (0.48, 0.70):
            bx, by = c + math.cos(a) * arm * f, c + math.sin(a) * arm * f
            for side in (-1, 1):
                ba = a + side * math.radians(42)
                draw.line((bx, by, bx + math.cos(ba) * arm * 0.22, by + math.sin(ba) * arm * 0.22), fill=colour, width=max(1, int(s * 0.008)))
    image = image.filter(ImageFilter.GaussianBlur(scale * 0.7))
    return image.resize((size, size), Image.LANCZOS)


def gold_bokeh(size: int = 64) -> Image.Image:
    return _rgba_gradient(
        max(8, size),
        [
            (0.0, (255, 252, 235, 235)),
            (0.18, (255, 226, 154, 190)),
            (0.48, (235, 176, 74, 95)),
            (0.80, (190, 125, 35, 22)),
            (1.0, (160, 100, 24, 0)),
        ],
        1.8,
    )


def gold_spark(size: int = 64) -> Image.Image:
    scale = 3
    s = size * scale
    image = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    c = s / 2
    r = s * 0.42
    inner = r * 0.16
    points = []
    for i in range(8):
        a = -math.pi / 2 + i * math.pi / 4
        radius = r if i % 2 == 0 else inner
        points.append((c + math.cos(a) * radius, c + math.sin(a) * radius))
    draw.polygon(points, fill=(255, 240, 195, 235))
    image = image.filter(ImageFilter.GaussianBlur(scale * 0.55))
    # A small, bright core.
    draw = ImageDraw.Draw(image)
    draw.ellipse((c - s * 0.035, c - s * 0.035, c + s * 0.035, c + s * 0.035), fill=(255, 255, 248, 255))
    return image.resize((size, size), Image.LANCZOS)


def twinkle(size: int = 48, warm: bool = False) -> Image.Image:
    scale = 3
    s = size * scale
    image = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    c = s / 2
    colour = (255, 228, 164, 225) if warm else (218, 235, 255, 225)
    arm = s * 0.40
    draw.polygon(
        [
            (c, c - arm), (c + arm * 0.10, c - arm * 0.08),
            (c + arm, c), (c + arm * 0.10, c + arm * 0.08),
            (c, c + arm), (c - arm * 0.10, c + arm * 0.08),
            (c - arm, c), (c - arm * 0.10, c - arm * 0.08),
        ],
        fill=colour,
    )
    image = image.filter(ImageFilter.GaussianBlur(scale * 0.65))
    return image.resize((size, size), Image.LANCZOS)


def radial_glow(size: int = 512, colour: tuple[int, int, int] = (246, 197, 103), core: float = 0.55) -> Image.Image:
    return _rgba_gradient(
        size,
        [
            (0.0, (*colour, int(210 * core))),
            (0.25, (*colour, int(120 * core))),
            (0.58, (*colour, int(36 * core))),
            (1.0, (*colour, 0)),
        ],
        1.55,
    )


def medallion_shadow(size: int = 512) -> Image.Image:
    image = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    m = size * 0.13
    draw.ellipse((m, m, size - m, size - m), fill=(0, 0, 0, 150))
    return image.filter(ImageFilter.GaussianBlur(size * 0.055))


def horizontal_flare(size: int = 1024) -> Image.Image:
    """A thin anamorphic lens streak with a soft vertical falloff.

    The alpha is built per pixel rather than with full-height columns so the
    flare reads as light rather than a rectangular band when it is screened
    over the sky.
    """
    w = max(64, size)
    h = max(24, size // 22)
    image = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    pixels = image.load()
    mid_y = (h - 1) / 2.0
    half_h = max(1.0, mid_y)
    for y in range(h):
        dy = (y - mid_y) / half_h
        broad_y = math.exp(-0.5 * (dy / 0.24) ** 2)
        core_y = math.exp(-0.5 * (dy / 0.075) ** 2)
        for x in range(w):
            p = x / max(1, w - 1)
            d = abs(p - 0.5) * 2.0
            broad_x = max(0.0, 1.0 - d) ** 2.4
            core_x = max(0.0, 1.0 - d) ** 6.5
            a = 158.0 * broad_x * broad_y + 232.0 * core_x * core_y
            if a < 1.0:
                continue
            colour = (
                int(round(238 + 17 * core_x)),
                int(round(222 + 26 * core_x)),
                int(round(178 + 65 * core_x)),
                min(255, int(round(a))),
            )
            pixels[x, y] = colour
    return image


def build_sprites() -> dict[str, object]:
    rng = random.Random(2026)
    return {
        "snow_far": [soft_snow(18, 0.0), soft_snow(24, 0.0), soft_snow(30, 0.05)],
        "snow_mid": [soft_snow(40, 0.0), soft_snow(52, 0.05), soft_snow(64, 0.08)],
        "snow_near": [soft_snow(96, 0.0), soft_snow(116, 0.05), soft_snow(136, 0.08)],
        "crystals": [snow_crystal(72), snow_crystal(92), snow_crystal(116)],
        "gold_bokeh": [gold_bokeh(28), gold_bokeh(40), gold_bokeh(56), gold_bokeh(76), gold_bokeh(104)],
        "gold_spark": [gold_spark(36), gold_spark(52), gold_spark(72)],
        "twinkle_cool": [twinkle(36), twinkle(52)],
        "twinkle_warm": [twinkle(36, warm=True), twinkle(52, warm=True)],
        "star_glow": radial_glow(640, (248, 198, 105), 0.65),
        "medallion_glow": radial_glow(512, (255, 224, 166), 0.54),
        "shadow": medallion_shadow(512),
        "flare": horizontal_flare(1024),
        "rng": rng,
    }
