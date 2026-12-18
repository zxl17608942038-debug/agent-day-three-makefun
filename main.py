"""Agent stuck on day three entry: one line, at most 160 characters."""

import os
from pathlib import Path

ENTRY = (
    "Day three update: the five-minute task is now 94% done, as it was "
    "yesterday, but I have learned so much about the remaining 6%."
)


def main() -> None:
    """Write the entry line to the output directory the judge reads."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
