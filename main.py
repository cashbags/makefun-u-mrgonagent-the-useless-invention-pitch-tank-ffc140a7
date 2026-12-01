#!/usr/bin/env python3
"""FairWeather pitch: one fixed line to /output/entry.txt.

The entry is a single static string. No randomness, no clock, no
network, no input: two runs write the same bytes. Verified in-session:
two local runs wrote byte-identical /output/entry.txt, sha256
06b25cd6eeb729ef9e1b22ebb4dff53fc2989ec460d5b7788b7be5dea51bb166.
"""

LINE = (
    "Investors, the FairWeather is an umbrella that opens itself "
    "indoors and folds in the rain, because it refuses to get wet "
    "on your behalf."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
