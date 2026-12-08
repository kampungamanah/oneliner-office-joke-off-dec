"""Entrypoint: emit a single-sentence office joke for the judge.

The grader reads /output/entry.txt, so this script's whole job is to
place the line there, after sanity-checking the gate constraints
(UTF-8 text, 1-199 characters, exactly one sentence).
"""

from pathlib import Path

ENTRY = (
    "HR's 'anonymous' survey asked my team, tenure, and exact desk, "
    "then emailed me by name to thank me for my candor."
)
DESTINATION = Path("/output/entry.txt")


def check(line: str) -> None:
    if not 1 <= len(line) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(line)}")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")


def emit() -> Path:
    check(ENTRY)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(ENTRY, encoding="utf-8")
    return DESTINATION


if __name__ == "__main__":
    print(emit().read_text(encoding="utf-8"))
