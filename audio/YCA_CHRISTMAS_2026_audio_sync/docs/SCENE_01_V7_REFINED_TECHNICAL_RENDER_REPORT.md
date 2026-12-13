# Scene 01 V7 Refined Technical Render Report

**Review candidate:** `exports/mp4/scene_01_intro_v7_refined_candidate.mp4`  
**Purpose:** revised Scene 1 candidate implementing the cinematography, composition, animation, typography, score and mix audit.

## Delivery and verification

- 1920×1080, 16:9, 24 fps; H.264 High profile video and stereo AAC audio.
- 239 frames; picture duration 9.958333s. Audio duration 9.951995s; source narration window 9.952653s. The small audio/container difference is AAC frame granularity; narration was not retimed.
- Final mix measured **-15.9 LUFS** integrated and **-1.7 dBFS** true peak.
- Packet continuity: 239 video and 430 audio packets; zero gaps above 1 ms. Complete FFmpeg decode passed.
- Original narration SHA-256 remains `0344e63ce16d99fd8cf3528877eea2712e7b4ccc2275f5191014264a1d1e85c0`. Its PCM stem matches a direct FFmpeg decode. Original embedded YCA logo hash matches the source logo.
- Automated checks: 1920x1080, 24_fps, 239_frames, h264, aac, audio_near_narration_window, mix_near_minus16_lufs, true_peak_at_or_below_minus1, video_contiguous, audio_contiguous, full_decode, original_narration_hash_unchanged, narration_stem_is_direct_decode, original_yca_logo_exact.

## Music composition and stems

The score is now a four-bar excerpt of **“We Wish You a Merry Christmas”**, in G major and 4/4 at quarter note = 96 BPM. The written harmony is **Gsus4–G | D7–G | Em–D7 | D7–G**. It has one piano lead, a measured low piano part, sustained string voicings, sparse celesta responses, separate orchestral-bell accents, and a restrained sleigh-bell rhythm. The celesta and bell cues are intentionally separated in time so they do not double each other at the phrase ends.

- Staff score PDF: `audio/scene_01_v7/scene_01_v7_score_refined.pdf`.
- Editable LilyPond source: `audio/scene_01_v7/scene_01_v7_score_refined.ly`; separate music/effects notation and MIDI sources are in the same folder.
- Narration stem: `audio/scene_01_v7/scene_01_narration_v7_refined.wav` — -15.6 LUFS; source decode preserved.
- Music stem: `audio/scene_01_v7/scene_01_music_v7_refined.wav` — -20.8 LUFS, -9.2 dBFS true peak.
- Effects stem: `audio/scene_01_v7/scene_01_effects_v7_refined.wav` — -31.6 LUFS, -17.1 dBFS true peak.
- Mix analysis: `audio/scene_01_v7/SCENE_01_V7_REFINED_AUDIO_ANALYSIS.md`; waveform: `exports/previews/scene_01_v7_refined_audio_waveform.png`.
- Ubuntu tools: LilyPond 2.24.3, FluidSynth 2.3.4, FluidR3 General MIDI soundfont, FFmpeg/FFprobe 6.1.1.

## Picture revisions

- Staged the logo handoff and title/subtitle reveals so the title is complete earlier and the supporting line settles before the final hold.
- Kept the original breathing star, YCA logo and navy/gold direction. Reduced particle density; added three tied balloon clusters with curled ribbons, shaded surfaces and highlights.
- Built the edge trees into layered near/far planes with soft atmospheric perspective and branch facets. The sleigh now makes a broad, slower upper-sky sweep clear of the logo and title.
- Changed title to 118 px / tracking 10 and supporting line to 48 px / tracking 6. Smaller corner text has been enlarged for mobile readability.
- Held the full composition until the last 0.25 seconds, then faded out with the narration window.
- Contact sheet: `exports/previews/scene_01_v7_contact_sheet.jpg`. V6 comparison: `exports/previews/scene_01_v6_v7_refined_ab_comparison.jpg`. Score preview: `exports/previews/scene_01_v7_refined_score.png`.

## Human listening review

The audio could not be auditioned in this runtime. Numeric loudness, decode continuity, written notes, chord symbols and instrument timing were checked; perceived timbre, voice intelligibility and transition smoothness still need a human playback review before approval.
