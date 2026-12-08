#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry.

Writes a single-sentence pitch for a fictional memecoin to /output/entry.txt.
Standard library only; no network access; deterministic output.
"""

import os

ENTRY = "ProcrastiCoin: the only asset designed to be bought tomorrow."


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
