# YCA Christmas 2026 — Scene 2 redesign handoff

Updated: 2026-12-12

## Current decision

The client rejected `scene_02_connection_v2_review_candidate.mp4` after visual inspection. Treat it as **NO GO**. Do not use it as the approved Scene 2 design or proceed to Scene 3. The client requests a redesign using image and video assets from `assets/illustrations`, composed to depict the narration script. Video asset audio may be removed or reduced as needed; the original narration remains authoritative.

## Project and specification

- Project root: `/storage/emulated/0/YCA_CHRISTMAS_2026`
- Narration: `audio/narration/sc_02.mp3` (preserve unchanged; measured format duration 13.557551 s)
- Narration script is in `audio/YCA_CHRISTMAS_2026_audio_sync/docs/SCENE_PRODUCTION_NOTES.md`
- Delivery: 1920×1080, 24 fps, H.264 MP4, AAC
- Use Termux Python/Pillow for image/frame work; Ubuntu proot FFmpeg/FFprobe for video and audio operations.
- Preserve V1, rejected V2 outputs, source artwork, narration, and existing frames. Use a new isolated version/export for the redesign.
- Scene 1 V11 is approved; retain its YCA identity and exact logo treatment.

## Completed work to date

- Scene 1 V11 is approved and retained.
- Scene 2 V1 exists at `exports/mp4/scene_02_connection_v1_candidate.mp4`.
- A first Scene 2 V2 design was created with illustrated scenes and is now rejected. Final rejected export: `exports/mp4/scene_02_connection_v2_review_candidate.mp4`.
- Earlier V2 experiments are also retained: `exports/mp4/scene_02_connection_v2_narrative_compositions_candidate.mp4` and `exports/mp4/scene_02_connection_v2_phrase_compositions_review_candidate.mp4`. Do not present these as approved.
- V2 contact sheet: `exports/previews/scene_02_v2_narrative_compositions_contact_sheet.jpg`; V1/V2 comparison: `exports/previews/scene_02_v1_v2_composition_comparison.jpg`.
- Existing V2 renderer: `scenes/scene_02_connection/render_scene_02_v2.py`; it is an implementation reference only, not a creative direction to preserve.
- Existing measured-pause storyboard: `docs/SCENE_02_V2_STORYBOARD_AND_TIMING.md`. Pause windows are useful as rough transition cues, but word-level timing is not established.
- Scene 2 V2 technical verification is recorded in `audio/scene_02_v1/SCENE_02_V2_TECHNICAL_RENDER_REPORT.md` and `logs/scene_02_v2_verification.json`.

## Required next work

1. Inventory every file under `assets/illustrations`, including image/video dimensions, duration, frame rate, audio streams, and visual content. Make contact sheets or short muted previews as needed for review.
2. Identify which assets visibly match each narration subject, action, and phrase. Inspect complete video clips, not just filenames. Extract/select frames where useful. Do not use clip audio unless deliberately mixed; favor the existing narration and mute source clips by default.
3. Develop a new shot-by-shot visual plan around the actual script and available assets. Keep each major phrase/action visually distinct and set shot changes against the measured pauses. Flag phrase timing within uninterrupted speech for playback review instead of inventing precise word times.
4. Match the approved Scene 1 look: navy/royal blue/gold/white color grade, exact original YCA logo and Scene 1 corner medallion lockup, typography scale, lighting, texture, contrast, and transitions. Use compositing, masks, motion tracking, parallax, or restrained 2.5D depth where the source media supports it. Do not force the prior generic framed-card composition.
5. Create an isolated Scene 2 redesign candidate and review materials, preserving V1/V2 and all source illustrations/video. Then verify encode and full decode with Ubuntu FFmpeg/FFprobe.
6. Update this handoff and `PRODUCTION_STATUS.md` with exact actions and unresolved creative/timing issues. Stop for client review; do not start Scenes 3–5 or full-video assembly.

## Important unresolved items

- No illustration/footage inventory has been completed yet.
- The rejected V2's composition is not approved; do not reuse it as the new design template.
- Exact word-level subtitle/phrase timestamps have not been established.
- Human visual review is required before approval. Avoid claiming playback/listening checks that were not actually performed.


## Scene 2 V3 continuity audit (2026-12-12)

A visual/audio audit is now recorded in `docs/SCENE_02_V3_VISUAL_AUDIO_AUDIT.md`. It inspects 24 sampled boundary/sequence frames, V3 typography/logo against Scene 1 V11, narration/music loudness, phrase loop construction, and stream identity. Contact sheet: `exports/previews/scene_02_v3_scene_boundary_visual_audit.jpg`. Client audition excerpt: `exports/previews/scene_01_v11_to_scene_02_v3_audio_transition_audit.mp3` (Scene 1 last 2.5s + Scene 2 first 2.5s only).

Audit conclusion: logo and Cinzel/Montserrat language are consistent; mix level and piano timbre are closely matched. The piano phrase restarts at the cut after Scene 1's tail fade. Scene 2 has no visible bell/snow/greenery décor, and the outgoing near-black image cuts directly to bright footage. These are explicitly flagged for client playback/decision. No changes were made to the V3 candidate during this audit. Scene 2 remains pending review, and Scene 3 is not started until the client review step is complete.


## Subsequent client direction

The client later asked to proceed with Scene 3. Scene 3 V1 has now been rendered as an isolated review candidate; see `docs/SCENE_03_V1_REVIEW_NOTE.md` and `audio/scene_03_v1/SCENE_03_V1_TECHNICAL_RENDER_REPORT.md`. Scene 2 V3 remains unchanged and pending its own playback review. Scenes 4–5 and full-video assembly remain untouched.
