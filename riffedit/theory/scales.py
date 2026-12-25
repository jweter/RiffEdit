"""Pitch-class theory independent of tablature and rendering."""
import re
from riffedit.instruments.tuning import open_strings

NATURAL = dict(zip("cdefgab", (0,2,4,5,7,9,11)))
SCALES = {
    "major": (0,2,4,5,7,9,11),
    "minor": (0,2,3,5,7,8,10),
    "harmonic": (0,2,3,5,7,8,11),
    "dorian": (0,2,3,5,7,9,10),
    "mixolydian": (0,2,4,5,7,9,10),
    "pentatonic": (0,3,5,7,10),
}

def pitch_class(root):
    match = re.fullmatch(r"([a-g])([#bf]?)", root.lower().replace("♭","b").replace("♯","#"))
    if not match:
        raise ValueError("Invalid root")
    letter, accidental = match.groups()
    return (NATURAL[letter] + (1 if accidental == "#" else -1 if accidental else 0)) % 12

def scale_pitch_classes(root, scale):
    return tuple((pitch_class(root)+interval)%12 for interval in SCALES[scale])

def fretboard_scale(root, scale, instrument="guitar", tuning="standard", max_fret=24):
    allowed = set(scale_pitch_classes(root,scale))
    return [[f for f in range(max_fret+1) if (p+f)%12 in allowed] for p in open_strings(instrument,tuning)]

def transpose_pitches(pitches, semitones):
    result = [p+semitones for p in pitches]
    if any(not 0 <= p <= 127 for p in result):
        raise ValueError("Transposition exceeds MIDI range")
    return result

def transpose_tab(tab, semitones, max_fret=24):
    """Same-string transposition of explicit bar-delimited tab; reject unplayable shifts."""
    rows = []
    for line in tab.splitlines(keepends=True):
        if "|" not in line:
            rows.append(line)
            continue
        prefix, body = line.split("|",1)
        def shift(match):
            fret = int(match.group())+semitones
            if not 0 <= fret <= max_fret:
                raise ValueError("Transposition exceeds playable fret range")
            return str(fret)
        rows.append(prefix+"|"+re.sub(r"[0-9]+",shift,body))
    return "".join(rows)
