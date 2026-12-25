from fractions import Fraction as F
from riffedit.core.score import tab_score
from riffedit.core.timing import TempoMap, TempoChange
from Algcomposer import tab_to_midi

def test_barline_not_time():
    notes = tab_score("e|0-|2-|")
    assert [n.beat for n in notes] == [F(0),F(1)]
    assert [n.column for n in notes] == [0,3]

def test_exact_triplet():
    notes = tab_score("e|0-2-4|",step=F(1,3))
    assert notes[-1].beat == F(4,3)

def test_note_crosses_tempo_change():
    note = tab_score("e|-0|",step=F(1),length=F(2))[0]
    tempo = TempoMap([TempoChange(0,120),TempoChange(2,60)])
    assert note.preview(tempo)["duration"] == 1.5

def test_midi_tempo_changes():
    tempo = TempoMap([TempoChange(0,120),TempoChange(2,90)])
    midi = tab_to_midi("e|0---2|",tempo_map=tempo)
    changes = [e for t in midi.tracks for e in t.eventList if type(e).__name__ == "Tempo"]
    assert [(e.tick,e.tempo) for e in changes] == [(0,500000),(1920,666666)]
