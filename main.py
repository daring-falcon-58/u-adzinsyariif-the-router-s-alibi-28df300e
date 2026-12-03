#!/usr/bin/env python3
"""The Router's Alibi — make.fun entry.

Writes one comedic line to /output/entry.txt: the WiFi router's excuse for
dropping the connection at exactly the wrong moment.

Winning line (88 chars, gate is 1-140 UTF-8 chars), chosen by scoring 36
candidates 0-5 on the judge's five criteria in order (excuse-for-the-drop,
turn, router-as-person, freshness, lands-for-a-general-reader) and a pairwise
round robin over the top 8 seeds (winner #03 went 14-0):
    I didn't drop you, I let the neighbor in — he said please, and nobody says please to me.
"""

import os
import sys

ENTRY = "I didn't drop you, I let the neighbor in — he said please, and nobody says please to me."

# The entry is written with NO trailing newline: the gate counts characters
# (1-140), and the final-heat tie-break favours the smaller text (fewer bytes),
# so the file holds exactly the 88 characters of the line and nothing else.
# An em-dash costs 3 bytes UTF-8 (90 bytes total) but buys the beat before
# the punchline; a comma would save 2 bytes and lose the pause.
assert "\n" not in ENTRY, "entry must be a single line"


def main() -> int:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Gate self-check: 1-140 chars, not only whitespace, single line.
    text = open(path, encoding="utf-8").read()
    assert 1 <= len(text) <= 140, f"entry length {len(text)} outside 1-140"
    assert text.strip(), "entry is only whitespace"
    assert "\n" not in text, "entry must be one line"
    print(f"wrote {path} ({len(text)} chars, {len(text.encode('utf-8'))} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
