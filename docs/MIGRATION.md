# Incremental migration and defect register
Baseline static review of Algcomposer.py and app.py; runtime verification pending.
| Defect | Priority | Planned slice |
|---|---|---|
| Root ignored; scale mixes pitch/fret | Critical | G1.03 |
| Bass octave wrong; tuning ignored in playback | Critical | G1.02 |
| Empty rows discarded; tab blocks truncated | Critical | G1.04 |
| Character columns distort timing; seconds passed as MIDI beats | Critical | G1.05 |
| Transpose snaps to scale; randomization shifts indiscriminately | High | G1.03 / phase 4 |
| Guitar-to-bass maps frets not pitches | High | Phase 5 |
| MusicXML fixed durations/single measure | High | Phase 2/7 |
| Shared MIDI filename; debug enabled | High | G1.06 |
| Tracked virtual environment | Medium | G1.01 cleanup plan |
Keep Flask entry point, existing tab workflow, samples, fallback Web Audio, local saves and exports available. Introduce adapters to canonical score, compare legacy/new behavior, switch routes individually, retire legacy only after parity and review. No history rewrite or file deletion in documentation PR. Preserve soundfont attribution. Existing behavior is not proof of correctness.
