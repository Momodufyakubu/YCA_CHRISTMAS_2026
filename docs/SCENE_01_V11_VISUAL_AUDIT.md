# Scene 1 visual audit — V10 baseline and V11 curved-path candidate

## Scope and method

Reviewed the V10 and V11 renderers, animation/layer ordering, V11 output frames across the full 9.95-second shot at approximately half-second intervals, and full-resolution V11 frames during the sleigh crossing. Compared V10 and V11 contact sequences and checked the original YCA logo asset. This was a rendered-frame and source-code audit; browser video playback was unavailable. The V11 render is a separate candidate and does not replace V10.

## Summary

The production has a coherent premium Christmas graphic identity: navy and royal blue form the environment, gold and ivory establish the light and type hierarchy, and restrained red/green accents code the ornaments, balloons and gifts. The large breathing star, YCA lockup and centered title establish an immediate focal order. V11 changes the sleigh from V10's nearly horizontal traversal to a cubic Bézier arc and places it behind the nearer holiday elements. It now clears the upper-left YCA lockup on exit.

The curved route is visible in the late-middle section. Since the star is rendered as a foreground layer, it masks a portion of the sleigh as the path crosses behind it. This helps communicate depth, though at some instants it divides the sleigh visually around the star. Review this overlap in playback to decide whether the occlusion feels cinematic or distracts from the Santa beat.

## Craft-area findings

### Camera movement and cinematography

- The background plate has a restrained push-in: crop zoom moves from approximately 1.018 to 1.056 over the shot, with a small vertical shift. The single continuous move suits the short title reveal and avoids unnecessary cuts.
- Most foreground graphics use fixed screen-space positions rather than the background camera transform. This makes the shot read as layered motion design, but weakens physical camera parallax. A future pass could group layers by depth and apply coordinated, smaller transforms.
- The composition holds a centered frontal view. That protects the logo/title and gives the star a ceremonial, poster-like quality. It does not attempt a perspective camera orbit, which is consistent with the existing artwork.

### Composition and alignment

- The star is the brightest central anchor; the title is the dominant text; logo and subtitle are secondary. This hierarchy is quickly legible.
- Balloon clusters balance left and right. Edge trees and gifts frame the bottom corners without blocking the main title. The title block is centered and has useful negative space around the letterforms.
- V10's late sleigh route crossed the upper-left logo/wordmark. V11's changed curve and layer order keep the brand lockup readable and the sleigh fully out of frame before the closing fade.
- The sleigh's central crossing intersects the star's silhouette. This is a strong foreground/background overlap but briefly obscures parts of Santa and the vehicle. Consider that the main subjective review point for V11.

### Depth, perspective and illusion

- Depth cues include the background push-in, distant and near fir silhouettes, converging floor rays, layered snow/bokeh, balloon rise, cast shadows and overlap order.
- Balloon and bauble shells use highlights, darker edges, caps and shadows. Gifts use front/top/side planes, ribbons and ground shadows. These support the requested 2.5D look.
- The sleigh is a large clean vector illustration. The curved path now gives it a more intentional flight trajectory, with ornaments/balloons in front. Its reindeer legs and sleigh body remain largely non-articulated; no banking or perspective scale change is applied. These are possible later refinements, not needed to fix V10's path defect.
- Several layers remain screen-space rather than sharing a single 3D perspective. The effect is illustrative rather than photorealistic and fits the established style.

### Animation and transitions

- Star scale breathes gently without the old flash/flicker. Balloon groups float with offset sway and delayed ribbon response. Snow, stars and gold particles provide continuous atmosphere.
- Logo-to-corner movement and title/gift entrances use easing and preserve a stable final composition.
- The V11 Bézier trajectory creates an arcing sweep and an off-frame exit. The star occlusion is the only notable overlap to judge in motion.
- The closing fade begins at 9.70 seconds and ends at 9.952653 seconds, about six frames. This respects the narration window. A longer fade would require reopening timing and is not part of this candidate.

### Typography and brand

- The widely tracked gold serif title reads against the navy background. Eyebrow and subtitle provide a clear scale hierarchy; the corner wordmark is legible when unobstructed.
- The original YCA logo file was retained, including its use in balloon medallions. No logo redesign was made.
- Light particles sometimes pass over lettering. Their restrained opacity keeps the type readable in still review; motion playback should confirm that no particle creates a distracting flash over a letter.

### Colour, texture, lighting and shadows

- Navy/royal blue, gold and ivory remain integrated across the star, typography, balloon medallions and sleigh trim. Christmas green/red are supporting accents.
- Star bloom, soft gradients, grain, snow and glints add atmosphere while keeping the established palette.
- Balloons and gifts have stronger dimensional shading than trees and sleigh. The sleigh's flatter vector treatment is visually clean but slightly less materially integrated with the shaded balloons. Subtle matching rim light/shadow could improve this later without changing its design.
- Shadow use is most effective under balloons and gifts. Trees act as silhouettes, so their limited surface shading is stylistic rather than a perspective error.

## Priority recommendations

1. **Resolved for V11:** replace the nearly straight sleigh route and preserve the upper-left YCA lockup through the exit.
2. **Review V11 playback:** assess the sleigh/star occlusion during the center crossing; decide whether the masking reads as depth or hides too much of Santa.
3. **Future polish:** give major depth groups coordinated parallax and add restrained sleigh banking/runner perspective if the client wants more physical motion.
4. **Future timing only:** lengthen the six-frame end fade only if the narration window is explicitly reopened.

## Review assets

- V11 MP4: `exports/mp4/scene_01_intro_v11_curved_sleigh_candidate.mp4`
- V11 contact sheet: `exports/previews/scene_01_v11_contact_sheet.jpg`
- V10/V11 comparison: `exports/previews/scene_01_v10_v11_ab_comparison.jpg`
- V10 baseline audit: `docs/SCENE_01_V10_VISUAL_AUDIT.md`
- Technical verification: `logs/scene_01_v11_curved_sleigh_verification.json`
