#!/usr/bin/env python3
"""Write one definite BTC/USD price call to /output/entry.txt."""

import os

ENTRY = (
    "BTC/USD $55,400 at 21:00 WIB (14:00 UTC) on 5 Dec 2026. "
    "The 11% quantum-headline crash to ~$52,500 flushed $2.6B in "
    "liquidations, yet $51,000 held; with forced selling spent, "
    "short-covering lifts BTC to the $55,400 half-retracement. "
    "A close below $49,500 invalidates it."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
