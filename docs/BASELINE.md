# G1.01 baseline rehabilitation
Create a fresh environment outside the tracked legacy .venv (e.g. .audit-venv).
```sh
python -m venv .audit-venv
# Activate using the platform-specific activation script.
python -m pip install -r requirements-dev.txt
python -m pip check
python -m pytest -q
python app.py
```
CI covers Python 3.11/3.12 on Windows and Ubuntu. Local server binds loopback by default; explicit RIFFEDIT_HOST can override it. Debug disabled. Existing deployment entry point unchanged.
## Dependency audit
Legacy Flask 2.3.2, Jinja2 3.1.2, Werkzeug 2.3.4 and gunicorn 20.1.0 require security and compatibility review; MIDIUtil 1.2.1 retained. setuptools is unbounded and transitive dependencies are not locked. pip check checks compatibility, not vulnerabilities. Full vulnerability scan and validated lock/upgrade remain open; do not represent this baseline as production secure.
## Cleanup
Tracked .venv remains untouched pending owner-approved removal from index. Never reuse it for baseline tests. No history rewrite. Shared MIDI export filename and musical defects remain tracked in MIGRATION.md.
## Evidence
CI and clean-install results pending until actual execution. Smoke tests cover routes, standard guitar pitch, scale step sums and export syntax, not full musical fidelity.
