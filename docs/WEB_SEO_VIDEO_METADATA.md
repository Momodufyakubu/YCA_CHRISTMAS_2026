# YCA Christmas 2026 — Thumbnail, Embedded MP4 Metadata & Web SEO Guide

## 1. Cinematographic Thumbnail Deliverables
- **Master PNG (1920×1080):** `exports/thumbnails/YCA_Christmas_2026_cinematic_thumbnail.png`
- **JPEG / MP4 Cover Art (1920×1080):** `exports/thumbnails/YCA_Christmas_2026_cinematic_thumbnail.jpg`
- **Mobile Scale Check (320×180):** `exports/thumbnails/YCA_Christmas_2026_cinematic_thumbnail_mobile_check.jpg`
- **Generator Script:** `phase2_polish/generate_thumbnail.py`

The design preserves the original YCA logo medallion unchanged and pairs the midnight-navy/gold 2.5D cityscape, Christmas star and sleigh Star-Path, digital-safety shield, `2027` crest, and YCA community portrait with high-contrast Cinzel typography.

## 2. Branded MP4 with Embedded Thumbnail & School Metadata
- **Output MP4:** `exports/mp4/Yazz_Communication_Academy_Christmas_2026_A_Secure_Christmas_A_Brighter_Tomorrow.mp4`
- **Packaging Script:** `phase2_polish/package_thumbnail_and_metadata.py`
- **Verification JSON:** `logs/yca_christmas_2026_branded_mp4_verification.json`

Embedded directly inside the `.mp4` container (`-movflags +faststart` + `attached_pic` iTunes `covr` stream):
- **Cover Art Stream (`v:1`, `mjpeg`, `disposition=attached_pic`):** Displays `YCA_Christmas_2026_cinematic_thumbnail.jpg` as the file's poster thumbnail in file explorers, mobile galleries, and compatible media players without altering the 1,651-frame / 68.791667 s video/audio timeline.
- **Container Tags:**
  - `title`: `A Secure Christmas, A Brighter Tomorrow — Yazz Communication Academy (Christmas 2026)`
  - `artist` / `album_artist`: `Yazz Communication Academy Ltd.`
  - `composer`: `Cybersecurity Department, Yazz Communication Academy Ltd.`
  - `album`: `YCA Christmas 2026 & New Year 2027`
  - `genre`: `Education / Cybersecurity Awareness / Seasonal Greetings`
  - `date`: `2026-12-13`
  - `copyright`: `Copyright 2026 Yazz Communication Academy Ltd. All rights reserved.`
  - `description` / `synopsis` / `comment` / `keywords`: Full Yazz Communication Academy Ltd. summary, cybersecurity message, motto, and search terms.

## 3. Making the Video & School Metadata Appear in Web Search

> **Important Technical Note:** An `.mp4` file stored locally or shared directly in chat cannot by itself appear in Google/Bing web search results. Search engines index **public web pages** (and video platforms like YouTube) using HTML `<meta>` tags, Open Graph (`og:video`, `og:image`), and Schema.org `VideoObject` JSON-LD.

To ensure anyone searching the web for **Yazz Communication Academy** finds the video with its thumbnail and school metadata:

1. **Website Hosting (`exports/web/yca_christmas_2026_video_page.html`):**
   - Upload the `.mp4`, `YCA_Christmas_2026_cinematic_thumbnail.jpg`, and `yca_christmas_2026_video_page.html` to your school website.
   - Replace the relative `../thumbnails/...` and `../mp4/...` URLs inside `<meta property="og:...">`, `<meta name="twitter:image">`, and the `<script type="application/ld+json">` `VideoObject` block with your full public `https://` URLs.
   - Submit the page URL in Google Search Console so Google indexes the `VideoObject` rich result.

2. **YouTube / Social Upload Copy-Paste Metadata:**
   - **Title:** `A Secure Christmas, A Brighter Tomorrow — Yazz Communication Academy (Christmas 2026 / New Year 2027)`
   - **Thumbnail:** Upload `exports/thumbnails/YCA_Christmas_2026_cinematic_thumbnail.jpg`
   - **Description:**
     > Official Christmas 2026 & New Year 2027 message from **Yazz Communication Academy Ltd.** (Cybersecurity Department).
     >
     > Celebrating our instructors, learners, parents, guardians, and partners as we step into a brighter digital future in 2027. Remember to protect your passwords, think before you click, keep personal information private, and stay digitally skilled and digitally responsible.
     >
     > **Be Inspired • Learn Today • Lead Tomorrow**
     >
     > #YazzCommunicationAcademy #YCA #CybersecurityAwareness #DigitalSafety #Christmas2026 #NewYear2027 #Nigeria
   - **Tags:** `Yazz Communication Academy, Yazz Communication Academy Ltd, YCA, Cybersecurity Department, Cybersecurity Awareness, Digital Safety, A Secure Christmas A Brighter Tomorrow, Christmas 2026, New Year 2027, Be Inspired Learn Today Lead Tomorrow`
