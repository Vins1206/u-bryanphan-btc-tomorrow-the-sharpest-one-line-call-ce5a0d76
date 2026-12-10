"""BTC Tomorrow: The Sharpest One-Line Call.

Writes a single-sentence BTC/USD close call for tomorrow to
/output/entry.txt (falling back to ./output/entry.txt locally).
Pure stdlib only.
"""

import os

ENTRY = (
    "BTC closes tomorrow at $52,400 as $632M in spot ETF inflows "
    "trigger a short squeeze through the $51,100 high that capped "
    "today's rally."
)


def validate(entry: str) -> str:
    """Gate mirror: UTF-8 text, 1-160 chars, exactly one sentence."""
    assert 1 <= len(entry) <= 160, f"entry is {len(entry)} chars"
    assert entry.count(".") == 1 and entry.endswith(".")
    assert entry.startswith("BTC closes tomorrow at $")
    return entry


def main() -> None:
    validate(ENTRY)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
