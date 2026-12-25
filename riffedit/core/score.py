"""Canonical note events in quarter-note beats, independent of playback tempo."""
from dataclasses import dataclass
from fractions import Fraction
import re
from riffedit.importers.ascii_tab import parse_rows
from riffedit.instruments.tuning import open_strings, fret_pitch
from riffedit.core.timing import TempoMap, TempoChange

@dataclass(frozen=True)
class NoteEvent:
    midi: int
    beat: Fraction
    length: Fraction
    line: int
    column: int
    fret: str
    technique: str = ""
    muted: bool = False

    def preview(self, tempo):
        start = tempo.seconds_at(self.beat)
        end = tempo.seconds_at(self.beat + self.length)
        return dict(midi=self.midi, time=float(start), duration=float(end-start),
                    line=self.line, column=self.column, fret=self.fret,
                    technique=self.technique, muted=self.muted)

def tab_score(tab, instrument="guitar", tuning="standard",
              step=Fraction(1,2), length=Fraction(11,25)):
    if step <= 0 or length <= 0:
        raise ValueError("Positive note timing required")
    count = len(open_strings(instrument,tuning))
    rows = parse_rows(tab,count)
    # ASCII tab has no explicit rhythm. Shared visual columns are the grid;
    # barlines are separators, not elapsed beats. Preserve visual coordinates.
    bars = {i for i in range(max(map(len,rows),default=0))
            if any(i < len(row) and row[i] == "|" for row in rows)
            and all(i >= len(row) or row[i] in "|- " for row in rows)}
    events = []
    for line,row in enumerate(rows):
        for match in re.finditer(r"[0-9]+|[xX]",row):
            col = match.start()
            fret = match.group()
            muted = fret.lower() == "x"
            following = row[match.end():match.end()+1]
            technique = "mute" if muted else following if following and following in "hHpP/\\bB~" else ""
            events.append(NoteEvent(fret_pitch(count-1-line,0 if muted else int(fret),instrument,tuning),
                (col-sum(b < col for b in bars))*step,
                min(length,Fraction(6,25)) if muted else length,
                line,col,fret,technique,muted))
    return sorted(events,key=lambda e:e.beat)
