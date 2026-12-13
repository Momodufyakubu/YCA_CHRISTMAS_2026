# Scene 4 V2 technical render report

- Candidate: `exports/mp4/scene_04_new_year_v2_review_candidate.mp4`
- Video: H.264 High, 1920×1080, 16:9, 24/1 fps, 293 frames, picture/container duration 12.208333 s.
- Audio: AAC LC, stereo, 44.1 kHz, 527 packets, duration 12.199002 s. Source narration MP3 FFprobe duration: 12.199184 s. The video cadence and AAC frame grid account for the small duration difference; narration was not retimed.
- Original narration SHA-256: `a7569c95671867d34419415b3d3a33394cac6cd9660d90c053e3f7099ad2659d`; source file was not modified. Its direct decoded PCM was byte-compared against the beginning of the padded PCM narration stem and matched exactly. Padding was 11,856 bytes of 24-bit stereo PCM (44,100 Hz).
- Separate stems: `audio/scene_04_v2/scene_04_v2_narration.wav`, `scene_04_v2_music_piano_jazz.wav`, `scene_04_v2_effects_silence.wav`. Music reuses the established Scene 1 V10 piano bed, loop crossfaded, with 0.25 s opening and 0.75 s closing fades. Music is sidechain-compressed by the narration. No new music or effects were introduced.
- Measured loudness (Ubuntu FFmpeg ebur128): narration −15.3 LUFS / −1.0 dBFS true peak; music −30.1 LUFS / −12.7 dBFS; final mix −19.7 LUFS / −5.5 dBFS. Effects stem is silent by design. Final mix used measured two-pass loudness normalization to −20 LUFS target and −1.5 dBTP ceiling.
- Visuals: 293 Termux Pillow JPEG frames at 1920×1080 in `scenes/scene_04_new_year/frames_v2/`. Ubuntu proot FFmpeg encoded video and AAC audio.
- Ubuntu FFprobe confirmed expected streams, dimensions, frame rate, frame count and durations. Ubuntu FFmpeg full decode with `-xerror` passed. Continuity audit: 293 video and 527 audio packets; no DTS gaps above 1.5 ms.
- Original V1 frames and contact sheet remain preserved. V2 contact sheet: `exports/previews/scene_04_v2_contact_sheet.jpg`; storyboard: `scenes/scene_04_new_year/scene_04_v2_storyboard.json`.
- Speech pauses anchor the composition changes. Word-level animation timings within uninterrupted speech are editorial estimates and need playback review.
