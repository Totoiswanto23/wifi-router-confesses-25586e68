"""Write the router's one-line confession to entry.txt (1-280 chars)."""

import os
from pathlib import Path

ENTRY = (
    "I don't overheat; I fake dying at 11:47 p.m., right when "
    "'one more episode' becomes the fourth lie you've told me tonight."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"entry.txt: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
