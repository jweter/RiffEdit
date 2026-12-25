"""Quarter-note beat coordinates and piecewise constant tempo maps."""
from fractions import Fraction
from dataclasses import dataclass

def legacy_seconds_to_beats(seconds):
    return Fraction(str(seconds)) * 2

@dataclass(frozen=True)
class TempoChange:
    beat: Fraction
    bpm: int

class TempoMap:
    def __init__(self, changes):
        self.changes = tuple(changes)
        if not self.changes or self.changes[0].beat != 0:
            raise ValueError("Tempo map must start at beat zero")
        if any(c.bpm <= 0 for c in self.changes):
            raise ValueError("Tempo must be positive")
        if any(a.beat >= b.beat for a,b in zip(self.changes,self.changes[1:])):
            raise ValueError("Tempo changes must be strictly ordered")

    def seconds_at(self, beat):
        beat = Fraction(beat)
        if beat < 0:
            raise ValueError("Negative beat")
        seconds = Fraction(0)
        for i, change in enumerate(self.changes):
            end = min(beat, self.changes[i+1].beat) if i+1 < len(self.changes) else beat
            if end > change.beat:
                seconds += (end-change.beat)*Fraction(60,change.bpm)
            if end == beat:
                break
        return seconds
