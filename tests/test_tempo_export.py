from fractions import Fraction
import pytest
from app import app
from Algcomposer import tab_to_midi
from riffedit.core.timing import TempoMap, TempoChange

def test_tempo_map():
    m = TempoMap([TempoChange(Fraction(0),120),TempoChange(Fraction(2),60)])
    assert m.seconds_at(3) == 2
    assert m.seconds_at(Fraction(1,3)) == Fraction(1,6)
    with pytest.raises(ValueError):
        TempoMap([TempoChange(Fraction(1),120)])

def test_export_tempo():
    midi = tab_to_midi("e|0---2|",bpm=90)
    tempos = [e.tempo for t in midi.tracks for e in t.eventList if type(e).__name__ == "Tempo"]
    assert tempos == [666666]

def test_isolated_downloads(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    with app.test_client() as client:
        data = {"guitar_tab":"e|0---2|","instrument":"guitar","bpm":"90","tuning":"half_step_down"}
        first = client.post("/download_midi",data=data)
        second = client.post("/download_midi",data={**data,"tuning":"standard"})
        assert first.status_code == second.status_code == 200
        assert first.data.startswith(b"MThd") and first.data != second.data
        assert not list(tmp_path.iterdir())
        assert client.post("/download_midi",data={**data,"bpm":"0"}).status_code == 400
        assert client.post("/download_midi",data={**data,"step_duration":"nan"}).status_code == 400
