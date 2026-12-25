import json
from io import BytesIO
from math import isfinite
from flask import abort
from riffedit.theory.scales import fretboard_scale, transpose_tab

from flask import Flask, Response, jsonify, render_template, request, redirect, send_file, url_for
from Algcomposer import *
import os

app = Flask(__name__)

# Separator used by the legacy transform flow when it appends a generated bass
# interpretation beneath the transformed guitar tab.
BASS_TAB_MARKER = "\n\nBass Tab (4-string):\n"

@app.route('/')
def main_page():
    """Render the modern single-page workbench."""
    return render_template('index.html')

def transform_riff(song, option, root, scale, instrument, tuning):
    """
    Apply the selected musical transform and choose the tab that should be
    previewed/exported.

    Returns:
        output: Full text shown to the user in the Transform tab.
        preview_tab: The specific tab used for playback/export. For generated
            4-string bass parts, this is the bass-only section.
    """
    output = ""

    # The current transform logic changes notes against a guitar scale first,
    # then optionally maps that transformed idea into bass space.
    

    guitar_scale = fretboard_scale(root, scale, "guitar", tuning if instrument == "guitar" else "standard")
    bass_scale = fretboard_scale(root, scale, instrument, tuning)

    if option == 'ck':
        output = go_through_file(song, guitar_scale, option, instrument="guitar")
    if option == 'ckr':
        output = go_through_file(song, guitar_scale, 'ck', 5, instrument="guitar")

    if instrument == "bass_4_string":
        bass_riff = translate_guitar_to_bass(song, guitar_scale, bass_scale)
        output += BASS_TAB_MARKER + bass_riff

    # Playback should focus on the instrument the user selected. When the
    # transform produces an appended bass section, use that section for preview.
    preview_tab = output
    if instrument == "bass_4_string" and BASS_TAB_MARKER in output:
        preview_tab = output.split(BASS_TAB_MARKER, 1)[1]

    # Some older transform paths can produce unplayable text for bass input.
    # Falling back to the submitted tab keeps preview/export useful instead of
    # returning a silent workbench.
    if not tab_to_note_events(preview_tab, instrument) and tab_to_note_events(song, instrument):
        preview_tab = song

    return output, preview_tab

def get_timing_values(data):
    """Normalize timing values from either JSON payloads or submitted forms."""
    try:
        step_duration = float(data.get("step_duration", 0.25))
        note_duration = float(data.get("note_duration", 0.22))
    except (TypeError, ValueError):
        abort(400, "Invalid timing values")
    if not all(isfinite(v) and 0 < v <= 10 for v in (step_duration, note_duration)):
        abort(400, "Invalid timing values")
    return step_duration, note_duration

def tab_to_musicxml(tab, instrument, step_duration=0.25, note_duration=0.22, tuning="standard", bpm=120):
    from riffedit.exporters.musicxml import export_musicxml
    return export_musicxml(tab,instrument,step_duration,note_duration,tuning,bpm)

@app.route('/api/transform', methods=['POST'])
def api_transform():
    """JSON endpoint used by the single-page workbench."""
    data = request.get_json(force=True)
    song = data.get("guitar_tab", "")
    instrument = data.get("instrument", "guitar")
    step_duration, note_duration = get_timing_values(data)
    output, preview_tab = transform_riff(
        song=song,
        option=data.get("options", "ck"),
        root=data.get("root", "a"),
        scale=data.get("scale", "minor"),
        instrument=instrument,
        tuning=data.get("tuning", "standard"),
    )
    note_events = tab_to_note_events(preview_tab, instrument, step_duration, note_duration, data.get("tuning", "standard"))
    return jsonify({
        # Full transformed text and the playback/export-ready tab are both
        # returned so the UI can show all context while playing the right part.
        "output": output,
        "preview_tab": preview_tab,
        "tab_lines": extract_tab_lines(preview_tab, instrument),
        "note_events": note_events,
        "instrument": instrument,
    })

@app.route('/submit', methods=['POST', 'GET'])
def perform_script():
    """Legacy multi-page form endpoint kept as a fallback."""
    option = request.form["options"]
    root = request.form["root"]
    scale = request.form["scale"]
    song = """%s""" % request.form["guitar_tab"]
    instrument = request.form["instrument"]
    tuning = request.form["tuning"]
    output, preview_tab = transform_riff(song, option, root, scale, instrument, tuning)

    # Render the result in submitted.html and pass the output back to the page
    return render_template('submitted.html', output=output, preview_tab=preview_tab, song=song, option=option, root=root, scale=scale, instrument=instrument, tuning=tuning)

@app.route('/play_audio', methods=['POST'])
@app.route('/play_midi', methods=['POST'])
def play_audio():
    """Legacy audio preview page kept for compatibility with older links."""
    song = request.form.get("preview_tab") or request.form["guitar_tab"]
    instrument = request.form["instrument"]
    tab_lines = extract_tab_lines(song, instrument)

    step_duration, note_duration = get_timing_values(request.form)
    note_events = tab_to_note_events(song, instrument, step_duration, note_duration, request.form.get("tuning", "standard"))
    if not note_events:
        return render_template(
            'play_midi.html',
            notes_json="[]",
            tab_lines_json=json.dumps(tab_lines),
            tab_text=song,
            tab_text_json=json.dumps(song),
            instrument=instrument,
            error_message="No playable notes were found in the submitted tab.",
        )

    return render_template(
        'play_midi.html',
        notes_json=json.dumps(note_events),
        tab_lines_json=json.dumps(tab_lines),
        tab_text=song,
        tab_text_json=json.dumps(song),
        instrument=instrument,
        error_message=None,
    )

@app.route('/download_midi', methods=['POST'])
def download_midi():
    """Create a MIDI file from the current preview tab and send it to browser."""
    song = request.form.get("preview_tab") or request.form["guitar_tab"]
    instrument = request.form["instrument"]

    # Convert the tab to MIDI
    step_duration, note_duration = get_timing_values(request.form)
    try:
        bpm = int(request.form.get("bpm", 120))
        midi = tab_to_midi(song, instrument, step_duration, note_duration, request.form.get("tuning", "standard"), bpm)
    except (ValueError, KeyError, IndexError):
        abort(400, "Invalid MIDI export settings")
    output = BytesIO()
    midi.writeFile(output)
    output.seek(0)
    return send_file(output, mimetype="audio/midi", download_name="generated_riff.mid", as_attachment=True)

@app.route('/download_musicxml', methods=['POST'])
def download_musicxml():
    """Create a simple MusicXML file from the current preview tab."""
    song = request.form.get("preview_tab") or request.form["guitar_tab"]
    instrument = request.form["instrument"]
    step_duration, note_duration = get_timing_values(request.form)
    try:
        xml = tab_to_musicxml(song, instrument, step_duration, note_duration, request.form.get("tuning", "standard"), int(request.form.get("bpm",120)))
    except (ValueError, KeyError, IndexError):
        abort(400, "Invalid MusicXML export settings")
    return Response(
        xml,
        mimetype="application/vnd.recordare.musicxml+xml",
        headers={"Content-Disposition": "attachment; filename=riffedit.musicxml"},
    )

if __name__ == '__main__':
    # Heroku-style deployments may provide PORT; local development defaults to
    # Flask's familiar 5000.
    port = int(os.environ.get("PORT", 5000))
    app.run(host=os.environ.get('RIFFEDIT_HOST', '127.0.0.1'), port=port, debug=False)
