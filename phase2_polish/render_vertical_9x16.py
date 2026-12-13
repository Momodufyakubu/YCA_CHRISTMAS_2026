#!/usr/bin/env python3
"""
YCA Christmas 2026 — 9:16 Vertical Social Edit & Vertical Cover Generator

Creates a mobile-first 1080x1920 (24 fps, H.264/AAC) vertical video for
TikTok, Instagram Reels, YouTube Shorts, and WhatsApp Status, featuring:
- Uncropped 16:9 master stage (1080x608) over a defocused motion ambient backdrop
- Safe-zone YCA header lockup + gold frame borders
- Burned-in synced narration subtitles positioned cleanly below the video stage
- Interactive CTA footer ("Digital Safety Quiz & 2027 Portal • Link in Bio / Caption")
- Embedded 1080x1920 vertical poster thumbnail (`attached_pic`) & full school metadata
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ROOT = Path("/storage/emulated/0/YCA_CHRISTMAS_2026")
P2 = ROOT / "phase2_polish"
SRC_MP4 = ROOT / "exports" / "mp4" / "Yazz_Communication_Academy_Christmas_2026_A_Secure_Christmas_A_Brighter_Tomorrow.mp4"
SRT_PATH = ROOT / "subtitles" / "yca_christmas_2026.srt"
ASS_PATH = P2 / "vertical_9x16.ass"
MED_PATH = ROOT / "scenes" / "scene_01_intro" / "build" / "logo_medallion_1024.png"
THUMB_16X9 = ROOT / "exports" / "thumbnails" / "YCA_Christmas_2026_cinematic_thumbnail.jpg"
FONT_DIR = ROOT / "assets" / "fonts"

OVERLAY_PNG = P2 / "vertical_9x16_overlay.png"
VERT_COVER = ROOT / "exports" / "thumbnails" / "YCA_Christmas_2026_vertical_thumbnail_9x16.jpg"
OUT_TMP = P2 / "tmp_vertical_9x16.mp4"
OUT_MP4 = ROOT / "exports" / "mp4" / "Yazz_Communication_Academy_Christmas_2026_9x16_Vertical.mp4"
PREVIEW_IMG = ROOT / "exports" / "previews" / "vertical_9x16_frame_check.jpg"
VERIFY_JSON = ROOT / "logs" / "yca_christmas_2026_vertical_9x16_verification.json"

VW, VH = 1080, 1920
GOLD = (232, 194, 118)
GOLD_BRIGHT = (255, 224, 148)
IVORY = (252, 245, 228)


def tracked(draw: ImageDraw.ImageDraw, xy: tuple[float, float], text: str,
            font: ImageFont.FreeTypeFont, fill: tuple[int, int, int, int], spacing: int = 4) -> None:
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill, anchor="lt")
        x += draw.textlength(ch, font=font) + spacing


def build_vertical_overlay() -> None:
    ov = Image.new("RGBA", (VW, VH), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov, "RGBA")

    # Top & bottom deep navy scrims keeping TikTok/Reels/Shorts safe margins clean
    top_grad = Image.new("RGBA", (VW, 530))
    tp = top_grad.load()
    for y in range(530):
        a = int(218 * (1.0 - (y / 529.0) ** 1.7))
        for x in range(VW):
            tp[x, y] = (3, 12, 28, a)
    ov.alpha_composite(top_grad, (0, 0))

    bot_grad = Image.new("RGBA", (VW, 810))
    bp = bot_grad.load()
    for y in range(810):
        a = int(228 * ((y / 809.0) ** 0.85))
        for x in range(VW):
            bp[x, y] = (3, 12, 28, a)
    ov.alpha_composite(bot_grad, (0, 1110))

    # Official YCA medallion + school title in top safe zone (y=170..465)
    med = Image.open(MED_PATH).convert("RGBA").resize((124, 124), Image.Resampling.LANCZOS)
    ov.alpha_composite(med, (86, 198))
    d = ImageDraw.Draw(ov, "RGBA")
    f_org = ImageFont.truetype(str(FONT_DIR / "Montserrat-600.ttf"), 24)
    f_sub = ImageFont.truetype(str(FONT_DIR / "Montserrat-500.ttf"), 17)
    f_title = ImageFont.truetype(str(FONT_DIR / "Cinzel-700.ttf"), 40)
    f_cta = ImageFont.truetype(str(FONT_DIR / "Montserrat-600.ttf"), 20)
    f_motto = ImageFont.truetype(str(FONT_DIR / "CormorantGaramond-400-Italic.ttf"), 30)

    d.line((228, 210, 228, 312), fill=GOLD + (235,), width=2)
    tracked(d, (248, 218), "YAZZ COMMUNICATION ACADEMY", f_org, IVORY + (252,), spacing=4)
    d.line((248, 258, 970, 258), fill=GOLD + (185,), width=2)
    tracked(d, (248, 274), "CYBERSECURITY DEPARTMENT  •  CHRISTMAS 2026", f_sub, GOLD_BRIGHT + (242,), spacing=3)

    d.text((VW // 2, 386), "A SECURE CHRISTMAS,", font=f_title, fill=IVORY + (255,), anchor="mm")
    d.text((VW // 2, 434), "A BRIGHTER TOMORROW", font=f_title, fill=GOLD_BRIGHT + (255,), anchor="mm")

    # Gold border lines framing the 16:9 picture window (y=516..1124)
    d.line((0, 514, VW, 514), fill=GOLD + (210,), width=3)
    d.line((0, 1126, VW, 1126), fill=GOLD + (210,), width=3)

    # Interactive CTA card in lower safe zone (y=1470..1630, clear of TikTok/IG bottom UI)
    d.rounded_rectangle((74, 1468, VW - 74, 1582), radius=18, fill=(8, 29, 60, 225), outline=GOLD_BRIGHT + (220,), width=2)
    d.text((VW // 2, 1504), "TAKE OUR 2027 DIGITAL SAFETY CHALLENGE", font=f_cta, fill=GOLD_BRIGHT + (255,), anchor="mm")
    d.text((VW // 2, 1546), "Tap Link in Bio / Description  •  Quiz & Holiday Card", font=f_sub, fill=IVORY + (240,), anchor="mm")
    d.text((VW // 2, 1624), "Be Inspired  •  Learn Today  •  Lead Tomorrow", font=f_motto, fill=GOLD + (235,), anchor="mm")

    ov.save(OVERLAY_PNG)


def build_vertical_cover() -> None:
    """Create a 1080x1920 vertical poster cover centered on the 16:9 cinematographic thumbnail."""
    src = Image.open(THUMB_16X9).convert("RGB")
    bg = src.resize((int(1920 * 1920 / 1080), 1920), Image.Resampling.LANCZOS)
    cx = bg.width // 2
    bg = bg.crop((cx - 540, 0, cx + 540, 1920)).filter(ImageFilter.GaussianBlur(28))
    bg = ImageEnhance.Brightness(bg).enhance(0.55).convert("RGBA")

    fg = src.resize((1080, 608), Image.Resampling.LANCZOS).convert("RGBA")
    bg.alpha_composite(fg, (0, 516))
    ov = Image.open(OVERLAY_PNG).convert("RGBA")
    # Re-use header & CTA from overlay on cover
    bg.alpha_composite(ov)

    d = ImageDraw.Draw(bg, "RGBA")
    f_watch = ImageFont.truetype(str(FONT_DIR / "Cinzel-600.ttf"), 34)
    d.text((VW // 2, 1275), "WATCH FULL 68-SECOND FILM", font=f_watch, fill=GOLD_BRIGHT + (250,), anchor="mm")
    bg.convert("RGB").save(VERT_COVER, quality=95, subsampling=0)


def _sec_to_ass(sec: float) -> str:
    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    s = sec % 60.0
    cs = int(round((s - int(s)) * 100.0))
    si = int(s)
    if cs >= 100:
        cs = 99
    return f"{h}:{m:02d}:{si:02d}.{cs:02d}"


# Phrase-synced vertical cues (strictly <= 2 lines each, aligned to measured scene pauses)
VERTICAL_CUES: list[tuple[float, float, str]] = [
    (0.15, 3.75, "Once again, the season of love, joy and giving is upon us."),
    (3.90, 6.85, "A time to reflect on how far we've come, celebrate our achievements,"),
    (6.85, 9.80, "and appreciate the people who make our journey meaningful."),
    (10.05, 11.83, "At Yazz Communication Academy,"),
    (11.83, 14.38, "every lesson learned, every skill discovered,"),
    (14.38, 18.45, "and every young mind inspired represents another step towards a brighter future."),
    (18.54, 21.96, "To our wonderful parents, guardians and amazing students,"),
    (21.96, 23.40, "thank you for being part of our journey."),
    (23.54, 28.23, "As we celebrate, let us remember that safety matters, both offline and online."),
    (28.23, 29.74, "Protect your passwords."),
    (29.74, 31.16, "Think before you click."),
    (31.16, 33.34, "Keep your personal information private."),
    (33.34, 35.94, "And never trust every message or link you receive."),
    (35.94, 37.90, "Because in a connected world,"),
    (37.90, 40.58, "being digitally skilled also means being digitally responsible."),
    (40.71, 43.08, "As we look towards 2027,"),
    (43.08, 46.62, "may we continue to learn, innovate, create and lead."),
    (46.62, 49.97, "May the new year bring fresh opportunities, greater achievements,"),
    (49.97, 52.80, "stronger partnerships and countless reasons to smile."),
    (52.92, 55.62, "From all of us at Yazz Communication Academy,"),
    (55.62, 58.81, "we wish you and your families a Merry Christmas and a prosperous New Year!"),
    (58.81, 61.92, "Stay inspired. Stay curious. Stay safe."),
    (61.92, 63.92, "Yazz Communication Academy."),
    (63.92, 68.60, "Be Inspired, Learn Today, Lead Tomorrow. See you in 2027!"),
]


def _wrap_two_lines(text: str, font: ImageFont.FreeTypeFont, max_w: int) -> str:
    dummy = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    if dummy.textlength(text, font=font) <= max_w:
        return text
    words = text.split()
    best_split: tuple[str, str] | None = None
    best_diff = float("inf")
    for i in range(1, len(words)):
        l1 = " ".join(words[:i])
        l2 = " ".join(words[i:])
        w1 = dummy.textlength(l1, font=font)
        w2 = dummy.textlength(l2, font=font)
        if w1 <= max_w and w2 <= max_w:
            diff = abs(w1 - w2)
            if diff < best_diff:
                best_diff = diff
                best_split = (l1, l2)
    if best_split is None:
        raise ValueError(f"Subtitle cue exceeds 2 lines at max_w={max_w}: {text!r}")
    return f"{best_split[0]}\\N{best_split[1]}"


def build_vertical_ass() -> None:
    """Build a 1080x1920 ASS script with strictly <= 2-line cues centered below the 16:9 stage."""
    font = ImageFont.truetype(str(FONT_DIR / "Montserrat-600.ttf"), 40)

    header = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: YCA,Montserrat SemiBold,40,&H00E0F7FF,&H000000FF,&H001E0D03,&H99030D1E,0,0,0,0,100,100,0.3,0,1,3.0,1.5,5,68,68,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    events: list[str] = []
    for start_t, end_t, text in VERTICAL_CUES:
        wrapped = _wrap_two_lines(text, font, max_w=920)
        assert wrapped.count("\\N") <= 1, f"Expected <= 2 lines for {text!r}"
        events.append(
            f"Dialogue: 0,{_sec_to_ass(start_t)},{_sec_to_ass(end_t)},YCA,,0,0,0,,{{\\an5\\pos(540,1297)}}{wrapped}"
        )
    ASS_PATH.write_text(header + "\n".join(events) + "\n", encoding="utf-8")


def run_ubuntu(cmd: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["proot-distro", "login", "ubuntu", "--", "bash", "-lc", cmd],
        check=True,
        capture_output=True,
        text=True,
    )


def main() -> None:
    OUT_MP4.parent.mkdir(parents=True, exist_ok=True)
    VERT_COVER.parent.mkdir(parents=True, exist_ok=True)
    PREVIEW_IMG.parent.mkdir(parents=True, exist_ok=True)
    VERIFY_JSON.parent.mkdir(parents=True, exist_ok=True)

    build_vertical_overlay()
    build_vertical_cover()
    build_vertical_ass()

    # Encode 1080x1920 H.264/AAC vertical master with synced <=2-line subtitles centered at y=1297
    vf = (
        f"[0:v:0]split=2[bg][fg];"
        f"[bg]scale=270:480:force_original_aspect_ratio=increase,crop=270:480,boxblur=8:3,scale=1080:1920:flags=bilinear,setsar=1,eq=brightness=-0.16:saturation=0.75[bgl];"
        f"[fg]scale=1080:608:flags=lanczos,setsar=1[fgl];"
        f"[bgl][fgl]overlay=0:516[stage];"
        f"[stage][1:v]overlay=0:0[branded];"
        f"[branded]ass='{ASS_PATH}':fontsdir='{FONT_DIR}',setsar=1[outv]"
    )

    encode_cmd = (
        f"set -euo pipefail && "
        f"ffmpeg -hide_banner -nostdin -y "
        f"-i '{SRC_MP4}' "
        f"-i '{OVERLAY_PNG}' "
        f"-filter_complex \"{vf}\" "
        f"-map '[outv]' -map 0:a:0 "
        f"-c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -r 24 -g 48 "
        f"-c:a copy "
        f"-movflags +faststart '{OUT_TMP}'"
    )
    run_ubuntu(encode_cmd)

    # Attach 1080x1920 vertical thumbnail & full YCA metadata
    meta_cmd = (
        f"set -euo pipefail && "
        f"ffmpeg -hide_banner -nostdin -y "
        f"-i '{OUT_TMP}' -i '{VERT_COVER}' "
        f"-map 0:v:0 -map 0:a:0 -map 1:v:0 -c copy "
        f"-disposition:v:1 attached_pic "
        f"-movflags +faststart "
        f"-metadata title='A Secure Christmas, A Brighter Tomorrow (9:16 Vertical) — Yazz Communication Academy' "
        f"-metadata artist='Yazz Communication Academy Ltd.' "
        f"-metadata album_artist='Yazz Communication Academy Ltd.' "
        f"-metadata composer='Cybersecurity Department, Yazz Communication Academy Ltd.' "
        f"-metadata album='YCA Christmas 2026 & New Year 2027 (Social Vertical)' "
        f"-metadata genre='Education / Cybersecurity Awareness / Seasonal Greetings' "
        f"-metadata date='2026-12-13' "
        f"-metadata copyright='Copyright 2026 Yazz Communication Academy Ltd. All rights reserved.' "
        f"-metadata comment='Vertical 9:16 Reels/TikTok/Shorts/WhatsApp Status edition by Yazz Communication Academy Ltd. Be Inspired • Learn Today • Lead Tomorrow.' "
        f"-metadata description='A Secure Christmas, A Brighter Tomorrow — 9:16 mobile edition by Yazz Communication Academy Ltd. (Cybersecurity Department).' "
        f"-metadata keywords='Yazz Communication Academy, YCA, TikTok, Instagram Reels, YouTube Shorts, WhatsApp Status, Cybersecurity Awareness, Christmas 2026, New Year 2027' "
        f"'{OUT_MP4}' && rm -f '{OUT_TMP}'"
    )
    run_ubuntu(meta_cmd)

    # Extract sample vertical frame at 29.0 s (during Scene 3 password beat + subtitle) for visual check
    run_ubuntu(
        f"ffmpeg -hide_banner -nostdin -y -ss 29.0 -i '{OUT_MP4}' -frames:v 1 -q:v 2 '{PREVIEW_IMG}'"
    )
    # Full decode primary streams
    run_ubuntu(f"ffmpeg -hide_banner -nostdin -v error -i '{OUT_MP4}' -map 0:v:0 -map 0:a:0 -f null -")

    probe = json.loads(
        run_ubuntu(
            f"ffprobe -v error -show_entries format=duration,size,nb_streams:format_tags "
            f"-show_entries stream=index,codec_type,codec_name,width,height,r_frame_rate,avg_frame_rate,nb_frames,sample_rate,channels:stream_disposition=default,attached_pic "
            f"-of json '{OUT_MP4}'"
        ).stdout
    )
    report = {
        "output_mp4": str(OUT_MP4.relative_to(ROOT)),
        "vertical_cover": str(VERT_COVER.relative_to(ROOT)),
        "preview_frame": str(PREVIEW_IMG.relative_to(ROOT)),
        "full_decode_passed": True,
        "probe": probe,
    }
    VERIFY_JSON.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
