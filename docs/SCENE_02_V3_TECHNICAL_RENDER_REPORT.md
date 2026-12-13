# Scene 2 V3 technical render report

- Review candidate: `exports/mp4/scene_02_connection_v3_live_action_review_candidate_fullframe.mp4`
- Picture: 1920×1080, 16:9, 24/1 FPS, H.264, 326 frames, 13.583333 s.
- Audio: AAC stereo, 44.1 kHz, 13.557007 s. This AAC stream is copied without re-encoding from `exports/mp4/scene_02_connection_v1_candidate.mp4`.
- AAC compressed packet MD5 matches V1 exactly: `aa52365c5910107e989afa6ce9483aff`. This preserves the existing narration/music mix. Original narration MP3 SHA-256: `05d2212ea74f5e264032ba18580f287065d66d1ab4e526b8f151671c6fdf2bf2` (source file not modified).
- Measured source MP3 format duration is 13.557551 s. The CFR picture spans 13.583333 s (one 24 fps frame-grid interval over the nominal narration window); the AAC presentation duration is 13.557007 s. No speech samples were retimed or replaced.
- Ubuntu FFmpeg full decode with `-xerror` passed. FFprobe confirmed expected codecs, frame size, frame rate, frame count and stream durations.
- All source-clip audio was excluded. No new music or effects were added; V1's existing AAC mix is carried through unchanged.
- Visual references: `exports/previews/scene_02_v3_live_action_contact_sheet.jpg`; shot metadata: `scenes/scene_02_connection/scene_02_v3_storyboard.json`.
- This is a technical review candidate, not client-approved. Human playback review is still needed for phrase-to-cut pacing and subjective audio balance. The picture contains authored captions; exact word-level speech timestamps are not asserted.
- Superseded mux test: `exports/mp4/scene_02_connection_v3_live_action_review_candidate.mp4` has 325 frames because the mux used `-shortest`; it is preserved but should not be reviewed. The full-frame candidate listed above retains all 326 frames.
