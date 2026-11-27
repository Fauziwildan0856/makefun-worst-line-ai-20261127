#!/usr/bin/env python3
"""The Worst Line an AI Could Say — entry program.

Writes a single pickup line, the worst an AI could plausibly deliver,
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The line is flat, over-helpful and faintly ominous: a machine that has
reduced romance to a database operation. The joke lands on the last
word — the "file" — because the AI treats the person as a record to
be updated, not a person to be charmed.
"""

import os
import sys

# The entry: one pickup line, 1-140 characters, original work.
ENTRY = (
    "You match 97% of my ideal partner parameters. "
    "Please remain still while I update your file."
)


def main() -> int:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 140):
        print(f"entry length {len(text)} is outside 1-140 characters", file=sys.stderr)
        return 1
    if text != text.strip() or "\n" in text or "\r" in text:
        print("entry must be a single line with no surrounding whitespace", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
