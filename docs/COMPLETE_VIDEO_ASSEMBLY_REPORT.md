# YCA Christmas 2026 — Complete Video Assembly Report

**Status:** Review candidate assembled from the latest reviewed Scene 1–5 exports.
**Assembly date:** 2026-12-12

## Output

- Video: `exports/mp4/YCA_Christmas_2026_complete_review_candidate.mp4`
- Contact sheet: `exports/previews/YCA_Christmas_2026_complete_contact_sheet.jpg`

## Scene order and source exports

1. Scene 1 — `exports/mp4/scene_01_intro_v14_cinematic_depth_candidate.mp4`
2. Scene 2 — `exports/mp4/scene_02_connection_v4_fadein_review_candidate.mp4`
3. Scene 3 — `exports/mp4/scene_03_digital_safety_v2_review_candidate.mp4`
4. Scene 4 — `exports/mp4/scene_04_new_year_v2_review_candidate.mp4`
5. Scene 5 — `exports/mp4/scene_05_christmas_new_year_v4_review_candidate.mp4`

## Technical verification

- Container/codecs: MP4, H.264 video, AAC-LC stereo audio.
- Video: 1920×1080, 24/1 fps, 1,651 frames, 68.791667 seconds.
- Audio: 44.1 kHz stereo, 68.777007 seconds in the final AAC stream.
- File size: 38,204,747 bytes.
- Ubuntu FFprobe confirmed the final stream properties.
- Ubuntu FFmpeg decoded the complete exported file without errors.
- Source frame counts were retained in order. The source video frame durations add to 68.791667 seconds; no scene frames were dropped or repeated.
- Each scene audio stream was concatenated in order without speed changes or source narration edits. The output was encoded as a single AAC stream.
- No source exports, artwork, or narration files were replaced or deleted.

## Loudness measurement

Ubuntu FFmpeg EBU R128/loudnorm analysis measured the complete mix at **−19.94 LUFS integrated**, **−5.08 dBTP true peak**, and **3.40 LU loudness range**. This is below a −16 LUFS online-video target. The assembly did not apply loudness normalization or other mix changes, so the existing scene mixes remain intact; review the overall level before treating this as a delivery master.

## Review notes and unresolved items

- Contact sheet frames were sampled from all five scenes and inspected for scene order and broad visual continuity.
- This is an assembled review candidate. A full human playback review of the complete programme and each scene join is still recommended.
- The final soundtrack follows the scene exports' existing audio. The assembly does not add new transitions, music, or sound effects between scenes.
- The AAC encoder adds a small stream-duration difference relative to the sum of input AAC packet durations. The narration content was not retimed; the video remains 68.791667 seconds.
