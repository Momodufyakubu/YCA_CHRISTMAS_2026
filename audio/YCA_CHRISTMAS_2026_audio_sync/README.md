# YCA Christmas 2026 — Audio Sync Package

## Authoritative measured audio
Five existing narration clips were measured with Ubuntu proot FFprobe 6.1.1-3ubuntu5. All are stereo MP3 at 44.1 kHz. The original recordings are preserved without modification.

| Scene | File | Duration | Cumulative interval |
|---:|---|---:|---:|
| 1 | `sc_01.mp3` | 9.952653s | 0.000000–9.952653s |
| 2 | `sc_02.mp3` | 13.557551s | 9.952653–23.510204s |
| 3 | `sc_03.mp3` | 17.162449s | 23.510204–40.672653s |
| 4 | `sc_04.mp3` | 12.199184s | 40.672653–52.871837s |
| 5 | `sc_05.mp3` | 15.856327s | 52.871837–68.728164s |

**Combined narration duration: 68.728164 seconds.** Scenes are concatenated in order with no added gaps. See `scene_timing.json` and `scene_timing.csv` for the authoritative timing.

## Delivery specification
- 1920×1080, 16:9, 24 FPS
- MP4 container, H.264 video, AAC audio
- Preserve the five MP3 sources; do not shorten, stretch, replace, or edit them.

## Subtitles
`subtitles/YCA_Christmas_2026_draft.srt` is retained unchanged as an estimated draft. Its timing was created against the superseded 76.536-second timeline and does not match the current MP3 boundaries. Every cue requires playback review; no replacement speech timings have been inferred. See `docs/SUBTITLE_DISCREPANCY_REPORT.md`.

## Production state
Scene 1 has two silent picture exports, neither of which meets both the frozen 24 FPS spec and the measured 9.952653-second narration duration. Scenes 2–5 have not started. No final assembly has been made.
