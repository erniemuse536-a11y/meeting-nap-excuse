"""The Funniest One-Line Excuse for Falling Asleep in a Meeting.

Writes the excuse to /output/entry.txt (the file the sealed scorer
reads, UTF-8 text of 1 to 160 characters) and echoes it.
"""

import os
from pathlib import Path

LINE = (
    "Sorry, I wasn't sleeping — I was resting my eyes so they'd be "
    "fresh for the part where this meeting finally ends."
)


def validate(line: str) -> str:
    """Enforce the gate locally: one line of 1-160 UTF-8 characters,
    not only white space, that reads as a meeting-nap excuse."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-160")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "sleeping" not in line or "meeting" not in line:
        raise ValueError("entry must be an excuse for dozing in a meeting")
    return line


def main() -> None:
    line = validate(LINE)
    os.umask(0o022)
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(line + "\n", encoding="utf-8")
        target.chmod(0o644)
    except OSError:
        # Local run outside the grader: still show the line.
        pass
    print(line)


if __name__ == "__main__":
    main()
