# Verification strategy
Use pytest candidate for pure engine tests, Flask route integration tests and browser end-to-end tests. Establish baseline before refactoring; CI must run on clean checkout. Do not mark tests passing without logs.
## Golden cases
- Guitar low E MIDI 40; bass low E 28; five-string low B 23; drop D guitar 38. Fret 12 adds 12 semitones.
- E natural minor pitch classes E F# G A B C D; E minor pentatonic E G A B D; changing tonic changes pitch classes.
- Transpose E-G-A by +2 semitones gives F#-A-B, preserving +3/+2 intervals; impossible fret mappings reported.
- Empty/mute-only rows and multi-digit frets retain string identity; multiple blocks retained.
- At 120 BPM quarter=0.5 seconds; at 60 BPM quarter=1 second. Tempo change after two quarter beats: beat 3 at 2 seconds. Triplet durations exact before export.
- Chords simultaneous, rests silent, measure/meter changes preserved; MIDI/MusicXML round-trip supported semantics.
- Seeded variations reproducible; source unchanged; generated frets valid.
- Concurrent exports isolated; malformed input rejected; production debug disabled.
## Gates
Unit, integration, regression and browser smoke evidence; dependency/license review for new libraries; documentation updated; known failures disclosed. Use original or synthetic fixtures, no unlicensed songs. Release requires clean install and user workflow verification.
