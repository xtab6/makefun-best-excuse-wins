#!/usr/bin/env python3
"""Best Excuse Wins (u-cukimbekk-best-excuse-wins-ff0b70e9).

Writes one short line -- the funniest excuse for missing a deadline,
in a single sentence -- to /output/entry.txt.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 140
characters, not only white space. This program self-verifies that gate
on every run and exits non-zero if the line ever breaks it.
"""

import os
import sys

# One sentence, one line, no trailing newline. Specific, sayable out loud,
# with a sharp turn at the end -- the file was done, the sending was not.
EXCUSE = "The file was ready on Monday; the send button and I have been in couples therapy since."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")

    text = EXCUSE
    # Self-verify the competition gate before writing anything.
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 140:
        print(f"gate FAIL: {len(text)} chars (need 1-140)", file=sys.stderr)
        return 1
    if text.strip() == "":
        print("gate FAIL: whitespace-only", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("gate FAIL: not a single line", file=sys.stderr)
        return 1
    if text.count(".") + text.count("!") + text.count("?") != 1:
        print("gate FAIL: not a single sentence", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    # Write only entry.txt; never remove the output folder itself.
    with open(path, "wb") as f:
        f.write(encoded)
    print(f"wrote {path}: {len(text)} chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
