#!/usr/bin/env python3
"""Write one polite rule for the shared office microwave to entry.txt."""
import os
from pathlib import Path

# One polite rule covering: cover food, clean up, collect at the beep, no fish.
LINE = (
    "Dearest colleague, please cover your food, wipe up any explosions, "
    "collect it at the beep, and never microwave fish. We are all begging you."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
