"""Legacy smoke tests; deliberately do not bless known pitch/timing defects."""
from io import BytesIO
from xml.etree import ElementTree

from app import app
from Algcomposer import get_scale_steps, get_string_count, tab_to_midi, tab_to_note_events

TAB = "e|0---|\nB|1---|\nG|0---|\nD|2---|\nA|3---|\nE|0---|"


def test_home():
    with app.test_client() as client:
        assert client.get("/").status_code == 200


def test_transform_contract():
    with app.test_client() as client:
        response = client.post("/api/transform", json={"guitar_tab": TAB})
        assert response.status_code == 200
        data = response.get_json()
        assert {"output", "preview_tab", "tab_lines", "note_events", "instrument"} <= data.keys()
        assert data["note_events"]


def test_supported_instrument_counts():
    assert [get_string_count(i) for i in ("guitar", "bass_4_string", "bass_5_string")] == [6, 4, 5]


def test_scale_step_octave():
    for scale in ("major", "minor", "harmonic", "dorian", "mixolydian", "pentatonic"):
        assert sum(get_scale_steps(scale)) == 12


def test_standard_guitar_open_pitches():
    events = tab_to_note_events("e|0|\nB|0|\nG|0|\nD|0|\nA|0|\nE|0|")
    assert [event["midi"] for event in events] == [64, 59, 55, 50, 45, 40]


def test_midi_serializes():
    output = BytesIO()
    tab_to_midi(TAB).writeFile(output)
    assert output.getvalue().startswith(b"MThd")


def test_musicxml_download():
    with app.test_client() as client:
        response = client.post("/download_musicxml", data={"guitar_tab": TAB, "instrument": "guitar"})
        assert response.status_code == 200
        assert ElementTree.fromstring(response.data).tag == "score-partwise"
