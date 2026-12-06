"""What You'd Do With Your Last $100 - make.fun entry.

Writes one line (at most 280 characters) to /output/entry.txt.
Pure Python standard library, deterministic: the same line every run.
"""

from pathlib import Path

ENTRY = (
    "My last $100 buys a bus ticket home and groceries for my mother's "
    "kitchen, because the richest I have ever felt was eating her cooking "
    "with nothing in my pocket."
)


def main() -> None:
    text = " ".join(ENTRY.split())
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry is {len(text)} characters, must be 1-280")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
