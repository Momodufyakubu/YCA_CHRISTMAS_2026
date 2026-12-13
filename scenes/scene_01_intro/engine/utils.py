"""Small, dependency-free helpers used by the Scene 01 renderer."""
from __future__ import annotations

import math
import shutil
import subprocess
from pathlib import Path
from typing import Iterable, Sequence

from PIL import Image, ImageChops, ImageDraw, ImageFont


# ---------------------------------------------------------------------------
# Timing / easing
# ---------------------------------------------------------------------------
def clamp(value: float, low: float = 0.0, high: float = 1.0) -> float:
    return low if value < low else high if value > high else value


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


def smoothstep(edge0: float, edge1: float, x: float) -> float:
    if edge0 == edge1:
        return 0.0 if x < edge0 else 1.0
    t = clamp((x - edge0) / (edge1 - edge0))
    return t * t * (3.0 - 2.0 * t)


def ease_out_cubic(t: float) -> float:
    t = clamp(t)
    return 1.0 - (1.0 - t) ** 3


def ease_in_out_cubic(t: float) -> float:
    t = clamp(t)
    return 4.0 * t * t * t if t < 0.5 else 1.0 - (-2.0 * t + 2.0) ** 3 / 2.0


def pulse(t: float, speed: float, phase: float = 0.0) -> float:
    """A 0..1 sine pulse."""
    return 0.5 + 0.5 * math.sin(t * math.tau * speed + phase)


# ---------------------------------------------------------------------------
# SVG rasterisation
# ---------------------------------------------------------------------------
def rasterize_svg(svg: Path, out: Path, width: int, height: int, force: bool = False) -> Path:
    """Rasterise an SVG with rsvg-convert, reusing a fresh cache file."""
    svg = Path(svg)
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    if (
        not force
        and out.exists()
        and out.stat().st_mtime >= svg.stat().st_mtime
        and out.stat().st_size > 0
    ):
        return out

    tool = shutil.which("rsvg-convert")
    if tool is None:
        raise RuntimeError("rsvg-convert is required to rasterise the Scene 01 SVG artwork.")
    cmd = [tool, "-w", str(width), "-h", str(height), str(svg), "-o", str(out)]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"rsvg-convert failed for {svg}:\n{result.stderr.strip()}")
    return out


# ---------------------------------------------------------------------------
# Typography
# ---------------------------------------------------------------------------
def load_font(path: Path, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(path), size)


def tracked_width(text: str, font: ImageFont.FreeTypeFont, tracking: float) -> float:
    if not text:
        return 0.0
    return sum(font.getlength(ch) for ch in text) + tracking * (len(text) - 1)


def vertical_gradient(size: tuple[int, int], stops: Sequence[tuple[float, tuple[int, int, int]]]) -> Image.Image:
    """A vertical RGB gradient. Stops are (position 0..1, rgb)."""
    w, h = size
    image = Image.new("RGB", (w, h))
    draw = ImageDraw.Draw(image)
    stops = sorted(stops, key=lambda item: item[0])
    for y in range(h):
        p = y / max(1, h - 1)
        left = stops[0]
        right = stops[-1]
        for i in range(len(stops) - 1):
            if stops[i][0] <= p <= stops[i + 1][0]:
                left, right = stops[i], stops[i + 1]
                break
        span = max(1e-6, right[0] - left[0])
        local = clamp((p - left[0]) / span)
        colour = tuple(int(round(lerp(left[1][c], right[1][c], local))) for c in range(3))
        draw.line((0, y, w, y), fill=colour)
    return image


def text_mask(
    text: str,
    font: ImageFont.FreeTypeFont,
    tracking: float,
    pad: int = 24,
) -> tuple[Image.Image, int]:
    """Render text to an L mask with manual tracking. Returns (mask, baseline)."""
    ascent, descent = font.getmetrics()
    width = int(math.ceil(tracked_width(text, font, tracking))) + pad * 2
    height = ascent + descent + pad * 2 + int(font.size * 0.18)
    mask = Image.new("L", (width, height), 0)
    draw = ImageDraw.Draw(mask)
    x = float(pad)
    baseline = pad + ascent
    for ch in text:
        draw.text((x, baseline), ch, font=font, fill=255, anchor="ls")
        x += font.getlength(ch) + tracking
    return mask, baseline


def layer_from_mask(
    mask: Image.Image,
    fill: tuple[int, int, int] | None = None,
    gradient: Sequence[tuple[float, tuple[int, int, int]]] | None = None,
) -> Image.Image:
    """Turn an L mask into an RGBA layer using a solid colour or gradient."""
    if gradient is None:
        colour = fill or (255, 255, 255)
        layer = Image.new("RGBA", mask.size, (*colour, 0))
        layer.putalpha(mask)
        return layer
    grad = vertical_gradient(mask.size, gradient)
    transparent = Image.new("RGBA", mask.size, (0, 0, 0, 0))
    return Image.composite(grad.convert("RGBA"), transparent, mask)


def scaled_alpha(image: Image.Image, factor: float) -> Image.Image:
    factor = clamp(factor)
    if factor >= 0.999:
        return image
    result = image.copy()
    result.putalpha(image.getchannel("A").point(lambda v: int(v * factor)))
    return result


def paste_alpha(base: Image.Image, sprite: Image.Image, xy: tuple[int, int], opacity: float = 1.0) -> None:
    """Alpha-paste a sprite at integer coordinates; base may be RGB or RGBA."""
    if opacity <= 0.001:
        return
    sprite = scaled_alpha(sprite, opacity) if opacity < 0.999 else sprite
    base.paste(sprite, (int(round(xy[0])), int(round(xy[1]))), sprite)


def paste_centered(base: Image.Image, sprite: Image.Image, center: tuple[float, float], size: int, opacity: float = 1.0) -> None:
    if size <= 0 or opacity <= 0.001:
        return
    if sprite.size != (size, size):
        sprite = sprite.resize((size, size), Image.LANCZOS)
    x = int(round(center[0] - size / 2))
    y = int(round(center[1] - size / 2))
    paste_alpha(base, sprite, (x, y), opacity)


def screen_sprite(
    base: Image.Image,
    sprite: Image.Image,
    center: tuple[float, float],
    size: int,
    opacity: float = 1.0,
) -> None:
    """Additive-screen a transparent sprite over a cropped region of base.

    ``size`` is the target width. Square sprites stay square, while
    non-square sprites (for example the horizontal lens flare) keep their
    authored aspect ratio instead of being stretched into a square veil.
    """
    if size <= 0 or opacity <= 0.001:
        return
    target_w = int(size)
    target_h = max(1, int(round(size * sprite.height / max(1, sprite.width))))
    if sprite.size != (target_w, target_h):
        sprite = sprite.resize((target_w, target_h), Image.LANCZOS)
    x = int(round(center[0] - target_w / 2))
    y = int(round(center[1] - target_h / 2))
    box = (x, y, x + target_w, y + target_h)
    if box[0] < 0 or box[1] < 0 or box[2] > base.width or box[3] > base.height:
        # Keep the fast path for all normal scene elements; clip only if needed.
        region = base.crop((max(0, box[0]), max(0, box[1]), min(base.width, box[2]), min(base.height, box[3])))
        sx = max(0, -box[0])
        sy = max(0, -box[1])
        sprite = sprite.crop((sx, sy, sx + region.width, sy + region.height))
        if sprite.size != region.size:
            return
        box = (max(0, box[0]), max(0, box[1]), min(base.width, box[2]), min(base.height, box[3]))
    else:
        region = base.crop(box)
    rgb = Image.new("RGB", sprite.size, (0, 0, 0))
    rgb.paste(sprite.convert("RGB"), (0, 0), sprite)
    screened = ImageChops.screen(region, rgb)
    base.paste(Image.blend(region, screened, clamp(opacity)), box)


def blit_mask(base: Image.Image, layer: Image.Image, xy: tuple[int, int], mask: Image.Image) -> None:
    """Composite an RGBA layer through an explicit mask."""
    base.paste(layer, (int(xy[0]), int(round(xy[1]))), mask)


def resize_cover(image: Image.Image, size: tuple[int, int]) -> Image.Image:
    """Resize while preserving aspect ratio and centre-cropping to size."""
    target_w, target_h = size
    src_w, src_h = image.size
    scale = max(target_w / src_w, target_h / src_h)
    new = image.resize((max(1, int(round(src_w * scale))), max(1, int(round(src_h * scale)))), Image.LANCZOS)
    left = (new.width - target_w) // 2
    top = (new.height - target_h) // 2
    return new.crop((left, top, left + target_w, top + target_h))


def horizontal_feather_mask(width: int, height: int, reveal: float, feather: float = 80.0) -> Image.Image:
    """A left-to-right reveal mask with a soft leading edge."""
    reveal = clamp(reveal)
    edge = reveal * (width + feather) - feather
    row = Image.new("L", (width, 1), 0)
    pixels = row.load()
    for x in range(width):
        if x <= edge:
            pixels[x, 0] = 255
        elif x >= edge + feather:
            pixels[x, 0] = 0
        else:
            t = 1.0 - (x - edge) / feather
            pixels[x, 0] = int(255 * (t * t * (3.0 - 2.0 * t)))
    return row.resize((width, height), Image.NEAREST)


def percent_alpha(mask: Image.Image, factor: float) -> Image.Image:
    factor = clamp(factor)
    return mask.point(lambda v: int(v * factor))


def ensure_dirs(*paths: Path) -> None:
    for path in paths:
        path.mkdir(parents=True, exist_ok=True)


def odd(value: int) -> int:
    return value if value % 2 else value + 1
