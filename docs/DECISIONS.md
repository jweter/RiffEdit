# Decision log
2026-12-25 — Owner approved overall RiffEdit 2.0 proposal.
- ADR-001: retain repository/history and Python/Flask initially; incremental migration reduces regression risk.
- ADR-002: canonical score as single musical source of truth; derive tab, MIDI, MusicXML, notation, fretboard and playback.
- ADR-003: musician controls transformations; originals preserved; theory advisory, not restrictive.
- ADR-004: separate Rocksmith application, evaluate compatible contracts before reuse.
- ADR-005: Genesis I correctness before feature expansion.
Proposed implementation details requiring validation: rational beat representation, schema versioning, exact dependency selections, UI framework, storage backend, performance thresholds, release packaging. Record alternatives, rationale, evidence and consequences for future decisions.
