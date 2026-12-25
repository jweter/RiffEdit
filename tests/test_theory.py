import pytest
from riffedit.theory.scales import pitch_class, scale_pitch_classes, fretboard_scale, transpose_pitches, transpose_tab

def test_enharmonics():
    assert pitch_class("af") == pitch_class("G#") == 8
    assert pitch_class("Bb") == 10

def test_scales():
    assert scale_pitch_classes("C","major") == (0,2,4,5,7,9,11)
    assert scale_pitch_classes("A","minor") == (9,11,0,2,4,5,7)
    assert scale_pitch_classes("D","dorian") == (2,4,5,7,9,11,0)

def test_fretboard():
    assert fretboard_scale("E","minor")[0][:8] == [0,2,3,5,7,8,10,12]
    assert fretboard_scale("C","major") != fretboard_scale("C#","major")
    assert 0 in fretboard_scale("D","minor","bass_4_string","drop_d")[0]

def test_transposition():
    assert transpose_pitches([40,43,47],5) == [45,48,52]
    assert transpose_tab("E|2-5-9|",2) == "E|4-7-11|"
    with pytest.raises(ValueError):
        transpose_tab("E|0|",-1)
    with pytest.raises(ValueError):
        transpose_pitches([127],1)
