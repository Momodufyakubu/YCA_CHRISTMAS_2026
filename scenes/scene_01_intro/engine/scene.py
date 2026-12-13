"""Frame renderer for Scene 01: A Season of Joy (review candidate v2)."""
from __future__ import annotations

import math
import random
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

from . import config as C
from .sprites import build_sprites
from .utils import (
    clamp,
    ease_in_out_cubic,
    ease_out_cubic,
    ensure_dirs,
    horizontal_feather_mask,
    layer_from_mask,
    load_font,
    paste_alpha,
    paste_centered,
    pulse,
    rasterize_svg,
    scaled_alpha,
    screen_sprite,
    smoothstep,
    text_mask,
    tracked_width,
)


@dataclass
class TextBox:
    layer: Image.Image
    mask: Image.Image
    bbox: tuple[int, int, int, int]
    shadow: Image.Image | None = None
    glow: Image.Image | None = None

    @property
    def width(self) -> int:
        return self.layer.width

    @property
    def height(self) -> int:
        return self.layer.height

    def center_position(self, center: tuple[float, float]) -> tuple[int, int]:
        x0, y0, x1, y1 = self.bbox
        return (
            int(round(center[0] - (x0 + x1) / 2)),
            int(round(center[1] - (y0 + y1) / 2)),
        )

    def baseline_position(self, x: float, baseline: float) -> tuple[int, int]:
        x0, y0, x1, y1 = self.bbox
        return int(round(x - x0)), int(round(baseline - y1))


@dataclass
class Snowflake:
    x: float
    y: float
    radius: float
    speed: float
    sway: float
    phase: float
    twinkle_speed: float
    alpha: float
    sprite: int = 0


@dataclass
class GoldParticle:
    x: float
    y: float
    size: float
    speed: float
    drift: float
    phase: float
    twinkle_speed: float
    alpha: float
    kind: str


class Scene01:
    """A deterministic 12-second, 1920x1080, 30 fps scene."""

    def __init__(self, force_assets: bool = False) -> None:
        ensure_dirs(C.BUILD, C.FRAMES, C.EXPORTS_MP4, C.EXPORTS_PREVIEWS, C.LOGS)
        rasterize_svg(C.BACKGROUND_SVG, C.BACKGROUND_PNG, 2304, 1296, force=force_assets)
        rasterize_svg(C.STAR_SVG, C.STAR_PNG, 1600, 1600, force=force_assets)
        rasterize_svg(C.MEDALLION_SVG, C.MEDALLION_PNG, 1024, 1024, force=force_assets)

        self.background = Image.open(C.BACKGROUND_PNG).convert("RGB")
        self.star = Image.open(C.STAR_PNG).convert("RGBA")
        self.medallion = Image.open(C.MEDALLION_PNG).convert("RGBA")
        self.sprites = build_sprites()

        self.font_title = load_font(C.FONT_TITLE, C.TITLE_SIZE)
        self.font_subtitle = load_font(C.FONT_SUBTITLE, C.SUBTITLE_SIZE)
        self.font_eyebrow = load_font(C.FONT_BRAND_BOLD, C.EYEBROW_SIZE)
        self.font_brand = load_font(C.FONT_BRAND, C.BRAND_SIZE)
        self.font_brand_sub = load_font(C.FONT_BRAND, C.BRAND_SUB_SIZE)
        self.font_corner = load_font(C.FONT_BRAND, C.CORNER_BRAND_SIZE)

        self.title = self._make_text(
            C.TITLE_TEXT,
            self.font_title,
            C.TITLE_TRACKING,
            gradient=[
                (0.00, (255, 253, 241)),
                (0.34, (255, 236, 187)),
                (0.68, (236, 197, 118)),
                (1.00, (201, 151, 69)),
            ],
            glow=True,
        )
        self.subtitle = self._make_text(
            C.SUBTITLE_TEXT,
            self.font_subtitle,
            C.SUBTITLE_TRACKING,
            fill=(231, 199, 124),
        )
        self.eyebrow = self._make_text(
            C.EYEBROW_TEXT,
            self.font_eyebrow,
            C.EYEBROW_TRACKING,
            fill=(214, 176, 102),
        )
        self.brand = self._make_text(
            C.BRAND_TEXT,
            self.font_brand,
            C.BRAND_TRACKING,
            fill=(248, 241, 223),
        )
        self.brand_sub = self._make_text(
            C.BRAND_SUB,
            self.font_brand_sub,
            C.BRAND_SUB_TRACKING,
            fill=(220, 183, 105),
        )
        self.corner_brand = self._make_text(
            C.BRAND_TEXT,
            self.font_corner,
            C.CORNER_BRAND_TRACKING,
            fill=(248, 241, 223),
        )

        self._build_weather()
        self._build_noise()
        self._build_star_sparks()

        self.near_snow = []
        for sprite in list(self.sprites["snow_near"]) + list(self.sprites["crystals"]):
            for factor in (0.52, 0.72, 0.92):
                self.near_snow.append(scaled_alpha(sprite, factor))

    # ------------------------------------------------------------------
    # Asset construction
    # ------------------------------------------------------------------
    def _make_text(
        self,
        text: str,
        font: ImageFont.FreeTypeFont,
        tracking: float,
        fill: tuple[int, int, int] | None = None,
        gradient: list[tuple[float, tuple[int, int, int]]] | None = None,
        glow: bool = False,
    ) -> TextBox:
        mask, _ = text_mask(text, font, tracking, pad=28)
        layer = layer_from_mask(mask, fill=fill, gradient=gradient)
        bbox = mask.getbbox()
        if bbox is None:
            raise ValueError(f"Empty text layer for {text!r}")

        shadow_mask = mask.filter(ImageFilter.GaussianBlur(6))
        shadow = Image.new("RGBA", mask.size, (0, 0, 0, 0))
        shadow.putalpha(shadow_mask.point(lambda v: int(v * 0.46)))

        glow_layer = None
        if glow:
            glow_mask = mask.filter(ImageFilter.GaussianBlur(19))
            glow_layer = Image.new("RGBA", mask.size, (238, 187, 90, 0))
            glow_layer.putalpha(glow_mask.point(lambda v: int(v * 0.42)))

        return TextBox(layer=layer, mask=mask, bbox=bbox, shadow=shadow, glow=glow_layer)

    def _build_weather(self) -> None:
        rng = random.Random(C.SEED)

        self.snow_far: list[Snowflake] = []
        for _ in range(235):
            self.snow_far.append(
                Snowflake(
                    x=rng.uniform(-40, C.W + 40),
                    y=rng.uniform(-40, C.H + 40),
                    radius=rng.uniform(0.55, 1.55),
                    speed=rng.uniform(11, 29),
                    sway=rng.uniform(4, 12),
                    phase=rng.uniform(0, math.tau),
                    twinkle_speed=rng.uniform(0.18, 0.70),
                    alpha=rng.uniform(45, 95),
                )
            )

        self.snow_mid: list[Snowflake] = []
        for _ in range(145):
            self.snow_mid.append(
                Snowflake(
                    x=rng.uniform(-40, C.W + 40),
                    y=rng.uniform(-40, C.H + 40),
                    radius=rng.uniform(1.4, 3.1),
                    speed=rng.uniform(27, 59),
                    sway=rng.uniform(8, 21),
                    phase=rng.uniform(0, math.tau),
                    twinkle_speed=rng.uniform(0.15, 0.55),
                    alpha=rng.uniform(90, 155),
                )
            )

        self.snow_opt: list[Snowflake] = []
        for _ in range(58):
            self.snow_opt.append(
                Snowflake(
                    x=rng.uniform(-80, C.W + 80),
                    y=rng.uniform(-80, C.H + 80),
                    radius=rng.uniform(2.8, 6.4),
                    speed=rng.uniform(52, 105),
                    sway=rng.uniform(11, 30),
                    phase=rng.uniform(0, math.tau),
                    twinkle_speed=rng.uniform(0.10, 0.38),
                    alpha=rng.uniform(125, 205),
                    sprite=rng.randrange(18),
                )
            )

        self.gold: list[GoldParticle] = []
        for _ in range(82):
            self.gold.append(
                GoldParticle(
                    x=rng.uniform(-60, C.W + 60),
                    y=rng.uniform(-60, C.H + 60),
                    size=rng.uniform(8, 46),
                    speed=rng.uniform(2.5, 13.5),
                    drift=rng.uniform(8, 26),
                    phase=rng.uniform(0, math.tau),
                    twinkle_speed=rng.uniform(0.12, 0.52),
                    alpha=rng.uniform(82, 190),
                    kind="spark" if rng.random() < 0.18 else "bokeh",
                )
            )

        self.gold_foreground: list[GoldParticle] = []
        for _ in range(12):
            self.gold_foreground.append(
                GoldParticle(
                    x=rng.uniform(-100, C.W + 100),
                    y=rng.uniform(100, C.H),
                    size=rng.uniform(42, 118),
                    speed=rng.uniform(1.5, 5.5),
                    drift=rng.uniform(10, 30),
                    phase=rng.uniform(0, math.tau),
                    twinkle_speed=rng.uniform(0.08, 0.22),
                    alpha=rng.uniform(22, 52),
                    kind="bokeh",
                )
            )

        self.twinkles = []
        for _ in range(30):
            self.twinkles.append(
                (
                    rng.uniform(35, C.W - 35),
                    rng.uniform(30, 690),
                    rng.uniform(18, 46),
                    rng.uniform(0, math.tau),
                    rng.uniform(0.12, 0.46),
                    rng.random() < 0.25,
                )
            )

    def _build_noise(self) -> None:
        rng = random.Random(C.SEED + 11)
        self.noise_tiles: list[Image.Image] = []
        for _ in range(4):
            data = rng.randbytes(960 * 540)
            tile = Image.frombytes("L", (960, 540), data).convert("RGB")
            self.noise_tiles.append(tile)
        self.noise_black = Image.new("RGB", (C.W, C.H), (0, 0, 0))

    def _build_star_sparks(self) -> None:
        rng = random.Random(C.SEED + 27)
        self.star_sparks = []
        for i in range(11):
            angle = -math.pi * 0.92 + i * (math.pi * 1.84 / 10)
            radius = rng.uniform(155, 295)
            self.star_sparks.append(
                (
                    math.cos(angle) * radius,
                    math.sin(angle) * radius,
                    rng.uniform(10, 24),
                    rng.uniform(0, math.tau),
                    rng.uniform(0.25, 0.70),
                )
            )

    # ------------------------------------------------------------------
    # Layers
    # ------------------------------------------------------------------
    def _background(self, t: float) -> Image.Image:
        u = ease_in_out_cubic(t / C.DURATION)
        zoom = 1.018 + 0.038 * u
        cw = int(round(self.background.width / zoom))
        ch = int(round(self.background.height / zoom))
        cx = self.background.width // 2
        cy = int(round(self.background.height * 0.5 - 10 * u))
        left = max(0, min(self.background.width - cw, cx - cw // 2))
        top = max(0, min(self.background.height - ch, cy - ch // 2))
        crop = self.background.crop((left, top, left + cw, top + ch))
        return crop.resize((C.W, C.H), Image.LANCZOS)

    def _draw_twinkles(self, frame: Image.Image, t: float) -> None:
        for x, y, size, phase, speed, warm in self.twinkles:
            a = 0.08 + 0.42 * pulse(t, speed, phase)
            if a <= 0.02:
                continue
            sprite = self.sprites["twinkle_warm" if warm else "twinkle_cool"][0]
            paste_centered(frame, sprite, (x, y), int(size), a)

    def _draw_star(self, frame: Image.Image, t: float) -> None:
        reveal = smoothstep(C.BEATS.star_in_start, C.BEATS.star_in_end, t)
        if reveal <= 0:
            return
        breathe = 1.0 + 0.035 * math.sin(t * math.tau * 0.22 + 0.5)
        size = int(round(C.STAR_SIZE * (0.86 + 0.14 * ease_out_cubic(reveal)) * breathe))
        centre = (C.STAR_CENTER[0], C.STAR_CENTER[1] + 4.0 * math.sin(t * 0.8))

        # Broad atmospheric bloom, then the crisp star and flare.
        screen_sprite(frame, self.sprites["star_glow"], centre, int(size * 2.05), 0.52 * reveal)
        screen_sprite(frame, self.sprites["flare"], centre, int(size * 2.55), 0.30 * reveal)
        screen_sprite(frame, self.star, centre, size, 0.97 * reveal)

        # Ignition flash in the first second.
        flash = smoothstep(0.25, 0.52, t) * (1.0 - smoothstep(0.72, 1.55, t))
        if flash > 0.001:
            screen_sprite(frame, self.sprites["star_glow"], centre, int(size * 1.25), 0.40 * flash)

        for dx, dy, spark_size, phase, speed in self.star_sparks:
            a = (0.10 + 0.55 * pulse(t, speed, phase)) * reveal
            if a <= 0.02:
                continue
            paste_centered(
                frame,
                self.sprites["gold_spark"][1],
                (centre[0] + dx, centre[1] + dy),
                int(spark_size * (0.8 + 0.25 * pulse(t, speed, phase + 1.0))),
                a,
            )

    def _draw_snow(self, frame: Image.Image, t: float) -> None:
        overlay = Image.new("RGBA", (C.W, C.H), (0, 0, 0, 0))
        draw = ImageDraw.Draw(overlay)
        margin = 70
        wind = 10.0 + 7.0 * math.sin(t * 0.33 + 0.7)

        for flake in self.snow_far + self.snow_mid:
            y = (flake.y + flake.speed * t) % (C.H + 2 * margin) - margin
            x = (flake.x + wind * t + flake.sway * math.sin(t * 0.8 + flake.phase)) % (C.W + 2 * margin) - margin
            a = flake.alpha * (0.66 + 0.34 * pulse(t, flake.twinkle_speed, flake.phase))
            if a <= 1:
                continue
            r = flake.radius
            draw.ellipse(
                (x - r * 1.45, y - r * 1.45, x + r * 1.45, y + r * 1.45),
                fill=(206, 226, 255, int(a * 0.26)),
            )
            draw.ellipse(
                (x - r * 0.78, y - r * 0.78, x + r * 0.78, y + r * 0.78),
                fill=(244, 250, 255, int(a * 0.86)),
            )

        frame.paste(overlay, (0, 0), overlay)

        near_overlay = Image.new("RGBA", (C.W, C.H), (0, 0, 0, 0))
        for flake in self.snow_opt:
            y = (flake.y + flake.speed * t) % (C.H + 2 * margin) - margin
            x = (flake.x + wind * 1.25 * t + flake.sway * math.sin(t * 0.7 + flake.phase)) % (C.W + 2 * margin) - margin
            a = flake.alpha * (0.70 + 0.30 * pulse(t, flake.twinkle_speed, flake.phase))
            if a <= 2:
                continue
            variant = 0 if a < 140 else 1 if a < 180 else 2
            sprite = self.near_snow[(flake.sprite * 3 + variant) % len(self.near_snow)]
            size = int(round(flake.radius * 14.0))
            paste_centered(near_overlay, sprite, (x, y), size, 1.0)
        frame.paste(near_overlay, (0, 0), near_overlay)

    def _draw_gold(self, frame: Image.Image, t: float) -> None:
        overlay = Image.new("RGBA", (C.W, C.H), (0, 0, 0, 0))
        margin = 80
        self._draw_gold_group(overlay, self.gold, t, margin, 1.0)
        frame.paste(overlay, (0, 0), overlay)

    def _draw_gold_forground(self, frame: Image.Image, t: float) -> None:
        overlay = Image.new("RGBA", (C.W, C.H), (0, 0, 0, 0))
        self._draw_gold_group(overlay, self.gold_foreground, t, 120, 0.55)
        frame.paste(overlay, (0, 0), overlay)

    def _draw_gold_group(
        self,
        overlay: Image.Image,
        group: Iterable[GoldParticle],
        t: float,
        margin: int,
        gain: float,
    ) -> None:
        for particle in group:
            y = (particle.y - particle.speed * t) % (C.H + 2 * margin) - margin
            x = (
                particle.x
                + 11.0 * math.sin(t * 0.43 + particle.phase)
                + particle.drift * math.sin(t * 0.27 + particle.phase * 1.7)
            ) % (C.W + 2 * margin) - margin
            a = particle.alpha * (0.58 + 0.42 * pulse(t, particle.twinkle_speed, particle.phase)) * gain
            if a <= 2:
                continue
            if particle.kind == "spark":
                sprite = self.sprites["gold_spark"][1]
            else:
                sprite = self.sprites["gold_bokeh"][1]
            size = int(round(particle.size * (0.88 + 0.24 * pulse(t, particle.twinkle_speed * 0.7, particle.phase + 1.4))))
            paste_centered(overlay, sprite, (x, y), size, clamp(a / 220.0))

    def _draw_logo(self, frame: Image.Image, t: float) -> None:
        reveal = smoothstep(C.BEATS.logo_in_start, C.BEATS.logo_in_end, t)
        if reveal <= 0:
            return
        flight = ease_in_out_cubic(clamp((t - C.BEATS.logo_hold_end) / (C.BEATS.logo_flight_end - C.BEATS.logo_hold_end)))
        centre = (
            C.LOGO_REVEAL_CENTER[0] + (C.LOGO_CORNER_CENTER[0] - C.LOGO_REVEAL_CENTER[0]) * flight,
            C.LOGO_REVEAL_CENTER[1] + (C.LOGO_CORNER_CENTER[1] - C.LOGO_REVEAL_CENTER[1]) * flight,
        )
        size = int(round(
            C.LOGO_REVEAL_SIZE * (0.86 + 0.14 * ease_out_cubic(reveal))
            + (C.LOGO_CORNER_SIZE - C.LOGO_REVEAL_SIZE) * flight
        ))
        alpha = reveal

        paste_centered(frame, self.sprites["shadow"], centre, int(size * 1.55), 0.40 * alpha)
        screen_sprite(frame, self.sprites["medallion_glow"], centre, int(size * 1.95), 0.44 * alpha)
        paste_centered(frame, self.medallion, centre, size, alpha)

        # Central brand lockup, which hands over to the corner lockup.
        in_alpha = smoothstep(1.15, 2.35, t)
        out_alpha = 1.0 - smoothstep(2.95, 3.58, t)
        central_alpha = in_alpha * out_alpha
        if central_alpha > 0.002:
            brand_pos = self.brand.center_position((960, C.BRAND_CENTER_Y + 8 * (1 - in_alpha) + 6 * (1 - out_alpha)))
            sub_pos = self.brand_sub.center_position((960, C.BRAND_CENTER_Y + 44 + 8 * (1 - in_alpha) + 6 * (1 - out_alpha)))
            self._paste_text(
                frame,
                self.brand,
                brand_pos,
                central_alpha,
                shadow=True,
                shadow_opacity=0.38,
                shadow_offset=3,
            )
            self._paste_text(frame, self.brand_sub, sub_pos, central_alpha, shadow=False)

        corner_alpha = smoothstep(C.BEATS.logo_corner_fade_start, C.BEATS.logo_corner_fade_end, t) * (
            1.0 - smoothstep(10.90, 11.62, t)
        )
        if corner_alpha > 0.002:
            pos = self.corner_brand.baseline_position(205, 94)
            self._paste_text(
                frame,
                self.corner_brand,
                pos,
                corner_alpha,
                shadow=True,
                shadow_opacity=0.40,
                shadow_offset=2,
            )
            rule = Image.new("RGBA", (560, 18), (0, 0, 0, 0))
            rd = ImageDraw.Draw(rule)
            rd.line((0, 12, 520, 12), fill=(220, 182, 104, int(150 * corner_alpha)), width=1)
            rd.line((0, 0, 0, 18), fill=(220, 182, 104, int(115 * corner_alpha)), width=1)
            frame.paste(rule, (205, 114), rule)
            vline = Image.new("RGBA", (8, 88), (0, 0, 0, 0))
            ImageDraw.Draw(vline).line((3, 0, 3, 88), fill=(220, 182, 104, int(130 * corner_alpha)), width=1)
            frame.paste(vline, (183, 62), vline)

    def _paste_text(
        self,
        frame: Image.Image,
        box: TextBox,
        pos: tuple[int, int],
        opacity: float,
        shadow: bool = True,
        mask: Image.Image | None = None,
        glow: bool = False,
        glow_opacity: float = 0.45,
        shadow_opacity: float = 0.55,
        shadow_offset: int = 7,
    ) -> None:
        opacity = clamp(opacity)
        if opacity <= 0.002:
            return
        base_mask = mask if mask is not None else box.mask
        text_mask_scaled = base_mask.point(lambda v: int(v * opacity))
        if shadow and box.shadow is not None:
            shadow_mask = base_mask.point(lambda v: int(v * opacity * shadow_opacity))
            frame.paste(box.shadow, (pos[0], pos[1] + shadow_offset), shadow_mask)
        if glow and box.glow is not None:
            glow_mask = base_mask.point(lambda v: int(v * opacity * glow_opacity))
            frame.paste(box.glow, pos, glow_mask)
        frame.paste(box.layer, pos, text_mask_scaled)

    def _draw_type(self, frame: Image.Image, t: float) -> None:
        type_fade = 1.0 - smoothstep(C.BEATS.type_out_start, C.BEATS.type_out_end, t)

        # Eyebrow and its expanding gold rules.
        eyebrow_alpha = smoothstep(C.BEATS.eyebrow_start, C.BEATS.eyebrow_end, t) * type_fade
        if eyebrow_alpha > 0.002:
            pos = self.eyebrow.center_position((960, C.EYEBROW_CENTER_Y))
            self._paste_text(frame, self.eyebrow, pos, eyebrow_alpha, shadow=False)
            rule_len = int(150 * ease_out_cubic(smoothstep(3.55, 4.80, t)))
            if rule_len > 2:
                overlay = Image.new("RGBA", (900, 26), (0, 0, 0, 0))
                draw = ImageDraw.Draw(overlay)
                a = int(120 * eyebrow_alpha)
                draw.line((450 - 190 - rule_len, 18, 450 - 190, 18), fill=(220, 182, 104, a), width=1)
                draw.line((450 + 190, 18, 450 + 190 + rule_len, 18), fill=(220, 182, 104, a), width=1)
                for x in (450 - 190, 450 + 190):
                    draw.polygon([(x, 12), (x + 5, 18), (x, 24), (x - 5, 18)], fill=(232, 198, 126, a))
                frame.paste(overlay, (510, 552), overlay)

        # Title reveal: a soft light wipe keeps the typography sharp.
        reveal = smoothstep(C.BEATS.title_start, C.BEATS.title_end, t)
        title_alpha = smoothstep(3.45, 3.85, t) * type_fade
        if reveal > 0 and title_alpha > 0.002:
            wipe = horizontal_feather_mask(self.title.width, self.title.height, ease_out_cubic(reveal), 120)
            title_mask = ImageChops.multiply(self.title.mask, wipe)
            rise = (1.0 - ease_out_cubic(reveal)) * 20.0
            lift = smoothstep(C.BEATS.type_out_start, C.BEATS.type_out_end, t) * 16.0
            pos = self.title.center_position((960, C.TITLE_CENTER_Y + rise - lift))
            self._paste_text(
                frame,
                self.title,
                pos,
                title_alpha,
                shadow=True,
                mask=title_mask,
                glow=True,
                glow_opacity=0.40,
                shadow_opacity=0.40,
                shadow_offset=5,
            )

            # A restrained gold shimmer crosses the title once.
            shimmer = smoothstep(C.BEATS.shimmer_start, C.BEATS.shimmer_start + 0.45, t) * (
                1.0 - smoothstep(C.BEATS.shimmer_end - 0.45, C.BEATS.shimmer_end, t)
            )
            if shimmer > 0.01:
                band_w = 150
                sx = int(self.title.width * (0.03 + 0.94 * smoothstep(6.2, 7.5, t)))
                band = Image.new("L", (self.title.width, self.title.height), 0)
                bd = ImageDraw.Draw(band)
                for x in range(max(0, sx - band_w // 2), min(self.title.width, sx + band_w // 2)):
                    d = abs(x - sx) / (band_w / 2)
                    a = int(255 * max(0.0, 1.0 - d) ** 2.2)
                    bd.line((x, 0, x, self.title.height), fill=a)
                band = ImageChops.multiply(band, self.title.mask)
                band = band.point(lambda v: int(v * 0.55 * shimmer))
                shimmer_layer = Image.new("RGBA", self.title.layer.size, (255, 248, 220, 0))
                shimmer_layer.putalpha(band)
                frame.paste(shimmer_layer, pos, band)

        # Divider.
        divider_alpha = smoothstep(4.85, 5.75, t) * type_fade
        if divider_alpha > 0.002:
            length = int(150 * ease_out_cubic(smoothstep(4.85, 5.70, t)))
            overlay = Image.new("RGBA", (520, 20), (0, 0, 0, 0))
            draw = ImageDraw.Draw(overlay)
            a = int(135 * divider_alpha)
            draw.line((260 - 28 - length, 10, 260 - 28, 10), fill=(222, 184, 106, a), width=1)
            draw.line((260 + 28, 10, 260 + 28 + length, 10), fill=(222, 184, 106, a), width=1)
            draw.polygon([(260, 5), (265, 10), (260, 15), (255, 10)], fill=(238, 204, 132, a))
            frame.paste(overlay, (700, 716), overlay)

        # Subtitle.
        sub_reveal = smoothstep(C.BEATS.subtitle_start, C.BEATS.subtitle_end, t)
        sub_alpha = sub_reveal * type_fade
        if sub_alpha > 0.002:
            lift = smoothstep(C.BEATS.type_out_start, C.BEATS.type_out_end, t) * 12.0
            pos = self.subtitle.center_position((960, C.SUBTITLE_CENTER_Y + (1 - ease_out_cubic(sub_reveal)) * 15 - lift))
            self._paste_text(frame, self.subtitle, pos, sub_alpha, shadow=True, shadow_opacity=0.38, shadow_offset=3)

    def _grade(self, frame: Image.Image, frame_index: int) -> Image.Image:
        tile = self.noise_tiles[frame_index % len(self.noise_tiles)]
        tile = ImageChops.offset(tile, (frame_index * 7) % 40, (frame_index * 3) % 40)
        noise = tile.resize((C.W, C.H), Image.NEAREST)
        return Image.blend(frame, noise, 0.018)

    # ------------------------------------------------------------------
    # Public frame API
    # ------------------------------------------------------------------
    def render(self, t: float, frame_index: int = 0) -> Image.Image:
        frame = self._background(t)
        self._draw_twinkles(frame, t)
        self._draw_star(frame, t)
        self._draw_snow(frame, t)
        self._draw_gold(frame, t)
        self._draw_logo(frame, t)
        self._draw_type(frame, t)
        self._draw_gold_forground(frame, t)
        frame = self._grade(frame, frame_index)

        fade = smoothstep(0.0, C.BEATS.fade_in_end, t) * (
            1.0 - smoothstep(C.BEATS.fade_out_start, C.BEATS.fade_out_end, t)
        )
        if fade < 0.999:
            frame = Image.blend(self.noise_black, frame, clamp(fade))
        return frame
