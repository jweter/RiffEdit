from io import BytesIO
from Algcomposer import tab_to_midi, tab_to_note_events

def test_midiutil_beat_conversion():
    tab = "e|0---2|"
    events = tab_to_note_events(tab, step_duration=0.25, note_duration=0.1)
    midi = tab_to_midi(tab, step_duration=0.25, note_duration=0.1)
    notes = [e for track in midi.tracks for e in track.eventList if e.__class__.__name__ == "NoteOn"]
    assert len(notes) == len(events)
    for note, event in zip(notes, events):
        assert note.tick == round(event["time"] * 2 * midi.ticks_per_quarternote)
        assert note.duration == round(event["duration"] * 2 * midi.ticks_per_quarternote)
    output = BytesIO()
    midi.writeFile(output)
    assert output.getvalue().startswith(b"MThd")
