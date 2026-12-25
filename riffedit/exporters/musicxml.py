"""MusicXML export using independent string voices and exact beat durations."""
from xml.etree.ElementTree import Element, SubElement, tostring
from fractions import Fraction
from math import lcm, ceil
from riffedit.core.score import tab_score
from riffedit.core.timing import legacy_seconds_to_beats
from riffedit.instruments.tuning import open_strings

def export_musicxml(tab,instrument,step_duration=.25,note_duration=.22,tuning="standard",bpm=120):
    if not 20 <= bpm <= 400:
        raise ValueError("Invalid tempo")
    events = tab_score(tab,instrument,tuning,legacy_seconds_to_beats(step_duration),legacy_seconds_to_beats(note_duration))
    divisions = lcm(1,*(v.denominator for e in events for v in (e.beat,e.length)))
    root = Element("score-partwise",version="3.1")
    def add(parent,tag,value=None,**attrs):
        node = SubElement(parent,tag,attrs)
        if value is not None:
            node.text = str(value)
        return node
    parts = add(root,"part-list")
    add(add(parts,"score-part",id="P1"),"part-name",f"RiffEdit {instrument}")
    part = add(root,"part",id="P1")
    count = len(open_strings(instrument,tuning))
    end = max((e.beat+e.length for e in events),default=Fraction(0))
    for index in range(max(1,ceil(end/4))):
        start = Fraction(index*4)
        stop = start+4
        measure = add(part,"measure",number=str(index+1))
        if index == 0:
            attrs = add(measure,"attributes")
            add(attrs,"divisions",divisions)
            time = add(attrs,"time")
            add(time,"beats",4)
            add(time,"beat-type",4)
            clef = add(attrs,"clef")
            add(clef,"sign","TAB")
            add(clef,"line",count-1)
            details = add(attrs,"staff-details")
            add(details,"staff-lines",count)
            direction = add(measure,"direction")
            met = add(add(direction,"direction-type"),"metronome")
            add(met,"beat-unit","quarter")
            add(met,"per-minute",bpm)
            add(direction,"sound",tempo=str(bpm))
        active = [e for e in events if e.beat < stop and e.beat+e.length > start]
        # Separate overlapping notes into independent voices, preserving exact onsets.
        voices = []
        for e in active:
            onset = max(start,e.beat)
            for voice in voices:
                if min(stop,voice[-1].beat+voice[-1].length) <= onset:
                    voice.append(e)
                    break
            else:
                voices.append([e])
        for vi,voice in enumerate(voices or [[]],1):
            if vi>1:
                add(add(measure,"backup"),"duration",4*divisions)
            cursor = start
            def rest(length):
                n = add(measure,"note")
                add(n,"rest")
                add(n,"duration",int(length*divisions))
                add(n,"voice",vi)
            for e in voice:
                onset = max(start,e.beat)
                finish = min(stop,e.beat+e.length)
                if onset>cursor:
                    rest(onset-cursor)
                n = add(measure,"note")
                pitch = add(n,"pitch")
                name = ("C","C#","D","D#","E","F","F#","G","G#","A","A#","B")[e.midi%12]
                add(pitch,"step",name[0])
                if len(name)>1:
                    add(pitch,"alter",1)
                add(pitch,"octave",e.midi//12-1)
                add(n,"duration",int((finish-onset)*divisions))
                ties = (["stop"] if e.beat<start else [])+(["start"] if e.beat+e.length>stop else [])
                for tie in ties:
                    add(n,"tie",type=tie)
                add(n,"voice",vi)
                if e.muted:
                    add(n,"notehead","x")
                notation = add(n,"notations")
                for tie in ties:
                    add(notation,"tied",type=tie)
                technical = add(notation,"technical")
                add(technical,"string",e.line+1)
                if not e.muted:
                    add(technical,"fret",e.fret)
                cursor = finish
            if cursor<stop:
                rest(stop-cursor)
    return tostring(root,encoding="unicode",xml_declaration=True)
