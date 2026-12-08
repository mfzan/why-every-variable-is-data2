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


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
