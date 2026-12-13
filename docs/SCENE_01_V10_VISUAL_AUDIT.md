# Scene 1 V10 visual audit

**Review scope:** V10 source renderer and all 239 rendered frames at 24 fps, reviewed in a 0.5-second contact sequence plus full-resolution frames near the sleigh/logo crossing. The contact sheet is `exports/previews/scene_01_v10_audit_sequence.jpg`. This was a still-frame and source-code audit; browser video playback was not available in this session. Termux Pillow and Ubuntu FFmpeg/FFprobe were already installed and sufficient for the visual review, so no additional packages were needed.

## Overall assessment

The scene has a coherent premium holiday identity: deep navy and royal blue provide a stable ground, gold carries the light and hierarchy, and restrained red/green accents identify the festive objects. The central star, YCA lockup and title are easy to find. The illustration language is consistent across the balloons, baubles, gifts, trees and sleigh, with the balloons and ornaments showing the strongest volume cues.

V10’s sleigh route is the main visible composition defect. The almost horizontal path crosses the top-left YCA logo and wordmark near 8 seconds. At full resolution the reindeer and sleigh pass through the lockup area, reducing logo clarity. V11 addresses this with a curved route and a deeper layer position.

## Audit by craft area

### Camera and cinematography

- The background uses a restrained push-in: the crop zoom moves from 1.018 to 1.056 across the scene, with a small vertical crop shift. This creates a gentle cinematic approach without disrupting the centered title.
- Most graphic layers are positioned in screen coordinates and do not inherit that crop. The result reads as an illustrated parallax effect, but the foreground and background do not share one consistent camera transform. This is subtle in this short shot; a future 2.5D pass could group layers by depth and apply coordinated camera motion.
- The shot has one continuous camera idea and no distracting cuts. The star and title remain stable focal anchors.

### Composition and hierarchy

- The center star and large gold title establish a clear focal hierarchy. The central logo handoff to the upper-left lockup is legible in most frames.
- Balloon groups balance the upper-middle width; corner trees and gifts frame rather than cover the title. The title and subtitle retain open navy space around their letterforms.
- V10 sleigh/logo collision at about 8 seconds is a high-priority correction. Its path also reads nearly straight because vertical movement is only a small bob relative to the 3,100-pixel horizontal travel. V11 uses a cubic curve and moves the final pass below the upper-left lockup.

### Depth, perspective and dimensional illusion

- Useful depth cues include a slow background push-in, layered edge trees, converging ground rays, falling snow at several apparent depths, foreground bokeh/gold particles, and scaled shadowed objects.
- Balloons and baubles have highlights, darker edge shading, caps/knots and drop shadows. The gifts have front, top and side planes, ribbon bands and floor shadows. These are effective 2.5D cues at the delivery size.
- The scene remains stylized motion graphics rather than a physically consistent 3D camera space: some parallax layers remain screen-locked, and gifts/ornaments use clean vector shading rather than material texture. This fits the approved visual style.
- The sleigh is drawn with bright linework and simple vector planes. Its current reindeer legs and sleigh body do not articulate or bank with travel, so the ride can feel like a polished illustration sliding through space. The V11 path improves its trajectory and foreground occlusion; articulated gait, pitch and lighting would be a separate enhancement.

### Animation and transitions

- The star uses restrained breathing scale, not a flicker. Balloon rise, group sway and delayed ribbon flutter create a gentle buoyant motion. Trees and ornaments have subtle drift; snow and gold particles provide continuous atmosphere.
- The title reveal, logo flight to the corner and gift entrance use eased timing and read clearly in the half-second sequence.
- V10 sleigh motion lacks a visible arc and its path crosses the brand lockup. V11 corrects both the trajectory and its layer order so foreground balloons/ornaments can occlude it naturally.
- The end fade spans about 0.25 seconds (roughly six frames at 24 fps). It meets the narration window, though a 0.4–0.5 second close would feel more graceful if timing is reopened in a future pass.

### Typography, alignment and readability

- The centered Cinzel title, smaller subtitle and eyebrow form a strong hierarchy. Gold on navy is high contrast, and the text is centered within safe margins.
- The corner YCA lockup is aligned to the same left-side anchor across its hold. Its readability is specifically compromised only when the V10 sleigh crosses it; V11 moves the sleigh below this area.
- Balloon medallions repeat the original YCA mark as requested. At full frame they read as branded details; at thumbnail size they are decorative rather than legible text.

### Colour, texture, light and shadow

- Navy, royal blue, gold and ivory stay consistent. Christmas red and green appear as controlled accents instead of competing palettes.
- The star bloom is the brightest element and appropriately leads the eye. Snow, subtle grain and gold flecks add texture without changing the palette.
- Balloon shading and gift-plane separation are among the most dimensional details. Trees and the sleigh use flatter silhouettes, which keeps the composition from becoming overly busy but makes those elements less integrated with the shaded balloons.
- A few particles cross the type area. Their restrained opacity keeps the title readable, though foreground particles should remain sparse around key letterforms.

## Priority recommendations

1. **High — route and layer the sleigh to protect the YCA lockup.** Implemented for the V11 candidate: a curved right-to-left path that travels above the central focal area, descends below the upper-left lockup near exit, and sits behind foreground balloons/ornaments.
2. **Medium — unify camera transforms across depth groups.** For a later approved pass, move background, midground and foreground layers with controlled parallax rather than scaling only the background plate.
3. **Medium — refine the sleigh’s physical motion if more realism is desired.** Consider a slight pitch/bank and coordinated reindeer gait while preserving the current scale and illustration style.
4. **Low — consider a longer closing fade.** The current six-frame fade is concise; lengthening it would give the final title/star hold more room, but would require a timing approval because the narration window is fixed.

## Audit outputs

- V10 audit sequence: `exports/previews/scene_01_v10_audit_sequence.jpg`
- V10 contact sheet: `exports/previews/scene_01_v10_contact_sheet.jpg`
- V10/V11 comparison: `exports/previews/scene_01_v10_v11_ab_comparison.jpg` (generated with the V11 candidate)
