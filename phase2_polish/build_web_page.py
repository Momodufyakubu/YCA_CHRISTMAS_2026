#!/usr/bin/env python3
"""
Builds exports/web/yca_christmas_2026_video_page.html with:
- Official untouched assets/logo/yca_logo.png embedded as an exact PNG data URI
  (guarantees display on website & certificate even offline / Android content://)
- Festive Christmas flowers (poinsettias, winter blooms, holly), Christmas trees,
  wrapped gifts, bells, falling snow & gold starlight
- Compact low-scroll single-viewport split layout with 3-tab studio
- Live YCA contact links: WhatsApp +2349079869903, Email services@yca-abuja.com,
  Website https://yca-abuja.com
"""
from __future__ import annotations

import base64
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOGO_PATH = ROOT / "assets" / "logo" / "yca_logo.png"
OUT_HTML = ROOT / "exports" / "web" / "yca_christmas_2026_video_page.html"


def build_html() -> str:
    logo_b64 = base64.b64encode(LOGO_PATH.read_bytes()).decode("ascii")
    logo_data_uri = f"data:image/png;base64,{logo_b64}"

    html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>A Secure Christmas, A Brighter Tomorrow | Yazz Communication Academy Ltd.</title>
  <meta name="description" content="Merry Christmas 2026 &amp; Happy New Year 2027 from Yazz Communication Academy Ltd. Watch 'A Secure Christmas, A Brighter Tomorrow' and earn your 2027 Digital Safety Certificate." />
  <meta name="keywords" content="Yazz Communication Academy, YCA, Cybersecurity Department, Digital Safety, Cybersecurity Awareness, A Secure Christmas A Brighter Tomorrow, Christmas 2026, New Year 2027, Abuja, Nigeria" />
  <meta name="author" content="Yazz Communication Academy Ltd." />
  <meta name="robots" content="index, follow, max-video-preview:-1, max-image-preview:large" />
  <meta name="theme-color" content="#030d1e" />
  <link rel="canonical" href="https://momodufyakubu.github.io/YCA_CHRISTMAS_2026/exports/web/yca_christmas_2026_video_page.html" />
  <link rel="icon" type="image/png" href="__LOGO_DATA_URI__" />

  <!-- Open Graph / Facebook / LinkedIn / WhatsApp Preview -->
  <meta property="og:site_name" content="Yazz Communication Academy" />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="https://momodufyakubu.github.io/YCA_CHRISTMAS_2026/exports/web/yca_christmas_2026_video_page.html" />
  <meta property="og:title" content="A Secure Christmas, A Brighter Tomorrow — Yazz Communication Academy Ltd." />
  <meta property="og:description" content="Merry Christmas 2026 &amp; Happy New Year 2027 from Yazz Communication Academy Ltd. Watch 'A Secure Christmas, A Brighter Tomorrow' and earn your 2027 Digital Safety Certificate." />
  <meta property="og:image" content="https://momodufyakubu.github.io/YCA_CHRISTMAS_2026/exports/thumbnails/YCA_Christmas_2026_header_preview.jpg" />
  <meta property="og:image:secure_url" content="https://momodufyakubu.github.io/YCA_CHRISTMAS_2026/exports/thumbnails/YCA_Christmas_2026_header_preview.jpg" />
  <meta property="og:image:type" content="image/jpeg" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:image:alt" content="Yazz Communication Academy Ltd. — Merry Christmas 2026 &amp; Happy New Year 2027 Header Preview" />

  <!-- Twitter / X Card -->
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="A Secure Christmas, A Brighter Tomorrow — Yazz Communication Academy Ltd." />
  <meta name="twitter:description" content="Merry Christmas 2026 &amp; Happy New Year 2027 from Yazz Communication Academy Ltd. Watch 'A Secure Christmas, A Brighter Tomorrow' and earn your 2027 Digital Safety Certificate." />
  <meta name="twitter:image" content="https://momodufyakubu.github.io/YCA_CHRISTMAS_2026/exports/thumbnails/YCA_Christmas_2026_header_preview.jpg" />
  <meta name="twitter:image:alt" content="Yazz Communication Academy Ltd. — Merry Christmas 2026 &amp; Happy New Year 2027 Header Preview" />

  <!-- Google / Bing Rich Video Search Structured Data -->
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@graph": [
      {
        "@type": "EducationalOrganization",
        "@id": "#yazz-communication-academy",
        "name": "Yazz Communication Academy Ltd.",
        "alternateName": ["YCA", "Yazz Communication Academy"],
        "url": "https://yca-abuja.com",
        "email": "services@yca-abuja.com",
        "telephone": "+2349079869903",
        "department": {
          "@type": "Organization",
          "name": "Cybersecurity Department"
        },
        "slogan": "Be Inspired • Learn Today • Lead Tomorrow"
      },
      {
        "@type": "VideoObject",
        "name": "A Secure Christmas, A Brighter Tomorrow — Yazz Communication Academy (Christmas 2026 / New Year 2027)",
        "description": "Official Christmas 2026 and New Year 2027 film by Yazz Communication Academy Ltd. (Cybersecurity Department), sharing holiday warmth, practical cybersecurity awareness (strong passwords, safe clicking, personal privacy), and an inspiring vision for 2027.",
        "thumbnailUrl": [
          "https://momodufyakubu.github.io/YCA_CHRISTMAS_2026/exports/thumbnails/YCA_Christmas_2026_cinematic_thumbnail.jpg"
        ],
        "contentUrl": "https://momodufyakubu.github.io/YCA_CHRISTMAS_2026/exports/mp4/Yazz_Communication_Academy_Christmas_2026_A_Secure_Christmas_A_Brighter_Tomorrow.mp4",
        "encodingFormat": "video/mp4",
        "uploadDate": "2026-12-13T12:00:00Z",
        "duration": "PT1M9S",
        "inLanguage": "en-NG",
        "isFamilyFriendly": true,
        "keywords": "Yazz Communication Academy, YCA, yca-abuja.com, Cybersecurity Awareness, Digital Safety, Christmas 2026, New Year 2027, Be Inspired Learn Today Lead Tomorrow",
        "creator": { "@id": "#yazz-communication-academy" },
        "publisher": { "@id": "#yazz-communication-academy" }
      }
    ]
  }
  </script>

  <style>
    @font-face {
      font-family: "YCA Cinzel";
      src: url("../../assets/fonts/Cinzel-600.ttf") format("truetype");
      font-weight: 600;
      font-display: swap;
    }
    @font-face {
      font-family: "YCA Cinzel";
      src: url("../../assets/fonts/Cinzel-700.ttf") format("truetype");
      font-weight: 700;
      font-display: swap;
    }
    @font-face {
      font-family: "YCA Montserrat";
      src: url("../../assets/fonts/Montserrat-400.ttf") format("truetype");
      font-weight: 400;
      font-display: swap;
    }
    @font-face {
      font-family: "YCA Montserrat";
      src: url("../../assets/fonts/Montserrat-500.ttf") format("truetype");
      font-weight: 500;
      font-display: swap;
    }
    @font-face {
      font-family: "YCA Montserrat";
      src: url("../../assets/fonts/Montserrat-600.ttf") format("truetype");
      font-weight: 600;
      font-display: swap;
    }
    @font-face {
      font-family: "YCA Cormorant";
      src: url("../../assets/fonts/CormorantGaramond-400-Italic.ttf") format("truetype");
      font-weight: 400;
      font-style: italic;
      font-display: swap;
    }

    :root {
      --navy-deep: #020917;
      --navy: #071936;
      --gold: #e5c171;
      --gold-bright: #ffe6a3;
      --gold-dim: rgba(229, 193, 113, 0.34);
      --crimson: #b8293d;
      --evergreen: #166048;
      --ivory: #fff8e8;
      --ice: #d2e6f9;
      --muted: #98b4d2;
      --ok: #55d69a;
      --warn: #f07b7b;
    }

    * { box-sizing: border-box; }

    body {
      margin: 0;
      min-height: 100vh;
      font-family: "YCA Montserrat", system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
      color: var(--ivory);
      line-height: 1.45;
      background:
        radial-gradient(960px 420px at 50% -6%, rgba(255, 224, 148, 0.18), transparent 64%),
        radial-gradient(700px 520px at 8% 12%, rgba(22, 96, 72, 0.32), transparent 62%),
        radial-gradient(720px 520px at 92% 18%, rgba(184, 41, 61, 0.24), transparent 62%),
        radial-gradient(900px 640px at 50% 100%, rgba(18, 66, 138, 0.28), transparent 65%),
        linear-gradient(180deg, #041128 0%, #020815 100%);
      overflow-x: hidden;
    }

    #snowCanvas {
      position: fixed;
      inset: 0;
      width: 100%;
      height: 100%;
      pointer-events: none;
      z-index: 0;
    }

    .app-shell {
      position: relative;
      z-index: 1;
      max-width: 1260px;
      margin: 0 auto;
      padding: 10px 14px 18px;
      display: grid;
      gap: 11px;
    }

    /* Compact Festive Masthead */
    .masthead {
      position: relative;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 10px 14px;
      padding: 10px 16px;
      border-radius: 16px;
      background: linear-gradient(125deg, rgba(10, 32, 68, 0.94), rgba(5, 17, 38, 0.95));
      border: 1px solid var(--gold-dim);
      box-shadow: 0 14px 36px rgba(0, 0, 0, 0.45);
      backdrop-filter: blur(10px);
    }

    .brand-lockup {
      display: flex;
      align-items: center;
      gap: 12px;
      min-width: 0;
    }

    .logo-medallion {
      width: 52px;
      height: 52px;
      flex-shrink: 0;
      border-radius: 50%;
      padding: 2.5px;
      background: linear-gradient(145deg, var(--gold-bright), #9e7328);
      box-shadow: 0 0 20px rgba(255, 227, 156, 0.34);
    }

    .logo-medallion img {
      width: 100%;
      height: 100%;
      border-radius: 50%;
      background: #fff;
      object-fit: contain;
      display: block;
    }

    .brand-eyebrow {
      font-size: 10.5px;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: var(--gold-bright);
      font-weight: 600;
    }

    .brand-name {
      font-family: "YCA Cinzel", Georgia, serif;
      font-size: clamp(14.5px, 2vw, 19px);
      font-weight: 700;
      color: var(--ivory);
    }

    .header-actions {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 7px;
    }

    .countdown-chip {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 6px 11px;
      border-radius: 999px;
      background: linear-gradient(90deg, rgba(22, 96, 72, 0.65), rgba(184, 41, 61, 0.52));
      border: 1px solid rgba(255, 230, 163, 0.46);
      color: var(--gold-bright);
      font-size: 11.5px;
      font-weight: 600;
      font-variant-numeric: tabular-nums;
      white-space: nowrap;
    }

    .pill-link {
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      gap: 5px;
      padding: 6px 11px;
      border-radius: 999px;
      font-size: 11.5px;
      font-weight: 600;
      color: var(--ivory);
      background: rgba(8, 28, 60, 0.85);
      border: 1px solid rgba(229, 193, 113, 0.38);
      cursor: pointer;
      font-family: inherit;
      transition: all 0.18s ease;
      white-space: nowrap;
    }

    .pill-link:hover {
      border-color: var(--gold-bright);
      background: rgba(229, 193, 113, 0.16);
      color: var(--gold-bright);
    }

    .pill-link.gold {
      background: linear-gradient(180deg, #ebd08c 0%, #c89b44 100%);
      color: #061326;
      border-color: var(--gold-bright);
    }

    /* Main Festive Stage with Flowers, Trees, Ornaments & Gifts */
    .festive-stage {
      position: relative;
      border-radius: 20px;
      padding: 46px 18px 28px;
      background: linear-gradient(180deg, rgba(9, 29, 62, 0.92) 0%, rgba(4, 14, 32, 0.96) 100%);
      border: 1px solid var(--gold-dim);
      box-shadow: 0 26px 64px rgba(0, 0, 0, 0.58);
      overflow: hidden;
    }

    /* Top Botanical Floral & Evergreen Garland Corners */
    .floral-corner {
      position: absolute;
      top: 0;
      width: 240px;
      height: 62px;
      pointer-events: none;
      z-index: 1;
    }
    .floral-corner.left { left: 0; }
    .floral-corner.right { right: 0; transform: scaleX(-1); }

    /* Bottom Corner Christmas Trees, Flowers & Gifts */
    .tree-corner {
      position: absolute;
      bottom: -2px;
      width: 132px;
      height: 112px;
      pointer-events: none;
      opacity: 0.85;
      z-index: 0;
    }
    .tree-corner.left { left: -4px; }
    .tree-corner.right { right: -4px; transform: scaleX(-1); }

    .stage-top {
      position: relative;
      z-index: 2;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 10px 14px;
      margin-bottom: 12px;
      padding: 0 4px;
    }

    .title-group {
      min-width: 0;
      flex: 1 1 420px;
    }

    .season-tag {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      font-size: 10.5px;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: var(--gold-bright);
      font-weight: 600;
      margin-bottom: 3px;
    }

    h1 {
      margin: 0;
      font-family: "YCA Cinzel", Georgia, serif;
      font-size: clamp(20px, 2.7vw, 30px);
      line-height: 1.15;
      background: linear-gradient(180deg, #fffaf0 0%, #f4d692 100%);
      -webkit-background-clip: text;
      background-clip: text;
      color: transparent;
    }

    .format-switch {
      display: inline-flex;
      padding: 3px;
      border-radius: 11px;
      background: rgba(3, 11, 25, 0.88);
      border: 1px solid rgba(229, 193, 113, 0.35);
      gap: 4px;
      flex-shrink: 0;
    }

    .fmt-btn {
      border: 0;
      background: transparent;
      color: var(--muted);
      font-family: inherit;
      font-size: 12px;
      font-weight: 600;
      padding: 7px 12px;
      border-radius: 8px;
      cursor: pointer;
      transition: all 0.18s ease;
    }

    .fmt-btn.active {
      background: linear-gradient(180deg, #ebd08c 0%, #c89b44 100%);
      color: #061326;
    }

    /* Desktop 2-Column Single-Screen Layout */
    .workspace-grid {
      position: relative;
      z-index: 2;
      display: grid;
      grid-template-columns: minmax(0, 1.38fr) minmax(320px, 1fr);
      gap: 16px;
      align-items: stretch;
    }

    @media (max-width: 960px) {
      .workspace-grid { grid-template-columns: minmax(0, 1fr); }
    }

    .cinema-col {
      display: grid;
      gap: 10px;
      align-content: start;
    }

    .video-bevel {
      position: relative;
      border-radius: 14px;
      padding: 2.5px;
      background: linear-gradient(135deg, rgba(255, 230, 163, 0.68), rgba(22, 96, 72, 0.52) 50%, rgba(184, 41, 61, 0.52));
      box-shadow: 0 18px 40px rgba(0, 0, 0, 0.5);
    }

    .video-inner {
      position: relative;
      background: #020813;
      border-radius: 12px;
      overflow: hidden;
      display: flex;
      justify-content: center;
      align-items: center;
    }

    video {
      width: 100%;
      aspect-ratio: 16 / 9;
      max-height: 430px;
      display: block;
      background: #020813;
    }

    video.vertical-mode {
      aspect-ratio: 9 / 16;
      max-width: 255px;
      max-height: 430px;
      margin: 0 auto;
    }

    .video-fallback {
      display: none;
      position: absolute;
      inset: 0;
      background: rgba(3, 12, 28, 0.93);
      padding: 18px;
      text-align: center;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 10px;
      z-index: 5;
    }
    .video-fallback.show { display: flex; }
    .video-fallback p { margin: 0; font-size: 13px; color: var(--ice); max-width: 44ch; }

    .caption-strip {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      padding: 9px 13px;
      border-radius: 11px;
      background: rgba(3, 13, 30, 0.88);
      border: 1px solid rgba(229, 193, 113, 0.28);
      min-height: 42px;
    }

    .caption-tag {
      font-size: 10.5px;
      letter-spacing: 0.12em;
      text-transform: uppercase;
      color: var(--gold);
      font-weight: 700;
      white-space: nowrap;
    }

    .caption-text { flex: 1; font-size: 13px; color: var(--ivory); font-weight: 500; }
    .caption-time { font-size: 11.5px; color: var(--muted); font-variant-numeric: tabular-nums; white-space: nowrap; }

    .cinema-footer-actions {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      align-items: center;
      justify-content: space-between;
    }

    .btn-row { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }

    .btn {
      padding: 8px 13px;
      border-radius: 9px;
      border: 1px solid rgba(229, 193, 113, 0.45);
      background: rgba(10, 32, 66, 0.88);
      color: var(--gold-bright);
      font-family: inherit;
      font-size: 12.5px;
      font-weight: 600;
      cursor: pointer;
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      transition: all 0.16s ease;
    }
    .btn:hover { border-color: var(--gold-bright); background: rgba(229, 193, 113, 0.16); }
    .btn.primary {
      background: linear-gradient(180deg, #ebd08c 0%, #c89b44 100%);
      color: #061326;
      border-color: var(--gold-bright);
    }
    .btn.festive {
      background: linear-gradient(135deg, #1b6b50, #134d3a);
      border-color: rgba(255, 227, 156, 0.48);
      color: var(--ivory);
    }

    /* Right Column: Compact Tabbed Studio */
    .studio-panel {
      background: rgba(4, 15, 34, 0.86);
      border: 1px solid rgba(229, 193, 113, 0.25);
      border-radius: 14px;
      padding: 12px;
      display: flex;
      flex-direction: column;
      gap: 10px;
      min-height: 452px;
      backdrop-filter: blur(6px);
    }

    .tab-bar {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 5px;
      padding: 4px;
      border-radius: 10px;
      background: rgba(2, 10, 23, 0.9);
      border: 1px solid rgba(229, 193, 113, 0.22);
    }

    .tab-btn {
      border: 0;
      background: transparent;
      color: var(--muted);
      font-family: inherit;
      font-size: 11.5px;
      font-weight: 600;
      padding: 8px 6px;
      border-radius: 7px;
      cursor: pointer;
      transition: all 0.16s ease;
      text-align: center;
    }

    .tab-btn.active {
      background: linear-gradient(180deg, rgba(229, 193, 113, 0.24), rgba(229, 193, 113, 0.1));
      color: var(--gold-bright);
      box-shadow: inset 0 0 0 1px rgba(229, 193, 113, 0.5);
    }

    .tab-pane { display: none; flex: 1; flex-direction: column; gap: 9px; min-height: 0; }
    .tab-pane.active { display: flex; }

    .sub-pills { display: flex; align-items: center; justify-content: space-between; gap: 8px; }
    .sub-toggle { display: inline-flex; gap: 6px; }
    .sub-btn {
      border: 1px solid rgba(207, 227, 247, 0.2);
      background: rgba(9, 28, 58, 0.7);
      color: var(--ice);
      font-family: inherit;
      font-size: 11.5px;
      font-weight: 600;
      padding: 5px 10px;
      border-radius: 999px;
      cursor: pointer;
    }
    .sub-btn.active { border-color: var(--gold-bright); background: rgba(229, 193, 113, 0.18); color: var(--gold-bright); }

    .chapters-list { display: grid; gap: 7px; }
    .chap-btn {
      width: 100%;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      background: rgba(10, 32, 66, 0.62);
      border: 1px solid rgba(207, 227, 247, 0.15);
      color: var(--ice);
      border-radius: 9px;
      padding: 9px 11px;
      text-align: left;
      cursor: pointer;
      font-family: inherit;
      font-size: 12.5px;
      transition: all 0.15s ease;
    }
    .chap-left { display: flex; align-items: center; gap: 9px; min-width: 0; }
    .chap-num {
      width: 22px; height: 22px; border-radius: 6px; display: grid; place-items: center;
      background: rgba(229, 193, 113, 0.14); border: 1px solid rgba(229, 193, 113, 0.35);
      color: var(--gold-bright); font-size: 11px; font-weight: 700; flex-shrink: 0;
    }
    .chap-time { font-size: 11.5px; color: var(--muted); font-variant-numeric: tabular-nums; }
    .chap-btn:hover { border-color: rgba(229, 193, 113, 0.55); }
    .chap-btn.active {
      background: linear-gradient(90deg, rgba(229, 193, 113, 0.22), rgba(229, 193, 113, 0.08));
      border-color: var(--gold-bright);
      color: #fff;
    }
    .chap-btn.active .chap-num { background: var(--gold-bright); color: #061326; }
    .chap-btn.active .chap-time { color: var(--gold-bright); font-weight: 600; }

    .transcript-search {
      width: 100%;
      padding: 7px 10px;
      border-radius: 8px;
      border: 1px solid rgba(207, 227, 247, 0.22);
      background: rgba(2, 10, 23, 0.85);
      color: var(--ivory);
      font-family: inherit;
      font-size: 12px;
    }
    .transcript-search:focus { outline: none; border-color: var(--gold); }

    .transcript-box { max-height: 310px; overflow-y: auto; display: grid; gap: 4px; padding-right: 4px; font-size: 12.5px; }
    .transcript-box::-webkit-scrollbar { width: 5px; }
    .transcript-box::-webkit-scrollbar-thumb { background: rgba(229,193,113,0.35); border-radius: 999px; }

    .t-line { padding: 6px 8px; border-radius: 7px; cursor: pointer; color: #a9c4e0; border: 1px solid transparent; }
    .t-line:hover { background: rgba(255,255,255,0.05); color: var(--ivory); }
    .t-line.active { background: rgba(229, 193, 113, 0.16); border-color: rgba(229, 193, 113, 0.42); color: var(--ivory); }
    .t-time { color: var(--gold); font-size: 11px; font-weight: 600; margin-right: 7px; font-variant-numeric: tabular-nums; }

    .stepper-bar { display: flex; align-items: center; justify-content: space-between; gap: 6px; }
    .step-dots { display: flex; gap: 5px; }
    .step-dot {
      padding: 4px 9px;
      border-radius: 999px;
      border: 1px solid rgba(207, 227, 247, 0.22);
      background: rgba(8, 28, 60, 0.7);
      color: var(--muted);
      font-family: inherit;
      font-size: 11px;
      font-weight: 700;
      cursor: pointer;
    }
    .step-dot.active { border-color: var(--gold-bright); color: var(--gold-bright); background: rgba(229, 193, 113, 0.16); }
    .step-dot.done { border-color: var(--ok); color: #9cf5cb; }

    .q-card {
      padding: 12px;
      border-radius: 11px;
      background: rgba(8, 27, 56, 0.72);
      border: 1px solid rgba(229, 193, 113, 0.24);
      display: grid;
      gap: 9px;
    }
    .q-title { font-weight: 600; font-size: 13.5px; color: #fff; }
    .opts { display: grid; gap: 7px; }
    .opt-btn {
      text-align: left;
      padding: 9px 11px;
      border-radius: 9px;
      background: rgba(14, 42, 82, 0.75);
      border: 1px solid rgba(168, 206, 238, 0.22);
      color: var(--ivory);
      cursor: pointer;
      font-family: inherit;
      font-size: 12.5px;
    }
    .opt-btn:hover { border-color: var(--gold); }
    .opt-btn.correct { background: rgba(34, 122, 84, 0.45); border-color: var(--ok); }
    .opt-btn.wrong { background: rgba(160, 48, 56, 0.42); border-color: var(--warn); }
    .feedback { font-size: 12px; min-height: 32px; color: var(--ice); }
    .feedback.ok { color: #8ff0c2; }
    .feedback.bad { color: #ffb3b3; }

    .name-input {
      width: 100%;
      padding: 9px 11px;
      border-radius: 9px;
      border: 1px solid rgba(229, 193, 113, 0.42);
      background: #030e20;
      color: #fff;
      font-family: inherit;
      font-size: 13px;
    }
    .name-input:focus { outline: none; border-color: var(--gold-bright); }

    canvas#badgeCanvas {
      width: 100%;
      height: auto;
      border-radius: 10px;
      border: 1px solid rgba(229, 193, 113, 0.45);
      display: block;
      background: #030d1e;
    }

    .habits-2x2 { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; }
    @media (max-width: 480px) { .habits-2x2 { grid-template-columns: 1fr; } }
    .habit-mini {
      padding: 10px;
      border-radius: 10px;
      background: rgba(9, 30, 62, 0.74);
      border: 1px solid rgba(229, 193, 113, 0.22);
      display: grid;
      gap: 4px;
    }
    .habit-mini strong { font-size: 12.5px; color: var(--gold-bright); }
    .habit-mini span { font-size: 11.5px; color: var(--ice); }

    .season-card {
      margin-top: auto;
      padding: 11px 12px;
      border-radius: 10px;
      background: linear-gradient(135deg, rgba(22, 96, 72, 0.42), rgba(184, 41, 61, 0.3));
      border: 1px solid rgba(255, 227, 156, 0.38);
      font-size: 12px;
      color: var(--ivory);
    }

    .footer {
      text-align: center;
      padding: 2px 8px;
      color: var(--muted);
      font-size: 12px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: center;
      gap: 6px 14px;
    }
    .footer .motto { font-family: "YCA Cormorant", Georgia, serif; font-style: italic; font-size: 19px; color: var(--gold-bright); }

    .toast {
      position: fixed;
      bottom: 18px;
      right: 18px;
      background: #0a2348;
      color: var(--gold-bright);
      border: 1px solid var(--gold);
      border-radius: 10px;
      padding: 9px 14px;
      font-size: 12.5px;
      font-weight: 600;
      box-shadow: 0 12px 30px rgba(0,0,0,0.45);
      opacity: 0;
      transform: translateY(10px);
      pointer-events: none;
      transition: all 0.2s ease;
      z-index: 50;
    }
    .toast.show { opacity: 1; transform: translateY(0); }

    /* Festive Share Modal */
    .share-backdrop {
      position: fixed;
      inset: 0;
      z-index: 60;
      display: none;
      align-items: center;
      justify-content: center;
      padding: 16px;
      background: rgba(2, 8, 21, 0.78);
      backdrop-filter: blur(8px);
    }
    .share-backdrop.open { display: flex; }

    .share-dialog {
      width: 100%;
      max-width: 520px;
      max-height: calc(100vh - 24px);
      overflow-y: auto;
      border-radius: 20px;
      padding: 18px;
      background: linear-gradient(170deg, rgba(10, 32, 68, 0.98) 0%, rgba(4, 14, 32, 0.99) 100%);
      border: 1px solid rgba(229, 193, 113, 0.5);
      box-shadow: 0 28px 70px rgba(0, 0, 0, 0.72), 0 0 0 1px rgba(255, 230, 163, 0.08);
      display: flex;
      flex-direction: column;
      gap: 13px;
      animation: shareIn 0.18s ease-out;
    }
    @keyframes shareIn {
      from { opacity: 0; transform: translateY(8px) scale(0.98); }
      to { opacity: 1; transform: translateY(0) scale(1); }
    }

    .share-head {
      display: flex;
      align-items: flex-start;
      justify-content: space-between;
      gap: 12px;
    }
    .share-head h2 {
      margin: 0;
      font-family: "YCA Cinzel", Georgia, serif;
      font-size: 18px;
      color: var(--gold-bright);
      letter-spacing: 0.02em;
    }
    .share-head p {
      margin: 2px 0 0;
      font-size: 12px;
      color: var(--muted);
    }
    .share-close {
      width: 32px;
      height: 32px;
      border-radius: 50%;
      border: 1px solid rgba(229, 193, 113, 0.36);
      background: rgba(6, 20, 44, 0.85);
      color: var(--ivory);
      font-size: 18px;
      line-height: 1;
      cursor: pointer;
      display: grid;
      place-items: center;
      flex-shrink: 0;
      transition: all 0.16s ease;
    }
    .share-close:hover { border-color: var(--gold-bright); color: var(--gold-bright); }

    .share-preview-card {
      border-radius: 14px;
      overflow: hidden;
      background: rgba(3, 12, 28, 0.92);
      border: 1px solid rgba(229, 193, 113, 0.32);
    }
    .share-preview-card img {
      width: 100%;
      aspect-ratio: 1200 / 630;
      object-fit: cover;
      display: block;
      background: #041128;
    }
    .share-preview-meta {
      padding: 10px 12px;
      border-top: 1px solid rgba(229, 193, 113, 0.18);
    }
    .share-preview-domain {
      font-size: 10.5px;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      color: var(--gold);
      margin-bottom: 2px;
    }
    .share-preview-title {
      font-size: 13px;
      font-weight: 600;
      color: var(--ivory);
      margin-bottom: 3px;
    }
    .share-preview-desc {
      font-size: 11.5px;
      color: var(--muted);
      line-height: 1.4;
    }

    .share-msg-box {
      padding: 10px 12px;
      border-radius: 12px;
      background: rgba(5, 19, 44, 0.88);
      border: 1px dashed rgba(229, 193, 113, 0.42);
      font-size: 12px;
      color: var(--ice);
      line-height: 1.48;
      word-break: break-word;
      user-select: all;
    }

    .share-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 8px;
    }
    .share-action-btn {
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      padding: 9px 10px;
      border-radius: 11px;
      font-size: 12px;
      font-weight: 600;
      font-family: inherit;
      color: var(--ivory);
      background: rgba(8, 28, 60, 0.9);
      border: 1px solid rgba(229, 193, 113, 0.34);
      cursor: pointer;
      transition: all 0.16s ease;
      white-space: nowrap;
    }
    .share-action-btn:hover {
      border-color: var(--gold-bright);
      background: rgba(229, 193, 113, 0.16);
      color: var(--gold-bright);
    }
    .share-action-btn.wa {
      grid-column: span 3;
      background: linear-gradient(135deg, #1b7e58 0%, #135c40 100%);
      border-color: rgba(127, 214, 177, 0.65);
      color: #fff;
    }
    .share-action-btn.wa:hover {
      background: linear-gradient(135deg, #219367 0%, #176c4b 100%);
      color: #fff;
    }
    .share-action-btn.copy {
      background: linear-gradient(180deg, #ebd08c 0%, #c89b44 100%);
      color: #061326;
      border-color: var(--gold-bright);
    }
    .share-action-btn.copy:hover {
      filter: brightness(1.06);
      color: #061326;
    }
    .share-action-btn.native {
      grid-column: 1 / -1;
    }

    @media (max-width: 600px) {
      .share-grid { grid-template-columns: repeat(2, 1fr); }
      .share-action-btn.wa,
      .share-action-btn.copy,
      .share-action-btn.native { grid-column: 1 / -1; }
    }

    @media (max-width: 600px) {
      .app-shell { padding: 10px 10px 18px; gap: 10px; }
      .masthead { padding: 10px 12px; }
      .festive-stage { padding: 48px 12px 18px; }
      .floral-corner { width: 175px; height: 52px; }
      .tree-corner { width: 96px; height: 82px; opacity: 0.45; }
      .caption-strip { flex-wrap: wrap; gap: 4px 8px; }
      .caption-text { flex: 1 1 100%; order: 3; }
      .studio-panel { min-height: auto; }
      .cinema-footer-actions .btn { flex: 1 1 auto; justify-content: center; }
    }

    @media (prefers-reduced-motion: reduce) {
      * { transition: none !important; }
    }
  </style>
</head>
<body>
  <canvas id="snowCanvas" aria-hidden="true"></canvas>

  <div class="app-shell">
    <!-- Compact Festive Masthead with Embedded Official Logo -->
    <header class="masthead">
      <div class="brand-lockup">
        <div class="logo-medallion">
          <img id="ycaLogoImg" src="__LOGO_DATA_URI__" alt="Yazz Communication Academy Official Logo" />
        </div>
        <div>
          <div class="brand-eyebrow">Christmas 2026 &bull; Cybersecurity Department</div>
          <div class="brand-name">Yazz Communication Academy Ltd.</div>
        </div>
      </div>

      <div class="header-actions">
        <div class="countdown-chip" id="countdownChip" title="Countdown to New Year 2027">2027 Countdown</div>
        <a class="pill-link" id="waBtn" href="https://wa.me/2349079869903" target="_blank" rel="noopener">WhatsApp</a>
        <a class="pill-link" id="emailBtn" href="mailto:services@yca-abuja.com">Email YCA</a>
        <a class="pill-link" id="webBtn" href="https://yca-abuja.com" target="_blank" rel="noopener">yca-abuja.com</a>
        <button class="pill-link gold" id="shareBtn" type="button">Share Wishes</button>
      </div>
    </header>

    <!-- Single-Viewport Festive Stage with Flowers, Pine Garland, Trees, Ornaments & Gifts -->
    <main class="festive-stage">
      <!-- Top-Left & Top-Right Botanical Poinsettia Flowers, Holly & Pine Garland -->
      <svg class="floral-corner left" viewBox="0 0 260 68" fill="none" aria-hidden="true">
        <!-- Pine boughs -->
        <path d="M-8 10 Q56 34 134 15 Q186 4 246 14" stroke="#18684e" stroke-width="7" stroke-linecap="round"/>
        <path d="M4 16 Q70 38 152 17" stroke="#248b69" stroke-width="3" stroke-linecap="round"/>
        <!-- Holly leaves & red berries -->
        <path d="M58 18 C64 8 76 10 74 21 C66 24 60 22 58 18Z" fill="#1f7b5b" stroke="#7fd6b1" stroke-width="0.8"/>
        <path d="M74 22 C84 14 92 22 86 30 C77 29 73 25 74 22Z" fill="#175d45" stroke="#7fd6b1" stroke-width="0.8"/>
        <circle cx="72" cy="21" r="3" fill="#e03a50"/><circle cx="77" cy="18" r="2.7" fill="#c7263b"/><circle cx="75" cy="24" r="2.7" fill="#e03a50"/>
        <!-- Crimson Poinsettia Bloom -->
        <g transform="translate(28,24)">
          <path d="M0 -18 C5 -10 5 -3 0 0 C-5 -3 -5 -10 0 -18Z" fill="#c8283e" stroke="#ff9aa8" stroke-width="0.6"/>
          <path d="M17 -6 C9 -2 3 0 0 0 C2 -6 9 -9 17 -6Z" fill="#b42034"/>
          <path d="M11 15 C3 10 0 4 0 0 C6 2 10 7 11 15Z" fill="#d33148"/>
          <path d="M-11 15 C-10 7 -6 2 0 0 C0 4 -3 10 -11 15Z" fill="#b42034"/>
          <path d="M-17 -6 C-9 -9 -2 -6 0 0 C-3 0 -9 -2 -17 -6Z" fill="#d33148"/>
          <circle cx="0" cy="0" r="3.6" fill="#ffe6a3"/>
          <circle cx="-2.5" cy="-2" r="1.4" fill="#e5c171"/><circle cx="2.5" cy="1.8" r="1.4" fill="#e5c171"/>
        </g>
        <!-- Ivory-Gold Winter Flower -->
        <g transform="translate(120,21)">
          <path d="M0 -12 C4 -6 4 -2 0 0 C-4 -2 -4 -6 0 -12Z" fill="#fff6df"/>
          <path d="M11 -4 C6 -1 2 0 0 0 C1 -4 6 -6 11 -4Z" fill="#f7e3b5"/>
          <path d="M7 10 C2 7 0 3 0 0 C4 1 7 5 7 10Z" fill="#fff6df"/>
          <path d="M-7 10 C-7 5 -4 1 0 0 C0 3 -2 7 -7 10Z" fill="#f7e3b5"/>
          <path d="M-11 -4 C-6 -6 -1 -4 0 0 C-2 0 -6 -1 -11 -4Z" fill="#fff6df"/>
          <circle cx="0" cy="0" r="2.6" fill="#e5c171"/>
        </g>
        <!-- Hanging Golden Bells & Baubles -->
        <line x1="164" y1="14" x2="164" y2="33" stroke="#e5c171" stroke-width="1.4"/>
        <circle cx="164" cy="39" r="6.5" fill="#b8293d" stroke="#ffe6a3" stroke-width="1.3"/>
        <line x1="204" y1="11" x2="204" y2="27" stroke="#e5c171" stroke-width="1.4"/>
        <circle cx="204" cy="32" r="5" fill="#e5c171" stroke="#fff8e8" stroke-width="1.2"/>
        <circle cx="236" cy="18" r="2.5" fill="#ffe6a3"/>
      </svg>

      <svg class="floral-corner right" viewBox="0 0 260 68" fill="none" aria-hidden="true">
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

      <!-- Bottom-Left & Bottom-Right Christmas Fir Trees, Flowers & Gifts -->
      <svg class="tree-corner left" viewBox="0 0 150 130" fill="none" aria-hidden="true">
        <polygon points="44,12 18,52 70,52" fill="#155d45" stroke="#47a885" stroke-width="1"/>
        <polygon points="44,34 12,82 76,82" fill="#124e3a" stroke="#47a885" stroke-width="1"/>
        <polygon points="44,60 6,114 82,114" fill="#0e4130" stroke="#47a885" stroke-width="1"/>
        <rect x="38" y="114" width="12" height="14" fill="#6b4426"/>
        <!-- Star topper & warm lights -->
        <polygon points="44,2 47,9 54,9 48,13 50,20 44,16 38,20 40,13 34,9 41,9" fill="#ffe6a3"/>
        <circle cx="38" cy="44" r="2.5" fill="#ffe6a3"/><circle cx="52" cy="68" r="2.6" fill="#e03a50"/>
        <circle cx="30" cy="74" r="2.4" fill="#ffe6a3"/><circle cx="58" cy="98" r="2.6" fill="#ffe6a3"/>
        <circle cx="24" cy="102" r="2.5" fill="#e03a50"/>
        <!-- Gift Box & Poinsettia Blossom -->
        <rect x="78" y="96" width="28" height="24" rx="3" fill="#b8293d" stroke="#ffe6a3" stroke-width="1.2"/>
        <rect x="90" y="96" width="4" height="24" fill="#ffe6a3"/>
        <rect x="78" y="106" width="28" height="4" fill="#ffe6a3"/>
        <g transform="translate(118,112)">
          <circle cx="0" cy="-7" r="5" fill="#d33148"/><circle cx="7" cy="0" r="5" fill="#c8283e"/>
          <circle cx="-7" cy="0" r="5" fill="#c8283e"/><circle cx="0" cy="7" r="5" fill="#d33148"/>
          <circle cx="0" cy="0" r="3" fill="#ffe6a3"/>
        </g>
      </svg>

      <svg class="tree-corner right" viewBox="0 0 150 130" fill="none" aria-hidden="true">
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

      <div class="stage-top">
        <div class="title-group">
          <div class="season-tag">&#10022; Season's Greetings &bull; Abuja, Nigeria &bull; Vision 2027</div>
          <h1>A Secure Christmas, A Brighter Tomorrow</h1>
        </div>

        <div class="format-switch" role="group" aria-label="Video format">
          <button class="fmt-btn active" id="fmt16x9" type="button">16:9 Cinema</button>
          <button class="fmt-btn" id="fmt9x16" type="button">9:16 Mobile Reel</button>
        </div>
      </div>

      <div class="workspace-grid">
        <!-- Left: Video Cinema Stage -->
        <section class="cinema-col" aria-label="Video player">
          <div class="video-bevel">
            <div class="video-inner">
              <video id="ycaVideo" controls playsinline webkit-playsinline preload="metadata"
                     poster="../thumbnails/YCA_Christmas_2026_cinematic_thumbnail.jpg"
                     src="../mp4/Yazz_Communication_Academy_Christmas_2026_A_Secure_Christmas_A_Brighter_Tomorrow.mp4">
                <track kind="subtitles" srclang="en" label="English (YCA)" src="yca_christmas_2026.vtt" default />
                Your browser does not support HTML5 video playback.
              </video>

              <div class="video-fallback" id="videoFallback">
                <strong style="color:var(--gold-bright);font-size:15px;">Local File Sandbox Detected</strong>
                <p>
                  Your browser blocked direct access to sibling <code>../mp4/</code> files (standard when opening a local HTML file from Android File Manager). Once hosted on GitHub Pages it streams automatically—or pick the MP4 file below to watch offline now:
                </p>
                <div class="btn-row" style="justify-content:center;">
                  <label class="btn primary" for="localMp4Picker" style="cursor:pointer;">Load MP4 From Device</label>
                  <input id="localMp4Picker" type="file" accept="video/mp4,video/*" style="display:none;" />
                </div>
              </div>
            </div>
          </div>

          <div class="caption-strip" aria-live="polite">
            <span class="caption-tag">Synced Caption</span>
            <span class="caption-text" id="liveCaption">Press Play or choose a scene chapter to celebrate with YCA.</span>
            <span class="caption-time" id="liveTime">0:00 / 1:08</span>
          </div>

          <div class="cinema-footer-actions">
            <div class="btn-row">
              <button class="btn festive" id="celebrateBtn" type="button">&#10024; Celebrate Season</button>
              <button class="btn" id="openQuizTabBtn" type="button">&#127942; 2027 Safety Badge</button>
            </div>
            <div class="btn-row">
              <a class="btn" href="../mp4/Yazz_Communication_Academy_Christmas_2026_A_Secure_Christmas_A_Brighter_Tomorrow.mp4" download>Download 16:9</a>
              <a class="btn" href="../mp4/Yazz_Communication_Academy_Christmas_2026_9x16_Vertical.mp4" download>Download 9:16</a>
            </div>
          </div>
        </section>

        <!-- Right: Unified 3-Tab Studio -->
        <aside class="studio-panel" aria-label="Interactive companion studio">
          <div class="tab-bar" role="tablist">
            <button class="tab-btn active" data-tab="tab-watch" type="button" role="tab">Scenes &amp; Script</button>
            <button class="tab-btn" data-tab="tab-quiz" type="button" role="tab">2027 Quiz &amp; Badge</button>
            <button class="tab-btn" data-tab="tab-safety" type="button" role="tab">Safety &amp; Wishes</button>
          </div>

          <!-- Tab 1: Chapters & Transcript -->
          <div class="tab-pane active" id="tab-watch" role="tabpanel">
            <div class="sub-pills">
              <div class="sub-toggle">
                <button class="sub-btn active" id="showChaptersBtn" type="button">5 Chapters</button>
                <button class="sub-btn" id="showScriptBtn" type="button">Synced Script</button>
              </div>
              <span style="font-size:11.5px;color:var(--muted);">Click to jump</span>
            </div>

            <div class="chapters-list" id="chapterBar"></div>

            <div id="transcriptWrap" style="display:none;flex-direction:column;gap:7px;">
              <input class="transcript-search" id="transcriptSearch" type="search" placeholder="Filter script (e.g. passwords, 2027)..." aria-label="Filter transcript" />
              <div class="transcript-box" id="transcriptBox"></div>
            </div>
          </div>

          <!-- Tab 2: 1-Question-at-a-Time Quiz + Certificate Badge -->
          <div class="tab-pane" id="tab-quiz" role="tabpanel">
            <div class="stepper-bar">
              <div class="step-dots" id="stepDots"></div>
              <strong id="scoreText" style="font-size:12px;color:var(--gold-bright);">0 / 3 Verified</strong>
            </div>

            <div id="quizStepArea"></div>

            <div id="badgeStepArea" style="display:none;flex-direction:column;gap:8px;">
              <input class="name-input" id="learnerName" type="text" maxlength="36" placeholder="Enter your name for your YCA 2027 certificate..." />
              <canvas id="badgeCanvas" width="1200" height="640" aria-label="YCA Digital Safety Champion 2027 Certificate"></canvas>
              <div class="btn-row" style="justify-content:space-between;">
                <button class="btn" id="backToQuizBtn" type="button">&larr; Back to Quiz</button>
                <a class="btn primary" id="dlBadgeBtn" download="YCA_Digital_Safety_Champion_2027.png">Download Certificate PNG</a>
              </div>
            </div>
          </div>

          <!-- Tab 3: 4 Safety Habits & Holiday Wishes -->
          <div class="tab-pane" id="tab-safety" role="tabpanel">
            <div class="habits-2x2">
              <div class="habit-mini">
                <strong>1. Strong Passwords</strong>
                <span>Use unique passphrases &amp; 2FA on email, banking, and school portals.</span>
              </div>
              <div class="habit-mini">
                <strong>2. Think Before Clicking</strong>
                <span>Pause on urgent holiday bonus links—verify via official YCA channels.</span>
              </div>
              <div class="habit-mini">
                <strong>3. Guard Personal Info</strong>
                <span>Keep addresses, ID cards, and family details private online.</span>
              </div>
              <div class="habit-mini">
                <strong>4. Verify Every Message</strong>
                <span>Confirm money or OTP requests via a trusted voice call first.</span>
              </div>
            </div>

            <div class="season-card">
              <strong style="color:var(--gold-bright);display:block;margin-bottom:4px;">Merry Christmas 2026 &amp; Prosperous 2027!</strong>
              From all of us at <strong>Yazz Communication Academy Ltd.</strong> (Abuja) — stay inspired, stay curious, and stay safe.<br/>
              WhatsApp: <a href="https://wa.me/2349079869903" target="_blank" rel="noopener" style="color:var(--gold-bright);">+234 907 986 9903</a> &bull;
              Email: <a href="mailto:services@yca-abuja.com" style="color:var(--gold-bright);">services@yca-abuja.com</a> &bull;
              Web: <a href="https://yca-abuja.com" target="_blank" rel="noopener" style="color:var(--gold-bright);">yca-abuja.com</a>
            </div>
          </div>
        </aside>
      </div>
    </main>

    <footer class="footer">
      <span class="motto">Be Inspired &bull; Learn Today &bull; Lead Tomorrow</span>
      <span>
        &copy; 2026 Yazz Communication Academy Ltd. &bull;
        <a href="mailto:services@yca-abuja.com" style="color:var(--ice);white-space:nowrap;">services@yca-abuja.com</a> &bull;
        <a href="https://yca-abuja.com" target="_blank" rel="noopener" style="color:var(--ice);white-space:nowrap;">yca-abuja.com</a>
      </span>
    </footer>
  </div>

  <div class="toast" id="toast" role="status"></div>

  <div class="share-backdrop" id="shareModal" role="dialog" aria-modal="true" aria-labelledby="shareModalTitle">
    <div class="share-dialog">
      <div class="share-head">
        <div>
          <h2 id="shareModalTitle">Share Holiday Wishes</h2>
          <p>Preview card &amp; drafted greeting ready for WhatsApp and social media</p>
        </div>
        <button class="share-close" id="closeShareModalBtn" type="button" aria-label="Close share dialog">&times;</button>
      </div>

      <div class="share-preview-card">
        <img src="../thumbnails/YCA_Christmas_2026_header_preview.jpg" alt="YCA Christmas 2026 Header Preview Snapshot" />
        <div class="share-preview-meta">
          <div class="share-preview-domain">momodufyakubu.github.io</div>
          <div class="share-preview-title">A Secure Christmas, A Brighter Tomorrow — Yazz Communication Academy Ltd.</div>
          <div class="share-preview-desc">Merry Christmas 2026 &amp; Happy New Year 2027 from Yazz Communication Academy Ltd. Watch 'A Secure Christmas, A Brighter Tomorrow' and earn your 2027 Digital Safety Certificate.</div>
        </div>
      </div>

      <div class="share-msg-box" id="shareMsgPreview"></div>

      <div class="share-grid">
        <a class="share-action-btn wa" id="shareWaLink" href="#" target="_blank" rel="noopener">Share on WhatsApp</a>
        <button class="share-action-btn copy" id="copyShareBtn" type="button">Copy Message</button>
        <a class="share-action-btn" id="shareXLink" href="#" target="_blank" rel="noopener">Share on X</a>
        <a class="share-action-btn" id="shareFbLink" href="#" target="_blank" rel="noopener">Facebook</a>
        <a class="share-action-btn" id="shareLiLink" href="#" target="_blank" rel="noopener">LinkedIn</a>
        <a class="share-action-btn" id="shareTgLink" href="#" target="_blank" rel="noopener">Telegram</a>
        <button class="share-action-btn native" id="nativeShareBtn" type="button" style="display:none;">More Apps (Device Share Sheet)...</button>
      </div>
    </div>
  </div>

  <script>
    const YCA_CONFIG = {
      schoolName: "Yazz Communication Academy Ltd.",
      whatsappNumber: "2349079869903",
      email: "services@yca-abuja.com",
      websiteUrl: "https://yca-abuja.com",
      shareUrl: "https://momodufyakubu.github.io/YCA_CHRISTMAS_2026/exports/web/yca_christmas_2026_video_page.html",
      defaultGreeting: "Merry Christmas 2026 & Happy New Year 2027 from Yazz Communication Academy Ltd. Watch 'A Secure Christmas, A Brighter Tomorrow' and earn your 2027 Digital Safety Certificate:"
    };

    const VIDEO_FORMATS = {
      "16x9": {
        src: "../mp4/Yazz_Communication_Academy_Christmas_2026_A_Secure_Christmas_A_Brighter_Tomorrow.mp4",
        poster: "../thumbnails/YCA_Christmas_2026_cinematic_thumbnail.jpg",
        vertical: false
      },
      "9x16": {
        src: "../mp4/Yazz_Communication_Academy_Christmas_2026_9x16_Vertical.mp4",
        poster: "../thumbnails/YCA_Christmas_2026_vertical_thumbnail_9x16.jpg",
        vertical: true
      }
    };

    const CHAPTERS = [
      { title: "Season of Joy", start: 0.0, end: 9.958 },
      { title: "Connecting Hearts", start: 9.958, end: 23.542 },
      { title: "Digital Safety", start: 23.542, end: 40.708 },
      { title: "Vision 2027", start: 40.708, end: 52.917 },
      { title: "YCA Greetings", start: 52.917, end: 68.792 }
    ];

    const CUES = [
      { start: 0.15, end: 3.75, text: "Once again, the season of love, joy and giving is upon us." },
      { start: 3.90, end: 9.80, text: "A time to reflect on how far we've come, celebrate our achievements, and appreciate the people who make our journey meaningful." },
      { start: 10.05, end: 18.45, text: "At Yazz Communication Academy, every lesson learned, every skill discovered, and every young mind inspired represents another step towards a brighter future." },
      { start: 18.54, end: 23.40, text: "To our wonderful parents, guardians and amazing students, thank you for being part of our journey." },
      { start: 23.54, end: 28.22, text: "As we celebrate, let us remember that safety matters, both offline and online." },
      { start: 28.22, end: 29.74, text: "Protect your passwords." },
      { start: 29.74, end: 31.16, text: "Think before you click." },
      { start: 31.16, end: 33.34, text: "Keep your personal information private." },
      { start: 33.34, end: 35.94, text: "And never trust every message or link you receive." },
      { start: 35.94, end: 40.58, text: "Because in a connected world, being digitally skilled also means being digitally responsible." },
      { start: 40.71, end: 43.08, text: "As we look towards 2027," },
      { start: 43.08, end: 46.62, text: "may we continue to learn, innovate, create and lead." },
      { start: 46.62, end: 52.80, text: "May the new year bring fresh opportunities, greater achievements, stronger partnerships and countless reasons to smile." },
      { start: 52.92, end: 58.81, text: "From all of us at Yazz Communication Academy, we wish you and your families a Merry Christmas and a prosperous New Year!" },
      { start: 58.81, end: 61.92, text: "Stay inspired. Stay curious. Stay safe." },
      { start: 61.92, end: 63.92, text: "Yazz Communication Academy." },
      { start: 63.92, end: 68.60, text: "Be Inspired, Learn Today, Lead Tomorrow. See you in 2027!" }
    ];

    const QUIZ = [
      {
        q: "1. Protect Passwords: Which habit keeps your accounts safest this holiday?",
        options: [
          "Using your birthday so it is easy to remember",
          "Unique passphrases per account + two-factor authentication",
          "Sharing passwords with friends in a group chat"
        ],
        answer: 1,
        explain: "Correct! Unique passphrases + 2FA stop one leak from unlocking other accounts."
      },
      {
        q: "2. Think Before You Click: An urgent SMS says 'Claim your Christmas bonus at bit.ly/yca-free!' What do you do?",
        options: [
          "Pause, avoid the unverified link, and verify via official channels",
          "Click immediately before the offer expires",
          "Forward it to 10 contacts to ask if it is real"
        ],
        answer: 0,
        explain: "Spot on! Urgent gift links are classic phishing traps—always verify independently."
      },
      {
        q: "3. Guard Personal Info: An unknown account asks for your home address and ID photo for a 2027 giveaway.",
        options: [
          "Send a clear photo right away",
          "Decline to share sensitive personal details with unverified strangers",
          "Post your details publicly in comments"
        ],
        answer: 1,
        explain: "Exactly right! Never share IDs, banking info, or addresses with unverified accounts."
      }
    ];

    const toast = document.getElementById("toast");
    function showToast(msg) {
      toast.textContent = msg;
      toast.classList.add("show");
      clearTimeout(showToast._t);
      showToast._t = setTimeout(() => toast.classList.remove("show"), 2500);
    }

    function fmt(sec) {
      const m = Math.floor(sec / 60);
      const s = Math.floor(sec % 60);
      return m + ":" + String(s).padStart(2, "0");
    }

    function updateCountdown() {
      const chip = document.getElementById("countdownChip");
      const diff = new Date("2027-01-01T00:00:00Z").getTime() - Date.now();
      if (diff <= 0) { chip.textContent = "Happy New Year 2027!"; return; }
      const d = Math.floor(diff / 86400000);
      const h = Math.floor((diff % 86400000) / 3600000);
      const m = Math.floor((diff % 3600000) / 60000);
      chip.textContent = `${d}d ${String(h).padStart(2, "0")}h ${String(m).padStart(2, "0")}m to 2027`;
    }
    updateCountdown();
    setInterval(updateCountdown, 30000);

    // Snowfall, golden petals & celebration confetti
    (function initSnow() {
      const canvas = document.getElementById("snowCanvas");
      const ctx = canvas.getContext("2d");
      const reduced = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      let w = 0, h = 0;
      const flakes = [];
      const bursts = [];

      function resize() { w = canvas.width = window.innerWidth; h = canvas.height = window.innerHeight; }
      window.addEventListener("resize", resize);
      resize();

      for (let i = 0; i < 46; i++) {
        flakes.push({
          x: Math.random() * w,
          y: Math.random() * h,
          r: 1.2 + Math.random() * 2.2,
          vy: 0.35 + Math.random() * 0.75,
          vx: (Math.random() - 0.5) * 0.45,
          kind: i % 5 === 0 ? "petal" : (i % 3 === 0 ? "gold" : "snow"),
          a: 0.28 + Math.random() * 0.45
        });
      }

      window.triggerFestiveBurst = function () {
        if (reduced) return;
        const colors = ["#ffe6a3", "#e5c171", "#55d69a", "#e03a50", "#fff8e8"];
        for (let i = 0; i < 52; i++) {
          const ang = Math.random() * Math.PI * 2;
          const spd = 2 + Math.random() * 5.8;
          bursts.push({
            x: w * 0.5, y: h * 0.36,
            vx: Math.cos(ang) * spd, vy: Math.sin(ang) * spd - 2,
            life: 1.0, color: colors[i % colors.length], size: 2.5 + Math.random() * 3.5
          });
        }
      };

      function frame() {
        ctx.clearRect(0, 0, w, h);
        for (const f of flakes) {
          if (!reduced) {
            f.y += f.vy; f.x += f.vx;
            if (f.y > h + 8) { f.y = -8; f.x = Math.random() * w; }
            if (f.x > w + 8) f.x = -8;
            if (f.x < -8) f.x = w + 8;
          }
          ctx.beginPath();
          ctx.arc(f.x, f.y, f.r, 0, Math.PI * 2);
          ctx.fillStyle = f.kind === "petal"
            ? `rgba(224,58,80,${f.a * 0.75})`
            : f.kind === "gold"
              ? `rgba(255,227,156,${f.a})`
              : `rgba(210,230,249,${f.a})`;
          ctx.fill();
        }
        for (let i = bursts.length - 1; i >= 0; i--) {
          const b = bursts[i];
          b.x += b.vx; b.y += b.vy; b.vy += 0.08; b.life -= 0.018;
          if (b.life <= 0) { bursts.splice(i, 1); continue; }
          ctx.globalAlpha = b.life;
          ctx.fillStyle = b.color;
          ctx.fillRect(b.x, b.y, b.size, b.size);
          ctx.globalAlpha = 1;
        }
        if (!reduced) requestAnimationFrame(frame);
      }
      frame();
    })();

    // Video & Offline Recovery
    const video = document.getElementById("ycaVideo");
    const videoFallback = document.getElementById("videoFallback");
    const localMp4Picker = document.getElementById("localMp4Picker");
    const liveCaption = document.getElementById("liveCaption");
    const liveTime = document.getElementById("liveTime");
    let usingLocalFile = false;

    video.addEventListener("error", () => { if (!usingLocalFile) videoFallback.classList.add("show"); });
    if (window.location.protocol === "content:") {
      setTimeout(() => { if (video.networkState === 3 || video.readyState === 0) videoFallback.classList.add("show"); }, 900);
    }

    localMp4Picker.addEventListener("change", (e) => {
      const file = e.target.files && e.target.files[0];
      if (!file) return;
      usingLocalFile = true;
      videoFallback.classList.remove("show");
      video.src = URL.createObjectURL(file);
      video.load();
      video.play().catch(() => {});
      showToast(`Loaded ${file.name}`);
    });

    function switchFormat(mode) {
      const cfg = VIDEO_FORMATS[mode];
      usingLocalFile = false;
      videoFallback.classList.remove("show");
      const wasPlaying = !video.paused;
      const savedTime = video.currentTime || 0;
      document.getElementById("fmt16x9").classList.toggle("active", mode === "16x9");
      document.getElementById("fmt9x16").classList.toggle("active", mode === "9x16");
      video.classList.toggle("vertical-mode", cfg.vertical);
      video.poster = cfg.poster;
      video.src = cfg.src;
      video.load();
      video.addEventListener("loadedmetadata", () => {
        if (savedTime > 0 && savedTime < video.duration) video.currentTime = savedTime;
        if (wasPlaying) video.play().catch(() => {});
      }, { once: true });
      showToast(mode === "9x16" ? "9:16 Mobile Reel selected" : "16:9 Cinema Master selected");
    }

    document.getElementById("fmt16x9").onclick = () => switchFormat("16x9");
    document.getElementById("fmt9x16").onclick = () => switchFormat("9x16");

    function activateTab(tabId) {
      document.querySelectorAll(".tab-btn").forEach((b) => b.classList.toggle("active", b.dataset.tab === tabId));
      document.querySelectorAll(".tab-pane").forEach((p) => p.classList.toggle("active", p.id === tabId));
      if (tabId === "tab-quiz" && currentStep === 3) drawBadge();
    }
    document.querySelectorAll(".tab-btn").forEach((b) => { b.onclick = () => activateTab(b.dataset.tab); });
    document.getElementById("openQuizTabBtn").onclick = () => activateTab("tab-quiz");

    const chapterBar = document.getElementById("chapterBar");
    const transcriptWrap = document.getElementById("transcriptWrap");
    const transcriptBox = document.getElementById("transcriptBox");
    const transcriptSearch = document.getElementById("transcriptSearch");

    document.getElementById("showChaptersBtn").onclick = () => {
      document.getElementById("showChaptersBtn").classList.add("active");
      document.getElementById("showScriptBtn").classList.remove("active");
      chapterBar.style.display = "grid";
      transcriptWrap.style.display = "none";
    };
    document.getElementById("showScriptBtn").onclick = () => {
      document.getElementById("showScriptBtn").classList.add("active");
      document.getElementById("showChaptersBtn").classList.remove("active");
      chapterBar.style.display = "none";
      transcriptWrap.style.display = "flex";
    };

    CHAPTERS.forEach((ch, idx) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "chap-btn" + (idx === 0 ? " active" : "");
      btn.innerHTML = `<span class="chap-left"><span class="chap-num">${idx + 1}</span><span>${ch.title}</span></span><span class="chap-time">${fmt(ch.start)}</span>`;
      btn.onclick = () => { video.currentTime = ch.start; video.play().catch(() => {}); };
      chapterBar.appendChild(btn);
    });

    CUES.forEach((cue, idx) => {
      const row = document.createElement("div");
      row.className = "t-line";
      row.dataset.index = String(idx);
      row.dataset.text = cue.text.toLowerCase();
      row.innerHTML = `<span class="t-time">${fmt(cue.start)}</span>${cue.text}`;
      row.onclick = () => { video.currentTime = cue.start; video.play().catch(() => {}); };
      transcriptBox.appendChild(row);
    });

    transcriptSearch.addEventListener("input", () => {
      const q = transcriptSearch.value.trim().toLowerCase();
      transcriptBox.querySelectorAll(".t-line").forEach((el) => {
        el.style.display = !q || el.dataset.text.includes(q) ? "" : "none";
      });
    });

    let lastActiveCue = -1;
    video.addEventListener("timeupdate", () => {
      const t = video.currentTime;
      const dur = Number.isFinite(video.duration) && video.duration > 0 ? video.duration : 68.79;
      liveTime.textContent = `${fmt(t)} / ${fmt(dur)}`;
      document.querySelectorAll(".chap-btn").forEach((el, idx) => {
        const c = CHAPTERS[idx];
        el.classList.toggle("active", t >= c.start && t < c.end);
      });
      let activeIdx = -1;
      document.querySelectorAll(".t-line").forEach((el, idx) => {
        const c = CUES[idx];
        const on = t >= c.start && t < c.end;
        el.classList.toggle("active", on);
        if (on) activeIdx = idx;
      });
      if (activeIdx !== -1 && activeIdx !== lastActiveCue) {
        lastActiveCue = activeIdx;
        liveCaption.textContent = CUES[activeIdx].text;
        const activeRow = transcriptBox.querySelector(`.t-line[data-index="${activeIdx}"]`);
        if (activeRow && transcriptWrap.style.display !== "none") {
          const top = activeRow.offsetTop - transcriptBox.offsetTop - 44;
          transcriptBox.scrollTo({ top: Math.max(0, top), behavior: "smooth" });
        }
      }
    });

    // 1-Question-at-a-Time Quiz + Festive Floral Certificate Badge
    const solved = new Array(QUIZ.length).fill(null);
    const chosen = new Array(QUIZ.length).fill(null);
    let currentStep = 0;

    const stepDots = document.getElementById("stepDots");
    const quizStepArea = document.getElementById("quizStepArea");
    const badgeStepArea = document.getElementById("badgeStepArea");

    function renderStep() {
      const ok = solved.filter((v) => v === true).length;
      const scoreEl = document.getElementById("scoreText");
      scoreEl.textContent = ok === QUIZ.length ? "3 / 3 Champion!" : `${ok} / ${QUIZ.length} Verified`;
      scoreEl.style.color = ok === QUIZ.length ? "var(--ok)" : "var(--gold-bright)";

      stepDots.innerHTML = "";
      ["Q1", "Q2", "Q3", "Certificate"].forEach((label, idx) => {
        const dot = document.createElement("button");
        dot.type = "button";
        dot.className = "step-dot" + (currentStep === idx ? " active" : "") + (idx < 3 && solved[idx] === true ? " done" : "");
        dot.textContent = label;
        dot.onclick = () => { currentStep = idx; renderStep(); };
        stepDots.appendChild(dot);
      });

      if (currentStep === 3) {
        quizStepArea.style.display = "none";
        badgeStepArea.style.display = "flex";
        drawBadge();
        return;
      }

      quizStepArea.style.display = "block";
      badgeStepArea.style.display = "none";
      const item = QUIZ[currentStep];
      const prevChoice = chosen[currentStep];
      const isSolved = solved[currentStep];

      quizStepArea.innerHTML = `
        <div class="q-card">
          <div class="q-title">${item.q}</div>
          <div class="opts"></div>
          <div class="feedback ${isSolved === true ? "ok" : isSolved === false ? "bad" : ""}">
            ${isSolved === true ? item.explain : isSolved === false ? "Not quite—try the safer choice!" : "Select the safest option to continue."}
          </div>
          <div class="btn-row" style="justify-content:space-between;">
            <button class="btn" id="prevQBtn" type="button" ${currentStep === 0 ? "disabled style='opacity:0.45'" : ""}>&larr; Prev</button>
            <button class="btn primary" id="nextQBtn" type="button">${currentStep === 2 ? "View My Certificate &rarr;" : "Next Question &rarr;"}</button>
          </div>
        </div>
      `;

      const optsDiv = quizStepArea.querySelector(".opts");
      item.options.forEach((opt, oi) => {
        const b = document.createElement("button");
        b.type = "button";
        b.className = "opt-btn";
        if (prevChoice === oi) b.classList.add(oi === item.answer ? "correct" : "wrong");
        b.textContent = opt;
        b.onclick = () => {
          chosen[currentStep] = oi;
          solved[currentStep] = (oi === item.answer);
          if (solved.every((v) => v === true)) window.triggerFestiveBurst();
          if (window.location.hash === "#certificate" || window.location.hash === "#badge") {
      currentStep = 3;
      activateTab("tab-quiz");
    } else if (window.location.hash === "#quiz") {
      activateTab("tab-quiz");
    } else if (window.location.hash === "#safety") {
      activateTab("tab-safety");
    }

    renderStep();
        };
        optsDiv.appendChild(b);
      });

      quizStepArea.querySelector("#prevQBtn").onclick = () => { if (currentStep > 0) { currentStep--; renderStep(); } };
      quizStepArea.querySelector("#nextQBtn").onclick = () => { currentStep = Math.min(3, currentStep + 1); renderStep(); };
    }

    document.getElementById("backToQuizBtn").onclick = () => { currentStep = 2; renderStep(); };

    const fullShareMessage = `${YCA_CONFIG.defaultGreeting} ${YCA_CONFIG.shareUrl}`;
    const shareText = encodeURIComponent(fullShareMessage);
    document.getElementById("waBtn").href = `https://wa.me/${YCA_CONFIG.whatsappNumber}?text=${encodeURIComponent("Hello Yazz Communication Academy! Merry Christmas 2026 — I watched 'A Secure Christmas, A Brighter Tomorrow' and would love to learn more about your 2027 programs.")}`;
    document.getElementById("webBtn").href = YCA_CONFIG.websiteUrl;

    document.getElementById("celebrateBtn").onclick = () => {
      window.triggerFestiveBurst();
      showToast("Merry Christmas 2026 & Happy New Year 2027 from YCA!");
    };

    const shareModal = document.getElementById("shareModal");
    const shareMsgPreview = document.getElementById("shareMsgPreview");
    const nativeShareBtn = document.getElementById("nativeShareBtn");

    shareMsgPreview.textContent = fullShareMessage;
    document.getElementById("shareWaLink").href = `https://wa.me/?text=${shareText}`;
    document.getElementById("shareXLink").href = `https://twitter.com/intent/tweet?text=${encodeURIComponent(YCA_CONFIG.defaultGreeting)}&url=${encodeURIComponent(YCA_CONFIG.shareUrl)}`;
    document.getElementById("shareFbLink").href = `https://www.facebook.com/sharer/sharer.php?u=${encodeURIComponent(YCA_CONFIG.shareUrl)}&quote=${encodeURIComponent(YCA_CONFIG.defaultGreeting)}`;
    document.getElementById("shareLiLink").href = `https://www.linkedin.com/sharing/share-offsite/?url=${encodeURIComponent(YCA_CONFIG.shareUrl)}`;
    document.getElementById("shareTgLink").href = `https://t.me/share/url?url=${encodeURIComponent(YCA_CONFIG.shareUrl)}&text=${encodeURIComponent(YCA_CONFIG.defaultGreeting)}`;

    if (navigator.share) {
      nativeShareBtn.style.display = "inline-flex";
      nativeShareBtn.onclick = async () => {
        try {
          await navigator.share({
            title: "A Secure Christmas, A Brighter Tomorrow — Yazz Communication Academy Ltd.",
            text: YCA_CONFIG.defaultGreeting,
            url: YCA_CONFIG.shareUrl
          });
        } catch (_) {}
      };
    }

    function openShareModal() {
      shareModal.classList.add("open");
    }
    function closeShareModal() {
      shareModal.classList.remove("open");
    }

    document.getElementById("shareBtn").onclick = () => {
      window.triggerFestiveBurst();
      openShareModal();
    };
    document.getElementById("closeShareModalBtn").onclick = closeShareModal;
    shareModal.addEventListener("click", (e) => {
      if (e.target === shareModal) closeShareModal();
    });
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && shareModal.classList.contains("open")) closeShareModal();
    });

    document.getElementById("copyShareBtn").onclick = async () => {
      try {
        await navigator.clipboard.writeText(fullShareMessage);
      } catch (_) {
        const ta = document.createElement("textarea");
        ta.value = fullShareMessage;
        ta.style.position = "fixed";
        ta.style.opacity = "0";
        document.body.appendChild(ta);
        ta.select();
        try { document.execCommand("copy"); } catch (__) {}
        document.body.removeChild(ta);
      }
      showToast("Share message copied!");
    };

    // High-DPI Certificate Canvas with Embedded Official YCA Logo + Floral Corner Blooms
    const logoImg = document.getElementById("ycaLogoImg");
    const learnerNameInput = document.getElementById("learnerName");

    function drawCornerFlower(ctx, cx, cy, petalColor) {
      ctx.save();
      ctx.translate(cx, cy);
      // Pine sprigs
      ctx.strokeStyle = "#1d7a5b";
      ctx.lineWidth = 4;
      ctx.beginPath(); ctx.moveTo(-26, 8); ctx.lineTo(26, -8); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(-10, -24); ctx.lineTo(12, 24); ctx.stroke();
      // 5 Flower petals
      for (let i = 0; i < 5; i++) {
        ctx.save();
        ctx.rotate((i * Math.PI * 2) / 5);
        ctx.beginPath();
        ctx.ellipse(0, -13, 6, 12, 0, 0, Math.PI * 2);
        ctx.fillStyle = petalColor;
        ctx.fill();
        ctx.restore();
      }
      ctx.beginPath();
      ctx.arc(0, 0, 4.5, 0, Math.PI * 2);
      ctx.fillStyle = "#ffe6a3";
      ctx.fill();
      ctx.restore();
    }

    function drawBadge() {
      const name = (learnerNameInput.value || "YCA Community Member").trim();
      const score = solved.filter((v) => v === true).length;
      const canvas = document.getElementById("badgeCanvas");
      const ctx = canvas.getContext("2d");
      const W = canvas.width;
      const H = canvas.height;

      const grad = ctx.createLinearGradient(0, 0, W, H);
      grad.addColorStop(0, "#030d1e");
      grad.addColorStop(0.5, "#0d2e5c");
      grad.addColorStop(1, "#041227");
      ctx.fillStyle = grad;
      ctx.fillRect(0, 0, W, H);

      const glow = ctx.createRadialGradient(W / 2, 118, 12, W / 2, 118, 300);
      glow.addColorStop(0, "rgba(255, 224, 148, 0.28)");
      glow.addColorStop(1, "rgba(255, 224, 148, 0)");
      ctx.fillStyle = glow;
      ctx.fillRect(0, 0, W, H);

      // Gold double frame
      ctx.strokeStyle = "#e5c171";
      ctx.lineWidth = 4;
      ctx.strokeRect(24, 24, W - 48, H - 48);
      ctx.strokeStyle = "rgba(229, 193, 113, 0.44)";
      ctx.lineWidth = 1.5;
      ctx.strokeRect(38, 38, W - 76, H - 76);

      // Corner Christmas poinsettia & winter flowers
      drawCornerFlower(ctx, 64, 64, "#c8283e");
      drawCornerFlower(ctx, W - 64, 64, "#c8283e");
      drawCornerFlower(ctx, 64, H - 64, "#f7e3b5");
      drawCornerFlower(ctx, W - 64, H - 64, "#f7e3b5");

      // Embedded Untouched Official YCA Logo (aspect-preserved inside medallion)
      if (logoImg && logoImg.complete && logoImg.naturalWidth > 0) {
        ctx.save();
        ctx.beginPath();
        ctx.arc(W / 2, 114, 52, 0, Math.PI * 2);
        ctx.fillStyle = "#fff8e8";
        ctx.fill();
        ctx.lineWidth = 4;
        ctx.strokeStyle = "#e5c171";
        ctx.stroke();
        ctx.clip();
        const aspect = logoImg.naturalWidth / logoImg.naturalHeight;
        const dh = 90;
        const dw = dh * aspect;
        ctx.drawImage(logoImg, W / 2 - dw / 2, 114 - dh / 2, dw, dh);
        ctx.restore();
      }

      ctx.textAlign = "center";
      ctx.fillStyle = "#e5c171";
      ctx.font = '600 18px "YCA Montserrat", system-ui, sans-serif';
      ctx.fillText("YAZZ COMMUNICATION ACADEMY LTD.  •  CYBERSECURITY DEPARTMENT", W / 2, 198);

      ctx.fillStyle = "#fff8e8";
      ctx.font = '700 42px "YCA Cinzel", Georgia, serif';
      ctx.fillText("DIGITAL SAFETY CHAMPION 2027", W / 2, 256);

      ctx.strokeStyle = "rgba(229, 193, 113, 0.7)";
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(260, 282);
      ctx.lineTo(W - 260, 282);
      ctx.stroke();

      ctx.fillStyle = "#ffe6a3";
      ctx.font = '700 50px "YCA Cinzel", Georgia, serif';
      ctx.fillText(name, W / 2, 356);

      ctx.fillStyle = "#d2e6f9";
      ctx.font = '500 22px "YCA Montserrat", system-ui, sans-serif';
      ctx.fillText(
        score === QUIZ.length
          ? "Certified 3 / 3 Verified — Ready for a Safer Digital 2027"
          : `Challenge Progress: ${score} / ${QUIZ.length} Verified`,
        W / 2,
        414
      );

      ctx.fillStyle = "#e5c171";
      ctx.font = 'italic 34px "YCA Cormorant", Georgia, serif';
      ctx.fillText("Be Inspired  •  Learn Today  •  Lead Tomorrow", W / 2, 496);

      ctx.fillStyle = "#98b4d2";
      ctx.font = '500 15px "YCA Montserrat", system-ui, sans-serif';
      ctx.fillText("Christmas 2026 / Vision 2027  •  yca-abuja.com  •  services@yca-abuja.com", W / 2, 560);

      try {
        document.getElementById("dlBadgeBtn").href = canvas.toDataURL("image/png");
      } catch (_) {
        document.getElementById("dlBadgeBtn").removeAttribute("href");
      }
    }

    learnerNameInput.addEventListener("input", drawBadge);
    if (logoImg.complete) drawBadge();
    else logoImg.addEventListener("load", drawBadge, { once: true });
    if (document.fonts && document.fonts.ready) {
      document.fonts.ready.then(drawBadge).catch(() => {});
    }

    if (window.location.hash === "#certificate" || window.location.hash === "#badge") {
      currentStep = 3;
      activateTab("tab-quiz");
    } else if (window.location.hash === "#quiz") {
      activateTab("tab-quiz");
    } else if (window.location.hash === "#safety") {
      activateTab("tab-safety");
    }

    renderStep();
  </script>
</body>
</html>
"""
    return html.replace("__LOGO_DATA_URI__", logo_data_uri)


def main() -> None:
    OUT_HTML.write_text(build_html(), encoding="utf-8")
    print(f"Wrote {OUT_HTML} ({OUT_HTML.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
