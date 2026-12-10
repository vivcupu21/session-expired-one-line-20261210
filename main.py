# SPDX-License-Identifier: MIT
"""Session-expired one-liner.

Reads the stored line from entry.txt next to this file, validates it
against the bounty gate (exactly one line, 1-199 characters, not only
whitespace), and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib only. No network, no fonts, no Pillow.
"""

import os
import sys

LINE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         "entry.txt")
MAX_CHARS = 199


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(LINE_FILE, encoding="utf-8") as f:
        line = f.read().strip("\n")
    if not line.strip() or len(line) > MAX_CHARS or "\n" in line:
        print("entry.txt failed the gate: must be 1 line, 1-199 chars",
              file=sys.stderr)
        return 1
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)
    # Self-check: what we wrote must be byte-identical to the stored line.
    with open(out_path, encoding="utf-8") as f:
        if f.read() != line:
            print("output verification failed", file=sys.stderr)
            return 1
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
