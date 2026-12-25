# Development roadmap
All phases planned; no implementation completion inferred from documentation. Each slice requires reviewable PR, tests and evidence. Dependencies are sequential where musical correctness requires them; isolated work may proceed independently.
| Phase | Deliverables | Exit evidence |
|---|---|---|
| 0 Rehabilitation | Reproducible setup, dependency audit, CI, baseline tests, secure defaults, tracked environment cleanup plan | Clean checkout launches; CI runs; no debug in production |
| 1 Theory foundation | Pitch, intervals, scales, modes, chords, tuning, fretboard | Golden pitch/scale tests, interval-preserving transpose |
| 2 Canonical score | Rational beat timing, measures, voices, rests, techniques, serialization, tempo/meter maps | Round-trip and playback/export parity tests |
| 3 Tab workbench | Visual editing, undo/redo, selection, loops, synchronized playback, theory inspector, scale explorer, library | End-to-end edit/play/save/reopen |
| 4 Composition | All operators in MUSIC_ENGINE, seeded variations, constraints and explanations | Original preserved; reproducible playable variations |
| 5 Arrangement | Independent lead/rhythm/bass/drums, bass strategies, genre profiles | Multi-track editing, synchronized playback and export |
| 6 Education | All ten practice modes, backing tracks, explanations, progressive exercises | Complete practice workflow and progress persistence |
| 7 Interoperability | MIDI/MusicXML fidelity, Guitar Pro feasibility, Rocksmith contract | Fixtures and explicit unsupported-feature warnings |
| 8 Audio/performance | Instrument input, pitch/onset detection, recording, timing feedback | Calibrated latency and accuracy evaluation |
| 9 Release | Installers, documentation, examples, usability tests, stable release | Clean install, regression suite, release notes and rollback |
## Genesis I — Musical Correctness
First milestone spans phases 0–2 minimum necessary vertical slice. All unchecked.
- [ ] G1.01 Capture baseline and establish reproducible launch, dependency/security review and CI.
- [ ] G1.02 Correct MIDI pitch/tunings and bass octaves; test every supported tuning.
- [ ] G1.03 Root-aware scales and interval-preserving transposition; separate modal mapping.
- [ ] G1.04 Parse full tab blocks preserving empty/muted rows, string identity and multi-digit frets.
- [ ] G1.05 Canonical beat timing and tempo conversion; MIDI and browser parity.
- [ ] G1.06 Isolate exports, production debug off, regression tests for existing features.
- [ ] G1.07 Verify original history and legacy workflow retained; document migration and remaining limitations.
Next implementation: G1.01. Do not claim completion without evidence.
