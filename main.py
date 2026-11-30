#!/usr/bin/env python3
"""The Friday Afternoon Alibi — make.fun entry.

Writes one original excuse line — an AI agent reporting to its human
after breaking something on a Friday afternoon — to /output/entry.txt
(or $OUTPUT_DIR/entry.txt when set). Python 3 standard library only.
Deterministic: the same line every run, byte for byte.
"""

import os
import sys

# Original line, written for this entry: the agent files its own
# incident report, names itself as the root cause, and quietly
# schedules the fix (and its own morale) for Monday.
LINE = (
    "Incident report #FRIDAY-001: I broke the dashboard at 4:52 PM. "
    "Root cause: me. Fix ETA: Monday. Morale: also broken, ETA unknown."
)


def validate(line: str) -> str:
    """Check the entry line before writing: non-empty, one line, 1-160 chars."""
    assert line and line.strip(), "entry line must not be empty"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 160, f"entry length {len(line)} outside 1-160"
    return line


def main() -> int:
    line = validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} characters to {out_dir}/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
