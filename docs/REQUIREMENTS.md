# Requirements
Status: planned unless explicitly identified as legacy capability.
| ID | Requirement |
|---|---|
| F01 | Import/paste multi-block guitar and bass tab, preserve string identity, rests, chords and techniques; report ambiguity |
| F02 | Correct pitch, intervals, scales, modes, chords, harmony, rhythm, meter, tempo and modulation |
| F03 | Standard, drop, half-step and custom tuning; six-string guitar, four/five-string bass; playable fret positions |
| F04 | Visual editing, selection, undo/redo, looping, tempo adjustment and synchronized highlighted playback |
| F05 | Theory inspector and interactive fretboard/scale explorer with interval, function and alternate positions |
| F06 | Reversible transformations and seeded controlled variations; original retained |
| F07 | Independent lead/rhythm/bass/drum tracks and editable arrangement strategies |
| F08 | Genre-aware characteristics without rigid templates or artist imitation |
| F09 | Local composition library, versioned saves and recovery |
| F10 | Text, MIDI, MusicXML export; evaluate Guitar Pro and Rocksmith interoperability |
| F11 | Ten practice modes, explanations, backing tracks and progress |
| F12 | Future recording, pitch/onset detection and timing feedback |
## Quality
Correctness before breadth; deterministic tests; accessible keyboard controls, visible focus, readable labels and errors; no silent destructive changes; offline/local-first core where feasible; no required paid service; validate uploads, bound resource use, isolate exports, production debug disabled; preserve attribution and user data. Measure latency and scalability before setting numeric release targets. Unsupported formats/features must produce actionable warnings.
