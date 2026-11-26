"""Funniest Forecast for a City That Isn't — make.fun bounty entry.

Writes a single line (at most 120 characters): a funny weather forecast
for a fictional city, to /output/entry.txt.

Pure Python standard library. Deterministic: the line is a constant, so
every run writes exactly the same bytes.
"""

import os

ENTRY = (
    "Cloudhaven: sunny, 24\u00b0C, gentle breeze. "
    "The town drifts 3 km north by noon; follow your house, it knows the way."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars, must be 1-120"
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
