# Scene 3 V2 technical render report

- Candidate: `exports/mp4/scene_03_digital_safety_v2_review_candidate.mp4`
- Video: H.264 High, 1920×1080, 16:9, 24/1 fps, 412 frames, 17.166667 s.
- Audio: AAC LC, stereo, 44.1 kHz, 741 packets, 17.161995 s. It is stream-copied from V1 without re-encoding. AAC stream SHA-256 from Ubuntu FFmpeg streamhash: `27e6cba516d16b018f178ab84bbbf7cfbbf7b8e74b893404c5eaaacbebda884f`; the V1 and V2 hashes match exactly.
- Original narration source: `audio/narration/sc_03.mp3`, measured 17.162449 s; source file was not modified. Its V1-derived narration/music mix is retained.
- Image source: 412 isolated Termux Pillow JPEG frames in `scenes/scene_03_cybersecurity/frames_v2/`.
- Encoding and muxing used Ubuntu proot FFmpeg; environment confirmed `/usr/bin/ffmpeg`, `/usr/bin/ffprobe` and shared project access at `/mnt/sdcard/YCA_CHRISTMAS_2026`.
- Ubuntu FFprobe confirmed expected stream codecs, dimensions, rate, frame count and durations. Ubuntu FFmpeg full decode with `-xerror` completed with no errors.
- Visual-only revision: no changes to V1, V1 stems, narration source, or Scene 1 logo artwork.
- Contact sheet: `exports/previews/scene_03_v2_contact_sheet.jpg`; storyboard: `scenes/scene_03_cybersecurity/scene_03_v2_storyboard.json`.
- Human playback review remains required for visual pacing against the spoken phrases and complete mix.
