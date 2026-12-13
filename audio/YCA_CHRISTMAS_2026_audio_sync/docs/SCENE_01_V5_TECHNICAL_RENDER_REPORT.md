# Scene 01 V5 Technical Render Report

**Candidate:** `exports/mp4/scene_01_intro_v5_candidate.mp4` — review only.
**Verification:** ffprobe version 6.1.1-3ubuntu5 Copyright (c) 2007-2023 the FFmpeg developers

## Picture

- 1920×1080, 24 fps, H.264 High, 239 frames. Picture duration 9.958333s.
- V5 retains the existing YCA composition and original logo. Santa’s enlarged sleigh travels in a clear upper-sky arc with a layered gold trail. Hanging ornaments use larger shaded forms and metal caps; gifts use dimensional front, side and top planes, satin ribbons and shadows. V4 and all earlier exports remain present.
- Contact sheet: `exports/previews/scene_01_v5_contact_sheet.jpg`; visual comparison: `exports/previews/scene_01_v4_v5_ab_comparison.jpg`.

## Audio

- AAC stereo at 44100 Hz. Stream duration 9.951995s against the 9.952653s source MP3 window; no speed change or narration edit. Original MP3 SHA-256: `0344e63ce16d99fd8cf3528877eea2712e7b4ccc2275f5191014264a1d1e85c0`; direct decoded PCM matches the separate narration stem.
- Stems: `audio/scene_01_v5/scene_01_narration_v5.wav`, `scene_01_music_v5.wav`, `scene_01_sfx_v5.wav` (24-bit PCM, 44.1 kHz stereo).
- EBU R128, music -19.1 LUFS / -8.4 dBFS peak; V4 music -25.6 LUFS. V5 music is clearer and more present, with narration-keyed sidechain compression (ratio 4.3, 20ms attack, 380ms release). Final mix -15.9 LUFS, -1.7 dBFS true peak.
- Waveform: `exports/previews/scene_01_v5_audio_waveform.png`.

## Verification

- All automated checks passed: 1920x1080, 24_fps, 239_frames, h264, aac, narration_duration_window, mix_near_minus16_lufs, true_peak_below_minus1_dbfs, video_contiguous, audio_contiguous, full_decode, original_mp3_unchanged, narration_pcm_is_direct_decode, logo_exactly_preserved, original_exports_present.
- Video packets: 239, gaps >1ms: 0; audio packets: 430, gaps >1ms: 0. Full FFmpeg decode had no errors.
- This runtime cannot audibly play/perceive audio; complete human playback review remains necessary for music clarity and speech balance.


The earlier test export `exports/mp4/scene_01_intro_v5.mp4` is retained for audit but is not the review candidate: `-shortest` ended that encode at 238 frames. Use `exports/mp4/scene_01_intro_v5_candidate.mp4`, which preserves all 239 picture frames.
