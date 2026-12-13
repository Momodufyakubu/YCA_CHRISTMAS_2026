# Scene 2 V3 — visual and audio continuity audit

Date: 2026-12-12  
Candidate audited: `exports/mp4/scene_02_connection_v3_live_action_review_candidate_fullframe.mp4`  
Comparison reference: `exports/mp4/scene_01_intro_v11_curved_sleigh_candidate.mp4`

## Audit scope

Reviewed the Scene 2 V3 contact sheet and a 24-frame boundary/sequence sheet: five samples from the final 1.5 seconds of Scene 1 and nineteen samples across the Scene 2 opening, every visual beat, and closing. Compared the logo lockup and font families against Scene 1 V11. Reviewed the storyboard boundaries, renderer compositing, source/mix reports, measured loudness, stream metadata, AAC packet identity, and the existing full-decode result. This was a rendered-frame and technical mix audit. Browser playback/audio perception was unavailable, so subjective playback is not claimed.

Visual audit image: `exports/previews/scene_02_v3_scene_boundary_visual_audit.jpg`.  
Sequence contact sheet: `exports/previews/scene_02_v3_live_action_contact_sheet.jpg`.  
Five-second direct-boundary audio excerpt for client playback: `exports/previews/scene_01_v11_to_scene_02_v3_audio_transition_audit.mp3`. It joins Scene 1's final 2.5 seconds to Scene 2's first 2.5 seconds for review; it is an audition file, not a new scene export or final assembly.

## Findings

### Visual composition and continuity

- The seven image/footage beats cover the academy, lesson, practical computer skills, young learners, family/community, an individual learner speaking, and the closing group. The cuts span 0–13.5833 seconds at 0, 1.875, 3.0833, 4.4167, 8.5833, 10.6667, and 12.0 seconds. The visual beats map to spoken ideas and existing measured pauses; word-level timestamps are not asserted.
- Scene 1 ends on a near-black fade. Scene 2 currently cuts from that frame directly to a bright classroom shot, without a visual fade-in. The first image is readable and the cut clearly starts a new location, but the brightness jump is the largest visual handoff point to judge in playback.
- Scene 2 ends on a held community photo with the final thank-you caption. It resolves the scene and holds through the narration end. Internal picture cuts are direct cuts; no transition overlaps or covers narration.
- Source exposure varies naturally: the computer-class shots are darker, the workshop windows are bright, and the group photo is outdoors. The consistent navy lower-third wash, gold rule, and gentle overall grade tie them together. I found no overlay that blocks a face or the main classroom display in the sampled frames.
- The corner lockup uses Scene 1's existing medallion image from `scenes/scene_01_intro/build/logo_medallion_1024.png`, plus the same tracked Montserrat wordmark treatment. The original logo artwork was not redrawn or modified.
- V3 captions use Cinzel 600 at 54 px (44 px for the longest lines); the small tracked category line uses Montserrat 500 at 19 px, and the corner wordmark uses Montserrat 500 at 25 px with 7 px tracking. This matches Scene 1's Cinzel title and Montserrat brand family. Scene 1's centered main title is larger (128 px) and its subtitle uses Cormorant Garamond (44 px); V3's smaller lower-third captions are an intentional hierarchy change for moving live-action backgrounds.
- **Christmas bell décor is absent from Scene 2 V3.** The visuals carry the Christmas identity through the gold/navy treatment and “CHRISTMAS 2026” line, while the source footage remains documentary and uncluttered. There are no bells, snow, or greenery over the footage. This is the clear visual item to decide before treating the Christmas ornament thread as continuous with Scene 1.

### Music and dialogue continuity

- Scene 1 V11 and Scene 2 V3 use the same soft piano timbre/bed from Scene 1 V10/V11. V3 copies V1's AAC mix packet-for-packet, so the new live-action picture does not change narration or music.
- Measured final mixes are closely matched: Scene 1 V11 is −19.9 LUFS integrated / −5.6 dBFS true peak; Scene 2 is −19.7 LUFS / −5.0 dBFS. Piano stems are −29.7 LUFS in Scene 1 and −30.0 LUFS in Scene 2. The difference is 0.2 LU integrated overall and 0.3 LU for the piano stem.
- Scene 2 extends the same piano phrase with a 0.8-second crossfade loop and a tail fade. Scene 1's piano fades over its final 0.7 seconds; Scene 2's bed starts its loop from the beginning of the phrase. Thus instrumentation, motif and level are consistent, while the musical phrase itself restarts at the scene cut instead of continuing bar-for-bar. The attached audition excerpt lets the client judge whether that restart feels natural.
- The source MP3 files are untouched. Scene 2 audio is 13.557007 s against the 13.583333 s CFR picture; Scene 1 audio is 9.951995 s against a 9.958333 s picture. These are AAC/CFR frame-grid differences, not narration edits.
- Since this runtime cannot listen to rendered audio, client playback remains necessary to judge the audible cadence, the phrase reset, and the dialogue/music relationship. Existing mix analysis shows no technical peak/clipping issue; final Scene 2 mix is −19.7 LUFS / −5.0 dBFS true peak.

## Recommendation and review boundary

V3 is visually coherent and keeps the YCA logo and type families consistent. The two matters for client decision are the documentary style's lack of visible bell décor and the phrase restart in the piano bed. The Scene 1→2 cut also moves from near-black to a bright room without a video fade. These are observations for review; no creative changes were made during this audit so the loved V3 candidate remains intact. Scene 2 remains pending client playback/review. Scene 3–5 and complete-video assembly remain unstarted.
