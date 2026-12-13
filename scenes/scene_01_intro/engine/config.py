"""Scene 01 v2 configuration.

All dimensions are authored for a 1920x1080 / 30 fps master.  The background
art is rasterised at 1.2x and gently cropped for a restrained camera push-in,
which keeps the SVG vector-sharp while avoiding a global upscale of the text.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

SCENE_DIR = Path(__file__).resolve().parent.parent
PROJECT_ROOT = SCENE_DIR.parents[1]

W, H = 1920, 1080
FPS = 30
DURATION = 12.0
TOTAL_FRAMES = int(round(FPS * DURATION))

BUILD = SCENE_DIR / "build"
SOURCE = SCENE_DIR / "source"
FRAMES = SCENE_DIR / "frames_v2"
EXPORTS_MP4 = PROJECT_ROOT / "exports" / "mp4"
EXPORTS_PREVIEWS = PROJECT_ROOT / "exports" / "previews"
LOGS = PROJECT_ROOT / "logs"

OUTPUT_MP4 = EXPORTS_MP4 / "scene_01_intro_v2.mp4"
CONTACT_SHEET = EXPORTS_PREVIEWS / "scene_01_v2_contact_sheet.jpg"
FFPROBE_JSON = LOGS / "scene_01_v2_ffprobe.json"
RENDER_LOG = LOGS / "scene_01_v2_render.log"

LOGO = PROJECT_ROOT / "assets" / "logo" / "yca_logo.png"
FONTS = PROJECT_ROOT / "assets" / "fonts"

BACKGROUND_SVG = SOURCE / "scene_01_background.svg"
STAR_SVG = SOURCE / "christmas_star.svg"
MEDALLION_SVG = SOURCE / "logo_medallion.svg"

BACKGROUND_PNG = BUILD / "background_2304.png"
STAR_PNG = BUILD / "star_1600.png"
MEDALLION_PNG = BUILD / "logo_medallion_1024.png"

FONT_TITLE = FONTS / "Cinzel-600.ttf"
FONT_SUBTITLE = FONTS / "CormorantGaramond-500.ttf"
FONT_SUBTITLE_ITALIC = FONTS / "CormorantGaramond-400-Italic.ttf"
FONT_BRAND = FONTS / "Montserrat-500.ttf"
FONT_BRAND_BOLD = FONTS / "Montserrat-600.ttf"

PALETTE = {
    "navy": (3, 13, 30),
    "ink": (1, 6, 16),
    "royal": (18, 72, 148),
    "sky": (205, 226, 255),
    "gold": (226, 190, 114),
    "gold_bright": (255, 226, 158),
    "ivory": (248, 241, 223),
    "white": (255, 253, 246),
}

SEED = 2026

# Beats are deliberately readable and editable.  All times are seconds.
@dataclass(frozen=True)
class Beats:
    fade_in_end: float = 0.85
    star_in_start: float = 0.20
    star_in_end: float = 1.55
    logo_in_start: float = 0.75
    logo_in_end: float = 2.00
    logo_hold_end: float = 3.00
    logo_flight_end: float = 4.25
    logo_corner_fade_start: float = 4.10
    logo_corner_fade_end: float = 4.65
    eyebrow_start: float = 3.35
    eyebrow_end: float = 4.35
    title_start: float = 3.65
    title_end: float = 5.25
    subtitle_start: float = 4.85
    subtitle_end: float = 6.00
    shimmer_start: float = 6.35
    shimmer_end: float = 7.55
    type_out_start: float = 9.70
    type_out_end: float = 10.85
    fade_out_start: float = 11.00
    fade_out_end: float = 11.95


BEATS = Beats()

TITLE_TEXT = "A SEASON OF JOY"
SUBTITLE_TEXT = "A TIME TO BE GRATEFUL"
EYEBROW_TEXT = "CHRISTMAS 2026"
BRAND_TEXT = "YAZZ COMMUNICATION ACADEMY"
BRAND_SUB = "A SECURE CHRISTMAS, A BRIGHTER TOMORROW"

TITLE_SIZE = 128
TITLE_TRACKING = 14
SUBTITLE_SIZE = 44
SUBTITLE_TRACKING = 10
EYEBROW_SIZE = 22
EYEBROW_TRACKING = 12
BRAND_SIZE = 34
BRAND_TRACKING = 9
BRAND_SUB_SIZE = 15
BRAND_SUB_TRACKING = 7
CORNER_BRAND_SIZE = 22
CORNER_BRAND_TRACKING = 5
CORNER_SUB_SIZE = 12
CORNER_SUB_TRACKING = 7

# Layout in master pixels.
STAR_CENTER = (960, 285)
STAR_SIZE = 430
LOGO_REVEAL_CENTER = (960, 635)
LOGO_REVEAL_SIZE = 250
LOGO_CORNER_CENTER = (120, 100)
LOGO_CORNER_SIZE = 120
TITLE_CENTER_Y = 650
SUBTITLE_CENTER_Y = 762
EYEBROW_CENTER_Y = 545
BRAND_CENTER_Y = 790
