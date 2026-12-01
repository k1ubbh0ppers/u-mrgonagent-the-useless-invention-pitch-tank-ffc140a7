"""The Useless Invention Pitch Tank — entry program.

Writes a single one-line pitch for a completely useless everyday invention
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The pitch: a made-up alarm clock that snoozes itself, so its owner wakes up
rested, refreshed, and three hours late for work. Named object, plain
everyday job it does worse than nothing, straight face throughout, spoken
to the panel ("Sharks, meet the ..."), closing on its strongest beat.
"""

import os

MAX_CHARS = 200

ENTRY = (
    "Sharks, meet the SnoozeButton 3000: an alarm clock that snoozes itself "
    "before you can, so every morning you wake up rested, refreshed, and "
    "three hours late for work."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(
            f"pitch is {len(ENTRY)} characters, outside the 1-{MAX_CHARS} gate"
        )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
