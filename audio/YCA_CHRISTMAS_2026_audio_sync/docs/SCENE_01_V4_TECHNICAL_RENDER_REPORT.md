# Scene 01 v4 — Technical Render Report

**Candidate:** `exports/mp4/scene_01_intro_v4.mp4`  
**Status:** Technical QC passed; client review/approval pending.  
**Encoding and verification:** ffprobe version 6.1.1-3ubuntu5 Copyright (c) 2007-2023 the FFmpeg developers

## Picture

- 1920×1080 (16:9), 24/1 FPS, H.264 High, yuv420p, BT.709 limited range.
- 239 constant-frame-rate frames; picture duration 9.958333s. This is the nearest 24 FPS frame grid to the measured 9.952653s MP3 container duration.
- Existing v3 animation base retained. V4 adds restrained edge firs with warm lights, hanging ornaments/bells, a distant sleigh/reindeer pass, falling snow retained, light accents and late gift reveals. The star keeps the v3 slow breathing-scale motion; no ignition flash/flicker or spark pulse was reintroduced.
- The existing YCA medallion SVG embeds the supplied original logo PNG byte-for-byte (SHA-256 7b6e0b874a4806f33bfe72783ce42947a87f4ecbe8a5b55383c01697c53c1326). V1–v3 hashes match their recorded originals.
- Contact sheet: `exports/previews/scene_01_v4_contact_sheet.jpg`.  
  A/B visual comparison: `exports/previews/scene_01_v3_v4_ab_comparison.jpg`.

## Audio

- Stereo AAC-LC, 44.1 kHz; stream duration 9.939002s (13.65ms from the source MP3 container duration). Picture is longer by 0.019s from frame-grid/AAC packet duration behavior; no video or audio time stretch was applied.
- Original narration MP3 remains byte-for-byte unchanged. Its direct FFmpeg-decoded 24-bit PCM hash matches the separate narration WAV stem exactly. MP3 container duration reports 9.952653s; gapless decoder output is 9.907075s due to MP3 encoder-delay/padding metadata. The decoded speech samples were not cut or stretched; the mix uses a short silence pad at the tail to fill the manifest window.
- Separate stems: `audio/scene_01_v4/scene_01_narration_v4.wav`, `scene_01_music_v4.wav`, `scene_01_sfx_v4.wav` (24-bit PCM, 44.1 kHz, stereo).
- Mix used narration-keyed sidechain compression on music (threshold 0.06, ratio 3.4, 25ms attack, 430ms release) and effects (threshold 0.045, ratio 2.2, 15ms attack, 260ms release), with limiter protection and measured two-pass loudness normalization.
- EBU R128 measurements: original narration -15.6 LUFS; music stem -25.6 LUFS; effects stem -43.3 LUFS; final mix -16.0 LUFS integrated, -2.1 dBFS true peak (below the −1 dBTP ceiling).
- Waveform: `exports/previews/scene_01_v4_audio_waveform.png`. Mix measurements and v3 comparison: `audio/scene_01_v4/SCENE_01_V4_AUDIO_MIX_ANALYSIS.md`.

## Decode and continuity

- Full-file FFmpeg decode: PASS, no reported errors.
- Video packets: 239, gaps above 1ms: 0. AAC packets: 427, gaps above 1ms: 0.
- No continuous final-mix silence below −55dB lasting 50ms was detected: 0 events.
- Machine-readable details: `logs/scene_01_v4_ffprobe.json`.

## Audition status

Automated loudness, peak, continuity, waveform and decode checks passed. This runtime has no audio playback or audio-perception capability, so a human complete-playback listen remains required before approval. The candidate is ready for that review; no scenes 2–5 or full-video assembly were started.
