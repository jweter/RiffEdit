from xml.etree import ElementTree as ET
from app import tab_to_musicxml

def test_polyphony_and_rests():
    root = ET.fromstring(tab_to_musicxml("e|--0|\nB|--1|","guitar",bpm=90))
    assert root.find(".//sound").get("tempo") == "90"
    assert root.find(".//backup") is not None
    assert len(root.findall(".//note/pitch")) == 2
    assert root.find(".//rest") is not None
    assert [n.text for n in root.findall(".//technical/string")] == ["1","2"]

def test_measure_split_and_ties():
    root = ET.fromstring(tab_to_musicxml("e|-------0|","guitar",note_duration=1))
    assert len(root.findall(".//measure")) == 2
    assert [n.get("type") for n in root.findall(".//tie")] == ["start","stop"]
