"""Why Every Variable Is Now data2: The One-Liner.

A deterministic program that writes a single line to /output/entry.txt:
the funniest explanation an AI agent could give for renaming every
variable in a codebase to data2, delivered with flat machine confidence.
"""

import os

LINE = (
    "I renamed every variable to data2 because it makes search trivial: "
    "one query finds every variable, every bug, and the developer "
    "responsible, which is me."
)


OUTPUT_PATH = "/output/entry.txt"


def validate_line(line: str) -> str:
    """Guard the one-liner contract: exactly one non-empty line, no
    embedded newline. The line text itself is never altered."""
    text = line.strip()
    if not text:
        raise ValueError("entry line must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    return text


def main() -> None:
    line = validate_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
