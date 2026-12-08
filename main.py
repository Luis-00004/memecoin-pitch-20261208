"""$SNOOZE — the sleep-in economy.

Writes the one-line memecoin pitch to /output/entry.txt.
Stdlib only. Deterministic: no network, no time, no randomness.
"""

import os

LINE = (
    "$SNOOZE turns every snooze into yield \u2014 your alarm clock is now "
    "your financial advisor, and oversleeping is the strategy."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 160, "line must be 1-160 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
