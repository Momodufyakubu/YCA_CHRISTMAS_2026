# Scene 5 V3 — Motto timing correction

The V2 review candidate began fading out the three-line motto about 0.3 seconds before its beat ended. That placed the visual exit on the narration's final motto phrase. The narration is unchanged.

V3 holds the last clean, fully readable motto composition for seven additional frames at 24 fps (frames 302–308, 12.583–12.833 seconds). It resumes the existing “See You in 2027” transition at frame 309 (12.875 seconds). This adds roughly 0.29 seconds of readable motto hold and keeps the title on screen through the detected end of the spoken phrase and its short pause.

The adjustment is picture-only. Ubuntu FFmpeg encoded a new H.264 video and copied the V2 AAC stream without re-encoding. V2, the original narration, all Scene 5 art and the V2 frame sequence remain preserved. Scene 5 is still a standalone review candidate; no full-film assembly was made.

Verification: 1920×1080, 24 fps, 381 frames, 15.875-second picture, 15.856009-second AAC, full decode passed, and decoded AAC PCM matches V2 exactly. The source MP3 SHA-256 remains `0f8ba9b32ce695b4b463104c21715d516c4492e786bcf76b95c4a939420b7f52`.

Focused timing sheet: `exports/previews/scene_05_v3_motto_sync_contact_sheet.jpg`. Render details: `logs/scene_05_v3_motto_sync_render.json`; verification: `logs/scene_05_v3_motto_sync_verification.json`.
