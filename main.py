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


def validate_entry(text: str) -> str:
    """Return text unchanged, failing loudly if it breaks the 1-280 rule."""
    length = len(text)
    if not 1 <= length <= 280:
        raise ValueError(
            f"forecast must be 1-280 characters, got {length}"
        )
    return text


def write_entry(text: str) -> str:
    """Write text to /output/entry.txt, falling back to ./output/.

    The fallback only triggers on OSError (e.g. /output is not
    writable in a local checkout), so the graded run still lands
    in /output exactly as the rules require.
    """
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> None:
    text = validate_entry(ENTRY)
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
