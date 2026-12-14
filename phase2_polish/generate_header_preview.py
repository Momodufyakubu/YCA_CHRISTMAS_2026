#!/usr/bin/env python3
"""
Generates exports/thumbnails/YCA_Christmas_2026_header_preview.jpg (1200x630)
as a well-designed Open Graph / WhatsApp / Social Media preview snapshot of the
YCA Christmas 2026 website header and festive stage.
"""
from __future__ import annotations

import base64
import subprocess
from pathlib import Path
from PIL import Image

ROOT = Path("/data/data/com.termux/files/home/storage/shared/YCA_CHRISTMAS_2026")
LOGO_PATH = ROOT / "assets" / "logo" / "yca_logo.png"
FONTS_DIR = ROOT / "assets" / "fonts"
OUT_JPG = ROOT / "exports" / "thumbnails" / "YCA_Christmas_2026_header_preview.jpg"
TMP_DIR = Path("/data/data/com.termux/files/home/.gemini/antigravity-cli/brain/c4dd879e-f8d9-423b-924e-3ba9d10d979d/scratch")


def build_preview_html() -> str:
    logo_b64 = base64.b64encode(LOGO_PATH.read_bytes()).decode("ascii")
    logo_uri = f"data:image/png;base64,{logo_b64}"

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<style>
  @font-face {{
    font-family: "YCA Cinzel";
    src: url("file://{FONTS_DIR}/Cinzel-600.ttf") format("truetype");
    font-weight: 600;
  }}
  @font-face {{
    font-family: "YCA Cinzel";
    src: url("file://{FONTS_DIR}/Cinzel-700.ttf") format("truetype");
    font-weight: 700;
  }}
  @font-face {{
    font-family: "YCA Montserrat";
    src: url("file://{FONTS_DIR}/Montserrat-400.ttf") format("truetype");
    font-weight: 400;
  }}
  @font-face {{
    font-family: "YCA Montserrat";
    src: url("file://{FONTS_DIR}/Montserrat-500.ttf") format("truetype");
    font-weight: 500;
  }}
  @font-face {{
    font-family: "YCA Montserrat";
    src: url("file://{FONTS_DIR}/Montserrat-600.ttf") format("truetype");
    font-weight: 600;
  }}
  @font-face {{
    font-family: "YCA Cormorant";
    src: url("file://{FONTS_DIR}/CormorantGaramond-400-Italic.ttf") format("truetype");
    font-weight: 400;
    font-style: italic;
  }}

  :root {{
    --gold: #e5c171;
    --gold-bright: #ffe6a3;
    --gold-dim: rgba(229, 193, 113, 0.40);
    --ivory: #fff8e8;
    --ice: #d2e6f9;
    --muted: #a6c0dc;
  }}

  * {{ box-sizing: border-box; margin: 0; padding: 0; }}

  html, body {{
    width: 1200px;
    height: 630px;
    overflow: hidden;
    font-family: "YCA Montserrat", system-ui, sans-serif;
    color: var(--ivory);
    background:
      radial-gradient(920px 420px at 50% -4%, rgba(255, 224, 148, 0.22), transparent 64%),
      radial-gradient(640px 460px at 8% 18%, rgba(22, 96, 72, 0.36), transparent 62%),
      radial-gradient(660px 460px at 92% 20%, rgba(184, 41, 61, 0.28), transparent 62%),
      radial-gradient(860px 520px at 50% 100%, rgba(18, 66, 138, 0.34), transparent 65%),
      linear-gradient(180deg, #041128 0%, #020815 100%);
  }}

  .frame {{
    position: relative;
    width: 1200px;
    height: 630px;
    padding: 26px 34px 28px;
    display: flex;
    flex-direction: column;
    gap: 18px;
  }}

  /* Subtle ambient snow & gold starlight particles */
  .stars {{
    position: absolute;
    inset: 0;
    pointer-events: none;
    z-index: 0;
  }}

  /* Website Masthead Snapshot */
  .masthead {{
    position: relative;
    z-index: 2;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 18px;
    padding: 15px 24px;
    border-radius: 20px;
    background: linear-gradient(125deg, rgba(11, 35, 74, 0.96), rgba(5, 18, 40, 0.97));
    border: 1.5px solid rgba(229, 193, 113, 0.45);
    box-shadow:
      0 18px 42px rgba(0, 0, 0, 0.52),
      inset 0 1px 0 rgba(255, 230, 163, 0.16);
  }}

  .brand-lockup {{
    display: flex;
    align-items: center;
    gap: 16px;
  }}

  .logo-medallion {{
    width: 72px;
    height: 72px;
    flex-shrink: 0;
    border-radius: 50%;
    padding: 3px;
    background: linear-gradient(145deg, var(--gold-bright), #9e7328);
    box-shadow: 0 0 28px rgba(255, 227, 156, 0.42);
  }}

  .logo-medallion img {{
    width: 100%;
    height: 100%;
    border-radius: 50%;
    background: #fff;
    object-fit: contain;
    display: block;
  }}

  .brand-eyebrow {{
    font-size: 13px;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    color: var(--gold-bright);
    font-weight: 600;
    margin-bottom: 3px;
  }}

  .brand-name {{
    font-family: "YCA Cinzel", Georgia, serif;
    font-size: 21px;
    font-weight: 700;
    color: var(--ivory);
    letter-spacing: 0.015em;
    white-space: nowrap;
  }}

  .header-actions {{
    display: flex;
    align-items: center;
    gap: 8px;
    flex-shrink: 0;
  }}

  .chip {{
    display: inline-flex;
    align-items: center;
    padding: 8px 14px;
    border-radius: 999px;
    font-size: 12.5px;
    font-weight: 600;
    white-space: nowrap;
  }}

  .chip.countdown {{
    background: linear-gradient(90deg, rgba(22, 96, 72, 0.78), rgba(184, 41, 61, 0.66));
    border: 1px solid rgba(255, 230, 163, 0.55);
    color: var(--gold-bright);
  }}

  .chip.navy {{
    background: rgba(8, 28, 60, 0.90);
    border: 1px solid rgba(229, 193, 113, 0.42);
    color: var(--ivory);
  }}

  .chip.gold {{
    background: linear-gradient(180deg, #ebd08c 0%, #c89b44 100%);
    color: #061326;
    border: 1px solid var(--gold-bright);
    box-shadow: 0 6px 18px rgba(229, 193, 113, 0.28);
  }}

  /* Festive Hero Header Stage Snapshot */
  .festive-stage {{
    position: relative;
    z-index: 2;
    flex: 1;
    border-radius: 24px;
    padding: 46px 56px 34px;
    background:
      radial-gradient(680px 260px at 50% 30%, rgba(255, 227, 156, 0.10), transparent 72%),
      linear-gradient(180deg, rgba(10, 32, 68, 0.93) 0%, rgba(4, 14, 32, 0.97) 100%);
    border: 1.5px solid var(--gold-dim);
    box-shadow:
      0 26px 64px rgba(0, 0, 0, 0.60),
      inset 0 1px 0 rgba(255, 230, 163, 0.14);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: space-between;
    text-align: center;
    overflow: hidden;
  }}

  .floral-corner {{
    position: absolute;
    top: 0;
    width: 310px;
    height: 82px;
    pointer-events: none;
  }}
  .floral-corner.left {{ left: 0; }}
  .floral-corner.right {{ right: 0; transform: scaleX(-1); }}

  .tree-corner {{
    position: absolute;
    bottom: -4px;
    width: 176px;
    height: 150px;
    opacity: 0.92;
    pointer-events: none;
  }}
  .tree-corner.left {{ left: -4px; }}
  .tree-corner.right {{ right: -4px; transform: scaleX(-1); }}

  .hero-center {{
    position: relative;
    z-index: 2;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 13px;
    max-width: 960px;
    margin-top: 8px;
  }}

  .season-tag {{
    font-size: 14px;
    letter-spacing: 0.19em;
    text-transform: uppercase;
    color: var(--gold-bright);
    font-weight: 600;
  }}

  h1 {{
    font-family: "YCA Cinzel", Georgia, serif;
    font-size: 54px;
    line-height: 1.12;
    font-weight: 700;
    background: linear-gradient(180deg, #fffdf7 0%, #ffe6a3 60%, #dfb864 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    text-shadow: 0 8px 28px rgba(0, 0, 0, 0.35);
    letter-spacing: 0.015em;
  }}

  .gold-rule {{
    width: 280px;
    height: 1.5px;
    background: linear-gradient(90deg, transparent, rgba(255, 230, 163, 0.85), transparent);
    margin: 2px 0;
  }}

  .greeting-line {{
    font-size: 18px;
    line-height: 1.5;
    color: var(--ice);
    font-weight: 500;
    max-width: 920px;
  }}

  .greeting-line strong {{
    color: var(--gold-bright);
    font-weight: 600;
  }}

  .feature-pills {{
    position: relative;
    z-index: 2;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 14px;
    margin-top: 4px;
  }}

  .feat-pill {{
    display: inline-flex;
    align-items: center;
    gap: 9px;
    padding: 10px 18px;
    border-radius: 12px;
    background: rgba(5, 19, 43, 0.88);
    border: 1px solid rgba(229, 193, 113, 0.38);
    color: var(--ivory);
    font-size: 14.5px;
    font-weight: 600;
    box-shadow: 0 8px 20px rgba(0, 0, 0, 0.32);
  }}

  .feat-pill .dot {{
    width: 9px;
    height: 9px;
    border-radius: 50%;
    background: var(--gold-bright);
    box-shadow: 0 0 10px rgba(255, 230, 163, 0.8);
  }}
  .feat-pill.emerald .dot {{ background: #55d69a; box-shadow: 0 0 10px rgba(85, 214, 154, 0.8); }}
  .feat-pill.crimson .dot {{ background: #f06578; box-shadow: 0 0 10px rgba(240, 101, 120, 0.8); }}

  .motto {{
    position: relative;
    z-index: 2;
    font-family: "YCA Cormorant", Georgia, serif;
    font-style: italic;
    font-size: 24px;
    color: var(--gold-bright);
    letter-spacing: 0.03em;
  }}
</style>
</head>
<body>
  <div class="frame">
    <!-- Subtle Starlight & Snowflakes -->
    <svg class="stars" viewBox="0 0 1200 630" fill="none">
      <circle cx="92" cy="145" r="2.2" fill="#ffe6a3" opacity="0.55"/>
      <circle cx="195" cy="240" r="1.6" fill="#d2e6f9" opacity="0.45"/>
      <circle cx="288" cy="180" r="2.0" fill="#ffe6a3" opacity="0.40"/>
      <circle cx="910" cy="175" r="2.1" fill="#ffe6a3" opacity="0.50"/>
      <circle cx="1015" cy="255" r="1.8" fill="#d2e6f9" opacity="0.45"/>
      <circle cx="1110" cy="152" r="2.2" fill="#ffe6a3" opacity="0.55"/>
      <circle cx="225" cy="480" r="1.8" fill="#ffe6a3" opacity="0.38"/>
      <circle cx="965" cy="470" r="1.8" fill="#ffe6a3" opacity="0.38"/>
      <circle cx="150" cy="360" r="1.5" fill="#d2e6f9" opacity="0.35"/>
      <circle cx="1055" cy="370" r="1.5" fill="#d2e6f9" opacity="0.35"/>
    </svg>

    <!-- Website Masthead Snapshot -->
    <header class="masthead">
      <div class="brand-lockup">
        <div class="logo-medallion">
          <img src="{logo_uri}" alt="YCA Logo" />
        </div>
        <div>
          <div class="brand-eyebrow">Christmas 2026 &bull; Cybersecurity Department</div>
          <div class="brand-name">Yazz Communication Academy Ltd.</div>
        </div>
      </div>

      <div class="header-actions">
        <span class="chip countdown">Merry Christmas &bull; 2027</span>
        <span class="chip navy">Interactive Film</span>
        <span class="chip gold">2027 Safety Certificate</span>
      </div>
    </header>

    <!-- Festive Stage Header Snapshot -->
    <main class="festive-stage">
      <svg class="floral-corner left" viewBox="0 0 260 68" fill="none">
        <path d="M-8 10 Q56 34 134 15 Q186 4 246 14" stroke="#18684e" stroke-width="7" stroke-linecap="round"/>
        <path d="M4 16 Q70 38 152 17" stroke="#248b69" stroke-width="3" stroke-linecap="round"/>
        <path d="M58 18 C64 8 76 10 74 21 C66 24 60 22 58 18Z" fill="#1f7b5b" stroke="#7fd6b1" stroke-width="0.8"/>
        <path d="M74 22 C84 14 92 22 86 30 C77 29 73 25 74 22Z" fill="#175d45" stroke="#7fd6b1" stroke-width="0.8"/>
        <circle cx="72" cy="21" r="3" fill="#e03a50"/><circle cx="77" cy="18" r="2.7" fill="#c7263b"/><circle cx="75" cy="24" r="2.7" fill="#e03a50"/>
        <g transform="translate(28,24)">
          <path d="M0 -18 C5 -10 5 -3 0 0 C-5 -3 -5 -10 0 -18Z" fill="#c8283e" stroke="#ff9aa8" stroke-width="0.6"/>
          <path d="M17 -6 C9 -2 3 0 0 0 C2 -6 9 -9 17 -6Z" fill="#b42034"/>
          <path d="M11 15 C3 10 0 4 0 0 C6 2 10 7 11 15Z" fill="#d33148"/>
          <path d="M-11 15 C-10 7 -6 2 0 0 C0 4 -3 10 -11 15Z" fill="#b42034"/>
          <path d="M-17 -6 C-9 -9 -2 -6 0 0 C-3 0 -9 -2 -17 -6Z" fill="#d33148"/>
          <circle cx="0" cy="0" r="3.6" fill="#ffe6a3"/>
        </g>
        <g transform="translate(120,21)">
          <path d="M0 -12 C4 -6 4 -2 0 0 C-4 -2 -4 -6 0 -12Z" fill="#fff6df"/>
          <path d="M11 -4 C6 -1 2 0 0 0 C1 -4 6 -6 11 -4Z" fill="#f7e3b5"/>
          <path d="M7 10 C2 7 0 3 0 0 C4 1 7 5 7 10Z" fill="#fff6df"/>
          <path d="M-7 10 C-7 5 -4 1 0 0 C0 3 -2 7 -7 10Z" fill="#f7e3b5"/>
          <path d="M-11 -4 C-6 -6 -1 -4 0 0 C-2 0 -6 -1 -11 -4Z" fill="#fff6df"/>
          <circle cx="0" cy="0" r="2.6" fill="#e5c171"/>
        </g>
        <line x1="164" y1="14" x2="164" y2="33" stroke="#e5c171" stroke-width="1.4"/>
        <circle cx="164" cy="39" r="6.5" fill="#b8293d" stroke="#ffe6a3" stroke-width="1.3"/>
        <line x1="204" y1="11" x2="204" y2="27" stroke="#e5c171" stroke-width="1.4"/>
        <circle cx="204" cy="32" r="5" fill="#e5c171" stroke="#fff8e8" stroke-width="1.2"/>
        <circle cx="236" cy="18" r="2.5" fill="#ffe6a3"/>
      </svg>

      <svg class="floral-corner right" viewBox="0 0 260 68" fill="none">
        <path d="M-8 10 Q56 34 134 15 Q186 4 246 14" stroke="#18684e" stroke-width="7" stroke-linecap="round"/>
        <path d="M4 16 Q70 38 152 17" stroke="#248b69" stroke-width="3" stroke-linecap="round"/>
        <path d="M58 18 C64 8 76 10 74 21 C66 24 60 22 58 18Z" fill="#1f7b5b" stroke="#7fd6b1" stroke-width="0.8"/>
        <path d="M74 22 C84 14 92 22 86 30 C77 29 73 25 74 22Z" fill="#175d45" stroke="#7fd6b1" stroke-width="0.8"/>
        <circle cx="72" cy="21" r="3" fill="#e03a50"/><circle cx="77" cy="18" r="2.7" fill="#c7263b"/><circle cx="75" cy="24" r="2.7" fill="#e03a50"/>
        <g transform="translate(28,24)">
          <path d="M0 -18 C5 -10 5 -3 0 0 C-5 -3 -5 -10 0 -18Z" fill="#c8283e" stroke="#ff9aa8" stroke-width="0.6"/>
          <path d="M17 -6 C9 -2 3 0 0 0 C2 -6 9 -9 17 -6Z" fill="#b42034"/>
          <path d="M11 15 C3 10 0 4 0 0 C6 2 10 7 11 15Z" fill="#d33148"/>
          <path d="M-11 15 C-10 7 -6 2 0 0 C0 4 -3 10 -11 15Z" fill="#b42034"/>
          <path d="M-17 -6 C-9 -9 -2 -6 0 0 C-3 0 -9 -2 -17 -6Z" fill="#d33148"/>
          <circle cx="0" cy="0" r="3.6" fill="#ffe6a3"/>
        </g>
        <g transform="translate(120,21)">
          <path d="M0 -12 C4 -6 4 -2 0 0 C-4 -2 -4 -6 0 -12Z" fill="#fff6df"/>
          <path d="M11 -4 C6 -1 2 0 0 0 C1 -4 6 -6 11 -4Z" fill="#f7e3b5"/>
          <path d="M7 10 C2 7 0 3 0 0 C4 1 7 5 7 10Z" fill="#fff6df"/>
          <path d="M-7 10 C-7 5 -4 1 0 0 C0 3 -2 7 -7 10Z" fill="#f7e3b5"/>
          <path d="M-11 -4 C-6 -6 -1 -4 0 0 C-2 0 -6 -1 -11 -4Z" fill="#fff6df"/>
          <circle cx="0" cy="0" r="2.6" fill="#e5c171"/>
        </g>
        <line x1="164" y1="14" x2="164" y2="33" stroke="#e5c171" stroke-width="1.4"/>
        <circle cx="164" cy="39" r="6.5" fill="#b8293d" stroke="#ffe6a3" stroke-width="1.3"/>
        <line x1="204" y1="11" x2="204" y2="27" stroke="#e5c171" stroke-width="1.4"/>
        <circle cx="204" cy="32" r="5" fill="#e5c171" stroke="#fff8e8" stroke-width="1.2"/>
        <circle cx="236" cy="18" r="2.5" fill="#ffe6a3"/>
      </svg>

      <svg class="tree-corner left" viewBox="0 0 150 130" fill="none">
        <polygon points="44,12 18,52 70,52" fill="#155d45" stroke="#47a885" stroke-width="1"/>
        <polygon points="44,34 12,82 76,82" fill="#124e3a" stroke="#47a885" stroke-width="1"/>
        <polygon points="44,60 6,114 82,114" fill="#0e4130" stroke="#47a885" stroke-width="1"/>
        <rect x="38" y="114" width="12" height="14" fill="#6b4426"/>
        <polygon points="44,2 47,9 54,9 48,13 50,20 44,16 38,20 40,13 34,9 41,9" fill="#ffe6a3"/>
        <circle cx="38" cy="44" r="2.5" fill="#ffe6a3"/><circle cx="52" cy="68" r="2.6" fill="#e03a50"/>
        <circle cx="30" cy="74" r="2.4" fill="#ffe6a3"/><circle cx="58" cy="98" r="2.6" fill="#ffe6a3"/>
        <circle cx="24" cy="102" r="2.5" fill="#e03a50"/>
        <rect x="78" y="96" width="28" height="24" rx="3" fill="#b8293d" stroke="#ffe6a3" stroke-width="1.2"/>
        <rect x="90" y="96" width="4" height="24" fill="#ffe6a3"/>
        <rect x="78" y="106" width="28" height="4" fill="#ffe6a3"/>
        <g transform="translate(118,112)">
          <circle cx="0" cy="-7" r="5" fill="#d33148"/><circle cx="7" cy="0" r="5" fill="#c8283e"/>
          <circle cx="-7" cy="0" r="5" fill="#c8283e"/><circle cx="0" cy="7" r="5" fill="#d33148"/>
          <circle cx="0" cy="0" r="3" fill="#ffe6a3"/>
        </g>
      </svg>

      <svg class="tree-corner right" viewBox="0 0 150 130" fill="none">
        <polygon points="44,12 18,52 70,52" fill="#155d45" stroke="#47a885" stroke-width="1"/>
        <polygon points="44,34 12,82 76,82" fill="#124e3a" stroke="#47a885" stroke-width="1"/>
        <polygon points="44,60 6,114 82,114" fill="#0e4130" stroke="#47a885" stroke-width="1"/>
        <rect x="38" y="114" width="12" height="14" fill="#6b4426"/>
        <polygon points="44,2 47,9 54,9 48,13 50,20 44,16 38,20 40,13 34,9 41,9" fill="#ffe6a3"/>
        <circle cx="38" cy="44" r="2.5" fill="#ffe6a3"/><circle cx="52" cy="68" r="2.6" fill="#e03a50"/>
        <circle cx="30" cy="74" r="2.4" fill="#ffe6a3"/><circle cx="58" cy="98" r="2.6" fill="#ffe6a3"/>
        <circle cx="24" cy="102" r="2.5" fill="#e03a50"/>
        <rect x="78" y="96" width="28" height="24" rx="3" fill="#1b6b50" stroke="#ffe6a3" stroke-width="1.2"/>
        <rect x="90" y="96" width="4" height="24" fill="#ffe6a3"/>
        <rect x="78" y="106" width="28" height="4" fill="#ffe6a3"/>
        <g transform="translate(118,112)">
          <circle cx="0" cy="-7" r="5" fill="#fff6df"/><circle cx="7" cy="0" r="5" fill="#f7e3b5"/>
          <circle cx="-7" cy="0" r="5" fill="#f7e3b5"/><circle cx="0" cy="7" r="5" fill="#fff6df"/>
          <circle cx="0" cy="0" r="3" fill="#e5c171"/>
        </g>
      </svg>

      <div class="hero-center">
        <div class="season-tag">&#10022; Season's Greetings &bull; Abuja, Nigeria &bull; Vision 2027</div>
        <h1>A Secure Christmas,<br/>A Brighter Tomorrow</h1>
        <div class="gold-rule"></div>
        <p class="greeting-line">
          Merry Christmas 2026 &amp; Happy New Year 2027 from <strong>Yazz Communication Academy Ltd.</strong><br/>
          Watch our holiday film &amp; earn your <strong>2027 Digital Safety Certificate</strong>
        </p>
      </div>

      <div class="feature-pills">
        <div class="feat-pill"><span class="dot"></span>16:9 &amp; 9:16 Holiday Film</div>
        <div class="feat-pill emerald"><span class="dot"></span>Digital Safety Challenge</div>
        <div class="feat-pill crimson"><span class="dot"></span>2027 Safety Certificate</div>
      </div>

      <div class="motto">Be Inspired &bull; Learn Today &bull; Lead Tomorrow</div>
    </main>
  </div>
</body>
</html>
"""


def main() -> None:
    TMP_DIR.mkdir(parents=True, exist_ok=True)
    tmp_html = TMP_DIR / "header_preview_render.html"
    tmp_png = TMP_DIR / "header_preview_render.png"
    tmp_html.write_text(build_preview_html(), encoding="utf-8")

    subprocess.run(
        [
            "chromium-browser",
            "--headless",
            "--disable-gpu",
            "--no-sandbox",
            "--force-device-scale-factor=1",
            "--window-size=1200,630",
            f"--screenshot={tmp_png}",
            f"file://{tmp_html}",
        ],
        check=True,
        capture_output=True,
    )

    with Image.open(tmp_png) as img:
        rgb = img.convert("RGB")
        if rgb.size != (1200, 630):
            rgb = rgb.resize((1200, 630), Image.Resampling.LANCZOS)
        rgb.save(OUT_JPG, format="JPEG", quality=92, optimize=True, progressive=True)

    print(f"Generated {OUT_JPG} ({OUT_JPG.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
