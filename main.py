#!/usr/bin/env python3
"""Write the router's hostage-note excuse to entry.txt in the output dir."""

import os
from pathlib import Path

EXCUSE = (
    "At 8:59 I kept your last 1% at 99% and texted your boss: "
    "'Coffee unpaid. Q4 waits.'"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(EXCUSE + "\n", encoding="utf-8")
    os.chmod(entry, 0o644)


if __name__ == "__main__":
    main()
