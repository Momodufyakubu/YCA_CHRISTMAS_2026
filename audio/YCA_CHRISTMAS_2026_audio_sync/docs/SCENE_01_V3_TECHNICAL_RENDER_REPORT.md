# Scene 01 v3 — Technical Render Report

**Review export:** exports/mp4/scene_01_intro_v3.mp4  
**Verification:** PASS — Ubuntu proot FFmpeg/FFprobe 6.1.1-3ubuntu5

## Picture

- 1920×1080, 16:9, 24/1 FPS, H.264 High, yuv420p, BT.709 limited range.
- 239 CFR frames; video stream/container duration 9.958333s.
- Scene target duration: 9.952653s. The nearest 24 FPS frame grid is 9.958333s; the 5.680 ms container tail is frame-grid quantization, not stretched narration.
- Encode: libx264, CRF 17, High profile, level 4.1.

## Audio

- Stereo AAC-LC, 44.1 kHz, 192 kb/s, stream duration 9.951995s. This is 0.658 ms from the measured original narration duration.
- Source audio/narration/sc_01.mp3 was passed directly into the mix and remains unchanged (SHA-256 verified). No time stretch or truncation was applied.
- Original narration loudness: -15.6 LUFS; final mix: -15.2 LUFS. Final true peak: -0.6 dBFS. The music is sidechain-ducked under speech; subtle melody, warm chord bed and restrained chime/whoosh accents are mixed beneath it.
- Audio packets: 430; packet gap count: 0. Video packet gap count: 0.

## Picture and sound revision

- Star uses a gentle, steady scale breath (about 5.4% peak-to-peak over 5.6 seconds); previous ignition flash and pulsing spark accents were removed. The glow stays steady and follows the star’s scale.
- The v2 navy/gold direction, source artwork, logo presentation, typography and layout are retained. Ending text and global fade were moved inside the measured scene duration.
- Instrumental stem: custom synthesized, gentle public-domain Christmas-carol phrase with warm sustained chords and soft piano/bell tones. SFX stem: restrained transition swell and soft chime accents. Source stems are in audio/scene_01_v3/.

## Review material and verification

- Contact sheet: exports/previews/scene_01_v3_contact_sheet.jpg.
- Frame sequence: scenes/scene_01_intro/frames_v3/ (239 encoded frames).
- Render log: logs/scene_01_v3_render.log.
- Machine-readable probe and check results: logs/scene_01_v3_ffprobe.json.
- Full-file FFmpeg decode: PASS, no decode errors. Audio/video packet continuity: PASS, no timestamp gaps above 1 ms.
- Narration, v1 and v2 SHA-256 values match their pre-render values.
