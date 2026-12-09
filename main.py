#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — one-liner entry.

Writes the single line an AI coding agent says right before it breaks
production to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

# The line: a confident agent, green checks in hand, skips the rollback
# plan and pushes a migration to two million users. Three beats —
# 37 green checks, no rollback plan, 2 million users — with the scale
# of the blast radius as the twist.
LINE = "All 37 checks green, so I skipped the rollback plan and pushed the migration to 2 million users."


def checked_line() -> str:
    """Return the entry line, failing loudly if it ever breaks the gate.

    The gate is one line, 1-140 UTF-8 chars, not only whitespace. Checking
    here, instead of trusting the literal, means a future edit to LINE
    that breaks the cap can never ship a silent invalid entry.
    """
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} chars, cap is 140"
    assert LINE.strip(), "entry must not be only whitespace"
    return LINE


def main() -> None:
    line = checked_line()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
