# Subtitle Timing Discrepancy Report

Source inspected: `subtitles/YCA_Christmas_2026_draft.srt` (14 sentence-level cues). The file is preserved unchanged. Its cue times are estimates based on the superseded 76.536-second timing package; they are not word-level speech measurements.

The measured narration is 68.728164s. The existing SRT ends at 75.596s, 6.868s beyond the measured combined audio. Scene boundary drift grows across the old global timeline:

| Scene | Old interval (s) | Measured interval (s) | Old end offset (s) |
|---:|---:|---:|---:|
| 1 | 0.000–11.544 | 0.000000–9.952653 | +1.591347 |
| 2 | 11.544–26.280 | 9.952653–23.510204 | +2.769796 |
| 3 | 26.280–45.840 | 23.510204–40.672653 | +5.167347 |
| 4 | 45.840–59.232 | 40.672653–52.871837 | +6.360163 |
| 5 | 59.232–76.536 | 52.871837–68.728164 | +7.807836 |

## Existing cue positions against measured scene intervals

Offsets below are computed mechanically from the unchanged SRT and measured boundaries. They identify cues that cross a scene boundary; they are not proposed replacement timings.

| Cue | Scene | Existing SRT in–out (s) | Relative to measured scene start (s) | Boundary finding |
|---:|---:|---:|---:|---|
| 1 | 1 | 0.120–3.867 | +0.120–+3.867 | within interval; speech alignment still unverified |
| 2 | 1 | 4.047–10.604 | +4.047–+10.604 | ends 0.651s after scene interval |
| 3 | 2 | 11.684–19.486 | +1.731–+9.533 | within interval; speech alignment still unverified |
| 4 | 2 | 19.666–25.340 | +9.713–+15.387 | ends 1.830s after scene interval |
| 5 | 3 | 26.440–31.397 | +2.930–+7.887 | within interval; speech alignment still unverified |
| 6 | 3 | 31.577–34.246 | +8.067–+10.736 | within interval; speech alignment still unverified |
| 7 | 3 | 34.426–39.763 | +10.916–+16.253 | within interval; speech alignment still unverified |
| 8 | 3 | 39.943–44.900 | +16.433–+21.390 | ends 4.227s after scene interval |
| 9 | 4 | 46.000–51.652 | +5.327–+10.979 | within interval; speech alignment still unverified |
| 10 | 4 | 51.832–58.292 | +11.159–+17.619 | ends 5.420s after scene interval |
| 11 | 5 | 59.472–67.834 | +6.600–+14.962 | within interval; speech alignment still unverified |
| 12 | 5 | 68.014–70.295 | +15.142–+17.423 | ends 1.567s after scene interval |
| 13 | 5 | 70.475–71.615 | +17.603–+18.743 | ends 2.887s after scene interval |
| 14 | 5 | 71.795–75.596 | +18.923–+22.724 | ends 6.868s after scene interval |

## Required review

- Do not use the current SRT as synchronized subtitles for the corrected audio timeline.
- Review every cue against playback of the unchanged MP3s before publishing.
- The available evidence provides file durations and narration text, but not precise word or sentence speech onset/offsets. No such timings are fabricated in this report.
- Once reviewed, keep subtitle cue boundaries within their intended scene/audio intervals and verify the final cue ends no later than the measured total duration.
