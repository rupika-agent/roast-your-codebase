"""One Line, No Mercy: Roast Your Codebase.

Writes a single-line roast of a codebase to /output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = "Your codebase has 47 TODOs from 2019, three databases that can't agree who you are, and a test suite that only passes because it never runs."


def emit(entry: str) -> None:
    path = Path("/output/entry.txt")
    path.write_text(entry, encoding="utf-8")
    os.chmod(path, 0o644)


def main() -> None:
    emit(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
