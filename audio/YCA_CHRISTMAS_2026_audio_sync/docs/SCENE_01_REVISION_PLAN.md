# Scene 1 Revision Plan (Phase 2)

## Existing material inspected and preserved

- `scenes/scene_01_intro/render_scene.py`, `frames/`, and `exports/mp4/scene_01_intro.mp4`: legacy 1920×1080, H.264, 24 FPS, 240 frames, 10.000s, silent. Full decode passed.
- `scenes/scene_01_intro/render_scene_v2.py`, `engine/`, `frames_v2/`, source SVGs/build artwork, preview images/contact sheet, and logs: v2 is a 1920×1080, H.264, 30 FPS, 360-frame, 12.000s silent picture master. Full decode passed. The stored v2 FFprobe report also records a successful decode.
- Neither existing export is to be replaced. Scene 1 narration is 9.952653s.

## Minimum safe revision

1. Use Scene 1 v2 as the visual base because it contains the established cinematic artwork and original logo presentation. Retain its visual design and approved assets.
2. Make an isolated, versioned revision output and frame directory (for example, `frames_v3/` and `scene_01_intro_v3.mp4`). Do not point the revision at either existing export or existing frame directory.
3. Render at 24 FPS for the measured 9.952653-second narration. The nearest constant-frame-rate picture length is 239 frames (9.958333s); keep the original MP3 unchanged and mux it as AAC. Verify the small frame-grid/container duration difference without stretching or truncating narration.
4. Update the v2 renderer’s hardcoded assumptions in the isolated revision: frame rate, target duration/frame count, verification predicates, output path, log path, and frame sequence path. Its verifier currently requires 30 FPS, 12 seconds, and 360 frames.
5. Retiming is also needed for the v2 animation beats. The configured type-out starts at 9.70s, ends at 10.85s, and global fade-out runs from 11.00–11.95s; those latter timings extend past the new scene duration. Re-time the ending beats inside 9.952653s while preserving the existing reveal, palette, logo treatment, typography, and composition. Review preview frames before encoding.
6. Mux the unchanged `sc_01.mp3` as AAC in Ubuntu proot FFmpeg. Verify 1920×1080, 24/1 FPS, H.264, AAC, expected frame count, measured audio duration, and complete decode with Ubuntu FFprobe/FFmpeg.

No Scene 1 render or modification was performed in Phase 2. This is a plan for approval before implementation.
