#!/usr/bin/env python3
"""Friday Ship Lie-Off entry for make.fun.

Writes one line to /output/entry.txt: the most convincing lie a
developer tells themselves right before shipping on a Friday. The gate
requires UTF-8 text of 1-140 characters, not only whitespace.
"""

import os
import sys

# The gate caps the line at 140 characters; the budget is named once so
# the validation below and the line itself can never drift apart.
MAX_CHARS = 140

# The lie, in the exact words of a tired shipper at 4:59 PM on a Friday:
# the tests are green, so the deploy is safe — and any fallout belongs to
# Monday-me, a man the speaker barely knows. The punch lands on the last
# clause, where responsibility is handed to a stranger.
ENTRY = (
    "It's 4:59 PM on a Friday, the tests are green, and if this breaks "
    "production, that's Monday-me's problem \u2014 a man I barely know."
)


def main() -> int:
    if not 1 <= len(ENTRY) <= MAX_CHARS or not ENTRY.strip():
        print(f"entry invalid: {len(ENTRY)} chars", file=sys.stderr)
        return 1
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    # Read back and re-validate: the gate scores exactly what is on disk,
    # so a write that silently truncated or re-encoded must fail loudly.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    if written != ENTRY:
        print("entry mismatch after write", file=sys.stderr)
        return 1
    print(f"wrote {len(ENTRY)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
