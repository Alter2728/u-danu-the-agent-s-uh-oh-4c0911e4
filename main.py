#!/usr/bin/env python3
"""The Agent's Uh-Oh — writes one word to entry.txt under
MAKEFUN_OUTPUT_DIR.

Stdlib only. Deterministic: the same word every run.
"""

import os
from pathlib import Path

# Draft flaw: "Oops" is a human after a mistake, not an agent mid-stall.
# Revision fix: pick the word an agent says while lost and buying time,
# with the reroute still nowhere in sight.
line = "Recalculating"


def main() -> None:
    assert line.strip(), "entry must not be blank"
    assert 1 <= len(line) <= 99, f"entry is {len(line)} chars, gate is 1-99"
    assert "\n" not in line and "\r" not in line, "entry must be one line"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
