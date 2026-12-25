from Algcomposer import extract_tab_lines, tab_to_note_events

def test_silent_rows_preserve_low_string():
    tab = "e|----|\nB|----|\nG|----|\nD|----|\nA|----|\nE|0---|"
    assert len(extract_tab_lines(tab)) == 6
    assert [e["midi"] for e in tab_to_note_events(tab)] == [40]

def test_muted_only_row():
    tab = "G|x---|\nD|----|\nA|----|\nE|----|"
    event, = tab_to_note_events(tab,"bass_4_string")
    assert event["muted"] and event["midi"] == 43

def test_multiple_blocks():
    block = "e|12h14|\nB|-----|\nG|-----|\nD|-----|\nA|-----|\nE|0----|"
    events = tab_to_note_events(block+"\n\n"+block)
    assert len(events) == 6
    assert [e["fret"] for e in events if e["line"] == 0] == ["12","14","12","14"]
    assert events[0]["technique"] == "h"
    assert events[0]["time"] == events[1]["time"]
    assert events[3]["time"] > events[2]["time"]

def test_headers_and_padding():
    rows = extract_tab_lines("Verse 1\ne|0|\nB|---|\nG|---|\nD|---|\nA|---|\nE|---|")
    assert len(rows) == 6 and len(set(map(len,rows))) == 1
