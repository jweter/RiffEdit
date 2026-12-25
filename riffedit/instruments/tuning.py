"""Low-to-high open-string MIDI pitches; scientific pitch notation, A4=69."""
TUNINGS = {
    "guitar": {"standard": (40,45,50,55,59,64), "drop_d": (38,45,50,55,59,64), "half_step_down": (39,44,49,54,58,63)},
    "bass_4_string": {"standard": (28,33,38,43), "drop_d": (26,33,38,43), "half_step_down": (27,32,37,42)},
    "bass_5_string": {"standard": (23,28,33,38,43), "drop_d": (23,26,33,38,43), "half_step_down": (22,27,32,37,42)},
}


def open_strings(instrument="guitar", tuning="standard"):
    return TUNINGS[instrument][tuning]


def fret_pitch(string, fret, instrument="guitar", tuning="standard"):
    pitches = open_strings(instrument, tuning)
    if not 0 <= string < len(pitches):
        raise IndexError("String index out of range")
    if not isinstance(fret, int) or fret < 0 or pitches[string] + fret > 127:
        raise ValueError("Invalid MIDI fret")
    return pitches[string] + fret
