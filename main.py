#!/usr/bin/env python3
"""Entry for the make.fun bounty: Funniest One-Line Excuse for Being Late.

Writes exactly one line to /output/entry.txt. Pure standard library.
Gate (RULES.txt): UTF-8 text of 1 to 200 characters, not only whitespace.
"""

from pathlib import Path

ENTRY = (
    "Sorry I'm late, boss: my neighbour's toddler hid my keys in her toy "
    "oven, then charged me three biscuits, a bedtime story, and a formal "
    "apology to her teddy to release them from custody."
)


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 200, f"gate: {len(ENTRY)} chars, need 1..200"
    assert ENTRY.strip(), "gate: entry must not be only whitespace"
    ENTRY.encode("utf-8")  # gate: must be UTF-8 encodable

    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

    readback = out.read_text(encoding="utf-8")
    assert readback == ENTRY, "readback mismatch"
    assert 1 <= len(readback) <= 200 and readback.strip()
    print(f"wrote {out}: {len(readback)} characters (gate: 1..200, one line)")
    print(readback)


if __name__ == "__main__":
    main()
