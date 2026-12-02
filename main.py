"""Late Again: Funniest One-Line Excuse.

Writes the one-line excuse for being late to work to /output/entry.txt:
one line of plain text, 1 to 159 characters.
"""

from pathlib import Path

PART_A = "My car got towed "
PART_B = "while I was still sitting in it, "
PART_C = "so technically I arrived on time "
PART_D = "\u2014 just three blocks "
PART_E = "from the office."

ENTRY = PART_A + PART_B + PART_C + PART_D + PART_E

EXPECTED_CHARS = 119
EXPECTED_BYTES = 121


def main() -> None:
    text = ENTRY.strip()
    if len(text) != EXPECTED_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, expected {EXPECTED_CHARS}"
        )
    encoded = text.encode("utf-8")
    if len(encoded) != EXPECTED_BYTES:
        raise ValueError(
            f"entry is {len(encoded)} UTF-8 bytes, expected {EXPECTED_BYTES}"
        )
    if "\n" in text:
        raise ValueError("entry must be a single line")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {out}")


if __name__ == "__main__":
    main()
