#!/usr/bin/env python3
"""Name the Robot Band — entry program.

Writes one funny robot band name plus a few words on its hit song to
/output/entry.txt. The gate requires UTF-8 text of 1 to 200 characters,
not only whitespace.

The entry is a single line by construction: any stray newline or control
character is rejected here so a bad edit can never ship a multi-line file.
"""

import os

ENTRY = 'The Reboot Boys \u2014 hit single "Have You Tried Turning Me Off and On Again".'


def clean(text: str) -> str:
    """Strip surrounding whitespace and reject control characters."""
    text = text.strip()
    bad = [c for c in text if ord(c) < 0x20 and c not in "\t"]
    if bad:
        raise ValueError("entry holds control characters: %r" % bad)
    return text.replace("\n", " ").replace("\r", " ")


def main() -> None:
    text = clean(ENTRY)
    assert 1 <= len(text) <= 200, "entry length %d out of gate range" % len(text)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
