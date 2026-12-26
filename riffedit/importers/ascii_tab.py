"""Parse complete high-to-low ASCII tab blocks without dropping silent strings."""
import re

ROW = re.compile(r"^(?:[A-Ga-g][#b]?\s*)?\|([0-9xXhHpPbBrR/\\~|.()\-\s]*)$")
UNLABELLED = re.compile(r"^[0-9xXhHpPbBrR/\\~|.()\-\s]+$")

def parse_rows(tab, string_count):
    blocks = []
    pending = []
    for raw in tab.splitlines():
        line = raw.strip()
        match = ROW.fullmatch(line)
        if match:
            row = match.group(1)
        elif line and UNLABELLED.fullmatch(line) and ("-" in line or set(line.lower()) == {"x"} or any(c.isdigit() for c in line)):
            row = line
        else:
            if pending:
                blocks.append(pending)
                pending = []
            continue
        pending.append(row)
        if len(pending) == string_count:
            blocks.append(pending)
            pending = []
    if pending:
        blocks.append(pending)
    if not blocks:
        return []
    # Preserve the legacy high-string assumption for incomplete input.
    # Pad every block to equal width so subsequent blocks remain aligned.
    merged = [""] * string_count
    for block in blocks:
        # Separate adjacent fret tokens across systems without shifting chords.
        if any(merged[i][-1:].isdigit() and row[:1].isdigit()
               for i, row in enumerate(block)):
            merged = [row + "-" for row in merged]
        width = max(map(len, block))
        for i in range(string_count):
            merged[i] += (block[i] if i < len(block) else "").ljust(width, "-")
    return merged
