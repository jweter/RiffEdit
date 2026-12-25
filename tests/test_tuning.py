import pytest
from riffedit.instruments.tuning import open_strings, fret_pitch
from Algcomposer import tab_to_note_events

@pytest.mark.parametrize("instrument,tuning,expected", [
    ("guitar","standard",(40,45,50,55,59,64)),
    ("guitar","drop_d",(38,45,50,55,59,64)),
    ("guitar","half_step_down",(39,44,49,54,58,63)),
    ("bass_4_string","standard",(28,33,38,43)),
    ("bass_4_string","drop_d",(26,33,38,43)),
    ("bass_4_string","half_step_down",(27,32,37,42)),
    ("bass_5_string","standard",(23,28,33,38,43)),
    ("bass_5_string","drop_d",(23,26,33,38,43)),
    ("bass_5_string","half_step_down",(22,27,32,37,42)),
])
def test_tuning(instrument,tuning,expected):
    assert open_strings(instrument,tuning) == expected
    for string,pitch in enumerate(expected):
        assert fret_pitch(string,12,instrument,tuning) == pitch+12
    tab = "\n".join("|0|" for _ in expected)
    assert [e["midi"] for e in tab_to_note_events(tab,instrument,tuning=tuning)] == list(reversed(expected))

def test_invalid_fret():
    with pytest.raises(ValueError):
        fret_pitch(0,-1)
    with pytest.raises(IndexError):
        fret_pitch(-1,0)
