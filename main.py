"""Write one funny late-to-work excuse to /output/entry.txt.

The joke: a one-tap excuse app upgrades a plain oversleep into a
goose in the parking garage holding a work badge hostage, so the
lateness arrives with production values.

Deterministic, no network, no trailing newline.
"""

import os

LINE = (
    "Alibi turns 'I overslept' into 'a goose in the parking garage is "
    "holding my badge hostage' in one tap\u2014download it and be late "
    "with production values."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
