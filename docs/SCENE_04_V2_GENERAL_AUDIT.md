# Scene 4 V2 general audit — A New Digital Future

Audit target: `exports/mp4/scene_04_new_year_v2_review_candidate.mp4`

Audit date: 2026-12-12

## Scope and evidence

Reviewed the full Scene 4 V2 contact sheet, a frame strip around each of the five internal composition changes, and representative frames across Scene 3 V2 into Scene 4 V2. Checked the Scene 4 storyboard and script, compared logo placement, palette, title hierarchy and audio measurements against Scene 3 V2, and reviewed Ubuntu FFprobe, FFmpeg decode, packet continuity and loudness reports.

- Transition frame strip: `exports/previews/scene_04_v2_transition_audit.jpg`
- Main contact sheet: `exports/previews/scene_04_v2_contact_sheet.jpg`
- Machine verification: `logs/scene_04_v2_verification.json`

## Findings

### Story, composition and visual hierarchy

All spoken ideas have clear visual counterparts: 2027 horizon; learning, innovation, creation and leadership; opportunities; achievements; partnerships; and reasons to smile. The repeated lower title band gives the fast second sentence a stable reading anchor. The gold portal, dimensional achievement plinths, linked human emblems and sunrise-smile medallion provide distinct visual silhouettes. The composition ends with a hopeful hold and leaves the complete YCA greeting lockup for Scene 5.

### Camera, depth, colour and design integration

The opening route, perspective floor, moving blue/gold light lines and warm horizon give the camera a forward direction. Layered portal planes, shaded panels, bevels, ground shadows and light spill add 2.5D depth. The warm horizon grows from the established navy/royal blue/gold/ivory language without changing brand identity. The original Scene 1 medallion asset and wordmark treatment remain intact; typography and safe-area placement match Scene 3.

### Animation and transitions

Each composition has an eased entrance, a distinct emphasis action and an exit drift/fade. Four learning-to-lead symbols rise and pulse individually. Frame samples around the pause-aligned changes show a short visual breath between compositions; the transition remains on the dark perspective field, with no abrupt image flash. The Scene 3 ending and Scene 4 opening both fade, creating a calm handoff into the hopeful 2027 reveal.

Beat changes align with measured silence intervals at approximately 2.376, 5.910, 8.098, 9.258 and 10.489 seconds. Word-level emphasis inside uninterrupted narration is an editorial interpretation, not phoneme-aligned timing.

### Typography and brand

YCA medallion size and position, academy wordmark, Cinzel display face, Montserrat supporting face, gold divider and lower title band remain consistent with Scene 3. The longest phrase, “COUNTLESS REASONS TO SMILE,” fits inside the title safe area. Headline legibility is clear in full-resolution frames; the corner branding and small ornament remain secondary.

### Audio and scene-to-scene consistency

The original Scene 4 MP3 is unchanged; its SHA-256 matches the render record. The narration PCM stem prefix was byte-compared with direct source decode and matched. The V2 mix measures −19.7 LUFS integrated / −5.5 dBFS true peak. Narration measures −15.3 LUFS; the reused piano bed measures −30.1 LUFS. Scene 3 V2 measures −19.9 LUFS / −5.8 dBFS true peak, so the scene mixes are closely matched in level. Narration-keyed ducking and the measured peak ceiling preserve headroom. No new music or sound effects were introduced; the effects stem is intentionally silent.

The final 0.5 seconds of Scene 3 and first 0.5 seconds of Scene 4 show the intended narration pause and piano fades. Their level taper is gradual, without a hard digital discontinuity. Objective playback sample analysis supports this; a human listening pass is still needed to judge the piano’s subjective feel and spoken-word clarity on speakers/headphones.

### Technical integrity

Ubuntu FFprobe confirms 1920×1080, 24 fps, H.264/AAC, 293 frames, 12.208333 seconds picture, and 12.199002 seconds AAC against the measured 12.199184-second MP3. Ubuntu FFmpeg full-file decode passed. The continuity audit found no packet gaps over 1.5 ms in 293 video or 527 audio packets. No render, checksum, frame-count or source-audio preservation issue was found.

## Audit conclusion

No blocking visual, brand, timing, audio-level or technical correction is required before Scene 5. Scene 4 V2 is fit to continue as the approved sequence candidate. Preserve it unchanged. Complete a human playback check of the Scene 3→4 join and phrase timing before final assembly.

## Scene 5 continuity direction

Carry the same logo/wordmark and title-band treatment into the final greeting. Give the academy name, Christmas/New Year greeting, motto and “See you in 2027” distinct readable emphasis. Resolve the piano naturally and hold the exact original YCA logo on the final end card. Keep the narration in front and do not add unapproved instruments or effects.
