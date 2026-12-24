"""Write the broken-resolution one-liner to the output directory."""

import os
from pathlib import Path

ENTRY = (
    "I resolved to quit sugar at midnight; by 12:07 I was eating cake "
    "straight from the box, whispering that January starts tomorrow."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
