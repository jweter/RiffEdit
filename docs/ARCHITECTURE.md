# Architecture
Retain Python/Flask and existing templates/static assets initially. Incremental strangler migration; no big-bang rewrite.
## Target layout (planned, not existing)
```
riffedit/
  core/          pitch.py intervals.py rhythm.py tempo.py score.py
  theory/        scales.py modes.py chords.py harmony.py analysis.py
  instruments/   guitar.py bass.py drums.py fretboard.py
  composition/   motifs.py transforms.py variations.py arranger.py
  education/
  playback/
  persistence/
  importers/
  exporters/
  api/
frontend/
tests/
docs/
examples/
pyproject.toml
```
## Boundaries
Core is pure Python without Flask, browser, filesystem or MIDI dependencies. Theory and instruments depend on core; composition and education consume these APIs. Importers validate external data into score; exporters and playback derive from score. Persistence owns schema versions and migrations. API adapts validated requests; UI never independently computes authoritative pitches/timing.
## Canonical score contract
Versioned score contains metadata, tempo/meter/key maps, tracks, instrument/tuning, measures, voices and events. Events have stable IDs, rational quarter-note onset/duration, pitch or explicit rest, optional string/fret, velocity and technique metadata. Simultaneous events represent chords; ties and technique relationships reference IDs. Pitch and spelling are separate; string/fret must agree with tuning except explicitly modeled bends. Convert beats to seconds by integrating tempo segments; quantize only at export boundaries with warnings. Preserve unsupported import metadata where feasible.
## Evolution
Introduce pure modules and adapters one tested slice at a time. Legacy endpoints remain until parity. Candidate libraries: music21, Mido, pretty_midi, PyGuitarPro, AlphaTab, Tone.js, librosa, aubio, pytest. Evaluate maintenance, licensing, portability, fidelity and dependency cost before adoption.
