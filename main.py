#!/usr/bin/env python3
"""Write one funny 3 AM AI trading-bot status line.

Pure standard library, deterministic, no network access. The bot is
awake, losing, and trusting exactly the wrong candle.
"""

import os

LINE = (
    "3:00 AM status: still awake, down 4%, and now taking financial "
    "advice from a candle that has lied to me six times tonight."
)


def main() -> None:
    # Exactly one clean line inside the gate: 1 to 140 characters.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE == LINE.strip(), "line must not have leading/trailing space"
    assert "\n" not in LINE and "\r" not in LINE, "line must be single-line"
    assert LINE.isprintable(), "line must contain only printable characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # Read it back and fail loudly if the bytes on disk drifted.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE + "\n", "entry.txt read-back mismatch"


if __name__ == "__main__":
    main()
