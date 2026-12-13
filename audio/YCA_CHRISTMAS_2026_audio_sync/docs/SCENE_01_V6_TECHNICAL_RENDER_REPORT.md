# Scene 01 V6 Technical Render Report

**Candidate:** `exports/mp4/scene_01_intro_v6_candidate.mp4` — review only.
**Verification:** ffprobe version 6.1.1-3ubuntu5 Copyright (c) 2007-2023 the FFmpeg developers

## Picture

- 1920×1080, 24 fps, H.264 High, 239 frames. Picture duration 9.958333s.
- V6 retains the existing YCA composition and original logo. Santa’s enlarged sleigh now makes a slower panoramic traverse spanning nearly the full 9.95-second scene, with layered gold motion trails and stronger dimensional detailing. Hanging ornaments use larger shaded forms and metal caps; gifts use dimensional front, side and top planes, satin ribbons and shadows. V4 and all earlier exports remain present.
- Contact sheet: `exports/previews/scene_01_v6_contact_sheet.jpg`; visual comparison: `exports/previews/scene_01_v5_v6_ab_comparison.jpg`.

## Audio

- AAC stereo at 44100 Hz. Stream duration 9.951995s against the 9.952653s source MP3 window; no speed change or narration edit. Original MP3 SHA-256: `0344e63ce16d99fd8cf3528877eea2712e7b4ccc2275f5191014264a1d1e85c0`; direct decoded PCM matches the separate narration stem.
- Stems used in the candidate: `audio/scene_01_v6/scene_01_narration_v6.wav`, `scene_01_music_v6_clear.wav`, and `scene_01_sfx_v6.wav` (24-bit PCM, 44.1 kHz stereo). The initial `scene_01_music_v6.wav` (-24.0 LUFS) is retained as an unused balance draft; the candidate uses the clearer -21.0 LUFS music stem.
- EBU R128, music -21.0 LUFS / -11.3 dBFS peak; V5 music -19.1 LUFS. V6 uses a single piano lead on the familiar “We Wish You a Merry Christmas” refrain, a lower piano pulse, sustained string triads, celesta responses in phrase gaps, and separated, restrained bells and sleigh bells. This keeps the instrumental roles distinct. Narration-keyed sidechain compression (ratio 4.3, 20ms attack, 380ms release). Final mix -16.0 LUFS, -1.6 dBFS true peak.
- Waveform: `exports/previews/scene_01_v6_audio_waveform.png`.

## Verification

- All automated checks passed: 1920x1080, 24_fps, 239_frames, h264, aac, narration_duration_window, mix_near_minus16_lufs, true_peak_below_minus1_dbfs, video_contiguous, audio_contiguous, full_decode, original_mp3_unchanged, narration_pcm_is_direct_decode, logo_exactly_preserved, original_exports_present.
- Video packets: 239, gaps >1ms: 0; audio packets: 430, gaps >1ms: 0. Full FFmpeg decode had no errors.
- This runtime cannot audibly play/perceive audio; complete human playback review remains necessary for music clarity and speech balance.
