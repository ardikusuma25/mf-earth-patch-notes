#!/usr/bin/env python3
"""make.fun entry: Planet Earth v2.0 Patch Notes.

Writes the single patch-note line to entry.txt in the output folder.
The line was written after reading real patch notes (PC Gamer's
collections of the funniest ones, and changelog-writing guides): the
form that works is a deadpan engineer's voice, a Fixed line with a
before-and-after number, and a Known issue that stays in character.
"""
import os
from pathlib import Path

NOTE = (
    "v2.0 - Fixed: socks no longer lose their pair in the wash "
    "(pairing success 50% -> 100%). Known issue: 14 single socks "
    "remain unaccounted for."
)


LIMIT = 180  # the contest's character cap for the patch-note line


def main() -> None:
    if len(NOTE) > LIMIT:
        raise SystemExit(f"note is {len(NOTE)} chars, limit is {LIMIT}")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(NOTE + "\n", encoding="utf-8")
    print(NOTE)


if __name__ == "__main__":
    main()
