#!/usr/bin/env python3
"""Generate the editable SVG artwork for YCA Christmas 2026, Scene 01.

The SVGs are the visual source of truth.  The renderer rasterises them with
rsvg-convert; nothing in this file touches the original logo or the legacy
renderer.  Run from anywhere:

    python3 scenes/scene_01_intro/source/make_scene_art.py
"""
from __future__ import annotations

import base64
import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PROJECT = ROOT.parents[2]
LOGO = PROJECT / "assets" / "logo" / "yca_logo.png"
SEED = 2026


def star_path(cx: float, cy: float, outer: float, inner: float, angle_deg: float = 0.0) -> str:
    """A smooth four-point star made from quadratic curves."""
    a0 = math.radians(angle_deg - 90)
    tips = [
        (cx + math.cos(a0 + i * math.pi / 2) * outer,
         cy + math.sin(a0 + i * math.pi / 2) * outer)
        for i in range(4)
    ]
    controls = [
        (cx + math.cos(a0 + math.pi / 4 + i * math.pi / 2) * inner,
         cy + math.sin(a0 + math.pi / 4 + i * math.pi / 2) * inner)
        for i in range(4)
    ]
    def f(v: tuple[float, float]) -> str:
        return f"{v[0]:.2f} {v[1]:.2f}"
    parts = [f"M{f(tips[0])}"]
    for i in range(4):
        parts.append(f"Q{f(controls[i])} {f(tips[(i + 1) % 4])}")
    parts.append("Z")
    return " ".join(parts)


def write_background() -> None:
    rng = random.Random(SEED)
    w, h = 1920, 1080

    stars = []
    for _ in range(150):
        x = rng.uniform(20, w - 20)
        y = rng.uniform(20, 760)
        # Keep the immediate title/logo zone quieter.
        if 720 < x < 1200 and 480 < y < 780:
            continue
        r = rng.uniform(0.55, 2.25)
        op = rng.uniform(0.18, 0.82)
        warm = rng.random() < 0.28
        colour = "#FFE6AD" if warm else "#D5E7FF"
        stars.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="{colour}" opacity="{op:.2f}"/>')
        if r > 1.8 and rng.random() < 0.35:
            arm = r * 4.2
            stars.append(
                f'<path d="M{x:.1f} {y-arm:.1f} L{x+arm*0.28:.1f} {y:.1f} '
                f'L{x:.1f} {y+arm:.1f} L{x-arm*0.28:.1f} {y:.1f} Z" '
                f'fill="{colour}" opacity="{op*0.45:.2f}"/>'
            )

    pines = []
    pine_x = [70, 125, 190, 255, 330, 405, 470, 1510, 1580, 1650, 1725, 1795, 1860]
    for x in pine_x:
        base_y = rng.uniform(915, 985)
        scale = rng.uniform(0.55, 1.18)
        pines.append(f'<use href="#pine" transform="translate({x} {base_y:.1f}) scale({scale:.2f})" opacity="{rng.uniform(0.55, 0.92):.2f}"/>')

    windows = []
    for x in [250, 272, 300, 318, 340, 1510, 1534, 1560, 1582, 1608, 1632]:
        y = rng.uniform(898, 925)
        windows.append(
            f'<rect x="{x}" y="{y:.1f}" width="5" height="7" rx="1" fill="#FFC967" '
            f'opacity="{rng.uniform(0.45, 0.9):.2f}" filter="url(#soft)"/>'
        )

    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#01040c"/>
      <stop offset="28%" stop-color="#03132b"/>
      <stop offset="58%" stop-color="#072b5c"/>
      <stop offset="82%" stop-color="#04162f"/>
      <stop offset="100%" stop-color="#010711"/>
    </linearGradient>
    <radialGradient id="royalGlow" cx="50%" cy="30%" r="62%">
      <stop offset="0%" stop-color="#1E67BE" stop-opacity=".55"/>
      <stop offset="38%" stop-color="#0A3A80" stop-opacity=".30"/>
      <stop offset="72%" stop-color="#04162f" stop-opacity=".08"/>
      <stop offset="100%" stop-color="#01040c" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="goldHorizon" cx="50%" cy="88%" r="55%">
      <stop offset="0%" stop-color="#A87927" stop-opacity=".30"/>
      <stop offset="45%" stop-color="#5B3D12" stop-opacity=".12"/>
      <stop offset="100%" stop-color="#02070f" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="halo" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#FFE7A6" stop-opacity=".34"/>
      <stop offset="42%" stop-color="#F2B94D" stop-opacity=".11"/>
      <stop offset="100%" stop-color="#F2B94D" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="shaft" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FFD77A" stop-opacity=".30"/>
      <stop offset="55%" stop-color="#D69A36" stop-opacity=".07"/>
      <stop offset="100%" stop-color="#0A2D5C" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="rim" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#C9973E" stop-opacity="0"/>
      <stop offset="45%" stop-color="#F2C76E" stop-opacity=".62"/>
      <stop offset="55%" stop-color="#FFE3A3" stop-opacity=".78"/>
      <stop offset="100%" stop-color="#C9973E" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="hillBack" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#092546"/>
      <stop offset="100%" stop-color="#031126"/>
    </linearGradient>
    <linearGradient id="hillMid" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#071d39"/>
      <stop offset="100%" stop-color="#020d1f"/>
    </linearGradient>
    <linearGradient id="hillFront" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#05182f"/>
      <stop offset="100%" stop-color="#010814"/>
    </linearGradient>
    <radialGradient id="vignette" cx="50%" cy="46%" r="72%">
      <stop offset="0%" stop-color="#000000" stop-opacity="0"/>
      <stop offset="62%" stop-color="#000000" stop-opacity=".08"/>
      <stop offset="86%" stop-color="#000000" stop-opacity=".42"/>
      <stop offset="100%" stop-color="#000000" stop-opacity=".78"/>
    </radialGradient>
    <filter id="blur10" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="10"/></filter>
    <filter id="blur22" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="22"/></filter>
    <filter id="blur40" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="40"/></filter>
    <filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="1.2"/></filter>
    <path id="pine" d="M0 0 L-18 42 L-8 42 L-25 82 L-11 82 L-31 128 L31 128 L11 82 L25 82 L8 42 L18 42 Z" fill="#010814"/>
  </defs>

  <rect width="1920" height="1080" fill="url(#sky)"/>
  <rect width="1920" height="1080" fill="url(#royalGlow)"/>
  <rect width="1920" height="1080" fill="url(#goldHorizon)"/>

  <!-- Atmospheric depth behind the star. -->
  <circle cx="960" cy="318" r="430" fill="url(#halo)" filter="url(#blur40)" opacity=".85"/>
  <path d="M960 300 L690 1080 L1230 1080 Z" fill="url(#shaft)" filter="url(#blur40)" opacity=".55"/>

  <!-- Deep-sky dust. -->
  <ellipse cx="520" cy="420" rx="430" ry="180" fill="#0B4C99" opacity=".09" filter="url(#blur40)"/>
  <ellipse cx="1430" cy="330" rx="380" ry="150" fill="#174F91" opacity=".08" filter="url(#blur40)"/>

  <!-- Distant stars. -->
  <g>
    {''.join(stars)}
  </g>

  <!-- Snow-covered horizon and pines. -->
  <path d="M0 884 C260 842 480 892 720 874 C980 854 1160 892 1400 872 C1600 856 1770 886 1920 862 L1920 1080 L0 1080 Z" fill="url(#hillBack)"/>
  <path d="M0 884 C260 842 480 892 720 874 C980 854 1160 892 1400 872 C1600 856 1770 886 1920 862" fill="none" stroke="url(#rim)" stroke-width="3" opacity=".38" filter="url(#soft)"/>
  <g>{''.join(pines)}</g>
  <g>{''.join(windows)}</g>
  <path d="M0 944 C330 902 600 962 940 936 C1240 914 1500 970 1920 926 L1920 1080 L0 1080 Z" fill="url(#hillMid)"/>
  <path d="M0 944 C330 902 600 962 940 936 C1240 914 1500 970 1920 926" fill="none" stroke="url(#rim)" stroke-width="2.4" opacity=".28" filter="url(#soft)"/>
  <path d="M0 1012 C360 968 650 1032 1000 994 C1320 960 1600 1016 1920 986 L1920 1080 L0 1080 Z" fill="url(#hillFront)"/>
  <path d="M0 1012 C360 968 650 1032 1000 994 C1320 960 1600 1016 1920 986" fill="none" stroke="#BFD9F5" stroke-width="2" opacity=".10" filter="url(#soft)"/>

  <rect width="1920" height="1080" fill="url(#vignette)"/>
</svg>
'''
    (ROOT / "scene_01_background.svg").write_text(svg, encoding="utf-8")
    print("wrote scene_01_background.svg")


def write_star() -> None:
    main = star_path(600, 600, 468, 104, 0)
    secondary = star_path(600, 600, 286, 72, 45)
    sparkles = []
    for x, y, s in [(218, 212, 1.0), (960, 210, .8), (1005, 870, .75), (252, 905, .65), (905, 1005, .55)]:
        sparkles.append(star_path(x, y, 22 * s, 5.5 * s, 0))

    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1200" viewBox="0 0 1200 1200">
  <defs>
    <radialGradient id="core" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="28%" stop-color="#FFF8DF"/>
      <stop offset="60%" stop-color="#FFD87C" stop-opacity=".92"/>
      <stop offset="100%" stop-color="#F0A92E" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="gold" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FFF7D8"/>
      <stop offset="34%" stop-color="#FFE19A"/>
      <stop offset="70%" stop-color="#F4C15C"/>
      <stop offset="100%" stop-color="#D99A31"/>
    </linearGradient>
    <radialGradient id="halo" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#FFE3A0" stop-opacity=".50"/>
      <stop offset="40%" stop-color="#F5B94E" stop-opacity=".16"/>
      <stop offset="100%" stop-color="#F5B94E" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="body" cx="50%" cy="50%" r="58%">
      <stop offset="0%" stop-color="#FFFDF2"/>
      <stop offset="38%" stop-color="#FFEAB4"/>
      <stop offset="72%" stop-color="#F7C968"/>
      <stop offset="100%" stop-color="#DE9F36"/>
    </radialGradient>
    <linearGradient id="streak" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#FFD77A" stop-opacity="0"/>
      <stop offset="42%" stop-color="#FFEBC0" stop-opacity=".55"/>
      <stop offset="50%" stop-color="#FFFFFF" stop-opacity=".95"/>
      <stop offset="58%" stop-color="#FFEBC0" stop-opacity=".55"/>
      <stop offset="100%" stop-color="#FFD77A" stop-opacity="0"/>
    </linearGradient>
    <filter id="blur8" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="8"/></filter>
    <filter id="blur20" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="20"/></filter>
    <filter id="blur46" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="46"/></filter>
  </defs>

  <circle cx="600" cy="600" r="300" fill="url(#halo)" filter="url(#blur46)" opacity=".62"/>
  <ellipse cx="600" cy="600" rx="500" ry="7" fill="url(#streak)" filter="url(#blur8)" opacity=".40"/>
  <path d="{secondary}" fill="url(#gold)" opacity=".22" filter="url(#blur8)"/>
  <path d="{main}" fill="url(#gold)" opacity=".22" filter="url(#blur20)"/>
  <path d="{main}" fill="url(#body)" stroke="#FFF6D8" stroke-width="2" stroke-opacity=".55"/>
  <circle cx="600" cy="600" r="76" fill="url(#core)" filter="url(#blur8)"/>
  <circle cx="600" cy="600" r="27" fill="#FFFFFF"/>
  <g fill="#FFE6A6" opacity=".62">
    {''.join(f'<path d="{p}" opacity="{.35 + .15*(i%3)}" filter="url(#blur8)"/>' for i, p in enumerate(sparkles))}
  </g>
</svg>
'''
    (ROOT / "christmas_star.svg").write_text(svg, encoding="utf-8")
    print("wrote christmas_star.svg")


def write_medallion() -> None:
    logo_b64 = base64.b64encode(LOGO.read_bytes()).decode("ascii")
    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
     width="1024" height="1024" viewBox="0 0 1024 1024">
  <defs>
    <radialGradient id="disc" cx="42%" cy="34%" r="72%">
      <stop offset="0%" stop-color="#FFFDF6"/>
      <stop offset="58%" stop-color="#F8EFD9"/>
      <stop offset="100%" stop-color="#E4CE9C"/>
    </radialGradient>
    <radialGradient id="halo" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#FFD98C" stop-opacity=".58"/>
      <stop offset="48%" stop-color="#E9B85A" stop-opacity=".20"/>
      <stop offset="100%" stop-color="#E9B85A" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="ring" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FFE7AE"/>
      <stop offset="38%" stop-color="#C59A45"/>
      <stop offset="66%" stop-color="#F6D88E"/>
      <stop offset="100%" stop-color="#A97B28"/>
    </linearGradient>
    <filter id="blur14" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>
    <filter id="blur2" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="2"/></filter>
  </defs>

  <circle cx="512" cy="512" r="474" fill="url(#halo)" filter="url(#blur14)"/>
  <circle cx="512" cy="512" r="428" fill="url(#disc)"/>
  <circle cx="512" cy="512" r="428" fill="none" stroke="url(#ring)" stroke-width="12"/>
  <circle cx="512" cy="512" r="408" fill="none" stroke="#FFF3CE" stroke-width="2" opacity=".9"/>
  <circle cx="512" cy="512" r="442" fill="none" stroke="#F8D894" stroke-width="1.5" opacity=".40" filter="url(#blur2)"/>

  <!-- The supplied YCA monogram is embedded unmodified. -->
  <image x="222" y="204" width="580" height="608" preserveAspectRatio="xMidYMid meet"
         xlink:href="data:image/png;base64,{logo_b64}" href="data:image/png;base64,{logo_b64}"/>
</svg>
'''
    (ROOT / "logo_medallion.svg").write_text(svg, encoding="utf-8")
    print("wrote logo_medallion.svg")


if __name__ == "__main__":
    write_background()
    write_star()
    write_medallion()
