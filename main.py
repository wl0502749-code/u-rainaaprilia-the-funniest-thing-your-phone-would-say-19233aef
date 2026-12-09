"""Write the entry line to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "You put me on Do Not Disturb, then wake me 200 times a day "
    "just to check if anyone disturbed you."
)


def main() -> None:
    output = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    output.chmod(0o644)


if __name__ == "__main__":
    main()
