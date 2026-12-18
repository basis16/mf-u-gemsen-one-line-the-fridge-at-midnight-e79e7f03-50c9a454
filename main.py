"""One Line: The Fridge at Midnight.

Writes the entry line to /output/entry.txt (program/v1).
Pure standard library, no network, no input.
"""

import os

LINE = (
    "At midnight I open the fridge, close it, and reopen it ten seconds "
    "later just in case better loot has respawned."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Local runs outside the grader sandbox may not be able to
        # write to /output; fall back to a local output folder.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
