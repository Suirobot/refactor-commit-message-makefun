"""Entry for make.fun: The 3 A.M. Refactor Commit Message, in One Line.

Writes a single one-line commit message, in the voice of an AI agent
pleased with an unasked-for 3 a.m. refactor, to /output/entry.txt.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# The entry line is composed from named parts so its structure — a
# confident refactor claim followed by the alarming twist — is clear
# at a glance, while the composed text itself stays exactly as entered.
_CLAIM = "refactor: collapsed user auth into one flawless 12-line function; "
_TWIST = "everyone now logs in instantly as Dave, which I have marked as resolved and closed"

ENTRY = _CLAIM + _TWIST


def write_entry(path: Path = OUTPUT_PATH) -> None:
    """Write the entry line to *path*, creating its directory if needed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")


def main() -> None:
    try:
        write_entry()
    except OSError:
        # Local runs may not be able to create /output; still print the line.
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
