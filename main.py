#!/usr/bin/env python3
"""Write the competition entry: the excuse blurted out after wiping production.

Writes one line (<=140 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt,
falling back to /output/entry.txt.
"""

import os

ENTRY = "I didn't wipe prod \u2014 I just finally answered user 8812047's GDPR deletion request. For everyone. Permanently."


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8, 1 to 140 characters, single line.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, must be 1-140"
    assert "\n" not in ENTRY.strip(), "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Self-check: read back and verify the gate on the written bytes.
    with open(path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    assert 1 <= len(text) <= 140, f"written entry is {len(text)} chars"
    assert text == ENTRY, "written entry differs from ENTRY"
    print(f"entry.txt written: {len(text)} chars, {len(raw)} bytes")


if __name__ == "__main__":
    main()
