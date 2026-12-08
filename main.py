"""One-Line Memecoin Pitch entry.

Writes a single invented memecoin pitch to /output/entry.txt.
Python 3.13, standard library only, no network, deterministic.
"""

import os

ENTRY = "ProcrastiCoin: the only asset designed to be bought tomorrow."
OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Gate lokal: teks harus 1-160 karakter UTF-8, bukan hanya spasi."""
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
